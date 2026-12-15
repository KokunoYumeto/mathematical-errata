# Measure Theory, Volume II

Vladimir I. Bogachev

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

7 documented

## OA7-C6-2041-02

**Documented** · singleton braces needed in this rendering

Example 6.1.19 p. 9, last equality, indexed line 394. Compare Example 6.10.1 p. 44.

*Version*  
Measure Theory, Volume II (2007), indexed electronic text only · 2007 · Springer, Berlin Heidelberg · doi:10.1007/978-3-540-34514-5; ISBN978-3-540-34513-8

**Reading or claim**

~~~~text
The indexed equality has \((x,-x)\) on the left and the intersection of the antidiagonal with a rectangle on the right.
~~~~

**Correction or proposal**

~~~~text
Use \(\{(x,-x)\}\) on the left. Example 6.10.1 gives the correct isolation in words. No print defect is inferred.
~~~~

**Evidence**

~~~~text
The right side is a set of ordered pairs. Its only point is \((x,-x)\), because \(t\ge x\) and \(-t\ge -x\) force equality.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2041-02

## OA7-C6-2041-06

**Documented** · maximum of the compactification must be removed first

Example 7.1.3 pp. 68–69, proof of the Borel dichotomy, indexed line 1856.

*Version*  
Measure Theory, Volume II (2007), indexed electronic text only · 2007 · Springer, Berlin Heidelberg · doi:10.1007/978-3-540-34514-5; ISBN978-3-540-34513-8

**Reading or claim**

~~~~text
The proof places each countable closed \(A\) in \([0,\alpha]\) for some \(\alpha<\omega_1\) in the compact ordinal space \(X=[0,\omega_1]\).
~~~~

**Correction or proposal**

~~~~text
Bound \(A\cap X_0\), where \(X_0=[0,\omega_1)\). The tail \([\alpha+1,\omega_1)\) is an uncountable relatively closed subset of \(X_0\) disjoint from \(A\). The claimed dichotomy follows.
~~~~

**Evidence**

~~~~text
The singleton \(\{\omega_1\}\) is closed and has no such bound.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2041-06

## OA7-C6-2041-16

**Documented** · intersection with the antidiagonal implicit

Example 7.3.9 p. 83, after the definition of the Baire measure, indexed lines 2227–2231.

*Version*  
Measure Theory, Volume II (2007), indexed electronic text only · 2007 · Springer, Berlin Heidelberg · doi:10.1007/978-3-540-34514-5; ISBN978-3-540-34513-8

**Reading or claim**

~~~~text
The text concludes measurability and nullity of a singleton by placing the point in a null Baire rectangle.
~~~~

**Correction or proposal**

~~~~text
Use the Baire set \(T\) already identified at the start of the example. For \(x=(u,1-u)\in T\), the inequalities \(t\geq u\) and \(1-t\geq1-u\) give \(\{x\}=T\cap E(x)\). Thus the singleton is Baire and has measure zero, without completing the measure.
~~~~

**Evidence**

~~~~text
Containment in a measurable null set suffices for outer nullity but may fail to give membership in the original sigma-algebra. For instance, on three points let the atoms be a null doubleton and its complement of mass one. Neither singleton of the doubleton is measurable.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2041-16

## OA7-C6-2041-08

**Documented** · Borel algebra larger than the countable-cocountable algebra

Example 7.5.11(ii) p. 91, indexed line 2428, referring to Example 7.1.3 pp. 68–69.

*Version*  
Measure Theory, Volume II (2007), indexed electronic text only · 2007 · Springer, Berlin Heidelberg · doi:10.1007/978-3-540-34514-5; ISBN978-3-540-34513-8

**Reading or claim**

~~~~text
The indexed proof describes the Borel sets of the countable ordinals \(X_0=[0,\omega_1)\) as exhausted by countable and cocountable sets.
~~~~

**Correction or proposal**

~~~~text
Use the restriction of the Dieudonné measure in Example 7.1.3. A Borel set has mass one if it contains a closed unbounded subset of \(X_0\), and zero if its complement does. Countable intersections of closed unbounded sets remain closed unbounded. Thus the full-measure sets with the empty set give the asserted approximating compact class. The increasing open initial segments have mass zero and union of mass one, proving failure of \(\tau\)-additivity.
~~~~

**Evidence**

~~~~text
The successor ordinals form an open uncountable set whose complement contains the uncountably many limit ordinals \(\omega\cdot(\alpha+1)\), \(\alpha<\omega_1\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2041-08

## OA7-C6-2041-09

**Documented** · countably infinite compact subsets exist

Example 7.5.11(iii) p. 91, last line, indexed line 2429. Compare Examples 6.1.19 p. 9 and 7.2.4 pp. 74–75.

*Version*  
Measure Theory, Volume II (2007), indexed electronic text only · 2007 · Springer, Berlin Heidelberg · doi:10.1007/978-3-540-34514-5; ISBN978-3-540-34513-8

**Reading or claim**

~~~~text
Compact subsets of the Sorgenfrey interval are called finite.
~~~~

**Correction or proposal**

~~~~text
Read at most countable as in 6.1.19 and 7.2.4. Indeed on a compact subset the continuous identity into the ordinary line is a homeomorphism onto its image. Each point therefore has a left gap in that image. The resulting disjoint nonempty left intervals inject the set into the rationals. Lebesgue nullity still follows.
~~~~

**Evidence**

~~~~text
The infinite subset \(\{0\}\cup\{1/n:n\ge2\}\) is compact in \([0,1)\) with the lower-limit topology. An open set containing zero covers a tail of the sequence and only finitely many points remain.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2041-09

## OA7-C6-2041-05

**Documented** · change of box size implicit in the proof

Exercise 6.10.81 p. 65, last implication in the hint, indexed line 1775.

*Version*  
Measure Theory, Volume II (2007), indexed electronic text only · 2007 · Springer, Berlin Heidelberg · doi:10.1007/978-3-540-34514-5; ISBN978-3-540-34513-8

**Reading or claim**

~~~~text
After fixing an index \(k\) for a box about \(x\notin F\), the argument needs exclusion from all the closures \(W_{n,j}\) for this same \(n\).
~~~~

**Correction or proposal**

~~~~text
For any \(j\), take \(m=\max(j,k)\). The lower bound on \(|f|\) still holds in \(B_m(x)\), and \(U_{n,j}\subseteq U_{n,m}\). The overlap argument with radius \(1/(2m)\) excludes \(x\) from \(W_{n,m}\) and hence from \(W_{n,j}\).
~~~~

**Evidence**

~~~~text
The closures increase with the index as the testing boxes shrink. Excluding one of them alone does not exclude their union.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2041-05

## OA7-C6-2003-11

**Documented** · section identification implicit

Theorem 6.5.7, p. 18, (iii) to (iv), indexed rendition.

*Version*  
Measure Theory, Volume II, 2007, indexed text · 2007 · Springer, Berlin Heidelberg · doi:10.1007/978-3-540-34514-5; ISBN978-3-540-34513-8

**Reading or claim**

~~~~text
The text identifies \(\{x\}\) with \(\Delta_E\cap(\{x\}\times E)\) and treats such intersections as members of an algebra on \(E\).
~~~~

**Correction or proposal**

~~~~text
Take sections, or explicitly project these intersections onto the second coordinate. Sections commute with the algebra operations and \((\Delta_E)_x=\{x\}\). The result stands.
~~~~

**Evidence**

~~~~text
The intersection consists of the pair \((x,x)\). For any set \(B\) of pairs its first-coordinate section is \(\{y:(x,y)\in B\}\), after identifying the fibre with \(E\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2003-11
