# Introduction to Tensor Products of Banach Spaces

Raymond A. Ryan

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

27 documented

## OA7-C6-2113-06

**Documented** · electronic reading

Example 2.10 p. 23, lines 1277–1293.

*Version*  
Springer 2002. Indexed electronic reading only. No claim about the printed glyphs. · 2002 · Springer Monographs in Mathematics · DOI 10.1007/978-1-4471-3903-4

**Reading or claim**

~~~~text
The extracted first comparison is a dash. The dual comparison looks strict and changes the letter of the tensor.
~~~~

**Correction or proposal**

~~~~text
First bound \(\pi(u)\) above by \(\sum |a_n|\). Then use \(\pi(u)\ge |B(u)|=\sum |a_n|\) with the same \(u\) and arbitrary unit phase at zero.
~~~~

**Evidence**

~~~~text
For \(u=e_1\otimes e_1\) the cost and the bilinear test are both one. Strict separation would be impossible.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2113-06

## OA7-C6-2124-06

**Documented** · strict signs in the electronic summability estimates

Example 2.6 pp. 19–20, lines 1113–1160.

*Version*  
R. A. Ryan, Introduction to Tensor Products of Banach Spaces (2002), indexed DjVu text. These notes concern the electronic reading and its implicit conventions only. · 2002 · Springer Monographs in Mathematics · DOI 10.1007/978-1-4471-3903-4

**Reading or claim**

~~~~text
The indexed text uses several strict signs where equality can occur, including the elementary sequence estimate and the two comparisons with the projective norm.
~~~~

**Correction or proposal**

~~~~text
The elementary coordinate sum equals the product of the norms. Use non-strict inequalities for the bounds on the map, its truncation errors, its inverse and the tails. Together they yield an isometry.
~~~~

**Evidence**

~~~~text
For a unit vector \(x\) the tensor \(e_1\otimes x\) has coordinate sum one and projective norm one. A truncation at any positive length has zero remainder.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2124-06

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

## OA7-C6-2124-05

**Documented** · quotient estimate and variable

Proposition 2.5 p. 19, lines 1093–1100.

*Version*  
R. A. Ryan, Introduction to Tensor Products of Banach Spaces (2002), indexed DjVu text. These notes concern the electronic reading and its implicit conventions only. · 2002 · Springer Monographs in Mathematics · DOI 10.1007/978-1-4471-3903-4

**Reading or claim**

~~~~text
The transcription puts the target symbol at the end of the first norm bound and again inside the lift infimum. A strict comparison is also visible at the start of the bound.
~~~~

**Correction or proposal**

~~~~text
Use \(\pi(u)\le\|Q\|\|R\|\pi(v)\le\pi(v)\) and take the infimum of \(\pi(v)\) over the lifts. The second inequality accommodates zero target spaces. Before using strict relative bounds for each factor omit zero terms or lift a zero vector by zero.
~~~~

**Evidence**

~~~~text
Take \(Q:\ell^1_2\to\mathbb C\) to be first-coordinate projection and \(R\) the scalar identity. With target \(u=1\) the lift \(v=(1,1)\) has norm two, while the lift \((1,0)\) has norm one. Strict comparison with every lift fails and a constant target norm under the infimum would prove nothing.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2124-05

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

## OA7-C6-2113-08

**Documented** · electronic reading and zero case

Proposition 3.2 p. 47, proof, lines 2260–2270.

*Version*  
Springer 2002. Indexed electronic reading only. No claim about the printed glyphs. · 2002 · Springer Monographs in Mathematics · DOI 10.1007/978-1-4471-3903-4

**Reading or claim**

~~~~text
The upper estimate changes \(u\) to \(v\) in the extraction. Strict lower estimates include the possible zero map and the upper bound for the selected pure tensor appears strict.
~~~~

**Correction or proposal**

~~~~text
Use \(u\) throughout. For \(0<\delta<1\) choose vectors in the two balls attaining at least \(1-\delta\) times each operator norm and use non-strict estimates. Let \(\delta\) decrease to zero.
~~~~

**Evidence**

~~~~text
If \(S=0\), no image norm exceeds \((1-\delta)\|S\|\). A pair of unit inputs has tensor norm exactly one.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2113-08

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

## OA7-C6-2110-13

**Documented** · strict bound with zero factors in the electronic text

§2.1 p. 16, Proposition 2.1, paragraph on nondegeneracy, indexed lines 973–978.

*Version*  
Springer 2002, indexed electronic reproduction only. No print attribution. · 2002 · Springer Monographs in Mathematics · DOI 10.1007/978-1-4471-3903-4

