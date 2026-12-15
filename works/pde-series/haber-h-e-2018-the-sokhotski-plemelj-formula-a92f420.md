# Haber, H. E. (2018). The Sokhotski-Plemelj formula \[Physics215 handout, Winter2018\]. University of California, Santa Cruz.

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

14 documented

## PDE10-S9_EZ206_HABER_02

**Documented** · cutoff symbol changes inside a finite-cutoff identity

Printed/native p.4, both terminal integration-by-parts expressions in Section3.

*Version*  
06

**Reading or claim**

~~~~text
The integrals and initial brackets use \(\delta\), but their endpoint evaluations use \(f(-\varepsilon)\log\varepsilon\) and \(-f(\varepsilon)\log\varepsilon\).
~~~~

**Correction or proposal**

~~~~text
Use \(\delta\) consistently in both endpoint terms, or explicitly rename the cutoff everywhere in the same identity.
~~~~

**Evidence**

~~~~text
The endpoints of the deleted real intervals are \(-\delta\) and \(\delta\), so direct evaluation gives \(f(-\delta)\log\delta\) and \(-f(\delta)\log\delta\). The earlier contour parameter \(\varepsilon\) is described as having the same order as \(\delta\), which does not make the finite endpoint evaluations equal. The finite endpoints of those displayed integrals are \(-\delta\) and \(\delta\). Direct integration by parts evaluates the boundary values at those endpoints, independently of the earlier contour-height parameter. Equality of order of two small parameters does not make their finite endpoint evaluations identical.
~~~~

**Scope**  
What still holds: The limiting argument and final Plemelj identity survive a consistent cutoff notation.

**Attribution**  
Source file bytes may be shared; every reading credit is personal. Independent discovery, human-expert review and formal-machine certification are not asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EZ206\_HABER\_02

## PDE9-S9_EZ206_HABER_02

**Documented** · cutoff symbol changes inside a finite-cutoff identity

Printed/native p.4, both terminal integration-by-parts expressions in Section3.

*Version*  
06

**Reading or claim**

~~~~text
The integrals and initial brackets use \(\delta\), but their endpoint evaluations use \(f(-\varepsilon)\log\varepsilon\) and \(-f(\varepsilon)\log\varepsilon\).
~~~~

**Correction or proposal**

~~~~text
Use \(\delta\) consistently in both endpoint terms, or explicitly rename the cutoff everywhere in the same identity.
~~~~

**Evidence**

~~~~text
The endpoints of the deleted real intervals are \(-\delta\) and \(\delta\), so direct evaluation gives \(f(-\delta)\log\delta\) and \(-f(\delta)\log\delta\). The earlier contour parameter \(\varepsilon\) is described as having the same order as \(\delta\), which does not make the finite endpoint evaluations equal. The finite endpoints of those displayed integrals are \(-\delta\) and \(\delta\). Direct integration by parts evaluates the boundary values at those endpoints, independently of the earlier contour-height parameter. Equality of order of two small parameters does not make their finite endpoint evaluations identical.
~~~~

**Scope**  
What still holds: The limiting argument and final Plemelj identity survive a consistent cutoff notation.

**Attribution**  
Source file bytes may be shared; every reading credit is personal. Independent discovery, human-expert review and formal-machine certification are not asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EZ206\_HABER\_02

## PDE10-S9_EZ206_HABER_01

**Documented** · copied endpoints in the positive-half-line boundary bracket

Printed/native p.4, second integration-by-parts identity at the foot of Section3.

*Version*  
06

**Reading or claim**

~~~~text
The integral over \((\delta,\infty)\) has the bracket \([f(x)\log|x|]_{-\infty}^{-\delta}\).
~~~~

**Correction or proposal**

~~~~text
Replace that bracket by \([f(x)\log|x|]_{\delta}^{\infty}\).
~~~~

**Evidence**

