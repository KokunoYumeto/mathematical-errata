# Stationary and invariant densities and disintegration kernels

Olav Kallenberg

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

4 documented

## OA7-C6-2045-01

**Documented** · section implicit in the notation

Lemma 2.3 p. 572, proof, indexed line 243.

*Version*  
Stationary and invariant densities and disintegration kernels, 2014, indexed publisher text · 2014, Probability Theory and Related Fields 160, 567–592, online 19 November 2013

**Reading or claim**

~~~~text
The proof writes \(\mu_s A\) for a set \(A\) in the product, starting with rectangles.
~~~~

**Correction or proposal**

~~~~text
Read \(\mu_s(A_s)\) for \(A_s=\{t:(s,t)\in A\}\). On a rectangle this is \(\mathbf1_B(s)\mu_s(C)\). This clarification preserves the monotone class proof.
~~~~

**Evidence**

~~~~text
For a kernel from \(S\) to \(T\), \(\mu_s\) measures subsets of \(T\). For \(A=B\times C\) the value needed depends on membership of \(s\) in \(B\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2045-01

## OA7-C6-2045-12

**Documented** · domain typography in the indexed version

§2 p. 571, random measure definition preceding the dissection system, indexed lines 171–172.

*Version*  
Stationary and invariant densities and disintegration kernels (2014), indexed publisher version, DOI 10.1007/s00440-013-0535-7 · 2014, Probability Theory and Related Fields 160, 567–592, online 19 November 2013

**Reading or claim**

~~~~text
The random measure is described as a function on \((\Omega,\mathcal S)\) taking arguments \(\omega,B\).
~~~~

**Correction or proposal**

~~~~text
Read \(\xi:\Omega\times\mathcal S\to[0,\infty]\), with its first-variable evaluations measurable on the underlying probability space and with each second-variable section a locally finite measure. No print defect is inferred.
~~~~

**Evidence**

~~~~text
The pair \((\Omega,\mathcal S)\) would ordinarily designate a measurable space even though \(\mathcal S\) is the sigma-algebra on \(S\), and the function takes two arguments.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2045-12

## OA7-C6-2045-13

**Documented** · a countable cover does not suffice

§2 pp. 570–571, definition of localized Borel space and standardness of the locally finite measure space, indexed lines 161–164 and 169–171.

*Version*  
Stationary and invariant densities and disintegration kernels (2014), indexed publisher version, DOI 10.1007/s00440-013-0535-7 · 2014, Probability Theory and Related Fields 160, 567–592, online 19 November 2013

**Reading or claim**

~~~~text
Given a hereditary ring \(\widehat{\mathcal S}\) of Borel sets with a countable cover of \(S\) by its members, the space \(\mathcal M_S\) of measures finite on that ring, with its evaluation sigma-algebra, is asserted to be standard Borel.
~~~~

**Correction or proposal**

~~~~text
Require an increasing exhaustion \(S_n\) by ring members cofinal under inclusion, as in O. Kallenberg, Foundations of Modern Probability, third edition (2021), p. 15, after Theorem 1.8 and before Lemma 1.9. Partition by successive differences, omitting empty pieces. A locally finite measure is then an arbitrary sequence of finite measures on those disjoint pieces. Restriction and summation are measurable for evaluations. On any nonempty piece the finite measures are the zero measure together with the positive finite mass times a probability, measurably in both directions. OA 06D7 and the countable product property give standardness, also for the empty product. This correction concerns the preliminary standardness assertion. Lemma 2.3 uses no localization.
~~~~

**Evidence**

~~~~text
Let \(S=2^{<\omega}\) be the countable discrete set of finite binary words and \(A\) a non-Borel subset of Cantor space. For each infinite binary sequence \(x\), let \(P_x\) consist of all its finite prefixes. Use the hereditary ring of all subsets of the union of a finite set and finitely many \(P_a\) with \(a\in A\). All singletons belong and cover \(S\) countably. For \(x\ne a\) the two paths have finite intersection. Hence counting measure restricted to \(P_x\) is finite on the ring exactly when \(x\notin A\). The singleton mass map \(J:\mathcal M_S\to[0,\infty)^S\) is measurable and injective, since \(S\) is countable. If the source were standard Borel, the image of \(J\) would be Borel by Lusin–Souslin (OA 00ZO(5)). But \(x\mapsto\mathbf1_{P_x}\) is continuous since each coordinate tests a finite prefix, and the preimage of the image of \(J\) is the non-Borel complement of \(A\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2045-13

## OA7-C6-2045-14

**Documented** · existence of the indicated dissection needs cofinality

§2 pp. 570–571, dissection system definition and first step of the proof of Lemma 2.1, indexed lines 161–164, 173–184 and 194.

*Version*  
Stationary and invariant densities and disintegration kernels (2014), indexed publisher version, DOI 10.1007/s00440-013-0535-7 · 2014, Probability Theory and Related Fields 160, 567–592, online 19 November 2013

**Reading or claim**

~~~~text
A dissection system for the given localization is chosen. At any fixed level, bounded sets must each be covered by finitely many of its countably many bounded partition cells.
~~~~

**Correction or proposal**

~~~~text
The exact condition for this partition requirement is a countable cofinal family. Necessity follows by taking finite unions of cells at one level. For sufficiency take an increasing cofinal exhaustion and refine its successive differences by the first \(n\) sets of a countable generator. Omit empty cells. For Lemma 2.1 alone, a countable cover from the original ring gives an increasing exhaustion by finite unions. Use the smaller hereditary ring of Borel subsets of those unions. Every originally locally finite measure is finite on the smaller ring, whose evaluations are among the original ones. The density proof applies there. For each original bounded test set, the component evaluations are measurable by summing the integrals on its intersections with the successive differences. This restores the argument without changing the conclusion of Lemma 2.1.
~~~~

**Evidence**

~~~~text
On \(\mathbb R\), take the hereditary ring of Borel sets contained in a bounded interval together with an arbitrary countable set. It satisfies the three displayed requirements since its members \([-n,n]\) cover the line. The whole line is not a ring member. Any partition by ring members therefore has infinitely many nonempty cells. A countable set formed by taking one point from each of infinitely many distinct cells belongs to the ring but meets infinitely many cells. This excludes even one level of the required type.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2045-14
