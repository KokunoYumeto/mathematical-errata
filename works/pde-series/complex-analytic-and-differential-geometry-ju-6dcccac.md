# Complex analytic and differential geometry (June21 version)

Demailly, J.-P.

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

7 documented

## PDE10-S10_FR224_DEMAILLY_BM_SIGN_01

**Documented** · Kernel sign and dimension-one proof endpoint

Demailly(2012),printed26,(3.23)and proof of(3.24),with printed21 Corollary(3.4)

*Version*  
06 · 2012

**Reading or claim**

~~~~text
Equation(3.23) uses \((-1)^j\) in the Bochner--Martinelli kernel, with the printed coefficient \(c_n\), while Lemma(3.24) asserts \(d^{\prime\prime}k_{\mathrm{BM}}=\delta_0\). Under the printed orientation this kernel has the opposite sign. Its proof also uses a denominator \(n-1\), requiring a separate planar case.
~~~~

**Correction or proposal**

~~~~text
Replace \((-1)^j\) in(3.23) by \((-1)^{j-1}\), equivalently negate the printed kernel. Change the first displayed derivative coefficient in the proof of(3.24) to positive. Retain the second and final lines for \(n>1\), and prove \(n=1\) separately using Corollary(3.4). These changes use the source\textquotesingle s stated orientation and yield \(d^{\prime\prime}k_{\mathrm{BM}}=\delta_0\).
~~~~

**Evidence**

~~~~text
For \(n=1\), the printed kernel is \(k_{\mathrm{BM}}=-dz/(2\pi i z)\). Corollary(3.4) gives \(\partial_{\bar z}(1/z)=\pi\delta_0\); since \(d\bar z\wedge dz=2i\,dA\), differentiation gives \(d^{\prime\prime}k_{\mathrm{BM}}=-\delta_0\), contrary to(3.24). More generally, write \(D=dz_1\wedge\cdots\wedge dz_n\wedge d\bar z_1\wedge\cdots\wedge d\bar z_n\). Differentiating the \(j\)-th summand and moving \(d\bar z_j\) past the \(n\) holomorphic differentials and into its anti-holomorphic position gives \((-1)^{n+j-1}\). Multiplication by the printed \((-1)^j\), followed by the printed relation between \(D\) and \(d\lambda\), yields the coefficient \(-(n-1)!/\pi^n\) in the first derivative line. For \(n>1\), however, \[\sum_j\partial_{\bar z_j}\!\left(\frac{\bar z_j}{|z|^{2n}}\right)=-\frac1{n-1}\sum_j\partial_{z_j}\partial_{\bar z_j}|z|^{2-2n}.\] Thus the negative first coefficient cannot imply the printed negative second coefficient. Negating the kernel makes the first coefficient positive and the second coefficient exactly \(-1/[n(n-1)\alpha_{2n}]\), which equals the stated Newton-kernel Laplacian coefficient. At \(n=1\) that second expression is undefined and the preceding direct Cauchy calculation is required.
~~~~

**Scope**  
What still holds: The Newton normalization and intended positive point-source lemma remain valid after the displayed sign correction and separate planar calculation. FR target logarithmic proofs use the correct scalar Cauchy/Green identity and are unaffected.

**Attribution**  
Sign calculations use the exact source orientation and Cauchy convention; the compact-support finding is limited to the identified proof sentence. No human-expert or formal-machine certification is claimed. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_FR224\_DEMAILLY\_BM\_SIGN\_01

## PDE10-S10_FR224_DEMAILLY_TEST_SUPPORT_01

**Documented** · Wrong support owner in the Koppelman proof

Demailly(2012),printed27,proof of Koppelman formula(3.26),first support/no-singularity sentence

*Version*  
06 · 2012

**Reading or claim**

~~~~text
The proof attributes compact interior support to \(v\) in its no-singularity sentence, although \(v\) is only assumed \(C^1\) on \(\overline\Omega\). The compactly supported test form is \(w\).
~~~~

**Correction or proposal**

