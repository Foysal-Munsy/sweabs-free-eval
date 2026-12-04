#!/usr/bin/env python3
"""Read-only public artifact metadata access audit; no archive contents executed."""
import json,urllib.request,urllib.error,datetime
targets={
"traceprobe_doi":"https://doi.org/10.5281/zenodo.20789918",
"traceprobe_zenodo":"https://zenodo.org/api/records/20789918",
"traceprobe_datacite":"https://api.datacite.org/dois/10.5281/zenodo.20789918",
"zenodo_control":"https://zenodo.org/api/records/8202473",
"datacite_control":"https://api.datacite.org/dois/10.48550/arXiv.2607.06184",
"agentlens_repo":"https://api.github.com/repos/agentlens-framework/agentlens",
}
out={}
for key,url in targets.items():
    item={"url":url}
    try:
        req=urllib.request.Request(url,headers={"User-Agent":"SWE-ABS-research-metadata-check/1.0","Accept":"application/json" if key!="traceprobe_doi" else "text/html"})
        with urllib.request.urlopen(req,timeout=20) as r:
            item.update(status=r.status,final_url=r.url,content_type=r.headers.get("Content-Type"))
            if "json" in str(item["content_type"]):
                j=json.load(r)
                if "metadata" in j:
                    item.update(title=j["metadata"].get("title"),files=[{"key":f.get("key"),"size":f.get("size"),"checksum":f.get("checksum")} for f in j.get("files",[])],access=j["metadata"].get("access_right"),doi=j.get("doi"))
                elif "data" in j:
                    a=j["data"].get("attributes",{});item.update(titles=a.get("titles"),doi=a.get("doi"),state=a.get("state"))
                elif key=="agentlens_repo":
                    item.update(full_name=j.get("full_name"),default_branch=j.get("default_branch"),license=(j.get("license") or {}).get("spdx_id"))
    except urllib.error.HTTPError as e:
        item.update(status=e.code,final_url=e.url,error=e.reason,body=e.read(800).decode("utf8",errors="replace"))
    except Exception as e:
        item.update(error=type(e).__name__+": "+str(e))
    out[key]=item
print(json.dumps(out,sort_keys=True))
with open("artifact_access.json","w") as f:json.dump(out,f,indent=2,sort_keys=True)
