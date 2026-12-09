"""
morris_dataset.py -- MorrisDataset for seq2func_crispri_eval.

Subclasses the repo's GasperiniDataset and replaces ONLY the data-loading step
(_prepare_gasperini_data). Windowing, receptive-field filtering, dinucleotide
shuffles, per-pair shuffle seeds, TSS indexing and __getitem__ are the repo's own,
so Morris predictions are produced exactly like the Gasperini ones.

Input files come from make_morris_inputs.py:
  <data_path>/Morris_pairs_hg38.csv
  <data_path>/Morris_gene_tss_hg38.csv

Put the seq2func_crispri_eval repo root on PYTHONPATH (or pip install -e it).
"""

import os

import numpy as np
import pandas as pd

from crispri_eval.datasets import GasperiniDataset


class MorrisDataset(GasperiniDataset):
    PAIRS_FILE = "Morris_pairs_hg38.csv"
    TSS_FILE = "Morris_gene_tss_hg38.csv"

    def __init__(self, *args, exclude_low_power=False, limit=None,
                 shard=None, done_pairs=None, **kwargs):
        # Set before super().__init__, which calls _prepare_gasperini_data()
        self.exclude_low_power = bool(exclude_low_power)
        self.limit = limit
        self.shard = shard            # (index, total) or None
        self.done_pairs = done_pairs  # set of (ENSG, enh_loc) already scored, or None
        kwargs.setdefault("high_confidence_subset", False)  # not meaningful for Morris
        super().__init__(*args, **kwargs)
        if self.done_pairs:
            before = len(self.crispri_data)
            keep = ~self.crispri_data.apply(
                lambda r: (r["ENSG"], r["enh_loc"]) in self.done_pairs, axis=1)
            self.crispri_data = self.crispri_data[keep].reset_index(drop=True)
            print("--resume: {} of {} pairs already scored, {} left".format(
                before - len(self.crispri_data), before, len(self.crispri_data)))

        if self.shard is not None:
            i, n = self.shard
            if not (isinstance(i, int) and isinstance(n, int) and n > 0 and 0 <= i < n):
                raise ValueError("--shard must be i/N with N>0 and 0<=i<N, got {}/{}".format(i, n))
            # Deterministic interleave on the distance-sorted frame: every shard gets a
            # mix of near and far pairs, so a partial run is still interpretable.
            self.crispri_data = self.crispri_data.iloc[i::n].reset_index(drop=True)
            print("--shard {}/{}: running on {} pairs".format(i, n, len(self.crispri_data)))

        if self.limit is not None:
            self.crispri_data = self.crispri_data.head(int(self.limit)).reset_index(drop=True)
            print("--limit {}: running on {} pairs".format(self.limit, len(self.crispri_data)))

    def _prepare_gasperini_data(self):
        if self.genome_build != "hg38":
            raise ValueError("Morris inputs are built in hg38 only.")
        pairs_path = os.path.join(self.data_path, self.PAIRS_FILE)
        tss_path = os.path.join(self.data_path, self.TSS_FILE)
        for pth in (pairs_path, tss_path):
            if not os.path.exists(pth):
                raise FileNotFoundError(pth + " (run make_morris_inputs.py first)")

        pairs = pd.read_csv(pairs_path)
        if self.exclude_low_power:
            before = len(pairs)
            pairs = pairs[~pairs["low_power_flag"]]
            print("exclude_low_power: {} -> {} pairs".format(before, len(pairs)))

        # pairs already carry tss_pos/Strand; drop them and re-derive from the TSS file
        # with the repo's own rule, so there is one source of truth.
        pairs = pairs.drop(columns=[c for c in ("tss_pos", "Strand", "enh_middle", "enh_dist", "enh_len")
                                    if c in pairs.columns])
        tss = pd.read_csv(tss_path)
        self.crispri_data = pd.merge(pairs, tss, left_on="ENSG", right_on="Gene stable ID", how="inner")
        self.crispri_data["Chromosome/scaffold name"] = self.crispri_data["Chromosome/scaffold name"].astype(str)
        self.crispri_data.reset_index(drop=True, inplace=True)

        gs = self.crispri_data["Gene start (bp)"].astype(int)
        ge = self.crispri_data["Gene end (bp)"].astype(int)
        st = self.crispri_data["Strand"].astype(int)
        self.crispri_data["tss_pos"] = np.where(st >= 1, gs, ge)
        print("Number of Morris Enhancer-Gene pairs loaded:", self.crispri_data.shape[0])
