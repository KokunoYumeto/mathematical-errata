# Theory of Operator Algebras I

Masamichi Takesaki

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 rejected · 24 reported

## OA-S20

**Reported** · Source reading

A fixed product cannot parametrize every Polish space bijectively · p. 379

*Version*  
1979

**Reading or claim**

~~~~text
A fixed product cannot parametrize every Polish space bijectively
~~~~

**Evidence**

~~~~text
Takesaki (1979), Appendix, Lemma A.5, p. 379. The lemma claims a continuous bijection from a product of discrete factors, each either the positive integers or a finite initial segment, onto every Lusin space, hence onto every Polish space. The restriction to a fixed product is false.

Let X be the disjoint topological union of Cantor space 2^N and one isolated point p. This is a Polish space and is uncountable. A product P of the allowed factors is countable if only finitely many factors contain more than one point. If infinitely many factors contain more than one point, P has no isolated point: every basic open set fixes only finitely many coordinates, leaving a nontrivial unfixed coordinate.

Suppose a continuous bijection φ:P→X existed. Uncountability of X forces the second alternative. But φ^{-1}({p}) would be an open singleton, since {p} is open in X and φ is bijective. This contradicts the absence of isolated points in P.

The partition construction must permit its available successors to depend on the previously chosen coordinates; a closed tree domain in N^N permits that dependence, while an unrestricted product of fixed factors does not. This counterexample concerns the printed parametrization, not the valid descriptive-set-theoretic results subsequently proved using suitable parametrizations. No accepted row at this audit stage cites Lemma A.5 as its justification.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S20 · [Original passage or record](https://doi.org/10.1007/978-1-4612-6188-9)

## OA-S21

**Reported** · Source reading

A separating family of Borel sets need not generate without countability · p. 382

*Version*  
1979

**Reading or claim**

~~~~text
A separating family of Borel sets need not generate without countability
~~~~

**Evidence**

~~~~text
Takesaki (1979), Appendix, Corollary A.12, p. 382. The corollary omits the countability assumption present in that argument.

On X=[0,1], the family of all singleton subsets is a separating family of Borel sets. The sigma-algebra it generates consists exactly of the countable and co-countable subsets: this collection is itself a sigma-algebra containing the singletons, and every countable set is a countable union of singletons. It does not contain [0,1/2], although that interval is Borel. Hence the unrestricted printed assertion is false.

The valid assertion is the one established immediately above the corollary: a countable separating family of Borel sets in a Souslin–Borel space generates its Borel structure. The audit retains this hypothesis. No accepted row at this stage cites the unqualified corollary.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S21 · [Original passage or record](https://doi.org/10.1007/978-1-4612-6188-9)

## OA-S09

**Reported** · Source reading

A single outer contour does not define the general holomorphic calculus · p. 9

*Version*  
1979

**Reading or claim**

~~~~text
A single outer contour does not define the general holomorphic calculus
~~~~

**Evidence**

~~~~text
Takesaki (1979), I, I.2, construction on p. 9 and the contour arguments on pp. 10–11. This is a defect in the printed contour prescription, not in the standard holomorphic functional calculus theorem.

The construction asks for one simple closed curve in the function's domain enclosing the spectrum. That condition is insufficient when the domain has a hole. In \(A=C(\mathbb T)\), take \(u(z)=z\), \(f(\lambda)=1/\lambda\), and the domain \(1/2<|\lambda|<2\). For a positively oriented circle \(|\lambda|=R\), \(1<R<2\), the uniformly convergent resolvent series gives
\[
\frac{1}{2\pi i}\int_{|\lambda|=R}\frac1\lambda(\lambda-u)^{-1}\,d\lambda
=\sum_{n\geq0}u^n\frac{1}{2\pi i}\int_{|\lambda|=R}\lambda^{-n-2}\,d\lambda=0.
\]
But a unital homomorphism extending polynomial evaluation must send \(1/\lambda\) to \(u^{-1}\ne0\). Use an admissible contour cycle with winding number1 near the spectrum and0 outside the holomorphy domain. Here an outer circle minus an inner circle \(|\lambda|=r\), \(1/2<r<1\), gives \(u^{-1}\). The source's spectral mapping and composition conclusions are the standard valid theorems when formulated with that calculus. The principal-logarithm arguments use holomorphic functional calculus and do not adopt the defective single-contour prescription.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S09 · [Original passage or record](https://doi.org/10.1007/978-1-4612-6188-9)

## OA-S50

**Reported** · Source reading

An uncountable probability product can have one-dimensional L² · printed page 79

*Version*  
1979

**Reading or claim**

~~~~text
An uncountable probability product can have one-dimensional L²
~~~~

**Evidence**

~~~~text
Takesaki I, Chapter II §3, Exercise 3, printed page 79

The statement that the product Hilbert space is nonseparable requires a hypothesis on the factors. For any uncountable index set, take every factor to have one point of probability one. The product is a one-point probability space and its Hilbert space is one-dimensional. This also tests the cyclic and separating assertions, which hold as printed. For any probability space, bounded measurable functions are dense in L² by truncation, and a multiplication operator that kills the constant one is zero.

One sufficient repair asks that uncountably many coordinate spaces have a measurable event of probability strictly between zero and one. For each such coordinate, subtract the event probability from its indicator and normalize in L². Each resulting function, pulled back to the product, has norm one and mean zero. Products of functions from different coordinates integrate to the product of their integrals. Thus the chosen vectors form an uncountable orthonormal family. This is a sufficient repair and makes no separability assumption on the other factors.

The exercise states only that the index set is uncountable.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S50 · [Original passage or record](https://doi.org/10.1007/978-1-4612-6188-9)

## OA-S95

**Reported** · Source reading

Closed supports of normalized Urysohn functions · pp. 254–255

*Version*  
1979

**Reading or claim**

~~~~text
Closed supports of normalized Urysohn functions
~~~~

**Evidence**

~~~~text
Takesaki I, IV §7, Proposition 7.3, pp. 254–255. The conditions imposed on the continuous coefficients only ensure that their nonzero sets lie in the designated opens. Normalizing by a strictly positive sum preserves their closed supports, which may meet the boundaries of those opens. For an example with exactly the printed choice of sets, take Γ=[−1,1], f(t)=t, tolerance 1 and centers −1,−1/2,0,1/2,1. For each center a put hₐ(t)=max(0,min(1,2(1−|t−a|))). It is one where |t−a|≤1/2 and zero when |t−a|≥1. The normalized coefficient for a=0 has support [−1,1], whereas its designated open set is (−1,1). Every point is strictly within 1/2 of some center, as required. The approximation bound remains valid since only positive coefficients contribute. To obtain the stated support inclusion directly, require zero already when the distance reaches three quarters of the tolerance. This bounds each support by a closed set inside its designated open set.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S95 · [Original passage or record](https://doi.org/10.1007/978-1-4612-6188-9)

## OA-S36

**Reported** · Source reading

Closure replacement breaks the selector proof's nestedness

*Version*  
1979

**Reading or claim**

~~~~text
Closure replacement breaks the selector proof's nestedness
~~~~

**Evidence**

~~~~text
Takesaki (1979), TheoremA.15, pp383–384. The open-tree proof is valid. Its parenthetical version replacing every chosen open set by its closure does not preserve the asserted nesting of the selected class pieces.

 On \([-1,1]\), use the equivalence classes \(\{x,-x\}\), the first parents \((0,1/4)\) and \((-3/8,-1/8)\), and the complete child families given in that row. For \(H=\{1/4,-1/4\}\), the first-level closure choice keeps only \(1/4\). Every child closure in the first branch misses \(H\), while the first closure in the second branch is \([-5/16,-3/16]\); the next level therefore keeps only \(-1/4\). The two selected pieces are disjoint, so the final intersection misses this class. All original interval families and arithmetic are retained in the accepted proof.

The theorem's closed-saturation alternative remains true: each metric open set is a countable union of closed sets, and saturation commutes with unions. First deduce Borel open saturations and then use the valid open-tree proof. The accepted complete-class theorem also makes explicit that completeness is needed only within each class for the specified metric.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S36 · [Original passage or record](https://doi.org/10.1007/978-1-4612-6188-9)

## OA-S82

**Reported** · Source reading

Compact-set measure in the Lᵖ approximation estimate · p. 257

*Version*  
1979

**Reading or claim**

~~~~text
Compact-set measure in the Lᵖ approximation estimate
~~~~

**Evidence**

~~~~text
Takesaki I, IV §7, Proposition 7.4, compact approximation estimate on p. 257

The displayed split integral is the p-th power of the Lᵖ error. A uniform error at most ε on K contributes at most εᵖμ(K), including when μ(K)<1. The printed εᵖμ(K)ᵖ bound can then be too small. On a one-point space with mass 1/4 take p=2, f=3ε/4, approximant zero and U=K (a zero tensor can be represented by a zero scalar coefficient and a nonzero vector so the auxiliary M is positive). The integral of the squared error is 9ε²/64, exceeding ε²/16. With the fixed bound and the independently controlled exterior contribution the approximation still tends to zero. On the same page the displayed unions of the first j compact pieces are finite, as confirmed in the page image. Their piecewise approximants are continuous on that finite union. This is a second issue in the proof of Proposition 7.4, distinct from the successive-differences error on p. 256.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S82 · [Original passage or record](https://doi.org/10.1007/978-1-4612-6188-9)

## OA-S111

**Reported** · Source reading

Continuity of the endpoints of Hahn–Banach extension intervals · p. 266

*Version*  
1979

**Reading or claim**

~~~~text
Continuity of the endpoints of Hahn–Banach extension intervals
~~~~

**Evidence**

~~~~text
Takesaki I, IV.§8, proof of Theorem 8.2, p. 266. The finite-dimensional lower extension endpoint is convex and the upper endpoint is concave. They are continuous on the relative interior of their common effective domain, the closed dual unit ball. Continuity can fail at its boundary. Let K in ℝ³ be the convex hull of the horizontal unit circle at height zero and the two vertical segments {(±1,0,z):|z|≤1}. This is a compact symmetric convex body with interior containing 0. Its support function is a norm on the primal space, with dual unit ball K. Extending a functional (a,b) on the first two coordinate axes to the third amounts to choosing z with (a,b,z) in K. At (1,0) the fibre is [−1,1]. At (cos θ,sin θ), 0<θ<π/2, the planar supporting functional with this normal exposes only the single point of the horizontal circle. The fibre is {0}. Both endpoint functions jump as θ tends to zero. Khovanskii gives the corresponding one-sided lifted-disk example in §6, Example 2, p. 422. [Author’s article](https://www.math.toronto.edu/askold/MatZam2012-3English.pdf).

For density of the selections, first replace a target g of norm at most one by sg for 0<s<1. Its restrictions to all finite stages lie in the relative interiors of their unit balls. Approximate using the two continuous endpoints at each stage, and let s tend to one in the finitely many prescribed weak-star tests. In Effros’s 1965 paper, §2, p. 1156 expressly restricts the continuity to the interior. On p. 1157 restrict g to norm strictly below one in the approximation step and use the preceding interior-density observation for boundary points. The selector theorem stands and the lower endpoint sign is correct as explained in the withdrawal of S59. [Publisher, pp. 1155–1158](https://msp.org/pjm/1965/15-4/pjm-v15-n4-p07-s.pdf).
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S111 · [Original passage or record](https://doi.org/10.1007/978-1-4612-6188-9)

## OA-S22

**Reported** · Source reading

Coordinates of a selector must be chosen successively · p. 384

*Version*  
1979

**Reading or claim**

~~~~text
Coordinates of a selector must be chosen successively
~~~~

**Evidence**

~~~~text
Takesaki (1979), Appendix, the proof of Theorem A.16, p. 384. The proof claims that the coordinatewise minima of an arbitrary nonempty closed subset of N^N form an element of that subset. They need not.

For example, consider the two-point closed set
\[
A=\{(1,2,1,1,\ldots),(2,1,1,1,\ldots)\}.
\]
The minimum in every coordinate is 1, but (1,1,1,…) does not belong to A. Thus the printed coordinate choice does not construct its asserted lexicographically least member.

The valid construction chooses the coordinates successively. After choosing n_1,…,n_{k-1}, take n_k to be the least integer whose corresponding prefix cylinder still meets A. Each stage is possible because the preceding prefix was chosen with this property. For every k choose a point of A with the selected first k coordinates. These points converge in the product topology to the selected sequence, which belongs to A because A is closed. At the first coordinate where another element differs, its value cannot be smaller, so the sequence is lexicographically least.

This repairs the selection step; it does not refute the measurable-section theorem. Its later measurability argument still requires its stated hypotheses and its own source justification. No accepted row at this stage relies on the defective independent-minima step.

Additional cylinder correction, 6 December 2026. The same page has an additional error in its description of a prefix cylinder as a lexicographic interval. If ℓ is the least possible sequence with prefix (n₁,…,nₖ), and u the lower endpoint for the next prefix (n₁,…,nₖ+1), the cylinder is given by ℓ≤m<u. The printed lower inequality is reversed. For any sequence m with the given prefix whose tail is lexicographically greater than the least tail, ℓ<m<u; the printed test excludes m. When zero is only a formal endpoint, the two inequalities still describe the cylinder after intersection with Baire space.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S22 · [Original passage or record](https://doi.org/10.1007/978-1-4612-6188-9)

## OA-S81

**Reported** · Source reading

Disjoint spectral shells in the compact singular expansion · pp. 60–61

*Version*  
1979

**Reading or claim**

~~~~text
Disjoint spectral shells in the compact singular expansion
~~~~

**Evidence**

~~~~text
Takesaki I, II.§1 Proposition 1.4, pp. 60–61. I compared the PDF pages directly. Two small steps in the proof of compact spectral expansion need precision.

The proof diagonalizes x on each eₙH, where eₙ is the spectral projection of {|λ|≥1/n}, then says the systems indexed by all n,k can be rearranged as one normalized orthogonal system. Independent eigenbases of overlapping nested subspaces cannot in general be rearranged that way. Even for rank-one projection P on ℓ², all eₙ=P, hence the procedure would repeat a unit vector on the same one-dimensional line at every level. No enumeration of these copies is orthogonal; summing their eigenvalue-one contributions also fails. Repair by diagonalizing the disjoint reducing differences (eₙ−eₙ₋₁)H, e₀=0. Each finite-dimensional shell gives a normalized eigenbasis. Their union is orthonormal and the omitted operator norm is ≤1/n. Equivalently, choose compatible eigenbases inductively and retain only new vectors at each step.

At the end on p. 61, x=u|x| gives ηₙ=uξₙ. This is normalized for eigenvectors of |x| with strictly positive eigenvalue. For a finite-rank x, a zero-eigenvalue auxiliary vector in the kernel of |x| is sent to zero, hence does not give a normalized ηₙ. Keep only the finitely many nonzero singular terms, or, if two infinite normalized systems are intended, complete the left and right systems independently inside the orthogonal complements of their supports and give the additional terms coefficient zero. The theorem's nonnegative-coefficient version then holds for finite rank and for x=0 on an infinite-dimensional H. The text's later αₙ≥0 supports this convention.

Source: Takesaki I PDF pages with printed numbers 60–61.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S81 · [Original passage or record](https://doi.org/10.1007/978-1-4612-6188-9)

## OA-S01

**Reported** · Source reading

Fredholm nullity is not locally constant · p. 56

*Version*  
1979

**Reading or claim**

~~~~text
Fredholm nullity is not locally constant
~~~~

**Evidence**

~~~~text
Takesaki (1979), Volume I, Chapter I, exercise 1(f), p. 56. 

On an infinite-dimensional Hilbert space with an orthonormal sequence, use the norm-continuous family

\[
T_t=\operatorname{diag}(t,1,1,\ldots).
\]

Every member is Fredholm. For nonzero \(t\), both nullity and cokernel dimension are zero. At \(t=0\), both equal one. The index therefore remains zero, but the nullity jumps. The polar partial isometry also fails to be norm-continuous at zero: on the first coordinate its value is \(\operatorname{sgn}(t)\) for real nonzero \(t\), and zero at \(t=0\). Thus continuity of nullity, and the proposed continuity of polar phases used to support it, are false. Local constancy of the Fredholm index is unaffected.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S01 · [Original passage or record](https://doi.org/10.1007/978-1-4612-6188-9)

## OA-S56

**Reported** · Source reading

I §3, p. 16, exercise (c) and (e)

*Version*  
1979

**Reading or claim**

~~~~text
Character parameters in the Wiener algebra
~~~~

**Evidence**

~~~~text
In the exercise after I.§3, p. 16, (c) and (e), the character parameter t belongs to ℝ/ℤ. The evaluation characters at the real numbers 0 and 1 coincide on every allowed periodic function. The interval [0,1] as named in (e) therefore does not parametrize distinct characters with the asserted topology. Identifying its endpoints gives the circle, or use t∈[0,1) as unique set-theoretic representatives and give it the quotient-circle topology. In (c) t is a parameter of the character, not already an element of the character space as printed there. The unitary coordinate distinguishes every pair of distinct circle parameters.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S56 · [Original passage or record](https://doi.org/10.1007/978-1-4612-6188-9)

## OA-S67

**Reported** · Source reading

III §4, Theorem 4.2(ii), uniqueness of the Jordan decomposition

*Version*  
1979

**Reading or claim**

~~~~text
The support projections of the two Jordan parts
~~~~

**Evidence**

~~~~text
Immediately before the last two displayed equations of the uniqueness proof, the printed supports are equated in one chain. They must be equated in pairs: the positive support of the first decomposition equals the positive support of the second, and the two negative supports agree. Indeed the preceding argument gives equality of the differences of the respective orthogonal pairs of support projections. Taking the positive and negative spectral parts of this common self-adjoint operator gives equality component by component. For an explicit test take the two coordinate states on the algebra of functions on a two-point set. The positive and negative supports of their difference are the distinct nonzero coordinate projections. The displayed conclusion identifying the two positive and the two negative functionals is correct.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S67 · [Original passage or record](https://doi.org/10.1007/978-1-4612-6188-9)

## OA-S121

**Reported** · Source reading

Lemma 8.22, pp. 275–276

*Version*  
1979

**Reading or claim**

~~~~text
Countable or null standard bases in Takesaki I, Lemma 8.22
~~~~

**Evidence**

~~~~text
The first paragraph of the proof on printed p. 275 reduces both standard σ-finite bases to the entire interval [0,1], then replaces their measures by equivalent probabilities. A singleton standard Borel space is not Borel isomorphic to the interval, and a zero measure has no equivalent probability. Both omissions concern the proof; the spatial isomorphism assertion of the lemma is valid as stated.

Embed each standard Borel space Borel isomorphically onto a Borel subset of [0,1]. This includes countable or empty spaces. Push the measure to that subset and extend by zero outside it. Restriction/extension gives exactly the original L∞ quotient up to canonical isomorphism. If one measure vanishes, its algebra is zero, so the isomorphism forces the other measure to vanish as well. Take the two entire bases as the discarded Borel null sets. Otherwise both measures are nonzero, hence their σ-finite class admits a reweighting to a probability measure. Apply the interval proof. Restrict the resulting Borel isomorphism to the intersection of its conull domain with the image of the second base and with the inverse image of the first base. Both discarded complements are null by the two-way measure-class equivalence, and the restricted range remains Borel and conull in the first base. Transport back along the embeddings. This also deals with a countable source and an uncountable target carrying a countably supported measure.

Volume I, pp. 275–276, Lemma 8.22 and its proof. The initial reduction affects the zero/atomic cases only and leaves all positive-measure applications valid.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S121 · [Original passage or record](https://doi.org/10.1007/978-1-4612-6188-9)

## OA-S83

**Reported** · Source reading

Measurability of the pointwise norm of an operator field · p. 258

*Version*  
1979

**Reading or claim**

~~~~text
Measurability of the pointwise norm of an operator field
~~~~

**Evidence**

~~~~text
Takesaki I, IV.§7, following Corollary 7.8, p. 258. A bounded measurable operator field in the sense of Definition 7.7 can have a nonmeasurable operator norm in a nonseparable fibre. The middle integral in the display following Corollary 7.8 can therefore be undefined. On [0,1] with completed Lebesgue measure, take a non-Lebesgue-measurable A, H=ℓ²([0,1]), and x(t)=1_A(t)p_t, where p_t projects onto ℂe_t. For each fixed vector v the actions x(t)v and x(t)*v vanish except on its countable support, so both are norm-Lusin measurable. Yet ‖x(t)‖=1_A(t). For a constant unit section the middle integrand is exactly 1_A. The first integrand is measurable by Lemma 7.5. With M=sup_t‖x(t)‖, pointwise domination by M²‖ξ(t)‖² gives the needed integrated estimate directly. The bounded decomposable operator, the L² bound and Definition 7.9 survive. In a separable fibre the norm is a countable measurable supremum and the original intermediate integral is legitimate. The construction adapts the projection field of Remark 7.11, p. 260.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S83 · [Original passage or record](https://doi.org/10.1007/978-1-4612-6188-9)

## OA-S51

**Reported** · Source reading

Neumann terms, resolvent scaling and exterior Laurent coefficients · p. 5

*Version*  
1979

**Reading or claim**

~~~~text
Neumann terms, resolvent scaling and exterior Laurent coefficients
~~~~

**Evidence**

~~~~text
Takesaki I, I.§1 Proposition 1.7, p. 5, and I.§2 Proposition 2.3 and subsequent exterior expansion, pp. 7–8.

These are original descriptions and scalar tests. The mathematical conclusions about invertibility, compactness and spectral radius persist with the corrected formulas.

* Page 5, last display in the proof of Proposition 1.7. The separate constant term is counted twice because the accompanying series also starts at zero. Use the series alone starting at zero, or keep the separate term and start the series at one. In the scalar algebra set x=x₀=1. The displayed right-hand side gives 2 and the inverse equals 1. The Neumann series in Proposition 1.6 earlier on this page is correct.
* Page 7, proof of Proposition 2.3. For |λ|>‖x‖, the positive geometric series in x/λ inverts 1−x/λ. The text instead identifies it with the inverse of x/λ−1. The following rescaling display also interchanges λ and 1/λ inside the inverse. With the book’s resolvent convention the correct factorization gives (x−λ1)⁻¹=−λ⁻¹(1−x/λ)⁻¹. As a scalar check, x=0 and λ=2 give −1/2 on the left, whereas the rescaling as printed gives +1.
* Page 7, paragraph just after the definition of r(x), and p. 8, Laurent expansion following the correct local expansion at λ₀. For the stated function (x−λ1)⁻¹ the exterior series has coefficients −xⁿ, so its leading term is −1/λ. The positive series belongs to the opposite convention (λ1−x)⁻¹. At x=0, λ=1 these values have opposite signs. The preceding local expansion about λ₀ on p. 8 is correct for the book’s convention. References to Laurent coefficients in the subsequent proof must use that same sign consistently. For the spectral radius the sign disappears upon taking absolute values.

Its last factor is ‖y₂‖, as required. The OCR transcribes it as ‖y₁‖. The printed formula needs no correction there.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S51 · [Original passage or record](https://doi.org/10.1007/978-1-4612-6188-9)

## OA-S53

**Reported** · Source reading

Pointwise subsequence convergence and fibrewise total tests · p. 256

*Version*  
1979

**Reading or claim**

~~~~text
Pointwise subsequence convergence and fibrewise total tests
~~~~

**Evidence**

~~~~text
Takesaki I, IV §7, proof of Proposition 7.4, p. 256, and IV §8, Exercises 1–2, p. 286

The proof of Proposition 7.4 uses summability of the p-th powers of successive differences to infer pointwise convergence when p>1. Its subsequent telescoping bound uses an integral of the sum of the p-th powers instead of an Lᵖ triangle bound. For two equal positive successive increments on a one-point space this would bound 2ᵖ by 2.

A full counterexample to the asserted subsequence inference, with convergence in L² already assumed, uses binary Cantor space with fair product probability. At stage k, visit all 2ᵏ cylinders of length k, one at a time. For each cylinder C, run through (j/2ᵏ)1_C from j=0 to j=2ᵏ and back. These are continuous functions of L² norm at most 2^(−k/2), so the resulting sequence tends to zero in L². For one cylinder the sum of squared L² increments is 2·2ᵏ·2^(−2k)·2^(−k)=2·2^(−2k). For the whole stage this is 2·2^(−k), summable over k. Every point still takes values zero and one at every stage. The proposition and the completeness exercise remain valid. Select a subsequence with summable Lᵖ norms of its differences instead. Minkowski on partial sums of the pointwise norms and monotone convergence give an Lᵖ majorant. Fibrewise absolute convergence then defines the limit outside one measurable null set, and the Lᵖ tail norm is bounded by the sum of remaining Lᵖ norms.

Exercise 2's hint invokes a countable dense subset of the entire integral Hilbert space. The given σ-finite base need not have a separable L². For uncountably many independent fair Bernoulli coordinates on a probability product, the centered normalized coordinate functions are an uncountable orthonormal family already for the constant one-dimensional field. The exercise's conclusion is true. Choose a countable increasing measurable finite-measure exhaustion Fₖ and fundamental sections eⱼ. The countably many sections 1_{Fₖ ∩ {‖eⱼ‖≤m}}eⱼ lie in the integral and give a total set at every fibre. Apply strong convergence to these sections and use a single diagonal subsequence for almost-everywhere convergence of all their images. The common operator bound then extends convergence to every vector in each remaining fibre. This countable family need not span the whole integral densely.

Both defects concern the indicated proofs or hints. The corresponding unit proofs retain their full claims.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S53 · [Original passage or record](https://doi.org/10.1007/978-1-4612-6188-9)

## OA-IMAGE

**Reported** · Source reading

Printed p. 378, second cylinder-image definition in the first display

*Version*  
1979

**Reading or claim**

~~~~text
The displayed second image uses unprimed \(f\), although the maps introduced on p.377 and the later inverse-image step use \(f,f^{\prime}\). For \(f(t)=0\) and \(f^{\prime}(t)=1\) into the discrete space \(\{0,1\}\), every nonempty cylinder has image \(\{0\}\) under the printed map and \(\{1\}\) under the required second map.
~~~~

[Source](../../SOURCES.md#src-7f15f4fb721bd2) · item 1 · [Original passage or record](https://doi.org/10.1007/978-1-4612-6188-9)

## OA-S57

**Reported** · Source reading

Proposition 4.5, p. 18

*Version*  
1979

**Reading or claim**

~~~~text
The variance in the proof of the character theorem for C₀
~~~~

**Evidence**

~~~~text
In the proof of Proposition 4.5, p. 18, the displayed variance applies the character ρ to |f−ρ(f)|². If the space is noncompact and ρ(f)≠0, that function does not vanish at infinity. For instance take Ω=ℝ, f compactly supported with f(0)=1 and ρ evaluation at 0. The displayed input equals 1 off a compact set and lies outside the domain of ρ. Extend ρ by ρ̃(f+c)=ρ(f)+c to C(Ω⁺), or expand the variance into terms that can be integrated separately using μ(Ω)=1. Each f then equals its constant value at every point of supp μ, since continuous nonzero deviations persist on an open set of positive measure there. The test functions of C₀ separate points, so supp μ has at most one point; Radon inner regularity and positive total mass ensure it has exactly one point and all mass is there. This justification works without countability assumptions.

On pp. 14–15, before Proposition 3.8, uniqueness of a scalar-quotient isomorphism uses a complex-linear algebra automorphism of ℂ. If “linear automorphism” is read solely in the vector-space sense, z↦2z is a counterexample. In the intended algebra category, multiplicativity and surjectivity give T(1)=1, so complex linearity gives T(z)=z. This last wording is read in its algebraic context.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S57 · [Original passage or record](https://doi.org/10.1007/978-1-4612-6188-9)

## OA-S86

**Reported** · Source reading

Scalar pairings for weak-star measurable fields · p. 262

*Version*  
1979

**Reading or claim**

~~~~text
Scalar pairings for weak-star measurable fields
~~~~

**Evidence**

~~~~text
Takesaki I, IV §7, Lemma 7.15, p. 262, and Proposition 7.16, pp. 262–263.

The weak-star scalar hypothesis is condition (i) of Lemma 7.13 on p. 261. Proposition 7.14 has no numbered condition (i). More substantively, restricting a weak-star measurable functional field to a separable subspace does not in general make the restriction norm measurable as claimed in the proof of Lemma 7.15. On [0,1] take E=ℓ¹ and Φ(t)=(1−2dₙ(t)) in ℓ∞ for the binary digits. Each evaluation at a fixed vector is a uniformly convergent sum of measurable step functions. On the nondyadic points the distinct values are pairwise at distance 2; restriction to no positive-measure compact set is norm continuous. This is the Sierpiński example in Diestel–Uhl, II §1 Example 6, up to an affine change of coordinates.

Even the minimal closed span of a continuous primal section on a large compact need not help. Take x(t)=(2⁻ⁿtⁿ)ₙ≥₁ in ℓ¹. This section is continuous. If a bounded coefficient sequence annihilates its values on any positive-measure compact K, the analytic power series ∑ₙaₙ(z/2)ⁿ vanishes on a set with an accumulation point in the disk |z|<2. All its coefficients are zero. Hahn–Banach then shows that x(K) has closed linear span all of ℓ¹. Thus no smaller admissible choice of the subspace on K salvages the proof.

Approximate the primal section uniformly by finitely valued Borel maps on its large compact continuity sets. Pair each approximant with Φ by using finitely many fixed-vector evaluations. Their pointwise limit is the required scalar pairing because each Φ(t) is an individually bounded functional. No uniform bound on the field of functionals is needed for the lemma. If it is uniformly bounded, the pairing is dominated by the constant uniform bound times the vector norm; this proves Proposition 7.16(i). Its representation and supremum-norm conclusion (ii) use a lifting into the bounded measurable functions. The proof on p. 263 calls the lifting onto that algebra, which is unnecessary and generally impossible: on [0,1] the zero function and the indicator of a singleton are different bounded measurable functions in the same class. A right inverse of the quotient can contain at most one in its range. The density formula and upper/lower norm estimates survive unaffected.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S86 · [Original passage or record](https://doi.org/10.1007/978-1-4612-6188-9)

## OA-S128

**Reported** · Source reading

Shrinking open neighborhoods in the proof of Takesaki I, Appendix A.1

*Version*  
1979

**Reading or claim**

~~~~text
Shrinking open neighborhoods in the proof of Takesaki I, Appendix A.1
~~~~

**Evidence**

~~~~text
In proving that a completely metrizable subspace Y of Polish X is Gδ, the proof selects decreasing ambient neighborhoods Uₙ of x∈cl Y with diam_d(Uₙ∩Y)≤1/n in a compatible complete metric on Y. It invokes a singleton intersection for the decreasing open sections. Completeness gives this directly for closed sets. The open intervals (0,1/n) in the complete real line illustrate the missing inference. These intervals test the justification alone. The theorem, including the asserted intersection under its full hypotheses, holds.

Choose Uₙ also subordinate to a decreasing countable neighborhood base at x, as the source permits. Choose yₙ∈Uₙ∩Y. The tail has diameter at most 1/n in d, hence yₙ→y∈Y. In X the same sequence converges both to y, by compatibility, and to x, by the neighborhood-base choice. Hausdorffness gives x=y∈Y. Thus x itself belongs to every section, and the diameter bound gives uniqueness. Volume I A.2, p. 377, uses genuinely closed sets and the closed intersection argument correctly.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S128 · [Original passage or record](https://doi.org/10.1007/978-1-4612-6188-9)

## OA-S02

**Reported** · Source reading

The Stonean lower envelope need not be additive · p. 120

*Version*  
1979

**Reading or claim**

~~~~text
The Stonean lower envelope need not be additive
~~~~

**Evidence**

~~~~text
Takesaki (1979), Volume I, Chapter III, §1, exercise 6(a–b), p. 120; compare Theorem 1.25 and Proposition 1.26, pp. 114–116. 

The exercise uses all bounded functions on a Stonean compact space \(K\), and prescribes the supremum of continuous minorants, with the supremum taken in the ordered vector lattice \(C(K,\mathbb R)\). Its own category-quotient construction supplies an admissible \(K\) with a dense meager subset \(B\). A compact Hausdorff space is Baire, so \(K\setminus B\) is also dense.

Let \(m(f)=\sup_{C(K,\mathbb R)}\{g\in C(K,\mathbb R):g\le f\}\). If a continuous \(g\) lies below \(1_B\), then \(g\le0\) on the dense complement, hence everywhere. Since zero is an admissible minorant, \(m(1_B)=0\). Exchanging the two dense sets proves \(m(1_{K\setminus B})=0\). However,

\[
m(1_B+1_{K\setminus B})=m(1)=1.
\]

The prescribed map is not additive. This refutes that construction, not the existence of a positive contractive projection onto \(C(K)\), nor Stonean injectivity. The ordered Hahn–Banach proof constructs a valid projection between the lower and upper envelopes without asserting that the lower envelope is linear.  Goodner's and Hadwin–Paulsen's independently read results support the true existence assertions; their exact locators are in those rows.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S02 · [Original passage or record](https://doi.org/10.1007/978-1-4612-6188-9)

## OA-S24

**Reported** · Source reading

The dyadic simple-function error must scale with the function norm · p. 116

*Version*  
1979

**Reading or claim**

~~~~text
The dyadic simple-function error must scale with the function norm
~~~~

**Evidence**

~~~~text
Takesaki (1979), III.§1, the dyadic construction on p. 116 and its reuse in the proof of Theorem 1.27 on p. 117. The displayed cells have width \(2^{-n}\|f\|_\infty\), but the subsequent error bound omits \(\|f\|_\infty\). The same omission occurs in the uniform-norm bound in the following theorem proof.

For a concrete counterexample, take counting measure on the two-point set \(\{a,b\}\), with \(f(a)=4\) and \(f(b)=1\), and choose \(n=1\). The printed construction assigns \(f_1(b)=0\), so \(|f(b)-f_1(b)|=1>1/2\). The correct bound for the real-valued construction is
\[
\|f-f_n\|_\infty\leq2^{-n}\|f\|_\infty,
\]
with the zero function handled directly. This bound still gives the required uniform convergence for every fixed bounded function, so the finitely additive integration construction and duality theorem are unaffected. The approximation and localized-integration proofs establish their estimates independently and do not use the unscaled printed bound.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S24 · [Original passage or record](https://doi.org/10.1007/978-1-4612-6188-9)

## OA-S48

**Reported** · Source reading

The spectral cutoff, off-diagonal subtraction and iteration · p. 66

*Version*  
1979

**Reading or claim**

~~~~text
The spectral cutoff, off-diagonal subtraction and iteration
~~~~

**Evidence**

~~~~text
Takesaki I, II.§1, Exercise 4, p. 66. The source location is the first volume's exercise on approximating a bounded self-adjoint operator by a diagonal operator modulo an arbitrarily small Hilbert–Schmidt perturbation. The following verification uses fresh examples and contains no reproduction of the page.

The final spectral interval in (a). The finite partition uses lower-closed, upper-open intervals even at the right endpoint. It omits the spectral projection of the singleton at the norm of the operator. On any nonzero Hilbert space, take the identity operator and a nonzero vector. Every spectral piece in that partition is zero, so the projection built from them is zero and fails to fix the vector as required in (d). Include the right endpoint in the last interval. For the zero operator take the projection onto the span of the given vector directly.

The block correction in (c). Write P for the selected projection and Q=I−P. The off-diagonal part of h is B=QhP+PhQ. To make P a reducing projection, subtract B from h. The two signs as printed instead together produce h+B, whose lower-left block is 2QhP. A projection from the exercise itself can have QhP nonzero. Take h=diag(1,2,5) on ℂ³, take a single spectral interval and let ξ=(e₁+e₂)/√2. The projection P is onto ℂξ, since both 1 and 2 lie in that interval, whether or not the final endpoint 5 is repaired. With η=(−e₁+e₂)/√2 one has QhPξ=η/2. Thus the printed k sends ξ to a vector with η-component one. This computation is independent of the endpoint issue. Rescaling h by any positive constant makes the perturbation estimate as small as desired. The sign choice compatible with the later subtraction convention is a₁=B and k₁=h−a₁.

The second iterative step in (e). Let q₁ be the first finite-rank projection. After the sign correction, k₁=h−a₁ already reduces q₁. Apply the cutoff construction to its compression to (I−q₁)H; call the resulting projection q₂ and extend its off-diagonal correction a₂ by zero on q₁H. The global new operator is k₂=k₁−a₂=h−a₁−a₂. In particular q₁ and q₂ both reduce k₂. Read globally, the printed formula h−a₂ need not even commute with q₂. Its compression to the complement of q₁ is the intended compression, because the two diagonal blocks of a₁ relative to q₁ are zero, but that does not identify the global operator. For an explicit illustration use the same h,P,ξ,η as above, put q₁=P and choose η for the second test vector. The compression of k₁ to q₁⊥ is diagonal on η and e₃, hence q₂ can be the projection onto ℂη and a₂=0. The global operator h−a₂=h fails to commute with q₂ since its matrix coefficient between ξ and η is 1/2. The cumulative expression in (f)(iv) already uses the intended successive subtractions.

These corrections preserve the approximation theorem. No scanned page or text is included with this note.

Kato, *Perturbation Theory for Linear Operators*, X.§2, Lemma 2.2, formulas (2.8)–(2.11), pp. 526–527, gives an independent sign and midpoint check.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S48 · [Original passage or record](https://doi.org/10.1007/978-1-4612-6188-9)

## OA-S37

**Rejected** · Source reading

Appendix A.16, p. 384

*Version*  
1979

> The review found grounds to keep the original reading. The proposal is included for reference.

**Reading or claim**

~~~~text
The printed theorem expressly assumes surjectivity
~~~~

**Evidence**

~~~~text
An earlier reading attributed a missing hypothesis to Takesaki I, Appendix A.16, p. 384. This was a reading error. The edition states the onto hypothesis and gives a right inverse. A map from a singleton into a two-point space shows why the hypothesis matters. S22 records an independent proof issue.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S37 · [Original passage or record](https://doi.org/10.1007/978-1-4612-6188-9)