~~~~text
Integration of \(f(x)/x\) on the positive half-line gives \([f(x)\log x]_{\delta}^{\infty}\). For a compactly supported smooth \(f\) which vanishes on the negative half-line and satisfies \(f(\delta)\ne0\), the printed bracket is zero whereas the required bracket is \(-f(\delta)\log\delta\). Choose \(0<\delta<1\). The fundamental theorem evaluates \(f(x)\log|x|\) at the endpoints of that same positive half-line interval. The copied negative-side endpoints belong to the preceding integral and are unrelated for a general compact test.
~~~~

**Scope**  
What still holds: The subsequent principal-value derivative and reciprocal boundary formula remain valid after this local endpoint correction.

**Attribution**  
Source file bytes may be shared; every reading credit is personal. Independent discovery, human-expert review and formal-machine certification are not asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EZ206\_HABER\_01

## PDE9-S9_EZ206_HABER_01

**Documented** · copied endpoints in the positive-half-line boundary bracket

Printed/native p.4, second integration-by-parts identity at the foot of Section3.

*Version*  
06

**Reading or claim**

~~~~text
The integral over \((\delta,\infty)\) has the bracket \([f(x)\log|x|]_{-\infty}^{-\delta}\).
~~~~

**Correction or proposal**

~~~~text
Replace that bracket by \([f(x)\log|x|]_{\delta}^{\infty}\).
~~~~

**Evidence**

~~~~text
Integration of \(f(x)/x\) on the positive half-line gives \([f(x)\log x]_{\delta}^{\infty}\). For a compactly supported smooth \(f\) which vanishes on the negative half-line and satisfies \(f(\delta)\ne0\), the printed bracket is zero whereas the required bracket is \(-f(\delta)\log\delta\). Choose \(0<\delta<1\). The fundamental theorem evaluates \(f(x)\log|x|\) at the endpoints of that same positive half-line interval. The copied negative-side endpoints belong to the preceding integral and are unrelated for a general compact test.
~~~~

**Scope**  
What still holds: The subsequent principal-value derivative and reciprocal boundary formula remain valid after this local endpoint correction.

**Attribution**  
Source file bytes may be shared; every reading credit is personal. Independent discovery, human-expert review and formal-machine certification are not asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EZ206\_HABER\_01

## PDE10-S9_EZ206_HABER_03

**Documented** · incorrect replacement of the boundary difference

Printed/native p.5, first displayed formula after equation(18).

*Version*  
06

**Reading or claim**

~~~~text
The boundary factor \([f(-\delta)-f(\delta)]\log\delta\) is replaced by \(-2g(x)\delta\log\delta\), where \(f(x)=f(0)+xg(x)\).
~~~~

**Correction or proposal**

~~~~text
Replace the term by \(-\delta[g(-\delta)+g(\delta)]\log\delta\). Since \(g\) is bounded near zero and \(\delta\log\delta\to0\), the claimed vanishing follows.
~~~~

**Evidence**

~~~~text
The exact difference is \(-\delta[g(-\delta)+g(\delta)]\log\delta\). Take a smooth compactly supported \(f\) equal to \(x+x^3\) near zero. Then \(g(x)=1+x^2\) there, and the correct difference is \(-2\delta(1+\delta^2)\log\delta\); the printed expression has an unbound \(x\), and even setting \(x=0\) misses the cubic contribution. Substitution of \(f(t)=f(0)+tg(t)\) gives \(f(-\delta)-f(\delta)=-\delta[g(-\delta)+g(\delta)]\). The combined boundary term has no remaining free integration variable. The printed finite expression is therefore not that algebraic substitution.
~~~~

**Scope**

~~~~text
What still holds: The identity \(D\log|x|=\operatorname{PV}(1/x)\) and the simple-pole boundary formula are unchanged.
~~~~

**Attribution**  
Source file bytes may be shared; every reading credit is personal. Independent discovery, human-expert review and formal-machine certification are not asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EZ206\_HABER\_03

## PDE9-S9_EZ206_HABER_03

**Documented** · incorrect replacement of the boundary difference

Printed/native p.5, first displayed formula after equation(18).

*Version*  
06

**Reading or claim**

~~~~text
The boundary factor \([f(-\delta)-f(\delta)]\log\delta\) is replaced by \(-2g(x)\delta\log\delta\), where \(f(x)=f(0)+xg(x)\).
~~~~

