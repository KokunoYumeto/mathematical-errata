# Pseudodifferential operators and nonlinear PDE

Taylor, M. E.

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

5 documented

## PDE10-S10_FJ216_TAYLOR_01

**Documented** · kernel integration-by-parts normalization and sign

Printed/physical p10, equation(0.2.3), compared with equation(0.2.2) immediately above and the \\(D\_j=(1/i)\\partial\_j\\) convention on p7.

*Version*  
06 · n.d.

**Reading or claim**

~~~~text
\((x-y)^\alpha K=\int e^{i(x-y)\cdot\xi}D_\xi^\alpha p(x,\xi)\,d\xi\).
~~~~

**Correction or proposal**

~~~~text
\((x-y)^\alpha K=(2\pi)^{-n}(-1)^{|\alpha|}\int e^{i(x-y)\cdot\xi}D_\xi^\alpha p(x,\xi)\,d\xi\).
~~~~

**Evidence**

~~~~text
Equation(0.2.2) defines \(K=(2\pi)^{-n}\int e^{i(x-y)\cdot\xi}p(x,\xi)\,d\xi\). Since \(D_\xi e^{i(x-y)\cdot\xi}=(x-y)e^{i(x-y)\cdot\xi}\), integration by parts places \((-D_\xi)^\alpha\) on the amplitude and keeps the inverse-Fourier constant. The failure of the printed formula is already visible at \(\alpha=0\) for the constant, and at odd total order for the sign. Schwartz amplitudes make every integral ordinary and eliminate boundary subtleties. Reviewer check: The source’s own definitions give \(D_\xi e^{it\cdot\xi}=t e^{it\cdot\xi}\) and \(K=(2\pi)^{-n}\int e^{it\cdot\xi}p\,d\xi\). Moving each derivative to the amplitude introduces a minus sign. Thus the printed equality fails already at zero order by its missing inverse constant, and odd order additionally exposes the sign. Compactly supported smooth or Schwartz amplitudes make this an ordinary integration-by-parts identity. I checked the actual p7 convention and p10 displays, not only OCR.
~~~~

**Scope**  
What still holds: The subsequent absolute kernel estimates and smoothness conclusions remain valid after the missing constant and sign are restored. The current author proof will retain its explicit inverse factor and derive the bounds directly.

**Attribution**  
Author independence for the adjacent p8–9 observations is qualified by prior locator-only disclosure. No source-wide audit, human-expert review or formal-machine certification is claimed. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_FJ216\_TAYLOR\_01

## PDE10-S10_FJ216_TAYLOR_05

**Documented** · The pairing identity and its displayed p\_v normalization conflict under the ordinary distribution pairing and p7 Fourier normalization.

p8(0.1.9) together with the definition of \\(p\_v\\) at the top of p9

*Version*  
06 · n.d.

**Reading or claim**

~~~~text
Equation (0.1.9) states \(\langle v,p(x,D)u\rangle=\langle p_v,\widehat u\rangle\), while the following page defines \(p_v(\xi)=(2\pi)^{-n}\int v(x)p(x,\xi)e^{ix\cdot\xi}\,dx\).
~~~~

**Correction or proposal**

~~~~text
Drop \((2\pi)^{-n}\) from the definition of \(p_v\), or multiply the right side of(0.1.9) by \((2\pi)^n\); use the chosen repair consistently in the following IBP display.
~~~~

**Evidence**

~~~~text
For Schwartz \(u,v\) and \(p=1\), the left side is \(\int uv\), while the printed right side is \(\int\widehat v(-\xi)\widehat u(\xi)\,d\xi=(2\pi)^{-n}\int uv\). More directly, Fubini applied to(0.1.3) puts \(\int v(x)p(x,\xi)e^{ix\cdot\xi}\,dx\), without a prefactor, in the dual factor. Reviewer check: This fifth point was disclosed by the author, after which I checked it separately and froze that check. For \(p=1\) and Schwartz functions, ordinary pairing gives \(\int uv\) on the left, while the printed right side is \(\int\widehat v(-\xi)\widehat u(\xi)\,d\xi=(2\pi)^{-n}\int uv\). For \(n=1\) and \(u=v=e^{-x^2}\), the left side is \(\sqrt{\pi/2}\), the printed right side is \(1/(2\sqrt{2\pi})\), and their ratio is \(2\pi\). Thus either stated scalar repair is necessary. I claim separate confirmation, not independent discovery of this fifth observation.
~~~~

**Scope**  
What still holds: Continuity and the Schwartz-mapping argument are unaffected by the nonzero scalar repair.

**Attribution**  
Author independence for the adjacent p8–9 observations is qualified by prior locator-only disclosure. No source-wide audit, human-expert review or formal-machine certification is claimed. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_FJ216\_TAYLOR\_05

## PDE10-S10_FJ216_TAYLOR_02

