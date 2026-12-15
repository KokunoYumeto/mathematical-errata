# Vu, D.-V. (2021, June 24). An introduction to pluripotential theory \[Lecture notes\].

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

5 documented

## PDE10-S10_GD236_VU_TRANSLATION_01

**Documented** · The translated derivative in convolution

Printed15 Lemma1.5.5 part(i), last display

*Version*  
06

**Reading or claim**

~~~~text
Writing \(g_x(y)=g(x-y)\), the last display of the proof of Lemma~1.5.5(i), p.~15, ends
\[
 D(T*g)(x)=\langle T,-Dg_x\rangle=\langle T,Dg\rangle.
\]
~~~~

**Correction or proposal**

~~~~text
Retain the translated argument:
\[
 D(T*g)(x)=\langle T,-D_y g_x(y)\rangle
          =\langle T(y),(Dg)(x-y)\rangle
          =(T*Dg)(x).
\]
The stated derivative identity in Lemma~1.5.5(i) is unchanged.
~~~~

**Evidence**

~~~~text
The last pairing drops the translated reflected argument. Let \(T=\delta_0\) on \(\mathbb C\), take a smooth compactly supported \(g(z)=\chi(z)|z|^2\) with \(\chi=1\) near the closed ball of radius two, and let \(D\) be differentiation in the first real coordinate. At \(x=1\), the left side is \(Dg(1)=2\), whereas \(\langle\delta_0,Dg\rangle=Dg(0)=0\). The previous pairing with \(-Dg_x\) is correct.
~~~~

**Scope**  
What still holds: Lemma1.5.5(i) retains the stated smoothness and differentiation identity for convolution. Its proof becomes consistent when the final distributional pairing retains the translated reflected derivative instead of the unshifted test function.

**Attribution**  
The constant-point distribution and compact quadratic test make these values two and zero. Both final readers verified that retaining the reflected translated argument repairs the display and leaves the derivative lemma unchanged. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_GD236\_VU\_TRANSLATION\_01

## PDE10-S10_GD236_VU_REFLECTION_03

**Documented** · The parity sign under reflection

Printed15 Lemma1.5.5 part(ii), derivative of the test-function Riemann sum and its limit

*Version*  
06

**Reading or claim**

~~~~text
In the proof of Lemma~1.5.5(ii), p.~15, the derivative of the test-function Riemann sum is printed as
\[
 D_y^\alpha\!\left(\pi^{-1}\varepsilon^{-2}\sum_{j\in A_\varepsilon}g(x_j-y)f(x_j)\right)
 =\pi^{-1}\varepsilon^{-2}\sum_{j\in A_\varepsilon}-(D^\alpha g)(x_j-y)f(x_j),
\]
and its displayed limit is
\[
 \int_{\mathbb C}-(D^\alpha g)(x-y)f(x)\,d\operatorname{Leb}(x).
\]
Thus a single negative sign is used for every multi-index \(\alpha\), separately from the incorrect mesh weight treated in the preceding finding.
~~~~

**Correction or proposal**

~~~~text
Use
\[
 D_y^\alpha g(x_j-y)=(-1)^{|\alpha|}(D^\alpha g)(x_j-y),
\]
both in the finite Riemann sum and in its limiting integral. With ordinary area quadrature,
\[
 D_y^\alpha\!\left(\varepsilon^2\sum_jg(x_j-y)f(x_j)\right)
 =\varepsilon^2\sum_j(-1)^{|\alpha|}(D^\alpha g)(x_j-y)f(x_j)
 \longrightarrow\int_{\mathbb C}(-1)^{|\alpha|}(D^\alpha g)(x-y)f(x)\,d\lambda(x).
\]
~~~~

**Evidence**

~~~~text
Already for \(\alpha=0\), the printed substitution changes a nonzero nonnegative test-function sum into its negative. For a second-order derivative the chain rule also gives a positive sign, not a negative one. Each derivative in \(y\) contributes one minus sign, so the correct factor depends on \(|\alpha|\). This error is distinct from the mesh-weight normalization and remains even if that coefficient is repaired.
~~~~

**Scope**  
What still holds: The differentiated test-function sums in Lemma1.5.5(ii) obey the usual parity-dependent reflection rule. With this sign and the separately corrected area weight, their derivative limits support the same convolution pairing proof; the lemma statement is unchanged.

**Attribution**

~~~~text
The independently inspected chain rule gives the parity factor \((-1)^{|\alpha|}\), not one negative sign for every multi-index. The zero-order case already contradicts the literal substitution; even positive order gives the same issue. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.
~~~~

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_GD236\_VU\_REFLECTION\_03

## PDE10-S10_GD236_VU_QUADRATURE_02

**Documented** · The area weight of a square grid

Printed15 Lemma1.5.5 part(ii), square-grid Riemann sum

*Version*  
06

**Reading or claim**

~~~~text
The proof of Lemma~1.5.5(ii), p.~15, describes squares of side \(\varepsilon\) and prints
\[
 \langle T*g,f\rangle
 =\pi^{-1}\lim_{\varepsilon\to0}\varepsilon^{-2}
   \sum_{j\in A_\varepsilon}(T*g)(x_j)f(x_j).
\]
~~~~

**Correction or proposal**

