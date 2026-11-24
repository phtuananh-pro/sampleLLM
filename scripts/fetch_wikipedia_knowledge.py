#!/usr/bin/env python3
"""ONE-TIME maintainer operation: download 194 revision-pinned Wikipedia articles.

Uses Wikidata sitelinks only to resolve the correct English article title for
each existing country Q-ID. Fetches a specific Wikipedia oldid and renders a
readable Markdown snapshot. No other pages/links are followed.

The resulting Markdown is an adapted CC BY-SA 4.0 work, not Apache-2.0 code.
Each article's permalink/revision and byte SHA are in manifest.json.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

try:
    from bs4 import BeautifulSoup
except ImportError as error:
    raise SystemExit("One-time maintainer dependency missing: python -m pip install beautifulsoup4") from error

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.wikipedia_knowledge import COUNTRIES, KNOWLEDGE, countries, sha256

WIKIDATA_API = "https://www.wikidata.org/w/api.php"
WIKIPEDIA_API = "https://en.wikipedia.org/w/api.php"
VERSION = "wikipedia-markdown-v1"
SKIP_SECTIONS = {"references", "notes", "see also", "external links", "bibliography",
                 "further reading", "sources", "citations"}
DEFAULT_AGENT = ("sampleLLM-WikipediaSnapshot/1.0 "
                 "(https://github.com/phtuananh-pro/sampleLLM; contact via GitHub Issues)")


def timestamp() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def api_json(endpoint: str, params: dict[str, str], user_agent: str,
             delay: float = 1.0, attempts: int = 5) -> dict:
    """Sequential API requests with maxlag and bounded backoff."""
    query = {"format": "json", "formatversion": "2", "maxlag": "5", **params}
    url = endpoint + "?" + urllib.parse.urlencode(query)
    for attempt in range(attempts):
        try:
            request = urllib.request.Request(
                url, headers={"User-Agent": user_agent, "Api-User-Agent": user_agent,
                              "Accept": "application/json"}
            )
            with urllib.request.urlopen(request, timeout=90) as response:
                payload = json.loads(response.read().decode("utf-8"))
            if "error" not in payload:
                time.sleep(delay)
                return payload
            code = payload["error"].get("code", "")
            if code not in {"maxlag", "ratelimited", "readonly"}:
                raise ValueError(f"Wikimedia API error: {payload['error']}")
        except urllib.error.HTTPError as error:
            if error.code not in {429, 500, 502, 503, 504}:
                raise
            delay_hint = error.headers.get("Retry-After")
            if delay_hint and delay_hint.isdigit():
                time.sleep(min(120, int(delay_hint)))
        except (urllib.error.URLError, TimeoutError):
            if attempt == attempts - 1:
                raise
        if attempt == attempts - 1:
            raise RuntimeError(f"Wikimedia API throttled after {attempts} attempts: {endpoint}")
        time.sleep(min(60, 2 ** (attempt + 2)))
    raise AssertionError("unreachable")


def sitelinks(rows: list[dict], user_agent: str, delay: float) -> dict[str, str]:
    mapping = {}
    for start in range(0, len(rows), 40):
        batch = rows[start:start + 40]
        ids = "|".join(row["wikidata_id"] for row in batch)
        payload = api_json(WIKIDATA_API, {
            "action": "wbgetentities", "ids": ids, "props": "sitelinks",
            "sitefilter": "enwiki",
        }, user_agent, delay)
        entities = payload.get("entities", {})
        for row in batch:
            entity = entities.get(row["wikidata_id"], {})
            title = entity.get("sitelinks", {}).get("enwiki", {}).get("title")
            if not title:
                raise ValueError(f"{row['iso_alpha2']}: no English Wikipedia sitelink")
            mapping[row["iso_alpha2"]] = title
    return mapping


def latest_revision(title: str, user_agent: str, delay: float) -> tuple[int, str, str]:
    data = api_json(WIKIPEDIA_API, {
        "action": "query", "prop": "revisions", "rvprop": "ids|timestamp",
        "rvlimit": "1", "titles": title, "redirects": "1",
    }, user_agent, delay)
    pages = data.get("query", {}).get("pages", [])
    if len(pages) != 1 or "missing" in pages[0] or not pages[0].get("revisions"):
        raise ValueError(f"Missing Wikipedia article or revision: {title!r}")
    page = pages[0]
    rev = page["revisions"][0]
    return int(rev["revid"]), rev["timestamp"], page["title"]


def pinned_html(revision: int, user_agent: str, delay: float) -> str:
    data = api_json(WIKIPEDIA_API, {
        "action": "parse", "oldid": str(revision), "prop": "text",
    }, user_agent, delay)
    markup = data.get("parse", {}).get("text")
    if isinstance(markup, dict):
        markup = markup.get("*")
    if not isinstance(markup, str) or not markup:
        raise ValueError(f"Empty HTML for revision {revision}")
    return markup


def clean_text(node) -> str:
    return re.sub(r"\s+", " ", node.get_text(" ", strip=True)).strip()


def html_to_markdown(markup: str, title: str) -> str:
    """Keep article paragraphs, headings, lists and readable infobox facts.

    Remove navigation and reference markers, not content by country names.
    HTML conversion intentionally changes presentation; provenance identifies
    this as a derivative, not a byte-for-byte Wikipedia source file.
    """
    soup = BeautifulSoup(markup, "html.parser")
    root = soup.select_one(".mw-parser-output") or soup
    for selector in (
        "script", "style", "sup.reference", ".mw-editsection", ".hatnote",
        ".navbox", ".vertical-navbox", ".reflist", ".metadata", ".noprint",
        ".mw-empty-elt", ".mw-cite-backlink", "table.sidebar", "table.ambox",
        "table.wikitable", "figure", ".thumb", ".mw-references-wrap"
    ):
        for node in root.select(selector):
            node.decompose()
    lines = [f"# {title}", ""]
    suppressed = False
    for node in root.find_all(["h2", "h3", "h4", "p", "ul", "ol", "table"]):
        if node.find_parent(["table", "ul", "ol", "p"]) is not None:
            continue
        if node.name in ("h2", "h3", "h4"):
            label = clean_text(node).replace("[ edit ]", "").strip()
            suppressed = label.casefold().rstrip(":") in SKIP_SECTIONS
            if label and not suppressed:
                lines.extend(["", "#" * int(node.name[1]) + " " + label, ""])
            continue
        if suppressed:
            continue
        if node.name == "table":
            if "infobox" not in (node.get("class") or []):
                continue
            for tr in node.select("tr"):
                head = tr.find("th")
                cell = tr.find("td")
                if head and cell:
                    key, value = clean_text(head), clean_text(cell)
                    if key and value and len(value) < 700:
                        lines.append(f"- {key}: {value}")
            continue
        if node.name in ("ul", "ol"):
            for li in node.find_all("li", recursive=False):
                value = clean_text(li)
                if value and len(value) < 1500:
                    lines.append("- " + value)
            lines.append("")
            continue
        value = clean_text(node)
        if len(value) > 25:
            lines.extend([value, ""])
    content = "\n".join(lines).rstrip() + "\n"
    if len(content) < 500:
        raise ValueError(f"Wikipedia article {title!r} produced <500 characters; review HTML extraction")
    return content


def snapshot(rows: list[dict], root: Path, user_agent: str, delay: float,
             limit: int | None = None, force: bool = False) -> dict:
    titles = sitelinks(rows, user_agent, delay)
    manifest_path = root / "manifest.json"
    origin = sha256(COUNTRIES)
    if manifest_path.is_file():
        existing = json.loads(manifest_path.read_text(encoding="utf-8"))
        if existing.get("country_source_sha256") != origin:
            raise ValueError("Country index changed: move old knowledge snapshot aside before rebuilding")
    else:
        existing = {}
    entries = dict(existing.get("articles", {}))
    root.joinpath("articles").mkdir(parents=True, exist_ok=True)
    selected = rows if limit is None else rows[:limit]
    for i, country in enumerate(selected, 1):
        code = country["iso_alpha2"]
        filename = root / "articles" / f"{code}.md"
        cached = entries.get(code, {})
        if (not force and filename.is_file() and cached.get("sha256") == sha256(filename)
                and cached.get("wikidata_id") == country["wikidata_id"]):
            print(f"[{i}/{len(selected)}] {code}: cached", flush=True)
            continue
        revision, updated, title = latest_revision(titles[code], user_agent, delay)
        markdown = html_to_markdown(pinned_html(revision, user_agent, delay), title)
        filename.write_text(markdown, encoding="utf-8", newline="\n")
        entries[code] = {
            "wikidata_id": country["wikidata_id"],
            "title": title,
            "revision_id": revision,
            "revision_timestamp": updated,
            "permalink": f"https://en.wikipedia.org/w/index.php?oldid={revision}",
            "sha256": sha256(filename),
            "characters": len(markdown),
            "retrieved_at_utc": timestamp(),
        }
        result = {
            "source": "English Wikipedia",
            "license": "CC-BY-SA-4.0",
            "transform": VERSION,
            "country_source_sha256": origin,
            "articles": dict(sorted(entries.items())),
            "complete": set(entries) == {row["iso_alpha2"] for row in rows},
        }
        temp = manifest_path.with_suffix(".json.tmp")
        temp.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        temp.replace(manifest_path)
        print(f"[{i}/{len(selected)}] {code}: {title} oldid={revision} chars={len(markdown)}", flush=True)
    return json.loads(manifest_path.read_text(encoding="utf-8"))


def main() -> None:
    ap = argparse.ArgumentParser(description="Fetch a revision-pinned English Wikipedia article for each country")
    ap.add_argument("--user-agent", default=DEFAULT_AGENT, help="Descriptive tool name and genuine contact URL/email")
    ap.add_argument("--delay", type=float, default=1.0, help="minimum seconds between requests")
    ap.add_argument("--limit", type=int, help="download N countries for a maintainer preview, then resume without --limit")
    ap.add_argument("--force", action="store_true", help="intentionally refresh existing saved revisions")
    args = ap.parse_args()
    if args.delay < 0.5 or (args.limit is not None and args.limit < 1):
        ap.error("delay must be >= 0.5 and limit >= 1")
    rows = countries()
    result = snapshot(rows, KNOWLEDGE, args.user_agent, args.delay, args.limit, args.force)
    print(f"Saved {len(result['articles'])}/{len(rows)} articles; complete={result['complete']}")
    if not result["complete"]:
        print("Run again without --limit, then review and commit geography/knowledge/.")
    else:
        print("Review geography/knowledge/articles/, then git add geography/knowledge && git commit.")


if __name__ == "__main__":
    main()
