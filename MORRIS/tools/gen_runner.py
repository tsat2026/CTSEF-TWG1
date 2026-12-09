import sys
src, dst = sys.argv[1], sys.argv[2]
t = open(src, encoding="utf-8").read()
subs = [
 ('from crispri_eval.datasets import GasperiniDataset',
  'from crispri_eval.datasets import GasperiniDataset  # noqa: F401 (base class)\nfrom morris_dataset import MorrisDataset'),
 ('description="Test base Borzoi (PyTorch) on Gasperini CRISPRi benchmark"',
  'description="Test base Borzoi (PyTorch) on Morris 2023 STING-seq CRISPRi pairs (held-out screen)"'),
 ('default="./metadata/Gasperini_gene_exons_hg38.csv"', 'default="../MORRIS/inputs/Morris_gene_exons_hg38.csv"'),
 ('p.add_argument("--data_path", type=str, default="./metadata/")',
  'p.add_argument("--data_path", type=str, default="../MORRIS/inputs/")'),
 ('''    p.add_argument(
        "--high_confidence_subset",
        type=lambda s: str(s).lower() in ("1", "true", "yes"),
        default=True,
        help="Restrict to high-confidence Gasperini pairs.",
    )''',
  '''    p.add_argument(
        "--exclude_low_power",
        type=lambda s: str(s).lower() in ("1", "true", "yes"),
        default=False,
        help="Drop pairs flagged low_power_flag by make_morris_inputs.py (default: keep, flag only).",
    )
    p.add_argument(
        "--limit", type=int, default=None,
        help="Smoke test: run only the first N pairs (sorted by distance).",
    )'''),
 ('p.add_argument("--save_path", type=str, default="./results/test_Gasperini_borzoi/")',
  'p.add_argument("--save_path", type=str, default="../MORRIS/results/test_Morris_borzoi/")'),
 ('print("\\nLoading Gasperini dataset from {}...".format(args.data_path))',
  'print("\\nLoading Morris dataset from {}...".format(args.data_path))'),
 ('''    dataset = GasperiniDataset(
        data_path=args.data_path,''', '''    dataset = MorrisDataset(
        data_path=args.data_path,'''),
 ('        high_confidence_subset=args.high_confidence_subset,\n',
  '        exclude_low_power=args.exclude_low_power,\n        limit=args.limit,\n'),
 ('"No Gasperini pairs found for gene', '"No Morris pairs found for gene'),
 ('output_prefix = "Gasperini_Borzoi_base{}{}{}"', 'output_prefix = "Morris_Borzoi_base{}{}{}"'),
]
for a, b in subs:
    n = t.count(a)
    assert n == 1, (n, a[:60])
    t = t.replace(a, b)
hdr = ('# GENERATED from seq2func_crispri_eval/scripts/test_gasperini_borzoi.py (commit 3628b604)\n'
       '# by tools/gen_runner.py. Only the dataset class, defaults, --limit and --exclude_low_power differ;\n'
       '# model loading, track selection, exon readout and scoring are unchanged.\n')
open(dst, "w", encoding="utf-8").write(hdr + t)
print("ok")
