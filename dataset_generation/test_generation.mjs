import test from "node:test";
import assert from "node:assert/strict";
import {parseArticle,generateCountry} from "./generate_country.mjs";
const fixture="# Testland\n\n- Official language: Testish\n\nTestland is an island in a fictional sea with many interesting landscapes. It is just an example for tests.\n\n## Geography\n\n### Climate\n\nTestland has an oceanic climate with relatively mild winters. This test paragraph verifies extraction without invented knowledge.\n\n### Geology\n\nTestland has several active volcanoes and steep mountains. The land has evolved through tectonic processes over time.\n\n## Culture\n\n### Cuisine\n\nTestland's cuisine includes a wide range of regional dishes. Traditional meals are eaten during local festivals and holidays.";
const row={name:"Testland",iso_alpha2:"TL",capitals:[{name:"Test City"}],continents:["Oceania"]};
const entry={revision_id:10,permalink:"https://en.wikipedia.org/w/index.php?oldid=10",sha256:"test"};
test("all source paragraphs are kept in CPT",()=>{
 const p=parseArticle(fixture);
 const r=generateCountry(row,fixture,entry);
 assert.equal(r.cpt.length,p.passages.length);
 assert.ok(r.cpt.every(v=>v.evidence.wikipedia_revision_id===10));
});
test("rich SFT examples are grounded and unique",()=>{
 const r=generateCountry(row,fixture,entry);
 assert.ok(r.sft.length>=5);
 assert.equal(r.sft.length,new Set(r.sft.map(x=>x.prompt[0].content.toLowerCase())).size);
 assert.ok(r.sft.some(x=>x.completion[0].content.includes("Test City")));
 assert.ok(r.sft.some(x=>x.completion[0].content.includes("volcanoes")));
 assert.ok(r.sft.every(x=>x.review_status.includes("requires_review")));
});
test("DPO keeps all sourced facts and uses thematic emoji",()=>{
 const r=generateCountry(row,fixture,entry);
 assert.equal(r.dpo.length,r.sft.length);
 for(const x of r.dpo){
   assert.ok(x.chosen[0].content.startsWith(x.rejected[0].content));
   assert.ok(x.chosen[0].content!==x.rejected[0].content);
   assert.ok(x.review_status.includes("requires_review"));
 }
 assert.ok(r.dpo.some(x=>x.chosen[0].content.includes("🌋")));
});
