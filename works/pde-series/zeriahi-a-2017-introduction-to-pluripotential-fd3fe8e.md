# Zeriahi, A. (2017). Introduction to pluripotential theory \[SEAMS School lecture notes\].

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented

## PDE10-S10_GD236_ZERIAHI_POLAR_01

**Documented** · Polar integration with normalized sphere measure

Printed23 normalized sphere convention; printed24 Remark1.35 first display

*Version*  
06

**Reading or claim**

~~~~text
With \(d\sigma\) defined on p.~23 as normalized area measure on the unit sphere, Remark~1.35, p.~24, prints
\[
 \int_{|\zeta|<1}u(a+r\zeta)\,d\lambda(\zeta)
 =\int_0^r t^{2n-1}\,dt\int_{|\xi|=1}u(a+t\xi)\,d\sigma(\xi).
\]
~~~~

**Correction or proposal**

~~~~text
With the stated normalized \(d\sigma\), write
\[
 \int_{|\zeta|<1}u(a+r\zeta)\,d\lambda(\zeta)
 =\frac{2n\kappa_{2n}}{r^{2n}}
   \int_0^r t^{2n-1}\,dt\int_{|\xi|=1}u(a+t\xi)\,d\sigma(\xi).
\]
Equivalently, integrate over \(0<t<1\) with factor \(2n\kappa_{2n}\) and argument \(a+rt\xi\). This preserves the subsequent ball-average normalization.
~~~~

**Evidence**

~~~~text
Take \(u\equiv1\), and let \(\kappa_{2n}\) denote the ordinary volume of the unit ball, as on the same page. The left-hand side is \(\kappa_{2n}\), whereas the printed right-hand side is \(r^{2n}/(2n)\). For example, in one complex dimension with \(r=1\), these are \(\pi\) and \(1/2\). The formula therefore loses both the radius scaling of the left integral and the ordinary sphere area corresponding to the normalized measure. The subsequent normalized ball submean inequality is valid; this is a defect of the preceding change-of-variables identity.
~~~~

**Scope**  
What still holds: The normalized ball submean inequality in Remark1.35 remains valid. Restoring both the sphere-area multiplier and the inverse radius power makes its preceding polar change-of-variables identity correct under the stated probability-measure convention.

**Attribution**

~~~~text
The reviewer tested the printed polar identity on the constant function and found that the two sides are \(\pi\) and \(1/2\) in complex dimension one at unit radius. The author independently repeated the actual-page calculation after receiving only the locator. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.
~~~~

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_GD236\_ZERIAHI\_POLAR\_01

## PDE10-S10_GD236_ZERIAHI_RADIAL_02

**Documented** · The normalization of a radial mollifier

Printed28 Proposition1.45 radial-convolution display, with printed23 normalized sphere measure

*Version*  
06

**Reading or claim**

~~~~text
For a radial mollifier of ordinary Lebesgue integral one, Proposition~1.45, p.~28, prints
\[
 u_\varepsilon(z)=\int_0^1 r^{2n-1}\rho(r)\,dr
                  \int_{|\xi|=1}u(z+\varepsilon r\xi)\,d\sigma(\xi),
\]
where \(d\sigma\) retains the normalized sphere-area convention of p.~23.
~~~~

**Correction or proposal**

~~~~text
Insert the ordinary sphere area \(2n\kappa_{2n}\):
\[
 u_\varepsilon(z)=2n\kappa_{2n}\int_0^1 r^{2n-1}\rho(r)\,dr
                  \int_{|\xi|=1}u(z+\varepsilon r\xi)\,d\sigma(\xi).
\]
Alternatively use ordinary, unnormalized surface measure in this display and explicitly change the convention. The unit-mass convolution then remains normalized.
~~~~

**Evidence**

~~~~text
For \(u\equiv1\), the convolution on the left equals one. Since the mollifier has ordinary Lebesgue integral one,
\(2n\kappa_{2n}\int_0^1r^{2n-1}\rho(r)\,dr=1\).
The printed right-hand side is therefore \((2n\kappa_{2n})^{-1}\), not one. In one complex dimension it is \((2\pi)^{-1}\). The monotonicity conclusion survives multiplication by the missing positive constant.
~~~~

