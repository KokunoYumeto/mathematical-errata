# Measurable functions and almost continuous functions

D. H. Fremlin

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## OA7-C6-2107-02

**Documented** · domain of the inverse images of Lebesgue sets

Proposition 1E p. 390 against 1B p. 389, opening (b) p. 388, and use in Lemma 2A(b) pp. 391–392.

*Version*  
D. H. Fremlin, Manuscripta Mathematica 33 (1981), author scan, part 5. Scope under the conventions specified below. · 1981 · Manuscripta Mathematica33,387–405 · https://www1.essex.ac.uk/maths/people/fremlin/Fr81.pdf

**Reading or claim**

~~~~text
The diffuse finite source in 1E has no stated completeness assumption. If Lebesgue measure on the target means the completed measure and 1B tests every measurable target set, diffuseness alone does not suffice.
~~~~

**Correction or proposal**

~~~~text
Use the Borel target, or assume a complete source for the completed target. Repeated equal bisections of source cells by diffuseness give fair binary digits and hence the uniform Borel law after scaling by total mass. Dyadic boundary ambiguities form a null set. Completeness then handles arbitrary subsets of the preimages of Borel null sets. For zero total mass use the constant map to zero. Lemma 2A(b) uses a full power set, so this difficulty is absent.
~~~~

**Evidence**

~~~~text
Take the Borel probability given by length on \([0,1]\). It is diffuse. A putative map \(g\) is Borel, so by the almost continuity observation (b) it is continuous on some compact \(K\) of positive measure. Its compact image has positive length since \(g^{-1}(g[K])\supseteq K\). Inside that image choose a null compact set \(P\) of cardinality \(\mathfrak c\). Indeed split each positive-length compact piece into two disjoint positive-length compact portions of diameter at most \(4^{-n}\) at depth \(n\), using small disjoint closed intervals about two support points. The nested intersection of the level unions has one point per branch and length at most \(2^n4^{-n}\) for every \(n\). Distinct subsets of \(P\) have distinct inverse images. All subsets are Lebesgue measurable but there are only \(\mathfrak c\) Borel sets, a contradiction.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2107-02

## OA7-C6-2107-01

**Documented** · empty target under the zero mass convention

Theorem 1C p. 390 with the definition in 1B p. 389.

*Version*  
D. H. Fremlin, Manuscripta Mathematica 33 (1981), author scan, part 5. Scope under the conventions specified below. · 1981 · Manuscripta Mathematica33,387–405 · https://www1.essex.ac.uk/maths/people/fremlin/Fr81.pdf

**Reading or claim**

~~~~text
The representation of an embedding by a map to the Radon target is stated for equal finite masses. Read literally with empty spaces and the one-element measure algebra permitted, this needs an empty-target exception.
~~~~

**Correction or proposal**

~~~~text
Assume \(Y\ne\varnothing\) when \(X\ne\varnothing\). With total mass zero a constant map then suffices, and the empty source needs only the empty map. The probability application in 1D has positive mass.
~~~~

**Evidence**

~~~~text
Let \(X\) be a singleton with zero measure and \(Y=\varnothing\). Both measures are complete and the second is Radon. There is a unique isomorphism of the trivial measure algebras, but no function \(X\to Y\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2107-01
