# Operator Algebras

Karl-Hermann Neeb

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

13 documented · 2 editorial

## OA7-C6-2132-01

**Documented** · compact versus relatively compact

Appendix, Exercise A.6 hint p. 81, P5461–5466 and M5788–5797.

*Version*  
K.-H. Neeb, Operator Algebras, 8 February 2017, FAU author PDF. P denotes plain text and M denotes the mathematical reading. · 2017

**Reading or claim**

~~~~text
The proposed cover of \(Y\) uses compact sets \(O_i\cap Y\) open in \(Y\).
~~~~

**Correction or proposal**

~~~~text
Cover by relatively open sets whose closures in \(Y\) are compact. In the Hausdorff ambient space those compact closures are closed and contain the corresponding ambient closures. The characterization stands.
~~~~

**Evidence**

~~~~text
In \(X=\mathbb R,\ Y=(0,1)\), each such member would also be relatively closed by compactness. By connectedness a nonempty member would be all of \(Y\), which is not compact.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2132-01

## OA7-C6-2132-25

**Documented** · pronoun in the introduction to the Riesz theorem

Before Definition 2.19, M1801 and P1717.

*Version*  
K.-H. Neeb, Operator Algebras, 8 February 2017. FAU mathematical index M and plain indexed author PDF P. · 2017

**Reading or claim**

~~~~text
The phrase has “use is later on”.
~~~~

**Correction or proposal**

~~~~text
Read “use it later on”.
~~~~

**Evidence**

~~~~text
The second verb has no subject. The object intended is the theorem to be quoted.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2132-25

## OA7-C6-2132-24

**Documented** · finite measure needed in the approximation step

Exercise A.7(d) p. 81, M5823–5850, P5481–5495, under Definition 2.19, M1803–1816 and P1722–1730.

*Version*  
K.-H. Neeb, Operator Algebras, 8 February 2017. FAU mathematical index M and plain indexed author PDF P. · 2017

**Reading or claim**

~~~~text
The open set with excess measure below \(\varepsilon\) in the hint may not exist for \(E\) of infinite pushforward measure. This issue is independent of the complement in the construction of \(U\).
~~~~

**Correction or proposal**

~~~~text
For \((f_*\mu)(E)<\infty\) use the hint, with the corrected complement. For infinite measure every open superset has infinite measure by monotonicity. The conclusion stands.
~~~~

**Evidence**

~~~~text
Take the proper identity on an uncountable topological disjoint union of unit intervals. On Borel sets use the sum of component lengths if at most countably many components are met, and infinity otherwise. This is a measure since countably many sets meeting only countably many components cannot have union meeting uncountably many. Compacts meet only finitely many components. For finite measure, use ordinary regularity with summable errors on the countably many components and approximate from inside by finite unions of compacts. For open sets meeting uncountably many components the compact inner supremum is infinite, since uncountably many positive lengths give arbitrarily large finite sums. Outer regularity at infinite measure is automatic. Thus all parts of Definition 2.19 hold. Yet for the closed set of all component origins any open neighborhood minus the set still meets every component and has infinite measure.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2132-24

## OA7-C6-2123-04

**Documented** · interchange of two basis sums

Proposition A.22(i), p. 85, P5756–5773 and M6180–6189.

*Version*  
K.-H. Neeb, Operator Algebras, 8 February 2017, FAU PDF. P denotes its plain electronic reading, M the mathematical index. The observations concern the text as indexed. The scalar product is linear in the second variable by P174–175 and M159. · 2017

**Reading or claim**

~~~~text
The mixed expansion used for basis independence need not be absolutely summable. Absolute summability of the two diagonals does not by itself justify interchanging the sums.
~~~~

**Correction or proposal**

~~~~text
First use the singular expansion of (iv). Its summable coefficients follow directly from A.20 by testing finite partial isometries, independently of trace invariance. Each rank-one diagonal sum is basis independent by Parseval and its absolute sum is bounded by the product of the norms by Cauchy–Schwarz. Sum these estimates over the singular expansion to justify the exchange of the singular index with a single basis index.
~~~~

**Evidence**

~~~~text
Take the direct sum of blocks of dimension \(N_m=4^m\), \(m\ge1\), with standard basis \(e\) and normalized Fourier basis \(f\) in each block. Use the single rank-one operator \(P_{v,w}\) from A.21(v), where \(v_m=2^{-m/2}f_{m,1}\) and \(w_m=2^{-m/2}e_{m,1}\). Both vectors have norm one. In block \(m\) every product \(|\langle Af_k,e_j\rangle\langle e_j,f_k\rangle|\) equals \(2^{-m}N_m^{-3/2}\). There are \(N_m^2\) pairs, giving absolute mass one in every block.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2123-04

