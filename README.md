# Mathematical errata

This repository collects errors and proposed corrections in mathematics papers, books and lecture notes. The reports come from our work checking proofs, preparing editions and translating mathematical texts. It also brings together corrections published by the original authors.

Some errors change which cases a theorem covers. Others affect a step in the proof, a formula, or just the wording. Each entry points to the passage in a particular version and gives the available evidence and proposed repair. The catalogue distinguishes errors in the original from slips in a transcription or translation.

For example, [Theorem 5.1 in *Frobenius and valuation rings*](works/resolution/frobenius-and-valuation-rings-a822c77.md#res-ds2) was stated too broadly. The entry gives a counterexample and explains which implications survive in Datta and Smith’s correction.

[Browse by work](WORKS.md) · [Source records](SOURCES.md) · [Search all entries](#search) · [Data files](data/)

**4,734 records** in 12 collections. The counts include proposals, historical notices and decisions against making a change. Several records may discuss the same passage. They do not measure newly discovered errors.

## Collections

| Collection | Reports and notices | Editorial | Unresolved | Rejected |
| --- | ---: | ---: | ---: | ---: |
| [Crystalline cohomology and stratifications](works/stratifications/README.md) | 3 | 0 | 0 | 0 |
| [Erdman · Functional Analysis and Operator Algebras](works/erdman/README.md) | 216 | 36 | 0 | 15 |
| [Galois · Œuvres mathématiques](works/galois/README.md) | 36 | 0 | 0 | 0 |
| [Grothendieck and Dieudonné · Éléments de géométrie algébrique](works/ega/README.md) | 221 | 0 | 0 | 0 |
| [Illusie · Complexe cotangent et déformations](works/illusie/README.md) | 1 | 0 | 0 | 0 |
| [Levin · Discrete Mathematics](works/levin/README.md) | 43 | 0 | 0 | 0 |
| [Open Logic Project · English text](works/logic/README.md) | 1,297 | 0 | 0 | 0 |
| [Resolution of singularities and related literature](works/resolution/README.md) | 319 | 0 | 0 | 0 |
| [Stacks Project · findings by tag](works/stacks-studies/README.md) | 48 | 0 | 0 | 0 |
| [Stacks Project · proposed source changes](works/stacks/README.md) | 1,520 | 784 | 0 | 0 |
| [Séminaire de géométrie algébrique 5](works/sga5/README.md) | 79 | 11 | 24 | 3 |
| [Séminaire de géométrie algébrique 6](works/sga6/README.md) | 39 | 4 | 35 | 0 |

## Reading a record

Start with the exact source version. The reading may be a quotation, a restatement of the claim, or a note comparing two readings. The correction and evidence fields preserve the original mathematical notation. A blank field means the underlying record did not supply a separate value. A gap in one proof can leave the result true.

- **Documented** (356)  
  The project recorded a defect and supporting argument. Inspect the cited evidence before relying on the proposed repair.
- **Reported** (1,682)  
  The source review flags a passage and describes the problem. This category makes no claim of acceptance.
- **Proposed** (1,520)  
  A proposed change to a specific text. It may concern exposition or typography.
- **Historical** (264)  
  An erratum already recorded in the source tradition, including authors’ own lists.
- **Editorial** (835)  
  Style, notation, interpretation or clarification. Kept apart from claims of mathematical error.
- **Unresolved** (59)  
  An ambiguity, uncertain reading or open question.
- **Rejected** (18)  
  The review discarded the allegation. Any proposed replacement is recorded for identification only.

## Search

With a local copy, use Python 3 to search the entire catalogue. The search folds accents and matches all supplied terms. Add --full to see the argument and the source.

~~~sh
python find.py "missing hypothesis" --full
python find.py 07P2
python find.py "Granville" --collection resolution
python find.py --status rejected
~~~

The JSON Lines files have one record per line. Each entry has a stable ID, a human-readable page, a source key and a fingerprinted comparison file in [sources.json](sources.json). The comparison file is the record of the finding. The version field identifies the text being discussed.

## Attribution and scope

This index was assembled by OpenAI GPT-6.3 Astra at reasoning effort max from earlier AI-produced reviews, published errata and human contributions. Where earlier reporters are identified, the entries retain their credit. Authors of the cited works are not presumed to have endorsed the changes. A record is evidence about the stated edition and carries no implication about later editions. The cited works and quoted passages retain their own rights.
