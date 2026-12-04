#!/usr/bin/env python3
"""Audit pinned original traces without modifying any frozen artifact.
Run from the public checkout: python /path/to/trace_chronology_audit_v1.py --repo . --output /tmp/chronology.json
Use --self-test for synthetic regression checks without downloading data.
"""
import argparse
import collections
import csv
import hashlib
import json
import pathlib
import sys
import unittest

def chronological(messages, verify):
    cardinalities = collections.Counter()
    calls = []
    outputs = collections.defaultdict(list)
    for mi, message in enumerate(messages):
        if message.get("role") == "assistant":
            raw = message.get("tool_calls")
            raw = [] if raw is None else raw
            if not isinstance(raw, list):
                raise ValueError("malformed tool_calls")
            cardinalities[len(raw)] += 1
            for ci, tool in enumerate(raw):
                fn = tool["function"]
                name = fn["name"]
                if not isinstance(name, str):
                    raise ValueError("invalid tool name")
                command = " ".join(fn["arguments"]["command"].split()) if name == "terminal" else ""
                calls.append((mi, ci, name, tool.get("id"), command))
        elif message.get("role") == "tool":
            outputs[message.get("tool_call_id")].append(mi)
    tests = [c for c in calls if c[2] == "terminal" and verify.search(c[4])]
    editors = [c for c in calls if c[2] == "file_editor"]
    last = tests[-1] if tests else None
    ordered = sum(c[:2] > last[:2] for c in editors) if last else ""
    legacy = sum(c[0] > last[0] for c in editors) if last else ""
    terminals = [c for c in calls if c[2] == "terminal"]
    ids = collections.Counter(c[3] for c in calls if isinstance(c[3], str) and c[3])
    chronology_errors = sum(
        not isinstance(c[3], str) or not c[3] or ids[c[3]] != 1
        or len(outputs.get(c[3], [])) != 1
        or outputs[c[3]][0] <= c[0] for c in terminals
    )
    commands = [c[4] for c in terminals]
    return {"cardinalities": dict(cardinalities), "ordered": ordered, "legacy": legacy,
            "same_message_after_final": ordered - legacy if last else 0,
            "tool_calls_total": len(calls), "terminal_calls": len(terminals),
            "editor_calls": len(editors), "verification_commands": len(tests),
            "any_verification": int(bool(tests)),
            "duplicate_terminal_commands": len(commands)-len(set(commands)),
            "immediate_duplicate_terminal_commands": sum(a == b for a,b in zip(commands,commands[1:])),
            "terminal_reply_chronology_errors": chronology_errors}

def regression(old):
    def call(name, ident, command=""):
        return {"id": ident, "function":{"name":name,"arguments":{"command":command} if name=="terminal" else {}}}
    def msg(*calls): return {"role":"assistant","tool_calls":list(calls)}
    def obs(ident): return {"role":"tool","tool_call_id":ident,"content":"{'exit_code': 0}"}
    t=call("terminal","t","pytest -q")
    t2=call("terminal","t2","./tests/runtests.py app")
    e=call("file_editor","e")
    class Regression(unittest.TestCase):
        def test_cases(self):
            cases=[
                ("separate",[msg(t),obs("t"),msg(e)],1,1),
                ("same_after",[msg(t,e),obs("t")],0,1),
                ("same_before",[msg(e,t),obs("t")],0,0),
                ("no_recognized",[msg(call("terminal","x","python check.py"),e),obs("x")],"",""),
                ("no_calls",[msg()],"",""),
                ("last_of_two",[msg(t,e,t2),obs("t"),obs("t2")],0,0),
                ("last_of_two_then_edit",[msg(t,t2,e),obs("t"),obs("t2")],0,1),
                ("verification_no_editor",[msg(t),obs("t")],0,0),
                ("offsetting_cardinality",[msg(),msg(t,e),obs("t")],0,1),
            ]
            for name,messages,legacy,ordered in cases:
                with self.subTest(name=name):
                    a=chronological(messages,old.VERIFY)
                    self.assertEqual(old.extract({"messages":messages})["editor_after_last_verification"],legacy)
                    self.assertEqual(a["legacy"],legacy)
                    self.assertEqual(a["ordered"],ordered)
        def test_out_of_order_reply(self):
            self.assertEqual(chronological([obs("t"),msg(t)],old.VERIFY)["terminal_reply_chronology_errors"],1)
        def test_regex_boundary(self):
            self.assertIsNotNone(old.VERIFY.search("./tests/runtests.py app"))
            self.assertIsNone(old.VERIFY.search("python check.py"))
    result=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(Regression))
    if not result.wasSuccessful(): raise SystemExit(1)

