# Theory of Operator Algebras I

Masamichi Takesaki

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

105 documented · 2 editorial

## OA7-C6-2016-06

**Documented** · scope of the coordinate minimum

A.16 p. 384, least element paragraph. Scope confirmation of the previously recorded successive-prefix repair, also cited at OA 069W.

*Version*  
Theory of Operator Algebras I, 1979, supplied book · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
Taking the minimum among the \(k\)-th coordinates needs the previously selected prefix to be fixed. The set whose least element is sought must be nonempty.
~~~~

**Correction or proposal**

~~~~text
In each nonempty fibre, minimize over the points still extending the chosen prefix. Each new prefix has an extension in the fibre, so closedness gives a point and first disagreement proves minimality. Surjectivity supplies nonempty fibres here.
~~~~

**Evidence**

~~~~text
The two paths beginning with \(0,1\) and \(1,0\) and continuing with zeros form a closed set omitting the common coordinatewise minimum. The empty closed set has no least element.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2016-06

## OA7-C6-1977-09

**Documented** · empty-set convention

A.17 p. 386, density criterion

*Version*  
Theory of Operator Algebras I, 1979 · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The proof uses the function \(f_{\overline{K\cap G_n}}\) defined initially for nonempty compacta.
~~~~

**Correction or proposal**

~~~~text
Set distance to the empty set equal to \(+\infty\). Strict finite sublevels are open hits, and the density criterion and theorem hold.
~~~~

**Evidence**

