#!/usr/bin/env node
// Offline maintainer-only dataset generator. Reads local frozen knowledge.
// No network, external AI model, or changes to the existing training pipeline.
import fs from "node:fs";
import path from "node:path";
import {createHash} from "node:crypto";
import {fileURLToPath} from "node:url";
import {generateCountry} from "./generate_country.mjs";

const ROOT=path.resolve(path.dirname(fileURLToPath(import.meta.url)),"..");
const OUT=path.join(ROOT,"geography","dataset");
const sha=data=>createHash("sha256").update(data).digest("hex");
const args=process.argv.slice(2);
if(args.some((arg,i)=>!["--force","--countries"].includes(arg) &&
  !(i>0 && args[i-1]==="--countries")))throw Error("Usage: node dataset_generation/generate_all.mjs [--countries IS,JP,VN] [--force]");
const force=args.includes("--force");
const idx=args.indexOf("--countries");
const selected=idx>=0?new Set((args[idx+1]||"").split(",").map(x=>x.trim().toUpperCase()).filter(Boolean)):null;
if(selected && !selected.size)throw Error("--countries expects comma-separated ISO alpha-2 codes");

function write(p,content){
  fs.mkdirSync(path.dirname(p),{recursive:true});
  if(fs.existsSync(p)&&!force)throw Error("Existing dataset file: "+p+" (use --force to replace)");
  const stage=p+".tmp";
  fs.writeFileSync(stage,content,"utf8");
  fs.renameSync(stage,p);
}
const jsonl=rows=>rows.map(x=>JSON.stringify(x)).join("\n")+"\n";
const countriesPath=path.join(ROOT,"geography/source/countries.jsonl");
const manifestPath=path.join(ROOT,"geography/knowledge/manifest.json");
const index=fs.readFileSync(countriesPath),metaBytes=fs.readFileSync(manifestPath);
const rows=index.toString("utf8").trim().split(/\r?\n/).map(JSON.parse);
const meta=JSON.parse(metaBytes.toString("utf8"));
if(sha(index)!==meta.country_source_sha256)throw Error("Country index SHA mismatch");
const choices=rows.filter(x=>!selected||selected.has(x.iso_alpha2));
if(selected && selected.size!==choices.length)throw Error("Unknown country code in --countries");

const tally={cpt:0,sft:0,dpo:0,eval:0};
const kinds={},topics={},countryStats=[];
for(const country of choices){
  const code=country.iso_alpha2,file=path.join(ROOT,"geography/knowledge/articles",code+".md");
  const bytes=fs.readFileSync(file);
  const entry=meta.articles[code];
  if(!entry||sha(bytes)!==entry.sha256)throw Error("Wikipedia article hash/revision mismatch: "+code);
  const generated=generateCountry(country,bytes.toString("utf8"),entry);
  const items=[
    ["cpt/"+code+".jsonl",generated.cpt],
    ["sft/"+code+".jsonl",generated.sft],
    ["dpo/geography/"+code+".jsonl",generated.dpo],
    ["eval/"+code+".jsonl",generated.evaluation]
  ];
  for(const [name,values] of items){
    if(values.length!==new Set(values.map(x=>x.id)).size)throw Error("Duplicate IDs in "+name);
    for(const row of values){
      if(row.country_code!==code||row.evidence?.wikipedia_revision_id!==entry.revision_id)throw Error("Invalid evidence on "+row.id);
    }
    if(!fs.existsSync(path.join(OUT,name))||force)write(path.join(OUT,name),jsonl(values));
  }
  for(const k of Object.keys(tally))tally[k]+=k==="eval"?generated.evaluation.length:generated[k].length;
  for(const row of generated.sft)kinds[row.kind]=(kinds[row.kind]||0)+1;
  for(const row of generated.dpo)topics[row.topic]=(topics[row.topic]||0)+1;
  countryStats.push(generated.statistics);
  console.log(code,JSON.stringify(generated.statistics));
}
const report={
  source:"geography/source/countries.jsonl + geography/knowledge/articles/*.md",
  generator:"dataset_generation/generate_country.mjs",
  source_country_sha256:sha(index),
  wikipedia_manifest_sha256:sha(metaBytes),
  generated_countries:choices.length,
  totals:tally,
  sft_kinds:kinds,
  dpo_humor_topics:topics,
  countries:countryStats,
  human_review_completed:false,
  ready_for_training:false,
  notes:[
    "All CPT records are extracted from the committed Wikipedia article prose, with provenance.",
    "SFT records include curated index facts, source infobox fields and extractive section QA.",
    "DPO records are synthetic light-humor candidates with geography-specific emojis, not expert-rated jokes.",
    "Evaluation questions have alternative wording but overlap facts; not a fully independent factual benchmark.",
    "Original sampleJokesGPT humor dataset is preserved separately and NOT mixed into these DPO pairs.",
    "Existing prepare_data.py and training pipeline remain unchanged."
  ]
};
const filename=selected?"DATASET_REPORT_pilot.json":"DATASET_REPORT.json";
write(path.join(OUT,filename),JSON.stringify(report,null,2)+"\n");
console.log("Wrote",filename,JSON.stringify(tally));