~~~~text
Replace \(\operatorname{Supp}v\) by the support of the test \(w\), retaining the variable order: \(\operatorname{Supp}w_z\times\partial\Omega_\zeta\) in \((z,\zeta)\) order, or \(\partial\Omega_\zeta\times\operatorname{Supp}w_z\) if the boundary factor is written first.
~~~~

**Evidence**

~~~~text
The hypothesis permits \(v\equiv1\) on the closed unit ball. Its support reaches the boundary, so it is not compactly contained in \(\Omega\). In contrast, \(w\in\mathcal D^{n-p,n-q}(\Omega)\) has compact interior support. With \(z\) the test variable and \(\zeta\) the boundary variable, the relevant set is \(\operatorname{Supp}w\times\partial\Omega\). Since \(\operatorname{Supp}w\Subset\Omega\), its distance from \(\partial\Omega\) is strictly positive, excluding the singular diagonal \(z=\zeta\). Thus the desired regularity follows from the test support without any compact-support hypothesis on \(v\).
~~~~

**Scope**  
What still holds: The intended Koppelman formula and no-singularity argument remain valid using the test form support; no compact-support hypothesis on v is required.

**Attribution**  
Sign calculations use the exact source orientation and Cauchy convention; the compact-support finding is limited to the identified proof sentence. No human-expert or formal-machine certification is claimed. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_FR224\_DEMAILLY\_TEST\_SUPPORT\_01

## PDE10-S10_FQ223_DEMAILLY_01

**Documented** · bounded source reference, notation or substitution correction

Demailly2012, ChapterIII, Corollary2.11 proof, printed/physicalp141, final paragraph.

*Version*  
06 · 2012

**Reading or claim**

~~~~text
The proof of Corollary 2.11 cites \(\text{Theorem }2.9\) as the support theorem for the regular stratum.
~~~~

**Correction or proposal**

~~~~text
Replace the reference to Theorem 2.9 in the proof of Corollary 2.11 by Theorem 2.10.
~~~~

**Evidence**

~~~~text
On the same actual page, entry \((2.9)\) defines \(\operatorname{CRdim}M\); the first support theorem with the required vanishing conclusion is numbered \((2.10)\). The proof of Corollary 2.11 needs that theorem to eliminate the regular stratum before induction.
~~~~

**Scope**  
What still holds: The intended support theorem, fiber-current definition and Newton normalization remain valid after the bounded repair. No FQ statement or proof formula is changed by this source correction.

**Attribution**  
Exact final claim, evidence and repair fields are separately confirmed and hash-bound. Locator-only disclosures and precise observation chronology are retained. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_FQ223\_DEMAILLY\_01

## PDE10-S10_FQ223_DEMAILLY_02

**Documented** · bounded source reference, notation or substitution correction

Demailly2012, ChapterIII, line immediately after formula(2.12), printed/physicalp142; compare formula(2.5),p140.

*Version*  
06 · 2012

**Reading or claim**

