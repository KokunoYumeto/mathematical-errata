# Operator Algebras: Theory of C\*-Algebras and von Neumann Algebras, revised author version

Bruce Blackadar

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

28 documented

## OA7-C6-2091-04

**Documented** · shared unit convention

Corollary II.1.6.7 p. 60, first spectral identity.

*Version*  
Bruce Blackadar, Operator Algebras, author revision of 8 February 2017, Cycr.pdf, printed page numbers. Compared the Errata and Addenda dated 24 March 2023. · 2017 · Author revision of Springer monograph · https://bruceblackadar.com/Mathematics/Cycr.pdf

**Reading or claim**

~~~~text
Read a unital subalgebra here as containing the ambient unit. The next, more general assertion adjoins zero to the spectra.
~~~~

**Correction or proposal**

~~~~text
Use the first identity for a unital inclusion and the second identity otherwise. This is a clarification of terminology and leaves the corollary valid.
~~~~

**Evidence**

~~~~text
The corner \(B=\mathbb C\oplus0\subset\mathbb C^2=A\) has its own unit \(p=(1,0)\). Its spectrum in B is \(\{1\}\), and its spectrum in A is \(\{0,1\}\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2091-04

## OA7-C6-1993-01

**Documented** · implicit nonempty unit sphere

I.1.1.2, pp. 1–2, maximum formula at top of p. 2.

*Version*  
Operator Algebras, revised 8 February 2017 · 2017 · Author revision of Springer monograph · https://bruceblackadar.com/Mathematics/Cycr.pdf

**Reading or claim**

~~~~text
The seminorm is recovered as \(\|\xi\|=\max_{\|\zeta\|=1}|\langle\xi,\zeta\rangle|\) for every vector.
~~~~

**Correction or proposal**

~~~~text
Take the maximum over \(\|\zeta\|\le1\). Cauchy–Schwarz gives the upper bound, and \(\zeta=\xi/\|\xi\|\) attains it for positive seminorm. For zero seminorm take \(\zeta=0\). The sphere formula is valid when some vector has positive seminorm. I.1.1.3 stands.
~~~~

**Evidence**

~~~~text
The allowed pre-inner product identically zero on \(\mathbb C\) has empty unit sphere. Its seminorm is zero but a maximum over the empty sphere does not exist. The zero inner product space has the same issue.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1993-01

## OA7-C6-1993-03

**Documented** · incorrect coefficient in a displayed identity

I.1.2.2, p. 2, final displayed line. Compare Errata and Addenda, first page, item p. 3 line -6.

*Version*  
Operator Algebras, revised 8 February 2017 · 2017 · Author revision of Springer monograph · https://bruceblackadar.com/Mathematics/Cycr.pdf

**Reading or claim**

~~~~text
The parallelogram identity for two near minimizers writes the squared distance \(\|\eta_1-\eta_2\|^2\) as \(2(\|\xi-\eta_1\|^2+\|\xi-\eta_2\|^2)-2\|\xi-(\eta_1+\eta_2)/2\|^2\) and bounds this expression by \(4\varepsilon\) strictly.
~~~~

**Correction or proposal**

~~~~text
The coefficient on the squared midpoint error must be \(-4\). Indeed for \(u=\xi-\eta_1\) and \(v=\xi-\eta_2\), the parallelogram law subtracts \(\|u+v\|^2=4\|(u+v)/2\|^2\). The midpoint belongs to \(S\), so its squared error is at least \(d(\xi,S)^2\). The corrected expression is strictly less than \(4(d(\xi,S)^2+\varepsilon)-4d(\xi,S)^2=4\varepsilon\). The projection conclusion on any nonempty closed convex set stands.
~~~~

**Evidence**

~~~~text
Take \(S=\{0\}\subset\mathbb C\), \(\xi=1\), \(\eta_1=\eta_2=0\) and \(\varepsilon=1/4\). Each squared error equals \(1<1+1/4\). The distance squared is zero, the middle expression is \(4-2=2\), and \(4\varepsilon=1\). Thus both comparisons as printed fail. The errata change the right endpoint to \(4\varepsilon\), which this version already has.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1993-03

## OA7-C6-1993-02

**Documented** · implicit nonemptiness condition

I.1.2.2, pp. 2–3, conclusion at top of p. 3.

*Version*  
Operator Algebras, revised 8 February 2017 · 2017 · Author revision of Springer monograph · https://bruceblackadar.com/Mathematics/Cycr.pdf

**Reading or claim**

~~~~text
For a closed convex set \(S\) a closest vector \(\eta\in S\) exists and is unique.
~~~~

**Correction or proposal**

~~~~text
Require \(S\ne\varnothing\). Then the infimum is finite, and a minimizing sequence is Cauchy by the estimate with the corrected midpoint coefficient in the next finding. Its limit belongs to \(S\) and minimizes by continuity. Applying the estimate to two minimizers and letting its tolerance tend to zero proves uniqueness. The linear subspace case always contains zero.
~~~~

**Evidence**

~~~~text
Under the definition by closure under convex combinations, \(S=\varnothing\) in \(\mathbb C\) is closed and convex. There is no candidate even for \(\xi=0\). The two near minimizers used in the estimate require a nonempty set.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1993-02

## OA7-C6-2117-08

**Documented** · almost-everywhere convention

I.1.4.2 on p. 5, paragraph about square-integrable functions.

*Version*  
Author revision 8 February 2017. · 2017 · Author revision of Springer monograph · https://bruceblackadar.com/Mathematics/Cycr.pdf

**Reading or claim**

~~~~text
The description in terms of weakly measurable functions leaves the quotient implicit.
~~~~

**Correction or proposal**

~~~~text
Identify functions agreeing almost everywhere as in I.1.1.3 on p. 2. The formula then gives an inner product. Separability in this paragraph allows a countable total family of scalar tests.
~~~~

**Evidence**

~~~~text
For Lebesgue measure on the interval a unit vector times the indicator of a single point has norm zero yet is not identically zero.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2117-08

## OA7-C6-2113-11

**Documented** · scalar convention and multiplicity

I.1.4.2 p. 4 and I.8.5.7 p. 45.

*Version*  
Revised author copy of 8 February 2017, inspected visually. · 2017 · Author revision of Springer monograph · https://bruceblackadar.com/Mathematics/Cycr.pdf

**Reading or claim**

~~~~text
The elementary inner product is extended by linearity and the matrix norm is described in terms of the set of entries.
~~~~

**Correction or proposal**

~~~~text
Extend sesquilinearly and use the family of entries indexed by both row and column, as in the formula.
~~~~

**Evidence**

~~~~text
Complex scaling of the second input by \(i\) multiplies a first-linear pairing by \(-i\). The \(2\) by \(2\) identity has two unit entries, of squared sum two even though the set of numerical values contains one only once.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2113-11

## OA7-C6-2117-15

**Documented** · empty unit sphere

I.2.1.1 p. 5, last display.

*Version*  
Author revision 8 February 2017, supplied page image. · 2017 · Author revision of Springer monograph · https://bruceblackadar.com/Mathematics/Cycr.pdf

**Reading or claim**

~~~~text
The norm of a bounded operator is expressed using the sphere of the domain.
~~~~

**Correction or proposal**

~~~~text
Use the closed unit ball or take the supremum in the nonnegative reals, where the empty supremum is zero.
~~~~

**Evidence**

~~~~text
For the map from the zero space the set is empty, so a supremum in the real numbers would not exist.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2117-15

## OA7-C7-2192-01

**Documented** · two-space typing omission in a local proof line

I.2.3.1, printed p.7, the displayed norm comparison in the paragraph proving the adjoint norm identities.

*Version*  
Blackadar, B. (2017, February 8). Operator Algebras: Theory of \\(C^\*\\)-Algebras and von Neumann Algebras. Author revision. · 2017 · Author revision of Springer monograph · https://bruceblackadar.com/Mathematics/Cycr.pdf

**Reading or claim**

~~~~text
After declaring \(T\in\mathcal L(\mathcal H_1,\mathcal H_2)\), the proof ends its norm comparison with \(\sup_{\|\xi\|=1}|\langle T\xi,\xi\rangle|\). This diagonal pairing is not defined for arbitrary distinct domain and codomain Hilbert spaces under the stated conventions.
~~~~

**Correction or proposal**

~~~~text
Retain the correctly typed formula \(\|T\|=\sup_{\|\xi\|=\|\eta\|=1}|\langle T\xi,\eta\rangle_{\mathcal H_2}|\), with \(\xi\in\mathcal H_1\), \(\eta\in\mathcal H_2\), for nonzero spaces (or use closed unit balls to include zero spaces). It gives \(\|T^*\|=\|T\|\). Apply the one-space diagonal comparison to \(T^*T\) on \(\mathcal H_1\): \(\|T^*T\|\ge\sup_{\|\xi\|=1}\langle T^*T\xi,\xi\rangle=\|T\|^2\); the reverse bound is submultiplicativity. Thus both norm identities survive, and the preceding bounded-form representation used in the reviewed units is unchanged.
~~~~

**Evidence**

~~~~text
The actual p.7 image has the same vector in both slots. Take \(\mathcal H_1=\mathbb C\), \(\mathcal H_2=\mathbb C^2\), and \(Tz=(z,0)\). For \(\xi=1\), \(T\xi=(1,0)\) and \(\xi\) belong to different Hilbert spaces; neither stated inner product takes this pair as its two arguments. This is a typing witness, not a counterexample to the adjoint or norm-identity theorem.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2192-01

## OA7-C6-2099-02

**Documented** · dimension in continuity failures

I.3.1.4–6 and I.3.2.1 p. 15.

*Version*  
Open author revision dated 8 February 2017. · 2017 · Author revision of Springer monograph · https://bruceblackadar.com/Mathematics/Cycr.pdf

**Reading or claim**

~~~~text
The failures of strong adjoint continuity and joint strong, strong-star and even bounded weak multiplication continuity require the infinite-dimensional setting of the shift.
~~~~

**Correction or proposal**

~~~~text
Retain the preceding finite-dimensional exception of I.3.1.4. For joint strong-star failure at zero in infinite dimension, fix a unit vector e and test finitely many vectors for each factor. Choose a unit f orthogonal to e and all tests. Send e to a small positive multiple of f in the right factor and f to a large multiple of itself in the left factor, killing the orthogonal complements. Both adjoints satisfy the required smallness, but the product at e can have norm one. This construction also applies to strong neighborhoods.
~~~~

**Evidence**

~~~~text
On a finite basis convergence of the matrix entries implies norm convergence. The norm estimates for the adjoint and multiplication give continuity. For infinite dimension the shift and its adjoint on a countable summand, extended by zero, disprove bounded joint weak continuity.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2099-02

## OA7-C6-2100-07

**Documented** · lower modulus bound for a convex combination

I.3.2.3, p. 16, (v) and the final sentence.

*Version*  
B. Blackadar, Operator Algebras, online author revision, 8 February 2017. Verified p. 16 in the supplied typeset text. The adjacent compactness argument is distinct from the definition of strong topology on p. 14. · 2017 · Author revision of Springer monograph · https://bruceblackadar.com/Mathematics/Cycr.pdf

**Reading or claim**

~~~~text
The text says general Banach limits keep the properties of pure limits except possibly multiplication. The lower bound in (v) can also fail.
~~~~

**Correction or proposal**

~~~~text
Retain the upper modulus bound for every convex combination and its weak-star limits. The lower modulus bound holds for pure limits. This uses the author’s stated definition of a Banach limit, without any shift-invariance convention.
~~~~

**Evidence**

~~~~text
For \(\lambda_n=(-1)^n\), take a pure limit along a converging subnet of the even evaluations and another along one of the odd evaluations. Their half-sum gives zero, while \(\liminf_n|\lambda_n|=1\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2100-07

## OA7-C6-2100-06

**Documented** · topology of the closed convex hull of pure limits

I.3.2.3, p. 16, after (vi).

*Version*  
B. Blackadar, Operator Algebras, online author revision, 8 February 2017. Verified p. 16 in the supplied typeset text. The adjacent compactness argument is distinct from the definition of strong topology on p. 14. · 2017 · Author revision of Springer monograph · https://bruceblackadar.com/Mathematics/Cycr.pdf

**Reading or claim**

~~~~text
The closed convex hull description by the intersection of the tail hulls requires weak-star closure.
~~~~

**Correction or proposal**

~~~~text
Retain weak-star closure in both constructions. The compact set of cluster points is in every weak-star closed tail hull. If a point is outside its weak-star closed convex hull, a real continuous affine evaluation strictly separates it. That strict upper bound, slightly relaxed, holds on some tail by compactness, excluding the point from the intersection.
~~~~

**Evidence**

~~~~text
On \(\mathbb N\) any element in the norm closure of the convex hull of the evaluation tail has a nonnegative \(\ell^1\) coefficient sequence supported on that tail and of sum one. Indeed the embedding of \(\ell^1\) into \((\ell^\infty)^*\) is isometric. The intersection over all tails is then empty although pure limits exist by weak-star compactness.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2100-06

## OA7-C6-2100-08

**Documented** · operator cluster point versus convex average

I.3.2.4, p. 16, (v) and the following compactness inference.

*Version*  
B. Blackadar, Operator Algebras, online author revision, 8 February 2017. Verified p. 16 in the supplied typeset text. The adjacent compactness argument is distinct from the definition of strong topology on p. 14. · 2017 · Author revision of Springer monograph · https://bruceblackadar.com/Mathematics/Cycr.pdf

**Reading or claim**

~~~~text
The operator limit is called a weak limit point of the bounded net for any Banach limit.
~~~~

**Correction or proposal**

~~~~text
Choose a pure limit for the compactness proof. The defining subnet converges simultaneously on all coefficient functions and the bound in (iii) keeps its limit in the unit ball. For general convex averages claim membership in each weak operator closed convex tail hull. The weak compactness assertion in the author’s operator topology convention remains valid.
~~~~

**Evidence**

~~~~text
Use the same average of even and odd cluster evaluations on \(T_n=(-1)^n I\) on \(\mathbb C\). The resulting operator is zero, while no term belongs to the weak operator neighbourhood \(\{T:|\langle T1,1\rangle|<1/2\}\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2100-08

## OA7-C6-2126-01

**Documented** · notation

I.8.4.2 last product estimate.

*Version*  
B. Blackadar, 8 February 2017 author PDF, p. 43. · 2017 · Author revision of Springer monograph · https://bruceblackadar.com/Mathematics/Cycr.pdf

**Reading or claim**

~~~~text
The last factor is printed as \(\mu_m T\) while the other terms use parentheses.
~~~~

**Correction or proposal**

~~~~text
Read \(\mu_m(T)\), consistent with both other terms. This is harmless when juxtaposition means evaluation.
~~~~

**Evidence**

~~~~text
The intent is the scalar characteristic number of \(T\) with index \(m\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2126-01

## OA7-C6-2051-01

**Documented** · incorrect identity

I.8.5.5 polarization display.

*Version*  
Author revision 8 February 2017. Identical free book and part 1, p. 44. · 2017 · Author revision of Springer monograph · https://bruceblackadar.com/Mathematics/Cycr.pdf

**Reading or claim**

~~~~text
The sum for \(S^*T\) has weights \(i^n\) but the same factor \(S-iT\) in every term and no factor one quarter.
~~~~

**Correction or proposal**

~~~~text
Use \(S^*T=\frac14\sum_{n=0}^3 i^{-n}(S+i^nT)^*(S+i^nT)\). The constant terms cancel, the coefficient of \(S^*T\) is one and that of \(T^*S\) vanishes. Each square is trace class for Hilbert–Schmidt inputs.
~~~~

**Evidence**

~~~~text
The weights sum to zero. Taking \(S=T=1\) on the scalar line gives one on the left and zero on the right.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2051-01

## OA7-C6-2051-02

**Documented** · limit argument required

I.8.5.5, conclusion on the Hilbert–Schmidt norm.

*Version*  
Author revision 8 February 2017. Identical free book and part 1, p. 44. · 2017 · Author revision of Springer monograph · https://bruceblackadar.com/Mathematics/Cycr.pdf

**Reading or claim**

~~~~text
Completeness follows immediately after \(\|T\|_2\ge\|T\|\).
~~~~

**Correction or proposal**

~~~~text
For a Hilbert–Schmidt Cauchy sequence with operator limit \(T\), let one index tend to infinity in every finite sum of squared column differences. Taking the supremum gives \(\|T_n-T\|_2\le\varepsilon\) for all sufficiently large \(n\). Thus the limit is Hilbert–Schmidt and convergence holds in that norm.
~~~~

**Evidence**

~~~~text
Norm domination gives only an operator norm limit. The finite rank subspace also satisfies domination, yet the diagonal truncations of the sequence \(2^{-j}\) converge in Hilbert–Schmidt norm to an infinite-rank operator.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2051-02

## OA7-C6-2051-03

**Documented** · limit argument required

I.8.5.6, final sentence.

*Version*  
Author revision 8 February 2017. Identical free book and part 1, p. 44. · 2017 · Author revision of Springer monograph · https://bruceblackadar.com/Mathematics/Cycr.pdf

**Reading or claim**

~~~~text
Completeness under the trace norm is deduced from \(\|T\|_1\ge\|T\|\).
~~~~

**Correction or proposal**

~~~~text
By I.8.5.2 the trace is lower semicontinuous on positive operators. The modulus map is norm continuous by continuous functional calculus. Thus for the operator limit \(T\) of a trace-norm Cauchy sequence, \(\operatorname{Tr}|T_n-T|\le\liminf_m\|T_n-T_m\|_1\), proving membership and trace-norm convergence. OA 05E8 proves completeness independently.
~~~~

**Evidence**

~~~~text
Finite rank operators satisfy the same comparison but are incomplete by diagonal truncation of \(2^{-j}\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2051-03

## OA7-C6-2128-10

**Documented** · strict and amplified strong topologies on the whole space

I.8.6.3 p. 46 and II.7.3.12(ii) p. 156, compared with I.3.1.3 p. 14 and III.2.2.30 p. 274.

*Version*  
B. Blackadar, Operator Algebras, 8 February 2017 revision, supplied Cycr.pdf. References are to that text, whose numbering can differ from the separate errata to the published book. · 2017 · Author revision of Springer monograph · https://bruceblackadar.com/Mathematics/Cycr.pdf

**Reading or claim**

~~~~text
Under the amplification definition at I.3.1.3, multiplication on compact operators does not characterize \(\sigma\)-strong or \(\sigma\)-strong-star convergence on all operators.
~~~~

**Correction or proposal**

~~~~text
Use the left strict and strict topologies for the compact multiplier tests. The corresponding amplified strong and strong-star descriptions agree with these on norm-bounded sets by finite-rank approximation. Keep the module strict convention of II.7.2.10, p. 153, separate from I.3.1.3.
~~~~

**Evidence**

~~~~text
Let \(P_n\) be the coordinate projections on \(\ell^2\). As suggested by III.2.2.30, zero is in the \(\sigma\)-strong-star closure of \(\{\sqrt n P_n:n\ge1\}\). Indeed, for finitely many square-summable lists of test vectors, let \(b_n\) be the sum of their squared \(n\)-th coordinates. Then \(\sum_n b_n<\infty\) and \(\liminf_n n b_n=0\) by divergence of the harmonic series. All squared amplified seminorms, also for the adjoint, are bounded by \(n b_n\). Yet \(D=\operatorname{diag}(n^{-1/2})\) is compact and \(\|\sqrt n P_nD\|=1\) for every \(n\). This is a closure test, not an assertion of sequence convergence.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2128-10

## OA7-C6-2128-12

**Documented** · zero-factor conventions

I.8.6.4 and I.8.7.1 p. 46.

*Version*  
B. Blackadar, Operator Algebras, 8 February 2017 revision, supplied Cycr.pdf. References are to that text, whose numbering can differ from the separate errata to the published book. · 2017 · Author revision of Springer monograph · https://bruceblackadar.com/Mathematics/Cycr.pdf

**Reading or claim**

~~~~text
The homeomorphism requires a nonzero amplifying space when \(H\ne0\), and the smallest nonzero ideal assertion presupposes \(H\ne0\).
~~~~

**Correction or proposal**

~~~~text
Specify these nontriviality conventions if zero spaces are admitted. For nonzero \(H^{\prime}\), a fixed unit vector recovers the original tests on pure amplifications.
~~~~

**Evidence**

~~~~text
Take \(H=\mathbb C\), \(H^{\prime}=0\) in the first assertion. The amplified map vanishes identically. For \(H=0\) in the second, there is no nonzero ideal.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2128-12

## OA7-C6-2091-01

**Documented** · scope of the left regular norm

II.1.2.1 p. 54, left multiplication norm before the unital case.

*Version*  
Bruce Blackadar, Operator Algebras, author revision of 8 February 2017, Cycr.pdf, printed page numbers. Compared the Errata and Addenda dated 24 March 2023. · 2017 · Author revision of Springer monograph · https://bruceblackadar.com/Mathematics/Cycr.pdf

**Reading or claim**

~~~~text
The operator norm on the formal unitization acting on A itself presupposes the nonunital case introduced at the start. It does not extend to the later unital case unchanged.
~~~~

**Correction or proposal**

~~~~text
Keep the nonunital hypothesis for this norm formula. For unital A use \(\max(\|a+\lambda1_A\|,|\lambda|)\) on the formal unitization, by the isomorphism with the direct product. Each term is bounded by the sum norm, and the sum norm is at most three times the maximum.
~~~~

**Evidence**

~~~~text
If A already has a unit, the nonzero formal pair \((-1_A,1)\) acts as zero by left multiplication on A. The asserted norm would vanish there.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2091-01

## OA7-C6-2091-02

**Documented** · direction of the direct product identification

II.1.2.1 p. 54, map on the final line.

*Version*  
Bruce Blackadar, Operator Algebras, author revision of 8 February 2017, Cycr.pdf, printed page numbers. Compared the Errata and Addenda dated 24 March 2023. · 2017 · Author revision of Springer monograph · https://bruceblackadar.com/Mathematics/Cycr.pdf

**Reading or claim**

~~~~text
The displayed formula with subtraction is valid in the direction from the direct product to the formal unitization. The direction matters when reading the isomorphism in the order in which its two algebras are listed.
~~~~

**Correction or proposal**

~~~~text
Use \((a,\lambda)\mapsto(a+\lambda1_A,\lambda)\) from \(A^\dagger\) to \(A\oplus\mathbb C\). Subtraction gives the inverse. This is a direction clarification.
~~~~

**Evidence**

~~~~text
For a nonzero unital A the formal unit \((0,1)\) under subtraction maps to \((-1_A,1)\), which is not the direct product unit. The map with addition sends the defining product to \(((a+\lambda1_A)(b+\nu1_A),\lambda\nu)\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2091-02

## OA7-C6-2091-03

**Documented** · choice of domain unitization

II.1.2.3 p. 55, final sentence, with II.1.2.1 p. 54.

*Version*  
Bruce Blackadar, Operator Algebras, author revision of 8 February 2017, Cycr.pdf, printed page numbers. Compared the Errata and Addenda dated 24 March 2023. · 2017 · Author revision of Springer monograph · https://bruceblackadar.com/Mathematics/Cycr.pdf

**Reading or claim**

~~~~text
The starred assertion about extending a map between unitizations must retain the formal domain \(A^\dagger\) from the preceding sentence if the original map is allowed to be nonunital.
~~~~

**Correction or proposal**

~~~~text
Extend on \(A^\dagger\) by \((a,\lambda)\mapsto\psi(a)+\lambda1_{\widetilde B}\). The multiplication law and involution verify the assertion directly.
~~~~

**Evidence**

~~~~text
For the zero map \(\mathbb C\to\mathbb C\) the convention \(\widetilde A=A\) for a unital algebra would leave the given value at the unit fixed at zero. No unital extension to that same domain exists.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2091-03

## OA7-C6-2091-05

**Documented** · nonzero evaluations in the converse

II.2.2.5 p. 62, converse, compared with II.2.2.6–8 pp. 62–63 and II.5.5.1 p. 101.

*Version*  
Bruce Blackadar, Operator Algebras, author revision of 8 February 2017, Cycr.pdf, printed page numbers. Compared the Errata and Addenda dated 24 March 2023. · 2017 · Author revision of Springer monograph · https://bruceblackadar.com/Mathematics/Cycr.pdf

**Reading or claim**

~~~~text
The paragraph forming a character of C(Y) at every point of X from a star homomorphism assumes that the homomorphism is unital, as in the immediately following theorem.
~~~~

**Correction or proposal**

~~~~text
Require unitality as in II.2.2.6. In general first restrict to the clopen set where the image of one is one. Outside it every evaluation is zero by multiplicativity. This is the compact case of II.2.2.7.
~~~~

**Evidence**

~~~~text
For \(Y\) a singleton and \(X\) two discrete points, the embedding \(z\mapsto(z,0)\) has zero evaluation at the second point. This is not a character in the spectrum, and no continuous map on all of X induces this homomorphism by pullback.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2091-05

## OA7-C6-2128-11

**Documented** · completeness argument for the amplified convention

II.7.3.7 p. 155 and II.7.3.11 p. 156.

*Version*  
B. Blackadar, Operator Algebras, 8 February 2017 revision, supplied Cycr.pdf. References are to that text, whose numbering can differ from the separate errata to the published book. · 2017 · Author revision of Springer monograph · https://bruceblackadar.com/Mathematics/Cycr.pdf

**Reading or claim**

~~~~text
The inference from a \(\sigma\)-strong Cauchy net to a norm Cauchy net after right multiplication by every compact operator requires the failed comparison in I.8.6.3.
~~~~

**Correction or proposal**

~~~~text
For an amplified strong Cauchy net \(T_i\), take pointwise limits \(Tx=\lim_i T_i x\). Every square-summable vector list \((x_j)\) gives an amplified norm limit with coordinates \(Tx_j\), by continuity of coordinate projections. Thus the linear map \(T\) is bounded, since otherwise one could have \(\|x_j\|\le2^{-j}\) and \(\|Tx_j\|\ge1\). This proves convergence in the amplified topology. For the starred case also apply the argument to adjoints and identify the limits by coefficients.
~~~~

**Evidence**

~~~~text
Choose one of the projections with its scalar weight in each shrinking amplified strong-star neighbourhood of zero as above. The resulting null net times \(D\) converges strongly to zero but has constant norm one. If norm Cauchy it would converge in norm to zero.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2128-11

## OA7-C6-2133-02

**Documented** · orientation qualification

III.2.6.2 p. 287, second sentence.

*Version*  
Operator Algebras, author revision of 8 February 2017. Supplied page image. · 2017 · Author revision of Springer monograph · https://bruceblackadar.com/Mathematics/Cycr.pdf

**Reading or claim**

~~~~text
The commutant is isomorphic to \(M\), acting by right multiplication.
~~~~

**Correction or proposal**

~~~~text
Read the right action as one of the opposite algebra. Composing with transposition relative to any fixed basis supplies the isomorphism from \(M\) for a type I factor. This has no bearing on the left GNS action.
~~~~

**Evidence**

~~~~text
The abstract isomorphism is correct. The direct map \(b\mapsto R_b\) reverses multiplication. For \(b=E_{12}\) and \(c=E_{21}\) on two coordinates, \(R_b R_c=R_{E_{22}}\) while \(R_{bc}=R_{E_{11}}\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2133-02

## OA7-C6-2133-06

**Documented** · unsupported surjectivity for an unbounded weight

III.2.6.6 conclusion after III.2.6.7 p. 288, comparison using III.2.6.8.

*Version*  
B. Blackadar, Operator Algebras, author revision of 8 February 2017, visual check of supplied p. 288. · 2017 · Author revision of Springer monograph · https://bruceblackadar.com/Mathematics/Cycr.pdf

**Reading or claim**

~~~~text
The same proof is invoked for the faithful normal semifinite weight \(\psi\), with \(\phi(a)=\psi(h^{1/2}ah^{1/2})\). The natural isometry \(\Lambda_\phi(x)\mapsto\Lambda_\psi(xh^{1/2})\) need not be onto, even with the specific construction of \(h\).
~~~~

**Correction or proposal**

~~~~text
Retain the isometry onto the closed subspace it generates. Use standard-form uniqueness, explicitly stated in III.4.5.7 p. 319, for equivalence of the full representations. The counterexample concerns the particular map in the proof and leaves the theorem intact.
~~~~

**Evidence**

~~~~text
On \(M=B(\ell^2(\mathbb N_{\ge 1}))\) put \(\psi(a)=\sum_j j^2 a_{jj}\) for positives. The coordinate projections onto initial finite intervals have finite weight and approach the identity. The finite matrix units thus give a strongly dense definition algebra. This weight is faithful and normal by its positive diagonal sum. Its GNS space is the full Hilbert–Schmidt space under \(\Lambda_\psi(x)e_j=jxe_j\), since the formula gives the squared norm and finite matrices occur. Use the orthonormal basis \(f_m=(\sum_{j=1}^m e_j-m e_{m+1})/\sqrt{m(m+1)}\). Orthogonality follows from zero coordinate sum, and a vector perpendicular to all \(f_m\) has constant entries by induction, hence vanishes. Take \(h_n\) the projection onto the first \(n\) such vectors. These positive contractions increase strongly to one, with finite weight at least \(n\). The prescribed \(h=\sum_{n\ge1}2^{-n}h_n/\psi(h_n)\) has support one, weight one and eigenvectors \(f_m\). Set \(A=\Lambda_\psi(h^{1/2})\) and \(u=(1/j)_{j\ge1}\). The weighted rows of \(h^{1/2}\), i.e. the rows of \(A\), are square summable, so truncating \(u\) gives convergent outputs. Against each \(f_m\) the pairing with \(Au\) is a scalar multiple of the sum of the coordinates of \(f_m\), hence zero. Thus \(Au=0\) although \(u\ne0\). Every vector in the isometry image annihilates \(u\), since it is a Hilbert–Schmidt limit of \(xA\). Yet \(\Lambda_\psi(E_{11})u=e_1\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2133-06

## OA7-C6-2133-03

**Documented** · scope of invocation

III.2.6.6 proof p. 288, final paragraph before III.2.6.8.

*Version*  
Operator Algebras, author revision of 8 February 2017. Supplied page image. · 2017 · Author revision of Springer monograph · https://bruceblackadar.com/Mathematics/Cycr.pdf

**Reading or claim**

~~~~text
The proof asks for the element of Lemma III.2.6.8 for an arbitrary faithful normal semifinite weight, although the lemma concerns unbounded weights.
~~~~

**Correction or proposal**

~~~~text
On a nonzero algebra separate the bounded case. The state \(\psi/\psi(1)\) has unitarily equivalent GNS representation by scalar rescaling. No weight-one contraction is needed in that case. For an unbounded weight the lemma applies. The further issue of the range of the resulting isometry is separate.
~~~~

**Evidence**

~~~~text
On \(\mathbb C\) with \(\psi(t)=t/2\) on positives, every positive contraction has weight at most \(1/2\). The weight is bounded, so the lemma itself has no such counterexample.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2133-03

## OA7-C6-2133-05

**Documented** · representation subscript and cyclicity

III.2.6.7 p. 288 proof before the last sentence.

*Version*  
B. Blackadar, Operator Algebras, author revision of 8 February 2017, visual check of supplied p. 288. · 2017 · Author revision of Springer monograph · https://bruceblackadar.com/Mathematics/Cycr.pdf

**Reading or claim**

~~~~text
For a vector of \(\mathcal H_\omega\) the strong convergence cited is that in \(\pi_\phi\).
~~~~

**Correction or proposal**

~~~~text
Apply normality of \(\pi_\omega\) to \(x_n h^{1/2}\uparrow 1\) and test on \(\xi_\omega\). The closed subspace generated by \(h^{1/2}\xi_\omega\) then contains \(\xi_\omega\), hence equals \(\mathcal H_\omega\).
~~~~

**Evidence**

~~~~text
The argument must act on \(\mathcal H_\omega\). Also, convergence on an arbitrary vector does not by itself put that vector in the closed cyclic subspace in question.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2133-05

## OA7-C6-2133-04

**Documented** · strict positivity in the C\*-algebra sense

III.2.6.8 p. 288, final parenthesis.

*Version*  
Operator Algebras, author revision of 8 February 2017. Supplied page image. · 2017 · Author revision of Springer monograph · https://bruceblackadar.com/Mathematics/Cycr.pdf

**Reading or claim**

~~~~text
The particular sum \(h\) is declared strictly positive in the norm closure of the definition algebra.
~~~~

**Correction or proposal**

~~~~text
Use full support in the given von Neumann algebra, which does follow and suffices for the argument. Strict positivity in the norm closure would require full support in its universal representation.
~~~~

**Evidence**

~~~~text
On \(M=\ell^\infty(\mathbb N)\oplus\ell^\infty(\mathbb N)\) use weights \(1\) in the first summand and \(2^{-j}\) in the second for \(j\ge1\). The sum weight is unbounded, faithful, normal and semifinite. Let \(h_n\) be the projections onto the first \(n\) coordinates in both summands. They increase strongly to one and have weights at least one. The displayed sum has second coordinates at most \(\sum_{n\ge j}2^{-n}\), hence tending to zero. The norm closure contains the entire second summand. Evaluation at any free ultrafilter there gives a state annihilating the sum.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2133-04