~~~~text
For ordinary Lebesgue area measure, replace the quadrature coefficient by the square area:
\[
 \langle T*g,f\rangle
 =\lim_{\varepsilon\to0}\varepsilon^2
   \sum_{j\in A_\varepsilon}(T*g)(x_j)f(x_j).
\]
Use the same coefficient in the following test-function Riemann sums. If a normalized area measure is chosen instead, its fixed normalization factor must be stated, but the power of the mesh remains positive two.
~~~~

**Evidence**

~~~~text
Let \(T\) be the constant distribution one, and choose \(g\in C_c^\infty(\mathbb C)\) with ordinary Lebesgue integral one. Then \(T*g=1\). For a nonnegative nonzero \(f\in C_c^\infty\), the left side is the finite positive number \(I=\int f\,d\lambda\). A square-grid Riemann sum satisfies \(\varepsilon^2\sum_jf(x_j)\to I\); the printed expression therefore grows like \(\pi^{-1}I\varepsilon^{-4}\), rather than converging to \(I\). This defect is in the quadrature normalization, not the convolution pairing identity being proved.
~~~~

**Scope**  
What still holds: Lemma1.5.5(ii) retains the convolution pairing identity. Replacing the inverse-square mesh factor by square area makes the finite sums genuine quadrature for the test integral; any fixed normalization of area must be applied consistently.

**Attribution**  
The printed inverse-square weight grows like the inverse fourth power of the mesh, while ordinary area requires its square. The final claim and repair distinguish this scaling error from any fixed choice of area normalization. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_GD236\_VU\_QUADRATURE\_02

## PDE10-S10_GD236_VU_HOLDER_05

**Documented** · The square roots in the convergence estimate

Printed23, Hölder display at the end of Theorem1.6.4 proof

*Version*  
06

**Reading or claim**

~~~~text
For \(p\geq1\), the final H\"older display in the proof of Theorem~1.6.4, p.~23, bounds
\[
 \int_K|u_j-u_\infty|^p\,d\lambda
 \leq\left(\int_K|u_j-u_\infty|\,d\lambda\right)^2
       \left(\int_K|u_j-u_\infty|^{2p-1}\,d\lambda\right)^2.
\]
~~~~

**Correction or proposal**

~~~~text
Apply Cauchy--Schwarz to the displayed factorization:
\[
 \int_K|u_j-u_\infty|^p\,d\lambda
 \leq\left(\int_K|u_j-u_\infty|\,d\lambda\right)^{1/2}
       \left(\int_K|u_j-u_\infty|^{2p-1}\,d\lambda\right)^{1/2}.
\]
If the second integral is uniformly bounded and the first tends to zero, this proves the required local \(L^p\) convergence.
~~~~

**Evidence**

~~~~text
Take a compact set of area one and the constant harmonic functions \(u_j=1/j\), \(u_\infty=0\), with \(j\geq2\). The left side is \(j^{-p}\); the printed right side is \(j^{-4p}\), which is strictly smaller. The source's preceding factorization into powers \(1/2\) and \(p-1/2\) instead requires square roots of the two integrals. The local integral proof and the higher-integrability conclusion are not changed by this correction.
~~~~

**Scope**  
What still holds: The final convergence estimate in Theorem1.6.4 follows from Cauchy--Schwarz with square roots. Given the earlier uniform higher-integrability bound, the corrected product tends to zero as intended; the direct local integral convergence argument does not depend on the erroneous displayed powers.

**Attribution**

~~~~text
Both separate calculations test the printed integral powers on a constant positive difference on a set of area one. The final concrete sequence gives \(j^{-p}\) on the left and \(j^{-4p}\) on the printed right, contradicting the inequality. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.
~~~~

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_GD236\_VU\_HOLDER\_05

## PDE10-S10_GD236_VU_SELECTION_04

**Documented** · Selecting the indices that violate collapse

Printed23, first paragraph continuing Theorem1.6.4 proof

*Version*  
06

**Reading or claim**

~~~~text
The proof of Theorem~1.6.4, p.~23, says that failure of locally uniform convergence to \(-\infty\) means there are a compact \(K\), points \(z_j\in K\), and one constant \(C\) such that \(u_j(z_j)\geq-C\) for every original index \(j\).
~~~~

**Correction or proposal**

~~~~text
First choose a compact \(K\), a finite \(C\), strictly increasing indices \(j_k\), and \(z_k\in K\) such that \(u_{j_k}(z_k)\geq-C\). Relabel that selected sequence before extracting convergent seed points and propagating local integral bounds. The compactness conclusion remains a subsequence conclusion; no assertion is made for discarded indices.
~~~~

**Evidence**

~~~~text
On a connected disc take the harmonic functions \(u_j=-j\) for odd \(j\), and \(u_j=0\) for even \(j\). They have common upper bound zero and do not tend locally uniformly to \(-\infty\), because of the even indices. Yet no compact set and finite \(C\) can give the claimed lower seed for all odd indices. The failure-of-collapse hypothesis gives infinitely many suitable indices, not every original index.
~~~~

**Scope**  
What still holds: The compactness alternative in Theorem1.6.4 remains a valid subsequence theorem. Selecting and relabeling the infinitely many violating indices supplies finite seeds and subsequent local integral bounds only for that selected sequence, without asserting them for every discarded original index.

**Attribution**  
The alternating harmonic sequence with even terms zero and odd terms tending to negative infinity disproves a finite lower seed for every original index. Relabeling only the selected violating indices preserves the actual compactness alternative and prevents an unsupported full-sequence assertion. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_GD236\_VU\_SELECTION\_04
