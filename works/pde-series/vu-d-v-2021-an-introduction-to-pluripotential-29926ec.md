# Vu, D.-V. (2021). An introduction to pluripotential theory (June 24 notes). University of Cologne.

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

22 documented

## PDE9-S9_FM219_VU_17

**Documented** · constant holomorphic pullback can be identically minus infinity

Printed p. 10, Lemma 1.3.8, with Definition 1.3.1 on p. 7.

*Version*  
03

**Reading or claim**

~~~~text
The pullback is called subharmonic for every holomorphic map, with no exceptional alternative.
~~~~

**Correction or proposal**

~~~~text
Allow the alternative of an identically \(-\infty\) component, or assume the map does not send any component entirely into the negative-infinite set.
~~~~

**Evidence**

~~~~text
Under the source definition, an identically \(-\infty\) function is excluded. Take \(u(z)=\log|z|\) on a disk and the constant map \(f\equiv0\). Then \(u\circ f\equiv-\infty\). Reviewer check: Take \(u(z)=\log|z|\) on a disk and the constant holomorphic map \(f\equiv0\). Then \(u\circ f\equiv-\infty\), so it does not satisfy the source definition.
~~~~

**Scope**  
What still holds: The nonconstant planar pullback theorem and the smooth chain formula remain valid. The present leaf charts are biholomorphic, so this exception is not used.

**Attribution**  
Independent observations, explicitly later corroboration and the two separately qualified nonactive readings are distinguished. No human expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FM219\_VU\_17

## PDE9-S9_FM219_VU_20

**Documented** · nontrivial holomorphic-family qualification

Printed p. 11, Lemma 1.4.2 and Corollary 1.4.3, under Definition 1.3.1.

*Version*  
03

**Reading or claim**

~~~~text
The logarithmic expressions are called subharmonic without excluding an identically zero function or family.
~~~~

**Correction or proposal**

~~~~text
Add the alternative identically \(-\infty\), or assume that the relevant function or family is not identically zero on each component.
~~~~

**Evidence**

~~~~text
If \(f\equiv0\), or all \(f_j\equiv0\), the logarithm is identically \(-\infty\), which the source definition on p. 7 excludes. This is one shared class-definition issue in the lemma and its immediate corollary. Reviewer check: For \(f\equiv0\), or for all \(f_j\equiv0\), the asserted logarithm is identically \(-\infty\).
~~~~

**Scope**  
What still holds: The nontrivial logarithmic construction and its local calculation remain valid.

**Attribution**  
Independent observations, explicitly later corroboration and the two separately qualified nonactive readings are distinguished. No human expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FM219\_VU\_20

## PDE9-S9_FM219_VU_19

**Documented** · summation variable in the Jensen summand

Printed p. 11, finite Jensen inequality in the proof of Lemma 1.4.1.

*Version*  
03

**Reading or claim**

~~~~text
The sum indexed by \(s\) has the repeated summand \(\chi(b_j)\).
~~~~

**Correction or proposal**

~~~~text
Use \(k^{-1}\sum_{s=1}^k\chi(b_s)\).
~~~~

**Evidence**

~~~~text
The vector \(b_j\) does not vary with the displayed summation variable; Jensen requires the average of the \(k\) sampled values, not \(k\) copies of an unrelated indexed value. Reviewer check: The right side of the Jensen inequality must average the same \(k\) sampled vectors appearing on the left; the displayed free index does not do so.
~~~~

**Scope**  
What still holds: The subsequent Riemann-sum limit and the composition statement survive.

**Attribution**  
Independent observations, explicitly later corroboration and the two separately qualified nonactive readings are distinguished. No human expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FM219\_VU\_19

## PDE9-S9_FM219_VU_18

**Documented** · sampling-vector index range

Printed p. 11, proof of Lemma 1.4.1, definition of the vectors \\(b\_s\\).

*Version*  
03

**Reading or claim**

~~~~text
The vectors are defined only for \(1\le s\le m\), although the sample count is \(k\).
~~~~

**Correction or proposal**

~~~~text
Use \(1\le s\le k\).
~~~~

**Evidence**

~~~~text
The following Jensen expression uses \(b_1,\ldots,b_k\). For \(k>m\), some of these vectors are not defined by the printed range. Reviewer check: The dimension of each vector is \(m\); its sample index runs through the \(k\) circle nodes. Taking \(k>m\) makes the printed definition insufficient for the displayed sum.
~~~~

