#!/usr/bin/env python3
"""
verify_env.py -- pre-flight check before paying for GPU time.

Exits 0 only if this machine can run the Morris inference at the SAME settings the
published fitting-set predictions were made with. Exits non-zero with a plain reason
otherwise, so a bad run is never started by accident.

The precision check is the important one: --use_flashzoi autocasts to bf16, which needs
compute capability 8.0+ (Ampere or newer). A Colab T4 is 7.5. Running at a different
precision than the fitting set would make the H2 comparison unclean, so this refuses.

Flags:
  --repo PATH          seq2func_crispri_eval checkout        (default ./seq2func_crispri_eval)
  --inputs PATH        Morris inputs folder                  (default ../inputs)
  --genome-cache PATH  where hg38.fa is or will be cached    (default <repo>/.cache)
  --min-free-gb N      disk headroom required                (default 12)
  --allow-non-ampere   proceed on a pre-Ampere GPU (records the deviation; not recommended)
"""
import argparse, importlib, os, shutil, sys

OK, BAD = "  OK   ", "  FAIL "
fails, notes = [], []

def check(label, cond, detail="", fatal=True):
    print(("{}{}" + (" - {}" if detail else "")).format(OK if cond else BAD, label, detail))
    if not cond and fatal:
        fails.append(label)
    return cond

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--repo", default="./seq2func_crispri_eval")
    p.add_argument("--inputs", default="../inputs")
    p.add_argument("--genome-cache", default=None)
    p.add_argument("--min-free-gb", type=float, default=12.0)
    p.add_argument("--allow-non-ampere", action="store_true")
    a = p.parse_args()
    cache = a.genome_cache or os.path.join(a.repo, ".cache")

    print("\n== python packages")
    for m in ("torch", "pysam", "pandas", "numpy", "scipy", "tangermeme", "borzoi_pytorch"):
        try:
            importlib.import_module(m); check(m, True)
        except Exception as exc:
            check(m, False, "import failed: {}".format(exc))

    print("\n== gpu and precision")
    try:
        import torch
        has = torch.cuda.is_available()
        check("CUDA visible to torch", has)
        if has:
            name = torch.cuda.get_device_name(0)
            cc = torch.cuda.get_device_capability(0)
            vram = torch.cuda.get_device_properties(0).total_memory / 1e9
            print("         device: {}  compute capability {}.{}  {:.1f} GB".format(name, cc[0], cc[1], vram))
            ampere = cc[0] >= 8
            if not check("Ampere or newer (needed for --use_flashzoi bf16)", ampere,
                         "{} is compute {}.{}; bf16 autocast needs 8.0+".format(name, cc[0], cc[1]),
                         fatal=not a.allow_non_ampere):
                notes.append("GPU is pre-Ampere: either use a different machine, or drop "
                             "--use_flashzoi and RECORD that the precision differs from the fitting set.")
            check("torch reports bf16 support", bool(getattr(torch.cuda, "is_bf16_supported", lambda: False)()),
                  fatal=not a.allow_non_ampere)
            check("VRAM >= 10 GB", vram >= 10, "{:.1f} GB".format(vram), fatal=False)
    except Exception as exc:
        check("torch GPU probe", False, str(exc))

    print("\n== repo and data")
    check("repo checkout", os.path.isdir(a.repo), a.repo)
    tgt = os.path.join(a.repo, "metadata", "borzoi_human_targets.txt")
    check("Borzoi targets file", os.path.isfile(tgt), tgt)
    for f in ("Morris_pairs_hg38.csv", "Morris_gene_tss_hg38.csv", "Morris_gene_exons_hg38.csv"):
        check("input: " + f, os.path.isfile(os.path.join(a.inputs, f)))
    man = os.path.join(a.inputs, "MANIFEST.json")
    check("input manifest (provenance)", os.path.isfile(man), man, fatal=False)

    print("\n== genome cache")
    fa = os.path.join(cache, "hg38.fa")
    if os.path.isfile(fa):
        gb = os.path.getsize(fa) / 1e9
        check("hg38.fa cached", gb > 2.5, "{:.2f} GB at {}".format(gb, fa))
        check("hg38.fa.fai index", os.path.isfile(fa + ".fai"), "pysam builds it on first use", fatal=False)
    else:
        print("{}hg38.fa not cached - the run will download ~1 GB gz from UCSC and expand to ~3.1 GB".format(OK))
        notes.append("First run downloads hg38 to {}. On a session-limited machine, point "
                     "that path at persistent storage or it re-downloads every session.".format(cache))

    print("\n== disk")
    free = shutil.disk_usage(".").free / 1e9
    check("free disk >= {:.0f} GB".format(a.min_free_gb), free >= a.min_free_gb, "{:.1f} GB free".format(free))

    print("\n== dataset loads (no GPU, no model)")
    try:
        sys.path.insert(0, os.path.abspath(a.repo))
        sys.path.insert(0, os.path.abspath(os.path.join(a.inputs, "..")))
        from morris_dataset import MorrisDataset
        ds = MorrisDataset(data_path=a.inputs if a.inputs.endswith("/") else a.inputs + "/",
                           sequence_length=524_288, N=2, genome_build="hg38", min_enh_dist=990)
        n = len(ds.crispri_data)
        check("MorrisDataset loads", n > 0, "{} pairs".format(n))
        y = 1.0 - ds.crispri_data["Diff_expression_test_fold_change"]
        check("all measured effects are knockdowns", bool((y > 0).all()),
              "range {:.3f}..{:.3f}".format(y.min(), y.max()))
    except Exception as exc:
        check("MorrisDataset loads", False, "{}: {}".format(type(exc).__name__, exc))

    print("\n" + "=" * 64)
    for n_ in notes:
        print("NOTE: " + n_)
    if fails:
        print("\nNOT READY. Fix these first:")
        for f in fails:
            print("  - " + f)
        sys.exit(1)
    print("\nREADY. Run the 2-pair smoke test next, then the full run.")
    sys.exit(0)

if __name__ == "__main__":
    main()
