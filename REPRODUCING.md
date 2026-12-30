# What Top-10 Checks Miss
## Calibrating Retriever Upgrades Across Context Budgets

This repository accompanies a study of when to replace BM25 while preserving retrieval successes across depths 1, 3, 5 and 10. The primary NQ evaluation compares Promptriever and RepLLaMA with BM25.

### Check the results locally

From the repository root, run the following with Python 3.10+ and no extra packages.

```sh
python scripts/check_results.py
```

This checks arithmetic across aggregate tables. It does not fit models, recompute bootstrap samples or contact APIs. The joint policy lost 55 of 1,086 eligible query–retriever pairs (5.0645%), narrowly exceeding the prespecified 5% empirical threshold. Relative to calibration at ten, risk fell by 9.30 percentage points. Utility exceeded calibrated uniform switching by 13.98 points.

### Study notebooks

Open the notebooks in Google Colab using the same Drive account. Work in a clean research folder. Read each initialization cell before execution. The notebooks preserve the original protocol and use checksums to validate inputs.

| Stage | Function |
| --- | --- |
| 01 → 02 → 03 → 04 | Prepare public data, fix the splits, fit and calibrate policies, and analyze retrieval outcomes |
| S01 → S02 | Exploratory GPT-5.4 mini and GPT-6 Luna reader experiments |
| 05 | Consolidate the original retrieval and two OpenAI audits |
| S03 Claude Exploratory | Extend the comparison to Claude Sonnet 4.6 |
| S03 Claude Recovery | Resume the interrupted Claude run using its original state. This is not a separate experiment. |

The original notebooks are a record of the study. Some stages require specific input manifests, archive names and checksums from the original run. These private files are excluded. A new run can produce different files and may stop at those checks. Keep any replication separate and document its own inputs and checksums. Do not disable validation to force a match.

All paid generation defaults to OFF. Reader generation requires provider access, a reviewed budget and secrets stored outside the repository. Do not upload API keys, raw responses, Drive output folders, audit archives or downloaded corpora. Review notebook outputs and metadata before committing any changes.

### Results and sources

- 01_retrieval and 03_stability report percentages. 02_primary_pp contains the primary contrasts and 97.5% percentile intervals in percentage points.
- reader_summary reports percentages. S01 through S03 intervals use proportions. The reader comparisons are exploratory, with nominal 95% intervals. The common-eligibility and paired-difference files use percentage points. The complete-question sensitivity file uses proportions and excludes the question affected by a Claude token limit.
- Public runs are available from [KILT](https://huggingface.co/datasets/orionweller/kilt-retrieval-runs) at revision e6613f8a and [PaDaS-Lab](https://huggingface.co/datasets/PaDaS-Lab/ecir2027-curse-dense-retrieval-run-files) at revision d567ab9f. Consult the data providers for usage terms.
