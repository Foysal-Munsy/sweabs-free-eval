# Independent second assessment of the 31 runner failures

Two software engineers independently classified the 31 strengthened-test failures. They declared that they had not seen the original classifications and did not use AI to classify cases. Both also annotated terminal commands for this study's verification-detector check. The original author classifications are unchanged.

| File | Contents |
| --- | --- |
| `REVIEW_FORM_R1.csv`, `REVIEW_FORM_R2.csv` | Each reviewer's submitted classifications and reasons, unedited |
| `CASE_ROSTER_v1.csv` | Links case IDs B01-B31 to task, sample and patch hash |
| `reviewer_agreement_v1.py` | Agreement, Cohen's kappa, task-cluster interval, and AUROC under each reviewer's labels |
| `REVIEWER_AGREEMENT_v1.json` | Output of the script |
| `majority_label_v1.py`, `MAJORITY_LABEL_v1.json` | Majority of the original author label and the two reviewer labels, with the resulting AUROCs |
| `upstream_check_*.py` | Behaviour of unmodified Django and SymPy versions relevant to disputed cases |
| `case_check_*.py` | Behaviour of two submitted patches on disputed cases; the patched project must be supplied as a path |

The reviewers agreed on 24 of 31 cases (Cohen's kappa 0.617, task-cluster interval 0.278-0.928). With each reviewer's valid failures as positives, the duplicate-command AUROC was 0.480 and 0.561, against 0.489 in the primary analysis.

Taking the majority of the three human labels gives 11 valid failures, 16 invalid tests, 2 environment-sensitive and 2 unresolved. Its valid failures are the same 11 cases as reviewer 2's, so the AUROCs are identical. The original author was not blinded, and this is a sensitivity analysis, not a new ground truth.

Run from the repository root with Python 3:

```bash
D=results/2026-12-25
python $D/reviewer_agreement_v1.py $D/REVIEW_FORM_R1.csv $D/REVIEW_FORM_R2.csv $D/CASE_ROSTER_v1.csv . out.json
python $D/majority_label_v1.py $D/REVIEW_FORM_R1.csv $D/REVIEW_FORM_R2.csv $D/CASE_ROSTER_v1.csv . out_majority.json
```

The sensitivity analysis was specified after the primary results. One disputed case (django-14999, sample 1) follows the issue text literally, but Django later reverted the behaviour its test requires ([ticket 33953](https://code.djangoproject.com/ticket/33953)). Agreement between reviewers does not establish that a classification is correct. The upstream checks need the relevant project version supplied as a path.
