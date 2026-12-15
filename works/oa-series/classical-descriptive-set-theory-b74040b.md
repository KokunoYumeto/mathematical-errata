# Classical Descriptive Set Theory

Alexander S. Kechris

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

6 documented

## OA7-C6-2024-06

**Documented** · omitted separation hypothesis corrected by author

Exercise 8.39 p. 53, line 4 and the first page of the corrections.

*Version*  
Classical Descriptive Set Theory (1995), indexed book and author Corrections and Updates, 1 October 2018 · 1995 · Graduate Texts in Mathematics 156, Springer · 10.1007/978-1-4612-4190-4

**Reading or claim**

~~~~text
The exercise asks for a copy of the Cantor space inside the image of a Baire measurable injection from a nonempty perfect Polish space to a second countable space.
~~~~

**Correction or proposal**

~~~~text
Kechris, Corrections and Updates, 1 October 2018, p. 1, https://pma.caltech.edu/documents/5656/CDST-corrections.pdf#page=1, adds the Hausdorff hypothesis on the target. Theorem 8.38 gives a dense G-delta subspace of continuity. This subspace is Polish and has no isolated points by density in a perfect metric space. A binary construction of nested disjoint closed neighborhoods of shrinking diameters gives a Cantor copy in it. The continuous injection restricted to this compact copy is an embedding into a Hausdorff target. The correction does not change 8.38.
~~~~

**Evidence**

~~~~text
The identity from Cantor space onto its underlying set with the indiscrete topology is continuous and injective. The target is second countable but each of its subspaces with at least two points is indiscrete and fails to be Hausdorff. Thus it contains no homeomorphic copy of Cantor space.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2024-06

## OA7-C6-1992-01

**Documented** · scope under the convention allowing the empty Polish space

Theorem 12.13, p. 76, and proof, p. 77, especially the initial assumption and the definition at the empty set

*Version*  
Classical Descriptive Set Theory (1995), §12, two indexed text layers · 1995 · Graduate Texts in Mathematics 156, Springer · 10.1007/978-1-4612-4190-4

**Reading or claim**

~~~~text
The selection theorem for Polish \(X\) uses total Borel maps \(d_n:F(X)\to X\), with density required on nonempty closed sets.
~~~~

**Correction or proposal**

~~~~text
Take \(X\) nonempty as in the proof or define the maps only on the nonempty closed sets. The latter domain is empty when \(X\) is empty. The application on p. 79 stands since even a zero Banach space contains its zero vector.
~~~~

**Evidence**

~~~~text
The proof explicitly assumes a nonempty ambient space and uses a fixed point of it at the empty set. If \(X=\varnothing\), then \(F(X)=\{\varnothing\}\) and no function on this singleton takes values in \(X\). Restricting only the density requirement does not address totality. I checked this wording in both indexed texts, without relying on a disputed symbol.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1992-01

## OA7-C6-2009-09

**Documented** · author-supplied clarification

p. 122, Theorem 18.6, second paragraph of proof, compared with the author’s Corrections and Updates, p. 2.

*Version*  
Classical Descriptive Set Theory (1995), indexed text compared with the 1 October 2018 author update · 1995 · Graduate Texts in Mathematics 156, Springer · 10.1007/978-1-4612-4190-4

**Reading or claim**

~~~~text
The Borel test for \(f\) starts on \(A=\operatorname{proj}_X P\) without first specifying why \(A\) is Borel.
~~~~

**Correction or proposal**

~~~~text
As the author adds, \(x\in A\) exactly when \(P_x\notin I_x\), since every nonempty section is outside the ideal and the empty section belongs to it. The Borel-on-Borel hypothesis thus gives the Borel domain. The theorem is unchanged.
~~~~

**Evidence**

~~~~text
Relative measurability on an arbitrary subset alone does not make that subset Borel. A constant function on a non-Borel subset is relatively measurable.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2009-09

## OA7-C6-2012-07

**Documented** · empty ambient space under the convention allowing it

§12.C Exercise 12.14 p. 77. Compare Theorem 12.13 discussed at C6-1992-01.

*Version*  
Classical Descriptive Set Theory (1995), indexed book text · 1995 · Graduate Texts in Mathematics 156, Springer · 10.1007/978-1-4612-4190-4

**Reading or claim**

~~~~text
The exercise asks for total measurable maps \(f_n:X\to Y\) representing \(f:X\to F(Y)\) densely on its nonempty values, as part of a characterization of measurability.
~~~~

**Correction or proposal**

~~~~text
Require nonempty \(Y\) for total selectors, or use selectors on the measurable set where the values are nonempty. For this latter version compose with the dense selectors on nonempty closed sets. Conversely, an open hit is then a countable union of measurable preimages on that domain. An empty domain causes no difficulty.
~~~~

**Evidence**

~~~~text
If the empty space is Polish, take \(Y=\varnothing\) and \(X\) a measurable singleton. Then \(F(Y)=\{\varnothing\}\) and the constant map into it is measurable. No total map from \(X\) into \(Y\) exists. Restricting only the density condition does not remove this issue.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2012-07

## OA7-C6-2037-08

**Documented** · implicit finite-target case in an otherwise valid reduction

§18.C, Theorem 18.10 p. 124, first paragraph of the enumeration argument.

*Version*  
Classical Descriptive Set Theory (1995), indexed book · 1995 · Graduate Texts in Mathematics 156, Springer · 10.1007/978-1-4612-4190-4

**Reading or claim**

~~~~text
The reduction to countably infinite sections by enlarging \(P\) needs room in the target.
~~~~

**Correction or proposal**

~~~~text
For finite \(Y\), use one Borel partial graph for each possible value. For infinite \(Y\), adjoin the product with a fixed countably infinite subset of the target and intersect the resulting graphs with the original relation. Alternatively enlarge the target first by a countable discrete summand.
~~~~

**Evidence**

~~~~text
With \(X=Y=\{0\}\) and \(P=X\times Y\), no subset of the same product can have an infinite section over zero.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2037-08

## OA7-C6-1996-06

**Documented** · implicit truncation at the root

§2.G, Proposition 2.12 p. 12, beginning of the converse argument

*Version*  
Classical Descriptive Set Theory, 1995, indexed book text · 1995 · Graduate Texts in Mathematics 156, Springer · 10.1007/978-1-4612-4190-4

**Reading or claim**

~~~~text
The first-coordinate comparison begins at \(s_0(0)\) for an arbitrary infinite descending chain.
~~~~

**Correction or proposal**

~~~~text
Drop a possible initial empty word before comparing first letters. The next comparison already uses the strict tail in this proof. This does not affect the proposition or the prefix-chain criterion in §2.E.
~~~~

**Evidence**

~~~~text
In the full unary tree the chain beginning at the root and continuing through words of each successive length is strictly decreasing for the Kleene–Brouwer order. The root has no zeroth coordinate.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1996-06
