# Outcome policy and cohort decomposition — v1

> For the subsequent author-provenance clarification and scope, see [adjudication note](ADJUDICATION_SCOPE_v1.md). Original scientific outcomes remain unchanged.

## Scope and method

This post-hoc descriptive analysis uses the [frozen source commit](https://github.com/Foysal-Munsy/sweabs-free-eval/commit/a80b826356ec3545e5436dcb7750030aff2ab606), Step 7 eligibility labels, Step 9 trajectory features and Step 10 corrected AUROC JSON. The 198 exact run identities (sample, instance_id, patch_sha256) match. No original label or feature is changed. All 16 archived oriented AUROC point estimates and complete-case counts are reproduced at their recorded precision. The four indicators retain their original score orientations. Blank labels are excluded, not negatives; missing features are excluded per indicator.

## Exact cohort comparison

| Policy | Positive runs | Negative runs | Excluded | Eligible tasks | Positive tasks | Mixed tasks |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Primary | 9 | 153 | 36 | 61 | 5 | 1 |
| Noninvalid sensitivity | 27 | 153 | 18 | 67 | 13 | 3 |
| Runner-only sensitivity | 31 | 153 | 14 | 69 | 15 | 3 |
| Hypothetical skipped-as-pass | 9 | 162 | 27 | 64 | 5 | 1 |

The first three policies contain exactly the same 153 observed PASS identities. Every alternative retains the primary 162 eligible rows with unchanged labels. Noninvalid adds 16 unresolved and two environment-sensitive raw FAIL observations, runner-only additionally adds four invalid-test raw FAIL observations. The skipped-as-pass branch adds nine coverage-skipped UNVERIFIED observations as hypothetical negatives, not observed passes.

Of the 18 noninvalid positive additions, two belong to an already-positive task (Django-14999), four belong to two tasks previously eligible only as negatives, and 12 belong to six newly eligible tasks. Thus positive task count increases by eight and total task count by six. The four invalid-test additions span two further newly eligible tasks. The hypothetical negatives span three newly eligible tasks. Exact identities and task sets are available in the companion JSON.

## Pair-weighted decomposition

For disjoint positive strata compared against the same negative group, pooled AUROC equals the sum of each stratum's pairwise ranking credits divided by the sum of valid pair counts (wins count one, ties half). The same identity holds when disjoint negative strata are compared against fixed positives. This is an arithmetic mixture identity, not a causal decomposition. Use feature-specific valid pair counts, particularly for late edits (six primary negatives and one unresolved positive lack recognized verification).

| Oriented indicator | Primary | Noninvalid | Runner-only | Hypothetical skipped-as-pass |
| --- | ---: | ---: | ---: | ---: |
| Duplicate terminal rate | 0.489470 | 0.720528 | 0.708096 | 0.478052 |
| Terminal error rate | 0.598765 | 0.497942 | 0.477124 | 0.587791 |
| No recognized verification | 0.480392 | 0.498911 | 0.496521 | 0.481481 |
| Post-verification edits | 0.434996 | 0.405285 | 0.397506 | 0.448006 |

For duplicate rate, the 16 unresolved positives have AUROC 0.817606 against the same 153 observed negatives, and the two environment-sensitive positives have AUROC 0.983660. Their weighted contributions relative to the primary AUROC are +0.194451 and +0.036607, respectively, summing to +0.231058. The four invalid-test positives have AUROC 0.624183 against the same negatives; adding them to the noninvalid cohort lowers pooled AUROC by 0.012432. The nine hypothetical negatives have pairwise AUROC 0.283951 against the nine primary positives, lowering the primary AUROC by 0.011418 when included. These subgroup point estimates describe ranking in the observed sample; the small environment-sensitive group is especially fragile.

| Indicator | Unresolved vs observed PASS | Environment-sensitive vs observed PASS | Invalid-test vs observed PASS | Primary positives vs hypothetical negatives |
| --- | ---: | ---: | ---: | ---: |
| Duplicate rate | 0.817606 | 0.983660 | 0.624183 | 0.283951 |
| Error rate | 0.427900 | 0.604575 | 0.336601 | 0.401235 |
| No recognized verification | 0.511642 | 0.480392 | 0.480392 | 0.500000 |
| Post-verification edits | 0.369388 | 0.540816 | 0.346939 | 0.660494 |

All four indicators' three pooled alternatives reconstruct exactly from their component pair counts and ranking credits. The original primary 162-run intersection yields unchanged scores and labels across all policies.

## Restricting the task universe

To clarify task composition without claiming causal identification, retain only the 61 task IDs present in the primary analysis while applying each existing policy unchanged. Six additional positives from three of these tasks enter noninvalid/runner-only (two from an already-positive task; four from previously negative-only tasks), and no new negatives enter. The other 12 noninvalid additions are on six tasks outside this universe. No invalid-test or hypothetical skipped-pass addition belongs to the primary task universe.

| Indicator | Primary | Noninvalid on primary task universe | Runner-only on primary task universe | Full noninvalid |
| --- | ---: | ---: | ---: | ---: |
| Duplicate rate | 0.489470 | 0.597386 | 0.597386 | 0.720528 |
| Error rate | 0.598765 | 0.552505 | 0.552505 | 0.497942 |
| No recognized verification | 0.480392 | 0.513725 | 0.513725 | 0.498911 |
| Post-verification edits | 0.434996 | 0.422255 | 0.422255 | 0.405285 |

Restricted noninvalid has 15 positives and 153 negatives (14 and 147 for late edits). Duplicate rate rises by 0.107916 within the original task universe, and by a further 0.123142 when the six new tasks enter. This sequential description depends on the chosen reference universe and order. It is not a decomposition of causal effects; restricting task IDs does not hold positive runs, task weights, or task difficulty fixed. The two additional positives from an already-positive task have duplicate-rate AUROC 0.931373 against all shared negatives; that is not a within-task comparison.

## Interpretation and limitations

The observed AUROC changes are fully explained arithmetically by the different eligible case mixtures, rather than a score change or a label flip on shared rows. This does not establish whether adjudication validity, task difficulty, or other characteristics explain why the added strata have different score distributions. No new semantic labels, formal hypothesis tests, confidence intervals for subgroup effects or externally validated predictors are produced. The task-macro/within-project/influence analysis complements this result but does not remove confounding. The original study conclusions remain bounded and exploratory.

## Reproduction

From the pinned public checkout, run Node.js (no third-party packages):
```bash
node policy_cohort_decomposition_v1.cjs /path/to/pinned/public/checkout POLICY_COHORT_DECOMPOSITION_v1.json --check
```
Remove --check to regenerate the separate JSON. The script verifies exact source identities, membership nesting, archived estimates, pair-credit reconstruction and delta accounting. Original evidence remains unchanged.
