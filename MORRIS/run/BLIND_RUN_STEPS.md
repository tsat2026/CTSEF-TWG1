# Blind run — step sheet

Companion to `MORRIS/run/Morris_run_colab.ipynb`. Part A runs that notebook unmodified on
the 32 Morris pairs; Part B points it at the 124-pair registered blind set.

**Before anything here, read `analysis/32-spec-curve-and-power-V1.md` §3.** The run has
about 25% power to detect the frozen tilt transferring in full. A null result is the
expected outcome either way and must be reported as an interval, not a verdict.

**Authorised by** tag `1.4.0` (`analysis/31-declaration-blind-run-V1.md`), subject to the
deviation log.

---

## Prerequisites

| Requirement | Detail |
| --- | --- |
| **Colab Pro** | Cell 4 refuses a T4 on purpose: `--use_flashzoi` needs bf16, so A100 or L4 only. Free tier will not work. |
| Google Drive | A few hundred KB for the inputs. Only ~3.5 GB if hg38 is cached there rather than re-downloaded each session. |
| AlphaGenome API key | Only for the AlphaGenome path. Borzoi needs none. **Tarun's own key** — the Services terms state credentials are personal and must not be shared, even within an organization. |
| Local installs | None. |
| Time | Smoke test measures it. At ~3 min/pair, 124 pairs is roughly 6 hours per model, so about five shards of 1.5 hours. |

**Runner coverage.** Only `test_morris_borzoi.py` and `test_morris_alphagenome.py` exist on
disk. Cerberus, Enformer and NTv3 have no runner here; whether the pinned clone carries them
is answerable at cell 8 and has not been confirmed.

---

## Part A — Morris, 32 pairs, notebook unmodified

Run this first. There are no Borzoi results for Morris anywhere in the repo, so this both
validates the pipeline on a small set and fills the Borzoi column the original H2 test is
still missing.

| # | Cell | Do | Expected |
| --- | --- | --- | --- |
| 1 | — | Create `CTSEF` at the top level of My Drive; upload `MORRIS` and `BLIND` into it | both folders present |
| 2 | — | Open `CTSEF/MORRIS/run/Morris_run_colab.ipynb` with Google Colaboratory | title cell appears |
| 3 | — | Runtime → Change runtime type → GPU → **A100 or L4** | reconnects |
| 4 | 2 | Mount Drive, authorize | prints the project folder, lists `MORRIS` and `BLIND` |
| 5 | 4 | GPU check | `GPU OK for bf16`. Stops hard on a T4 — do not work around it |
| 6 | 6 | `pip install borzoi-pytorch pysam tangermeme` | `installed` |
| 7 | 8 | Clone, checkout `3628b604`, `pip install -e .` | the commit line prints |
| 8 | 10 | Copy MORRIS from Drive to `/content` | lists MORRIS and its `inputs` |
| 9 | 12 | Genome — nothing to do by default | prints free disk |
| 10 | 14 | Pre-flight `verify_env.py` | passes. **If it fails, stop — no GPU spent yet** |
| 11 | 16 | Smoke test, 2 pairs | results written; **note the minutes, excluding downloads** |
| 12 | 18 | `PAIRS = 32`; `MIN_PER_PAIR` from the smoke test | prints `--shard i/N` |
| 13 | 20 | `SHARD = 0`, run; then 1, 2, … | one CSV per shard, written to Drive |
| 14 | 22 | After each shard | `missing` counts down to 0 |

A dropped session costs nothing: re-run the same shard, `--resume` skips what is scored.

---

## Part B — the 124-pair blind set

Screens: `GM12878, HCT116, Jurkat, K562_DC_TAP, Klann, Reilly, WTC11, Xie`.

### 1 — copy BLIND across (cell 10)