## OA7-C6-2123-05

**Documented** · ordered product in the ideal bound

Proposition A.22(iii), p. 85, P5776–5782 and M6198–6211.

*Version*  
K.-H. Neeb, Operator Algebras, 8 February 2017, FAU PDF. P denotes its plain electronic reading, M the mathematical index. The observations concern the text as indexed. The scalar product is linear in the second variable by P174–175 and M159. · 2017

**Reading or claim**

~~~~text
The opening sentence shifts from \(AB\) to \(XA\) with a new free letter. The displayed use of A.21(i) concerns left multiplication on the ideal.
~~~~

**Correction or proposal**

~~~~text
First take \(X\) bounded and \(A\) trace class and apply A.21(i) to \(XA\). For \(AX\) apply A.21(i) to \(X^*A^*\) and A.21(iii). The compact self-adjoint case can then be checked in an orthonormal eigenbasis.
~~~~

**Evidence**

~~~~text
Part A.21(i) assumes the trace-class factor on the right. Renaming \(B\) as \(X\) without switching the product would place it on the left.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2123-05

## OA7-C6-2123-07

**Documented** · norm of the remainder

Proposition A.22(iv), p. 86, P5827–5831 and M6257–6264.

*Version*  
K.-H. Neeb, Operator Algebras, 8 February 2017, FAU PDF. P denotes its plain electronic reading, M the mathematical index. The observations concern the text as indexed. The scalar product is linear in the second variable by P174–175 and M159. · 2017

**Reading or claim**

~~~~text
The equality with the sum of the omitted products needs the trace norm on the left.
~~~~

**Correction or proposal**

~~~~text
Apply the trace-norm calculation to the tail to obtain \(\|A-A_m\|_1=\sum_{j>m}\|v_j\|\|w_j\|\). This supplies the convergence needed for the trace.
~~~~

**Evidence**

~~~~text
For the identity on three dimensions with one coordinate kept, the remainder is a rank-two orthogonal projection of operator norm one and trace norm two.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2123-07

## OA7-C6-2123-06

**Documented** · finite families and the contraction used for testing

Proposition A.22(iv)–(v), pp. 85–86, P5795–5810 and P5839–5845, M6224–6241 and M6272–6276.

*Version*  
K.-H. Neeb, Operator Algebras, 8 February 2017, FAU PDF. P denotes its plain electronic reading, M the mathematical index. The observations concern the text as indexed. The scalar product is linear in the second variable by P174–175 and M159. · 2017

**Reading or claim**

~~~~text
The reciprocal is prescribed only for nonzero terms, and the displayed bound names \(X\) instead of \(X_n\). The later orthonormal system indexed by all natural numbers need not exist in finite dimensions.
~~~~

**Correction or proposal**

~~~~text
Use a finite or countable family, and the empty family for zero. Drop zero terms or set the associated test coefficient to zero. The remaining normalized input and output systems are orthonormal, so Exercise A.8 gives \(\|X_n\|\le1\).
~~~~

**Evidence**

~~~~text
A rank-one operator on the scalar Hilbert space has only one nonzero singular value. A second orthonormal vector or a reciprocal for a zero tail is impossible.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Checked on 15 December 2026 against an image of the printed page (Anthropic Claude Opus 5.5 at effort max): p. 85: "X\_n = Σ\_{j=1}^{n} c\_j P\_{v\_j,w\_j}, where c\_j = 1/(‖v\_j‖·‖w\_j‖) if P\_{v\_j,w\_j} ≠ 0. Then ‖X‖ ≤ 1 follows from Exercise A.8"; p. 86: "A = Σ\_{n=1}^{∞} λ\_n P\_{v\_n}, where (v\_n)\_{n∈ℕ} is an orthonormal system".

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2123-06

## OA7-C6-2123-13

**Documented** · domain of the Hilbert–Schmidt inner product

Proposition A.22(vi) p. 86, P5864–5867, M6324–6333.

*Version*  
K.-H. Neeb, Operator Algebras (FAU, 8 February 2017). P is the plain electronic text and M is the mathematical extraction. The inner product is linear in the second variable at P174–175 and M159. · 2017

**Reading or claim**

~~~~text
In addition to the order of the arguments, an inner product of a rank-one operator with an arbitrary bounded operator needs interpretation when the second operator is not Hilbert–Schmidt.
~~~~

**Correction or proposal**

