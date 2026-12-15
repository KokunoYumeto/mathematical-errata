# Introduction to Tensor Products of Banach Spaces

Raymond A. Ryan

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

14 documented

## OA7-C7-2215-02

**Documented** · approximating-operator label changes after its definition

Example4.2, complete concluding paragraph, printedp.73.

*Version*  
Ryan, R. A. (2002). Introduction to Tensor Products of Banach Spaces. Springer. DOI10.1007/978-1-4471-3903-4. · 2002 · Springer Monographs in Mathematics · DOI 10.1007/978-1-4471-3903-4

**Reading or claim**

~~~~text
The finite-rank map is defined as \(S:C(K)\to C(K)\) with \(Sf=\sum_i f(t_i)g_i\), but the concluding sentence and error estimate switch to \(T\), without defining a new operator.
~~~~

**Correction or proposal**

~~~~text
Replace both concluding occurrences of \(T\) by \(S\). Its range lies in the span of the finitely many \(g_i\), and the same displayed estimate proves the required approximation.
~~~~

**Evidence**

~~~~text
The construction and the partition-of-unity estimate concern \(S\): \(f(t)-Sf(t)=\sum_i g_i(t)(f(t)-f(t_i))\). Each nonzero summand uses points in the same covering set, so its modulus is bounded by the chosen common tolerance. There is no separate map \(T\) in this example to which that estimate applies.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2215-02

## OA7-C7-2215-04

**Documented** · wrong vector label in the basis projection

Example4.4, definition of the finite-rank partial-sum operator, printedp.73.

*Version*  
Ryan, R. A. (2002). Introduction to Tensor Products of Banach Spaces. Springer. DOI10.1007/978-1-4471-3903-4. · 2002 · Springer Monographs in Mathematics · DOI 10.1007/978-1-4471-3903-4

**Reading or claim**

~~~~text
The basis is denoted by \((e_i)\), with coordinate functionals \(e_i^*\), but the partial-sum formula prints \(P_nx=\sum_{i=1}^n e_i^*(x)x_i\). No corresponding vector family \((x_i)\) is defined in that example.
~~~~

**Correction or proposal**

~~~~text
Replace \(x_i\) by \(e_i\) in the formula. The range is then contained in the span of the first \(n\) basis vectors, and the partial sums converge to every \(x\) by the Schauder-basis hypothesis.
~~~~

**Evidence**

~~~~text
The subsequent convergence assertion is the defining partial-sum convergence for the given Schauder basis. It applies to \(\sum_{i=1}^n e_i^*(x)e_i\). An unrelated vector sequence would not have that property, so the printed vector label cannot be supplied by the preceding basis definition.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2215-04

## OA7-C7-2215-05

**Documented** · incorrect normalization in an averaging operator

Example4.5, first displayed averaging-operator formula and its following norm/fixed-point claims, printedp.74.

*Version*  
Ryan, R. A. (2002). Introduction to Tensor Products of Banach Spaces. Springer. DOI10.1007/978-1-4471-3903-4. · 2002 · Springer Monographs in Mathematics · DOI 10.1007/978-1-4471-3903-4

**Reading or claim**

~~~~text
The displayed coefficient is \(\mu(A_i)^{-1/p}\int_{A_i}f\,d\mu\). With the unnormalized indicator \(\chi_{A_i}\), the averaging coefficient must instead be \(\mu(A_i)^{-1}\int_{A_i}f\,d\mu\). The printed formula need not be a contraction or fix simple functions subordinate to the partition.
~~~~

**Correction or proposal**

~~~~text
Use the actual averages \(\mu(A_i)^{-1}\int_{A_i}f\,d\mu\). Hölder gives \(\mu(A_i)|\mu(A_i)^{-1}\int_{A_i}f\,d\mu|^p\le\int_{A_i}|f|^p\,d\mu\); summing over disjoint cells proves contraction. A simple function constant on these cells is fixed, restoring the subsequent convergence argument.
~~~~

