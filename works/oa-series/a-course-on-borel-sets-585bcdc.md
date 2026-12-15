# A Course on Borel Sets

S. M. Srivastava

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

72 documented · 3 editorial

## OA7-C6-2001-05

**Documented** · missing linear-order guard

Example 4.9.4, pp. 166–167, both comparisons. Compare the order convention on p. 8 and Example 4.2.2 p. 137.

*Version*  
A Course on Borel Sets (1998), supplied part 13 PDF · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
For arbitrary \(x\in 2^{\mathbb N\times\mathbb N}\), the two tests use the strict part \(m<_x n\) given by \(x(m,n)=1\) and \(x(n,m)=0\). With \(y\in WO\) each test is claimed to imply \(x\in WO\).
~~~~

**Correction or proposal**

~~~~text
Require \(x\in LO\) first, with the full natural domain for the displayed fixed-domain formulas. On linear orders the strict biconditional forces injectivity. For a well-ordered target the source is then well-ordered. Its type is at most that of the target, and is strictly smaller for the bounded test, by comparison of well-orders. The converse uses the initial-segment embeddings. The guard is Borel, preserving analyticity and the canonical norm. On varying domains test the active indices and the target membership explicitly.
~~~~

**Evidence**

~~~~text
Take the all-ones matrix for \(x\), and let \(y\) be the usual reflexive natural order, starting with zero. The strict part of \(x\) is empty. A constant map to zero satisfies the biconditional for every pair and has image strictly below \(1\). Yet \(x\) fails antisymmetry.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2001-05

## OA7-C6-2001-06

**Documented** · implicit nonempty variable domain

Example 4.9.6, p. 167, definitions of the starred classes.

*Version*  
A Course on Borel Sets (1998), supplied part 13 PDF · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
The diagonal domain is allowed to vary, and the least-element test is \(\alpha(0,m)=1\) for every \(m\in D(\alpha)\).
~~~~

**Correction or proposal**

~~~~text
Use orders supported exactly on their diagonal domains, impose \(0\in D(\alpha)\), and then apply the stated least-element condition. This permits every nonzero countable order type. The Borel and coanalytic classifications are unchanged by the additional coordinate test.
~~~~

**Evidence**

~~~~text
If the order is allowed on any subset, the all-zero matrix has empty domain and passes that universal condition vacuously. It has no least element. If the preceding fixed-domain convention is retained instead, the formulas do not supply the required finite orders.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2001-06

## OA7-C6-2001-07

**Documented** · successor shift

Example 4.9.6, p. 167, last two rank equivalences and continuation p. 168. Compare Example 2.5.13 pp. 72–73 and the type convention on p. 166.

*Version*  
A Course on Borel Sets (1998), supplied part 13 PDF · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
The proposed tests are \(R(\alpha,K)\iff\rho(K)\ge|\alpha|+1\) and \(S(\alpha,K)\iff\rho(K)=|\alpha|+1\) for countable compact \(K\) and starred well-order \(\alpha\).
~~~~

**Correction or proposal**

~~~~text
Omit the added successor in both comparisons. At a node of position \(\xi\) the set \(f(m)\) is contained in \(K^\xi\) for \(R\), and equals \(K^\xi\) for \(S\), by induction and the intersection of the derivatives at all earlier stages. Nonempty witnesses at all nodes require \(\rho(K)\ge|\alpha|\), and the final intersection in \(S\) says \(K^{|\alpha|}=\varnothing\). Conversely take these derivatives. The successor code on p. 168 still gives the strict inequality, so the norm conclusion stands with the domain correction.
~~~~

**Evidence**

