# Stegbuchner, H. (1982). On some extensions of a theorem of Hardy and Littlewood. Annales Academiae Scientiarum Fennicae Mathematica, 7, 113--117. https://doi.org/10.5186/aasfm.1982.0729

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

6 documented

## PDE10-S9_FD210_STEG_02

**Documented** · Concave secant comparison at the wrong endpoint

Printed p. 116, the step immediately before (15), compared with concavity inequality (8) on p. 114.

*Version*  
06

**Reading or claim**

~~~~text
The proof uses \(D^+\omega(\delta_k)\ge[\omega(\delta_k)-\omega(\delta_{k+1})]/(\delta_k-\delta_{k+1})\) for \(\delta_{k+1}<\delta_k\).
~~~~

**Correction or proposal**

~~~~text
Reverse the inequality in this particular comparison. With the corrected direction it no longer proves the desired lower bound or contradiction, so the proof requires a separate valid argument and is not repaired by silently retaining its conclusion.
~~~~

**Evidence**

~~~~text
For a concave function the right derivative at the right endpoint is at most that secant slope. With \(\omega(t)=\sqrt t\), \(\delta_k=4\), and \(\delta_{k+1}=1\), the displayed assertion would be \(1/4\ge1/3\), which is false; the halving condition used in the proof is satisfied. Reviewer check: For a concave function the derivative at the right endpoint is at most that backwards secant slope. With \(\omega(t)=\sqrt t\), \(\delta_k=1\), and \(\delta_{k+1}=1/4\), the claimed comparison is \(1/2\ge2/3\), which is false. These values also satisfy the half-modulus relation used in the proof.
~~~~

**Scope**  
What still holds: A distinct proof defect, separately evidenced from the global theorem counterexample.

**Attribution**  
Five reviewer observations predate author access; two are explicitly later corroborations. No human-expert or formal-machine certification is claimed. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_FD210\_STEG\_02

## PDE9-S9_FD210_STEG_02

**Documented** · Concave secant comparison at the wrong endpoint

Printed p. 116, the step immediately before (15), compared with concavity inequality (8) on p. 114.

*Version*  
06

**Reading or claim**

~~~~text
The proof uses \(D^+\omega(\delta_k)\ge[\omega(\delta_k)-\omega(\delta_{k+1})]/(\delta_k-\delta_{k+1})\) for \(\delta_{k+1}<\delta_k\).
~~~~

**Correction or proposal**

~~~~text
Reverse the inequality in this particular comparison. With the corrected direction it no longer proves the desired lower bound or contradiction, so the proof requires a separate valid argument and is not repaired by silently retaining its conclusion.
~~~~

**Evidence**

~~~~text
For a concave function the right derivative at the right endpoint is at most that secant slope. With \(\omega(t)=\sqrt t\), \(\delta_k=4\), and \(\delta_{k+1}=1\), the displayed assertion would be \(1/4\ge1/3\), which is false; the halving condition used in the proof is satisfied. Reviewer check: For a concave function the derivative at the right endpoint is at most that backwards secant slope. With \(\omega(t)=\sqrt t\), \(\delta_k=1\), and \(\delta_{k+1}=1/4\), the claimed comparison is \(1/2\ge2/3\), which is false. These values also satisfy the half-modulus relation used in the proof.
~~~~

**Scope**  
What still holds: A distinct proof defect, separately evidenced from the global theorem counterexample.

**Attribution**  
Five reviewer observations predate author access; two are explicitly later corroborations. No human-expert or formal-machine certification is claimed. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FD210\_STEG\_02

## PDE10-S9_FD210_STEG_03

**Documented** · Literal coefficient-one modulus-class qualification

The literal class definition on p. 113 and the conclusion and proof of Theorem 2 on pp. 116--117.

*Version*  
06

**Reading or claim**

~~~~text
The definition requires the unit inequality \(|f(z)-f(w)|\le\omega(|z-w|)\), while Theorem 2 assumes a derivative bound with an arbitrary constant and concludes membership in that literal class.
~~~~

**Correction or proposal**

~~~~text
Conclude membership for a suitably enlarged modulus \(C_1\omega\), or define the class by an inequality with a permitted multiplicative constant.
~~~~

**Evidence**

~~~~text
On the unit disk take \(f(z)=2z\) and \(\omega(t)=t\). The derivative hypothesis holds with constant two, but the literal defining inequality fails for every distinct pair. The printed proof itself yields a constant multiple of the modulus. Reviewer check: On the unit disc take \(\omega(t)=t\) and \(f(z)=2z\). The derivative hypothesis holds with constant two, but the displayed unit-normalized modulus bound fails for any distinct pair. The printed proof in fact concludes only a constant multiple of the modulus.
~~~~

**Scope**  
What still holds: A normalization/definition qualification. The path integration proof establishes the correctly scaled modulus conclusion.

**Attribution**  
Five reviewer observations predate author access; two are explicitly later corroborations. No human-expert or formal-machine certification is claimed. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_FD210\_STEG\_03

## PDE9-S9_FD210_STEG_03

**Documented** · Literal coefficient-one modulus-class qualification

The literal class definition on p. 113 and the conclusion and proof of Theorem 2 on pp. 116--117.

*Version*  
06

**Reading or claim**

~~~~text
The definition requires the unit inequality \(|f(z)-f(w)|\le\omega(|z-w|)\), while Theorem 2 assumes a derivative bound with an arbitrary constant and concludes membership in that literal class.
~~~~

**Correction or proposal**

~~~~text
Conclude membership for a suitably enlarged modulus \(C_1\omega\), or define the class by an inequality with a permitted multiplicative constant.
~~~~