**Evidence**

~~~~text
Take a one-point measure space with total measure \(4\), \(p=2\), the single-cell family \(A=\{\Omega\}\), and \(f=1\). The displayed map sends \(f\) to \(4^{-1/2}\cdot4=2\), so its operator norm on this one-dimensional \(L^2\) space is \(2\), not \(1\), and it does not fix \(f\). The same partition is already its only nonempty refinement.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2215-05

## OA7-C7-2215-06

**Documented** · missing measure factor in the displayed Hölder inequality

Example4.5, first sentence following the averaging-operator display, printedp.74.

*Version*  
Ryan, R. A. (2002). Introduction to Tensor Products of Banach Spaces. Springer. DOI10.1007/978-1-4471-3903-4. · 2002 · Springer Monographs in Mathematics · DOI 10.1007/978-1-4471-3903-4

**Reading or claim**

~~~~text
The text prints \(\int_{A_i}|f|\,d\mu\le(\int_{A_i}|f|^p\,d\mu)^{1/p}\) for a set of arbitrary finite positive measure. The factor \(\mu(A_i)^{1-1/p}\) is missing when \(p>1\).
~~~~

**Correction or proposal**

~~~~text
Use \(\int_{A_i}|f|\,d\mu\le\mu(A_i)^{1-1/p}(\int_{A_i}|f|^p\,d\mu)^{1/p}\). For \(p=1\) the factor is \(1\). Since each measure is positive and finite, this proves the required local integrability and supplies the corrected contraction estimate for the actual average.
~~~~

**Evidence**

~~~~text
On the one-point space of measure \(4\), with \(p=2\) and \(f=1\), the printed inequality becomes \(4\le2\). Thus finite measure alone does not justify the displayed numerical estimate.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2215-06

## OA7-C7-2215-08

**Documented** · strict inequality incorrectly retained after a closed-set limit

Lemma4.11(a), final sentence of the completeness proof, printedp.78.

*Version*  
Ryan, R. A. (2002). Introduction to Tensor Products of Banach Spaces. Springer. DOI10.1007/978-1-4471-3903-4. · 2002 · Springer Monographs in Mathematics · DOI 10.1007/978-1-4471-3903-4

**Reading or claim**

~~~~text
After passing to the limit in \(z_n-z_m\in\delta K\), the proof obtains \(z_n\in\delta K\), but then prints \(\|z_n\|_K<\delta\). Membership in the closed set \(\delta K\) gives only \(\|z_n\|_K\le\delta\).
~~~~

**Correction or proposal**

~~~~text
Replace the concluding strict inequality by \(\|z_n\|_K\le\delta\). The proof had selected the subsequence with \(\|z_n\|_K>\delta\), so this corrected weak inequality already gives the required contradiction. The completeness conclusion is unaffected.
~~~~

**Evidence**

~~~~text
The local strict-limit inference can fail even when every preceding difference has gauge below \(\delta\): take \(K\) to be the closed unit disk in \(\mathbb C\), \(\delta=1\), and \(z_m=1/m\). Then \(|z_n-z_m|<1\) for all positive \(n,m\), and \(z_m\to0\), but \(z_1=1\) lies on the boundary of \(K\). This tests only the strict-limit inference, not the inconsistent full contradiction branch of the proof.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2215-08

## OA7-C6-2124-09

**Documented** · zero spaces and the null-vector variant

Normalized series after Proposition 2.8, pp. 21–22, lines 1210–1225.

*Version*  
R. A. Ryan, Introduction to Tensor Products of Banach Spaces (2002), indexed DjVu text. These notes concern the electronic reading and its implicit conventions only. · 2002 · Springer Monographs in Mathematics · DOI 10.1007/978-1-4471-3903-4

**Reading or claim**

~~~~text
The version with unit factors needs a convention when one factor space is zero. The following version with both factors tending to zero and summable coefficients uses a slowly growing weight.
~~~~

