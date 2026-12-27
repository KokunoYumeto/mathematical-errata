# The catalogue's data

[Field guide](../README.md) · [Licence](../LICENSE) · [Sources](../SOURCES.md)

Every record of the catalogue is a JSON object with the same 17 fields; some records carry further fields, listed below. There are 36,328 records in 56 collections. The data are free to use for any purpose: see [LICENSE](../LICENSE) (CC0 1.0; short quotations from published works stay under their rights).

## Files

- [all.jsonl](all.jsonl): all 36,328 records, one JSON object per line, in the order of the collections' files, each with two derived fields, arxiv_id and doi.

- [all.csv](all.csv): the same records with the scalar fields only (the 17 fields, the two derived ones and decision_source, decision_key, other_source, other_key, argument_source, parallel_review); the list- and object-valued fields (comparison, edition_reading, argument_lines) are in all.jsonl.

- data/&lt;collection&gt;.jsonl: one file per collection, the records without the derived fields; the table at the end lists them.

- [categories.tsv](categories.tsv): every distinct value of category, with its count.

These four files are made by a script at each release from the per-collection files, which are the catalogue's own data; the script reads no record's text and changes none.

## Fields

| Field | Type | Records | Meaning |
| --- | --- | --- | --- |
| id | string | 36,328 | The record's identifier, unique in the catalogue; also the anchor of its entry (lower case). |
| collection | string | 36,328 | The collection the record belongs to; the per-collection file is data/<collection>.jsonl. |
| work | string | 36,328 | The title of the work the record is about. |
| authors | string | 36,328 | The work's authors, as recorded. |
| version | string | 36,328 | The edition, version or commit of the work that was read. |
| locator | string | 36,328 | Where in that version: section, page, line, equation or file. |
| category | string | 36,328 | The kind of point, in the words of the source that recorded it (free text; see data/categories.tsv). |
| status | string | 36,328 | One of seven values, defined below. |
| reading | string | 36,328 | The passage as printed, or the claim as read ("Reading or claim" on the entry page). |
| correction | string | 36,328 | The correction or proposed change; empty where none is proposed. |
| evidence | string | 36,328 | The reasons given and how the point was checked. |
| source | string | 36,328 | The key (src-...) of the record's source file in sources.json and SOURCES.md, which give its title, link, attribution and SHA-256. |
| source_key | string | 36,328 | The record's own key inside that source file. |
| url | string | 36,328 | A link to the original passage or record, at a fixed version where one exists; may be empty. |
| credit | string | 36,328 | Attribution: who found the point and who checked it, including the AI systems named by the record. |
| scope | string | 36,328 | What the record applies to (edition, assumptions, extent). |
| entry | string | 36,328 | The record's page and anchor in this repository (works/<collection>/<page>.md#<id>). |
| comparison | list | 111 | A list of comparisons with other notices of the same point, each with result, reference and comparison (text). |
| decision_source | string | 3,495 | The source file (src-...) of the review that decided the record's status. |
| decision_key | string | 3,495 | The record's key in that review. |
| other_source | string | 2,462 | A further source file (src-...) that records the same point. |
| other_key | string | 714 | The record's key in that further source. |
| edition_reading | object | 147 | The same point as read in a translated edition: an object with locator, reading, correction and related text. |
| argument_source | string | 3 | The source file (src-...) that holds the argument for the record. |
| argument_lines | list | 3 | The first and last line of that argument in its file. |
| parallel_review | string | 3 | The identifier of a parallel review of the same point. |
| arxiv_id | string | 3,207 non-empty | Derived here, not part of the record: the arXiv identifier found in url, work or version (first match, in that order), without its version suffix; empty where none is found. |
| doi | string | 770 non-empty | Derived here, not part of the record: the DOI found in url, work or version (first match, in that order); empty where none is found. |

All 17 fields are strings in every record; an empty string means the record has nothing there.

## Status

| status | Records | Meaning |
| --- | --- | --- |
| reported | 20,360 | The reader has identified a passage and explained a concern. The proposed reading is open to discussion. |
| documented | 6,020 | The entry includes an argument for the correction. Its scope depends on the assumptions and edition cited. |
| proposed | 3,815 | A proposed change to a specific text. It may concern exposition or typography. |
| unresolved | 2,840 | An ambiguity, uncertain reading or open question. |
| editorial | 2,810 | Style, notation, interpretation or clarification. Kept apart from claims of mathematical error. |
| historical | 352 | An erratum already recorded in the source tradition, including authors' own lists. |
| rejected | 131 | The review discarded the allegation. Any proposed replacement is recorded for identification only. |

## Category

category is free text, in the words of each source: there are 4,606 distinct values. The thirty most frequent are below; [categories.tsv](categories.tsv) has all of them with their counts.