~~~~text
For \(Aw=a_w\) evaluate \(\langle Aw,v\rangle\) directly as \(\operatorname{Tr}(P_{v,w}A^*)\). This is defined for every bounded \(A\). No Hilbert–Schmidt membership of \(A\) is needed.
~~~~

**Evidence**

~~~~text
On an infinite-dimensional Hilbert space take the functional given by the ordinary linear trace on the trace class. Its representing operator is the identity, which is bounded and has infinite Hilbert–Schmidt norm.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2123-13

## OA7-C6-2123-08

**Documented** · Riesz representation in the two duals

Proposition A.22(vi), p. 86, P5851–5867 and M6287–6337.

*Version*  
K.-H. Neeb, Operator Algebras, 8 February 2017, FAU PDF. P denotes its plain electronic reading, M the mathematical index. The observations concern the text as indexed. The scalar product is linear in the second variable by P174–175 and M159. · 2017

**Reading or claim**

~~~~text
The claimed linear functionals of \(X\) and \(v\) are displayed with these arguments in the conjugate-linear slot.
~~~~

**Correction or proposal**

~~~~text
Use \(f(X)=\langle Y,X\rangle_2=\operatorname{Tr}(XY^*)\) in the first argument. In the second use \(f(P_{v,w})=\langle a_w,v\rangle\). Since the left side is antilinear in \(w\), uniqueness gives a linear operator \(Aw=a_w\). Hence \(f(P_{v,w})=\operatorname{Tr}(P_{v,w}A^*)\), using the ordinary linear trace.
~~~~

**Evidence**