**Evidence**

~~~~text
On the unit disk take \(f(z)=2z\) and \(\omega(t)=t\). The derivative hypothesis holds with constant two, but the literal defining inequality fails for every distinct pair. The printed proof itself yields a constant multiple of the modulus. Reviewer check: On the unit disc take \(\omega(t)=t\) and \(f(z)=2z\). The derivative hypothesis holds with constant two, but the displayed unit-normalized modulus bound fails for any distinct pair. The printed proof in fact concludes only a constant multiple of the modulus.
~~~~

**Scope**  
What still holds: A normalization/definition qualification. The path integration proof establishes the correctly scaled modulus conclusion.

**Attribution**  
Five reviewer observations predate author access; two are explicitly later corroborations. No human-expert or formal-machine certification is claimed. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FD210\_STEG\_03

## PDE10-S9_FD210_STEG_01

**Documented** · Unrestricted global derivative necessity on an unbounded domain

Theorem 1, printed p. 115, and its unrestricted global conclusion (9).

*Version*  
06

**Reading or claim**

~~~~text
For an arbitrary domain and a concave modulus \(\omega\), membership in the literal modulus class is asserted to imply \(|f^{\prime}(z)|\le C D^+\omega(\operatorname{dist}(z,\partial G))\) globally.
~~~~

**Correction or proposal**

~~~~text
Restrict any claimed necessity result to hypotheses that control the depth range and prove the required additional comparison; the unrestricted theorem as printed must not be used. The universally valid Cauchy estimate uses \(\omega(d)/d\).
~~~~

**Evidence**

~~~~text
Let \(G\) be the upper half-plane, \(f(z)=1/(z+i)\), and \(\omega(t)=4(1-e^{-t})\). This is a positive increasing concave subadditive modulus. Convexity of the domain and \(|f^{\prime}|\le1\), together with \(|f|\le1\), give \(|f(z)-f(w)|\le\min(|z-w|,2)\le\omega(|z-w|)\), including the closure. But at \(z=iy\), \(|f^{\prime}(iy)|=(1+y)^{-2}\), while \(D^+\omega(y)=4e^{-y}\); no global constant bounds their ratio. The proof silently restricts a hypothetical bad sequence to boundary distances tending to zero, which this example does not permit. Reviewer check: Let \(G=\{\operatorname{Im}z>0\}\), \(\omega(t)=1-e^{-t}\), and \(f(z)=1/[4(z+i)]\). The modulus is positive, strictly increasing, concave and subadditive. On the closed half-plane, \(|f(z)-f(w)|\le\min(|z-w|/4,1/2)\le1-e^{-|z-w|}\), so the exact displayed modulus condition holds. At \(z=iy\), the ratio in(9) is \(e^y/[4(y+1)^2]\), which is unbounded. The bad sequence escapes to infinite boundary distance, contrary to the proof reduction.
~~~~

**Scope**  
What still holds: This invalidates the printed arbitrary-domain necessity assertion and its unrestricted use in Theorem 3. It does not refute the separate path-integration sufficiency mechanism.

**Attribution**  
Five reviewer observations predate author access; two are explicitly later corroborations. No human-expert or formal-machine certification is claimed. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_FD210\_STEG\_01

## PDE9-S9_FD210_STEG_01

**Documented** · Unrestricted global derivative necessity on an unbounded domain

Theorem 1, printed p. 115, and its unrestricted global conclusion (9).

*Version*  
06

**Reading or claim**

~~~~text
For an arbitrary domain and a concave modulus \(\omega\), membership in the literal modulus class is asserted to imply \(|f^{\prime}(z)|\le C D^+\omega(\operatorname{dist}(z,\partial G))\) globally.
~~~~

**Correction or proposal**

~~~~text
Restrict any claimed necessity result to hypotheses that control the depth range and prove the required additional comparison; the unrestricted theorem as printed must not be used. The universally valid Cauchy estimate uses \(\omega(d)/d\).
~~~~

**Evidence**

~~~~text
Let \(G\) be the upper half-plane, \(f(z)=1/(z+i)\), and \(\omega(t)=4(1-e^{-t})\). This is a positive increasing concave subadditive modulus. Convexity of the domain and \(|f^{\prime}|\le1\), together with \(|f|\le1\), give \(|f(z)-f(w)|\le\min(|z-w|,2)\le\omega(|z-w|)\), including the closure. But at \(z=iy\), \(|f^{\prime}(iy)|=(1+y)^{-2}\), while \(D^+\omega(y)=4e^{-y}\); no global constant bounds their ratio. The proof silently restricts a hypothetical bad sequence to boundary distances tending to zero, which this example does not permit. Reviewer check: Let \(G=\{\operatorname{Im}z>0\}\), \(\omega(t)=1-e^{-t}\), and \(f(z)=1/[4(z+i)]\). The modulus is positive, strictly increasing, concave and subadditive. On the closed half-plane, \(|f(z)-f(w)|\le\min(|z-w|/4,1/2)\le1-e^{-|z-w|}\), so the exact displayed modulus condition holds. At \(z=iy\), the ratio in(9) is \(e^y/[4(y+1)^2]\), which is unbounded. The bad sequence escapes to infinite boundary distance, contrary to the proof reduction.
~~~~

**Scope**  
What still holds: This invalidates the printed arbitrary-domain necessity assertion and its unrestricted use in Theorem 3. It does not refute the separate path-integration sufficiency mechanism.

**Attribution**  
Five reviewer observations predate author access; two are explicitly later corroborations. No human-expert or formal-machine certification is claimed. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FD210\_STEG\_01
