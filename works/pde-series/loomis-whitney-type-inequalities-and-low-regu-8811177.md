# Loomis-Whitney-type inequalities and low regularity well-posedness of the periodic Zakharov-Kuznetsov equation

Shinya Kinoshita and Robert Schippa

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

14 documented

## PDE10-S9_EC183_KINO_02

**Documented** · missing factor two in tube normalization

Original TeX line633, tube norm convergence preceding the coarea theorem

*Version*  
05 · 2020

**Reading or claim**

~~~~text
The text claims \(\varepsilon^{-1/2}\|f_i\|_{L^2(S_i(\varepsilon))}\to\|f_i\|_{L^2(S_i)}\).
~~~~

**Correction or proposal**

~~~~text
In the horizontal flat-plane example, replace \(\varepsilon^{-1/2}\) by \((2\varepsilon)^{-1/2}\). This fixes the width normalization in that example only. For the actual general vertical graph strips, the graph-area factor must also be restored; see S9\_ROOT\_KINO\_05.
~~~~

**Evidence**

~~~~text
For a flat plane \(S=\{x_3=0\}\) and \(f(x)=\chi(x_1)\chi(x_2)\kappa(x_3)\), with \(\kappa=1\) near zero, the squared thickened norm equals \(2\varepsilon\|f|_S\|_2^2\) for small \(\varepsilon\). The printed limit is therefore \(\sqrt2\|f|_S\|_2\). The adjacent convolution normalization also uses the full width \(2\varepsilon\).
~~~~

**Scope**  
What still holds: The flat-plane calculation proves the missing width factor. It does not by itself repair the general graph-strip claim or certify any later sharp constant.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EC183\_KINO\_02

## PDE9-S9_EC183_KINO_02

**Documented** · missing factor two in tube normalization

Original TeX line633, tube norm convergence preceding the coarea theorem

*Version*  
05 · 2020

**Reading or claim**

~~~~text
The text claims \(\varepsilon^{-1/2}\|f_i\|_{L^2(S_i(\varepsilon))}\to\|f_i\|_{L^2(S_i)}\).
~~~~

**Correction or proposal**

~~~~text
In the horizontal flat-plane example, replace \(\varepsilon^{-1/2}\) by \((2\varepsilon)^{-1/2}\). This fixes the width normalization in that example only. For the actual general vertical graph strips, the graph-area factor must also be restored; see S9\_ROOT\_KINO\_05.
~~~~

**Evidence**

~~~~text
For a flat plane \(S=\{x_3=0\}\) and \(f(x)=\chi(x_1)\chi(x_2)\kappa(x_3)\), with \(\kappa=1\) near zero, the squared thickened norm equals \(2\varepsilon\|f|_S\|_2^2\) for small \(\varepsilon\). The printed limit is therefore \(\sqrt2\|f|_S\|_2\). The adjacent convolution normalization also uses the full width \(2\varepsilon\).
~~~~

**Scope**  
What still holds: The flat-plane calculation proves the missing width factor. It does not by itself repair the general graph-strip claim or certify any later sharp constant.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EC183\_KINO\_02

## PDE10-S9_EC183_KINO_03

**Documented** · interchanged function/surface labels

Original TeX line659, first convolution integral in Lemma4.5 proof

*Version*  
05 · 2020

**Reading or claim**

~~~~text
The region is \(y\in S_1(\varepsilon),\ x-y\in S_2(\varepsilon)\), but the integrand is \(f_1(x-y)f_2(y)\).
~~~~

**Correction or proposal**

~~~~text
Either swap the two function arguments in the first display, or swap the surface labels in its region and keep the later convention consistently.
~~~~

**Evidence**

~~~~text
By definition, \((f_1|_{S_1(\varepsilon)}*f_2|_{S_2(\varepsilon)})(x)\) with this integration region has integrand \(f_1(y)f_2(x-y)\). The later display uses the opposite surface region and the original integrand, revealing the swap.
~~~~

