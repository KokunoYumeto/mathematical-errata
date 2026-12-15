# Lectures on Analysis

John Roe

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented

## OA7-C6-2115-05

**Documented** · continuity in seminorm domination

Definition 14.6, Proposition 14.7(b), proof pp. 76–77, plain lines 3635–3646 and 3679–3696, mathematical lines 2684–2691 and 2739–2750.

*Version*  
John Roe, Lectures on Analysis (2005–2009), Lecture 14 in the Penn State copy. Compared the mathematical and plain online readings of the PDF. Symbol discrepancies here describe those readings only. · 2005–2009

**Reading or claim**

~~~~text
The proof chooses continuous norming functionals dominated by the seminorms, which uses continuity of those seminorms as in Definition 14.6.
~~~~

**Correction or proposal**

~~~~text
Keep the continuity qualification when using the topological assertion. For the algebraic formula with arbitrary seminorms use the dominated extension form of Hahn–Banach, with no continuity claim relative to the original topology.
~~~~

**Evidence**

~~~~text
For arbitrary seminorms this choice can fail. Take a discontinuous linear functional \(h\) on an infinite-dimensional normed space and \(p=|h|\). A continuous functional dominated by \(p\) vanishes on the dense kernel of \(h\) and hence is zero. It cannot norm a vector with \(h(x)=1\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2115-05

## OA7-C6-2115-03

**Documented** · length convention

Lemma 14.2, statements (a) through (c) p. 74 and proof of (c) implies (b).

*Version*  
John Roe, Lectures on Analysis (2005–2009), Lecture 14 in the Penn State copy. Compared the mathematical and plain online readings of the PDF. Symbol discrepancies here describe those readings only. · 2005–2009

**Reading or claim**

~~~~text
The independent presentation in (c) must have positive length under a convention admitting empty sums.
~~~~

**Correction or proposal**

~~~~text
Read \(n\ge1\) in the nonzero criterion. Allow the empty presentation when formulating existence for every tensor.
~~~~

**Evidence**

~~~~text
The empty families are both independent but their tensor sum is zero. In (b) the nonzero second vector already forces positive length.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2115-03

## OA7-C6-2115-06

**Documented** · extension into the target of the bilinear map

Proposition 14.7(d) and proof p. 76, plain lines 3652–3678, mathematical lines 2696–2736.

*Version*  
John Roe, Lectures on Analysis (2005–2009), Lecture 14 in the Penn State copy. Compared the mathematical and plain online readings of the PDF. Symbol discrepancies here describe those readings only. · 2005–2009

**Reading or claim**

~~~~text
The assertion names the completed product and another locally convex space. Its proof, switching between \(\beta\) and \(b\), constructs the linear map only on the algebraic product. Extension needs assumptions on the target.
~~~~

**Correction or proposal**

~~~~text
Use the algebraic product as the domain for arbitrary \(G\), or assume \(G\) complete Hausdorff for the completion statement. The estimate makes the linear map uniformly continuous, yielding a unique extension in the latter case. Keep one letter for that map.
~~~~

**Evidence**

~~~~text
Even with complete factors \(E=F=\ell^2\), take \(G\) to be their algebraic product in its projective norm, and use the canonical elementary map. An extension would extend the identity into \(G\) and, on composing with the completion embedding, equal the identity by density. Yet \(\sum_{n\ge1}2^{-n}e_n\otimes e_n\) converges in the completion and has infinitely many independent slices \(2^{-n}e_n\) by the continuous coordinate tests. No finite tensor has these slices.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2115-06
