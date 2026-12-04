# Task heterogeneity and influence diagnostics — v1

> For the subsequent author-provenance clarification and scope, see [adjudication note](ADJUDICATION_SCOPE_v1.md). Original scientific outcomes remain unchanged.

## Scope and sources

Post-hoc descriptive analysis from the [frozen public research snapshot](https://github.com/Foysal-Munsy/sweabs-free-eval/commit/a80b826356ec3545e5436dcb7750030aff2ab606): Step 7 exact labels, Step 9 exact trajectory features, Step 11 exploratory robustness JSON and the November 23 positive-task supplement. The 198 label/feature joins use (sample, instance_id, patch_sha256); original outcome, feature and statistical artifacts are unchanged. The primary target remains documentary-supported provisional stronger-test failure, not independently adjudicated semantic correctness.

## Task composition and observed feature distributions

Primary eligibility: 162 runs, 153 negatives and 9 provisional positives in 61 tasks. Four tasks have exclusively positive eligible runs, 56 exclusively negative eligible runs and one mixed task. Five positive tasks supply 11 eligible observations in three repository families (Django, Matplotlib, SymPy). Two tasks (Django-14311 and SymPy-15599) account for six of nine positives. All nine positive runs contain at least one recognized verification command.

| Task | Positive / negative / excluded source runs | Duplicate rate, positive | Error rate, positive | Recognized verification calls, positive | Editor calls after verification, positive |
| --- | --- | --- | --- | --- | --- |
| django__django-11999 | 1 / 2 / 0 | 0.143 | 0.107 | 2 | 0 |
| django__django-14311 | 3 / 0 / 0 | 0.022–0.160 | 0.174–0.348 | 3–13 | 0–1 |
| django__django-14999 | 1 / 0 / 2 | 0.159 | 0.273 | 3 | 0 |
| matplotlib__matplotlib-25775 | 1 / 0 / 0 | 0.184 | 0.286 | 8 | 0 |
| sympy__sympy-15599 | 3 / 0 / 0 | 0.167–0.286 | 0.143–0.238 | 1–2 | 3–9 |

Excluded source runs are not negatives. Counts refer to the 198-run frozen cohort, not all original trajectories. All 11 archived run observations and five archived positive-task summaries were matched to the exact label/feature inputs. The machine-readable companion includes per-run patch hashes, all indicator values, and separate positive/negative distributions. The sole mixed task, django__django-11999, has two PASS observations with duplicate rates 0.173913 and 0.081081; the FAIL rate 0.142857 lies between them. Its error rate 0.107143 lies between PASS values 0.086957 and 0.162162. All three runs contain recognized verification; the PASS runs have 4 and 2 post-verification editor calls versus 0 for the provisional FAIL.

## Robustness under different descriptive comparisons

The run-level analysis compares all eligible positive/negative pairs with ties worth half. Task-macro averages scores within concordant tasks, excludes the sole discordant task, and uses four positive and 56 negative tasks. Within-project retains cross-task pairs from the same repository prefix (three projects with both classes), weighting by pairs, not equally by projects. Leave-one-positive-task-out removes the entire task including any negative runs; it is an influence diagnostic, not held-out predictive validation. Missing indicator values are excluded per indicator and method. The editor-after-verification feature has six missing negative values.

| Oriented indicator | Run-level AUROC | Task-macro | Within-project | Leave-one-positive-task-out min–max |
| --- | ---: | ---: | ---: | ---: |
| Duplicate terminal rate | 0.489470 | 0.522321 | 0.390215 | 0.382353–0.619826 |
| Explicit terminal error rate | 0.598765 | 0.718750 | 0.616945 | 0.563181–0.643791 |
| No recognized verification | 0.480392 | 0.464286 | 0.478520 | 0.480132–0.480392 |
| Editor calls after final verification | 0.434996 | 0.299107 | 0.286783 | 0.223923–0.518707 |

52 archived primary robustness scalar fields match at their stored precision. All five omitted-task results per indicator are recorded separately. Duplicate-rate AUROC is lowest after excluding SymPy-15599 (0.382353), highest after excluding Django-14311 (0.619826). Editor-after-verification likewise has the lowest value after excluding SymPy-15599. Error-rate AUROC remains above 0.5 in these five leave-one-task diagnostics but the primary bootstrap interval includes 0.5; this is not evidence of stable prediction.

## Within-task support

There are just 2 same-task positive/negative pairs of 1,377 total for the three complete indicators (0.1452%); for editor-after-verification, 2 of 1,323 (0.1512%). The other pairs compare different tasks. The same-task AUROCs are descriptive only: duplicate rate 0.5 (one win/one loss), error rate 0.5 (one win/one loss), no verification 0.5 (two ties), post-verification edits 0 (two losses). Both comparisons share a single positive observation from a single task. They cannot support general conclusions about within-task discrimination. Within-project AUROC is not within-task AUROC. Task-macro excludes mixed labels and therefore changes the estimand, and leave-one-task-out changes sample composition; neither identifies a causal effect nor resolves confounding. The positive evidence is concentrated in very few tasks and projects.

## Reproduction

From a checkout at the source commit, using Node.js (no third-party dependencies) and Python:
```bash
node task_heterogeneity_audit_v1.cjs /path/to/pinned/public/checkout TASK_HETEROGENEITY_v1.json --check
python /path/to/pinned/public/checkout/scripts/step11_robustness.py --check
```
Remove --check from the Node command to regenerate the new JSON. New same-task pair counts are a descriptive extension; original results are not replaced. No semantic labels, models, new tests, confidence intervals or independent human adjudication are generated.