**Reading or claim**

~~~~text
The estimate is extracted with strict upper bound \(\varepsilon\|\varphi\|\|\psi\|\) for every pair of test functionals.
~~~~

**Correction or proposal**

~~~~text
Use a non-strict inequality. Strictness needs both tests nonzero. Letting the positive tolerance tend to zero is unchanged.
~~~~

**Evidence**

~~~~text
If either vanishes the assertion would require \(0<0\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2110-13

## OA7-C6-2112-01

**Documented** · finite factors and completeness

§2.1 p. 17, lines 995–1000, immediately after Proposition 2.1.

*Version*  
R. A. Ryan, Introduction to Tensor Products of Banach Spaces (2002), indexed DjVu transcription. No assertion about the printed typography. · 2002 · Springer Monographs in Mathematics · DOI 10.1007/978-1-4471-3903-4

**Reading or claim**

~~~~text
The indexed assertion of incompleteness unless both factors are finite-dimensional is too strong when a single factor has finite dimension. The conjunction is important, apart from the evident OCR substitution of ate for are.
~~~~

**Correction or proposal**

~~~~text
Say that the normed product need not be complete. If either factor is finite dimensional, including zero, the existing normed product of Banach spaces is complete.
~~~~

**Evidence**

~~~~text
Take \(X=\mathbb C\), \(Y=\ell^2\). Every algebraic tensor is uniquely \(1\otimes y\). By Proposition 2.1 its projective norm is \(\|y\|\), so the algebraic product is already complete. More generally for a finite basis \(e_j\) in \(X\) with dual coordinates \(e_j^*\), write \(u=\sum_j e_j\otimes y_j\). Then \(\|y_j\|\le\|e_j^*\|\pi(u)\) by contraction on the first factor, and \(\pi(u)\le\sum_j\|e_j\|\|y_j\|\). These bounds give completeness by coordinate convergence.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2112-01

## OA7-C6-2112-02

**Documented** · convex hull and closed convex hull in OCR

§2.1 p. 17, notation and Proposition 2.2, indexed lines 1006–1020.

*Version*  
R. A. Ryan, Introduction to Tensor Products of Banach Spaces (2002), indexed DjVu transcription. No assertion about the printed typography. · 2002 · Springer Monographs in Mathematics · DOI 10.1007/978-1-4471-3903-4

**Reading or claim**

~~~~text
The electronic text garbles the words is and hull and renders the symbols for a convex hull and its closure identically. The proof uses positive coefficients of total mass less than one.
~~~~

**Correction or proposal**

~~~~text
Use \(\operatorname{co}(S)\) and \(\overline{\operatorname{co}}(S)\) distinctly. Allow the zero tensor separately and add the unused mass at zero before passing to closure.
~~~~

**Evidence**

~~~~text
For the real singleton tensor space, the convex hull of the open interval \((0,1)\) is itself and its closure also contains its endpoints. In the tensor ball proof the missing mass in the sum can be assigned to zero, which belongs to the generating set.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2112-02

## OA7-C6-2110-14

**Documented** · other non-strict bounds in the indexed text

§2.1 pp. 15–16, (2.1), homogeneity, triangle and pure-tensor estimates, lines 939–944, 961–964, 971–972, 981, 985–989.

*Version*  
Springer 2002, indexed electronic reproduction only. No print attribution. · 2002 · Springer Monographs in Mathematics · DOI 10.1007/978-1-4471-3903-4

**Reading or claim**

~~~~text
Several non-strict bounds appear strict, including both directions that lead to equalities.
~~~~

**Correction or proposal**

~~~~text
Read the inequalities bounding an infimum by any candidate, the inequalities after taking infima or removing the tolerance, and the bounds for norm-one product tests as non-strict. Keep strictness for chosen positive-error approximations.
~~~~

**Evidence**

~~~~text
The zero tensor contradicts strict homogeneity and the strict pure-tensor comparison. A nonzero scalar elementary tensor with both vectors one also realizes equality in the product test.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2110-14

## OA7-C6-2124-11

**Documented** · electronic omission at a transition

§2.1, p. 21, lines 1177–1184 between Example 2.6 and Proposition 2.7.

*Version*  
R. A. Ryan, Introduction to Tensor Products of Banach Spaces (2002), indexed electronic transcription at (the address of the copy read is not printed) . The observations concern the reading available there. · 2002 · Springer Monographs in Mathematics · DOI 10.1007/978-1-4471-3903-4

**Reading or claim**

~~~~text
The sentence introducing the contrasting case ends immediately before naming the factor. The following proposition and proof resolve the omission.
~~~~

**Correction or proposal**

~~~~text
Read the case of a fixed factor \(\ell^1(I)\) and a subspace in the other factor, as stated in Proposition 2.7. This is not a general assertion about subspaces of \(\ell^1(I)\).
~~~~

**Evidence**

~~~~text
Example 2.6 identifies the projective product with \(\ell^1(I)\) with vector-valued summable families. Restricting each coordinate to a closed subspace leaves the norm sum unchanged.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2124-11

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

## OA7-C6-2120-06

**Documented** · strict signs and distinction between a form and its linearization

§2.2 p. 22, before Theorem 2.9 and in the norm comparison, lines 1229–1250.

*Version*  
R. A. Ryan, Introduction to Tensor Products of Banach Spaces (2002), indexed DjVu transcription only. These are not ascriptions to the printed pages. · 2002 · Springer Monographs in Mathematics · DOI 10.1007/978-1-4471-3903-4

**Reading or claim**

~~~~text
The electronic text gives strict inequalities including the bound for all vector pairs and the two opposite norm estimates. Several occurrences of the linearization are indistinguishable from the bilinear map.
~~~~

**Correction or proposal**

~~~~text
Use \(\le\) in the bounds and distinguish \(B(x,y)\) from \(\widetilde B(x\otimes y)\). The two-sided comparison gives \(\|\widetilde B\|=\|B\|\).
~~~~

**Evidence**

~~~~text
Setting either argument equal to zero gives \(0<0\). Both strict norm comparisons cannot hold, and the next conclusion is norm equality.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2120-06

## OA7-C6-2120-07

**Documented** · missing evaluation formula and damaged dual symbols in OCR

§2.2, pp. 23–24, first pairing and (2.3), then operator form of the duality, lines 1264–1268 and 1305–1323.

*Version*  
R. A. Ryan, Introduction to Tensor Products of Banach Spaces (2002), indexed DjVu transcription only. These are not ascriptions to the printed pages. · 2002 · Springer Monographs in Mathematics · DOI 10.1007/978-1-4471-3903-4

**Reading or claim**

~~~~text
The transcription jumps past the formula for the action of the form. It distorts the star symbols and pairings on the next page.
~~~~

**Correction or proposal**

~~~~text
For \(q=\sum x_i\otimes y_i\) use \(\sum B(x_i,y_i)=\sum(Sx_i)(y_i)=\sum(Ty_i)(x_i)\), where \(S:X\to Y^*\) and \(T:Y\to X^*\). This agrees with Takesaki I, (6) and (6*).
~~~~

**Evidence**

~~~~text
An elementary input has scalar value \(B(x,y)\). Fixing \(x\) gives a functional on \(Y\), while fixing \(y\) gives one on \(X\). The supremum over the open unit ball in the indexed display has the same value as over the closed ball by radial approximation.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2120-07

## OA7-C6-2113-07

**Documented** · electronic reading

§3.1 pp. 45–46, (3.1)–(3.2), Proposition 3.1(a), lines 2192–2249.

*Version*  
Springer 2002. Indexed electronic reading only. No claim about the printed glyphs. · 2002 · Springer Monographs in Mathematics · DOI 10.1007/978-1-4471-3903-4

**Reading or claim**

~~~~text
The operator norm sentence reads nerms. Extracted supremum signs and limits are fragmented and the comparison in (a) reads strict.
~~~~

**Correction or proposal**

~~~~text
Read norms. Use absolute values inside the supremum over both dual balls and \(\varepsilon(u)\le\pi(u)\).
~~~~

**Evidence**

~~~~text
Product tests on a unit coordinate tensor realize both norms, ruling out strict inequality. Taking one supremum at a time gives the two operator norms.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2113-07

## OA7-C6-2116-14

**Documented** · weak inequalities in the extraction

§6.1 pp. 127–128, indexed lines 5591–5628.

*Version*  
R. A. Ryan, Introduction to Tensor Products of Banach Spaces, 2002. Electronic DjVu reading only. · 2002 · Springer Monographs in Mathematics · DOI 10.1007/978-1-4471-3903-4

**Reading or claim**

~~~~text
The electronic definition and proposition render several bounds as strict and some symbols for the two norms are distorted.
~~~~

**Correction or proposal**

~~~~text
Use \(\lambda\le\beta\le\gamma\) for reasonable cross norms. Use non-strict upper bounds in the definition and the corresponding cost estimates.
~~~~

**Evidence**

~~~~text
On the zero tensor both norms are zero, and on a pure tensor the two extreme norms coincide. Strict comparison contradicts part (b).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2116-14