**Correction or proposal**

~~~~text
Replace the term by \(-\delta[g(-\delta)+g(\delta)]\log\delta\). Since \(g\) is bounded near zero and \(\delta\log\delta\to0\), the claimed vanishing follows.
~~~~

**Evidence**

~~~~text
The exact difference is \(-\delta[g(-\delta)+g(\delta)]\log\delta\). Take a smooth compactly supported \(f\) equal to \(x+x^3\) near zero. Then \(g(x)=1+x^2\) there, and the correct difference is \(-2\delta(1+\delta^2)\log\delta\); the printed expression has an unbound \(x\), and even setting \(x=0\) misses the cubic contribution. Substitution of \(f(t)=f(0)+tg(t)\) gives \(f(-\delta)-f(\delta)=-\delta[g(-\delta)+g(\delta)]\). The combined boundary term has no remaining free integration variable. The printed finite expression is therefore not that algebraic substitution.
~~~~

**Scope**

~~~~text
What still holds: The identity \(D\log|x|=\operatorname{PV}(1/x)\) and the simple-pole boundary formula are unchanged.
~~~~

**Attribution**  
Source file bytes may be shared; every reading credit is personal. Independent discovery, human-expert review and formal-machine certification are not asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EZ206\_HABER\_03

## PDE10-S9_EZ206_HABER_04

**Documented** · branch domain omitted from the derivative assertion

Printed/native p.5, footnote3 immediately following the principal-logarithm discussion.

*Version*  
06

**Reading or claim**

~~~~text
After fixing the principal logarithm with argument in \((-\pi,\pi]\), the footnote asserts \(d\operatorname{Ln}z/dz=1/z\) for \(z\ne0\).
~~~~

**Correction or proposal**

~~~~text
State the derivative on the holomorphic branch domain \(\mathbb C\setminus(-\infty,0]\), or on a specified local holomorphic branch; retain the distinct upper and lower boundary values at the cut.
~~~~

**Evidence**

~~~~text
The principal logarithm is discontinuous across the negative real axis: at \(-1\), limits from the two half-planes have imaginary parts \(+\pi\) and \(-\pi\). Thus it is not complex differentiable there, even though \(-1\ne0\). The particular principal branch is discontinuous across the negative real ray: its limits at \(-1\) from above and below have imaginary parts \(\pi\) and \(-\pi\). It therefore is not complex differentiable at those nonzero cut points. A locally chosen logarithm has derivative \(1/z\), but that is a different branch-domain assertion.
~~~~

**Scope**  
What still holds: The displayed boundary limit uses points off the cut and remains valid. This is a local branch-domain qualification, not a refutation of the Plemelj formula.

**Attribution**  
Source file bytes may be shared; every reading credit is personal. Independent discovery, human-expert review and formal-machine certification are not asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EZ206\_HABER\_04

## PDE9-S9_EZ206_HABER_04

**Documented** · branch domain omitted from the derivative assertion

Printed/native p.5, footnote3 immediately following the principal-logarithm discussion.

*Version*  
06

**Reading or claim**

~~~~text
After fixing the principal logarithm with argument in \((-\pi,\pi]\), the footnote asserts \(d\operatorname{Ln}z/dz=1/z\) for \(z\ne0\).
~~~~

**Correction or proposal**

~~~~text
State the derivative on the holomorphic branch domain \(\mathbb C\setminus(-\infty,0]\), or on a specified local holomorphic branch; retain the distinct upper and lower boundary values at the cut.
~~~~

**Evidence**

~~~~text
The principal logarithm is discontinuous across the negative real axis: at \(-1\), limits from the two half-planes have imaginary parts \(+\pi\) and \(-\pi\). Thus it is not complex differentiable there, even though \(-1\ne0\). The particular principal branch is discontinuous across the negative real ray: its limits at \(-1\) from above and below have imaginary parts \(\pi\) and \(-\pi\). It therefore is not complex differentiable at those nonzero cut points. A locally chosen logarithm has derivative \(1/z\), but that is a different branch-domain assertion.
~~~~