**Scope**  
What still holds: The finite Jensen construction remains valid.

**Attribution**  
Independent observations, explicitly later corroboration and the two separately qualified nonactive readings are distinguished. No human expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FM219\_VU\_18

## PDE9-S9_FM219_VU_21

**Documented** · missing disk-area normalization

Printed p. 12, proof of Lemma 1.4.7, disk-mean display.

*Version*  
03

**Reading or claim**

~~~~text
The submean step uses an unnormalized Lebesgue disk integral.
~~~~

**Correction or proposal**

~~~~text
Multiply both disk integrals by \(1/(\pi\varepsilon^2)\).
~~~~

**Evidence**

~~~~text
For \(u\equiv1\) and \(\pi\varepsilon^2<1\), the printed first inequality reads \(1\le\pi\varepsilon^2\). The circle submean condition yields the normalized area mean. Reviewer check: For \(u\equiv1\) and \(\pi\varepsilon^2<1\), the first printed inequality becomes \(1\le\pi\varepsilon^2\). The actual image has ordinary integral signs, not mean-integral notation.
~~~~

**Scope**  
What still holds: Strong upper semicontinuity and the removability proof remain valid with normalized means.

**Attribution**  
Independent observations, explicitly later corroboration and the two separately qualified nonactive readings are distinguished. No human expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FM219\_VU\_21

## PDE9-S9_FM219_VU_23

**Documented** · missing modulus on a complex distribution pairing

Printed p. 13, Lemma 1.5.1 continuity estimate.

*Version*  
03

**Reading or claim**

~~~~text
The complex-valued pairing is printed as \(\langle T,f\rangle\le C\|f\|_{C^k}\).
~~~~

**Correction or proposal**

~~~~text
Use \(|\langle T,f\rangle|\le C\|f\|_{C^k}\).
~~~~

**Evidence**

~~~~text
The preceding definition explicitly makes \(T\) complex-valued, so the displayed real order is not defined for a general pairing. The finite-order continuity estimate requires its absolute value. Reviewer check: The stated functional is complex-valued, so a real order relation on its pairing is undefined. The modulus is the usual finite-order continuity estimate.
~~~~

**Scope**  
What still holds: The finite-order continuity characterization is valid with this modulus.

**Attribution**  
Independent observations, explicitly later corroboration and the two separately qualified nonactive readings are distinguished. No human expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FM219\_VU\_23

## PDE9-S9_FM219_VU_01

**Documented** · Cauchy denominator sign

Printed p. 4, proof of Corollary 1.1.2, Cauchy display.

*Version*  
03

**Reading or claim**

~~~~text
The positive Cauchy prefactor is paired with the denominator \(w-z\).
~~~~

**Correction or proposal**

~~~~text
Use \(z-w\) in the denominator, or negate the prefactor.
~~~~

**Evidence**

~~~~text
For the positively parametrized circle used in the next equality and \(f\equiv1\), the printed contour integral is \(-1\), while the asserted value and angular mean are \(1\). Reviewer check: For \(f\equiv1\) and \(z=w+re^{i\theta}\), the printed contour integral divided by \(2\pi i\) equals \(-1\), whereas the subsequent angular average equals \(1\).
~~~~

**Scope**  
What still holds: The harmonic mean identity and its proof stand with this sign repair.

**Attribution**  
Independent observations, explicitly later corroboration and the two separately qualified nonactive readings are distinguished. No human expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FM219\_VU\_01

## PDE9-S9_FM219_VU_02

**Documented** · undefined Poisson-extension label

Printed p. 4, proof of Theorem 1.1.3, sentence after the real-part Poisson-kernel formula.

*Version*  
03

**Reading or claim**

~~~~text
The proof calls the harmonic extension \(\widetilde u\), although the theorem defines it as \(P(f)\).
~~~~

**Correction or proposal**

~~~~text
Use \(P(f)\) consistently in that sentence.
~~~~

**Evidence**

~~~~text
The displayed kernel is integrated against \(f\), and no \(\widetilde u\) is defined in this proof; the immediately following sentence correctly returns to \(P(f)\). Reviewer check: The proof of Theorem 1.1.3 calls its harmonic extension \(\widetilde u\) even though the preceding theorem defines \(P(f)\) and no tilded function is introduced. The next sentence returns to \(P(f)\). Replace the local label consistently. This is a notation slip, with no failure of the Poisson kernel or boundary-continuity exercise.
~~~~

