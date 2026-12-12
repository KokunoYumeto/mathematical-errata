# Earlier reports and open readings

[Catalogue](../README.md)

These registers include earlier proposals and reasons for keeping the printed wording. Some entries overlap the work index and each other. Their counts are separate from the main catalogue. Search them together with the catalogue using `python find.py --all` followed by one or more search terms.

## Open Logic Project

The [English review](logic.jsonl) groups 4,280 earlier reports. A catalogue ID links 7 entries by exact file, source identifiers and whitespace-normalized suggestion. For these the catalogue carries the detailed text. Other cross-references join records that share a file and at least one source identifier. Their wording, grouping and line numbers can differ. Rejected and unlocated notices have only reference information and any available source reading. Status labels describe the time of review.

Of these, 1,099 were rejected, 905 lacked a recoverable English quotation, 670 were classified as merged and 309 as changed upstream. The review also marked 1,107 as associated with open pull requests and 190 as new. A rejected or unsupported suggestion must not be used as evidence of an error.

Source SHA-256 a12a36ac7b4ae79ac18de7a9d8f1dcbbdc5f055f5fef97e7d9d78c55fa5a31c0

## The Stacks Project and OpenStax

An earlier Stacks review contains 10,461 readings in registers 1–6 and 8–12. Register 7 from that series is missing. The notes from the French translation below provide separate coverage of this part. Many are wording or notation proposals. Some recur in the [reviewed proposals](../works/stacks/README.md). Identifiers belong to the original reviews. Where the same ID labels different readings the suffix gives the register line. Withdrawals and explicit supersessions are marked. Two invalid JSON apostrophe escapes were decoded as literal apostrophes.

The [OpenStax](openstax.jsonl) file contains 304 proposals about [Prealgebra 2e](https://openstax.org/details/books/prealgebra-2e) at source commit 38cae454e644abf9f0a623e876994553881597c9. The source record identifies [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). The Stacks Project Authors and OpenStax authors retain credit for the works. The comparisons are AI-produced.

| Register | Readings | Source SHA-256 |
| --- | ---: | --- |
| [OpenStax](openstax.jsonl) | 304 | c49ad8596aa8188c9a62a0b791a764d4497cffd797e3debb634ab045a3098879 |
| [p01](p01.jsonl) | 1463 | 9b01d05fb5c2c1a514f5ca43c4b937469122141728e02f99b758924d90082778 |
| [p02](p02.jsonl) | 1446 | 845665d56f6d98b9d6ab74674850665bb075cec161549a6c9983212001936878 |
| [p03](p03.jsonl) | 1090 | 589358cccf25cb2bd2c74c6038834ed2449f3a547196528bc019d6f08cfdba24 |
| [p04](p04.jsonl) | 777 | ff90a5e89bfe5b8155bffb6938efc8823e18bc315a94d909030bb7a8ed7001f8 |
| [p05](p05.jsonl) | 1009 | 3cff8f67e2bc626acaccf05e45e23f33bdf9ea980ffc2049502f2437ebbd9b70 |
| [p06](p06.jsonl) | 605 | 2a89d89e8e1e755299636d947a8a41680a32096c6a975c80d3bdc9fba9fd1a8a |
| [p08](p08.jsonl) | 604 | dc88583f0bafca1b0b880c32d25e223e868152a34b9ccd20f487938fd618f74c |
| [p09](p09.jsonl) | 1470 | b6da732cc4fe9ba2b41470a0de0bc20e5157aff17cddd588701f5de33c75a57b |
| [p10](p10.jsonl) | 804 | 4364df651d1d4b47dc4e0665c3a4709af5f45e4b7fe1a3fb93c572246083c83c |
| [p11](p11.jsonl) | 629 | a0a9d53ae17e743dd05839c3c17d0512dccee26a1d4f21ea9c936cde1a33190f |
| [p12](p12.jsonl) | 564 | 3225af9c45722207edaf917c4dcff2ab695f41934ad35acae7e1b7a18e1349b4 |

## Pursuing Stacks

The [notes on the English text](../works/pursuing/README.md) include five passages with a correction in the source itself. The [Korean register](pursuing-ko.jsonl) gives 1,011 observations from the Korean translation of Alexander Grothendieck’s *Pursuing Stacks* in the [transcription by “the scrivener”](https://arxiv.org/abs/2111.01000v2). The notes are in Korean. The register gives the file and lines of the English text. It groups 23 repeated identifiers by passage and retains variant explanations. For 778 entries, the field `same_lines` identifies catalogue entries whose checked byte ranges fall on at least one of the same lines. Two observations on one line can concern different words or formulas.

SHA-256 of the register of Korean observations · 9a8772b425ea4a82ac218b314f2efd255c79d4376378aa827406ba03e7a70baf

## Notes from the French translation

The [French translation register](stacks-fr.md) contains 7,181 observations on 110 chapters. Explanations appear in English or French. These entries may overlap with the other Stacks registers and with one another.
