"""Load the frozen world-v1 corpus without regenerating any training text.

The compact shards store each factual question once, its SFT completion, explicit
DPO chosen/rejected strings, held-out evaluation rows, and CPT source line ranges.
Shared provenance is expanded from the pinned article manifest.
"""
from __future__ import annotations
from functools import lru_cache
import json
import hashlib
import re
import unicodedata
from pathlib import Path
from scripts.dataset_utils import read_jsonl, sha256
from scripts.wikipedia_knowledge import COUNTRIES, KNOWLEDGE, countries

PILOT_CODES = ("FR", "VN", "US")
VERSION = "world-v1"
STAGES = ("cpt", "sft", "dpo", "eval")
FOLDERS = {"cpt": "cpt", "sft": "sft", "dpo": "dpo/geography", "eval": "eval"}


# FMg V.4 (mixture scope): expand all or validate explicit ISO codes, preserving deterministic selection order.
def resolve_countries(values, source=COUNTRIES):
    """Accept 'all' alone or explicit ISO codes; preserve deterministic index order."""
    vals = tuple(str(x).strip().upper() for x in values)
    allowed = tuple(r["iso_alpha2"] for r in countries(source))
    if vals == ("ALL",):
        return allowed
    if not vals or "ALL" in vals or len(set(vals)) != len(vals):
        raise ValueError("Use --countries all alone or unique ISO country codes")
    unknown = sorted(set(vals) - set(allowed))
    if unknown:
        raise ValueError(f"Unknown country codes: {unknown}")
    return vals


# FMg V.2 (provenance): compare Git blob identities, accepting either original bytes or their LF-normalized representation for checkout portability.
def git_blob_matches(path, expected):
    raw = Path(path).read_bytes()
    # Compute a Git blob SHA-1 including the object header and byte length, not just the content digest.
    def identity(data):
        return hashlib.sha1(b"blob " + str(len(data)).encode("ascii") + b"\0" + data).hexdigest()
    return expected in (identity(raw), identity(raw.replace(b"\r\n", b"\n")))


# Choose complete-country bundles when the requested scope extends beyond the individual pilot files.
def world_scope(selected):
    return bool(set(selected) - set(PILOT_CODES))


# FMg V.3: canonicalize Unicode, casing and word boundaries for duplicate/evidence comparisons.
def norm(s):
    return " ".join(re.findall(r"[^\W_]+", unicodedata.normalize("NFKC", s).casefold()))


# Normalize whitespace around punctuation in a source extract without rewriting its factual wording.
def clean(s):
    return re.sub(r"\s+([,.!?;:])", r"\1", " ".join(s.split())).strip()


@lru_cache(maxsize=2)
# FMg V.2-V.3: cache verified compact shards; check source identity, shard hashes and complete country coverage before expansion.
def load_world(raw: Path):
    """Read all frozen shards and fail closed for incomplete/changed corpus."""
    folder = raw / "world_v1"
    manifest = json.loads((folder / "manifest.json").read_text(encoding="utf-8"))
    if manifest.get("version") != VERSION or not manifest.get("complete"):
        raise ValueError("World dataset freeze is not complete")
    root = raw.parent / "knowledge"
    source = raw.parent / "source/countries.jsonl"
    article_manifest = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
    if manifest.get("country_source_sha256") != sha256(source):
        raise ValueError("World dataset source index changed")
    if not git_blob_matches(root / "manifest.json", manifest.get("knowledge_manifest_git_blob_sha1")):
        raise ValueError("World dataset knowledge snapshot changed")
    expected = {r["iso_alpha2"] for r in countries(source)} - {"FR"}
    shards = manifest["shards"]
    if set(shards) != {p.name for p in folder.glob("shard_*.json")}:
        raise ValueError("World dataset shard set mismatch")
    result = {}
    for filename, spec in shards.items():
        path = folder / filename
        # Git blob fingerprints are frozen alongside the generated corpus.
        if not git_blob_matches(path, spec["git_blob_sha1"]):
            raise ValueError(f"World shard fingerprint mismatch: {filename}")
        obj = json.loads(path.read_text(encoding="utf-8"))
        if obj.get("version") != VERSION or obj.get("source_commit") != manifest["source_commit"]:
            raise ValueError(f"World shard lineage mismatch: {filename}")
        if [b["country"] for b in obj["countries"]] != spec["countries"]:
            raise ValueError(f"World shard country list mismatch: {filename}")
        for bundle in obj["countries"]:
            code = bundle["country"]
            if code in result:
                raise ValueError(f"Duplicate world bundle: {code}")
            entry = article_manifest["articles"][code]
            if (bundle["article_sha256"] != entry["sha256"] or bundle["revision_id"] != entry["revision_id"]
                    or bundle["permalink"] != entry["permalink"]):
                raise ValueError(f"{code}: frozen article provenance mismatch")
            result[code] = bundle
    if set(result) != expected:
        raise ValueError(f"World dataset country coverage mismatch: missing={sorted(expected-set(result))}, extra={sorted(set(result)-expected)}")
    return result


