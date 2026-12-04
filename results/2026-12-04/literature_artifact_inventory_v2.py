#!/usr/bin/env python3
"""Download official public artifact; verify checksum, inventory without extraction/execution."""
import urllib.request,hashlib,json,tarfile,pathlib,csv,io,collections,re
url="https://zenodo.org/api/records/20789918"
def get(u):
    return urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"SWE-ABS-metadata-audit/1.0"}),timeout=90)
with get(url) as r:meta=json.load(r)
f=next(f for f in meta["files"] if f["key"]=="artifact.tar.gz")
assert f["size"]==280395618 and f["checksum"]=="md5:d7d442aeb712bd5f31351b91ce51b124"
md5=hashlib.md5();sha=hashlib.sha256();size=0
with get(f["links"]["self"]) as r,open("traceprobe.tar.gz","wb") as dest:
    while chunk:=r.read(1024*1024):
        dest.write(chunk);md5.update(chunk);sha.update(chunk);size+=len(chunk)
assert size==f["size"] and "md5:"+md5.hexdigest()==f["checksum"]
names=[];extensions=collections.Counter();docs=[];code=[];data=[];examples=[]
with tarfile.open("traceprobe.tar.gz","r:gz") as t:
    for m in t:
        if not m.isfile():continue
        name=m.name;names.append(name);suffix=pathlib.PurePosixPath(name).suffix.lower();extensions[suffix]+=1
        if suffix==".py":code.append(name)
        if suffix in (".json",".jsonl",".csv",".parquet",".zip",".gz"):data.append(name)
        if re.search(r"(^|/)(readme[^/]*|requirements[^/]*|pyproject\.toml|license[^/]*)$",name,re.I) and m.size<=200000:
            s=t.extractfile(m).read().decode("utf8",errors="replace")
            docs.append({"path":name,"excerpt":s[:6500]})
        if suffix==".py" and m.size<=250000 and re.search(r"insight|normaliz|adapter|detector|schema|converge|taxonomy|canonical",name,re.I):
            s=t.extractfile(m).read().decode("utf8",errors="replace")
            lines=s.splitlines()
            hits=[{"line":i+1,"text":line[:250]} for i,line in enumerate(lines) if re.search(r"^\s*(class |def )|SEARCH_LOOP|FILE_WRITE|FILE_READ|tail_validation|re_read|search_loop",line,re.I)]
            examples.append({"path":name,"definitions":hits[:40]})
print(json.dumps({"archive_bytes":size,"md5":md5.hexdigest(),"sha256":sha.hexdigest(),"regular_files":len(names),"python_count":len(code),"data_count":len(data)},sort_keys=True),flush=True)
# AgentLens actual task roster and repo identity, only public files, no raw trajectories.
with get("https://api.github.com/repos/agentlens-framework/agentlens/commits/main") as r:al_sha=json.load(r)["sha"]
with get("https://raw.githubusercontent.com/agentlens-framework/agentlens/"+al_sha+"/agentlens-bench/annotations/tasks.csv") as r:
    at=list(csv.DictReader(io.StringIO(r.read().decode("utf-8-sig"))))
with open("research/results/2026-11-12/STEP7_ANALYSIS_LABELS_v1.csv",newline="") as r:ours=list(csv.DictReader(r))
counts=collections.Counter(x["instance_id"] for x in ours)
overlap=sorted(set(counts)&{x["task_id"] for x in at})
out={"traceprobe":{"title":meta["metadata"]["title"],"doi":meta["doi"],"archive_bytes":size,"md5":md5.hexdigest(),"sha256":sha.hexdigest(),"regular_file_count":len(names),"extensions":dict(extensions),"python_count":len(code),"data_count":len(data),"python_paths":code[:150],"data_paths_sample":data[:25],"docs":docs[:15],"code_definitions":examples[:12]},"agentlens":{"commit":al_sha,"reference_task_rows":len(at),"overlap_tasks":overlap,"overlap_count":len(overlap),"our_task_count":len(counts),"max_own_passes_per_task":max(counts.values()),"own_counts_histogram":dict(collections.Counter(counts.values()))}}
pathlib.Path("artifact_inventory.json").write_text(json.dumps(out,indent=2,sort_keys=True)+"\n")
# Log bounded summary; full documentation is available in artifact, do not publish raw data.
print(json.dumps({"traceprobe":{k:v for k,v in out["traceprobe"].items() if k not in ("docs","code_definitions")},"agentlens":out["agentlens"]},sort_keys=True))
for d in docs[:8]:print("DOC",d["path"],d["excerpt"][:3500])
for e in examples[:10]:print("CODE",json.dumps(e))
