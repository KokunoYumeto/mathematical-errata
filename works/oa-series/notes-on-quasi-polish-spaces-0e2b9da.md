# Notes on quasi-Polish spaces

Ruiyuan Chen

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

4 documented

## OA7-C6-2025-04

**Documented** · incorrect subject

§7 Corollary 7.8 p. 10, opening words of the proof, both author and arXiv PDFs.

*Version*  
Notes on quasi-Polish spaces, 2021, arXiv:1809.07440v2, indexed PDF text · 2021, arXiv:1809.07440v2

**Reading or claim**

~~~~text
The proof assigns surjectivity to \(B\), a subset of \(Y\).
~~~~

**Correction or proposal**

~~~~text
Read the hypothesis as surjectivity of \(f\). The corollary is unchanged.
~~~~

**Evidence**

~~~~text
The displayed identity is \(B=f(f^{-1}(B))\), whose right side is always \(B\cap f(X)\). It relies on the surjectivity of the map \(f\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Checked on 15 December 2026 against an image of the printed page (Anthropic Claude Opus 5.5 at effort max): arXiv:1809.07440v2, p. 10, proof of Corollary 7.8: "Since B is surjective, B = f(f^{-1}(B))".

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2025-04

## OA7-C6-2025-01

**Documented** · missing separation requirement for the fibre assertion and category test

§7 Theorem 7.5 p. 9, first line of proof, compared with Proposition 2.1 and both author and arXiv copies.

*Version*  
Notes on quasi-Polish spaces, 2021, arXiv:1809.07440v2, indexed PDF text · 2021, arXiv:1809.07440v2

**Reading or claim**

~~~~text
The proof infers that singletons in the image are \(\Pi^0_2\) from second countability. The hypotheses do not impose a separation condition on the target.
~~~~

**Correction or proposal**

~~~~text
Require the image to be \(T_0\). Then its second countability and Proposition 2.1 apply to its points. Fibres are \(\Pi^0_2\) and are Baire by the completely Baire hypothesis. In Theorem 7.9 the target is quasi-Polish, hence \(T_0\), and in the current application each fibre is closed.
~~~~

**Evidence**

~~~~text
The indicator of the irrationals is a continuous open surjection from \(\mathbb R\) onto the indiscrete two-point space because both fibres are dense. This image is second countable with only two Borel sets. The rational fibre is countable with no isolated point and is meagre in itself. The irrational fibre is a nonempty Polish space and is nonmeagre in itself. Thus the nonmeagreness test for the entire source gives the singleton \(\{1\}\), which is not even Borel.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2025-01

## OA7-C6-2025-02

**Documented** · missing hypothesis carried over from Theorem 7.5

§7 Theorem 7.6(ii) p. 10, compared with Theorem 7.5.

*Version*  
Notes on quasi-Polish spaces, 2021, arXiv:1809.07440v2, indexed PDF text · 2021, arXiv:1809.07440v2

**Reading or claim**

~~~~text
The category tests for a set with the Baire property are claimed to have that property on the target without any separation requirement.
~~~~

**Correction or proposal**

~~~~text
It suffices here as well to require a \(T_0\) image, so that Theorem 7.5 applies as in the proof. The example concerns (ii), without disputing the forward exceptional-section assertion (i).
~~~~

**Evidence**

~~~~text
For the indicator of the irrationals onto the indiscrete pair, the nonmeagreness locus for \(\mathbb R\) is \(\{1\}\). The comeagreness locus for the empty set is \(\{0\}\). Neither has the Baire property since in the indiscrete target only the empty set is meagre and only the empty set and the whole space are open.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2025-02

## OA7-C6-2025-03

**Documented** · converse fails for unrestricted target spaces

§7 Theorem 7.6(iii) p. 10, converse implications.

*Version*  
Notes on quasi-Polish spaces, 2021, arXiv:1809.07440v2, indexed PDF text · 2021, arXiv:1809.07440v2

**Reading or claim**

~~~~text
Meagreness of the nonmeagreness locus and comeagreness of the comeagreness locus are used to infer the respective properties of the original set.
~~~~

**Correction or proposal**

~~~~text
The same \(T_0\) image qualification ensures the Baire fibres needed for the open-set identity in the converse. In particular each open nonempty trace is then nonmeagre in its fibre.
~~~~

**Evidence**

~~~~text
Take \(\mathbb R\to\mathbb R/\mathbb Q\) with the indiscrete target topology. It is continuous and open since each coset is dense. Every fibre is countable without isolated points, hence meagre in itself. The nonmeagreness locus for the entire real line is empty, although the line is nonmeagre. The comeagreness locus for the empty set is the full target, although the empty set is not comeagre in the line.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2025-03