@lru_cache(maxsize=200)
# FMg V.2-V.4, V.6: expand one country's frozen records into CPT passages, SFT completions, DPO pairs and evaluation examples while preserving source evidence and split integrity.
def load_country(raw: Path, code: str, *, world=False):
    """Return stage rows for one country; pilot FR always remains untouched."""
    if code == "FR" or not world:
        if world:
            load_world(raw)
            frozen = json.loads((raw / "world_v1/manifest.json").read_text(encoding="utf-8"))["france_pilot_git_blobs"]
            for stage in STAGES:
                if not git_blob_matches(raw / FOLDERS[stage] / f"{code}.jsonl", frozen[stage]):
                    raise ValueError(f"France {stage}: pilot dataset changed since world freeze")
        return {stage: read_jsonl(raw / FOLDERS[stage] / f"{code}.jsonl") for stage in STAGES}
    b = load_world(raw)[code]
    root = raw.parent / "knowledge"
    source = raw.parent / "source/countries.jsonl"
    article_path = root / "articles" / f"{code}.md"
    if sha256(article_path) != b["article_sha256"]:
        raise ValueError(f"{code}: article content differs from frozen source")
    lines = article_path.read_text(encoding="utf-8").split("\n")
    index = {r["iso_alpha2"]: r for r in countries(source)}
    country = index[code]
    base = {"country_code": code, "knowledge_file": f"geography/knowledge/articles/{code}.md",
            "wikipedia_revision_id": b["revision_id"], "wikipedia_permalink": b["permalink"],
            "knowledge_article_sha256": b["article_sha256"], "license": "CC-BY-SA-4.0"}
    # Validate evidence line bounds and extract the corresponding text from the pinned article.
    def check_span(ev):
        a, z = ev.get("line_start"), ev.get("line_end")
        if not isinstance(a, int) or not isinstance(z, int) or not 1 <= a <= z <= len(lines):
            raise ValueError(f"{code}: invalid evidence line span {a}-{z}")
        return clean(" ".join(lines[a-1:z]))
    # FMg V.2: verify the fact against the canonical country index or the referenced article span and attach the source revision.
    def provenance(f):
        ev = f["ev"]
        if "source_file" in ev:
            if ev["source_file"] != "geography/source/countries.jsonl":
                raise ValueError(f"{code}: invalid canonical source")
            if f["id"] == "capital":
                values = [x["name"].rstrip(".") for x in country["capitals"]]
            elif f["id"] == "continent":
                values = country["continents"]
            else:
                raise ValueError(f"{code}: unknown canonical fact")
            if not values or any(norm(v) not in norm(f["answer"]) for v in values):
                raise ValueError(f"{code}: canonical answer differs from country index")
        else:
            excerpt = ev.get("excerpt")
            passage = check_span(ev)
            if excerpt and norm(excerpt) not in norm(passage):
                raise ValueError(f"{code}: source excerpt absent: {f['id']}")
            if f["id"].startswith(("detail-", "overview-")) and norm(f["answer"]) not in norm(passage):
                raise ValueError(f"{code}: factual answer absent from source span: {f['id']}")
        return {**base, **ev}
    # Create shared metadata and structured user prompt for a source-grounded fact.
    def fact_fields(f):
        return {"country_code":code, "section":f["section"], "subsection":f.get("subsection",""),
                "topic":f["topic"], "fact_id":f"{code}:world-v1:{f['id']}",
                "prompt":[{"role":"user","content":f["question"]}],
                "factual_answer":f["answer"], "evidence":provenance(f),
                "review_status":"automatic_source_grounded_requires_human_review",
                "source_revision_id":b["revision_id"], "source_permalink":b["permalink"]}
    # Wrap response text as an assistant message for the post-training datasets.
    def msg(text):
        return [{"role":"assistant","content":text}]
    cpt, sft, dpo, evaluation = [], [], [], []
    seen_passages = set()
    for p in b["cpt"]:
        content = check_span(p)
        if norm(content) in seen_passages:
            raise ValueError(f"{code}: duplicate CPT passage")
        seen_passages.add(norm(content))
        heading = " / ".join(p.get(k,"") for k in ("section","subsection","minor") if p.get(k))
        cpt.append({"id":f"cpt-{code}-world-v1-{p['id']}", "country_code":code,
                    "split":p["split"], "section":p["section"], "subsection":p["subsection"], "minor":p["minor"],
                    "text":f"{country['name']} — {heading}\n{content}", "evidence":{**base,**p},
                    "review_status":"source_paragraph"})
    by_id = {}
    for f in b["sft"]:
        if f["id"] in by_id:
            raise ValueError(f"{code}: duplicate SFT fact ID")
        by_id[f["id"]] = f
        if f["style"] == "direct_factual":
            valid = f["completion"] == f["answer"]
        elif f["style"] == "contextual_humor":
            valid = f["completion"].startswith(f["answer"]+" ")
        else:
            valid = False
        if not valid:
            raise ValueError(f"{code}: SFT factual prefix/style mismatch")
        sft.append({**fact_fields(f),"id":f"sft-{code}-world-v1-{f['id']}",
                    "split":f["split"],"completion":msg(f["completion"]),"style":f["style"]})
    for p in b["dpo"]:
        f = by_id[p["id"]]
        if p["split"] != f["split"]:
            raise ValueError(f"{code}: SFT/DPO fact split mismatch")
        a, c, r = f["answer"], p["chosen"], p["rejected"]
        style = p["style"]
        valid = c == a and r != a if style == "factual_accuracy" else (
            c.startswith(a+" ") and r == a if style == "contextual_humor" else (
            c.startswith(a+" ") and r.startswith(a+" ") and r != c if style == "avoid_forced_humor" else False))
        if not valid:
            raise ValueError(f"{code}: invalid DPO preference structure")
        dpo.append({**fact_fields(f),"id":f"dpo-{code}-world-v1-{p['id']}",
                    "split":p["split"],"chosen":msg(c),"rejected":msg(r),"style":style,
                    "preference_reason":style,"source_sft_id":f"sft-{code}-world-v1-{f['id']}"})
    for f in b["eval"]:
        if f["id"] in by_id:
            raise ValueError(f"{code}: evaluation fact leaks into SFT")
        evaluation.append({**fact_fields(f),"id":f"eval-{code}-world-v1-{f['id']}",
                           "reference_answer":f["answer"],"expected_answers":[f["answer"]],
                           "training_use":False,"evaluation_type":"source_grounded_manual"})
    for stage, rows in (("cpt",cpt),("sft",sft),("dpo",dpo)):
        if {r["split"] for r in rows} != {"train","validation"}:
            raise ValueError(f"{code}/{stage}: missing split")
        if len({r["id"] for r in rows}) != len(rows):
            raise ValueError(f"{code}/{stage}: duplicate IDs")
    questions = [norm(r["prompt"][0]["content"]) for r in sft+evaluation]
    if len(set(questions)) != len(questions):
        raise ValueError(f"{code}: normalized question overlap")
    # Group isolation includes the entire source paragraph, not just fact IDs.
    # FMg V.3, V.7: collect source paragraph anchors to detect overlap across supervised splits.
    def anchors(rows):
        return {r["evidence"]["line_start"] for r in rows if "line_start" in r["evidence"]}
    tr = anchors([r for r in sft if r["split"]=="train"])
    va = anchors([r for r in sft if r["split"]=="validation"])
    ev = anchors(evaluation)
    if tr & va or tr & ev or va & ev:
        raise ValueError(f"{code}: source paragraph overlap across supervised splits")
    if not evaluation:
        raise ValueError(f"{code}: empty evaluation dataset")
    return {"cpt":cpt,"sft":sft,"dpo":dpo,"eval":evaluation}


# Return the selected stage's records grouped by country using the appropriate frozen data representation.
def load_stage(raw: Path, stage, selected):
    world = world_scope(selected)
    return {code: load_country(raw,code,world=world)[stage] for code in selected}
