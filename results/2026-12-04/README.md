# Supplementary documentary evidence and reproducibility — 2026-12-04

Frozen research source: [a80b826356ec3545e5436dcb7750030aff2ab606](https://github.com/Foysal-Munsy/sweabs-free-eval/commit/a80b826356ec3545e5436dcb7750030aff2ab606). The present extension is post-hoc and does not change any original run, label, or feature.

- [Chronology and binary bootstrap checks](TECHNICAL_VERIFICATION_REPORT_v1.md) — 198 exact pinned trajectories, 9,388 one-call assistant messages, no observed ordering discrepancy; 500 historical bootstrap draws reproduced.
- [Versioned sensitivity median correction](SENSITIVITY_MEDIAN_CORRECTION_REPORT_v2.md) — 764 hypothetical scenarios matched; conventional even-sample medians corrected, historical seed 7919 alternate result reproduced. This supersedes the earlier unknown-alternate-seed caveat.
- [Task heterogeneity](TASK_HETEROGENEITY_REPORT_v1.md) and [policy/cohort decomposition](POLICY_COHORT_DECOMPOSITION_REPORT_v1.md).
- [Statistical enhancement](PHASE3_STATISTICAL_ENHANCEMENT_REPORT_v1.md) and [richer-metric feasibility](RICHER_METRIC_FEASIBILITY_REPORT_v2.md) — few independent positive tasks, no multivariable model justified, AP and tie-aware selection budgets, standard-outcome extension separate from strengthened outcomes, no validated external predictor.
- [Original raw-case audit](PHASE4_RAW_CASE_AUDIT_REPORT_v2.md) — restricted historical archives verified; 31 identities, 51 named failures; no independent human adjudication or original Docker reproduction.

The historical November supplement remains part of the immutable source snapshot. The author retrospectively reports having personally assessed and classified all 31 cases, with AI used for CSV preparation. See [provenance](AUTHOR_ADJUDICATION_PROVENANCE_v1.md), [versioned ledger](STEP6_FAIL_REVIEW_31_AUTHOR_CONFIRMED_v2.csv) and [single-author scope](ADJUDICATION_SCOPE_v1.md). At the date of this historical report no independent human gold labels or inter-rater or temporal reliability estimate existed. The [later reviewer assessment](../2026-12-25/) reports inter-rater agreement; semantic ground truth and temporal reliability are not established. The source data/patch SHA and raw-log digests support provenance; restricted raw archives are not publicly redistributed. All corrected/new data are versioned separately.

## Replay

From a directory containing a clean checkout of frozen research and this supplement, set R to the absolute frozen checkout path and S to the absolute directory containing this README. Use Python 3.11, Node 22, datasets==4.8.5 and huggingface_hub==1.33.0 for source-dependent checks. No raw log or dataset content is uploaded by these commands. Run:

```bash
python -m pip install datasets==4.8.5 huggingface_hub==1.33.0
python "$S/trace_chronology_audit_v1.py" --repo "$R" --self-test
python "$S/trace_chronology_audit_v1.py" --repo "$R" --output /tmp/chronology.json
node "$S/verification_bootstrap_diagnostic_v1.cjs" "$R" "$S" --check
node "$S/sensitivity_median_correction_v2.cjs" "$R" "$S/SENSITIVITY_MEDIAN_CORRECTION_v2.json" --check
node "$S/task_heterogeneity_audit_v1.cjs" "$R" "$S/TASK_HETEROGENEITY_v1.json" --check
node "$S/policy_cohort_decomposition_v1.cjs" "$R" "$S/POLICY_COHORT_DECOMPOSITION_v1.json" --check
node "$S/phase3_statistical_audit_v1.cjs" "$R" "$S/PHASE3_STATISTICAL_AUDIT_v1.json" --check
python "$S/phase3_independent_check_v2.py" "$R" "$S/PHASE3_STATISTICAL_AUDIT_v1.json"
python "$S/standard_outcome_extension_v1.py" "$R" /tmp/standard_outcome.json
git -C "$R" diff --exit-code
```

The raw-case audit requires the two restricted original archives and exact frozen Step 6 CSV; see [audit instructions](PHASE4_RAW_CASE_AUDIT_REPORT_v2.md). Availability of a registered external data artifact is not equivalent to reproducing its methods or a compatible empirical comparison. The literature inventory script is optional and expects a sibling checkout named research. See the [richer metric report](RICHER_METRIC_FEASIBILITY_REPORT_v2.md). For full study methods see [reproducibility guide](../../docs/REPRODUCIBILITY.md). Results remain exploratory and label-policy sensitive.
