#!/usr/bin/env python3
"""Majority of three human labels per case: original author, reviewer 1, reviewer 2.
Usage: python majority_label_v1.py R1.csv R2.csv CASE_ROSTER.csv REPO OUT.json
A case with three different labels would be reported as no_majority. Post-hoc sensitivity only;
the original labels are read, never changed."""
import json, sys
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import reviewer_agreement_v1 as a

f1, f2, roster, repo, out = sys.argv[1:]
_, ident = a.roster_ids(roster)
s10 = a.load_step10(repo)
author = {s10.identity(r): r["step6_review_status"] for r in s10.read(s10.LABELS)}
l1, l2 = ({r["blind_id"]: r["category"] for r in a.read(f)} for f in (f1, f2))
cases = {}
for b in a.IDS:
    votes = [author[ident[b]], l1[b], l2[b]]
    top, n = Counter(votes).most_common(1)[0]
    cases[b] = {"author": votes[0], "R1": votes[1], "R2": votes[2], "majority": top if n > 1 else "no_majority", "votes": n}
valid = {b for b in a.IDS if cases[b]["majority"] == "valid_failure"}
res = {"status": "post-hoc sensitivity; the author was not blinded", "counts": Counter(c["majority"] for c in cases.values()),
       "unanimous": sum(c["votes"] == 3 for c in cases.values()), "same_positives_as_R2": valid == {b for b in a.IDS if l2[b] == "valid_failure"},
       "scores": a.score(s10, {ident[b] for b in valid}), "cases": cases}
Path(out).write_text(json.dumps(res, indent=2) + "\n")
print({k: res[k] for k in ("counts", "unanimous", "same_positives_as_R2")})
print({k: (v["auroc"], v["ci95"]) for k, v in res["scores"]["auroc"].items()}, res["scores"]["positives"], res["scores"]["positive_tasks"])
print({b: cases[b] for b in ("B06", "B09", "B10", "B19", "B27", "B28", "B29")})