**Scope**  
What still holds: This is a local label slip; the kernel computation is correct. Boundary continuity is expressly left as an exercise and is not claimed here as a printed complete proof.

**Attribution**  
Independent observations, explicitly later corroboration and the two separately qualified nonactive readings are distinguished. No human expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FM219\_VU\_02

## PDE9-S9_FM219_VU_03

**Documented** · radius sign domain

Printed p. 5, ball notation in Section 1.2.

*Version*  
03

**Reading or claim**

~~~~text
The ball radius is declared to lie in \(\mathbb R_{\le0}\).
~~~~

**Correction or proposal**

~~~~text
Declare \(r\in\mathbb R_{>0}\), with radius zero treated separately if desired.
~~~~

**Evidence**

~~~~text
The same page and subsequent local neighborhoods require positive radii. A negative radius does not define the intended nonempty Euclidean ball. Reviewer check: A negative Euclidean radius does not define the intended neighborhoods used in the subsequent semicontinuity arguments.
~~~~

**Scope**  
What still holds: The upper-semicontinuity definitions and all positive-radius arguments retain their intended meaning.

**Attribution**  
Independent observations, explicitly later corroboration and the two separately qualified nonactive readings are distinguished. No human expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FM219\_VU\_03

## PDE9-S9_FM219_VU_04

**Documented** · infimum strict-sublevel set operation

Printed p. 5, proof of Lemma 1.2.1.

*Version*  
03

**Reading or claim**

~~~~text
The strict sublevel of an infimum is printed as \(\bigcap_\alpha\{u_\alpha<a\}\).
~~~~

**Correction or proposal**

~~~~text
Use \(\{\,\inf_\alpha u_\alpha<a\,\}=\bigcup_\alpha\{u_\alpha<a\}\).
~~~~

**Evidence**

~~~~text
Take the continuous constants \(u_1=0\), \(u_2=1\), and \(a=1/2\). The infimum sublevel is the whole domain, but the displayed intersection is empty. An arbitrary intersection of open sets also need not be open. Reviewer check: Take constant functions \(u_1=0\), \(u_2=2\), and \(a=1\). The left side is the whole domain and the printed intersection is empty. The corrected union is open.
~~~~

**Scope**  
What still holds: The lemma is correct after this set-operation repair.

**Attribution**  
Independent observations, explicitly later corroboration and the two separately qualified nonactive readings are distinguished. No human expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FM219\_VU\_04

## PDE9-S9_FM219_VU_06

**Documented** · strict upper-envelope criterion lacks a uniform gap

Printed p. 6, first sentence of the proof of Lemma 1.2.4.

*Version*  
03

**Reading or claim**

~~~~text
The proof infers \(u^*(x)<a\) from \(u(y)<a\) at every point of some neighborhood of \(x\).
~~~~

**Correction or proposal**

~~~~text
Require \(\sup_{B(x,\varepsilon)}u<a\), or a uniform upper bound \(a-\delta\) with \(\delta>0\).
~~~~

**Evidence**

~~~~text
On a neighborhood of zero set \(u(0)=a-1\) and \(u(y)=a-|y|\) for \(y\ne0\). All values are strictly below \(a\), but \(u^*(0)=a\). The later displayed strict supremum bound is the correct stronger condition. Reviewer check: Put \(u(0)=a-1\) and \(u(y)=a-|y|\) for nonzero \(y\) near zero. All values are below \(a\), but \(u^*(0)=a\). The later displayed supremum condition in the proof supplies the needed stronger premise.
~~~~

**Scope**  
What still holds: The lemma and its subsequent neighborhood proof are correct with the uniform-gap formulation.

**Attribution**  
Independent observations, explicitly later corroboration and the two separately qualified nonactive readings are distinguished. No human expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FM219\_VU\_06

## PDE9-S9_FM219_VU_05

**Documented** · uncontrolled global supremal regularization

Printed p. 6, proof of Lemma 1.2.3.

*Version*  
03

**Reading or claim**

~~~~text
The proof claims that \(u_j(x)=\sup_{y\in\Omega}(u(y)-j|x-y|)\) is finite, Lipschitz and decreases to every upper semicontinuous \(u\).
~~~~

