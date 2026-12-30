# What Top-10 Checks Miss: Calibrating Retriever Upgrades Across Context Budgets

**Muhammad Aimal Rehman and Chi-Kuang Yeh**  
Department of Mathematics & Statistics, Georgia State University

A retriever moves the first relevant page from rank two to rank eight. A top-ten check still records a hit, but a reader that sees only three pages loses its evidence. How often does this happen, and when should a system keep the original ranking?

This repository contains the experiment notebooks, aggregate results, and verification code for a study of retriever upgrades in retrieval-augmented generation (RAG).

## Quick start

From the repository root, run the following command with Python 3.10 or later. It needs no additional packages, datasets, or API keys.

```bash
python scripts/check_results.py
```

The [verification script](scripts/check_results.py) checks the arithmetic behind the primary comparisons and reader results using the included CSV files. A successful run ends with `Aggregate checks passed.` It does not retrain the models or recompute the bootstrap intervals.

## Study design

For each query, the system chooses between BM25 and a candidate ranking from Promptriever or RepLLaMA. Both rankings are available when the choice is made. The same ranking serves applications that consume 1, 3, 5, or 10 results.

- **Regression risk** measures how often the selected ranking loses a BM25 hit at any evaluated depth, among queries where BM25 succeeds within the top ten. Each eligible query counts at most once per candidate.
- **Retrieval utility** averages hit rates over all queries and evaluated depths, including queries on which BM25 fails.

We fit a logistic switching score and calibrate its threshold on held-out queries using conformal risk control. A candidate preserves every evaluated BM25 success if it retrieves a relevant page by the earliest evaluated depth at which BM25 succeeds.

## Main findings

The primary KILT Natural Questions test split contains 852 questions, of which 543 are eligible for risk assessment. Across both candidate retrievers, **124 of 156 regressions (79.5%)** under unrestricted replacement went undetected at depth ten.

| Policy | Regression risk | Retrieval utility |
| --- | ---: | ---: |
| BM25 | 0.00% | 46.95% |
| Unrestricted replacement | 14.36% | 74.90% |
| Depth-ten calibration | 14.36% | 74.90% |
| Calibrated random switching | 5.09% | 56.80% |
| Joint logistic switching | 5.06% | 70.77% |
| Joint reciprocal rank fusion | 3.87% | 67.87% |

Joint logistic switching reduced risk by 9.30 percentage points relative to depth-ten calibration and improved utility by 13.98 points relative to calibrated random switching. Differences use unrounded estimates. Observed risk was **55/1,086 = 5.0645%**, narrowly exceeding the prespecified 5% criterion. The conformal bound is marginal over calibration samples and new eligible queries under exchangeability.

[Retrieval results](results/01_retrieval.csv) · [Primary contrasts and intervals](results/02_primary_pp.csv) · [Split sensitivity](results/03_stability.csv)

## Exploratory reader study

On 300 shared Natural Questions examples, we compared joint switching with unrestricted replacement. Answer loss occurs when a reader loses an exact match it achieved with BM25 at the same depth. Eligibility therefore varies by reader.

| Reader | Eligible questions | Answer loss reduction in percentage points (95% CI) |
| --- | ---: | ---: |
| GPT-5.4 mini | 99 | 8.59 [3.96, 13.83] |
| GPT-6 Luna | 75 | 12.67 [6.58, 19.40] |
| Claude Sonnet 4.6 | 108 | 7.41 [3.47, 11.90] |

Switching preserved more previously correct answers while reducing overall exact match by 1.44–2.11 percentage points relative to unrestricted replacement. The retrieval guarantee does not extend to generated answers.

[Reader results](results/reader_summary.csv) · [Shared eligible questions](results/common_eligible.csv) · [Sensitivity to the truncated response](results/complete_question_sensitivity.csv)

## Running the experiments

Start with [REPRODUCING.md](REPRODUCING.md) for notebook order, data sources, and input requirements. The [notebooks](notebooks/) include the original retrieval pipeline, the OpenAI and Anthropic reader experiments, and the Claude recovery procedure.

Some stages validate specific manifests and private audit archives from the original run. Those archives, raw responses, and source corpora are excluded. The repository supports aggregate verification without those files. A fresh end-to-end run may stop at an input validation step.

Paid generation defaults to **OFF**. Review the budget before enabling it and store API keys in Colab Secrets. Keep credentials, cached responses, and private audit files out of version control.
