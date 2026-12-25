#!/usr/bin/env python3
"""Reviewer agreement and sensitivity analysis (standard library only).

python reviewer_agreement_v1.py R1.csv R2.csv ROSTER.csv PUBLIC_REPO OUT.json

Reads reviewer files; never writes to them or to any frozen label. Nothing here is
a new label. PASS runs are always 0; a policy decides which FAIL runs count as 1,
all other FAIL runs are excluded, as in the frozen primary policy.
"""
import csv, hashlib, importlib.util, json, random, sys
from collections import Counter, defaultdict
from pathlib import Path

CATS = ["valid_failure", "invalid_test", "environment_sensitive", "unresolved"]
IDS = [f"B{i:02d}" for i in range(1, 32)]


def read(p):
    with open(p, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def kappa(pairs):
    n = len(pairs)
    if not n:
        return None
    po = sum(a == b for a, b in pairs) / n
    ca, cb = Counter(a for a, _ in pairs), Counter(b for _, b in pairs)
    pe = sum(ca[c] * cb[c] for c in CATS) / n ** 2
    return None if pe == 1 else (po - pe) / (1 - pe)


def load_step10(repo):
    p = Path(repo) / "scripts/step10_analyze_frozen_features.py"
    spec = importlib.util.spec_from_file_location("step10", p)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def score(s10, positive):
    labs, feats = s10.read(s10.LABELS), {s10.identity(r): r for r in s10.read(s10.FEATURES)}
    sel = [(r, 0) for r in labs if r["raw_outcome_v2"] == "PASS"]
    pos = [(r, 1) for r in labs if s10.identity(r) in positive]
    assert len(sel) == 153 and len(pos) == len(positive)
    assert all(r["raw_outcome_v2"] == "FAIL" for r, _ in pos)
    # keep the frozen file order so the bootstrap stream matches Step 10
    keep = {s10.identity(r): y for r, y in sel + pos}
    out = {"positives": len(pos), "positive_tasks": len({r["instance_id"] for r, _ in pos}), "auroc": {}}
    for key, d in s10.PREDICTORS:
        rows = [(d * float(feats[s10.identity(r)][key]), keep[s10.identity(r)], r["instance_id"])
                for r in labs if s10.identity(r) in keep and feats[s10.identity(r)].get(key)]
        a = s10.roc_auc(rows)
        b = s10.bootstrap(rows) if a is not None else {"ci95": None, "valid_bootstraps": 0}
        out["auroc"][key] = {"n": len(rows), "auroc": None if a is None else round(a, 6), **b}
    return out


def roster_ids(path):
    ros = {r["blind_id"]: r for r in read(path)}
    assert sorted(ros) == IDS
    return ros, {b: (r["sample"], r["task_id"], r["model_patch_sha256"]) for b, r in ros.items()}


def frozen_positive(s10):
    return {s10.identity(r) for r in s10.read(s10.LABELS) if r["primary_y"] == "1"}


def check_frozen(s10, res):
    ref = json.loads(s10.OUT.read_text())["targets"]["primary_y"]["features"]
    for k, v in res["auroc"].items():
        assert v["auroc"] == ref[k]["oriented_auroc"] and v["ci95"] == ref[k]["ci95_task_cluster"], k


def agreement(f1, f2, roster, repo, out):
    ros, ident = roster_ids(roster)
    rev, problems = {}, []
    for name, f in (("R1", f1), ("R2", f2)):
        rows = read(f)
        ids = [r["blind_id"].strip() for r in rows]
        if sorted(ids) != IDS:
            sys.exit(f"{name}: case IDs are not exactly B01-B31")
        rev[name] = {r["blind_id"].strip(): r for r in rows}
        for b, r in rev[name].items():
            if r["category"].strip() not in CATS:
                problems.append(f"{name} {b}: category {r['category']!r} outside protocol; not paired")
            for c in ("rationale", "source_references", "confidence", "independent_attestation",
                      "prior_label_exposure", "evidence_access"):
                if not (r.get(c) or "").strip():
                    problems.append(f"{name} {b}: blank {c}")
    lab = {n: {b: r["category"].strip() for b, r in d.items()} for n, d in rev.items()}
    paired = [b for b in IDS if lab["R1"][b] in CATS and lab["R2"][b] in CATS]
    pairs = [(lab["R1"][b], lab["R2"][b]) for b in paired]
    dis = [b for b in paired if lab["R1"][b] != lab["R2"][b]]
    groups = defaultdict(list)
    for b, p in zip(paired, pairs):
        groups[ros[b]["task_id"]].append(p)
    rng, keys, boot, undef = random.Random(20261225), sorted(groups), [], 0
    for _ in range(5000):
        k = kappa([p for t in rng.choices(keys, k=len(keys)) for p in groups[t]])
        if k is None:
            undef += 1
        else:
            boot.append(k)
    boot.sort()
    s10 = load_step10(repo)
    k = kappa(pairs)
    pos = {n: {ident[b] for b in IDS if lab[n][b] == "valid_failure"} for n in lab}
    author = {}
    labs = {s10.identity(r): r["step6_review_status"] for r in s10.read(s10.LABELS)}
    for n in lab:
        author[n] = {"agree": sum(labs[ident[b]] == lab[n][b] for b in paired),
                     "kappa": kappa([(labs[ident[b]], lab[n][b]) for b in paired])}
    frozen = score(s10, frozen_positive(s10))
    check_frozen(s10, frozen)
    res = {"inputs_sha256": {"R1": sha(f1), "R2": sha(f2), "roster": sha(roster)},
           "problems": problems, "n_paired": len(paired), "agree": len(paired) - len(dis),
           "raw_agreement": (len(paired) - len(dis)) / len(paired), "kappa": k,
           "kappa_task_cluster_bootstrap": {"ci95": [s10.quantile(boot, .025), s10.quantile(boot, .975)],
                                            "tasks": len(keys), "undefined_draws": undef,
                                            "caution": "few task clusters; approximate"},
           "confusion_R1_rows_R2_cols": {a: {b: pairs.count((a, b)) for b in CATS} for a in CATS},
           "marginals": {n: Counter(lab[n].values()) for n in lab},
           "disagreements": {b: {"R1": lab["R1"][b], "R2": lab["R2"][b]} for b in dis},
           "versus_original_author_label": author,
           "sensitivity": {"frozen_primary": frozen,
                           "R1_valid": score(s10, pos["R1"]), "R2_valid": score(s10, pos["R2"]),
                           "both_valid": score(s10, pos["R1"] & pos["R2"]),
                           "either_valid": score(s10, pos["R1"] | pos["R2"])}}
    Path(out).write_text(json.dumps(res, indent=2) + "\n")
    print(json.dumps({x: res[x] for x in ("agree", "n_paired", "kappa", "problems")}, indent=2))


if __name__ == "__main__":
    agreement(*sys.argv[1:])