| category | Records |
| --- | --- |
| printed reading | 6,000 |
| misprint in a formula | 4,731 |
| mathematics | 1,765 |
| Reading of the English text | 1,735 |
| faithful_error | 1,493 |
| misprint in a word | 1,383 |
| misprint of the original | 1,104 |
| typography or wording | 817 |
| corrected_in_target_not_reported | 782 |
| misprint | 722 |
| copyedit | 616 |
| ambiguity | 604 |
| source comparison | 504 |
| error in the mathematics | 445 |
| markup fix | 436 |
| recorded by the editors | 406 |
| notation | 398 |
| source defect correction | 392 |
| source-content-repair | 368 |
| resolved doubt | 326 |
| language | 302 |
| slip of the pen in a formula | 300 |
| misprint in a number | 280 |
| misprint_in_print | 273 |
| printing error | 272 |
| provenance | 265 |
| published errata | 242 |
| source correction | 211 |
| gap in a proof | 206 |
| typo that changes the mathematics | 203 |

## Derived identifiers

arxiv_id is the first arXiv identifier found by regular expression in url, then work, then version (new-style 2609.06428 and old-style math/9607215 forms, from arxiv.org addresses, "arXiv:" prefixes and arXiv DOIs), without the version suffix; the version read is in version. doi is the first DOI (10.xxxx/...) found the same way. Both are empty where nothing is found: 3,207 records have an arxiv_id and 770 a doi. They are found by pattern, not checked against arXiv or a DOI registry.

## Collections

| Collection | Records |
| --- | --- |
| [abel](abel.jsonl) | 384 |
| [ai-results](ai-results.jsonl) | 534 |
| [analysis](analysis.jsonl) | 15 |
| [bianchi](bianchi.jsonl) | 688 |
| [brenner](brenner.jsonl) | 190 |
| [brin](brin.jsonl) | 318 |
| [calculus](calculus.jsonl) | 905 |
| [cantor](cantor.jsonl) | 338 |
| [classics](classics.jsonl) | 3,191 |
| [collatz](collatz.jsonl) | 156 |
| [dedekind](dedekind.jsonl) | 132 |
| [ega](ega.jsonl) | 225 |
| [ega-i](ega-i.jsonl) | 52 |
| [ega-readings](ega-readings.jsonl) | 1,233 |
| [enriques](enriques.jsonl) | 1,275 |
| [erdman](erdman.jsonl) | 267 |
| [fremlin](fremlin.jsonl) | 420 |
| [french](french.jsonl) | 4,600 |
| [frobenius](frobenius.jsonl) | 798 |
| [galois](galois.jsonl) | 91 |
| [gauss-c3](gauss-c3.jsonl) | 15 |
| [gauss-werke](gauss-werke.jsonl) | 765 |
| [gelfand](gelfand.jsonl) | 2,416 |
| [gordan](gordan.jsonl) | 1,141 |
| [hausdorff](hausdorff.jsonl) | 62 |
| [human-proof](human-proof.jsonl) | 3 |
| [illusie](illusie.jsonl) | 1 |
| [lebl](lebl.jsonl) | 261 |
| [lega](lega.jsonl) | 160 |
| [levin](levin.jsonl) | 43 |
| [li](li.jsonl) | 142 |
| [logic](logic.jsonl) | 1,297 |
| [oa-series](oa-series.jsonl) | 1,923 |
| [operators](operators.jsonl) | 160 |
| [papers](papers.jsonl) | 105 |
| [pde](pde.jsonl) | 500 |
| [pde-series](pde-series.jsonl) | 753 |
| [printing](printing.jsonl) | 1,106 |
| [probability](probability.jsonl) | 424 |
| [pursuing](pursuing.jsonl) | 1,741 |
| [resolution](resolution.jsonl) | 747 |
| [s4](s4.jsonl) | 12 |
| [s6-notes](s6-notes.jsonl) | 65 |
| [s6-runs](s6-runs.jsonl) | 94 |
| [schlicker](schlicker.jsonl) | 272 |
| [sga5](sga5.jsonl) | 117 |
| [sga6](sga6.jsonl) | 78 |
| [sga7](sga7.jsonl) | 2,281 |
| [stacks](stacks.jsonl) | 2,482 |
| [stacks-studies](stacks-studies.jsonl) | 94 |
| [stratifications](stratifications.jsonl) | 3 |
| [studies](studies.jsonl) | 51 |
| [surfaces](surfaces.jsonl) | 42 |
| [tomes](tomes.jsonl) | 1,071 |
| [umbral-hopf](umbral-hopf.jsonl) | 7 |
| [vpvnp](vpvnp.jsonl) | 82 |
