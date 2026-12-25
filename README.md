# Does “Messy” Equal “Wrong”?

**Replication package | Coding-agent trajectories and SWE-ABS strengthened tests**

This exploratory study asks whether simple patterns in a coding agent's original trajectory help distinguish patches that fail strengthened tests, even when those patches already passed standard SWE-bench Verified evaluation.

**Main finding:** Duplicate-command rate shows little discrimination under the conservative primary outcome policy (AUROC 0.489), but a higher association under broader provisional runner-failure policies. This is evidence of sensitivity to outcome definitions and eligible runs, not a validated semantic-defect predictor.

## Start here

| I want to understand… | Where to go |
| --- | --- |
| How the study was conducted | [Methodology](docs/METHODOLOGY.md) |
| The main numerical results | [Corrected quantitative results](results/2026-11-12/STEP10_AUROC_TASK_CLUSTER_v2.json) and [interpretation](results/2026-11-12/STEP10_QUANTITATIVE_REPORT_v1.md) |
| The evidence behind each outcome | [Results index](results/) and [case ledger](results/2026-12-04/STEP6_FAIL_REVIEW_31_AUTHOR_CONFIRMED_v2.csv) |
| How to reproduce the analysis | [Reproducibility guide](docs/REPRODUCIBILITY.md) |
| Related studies and references | [Literature](literature/) |

## Study design

| Item | Recorded evidence |
| --- | --- |
| Trajectory source | [Gemini 3 Flash SWE-bench Verified trajectories](https://huggingface.co/datasets/tarsur385/swe-verified-gemini3-flash-trajectories); 296 source runs |
| Selected runs | 198 originally successful runs across 73 distinct task IDs |
| Strengthened evaluation | [SWE-Bench Verified ABS](https://huggingface.co/datasets/OpenAgentLab/SWE-Bench_Verified_ABS), executed with a Docker-capable GitHub Actions runner |
| Original runner outcomes | 153 PASS, 31 provisional FAIL, 14 UNVERIFIED |
| Primary analysis | 153 PASS, 9 provisional issue-aligned FAIL, 36 excluded (162 eligible runs across 61 tasks; 5 positive task IDs) |
| Analysis | Four fixed individual indicators, oriented AUROC, 500 task-cluster bootstrap draws (496 valid under the primary policy) |

Each trajectory is joined to the evaluated patch using sample, task ID and SHA-256 of the submitted patch, not task ID alone. See the [pinned inputs](docs/REPRODUCIBILITY.md), [original runner table](results/2026-11-12/sweabs_full_198_cumulative_v2.csv), [label policy](results/2026-11-12/STEP7_TRIAGE_AND_LABEL_POLICY.md) and [feature coverage](results/2026-11-12/STEP9_COVERAGE_v1.json).

## Main findings

AUROC is the area under the receiver operating characteristic curve. A value of 0.5 represents chance-level ranking; the score direction is fixed in advance of the feature-outcome association analysis.

| Original-trajectory indicator | Primary AUROC | 95% task-cluster bootstrap interval |
| --- | ---: | --- |
| Duplicate terminal-command rate | 0.489 | 0.270–0.706 |
| Explicit terminal-error rate | 0.599 | 0.420–0.790 |
| No recognized verification command | 0.480 | 0.459–0.497 |
| Editor calls after last recognized verification | 0.435 | 0.166–0.757 |

The same duplicate-command indicator produces different estimates when outcome eligibility changes:

| Outcome policy | PASS | Provisional FAIL | Excluded | Duplicate-command AUROC |
| --- | ---: | ---: | ---: | ---: |
| Conservative primary (issue-aligned failures) | 153 | 9 | 36 | 0.489 |
| Exclude invalid-test failures | 153 | 27 | 18 | 0.721 |
| Include all runner failures | 153 | 31 | 14 | 0.708 |
| Hypothetical backend skips as PASS | 162 | 9 | 27 | 0.478 |

Source: [corrected Step 10 results (all four indicators and policies)](results/2026-11-12/STEP10_AUROC_TASK_CLUSTER_v2.json).

These comparisons are descriptive: outcome eligibility and the task mixture change together. The narrow binary-verification interval reflects the observed binary support and many tied scores, not strong evidence of precise generalizable prediction. See the [bootstrap diagnostic](results/2026-12-04/TECHNICAL_VERIFICATION_REPORT_v1.md) and [policy/cohort decomposition](results/2026-12-04/POLICY_COHORT_DECOMPOSITION_REPORT_v1.md).

## Reproduce the main numerical results

With Python 3.11, run from a local checkout:

```bash
git clone https://github.com/Foysal-Munsy/sweabs-free-eval.git
cd sweabs-free-eval
python scripts/step10_analyze_frozen_features.py --check
```

This uses the archived [features](results/2026-11-12/STEP9_TRAJECTORY_FEATURES_v1.csv) and [analysis labels](results/2026-11-12/STEP7_ANALYSIS_LABELS_v1.csv) and checks the corrected AUROC/interval output. It requires only the Python standard library after checkout; it does not download trajectories or rerun Docker tests.

For source-backed feature extraction, additional diagnostics, unit tests and the exact evaluation environment, use the [full reproduction guide](docs/REPRODUCIBILITY.md).

## Repository structure

| Directory | Contents |
| --- | --- |
| [docs/](docs/) | Methodology, indicator specification, reproduction guide and literature comparison |
| [results/](results/) | Versioned runner outcomes, feature tables, statistical outputs and technical evidence |
| [scripts/](scripts/) | Evaluation, trajectory extraction, analysis and audit code |
| [tests/](tests/) | Pipeline and feature-extraction unit tests |
| [literature/](literature/) | Versioned supplemental bibliographies and literature audit links |
| [.github/workflows/](.github/workflows/) | Evaluation and reproducibility workflows |

For additional findings, see the [November supplementary diagnostics](results/2026-11-23/), [December diagnostic reports and replay instructions](results/2026-12-04/) and [eight illustrative qualitative cases](results/2026-11-13/STEP12_QUALITATIVE_CASE_REPORT_v1.md).

## Interpretation and limitations

- The 31 historical runner FAILs were classified as 9 issue-aligned, 4 invalid-test, 2 environment-sensitive and 16 unresolved. The author retrospectively reports making the decisions personally, with AI used for CSV preparation. These are provisional single-author judgments, not independent semantic ground truth. Two reviewers later classified the same cases independently and agreed on 24 of 31; see the [second assessment](results/2026-12-25/). See [author provenance](results/2026-12-04/AUTHOR_ADJUDICATION_PROVENANCE_v1.md) and [adjudication scope](results/2026-12-04/ADJUDICATION_SCOPE_v1.md).
- The primary analysis has only five positive task IDs and two within-task positive-negative pairs. Task dependence, task difficulty, selection of originally successful runs and a single model source limit interpretation and generalization.
- The four indicators are transparent observables, not direct measures of intent, adequate testing or semantic correctness. No trained or externally validated predictor is claimed.
- The original 14 UNVERIFIED outcomes remain unchanged. Some historical raw run archives are not publicly redistributed; a replay of the numerical analysis is not equivalent to independently rerunning all original Docker tests.

See [scientific scope and evidence boundaries](results/2026-11-12/STEP11_SCOPE_LIMITED_CLOSURE_DECISION_v1.md) and [statistical enhancements](results/2026-12-04/PHASE3_STATISTICAL_ENHANCEMENT_REPORT_v1.md). Original experimental inputs and versioned outputs are preserved.