**Scope**  
What still holds: The intended commutative convolution and reciprocal-angle expression are restored by consistent labels. The global lemma needs its own finite-chart localization; no unproved assertion about all of its regularity hypotheses is made here.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EC183\_KINO\_03

## PDE9-S9_EC183_KINO_03

**Documented** · interchanged function/surface labels

Original TeX line659, first convolution integral in Lemma4.5 proof

*Version*  
05 · 2020

**Reading or claim**

~~~~text
The region is \(y\in S_1(\varepsilon),\ x-y\in S_2(\varepsilon)\), but the integrand is \(f_1(x-y)f_2(y)\).
~~~~

**Correction or proposal**

~~~~text
Either swap the two function arguments in the first display, or swap the surface labels in its region and keep the later convention consistently.
~~~~

**Evidence**

~~~~text
By definition, \((f_1|_{S_1(\varepsilon)}*f_2|_{S_2(\varepsilon)})(x)\) with this integration region has integrand \(f_1(y)f_2(x-y)\). The later display uses the opposite surface region and the original integrand, revealing the swap.
~~~~

**Scope**  
What still holds: The intended commutative convolution and reciprocal-angle expression are restored by consistent labels. The global lemma needs its own finite-chart localization; no unproved assertion about all of its regularity hypotheses is made here.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EC183\_KINO\_03

## PDE10-S9_ROOT_KINO_07

**Documented** · inconsistent surface and parameter labels for a parametrized intersection

Original TeX line663, sentence specifying the curve and its codomain.

*Version*  
05 · 2020

**Reading or claim**

~~~~text
The sentence names an intersection \(S_1^{\varepsilon_2}\cap(x-S_2^{\varepsilon_1})\), but gives the parametrization a codomain \(S_2^{\varepsilon_2}\cap(x-S_1^{\varepsilon_1})\).
~~~~

**Correction or proposal**

~~~~text
Use \(S_2^{\varepsilon_2}\cap(x-S_1^{\varepsilon_1})\) consistently with the later integrand, or exchange every corresponding label and function argument throughout.
~~~~

**Evidence**

~~~~text
These are different sets for general surfaces and parameters. The later integrand uses \(y\in S_2^{\varepsilon_2}\) and \(x-y\in S_1^{\varepsilon_1}\); that convention determines which intersection the curve must parametrize.
~~~~

**Scope**  
What still holds: Consistent labels recover the intended local convolution expression; no global single-chart assertion is certified.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_ROOT\_KINO\_07

## PDE9-S9_ROOT_KINO_07

**Documented** · inconsistent surface and parameter labels for a parametrized intersection

Original TeX line663, sentence specifying the curve and its codomain.

*Version*  
05 · 2020

**Reading or claim**

~~~~text
The sentence names an intersection \(S_1^{\varepsilon_2}\cap(x-S_2^{\varepsilon_1})\), but gives the parametrization a codomain \(S_2^{\varepsilon_2}\cap(x-S_1^{\varepsilon_1})\).
~~~~

**Correction or proposal**

~~~~text
Use \(S_2^{\varepsilon_2}\cap(x-S_1^{\varepsilon_1})\) consistently with the later integrand, or exchange every corresponding label and function argument throughout.
~~~~

**Evidence**

~~~~text
These are different sets for general surfaces and parameters. The later integrand uses \(y\in S_2^{\varepsilon_2}\) and \(x-y\in S_1^{\varepsilon_1}\); that convention determines which intersection the curve must parametrize.
~~~~

**Scope**  
What still holds: Consistent labels recover the intended local convolution expression; no global single-chart assertion is certified.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_ROOT\_KINO\_07

## PDE10-S9_ROOT_KINO_06

**Documented** · inconsistent selected parameters in one displayed integrand

Original TeX line672, final mean-value display in the proof of the convolution lemma.

*Version*  
05 · 2020

**Reading or claim**

~~~~text
The first function and curve derivative are evaluated at selected parameters \((\varepsilon_1^{\prime},\varepsilon_2^{\prime})\), but the middle function retains \((\varepsilon_1,\varepsilon_2)\) after those variables have been integrated out.
~~~~

