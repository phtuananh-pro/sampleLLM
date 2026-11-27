#!/usr/bin/env node
// Read-only reproducibility check for the frozen world-v1 dataset.
import fs from "node:fs";
import path from "node:path";
import {fileURLToPath} from "node:url";
import {createHash} from "node:crypto";
import {generateFullCountry} from "./generate_full_v1.mjs";
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),"..");
const dir=path.join(root,"geography/dataset/world_v1");
const bytes=p=>fs.readFileSync(path.join(root,p));
const sha256=b=>createHash("sha256").update(b).digest("hex");
const gitHash=b=>createHash("sha1").update("blob "+b.length+"\0").update(b).digest("hex");
const normalize=b=>Buffer.from(b.toString("utf8").replace(/\r\n/g,"\n"),"utf8");
const manifest=JSON.parse(fs.readFileSync(path.join(dir,"manifest.json"),"utf8"));
const source=bytes("geography/source/countries.jsonl"), knowledge=bytes("geography/knowledge/manifest.json");
if(sha256(source)!==manifest.country_source_sha256)throw Error("Country source SHA-256 mismatch");
if(![gitHash(knowledge),gitHash(normalize(knowledge))].includes(manifest.knowledge_manifest_git_blob_sha1))throw Error("Knowledge manifest mismatch");
const index=source.toString("utf8").trim().split(/\r?\n/).map(JSON.parse),meta=JSON.parse(knowledge);
const byCode=new Map(index.map(x=>[x.iso_alpha2,x]));
const seen=new Set();
for(const [filename,spec] of Object.entries(manifest.shards)){
 const frozen=fs.readFileSync(path.join(dir,filename));
 const normalized=normalize(frozen);
 if(![gitHash(frozen),gitHash(normalized)].includes(spec.git_blob_sha1))throw Error("Frozen shard mismatch "+filename);
 const regenerated=[];
 for(const code of spec.countries){
  if(seen.has(code)||!byCode.has(code)||code==="FR")throw Error("Country coverage mismatch "+code);
  seen.add(code);const article=bytes("geography/knowledge/articles/"+code+".md"),entry=meta.articles[code];
  if(sha256(article)!==entry.sha256)throw Error("Pinned source article mismatch "+code);
  const b=generateFullCountry(byCode.get(code),article.toString("utf8"),entry,index);
  b.dpo=b.dpo.map(({id,split,chosen,rejected,style})=>({id,split,chosen,rejected,style}));
  regenerated.push(b);
 }
 const actual=JSON.stringify({version:manifest.version,source_commit:manifest.source_commit,countries:regenerated})+"\n";
 if(actual!==normalized.toString("utf8"))throw Error("Regeneration differs from frozen shard "+filename);
 console.log("OK",filename,spec.countries.length);
}
if(seen.size!==index.length-1)throw Error("Missing countries");
for(const [stage,folder] of Object.entries({cpt:"cpt",sft:"sft",dpo:"dpo/geography",eval:"eval"})){
 const f=bytes("geography/dataset/"+folder+"/FR.jsonl");
 if(![gitHash(f),gitHash(normalize(f))].includes(manifest.france_pilot_git_blobs[stage]))throw Error("Frozen France pilot changed: "+stage);
}
console.log("World-v1 reproducibility check passed:",seen.size+1,"countries.");
