# Descriptive Set Theory

David Marker

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

70 documented · 1 editorial

## OA7-C7-2334-01

**Documented** · omitted unions in a description of a topology

Lemma2.23, p.20, the sentence describing all open subsets of the disjoint-sum refinement; compare the correct union description in the preceding Lemma2.22.

*Version*  
Marker, D. (2002). Descriptive Set Theory. Fall2002 author lecture notes, University of Illinois at Chicago. · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
After defining the refined topology as the disjoint sum of a closed set \(F\) and its open complement, the proof says that every refined-open set is either old-open or the intersection of an old-open set with \(F\). The union of these two families is generally only a base, not the whole topology.
~~~~

**Correction or proposal**

~~~~text
The refined-open sets are exactly \((U\setminus F)\cup(V\cap F)\) with \(U,V\) old-open. Each term is an open subset of its sum component, and every component-open subset has the corresponding trace form. Hence all refined opens are old-Borel, while every old-open set remains refined-open. These two inclusions give the asserted equality of Borel sigma-algebras. Equivalently say that the two printed families form a base, whose unions are the opens; the two-piece normal form makes the Borel conclusion immediate without an uncountable-union inference.
~~~~

**Evidence**

~~~~text
Take \(X=\mathbb R\) with its usual Polish topology and \(F=\{0\}\). The set \(O=\{0\}\cup(1,2)\) is open in the sum of \(F\) and \(X\setminus F\): its trace on \(F\) is all of \(F\), and its trace on the complement is the relatively open interval. It is not old-open because no usual neighborhood of \(0\) is contained in it, and it cannot be \(U\cap F\) because it contains points outside \(F\). Thus it is neither of the two printed types.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2334-01

## OA7-C6-1994-58

**Documented** · wrong ambient space

p. 11, Corollary 1.34, last sentence of the proof.

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The image \(Y\) in the Hilbert cube is called a \(G_\delta\)-subset of \(X\).
~~~~

**Correction or proposal**

~~~~text
Apply Theorem 1.33 in the Hilbert cube. The image is a \(G_\delta\)-subset of that cube, as asserted in the statement.
~~~~

**Evidence**

~~~~text
The map goes from \(X\) to the cube. Its range need not even be a subset of its domain, as a disjoint copy of the domain shows.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-58

## OA7-C6-1994-56

**Documented** · omitted closure restriction

p. 11, Theorem 1.33, equality following the definition of the auxiliary set.

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The initial condition \(x\in\overline Y\) disappears from the countable expression for \(A\).
~~~~

**Correction or proposal**

~~~~text
Intersect the displayed expression with \(\overline Y\), a closed and therefore \(G_\delta\) set in the metric ambient space. Equivalently one can take the displayed expression relative to the closure. The theorem stands.
~~~~

**Evidence**

