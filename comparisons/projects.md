# Comparison with the Stacks Project and Open Logic

[Comparison overview](README.md) · [Stacks results](stacks-results.tsv) · [Individual edits](stacks-operations.tsv) · [Open Logic passages](open-logic.tsv) · [Open Logic pull requests](open-logic-proposals.tsv)

## Stacks Project

The comparison covers 2,304 proposals in 38 chapters. It compares the [source used for the proposals](https://github.com/stacks/stacks-project/tree/a04446e57ec1fbc252a871afcec7752fb2807b14) with the [text on 12 December 2026](https://github.com/stacks/stacks-project/tree/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0). The earlier registers are outside these totals.

| Text at the cited location | Records |
| --- | ---: |
| Earlier wording | 2,199 |
| Proposed wording | 10 |
| Changed or ambiguous context | 35 |
| No original byte range | 60 |

The ten matches below identify wording present in the later text. They provide no information about how the wording came to be adopted.

| Proposal | Later text |
| --- | --- |
| [MC-STK-ERR-0899](../works/stacks/stacks-project-derived-e881ba3.md#mc-stk-err-0899) | [derived.tex · 11745](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/derived.tex#L11745) |
| [MC-STK-ERR-0900](../works/stacks/stacks-project-derived-e881ba3.md#mc-stk-err-0900) | [derived.tex · 11891](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/derived.tex#L11891) |
| [MC-STK-ERR-1533](../works/stacks/stacks-project-more-groupoids-014bf36.md#mc-stk-err-1533) | [more-groupoids.tex · 1083](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/more-groupoids.tex#L1083) |
| [MC-STK-ERR-1302](../works/stacks/stacks-project-sites-cohomology-bac43bf.md#mc-stk-err-1302) | [sites-cohomology.tex · 11197](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/sites-cohomology.tex#L11197) |
| [MC-STK-ERR-1303](../works/stacks/stacks-project-sites-cohomology-bac43bf.md#mc-stk-err-1303) | [sites-cohomology.tex · 11341](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/sites-cohomology.tex#L11341) |
| [MC-STK-ERR-1305](../works/stacks/stacks-project-sites-cohomology-bac43bf.md#mc-stk-err-1305) | [sites-cohomology.tex · 11353](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/sites-cohomology.tex#L11353) |
| [MC-STK-ERR-1306](../works/stacks/stacks-project-sites-cohomology-bac43bf.md#mc-stk-err-1306) | [sites-cohomology.tex · 11510](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/sites-cohomology.tex#L11510) |
| [MC-STK-ERR-1307](../works/stacks/stacks-project-sites-cohomology-bac43bf.md#mc-stk-err-1307) | [sites-cohomology.tex · 11663](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/sites-cohomology.tex#L11663) |
| [MC-STK-ERR-1309](../works/stacks/stacks-project-sites-cohomology-bac43bf.md#mc-stk-err-1309) | [sites-cohomology.tex · 11734](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/sites-cohomology.tex#L11734) |
| [MC-STK-ERR-0207](../works/stacks/stacks-project-sites-2268fde.md#mc-stk-err-0207) | [sites.tex · 8204,8220](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/sites.tex#L8204) |

The 2,749 individual edits were checked against the exact original bytes. For each edit the comparison tested up to 96 bytes of surrounding text on each side, then 48, 24 and 16. The original context had to identify a unique location. The later chapter had to yield a single match across both readings. The earlier wording matched 2,678 times, the proposed wording matched 16 times and 55 contexts remained uncertain. A record with several edits needs all of them to agree for a complete match.

## Open Logic Project

The [source used for the observations](https://github.com/OpenLogicProject/OpenLogic/tree/a699128f273f258ed289b7219c29db3a037c4877) and the version retrieved for the comparison were the same revision. In the 404 files, 120 of 1,297 excerpts appeared literally at the cited line. A further 548 matched the passage after whitespace normalization. For 629, the search found the text in the file but could not confirm the cited lines. The line references need further checking.

All 15 associated pull requests were open at the time of comparison. They used different base revisions. Of 1,252 links from observations to proposals, 936 shared a file only, 255 involved removal of the numbered line, and 61 also had the text among the lines removed. These are clues for locating a change. The comparison does not establish that any particular correction was accepted.