**Scope**  
What still holds: Proposition1.45 retains its radial regularization, monotonicity and canonical recovery conclusions. The missing positive sphere-area multiplier is needed for the displayed mixture to equal the unit-mass convolution; inserting it preserves the mean monotonicity argument.

**Attribution**

~~~~text
The unit-mass radial convolution of the constant function is one, whereas the printed normalized-sphere mixture is \((2n\kappa_{2n})^{-1}\). The exact final repair restores the positive sphere-area multiplier, preserving the monotonicity conclusion. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.
~~~~

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_GD236\_ZERIAHI\_RADIAL\_02

## PDE10-S10_GD236_ZERIAHI_SUPPORT_03

**Documented** · The scaled kernel and its common translated support

Printed31, Theorem1.49 proof, sole fixed-mollifier equicontinuity display; mollifier definition printed27–28.

*Version*  
06

**Reading or claim**

~~~~text
The displayed equicontinuity estimate on p.~31 reads \[ |u_j*\rho_\varepsilon(x)-u_j*\rho_\varepsilon(y)|\leq \sup_{|t|\leq\varepsilon}|\rho(x-t)-\rho(y-t)|\,\|u_j\|_{L^1(B(a,\varepsilon))}, \qquad x,y\in B(a,\eta),\quad 0<\eta<\varepsilon/2. \] The source defines \(\rho_\varepsilon(z)=\varepsilon^{-2n}\rho(z/\varepsilon)\), with \(\rho\) radial, nonnegative, smooth, of unit integral and supported in the unit ball.
~~~~

**Correction or proposal**

~~~~text
For a compact set \(K\Subset\Omega\) containing the supports of \(\rho_\varepsilon(x-\cdot)\) and \(\rho_\varepsilon(y-\cdot)\), use \[ |u_j*\rho_\varepsilon(x)-u_j*\rho_\varepsilon(y)|\leq \|u_j\|_{L^1(K)}\sup_{t\in K}|\rho_\varepsilon(x-t)-\rho_\varepsilon(y-t)|\leq \|u_j\|_{L^1(K)}\|\nabla\rho_\varepsilon\|_\infty |x-y|. \] For centers in \(\overline{B(a,\eta)}\), one may take \(K=\overline{B(a,\varepsilon+\eta)}\Subset\Omega\). The scaled kernel and the common translated-support set must both be retained. Uniform local integral bounds then give the required equicontinuity for fixed \(\varepsilon\).
~~~~

**Evidence**

~~~~text
Take complex dimension one, \(\Omega=B(4,1)\), \(a=4\), \(\varepsilon=1/4\), \(\eta=1/16\), \(x=4\), and \(y=4+h\) with \(0<h<\eta\). Let every \(u_j(z)=|z-4|^2-1\), a smooth negative plurisubharmonic function on \(\Omega\). Radial symmetry gives \(u_j*\rho_\varepsilon(z)=|z-4|^2-1+c_\varepsilon\), so the left-hand side is \(h^2>0\). For \(|t|\leq1/4\), both \(x-t\) and \(y-t\) lie outside the unit ball, so the printed right-hand side is zero. Thus the literal display is false. The issue is confined to the fixed-kernel estimate; the compactness and Hartogs conclusions admit the corrected argument.
~~~~

**Scope**  
What still holds: Theorem1.49 retains its compactness and Hartogs conclusions. For each fixed smoothing radius, the corrected scaled kernel and common translated-support compact set give the required uniform equicontinuity from the already established local integral bounds.

**Attribution**  
The author independently used a translated quadratic function, and the reviewer independently used a translated harmonic function, to obtain a positive left difference while the literal unscaled-kernel supremum vanishes. Both final checks require the scaled kernel and one compact set containing all translated supports, which gives the gradient bound and fixed-scale equicontinuity. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_GD236\_ZERIAHI\_SUPPORT\_03