**Scope**  
What still holds: The displayed boundary limit uses points off the cut and remains valid. This is a local branch-domain qualification, not a refutation of the Plemelj formula.

**Attribution**  
Source file bytes may be shared; every reading credit is personal. Independent discovery, human-expert review and formal-machine certification are not asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EZ206\_HABER\_04

## PDE10-S9_EZ206_HABER_05

**Documented** · Fourier-pairing integral uses the wrong dummy variable

Printed/native p.6, equation(24).

*Version*  
06

**Reading or claim**

~~~~text
The right side of the transposed Fourier identity is printed as \(\int_{\mathbb R}f(k)\widetilde g(k)\,dx\).
~~~~

**Correction or proposal**

~~~~text
Use \(\int_{\mathbb R}f(x)\widetilde g(x)\,dx\) on the right, with the source Fourier convention unchanged.
~~~~

**Evidence**

~~~~text
With \(\widetilde f(k)=\int f(x)e^{ikx}\,dx\), Fubini gives \(\int\widetilde f(k)g(k)\,dk=\int f(x)\widetilde g(x)\,dx\). The printed right side leaves \(k\) free and integrates a constant in \(x\); for nonzero Gaussian functions it is divergent while the intended pairing is finite. For Schwartz functions and the printed positive-sign Fourier convention, Fubini gives \(\int\widetilde f(k)g(k)\,dk=\int f(x)\widetilde g(x)\,dx\). Both arguments on the right must use the right-hand integration variable. A fixed nonzero constant integrand in \(x\) cannot represent this duality integral.
~~~~

**Scope**  
What still holds: The Fourier argument and the reciprocal identities retain their standard normalization after the dummy-variable correction.

**Attribution**  
Source file bytes may be shared; every reading credit is personal. Independent discovery, human-expert review and formal-machine certification are not asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EZ206\_HABER\_05

## PDE9-S9_EZ206_HABER_05

**Documented** · Fourier-pairing integral uses the wrong dummy variable

Printed/native p.6, equation(24).

*Version*  
06

**Reading or claim**

~~~~text
The right side of the transposed Fourier identity is printed as \(\int_{\mathbb R}f(k)\widetilde g(k)\,dx\).
~~~~

**Correction or proposal**

~~~~text
Use \(\int_{\mathbb R}f(x)\widetilde g(x)\,dx\) on the right, with the source Fourier convention unchanged.
~~~~

**Evidence**

~~~~text
With \(\widetilde f(k)=\int f(x)e^{ikx}\,dx\), Fubini gives \(\int\widetilde f(k)g(k)\,dk=\int f(x)\widetilde g(x)\,dx\). The printed right side leaves \(k\) free and integrates a constant in \(x\); for nonzero Gaussian functions it is divergent while the intended pairing is finite. For Schwartz functions and the printed positive-sign Fourier convention, Fubini gives \(\int\widetilde f(k)g(k)\,dk=\int f(x)\widetilde g(x)\,dx\). Both arguments on the right must use the right-hand integration variable. A fixed nonzero constant integrand in \(x\) cannot represent this duality integral.
~~~~

**Scope**  
What still holds: The Fourier argument and the reciprocal identities retain their standard normalization after the dummy-variable correction.

**Attribution**  
Source file bytes may be shared; every reading credit is personal. Independent discovery, human-expert review and formal-machine certification are not asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EZ206\_HABER\_05

## PDE10-S9_EZ206_HABER_06

**Documented** · the transformed distribution is named with the test-function symbol

Printed/native p.6, paragraph immediately below the Fourier definition following(24).

*Version*  
06

**Reading or claim**

~~~~text
The text calls the Fourier transform of \(f(x)\) by the symbol \(\widetilde g(k)\).
~~~~

**Correction or proposal**

~~~~text
Replace that occurrence of \(\widetilde g(k)\) by \(\widetilde f(k)\).
~~~~

**Evidence**