~~~~text
With \(X=G_n=(0,1)\) in \([0,1]\), \(K=\{0\}\) has \(K\cap G_n=\varnothing\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1977-09

## OA7-C6-2053-11

**Documented** · intermediate integrand need not be measurable

After Corollary 7.8 p. 258, middle integral before formula (4). Compare the separability qualification for (6) on p. 259.

*Version*  
Theory of Operator Algebras I (1979), supplied commercial book, IV §7 · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The estimate integrates the square of the pointwise operator norm times the squared section norm before separability of the fibre is assumed.
~~~~

**Correction or proposal**

~~~~text
Use the global bound \(M=\sup_t\|x(t)\|\) directly. By Lemma 7.5, \(\|x(t)\xi(t)\|^2\) is measurable and bounded above by the measurable \(M^2\|\xi(t)\|^2\). Integrate only these endpoints, or interpret the middle term as an upper integral. The bounded operator conclusion stands. For a separable fibre the pointwise norm is measurable as stated on p. 259.
~~~~

**Evidence**

~~~~text
Let \(A\subset[0,1]\) be non-Lebesgue-measurable, and take Lebesgue measure on the compact interval. In \(\ell^2([0,1])\) let \(x(t)=\mathbf1_A(t)P_t\), with \(P_t\) projection onto the unit vector indexed by \(t\). Every fixed vector has countable support. Its orbit vanishes off a countable set, so both the field and its adjoint meet Definition 7.7. For the constant unit section \(e_0\) the middle integrand is \(\mathbf1_A\), not locally measurable. The coordinate support argument also occurs in Blasco and van Neerven, arXiv:0811.2284v2, Example 2.9.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2053-11

## OA7-C6-2063-02

**Documented** · zero fibre convention

After Definition 8.17 p. 273, first sentence of the dimension decomposition. Compare Definition 8.9 pp. 269–270.

*Version*  
M. Takesaki, Theory of Operator Algebras I, supplied volume, IV §8. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The dimension levels used for the proof begin with \(1\) and end with \(+\infty\).
~~~~

**Correction or proposal**

~~~~text
If zero fibres are admitted, include the measurable zero stratum with its unique unitary to the zero space and its unique operator algebra. No change is necessary under a nonzero convention.
~~~~

**Evidence**

~~~~text
The field axioms admit the identically zero family with every generator zero. Such a base is missed if the listed strata are meant to cover the base and zero fibres are permitted. Zero fibres have no effect on the integrated Hilbert space.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2063-02

## OA7-C6-2063-01

**Documented** · passage to representatives on a possibly incomplete base

After Definition 8.17 p. 273, sentence invoking Corollary 8.3. Compare Remark 8.8 p. 269 and the proof of Theorem 8.18 p. 274.

*Version*  
M. Takesaki, Theory of Operator Algebras I, supplied volume, IV §8. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
Generation almost everywhere in Definition 8.17 is used to infer measurability of the given algebra-valued map. The proof on the next page takes generators at every point.
~~~~

**Correction or proposal**

~~~~text
Use the algebras actually generated by the measurable operators everywhere. Remark 8.8 applies on each fixed-dimensional piece and includes the passage from generators to a Borel map. The resulting representative agrees with the original outside a measurable null set. For the original fibres one can set all candidate operators equal to zero on that exceptional set when checking membership in a direct integral. Alternatively work with the completion throughout.
~~~~

**Evidence**

~~~~text
On the Borel unit interval with length measure take constant fibres \(\mathbb C^2\), a non-Borel subset \(A\) of the null Cantor set and the identity coordinate maps. Put the full matrix algebra on \(A\) and scalars elsewhere. The constant identity generates the specified field almost everywhere. The Effros Borel test that the restriction of the off-diagonal entry functional has positive norm recovers the non-Borel set \(A\). Thus literal measurability on the original Borel space does not follow from almost everywhere generation. On a completed base this objection disappears.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2063-01

## OA7-C6-1983-01

**Documented** · empty-space boundary

Appendix Lemma A.2 p. 377, with the sentence following the definition

*Version*  
Theory of Operator Algebras I, 1979 · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
Every Polish space is the range of a continuous map from Baire space.
~~~~

**Correction or proposal**

~~~~text
Require a nonempty target for the Baire-space surjection. Use an empty Polish domain for the empty analytic set. The nonempty construction and the intrinsic definition stand.
~~~~

**Evidence**

~~~~text
The empty space has a complete separable metric, but no function from the nonempty \(\mathbb N^{\mathbb N}\) to it exists.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1983-01

## OA7-C6-2102-08

**Documented** · dummy variable in the open-set family

Appendix Theorem A.17, p. 386, last paragraph. Magnified image checked following the independent reading by an agent of the run.

*Version*  
Theory of Operator Algebras I, supplied Springer volume (1979), visually inspected. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The trace-open family writes \(U\cap X\) but the bound variable is printed with the calligraphic letter \(\mathcal U\) used for the hit operator.
~~~~

**Correction or proposal**

~~~~text
Bind the ordinary \(U\) over open sets of \(\overline X\). Retain \(\mathcal U\) for the corresponding hit operator and \(U_n\) for the countable choice.
~~~~

**Evidence**

~~~~text
The set expression requires the open set \(U\), whereas \(\mathcal U(U)\) denotes a collection of closed sets. Rechecking the enlarged page also confirms that the later countable family has the explicit index \(U_n\), consistent with p. 385.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2102-08

## OA7-C6-2030-15

**Documented** · obstruction from isolated points

Appendix p. 379 Lemma A.5 and proof of A.6 pp. 379–380.

*Version*  
Theory of Operator Algebras I (1979), supplied page image. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The parameter is a fixed product of discrete initial segments or natural number sets, mapping continuously and bijectively onto every Polish space.
~~~~

**Correction or proposal**

~~~~text
Use a closed tree of allowable paths with prefix-dependent successors. In a zero-dimensional Polish parameter partition every nonempty cell into a countable disjoint family of nonempty clopen cells of diameter bounded by the next positive mesh tending to zero. Obtain the cells by successively subtracting earlier members of a countable small clopen cover. The tree is pruned. Each branch determines one point by completeness and conversely. In A.6 use the image sets of those cylinders, giving missing children empty separators. Nested separators force a coherent admissible path. Continuity and shrinking neighbourhoods identify the image point. For the empty space use the empty tree. The Borel range assertion follows independently from Fremlin 423I.
~~~~

**Evidence**

~~~~text
An infinite product with infinitely many nontrivial factors has no isolated point. Under a continuous bijection a target isolated point would pull back to an open singleton. If only finitely many factors are nontrivial the product is countable. The topological sum of one point and a Cantor space is uncountable Polish with an isolated point.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2030-15

## OA7-C6-2030-14

**Documented** · set operation

Appendix p. 379, countable disjoint union in the paragraph before Lemma A.5.

*Version*  
Theory of Operator Algebras I (1979), supplied page image. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The continuous bijection from a disjoint sum with disjoint image pieces is said to map onto their intersection.
~~~~

**Correction or proposal**

~~~~text
Take the union, as required for the subsequent decomposition into irrational points and singletons.
~~~~

**Evidence**

~~~~text
Two distinct singleton images give an empty intersection but a two-element range.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2030-14

## OA7-C6-2016-01

**Documented** · reversed comparison

Appendix p. 384, proof of A.16, cylinder display

*Version*  
Theory of Operator Algebras I, 1979 · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The lower endpoint is printed \(a\ge m\).
~~~~

**Correction or proposal**

~~~~text
Use \(a\le m<b\) and subtract the strict initial segment at \(a\) from the one at \(b\). This gives the desired measurable set.
~~~~

**Evidence**

~~~~text
With prefix \(1\), the sequence \((1,1,0,\ldots)\) is in the cylinder and exceeds its lower endpoint. The zero sequence meets the printed tests but misses that cylinder.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2016-01

## OA7-C6-2016-02

**Documented** · transposed letters

Appendix p. 384, proof of A.16, line following strict segment identity

*Version*  
Theory of Operator Algebras I, 1979 · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The image is called Soulsin.
~~~~

**Correction or proposal**

~~~~text
Read Souslin. The continuous image of this open Polish subspace is analytic.
~~~~

**Evidence**

~~~~text
The assertion uses A.13 on an analytic image.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2016-02

## OA7-C6-2030-16

**Documented** · missing countable-base argument for this inference

Appendix pp. 380–381, proof of A.9, fixed points and inverse images of rectangles.

*Version*  
Theory of Operator Algebras I (1979), supplied page image. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
Measurability is inferred from the rectangle calculation for general metrizable spaces.
~~~~

**Correction or proposal**

~~~~text
For a separable metrizable target use a countable base and write an open subset of the product as a countable union of open rectangles by grouping all first-coordinate opens with the same basis element. The diagonal in the square of the target is closed. Pull it back under the Borel pair of the function and the second coordinate. This covers A.10 and the present real target. The test concerns the proof, without deciding the unrestricted graph theorem.
~~~~

**Evidence**

~~~~text
The calculation alone handles the sigma-algebra generated by open rectangles. For a discrete space of cardinality larger than the continuum, the diagonal is open but not in that sigma-algebra. Any member is generated from a countable collection of rectangles, whose first-coordinate membership codes cannot distinguish all points for the diagonal.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2030-16

## OA7-C6-1984-02

**Documented** · word misprint

Appendix, Theorem A.3 p. 378, proof for two sets, immediately after the two branch limits

*Version*  
Theory of Operator Algebras I, 1979 · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The two open neighborhoods \(V,W\) of the distinct branch limits are called adjoint.
~~~~

**Correction or proposal**

~~~~text
Read disjoint. Such neighborhoods exist in a metrizable space. Theorem A.3 and the inverse assertion of A.10 stand.
~~~~

**Evidence**

~~~~text
The final separation by \(V\) uses \(V\cap W=\varnothing\). Merely containing the two limits would allow \(V=W=X\), which fails to separate the nonempty images.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1984-02

## OA7-C6-1984-01

**Documented** · missing prime

Appendix, Theorem A.3 pp. 377–378, proof for two sets, second line of the paired display on p. 378

*Version*  
Theory of Operator Algebras I, 1979 · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The primed pieces are printed as \(Y^\prime(m_1,\ldots,m_k)=f(\Lambda(m_1,\ldots,m_k))\).
~~~~

**Correction or proposal**

~~~~text
Use \(f^\prime\) in that second line. The later point \(y^\prime\) and inverse images of neighborhoods already use this map. The separation theorem stands.
~~~~

**Evidence**

~~~~text
For \(Y=\{0\}\), \(Y^\prime=\{1\}\) and the corresponding constant maps from Baire space, the displayed pieces on the right all equal \(\{0\}\). Their union therefore misses \(Y^\prime\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1984-01

## OA7-C6-2060-02

**Documented** · endomorphism convention

End of Definition 8.15, pp. 272–273.

*Version*  
M. Takesaki, Theory of Operator Algebras I, supplied volume, IV §8. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The definition starts with two possibly different Hilbert fields. It then calls a scalar field diagonal.
~~~~

**Correction or proposal**

~~~~text
For the diagonal algebra specialize to endomorphisms of the same field. A diagonal field has scalar multiples of the fibre identities, with resulting operator defined on the same Hilbert integral.
~~~~

**Evidence**

~~~~text
On a singleton with domain the complex line and codomain a plane, there is no scalar identity between the spaces.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2060-02

## OA7-C6-2053-10

**Documented** · normalization convention

Example 7.6 p. 258, basis and adjoint calculation.

*Version*  
Theory of Operator Algebras I (1979), supplied commercial book, IV §7 · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The words orthogonal basis are followed by the formula for unit basis vectors and their pairwise distance.
~~~~

**Correction or proposal**

~~~~text
Use the canonical orthonormal basis of the displayed space. This is the natural interpretation of the example.
~~~~

**Evidence**

~~~~text
If an orthogonal basis permits scaling all unit vectors by two, the distance becomes \(2\sqrt2\) and \(u(t)^*e_0=4e_t\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2053-10

## OA7-C6-2128-09

**Documented** · extraneous article

Exercise 2(g)(iii), p. 65.

*Version*  
M. Takesaki, Theory of Operator Algebras I (1979), supplied volume I, II §1. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The operation on a sequence uses “a finitely many”.
~~~~

**Correction or proposal**

~~~~text
Delete the article.
~~~~

**Evidence**

~~~~text
Finitely many modifies the plural noun for new entries.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2128-09

## OA7-C6-2128-08

**Documented** · scope of extremal ideals

Exercise 2, p. 65, (c) and (e).

*Version*  
M. Takesaki, Theory of Operator Algebras I (1979), supplied volume I, II §1. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The conclusions about smallest and greatest ideals use the opening nontriviality restriction.
~~~~

**Correction or proposal**

~~~~text
Specify the smallest nonzero ideal in (c) and the greatest proper ideal in (e), retaining separability.
~~~~

**Evidence**

~~~~text
The zero ideal is strictly smaller than the finite-rank ideal. The identity of the infinite-dimensional space is outside the compact ideal and belongs to the whole operator algebra.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2128-08

## OA7-C6-2127-08

**Documented** · right endpoint of the spectral partition

Exercise 4(a), (d), p. 66.

*Version*  
M. Takesaki, Theory of Operator Algebras I (1979), Chapter II, §1, supplied page image. These observations concern the neighboring exercise on the Hilbert–Schmidt norm. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The half-open intervals omit \(\|h\|\), so the later claim \(p\xi_1=\xi_1\) need not hold.
~~~~

**Correction or proposal**

~~~~text
Close the final interval on the right. This includes the singleton at zero when all partition points coincide.
~~~~

**Evidence**

~~~~text
For \(h=I\) all the indicated projections are zero. The same issue occurs for \(h=0\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2127-08

## OA7-C6-2127-09

**Documented** · sign of the first correction and its bound

Exercise 4(c), p. 66, compared with (f)(iv).

*Version*  
M. Takesaki, Theory of Operator Algebras I (1979), Chapter II, §1, supplied page image. These observations concern the neighboring exercise on the Hilbert–Schmidt norm. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
Both off-diagonal blocks enter \(a_1\) with negative signs, yet \(k_1=h-a_1\) is to commute with \(p\).
~~~~

**Correction or proposal**

~~~~text
Use \(a_1=(1-p)hp+ph(1-p)\). For the constant in (c), center each interval at its midpoint in the estimate of (a). Then \(\|(1-p)hp\|_2\le\sqrt n\,\delta_n/2\), and the two orthogonal blocks give \(\|a_1\|_2\le\sqrt n\,\delta_n/\sqrt2\).
~~~~

**Evidence**

~~~~text
Take \(h=\operatorname{diag}(-1,0)\), \(\xi_1=(1,1)/\sqrt2\) and \(n=1\). Then \((1-p)hp\ne0\). The printed subtraction doubles that block. The smallness requirement holds for sufficiently large \(\varepsilon\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2127-09

## OA7-C6-2127-10

**Documented** · next dense vector and accumulated correction

Exercise 4(e)–(f), p. 66.

*Version*  
M. Takesaki, Theory of Operator Algebras I (1979), Chapter II, §1, supplied page image. These observations concern the neighboring exercise on the Hilbert–Schmidt norm. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
After fixing \(q_1\xi_1=\xi_1\), (e) uses \((1-q_1)\xi_1\), which vanishes. The formula for \(k_2\) also omits the first correction when interpreted on the original space.
~~~~

**Correction or proposal**

~~~~text
Use the second vector projected off \(q_1\), apply the procedure to the compression of \(k_1\), extend \(a_2\) by zero, and put \(k_2=k_1-a_2\) on the whole space. Continue with the successive projected vectors as in (f).
~~~~

**Evidence**

~~~~text
With \(h=I\) on \(\mathbb C^2\), choose the first two members of a dense sequence to be the two coordinate vectors. The zero input gives \(q_2=0\), contradicting (f)(ii). In general \(h\) can have a nonzero block coupling the first two chosen subspaces.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2127-10

## OA7-C6-2127-32

**Documented** · omitted article

Exercise 4(f)(i), p. 66.

*Version*  
M. Takesaki, Theory of Operator Algebras I (1979), supplied volume, II §1. I compared the page image at high magnification with the adjacent formulas. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The family of projections “is orthogonal family”.
~~~~

**Correction or proposal**

~~~~text
Read “is an orthogonal family”.
~~~~

**Evidence**

~~~~text
The grammatical complement is a singular count noun.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2127-32

## OA7-C6-2127-31

**Documented** · limit direction

Exercise 4(h), p. 66, compared with (b) and (g).

*Version*  
M. Takesaki, Theory of Operator Algebras I (1979), supplied volume, II §1. I compared the page image at high magnification with the adjacent formulas. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The limit below the construction has subscript \(n\to0\).
~~~~

**Correction or proposal**

~~~~text
Use \(n\to\infty\) as in (b) and (g).
~~~~

**Evidence**

~~~~text
The positive integer \(n\) counts equal subintervals. Thus \(\sqrt n\,\delta_n=2\|h\|/\sqrt n\) tends to zero for progressively finer partitions as used in (b). There are no positive integer indices approaching zero.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2127-31

## OA7-C6-2127-11

**Documented** · restriction symbol

Exercise 5(a), p. 66.

*Version*  
M. Takesaki, Theory of Operator Algebras I (1979), Chapter II, §1, supplied page image. These observations concern the neighboring exercise on the Hilbert–Schmidt norm. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The second occurrence of the absolutely continuous space is the grammatical subject of a claim about the restriction of \(h\), while only the singular restriction is named as an operator.
~~~~

**Correction or proposal**

~~~~text
Use \(h_{\rm a.c.}=h|_{\mathcal H_{\rm a.c.}}\) and \(h_{\rm s}=h|_{\mathcal H_{\rm s}}\) in the comparison.
~~~~

**Evidence**

~~~~text
The spaces are reducing subspaces, whereas the spectral types refer to the restrictions of \(h\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2127-11

## OA7-C7-2140-01

**Documented** · normalization and increment sign

I Section 2, unnumbered Banach-valued contour sum and following identification, p. 9.

*Version*  
Theory of Operator Algebras I, 1979, supplied commercial edition. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The displayed sum uses \(\lambda_j-\lambda_{j+1}\), omits \(1/(2\pi i)\), and identifies its limit with the normalized contour integral \(F\).
~~~~

**Correction or proposal**

~~~~text
Use \((2\pi i)^{-1}\sum_j f(\lambda_j)(\lambda_j-x)^{-1}(\lambda_{j+1}-\lambda_j)\). The finite-sum limit and the normalized scalar test then agree; existence of the Banach-valued integral remains valid.
~~~~

**Evidence**

~~~~text
In the scalar algebra take \(x=0\), \(f=1\) and positively ordered points \(\lambda_j=e^{2\pi i j/N}\). The printed sum is \(N(1-e^{2\pi i/N})\to-2\pi i\); the defined normalized integral is \(F=1\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2140-01

## OA7-C7-2236-06

**Documented** · local contour-label inconsistency

I Section2, Proposition2.8, composition part of the proof, printed p.11, curve-choice paragraph and four following contour integrals.

*Version*  
Takesaki, M. (1979). Theory of Operator Algebras I. Springer. https://doi.org/10.1007/978-1-4612-6188-9 · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The curve-choice prose assigns \(C_1\) to the image neighborhood in the domain of \(g\), and \(C_2\) to its inverse image in the domain of \(f\). The subsequent computation instead integrates the \(\lambda\)-variable on \(C_1\) and the \(\mu\)-variable on \(C_2\).
~~~~

**Correction or proposal**

~~~~text
For admissible contours, use \(C_1\) for the original-spectrum contour in the domain of \(f\) and \(C_2\) for the image contour in the domain of \(g\), with the containment required by the inner Cauchy formula. Interchanging the names in the curve-choice prose makes them agree with all four displayed integrals. This is a local label repair only: the separate issue of choosing admissible cycles for general domains was already recorded as S09 and is not claimed or counted again. The spectral-mapping argument preceding this paragraph is unaffected.
~~~~

**Evidence**

~~~~text
The \(\lambda\)-integrand contains \(f(\lambda)\) and \((\lambda-x)^{-1}\), so its contour must lie in the domain of \(f\) around the original spectrum. The \(\mu\)-integrand contains \(g(\mu)\), so its contour must lie in the domain of \(g\) around the image. These domains need not coincide: take \(x=0\) in \(\mathbb C\), \(f(z)=10+z\) on a neighborhood of zero and \(g\) defined on a neighborhood of10. The labels assigned in the prose then put the first integral on the wrong domain.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2236-06

## OA7-C6-2137-05

**Documented** · contour qualification

I §4, comparison after Proposition 4.6 before Definition 4.7.

*Version*  
Theory of Operator Algebras I (1979), supplied p. 19. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The holomorphic formula is described with one smooth simple closed contour surrounding the spectrum.
~~~~

**Correction or proposal**

~~~~text
Use a positively oriented boundary in the given open set, enclosing the spectrum once and points outside the open set zero times. In the example choose the two oppositely oriented boundaries of a smaller annulus. In the finite positive invertible case one contour in the right half-plane is enough. The continuous calculus remains valid.
~~~~

**Evidence**

~~~~text
Take the unitary coordinate function on the unit circle and \(f(z)=1/z\) on an annular neighborhood. A single Jordan contour enclosing the entire circle also encloses zero, where the function has a pole. For any spectral point \(w\), the integral of \(1/[z(z-w)]\) around that contour is zero since the residues cancel. This cannot give \(1/w\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2137-05

## OA7-C6-2052-05

**Documented** · empty set

II Lemma 1.5 p. 62, first sentence.

*Version*  
Theory of Operator Algebras I (1979), supplied page images · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The norm of the finite diagonal sum is given as one for a finite set \(J\).
~~~~

**Correction or proposal**

~~~~text
Use norm at most one, with equality for nonempty \(J\).
~~~~

**Evidence**

~~~~text
For \(J=\varnothing\) the sum is zero.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2052-05

## OA7-C6-2052-04

**Documented** · conjugation of a phase

II Lemma 1.5 pp. 61–62, phase choice after (9) and first display of p. 62. Compare (6), (8).

*Version*  
Theory of Operator Algebras I (1979), supplied page images · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The phase \(\alpha_i\) multiplying a diagonal value is placed on the second vector of \(t_{\xi_i,\alpha_i\xi_i}\).
~~~~

**Correction or proposal**

~~~~text
Use \(t_{\alpha_i\xi_i,\xi_i}\) or \(t_{\xi_i,\overline{\alpha_i}\xi_i}\) throughout the estimate. The norm bound is unchanged.
~~~~

**Evidence**

~~~~text
Formula (6) is conjugate linear in its second vector. With \(\omega(x)=i\langle xe,e\rangle\) for a unit vector, the diagonal value at \(e\) is \(i\), so \(\alpha=-i\). The displayed choice yields \(\overline\alpha i=-1\) instead of \(1\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2052-04

## OA7-C6-2052-08

**Documented** · index convention

II Lemma 2.4 proof p. 69, direct sum below (5).

*Version*  
Theory of Operator Algebras I (1979), supplied page images · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The displayed bilateral sum includes index zero while only positive and negative copies are specified. The final sum uses \(\xi_{-n}\).
~~~~

**Correction or proposal**

~~~~text
Index by the nonzero integers, or take the zeroth summand to be zero. In the negative part read \(\xi_{-n}=\xi_n\) before passing to the conjugate space.
~~~~

**Evidence**

~~~~text
The written vector has no zeroth coordinate and its negative coordinate at \(-n\) is \(\overline{\xi_n}\). The finite version on p. 70 omits zero.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2052-08

## OA7-C6-2052-09

**Documented** · dimension qualification

II Lemma 2.4 proof p. 69, map into operators on the bilateral sum.

*Version*  
Theory of Operator Algebras I (1979), supplied page images · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The map is described as nonmultiplicative.
~~~~

**Correction or proposal**

~~~~text
Say the map is linear and in general nonmultiplicative. Matrix units show failure in dimension at least two. Only linearity is needed.
~~~~

**Evidence**

~~~~text
The negative summands reverse the order of multiplication. In dimension one all operators commute, and the map is multiplicative. Dimension zero also gives no failure.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2052-09

## OA7-C6-2052-02

**Documented** · word choice

II Proposition 1.4 p. 60, after the self-adjoint display.

*Version*  
Theory of Operator Algebras I (1979), supplied page images · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The wording starts “be a normalized” after the formula.
~~~~

**Correction or proposal**

~~~~text
Use “by a normalized” or “with a normalized”.
~~~~

**Evidence**

~~~~text
This introduces the system used in the displayed expansion.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2052-02

## OA7-C6-2052-03

**Documented** · nested systems require taking increments

II Proposition 1.4 proof pp. 60–61, rearranging the spectral bases.

*Version*  
Theory of Operator Algebras I (1979), supplied page images · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The finite systems chosen for the increasing spectral projections are combined by rearrangement.
~~~~

**Correction or proposal**

~~~~text
Choose an orthonormal eigenbasis on each successive difference of the projection ranges, starting with the first projection. Enumerate the nonzero spectral terms once. If finitely many suffice, stop or use zero coefficients on extra orthogonal directions. In the polar decomposition only the vectors in the initial space are carried to unit vectors by the partial isometry.
~~~~

**Evidence**

~~~~text
For a rank-one projection each cutoff already includes the same eigenspace. Listing all the vectors with repetition destroys orthogonality and repeats the coefficient one infinitely often.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2052-03

## OA7-C6-2052-06

**Documented** · finite-dimensional reading

II Theorem 1.6 pp. 62–63 and II §2 p. 67 before (1).

*Version*  
Theory of Operator Algebras I (1979), supplied page images · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The normalized orthogonal systems in the series are indexed by every positive integer.
~~~~

**Correction or proposal**

~~~~text
In finite dimension use a finite singular value expansion, empty for the zero functional. In the square-summable vector formula (1), zero padding is allowed once normalization is dropped.
~~~~

**Evidence**

~~~~text
A one-dimensional space has no infinite orthonormal system. Proposition 1.4 explicitly assumes infinite dimension and the chapter introduction emphasizes this setting.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2052-06

## OA7-C6-2052-07

**Documented** · independent naming of systems

II Theorem 1.6 proof p. 63. Compare (8) and the following identity p. 61.

*Version*  
Theory of Operator Algebras I (1979), supplied page images · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The forward decomposition of \(t(\omega)\) uses \(t_{\eta_n,\xi_n}\). The converse uses \(\omega_{\xi_n,\eta_n}\).
~~~~

**Correction or proposal**

~~~~text
For the given forward decomposition the corresponding series uses \(\omega_{\eta_n,\xi_n}\). Rename the two systems when writing (10). The converse starts with any two systems, so the existential theorem is unchanged.
~~~~

**Evidence**

~~~~text
The functional \(\omega_{u,v}\) gives \(t_{u,v}\), as follows directly from (6) and (8). Switching distinct basis vectors transposes the associated matrix unit.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2052-07

## OA7-C6-2052-01

**Documented** · zero vector convention

II §1 p. 60, (6).

*Version*  
Theory of Operator Algebras I (1979), supplied page images · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The operator for each pair of vectors is called rank one.
~~~~

**Correction or proposal**

~~~~text
Read rank at most one, with equality exactly when both vectors are nonzero.
~~~~

**Evidence**

~~~~text
When either vector is zero the operator vanishes.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2052-01

## OA7-C6-2097-01

**Documented** · false scaling

II §2 Exercise 1(a), p. 71, compared with (4) and Definition 2.3 p. 68.

*Version*  
Theory of Operator Algebras I, supplied Springer book, printed page read visually including the weights in enlarged type. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
For orthogonal projections \(e_n\), zero is asserted to be a \(\sigma\)-strong* accumulation point of the set of \(ne_n\).
~~~~

**Correction or proposal**

~~~~text
Choose nonzero mutually orthogonal projections and replace \(n\) by \(\sqrt n\). Given finitely many positive normal tests, let \(\omega\) be their sum. Put \(c_n=\omega(e_n)\). The partial sums are bounded by \(\omega(1)\), so \(\liminf n c_n=0\) by divergence of the harmonic series. At \(\sqrt n\,e_n\) the sum of the squared strong-star seminorms for these tests is \(2n c_n\), arbitrarily small even on any tail. These nonzero points give the required accumulation.
~~~~

**Evidence**

~~~~text
In \(\ell^2\) take the coordinate lines with unit vectors \(u_n\). The vector \(\xi=\sum_n u_n/n\) exists and \(\|ne_n\xi\|=1\) for every \(n\). One strong neighborhood excludes the entire set.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2097-01

## OA7-C6-2097-02

**Documented** · qualification on projections

II §2 Exercise 1(b) and conclusion (c), p. 71.

*Version*  
Theory of Operator Algebras I, supplied Springer book, printed page read visually including the weights in enlarged type. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
Unboundedness of every subsequence relies on the projections being nonzero eventually.
~~~~

**Correction or proposal**

~~~~text
Take nonzero projections throughout. The corrected terms have norms \(\sqrt n\). A weak operator convergent subsequence is norm bounded, by uniform boundedness first for vectors tested against all vectors and then for the operators. In each topology between weak and \(\sigma\)-strong* zero is therefore an accumulation point without a convergent sequence from this set tending to it. This proves (c).
~~~~

**Evidence**

~~~~text
If zero projections are allowed at infinitely many indices, that subsequence converges in norm to zero.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2097-02

## OA7-C6-2100-05

**Documented** · scope of strict topology comparison

II §2 p. 68, paragraph following Definition 2.3, with the preceding infinite-dimensional example.

*Version*  
M. Takesaki, Theory of Operator Algebras I, supplied typeset page. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The assertion that sigma-strong-star is strictly finer than sigma-strong retains the preceding infinite-dimensional hypothesis.
~~~~

**Correction or proposal**

~~~~text
Keep strictness in the infinite-dimensional case of the preceding rank-one example. In every dimension the inclusion of the unstarred seminorm tests gives the non-strict comparison.
~~~~

**Evidence**

~~~~text
In finite dimensions the sigma-strong topology dominates pointwise convergence on a finite basis, which is norm convergence. Both topologies are bounded above by the norm topology, so they coincide.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2100-05

## OA7-C6-2105-15

**Documented** · uniqueness needs a clopen partition

III Proposition 1.19 p. 111. Compare Definition 1.14 p. 107 and Theorem 1.17 p. 108.

*Version*  
Theory of Operator Algebras I, supplied 1979 volume, direct page inspection. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
For a partition of a hyperstonean space as sets, a dense open discrete subset on one side and absence of isolated points on the other do not force uniqueness.
~~~~

**Correction or proposal**

~~~~text
Require both parts to be open and closed as in Theorem 1.17. Then every isolated point must lie on the discrete side and every point of its dense open discrete subset is isolated in \(\Omega\). Closedness forces that side to equal the closure of all isolated points. This closure is also open by the stonean property. Its clopen complement has no isolated points.
~~~~

**Evidence**

~~~~text
Let \(\Omega=\beta\mathbb N\) in its ultrafilter model. Its basic clopens are \(\widehat A=\{p:A\in p\}\). The closure of an open set is the clopen determined by the principal points it contains, since principal points are dense. Thus it is stonean. The principal point masses are normal since no nowhere dense set contains an isolated point. They detect every nonzero positive continuous function, as in Definition 1.14. Take \(\Omega_c\) to be all free ultrafilters, or just those containing the even numbers. In either case every nonempty basic neighbourhood there contains the free ultrafilters on an infinite set. Splitting it into two infinite parts and extending their cofinite filters gives two such points. Thus neither choice has isolated points. Both complements contain the principal points as a dense open discrete subset, yet free ultrafilters on the odd numbers distinguish the two partitions.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2105-15

## OA7-C6-2121-04

**Documented** · domain of construction

III §1 Theorem 1.27 p. 117, proof immediately after the indicator formula.

*Version*  
Theory of Operator Algebras I (1979), supplied pages visually read. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The real approximants are invoked directly for arbitrary complex \(f\).
~~~~

**Correction or proposal**

~~~~text
Approximate the two components separately and add the first approximant to \(i\) times the second. The sum of the two real error bounds goes to zero.
~~~~

**Evidence**

~~~~text
The defining order comparisons cannot be made for \(f=i\). The preceding paragraph extends the functional by components.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2121-04

## OA7-C6-2121-03

**Documented** · missing factor

III §1 p. 116 bottom estimate and Theorem 1.27 proof p. 117.

*Version*  
Theory of Operator Algebras I (1979), supplied pages visually read. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The mesh error is bounded by \(2^{-n}\) independently of \(\|f\|\).
~~~~

**Correction or proposal**

~~~~text
Use \(2^{-n}\|f\|_\infty\) for the real case. Convergence and the theorem stand.
~~~~

**Evidence**

~~~~text
On two atoms take \(f=(4,3)\) at \(n=1\). Rounding down in steps of two gives \((4,2)\), with error one exceeding one half.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2121-03

## OA7-C6-2121-01

**Documented** · sign

III §1 p. 116, first partition display, second line.

*Version*  
Theory of Operator Algebras I (1979), supplied pages visually read. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
Both unions in the difference are indexed by negative values of \(\nu\).
~~~~

**Correction or proposal**

~~~~text
Use the union for \(\nu(S_i)>0\) first and the union for \(\nu(S_j)<0\) second. This yields the stated bound by twice the set supremum.
~~~~

**Evidence**

~~~~text
For one point with positive unit mass the sum of absolute masses is one, whereas both negative unions are empty.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2121-01

## OA7-C6-2121-02

**Documented** · zero norm

III §1 p. 116, partition by the dyadic level sets.

*Version*  
Theory of Operator Algebras I (1979), supplied pages visually read. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The level sets partition the complement of the exceptional set for every real bounded class.
~~~~

**Correction or proposal**

~~~~text
For the zero class simply use \(f_n=0\). The partitions apply for positive norm.
~~~~

**Evidence**

~~~~text
On a single point take \(f=0\) and \(N=\varnothing\). Each defining interval becomes \([0,0)\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2121-02

## OA7-C6-2121-05

**Documented** · complex norm justification

III §1 p. 117, final inequalities in the proof of Theorem 1.27.

*Version*  
Theory of Operator Algebras I (1979), supplied pages visually read. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The norm bound from the construction is used after complexification and the converse is left implicit.
~~~~

**Correction or proposal**

~~~~text
On disjoint cells \(E_j\) bound the simple integral by \(\max_j|c_j|\sum_j|\nu(E_j)|\), then use uniform approximation. For the reverse direction use \(c_j=\overline{\nu(E_j)}/|\nu(E_j)|\) for nonzero masses and zero otherwise. The resulting test has norm at most one and recovers the sum of absolute masses.
~~~~

**Evidence**

~~~~text
Two separate real triangle bounds alone need not give constant one. Conversely, testing one indicator at a time need not bound the variation by the operator norm without a simultaneous test.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2121-05

## OA7-C6-2102-11

**Documented** · ideal summand

III §6, p. 171, paragraph immediately preceding Proposition 6.27, compared with the first paragraph of that page.

*Version*  
Theory of Operator Algebras I, supplied Springer volume (1979), visually inspected. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The second identification places both \(B^*\) and the ideal dual \(\mathcal J^*\) in \(A^*(1-z)\).
~~~~

**Correction or proposal**

~~~~text
Use \(\mathcal J^*=A^*z\) and \(B^*=A^*(1-z)\), as at the top of the page.
~~~~

**Evidence**

~~~~text
For \(A=\mathbb C^2\), \(\mathcal J=\mathbb C\oplus0\), the supporting projection is \(z=(1,0)\). Functionals supported on its complement vanish on the ideal.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2102-11

## OA7-C6-2102-12

**Documented** · endpoint normalization

III §6, p. 171, same paragraph, normalization immediately following the definition of the complementary face.

*Version*  
Theory of Operator Algebras I, supplied Springer volume (1979), visually inspected. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The formulas divide by \(\omega(z)\) and \(1-\omega(z)\) with only the upper endpoint explicitly excluded.
~~~~

**Correction or proposal**

~~~~text
Use both components only for \(0<\omega(z)<1\). At either endpoint keep only the face of weight one and omit the other term. The assertion that the quotient component of a state is a state applies when that weight is positive.
~~~~

**Evidence**

~~~~text
At \(\omega=0\) or at a quotient state \(\omega(z)=0\). At \(\omega(z)=1\) the complementary quotient component also needs no normalization.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2102-12

## OA7-C6-2102-10

**Documented** · base of the cyclic field

IV Corollary 8.11, p. 270, displayed family near the end. Compare the use of the two space symbols in III Proposition 6.27 p. 171.

*Version*  
Theory of Operator Algebras I, supplied Springer volume (1979), visually inspected. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The generating vector functions are displayed on \(\mathfrak S(A)\) although the asserted field is on \(\mathfrak Q(A)\).
~~~~

**Correction or proposal**

~~~~text
Take \(\varphi\in\mathfrak Q(A)\) throughout. The coefficient \(\varphi(x_m^*x_n)\) is continuous there and the prescribed dense sequence has total image, including the zero fibre.
~~~~

**Evidence**

~~~~text
For \(A=\mathbb C\) the positive functional of mass \(1/2\) is a quasi-state outside the state space, and its cyclic space is nonzero. The measure may even be concentrated there.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2102-10

## OA7-C6-2052-10

**Documented** · sufficient coefficient convention

IV Corollary 8.6 p. 269, polynomial family. Compare Lemma 8.10 p. 270 and Effros p. 1160.

*Version*  
Theory of Operator Algebras I (1979), supplied page images · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The proof refers to rational coefficients before applying complex algebra density.
~~~~

**Correction or proposal**

~~~~text
Use \(\mathbb Q+i\mathbb Q\) as in the adjacent complex rational convention. Shrink approximants slightly inside the unit ball before rational approximation. This is a sufficient reading, with no claim that real rationals make the assertion false.
~~~~

**Evidence**

~~~~text
Complex rational combinations directly approximate arbitrary finite complex combinations. The reference to real rationals alone would require explaining how scalar multiples by \(i\) are recovered from the selectors.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2052-10

## OA7-C6-2102-09

**Documented** · direction of the cited implication

IV Corollary 8.6, p. 269, last sentence of proof.

*Version*  
Theory of Operator Algebras I, supplied Springer volume (1979), visually inspected. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The argument concludes that the join is Borel from a countable family dense in its unit ball, citing Theorem 8.2.
~~~~

**Correction or proposal**

~~~~text
Cite Corollary 8.3 p. 267 directly. The restriction norm is a countable supremum of absolute evaluations.
~~~~

**Evidence**

~~~~text
That theorem provides choice functions on the space of subspaces. The deduction from a given family of Borel selectors is the converse test stated in Corollary 8.3.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2102-09

## OA7-C6-2013-20

**Documented** · implicit simultaneous conull restriction

IV Lemma 8.22 proof ending on pp. 276–277, choice of the exceptional sets.

*Version*  
Theory of Operator Algebras I, 1979 · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
Starting with a null \(N_1\) off which \(\Phi\Psi\) is the identity, the proof uses \(N_2=\Phi^{-1}(N_1)\) and concludes that \(\Phi\) is injective off \(N_2\).
~~~~

**Correction or proposal**

~~~~text
Use the two Borel conull fixed-point sets \(\{\Phi\Psi=\mathrm{id}\}\) and \(\{\Psi\Phi=\mathrm{id}\}\). Each map takes its fixed-point set into the other and the restrictions are inverse. The theorem remains true.
~~~~

**Evidence**

~~~~text
Take the first space to be a singleton and the second to have a point of mass one and a null point. Let \(\Phi\) be constant, and \(\Psi\) choose the point of mass one. Both compositions are the identity almost everywhere, yet \(N_1=\varnothing\) gives no injective restriction of \(\Phi\). This tests the proposed restriction of a fixed pair of almost inverse maps.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2013-20

## OA7-C6-2102-13

**Documented** · new quotient coordinate in the supremum

IV Theorem 8.2 p. 266, last display before the finite-dimensional countability argument. Enlarged image checked.

*Version*  
Theory of Operator Algebras I, supplied Springer volume (1979), visually inspected. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The displayed Borel function uses \(x_n+u\) in the norm, whereas the preceding two formulas have \(x_{n+1}+u\).
~~~~

**Correction or proposal**

~~~~text
Retain \(x_{n+1}+u\) in the last display and range \(u\) over rational combinations of the first \(n\) generators as in the separate parameterization note.
~~~~

**Evidence**

~~~~text
For \(n=1\), \(E=\mathbb R\), \(F=E^*\), \(x_1=0\), \(x_2=1\), the first span is zero. The printed expression has supremum zero. The lower bound for extending the zero functional at \(x_2\) is \(-1\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2102-13

## OA7-C6-2102-07

**Documented** · cross-reference

IV Theorem 8.2, last paragraph p. 267, compared with Appendix pp. 385–386.

*Version*  
Theory of Operator Algebras I, supplied Springer volume (1979), visually inspected. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The proof cites Corollary A.17 for the open-hit sets.
~~~~

**Correction or proposal**

~~~~text
Cite Theorem A.17 for the open-hit structure and Corollary A.18 for the distance presentation. Each basic ball hit is a strict distance sublevel.
~~~~

**Evidence**

~~~~text
A.17 is a theorem. The corollary equating the distance-generated structure with the same standard Borel structure is A.18.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2102-07

## OA7-C6-2102-05

**Documented** · empty closed set convention

IV Theorem 8.2, p. 267, description of the closed subspaces by hits. Compare Appendix Theorem A.17 and Corollary A.18, pp. 385–386.

*Version*  
Theory of Operator Algebras I, supplied Springer volume (1979), visually inspected. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The paragraph calls \(\mathcal C_0(E)\) all closed subsets while the appendix defines the space using nonempty closed sets.
~~~~

**Correction or proposal**

~~~~text
Use the nonempty closed sets as in the appendix, or intersect the conditions with the Borel event of hitting \(E\).
~~~~

**Evidence**

~~~~text
The empty set passes every displayed implication vacuously and has no finite distance at a point. It is not a linear subspace.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2102-05

## OA7-C6-2102-06

**Documented** · zero scalar in the dense sequence

IV Theorem 8.2, p. 267, second hit condition in the same display.

*Version*  
Theory of Operator Algebras I, supplied Springer volume (1979), visually inspected. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The hit notation is introduced for open sets and is then applied to \(\lambda_nU_m\) for a dense sequence of scalars.
~~~~

**Correction or proposal**

~~~~text
Take the dense sequence to consist of nonzero scalars, using closedness to pass to zero. Alternatively test \(d(0,A)=0\) separately for a nonempty \(U_m\) at scalar zero.
~~~~

**Evidence**

~~~~text
If \(\lambda_n=0\), \(U_m\ne\varnothing\) and \(E\ne\{0\}\), the target \(\{0\}\) is not open. The hit event is nevertheless Borel.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2102-06

## OA7-C6-2013-19

**Documented** · point and representative types

IV Theorem 8.23 proof p. 277, first paragraph, and preceding argument on p. 276.

*Version*  
Theory of Operator Algebras I, 1979 · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The pointwise pullback of \(x\) is equated in the proof with \(\pi(x)(\gamma)\) for \(\gamma\in\Gamma_1\), and p. 276 contains \(\pi(x(\gamma))\) in a similar identity.
~~~~

**Correction or proposal**

~~~~text
Use \(x(\Phi(\gamma))=(\pi(x))(\gamma)\) for \(\mu_2\)-almost every \(\gamma\in\Gamma_2\), for each \(x\) and chosen representatives. The null set may depend on the representative.
~~~~

**Evidence**

~~~~text
When the bases are disjoint tagged copies of a singleton, \(\Phi:\Gamma_2\to\Gamma_1\) has no value on \(\Gamma_1\). Also \(\pi\) acts on classes of functions, not their point evaluations.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2013-19

## OA7-C6-2013-18

**Documented** · change-of-density convention

IV Theorem 8.23(iii) p. 277, compare the field action in Definition 8.15 p. 272.

*Version*  
Theory of Operator Algebras I, 1979 · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The displayed multiplier is \(\sqrt{d\Phi_*\mu_2/d\mu_1}\). As a pointwise action on vectors from the first integral to the second, it would have the wrong direction.
~~~~

**Correction or proposal**

~~~~text
Writing \(\lambda=\Phi_*\mu_2\), the vector formula is \((U\xi)(\Phi^{-1}\gamma)=\sqrt{d\mu_1/d\lambda(\gamma)}U(\gamma)\xi(\gamma)\). Integrating its squared norm against \(\lambda\) verifies it. In a scalar pairing integrated against \(\mu_1\) the reciprocal does occur after changing the target measure. State explicitly which formula is meant. For exact transport both factors equal one.
~~~~

**Evidence**

~~~~text
Identify both bases with a point, with masses 1 and 4 and scalar fibres and algebras. A unitary from the first to the second multiplies a scalar by a number of modulus \(1/2\). The displayed square root is 2. This test concerns the action on sections, not a density inserted into an integral pairing against the first measure.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2013-18

## OA7-C6-2110-17

**Documented** · linear-isometry convention

IV §1 Exercise 2, p. 188, opening and part (c), before §2.

*Version*  
Theory of Operator Algebras I, supplied 1979 volume, visual inspection. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The exercise on a unital isometry and the last claim about a positivity-preserving isometry presuppose complex linearity, as suggested by the second-transpose hint.
~~~~

**Correction or proposal**

~~~~text
Read isometry here as a complex-linear isometry. The exercise explicitly calls star and square preservation a C-star homomorphism in (c), so this convention is separate from requiring ordinary multiplicativity.
~~~~

**Evidence**

~~~~text
As a metric assertion, \(z\mapsto 2-z\) is a surjective isometry of \(\mathbb C\) fixing \(1\) but fails the square condition at \(2\). For (c) the isometry \(z\mapsto z+1\) takes positives to positives and fails that condition at \(1\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2110-17

## OA7-C6-2113-12

**Documented** · basis normalization convention

IV §1 after Definition 1.2 p. 182 to (3) p. 183.

*Version*  
Theory of Operator Algebras I, 1979. Supplied page images. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The direct sum formula uses an orthogonal basis and suppresses its normalization.
~~~~

**Correction or proposal**

~~~~text
Read orthonormal basis as in the calculation, or divide every basis element by its norm before forming the isometries. This clarifies the convention.
~~~~

**Evidence**

~~~~text
On two scalar factors use the second basis vector \(2\) and first coefficient \(1\). If the word orthogonal permits this choice, the squared tensor norm is \(4\) and the sum of the coefficient squares is \(1\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2113-12

## OA7-C6-2113-09

**Documented** · implicit change of coefficients

IV §1 p. 182, Lemma 1.1.

*Version*  
Volume I, 1979, supplied scan inspected visually. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The orthogonalization argument retains the original form of the sum while assuming orthonormal second components.
~~~~

**Correction or proposal**

~~~~text
Expand all second vectors in an orthonormal basis of their span and collect each column into a new first vector. The zero span gives the empty sum. The sum of squares then vanishes only for the zero tensor.
~~~~

**Evidence**

~~~~text
A sum with two identical nonzero second vectors has a second span of dimension one, and a zero second vector cannot be normalized.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2113-09

## OA7-C6-2131-09

**Documented** · extension from fixed finite coordinate sums

IV §1 p. 183, estimate after (3).

*Version*  
M. Takesaki, Theory of Operator Algebras I (1979), supplied volume. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The displayed computation proves boundedness directly on finite support in the second basis. The algebraic tensor product also contains elementary tensors with an infinite second coordinate expansion.
~~~~

**Correction or proposal**

~~~~text
Choose the second orthonormal basis adapted to the finitely many second factors in each algebraic presentation. Alternatively extend the fixed-basis operator first and check each product by factoring both input and output approximation errors using the product norm.
~~~~

**Evidence**

~~~~text
Take \(x\ne0\) and \(y=(2^{-n})_{n\ge1}\) and consider \(x\otimes y\). Its fixed-basis expansion is infinite, despite consisting of one algebraic product.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2131-09

## OA7-C6-2116-17

**Documented** · range of the dual supremum before a bound

IV §2 (5) p. 189, with Proposition 2.2 pp. 189–190.

*Version*  
M. Takesaki, Theory of Operator Algebras I (1979), held source. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The function induced on the algebraic tensor of the duals need not be finite before a dual estimate is imposed. This is a scope clarification of the displayed notation.
~~~~

**Correction or proposal**

~~~~text
Allow the value \(+\infty\) initially. Under the injective lower bound every elementary dual test is bounded and therefore so is any finite sum. The criterion in Proposition 2.2 is unaffected.
~~~~

**Evidence**

~~~~text
In the sequence-space example, the elementary test \(f\otimes f\) takes the values \(n\) at tensors \(nu_n\) of norm one. The displayed supremum for it is infinite.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2116-17

## OA7-C6-2110-16

**Documented** · arguments of the transposed embedding

IV §2 p. 188, second operator space preceding (2), compared with (2\*).

*Version*  
Theory of Operator Algebras I, supplied 1979 volume, visual inspection. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The alternative target is printed as \(\mathcal L(E_2,E_1^*)\).
~~~~

**Correction or proposal**

~~~~text
Write \(\mathcal L(E_2^*,E_1)\) for the second realization, identifying its range canonically inside the bidual in (2*).
~~~~

**Evidence**

~~~~text
The displayed transpose accepts \(g\in E_2^*\) and sums vectors in \(E_1\). Before identifying \(E_1\) with its canonical image, the full adjoint takes values in \(E_1^{**}\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2110-16

## OA7-C6-2110-15

**Documented** · word choice

IV §2 p. 188, sentence preceding (2).

*Version*  
Theory of Operator Algebras I, supplied 1979 volume, visual inspection. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The infinitive reads “to identity”.
~~~~

**Correction or proposal**

~~~~text
Read “to identify”.
~~~~

**Evidence**

~~~~text
The sentence introduces a realization of a tensor product as an operator subspace.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2110-15

## OA7-C6-2093-07

**Documented** · word form

IV §2, p. 191, last sentence pair of the proof of Theorem 2.3.

*Version*  
Theory of Operator Algebras I, first edition, supplied PDF. Printed page image. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The text says bound where it describes the continuity of the functional.
~~~~

**Correction or proposal**

~~~~text
Read bounded.
~~~~

**Evidence**

~~~~text
The preceding finite-presentation bound yields a bounded linear functional.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2093-07

## OA7-C6-2122-10

**Documented** · orthogonal basis convention

IV §3 p. 192 before and after (2), with IV §1 (3) p. 183.

*Version*  
1979. Supplied volume I page image. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The matrix representation uses an orthogonal basis with \(U_i^*\widetilde\pi(a)U_j=\pi(a_{ij})\).
~~~~

**Correction or proposal**

~~~~text
Read orthonormal in this construction. With unit vectors the coefficient formula and the adjoint law follow.
~~~~

**Evidence**

~~~~text
If the vectors may have arbitrary positive lengths, the coefficient acquires a factor \(\|\varepsilon_i\|^2\). For \(n=1\) and a vector of norm 2 the identity matrix produces 4 rather than 1. This is a separate occurrence of the convention in IV §1.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2122-10

## OA7-C7-2162-01

**Documented** · factor and dummy indices in the selfadjoint decomposition

IV §4, Lemma 4.4(i), printed p.205, displayed decomposition of a selfadjoint tensor; PDF p.213.

*Version*  
Takesaki, M. (1979). Theory of Operator Algebras I. Springer. Supplied purchased edition. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The displayed sum is indexed by \(i\), while its summands use \(j\); both imaginary factors are printed as \(i(x_{1,j}-x_{2,j}^*)\).
~~~~

**Correction or proposal**

~~~~text
Use the consistent sum \(\frac14\sum_j[(x_{1,j}+x_{1,j}^*)\otimes(x_{2,j}+x_{2,j}^*)-i(x_{1,j}-x_{1,j}^*)\otimes i(x_{2,j}-x_{2,j}^*)]\). Expanding it gives \((x+x^*)/2\), and each factor is selfadjoint. The algebraic identification in part(i) remains valid; no completed-tensor inclusion is asserted.
~~~~

**Evidence**

~~~~text
For distinct factor algebras, \(x_{1,j}-x_{2,j}^*\) is generally not typed. Even after identifying scalar factors and normalizing the dummy index, take \(A_1=A_2=\mathbb C\), \(x_{1,1}=1\), and \(x_{2,1}=2\). The tensor is the selfadjoint scalar \(2\), but the printed expression evaluates to \((8-(-i)^2)/4=9/4\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2162-01

## OA7-C7-2162-03

**Documented** · second factor norm repeated incorrectly

IV §4, Lemma 4.4(ii) proof, printed p.205, last bound in the simple-selfadjoint-tensor display; PDF p.213.

*Version*  
Takesaki, M. (1979). Theory of Operator Algebras I. Springer. Supplied purchased edition. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The printed upper bound is \(2\|x_1\|\|x_1\|1\) instead of using both factor norms.
~~~~

**Correction or proposal**

~~~~text
Replace the second \(\|x_1\|\) by \(\|x_2\|\). The two positive tensor terms are each bounded by \(\|x_1\|\|x_2\|1\). The following general finite-sum bound already has the correct two-factor norms, so part(ii) remains valid after these local corrections. It is not a premise of OA07N0.
~~~~

**Evidence**

~~~~text
In \(A_1=A_2=\mathbb C\), set \(x_1=1\) and \(x_2=3\). The tensor on the left is \(3\), while the printed final bound is \(2\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2162-03

## OA7-C7-2162-02

**Documented** · missing component index in a norm bound

IV §4, Lemma 4.4(ii) proof, printed p.205, sentence introducing positive and negative parts, before the next tensor-order display; PDF p.213.

*Version*  
Takesaki, M. (1979). Theory of Operator Algebras I. Springer. Supplied purchased edition. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The sentence writes \(\|x_i^-\|\le\|x\|\), with no index on the right, whereas the positive-part bound uses \(\|x_i\|\).
~~~~

**Correction or proposal**

~~~~text
Use \(\|x_i^-\|\le\|x_i\|\), for \(i=1,2\), as well as the already correct positive-part bound. Both follow from scalar positive/negative part calculus. This is a local component-label correction in the adjacent part(ii), which is not imported into OA07N0.
~~~~

**Evidence**

~~~~text
The component inequality must concern the same selfadjoint element \(x_i\). If the unindexed \(x\) is read as the tensor under discussion, the scalar choice \(x_1=0\), \(x_2=-1\), and \(x=x_1\otimes x_2=0\) gives \(\|x_2^-\|=1>0=\|x\|\). The enlarged actual source image confirms the missing index.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2162-02

## OA7-C6-2085-10

**Documented** · two grammatical slips

IV §6 Theorem 6.19, last sentence of the statement and last line of the paragraph proving (ii) implies (iii).

*Version*  
Takesaki I, supplied commercial scan, printed p. 239. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The conditional clause before the conclusion lacks a finite verb. A singular subject denoting orthogonality later has a plural verb.
~~~~

**Correction or proposal**

~~~~text
Supply the missing copula and use a singular verb in the implication. Neither affects the proof by continuity.
~~~~

**Evidence**

~~~~text
In the first place the intended condition is that the equivalent assertions hold. In the second the subject is a single relation between two projections.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2085-10

## OA7-C6-2093-08

**Documented** · degenerate tensor product

IV §7 Proposition 7.14 p. 262, choice of norming functional.

*Version*  
Theory of Operator Algebras I, first edition, supplied PDF. Printed page image. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The proof asks for a functional of norm one on the projective product even if it is zero.
~~~~

**Correction or proposal**

~~~~text
For \(x=0\) both norms vanish. For \(x\ne0\), Hahn–Banach gives the claimed norming functional. Alternatively allow norm at most one, using the zero functional at zero.
~~~~

**Evidence**

~~~~text
Take \(E=\{0\}\). The tensor product and its dual are both zero. No functional in that dual has norm one.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2093-08

## OA7-C6-2093-09

**Documented** · article placement

IV §7, p. 263, proof of Proposition 7.16(ii) following the simple tensor integral.

*Version*  
Theory of Operator Algebras I, first edition, supplied PDF. Printed page image. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The phrase naming the two sides puts the definite article immediately before both.
~~~~

**Correction or proposal**

~~~~text
Use both sides without the preceding article.
~~~~

**Evidence**

~~~~text
The equality on the dense span extends by continuity of the two functionals.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2093-09

## OA7-C6-2092-08

**Documented** · range of the function lifting

IV §7, proof of Proposition 7.16(ii), p. 263, compared with proof of Theorem 7.10 p. 259.

*Version*  
M. Takesaki, Theory of Operator Algebras I (1979), supplied PDF. Checked typeset pages 259 and 263 directly. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The map from classes to all bounded measurable functions is called onto in the instruction selecting a lifting.
~~~~

**Correction or proposal**

~~~~text
Read into, as in the earlier definition on p. 259. The proof needs a right inverse of the quotient map taking values in bounded measurable functions. Surjectivity onto that full algebra is unnecessary.
~~~~

**Evidence**

~~~~text
In the Lebesgue interval the nonzero function \(\mathbf1_{\{0\}}\) has class zero. If it were the image of \(F\), then \(F=0\) by the representative property. Linearity forces its image to be zero everywhere, a contradiction.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2092-08

## OA7-C6-2102-17

**Documented** · padding by zero vectors

IV §8 Lemma 8.12 proof p. 271, last sentence.

*Version*  
Theory of Operator Algebras I (1979), supplied Springer page images, direct inspection. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The full infinite family \(\{\xi_n(\gamma)\}\) is described as an orthonormal basis after Gram–Schmidt.
~~~~

**Correction or proposal**

~~~~text
The nonzero initial segment, indexed by \(1\le j\le n(\gamma)\), is an orthonormal basis. The zero fibre has empty basis. Zero extensions make sense as measurable sections, as in the statement on p. 270.
~~~~

**Evidence**

~~~~text
In a one-dimensional fibre every vector selected after the first one is zero by the formula and fails to have norm one.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2102-17

## OA7-C6-2102-15

**Documented** · countable parameterization

IV §8 Theorem 8.2 p. 266, Borel step for L and M.

*Version*  
Theory of Operator Algebras I (1979), supplied Springer page images, direct inspection. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The finite dimension of \(X_n(F)\) is invoked to make the supremum a countable one as \(F\) varies. Pointwise finite dimension does not by itself supply a family of Borel functions.
~~~~

**Correction or proposal**

~~~~text
For \(a\in\mathbb Q^n\), take \(u_a=\sum_{k\le n}a_kx_k\) before passing to the quotient. The norm at \(x_{n+1}+u_a\) is Borel by definition. The other term is the linear combination of the already measurable values. The quotient images are dense in each finite span, so continuity gives the supremum over this same countable set. Apply (3) for the infimum.
~~~~

**Evidence**

~~~~text
On a two-point space with trivial measurable structure let each fibre be \(\mathbb R\) and take a constant-in-the-fibre objective whose base value is the indicator of one point. Its fibre supremum is not measurable. Here the needed extra structure comes from the fixed generating vectors.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2102-15

## OA7-C6-2102-16

**Documented** · topological terminology

IV §8 Theorem 8.2 p. 266, observation concerning T and the weak-star topologies.

*Version*  
Theory of Operator Algebras I (1979), supplied Springer page images, direct inspection. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The map taking real parts is called a homomorphism with respect to the topologies.
~~~~

**Correction or proposal**

~~~~text
Say real-linear isometric isomorphism and weak-star homeomorphism. The operation of taking real parts does not preserve complex scalar multiplication.
~~~~

**Evidence**

~~~~text
The immediately preceding inverse formula recovers the imaginary part through evaluation at the vector multiplied by the imaginary unit. Both maps are continuous in the indicated topologies.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2102-16

## OA7-C6-2102-14

**Documented** · dependent extension step

IV §8 Theorem 8.2 pp. 265–266, real induction compared with (1)–(2).

*Version*  
Theory of Operator Algebras I (1979), supplied Springer page images, direct inspection. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The initial one-dimensional construction assumes \(x\notin X\), while the successive quotient coordinates may be dependent.
~~~~

**Correction or proposal**

~~~~text
When \(x\in X\), taking \(u=-x\) gives \(L(f)\ge f(x)\) and \(M(f)\le f(x)\). Contractivity gives both reverse inequalities. Thus the interval reduces to \(f(x)\) and the extension formula is independent of the decomposition.
~~~~

**Evidence**

~~~~text
In the zero quotient every new coordinate lies in the existing span. Even for nonzero quotients two different vectors can have equal images.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2102-14

## OA7-C6-2108-12

**Documented** · countable and null cases

IV §8, Lemma 8.22 pp. 275–276, initial reductions.

*Version*  
M. Takesaki, Theory of Operator Algebras I, supplied book, 1979. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The reduction to the full interval and replacement by equivalent probabilities need separate readings for countable spaces and zero measure.
~~~~

**Correction or proposal**

~~~~text
For two zero measures use the empty conull sets. Otherwise use strictly positive integrable densities to normalize. Embed each standard Borel space into the interval with Borel image and extend its measure by zero. After the interval argument, intersect the source and target with the respective images and pull back the restrictions under the inverse maps. This also works when a whole interval model is unavailable.
~~~~

**Evidence**

~~~~text
The single positive atom is a standard measure space but cannot be Borel isomorphic to the whole interval. A zero measure has no equivalent probability. If either measure is zero, the isomorphism implies that both algebras vanish.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2108-12

## OA7-C6-2051-19

**Documented** · scope of the definition

IV, Theorem 8.13 opening, p. 271, against Definition 8.9 p. 269 and the standing hypothesis on p. 272.

*Version*  
Theory of Operator Algebras I (1979), supplied volume, visual reading · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The theorem specifies a positive Borel measure \(\mu\) where the definition of a measurable field assumed a sigma-finite Borel measure.
~~~~

**Correction or proposal**

~~~~text
Keep the sigma-finite convention of Definition 8.9, as on p. 272. The pointwise equivalence itself uses the chosen scalar sigma-algebra and no integration if those axioms are explicitly extended beyond that convention. OA 08TX already has a sigma-finite base.
~~~~

**Evidence**

~~~~text
Counting measure on the Borel subsets of the interval is positive and is not sigma-finite, since countably many finite sets have countable union.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2051-19

## OA7-C6-2028-11

**Documented** · conditional qualification of the closed-subspace argument

IV.8, proof of Theorem 8.28 p. 281, closedness of representations, compared with I.9 p. 36 after Definition 9.3.

*Version*  
Theory of Operator Algebras I (1979), supplied book · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
Closedness of \(\mathrm{Rep}(A;\mathfrak H_0)\) needs a convention on degeneracy. The earlier default convention is nondegeneracy unless confusion threatens.
~~~~

**Correction or proposal**

~~~~text
Allow all star homomorphisms in the closed ambient set. Multiplication on fixed norm balls and adjoint are strong-star continuous. If desired impose nondegeneracy as a \(G_\delta\). For countable dense vectors \(\xi_j\), require every \(\xi_j\) to be approximated to each positive rational tolerance by a finite sum of vectors \(\pi(a)\eta\). Each tolerance test is a union of open conditions and hence open. The resulting space is still Polish. The distinction was pointed out by the independent reviewer and checked against both printed passages.
~~~~

**Evidence**

~~~~text
Under the nondegenerate convention, take \(A=c_0\) and \(\mathfrak H_0=\mathbb C\). The coordinate evaluations are nondegenerate and converge pointwise in norm to the zero homomorphism, which is degenerate. This test applies even among contractions.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2028-11

## OA7-C6-2028-10

**Documented** · ambient space needs a common norm bound

IV.8, proof of Theorem 8.28 p. 281, paragraph introducing the representation space.

*Version*  
Theory of Operator Algebras I (1979), supplied book · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The space of all bounded linear maps from \(A\) into \(\mathcal L(\mathfrak H_0)\) is described as Polish for pointwise strong-star convergence.
~~~~

**Correction or proposal**

~~~~text
Restrict to contractions. On a countable dense rational complex linear subspace of \(A\), record each value in its prescribed closed norm ball, Polish for the strong-star topology by the two-coordinate argument. Linearity over the countable field and the norm bounds are closed conditions. They give a unique contractive extension, and the common bound gives convergence on all inputs by approximation. All star homomorphisms lie in this subspace.
~~~~

**Evidence**

~~~~text
For \(A=\mathbb C\), evaluation at one identifies the space with all operators on an infinite-dimensional separable \(\mathfrak H_0\). Each closed norm ball is strong-star closed by the vector norm tests. It has empty interior, since a large multiple of projection onto a unit vector perpendicular to the finitely many operator and adjoint test vectors can be added with no effect on the tests. The whole space is a countable union of these nowhere dense balls, impossible for a nonempty Polish space.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2028-10

## OA7-C6-2053-09

**Documented** · missing fibre subscript

Immediately below Proposition 7.4 p. 257, formula (2), first line.

*Version*  
Theory of Operator Algebras I (1979), supplied commercial book, IV §7 · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The displayed variables are placed in the unadorned scalar \(L^2(\Gamma,\mu)\) after identifying the tensor space with a Hilbert-valued space.
~~~~

**Correction or proposal**

~~~~text
Place \(\xi,\eta\) in \(L^2_{\mathfrak h}(\Gamma,\mu)\), as immediately above (2) and in (3).
~~~~

**Evidence**

~~~~text
On a one-point probability space with two-dimensional fibre the tensor space is two-dimensional and the scalar space one-dimensional.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2053-09

## OA7-C6-2051-13

**Documented** · tail notation

Lemma 8.12 proof, p. 271, induction hypothesis preceding the definition of the projection.

*Version*  
Theory of Operator Algebras I, supplied Springer volume, chapter IV §8 · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The zero tail starts at a variable index followed by \(+1\), with a second equality to the current last vector.
~~~~

**Correction or proposal**

~~~~text
For dimension \(d<k\) require \(\xi_j=0\) for \(d<j\le k\) in that fibre. The recursive prescription gives exactly this condition.
~~~~

**Evidence**

~~~~text
The argument needs every index beyond the dimension through the current step to vanish, so that each projected term with that index vanishes.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2051-13

## OA7-C6-2060-03

**Documented** · false for a proper range

Paragraph before Corollary 8.16, p. 273, after Definition 8.15.

*Version*  
M. Takesaki, Theory of Operator Algebras I, supplied volume, IV §8. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
For an isometry \(U\) into the constant-field integral, \(UxU^*\) is said to be diagonal exactly when \(x\) is diagonal.
~~~~

**Correction or proposal**

~~~~text
Use the intertwining relations \(UM_f=M_f^0U\) and \(M_fU^*=U^*M_f^0\) for the original and ambient scalar multipliers. They give equivalence of commutation with the two multiplier algebras under \(x\mapsto UxU^*\). In particular \(UM_fU^*=M_f^0UU^*\), the compressed multiplier. For decomposability use the measurable fields \(U(\gamma)\) and \(U(\gamma)^*\) to transport either a fibre operator or its compression. The adjoint field preserves measurable sections by testing pairings against the images of measurable sections and applying saturation. Thus the appeal to Theorem 7.10 still establishes Corollary 8.16.
~~~~

**Evidence**

~~~~text
Use a singleton of mass one, a one-dimensional fibre and the coordinate inclusion into an infinite-dimensional Hilbert space, as in Theorem 8.13. For \(x=I\) the operator \(UxU^*\) is the rank-one projection onto the first coordinate, which is not scalar.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2060-03

## OA7-C6-2053-01

**Documented** · endpoints of a net

Proposition 7.3 p. 254, proof, infimum over a finite net.

*Version*  
Theory of Operator Algebras I (1979), supplied commercial book, IV §7 · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The index reads \(1<i<n\), while the following construction uses every centre from 1 to \(n\).
~~~~

**Correction or proposal**

~~~~text
Use \(1\le i\le n\), or pad the finite net with an extra copy at either end.
~~~~

**Evidence**

~~~~text
For a compact singleton a one-point net suffices, yet the displayed infimum with that indexing has no terms. The construction can still be carried out with redundant centres.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2053-01

## OA7-C6-2053-03

**Documented** · scope of the point supremum

Proposition 7.3 p. 255, sup norm calculation, first supremum written with a set of test functionals.

*Version*  
Theory of Operator Algebras I (1979), supplied commercial book, IV §7 · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The condition on the dual variable is written inside the set, but the variable \(\gamma\) remains implicit until the following line.
~~~~

**Correction or proposal**

~~~~text
Include \(\gamma\in\Gamma\) in this supremum, as on the next line with the point masses.
~~~~

**Evidence**

~~~~text
For a scalar function taking values zero and one at two points the dual supremum at the first point alone is zero, unlike the full norm.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2053-03

## OA7-C6-2053-02

**Documented** · additional shrinking or a weaker conclusion

Proposition 7.3 pp. 254–255, last sentence about Urysohn functions and first line of p. 255.

*Version*  
Theory of Operator Algebras I (1979), supplied commercial book, IV §7 · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The functions vanish outside \(V_i\). The next line uses containment of their closed supports in \(V_i\).
~~~~

**Correction or proposal**

~~~~text
Choose an intermediate open set with closure inside \(V_i\) and containing the compact \(U_i\), then require vanishing off it. Alternatively use only that a nonzero summand occurs in \(V_i\), which suffices for the estimate. OA 017D gives the support inclusion directly.
~~~~

**Evidence**

~~~~text
On \([0,1]\), take \(f(t)=t\), centre zero and radius one. The function \(h(t)=\min(1,2-2t)\) equals one on the half-radius closed set and vanishes at one. Its closed support still contains one. Dividing by a positive continuous sum leaves its support unchanged.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2053-02

## OA7-C6-2053-04

**Documented** · gap for p greater than one, even for a norm-convergent sequence

Proposition 7.4 p. 256, first implication following the sum of integrals.

*Version*  
Theory of Operator Algebras I (1979), supplied commercial book, IV §7 · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
After selecting an approximating sequence whose increments have summable pth powers of their norms, pointwise convergence off a locally null set is inferred from pointwise p-summability.
~~~~

**Correction or proposal**

~~~~text
Choose a faster subsequence with \(\sum_n\|f_{n+1}-f_n\|_p<\infty\). On each compact set, Minkowski bounds the norms of the finite sums of pointwise increment norms by this same sum. Monotone convergence of their pth powers gives an almost everywhere finite majorant on each compact. The vector series converges absolutely off the locally null divergence set, and OA 015Z gives local measurability after setting its limit to zero there.
~~~~

**Evidence**

~~~~text
Fix \(p>1\). On Cantor space with fair coin probability, at stage \(m\ge1\) visit each of the \(2^m\) clopen cylinders of length \(m\) in turn. On each, ramp its indicator from zero to full height and back to zero in \(2^m\) equal steps each way. All terms are continuous and the stage norms are at most \(2^{-m/p}\), so the concatenation tends to zero in \(L^p\). At every point the pth powers of successive increments sum to \(2\cdot 2^{-m(p-1)}\) per stage, summable over stages. Yet each point sees zero and one at every stage.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2053-04

## OA7-C6-2053-05

**Documented** · tail estimate for p greater than one

Proposition 7.4 p. 256, second chain of displays, first bound and left side.

*Version*  
Theory of Operator Algebras I (1979), supplied commercial book, IV §7 · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The pth power of the tail norm is bounded by the sum of the pth powers of the increments. The left side also writes \(f(\gamma)\) in a norm of functions.
~~~~

**Correction or proposal**

~~~~text
Use the same faster subsequence and \(\|f-f_n\|_p\le\sum_{k\ge n}\|f_{k+1}-f_k\|_p\), by finite Minkowski followed by monotone convergence of the pointwise scalar bounds on each compact and a supremum over compacts. The right side tends to zero.
~~~~

**Evidence**

~~~~text
On a one-point probability space take the sequence starting at zero, then one and then constantly two. At index zero the proposed bound is \(2^p\le 2\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2053-05

## OA7-C6-2053-07

**Documented** · zero denominator and compact support

Proposition 7.4 p. 257, choice of the neighborhood and extensions before the last display.

*Version*  
Theory of Operator Algebras I (1979), supplied commercial book, IV §7 · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The mass tolerance is \(\varepsilon/M\), followed by continuous extensions vanishing outside the chosen open set. Compact support is used in the conclusion.
~~~~

**Correction or proposal**

~~~~text
Replace the denominator by \(1+M\), and intersect the open neighborhood with a relatively compact open neighborhood of the compact set. Extend continuously on its compact closure with the same norm bound and cut off by a continuous bump equal to one on the compact set. The extension by zero of the product has compact support. For complex values radial projection to the original closed disk preserves the bound.
~~~~

**Evidence**

~~~~text
All the vectors in the approximant may be zero. Also, on the line with a finite Radon measure a continuous extension vanishing off the entire line need not have compact support.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2053-07

## OA7-C6-2053-08

**Documented** · power of the mass

Proposition 7.4 p. 257, last two estimates.

*Version*  
Theory of Operator Algebras I (1979), supplied commercial book, IV §7 · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The integral over \(K\) of a pth power with pointwise error below \(\varepsilon\) contributes \(\varepsilon^p\mu(K)^p\) to the first upper bound.
~~~~

**Correction or proposal**

~~~~text
Use \(\varepsilon^p\mu(K)\) in both estimates. The corrected total still tends to zero for each fixed compact set.
~~~~

**Evidence**

~~~~text
Take the whole space a singleton of mass \(1/4\), \(p=2\), and constant approximation error \(3\varepsilon/4\), with no contribution outside. The pth power error is \(9\varepsilon^2/64\), larger than \(\varepsilon^2/16\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2053-08

## OA7-C6-2053-06

**Documented** · choice of the piece

Proposition 7.4 p. 257, opening definition of the pasted function.

*Version*  
Theory of Operator Algebras I (1979), supplied commercial book, IV §7 · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The value on a finite union is given as \(f_{n,j}(\gamma)\) while the union binds the index \(n\).
~~~~

**Correction or proposal**

~~~~text
Use \(f_j|_{K_n}=f_{n,j}\) for each \(n\le j\) and zero elsewhere. The compact sets are disjoint. On their finite union the pieces are relatively clopen, and the total pth power error there is at most \(j2^{-j}\).
~~~~

**Evidence**

~~~~text
The approximant \(f_{n,j}\) is defined on \(K_n\), so for two distinct nonempty pieces one must know which domain contains the argument.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2053-06

## OA7-C6-2128-07

**Documented** · independence and linearity of the defining sum

Theorem 1.8, p. 64, (14)–(15).

*Version*  
M. Takesaki, Theory of Operator Algebras I (1979), supplied volume I, II §1. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
Formula (14) uses a chosen vector-functional expansion of \(\omega\). The bound (15) for a norm-attaining expansion does not itself prove that this defines a linear function independently of the presentation.
~~~~

**Correction or proposal**

~~~~text
Use this limit first. It depends only on \(\omega\), is linear as a pointwise limit and permits the norm estimate from (10).
~~~~

**Evidence**

~~~~text
The sum evaluated at \(x\) is the limit of \(\omega(xP_F)\) for projections onto increasing finite subsets of an orthonormal basis. Indeed \(xP_F\) is compact and tends strongly to \(x\). Each vector coefficient converges and the sum of the tails is bounded uniformly by \(\|x\|\) times the tail sum of the absolute coefficients for unit vectors.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2128-07

## OA7-C6-2053-15

**Documented** · extension of the phases

Theorem 7.10, p. 259, final equality of the polar-decomposition estimate.

*Version*  
Theory of Operator Algebras I (1979), supplied commercial book, IV §7 · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The last step replaces \(\|\pi(uv^*)x\|\) by \(\|x\|\) with equality.
~~~~

**Correction or proposal**

~~~~text
Use the upper bound by \(\|x\|\), sufficient here by contractivity. Equality also follows if both phases are chosen unimodular everywhere by extending with value one on the zero sets.
~~~~

**Evidence**

~~~~text
With polar partial isometries set to zero at zeros, take the two-point counting space, \(f=g=\mathbf 1_{\{1\}}\), and \(x\) multiplication by \(\mathbf 1_{\{2\}}\). Then \(\|fg\|_1=1\), \(\pi(uv^*)x=0\) and \(\|x\|=1\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2053-15

## OA7-C6-2053-14

**Documented** · complex conjugation

Theorem 7.10, p. 259, first display following the definition of the compact set K in the proof. Compare p. 260, top two matrix element identities.

*Version*  
Theory of Operator Algebras I (1979), supplied commercial book, IV §7 · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The multiplication argument of \(\pi\) is \(fg\) when a factor from the second slot is moved to the first.
~~~~

**Correction or proposal**

~~~~text
Use \(\pi(f\bar g)\). The next calculation already uses \(v^*u\) and the corresponding integrals on p. 260 conjugate \(g\).
~~~~

**Evidence**

~~~~text
On a singleton of mass one take the identity operator, unit scalar vectors, \(f=1\) and \(g=i\). The left side equals \(-i\) with the linear first slot, the right side \(i\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2053-14

## OA7-C6-2051-14

**Documented** · scope of the equivalence

Theorem 8.13, pp. 271–272, maximality and image tests.

*Version*  
Theory of Operator Algebras I, supplied Springer volume, chapter IV §8 · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The isometries have a measurable range field. The statement must relate the section space to those isometries.
~~~~

**Correction or proposal**

~~~~text
Read the displayed description of the section family as part of the condition for a given measurable structure. The implication from that structure uses its own measurable frame. Conversely a range field with isometries induces the indicated pullback structure.
~~~~

**Evidence**

~~~~text
On a constant scalar fibre over the interval, a sign function on a nonmeasurable set times the fixed embedding has constant range. It takes the measurable constant unit section to a nonmeasurable vector field.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2051-14

## OA7-C6-2063-03

**Documented** · self-adjoint generating family implicit

Theorem 8.18 p. 274, deduction of fibrewise commutation with the generated algebra after the sets of exceptions are united.

*Version*  
M. Takesaki, Theory of Operator Algebras I, supplied volume, IV §8. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The argument tests commutation on a generating sequence without explicitly including adjoints.
~~~~

**Correction or proposal**

~~~~text
Adjoin all adjoints to the sequence before truncation. Their section images are measurable by the pairing identity and saturation. There are still only countably many tests. Outside their common null set one recovers commutation with every generator and its adjoint by choosing a large enough cutoff. It extends to their unital star algebra and then to its weak operator closure by separate continuity. The theorem is unaffected.
~~~~

**Evidence**

~~~~text
On \(\mathbb C^2\), \(y=E_{12}\) commutes with \(x=E_{12}\), yet \(yx^*=E_{11}\ne E_{22}=x^*y\). Commutation with a set alone need not extend to its generated von Neumann algebra.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2063-03

## OA7-C6-2015-01

**Documented** · implicit scope of continuity from below

Theorem A.13 p. 382, limit in the choice of the next compact restriction.

*Version*  
Theory of Operator Algebras I (1979), supplied PDF · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The proof appeals to monotone continuity for an outer measure. This is valid for the induced outer measure specified earlier in the proof.
~~~~

**Correction or proposal**

~~~~text
Use the Borel-induced outer measure of the given finite measure. On an increasing sequence replace each exact hull by the intersection of it and its successors, then use continuity of the measure on these increasing Borel hulls. This is OA 00ZE and leaves A.13 unchanged.
~~~~

**Evidence**

~~~~text
On the positive integers set the outer measure to zero on the empty set, one on nonempty finite sets and two on infinite sets. Countable subadditivity follows because every cover of an infinite set uses an infinite set or infinitely many nonempty sets. Finite initial segments have masses one but their union has mass two.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2015-01

## OA7-C6-1977-02

**Documented** · proof gap

Theorem A.15, pp. 383–384, parenthetical closure variant

*Version*  
Theory of Operator Algebras I, 1979 · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The least closed-cell hits for a class \(H\) give nested \(H\cap S_k\).
~~~~

**Correction or proposal**

~~~~text
Open sets in a metric space are countable unions of closed sets. Saturation preserves unions, so the open-cell argument proves the theorem under either hypothesis.
~~~~

**Evidence**

~~~~text
In \([0,1]\) take the only nonsingleton class \(\{0,1\}\). The first cell \((0,1/4)\) selects \(0\) through closure, but none of its children can do so. The next cell \((3/4,1]\) has a first child \((7/8,1]\), selecting \(1\) instead.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1977-02

## OA7-C6-2074-07

**Documented** · unbound projection sequence

V §2 Exercise 3 p. 333, comparison of (i) with (ii)–(iv) and the hint.

*Version*  
Theory of Operator Algebras I (1979), supplied page images. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The projections given are \(e_n\), but the domain and graph tests refer to \(p_n\).
~~~~

**Correction or proposal**

~~~~text
Use \(p_n=e_n\) throughout, including the matrix amplification.
~~~~

**Evidence**

~~~~text
If unrelated sequences were allowed, take \(e_n=1,p_n=0\) on the scalar Hilbert space. The domain and equality checks then hold for \(S=0,T=1\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2074-07

## OA7-C6-2074-08

**Documented** · implicit second range restriction

V §2 Exercise 3 p. 333, last sentence of the hint, read with Exercise 2(b) p. 332.

*Version*  
Theory of Operator Algebras I (1979), supplied page images. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The direct graph cut by \(P_n=p_n\otimes1\) needs an additional step before Exercise 2(b) can be used.
~~~~

**Correction or proposal**

~~~~text
Write \(g_S,g_T\) for the graph projections and \(d_n=\tau(1-p_n)\). Put \(W_n=g_S\wedge P_n\). Then \(g_S-W_n\) has amplified trace at most \(2d_n\) by polar decomposition of \((1-P_n)g_S\). On the closed range of \(W_n\), the map \((\xi,S\xi)\mapsto T\xi\) is everywhere defined by (iii) and bounded by the closed graph theorem. It intertwines commutant unitaries by affiliation. Postcompose with \(1-p_n\). The resulting row operator, extended by zero on the orthogonal complement, has entries in the algebra, so its initial support has trace at most \(d_n\). Its kernel within \(W_n\) lies in the common graph by (iv). Hence \(g_S-(g_S\wedge g_T)\) has trace at most \(3d_n\) for every \(n\), forcing it to vanish. Reverse the roles using (ii). This gives equality directly.
~~~~

**Evidence**

~~~~text
For one cut on the plane, let \(p\) project onto the first coordinate, let \(S=0\), and let \(T\) send the first basis vector to the second and kill the second. The local conditions (ii)–(iv) hold for this cut. The graph intersections with \(p\oplus p\) are a line for \(S\) and zero for \(T\). This tests a proposed single-cut inference, not the full sequence statement.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2074-08

## OA7-C6-2074-06

**Documented** · scope of the subalgebra convention

V §2 Proposition 2.36 p. 332. Compare II §3 Definition 3.2 p. 72.

*Version*  
Theory of Operator Algebras I (1979), supplied page images. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
Trace preservation and the net increasing to the identity require the von Neumann subalgebra to act with the same identity.
~~~~

**Correction or proposal**

~~~~text
Retain the shared identity, as for the event subalgebra of a probability space. The example does not challenge Takesaki’s result in its convention.
~~~~

**Evidence**

~~~~text
This holds under the bicommutant convention on the same Hilbert space. If a corner is allowed instead, in \(\mathbb C^2\) with the sum trace, the only trace-preserving map into the first-coordinate corner is \((z,w)\mapsto(z+w,0)\), of norm two.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2074-06

## OA7-C6-1978-04

**Documented** · compressed inference

p. 376, proof of Theorem A.1, necessity

*Version*  
Theory of Operator Algebras I, 1979 · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The argument infers a singleton intersection from decreasing open traces \(U_n\cap Y\) with shrinking diameters.
~~~~

**Correction or proposal**

~~~~text
Use the local base mentioned in the next sentence. Choose \(y_n\in U_n\cap Y\). It is Cauchy in the compatible complete metric of \(Y\) and tends to \(x\) in the ambient space. Uniqueness puts \(x\) in \(Y\), and shrinking diameters give the singleton. A.1 stands.
~~~~

**Evidence**

~~~~text
The nested nonempty open intervals \((0,1/n)\) have shrinking diameter in the complete real line but empty intersection. The fact that the actual \(U_n\) are neighbourhoods of a point \(x\in\overline Y\) is essential.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1978-04

## OA7-C6-1978-05

**Documented** · boundary convention

p. 376, proof of Theorem A.1, sufficiency, definition of the coordinates

*Version*  
Theory of Operator Algebras I, 1979 · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The coordinates \(f_n(x)=1/d(x,G_n^c)>0\) are defined for all \(n\).
~~~~

**Correction or proposal**

~~~~text
Assign \(f_n=1\) for these indices. Constant coordinates contribute zero to the metric. No change to the theorem.
~~~~

**Evidence**

~~~~text
If \(G_n=X\) the complement is empty. Even using \(d(x,\varnothing)=+\infty\) yields zero rather than strict positivity.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1978-05

## OA7-C6-1979-01

**Documented** · missing hypothesis

pp. 381--382, last paragraph before Corollary A.12 and the corollary

*Version*  
Theory of Operator Algebras I, 1979 · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
Every separating family of Borel sets of a Souslin--Borel space generates its Borel structure.
~~~~

**Correction or proposal**

~~~~text
Require the family to be countable, or to contain a countable separating subfamily. The proof preceding A.12 uses a countable code. The binary injection on p. 381 is valid without the Souslin hypothesis.
~~~~

**Evidence**

~~~~text
On the standard Borel interval \([0,1]\), all singletons separate points. The algebra they generate under complementation and countable unions is exactly the countable or co-countable sets, omitting the Borel interval \([0,1/2]\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1979-01

## OA7-C6-2060-01

**Editorial** · agreement

After (4′), p. 272, before Definition 8.14.

*Version*  
M. Takesaki, Theory of Operator Algebras I, supplied volume, IV §8. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The sentence on completeness uses “arguments shows”.
~~~~

**Correction or proposal**

~~~~text
Read “arguments show”.
~~~~

**Evidence**

~~~~text
The subject is plural.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2060-01

## OA7-C6-2065-13

**Editorial** · repeated word

IV §7, Proposition 7.2 p. 254, compact subsets immediately following the first display.

*Version*  
Theory of Operator Algebras I (1979), original page image supplied. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The words “such that” at the line end are followed by “that” on the next line.
~~~~

**Correction or proposal**

~~~~text
Delete the second “that”. The summable estimate is unchanged.
~~~~

**Evidence**

~~~~text
Both occurrences introduce the same measure bound on the discarded set. Verified by enlargement of printed p. 254.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2065-13
