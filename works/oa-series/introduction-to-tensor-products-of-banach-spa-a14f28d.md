# Introduction to Tensor Products of Banach Spaces

Raymond A. Ryan

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

6 documented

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
