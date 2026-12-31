# Manual validation of the verification detector

Post-hoc aggregate summary of the 24 December 2026 validation. The frozen detector, scores and original outcome labels are unchanged.

## Sample and reference

All seven runs with no recognized verification command and 40 of the 191 runs with recognized verification were selected; the latter were chosen by hash order without reference to outcomes. The 47 runs cover 35 tasks and 1,509 terminal calls. Three annotators assessed intended verification attempts regardless of execution success; the majority label served as the reference. The majority rule was adopted during follow-up.

## Reported results

| Measure | Value |
| --- | ---: |
| Unanimous command labels | 1,462 / 1,509 |
| Fleiss' kappa | 0.957 |
| Weighted precision | 85.4% |
| Approximate 95% interval, precision | 73.6–97.2% |
| Weighted recall | 23.7% |
| Approximate 95% interval, recall | 17.4–30.0% |
| Reviewed runs with at least one human-identified verification attempt | 47 / 47 |
| Detector-negative reviewed runs with a human-identified attempt | 7 / 7 |
| Recognized-verification runs with a later human-identified attempt | 18 / 40 |

The weighting reflects the sampling fractions of the two strata; approximate intervals treat runs as clusters. The estimates are conditional on the observed reference labels and sample design, not external validation. The detector misses many reproduction scripts and ad hoc checks. Recognition of a command does not establish verification success. The study retains the frozen indicators rather than fitting a new detector.

This is an aggregate report, not a command-level replay package. See the [frozen indicator specification](../../docs/STEP8_FROZEN_INDICATORS_v1.md) and [feature extraction code](../../scripts/step9_extract_trajectory_features.py).
