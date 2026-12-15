# Foundations of Modern Probability, second edition

Olav Kallenberg

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

14 documented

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

## OA7-C6-2051-15

**Documented** · endpoint and target conventions in electronic rendering

Lemma 1.25 proof p. 13, electronic lines 1574–1579.

*Version*  
Second edition, indexed DjVu text · 2002 · Springer · 10.1007/978-1-4757-4015-8

**Reading or claim**

~~~~text
The indexed approximation begins with \(0<f_n\) and the proof reduces the target to the interval.
~~~~

**Correction or proposal**

~~~~text
Use nonnegative simple approximations and embed the Borel target into the interval, restoring the values on its Borel image and using a fixed value on the null remainder. This is a qualification of the indexed reading.
~~~~

**Evidence**

~~~~text
For \(f=0\) a strictly positive increasing approximation is impossible. A two-element target cannot be bijective to the interval.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2051-15

## OA7-C6-2049-07

**Documented** · threshold in one electronic text

Lemma 1.39(ii), p. 20, nested partition threshold in DjVu lines 1915–1919 and DOKUMEN line 636.

*Version*  
Foundations of Modern Probability, second edition (2002), DjVu indexed text t4FlvxuKFFZGW and DOKUMEN second-edition text 978-0-387-95313-7 · 2002 · Springer · 10.1007/978-1-4757-4015-8

**Reading or claim**

~~~~text
The first rendition gives strict comparisons with \(\varepsilon\) for both the cell masses and the singleton masses.
~~~~

**Correction or proposal**

~~~~text
Use \(\ge\varepsilon\) twice, as indicated by the weak-comparison symbols in the other text. The nested cells are bounded and shrink to the point, so continuity from above applies. The last comparison with zero remains strict. No print defect is inferred.
~~~~

**Evidence**

~~~~text
On the unit interval use \(\varepsilon\delta_0\) plus Lebesgue measure. Every sufficiently fine dyadic partition with zero adjoined to its first positive-length cell gives mass strictly above the threshold there, while the singleton mass equals the threshold. Thus the claimed decreasing intersection fails with two strict comparisons.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2049-07

## OA7-C6-2049-08

**Documented** · endpoint lost in one electronic text

Lemma 1.40(iii), p. 20, DOKUMEN line 647 versus DjVu line 1938.

*Version*  
Foundations of Modern Probability, second edition (2002), DjVu indexed text t4FlvxuKFFZGW and DOKUMEN second-edition text 978-0-387-95313-7 · 2002 · Springer · 10.1007/978-1-4757-4015-8

**Reading or claim**

~~~~text
The first rendering ends the evaluation interval with a round bracket at one.
~~~~

**Correction or proposal**

~~~~text
Use \([0,1]\), as in the DjVu reading. For the generation proof, the difference between positive and nonnegative upper endpoints of the closed rays in lines 648 and 1942 is harmless, since the zero ray is their countable intersection. No print defect is inferred.
~~~~

**Evidence**

~~~~text
On a singleton take its only probability, a one-point parameter and a generator containing the full event. Its evaluation is identically one.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2049-08

## OA7-C6-2044-19

**Documented** · inequalities in indexed text

Theorem 6.1(ii)–(iv) pp. 104–105, indexed lines 6337–6339, 6364 and 6370–6373.

*Version*  
Foundations of Modern Probability, second edition (2002), indexed DjVu text at (the address of the copy read is not printed). Electronic comparisons only. · 2002 · Springer · 10.1007/978-1-4757-4015-8

**Reading or claim**

~~~~text
The electronic text has a strict comparison for \(L^1\) contractivity and strict positivity signs in the positivity and monotone convergence passages.
~~~~

**Correction or proposal**

~~~~text
Read \(\mathbb E|E_{\mathcal F}\xi|\leq\mathbb E|\xi|\) and use weak inequalities in positivity and monotone convergence. For strict positivity with strictly positive input also test the zero set of the conditional expectation. No print defect is inferred.
~~~~

**Evidence**

~~~~text
The constant one attains equality of the norms. In the monotone convergence proof differences of successive terms can vanish, so nonnegativity of their expectations is the needed order assertion. Strict positivity under a strict hypothesis is true but stronger than the displayed negative-set argument immediately proves.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2044-19

## OA7-C6-2050-30

**Documented** · repeated index in electronic text

Theorem 6.14 p. 114, indexed line 6877.

*Version*  
Foundations of Modern Probability, second edition (2002), indexed DjVu transcription. No attribution of extraction defects to print. Compare first edition, Theorems 5.14 and 5.17, indexed text pp. 91 and 93. · 2002 · Springer · 10.1007/978-1-4757-4015-8

**Reading or claim**

~~~~text
The list after the first random element has the subscript two twice in the electronic text.
~~~~

**Correction or proposal**

