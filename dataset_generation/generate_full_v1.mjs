// Deterministic, offline world dataset v1. AI-authored rules, not human-reviewed QA.
// France is preserved separately. Source-backed extracts and topic-based wit,
// not new model-generated factual claims. No LLM or network dependency.
const clean = s => s.replace(/\s+/g, " ").replace(/\s+([,.!?;:])/g, "$1").trim();
const norm = s => clean(s.normalize("NFKC").toLowerCase()).replace(/[^\p{L}\p{N}]+/gu," ").trim();
function hash(s) { let h=2166136261; for(const c of s) h=Math.imul(h^c.charCodeAt(0),16777619); return h>>>0; }
const order=(a,seed)=>[...a].sort((x,y)=>hash(seed+x.id)-hash(seed+y.id)||x.id.localeCompare(y.id,"en"));
const omitted=/^(contents|see also|notes|references|bibliography|sources|external links|further reading|footnotes)(\b|$)/i;
const serious=/\b(war|wars|invasion|massacre|genocide|slavery|slave|famine|poverty|death|deaths|killed|victims|violence|terrorism|discrimination|persecution|religion|religious|ethnic|ethnicity|disease|health|mortality|refugees|colonialism|human rights|suicide|crime|corruption|conflict|military|army|armed|police|prison|disaster|earthquake|flood|civil war|abortion|fertility)\b/i;
const motifs=[
 [/capital/i,["A city with an important line in the national address book.","The map's capital letter is doing double duty.","The capital has a particularly prominent address."]],
 [/largest city/i,["The city needs quite a spacious street map.","A big entry in the national address book.","The city map may need a second page."]],
 [/calling code|telephone/i,["Even international calls start with a little arithmetic.","A small prefix for a long-distance hello.","The phone book gets a country-sized heading."]],
 [/internet|domain|iso code/i,["A remarkably short label for a whole country.","The country's digital address needs very little space.","No need for a large luggage tag with that code."]],
 [/currency/i,["Your wallet gets its own geography lesson.","A useful detail before the shopping begins.","The price tag speaks a different financial language."]],
 [/time zone/i,["The clock needs its own travel itinerary.","A watch may need a little geographical advice.","Even the calendar has a location setting."]],
 [/mountain|peak|highland|alpine|topograph/i,["The landscape has no interest in being flat.","The contour lines get quite a workout.","The map would appreciate a lift."]],
 [/river|lake|waterfall|waterway|hydrograph/i,["The map has learned to go with the flow.","The route comes with water rather than road signs.","The landscape supplies its own liquid itinerary."]],
 [/coast|island|archipelago|ocean|sea\b|maritime/i,["A corner of the atlas with an ocean view.","The coastline makes a straight ruler rather optimistic.","The map may need a waterproof edition."]],
 [/climate|weather|rainfall|temperature/i,["The suitcase might want a second opinion from the forecast.","The climate chart has its own packing advice.","The weather deserves a separate map legend."]],
 [/forest|biodivers|wildlife|flora|fauna|species/i,["The field guide may need a few extra pages.","The green pencil gets quite a workout.","A nature walk could keep the notebook busy."]],
 [/cuisine|food|dish|culinar|gastronom/i,["The geography lesson is starting to resemble a menu.","A map you might want to read before lunch.","The atlas has developed an appetite."]],
 [/music|dance|theatre|art|literatur|cinema/i,["The cultural itinerary could use an encore.","The atlas has a rather artistic chapter.","The travel guide needs room for a cultural programme."]],
 [/transport|rail|road|airport/i,["The map comes with its own timetable.","Even the atlas needs a travel pass.","A route that is more useful than a straight line on paper."]],
 [/language|linguist|dialect|demonym/i,["The phrasebook gets a geographical workout.","The map comes with subtitles.","The dictionary may need a travel itinerary."]],
 [/sport|olympic|football/i,["The atlas has packed its running shoes.","The sporting calendar needs its own page.","A geography lesson with a scoreboard."]],
 [/education|university|school/i,["The geography lesson has a lesson of its own.","The timetable gets an extra chapter.","A school map rather than a road map."]],
 [/econom|trade|industry|agricultur|GDP/i,["The spreadsheet has its own atlas.","The map has an economic pie chart on the back.","A geography lesson that keeps the calculator busy."]],
 [/population|census|density/i,["That is a rather large address book.","The census register needs plenty of pages.","A national roll call would take quite a while."]],
 [/area|territory|size|geography|border/i,["The map needs a ruler with a generous extension.","The atlas has a little more ground to cover.","The geography lesson has its own scale bar."]],
 [/history|etymolog|name|century/i,["The timeline has plenty of bookmarks.","The history book needs a generous table of contents.","The date belongs in a rather thick calendar."]],
 [/government|politic|legislature|administrat/i,["The organisational chart has its own geography.","The map has a more formal filing cabinet.","A country-sized organisational chart."]]
];
const fields={
 "official language":"What is the official language of NAME?","official languages":"Which languages are official in NAME?",
 "national language":"Which national language is listed for NAME?","regional languages":"Which regional languages are recorded for NAME?",
 "largest city":"What is the largest city of NAME?","demonym":"What is the demonym for NAME?","demonyms":"What are people from NAME called?",
 "government":"What type of government does NAME have?","legislature":"What is the legislature of NAME?",
 "currency":"What currency is used in NAME?","time zone":"What time zone does NAME use?",
 "calling code":"What is the international calling code of NAME?","internet tld":"What is the internet country domain of NAME?",
 "iso 3166 code":"What ISO country code is listed for NAME?","date format":"What date format is listed for NAME?"
};
const message=(role,content)=>[{role,content}];
function parse(article){
 const lines=article.split(/\r?\n/), passages=[], fields=[];
 let section="Introduction",subsection="",minor="",buf=[],start=0;
 function flush(end){const text=clean(buf.join(" "));buf=[];if(text.length>=70&&!omitted.test(section))passages.push({section,subsection,minor,line_start:start,line_end:end,text});}
 for(let i=0;i<lines.length;i++){const line=lines[i].trim(),h=line.match(/^(#{1,6})\s+(.+)$/);
  if(h){flush(i);if(h[1].length===2){section=clean(h[2]);subsection="";minor="";}else if(h[1].length===3){subsection=clean(h[2]);minor="";}else if(h[1].length>=4)minor=clean(h[2]);continue;}
  if(!line||line.startsWith("- ")){flush(i);if(line.startsWith("- ")&&section==="Introduction"){const m=line.slice(2).match(/^([^:]{2,80}):\s*(.+)$/);if(m)fields.push({key:clean(m[1]),value:clean(m[2]),line_start:i+1,line_end:i+1});}continue;}
  if(!buf.length)start=i+1;buf.push(line);
 }
 flush(lines.length);return {passages,fields};
}
function sentences(s){return s.split(/(?<=[.!?])\s+(?=[A-Z“"‘])/u).map(clean).filter(x=>x.length>=45&&x.length<=420&&/[.!?]$/.test(x));}
const forbidden=/\[\d+\]|https?:|<\||\b(?:citation needed|main article|see also|retrieved|isbn)\b/i;
const forced=[
 "That fact is absolutely hilarious!","Cue the imaginary applause!","Comedy gold, according to the atlas!","What a side-splitting fact!","The audience must be laughing!","This deserves a comedy trophy!","Now that is the joke of the century!","Time for an unnecessary drumroll!","The atlas comedy club approves!","A spectacularly funny geography fact!","Give this fact a standing ovation!","That needs its own comedy special!","What an outrageously entertaining fact!","Everyone laugh at this geography lesson!","Surely the globe is in stitches!","This is officially comedy magic!"
];
function generateFullCountry(country,article,entry,index){
 const code=country.iso_alpha2,name=country.name,parsed=parse(article),seen=new Set(),answerSeen=new Set(),facts=[];
 const evidence=(p,excerpt)=>({line_start:p.line_start,line_end:p.line_end,excerpt:excerpt.length>480?"":excerpt,section:p.section||"General",subsection:p.subsection||"",minor:p.minor||""});
 function add(id,question,answer,p,topic,wrong="",source="article"){
   question=clean(question);answer=clean(answer);const key=norm(question),a=norm(answer);
   if(!question||!answer||answer.length>480||question.length>390||forbidden.test(question+" "+answer)||seen.has(key)||answerSeen.has(a))return;
   seen.add(key);answerSeen.add(a);
   const ev=source==="index"?{source_file:"geography/source/countries.jsonl",anchor:topic}:evidence(p,p.text?answer:p.value);
   const match=motifs.find(([re])=>re.test(topic+" "+question+" "+answer));
   const canJoke=match&&!serious.test([topic,question,answer,p.section,p.subsection,p.minor].join(" "));
   const wit=canJoke?match[1][hash(code+id)%match[1].length]:"";
   facts.push({id,question,answer,section:p.section||"General",subsection:p.subsection||"",topic,ev,wrong:wrong&&norm(wrong)!==a?wrong:"",wit});
 }
 const caps=(country.capitals||[]).map(x=>x.name),continents=country.continents||[];
 const alt=index.find(x=>x.iso_alpha2!==code&&x.capitals?.length===1&&!caps.includes(x.capitals[0].name));
 if(caps.length)add("capital","What is the capital of "+name+"?",caps.length===1?"The capital of "+name+" is "+caps[0].replace(/\.$/,"")+".":name+" has the following capital entries: "+caps.join(", ")+".",{},"capital",alt?"The capital of "+name+" is "+alt.capitals[0].name.replace(/\.$/,"")+".":"","index");
 if(continents.length){const other=["Africa","Asia","Europe","North America","South America","Oceania"].find(c=>!continents.includes(c));add("continent","Which continent or continents is "+name+" in?",name+" is associated with "+continents.join(" and ")+".",{},"geography",other?name+" is associated with "+other+".":"","index");}
 let seenField=new Set();
 for(const f of parsed.fields){
  const k=f.key.toLowerCase().replace(/\s*\([^)]*\)/g,"").trim();
  if(!fields[k]||seenField.has(k)||f.value.length>175)continue;
  seenField.add(k);
  const val=(k==="largest city"?f.value.split(/\s+\d{1,3}°/)[0]:f.value).replace(/\.$/,"");
  const exact=val.match(/^\+\d{1,5}$/)||val.match(/^\.[a-z]{2}$/i);
  let wrong="";
  if(exact&&k==="calling code"){const n=Number(val.slice(1));wrong=name+" — "+f.key+": +"+(n===1?81:1)+".";}
  if(exact&&k==="internet tld")wrong=name+" — "+f.key+": "+(val.toLowerCase()===".zz"?".xx":".zz")+".";
  add("field-"+k.replace(/[^a-z0-9]+/g,"-"),fields[k].replace("NAME",name),name+" — "+f.key+": "+val+".",{...f,section:"General"},k,wrong);
 }
 // Source snapshot uses bullet labels for population estimates; dates stay explicit.
 for(const f of parsed.fields){
  if(!/estimate|census/i.test(f.key)||!/^\s*[\d, .]+(?:\s*\([^)]*\))?\s*$/.test(f.value))continue;
  const label=f.key.replace(/^•\s*/,"");
  if(!/\d{4}/.test(label))continue;
  add("population-"+f.line_start,"What population figure does the "+label+" report for "+name+"?",name+" — "+label+": "+f.value+".",{...f,section:"General"},"population");
 }
 const unique=new Set(),cpt=[];
 for(const p of parsed.passages){const k=norm(p.text);if(unique.has(k)||forbidden.test(p.text))continue;unique.add(k);
  const id="p"+p.line_start;const split=hash(code+id)%10===0?"validation":"train";
  cpt.push({id,split,section:p.section,subsection:p.subsection,minor:p.minor,line_start:p.line_start,line_end:p.line_end});
 }
 if(cpt.length<2)throw Error(code+": too few CPT passages");
 if(!cpt.some(x=>x.split==="validation"))cpt[cpt.length-1].split="validation";
 if(!cpt.some(x=>x.split==="train"))cpt[0].split="train";
 const sectionSeen=new Set();
 for(const p of parsed.passages){
  if(forbidden.test(p.text))continue;
  const topic=p.minor||p.subsection||p.section;
  const ss=sentences(p.text);
  if(!ss.length)continue;
  const prefix=p.section==="Introduction"?"overview":topic;
  const key=[p.section,p.subsection,p.minor].join("|");
  if(!sectionSeen.has(key)){
   sectionSeen.add(key);
   const a=ss[0];
   add("overview-"+p.line_start,p.section==="Introduction"?"Give a short overview of "+name+".":"What does "+name+"'s "+topic+" section describe?",a,p,prefix);
  }
  // A source-grounded cloze retains a specific subject and context. Prefer exact
  // numbers/years; otherwise ask for a meaningful final phrase, not generic prose.
  for(let j=0;j<Math.min(2,ss.length);j++){
   const a=ss[j];
   if(j===0&&facts.some(f=>norm(f.answer)===norm(a)))continue;
   if(a.length<75||a.length>330)continue;
   const matches=[...a.matchAll(/\b(?:\d{1,3}(?:,\d{3})+|\d{4}|\d+(?:\.\d+)?%|\d+(?:\.\d+)?(?=\s+(?:kilometres|kilometers|metres|meters|million|billion|years|people|inhabitants)\b))/g)];
   const m=matches.find(x=>x.index>20&&x.index<a.length-4);
   let prompt,wrong="";
   if(m){
    const start=m.index,end=start+m[0].length;
    prompt="Complete this sourced statement about "+name+": "+a.slice(0,start)+"[missing value]"+a.slice(end);
    const n=Number(m[0].replace(/[, %]/g,""));
    if(Number.isFinite(n)&&!serious.test(a)){const v=m[0].endsWith("%")?((n+23)%100).toFixed(0)+"%":String(n+137);wrong=a.slice(0,start)+v+a.slice(end);}
   }else{
    const cut=a.match(/^(.*\b(?:is|are|was|were|has|have|became|includes|include|consists of|lies|contains|located in|known as)\s+)([^.!?]{8,85})[.!?]$/i);
    if(!cut||cut[1].length<30)continue;
    prompt="Complete this sourced statement about "+name+": "+cut[1]+"[missing detail].";
   }
   add("detail-"+p.line_start+"-"+j,prompt,a,p,topic,wrong);
  }
 }
 if(facts.length<6)throw Error(code+": too few distinct source-backed facts ("+facts.length+")");
 // Allocate unique facts first, reserve disjoint held-out groups, preserve basic index facts in train.
 const canonical=facts.filter(f=>f.id==="capital"||f.id==="continent"||f.id.startsWith("field-"));
 const others=order(facts.filter(f=>!canonical.includes(f)),code+":split:");
 const groups=new Map();for(const f of others){const key=f.ev.line_start??f.id;const list=groups.get(key)??[];list.push(f);groups.set(key,list);}
 const pools=[...groups.values()];
 const evalN=Math.min(8,Math.max(1,Math.floor(others.length*.05)));
 const valN=Math.min(16,Math.max(1,Math.floor(others.length*.08)));
 const evaluation=[],validation=[];
 while(evaluation.length<evalN&&pools.length>2)evaluation.push(...pools.shift());
 while(validation.length<valN&&pools.length>1)validation.push(...pools.shift());
 if(!evaluation.length||!validation.length)throw Error(code+": no held-out facts");
 const train=[...canonical,...order(pools.flat(),code+":train:")].slice(0,240);
 // No duplication to reach a target. Up to 80% lightly humorous when suitable.
 function sftRows(fs,split){
  const humor=new Set(order(fs.filter(f=>f.wit),code+split+":wit:").slice(0,Math.round(fs.length*.8)).map(f=>f.id));
  return fs.map(f=>({id:f.id,split,question:f.question,answer:f.answer,completion:f.answer+(humor.has(f.id)?" "+f.wit:""),style:humor.has(f.id)?"contextual_humor":"direct_factual",section:f.section,subsection:f.subsection,topic:f.topic,ev:f.ev}));
 }
 function dpoRows(fs,split){
  const cap=Math.min(split==="train"?120:12,fs.length);
  const chosenIds=new Set(),out=[];
  const goal=[["factual_accuracy",Math.round(cap*.25)],["contextual_humor",Math.round(cap*.5)],["avoid_forced_humor",cap-Math.round(cap*.25)-Math.round(cap*.5)]];
  function addPref(f,style){
   chosenIds.add(f.id);const witty=f.answer+" "+f.wit;
   const chosen=style==="factual_accuracy"?f.answer:witty;
   const rejected=style==="factual_accuracy"?f.wrong:style==="contextual_humor"?f.answer:f.answer+" "+forced[hash(code+f.id)%forced.length];
   if(!rejected||chosen===rejected)throw Error("Invalid preference");
   out.push({id:f.id,split,question:f.question,answer:f.answer,chosen,rejected,style,section:f.section,subsection:f.subsection,topic:f.topic,ev:f.ev});
  }
  for(const [style,n] of goal){
   const pool=order(fs.filter(f=>!chosenIds.has(f.id)&&(style==="factual_accuracy"?f.wrong:f.wit)),code+split+style);
   for(const f of pool.slice(0,n))addPref(f,style);
  }
  for(const f of order(fs.filter(f=>!chosenIds.has(f.id)&&(f.wrong||f.wit)),code+split+":fill:")){
   if(out.length>=cap)break;addPref(f,f.wrong?"factual_accuracy":(out.length%2?"contextual_humor":"avoid_forced_humor"));
  }
  if(!out.length)throw Error(code+": no DPO candidates in "+split);
  return out;
 }
 // Prefer a validation fact with eligible DPO contrast if necessary, without sharing facts.
 if(!validation.some(f=>f.wit||f.wrong)){
   const i=train.findIndex(f=>f.wit||f.wrong);if(i<0)throw Error(code+": no eligible DPO validation");
   const f=train[i],key=f.ev.line_start??f.id;const moving=train.filter(x=>(x.ev.line_start??x.id)===key);const old=validation.splice(0);for(const x of moving)train.splice(train.indexOf(x),1);validation.push(...moving);train.push(...old);
 }
 const sft=[...sftRows(train,"train"),...sftRows(validation,"validation")];
 const dpo=[...dpoRows(train,"train"),...dpoRows(validation,"validation")];
 return {country:code,revision_id:entry.revision_id,article_sha256:entry.sha256,permalink:entry.permalink,cpt,sft,dpo,eval:evaluation.map(f=>({id:f.id,question:f.question,answer:f.answer,section:f.section,subsection:f.subsection,topic:f.topic,ev:f.ev}))};
}
export {generateFullCountry};