**Correction or proposal**

~~~~text
Localize to compact neighborhoods with upper bounds and patch a decreasing continuous approximation, or invoke the general metric-space upper-semicontinuous approximation theorem. The displayed global formula is valid with suitable global growth control, which is not assumed.
~~~~

**Evidence**

~~~~text
For \(\Omega=\mathbb R^2\) and \(u(y)=|y|^2\), every displayed supremum is \(+\infty\), despite \(u\) being finite and smooth. Local upper bounds do not control this global linear penalty. Reviewer check: On \(\Omega=\mathbb C\), take \(u(y)=|y|^2\). Every displayed supremum is \(+\infty\), so it is neither a finite continuous approximant nor a decreasing approximation to \(u\).
~~~~

**Scope**  
What still holds: The existence statement remains valid; this particular unrestricted proof formula fails.

**Attribution**  
Independent observations, explicitly later corroboration and the two separately qualified nonactive readings are distinguished. No human expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FM219\_VU\_05

## PDE9-S9_FM219_VU_07

**Documented** · undefined small-radius symbol

Printed p. 7, final line of Definition 1.3.1.

*Version*  
03

**Reading or claim**

~~~~text
The quantified submean condition ends with \(0<r\le r^{\prime}\), although the radius introduced in the sentence is \(r_z\).
~~~~

**Correction or proposal**

~~~~text
Use \(0<r\le r_z\).
~~~~

**Evidence**