**Correction or proposal**

~~~~text
Allow the empty expansion for a zero space. For the null-vector variant multiply the coefficient by \(b_n\) and both vectors by \(b_n^{-1/2}\). Every tensor and every cost is preserved, and the new coefficients are summable.
~~~~

**Evidence**

~~~~text
No unit vector exists in the zero space. In the nonzero case start with unit factors and summable coefficients \(\lambda_n\). Choose strictly increasing cutoffs \(N_k\) with \(\sum_{n\ge N_k}|\lambda_n|<2^{-k}\), and set \(b_n=1+\#\{k:N_k\le n\}\). Then \(b_n\to\infty\) and \(\sum_n b_n|\lambda_n|\le\sum_n|\lambda_n|+1\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2124-09

## OA7-C7-2215-09

**Documented** · historical attribution error, with the mathematical assertion preserved

Printed p.74, paragraph preceding Proposition4.6; printed p.76, paragraph following Corollary4.7.

*Version*  
Ryan, R. A. (2002). Introduction to Tensor Products of Banach Spaces. Springer. · 2002 · Springer Monographs in Mathematics · DOI 10.1007/978-1-4471-3903-4

**Reading or claim**

~~~~text
Ryan attributes the failure of the approximation property for \(\mathcal L(\ell_2,\ell_2)\) to Enflo on p.74 and repeats that attribution on p.76. The specific result for the full bounded-operator space is due to Szankowski.
~~~~

**Correction or proposal**

~~~~text
Replace the author attribution for \(\mathcal L(\ell_2,\ell_2)\) in both Ryan passages by Szankowski, citing the 1981 Acta Mathematica paper. Retain Enflo’s credit for the first Banach-space counterexample in 1973. The displayed duality discussion and the approximation-property assertions in Ryan are unchanged.
~~~~

**Evidence**

~~~~text
Szankowski’s primary 1981 paper has the title \(B(H)\) does not have the approximation property. Its p.89 introduction identifies the operator-space result as the result proved in that paper, then separately credits Enflo with the first Banach-space counterexample. Its reference[2] identifies Enflo’s 1973 Acta Mathematica paper. The actual Enflo introduction and Theorem1 concern the earlier reflexive counterexample. These exact primary passages distinguish the two contributions without auditing Szankowski’s full proof or inferring any failure of the theorem stated by Ryan.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2215-09

## OA7-C6-2124-08

**Documented** · cost after a general quotient map

Proposition 2.8 p. 21, concluding line 1203.

*Version*  
R. A. Ryan, Introduction to Tensor Products of Banach Spaces (2002), indexed DjVu text. These notes concern the electronic reading and its implicit conventions only. · 2002 · Springer Monographs in Mathematics · DOI 10.1007/978-1-4471-3903-4

**Reading or claim**

~~~~text
The cost of the image presentation is equated to the norm of the lift. For an arbitrary quotient the available estimate is an upper bound.
~~~~

**Correction or proposal**

~~~~text
Use \(\sum_j\|Qe_j\|\|v_j\|\le\sum_j\|v_j\|=\pi(v)\), sufficient for the conclusion. Equality is also available by explicitly using the canonical unit-sphere quotient for a nonzero target.
~~~~

**Evidence**

~~~~text
Let \(Q:\ell^1_2\to\mathbb C\) be first-coordinate projection, take the second space scalar and lift \(u=1\) by \(v=(1,t)\), where \(0<t<\varepsilon\). The lift meets the strict near-minimal condition. Its norm is \(1+t\), while the sum of products of the image factors is one.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2124-08

## OA7-C6-2124-07

**Documented** · identity letter and the support

Proposition 2.8 p. 21, lines 1195–1203.

*Version*  
R. A. Ryan, Introduction to Tensor Products of Banach Spaces (2002), indexed DjVu text. These notes concern the electronic reading and its implicit conventions only. · 2002 · Springer Monographs in Mathematics · DOI 10.1007/978-1-4471-3903-4

**Reading or claim**

~~~~text
The indexing letter is repeated for the identity, which is then written with a different letter. A countable support can also be finite or empty.
~~~~

**Correction or proposal**

~~~~text
Write \(I_Y\) consistently for the identity on the second space. Enumerate a finite support just once and use zero pairs to extend the resulting series if needed.
~~~~

**Evidence**

~~~~text
In the zero tensor case the zero lift has empty support. A singleton support cannot be enumerated injectively over all positive integers.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2124-07

## OA7-C7-2215-01

**Documented** · wrong hypothesis label in a proof

Proposition4.1, proof of(i) implies(ii), printedp.72.

*Version*  
Ryan, R. A. (2002). Introduction to Tensor Products of Banach Spaces. Springer. DOI10.1007/978-1-4471-3903-4. · 2002 · Springer Monographs in Mathematics · DOI 10.1007/978-1-4471-3903-4

**Reading or claim**

~~~~text
The proof invokes condition (a), but the proposition labels its three hypotheses (i), (ii) and (iii). The required assumption is (i).
~~~~

**Correction or proposal**

~~~~text
Replace the local reference to (a) by (i). The stated estimate and the correct composition \(TR\) remain unchanged.
~~~~

**Evidence**

~~~~text
The selected finite-rank \(R:X\to X\) approximates the identity on the compact set \(K\), which is precisely condition (i). No condition (a) is defined in that proposition. The adjacent composition \(S=TR\) is correctly typed for \(T:X\to Y\) and is not part of this finding.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2215-01

## OA7-C7-2215-03

**Documented** · zero-bound boundary qualification in a denominator

Proposition4.3, the choice of the net radius in its proof, printedp.73.

*Version*  
Ryan, R. A. (2002). Introduction to Tensor Products of Banach Spaces. Springer. DOI10.1007/978-1-4471-3903-4. · 2002 · Springer Monographs in Mathematics · DOI 10.1007/978-1-4471-3903-4

**Reading or claim**

~~~~text
The proof sets \(C=\sup_\alpha\|T_\alpha\|\) and then chooses \(\delta=\min\{\varepsilon/3,\varepsilon/(3C)\}\), without separating \(C=0\). Under a convention that admits the zero Banach space, the written quotient may be undefined.
~~~~

**Correction or proposal**

~~~~text
Separate the trivial space \(X=\{0\}\), or put \(C'=\max\{1,C\}\) and use \(\delta=\min\{\varepsilon/3,\varepsilon/(3C')\}\). The same three-term estimate then applies without any zero denominator.
~~~~

