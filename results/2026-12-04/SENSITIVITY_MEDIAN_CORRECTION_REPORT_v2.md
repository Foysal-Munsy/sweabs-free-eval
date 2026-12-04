# Hypothetical outcome-eligibility sensitivity — median summary correction v2

> For the subsequent author-provenance clarification and scope, see [adjudication note](ADJUDICATION_SCOPE_v1.md). Original scientific outcomes remain unchanged.

## Scope and provenance

This versioned correction uses the [frozen research snapshot](https://github.com/Foysal-Munsy/sweabs-free-eval/commit/a80b826356ec3545e5436dcb7750030aff2ab606), specifically the Step 7 label CSV, Step 9 feature CSV, November 23 scenario CSV and diagnostic JSON. Original labels, feature values, runner outcomes and scenario records remain unchanged. The primary duplicate-terminal-rate AUROC is 0.48946986201888165 (9 provisional positive runs and 153 negatives). The 16 unresolved runner FAIL observations span eight tasks; they are not accepted positives.

The exhaustive check generates each unordered combination of two or three unresolved runs (120 + 560) or of two or three unresolved task families (28 + 56, adding all unresolved runs in each chosen family). Every scenario preserves the original primary negatives and positives and adds only the selected unresolved observations hypothetically. Scores are unchanged; pairwise AUROC uses 1 for a positive score above a negative, 0.5 for ties, 0 otherwise. The new script verifies all 198 exact label/feature identities and 764 unique scenario identities, added-row counts and AUROCs. Maximum numerical discrepancy from archived individual estimates: 0. All minima and maxima reproduced.

## Corrected summary

The original JSON's field named median used the upper-middle ordered observation in even-sized scenario sets; the original narrative called it the middle scenario. This correction uses the conventional arithmetic mean of the two middle values. The archived upper-middle values remain available in the v2 JSON.

| Toggle scope | Scenarios | Added runs | Minimum | Archived upper-middle | Conventional median | Maximum |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Two runs | 120 | 2 | 0.478313 | 0.555853 | 0.555704 | 0.582294 |
| Three runs | 560 | 3 | 0.497277 | 0.576797 | 0.576797 | 0.617102 |
| Two task families | 28 | 2–6 | 0.514161 | 0.589869 | 0.589636 | 0.649627 |
| Three task families | 56 | 4–8 | 0.544351 | 0.621786 | 0.621117 | 0.682238 |

Three of four median summaries change, by at most 0.000669157; no individual estimate, scenario membership, range or primary result changes. At three decimals the three-task-family median becomes 0.621 instead of 0.622. The broad interpretation remains unchanged. These scenarios are not independent probability draws, confidence intervals, or evidence that disputed tests are valid. Their composition varies, so the range is not a causal effect of adjudication. An actual temporal or inter-rater reliability assessment needs independent, documented review and remains unavailable.

## Reproduction

Run Node.js (no third-party packages):
```bash
node sensitivity_median_correction_v2.cjs /path/to/pinned/public/checkout SENSITIVITY_MEDIAN_CORRECTION_v2.json --check
```
The script also checks median regression examples (odd, even, repeated, singleton) and all archived scenario coverage. Remove --check to regenerate the separate JSON.

## Related binary bootstrap provenance clarification

The archived November 23 response report explicitly gives xorshift32 seed 7919. A targeted replay used that seed, sorted task IDs, unsigned 32-bit state and high-bit index scaling. It reproduces all eight archived summary checks (valid/invalid counts, both CI endpoints, median, minimum, maximum, exact-half count and all eight histogram bins). 9940 of 10000 draws are valid, 60 invalid; percentile interval 0.4588607594936709–0.49683544303797467. This complements the separately seeded December 4 sensitivity check (seed 20261112); neither is a change to the original 500-draw result. The historical per-draw alternate sequence was not archived, so summary reproduction does not establish individual draw identity or nominal coverage.