~~~~text
Use \(\xi_2,\xi_3,\ldots\).
~~~~

**Evidence**

~~~~text
The recurrence proceeds from \(n\) to \(n+1\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2050-30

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

## OA7-C6-2050-32

**Documented** · endpoint convention in electronic text

Theorem 6.17 p. 116, (15), lines 7007–7012. Compare 5.17 p. 93, lines 5980–5985.

*Version*  
Foundations of Modern Probability, second edition (2002), indexed DjVu transcription. No attribution of extraction defects to print. Compare first edition, Theorems 5.14 and 5.17, indexed text pp. 91 and 93. · 2002 · Springer · 10.1007/978-1-4757-4015-8

**Reading or claim**

~~~~text
The transcription uses \(k<n\) for the kernel product defining \(f_k^n\).
~~~~

**Correction or proposal**

~~~~text
Use \(0\le k\le n\) with the empty product at \(n\), or append the separate definition as the text does.
~~~~

**Evidence**

~~~~text
The next line explicitly defines \(f_n^n=\mathbf1_{A_n}\), which is required to start backward recursion.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2050-32

## OA7-C6-2050-33

**Documented** · lost weak inequality in electronic text

Theorem 6.17 p. 116, (16), line 7015. Compare 5.17 p. 93, lines 5989–5993.

*Version*  
Foundations of Modern Probability, second edition (2002), indexed DjVu transcription. No attribution of extraction defects to print. Compare first edition, Theorems 5.14 and 5.17, indexed text pp. 91 and 93. · 2002 · Springer · 10.1007/978-1-4757-4015-8

**Reading or claim**

~~~~text
The recursion is indexed by \(0<k<n\).
~~~~

**Correction or proposal**

~~~~text
Include \(k=0\), as in the alternative edition.
~~~~

**Evidence**

~~~~text
To compute the cylinder mass at the first kernel one needs \(f_0^n=\mu_1 f_1^n\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2050-33

## OA7-C6-2050-34

**Documented** · lost weak inequality in electronic text

Theorem 6.17 p. 116, (17), line 7022. Compare 5.17 p. 93, lines 5996–6001.

*Version*  
Foundations of Modern Probability, second edition (2002), indexed DjVu transcription. No attribution of extraction defects to print. Compare first edition, Theorems 5.14 and 5.17, indexed text pp. 91 and 93. · 2002 · Springer · 10.1007/978-1-4757-4015-8

**Reading or claim**

~~~~text
The limit identity in the indexed version has \(k>0\).
~~~~

**Correction or proposal**

~~~~text
Use \(k\ge0\) by dominated convergence also for the first kernel.
~~~~

**Evidence**

~~~~text
The argument immediately uses \(g_0=\mu_1 g_1\) to choose the first coordinate.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2050-34

## OA7-C6-2050-35

**Documented** · strict comparison in electronic text

Theorem 6.17 p. 116, display after (17), line 7030. Compare 5.17 p. 93, lines 6005–6006.

*Version*  
Foundations of Modern Probability, second edition (2002), indexed DjVu transcription. No attribution of extraction defects to print. Compare first edition, Theorems 5.14 and 5.17, indexed text pp. 91 and 93. · 2002 · Springer · 10.1007/978-1-4757-4015-8

**Reading or claim**

~~~~text
The displayed comparison is \(f_n^n>g_n>0\).
~~~~

**Correction or proposal**

~~~~text
Only the weak first comparison is used. A positive lower bound suffices to show membership in every cylinder.
~~~~

**Evidence**

~~~~text
The decreasing limit is only bounded above by its first term. Equality is possible even for a decreasing sequence of cylinders, for instance those all equal to the whole space.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2050-35

## OA7-C6-2044-20

**Documented** · inconsistent distribution endpoints in electronic text

Theorem 6.3 p. 107, indexed lines 6477–6494, application of monotone convergence from Theorem 6.1.

*Version*  
Foundations of Modern Probability, second edition (2002), indexed DjVu text at (the address of the copy read is not printed). Electronic comparisons only. · 2002 · Springer · 10.1007/978-1-4757-4015-8

**Reading or claim**

~~~~text
The fallback distribution in the electronic text uses \(\mathbf1_{\{x>0\}}\) and the conditional probability compared with \(m(\eta,(-\infty,x])\) uses \(\xi<x\).
~~~~

**Correction or proposal**

~~~~text
For the displayed closed rays use \(\mathbf1_{\{x\geq0\}}\) and \(\xi\leq x\). Taking the rational limits from above yields the closed ray even if the initial rational events use strict comparisons. No print defect is inferred.
~~~~

**Evidence**

~~~~text
The displayed fallback is not right-continuous at zero. For \(\xi=0\) almost surely and \(x=0\), the rational infimum from above is one while the strict event has probability zero.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2044-20