**Evidence**

~~~~text
If \(X=\{0\}\), the constant net of zero maps satisfies every stated approximation and uniform-boundedness assumption, with \(C=0\). Thus the displayed radius contains division by zero. Conversely, under the theorem hypotheses, \(C=0\) forces every \(T_\alpha=0\), and the assumed convergence \(T_\alpha x\to x\) forces \(X=\{0\}\). The theorem itself is unaffected.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2215-03

## OA7-C7-2215-07

**Documented** · wrong condition label in the tensor-kernel argument

Proposition4.6, proof of(iv) implies(iii), printedp.75.

*Version*  
Ryan, R. A. (2002). Introduction to Tensor Products of Banach Spaces. Springer. DOI10.1007/978-1-4471-3903-4. · 2002 · Springer Monographs in Mathematics · DOI 10.1007/978-1-4471-3903-4

**Reading or claim**

~~~~text
The proof says that the tensor satisfies the conditions in (c), but the proposition uses the labels (i) through(iv). At this point it is assuming the hypothesis of (iii).
~~~~

**Correction or proposal**

~~~~text
Replace (c) by (iii). The two scalar evaluations and the ensuing application of (iv) are unchanged.
~~~~

**Evidence**

~~~~text
The displayed zero vector series \(\sum_n\varphi(x_n)y_n=0\), for each \(\varphi\in X^*\), is the condition in (iii). Pairing it against every \(\psi\in Y^*\) gives the condition needed for (iv), which then implies that the tensor is zero. There is no condition (c) in the proposition.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2215-07

