# Geography knowledge

The [articles/](articles/) directory contains 194 cleaned English Wikipedia articles in Markdown, one per ISO country code. The fixed country list is in [../source/](../source/). The [manifest](manifest.json) records the article title, exact revision URL, retrieval date and SHA-256.

The source HTML was converted to Markdown, omitting navigation, some tables/footnotes and images. These files provide the knowledge from which CPT, SFT, DPO and evaluation examples were constructed.

The snapshot is already committed; readers do not need to download Wikipedia. See [dataset preparation](../dataset/README.md).

English Wikipedia contributors: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The revision links in the manifest provide attribution and contributor history. Wikidata structured data is CC0; original repository code is MIT. Preserve source files and manifests together.