**Correction or proposal**

~~~~text
At minimum, use the same selected parameters in every factor. For complex integrands, avoid an unsupported scalar mean-value selection and instead pass to the limit uniformly under the compactly localized integral.
~~~~

**Evidence**

~~~~text
The right side still contains the original integration variables only in the middle factor, although the two outer parameter integrals have disappeared. It therefore is not a determined scalar expression.
~~~~

**Scope**  
What still holds: Correcting the parameters repairs this typographical inconsistency only; it does not supply the other normalization and localization arguments.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_ROOT\_KINO\_06

## PDE9-S9_ROOT_KINO_06

**Documented** · inconsistent selected parameters in one displayed integrand

Original TeX line672, final mean-value display in the proof of the convolution lemma.

*Version*  
05 · 2020

**Reading or claim**

~~~~text
The first function and curve derivative are evaluated at selected parameters \((\varepsilon_1^{\prime},\varepsilon_2^{\prime})\), but the middle function retains \((\varepsilon_1,\varepsilon_2)\) after those variables have been integrated out.
~~~~

**Correction or proposal**

~~~~text
At minimum, use the same selected parameters in every factor. For complex integrands, avoid an unsupported scalar mean-value selection and instead pass to the limit uniformly under the compactly localized integral.
~~~~

**Evidence**

~~~~text
The right side still contains the original integration variables only in the middle factor, although the two outer parameter integrals have disappeared. It therefore is not a determined scalar expression.
~~~~

**Scope**  
What still holds: Correcting the parameters repairs this typographical inconsistency only; it does not supply the other normalization and localization arguments.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_ROOT\_KINO\_06

## PDE10-S9_ROOT_KINO_05

**Documented** · missing graph-area density in the vertical-strip limit

Original TeX lines458--478 (rotated graph assumptions),510 (vertical strips),630--633 (surface-measure limits).

*Version*  
05 · 2020

**Reading or claim**

~~~~text
The normalized volume of the defined vertical strips is identified with Euclidean surface measure on the graph.
~~~~

**Correction or proposal**

~~~~text
For Euclidean surface measure, include the graph-area factor \(\sqrt{1+|\nabla F|^2}\) in the vertical-strip integrand, or use a correctly normalized normal-coordinate construction. Apply the corresponding factors consistently in the convolution limits. A change of width alone does not repair the general graph assertion.
~~~~

**Evidence**

~~~~text
Let \(S=\{z=x\}\), with the permitted representation \(G=I\), \(F(x,y)=x\), and let \(f(x,y,z)=\chi(x)\chi(y)\kappa(z-x)\), where \(\chi\) is nonzero and compact smooth and \(\kappa=1\) near zero. For small \(\varepsilon\), \(\int_{S(\varepsilon)}|f|^2=2\varepsilon\|\chi\|_2^4\), whereas \(\int_S|f|^2\,d\sigma=\sqrt2\|\chi\|_2^4\). Thus even after correcting the factor two, the asserted surface norm is not obtained. The plane can be completed by two transverse planes to satisfy the stated global normal determinant condition. More generally, ordinary substitution in \(z=F(u)+t\), followed by dominated convergence on the compact support, gives \[\lim_{\varepsilon\downarrow0}\frac1{2\varepsilon}\int_{S(\varepsilon)}|f|^2\,dx=\int_{\mathcal U}|f(G(u,F(u)))|^2\,du=\int_S\frac{|f|^2}{\sqrt{1+|\nabla F(u)|^2}}\,d\sigma.\]
~~~~

**Scope**  
What still holds: This finding concerns the literal strip-to-surface normalization and the proof passage using it. It does not refute the paper's main inequality. The edition uses an independently proved regular-constraint/coarea formula with all normal Jacobians.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_ROOT\_KINO\_05

## PDE9-S9_ROOT_KINO_05

**Documented** · missing graph-area density in the vertical-strip limit