**Documented** · The written exponential differentiation has the opposite sign.

p8, sentence immediately before(0.1.7)

*Version*  
06 · n.d.

**Reading or claim**

~~~~text
\(x^\alpha e^{ix\cdot\xi}=(-D_\xi)^\alpha e^{ix\cdot\xi}\).
~~~~

**Correction or proposal**

~~~~text
\(x^\alpha e^{ix\cdot\xi}=D_\xi^\alpha e^{ix\cdot\xi}\), with \((-D_\xi)^\alpha\) arising only after integration by parts.
~~~~

**Evidence**

~~~~text
Page7 defines \(D_j=(1/i)\partial_j\), so direct differentiation gives \(D_{\xi_j}e^{ix\cdot\xi}=x_je^{ix\cdot\xi}\). Reviewer check: For a coordinate multi-index, direct differentiation gives \(D_{\xi_j}e^{ix\cdot\xi}=x_je^{ix\cdot\xi}\); the printed negative derivative is the opposite. The minus sign belongs to the transpose after integration by parts, not to this pointwise exponential identity. The actual p8 prose and p7 convention are legible and confirm the exact slip.
~~~~

**Scope**  
What still holds: Schwartz mapping estimates survive because the sign has unit modulus.

**Attribution**  
Author independence for the adjacent p8–9 observations is qualified by prior locator-only disclosure. No source-wide audit, human-expert review or formal-machine certification is claimed. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_FJ216\_TAYLOR\_02

## PDE10-S10_FJ216_TAYLOR_04

**Documented** · The final integral retains an extra inverse-Fourier constant.

p9, final equality of(0.1.11), compared with the p7 normalized Fourier definition

*Version*  
06 · n.d.

**Reading or claim**

~~~~text
The final line of (0.1.11) is \((2\pi)^{-n}\int a(x,\xi)e^{ix\cdot\xi}\widehat u(\xi)\,d\xi\).
~~~~

**Correction or proposal**

~~~~text
The last line is \(\int a(x,\xi)e^{ix\cdot\xi}\widehat u(\xi)\,d\xi\), without its printed \((2\pi)^{-n}\).
~~~~

**Evidence**

~~~~text
With \(y=x+p\), \(\int e^{-i\xi\cdot p}u(x+p)\,dp=(2\pi)^ne^{ix\cdot\xi}\widehat u(\xi)\). This cancels the prefactor on the preceding line and agrees with(0.1.3) and(0.1.12). Reviewer check: The substitution \(y=x+p\) in the preceding line gives \(\int e^{-i\xi\cdot p}u(x+p)\,dp=(2\pi)^n e^{ix\cdot\xi}\widehat u(\xi)\) with Taylor’s normalized forward transform. It cancels the preceding factor exactly. The printed final extra inverse factor contradicts the operator representation(0.1.3), whereas deleting it agrees with the stated synthesis formula(0.1.12). Actual p7 and p9 images establish the same convention throughout.
~~~~

**Scope**  
What still holds: The synthesis formula(0.1.12) is correct after repairing the intermediate equality.

**Attribution**  
Author independence for the adjacent p8–9 observations is qualified by prior locator-only disclosure. No source-wide audit, human-expert review or formal-machine certification is claimed. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_FJ216\_TAYLOR\_04

## PDE10-S10_FJ216_TAYLOR_03

**Documented** · The transposed D derivative lacks its odd-order sign.

p9, first integration-by-parts display following the definition of \\(p\_v\\)

*Version*  
06 · n.d.

**Reading or claim**

~~~~text
\(\xi^\alpha p_v(\xi)=(2\pi)^{-n}\int D_x^\alpha\big(v(x)p(x,\xi)\big)e^{ix\cdot\xi}\,dx\).
~~~~

**Correction or proposal**

~~~~text
\(\xi^\alpha p_v(\xi)=(2\pi)^{-n}\int(-D_x)^\alpha(v(x)p(x,\xi))e^{ix\cdot\xi}\,dx\) if the printed definition of \(p_v\) is kept.
~~~~

**Evidence**

~~~~text
Apply \(D_x^\alpha\) to the positive exponential and integrate by parts; each derivative introduces a minus sign. Reviewer check: With the printed definition of \(p_v\), transposing \(D_x^\alpha\) yields \((-1)^{|\alpha|}\). For one dimension, symbol one and a nonzero Gaussian test, the uncorrected right side at first order is minus \(\xi p_v(\xi)\), so the fault is not a boundary or regularity issue. This repair is conditional on keeping the displayed normalization; the separate pairing finding explains how to change that normalization consistently.
~~~~

**Scope**  
What still holds: The absolute decay estimates remain valid.

**Attribution**  
Author independence for the adjacent p8–9 observations is qualified by prior locator-only disclosure. No source-wide audit, human-expert review or formal-machine certification is claimed. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_FJ216\_TAYLOR\_03