~~~~text
The preceding definition assigns \(\widetilde f\) to \(f\), and the paragraph already uses \(g\) for the test function whose transform is smooth. These are different objects in the transposed distributional pairing. The preceding displayed definition names that transform \(\widetilde f(k)\). The function \(g\) is the independent test function in the duality pairing, so its transform cannot be the name of the transform of an arbitrary \(f\).
~~~~

**Scope**  
What still holds: No change to the Fourier definition or later mathematical identities is required.

**Attribution**  
Source file bytes may be shared; every reading credit is personal. Independent discovery, human-expert review and formal-machine certification are not asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EZ206\_HABER\_06

## PDE9-S9_EZ206_HABER_06

**Documented** · the transformed distribution is named with the test-function symbol

Printed/native p.6, paragraph immediately below the Fourier definition following(24).

*Version*  
06

**Reading or claim**

~~~~text
The text calls the Fourier transform of \(f(x)\) by the symbol \(\widetilde g(k)\).
~~~~

**Correction or proposal**

~~~~text
Replace that occurrence of \(\widetilde g(k)\) by \(\widetilde f(k)\).
~~~~

**Evidence**

~~~~text
The preceding definition assigns \(\widetilde f\) to \(f\), and the paragraph already uses \(g\) for the test function whose transform is smooth. These are different objects in the transposed distributional pairing. The preceding displayed definition names that transform \(\widetilde f(k)\). The function \(g\) is the independent test function in the duality pairing, so its transform cannot be the name of the transform of an arbitrary \(f\).
~~~~

**Scope**  
What still holds: No change to the Fourier definition or later mathematical identities is required.

**Attribution**  
Source file bytes may be shared; every reading credit is personal. Independent discovery, human-expert review and formal-machine certification are not asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EZ206\_HABER\_06

## PDE10-S9_EZ206_HABER_07

**Documented** · missing closing modulus bar in the Hölder condition

Printed/native p.8, equation(37).

*Version*  
06

**Reading or claim**

~~~~text
The left side is printed as an opening modulus bar followed by \(f(t_2)-f(t_1)\), with no closing bar before the inequality.
~~~~

**Correction or proposal**

~~~~text
Close the modulus before the inequality: \(|f(t_2)-f(t_1)|<A|t_2-t_1|^\lambda\) for distinct points, or use the usual non-strict inequality for all pairs.
~~~~

**Evidence**

~~~~text
The full actual page image confirms that the closing modulus bar is absent. The intended real nonnegative quantity in a Hölder condition for complex-valued \(f\) is \(|f(t_2)-f(t_1)|\). The complete actual page confirms the missing bar, rather than an extraction loss. The function can be complex-valued, so the magnitude of the whole difference is essential to the stated real inequality.
~~~~

**Scope**  
What still holds: The standard Hölder Plemelj theorem stated in this appendix is unaffected by this display repair.

**Attribution**  
Source file bytes may be shared; every reading credit is personal. Independent discovery, human-expert review and formal-machine certification are not asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EZ206\_HABER\_07

## PDE9-S9_EZ206_HABER_07

**Documented** · missing closing modulus bar in the Hölder condition

Printed/native p.8, equation(37).

*Version*  
06

**Reading or claim**

~~~~text
The left side is printed as an opening modulus bar followed by \(f(t_2)-f(t_1)\), with no closing bar before the inequality.
~~~~

**Correction or proposal**

~~~~text
Close the modulus before the inequality: \(|f(t_2)-f(t_1)|<A|t_2-t_1|^\lambda\) for distinct points, or use the usual non-strict inequality for all pairs.
~~~~

**Evidence**

~~~~text
The full actual page image confirms that the closing modulus bar is absent. The intended real nonnegative quantity in a Hölder condition for complex-valued \(f\) is \(|f(t_2)-f(t_1)|\). The complete actual page confirms the missing bar, rather than an extraction loss. The function can be complex-valued, so the magnitude of the whole difference is essential to the stated real inequality.
~~~~

**Scope**  
What still holds: The standard Hölder Plemelj theorem stated in this appendix is unaffected by this display repair.

**Attribution**  
Source file bytes may be shared; every reading credit is personal. Independent discovery, human-expert review and formal-machine certification are not asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EZ206\_HABER\_07
