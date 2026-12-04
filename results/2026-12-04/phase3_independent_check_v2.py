import csv,json,math,collections
from pathlib import Path
import sys
root=Path(sys.argv[1])/"results/2026-11-12"
def read(p):
    with (root/p).open(newline="") as f:return list(csv.DictReader(f))
def key(r):return r["sample"],r["instance_id"],r["patch_sha256"]
labs=read("STEP7_ANALYSIS_LABELS_v1.csv")
f={key(r):r for r in read("STEP9_TRAJECTORY_FEATURES_v1.csv")}
out=json.loads(Path(sys.argv[2]).read_text())
checks=0
for policy,v in out["policies"].items():
    for k,d in [("duplicate_terminal_rate",1),("terminal_error_rate",1),("any_verification",-1),("editor_after_last_verification",1)]:
        a=[(d*float(f[key(r)][k]),int(r[policy]),r["instance_id"]) for r in labs if r[policy] in ("0","1") and f[key(r)][k]!=""]
        p=sum(y for s,y,t in a)
        # Direct threshold formula independent of cumulative implementation.
        ap=sum(sum(y for s,y,t in a if s==c)/p*sum(y for s,y,t in a if s>=c)/sum(s>=c for s,y,t in a) for c in set(s for s,y,t in a))
        b=v["indicators"][k]
        assert math.isclose(ap,b["ap"],abs_tol=1e-14)
        pairs=[(s,z) for s,y,t in a if y for z,h,u in a if not h and u==t]
        assert len(pairs)==b["within"]["pairs"]
        assert sum(s>z for s,z in pairs)==b["within"]["wins"]
        assert sum(s==z for s,z in pairs)==b["within"]["ties"]
        for budget in b["budgets"]:
            cutoff=sorted((s for s,y,t in a),reverse=True)[budget["k"]-1]
            above=[y for s,y,t in a if s>cutoff]
            at=[y for s,y,t in a if s==cutoff]
            take=budget["k"]-len(above)
            expected=sum(above)+take*sum(at)/len(at)
            assert math.isclose(expected,budget["expected_tp"],abs_tol=1e-14)
            assert sum(above)+max(0,take-at.count(0))==budget["min_tp"]
            assert sum(above)+min(take,at.count(1))==budget["max_tp"]
            checks+=1
        checks+=2
print(f"{checks} independent AP, within-task and budget checks passed.")