~~~~text
The test-domain clause immediately after formula (2.12) is \(u\in\mathcal D'_{p,p}(X)\).
~~~~

**Correction or proposal**

~~~~text
Replace the test-domain clause by \(u\in\mathcal D_{p,p}(X)\), the space of compactly supported smooth test forms. Keep \(\Theta\in\mathcal D'_{p,p}(X)\) for the resulting current.
~~~~

**Evidence**

~~~~text
The expression \(\langle\Theta,u\rangle=\int_Y(\int_{F_t}u)\,d\mu(t)\) requires a compactly supported smooth test form of bidegree \((p,p)\), as the same source explicitly specifies in (2.5), p.140. An arbitrary current in the displayed primed space cannot be restricted and integrated over a fiber in this formula. The actual p.142 image contains the prime; this is not an extraction artifact.
~~~~

**Scope**  
What still holds: The intended support theorem, fiber-current definition and Newton normalization remain valid after the bounded repair. No FQ statement or proof formula is changed by this source correction.

**Attribution**  
Exact final claim, evidence and repair fields are separately confirmed and hash-bound. Locator-only disclosures and precise observation chronology are retained. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_FQ223\_DEMAILLY\_02

## PDE10-S10_FQ223_DEMAILLY_03

**Documented** · bounded source reference, notation or substitution correction

Demailly2012,p26,Newton-kernel verification,change-of-variable sentence immediately before the rescaled integral.

*Version*  
06 · 2012

**Reading or claim**

~~~~text
The source says to perform the change of variable \(y=\varepsilon x\) in the displayed rescaled integral.
~~~~

**Correction or proposal**

~~~~text
Replace the change-of-variable sentence by \(x=\varepsilon y\), equivalently \(y=x/\varepsilon\). Keep the subsequent integral identity and Newton normalization unchanged.
~~~~

**Evidence**

~~~~text
The subsequent correct equality is \[\int_{\mathbb R^m}\varepsilon^2(|x|^2+\varepsilon^2)^{-1-m/2}f(x)\,dx=\int_{\mathbb R^m}(|y|^2+1)^{-1-m/2}f(\varepsilon y)\,dy.\] It follows from \(x=\varepsilon y\), or equivalently \(y=x/\varepsilon\). The printed substitution \(y=\varepsilon x\) instead replaces \(f(x)\) by \(f(y/\varepsilon)\) and does not give that display. The equality and weak-limit argument themselves are correct.
~~~~

**Scope**  
What still holds: The intended support theorem, fiber-current definition and Newton normalization remain valid after the bounded repair. No FQ statement or proof formula is changed by this source correction.

**Attribution**  
Exact final claim, evidence and repair fields are separately confirmed and hash-bound. Locator-only disclosures and precise observation chronology are retained. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_FQ223\_DEMAILLY\_03

## PDE10-S10_FM219_DEMAILLY_01

**Documented** · bounded source statement, formula or proof-reference correction

Printed/physical p.33, proof of Theorem4.12, after implication chain

*Version*  
03 · 2012

**Reading or claim**

~~~~text
In the proof of Theorem 4.12, the second and last implications in the displayed chain are attributed to \((4.10)\).
~~~~

**Correction or proposal**

~~~~text
In this proof sentence only, replace \((4.10)\) by \((4.9)\).
~~~~

**Evidence**

~~~~text
Formula \((4.10)\) is the differentiated mean identity requiring twice continuous differentiability. The theorem here assumes only upper semicontinuity. The polar averaging formula \((4.9)\), \(\mu_B(u;a,r)=m\int_0^1t^{m-1}\mu_S(u;a,rt)\,dt\), supplies the actual sphere-to-ball implication and the choice of a smaller sphere. The earlier reference to \((4.10)\) in the separate smooth criterion is correct and is not changed.
~~~~

**Scope**  
What still holds: The cited theorem and intended proof remain valid with the stated cross-reference repair.

**Attribution**  
The exact final claim, evidence and repair are unchanged from the author proposal and separately confirmed by the reviewer. Bounded source-version finding only; no source-wide audit, human-expert review or formal-machine certificate. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_FM219\_DEMAILLY\_01

## PDE10-S10_FM219_DEMAILLY_02

**Documented** · bounded source statement, formula or proof-reference correction

Printed/physical p.35, proof of Theorem4.18, final paragraph

*Version*  
03 · 2012

**Reading or claim**

~~~~text
The proof of Theorem 4.18 attributes \(u*\rho_\varepsilon\geq u\) to \((4.19)\).
~~~~

**Correction or proposal**

~~~~text
Replace the reference by \((4.11)\) and the sphere-submean inequality 4.12(b).
~~~~

**Evidence**

~~~~text
Corollary 4.19 is the subsequent positivity-of-the-distributional-Laplacian result, and its own proof uses the regularization theorem 4.18. The earlier radial averaging formula \((4.11)\), integrated against the nonnegative radial weights of mass one, together with the sphere inequality 4.12(b), directly proves the required inequality. Radiality is already part of definition \((2.23)\) on p.19.
~~~~

**Scope**  
What still holds: The cited theorem and intended proof remain valid with the stated cross-reference repair.

**Attribution**  
The exact final claim, evidence and repair are unchanged from the author proposal and separately confirmed by the reviewer. Bounded source-version finding only; no source-wide audit, human-expert review or formal-machine certificate. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_FM219\_DEMAILLY\_02