~~~~text
For the identity scalar functional, testing at 1 forces the representing scalar to be 1. Testing at \(i\) in the first slot then gives \(-i\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Checked on 15 December 2026 against an image of the printed page (Anthropic Claude Opus 5.5 at effort max): p. 86: "f(X) = ⟨X, Y\*⟩ = tr(XY\*) holds for all X ∈ B\_2(H)" and "f(P\_{v,w}) = ⟨v, a\_w⟩".

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2123-08

## OA7-C6-2123-14

**Documented** · extended trace-norm convention

Proposition A.22(viii), statement p. 85 P5722–5726 and M6160–6164, conclusion on p. 87.

*Version*  
K.-H. Neeb, Operator Algebras (FAU, 8 February 2017). P is the plain electronic text and M is the mathematical extraction. The inner product is linear in the second variable at P174–175 and M159. · 2017

**Reading or claim**

~~~~text
The estimate is stated for all bounded operators. Definition A.20 introduces the trace norm using a Hilbert–Schmidt pairing and does not itself define a value outside the Hilbert–Schmidt class.
~~~~

**Correction or proposal**

~~~~text
State that a finite coefficient sum implies trace-class membership and the bound. Alternatively extend the trace norm to the value \(+\infty\) on all bounded operators outside the trace class.
~~~~

**Evidence**

~~~~text
The infinite-dimensional identity has a divergent sum of absolute matrix coefficients and is outside that class. The proof starts with a finite coefficient sum and then proves membership in the class.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2123-14

## OA7-C6-2123-10

**Documented** · matrix units and extension beyond finite matrices

Proposition A.22, final proof paragraph, p. 87, P5915–5932 and M6404–6416.

*Version*  
K.-H. Neeb, Operator Algebras, 8 February 2017, FAU PDF. P denotes its plain electronic reading, M the mathematical index. The observations concern the text as indexed. The scalar product is linear in the second variable by P174–175 and M159. · 2017

**Reading or claim**

~~~~text
The two subscripts in the expansion of \(B\) are switched in the following estimate. The final deduction for A.20 needs all Hilbert–Schmidt tests.
~~~~

**Correction or proposal**

~~~~text
Write \(B=\sum b_{ij}P_{e_i,e_j}\) throughout. Now the absolute trace contribution is \(|b_{ij}|\,|\langle e_j,Ae_i\rangle|\). The coefficient sum already implies that \(A\) is Hilbert–Schmidt. Compress an arbitrary Hilbert–Schmidt test to finite coordinate corners, preserving the operator norm bound and converging in Hilbert–Schmidt norm, so the bound extends by the Hilbert–Schmidt pairing.
~~~~

**Evidence**

~~~~text
With \(B=P_{e_2,e_1}\), \(A=P_{e_1,e_2}\), the product \(AB\) has trace one. Replacing \(B\) by the transposed matrix unit gives zero.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Checked on 15 December 2026 against an image of the printed page (Anthropic Claude Opus 5.5 at effort max): p. 87: "Let B = Σ\_{i,j∈J} b\_{i,j} P\_{e\_j,e\_i} be a finite sum", then "\| tr(AB)\| ≤ Σ\_{i,j} \|b\_{i,j} tr(AP\_{e\_i,e\_j})\|".

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2123-10

## OA7-C6-2123-03

**Documented** · trace versus its complex conjugate

Proposition A.22, pp. 84–85, definition and (ii)–(iv), P5696–5714 and P5832–5838, M6108–6149 and M6265–6270.

*Version*  
K.-H. Neeb, Operator Algebras, 8 February 2017, FAU PDF. P denotes its plain electronic reading, M the mathematical index. The observations concern the text as indexed. The scalar product is linear in the second variable by P174–175 and M159. · 2017

**Reading or claim**

~~~~text
With the stated convention, the displayed trace is conjugate-linear in \(A\). This is inconsistent with the linear functional and bilinear pairing in (iii) and (vi). The statement and proof of (iv) put the two vectors in opposite orders.
~~~~

**Correction or proposal**

~~~~text
For the ordinary linear trace write \(\operatorname{Tr}(A)=\sum_j\langle e_j,Ae_j\rangle\). With this choice, (ii) reads \(\langle A,B\rangle_2=\operatorname{Tr}(A^*B)\), (iii) restricts to \(\langle A^*,X\rangle_2\), and (iv) uses \(\langle w_n,v_n\rangle\) as in its statement. Conjugate the original diagonal estimates throughout, retaining their absolute values.
~~~~

**Evidence**

~~~~text
In dimension one take \(A=iI=P_{i,1}\) as defined in A.21(v). Then \(\langle Ae,e\rangle=-i\), whereas \(\langle 1,i\rangle=i\) is the value in the statement of (iv).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Checked on 15 December 2026 against an image of the printed page (Anthropic Claude Opus 5.5 at effort max): pp. 84–86: "P\_{x,y}(z) = ⟨y, z⟩x"; Proposition A.22 defines "tr A := Σ\_{j∈J} ⟨Ae\_j, e\_j⟩"; (iv) states "tr A = Σ ⟨w\_n, v\_n⟩" and its proof ends "tr A = … = Σ ⟨v\_j, w\_j⟩".

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2123-03

## OA7-C6-2123-09

**Documented** · proof labels and scalar order of the ultraweak tests

Proposition A.22, pp. 85–87, statement P5722–5726, proof P5872–5914 and M6160–6164, M6340–6402.

*Version*  
K.-H. Neeb, Operator Algebras, 8 February 2017, FAU PDF. P denotes its plain electronic reading, M the mathematical index. The observations concern the text as indexed. The scalar product is linear in the second variable by P174–175 and M159. · 2017

**Reading or claim**

~~~~text
The statement labels the matrix estimate (viii), while the proof labels it (ix). The intervening proof (viii) treats ultraweak continuity with \(Xv_n\) in the conjugate-linear slot.
~~~~

**Correction or proposal**

~~~~text
Label the ultraweak comparison separately and match (viii) to the matrix estimate. For a linear functional use \(\sum_n\langle w_n,Xv_n\rangle\). In the positive case absorb \(\sqrt{\lambda_n}\) in a unit eigenvector for each nonzero eigenvalue. Use a finite list for finite rank or zero padding without calling zero an eigenvector.
~~~~

**Evidence**

~~~~text
For a single unit vector in the scalar space, the printed order sends multiplication by \(i\) to \(-i\). The estimate on vector norms uses only real quantities and is unaffected.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2123-09

## OA7-C6-2132-05

**Editorial** · omitted word

Appendix A.3 opening before A.3.1 p. 82, P5498 and M5859.

*Version*  
K.-H. Neeb, Operator Algebras, 8 February 2017, FAU author PDF. P denotes plain text and M denotes the mathematical reading. · 2017

**Reading or claim**

~~~~text
The introductory sentence begins “In subsection we”.
~~~~

**Correction or proposal**

~~~~text
Read “In this subsection we”.
~~~~

**Evidence**

~~~~text
The introductory phrase designates the present subsection.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2132-05

## OA7-C6-2132-03

**Editorial** · number agreement

Exercise A.7 opening p. 81, P5467–5469 and M5800.

*Version*  
K.-H. Neeb, Operator Algebras, 8 February 2017, FAU author PDF. P denotes plain text and M denotes the mathematical reading. · 2017

**Reading or claim**

~~~~text
The subject “inverse image” takes the plural verb “are”.
~~~~

**Correction or proposal**

~~~~text
Use “inverse images of compact subsets are compact”.
~~~~

**Evidence**

~~~~text
The statement quantifies over compact subsets.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2132-03
