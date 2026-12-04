#!/usr/bin/env python3
"""Pinned standard-outcome comparison; never assign strengthened-test labels to unsuccessful runs."""
import argparse,csv,hashlib,json,sys,collections,statistics
from pathlib import Path
ap=argparse.ArgumentParser()
ap.add_argument("repo",type=Path)
ap.add_argument("output",type=Path)
a=ap.parse_args()
sys.path.insert(0,str(a.repo.resolve()/"scripts"))
import step9_extract_trajectory_features as old
def read(n):
    with (a.repo/"results/2026-11-12"/n).open(newline="") as f:return list(csv.DictReader(f))
def key(r):return str(r["sample"]),r["instance_id"],r["patch_sha256"]
frozen={key(r):r for r in read("STEP9_TRAJECTORY_FEATURES_v1.csv")}
labels={key(r):r for r in read("STEP7_ANALYSIS_LABELS_v1.csv")}
assert len(frozen)==len(labels)==198 and set(frozen)==set(labels)
rows=[];seen=set();matched=set();errors=[]
for r in old.source_rows():
    assert isinstance(r["resolved"],bool)
    assert isinstance(r["patch"],str)
    k=(str(r["sample"]),r["instance_id"],hashlib.sha256(r["patch"].encode()).hexdigest())
    assert k not in seen
    seen.add(k)
    try: v=old.extract(dict(r))
    except (ValueError,TypeError,KeyError) as e:
        if r["resolved"]:raise
        errors.append({"identity":k,"error_type":type(e).__name__})
        v={}
    if r["resolved"]:
        assert k in frozen
        matched.add(k)
        assert all(str(x)==frozen[k][field] for field,x in v.items())
    rows.append({"sample":k[0],"task":k[1],"patch_sha256":k[2],"standard_resolved":r["resolved"],**v})
assert len(rows)==296 and matched==set(frozen)
assert sum(not r["standard_resolved"] for r in rows)==98
groups={y:[r for r in rows if r["standard_resolved"]==y] for y in (True,False)}
tasks={y:{r["task"] for r in g} for y,g in groups.items()}
overlap=tasks[True]&tasks[False]
primary={r["instance_id"] for r in labels.values() if r["primary_y"] in ("0","1")}
positive={r["instance_id"] for r in labels.values() if r["primary_y"]=="1"}
def describe(g,k):
    v=[float(r[k]) for r in g if r.get(k,"")!=""]
    return {"n":len(v),"missing":len(g)-len(v),"median":statistics.median(v) if v else None,"mean":statistics.mean(v) if v else None}
fields=[("duplicate_terminal_rate",1),("terminal_error_rate",1),("any_verification",-1),("editor_after_last_verification",1)]
def contrast(k,d):
    p=[r for r in groups[False] if r.get(k,"")!=""];n=[r for r in groups[True] if r.get(k,"")!=""]
    w=t=l=0;mt=set()
    for x in p:
        for y in n:
            if x["task"]!=y["task"]:continue
            mt.add(x["task"])
            delta=d*(float(x[k])-float(y[k]))
            if delta>0:w+=1
            elif delta==0:t+=1
            else:l+=1
    return {"pairs":w+t+l,"wins":w,"ties":t,"losses":l,"tasks":len(mt),"auc":(w+t/2)/(w+t+l) if w+t+l else None}
out={"source_revision":old.REVISION,"rows":len(rows),"matched_original_successes":len(matched),"original_unsuccessful":len(groups[False]),"unique_tasks_by_standard_outcome":{str(y):len(t) for y,t in tasks.items()},"mixed_standard_tasks":len(overlap),"unsuccessful_on_mixed_tasks":sum(r["task"] in overlap for r in groups[False]),"unsuccessful_on_primary_tasks":sum(r["task"] in primary for r in groups[False]),"unsuccessful_on_primary_positive_tasks":sum(r["task"] in positive for r in groups[False]),"extraction_errors":errors,"indicators":{k:{"standard_success":describe(groups[True],k),"standard_failure":describe(groups[False],k),"within_task_standard_failure_contrast":contrast(k,d)} for k,d in fields},"note":"Standard outcome only; no strengthened outcome inferred; selection is post-hoc descriptive."}
a.output.write_text(json.dumps(out,indent=2,sort_keys=True)+"\n")
print(json.dumps(out,sort_keys=True))
