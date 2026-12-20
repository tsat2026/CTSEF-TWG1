"""Generate test_morris_alphagenome.py from the upstream Gasperini AlphaGenome script.

Mirrors MORRIS/tools/gen_runner.py (which does the same for Borzoi). Every anchor must
appear exactly once in the source, so an upstream change breaks this loudly instead of
silently producing a wrong runner.

Usage: python gen_runner_ag.py <src test_gasperini_alphagenome.py> <dst test_morris_alphagenome.py>
"""
import sys

src, dst = sys.argv[1], sys.argv[2]
t = open(src, encoding="utf-8").read()

subs = [
 ('from crispri_eval.datasets import GasperiniDataset',
  'from crispri_eval.datasets import GasperiniDataset  # noqa: F401 (base class)\nfrom morris_dataset import MorrisDataset'),

 ('description="Test base AlphaGenome on Gasperini CRISPRi benchmark",',
  'description="Test AlphaGenome on Morris 2023 STING-seq CRISPRi pairs (held-out screen)",'),

 ('default="./metadata/Gasperini_gene_exons_hg38.csv"',
  'default="../MORRIS/inputs/Morris_gene_exons_hg38.csv"'),

 ('p.add_argument("--data_path", type=str, default="./metadata/")',
  'p.add_argument("--data_path", type=str, default="../MORRIS/inputs/")'),

 ('''    p.add_argument(
        "--high_confidence_subset", type=bool, default=True,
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

 ('''    p.add_argument("--save_path", type=str,
                   default="./results/test_Gasperini_alphagenome/")''',
  '''    p.add_argument("--save_path", type=str,
                   default="../MORRIS/results/test_Morris_alphagenome/")'''),

 ('print("\\nLoading Gasperini dataset from {}...".format(args.data_path))',
  'print("\\nLoading Morris dataset from {}...".format(args.data_path))'),

 ('''    dataset = GasperiniDataset(
        data_path=args.data_path,''',
  '''    dataset = MorrisDataset(
        data_path=args.data_path,'''),

 ('        high_confidence_subset=args.high_confidence_subset,\n',
  '        exclude_low_power=args.exclude_low_power,\n        limit=args.limit,\n'),

 ('output_prefix = ("Gasperini_AlphaGenome2_api_{}{}".format(',
  'output_prefix = ("Morris_AlphaGenome2_api_{}{}".format('),
('else "Gasperini_AlphaGenome_base_{}".format(args.modality))',
  'else "Morris_AlphaGenome_base_{}".format(args.modality))'),

 ('script differs only in the dataset (Gasperini vs Fulco).',
  'script differs only in the dataset (Morris 2023 STING-seq held-out pairs).'),

 ('Test base AlphaGenome on Gasperini et al. validated enhancer-gene CRISPRi pairs.',
  'Test AlphaGenome on Morris et al. 2023 (STING-seq) validated enhancer-gene CRISPRi pairs.'),
]

for a, b in subs:
    n = t.count(a)
    assert n == 1, (n, a[:70])
    t = t.replace(a, b)

hdr = ('# GENERATED from seq2func_crispri_eval/scripts/test_gasperini_alphagenome.py (commit 3628b604)\n'
       '# by tools/gen_runner_ag.py. Only the dataset class, defaults, --limit and --exclude_low_power\n'
       '# differ; API wiring, condition, track selection, exon readout and scoring are unchanged.\n')
open(dst, "w", encoding="utf-8").write(hdr + t)
print("ok")
