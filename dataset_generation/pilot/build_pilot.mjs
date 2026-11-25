export const buildPilot = function buildPilot(code,article,entry,bank,sourceCountry){
  const name=({FR:"France",VN:"Vietnam",US:"the United States"})[code];
  const clean=s=>s.replace(/[\u200b-\u200f\ufeff]/g,"").replace(/\s+/g," ").replace(/\s+([,.;:!?%)])/g,"$1").replace(/([(])\s+/g,"$1").trim();
  const norm=s=>clean(s).normalize("NFKC").toLowerCase().replace(/[‘’]/g,"'").replace(/[“”]/g,'"').replace(/\s+/g," ");
  const secmap={"Government and politics":"Politics","Culture and society":"Culture"};
  const allowed=new Set(["General","Etymology","History","Geography","Politics","Economy","Demographics","Culture"]);
  const tail={FR:"Economy",VN:"Print",US:"Government"}[code];
  let sec="General",sub="",minor="",buf=[],line0=0; const passages=[];
  function flush(){if(buf.length&&allowed.has(sec)){const tx=clean(buf.join(" "));if(tx.length>=12)passages.push({section:sec,subsection:sub,minor,text:tx,line_start:line0,line_end:line0+buf.length-1});}buf=[];}
  const lines=article.split(/\r?\n/);
  for(let i=0;i<lines.length;i++){let l=lines[i].trim();if(/^# /.test(l)){flush();continue;}
    if(/^## /.test(l)){flush();sec=secmap[l.slice(3)]||l.slice(3);sub="";minor="";continue;}
    if(/^### /.test(l)){flush();sub=l.slice(4);minor="";if(sec==="Culture"&&sub===tail)break;continue;}
    if(/^#### /.test(l)){flush();minor=l.slice(5);continue;}
    if(!l){flush();continue;}
    if(!allowed.has(sec))continue;
    if(l.startsWith("- ")){flush();buf=[l.slice(2)];line0=i+1;flush();continue;}
    if(!buf.length)line0=i+1;buf.push(l);
  }flush();
  const base={country_code:code,knowledge_file:`geography/knowledge/articles/${code}.md`,wikipedia_revision_id:entry.revision_id,wikipedia_permalink:entry.permalink,knowledge_article_sha256:entry.sha256,license:"CC-BY-SA-4.0"};
  const evidence=p=>({...base,section:p.section,subsection:p.subsection,minor:p.minor,line_start:p.line_start,line_end:p.line_end,excerpt:p.text});
  const cpt=passages.map((p,i)=>({id:`cpt-${code}-v2-${String(i+1).padStart(4,"0")}`,country_code:code,section:p.section,subsection:p.subsection,minor:p.minor,text:`${name==="the United States"?"United States":name} — ${[p.section,p.subsection,p.minor].filter(Boolean).join(" / ")}\n${p.text}`,evidence:{...base,section:p.section,subsection:p.subsection,minor:p.minor,line_start:p.line_start,line_end:p.line_end},review_status:"source_extract"}));
  const sft=[],dpo=[],evaluation=[],errors=[],seen=new Set();let current="",idn=0;
  const message=(role,content)=>[{role,content}];
  for(const row of bank.trim().split(/\n/)){if(!row.trim())continue;if(row.startsWith("# ")){current=row.slice(2).trim();continue;}
    const [q,a,anchor,joke=""]=row.split("|").map(x=>x.trim());
    if(!q||!a||!anchor||!allowed.has(current)){errors.push({row,reason:"invalid format"});continue;}
    const matches=passages.filter(p=>p.section===current&&norm(p.text).includes(norm(anchor)));
    if(!matches.length){errors.push({section:current,q,anchor,reason:"anchor not found"});continue;}
    const p=matches[0];const key=norm(q);
    if(seen.has(key)){errors.push({q,reason:"duplicate prompt"});continue;}seen.add(key);
    const fact_id=`${code}:${current.toLowerCase()}:${norm(anchor).replace(/[^a-z0-9]+/g,"-").slice(0,100)}`;
    const id=`${code}-v2-${String(++idn).padStart(4,"0")}`;
    const factual=clean(a);const witty=joke?`${factual} ${joke}`:factual;
    const ev=evidence(p);
    const shared={country_code:code,section:current,subsection:p.subsection,topic:p.minor||p.subsection||current,fact_id,evidence:ev,review_status:"ai_curated_source_anchor_checked_requires_review"};
    const prompt=message("user",q);
    sft.push({id:`sft-${id}`,...shared,prompt,completion:message("assistant",witty),factual_answer:factual,style:joke?"contextual_humor":"direct"});
    const rejected=joke?factual:`${factual} Anyway, the atlas approves this message!`;
    dpo.push({id:`dpo-${id}`,...shared,prompt,chosen:message("assistant",witty),rejected:message("assistant",rejected),preference_reason:joke?"Accurate answer with question-specific humor; rejected answer is accurate but dry.":"Accurate, relevant and appropriately restrained; rejected adds irrelevant stock humor.",style:joke?"contextual_humor":"avoid_forced_humor"});
  }
  const summary={country:code,cpt:cpt.length,sft:sft.length,dpo:dpo.length,humorous:sft.filter(x=>x.style==="contextual_humor").length,counts:{},missing_subsections:[],errors};
  for(const section of allowed){const rows=sft.filter(x=>x.section===section);summary.counts[section]=rows.length;const subs=[...new Set(passages.filter(p=>p.section===section&&p.subsection).map(p=>p.subsection))];for(const sub of subs)if(!rows.some(r=>r.subsection===sub))summary.missing_subsections.push(`${section}/${sub}`);}
  return {cpt,sft,dpo,evaluation,summary};
};