Original TeX lines458--478 (rotated graph assumptions),510 (vertical strips),630--633 (surface-measure limits).

*Version*  
05 · 2020

**Reading or claim**

~~~~text
The normalized volume of the defined vertical strips is identified with Euclidean surface measure on the graph.
~~~~

**Correction or proposal**

~~~~text
For Euclidean surface measure, include the graph-area factor \(\sqrt{1+|\nabla F|^2}\) in the vertical-strip integrand, or use a correctly normalized normal-coordinate construction. Apply the corresponding factors consistently in the convolution limits. A change of width alone does not repair the general graph assertion.
~~~~

**Evidence**

~~~~text
Let \(S=\{z=x\}\), with the permitted representation \(G=I\), \(F(x,y)=x\), and let \(f(x,y,z)=\chi(x)\chi(y)\kappa(z-x)\), where \(\chi\) is nonzero and compact smooth and \(\kappa=1\) near zero. For small \(\varepsilon\), \(\int_{S(\varepsilon)}|f|^2=2\varepsilon\|\chi\|_2^4\), whereas \(\int_S|f|^2\,d\sigma=\sqrt2\|\chi\|_2^4\). Thus even after correcting the factor two, the asserted surface norm is not obtained. The plane can be completed by two transverse planes to satisfy the stated global normal determinant condition. More generally, ordinary substitution in \(z=F(u)+t\), followed by dominated convergence on the compact support, gives \[\lim_{\varepsilon\downarrow0}\frac1{2\varepsilon}\int_{S(\varepsilon)}|f|^2\,dx=\int_{\mathcal U}|f(G(u,F(u)))|^2\,du=\int_S\frac{|f|^2}{\sqrt{1+|\nabla F(u)|^2}}\,d\sigma.\]
~~~~

**Scope**  
What still holds: This finding concerns the literal strip-to-surface normalization and the proof passage using it. It does not refute the paper's main inequality. The edition uses an independently proved regular-constraint/coarea formula with all normal Jacobians.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_ROOT\_KINO\_05

## PDE10-S9_EC183_KINO_01

**Documented** · incorrect fiber dimension

Original TeX lines637--644, especially641 and643; displayed coarea theorem before Lemma4.5

*Version*  
05 · 2020

**Reading or claim**

~~~~text
The coarea display integrates over the fiber with \(d\mathcal H^k\) for a map \(u:\mathbb R^n\to\mathbb R^k\).
~~~~

**Correction or proposal**

~~~~text
The fiber measure is \(d\mathcal H^{n-k}\). The nonnegative coarea identity is \(\int gJ_u\,dx=\int\int_{u^{-1}(t)}g\,d\mathcal H^{n-k}\,dt\). Under the usual \(k\)-by-\(n\) derivative convention, \(J_u=\sqrt{\det(Du(Du)^T)}\); the transposed convention must be translated consistently. The determinant-order issue is not claimed as an independent error without fixing that convention.
~~~~

**Evidence**

~~~~text
For the projection \(u:\mathbb R^3\to\mathbb R^2\), fibers are lines and have zero \(\mathcal H^2\)-measure. For nonzero nonnegative smooth compact \(g\), the volume integral is positive while the printed fiber integral is zero. This argument concerns the dimension error independently of the separate Jacobian-placement error.
~~~~

**Scope**  
What still holds: The nearby convolution formula uses the reciprocal normal-angle factor, as the corrected coarea theorem requires. EC183 uses an independent finite-chart proof and not this displayed theorem. No whole-paper validation is claimed.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EC183\_KINO\_01

## PDE10-S9_EC183_KINO_04

**Documented** · incorrect Jacobian placement

Original TeX lines637--644, especially641 and643; displayed coarea theorem before Lemma4.5

*Version*  
05 · 2020

**Reading or claim**

~~~~text
The displayed formula for \(\int g(x)\,dx\) places \(gJ_u\), rather than \(g/J_u\), on regular fibers.
~~~~

**Correction or proposal**

