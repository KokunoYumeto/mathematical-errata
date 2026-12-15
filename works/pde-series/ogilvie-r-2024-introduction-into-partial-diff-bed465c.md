# Ogilvie, R. (2024). Introduction into partial differential equations: HWS 2024 \[Corrected lecture notes\]. University of Mannheim.

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

5 documented

## PDE9-S9_FK217_OG_03

**Documented** · Bounded source formula or hypothesis correction

printed p. 45 (physical 48), claimed global integrability of the potential

*Version*  
06

**Reading or claim**

~~~~text
The source claims \(\Phi*f\in L^1(\mathbb R^n)\) for every continuous \(f\in L^1(\mathbb R^n)\).
~~~~

**Correction or proposal**

~~~~text
Replace the asserted global \(L^1\) target by an appropriate local-integrability or distributional conclusion, with explicit existence hypotheses.
~~~~

**Evidence**

~~~~text
Choose a nonzero nonnegative \(f\in C_c^\infty(\mathbb R^n)\), \(n\geq3\), supported in a fixed ball. For sufficiently large \(|x|\), \(|x-y|\) is between fixed multiples of \(|x|\), so \(\Phi*f(x)\geq c|x|^{2-n}\int f\). Its radial absolute integral dominates \(c'\int^\infty r\,dr=\infty\). In dimension two, nonzero mass instead gives logarithmic growth and also fails global integrability.
~~~~

**Scope**  
What still holds: The compactly supported classical theorem on the preceding pages is unaffected. This target-space defect is separate from whether the planar convolution exists.

**Attribution**  
No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FK217\_OG\_03

## PDE9-S9_FK217_OG_02

**Documented** · Bounded source formula or hypothesis correction

printed p. 45 (physical 48), harmonic-addition identity

*Version*  
06

**Reading or claim**

~~~~text
The paragraph writes \(\Delta(\Phi+v)=\delta+0\), although Theorem 3.2 has \(-\Delta\Phi=\delta\).
~~~~

**Correction or proposal**

~~~~text
Write \(\Delta(\Phi+v)=-\delta\), or place \(-\Delta\) on the left.
~~~~

**Evidence**

~~~~text
For harmonic \(v\), linearity gives \(\Delta(\Phi+v)=\Delta\Phi=-\delta\). Taking \(v=0\) already exposes the sign inconsistency with the proved distributional identity.
~~~~

**Scope**  
What still holds: Adding a harmonic function still produces another fundamental solution for the fixed operator. This correct conclusion is unaffected.

**Attribution**  
No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FK217\_OG\_02

## PDE9-S9_FK217_OG_04

**Documented** · Bounded source formula or hypothesis correction

printed p. 45 (physical 48), universal existence and subsequent Lipschitz assertion

*Version*  
06

**Reading or claim**

~~~~text
The unrenormalized planar convolution is asserted for every continuous integrable density, and then for every integrable Lipschitz density.
~~~~

**Correction or proposal**

~~~~text
In dimension two require a suitable logarithmic moment, impose compact support, or define an explicit renormalized potential.
~~~~

**Evidence**

~~~~text
In dimension two choose a smooth nonnegative radial \(f\), cut off near zero, equal to \(1/(r^2(\log r)^2)\) for \(r\geq e^2\). Its derivative is globally bounded and \(\int f<\infty\), since the tail mass is \(2\pi\int^\infty dr/(r(\log r)^2)\). For any fixed \(x\), however, \(\log|x-y|\) is comparable to \(\log|y|\) on the tail, whose logarithmic moment contains \(\int^\infty dr/(r\log r)=\infty\). Thus the displayed convolution is \(-\infty\), not a classical potential.
~~~~

**Scope**  
What still holds: This is an existence-hypothesis defect, distinct from the incorrect global target-space claim. It does not affect the compactly supported flux calculation or sphere-mean argument.

**Attribution**  
No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FK217\_OG\_04

## PDE9-S9_FK217_OG_05

**Documented** · Bounded source formula or hypothesis correction

printed p. 47 (physical 50), conversion after the radial integral

*Version*  
06

**Reading or claim**

~~~~text
After integrating \(r\) from \(0\) to \(R\), the next volume integral is printed over \(B(a,r)\).
~~~~

**Correction or proposal**

~~~~text
Replace the volume-integration domain by \(B(a,R)\).
~~~~

**Evidence**

~~~~text
Polar integration of \(\int_0^R\int_{\partial B(a,r)}u\,\psi(r)/(n\omega_n r^{n-1})\,d\sigma\,dr\) has domain \(B(a,R)\). For \(u=1\) and a nonnegative nonzero \(\psi\) supported in \((3R/4,7R/8)\), the correct value is positive, whereas replacing the now-bound radius by \(R/2\) gives zero.
~~~~

**Scope**  
What still holds: The subsequent whole-domain integral and the final distributional definition are correct.

**Attribution**  
No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FK217\_OG\_05

## PDE9-S9_FK217_OG_01

**Documented** · Bounded source formula or hypothesis correction

printed pp. 42 and 45 (physical 45 and 48), decay-at-infinity prose

*Version*  
06

**Reading or claim**

~~~~text
The displayed normalized fundamental solution is described as tending to zero at infinity without retaining the restriction \(n\geq3\).
~~~~

**Correction or proposal**

~~~~text
Restrict the decay and decay-normalization discussion to \(n\geq3\), and state a separate logarithmic normalization in dimension two.
~~~~

**Evidence**

~~~~text
For \(n=2\), the same definition is \(\Phi(x)=-(2\pi)^{-1}\log|x|\), which tends to \(-\infty\). Consequently the planar formula cannot be the asserted solution vanishing at infinity. Both occurrences concern the same missing dimension restriction.
~~~~

**Scope**  
What still holds: The displayed Newton kernels and their flux proof remain correct. The two prose occurrences are one qualification, not two independent mathematical errors.

**Attribution**  
No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FK217\_OG\_01
