# Technical verification of trajectory chronology and binary verification AUROC — v1

> For the subsequent author-provenance clarification and scope, see [adjudication note](ADJUDICATION_SCOPE_v1.md). Original scientific outcomes remain unchanged.

## Inputs and provenance

The public frozen research snapshot is [a80b826356ec3545e5436dcb7750030aff2ab606](https://github.com/Foysal-Munsy/sweabs-free-eval/commit/a80b826356ec3545e5436dcb7750030aff2ab606). The original trajectory dataset revision is b5515d1dce40036633293b70477f0633b24593f7. No runner outcomes, labels, features, or statistical results were overwritten.

## Chronology and regression

The frozen definition counts file-editor calls strictly after the final recognized terminal verification call, missing if no such verification exists. The historical extractor compares assistant message indices rather than ordered positions within tool-call arrays. A separate regression/audit implementation compares the pair (message index, tool-call index) and reproduces the original extractor on synthetic fixtures. Stored array order does not establish execution order for concurrent tools.

Python 3.11 with datasets==4.8.5 and huggingface_hub==1.33.0 loaded the pinned train split (296 rows); 198/198 exact originally resolved patch identities matched the frozen ledger. Every one of 9,388 assistant messages in matched trajectories contained exactly one call; zero zero-call and zero multi-call messages, zero affected rows, zero frozen field discrepancies and zero terminal reply chronology anomalies. Seven trajectories had no recognized verification. The regression suite passed three test methods, including nine chronology subcases, a reply ordering case and a regex boundary case. The stored-array-order edge is real for synthetic multi-call inputs but cannot change any archived feature value in this cohort. No amended feature CSV or statistics are needed. Keep the original extractor and evidence immutable; use the separate audit for future regression checks.

The recognition regex and whitespace-normalization definitions remain coarse process proxies; this audit does not validate their semantic adequacy.

## Binary bootstrap

![Bootstrap distribution](VERIFICATION_BOOTSTRAP_DISTRIBUTION_v1.svg)

An exact identity join of 198 labels/features and all 500 archived draw records (including invalid draws) matched at tolerance 1e-12; the point and interval match the corrected v2 at six decimals. The primary policy contains 153 negatives and 9 provisional positives from 5 positive tasks, 61 tasks total. No recognized verification occurs in 6 negatives and 0 positives. There are 0 wins, 1323 ties (96.0784%) and 54 losses over 1377 pairs; oriented AUROC 0.4803921568627451. Binary-score AUROC equals 0.5 + 0.5*(positive absence proportion − negative absence proportion). All observed positives have score 0; valid empirical resamples therefore cannot exceed 0.5.

| PRNG (seed 20261112) | Valid/requested | Invalid | 95% percentile interval |
| --- | ---: | ---: | --- |
| Corrected LCG high-bit scaling | 496/500 | 4 | 0.459215–0.496795 |
| Xorshift32 high-bit scaling | 9958/10000 | 42 | 0.458861–0.496795 |

The second calculation is a separately specified sensitivity check, not exact reproduction of the earlier alternate 10000-draw result (9940 valid; historical exact seed/sampling not established). Whole task clusters are sampled with replacement; invalid one-class draws excluded. The plot shows proportions of valid draws. Independent clean CI ran Node 22 byte-for-byte check of JSON and SVG, parsed SVG XML, ran frozen Python Step 10 --check and confirmed unchanged tracked public checkout. The narrower interval is conditional on empirical support and nearly constant score, not proof of nominal coverage, semantic precision, or absence of all bugs.

## Reproduction

From the public checkout at the pinned commit, install the above Python packages, then:
```bash
python /path/to/trace_chronology_audit_v1.py --repo . --self-test
python /path/to/trace_chronology_audit_v1.py --repo . --output /tmp/chronology.json
node /path/to/verification_bootstrap_diagnostic_v1.cjs . /path/to/output --check
python scripts/step10_analyze_frozen_features.py --check
```
The output directory for the Node check must contain the versioned JSON and SVG. Remove --check to regenerate those files. Raw trace text is not exported.

These are technical checks conditional on the pinned source and documentary runner policies. They do not create new gold labels or stronger-test evaluations, and do not establish external predictive validation.
