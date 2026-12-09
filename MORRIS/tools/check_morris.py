import sys, pandas as pd, numpy as np
sys.path.insert(0, sys.argv[1]); sys.path.insert(0, ".")
from morris_dataset import MorrisDataset
ds = MorrisDataset(data_path="inputs", sequence_length=524_288, N=50, seed=101, enhancer_bp=2000,
                   genome_build="hg38", min_enh_dist=990)
d = ds.crispri_data
y = 1.0 - d["Diff_expression_test_fold_change"]
print("rows", len(d), "| y_delta all >0:", bool((y > 0).all()), "| y range %.3f..%.3f" % (y.min(), y.max()))
print("tss dist max |enh_dist - distanceToTSS|:", int((d.enh_dist - d.distanceToTSS).abs().max()))
print("max enh_dist", int(d.enh_dist.max()), "<= 262144:", bool((d.enh_dist <= 262144).all()))
print("enh_len > enhancer_bp(2000):", d.loc[d.enh_len > 2000, ["target_gene_short", "enh_len"]].values.tolist())
ex = pd.read_csv("inputs/Morris_gene_exons_hg38.csv")
cnt = ex.groupby("gene_id").size()
print("genes with exons", cnt.size, "/", d.ENSG.nunique(), "| exons per gene min/median/max", cnt.min(), int(cnt.median()), cnt.max())
t = pd.read_csv("inputs/Morris_gene_tss_hg38.csv").set_index("Gene stable ID")
ex = ex.join(t, on="gene_id")
outside = ex[(ex.end <= ex["Gene start (bp)"] - 1) | (ex.start >= ex["Gene end (bp)"])]
part = ex[(ex.start < ex["Gene start (bp)"] - 1) | (ex.end > ex["Gene end (bp)"])]
names = d.set_index("ENSG").target_gene_short
print("exons extending past own gene bounds (neighbour-gene risk):", part.groupby("gene_id").size().rename(names).to_dict())
lim = MorrisDataset(data_path="inputs", sequence_length=524_288, N=2, min_enh_dist=990, limit=2)
print("limit test rows:", len(lim), lim.crispri_data.target_gene_short.tolist())
print(d[["target_gene_short","enh_dist","n_genes_sharing_element","low_power_flag"]].to_string())
