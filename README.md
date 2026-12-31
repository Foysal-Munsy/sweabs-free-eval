# Outcome-Definition Sensitivity of Trajectory Indicators in Strengthened Coding Agent Evaluation

**Public replication package | Coding-agent trajectories and strengthened tests**

This study asks whether four simple indicators of coding-agent behavior distinguish strengthened-test passes from failures among runs that passed the original benchmark.

## Main findings

- 198 initially successful Gemini 3 Flash runs across 73 SWE-bench Verified tasks.
- The primary analysis compares 153 strengthened-test passes with nine provisionally issue-aligned failures from five tasks.
- Primary AUROCs range from 0.435 to 0.599. Duplicate-command AUROC is 0.489 under the primary policy and 0.721 when unresolved and environment-sensitive failures are included.
- Two independent reviewers agreed on 24 of 31 runner-failure classifications (Cohen's kappa 0.617).
- Manual detector validation found weighted precision of 85.4% and recall of 23.7%; the detector measures recognized test commands rather than all verification attempts.

These are retrospective, policy-sensitive findings, not a validated semantic-defect predictor.

## Start here

| Topic | Evidence |
| --- | --- |
| Study methods | [Methodology](docs/METHODOLOGY.md) |
| Exact inputs and reproduction | [Reproducibility guide](docs/REPRODUCIBILITY.md) |
| Frozen outcomes and indicators | [Results index](results/) |
| Primary numerical results | [Corrected AUROC output](results/2026-11-12/STEP10_AUROC_TASK_CLUSTER_v2.json) |
| Reviewer assessment | [Second assessment](results/2026-12-25/) |
| Verification detector | [Aggregate validation summary](results/2026-12-24/DETECTOR_VALIDATION_SUMMARY.md) |
| Supplementary statistical checks | [Diagnostics](results/2026-12-04/) |
| Related literature | [Literature](literature/) |

## Outcome policies

| Policy | PASS | FAIL | Excluded | Duplicate-command AUROC |
| --- | ---: | ---: | ---: | ---: |
| Issue-aligned only | 153 | 9 | 36 | 0.489 |
| Exclude invalid tests | 153 | 27 | 18 | 0.721 |
| All runner failures | 153 | 31 | 14 | 0.708 |
| Hypothetical backend skips as passes | 162 | 9 | 27 | 0.478 |

Original runner outcomes: 153 PASS, 31 provisional FAIL, 14 UNVERIFIED. The original labels and four frozen indicator definitions are unchanged. See the [label policy](results/2026-11-12/STEP7_TRIAGE_AND_LABEL_POLICY.md) and [corrected results](results/2026-11-12/STEP10_AUROC_TASK_CLUSTER_v2.json).

## Reproduce the main analysis

Use Python 3.11 from a local checkout:

```bash
git clone https://github.com/Foysal-Munsy/sweabs-free-eval.git
cd sweabs-free-eval
python scripts/step10_analyze_frozen_features.py --check
```

The command uses the archived feature and label CSVs. It does not independently rerun historical Docker tests. The [full reproduction guide](docs/REPRODUCIBILITY.md) describes source-backed checks and their limitations.

## Repository contents

- `docs/`: methodology, reproducibility, protocols and literature evidence.
- `results/`: released data, labels, results and supporting diagnostics.
- `scripts/`, `tests/`, `.github/workflows/`: evaluation, extraction and verification code.
- `literature/`: supplemental bibliographies.

The [frozen research snapshot](https://github.com/Foysal-Munsy/sweabs-free-eval/tree/925a5fe049b79cfefb4efbf5616bc606c1d15e6f) remains available. Historical diagnostics are retained because they support versioned results and reproduction. The original author judgments are provisional; later reviewer agreement is a sensitivity assessment, not semantic ground truth. Task composition, sparse positive tasks and the single model source limit generalization.

For citation metadata see [CITATION.cff](CITATION.cff). The archive covers released materials, not a claim of independent replication of every historical execution.