def audit(root,old,output):
    def read(p):
        with p.open(newline="",encoding="utf8") as f:return list(csv.DictReader(f))
    def key(r):
        return (str(r["sample"]),r["instance_id"],r["patch_sha256"])
    directory=root/"results/2026-11-12"
    labels=read(directory/"STEP7_ANALYSIS_LABELS_v1.csv")
    features=read(directory/"STEP9_TRAJECTORY_FEATURES_v1.csv")
    frozen={key(r):r for r in features}
    wanted={key(r) for r in labels}
    if len(labels)!=198 or len(features)!=198 or len(wanted)!=198 or set(frozen)!=wanted:
        raise ValueError("bad frozen identity join")
    if any(r["trace_source_revision"]!=old.REVISION for r in features):
        raise ValueError("bad frozen revision")
    seen=set(); total=0; mismatched=[]; cardinality=collections.Counter(); records=[]; discrepancies=[]
    for row in old.source_rows():
        total+=1
        if row.get("resolved") is not True:continue
        k=(str(row["sample"]),row["instance_id"],hashlib.sha256(row["patch"].encode("utf8")).hexdigest())
        if k not in wanted:
            if any(x[:2]==k[:2] for x in wanted): mismatched.append(k)
            continue
        if k in seen: raise ValueError("duplicate exact identity")
        seen.add(k)
        legacy=old.extract(dict(row))
        a=chronological(row["messages"],old.VERIFY)
        cardinality.update(a["cardinalities"])
        for field,value in legacy.items():
            if str(value)!=frozen[k][field]:
                discrepancies.append({"identity":k,"field":field,"frozen":frozen[k][field],"recomputed":value})
        for field in ("tool_calls_total","terminal_calls","editor_calls","verification_commands","any_verification","duplicate_terminal_commands","immediate_duplicate_terminal_commands"):
            if a[field]!=legacy[field]:raise ValueError("independent recount mismatch: "+field)
        if a["legacy"]!=legacy["editor_after_last_verification"]:raise ValueError("legacy chronology mismatch")
        records.append({"sample":k[0],"instance_id":k[1],"patch_sha256":k[2],**a})
    if seen!=wanted or mismatched:raise ValueError(f"exact matched {len(seen)}/198; same-task mismatches {len(mismatched)}")
    changed=[r for r in records if r["ordered"]!=r["legacy"]]
    error_chronology=[r for r in records if r["terminal_reply_chronology_errors"]]
    result={"dataset":old.DATASET,"revision":old.REVISION,"dataset_rows_seen":total,"matched_exact_runs":len(seen),
            "assistant_tool_call_cardinality":dict(sorted(cardinality.items())),
            "runs_with_zero_call_messages":sum(r["cardinalities"].get(0,0)>0 for r in records),
            "runs_with_multiple_call_messages":sum(any(k>1 for k in r["cardinalities"]) for r in records),
            "no_recognized_verification":sum(not r["any_verification"] for r in records),
            "frozen_field_discrepancies":discrepancies,"changed_order_counts":changed,
            "terminal_reply_chronology_anomalies":error_chronology,"per_run":records,
            "note":"Stored tool-call array order is not proof of actual execution order for parallel calls. Counts are proxies."}
    output.parent.mkdir(parents=True,exist_ok=True)
    output.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n",encoding="utf8")
    print(json.dumps({k:v for k,v in result.items() if k!="per_run"},sort_keys=True))
    if discrepancies or error_chronology or changed:
        raise SystemExit("Review versioned correction and impact before accepting audit")
def main():
    p=argparse.ArgumentParser()
    p.add_argument("--repo",type=pathlib.Path,default=pathlib.Path("."))
    p.add_argument("--output",type=pathlib.Path,default=pathlib.Path("chronology.json"))
    p.add_argument("--self-test",action="store_true")
    args=p.parse_args()
    root=args.repo.resolve()
    sys.path.insert(0,str(root/"scripts"))
    import step9_extract_trajectory_features as old
    regression(old)
    if not args.self_test:audit(root,old,args.output)
if __name__=="__main__":main()