~~~~text
For a submersion the formula for \(\int g\,dx\) uses \(g/J_u\) on each fiber, or equivalently place \(J_u\) on the original-volume side. Absolute integrability or nonnegativity supplies the usual integration hypothesis.
~~~~

**Evidence**

~~~~text
After correcting the fiber dimension to \(\mathcal H^0\) in the scalar case, take \(u(x)=2x\) on \(\mathbb R\) and nonzero nonnegative compact smooth \(g\). The printed factor gives \(\int_{\mathbb R}2g(t/2)\,dt=4\int_{\mathbb R}g(x)\,dx\). This fourfold factor tests the Jacobian error after the independent dimension repair; with the original erroneous \(\mathcal H^1\) on point fibers the right side is instead zero.
~~~~

**Scope**  
What still holds: The nearby convolution formula uses the reciprocal normal-angle factor, as the corrected coarea theorem requires. EC183 uses an independent finite-chart proof and not this displayed theorem. No whole-paper validation is claimed.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EC183\_KINO\_04

## PDE9-S9_EC183_KINO_01

**Documented** · incorrect fiber dimension

Original TeX lines637--644, especially641 and643; displayed coarea theorem before Lemma4.5

*Version*  
05 · 2020

**Reading or claim**

~~~~text
The coarea display integrates over the fiber with \(d\mathcal H^k\) for a map \(u:\mathbb R^n\to\mathbb R^k\).
~~~~

**Correction or proposal**

~~~~text
The fiber measure is \(d\mathcal H^{n-k}\). The nonnegative coarea identity is \(\int gJ_u\,dx=\int\int_{u^{-1}(t)}g\,d\mathcal H^{n-k}\,dt\). Under the usual \(k\)-by-\(n\) derivative convention, \(J_u=\sqrt{\det(Du(Du)^T)}\); the transposed convention must be translated consistently. The determinant-order issue is not claimed as an independent error without fixing that convention.
~~~~

**Evidence**

~~~~text
For the projection \(u:\mathbb R^3\to\mathbb R^2\), fibers are lines and have zero \(\mathcal H^2\)-measure. For nonzero nonnegative smooth compact \(g\), the volume integral is positive while the printed fiber integral is zero. This argument concerns the dimension error independently of the separate Jacobian-placement error.
~~~~

**Scope**  
What still holds: The nearby convolution formula uses the reciprocal normal-angle factor, as the corrected coarea theorem requires. EC183 uses an independent finite-chart proof and not this displayed theorem. No whole-paper validation is claimed.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EC183\_KINO\_01

## PDE9-S9_EC183_KINO_04

**Documented** · incorrect Jacobian placement

Original TeX lines637--644, especially641 and643; displayed coarea theorem before Lemma4.5

*Version*  
05 · 2020

**Reading or claim**

~~~~text
The displayed formula for \(\int g(x)\,dx\) places \(gJ_u\), rather than \(g/J_u\), on regular fibers.
~~~~

**Correction or proposal**

~~~~text
For a submersion the formula for \(\int g\,dx\) uses \(g/J_u\) on each fiber, or equivalently place \(J_u\) on the original-volume side. Absolute integrability or nonnegativity supplies the usual integration hypothesis.
~~~~

**Evidence**

~~~~text
After correcting the fiber dimension to \(\mathcal H^0\) in the scalar case, take \(u(x)=2x\) on \(\mathbb R\) and nonzero nonnegative compact smooth \(g\). The printed factor gives \(\int_{\mathbb R}2g(t/2)\,dt=4\int_{\mathbb R}g(x)\,dx\). This fourfold factor tests the Jacobian error after the independent dimension repair; with the original erroneous \(\mathcal H^1\) on point fibers the right side is instead zero.
~~~~

**Scope**  
What still holds: The nearby convolution formula uses the reciprocal normal-angle factor, as the corrected coarea theorem requires. EC183 uses an independent finite-chart proof and not this displayed theorem. No whole-paper validation is claimed.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EC183\_KINO\_04