~~~~text
Use the intended one-point order on \(\{0\}\) and \(K=\{x\}\). Put \(f(0)=K\). Both tests hold since the first derivative is empty, but the first empty stage is \(1=|\alpha|\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2001-07

## OA7-C6-2009-01

**Documented** · implicit completion convention

Example 5.8.1 p. 206, defining the family of ideals.

*Version*  
A Course on Borel Sets (1998), supplied part 13 PDF · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
The kernel is defined on Borel sets while the test \(P(x,N)=0\) is stated for subsets \(N\subseteq Y\).
~~~~

**Correction or proposal**

~~~~text
Take all subsets of null Borel sets, equivalently all sets of outer probability zero. The tests on Borel sections remain identical and these classes are hereditary sigma-ideals.
~~~~

**Evidence**

~~~~text
For a point mass at zero on the line take a non-Borel subset of the open unit interval. The kernel on its Borel domain cannot evaluate this set directly, but its outer probability is zero.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2009-01

## OA7-C6-2009-04

**Documented** · wrong input set

Example 5.8.6 p. 208, display defining E. Compare Example 5.1.7 p. 185.

*Version*  
A Course on Borel Sets (1998), supplied part 13 PDF · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
The starting closed set with no Borel uniformization is named \(C\), but the pairs in the definition of \(E\) are taken from \(B\).
~~~~

**Correction or proposal**

~~~~text
Use pairs from \(C\), with \(f_s\) from Baire space onto its cylinder at \(s\). The images are closed and the union has dense sections. Given a Borel choice from the union, select the first index in a fixed enumeration whose closed image contains the selected pair. Applying that piece’s inverse gives a Borel choice from \(C\), a contradiction.
~~~~

**Evidence**

~~~~text
The preceding \(B\) is an arbitrary Borel relation with dense \(G_\delta\) sections. For \(B=[0,1]\times\mathbb N^{\mathbb N}\) the displayed union is the full product, which admits a constant section.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2009-04

## OA7-C6-2000-17

**Documented** · empty base and empty exponent

Exercise 1.5.1, p. 15, last inequality, together with the cardinal power definition on p. 14.

*Version*  
A Course on Borel Sets, 1998 · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
For \(\lambda\le\mu\), the exercise includes \(\kappa^\lambda\le\kappa^\mu\) for every cardinal \(\kappa\).
~~~~

**Correction or proposal**

~~~~text
For \(\kappa>0\) extend each function along an injection of the domain by a fixed default value. For \(\kappa=0\) exclude exactly the case \(\lambda=0<\mu\). The other inequalities stand.
~~~~

**Evidence**

~~~~text
With \(\kappa=\lambda=0\) and \(\mu=1\), there is one function from the empty set to itself and no function from a singleton to the empty set. The inequality would say \(1\le0\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2000-17

## OA7-C6-2007-21

**Documented** · empty-target convention

Exercise 2.1.22 p. 46, extension into a bounded closed convex set.

*Version*  
A Course on Borel Sets (1998), supplied part 13 PDF · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
Every continuous \(f:A\to K\) from a closed subset of a metrizable \(X\) is to extend to \(X\) for any closed bounded convex \(K\subseteq\mathbb R^n\).
~~~~

**Correction or proposal**

~~~~text
For nonempty \(X\) require \(K\ne\varnothing\). Extend the coordinates into bounding intervals by the preceding theorem after rescaling, then compose with continuous nearest-point projection onto the nonempty closed convex target. For \(X=\varnothing\) there is nothing to extend.
~~~~

**Evidence**

~~~~text
If convex sets may be empty, take \(X\) a singleton, \(A=K=\varnothing\). The empty map is continuous, but no map from \(X\) into \(K\) exists.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2007-21

## OA7-C6-2041-10

**Documented** · nonempty domain needed if empty spaces are admitted

Exercise 2.6.6 p. 76, first hypothesis.

*Version*  
A Course on Borel Sets (1998), supplied edition · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
The domain of the continuous maps is any second countable metrizable space and the target an uncountable Polish space.
~~~~

**Correction or proposal**

~~~~text
Assume a nonempty domain. Constant maps give the lower bound and values on a countable dense set give the upper bound. Baire space as used in 3.3.18 is nonempty.
~~~~

**Evidence**

~~~~text
There is just one map from the empty space to the real line. The cardinality in the conclusion is the continuum.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2041-10

## OA7-C6-2012-01

**Documented** · argument letter

Proof of Theorem 5.2.1 p. 190, immediately after the covering assertion for the sets indexed by k.

*Version*  
A Course on Borel Sets (1998), supplied part 13 · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
The point approximating the preceding centre is written as belonging to \(F(X)\).
~~~~

**Correction or proposal**

~~~~text
Choose the point in \(F(x)\). The strict distance bound permits this choice and leaves room for the subsequent dense approximation.
~~~~

**Evidence**

~~~~text
The estimate preceding the choice involves \(d(s_{n-1}(x),F(x))\). The needed point is a member of that particular value. Membership in the union of values alone would give no bound on distance to the value at \(x\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2012-01

## OA7-C6-2007-17

**Documented** · empty second closed set

Proposition 2.1.19 p. 45, invocation of Proposition 2.1.18 pp. 44–45.

*Version*  
A Course on Borel Sets (1998), supplied part 13 PDF · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
For nonempty closed \(A=\bigcap_n U_n\) the proof invokes 2.1.18 to separate \(A\) and \(X\setminus U_n\) by values zero and one.
~~~~

**Correction or proposal**

~~~~text
Take \(f_n=0\) identically whenever \(U_n=X\). At other indices use 2.1.18. The weighted sum still vanishes exactly on \(A\), so the proposition stands.
~~~~

**Evidence**

~~~~text
Proposition 2.1.18 assumes both sets are nonempty. Take \(A=X\ne\varnothing\). Then \(U_n=X\) for every \(n\), and each second closed set is empty.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2007-17

## OA7-C6-2009-08

**Documented** · unbound second space

Proposition 5.8.10 p. 209, converse after the definition of S.

*Version*  
A Course on Borel Sets (1998), supplied part 13 PDF · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
The product for \(S\subseteq X\times X\) is given as \(\mathcal A\otimes\mathcal B_Y\).
~~~~

**Correction or proposal**

~~~~text
Use \(\mathcal A\otimes\mathcal B_X\). The real diagonal is closed, and its inverse image under \((x,y)\mapsto(f(x),f(y))\) is \(S\). The application of 5.8.8 follows.
~~~~

**Evidence**

~~~~text
Both \(f(x)\) and \(f(y)\) use arguments in \(X\). The conditional law acts on \(\mathcal B_X\), and no separate Y is introduced.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2009-08

## OA7-C6-2009-07

**Documented** · conditional integral identity fails

Proposition 5.8.10 p. 209, definition of Q and assertion immediately following.

*Version*  
A Course on Borel Sets (1998), supplied part 13 PDF · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
The point mass \(Q(x,\cdot)=\delta_{g(x)}\) is claimed to be an everywhere proper conditional distribution given \(f\).
~~~~

**Correction or proposal**

~~~~text
Begin with an ordinary conditional kernel, proper almost everywhere as recalled on p. 209. Its proper locus is measurable for \(\mathcal A=\sigma(f)\), since the set \(S=\{(x,y):f(x)=f(y)\}\) belongs to \(\mathcal A\otimes\mathcal B_X\) and its section probability is measurable by the rectangle and Dynkin class argument. Keep the kernel on the mass-one locus and use \(\delta_{g(x)}\) only on its null complement. This retains (i)–(ii) and yields properness everywhere. The proposition stands.
~~~~

**Evidence**

~~~~text
Give \(X=\{0,1\}\) equal point masses and take \(f=g=0\). For \(A=X\) and \(B=\{1\}\), the integral in (ii) is zero while \(P(A\cap B)=1/2\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2009-07

## OA7-C6-2009-06

**Documented** · wrong composition requirement

Proposition 5.8.10 p. 209, first sentence of the proof.

*Version*  
A Course on Borel Sets (1998), supplied part 13 PDF · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
The hypothesis there is that \(f\circ g\) is the identity.
~~~~

**Correction or proposal**

~~~~text
Retain the statement’s condition \(f(g(x))=f(x)\) for each \(x\). This places \(g(x)\) in the correct fibre.
~~~~

**Evidence**

~~~~text
For a constant real function on a two-point space a constant self-map \(g\) satisfies \(f\circ g=f\) and is measurable for the trivial sigma-algebra, while the composition cannot be an identity on both points.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2009-06

## OA7-C6-2007-18

**Documented** · empty-domain case

Theorem 2.1.20 p. 45, definitions of h and F.

*Version*  
A Course on Borel Sets (1998), supplied part 13 PDF · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
For an arbitrary closed \(A\), the extension off \(A\) is defined by the ratio of \(\inf_{z\in A} f(z)d(x,z)\) to \(d(x,A)\).
~~~~

**Correction or proposal**

~~~~text
Take the extension identically one when \(A=\varnothing\), then use the proof for nonempty \(A\).
~~~~

**Evidence**

~~~~text
Take a singleton space and \(A=\varnothing\). The unique empty function is continuous into \([1,2]\), but neither infimum in the ratio is finite.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2007-18

## OA7-C6-2007-19

**Documented** · strict endpoint inequality

Theorem 2.1.20 p. 46, boundary continuity argument, item (a).

*Version*  
A Course on Borel Sets (1998), supplied part 13 PDF · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
The estimate uses \(f(x)<2\) when bounding \(f(x)d(x,y)\).
~~~~

**Correction or proposal**

~~~~text
Use \(f(x)\le2\) and \(d(x,y)<r/4\) to obtain the required strict bound \(f(x)d(x,y)<r/2\).
~~~~

**Evidence**

~~~~text
The range is \([1,2]\). The constant function two on the closed half-line in \(\mathbb R\) takes that value at its boundary point.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2007-19

## OA7-C6-2007-20

**Documented** · tolerance convention

Theorem 2.1.20 pp. 45–46, continuity estimates for points off the set and on its boundary.

*Version*  
A Course on Borel Sets (1998), supplied part 13 PDF · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
The proof requests strict errors below \(\epsilon\) and ends with weak bounds by \(\epsilon\). The lower estimate at the boundary takes an infimum after multiplying by \(f(x)-\epsilon\).
~~~~

**Correction or proposal**

~~~~text
Work throughout with \(\eta=\min\{1/2,\epsilon/2\}\) in place of \(\epsilon\). This makes the multiplier positive and every resulting weak bound strictly better than the requested tolerance. Off the set interchange the two arguments for the other inequality. The continuity proof stands.
~~~~

**Evidence**

~~~~text
The weak conclusion suffices by shrinking the tolerance. If \(f(x)-\epsilon<0\), moving that multiplier through the infimum without reversing order is unjustified. For distances one and two and multiplier minus one, the infimum of the products is minus two, rather than minus one.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2007-20

## OA7-C6-1981-08

**Documented** · construction indices and sufficient bounds

Theorem 2.6.10, p. 78, conditions (ii)–(iii), first level and inductive choice of covers

*Version*  
A Course on Borel Sets, 1998 · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
The first cover starts at \(0\), yet the assignment for \(F_i\) begins at \(1\). The first cover has diameter bound \(<1\), and children of strings of length \(k+1\) are constructed using a bound \(<2^{-(k+1)}\).
~~~~

**Correction or proposal**

~~~~text
For nonempty \(X\), use all \(0\le i\le n_0\) and at a node of length \(m\) choose a finite cover by nonempty relatively open sets of diameter \(<2^{-(m+1)}\). Repeat members to equalize the branching number at that level. The closures within the parent give the stated bound. Alternatively weaken (iii) by a factor of two at positive levels. For empty \(X\) use the empty compact domain. No change to the conclusion is needed.
~~~~

**Evidence**

~~~~text
For two points at distance \(3/4\), the singleton cover needs its zeroth member. Omitting that index leaves \(F_0\) undefined. Independently, the cover by one singleton and the entire pair satisfies the written first cover bound, but the entire pair violates the announced bound \(1/2\) at level one. Finer covers can be chosen and an initial rescaling can repair the numerical mismatch. The printed bounds alone already force diameters to tend to zero.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1981-08

## OA7-C6-1981-07

**Documented** · proof step, disjointness of siblings

Theorem 2.6.9, pp. 77–78, first line of the continuation on p. 78. Compare the Lusin scheme conditions on pp. 74–75.

*Version*  
A Course on Borel Sets, 1998 · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
For a closed cover of a node by sufficiently small sets \(C_i\), the child \(C_i\setminus C_{i-1}\) is used in the Lusin scheme.
~~~~

**Correction or proposal**

~~~~text
Use \(C_i\setminus\bigcup_{j<i}C_j\). Each child is the intersection of a closed set and an open set, hence \(F_\sigma\) in a metric space. Its closure lies in \(C_i\) and the children are disjoint, exhaust the parent and retain the required diameter bound. The theorem and the classification stand.
~~~~

**Evidence**

~~~~text
The hypotheses on the cover impose no ordering of overlaps. On a two-point space with distance \(3/4\), take \(C_0=\{a\}, C_1=\{b\}, C_2=\{a\}\), continuing alternately. All are closed of diameter zero, but children 0 and 2 both contain \(a\). A nested cover would justify the immediate predecessor rule, but no increasing cover by sets of diameter less than \(1/2\) can cover this pair.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1981-07

## OA7-C6-2041-11

**Documented** · scope of the cardinality estimate

Theorem 3.3.18 p. 100, proof invoking Exercise 2.6.6 p. 76.

*Version*  
A Course on Borel Sets (1998), supplied edition · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
The exercise assumes a Polish target. The target \(X\) in the theorem may be an arbitrary uncountable Borel subset with the subspace topology.
~~~~

**Correction or proposal**

~~~~text
Apply the exercise for the upper bound to the ambient Polish space, and use the nonempty Borel images from 3.3.17 with the empty set added separately. Equivalently, a continuous map into \(X\) is determined by its values on a countable dense subset. The lower bound on the number of Borel sets comes from all subsets of a fixed countably infinite subset.
~~~~

**Evidence**

~~~~text
For example \(X=\mathbb R\times\mathbb Q\) is uncountable Borel but meagre in itself as the countable union of closed nowhere dense horizontal lines. Thus it is not Polish.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2041-11

## OA7-C6-2009-03

**Documented** · typographical

Theorem 5.8.4 p. 207, last paragraph of the proof before the displayed inverse-image test.

*Version*  
A Course on Borel Sets (1998), supplied part 13 PDF · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
The quantifier adjective is printed “evey”.
~~~~

**Correction or proposal**

~~~~text
Read “every”. The test applies to every finite word.
~~~~

**Evidence**

~~~~text
I checked the spelling on the supplied page image.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2009-03

## OA7-C6-2009-02

**Documented** · implicit closedness step

Theorem 5.8.4 p. 207, proof after the definition of the partitions.

*Version*  
A Course on Borel Sets (1998), supplied part 13 PDF · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
The branch determined by the unique cells \(B_{\alpha|k}\) is declared to lie in \(F\).
~~~~

**Correction or proposal**

~~~~text
By (iv) each prefix cylinder of the chosen branch meets \(F\), since a section outside the ideal cannot be empty. Hence the branch belongs to the closed \(F\). The sequence of points in the next paragraph verifies this too. The uniformization stands.
~~~~

**Evidence**

~~~~text
The cell rule alone determines a sequence in Baire space. Prefix intersection would not ensure membership in a nonclosed parameter set, as the all-zero path and its punctured space show.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2009-02

## OA7-C6-1981-03

**Documented** · empty-set qualification under the convention allowing empty spaces

p. 100, Theorem 3.3.17, first assertion, with p. 79, Theorem 2.6.12

*Version*  
A Course on Borel Sets, 1998 · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
Every Borel subset of a Polish space is the continuous image of \(\mathbb N^{\mathbb N}\).
~~~~

**Correction or proposal**

~~~~text
Require nonempty image for a map from all Baire space. The injective parametrization from a closed subset still permits the empty domain, and the isomorphism theorem is unaffected.
~~~~

**Evidence**

~~~~text
An empty subset of the real line is Borel. No map from the nonempty Baire space into it exists.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1981-03

## OA7-C6-1981-04

**Documented** · cross-reference

p. 100, Theorem 3.3.17, proof. Compare Theorems 2.6.12 and 2.6.13 on p. 79.

*Version*  
A Course on Borel Sets, 1998 · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
The proof cites Theorem 2.6.13 for the continuous parametrization.
~~~~

**Correction or proposal**

~~~~text
For nonempty sets use 3.3.15, then 2.6.12 for the continuous surjection from Baire space. Use 2.6.9 for the closed-domain injective assertion.
~~~~

**Evidence**

~~~~text
The cited theorem concerns Cantor space and compact metric targets. A continuous image of compact Cantor space cannot be the noncompact space of natural numbers with its discrete topology.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1981-04

## OA7-C6-2005-04

**Documented** · typographical

p. 153, paragraph immediately before Theorem 4.5.4, second sentence block following the definition of F.

*Version*  
A Course on Borel Sets (1998), supplied part 13 PDF · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
The reference to previous paragraphs spells the adjective “preceeding”.
~~~~

**Correction or proposal**

~~~~text
Read “preceding paragraphs”. The diagonal argument is unaffected.
~~~~

**Evidence**

~~~~text
The printed line reads “preceeding paragraphs” in the supplied PDF page image.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2005-04

## OA7-C6-2012-02

**Documented** · implicit range of the induction hypothesis

p. 190, proof of Theorem 5.2.1, induction assumption before the sets indexed by k.

*Version*  
A Course on Borel Sets (1998), supplied part 13 PDF · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
The induction constructing \(s_n\) assumes \(s_m\) for all \(m<n\) satisfying (i) and (ii). Condition (ii) compares \(s_m\) and \(s_{m+1}\).
~~~~

**Correction or proposal**

~~~~text
Assume (i) for \(m<n\) and (ii) for \(m+1<n\). The new choice gives (i) at \(n\) and (ii) at \(n-1\). The construction and conclusion stand.
~~~~

**Evidence**

~~~~text
Already at \(n=1\) condition (ii) at \(m=0\) involves the not yet defined \(s_1\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2012-02

## OA7-C6-2012-03

**Documented** · reversed graph coordinates

p. 191, Corollary 5.2.6, displayed closed-set hit identity. Compare Proposition 3.1.21 p. 87 and graph convention in §5.1 p. 184.

*Version*  
A Course on Borel Sets (1998), supplied part 13 PDF · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
For \(f:Y\to X\), \(F(x)=f^{-1}(\{x\})\), the proof intersects \(\operatorname{graph}(f)\) with \(X\times C\) before projecting to \(X\).
~~~~

**Correction or proposal**

~~~~text
Use the transpose in \(X\times Y\) or simply write \(F^{-1}(C)=f(C)\). This set is compact, hence closed. Every open subset of a compact metric space is a countable union of compact sets, so open hits have the required countable-union form. The corollary stands.
~~~~

**Evidence**

~~~~text
The graph convention on p. 87 puts the argument first. For \(Y=C=\{0\}\), \(X=\{1\}\) and \(f(0)=1\), the graph is \(\{(0,1)\}\). The displayed intersection is empty, but the hit set is \(X\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2012-03

## OA7-C6-2012-04

**Documented** · implicit basis refinement

p. 191, Proposition 5.2.7, passage from selections of the closures to density.

*Version*  
A Course on Borel Sets (1998), supplied part 13 PDF · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
The proof takes a selection from \(\operatorname{cl}(F(t)\cap U_n)\) on each piece of the hit set and then records density.
~~~~

**Correction or proposal**

~~~~text
For an open \(V\) containing \(z\in F(t)\), choose \(U_n\) with \(z\in U_n\subseteq\overline{U_n}\subseteq V\). At least one piece of its hit set contains \(t\), and the associated selection belongs to \(F(t)\cap V\). For empty pieces omit the application of 5.2.1 and use the fallback selection. This proves the stated density.
~~~~

**Evidence**

~~~~text
Such a choice need not lie in \(U_n\) itself. For \(F(t)=[0,1]\) and \(U_n=(0,1)\) in \(\mathbb R\) it can be zero. A direct assertion of membership in that open set would be too strong.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2012-04

## OA7-C6-2012-06

**Documented** · initial coverage for surjectivity

p. 192, Theorem 5.2.8, root of the recursive construction, with the shrinking-radius interpretation.

*Version*  
A Course on Borel Sets (1998), supplied part 13 PDF · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
The sketch fixes any compatible complete metric and starts from one root selection. Even after replacing the radii by \(2^{-|s|}\), the first ball need not reach the whole fibre.
~~~~

**Correction or proposal**

~~~~text
As on p. 189, begin with a bounded compatible complete metric of diameter below one, or begin with children dense in the entire value. For each desired point choose successive children within \(2^{-|s|-1}\) of it whenever the point lies in the current open ball. Density in its relative closure gives this choice, and the desired point remains in each next ball. Its branch converges to it. Together with the summable bounds this proves the theorem.
~~~~

**Evidence**

~~~~text
With a singleton parameter space, let the closed value have two points at distance three. A first radius of one and subsequent smaller radii keep every descendant at the root point. The resulting map cannot be onto.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2012-06

## OA7-C6-2012-05

**Documented** · sign and delimiting error in the radius

p. 192, proof sketch of Theorem 5.2.8 after Exercise 5.2.9, radius in the density condition and Cauchy assertion.

*Version*  
A Course on Borel Sets (1998), supplied part 13 PDF · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
The printed radius is \(1/2^{-|s|}\) and the displayed ball has an extra closing parenthesis. The sketch concludes that the selections along each branch are Cauchy.
~~~~

**Correction or proposal**

~~~~text
Use \(2^{-|s|}\) with a compatible complete metric bounded strictly below one in diameter, for example \(\min\{d,1/2\}\). Choose children dense in the closure from 5.2.9, at distance at most \(2^{-|s|}\) from their parent. The tail sum is at most \(2^{1-|s|}\), giving uniform convergence for each branch and continuity in the branch variable. Lemma 5.2.3 gives parameter measurability.
~~~~

**Evidence**

~~~~text
The printed radii grow as \(2^{|s|}\). On a one-point parameter space let the value consist of two points at distance \(1/2\). All the balls contain both points. At every node one can enumerate the two points as children with the zeroth child opposite to its parent. The all-zero branch then alternates and is not Cauchy.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2012-05

## OA7-C6-2009-05

**Documented** · cross-reference

p. 209, introduction to Proposition 5.8.10, sentence immediately preceding it.

*Version*  
A Course on Borel Sets (1998), supplied part 13 PDF · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
The text points to 5.8.7 for the argument that an exceptional set cannot always be removed.
~~~~

**Correction or proposal**

~~~~text
Use 5.8.8, as done in the actual proof, with the countably generated sigma-algebra of inverse images under \(f\). This yields the stated measurability.
~~~~

**Evidence**

~~~~text
The proof below requires a section measurable for the sub-sigma-algebra generated by \(f\). An arbitrary Borel section of the equality-of-values relation always exists, namely the identity. When \(f\) is constant and \(X\) has two points, this identity is not measurable for the trivial sub-sigma-algebra as a map into the discrete space.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2009-05

## OA7-C6-1986-06

**Documented** · missing supposition in a proof by contradiction

p. 3, Theorem 1.1.8, choice of the indices in the proof

*Version*  
A Course on Borel Sets, Springer, 1998 · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
For any sequence \((a_n)\) in \([a,b]\), infinitude of the interval is invoked to choose an interior term and then a strictly larger interior term.
~~~~

**Correction or proposal**

~~~~text
Assume the sequence exhausts the interval. Every nondegenerate open subinterval then contains a term. The first chosen indices increase strictly as the lower endpoints increase. A listed supremum would lie strictly between every pair of bounding endpoints, so its index would bound these increasing first indices. This contradiction proves the result. Alternatively stop when a required subinterval is missed.
~~~~

**Evidence**

~~~~text
The constant sequence \(a_n=a\) has no interior term. A sequence constantly equal to the midpoint has no larger interior term.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1986-06

## OA7-C6-2007-11

**Documented** · empty metric space

p. 42, Proposition 2.1.9 and its two preceding paragraphs.

*Version*  
A Course on Borel Sets, 1998 · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
The countable dense family and nonempty base elements are both indexed by all natural numbers.
~~~~

**Correction or proposal**

~~~~text
Use the empty family in this case. Otherwise enumerate the nonempty family allowing repetitions. The proposition holds.
~~~~

**Evidence**

~~~~text
The empty metric space is separable and second countable but has no dense sequence indexed by all natural numbers or nonempty open set.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2007-11

## OA7-C6-2007-12

**Documented** · implicit empty complement convention

p. 44, Exercise 2.1.16, following the distance in Exercise 2.1.15.

*Version*  
A Course on Borel Sets, 1998 · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
The closed-set intersection formula uses \(d(x,F)\) for all closed \(F\) although the preceding exercise defines distance for nonempty sets.
~~~~

**Correction or proposal**

~~~~text
Take the infimum of the empty set to be \(+\infty\), or handle the empty closed set and full open set separately. No infinite distances are subtracted.
~~~~

**Evidence**

~~~~text
For \(F=\varnothing\) the defining infimum has no real value. The same boundary occurs in Proposition 3.1.27 on p. 89 for \(U=Y\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2007-12

## OA7-C6-1980-01

**Documented** · insufficient intermediate identity

p. 5, Theorem 1.2.3, (\*) and the proposed inverse branch

*Version*  
A Course on Borel Sets, Springer 1998 · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
Given \(g^{-1}(X\setminus E)=Y\setminus f(E)\), use \(g^{-1}\) on \(X\setminus E\).
~~~~

**Correction or proposal**

~~~~text
Use \(X\setminus E=g(Y\setminus f(E))\), obtained from the constructed fixed point on p. 6. Theorem 1.2.3 and Proposition 3.3.6 remain valid.
~~~~

**Evidence**

~~~~text
Let \(X=Y=\mathbb N\), \(f\) the identity, \(g(n)=n+1\) and \(E=\varnothing\). Equation (*) holds while the least natural number has no inverse image under \(g\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1980-01

## OA7-C6-2005-06

**Documented** · implicit index restriction

p. 50, Theorem 2.1.32, enumeration in the proof.

*Version*  
A Course on Borel Sets (1998), supplied part 13 PDF · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
The functions \(f_{nm}\) are chosen when \(\operatorname{cl}(U_n)\subseteq U_m\). The family subsequently enumerated is written with unrestricted \(m,n\in\mathbb N\).
~~~~

**Correction or proposal**

~~~~text
Enumerate just the pairs satisfying the closure inclusion, allowing repetitions or extra constant coordinates. For \(x\in U_m\), a smaller basic neighbourhood \(U_n\) of \(x\) with closure in \(U_m\) exists by metrizability. The coordinate preimage of \([0,1/2)\) contains \(x\) and lies inside \(U_m\), giving the embedding.
~~~~

**Evidence**

~~~~text
For two disjoint nonempty basic open sets a point of \(U_n\) would have to receive both values zero and one under the two displayed clauses. No such function is specified for this pair.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2005-06

## OA7-C6-2005-05

**Documented** · codomain slip

p. 50, definition between the completion metric and items (i)–(v) preceding Theorem 2.1.32.

*Version*  
A Course on Borel Sets (1998), supplied part 13 PDF · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
The declared map is \(f:X\to [X]\) with value the class of the constant sequence.
~~~~

**Correction or proposal**

~~~~text
Use \(f:X\to\widehat X\), as in item (iii). This is the isometric embedding in the completion.
~~~~

**Evidence**

~~~~text
Here \([X]\) denotes the set of Cauchy sequences, whereas the class of a Cauchy sequence is an element of \(\widehat X\). Even for \(X=\mathbb R\), the class of the constant zero sequence contains other sequences, including \((1/(n+1))_n\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2005-05

## OA7-C6-2005-08

**Documented** · coordinate order

p. 55, Theorem 2.2.6, definition of the set K in the proof.

*Version*  
A Course on Borel Sets (1998), supplied part 13 PDF · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
The formula equates \(K=\{(x,y)\in X\times B^\prime:x=g^\prime(y)\}\) with \(\operatorname{graph}(g^\prime)\).
~~~~

**Correction or proposal**

~~~~text
Read \(K\) as the transpose of \(\operatorname{graph}(g^\prime)\). It is closed in \(X\times B^\prime\), and intersection with the first graph has exactly the asserted meaning. The extension theorem stands.
~~~~

**Evidence**

~~~~text
For \(X=\{0\}\), \(Y=\{1\}\) and \(g^\prime(1)=0\), the displayed set contains \((0,1)\), whereas the graph in the argument-first order used for \(f^\prime\) contains \((1,0)\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2005-08

## OA7-C6-2005-07

**Documented** · typographical

p. 55, Theorem 2.2.6, first sentence using 2.2.3 in the proof.

*Version*  
A Course on Borel Sets (1998), supplied part 13 PDF · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
The adjective before the extension of \(f\) is printed “contiunuous”.
~~~~

**Correction or proposal**

~~~~text
Read “continuous”. The extension argument is unaffected.
~~~~

**Evidence**

~~~~text
The spelling is present on the page image.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2005-07

## OA7-C6-2005-09

**Documented** · typographical

p. 55, Theorem 2.2.6, two displays immediately after the projections defining the starred sets.

*Version*  
A Course on Borel Sets (1998), supplied part 13 PDF · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
The membership tests contain extra closing parentheses following \(K\) and \(H\) and after the ordered pair in the second test.
~~~~

**Correction or proposal**

~~~~text
Use \((x,f^\prime(x))\in K\) and \((g^\prime(y),y)\in H\), respectively. The projection formulas and Theorem 2.2.7 are unaffected.
~~~~

**Evidence**

~~~~text
The three unmatched parentheses are visible in the page image.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2005-09

## OA7-C6-1981-05

**Documented** · boundary convention

p. 79, Theorem 2.6.12

*Version*  
A Course on Borel Sets, 1998 · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
Every Polish space is a continuous image of \(\mathbb N^{\mathbb N}\).
~~~~

**Correction or proposal**

~~~~text
Take a nonempty target for this parametrization. When the target is empty one may instead use the empty closed domain. The uncountable classification is unaffected.
~~~~

**Evidence**

~~~~text
The empty space is Polish under the convention used here. Since \(\mathbb N^{\mathbb N}\) is nonempty, it has no function to the empty space.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1981-05

## OA7-C6-1981-06

**Documented** · boundary convention

p. 79, Theorem 2.6.13

*Version*  
A Course on Borel Sets, 1998 · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
Every compact metric space is a continuous image of \(\mathcal C\).
~~~~

**Correction or proposal**

~~~~text
Take a nonempty target for this parametrization. When the target is empty one may instead use the empty closed domain. The uncountable classification is unaffected.
~~~~

**Evidence**

~~~~text
The empty space is compact metric under the convention used here. Since \(\mathcal C\) is nonempty, it has no function to the empty space.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1981-06

## OA7-C6-1986-07

**Documented** · failure of closure under complements

p. 82, Example 3.1.4, also p. 102, Example 3.4.7. Compare p. 4, Exercise 1.1.10(b) on interval conventions.

*Version*  
A Course on Borel Sets, Springer, 1998 · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
Finite disjoint unions of nondegenerate intervals, with the empty set, form an algebra on \(\mathbb R\).
~~~~

**Correction or proposal**

~~~~text
Allow singleton intervals and assign them length zero. Partitioning at the finitely many endpoints into open intervals and singleton endpoints then proves closure under Boolean operations. The same length premeasure and Borel Lebesgue extension result.
~~~~

**Evidence**

~~~~text
The two open rays \((-\infty,0)\) and \((0,\infty)\) are disjoint nondegenerate intervals. The complement of their union is \(\{0\}\), which cannot be such a finite union.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1986-07

## OA7-C6-2007-13

**Documented** · empty complement convention

p. 84, proof of Proposition 3.1.12 just after the statement of Lemma 3.1.13.

*Version*  
A Course on Borel Sets, 1998 · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
The function \(f:X\to[0,1]\) with \(U=f^{-1}((0,1])\) is obtained by reference to 2.1.19.
~~~~

**Correction or proposal**

~~~~text
For \(U=X\) take the constant one. Otherwise apply Proposition 2.1.19 as written. Proposition 3.1.12 stands.
~~~~

**Evidence**

~~~~text
Proposition 2.1.19 supplies precisely this representation for the nonempty closed set \(X\setminus U\). The case \(U=X\) is outside that hypothesis.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2007-13

## OA7-C6-2007-14

**Documented** · plural ending

p. 85, proof of Lemma 3.1.13, sentence after the union of closed intervals.

*Version*  
A Course on Borel Sets, 1998 · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
The text has “These interval are”.
~~~~

**Correction or proposal**

~~~~text
Read “These intervals are”. The partition stands.
~~~~

**Evidence**

~~~~text
The display concerns a sequence of disjoint closed intervals.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2007-14

## OA7-C6-1986-08

**Documented** · membership bit reversed

p. 86, Proposition 3.1.15, proof, membership code. Compare Remark 1.2.2 on p. 5.

*Version*  
A Course on Borel Sets, Springer, 1998 · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
With \(B^0=B\), \(B^1=X\setminus B\) and \(\epsilon_n=\chi_{A_n}(x)\), the point \(x\) is placed in \(\bigcap_n A_n^{\epsilon_n}\).
~~~~

**Correction or proposal**

~~~~text
Use \(\epsilon_n=1-\chi_{A_n}(x)\), or interchange the meanings of the two superscripts. The realized membership classes cover the space.
~~~~

**Evidence**

~~~~text
On a one-point space take every \(A_n=X\). The indicator is one by p. 5, hence every selected factor is empty.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1986-08

## OA7-C6-1986-09

**Documented** · unrealized codes

p. 86, Proposition 3.1.15, proof, paragraph after the code. Compare the atom definition at the bottom of p. 85.

*Version*  
A Course on Borel Sets, Springer, 1998 · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
Every \(A(\alpha)\) is called an atom as \(\alpha\) ranges over all binary sequences.
~~~~

**Correction or proposal**

~~~~text
Use only nonempty \(A(\alpha)\). Each such set contains no nonempty proper measurable subset by Lemma 3.1.6. With the corrected bit convention they cover \(X\), so Proposition 3.1.15 stands.
~~~~

**Evidence**

~~~~text
On a singleton take every generator to be the full space. A code asking for its complement in even one coordinate yields the empty intersection. The atom definition requires nonemptiness.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1986-09

## OA7-C6-2007-15

**Documented** · empty sections

p. 88, Theorem 3.1.24, final enumeration of sections.

*Version*  
A Course on Borel Sets, 1998 · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
The countable sections \(B_\alpha\) are listed as sequences for every \(\alpha<\omega_1\), yielding graphs over all of \(\omega_1\).
~~~~

**Correction or proposal**

~~~~text
Restrict the graph domains to those \(\alpha\) with nonempty section. Enumerate with repetitions on this domain, extending the functions arbitrarily outside it and intersecting each graph with the domain cylinder. All subsets of the index set are measurable here. The product-algebra conclusion remains valid.
~~~~

**Evidence**

~~~~text
If \(B=\varnothing\), every section is empty. No union of nonempty total graphs can equal it. The same obstruction occurs for a single empty section.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2007-15

## OA7-C6-1980-02

**Documented** · map direction

p. 94, Example 3.3.1, final sentence

*Version*  
A Course on Borel Sets, Springer 1998 · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
Joining \(f:C\setminus E\to I\setminus D\) and \(g:E\to D\) yields \(h:I\to C\).
~~~~

**Correction or proposal**

~~~~text
The indicated union is \(C\to I\). Its inverse, or the union of the inverse branches, is \(I\to C\). The Borel isomorphism stands.
~~~~

**Evidence**

~~~~text
The domains of the two branches partition \(C\). Their codomains partition \(I\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1980-02

## OA7-C6-2005-02

**Documented** · implicit Borel image step

p. 99, Lemma 3.3.14, last step citing Theorem 2.1.32 p. 50. Compare the definition p. 96 and Theorem 2.2.7 and Remark 2.2.8 p. 55.

*Version*  
A Course on Borel Sets (1998), supplied part 13 PDF · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
The Borel embedding into the Hilbert cube is attributed to 2.1.32, which provides a topological embedding for a second countable metrizable space.
~~~~

**Correction or proposal**

~~~~text
Use the standardness hypothesis by realizing the space as a Borel subset of a Polish space. Embed the entire Polish space by 2.1.32. Its completely metrizable image is a \(G_\delta\) by 2.2.7, as in 2.2.8. The trace of a Borel set on this image is ambient Borel. The lemma is valid.
~~~~

**Evidence**

~~~~text
An embedding alone controls the relative Borel structure. For instance a non-Borel subset of the unit interval is second countable metrizable and embeds by the first coordinate with all others zero. Its image cannot be Borel as the inverse image under the continuous axis map would then be Borel. Thus second countability and metrizability alone cannot justify the ambient Borel assertion.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2005-02

## OA7-C6-2005-03

**Documented** · unproved reverse inclusion beyond the proposition

p. 99, Proposition 3.3.15, first lines of proof and appeal to 3.1.11 p. 84. Compare 4.5.4 pp. 153–154.

*Version*  
A Course on Borel Sets (1998), supplied part 13 PDF · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
The class \(\mathcal B\) of continuous bijective images of Polish spaces in \(X\) is claimed equal to \(\mathcal B_X\) on the strength of the open sets, countable intersections and countable disjoint unions.
~~~~

**Correction or proposal**

~~~~text
State only the proved inclusion, which suffices for 3.3.15. The reverse inclusion follows separately from 4.5.4 by composing the continuous bijection with the inclusion in \(X\). Its later proof uses the parametrization direction only. The proposition and the equality both stand.
~~~~

**Evidence**

~~~~text
The least-family property gives \(\mathcal B_X\subseteq\mathcal B\) only. The power set of the real line has the same closure properties but is strictly larger than its Borel family. Thus the closure proof gives no argument that every such image is Borel.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2005-03

## OA7-C6-1996-04

**Documented** · empty parameter case

§1.10, Example 1.10.2 p. 27, finite-word family, with the definition on p. 26

*Version*  
A Course on Borel Sets, 1998 · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
The proper prefixes \(\{s|i:i<|s|\}\) are listed as a tree for every finite word \(s\), under a definition requiring nonempty trees.
~~~~

**Correction or proposal**

~~~~text
Assume \(|s|>0\) in that example or use \(i\le |s|\) to include the word itself. Under the convention of the present entry the empty family is a tree.
~~~~

**Evidence**

~~~~text
For the empty word \(e\) there is no \(i<0\) among the allowed lengths. The resulting family is empty.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1996-04

## OA7-C6-1996-05

**Documented** · implicit truncation of the chain

§1.10, Proposition 1.10.10 p. 29, first two coordinate stabilizations

*Version*  
A Course on Borel Sets, 1998 · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
An infinite descending Kleene–Brouwer chain is compared at coordinate zero starting with the first node and then at coordinate one starting with the first node on the stabilized tail.
~~~~

**Correction or proposal**

~~~~text
Discard the empty word if present. Once a prefix of length \(k\) has stabilized, at most the first word of that tail can equal that prefix, since later words are strictly smaller in the Kleene–Brouwer order. Discard that term before comparing the next coordinate. The order criterion stands.
~~~~

**Evidence**

~~~~text
Take the empty word followed by successively longer strings of zeros. The first term has no zeroth entry. Even after discarding it, the first term with constant zeroth entry need not have a second letter.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1996-05

## OA7-C6-1997-03

**Documented** · comparison glyph in the supplied PDF

§1.10, p. 29, definition immediately preceding Exercise 1.10.9. End of the sentence line before the minimum of the lengths.

*Version*  
A Course on Borel Sets (1998), supplied PDF rendering · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
The index bound is rendered \(i\) followed by an inverted exclamation mark, then \(\min(m,n)\) on the next line.
~~~~

**Correction or proposal**

~~~~text
Read \(i<\min(m,n)\), or \(1\le i\le\min(m,n)\) with indexing from one. This restores the indicated comparison and leaves Proposition 1.10.10 unchanged. No inference is made about other printings.
~~~~

**Evidence**

~~~~text
I inspected the enlarged original page and its glyph runs. The sign after \(i\) is rendered by CMR10 as the inverted exclamation mark. The subsequent comparisons \(j<i\) and \(a_i<b_i\) use the CMMI10 less-than symbol. The zero-based shared indices stop strictly before the minimum of the two lengths.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1997-03

## OA7-C6-2024-05

**Documented** · empty-space exception if the empty metric space is admitted

§2.5, Corollary 2.5.6 p. 71, compared with Theorem 2.5.5 pp. 70–71.

*Version*  
A Course on Borel Sets (1998), supplied part 13 PDF · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
Complete metrizability alone is used to conclude second category in the space itself.
~~~~

**Correction or proposal**

~~~~text
Assume the space nonempty in Corollary 2.5.6. A dense subset then has a point, which gives the intended contradiction. Corollary 2.5.8 needs no such change.
~~~~

**Evidence**

~~~~text
The empty metric space is complete and is itself nowhere dense, hence meagre. The intersection in Theorem 2.5.5 is dense even there, so the theorem does not imply that it has a point.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2024-05

## OA7-C6-2024-07

**Documented** · inequality glyph in the supplied PDF

§2.5, Theorem 2.5.5 p. 70, proof selecting the first open ball.

*Version*  
A Course on Borel Sets (1998), supplied part 13 PDF · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
The rendered diameter bound for the first ball has an inverted exclamation mark between the word diameter and 1.
~~~~

**Correction or proposal**

~~~~text
Read \(\operatorname{diam}(B_0)<1\). The theorem is unchanged.
~~~~

**Evidence**

~~~~text
Both the rendered line and extracted text show the malformed character. The next bound uses \(<1/2\), and clause (i) of the same proof gives \(\operatorname{diam}(B_n)<1/2^n\). Its instance at \(n=0\) fixes the intended relation.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2024-07

## OA7-C6-2008-07

**Documented** · missing finite-measure hypothesis

§3.4, Exercise 3.4.16(ii) and its use in Theorem 3.4.17, p. 105.

*Version*  
A Course on Borel Sets (1998), supplied part 13 PDF · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
Continuity of \(x\mapsto\lambda(E\cap(E+x))\) is asserted for every Lebesgue measurable set \(E\).
~~~~

**Correction or proposal**

~~~~text
For finite measure, the absolute change in overlap is bounded by the \(L^1\) distance of the two translated indicators. Translation is continuous there, first for continuous compactly supported functions and then by density. For Theorem 3.4.17 choose a bounded positive-measure truncation \(D\) of \(E\) and use \(D-D\subseteq E-E\). The difference-set theorem stands.
~~~~

**Evidence**

~~~~text
For \(E=\bigcup_{k\in\mathbb Z}[2k,2k+1)\), the overlap at \(x=1\) is zero. At \(x=1+t\) for \(0<t<1\) each period contributes length \(t\), giving infinite overlap. Continuity fails even with the extended-real topology.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2008-07

## OA7-C6-2008-08

**Documented** · missing endpoint condition

§3.4, Exercise 3.4.22 p. 106, using the distribution function defined on the closed interval above it.

*Version*  
A Course on Borel Sets (1998), supplied part 13 PDF · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
A probability on \([0,1]\) is said to have no point masses exactly when \(F(x)=\mu([0,x])\) is continuous on \([0,1]\).
~~~~

**Correction or proposal**

~~~~text
Also require \(F(0)=0\), or extend the distribution function by zero to the left and by one to the right. For \(x>0\), the left jump is \(\mu(\{x\})\) by continuity from below. The atomless hypothesis in Theorem 3.4.23 already implies the endpoint condition.
~~~~

**Evidence**

~~~~text
For \(\delta_0\), the function is identically one on the given domain. It is continuous, yet the mass of zero is one.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2008-08

## OA7-C6-2008-03

**Documented** · implicit range of the positivity condition

§3.4, Proposition 3.4.24 p. 107, second assertion. Compare Theorem 5.8.8 p. 208.

*Version*  
A Course on Borel Sets (1998), supplied part 13 PDF · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
The projection consequence assumes \(P(x,A_x)>0\) with the parameter \(x\) unquantified.
~~~~

**Correction or proposal**

~~~~text
Require positivity at every \(x\in\pi_X(A)\). Then \(\pi_X(A)=\{x:P(x,A_x)>0\}\) is measurable by the first assertion. This is the usage on p. 208.
~~~~

**Evidence**

~~~~text
An empty section has mass zero, so positivity on all of \(X\) would force \(\pi_X(A)=X\) and make the projection consequence vacuous. For \(A=B\times Y\) with \(B\) a proper measurable subset the intended condition only concerns \(x\in B\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2008-03

## OA7-C6-2008-06

**Documented** · empty-space case

§3.4, Theorem 3.4.19 p. 105, opening of the proof.

*Version*  
A Course on Borel Sets (1998), supplied part 13 PDF · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
The construction asks for nonempty closed sets with \(F_e=X\).
~~~~

**Correction or proposal**

~~~~text
Take \(K=\varnothing\) immediately in this case, then proceed for nonempty \(X\).
~~~~

**Evidence**

~~~~text
If \(X=\varnothing\) no nonempty root is available. The zero measure on this Polish space is finite.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2008-06

## OA7-C6-2008-04

**Documented** · one level of shrinkage implicit

§3.4, Theorem 3.4.19 pp. 105–106, construction of children of a closed set.

*Version*  
A Course on Borel Sets (1998), supplied part 13 PDF · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
Condition (iii) requires \(\operatorname{diam}(F_s)\le 2^{-|s|}\), but the open sets defining the children of \(s\) are requested with only this same bound.
~~~~

**Correction or proposal**

~~~~text
Use open covers of diameter at most \(2^{-|s|-1}\) at this step. Taking closures does not increase diameter. This is feasible in a second countable metric space.
~~~~

**Evidence**

~~~~text
At the root, a two-point metric space with distance \(3/4\) admits a cover by repetitions of itself of diameter at most one. The indicated closures are then the whole space and exceed the first-level bound \(1/2\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2008-04

## OA7-C6-2008-05

**Documented** · index-count error under the printed zero-based convention

§3.4, Theorem 3.4.19 pp. 105–106, loss estimate with indices bounded inclusively. Compare natural numbers on p. 2.

*Version*  
A Course on Borel Sets (1998), supplied part 13 PDF · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
Words satisfying \(m_i\le n_i\) are retained, while the per-word loss bound at level \(k\) divides \(\epsilon/2^{k+1}\) by \(n_0\cdots n_{k-1}\).
~~~~

**Correction or proposal**

~~~~text
Divide by \(\prod_{i<k}(n_i+1)\) when indexing from zero, or use \(m_i<n_i\) throughout. Equivalently index the children from one. Choose the finite cutoffs for all retained nodes at once using finiteness of each level. Summing the strict level bounds gives the required strict total bound. Theorem 3.4.19 holds.
~~~~

**Evidence**

~~~~text
With indices starting at zero there are \(\prod_{i<k}(n_i+1)\) admitted words. For a finite test take \(\epsilon=1\), all \(n_i=1\), and points given by ternary words of length three. Use all eight binary words with mass one each, the word \(200\) of mass \(0.45\), the two words \(020,120\) of mass \(0.20\) each and the four words \(ij2\), \(i,j\in\{0,1\}\), of mass \(0.10\) each. Give distinct words distance \(2^{-r}\) for common-prefix length \(r\). Use prefix cells, repeating the first available child for unused indices and continuing singletons by repetition. The losses at retained nodes are at most \(0.45,0.20,0.10,0,\ldots\), individually below the displayed bounds. The loss outside the retained intersection is \(0.45+2(0.20)+4(0.10)=1.25\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2008-05

## OA7-C6-2024-01

**Documented** · implicit nonemptiness of the test opens

§3.5, Lemma 3.5.14 pp. 111–112, definition of the open dense test sets. Compare the definition of a base on p. 42.

*Version*  
A Course on Borel Sets (1998), supplied part 13 PDF · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
Every member \(V_n\) of a countable base is used in a nonempty-intersection test. The base definition does not exclude the empty set.
~~~~

**Correction or proposal**

~~~~text
Discard empty basis members. When \(Y\) is empty take the empty family of tests, whose intersection in \(X\) is \(X\). This establishes the lemma in that case as well.
~~~~

**Evidence**

~~~~text
Take \(X=Y=\{0\}\), \(A=\varnothing\) and the base containing both subsets of \(Y\). The test for the empty member has no solutions, though every section of \(A\) is nowhere dense.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2024-01

## OA7-C6-2024-03

**Documented** · unstated choice of rectangle in the converse

§3.5, Lemma 3.5.15 p. 112, converse proof choosing a nonempty open rectangle.

*Version*  
A Course on Borel Sets (1998), supplied part 13 PDF · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
The proof uses that a section comeagre in \(V\) is nonmeagre. The second space is only assumed second countable, so the chosen rectangle needs a nonmeagre second factor.
~~~~

**Correction or proposal**

~~~~text
Write \(A=O\triangle M\) with \(O\) open nonmeagre and \(M\) meagre. For each member \(V\) of a countable base of \(Y\), take \(U_V\) to be the union of open \(U\) with \(U\times V\subseteq O\). Then \(O=\bigcup_V U_V\times V\). Some rectangle is nonmeagre, so its two factors are nonmeagre because a product with a meagre factor is meagre. For comeagre many parameters in \(U_V\) the section of \(M\) is meagre by the forward direction. Each such section of \(A\) contains \(V\) minus a meagre set, hence is nonmeagre. These parameters form a nonmeagre set. The stated equivalence holds.
~~~~

**Evidence**

~~~~text
Take \(X\) a singleton, \(Y\) the topological sum of the rationals and a singleton \(p\), and \(A=X\times\{p\}\). It is nonmeagre. Its section is comeagre even in the open summand of rationals, where it is empty. Mere comeagreness there does not witness nonmeagreness.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2024-03

## OA7-C6-2024-02

**Documented** · wrong space in the section test

§3.5, Lemma 3.5.15 p. 112, last sentence of the proof.

*Version*  
A Course on Borel Sets (1998), supplied part 13 PDF · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
The conclusion is printed with \(A^{\Delta X}\) even though \(A\subseteq X\times Y\) and the superscript denotes a test in the second factor.
~~~~

**Correction or proposal**

~~~~text
Use \(A^{\Delta Y}\), the set of parameters whose section is nonmeagre in \(Y\). It is the complement of the set in condition (ii).
~~~~

**Evidence**

~~~~text
Take disjoint one-point spaces \(X=\{0\}\), \(Y=\{1\}\) and their full product. Every vertical section is nonmeagre in \(Y\). The test with \(X\) as the open subset of \(Y\) is not defined.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2024-02

## OA7-C6-2024-04

**Documented** · misidentified domain of the translate

§3.5, Theorem 3.5.12 pp. 110–111, line before the symmetric-difference inclusion in the proof.

*Version*  
A Course on Borel Sets (1998), supplied part 13 PDF · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
The proof announces a test for each \(h\in V\), then chooses \(h\in H\) before using \(gV\subseteq U\cap Uh\).
~~~~

**Correction or proposal**

~~~~text
Choose \(h\in V\). For \(v\in V\), both \(gv\) and \(gvh^{-1}\) lie in \(gVV^{-1}\subseteq U\). Thus \(gV\subseteq U\cap Uh\), and the nonmeagre intersection of \(H\) with its translate gives \(h\in H^{-1}H\), as required.
~~~~

**Evidence**

~~~~text
In the additive real line take \(H=U=(2,3)\), \(g=5/2\), \(V=(-1/10,1/10)\). Then \(g+V-V\subseteq U\). Choosing \(h=5/2\) from \(H\) makes \(U\cap(U+h)\) empty.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2024-04

## OA7-C6-2015-03

**Documented** · empty open set exception

§4.10, Example 4.10.6 p. 173, last sentence.

*Version*  
A Course on Borel Sets (1998), supplied part 13 PDF · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
The argument excludes every open subset of Baire space from containment in a countable union of compacta.
~~~~

**Correction or proposal**

~~~~text
Qualify the open set as nonempty and test right continuity at a singleton, with threshold one half. Every open neighbourhood of this compact set has capacity one. The example still disproves right continuity.
~~~~

**Evidence**

~~~~text
The empty set is open and compact. For a nonempty basic cylinder one can avoid any proposed sequence of compacta by choosing a fresh digit beyond the prefix for each compactum, outside its finite projection at that digit.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2015-03

## OA7-C6-2015-02

**Documented** · empty case in the proof of capacitability

§4.10, Theorem 4.10.12 p. 175, first line of the proof. Compare the capacity axioms p. 172.

*Version*  
A Course on Borel Sets (1998), supplied part 13 PDF · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
A map from Baire space onto the analytic set is taken after choosing a threshold strictly below the capacity of that set.
~~~~

**Correction or proposal**

~~~~text
Treat the empty set first. It is itself compact so its capacity gives the supremum. For a nonempty analytic set the Baire parametrization applies. The conclusion of the theorem stands.
~~~~

**Evidence**

~~~~text
The axioms on p. 172 permit the constant capacity one. At the empty set a threshold of one half is allowed, yet no map from Baire space has empty range. Even for a normalized capacity a negative threshold would have the same issue.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2015-02

## OA7-C6-2008-02

**Documented** · missing simultaneous approximation argument

§5.8, Lemma 5.8.9 p. 208, proof invoking Theorem 3.4.20 p. 106 and a monotone class.

*Version*  
A Course on Borel Sets (1998), supplied part 13 PDF · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
The rectangle case for a varying transition probability is inferred from inner regularity for a fixed finite Borel measure. The measurable dependence and monotone-class step are left implicit.
~~~~

**Correction or proposal**

~~~~text
Start with open rectangles and exhaust each open factor by an increasing sequence of closed sets. Measurable section masses give a least satisfactory index at each point. Complementation and countable unions with another such cutoff extend the two-sided approximation to all measurable sets. In a complete metric, intersect with measurable finite unions of closed balls at each scale, with summable errors, to make the inner sections compact. The detailed argument in OA 06AV proves the corrected lemma.
~~~~

**Evidence**

~~~~text
Let \(X=Y=[0,1]\), \(P(x,\cdot)=\delta_x\), \(E=X\times(0,1)\). No one compact subset of \((0,1)\) preserves any fixed positive fraction for all points of that interval. Pointwise regularity for each measure gives no joint measurability by itself. This tests the proof step, not the corrected conclusion.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2008-02

## OA7-C6-2008-01

**Documented** · false range for the retained fraction

§5.8, Lemma 5.8.9 p. 208, statement.

*Version*  
A Course on Borel Sets (1998), supplied part 13 PDF · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
For every \(\epsilon>0\) the measurable inner approximation with compact sections is required to satisfy \(P(x,F_x)\ge\epsilon P(x,E_x)\).
~~~~

**Correction or proposal**

~~~~text
Require \(0<\epsilon<1\). Use the simultaneous construction in OA 06AV with tolerance \((1-\epsilon)P(x,E_x)/2\) on positive sections and a positive constant elsewhere, intersecting with the compact approximation as explained there. This suffices for the positive-section choice in Theorem 5.8.8.
~~~~

**Evidence**

~~~~text
On a one-point base with a full probability section, any \(\epsilon>1\) is impossible. For \(\epsilon=1\) take Lebesgue probability on \([0,1]\) and \(E_x=(0,1)\). Every nonempty compact subset has a strictly positive minimum, so it omits positive measure. An empty subset has measure zero.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2008-01

## OA7-C6-2017-04

**Documented** · wrong bound variable

§5.8, Theorem 5.8.11, proof p. 210, display defining the graphs.

*Version*  
A Course on Borel Sets (1998), supplied part 13 PDF · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
The subscript in \(B_n=\{(x,f_n(x)):n\in\mathbb N\}\) is also the bound index, and \(x\) is free.
~~~~

**Correction or proposal**

~~~~text
For each fixed \(n\) take \(B_n=\{(x,f_n(x)):x\in X\}\) in the padded problem, then restrict as above. This gives the required graphs.
~~~~

**Evidence**

~~~~text
For a one-point domain and \(f_n(x)=n\), varying \(n\) gives all values at the one point, not a graph of a function.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2017-04

## OA7-C6-2017-03

**Documented** · implicit reduction for finite and empty sections

§5.8, Theorem 5.8.11, proof, first sentence p. 210 and conclusion p. 211.

*Version*  
A Course on Borel Sets (1998), supplied part 13 PDF · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
The proof passes to countably infinite \(B_x\) without detailing the reduction.
~~~~

**Correction or proposal**

~~~~text
Use the Polish disjoint sum of \(Y\) and a tagged discrete copy of \(\mathbb N\). Adjoin all tagged points to each section. In the resulting enumeration restrict each graph to the original summand, using its Borel inverse image as domain. This proves the stated countable union for the original relation.
~~~~

**Evidence**

~~~~text
The bijections \(\mathbb N\to B_x\) used at the bottom of p. 210 cannot exist for singleton or empty sections. The input here has only finite sections.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2017-03

## OA7-C6-2017-06

**Documented** · false in the stated unrestricted generality

§5.8, p. 211, final paragraph defining the equivalence relation of a group of Borel automorphisms.

*Version*  
A Course on Borel Sets (1998), supplied part 13 PDF · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
The orbit relation \(E_G\) of any group \(G\) of Borel automorphisms of a Polish space is asserted to be analytic, and Borel if the group is countable.
~~~~

**Correction or proposal**

~~~~text
The countable case holds by union of Borel graphs. Analyticity holds for an action jointly Borel on the product of a standard Borel group and the space, by projection of the Borel action graph. Neither the countable-section theorem nor its use here requires the unrestricted assertion.
~~~~

**Evidence**

~~~~text
Choose a nonanalytic \(A\subseteq[0,1]\), possible since analytic sets have real codes and the interval has strictly more subsets. Generate \(G\) by transpositions of pairs in \(A\). Every element has finite support and is Borel. For any \(a\in A\) the section at \(a\) is \(A\). A section of an analytic relation at a point is analytic by continuous pullback, a contradiction.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2017-06

## OA7-C6-2041-12

**Editorial** · spelling

Theorem 3.3.22 p. 100, proof, first sentence.

*Version*  
A Course on Borel Sets (1998), supplied edition · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
The countable case calls the topology disrete.
~~~~

**Correction or proposal**

~~~~text
Read discrete.
~~~~

**Evidence**

~~~~text
Every subset of a countable standard Borel space is Borel, so the discrete topology has exactly the required algebra.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2041-12

## OA7-C6-2000-16

**Editorial** · spelling

§1.5, p. 14, sentence preceding the last comparability display.

*Version*  
A Course on Borel Sets, 1998 · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
The printed word for comparability reads “comparabilty”.
~~~~

**Correction or proposal**

~~~~text
Read “comparability”. No mathematical change.
~~~~

**Evidence**

~~~~text
The following formula compares two arbitrary cardinals.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2000-16

## OA7-C6-2017-05

**Editorial** · spelling

§5.8, Theorem 5.8.11, proof (ii), first line p. 210.

*Version*  
A Course on Borel Sets (1998), supplied part 13 PDF · 1998 · Graduate Texts in Mathematics 180, Springer · DOI:10.1007/b98956

**Reading or claim**

~~~~text
The discrete topology on \(B_x\) is printed as “toplogy”.
~~~~

**Correction or proposal**

~~~~text
Read “topology”. The mathematical argument is unaffected.
~~~~

**Evidence**

~~~~text
The following phrase uses the product topology formed from this same topology.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2017-05
