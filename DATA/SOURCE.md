# DATA: where every file came from

Only the files the analysis reads are kept here, as plain files. No submodules, no `.git` folders.
Folder paths match the original repos, so the scripts run unchanged.

| Folder | Source repo | Commit | Licence |
|---|---|---|---|
| `seq2func_crispri_eval\` | https://github.com/Al-Murphy/seq2func_crispri_eval | `3628b6044da053e4109e603be14f6086c4c823a1` (13 Nov 2026) | MIT, (c) Alan Murphy. LICENSE included. |
| `CRISPR_comparison\` | https://github.com/EngreitzLab/CRISPR_comparison | `50587422e6b11259ead6fbc6f867681c788f39b7` | MIT. LICENSE included. |
| *(not copied)* | https://github.com/argschwind/ENCODE_CRISPR_data | `79f516b340c1908cb9ce0c3cc9de9fde2c8bef6f` | **No licence file.** Reference only; no script reads it. |

All predictions in `seq2func_crispri_eval\results\` are the authors' published outputs. No model was run for H1 or the first H2 test.

To get the full repos (code included, needed only for a local Morris GPU run), clone them anywhere outside this repo:

```powershell
git clone https://github.com/Al-Murphy/seq2func_crispri_eval.git; git -C seq2func_crispri_eval checkout 3628b6044da053e4109e603be14f6086c4c823a1
```

## Model output terms — separate from, and additional to, the repository licences

The MIT licences in the table above cover the upstream **repositories**: their code,
their structure and their authors' own analysis. They do **not** cover the model
outputs those repositories redistribute, and they cannot. A third party's MIT licence
cannot grant rights in Google's AlphaGenome output.

**AlphaGenome.** Every file matching `*AlphaGenome*` under
`seq2func_crispri_eval/results/`, and the Morris AlphaGenome results under `MORRIS/`,
is AlphaGenome Output and is bound by the AlphaGenome Output Terms of Use
(https://deepmind.google.com/science/alphagenome/output-terms, effective 9 October
2026) regardless of how it was obtained. Anyone using the output is bound, including
users who received it through this repository or through the upstream MIT-licensed
repository.

Under those terms "Output Derivatives" means anything substantially derived from
Output. That includes `analysis/frozen_fit.json`, whose constants were fitted on
AlphaGenome 2 Gasperini output, and every corrected prediction, figure and table
computed from it.

The required notice, the list of affected files, and the modifications made are
recorded in `LEGALLY_BINDING_TERMS_OF_USE.txt` at the repository root. Any onward
distribution must carry that notice.

**Summary of the restrictions:** non-commercial use only; not on behalf of a commercial
organization; not for clinical purposes or as a basis for medical or professional
advice; credentials are personal and must not be shared even within an organization;
training models that function in a similar manner to AlphaGenome places the resulting
weights under the separate AlphaGenome Model Parameters Terms of Use.

**Other models.** Borzoi, Cerberus, Enformer and NTv3 outputs in this repository carry
their own upstream licence terms, which have not been reviewed here. Only AlphaGenome
has been checked against its publisher's terms as of 26 December 2026.

## File fingerprints (SHA-256)

Every file below was checked against the git blob at the commit above: all 47 identical to upstream.
Note: the copies in the old `RESEARCH.zip` had Windows line endings added by git on that machine,
so their hashes differ. `MORRIS\inputs\MANIFEST.json` recorded the CRLF hash of
`CollapsedGeneBounds.hg38.bed` (`71e9bf1a…`); the upstream LF file here is `d5830e39…`. Same content.

| File | Bytes | SHA-256 |
|---|---|---|
| `CRISPR_comparison/LICENSE` | 1076 | `71c9617ce42f9fff7978f659ce32a0ec3b2049511b05c8f1b20c9e57e9b07a84` |
| `CRISPR_comparison/resources/crispr_data/EPCrisprBenchmark_combined_data.heldout_5_cell_types.GRCh38.tsv.gz` | 373837 | `7783534a5ecd0a3b4bccb1923d60c0507536afb81dc0c886392667df4e5ffd38` |
| `CRISPR_comparison/resources/crispr_data/EPCrisprBenchmark_combined_data.training_K562.GRCh38.tsv.gz` | 996546 | `9eddfe18f6797ba33db8ba7e75378cc6af6b79cbb83f62d470c6e0cefed79405` |
| `CRISPR_comparison/resources/genome_annotations/CollapsedGeneBounds.hg38.bed` | 1346273 | `d5830e39439f56dd2f3e6f70372673c1d8d9a1a35c898d8810fba1b76adeaa87` |
| `seq2func_crispri_eval/LICENSE` | 1068 | `010f9e289d96118a097990c7d24f7d087bd3476524c5344535fce97dec883725` |
| `seq2func_crispri_eval/results/test_Fulco_alphagenome/Fulco_AlphaGenome2_api_rna_seq_results.csv` | 13942 | `3592f2e5eb8c6d5d4b4cf867386ac61ecdc4c49212656b88120542e5ed660eb6` |
| `seq2func_crispri_eval/results/test_Fulco_alphagenome/Fulco_AlphaGenome2_api_with_imputed_rna_seq_results.csv` | 13936 | `fb026ee9586b6b86281378e4e90553a5245c60cdc08479ffe84bd827c185a5c7` |
| `seq2func_crispri_eval/results/test_Fulco_alphagenome/Fulco_AlphaGenome_base_rna_seq_results.csv` | 13970 | `ea2af6cad984acb9044a2a816c1e5d16ca1e24fc6904be40ebffc7431af87eb9` |
| `seq2func_crispri_eval/results/test_Fulco_borzoi/Fulco_Borzoi_base_flashzoi_rna_ensemble_results.csv` | 10342 | `58fe11eacf0f0b82818c87e6651875c9d8167d13f7c05307241c91740f9fe5cc` |
| `seq2func_crispri_eval/results/test_Fulco_borzoi/Fulco_Borzoi_base_flashzoi_rna_rep1_results.csv` | 12733 | `ab3127ceb7f243a385a5138ad76f5b56d2109b15eb6f51055c51f6fc033545c6` |
| `seq2func_crispri_eval/results/test_Fulco_borzoi/Fulco_Borzoi_base_flashzoi_rna_rep2_results.csv` | 12788 | `fad0a19ca67a7aa74ec9faa734b37c1717c493cd76dc03f7d5cefc8cf7d686be` |
| `seq2func_crispri_eval/results/test_Fulco_borzoi/Fulco_Borzoi_base_flashzoi_rna_rep3_results.csv` | 12719 | `2a3eb8bacbec3162d23d47e764ec748c8e5fc54d5683d050032a3c70d42baab5` |
| `seq2func_crispri_eval/results/test_Fulco_borzoi/Fulco_Borzoi_base_flashzoi_rna_results.csv` | 12729 | `7486326037905906eb1023172c44198f7096f134e3ad7c9d98291c2d354a392e` |
| `seq2func_crispri_eval/results/test_Fulco_borzoi/Fulco_Borzoi_base_flashzoi_rna_tss_ensemble_results.csv` | 9682 | `30fd120754c5964085379edced293d4904f6f2bc91372c3c1b50dc5fce6e0217` |
| `seq2func_crispri_eval/results/test_Fulco_borzoi/Fulco_Borzoi_base_flashzoi_rna_tss_rep1_results.csv` | 13089 | `643b5322759cd63cd1308c585948c5d1e321d5bdbf7fc7203c92a2b8546581ff` |
| `seq2func_crispri_eval/results/test_Fulco_borzoi/Fulco_Borzoi_base_flashzoi_rna_tss_rep2_results.csv` | 12978 | `0255cfcb7cdcc297abd1f1e7a41694adea1741c945b9b50d3aa6d6c5be282eae` |
| `seq2func_crispri_eval/results/test_Fulco_borzoi/Fulco_Borzoi_base_flashzoi_rna_tss_rep3_results.csv` | 13009 | `403dc33a18f0e63219e2cd677dbc34e59ddc2e7b272a650c3ab820b856800702` |
| `seq2func_crispri_eval/results/test_Fulco_borzoi/Fulco_Borzoi_base_flashzoi_rna_tss_results.csv` | 9624 | `03c068f412a2247bbb579bc3e192250bf54b962de6a584ff6f24a64dfb1b2a78` |
| `seq2func_crispri_eval/results/test_Fulco_borzoi/fulco_correlation_summary.csv` | 2857 | `bf8e4e25443115b10973d51803ee52ea07d6230b79f4e602cd1af3a2c918f1ea` |
| `seq2func_crispri_eval/results/test_Fulco_cerberus/Fulco_Cerberus_rna_allk562_results.csv` | 10442 | `5f6b08bb3079009753092c9bb41dcde4207c2a86db362d263369e57b01cbb28b` |
| `seq2func_crispri_eval/results/test_Fulco_cerberus/Fulco_Cerberus_rna_results.csv` | 10452 | `e1b7918e7cfd927872e03b5959a0f67ad5cd4afaa1ca83046de9d80bd7a2c4f4` |
| `seq2func_crispri_eval/results/test_Fulco_cerberus/Fulco_Cerberus_tss_rna_allk562_results.csv` | 8212 | `5fff9e3e1c0e64e8e86ddc65ade66d09d9db38c238d101b25805784ba568e44c` |
| `seq2func_crispri_eval/results/test_Fulco_cerberus/Fulco_Cerberus_tss_rna_results.csv` | 8239 | `f25fb70c10f4efc40e3ca87e8661a6febf24c0b06d87468db04d1786ded89672` |
| `seq2func_crispri_eval/results/test_Fulco_enformer/Fulco_base_enformer_results.csv` | 6981 | `152aed62fc4600df5549cf75488858c98ab21ef8bb6988f8fab9f6d068913d6d` |
| `seq2func_crispri_eval/results/test_Fulco_ntv3/Fulco_NTv3_InstaDeepAI_NTv3_650M_post_rna_results.csv` | 9993 | `84fd30dd1d55aa424f94fd49c01df980c45cd3b0952757d9b1f14ee71208019a` |
| `seq2func_crispri_eval/results/test_Fulco_ntv3/Fulco_NTv3_InstaDeepAI_NTv3_tracks_1mb_rna_results.csv` | 9977 | `a48bdf53970434e58bb2b3d1ef49ce36dbc0882b5f5cc22951d66de13d8d07dc` |
| `seq2func_crispri_eval/results/test_Gasperini_alphagenome/Gasperini_AlphaGenome2_api_rna_seq_results.csv` | 96484 | `4cc2f1f2720389d7866939c859f81eae4fd7441f3d362eeeb6cb5e4455950075` |
| `seq2func_crispri_eval/results/test_Gasperini_alphagenome/Gasperini_AlphaGenome2_api_with_imputed_rna_seq_results.csv` | 96522 | `c26c7697f08cd100196ac6d33e8a7a812c38a5a13526fdbf96c7a0b22579690f` |
| `seq2func_crispri_eval/results/test_Gasperini_alphagenome/Gasperini_AlphaGenome_base_rna_seq_results.csv` | 65203 | `62bb0458609a3b43057b3174bd21f07627940fd8e9a68977222ea5ca6dc9bb75` |
| `seq2func_crispri_eval/results/test_Gasperini_borzoi/Gasperini_Borzoi_base_flashzoi_rna_ensemble_results.csv` | 67156 | `9703b9aa32a00f68eeba5c5773cfe07daef9da3b4754142508ee2aead6183718` |
| `seq2func_crispri_eval/results/test_Gasperini_borzoi/Gasperini_Borzoi_base_flashzoi_rna_rep1_results.csv` | 84366 | `9a4c2a1afcb028f95deb9060e518087d48389561d4090b95d2ff097096dbc026` |
| `seq2func_crispri_eval/results/test_Gasperini_borzoi/Gasperini_Borzoi_base_flashzoi_rna_rep2_results.csv` | 84094 | `d0c4fef70b8b0734c89b9cdee4c558f19691f2b1e932c4c172fbcdd6dc2846d9` |
| `seq2func_crispri_eval/results/test_Gasperini_borzoi/Gasperini_Borzoi_base_flashzoi_rna_rep3_results.csv` | 84449 | `10d4241a70579b07a7f2b2a14aad5c823b54660fb1699283ec44a1a67e33d957` |
| `seq2func_crispri_eval/results/test_Gasperini_borzoi/Gasperini_Borzoi_base_flashzoi_rna_results.csv` | 84339 | `96da3d8d9c0760e830ae92fe33cad619f15a3169949ef8fae574c4678e0fb462` |
| `seq2func_crispri_eval/results/test_Gasperini_borzoi/Gasperini_Borzoi_base_flashzoi_rna_tss_ensemble_results.csv` | 63230 | `92d1eb55f80bef200f14336f8acafd85de9861608445bfbc7085c15966cfe078` |
| `seq2func_crispri_eval/results/test_Gasperini_borzoi/Gasperini_Borzoi_base_flashzoi_rna_tss_rep1_results.csv` | 86522 | `94e480f8d920216b2acdd0fc8803cf4b22814b3b2b0bbcc9a4ac89d4b8f144bb` |
| `seq2func_crispri_eval/results/test_Gasperini_borzoi/Gasperini_Borzoi_base_flashzoi_rna_tss_rep2_results.csv` | 86386 | `b093709c9754ad9e041cf5c0467e8320edea2894dc92e589da1a8be002b8b4d2` |
| `seq2func_crispri_eval/results/test_Gasperini_borzoi/Gasperini_Borzoi_base_flashzoi_rna_tss_rep3_results.csv` | 86343 | `d0636b3375f14738f057c44ec2bc4c51edc43dec9bd993a6d52d90089f36a29d` |
| `seq2func_crispri_eval/results/test_Gasperini_borzoi/Gasperini_Borzoi_base_flashzoi_rna_tss_results.csv` | 62841 | `f678880df6ac6c61772ca0d6cb1b420160d9cfea8acd41f51da10dd06a75a6d3` |
| `seq2func_crispri_eval/results/test_Gasperini_borzoi/gasperini_correlation_summary.csv` | 2989 | `c5a7aa1d3b884f518847e1c72b2341eeda786414d6807a4ee6a9734ef9056eaf` |
| `seq2func_crispri_eval/results/test_Gasperini_cerberus/Gasperini_Cerberus_rna_allk562_results.csv` | 69412 | `69f6491d377c1300a9387b10b5c00eedefed028716427691fd678cd42e5f4788` |
| `seq2func_crispri_eval/results/test_Gasperini_cerberus/Gasperini_Cerberus_rna_results.csv` | 69441 | `9edcfa3abb95bec263a4a2b1419bf82d75fa0bc35cfe6e23cdd5bf774c74bf81` |
| `seq2func_crispri_eval/results/test_Gasperini_cerberus/Gasperini_Cerberus_tss_rna_allk562_results.csv` | 54366 | `1268424b8aa2113e8c82d532e5a1c091598e5a1cc2d52e12cbffe64f7f8aa13b` |
| `seq2func_crispri_eval/results/test_Gasperini_cerberus/Gasperini_Cerberus_tss_rna_results.csv` | 54436 | `8510d90dcf6abba8bf3b7da57b90b4e9a7fcc88e43f9af9a22e3938389e39931` |
| `seq2func_crispri_eval/results/test_Gasperini_enformer/Gasperini_base_enformer_results.csv` | 38475 | `31821179bc641cad485dabab03a14954461ff1b8d03ca0572899022f0c079ad8` |
| `seq2func_crispri_eval/results/test_Gasperini_ntv3/Gasperini_NTv3_InstaDeepAI_NTv3_650M_post_rna_results.csv` | 68237 | `06636b8bb0827862ed1cd348a87bcb925831e6772304d5f8e1605a5557f544f4` |
| `seq2func_crispri_eval/results/test_Gasperini_ntv3/Gasperini_NTv3_InstaDeepAI_NTv3_tracks_1mb_rna_results.csv` | 67111 | `24fa18654bb4904302b8b15eccd0dfea881f7e58b99dfc205b92b95b0ab3a85f` |
