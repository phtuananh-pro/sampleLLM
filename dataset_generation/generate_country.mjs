/*
 * Deterministic offline geography dataset source generator.
 * No network calls, external model, or invented geographic factual claims.
 * Outputs are unreviewed candidates until validated by a human.
 */
const OMIT=new Set(["contents","notes","references","bibliography","see also","external links","further reading","sources and further reading"]);
const FIELDS={
"official language":"What is the official language of COUNTRY?",
"official languages":"Which languages are official in COUNTRY?",
"national language":"Which national language is listed for COUNTRY?",
"regional languages":"Which regional languages are recorded for COUNTRY?",
"largest city":"What is the largest city of COUNTRY?",
"demonym":"What do you call a person from COUNTRY?",
"demonyms":"What are people from COUNTRY called?",
"government":"What kind of government does COUNTRY have?",
"currency":"What is COUNTRY's currency?",
"time zone":"What time zone does COUNTRY use?",
"calling code":"What is COUNTRY's telephone country code?",
"internet tld":"What is COUNTRY's internet top-level domain?"
};
const TOPICS=[
[/volcan|geolog|tectonic|earthquake/i,"geology","🌋",["That's quite a rock-star chapter.","The ground clearly has stories to tell.","This geography really knows how to shake things up."]],
[/glacier|snow|ice|polar|arctic/i,"ice","🧊",["A genuinely cool corner of the atlas.","Even the map is reaching for a scarf.","The geography lesson has entered its chill era."]],
[/mountain|peak|highland|himalaya|alpine/i,"mountains","⛰️",["A high point for the geography lesson.","That chapter really rises to the occasion.","The atlas is setting its sights high."]],
[/desert|arid|sahara|dune/i,"deserts","🏜️",["The atlas seems to have packed extra water.","That is some sand-tastic geography.","The map has definitely turned up the heat."]],
[/island|archipelago|atoll|coast|ocean|sea\b/i,"islands","🏝️",["The atlas has booked an ocean-view room.","Even the coastline refuses to be boring.","That chapter came with a sea breeze."]],
[/river|lake|waterfall|wetland|delta/i,"water","🌊",["Now that's a geography lesson making waves.","The map knows how to go with the flow.","Water certainly gets its own storyline here."]],
[/forest|wildlife|biodivers|flora|fauna|species/i,"nature","🌿",["Nature clearly enjoys showing off its range.","That atlas chapter deserves a nature documentary.","The map has a surprisingly green personality."]],
[/climat|weather|monsoon|temperature|rainfall/i,"climate","🌦️",["The weather has its own starring role.","The forecast comes with geographical plot twists.","Even the atmosphere gets a full chapter."]],
[/cuisine|food|dish|culinar|gastronomy/i,"cuisine","🍲",["The atlas is starting to look like a menu.","That geography lesson has excellent taste.","The map has developed an appetite."]],
[/music|dance|festiv|art\b|literatur|theatre/i,"culture","🎭",["The cultural map has excellent range.","That chapter deserves an encore.","Even the atlas is applauding."]],
[/transport|railway|road|airport|shipping/i,"transport","🚆",["Even the map needs a travel pass.","This atlas has definitely been getting around.","That's one lively travel itinerary."]],
[/histor|century|dynast|empire|colonial|independence/i,"history","📜",["History clearly didn't believe in short chapters.","Even the timeline needed extra bookmarks.","The atlas has been reading some serious history."]],
[/language|linguist|dialect/i,"language","🗣️",["The atlas is practicing its pronunciation.","That's a geography lesson with plenty to say.","The map came with subtitles."]],
[/sport|olympic|athlet|football/i,"sport","🏅",["Even the atlas is cheering.","The map brought its running shoes.","Geography has entered the competition."]],
[/energy|electric|hydro|renewab/i,"energy","⚡",["A chapter with plenty of energy.","That atlas page has its batteries included.","Geography looks fully charged today."]],
[/econom|trade|industry|tourism|agricultur/i,"economy","💼",["The map means business.","The atlas brought its economics notebook.","A geography lesson with a business card."]],
[/educat|university|school|science/i,"education","📚",["Class is officially in session.","The atlas brought its homework.","Even the globe is taking notes."]],
[/govern|politic|legislat|administrat/i,"government","🏛️",["Even the atlas has paperwork.","Geography has a formal side too.","The map is attending a committee meeting."]]
];
function hash(s){let n=2166136261;for(let i=0;i<s.length;i++){n^=s.charCodeAt(i);n=Math.imul(n,16777619);}return n>>>0;}
function clean(s){return s.replace(/\s+/g," ").replace(/\s+([,.!?;:])/g,"$1").trim();}
function summary(s,max=450){
 s=clean(s);
 if(s.length<=max)return s;
 const sentences=s.match(/[^.!?]+(?:[.!?]+|$)/g)||[];
 let result="";
 for(const x of sentences){let y=x.trim();if(result.length+y.length+1>max)break;result+=(result?" ":"")+y;}
 return result.length>=60?result:"";
}
function parseArticle(md){
 const passages=[],facts=[];let section="Introduction",sub="",minor="",lines=[],index=0;
 function flush(){
 const text=clean(lines.join(" "));lines=[];
 if(text.length>=70&&!OMIT.has(section.toLowerCase()))passages.push({section,subsection:sub,minor,paragraph_index:index++,text});
 }
 for(const row of md.split(/\r?\n/)){
 const line=row.trim();
 const h=line.match(/^(#{1,4})\s+(.+)$/);
 if(h){flush();if(h[1].length===2){section=clean(h[2]);sub="";minor="";}
 else if(h[1].length===3){sub=clean(h[2]);minor="";}
 else if(h[1].length===4){minor=clean(h[2]);}continue;}
 if(!line){flush();continue;}
 if(line.startsWith("- ")){
 flush();
 if(section==="Introduction"){
   const m=line.slice(2).match(/^([^:]{2,65}):\s*(.+)$/);
   if(m&&m[2].length<180)facts.push({field:clean(m[1]),value:clean(m[2])});
 }
 continue;}
 lines.push(line);
 }
 flush();return {passages,facts};
}
function motif(section,sub,text){
 const headings=[sub,section].filter(Boolean).join(" ");
 for(const x of TOPICS)if(x[0].test(headings))return x;
 for(const x of TOPICS.slice(0,8))if(x[0].test(text.slice(0,240)))return x;
 return [/./,"geography","🗺️",["Now that's a detail worth pinning on a map.","The atlas approves this chapter.","The globe has something to say about that."]];
}
function question(name,section,sub){
 const topic=sub||section,t=topic.toLowerCase();
 if(section==="Introduction")return "Give me a concise overview of "+name+".";
 if(/etymolog|names/.test(t))return "Where does the name "+name+" come from?";
 if(/climate/.test(t))return "What is the climate like in "+name+"?";
 if(/geology|geography|topography|hydrograph/.test(t))return "What is the physical geography of "+name+" like, including "+topic+"?";
 if(/cuisine/.test(t))return "What is characteristic of the cuisine of "+name+"?";
 if(/history|century|era|period|colonial|war|independence|ancient|modern/i.test(section+" "+t))
 return "What happened in "+name+" during "+topic+"?";
 if(/language|religion|education|music|sport|transport|economy|energy|culture|art|government/.test(t))
 return "Tell me about "+name+"'s "+topic+".";
 return "What is notable about "+topic+" in "+name+"?";
}
function generateCountry(country,article,entry){
 const code=country.iso_alpha2,name=country.name,parsed=parseArticle(article);
 const base={country_code:code,knowledge_file:"geography/knowledge/articles/"+code+".md",
 wikipedia_revision_id:entry.revision_id,wikipedia_permalink:entry.permalink,
 knowledge_article_sha256:entry.sha256};
 const cpt=[],sft=[],dpo=[],evaluation=[],seen=new Set();
 function add(id,prompt,answer,topic,evidence,kind){
  prompt=clean(prompt);answer=clean(answer);
  if(answer.length<18||answer.length>680||!prompt||seen.has(prompt.toLowerCase()))return;
  seen.add(prompt.toLowerCase());
  const provenance={...base,...evidence};
  const sid="sft-"+code+"-"+id;
  sft.push({id:sid,country_code:code,kind,topic,prompt:[{role:"user",content:prompt}],
   completion:[{role:"assistant",content:answer}],evidence:provenance,
   review_status:"auto_grounded_requires_review"});
  const style=motif(topic,evidence.subsection||"",answer);
  const playful="Give an accurate but lightly funny answer: "+prompt;
  const witty=style[3][hash(sid)%style[3].length]+" "+style[2];
  dpo.push({id:"dpo-"+code+"-"+id,country_code:code,topic:style[1],
   style:"contextual_wit_emoji",prompt:[{role:"user",content:playful}],
   chosen:[{role:"assistant",content:answer+" "+witty}],
   rejected:[{role:"assistant",content:answer}],evidence:provenance,
   preference_reason:"Same factual source answer; chosen adds light topic-specific wordplay and emoji.",
   review_status:"auto_pair_requires_review"});
  if(hash(sid)%7===0) evaluation.push({id:"eval-"+code+"-"+id,country_code:code,
   topic,source_sft_id:sid,prompt:[{role:"user",content:"Give a sourced fact about "+name+"'s "+topic+"."}],
   reference_answer:answer,evidence:provenance,training_use:false,
   review_status:"auto_grounded_requires_review"});
 }
 for(const p of parsed.passages){
   const id="cpt-"+code+"-"+String(p.paragraph_index).padStart(4,"0");
   cpt.push({id,country_code:code,section:p.section,subsection:p.subsection,minor:p.minor,
     text:name+" — "+[p.section,p.subsection,p.minor].filter(Boolean).join(" / ")+"\n"+p.text,
     evidence:{...base,paragraph_index:p.paragraph_index,section:p.section,
       subsection:p.subsection,minor:p.minor},review_status:"source_paragraph"});
 }
 const canon={...base,source_file:"geography/source/countries.jsonl"};
 if(country.capitals&&country.capitals.length){
   const a=country.capitals.map(x=>x.name);
   add("capital","What is the capital of "+name+"?",
    a.length===1?"The capital of "+name+" is "+a[0]+".":name+" has multiple capital entries: "+a.join(", ")+".",
    "capital",canon,"canonical_fact");
 }
 if(country.continents&&country.continents.length)
   add("continent","Which continent or continents is "+name+" in?",
     name+" is associated with "+country.continents.join(" and ")+" in the curated country index.",
     "continent",canon,"canonical_fact");
 const fieldsSeen=new Set();
 for(const f of parsed.facts){
   const key=f.field.toLowerCase().replace(/\s*\([^)]*\)/g,"").trim();
   if(!FIELDS[key]||fieldsSeen.has(key)||f.value.length>130)continue;
   fieldsSeen.add(key);
   add("field-"+key.replace(/[^a-z0-9]+/g,"-"),FIELDS[key].replace("COUNTRY",name),
      name+" — "+f.field+": "+f.value+".",key,
      {...base,section:"Introduction",infobox_field:f.field},"infobox_fact");
 }
 const groups=new Map();
 for(const p of parsed.passages){
   const k=[p.section,p.subsection,p.minor].join("|");
   if(!groups.has(k))groups.set(k,[]);
   groups.get(k).push(p);
 }
 for(const [key,group] of groups){
  const ps=group.filter(x=>x.text.length>=100);
  if(!ps.length)continue;
  const first=ps[0],ans=summary(first.text);
  if(!ans)continue;
  const topic=first.minor||first.subsection||first.section;
  const id=hash(key).toString(16);
  add("section-"+id,question(name,first.section,topic===first.section?"":topic),
    ans,topic,{...base,section:first.section,subsection:first.subsection,minor:first.minor,
             paragraph_index:first.paragraph_index},"section_fact");
  if(ps.length>=5){
   const last=ps[ps.length-1],other=summary(last.text);
   if(other&&other!==ans)
    add("detail-"+id,"What other detail does the "+topic+" section about "+name+" describe?",
      other,topic,{...base,section:last.section,subsection:last.subsection,minor:last.minor,
        paragraph_index:last.paragraph_index},"section_detail");
  }
 }
 const counts={country:code,passages:parsed.passages.length,cpt:cpt.length,sft:sft.length,
   dpo:dpo.length,eval:evaluation.length,infobox_fields:parsed.facts.length};
 return {cpt,sft,dpo,evaluation,statistics:counts};
}
export {generateCountry,parseArticle};