~~~~text
No \(r^{\prime}\) is defined in this definition; the disk containment and the local condition both refer to the previously chosen \(r_z\). Reviewer check: The preceding sentence supplies exactly the local radius \(r_z\); no independent \(r'\) has been defined in the definition.
~~~~

**Scope**  
What still holds: The usual local submean definition is unchanged by this symbol repair.

**Attribution**  
Independent observations, explicitly later corroboration and the two separately qualified nonactive readings are distinguished. No human expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FM219\_VU\_07

## PDE9-S9_FM219_VU_08

**Documented** · local maximum versus attained global supremum

Printed p. 7, first assertion of Theorem 1.3.3.

*Version*  
03

**Reading or claim**

~~~~text
The source says a subharmonic function on a bounded domain is constant if it attains a local maximum.
~~~~

**Correction or proposal**

~~~~text
Use attainment of the supremum over the connected domain. The local strict-maximum prohibition is a different valid statement and does not imply global constancy from a plateau.
~~~~

**Evidence**

~~~~text
On \(D(0,2)\), the continuous subharmonic function \(u(z)=\max\{0,\log|z|\}\), with value zero at the origin, is constant on \(D(0,1)\). Every point there is a non-strict local maximum, but \(u\) is not constant on \(D(0,2)\). Reviewer check: On the unit disk, \(u(z)=\max\{0,\operatorname{Re}z\}\) is subharmonic, nonconstant, and constant on an open left half-disk. Every point there is a non-strict local maximum. Thus the literal local formulation is false.
~~~~

**Scope**  
What still holds: The boundary comparison assertion in the same theorem and the usual global strong maximum principle remain valid.

**Attribution**  
Independent observations, explicitly later corroboration and the two separately qualified nonactive readings are distinguished. No human expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FM219\_VU\_08

## PDE9-S9_FM219_VU_12

**Documented** · displacement integration over the original domain

Printed p. 8, Fubini display in the proof of Theorem 1.3.5.

*Version*  
03

**Reading or claim**

~~~~text
The displacement variable in \(u(z-w)\chi_\varepsilon(w)\) is integrated over \(\Omega\).
~~~~

**Correction or proposal**

~~~~text
Integrate the displacement over \(\mathbb C\), equivalently over \(\operatorname{supp}\chi_\varepsilon\), with the center restricted to the correct interior shrink.
~~~~

**Evidence**

~~~~text
Take \(\Omega=D(10,1)\), \(u\equiv1\), \(z=10\), and \(\varepsilon<1/4\). The convolution over \(\mathbb C\) is \(1\), but the displayed integral over \(\Omega\) is zero because the kernel is supported near zero. Reviewer check: The translated convolution integrals use \(\Omega\) as the displacement integration domain, although the convolution definition integrates on \(\mathbb C\). For \(\Omega=D(10,1)\), \(u=1\), center \(10\) and sufficiently small positive smoothing radius, the valid convolution is one whereas integration over the printed displacement domain gives zero. Use the full displacement plane or the kernel support. This is separate from the empty eroded-domain definition and the radius-versus-center label.
~~~~

**Scope**  
What still holds: Fubini and preservation of the submean inequality then apply as intended.

**Attribution**  
Independent observations, explicitly later corroboration and the two separately qualified nonactive readings are distinguished. No human expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FM219\_VU\_12

## PDE9-S9_FM219_VU_10

**Documented** · unnormalized Poisson integral mass

Printed p. 8, angular integral following (1.3.2).

*Version*  
03

**Reading or claim**

~~~~text
The displayed integral without a prefactor is said to equal \(1\).
~~~~

**Correction or proposal**

~~~~text
Change the claimed value to \(2\pi\), or include \(1/(2\pi)\) in the isolated integral.
~~~~

**Evidence**

~~~~text
For \(r>r^{\prime}>0\), the integral of \((r^2-(r^{\prime})^2)/|re^{i\theta}-r^{\prime}e^{i\theta^{\prime}}|^2\) over \(0\le\theta^{\prime}\le2\pi\) is \(2\pi\). For example, this follows from the geometric Fourier series at \(r^{\prime}/r=1/2\). The preceding line already has the required factor \(1/(2\pi)\). Reviewer check: At \(r'=0\), the integrand is identically one and the interval has length \(2\pi\). The nearby formula already carries the required factor \(1/(2\pi)\).
~~~~

**Scope**  
What still holds: The preceding normalized averaging computation and the monotonicity conclusion remain valid.

**Attribution**  
Independent observations, explicitly later corroboration and the two separately qualified nonactive readings are distinguished. No human expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FM219\_VU\_10

## PDE9-S9_FM219_VU_11

**Documented** · interior convolution distance to the wrong set

Printed p. 8, definition of \\(\\Omega\_\\varepsilon\\) before Theorem 1.3.5.

*Version*  
03

**Reading or claim**

~~~~text
The interior points are required to have distance at least \(\varepsilon\) to \(\Omega\) itself.
~~~~

**Correction or proposal**

~~~~text
Use \(\operatorname{dist}(z,\mathbb C\setminus\Omega)>\varepsilon\), or the corresponding closed-distance condition with support strictly inside the unit disk.
~~~~

**Evidence**

~~~~text
Every point of the open set has distance zero to that set, so the printed definition is empty for \(\varepsilon>0\). The convolution needs its translated support to remain in \(\Omega\). Reviewer check: Every \(z\in\Omega\) has \(\operatorname{dist}(z,\Omega)=0\), so the printed condition produces no points for positive smoothing radius. The intended condition is that the convolution disk remain inside the domain.
~~~~

**Scope**  
What still holds: The local convolution theorem holds on the intended interior shrink.

**Attribution**  
Independent observations, explicitly later corroboration and the two separately qualified nonactive readings are distinguished. No human expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FM219\_VU\_11

## PDE9-S9_FM219_VU_09

**Documented** · Poisson comparison evaluated at the wrong point

Printed p. 8, first display in the proof of Corollary 1.3.4.

*Version*  
03

**Reading or claim**

~~~~text
The left side is \(u(w)\), while the Poisson kernel on the right evaluates the extension at \(z\).
~~~~

**Correction or proposal**

~~~~text
Use \(u(z)\) on the left, as in the correct statement (1.3.1).
~~~~

**Evidence**

~~~~text
On the unit disk centered at \(w=0\), take the harmonic function \(u(z)=-\operatorname{Re}z\) and decreasing continuous approximants \(u_j=u+1/j\). At a fixed positive real \(z\) and large \(j\), the right side is negative, whereas \(u(w)=0\). Reviewer check: For \(u(z)=\operatorname{Re}z\), \(w=0\), and a negative real interior \(z\), the printed inequality would say \(0\le\operatorname{Re}z\). The correct Poisson formula is equality at \(z\).
~~~~

**Scope**  
What still holds: The Poisson inequality and the monotonicity of circle means stand after this point-label repair.

**Attribution**  
Independent observations, explicitly later corroboration and the two separately qualified nonactive readings are distinguished. No human expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FM219\_VU\_09

## PDE9-S9_FM219_VU_13

**Documented** · convolution value at radius instead of center

Printed p. 8, last equality in the proof of Theorem 1.3.5 on that page.

*Version*  
03

**Reading or claim**

~~~~text
The final convolution value is labeled \(u_\varepsilon(r)\).
~~~~

**Correction or proposal**

~~~~text
Use \(u_\varepsilon(z)\).
~~~~

**Evidence**

~~~~text
The integral immediately before it is \(\int u(z-w)\chi_\varepsilon(w)\,dw=u_\varepsilon(z)\). For \(u(z)=\operatorname{Re}z\), center \(z=0\) and real radius \(r>0\), these two values are \(0\) and \(r\). Reviewer check: The defining convolution is \(\int u(z-w)\chi_\varepsilon(w)\,dw\), independent of the test-circle radius in that final expression.
~~~~

**Scope**  
What still holds: The intended submean conclusion is unchanged.

**Attribution**  
Independent observations, explicitly later corroboration and the two separately qualified nonactive readings are distinguished. No human expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FM219\_VU\_13

## PDE9-S9_FM219_VU_16

**Documented** · Laplacian of the quadratic perturbation

Printed p. 9, proof of Lemma 1.3.6, perturbation by the squared distance.

*Version*  
03

**Reading or claim**

~~~~text
For \(v=u-h+\varepsilon|z-w|^2\), the source writes \(\Delta v=\Delta u+\varepsilon\).
~~~~

**Correction or proposal**

~~~~text
Use \(\Delta v=\Delta u+4\varepsilon>0\).
~~~~

**Evidence**

~~~~text
The convention on printed p. 3 is \(\Delta=\partial_x^2+\partial_y^2\), so \(\Delta|z-w|^2=4\). Reviewer check: Both real second derivatives of \(|z-w|^2\) equal two. The intended strict positivity still holds.
~~~~

**Scope**  
What still holds: Strict positivity, the maximum argument and the smooth Laplacian criterion all remain correct.

**Attribution**  
Independent observations, explicitly later corroboration and the two separately qualified nonactive readings are distinguished. No human expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FM219\_VU\_16

## PDE9-S9_FM219_VU_14

**Documented** · extraneous multiplicative center value

Printed p. 9, third line of the radial regularization calculation.

*Version*  
03

**Reading or claim**

~~~~text
The intermediate smaller-scale integral is multiplied by an additional \(u(z)\).
~~~~

**Correction or proposal**

~~~~text
Delete the trailing \(u(z)\) after the inner angular integral.
~~~~

**Evidence**

~~~~text
For \(u\equiv2\) and a normalized kernel, the first comparison becomes \(2\ge4\), which is false. The intended intermediate value is just \(u_{\varepsilon^{\prime}}(z)\). Reviewer check: With \(u\equiv-1\), the printed comparison would include \(-1\ge1\). The correct radial monotonicity compares two normalized averages, not their product with a point value.
~~~~

**Scope**

~~~~text
What still holds: The monotonicity chain is then the valid comparison \(u_\varepsilon\ge u_{\varepsilon^{\prime}}\ge u\).
~~~~

**Attribution**  
Independent observations, explicitly later corroboration and the two separately qualified nonactive readings are distinguished. No human expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FM219\_VU\_14

## PDE9-S9_FM219_VU_15

**Documented** · missing angular normalization factor

Printed p. 9, upper-bound display just before the semicontinuity limit.

*Version*  
03

**Reading or claim**

~~~~text
The convolution is bounded above by the radial integral of the local supremum without a factor \(2\pi\).
~~~~

**Correction or proposal**

~~~~text
Include the factor \(2\pi\), or write directly \(u_\varepsilon(z)\le\sup_{D(z,\varepsilon)}u\).
~~~~

**Evidence**

~~~~text
The normalization is \(2\pi\int_0^\infty r\chi_\varepsilon(r)\,dr=1\). For \(u\equiv1\), the printed bound reads \(1\le1/(2\pi)\). Reviewer check: For \(u\equiv1\), the left side is one and the printed right side is \(1/(2\pi)\), since \(2\pi\int_0^\infty r\chi_\varepsilon(r)\,dr=1\).
~~~~

**Scope**  
What still holds: The semicontinuity squeeze and the theorem are valid after this normalization repair.

**Attribution**  
Independent observations, explicitly later corroboration and the two separately qualified nonactive readings are distinguished. No human expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FM219\_VU\_15
