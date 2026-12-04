// Reproduce all archived sensitivity scenarios and versioned median correction.
// Usage: node <script> <public checkout> <output JSON> [--check]
const fs=require("node:fs"),path=require("node:path");
const inputs=["results/2026-11-12/STEP7_ANALYSIS_LABELS_v1.csv","results/2026-11-12/STEP9_TRAJECTORY_FEATURES_v1.csv","results/2026-11-23/SUPERVISOR_BORDERLINE_TOGGLES_v1.csv","results/2026-11-23/SUPERVISOR_DIAGNOSTICS_v1.json","results/2026-11-23/SUPERVISOR_Q_RESPONSE_v1.md"];
function analyze(inputs){
 const assert=(c,m)=>{if(!c)throw Error(m)};
 function csv(s){const rows=[];let row=[],v="",quoted=false;for(let i=0;i<s.length;i++){const c=s[i];if(c==='"'){if(quoted&&s[i+1]==='"'){v+='"';i++}else quoted=!quoted}else if(c===","&&!quoted){row.push(v);v=""}else if(c==="\n"&&!quoted){row.push(v.replace(/\r$/,""));rows.push(row);row=[];v=""}else v+=c}if(v||row.length){row.push(v.replace(/\r$/,""));rows.push(row)}assert(!quoted,"unclosed quote");const h=rows.shift();return rows.map(r=>{assert(r.length===h.length,"CSV width");return Object.fromEntries(h.map((k,i)=>[k,r[i]]))})}
 const [labs,features,archive]=inputs.slice(0,3).map(csv),old=JSON.parse(inputs[3]);const key=r=>[r.sample,r.instance_id,r.patch_sha256].join("|"),short=r=>`${r.instance_id}:sample${r.sample}`,f=new Map(features.map(r=>[key(r),r]));
 assert(labs.length===198&&features.length===198&&f.size===198&&new Set(labs.map(key)).size===198&&labs.every(r=>f.has(key(r))),"exact join");
 assert(features.every(r=>r.trace_source_revision==="b5515d1dce40036633293b70477f0633b24593f7"),"revision");
 const neg=labs.filter(r=>r.primary_y==="0"),pos=labs.filter(r=>r.primary_y==="1"),unresolved=labs.filter(r=>r.raw_outcome_v2==="FAIL"&&r.step6_review_status==="unresolved");
 assert(neg.length===153&&pos.length===9&&unresolved.length===16&&unresolved.every(r=>r.primary_y==="")&&new Set(unresolved.map(short)).size===16,"cohort");
 const tasks=[...new Set(unresolved.map(r=>r.instance_id))].sort();assert(tasks.length===8,"task count");
 const score=r=>{const s=f.get(key(r)).duplicate_terminal_rate;assert(s!==""&&Number.isFinite(Number(s)),"missing score");return Number(s)};
 const contribution=r=>neg.reduce((sum,n)=>sum+(score(r)>score(n)?1:score(r)===score(n)?.5:0),0);
 const contrib=new Map([...pos,...unresolved].map(r=>[key(r),contribution(r)]));const base=pos.reduce((s,r)=>s+contrib.get(key(r)),0);
 const primary=base/(pos.length*neg.length);
 function combinations(a,n,start=0,prefix=[]){if(n===0)return [prefix];const out=[];for(let i=start;i<=a.length-n;i++)out.push(...combinations(a,n-1,i+1,[...prefix,a[i]]));return out}
 function med(a){assert(a.length>0,"empty median");const s=[...a].sort((a,b)=>a-b),i=Math.floor(s.length/2);return s.length%2?s[i]:(s[i-1]+s[i])/2}
 assert(med([5,1,3])===3&&med([4,2])===3&&med([3,3])===3&&med([9])===9,"median regression");
 const canon=(type,n,ids)=>`${type}:${n}:${[...ids].sort().join("; ")}`;
 const expected=new Map();
 for(const type of ["run","task"])for(const n of [2,3])for(const selection of combinations(type==="run"?unresolved.map(short):tasks,n)){
  const add=unresolved.filter(r=>selection.includes(type==="run"?short(r):r.instance_id));
  const auc=(base+add.reduce((s,r)=>s+contrib.get(key(r)),0))/((pos.length+add.length)*neg.length);
  const k=canon(type,n,selection);assert(!expected.has(k),"duplicate generated scenario");expected.set(k,{group:`${type}:${n}`,records_added:add.length,auroc:auc});
 }
 assert(expected.size===764&&archive.length===764,"scenario count");
 const visited=new Set(),groups={},counts={},maxError={value:0};
 for(const r of archive){const k=canon(r.type,+r.n_toggled,r.identities.split("; ")),e=expected.get(k);assert(e&&!visited.has(k),"missing/duplicate archive scenario "+k);visited.add(k);assert(+r.records_added===e.records_added,"added count mismatch");const delta=Math.abs(+r.auroc-e.auroc);assert(delta<1e-12,"AUROC mismatch");maxError.value=Math.max(delta,maxError.value);(groups[e.group]??=[]).push(e.auroc);(counts[e.group]??=[]).push(e.records_added)}
 assert(visited.size===expected.size,"coverage");
 const summary={};for(const group of ["run:2","run:3","task:2","task:3"]){const a=groups[group].sort((a,b)=>a-b),v=old.unresolved_sensitivity[group],i=Math.floor(a.length/2),m=med(a);assert(a.length===v.scenarios&&Math.abs(a[0]-v.min)<1e-12&&Math.abs(a.at(-1)-v.max)<1e-12&&Math.abs(a[i]-v.median)<1e-12,"archive extrema or upper middle mismatch");summary[group]={scenarios:a.length,minimum:a[0],lower_middle:a[i-1],upper_middle:a[i],archived_median_field:v.median,conventional_median:m,delta:m-v.median,maximum:a.at(-1),added_runs_range:[Math.min(...counts[group]),Math.max(...counts[group])],strictly_above_half:a.filter(x=>x>.5).length,exactly_half:a.filter(x=>x===.5).length}}
 // Targeted P1 follow-up: the archived text explicitly documents xorshift32 seed 7919.
 assert(inputs[4].includes("seed 7919"),"historical seed source not found");
 const g=new Map();for(const r of [...neg,...pos]){const y=+r.primary_y,v=f.get(key(r)).any_verification;assert(["0","1"].includes(v),"invalid verification");const a=g.get(r.instance_id)||[0,0,0,0];a[y*2]++;a[y*2+1]+=1-Number(v);g.set(r.instance_id,a)}const keys=[...g.keys()].sort();let state=7919;const draws=[];for(let i=0;i<10000;i++){const d=[0,0,0,0];for(const _ of keys){state^=state<<13;state^=state>>>17;state^=state<<5;state>>>=0;const a=g.get(keys[Math.floor(state*keys.length/4294967296)]);for(let j=0;j<4;j++)d[j]+=a[j]}if(d[0]&&d[2])draws.push((d[3]*(d[0]-d[1])+.5*(d[3]*d[1]+(d[2]-d[3])*(d[0]-d[1])))/(d[0]*d[2]))}
 draws.sort((a,b)=>a-b);const quant=p=>{const x=(draws.length-1)*p,i=Math.floor(x);return draws[i]+(x-i)*(draws[Math.ceil(x)]-draws[i])};const bins=Array(8).fill(0);for(const x of draws)bins[x<.44?0:x<.45?1:x<.46?2:x<.47?3:x<.48?4:x<.49?5:x<.50?6:7]++;
 const historical=old.bootstrap.independent_xorshift_10000;const ci=[quant(.025),quant(.975)];const exact={seed:7919,index_rule:"floor(unsigned_state * cluster_count / 2^32)",requested:10000,valid:draws.length,invalid:10000-draws.length,ci95:ci,median:med(draws),minimum:draws[0],maximum:draws.at(-1),exact_half:bins[7],bins};const checks={valid:exact.valid===historical.valid,invalid:exact.invalid===historical.invalid,ci:ci.every((x,i)=>Math.abs(x-historical.ci95[i])<1e-12),median:Math.abs(exact.median-historical.median)<1e-12,minimum:Math.abs(exact.minimum-historical.minimum)<1e-12,maximum:Math.abs(exact.maximum-historical.maximum)<1e-12,exact_half:exact.exact_half===historical.exact_half,bins:bins.every((x,i)=>x===old.bootstrap.histogram[i].independent10000)};exact.archive_summary_checks=checks;exact.all_summary_checks_match=Object.values(checks).every(Boolean);
 return {source_commit:"a80b826356ec3545e5436dcb7750030aff2ab606",exact_identity_rows:198,primary_negative_runs:neg.length,primary_positive_runs:pos.length,primary_duplicate_auroc:primary,unresolved_runs:unresolved.length,unresolved_tasks:tasks.length,scenarios_verified:visited.size,max_absolute_scenario_error:maxError.value,median_convention:"mean of two central ordered values for even n; archived median field is upper middle",summaries:summary,historical_alternate_bootstrap:exact,scope:"Hypothetical additions to primary positives only; no actual labels changed; not confidence intervals or independent adjudication."}
}
const out=analyze(inputs.map(p=>fs.readFileSync(path.join(process.argv[2],p),"utf8")));
const content=JSON.stringify(out,null,2)+"\n";
if(process.argv.includes("--check")){if(fs.readFileSync(process.argv[3],"utf8")!==content)throw Error("Output mismatch");}else fs.writeFileSync(process.argv[3],content);
console.log(content);