~~~~text
Take the discrete pair \(X=\{0,1\}\), \(Y=\{0\}\) and use a basis including \(X\) itself. The basic set \(X\) has nonempty trace of diameter zero and passes every diameter test. Its point \(1\) belongs to the displayed intersection but not to \(\overline Y\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-56

## OA7-C6-1994-57

**Documented** · tolerance schedule and ambient limit

p. 11, Theorem 1.33, final paragraph of proof.

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The chosen neighbourhood at step \(m\) has trace diameter less than \(\epsilon\), and a sequence chosen from the successive intersections is called Cauchy and convergent to \(x\).
~~~~

**Correction or proposal**

~~~~text
Use trace diameter less than \(1/m\). Choose \(y_m\) in the prescribed finite intersection in \(Y\) and at ambient distance less than \(1/m\) from \(x\), using \(x\in\overline Y\). The sequence is Cauchy in \(d\) and hence has a limit in \(Y\). Compatibility and uniqueness of the ambient limit identify that point with \(x\).
~~~~

**Evidence**

~~~~text
A single bound \(\epsilon\) does not force a Cauchy sequence. On a discrete pair of diameter \(1/2\) with bound \(1\), using the whole space at each step allows an alternating choice. Moreover \(d\) is defined on \(Y\), whereas membership of \(x\) in \(Y\) is the goal.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-57

## OA7-C6-1994-55

**Documented** · letter case

p. 11, Theorem 1.33, first paragraph of the proof.

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The local choice at \(x\in Y\) is stated for an open neighbourhood \(V\) of \(X\).
~~~~

**Correction or proposal**

~~~~text
Read \(V\) as an open neighbourhood of \(x\). The relative metric topology gives a sufficiently small trace in \(V\).
~~~~

**Evidence**

~~~~text
The only such neighbourhood within the ambient space is \(X\) itself. A choice arbitrarily near the point uses neighbourhoods of \(x\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-55

## OA7-C6-1994-59

**Documented** · model space versus truth set

p. 11, paragraph immediately preceding Theorem 1.35, definition of the basic sets.

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The basic set \(B_\phi\) is described using \(\mathcal M\in\operatorname{Mod}(\phi)\), followed by a truth test for \(\phi\).
~~~~

**Correction or proposal**

~~~~text
Use \(\mathcal M\in\operatorname{Mod}(\mathcal L)\) and evaluate \(\phi\) in the prescribed expansion. If \(\operatorname{Mod}(\phi)\) is informal shorthand for this truth set, the repeated truth test is redundant. Formula parameters in the basic sets are interpreted by the named constants.
~~~~

**Evidence**

~~~~text
The defined ambient model space takes a language as input. Here \(\phi\) is a sentence of the expansion, and its satisfaction by each expanded model is already tested afterwards.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-59

## OA7-C6-1994-43

**Documented** · empty member in metric domain

p. 13, Definition 1.40, Exercise 1.41 and Theorem 1.42, with Definition 1.38.

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The Hausdorff formula with two maxima is used on \(K(X)\), defined to include every compact subset.
~~~~

**Correction or proposal**

~~~~text
Use the displayed metric on nonempty compact sets. To include the empty set, first replace the metric \(d\) by \(\min(d,1)\), assign distance one between the empty set and every nonempty compact set, and assign zero on the diagonal. The empty set is isolated in the Vietoris topology by the upper test for the empty open set. Cauchy tails stay on one side of this decomposition, so the completeness assertion and the Polish conclusion extend.
~~~~

**Evidence**

~~~~text
For \(X=\{0\}\), the formula for the pair \((\varnothing,\{0\})\) involves both a maximum over the empty set and the distance from \(0\) to the empty set. No finite real value is specified.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-43

## OA7-C6-1994-14

**Documented** · ambient set mismatch

p. 14, Lemma 2.3(i), complement argument.

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
After computing the inverse image of \(Y\setminus A\), the proof places \(X\setminus A\) in \(\Omega\).
~~~~

**Correction or proposal**

~~~~text
Conclude \(Y\setminus A\in\Omega\). This gives complement closure and leaves (i) valid.
~~~~

**Evidence**

~~~~text
If \(X,Y\) are disjoint singletons and \(A=\varnothing\), then \(X\setminus A=X\) is not a subset of \(Y\), whereas \(\Omega\subseteq\mathcal B(Y)\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-14

## OA7-C6-1994-15

**Documented** · insufficient countability hypothesis

p. 14, Lemma 2.3(ii), compared with the definition of separability on p. 2.

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
Separability of \(Y\) is used to write every open set as a countable union of members of a given basis.
~~~~

**Correction or proposal**

~~~~text
Assume second countability, for example separable metrizability. Each open subspace is then Lindelöf and can be covered by countably many members of the given basis lying inside it. Continuity implies Borel measurability directly by (i).
~~~~

**Evidence**

~~~~text
On an uncountable set take the cocountable topology on \(X\), and on \(Y\) take all sets containing a fixed point \(p\), together with the empty set. The singleton \(\{p\}\) is dense. Every basic set \(\{p,y\}\) has Borel inverse image under the identity. An open set containing \(p\) with both it and its complement uncountable has non-Borel inverse image, since \(\mathcal B(X)\) consists exactly of countable and cocountable sets.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-15

## OA7-C6-1994-17

**Documented** · incorrect Boolean operation

p. 14, Lemma 2.3(iii), graph display.

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The displayed condition for each \(n\) is \(y\notin U_n\) and \(x\in f^{-1}(U_n)\).
~~~~

**Correction or proposal**

~~~~text
Use \(y\in U_n\) if and only if \(x\in f^{-1}(U_n)\) for every \(n\). For a countable separating base these are countably many Borel conditions and they characterize equality.
~~~~

**Evidence**

~~~~text
Already when \(Y\) is a singleton and the sole basic set is \(Y\), this excludes every point of every nonempty graph.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-17

## OA7-C6-1994-16

**Documented** · insufficient separation hypothesis

p. 14, Lemma 2.3(iii), statement.

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
A Borel map into a separable space has a Borel graph.
~~~~

**Correction or proposal**

~~~~text
For instance, assume a countable base separating points. Equality can then be tested by agreement on the base. The use with Polish spaces in Lemma 4.5 holds.
~~~~

**Evidence**

~~~~text
Take \(X\) a singleton and \(Y\) an indiscrete two-point space. Every map is Borel and \(Y\) is separable. Its graph is a singleton in an indiscrete two-point product and is not Borel.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-16

## OA7-C6-1994-18

**Documented** · scope of converse

p. 14, sentence after the proof of Lemma 2.3(iii).

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The converse, that Borelness of the graph implies Borel measurability, is announced without further qualification.
~~~~

**Correction or proposal**

~~~~text
Use the standard Borel graph theorem on standard Borel spaces with the product Borel structure, in particular on Polish spaces. Separability alone would not suffice.
~~~~

**Evidence**

~~~~text
Let \(A\) be a non-Borel subset of \(\mathbb R\) and let \(Y\) be the graph of its indicator in \(\mathbb R\times\{0,1\}\) with the subspace topology. This space is separable metrizable. The graph of \(f(x)=(x,\mathbf 1_A(x))\) as a map into \(Y\) is closed by the equality of the first coordinates. The relatively open upper slice pulls back to \(A\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-18

## OA7-C6-1994-44

**Documented** · ambient set in place of the subset being defined

p. 15, Definition 2.4, third clause, with the first clause for the starting rank.

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The higher additive level is described by sets \(X=\bigcup_i A_i\).
~~~~

**Correction or proposal**

~~~~text
Use \(A=\bigcup_i A_i\) for \(A\subseteq X\), where each \(A_i\) belongs to some \(\boldsymbol\Pi^0_{\beta_i}(X)\) with \(1\le\beta_i<\alpha\). The hierarchy in this definition starts at \(1\).
~~~~

**Evidence**

~~~~text
For the two-point discrete \(X\), a singleton is a countable union of closed subsets but is different from \(X\). The formula as written cannot describe that member of the second level.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-44

## OA7-C6-1994-47

**Documented** · cardinality bound

p. 15, Lemma 2.5(iii), induction step after the open-set count.

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The estimate in the induction is \(\left|\bigcup_{\beta<\alpha}\boldsymbol\Pi^0_\beta\right|<\alpha\).
~~~~

**Correction or proposal**

~~~~text
For \(1<\alpha<\omega_1\) the bound is \(2^{\aleph_0}\), since the union ranges over only countably many positive ordinals and every member class has this upper bound by induction. Taking sequences preserves that upper bound.
~~~~

**Evidence**

~~~~text
For \(\alpha=2\) even the real singletons already give continuum many closed sets. They are members of the union.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-47

## OA7-C6-1994-46

**Documented** · missing countability hypothesis

p. 15, Lemma 2.5(iii), statement and proof using a countable basis.

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
For every infinite metrizable space \(X\) one has \(|\mathcal B(X)|=2^{\aleph_0}\).
~~~~

**Correction or proposal**

~~~~text
Assume in addition separability. A countable basis gives at most continuum many opens. At each countable rank, countable sequences of earlier sets still have cardinality at most the continuum. The number of ranks is at most the continuum. Subsets of a countably infinite subset are countable unions of closed points and give the reverse bound.
~~~~

**Evidence**

~~~~text
Equip a set of cardinality \(2^{\aleph_0}\) with the discrete metric. Every subset is open and thus Borel, giving cardinality \(2^{2^{\aleph_0}}>2^{\aleph_0}\). It has no countable basis.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-46

## OA7-C6-1994-45

**Documented** · transposed or mistyped hierarchy indices

p. 15, Lemma 2.5, first sentence of the proof.

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The classes of open and closed sets are included in \(\boldsymbol\Delta^1_0\) by the two elementary countable representations.
~~~~

**Correction or proposal**

~~~~text
Read \(\boldsymbol\Delta^0_2\). This gives the initial step of (i).
~~~~

**Evidence**

~~~~text
The preceding definition introduces \(\boldsymbol\Delta^0_\alpha\) with positive index \(\alpha\). Being simultaneously a countable union of closed sets and a countable intersection of open sets is exactly its second level.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-45

## OA7-C6-1994-48

**Documented** · scope of the lower-rank quantifier

p. 15, Lemma 2.6, proof of (i)–(ii), just before the final display.

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The lower rank \(\beta<\alpha\) of a piece \(B_{i,j}\) is unindexed and can be read as independent of \(i,j\).
~~~~

**Correction or proposal**

~~~~text
Read “for some” separately for each \(i,j\), writing \(\beta_{i,j}<\alpha\). Flattening the two natural-number indices retains the individual bounds. No uniform lower rank is needed. The initial level is \(1\), and the decompositions are used for \(\alpha>1\).
~~~~

**Evidence**

~~~~text
At \(\alpha=\omega\), one fixed finite \(\beta\) would put every union \(\bigcup_j B_{i,j}\) in \(\boldsymbol\Sigma^0_{\beta+1}\). On Cantor space one may instead take the \(i\)-th set in \(\boldsymbol\Pi^0_{i+1}\setminus\boldsymbol\Sigma^0_{i+1}\), using the diagonal argument on p. 24. These sets all lie in \(\boldsymbol\Sigma^0_\omega\) and admit no such uniform bound.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-48

## OA7-C6-1994-19

**Documented** · symbol mismatch

p. 17, Example 2.12, first line of the coding convention.

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The relation of \(x\) is called \(R_x\), then the membership test uses \(R_f\).
~~~~

**Correction or proposal**

~~~~text
Read \(R_x\). Both complexity conclusions stand.
~~~~

**Evidence**

~~~~text
The function supplied in this test is \(x\) and there is no \(f\) in the definition.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-19

## OA7-C6-1994-21

**Documented** · implicit restriction to trees

p. 17, Example 2.13, final displayed intersection.

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The ambient intersection of the tests for a marked word of each length is equated with the binary path locus.
~~~~

**Correction or proposal**

~~~~text
Intersect with \(Tr_2\), or take the displayed identity relative to \(Tr_2\) as in the preceding line. Closedness follows in both formulations.
~~~~

**Evidence**

~~~~text
A code marking precisely the empty word and each nonempty word consisting of zeros followed by one meets every length test. It omits the one-letter zero prefix of the word \(01\), so it is not a tree.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-21

## OA7-C6-1994-20

**Documented** · inconsistent well-foundedness label

p. 17, Example 2.13, notation for the path condition, compared with Example 4.7, pp. 35–36.

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The infinite-path condition is labelled \(WF_2\).
~~~~

**Correction or proposal**

~~~~text
Label the path condition \(IF_2\) or the complement of \(WF_2\) within tree codes. The infinite-path assertion is closed in this binary setting.
~~~~

**Evidence**

~~~~text
The full binary tree has nodes at every level and an infinite branch, so it fails the well-foundedness condition of Example 4.7.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-20

## OA7-C6-1989-03

**Documented** · unused subsets and omitted subject

p. 21, Definition 2.29, domain and wording.

*Version*  
Descriptive Set Theory, 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The definition introduces \(A\in\mathcal B(X)\), \(B\in\mathcal B(Y)\) but writes \(f:X\to Y\) and “if is a Borel measurable bijection”.
~~~~

**Correction or proposal**

~~~~text
For the subspace statement write \(f:A\to B\) and require that it be a bijection Borel in both directions for the trace structures. Taking \(A=X\) and \(B=Y\) recovers the whole-space reading.
~~~~

**Evidence**

~~~~text
Example 2.30 immediately applies the definition to \(f:A\to B\). A bijection of two singleton subspaces of the real line need not have the whole real line as domain.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1989-03

## OA7-C6-1994-22

**Documented** · notation and agreement

p. 21, Theorem 2.25, proof.

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The proof names the original topology \(\tau\) then uses \(\tau_0\), and ends with “a perfect subsets”.
~~~~

**Correction or proposal**

~~~~text
Take \(\tau_0=\tau\) and read “a perfect subset”. The proof is unchanged.
~~~~

**Evidence**

~~~~text
The only two topologies introduced are the original one and the refinement \(\tau_1\). The compact image \(P\) is one set.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-22

## OA7-C6-1994-23

**Documented** · missing nonemptiness

p. 21, Theorem 2.26(i).

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
Every Borel \(B\subseteq X\) is said to be the image of \(\mathcal N\) under \(f:\mathcal N\to X\).
~~~~

**Correction or proposal**

~~~~text
Require \(B\ne\varnothing\) in (i). In (ii) the closed domain may be empty. The empty set remains analytic, and in Lemma 4.2 it has the empty closed projection witness.
~~~~

**Evidence**

~~~~text
The empty Borel subset of a singleton cannot be the image of the nonempty Baire space.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-23

## OA7-C6-1994-24

**Documented** · insufficient countability hypothesis

p. 21, Theorem 2.27, statement and opening of proof.

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The proof promises a Polish refinement and starts by taking a countable base for a separable target \(Y\).
~~~~

**Correction or proposal**

~~~~text
Assume that \(Y\) has a countable base. Refinement applied to its countably many inverse images then proves the Polish version. Without Polishness the bare conclusion follows by adjoining all inverse images of opens. Each resulting open is a countable union of sets \(U_n\cap f^{-1}(V_n)\) by grouping terms using the original countable base and taking unions on the target.
~~~~

**Evidence**

~~~~text
Let \(Y\) have as a base the right-open intervals \([a,b)\) of the real line. The rationals are dense. Each open set is a usual open set together with at most countably many further points, since each such point starts a right interval in the open set and these intervals can be made pairwise disjoint. Hence the identity from the usual line is Borel. Continuity after a Polish refinement would give a distinct basis element for every \(a\), containing \(a\) and contained in \([a,a+1)\), which is impossible.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-24

## OA7-C6-1989-04

**Documented** · index labels

p. 22, Lemma 2.33, first line of the construction of the two chains.

*Version*  
Descriptive Set Theory, 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The second chain starts \(Y=Y_0\supseteq X_1\supseteq X_2\).
~~~~

**Correction or proposal**

~~~~text
Use \(Y=Y_0\supseteq Y_1\supseteq Y_2\supseteq\cdots\). The two chains live in their respective ambient spaces.
~~~~

**Evidence**

~~~~text
If \(X\) and \(Y\) are disjoint singletons and the maps are the inverse bijections, the nonempty \(X_1\) is disjoint from \(Y_0\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1989-04

## OA7-C6-1989-06

**Documented** · wrong operation and repeated label

p. 22, Lemma 2.33, last sentence before the layer bijections.

*Version*  
Descriptive Set Theory, 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The formula \(X_\infty=\bigcup X_n\) is printed twice, with no corresponding \(Y_\infty\).
~~~~

**Correction or proposal**

~~~~text
Use \(X_\infty=\bigcap_{n\ge0}X_n\) and \(Y_\infty=\bigcap_{n\ge0}Y_n\). Under the corrected alternating recurrence injectivity gives \(f(X_\infty)=\bigcap_n f(X_n)=\bigcap_nY_{n+1}=Y_\infty\). The residual pieces are disjoint from every layer and complete the countable partitions.
~~~~

**Evidence**

~~~~text
The unions are the whole initial sets since the chains decrease from \(X\) and \(Y\). In the successor example the odd-layer rule conflicts with applying \(f\) to the entire union.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1989-06

## OA7-C6-1989-05

**Documented** · incorrect recurrence

p. 22, Lemma 2.33, recurrence, layer bijections and final formula.

*Version*  
Descriptive Set Theory, 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The recurrences \(X_{n+1}=g(f(X_n))\) and \(Y_{n+1}=f(g(Y_n))\) are used to assert \(f(X_n\setminus X_{n+1})=Y_{n+1}\setminus Y_{n+2}\) and the analogous formula for \(g\).
~~~~

**Correction or proposal**

~~~~text
Use \(X_{n+1}=g(Y_n)\), \(Y_{n+1}=f(X_n)\). These chains decrease by induction, and injectivity gives both layer identities. The images of Borel subsets are Borel by OA 00ZO(5). Using \(f\) on even layers and \(g^{-1}\) on odd layers matches exactly the odd and even target layers. Map the residual intersection by \(f\). This gives a Borel isomorphism by countable measurable pieces. Lemma 2.33 stands.
~~~~

**Evidence**

~~~~text
On the nonnegative integers with discrete topology take both maps to be \(k\mapsto k+1\). The layers at indices zero and one are \(\{0,1\}\) and \(\{2,3\}\) on both sides. The first layer maps to \(\{1,2\}\), not the second. Even correcting the residual sets to intersections, the proposed map sends both \(0\) and \(2\) to \(1\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1989-05

## OA7-C6-1994-12

**Documented** · wrong parameter space

p. 23, Definition 2.36, last condition.

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The section parameter satisfying \(A=U_a\) is required to belong to \(A\).
~~~~

**Correction or proposal**

~~~~text
Require \(a\in Y\). The subsequent universal families are meant in this sense.
~~~~

**Evidence**

~~~~text
If \(A=\varnothing\), it cannot supply any parameter. Moreover \(A\subseteq X\), while sections of \(U\subseteq Y\times X\) are indexed by \(Y\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-12

## OA7-C6-1994-49

**Documented** · unbound image set

p. 23, Exercise 2.35, final assertion.

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The restricted map \(f|_A\) is declared a Borel isomorphism to \(B\), with \(B\) unspecified.
~~~~

**Correction or proposal**

~~~~text
Define \(B=f(A)\) and give it the trace Borel structure. This is the Borel image in the preceding clause, so injectivity gives a bijection and the exercise has its intended meaning.
~~~~

**Evidence**

~~~~text
The exercise specifies only \(X,Y,A,f\). For the identity map on a two-point set with \(A\) a singleton, the restriction cannot be onto the whole target.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-49

## OA7-C6-1994-50

**Documented** · induction index

p. 23, Lemma 2.37, final paragraph, continued at the top of p. 24.

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The inductive assumption calls \(V_\beta\) universal for \(\boldsymbol\Pi^0_\alpha\) at each \(\beta<\alpha\).
~~~~

**Correction or proposal**

~~~~text
Use \(\boldsymbol\Pi^0_\beta\) at each \(1\le\beta<\alpha\). The sequence with \(\sup_n(\beta_n+1)=\alpha\) can be chosen nondecreasing and positive. The construction on p. 24 uses exactly the sections at the ranks \(\beta_n\).
~~~~

**Evidence**

~~~~text
The induction so far only constructs a universal set at the earlier rank \(\beta\). For example sections of a closed \(V_1\) must be closed and cannot cover all \(G_\delta\) subsets of the real line, such as the open interval \((0,1)\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-50

## OA7-C6-1994-13

**Documented** · index slip

p. 23, Lemma 2.37, first coding paragraph following the open-set display.

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The equivalence for \(x\in A\) refers to \((f,x)\in U_0\).
~~~~

**Correction or proposal**

~~~~text
Read \(U_1\) throughout this initial step. The construction is unchanged.
~~~~

**Evidence**

~~~~text
The constructed open set is \(U_1\), and the conclusion immediately names \(U_1\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-13

## OA7-C6-1994-52

**Documented** · unbound parameter space and notation

p. 24, Corollary 2.38(i), proof from the universal set to the diagonal test.

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The universal set is introduced as \(U\) and used as \(U_\alpha\), and the section parameter \(y\) is taken from \(X\).
~~~~

**Correction or proposal**

~~~~text
Write \(U=U_\alpha\) and take \(y\in\mathcal C\) throughout (i). The contradiction tests the diagonal at this same parameter.
~~~~

**Evidence**

~~~~text
The universal set is in \(\mathcal C\times\mathcal C\), so its section parameters are Cantor codes. Part (i) gives no such role to \(X\), which first appears in (ii).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-52

## OA7-C6-1994-51

**Documented** · wrong dual-class symbol

p. 24, Corollary 2.38(i)–(ii), including the last equality in the proof of (ii).

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The displays compare \(\boldsymbol\Sigma^0_\alpha\) with itself for inequality. The restriction step likewise equates the additive class on \(P\) with itself.
~~~~

**Correction or proposal**

~~~~text
Compare \(\boldsymbol\Sigma^0_\alpha\) with \(\boldsymbol\Pi^0_\alpha\) for \(1\le\alpha<\omega_1\). An equality of those classes on the ambient space would restrict to equality of the two classes on a Cantor copy, contradicting (i). The proper inclusion into \(\boldsymbol\Delta^0_{\alpha+1}\) follows from the multiplicative witness.
~~~~

**Evidence**

~~~~text
Each displayed inequality is reflexively false. At rank one in Cantor space a nonisolated singleton is closed but not open. The diagonal argument constructs a multiplicative set outside the additive class.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-51

## OA7-C6-1994-53

**Documented** · restricted test domain

p. 24, Definition 2.39, last quantifier.

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
Wadge reducibility via \(f:X\to Y\) tests \(x\in A\) exactly when \(f(x)\in B\) only for \(x\in A\).
~~~~

**Correction or proposal**

~~~~text
Test every \(x\in X\), equivalently require \(A=f^{-1}(B)\). This also tests nonmembership.
~~~~

**Evidence**

~~~~text
For a singleton \(X=Y\), \(A=\varnothing\) and \(B=Y\), the printed test holds vacuously. Yet every map has inverse image of \(B\) equal to \(X\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-53

## OA7-C6-1994-31

**Documented** · implicit choice of complete metric

p. 3, Lemma 1.5 and uses in Theorems 1.17 and 1.19 on pp. 6–7.

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The proof passes from the Cauchy property to a limit using Polishness.
~~~~

**Correction or proposal**

~~~~text
Take diameters in a fixed complete compatible metric. The conclusion and applications then hold.
~~~~

**Evidence**

~~~~text
The usual metric on \((0,1)\) is compatible with a Polish topology but the relatively closed sets \((0,1/(n+2)]\) have diameter tending to zero and empty intersection. The interval is Polish by the log-odds homeomorphism onto the line.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-31

## OA7-C6-1994-30

**Documented** · implicit nonemptiness

p. 3, Lemma 1.5, descending closed sets.

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The proof takes \(x_n\in X_n\) without an explicit nonempty hypothesis.
~~~~

**Correction or proposal**

~~~~text
Use nonempty closed sets. The displayed Cauchy argument then works in a complete compatible metric.
~~~~

**Evidence**

~~~~text
Under the convention \(\operatorname{diam}\varnothing=0\) a constantly empty chain satisfies the diameter test and has empty intersection.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-30

## OA7-C6-1994-42

**Documented** · index convention for the embedding

p. 3, Theorem 1.4, choice of distance coordinates and continuity estimate.

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The dense list starts with \(x_0\) while the distance list begins at \(x_1\). The weighted sum of \(\epsilon\) is bounded strictly by \(\epsilon\).
~~~~

**Correction or proposal**

~~~~text
Use all terms of the dense list, for example with zero-based coordinates. Bound each coordinate difference by \(d(x,y)<\epsilon/2\) to obtain the strict estimate after summing.
~~~~

**Evidence**

~~~~text
Enumerate a countably infinite discrete space without repetitions with distance \(1/2\) between distinct points. Omitting the initial point makes the codes of \(x_n\) for \(n\ge1\) converge coordinatewise to the code of \(x_0\), although \(x_n\) cannot converge to \(x_0\). The weights of the zero-based metric sum to one.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-42

## OA7-C6-1994-26

**Documented** · missing scale and metric notation

p. 3, Theorem 1.4, inverse-continuity estimate.

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The lower bound is \(1/(3(2^{n+1}))\) when \(|y-x_n|>2\epsilon/3\).
~~~~

**Correction or proposal**

~~~~text
Use \(d(y,x_n)\) and \(\epsilon/(3\cdot 2^{n+1})\) for the bound and the inverse continuity radius, with zero-based coordinates. The single coordinate difference exceeds \(\epsilon/3\).
~~~~

**Evidence**

~~~~text
In a two-point metric of diameter \(\epsilon=1/100\), put \(x=x_n\) with \(n=1\) and let \(y\) be the other point. The product distance is at most \(1/100<1/12\). In a general metric space subtraction also need not be defined.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-26

## OA7-C6-1994-29

**Documented** · missing separability

p. 3, examples immediately above Lemma 1.5.

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The list of Polish spaces includes \(\ell^\infty\) and unqualified \(L^p\).
~~~~

**Correction or proposal**

~~~~text
Omit normed \(\ell^\infty\). For \(1\le p<\infty\), use \(\ell^p\) on the naturals and separable \(L^p\), for example on the Lebesgue unit interval.
~~~~

**Evidence**

~~~~text
In the sup norm, all different binary sequences are at distance one. This uncountable separated family precludes separability. For uncountable counting measure the unit point masses also form an uncountable separated family in \(L^p\) for \(1\le p<\infty\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-29

## OA7-C6-1994-27

**Documented** · wrong space

p. 3, first function-space paragraph.

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The approximation sentence refers to a function in \(I\).
~~~~

**Correction or proposal**

~~~~text
Use functions in \(C(I)\). Uniform continuity and rational polygonal approximations give separability.
~~~~

**Evidence**

~~~~text
The space \(I\) was defined as an interval. Uniform approximation by continuous polygonal functions would also fail for a discontinuous step function on the interval.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-27

## OA7-C6-1994-28

**Documented** · missing target metric

p. 3, metric on the general function space.

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
For Polish \(Y\), the display uses \(|f(x)-g(x)|\).
~~~~

**Correction or proposal**

~~~~text
Use the supremum of \(d_Y(f(x),g(x))\) for a complete compatible metric on \(Y\). For an empty domain give the unique map distance zero from itself.
~~~~

**Evidence**

~~~~text
Two arbitrary points of a Polish space need not admit subtraction.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-28

## OA7-C6-1994-25

**Documented** · unbound index

p. 3, proof of Example 1.3, formula for the dense family.

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The cutoff for \(f_\sigma(n)\) is \(i<|\sigma|\).
~~~~

**Correction or proposal**

~~~~text
Use \(n<|\sigma|\). The dense sequences are used when all factors are nonempty. An empty factor makes the product empty and Polish.
~~~~

**Evidence**

~~~~text
With \(i=0\) and a word of length one, the first case can try to evaluate \(\sigma(1)\), which is undefined.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-25

## OA7-C6-1994-01

**Documented** · wrong image

p. 34, Lemma 4.2(ii).

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The nonempty alternative has \(f(\mathcal N)=X\).
~~~~

**Correction or proposal**

~~~~text
Use \(f(\mathcal N)=A\), as in the next implication. This gives the intended equivalence.
~~~~

**Evidence**

~~~~text
For \(X=\{0,1\}\), \(A=\{0\}\), the composition in the proof can have only the value \(0\). More generally the printed alternative holds independently of \(A\) for every nonempty Polish target. It therefore also holds for a nonanalytic subset of Cantor space.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-01

## OA7-C6-1994-02

**Documented** · missing empty branch

p. 34, Lemma 4.2, implications (i) to (ii) and (ii) to (iii).

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The proof takes \(g(\mathcal N)=B\), then uses the graph of a map with image \(A\) for (iii).
~~~~

**Correction or proposal**

~~~~text
For the empty case use the first alternative of (ii) and the empty closed witness in (iii). Only apply the displayed parametrizations in the nonempty case. Definition 4.4 is unaffected.
~~~~

**Evidence**

~~~~text
If \(A=\varnothing\), then \(B=\varnothing\). The nonempty space \(\mathcal N\) has no map with empty image.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-02

## OA7-C6-1994-05

**Documented** · orientation convention for the order code

p. 35, Example 4.6, well-order test, compared with Example 2.12 on p. 17.

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The formula excludes infinite paths with all \(x(f(n),f(n+1))=1\).
~~~~

**Correction or proposal**

~~~~text
For a less-than code test \(x(f(n+1),f(n))=0\) at some \(n\) for each \(f\). The printed test works as it stands for a greater-than code. In either convention the coanalytic conclusion stands.
~~~~

**Evidence**

~~~~text
If \(x(i,j)=1\) means \(i<_{x}j\), the code of the usual well-order and \(f(n)=n\) falsify the test. Example 2.12 states the strict order axioms without designating the stored direction as less-than or greater-than.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-05

## OA7-C6-1994-04

**Documented** · projection argument

p. 35, Lemma 4.5(iii), closed-set representation.

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The premise for \(C\subseteq\mathcal N\times Y\) is \(\pi_Y(X)=A\).
~~~~

**Correction or proposal**

~~~~text
Take \(C\) closed with \(\pi_Y(C)=A\). Intersect the pullbacks of \(C\) and the graph in \(\mathcal N\times X\times Y\) and project to \(X\), as in the next line.
~~~~

**Evidence**

~~~~text
Here \(X\) is the source space of \(f\), with no specified realization as a subset of \(\mathcal N\times Y\). It does not encode the chosen \(A\subseteq Y\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-04

## OA7-C6-1994-03

**Documented** · wrong object

p. 35, Lemma 4.5(iii), opening sentence of the proof.

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The phrase is “\(G(f)\) is the graph of \(X\)”.
~~~~

**Correction or proposal**

~~~~text
Read “the graph of \(f\)”. The inverse-image proof uses this graph.
~~~~

**Evidence**

~~~~text
The very next line tests \((x,y)\in G(f)\), which requires \(y=f(x)\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-03

## OA7-C6-1994-09

**Documented** · ambient space distinction

p. 36, Example 4.10, final sentence.

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The conclusion switches from uncountable compact sets to uncountable closed sets.
~~~~

**Correction or proposal**

~~~~text
The argument as given proves the asserted compact-set result. To treat closed sets use the Effros space. For a countable open base, inclusion of \(P\) in \(F\) means that every basic open set hit by \(P\) is hit by \(F\). This is Borel. A nonempty perfect compact subset witnesses uncountability in either case.
~~~~

**Evidence**

~~~~text
For \(X=\mathbb R\), the whole line is uncountable and closed but is absent from \(K(X)\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-09

## OA7-C6-1994-08

**Documented** · missing nonemptiness

p. 36, Example 4.10, perfect-subset test. Compare Definition 1.21 on p. 7 and Definition 1.38 on p. 13.

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The existence of a perfect compact subset is said to characterize uncountability of a compact set.
~~~~

**Correction or proposal**

~~~~text
Require \(P\ne\varnothing\). This is the open condition of hitting the whole space, so the projection is still analytic.
~~~~

**Evidence**

~~~~text
The empty set is explicitly perfect on p. 7 and is compact under Definition 1.38. It is a subset of every singleton.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-08

## OA7-C6-1994-07

**Documented** · missing bijectivity

p. 36, Example 4.8, binary-relation display.

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The existential variable \(f:\mathbb N\to\mathbb N\) is only required to preserve and reflect the binary relation.
~~~~

**Correction or proposal**

~~~~text
Quantify over permutations. In Baire space injectivity is a countable intersection of clopen tests and surjectivity a countable intersection of open tests. The projection is still analytic.
~~~~

**Evidence**

~~~~text
Let the first relation be empty and the second consist only of \((1,1)\). The constant map with value \(0\) satisfies the display, but no bijection preserves and reflects these relations.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-07

## OA7-C6-1994-54

**Documented** · pair-space notation

p. 36, Example 4.8, first line, with the definition of the model space preceding Theorem 1.35.

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The pair \((\mathcal M_0,\mathcal M_1)\) is written as belonging to \(\operatorname{Mod}(\mathcal L)\).
~~~~

**Correction or proposal**

~~~~text
Interpret the membership componentwise, equivalently place the ordered pair in \(\operatorname{Mod}(\mathcal L)^2\). This clarification is separate from the permutation condition in the next display.
~~~~

**Evidence**

~~~~text
The model space parametrizes one structure on \(\mathbb N\). For one binary relation, a model specifies one subset of \(\mathbb N^2\), whereas an isomorphism test compares two such subsets.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-54

## OA7-C6-1994-11

**Documented** · omitted base case in stated range

p. 36, Lemma 4.11 opening proof, compared with Lemma 2.37, p. 23.

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
Lemma 2.37 is invoked for universal closed sets. Its stated range is \(1<\alpha<\omega_1\).
~~~~

**Correction or proposal**

~~~~text
Include the initial level explicitly. Complementing the universal open set in the product gives the universal closed set needed in Lemma 4.11.
~~~~

**Evidence**

~~~~text
Closed sets are the multiplicative class at \(\alpha=1\), outside the displayed range. The proof begins with a universal open set.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-11

## OA7-C6-1994-10

**Documented** · wrong ambient products

p. 36, Lemma 4.11, definition of the projected set and next sentence.

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The bound pair \((a,x)\) belongs to \(\mathcal N\times\mathbb N\) and \(U\) is then placed in \(\boldsymbol\Sigma^1_1(X)\).
~~~~

**Correction or proposal**

~~~~text
Use \((a,x)\in\mathcal C\times X\) and \(U\in\boldsymbol\Sigma^1_1(\mathcal C\times X)\). Then every projection of a closed section has the intended type.
~~~~

**Evidence**

~~~~text
The closed witness lies in \(\mathcal C\times\mathcal N\times X\). For uncountable \(X\) restricting the last coordinate to naturals already prevents the section \(X\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-10

## OA7-C6-2007-05

**Documented** · missing letter

p. 4, Example 1.9, closing sentence.

*Version*  
Descriptive Set Theory, 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The wording is “the elements the converge to”.
~~~~

**Correction or proposal**

~~~~text
Read “the elements they converge to”. The inverse relations follow coordinatewise.
~~~~

**Evidence**

~~~~text
The objects converging are the two sequences of permutations and their inverses.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2007-05

## OA7-C6-2007-04

**Documented** · empty open set

p. 4, Lemma 1.6, choice of the open balls in the first sentence of the proof.

*Version*  
Descriptive Set Theory, 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The open sets are listed as a sequence of balls having centres in the dense set and closures inside the prescribed open set.
~~~~

**Correction or proposal**

~~~~text
Handle \(U=\varnothing\) by the empty cover or by empty sets of diameter zero. For nonempty \(U\) the given construction applies.
~~~~

**Evidence**

~~~~text
For \(U=\varnothing\) there is no such ball of positive radius and hence no such sequence of balls.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2007-04

## OA7-C6-1989-01

**Documented** · implicit diagonal convention

p. 4, first metric display after Definition 1.7.

*Version*  
Descriptive Set Theory, 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The distance is specified by the least index \(n\) with \(f(n)\ne g(n)\).
~~~~

**Correction or proposal**

~~~~text
Set \(d(f,f)=0\) and use the first difference for distinct sequences. The topology and completeness assertion stand.
~~~~

**Evidence**

~~~~text
For \(g=f\) there is no such least index.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1989-01

## OA7-C6-1989-02

**Documented** · word misprint

p. 5, Exercise 1.12, first line.

*Version*  
Descriptive Set Theory, 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The condition defining a dyadic rational is printed as “is” immediately before \(x=m/2^n\).
~~~~

**Correction or proposal**

~~~~text
Read “if”. The exercise and the convention of Example 2.31 stand.
~~~~

**Evidence**

~~~~text
The page reads “a dyadic-rational is” where the following formula gives the condition for membership.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1989-02

## OA7-C6-1994-33

**Documented** · root index

p. 6, Theorem 1.17(iii), and p. 7, proof of Theorem 1.19(iv).

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The diameter bound \(1/|\sigma|\) is written for the whole tree.
~~~~

**Correction or proposal**

~~~~text
Impose the bound only at positive lengths. The continuity arguments likewise use positive lengths.
~~~~

**Evidence**

~~~~text
The root is the empty word of length zero. Its prescribed diameter bound is undefined.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-33

## OA7-C6-1994-32

**Documented** · missing nonempty target

p. 6, Theorem 1.17, including its opening motivation.

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
Every Polish space, in particular every closed subset of Baire space, is to be the continuous image of Baire space.
~~~~

**Correction or proposal**

~~~~text
Require nonempty \(X\). Choose nonempty child sets, using repetitions when necessary. The construction then yields the stated open continuous surjection.
~~~~

**Evidence**

~~~~text
The empty space is Polish under Definition 1.1 and is closed in Baire space. No map from the nonempty Baire space to it exists.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-32

## OA7-C6-1994-34

**Documented** · point versus singleton

p. 6, Theorem 1.17, intersection display, and p. 7, proof of Theorem 1.19, definition of the map.

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The point \(\phi(f)\) is identified with a singleton intersection.
~~~~

**Correction or proposal**

~~~~text
Equate each intersection to \(\{\phi(f)\}\). This defines \(\phi(f)\) as its unique point.
~~~~

**Evidence**

~~~~text
An intersection of the cells is a subset of \(X\). Its unique element belongs to \(X\). In the first display the singleton \(\{\phi(f)\}\) is already on the right.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-34

## OA7-C6-1994-35

**Documented** · word misprints

p. 6, paragraph immediately before Lemma 1.18.

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The phrases “if it a countable union”, “and” before the class name and “an” before the final plural class name occur in the definition and conclusions.
~~~~

**Correction or proposal**

~~~~text
Read “if it is a countable union” and use the singular with “an” in both conclusions. The finite intersection argument stands.
~~~~

**Evidence**

~~~~text
Each conclusion describes a single set expressed as a countable union of closed sets.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-35

## OA7-C6-1994-41

**Documented** · wrong subject

p. 7, Definition 1.21.

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The defining condition for perfect \(P\subseteq X\) is imposed on \(X\).
~~~~

**Correction or proposal**

~~~~text
Require \(P\) to be closed in \(X\) with no isolated points in its own topology. This includes the empty set as the next line states.
~~~~

**Evidence**

~~~~text
With \(X=\mathbb R\) this would make its singleton subsets perfect. Each singleton has an isolated point.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-41

## OA7-C6-1994-40

**Documented** · missing nonempty condition

p. 7, Exercise 1.20.

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
Every closed \(X\subseteq Y\) in Baire space is required to admit a retraction from \(Y\).
~~~~

**Correction or proposal**

~~~~text
Assume \(X\ne\varnothing\), or treat \(X=Y=\varnothing\) separately. For points outside \(X\), take the first prefix whose cylinder avoids \(X\) and return a fixed point of \(X\) in the parent cylinder. This rule is locally constant off \(X\) and continuous at each fixed point by common prefixes.
~~~~

**Evidence**

~~~~text
Take \(X=\varnothing\) and \(Y\) a singleton. No map \(Y\to X\) exists.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-40

## OA7-C6-1994-37

**Documented** · intersection in place of union

p. 7, Lemma 1.18, formula for the disjoint pieces.

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The formula subtracts the intersection of the preceding open sets.
~~~~

**Correction or proposal**

~~~~text
Subtract \(\bigcup_{j<n}O_j\) from \(O_n\) before intersecting with \(F\). The pieces are disjoint and cover \(F\cap O\). Each piece is a relatively open part of a closed set with closure in \(F\cap O\).
~~~~

**Evidence**

~~~~text
On a discrete pair take \(F=O\) equal to the pair and start the list of open sets with \(\{a\},\{b\},\{a\}\). The third set retains \(a\), duplicating the first when the initial piece is taken in full.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-37

## OA7-C6-1994-36

**Documented** · index reversal

p. 7, Lemma 1.18, reduction to locally closed pieces.

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The displayed closure bound uses \(C_i\setminus C_{i+1}\) for an increasing closed exhaustion.
~~~~

**Correction or proposal**

~~~~text
Use \(\overline{C_i\setminus C_{i-1}}\subseteq C_i\) for \(i\ge1\) and take \(C_0\) as the first layer.
~~~~

**Evidence**

~~~~text
This difference is empty and gives no bound for the actual new layer \(C_i\setminus C_{i-1}\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-36

## OA7-C6-1994-38

**Documented** · reversed prefix condition

p. 7, Theorem 1.19, clause (iii) of the construction.

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The inclusion \(\overline{X_\tau}\subseteq X_\sigma\) is required when \(\tau\subset\sigma\).
~~~~

**Correction or proposal**

~~~~text
Require \(\sigma\subset\tau\) with strict prefix. This is the nesting supplied by the corrected partition argument.
~~~~

**Evidence**

~~~~text
Taking \(\tau\) to be the root would force each first-level child to contain the whole space, contrary to disjointness for nonempty \(X\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-38

## OA7-C6-1994-39

**Documented** · branch versus finite word

p. 7, Theorem 1.19, final displayed-in-text intersection.

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The last intersection uses \(X_{f_n}\).
~~~~

**Correction or proposal**

~~~~text
Use \(\bigcap_n X_{f|n}\). The closure nesting puts every point of all closed cells in every preceding cell. This proves closedness of the coding domain.
~~~~

**Evidence**

~~~~text
The \(f_n\) are infinite sequences. The cells are indexed by finite words. At each fixed length the eventual common word is \(f|n\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-39

## OA7-C6-1996-03

**Documented** · scope of the characterization

§1 p. 5, last sentence in the cylinder paragraph before Lemma 1.14

*Version*  
Descriptive Set Theory, Fall 2002, UIC author PDF · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The parenthetical explanation of total disconnectedness says that any open set is a union of two disjoint open sets.
~~~~

**Correction or proposal**

~~~~text
Total disconnectedness means connected subsets have at most one point. In Baire space any two distinct points differ at some coordinate and a clopen cylinder separates them. Every nonempty open set in this particular space can also be split into two nonempty open pieces.
~~~~

**Evidence**

~~~~text
If one piece may be empty the property is true even of the connected real line. If both must be nonempty it fails for the empty open set and for an isolated open singleton in a discrete space.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1996-03

## OA7-C6-1996-02

**Documented** · implicit membership and defined-coordinate conventions

§1 p. 5, paragraph defining basic cylinders before Lemma 1.14

*Version*  
Descriptive Set Theory, Fall 2002, UIC author PDF · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The cylinder \(N_\sigma\) is called a neighbourhood of \(f\) without a preceding assumption that \(f\) extends \(\sigma\). In the complement formula the differing coordinate is required only to belong to the domain of \(\sigma\).
~~~~

**Correction or proposal**

~~~~text
Take \(f\) extending \(\sigma\), and in the complement use words differing at an index in both domains. Equivalently take all words of length \(|\sigma|\) different from \(\sigma\). This gives the same clopen basis.
~~~~

**Evidence**

~~~~text
For the word \((0)\), the constant sequence of ones lies outside the cylinder. The empty word has no zeroth coordinate to compare with the entry of \((0)\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1996-02

## OA7-C6-1996-01

**Documented** · reversed inclusion

§1 p. 5, paragraph immediately following Definition 1.15

*Version*  
Descriptive Set Theory, Fall 2002, UIC author PDF · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
For the set \(T^\prime\) of nodes of \(T\) lying on infinite paths, the text gives \(T\subseteq T^\prime\).
~~~~

**Correction or proposal**

~~~~text
Read \(T^\prime\subseteq T\). Prefixes and a successor of a retained node lie on the same path. Every branch of \(T\) has all its prefixes retained, so the bodies coincide. The characterization of closed sets stands.
~~~~

**Evidence**

~~~~text
The tree consisting of the empty word alone has no branch and its pruned subtree is empty. Its single node is not in \(T^\prime\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1996-01

## OA7-C6-1994-06

**Editorial** · unmatched parenthesis

pp. 35–36, Example 4.7, display on p. 36.

*Version*  
Descriptive Set Theory, Fall 2002 · 2002 · University of Illinois at Chicago course notes · https://homepages.math.uic.edu/~marker/math512/dst.pdf

**Reading or claim**

~~~~text
The condition on \(f\) has an opening parenthesis before the first universal quantifier over \(n\) and none closing it after the consequent.
~~~~

**Correction or proposal**

~~~~text
Close the implication before the final brace and quantify over maps \(\mathbb N\to\mathbb N^{<\omega}\). The assertion holds for strict prefix.
~~~~

**Evidence**

~~~~text
The implication must be in the scope of the same quantifier over functions on both sides.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1994-06