## OA7-C7-2201-01

**Documented** · local tail-index slip in the pointwise-convergence estimate

Section2.3, Proposition2.15 (Pettis measurability theorem), proof of(iii) implies(i), printedp27, final inequality before the proof-end square; full setup and proofpp25–27.

*Version*  
Ryan, R. A. (2002). Introduction to tensor products of Banach spaces. Springer. https://doi.org/10.1007/978-1-4471-3903-4 · 2002 · Springer Monographs in Mathematics · DOI 10.1007/978-1-4471-3903-4

**Reading or claim**

~~~~text
After fixing an eventual tail index \(n\) with \(\omega\notin C_k\) for every \(k\ge n\), the final estimate prints \(\|f(\omega)-h_n(\omega)\|<1/k\le1/n\) for every \(k\ge n\). The earlier estimate outside \(C_k\) is for \(h_k\), not the fixed \(h_n\).
~~~~

**Correction or proposal**

~~~~text
Replace \(h_n\) by \(h_k\) in the final estimate. The tail exceptional set is \(C=\bigcap_N\bigcup_{k\ge N}C_k\), and \(\mu(C)\le\sum_{k\ge N}2^{-k}\) for every \(N\), so \(\mu(C)=0\). For \(\omega\notin C\), choose \(N\) with \(\omega\notin C_k\) for every \(k\ge N\). Then \(\|f(\omega)-h_k(\omega)\|<1/k\le1/N\) for every \(k\ge N\), proving \(h_k(\omega)\to f(\omega)\). This corrects one index; the Pettis measurability theorem and the simple-function construction remain unchanged.
~~~~

**Evidence**

~~~~text
Take a complete one-point probability space, \(X=Y=\mathbb C\), and \(f=0\). Enumerate the dense set \(\mathbb Q(i)\setminus\{0\}\) with \(y_1=1/4\). For each \(n\), let \(j_n\) be the first index with \(|y_{j_n}|<1/n\), and choose the source truncation \(m_n=j_n\). The only nonempty partition cell is \(F_{j_n}^n=\Omega\), so every \(C_n\) is empty and \(h_n=y_{j_n}\ne0\). In particular \(h_1=1/4\); the printed estimate at \(n=1,k=5\) would give \(1/4<1/5\). More generally no fixed \(n\) can satisfy its claimed bound for all arbitrarily large \(k\), because \(h_n\ne0\). All the source construction requirements and measure bounds hold.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2201-01

## OA7-C6-2124-10

**Documented** · the induced map in the quotient criterion

§2.1, quotient operators, p. 18, lines 1075–1080 immediately before Proposition 2.5.

*Version*  
R. A. Ryan, Introduction to Tensor Products of Banach Spaces (2002), indexed electronic transcription at (the address of the copy read is not printed) . The observations concern the reading available there. · 2002 · Springer Monographs in Mathematics · DOI 10.1007/978-1-4471-3903-4

**Reading or claim**

~~~~text
An isometric isomorphism of the codomain with the domain modulo the kernel must refer to the isomorphism induced by the given surjection. An abstract isometry alone does not express the metric quotient property.
~~~~

**Correction or proposal**

~~~~text
For a surjective bounded linear \(Q:Z\to Y\), require \(z+\ker Q\mapsto Qz\) to be an isometry from the quotient onto \(Y\). Its norm identity is exactly the infimum over the fiber in the definition.
~~~~

**Evidence**

~~~~text
On the scalar field let \(Q=2I\). The quotient by its kernel and the target are identical normed spaces, yet the only lift of 1 has norm one half. The open unit ball maps onto the ball of radius two.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2124-10
