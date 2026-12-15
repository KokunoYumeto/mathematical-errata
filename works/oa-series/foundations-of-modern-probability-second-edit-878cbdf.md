# Foundations of Modern Probability, second edition

Olav Kallenberg

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

4 documented

## OA7-C6-2032-04

**Documented** · empty-target qualification under the convention admitting empty measurable spaces

Chapter 1 p. 7, Borel space definition and Lemma 1.13 (Doob), proof pp. 7–8. Compare Lemma 1.25 p. 13.

*Version*  
Foundations of Modern Probability, second edition (2002), indexed book text · 2002 · Springer · 10.1007/978-1-4757-4015-8

**Reading or claim**

~~~~text
The factorization \(f=h\circ g\) requires a measurable function \(h:T\to S\) on all of \(T\), including points outside the range of \(g\).
~~~~

**Correction or proposal**

~~~~text
Assume \(S\ne\varnothing\) when \(T\ne\varnothing\), or use the convention of nonempty spaces. To reduce to \([0,1]\), realize \(S\) as a nonempty Borel subset, factor into the interval and reset values outside the subset to a fixed point of it. The required composition is unchanged and the factor is measurable. For \(T=\varnothing\) use the empty factor. This affects neither the present complex range nor Lemma 1.25, where the new map has the original domain.
~~~~

**Evidence**

~~~~text
Take \(\Omega=S=\varnothing\) and \(T=\{0\}\) with their Borel structures. The empty space is isomorphic to a Borel subset of the unit interval. The maps \(f:\Omega\to S\) and \(g:\Omega\to T\) are measurable and generate the same sigma-algebra, but no map \(T\to S\) exists.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2032-04

## OA7-C6-2010-01

**Documented** · missing measurability hypothesis

Lemma 1.10(i), p. 6, convergence and limits. Compare the product restriction in Lemma 1.2.

*Version*  
Foundations of Modern Probability, second edition, 2002, indexed book text at (the address of the copy read is not printed) · 2002 · Springer · 10.1007/978-1-4757-4015-8

**Reading or claim**

~~~~text
The set where a sequence of measurable maps into a complete metric space converges is asserted to be measurable.
~~~~

**Correction or proposal**

~~~~text
Add separability to completeness, or require product measurability of the distance. The Cauchy test then uses only countably many measurable pairwise distances. Part (ii) concerns everywhere existing limits and requires neither hypothesis. Lemma 1.41(i) is unaffected.
~~~~

**Evidence**

~~~~text
Take a discrete set \(D\) of cardinality greater than the continuum, complete for the zero-one metric. On \(D^2\) use \(\mathcal P(D)\otimes\mathcal P(D)\) and alternate the two measurable coordinate projections into \(D\). The sequence converges exactly on the diagonal. Each product-measurable set uses countably many generating rectangles, since sets using countably many generators form a sigma-algebra containing all generators. Two different points of \(D\) have the same membership bits for all the first factors of any such list. The generated algebra cannot distinguish the diagonal point formed by the first point from the pair obtained by changing its first coordinate to the second point. The diagonal therefore is not product measurable.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2010-01

## OA7-C6-2032-03

**Documented** · implicit range adjustment for a proper Borel subset

Lemma 1.25 p. 13, reduction to the unit interval in the second paragraph of the proof. Compare the definition and modification at Lemma 1.13 p. 7.

*Version*  
Foundations of Modern Probability, second edition (2002), indexed text · 2002 · Springer · 10.1007/978-1-4757-4015-8

**Reading or claim**

~~~~text
The proof passes from a Borel range to the unit interval without spelling out the return from an interval-valued version.
~~~~

**Correction or proposal**

~~~~text
For \(D\ne\varnothing\) choose \(d\in D\), keep the constructed version on its measurable inverse image of \(D\), and put \(d\) elsewhere. This changes it on a null set only. Then decode by the inverse Borel isomorphism. For \(D=\varnothing\) the existence of the given function forces an empty domain. The lemma holds.
~~~~

**Evidence**

~~~~text
A general Borel space is isomorphic to a Borel subset \(D\subseteq[0,1]\). For \(D=\{0,1\}\), the constant zero function can have an interval-valued version taking the value \(1/2\) at a Lebesgue null singleton. This version cannot be decoded there without an adjustment.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2032-03

## OA7-C6-2050-31

**Documented** · detail of indexing

Theorem 6.17 p. 116, (14)–(15), lines 7003–7005. Compared with 5.17 p. 93, lines 5977–5979.

*Version*  
Foundations of Modern Probability, second edition (2002), indexed DjVu transcription. No attribution of extraction defects to print. Compare first edition, Theorems 5.14 and 5.17, indexed text pp. 91 and 93. · 2002 · Springer · 10.1007/978-1-4757-4015-8

**Reading or claim**

~~~~text
By renumbering, every decreasing cylinder \(C_n\) may be taken to depend only on the first \(n\) coordinates.
~~~~

**Correction or proposal**

~~~~text
Assign successively larger indices \(m_n\) at least the number of coordinates needed for the respective cylinders. Fill the initial gap with the full space and subsequent gaps by repeating the latest set. This gives the required sequence, and the original values occur as a subsequence.
~~~~

**Evidence**

~~~~text
Literal permutation need not work. On natural-valued coordinates take \(C_n=\{x:x_2\ge n\}\), \(n\ge1\). The sequence decreases to the empty set and no one of these cylinders can be first.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2050-31