```python
for name in ('MORRIS', 'BLIND'):
    src, dst = os.path.join(PROJ, name), f'/content/{name}'
    assert os.path.isdir(src), f'Upload {name} to {src} first'
    if os.path.isdir(dst): shutil.rmtree(dst)
    shutil.copytree(src, dst)
print(sorted(os.listdir('/content/BLIND')))
```

### 2 — pre-flight every screen before spending anything

```python
SCREENS = ['GM12878','HCT116','Jurkat','K562_DC_TAP','Klann','Reilly','WTC11','Xie']
for S in SCREENS:
    !python /content/MORRIS/run/verify_env.py \
        --repo /content/seq2func_crispri_eval \
        --inputs /content/BLIND/inputs_{S}
```

### 3 — run, one results folder per screen

**Each screen needs its own `--save_path`.** `--resume` treats any `*_results.csv` under
that path as proof a pair is done, keyed on gene plus element, so a shared folder makes it
skip work it has not done.

```python
SHARD, N_SHARDS = 0, 2          # raise N_SHARDS for the larger screens

for S in SCREENS:
    out = os.path.join(PROJ, 'BLIND_results', S)
    os.makedirs(out, exist_ok=True)
    print(f'\n=== {S} ===')
    !PYTHONPATH=/content/seq2func_crispri_eval:/content/MORRIS \
      python /content/MORRIS/test_morris_borzoi.py \
        --data_path /content/BLIND/inputs_{S}/ \
        --exon_csv /content/BLIND/inputs_{S}/Morris_gene_exons_hg38.csv \
        --save_path {out} --output_prefix {S}_Borzoi \
        --use_flashzoi --N 50 --shuffle_batch_size 2 --device cuda \
        --enhancer_bp 2000 --genome_build hg38 \
        --shard {SHARD}/{N_SHARDS} --resume
```

**Do not pass `--exclude_low_power`.** The registered decision is that low-power pairs are
in as primary, with exclusion as a pre-specified sensitivity analysis applied at scoring,
not a filter applied during inference.

### 4 — coverage check: expect 125 scored, 124 analysed

The input files hold **125** rows. PTGER4 was never removed from them and is excluded at
scoring time instead (`DEVIATIONS.md` D3), so a complete run scores 125 and analyses 124.
Expecting 124/124 makes a finished run look like a failed one.

```python
import glob, pandas as pd
total_have = total_want = 0
for S in SCREENS:
    out = os.path.join(PROJ, 'BLIND_results', S)
    files = glob.glob(os.path.join(out, '*_results.csv'))
    want = pd.read_csv(f'/content/BLIND/inputs_{S}/Morris_pairs_hg38.csv')
    have = 0
    if files:
        d = pd.concat([pd.read_csv(f) for f in files], ignore_index=True)
        g = 'gene_id' if 'gene_id' in d.columns else 'ENSG'
        scored = set(zip(d[g], d['enh_loc']))
        have = sum((a, e) in scored for a, e in zip(want['ENSG'], want['enh_loc']))
    total_have += have; total_want += len(want)
    print(f'{S:14s} {have:3d}/{len(want):3d}')
print(f'\nSCORED   {total_have}/{total_want}   (expect 125/125)')
print(f'ANALYSED {total_have - 1}             (expect 124 — PTGER4 excluded at scoring)')
```

---

## After the run

**Nothing is scored in Colab.** The notebook ends at predictions by design, and that
separation is what keeps the blind test blind. Scoring happens on the laptop, against
`analysis/frozen_fit.json`, through `analysis/scripts/spec_curve.py --score`.

That path is **not yet written**. It gets implemented when the first screen's predictions
land, and is validated by reproducing a fitting-set number before being trusted with a
blind one.

**For ISEF Form 2A:** cloud compute used (Google Colab), the GPU model the session
reported, repo commit `3628b604`, and the input manifest hashes in each
`BLIND/inputs_<Screen>/MANIFEST.json`.

**AlphaGenome results** additionally carry the notice in
`LEGALLY_BINDING_TERMS_OF_USE.txt`, which must travel with any published output or
derivative.
