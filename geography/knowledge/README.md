# English Wikipedia country knowledge snapshot

The planned snapshot contains **one cleaned Markdown article per country** in
\`articles/<ISO>.md\` and a \`manifest.json\` listing exact Wikipedia revision
IDs, timestamps, permanent article URLs and SHA-256 hashes.

**Source:** English Wikipedia, https://en.wikipedia.org/
**License:** [Creative Commons Attribution-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-sa/4.0/).
**Attribution:** The Wikipedia contributors for each linked revision; use the
permanent URL in \`manifest.json\` to view that revision and its edit history.
**Changes:** The downloader transforms the revision-pinned article HTML into
readable Markdown, retaining headings, major prose, lists and selected
infobox facts; it omits layout/navigation, citation footnotes, images and
reference lists. This is an **adapted snapshot**, not a byte-identical raw dump.
The adapted article text is retained under CC BY-SA 4.0, independently of the
repository's Apache-2.0 source-code license.

To build the snapshot **once** (maintainer only):

\`\`\`powershell
python -m pip install beautifulsoup4
python scripts/fetch_wikipedia_knowledge.py
python scripts/validate_wikipedia_knowledge.py
\`\`\`

Review the downloaded files, then commit \`geography/knowledge/\`.
A reader cloning the repository should **not need to run the downloader**.
The regular \`python scripts/prepare_data.py --profile test\` command verifies
and consumes the committed snapshot, and downloads only FineWeb-Edu.

If the articles are not yet present, preparation intentionally fails with
a clear error rather than silently substituting a smaller synthetic corpus.
