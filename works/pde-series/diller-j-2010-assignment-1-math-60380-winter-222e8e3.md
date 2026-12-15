# Diller, J. (2010). Assignment 1, Math 60380, Winter 2010 (solutions; due February 5). University of Notre Dame.

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

13 documented

## PDE9-S9_FM219_DILLER_01

**Documented** · undefined harmonic-function label

Physical p. 1, Problem 1(a), final sentence.

*Version*  
03

**Reading or claim**

~~~~text
The sentence makes closedness of \(*du\) equivalent to harmonicity of \(f\), although the function in the problem is \(u\).
~~~~

**Correction or proposal**

~~~~text
Replace \(f\) by \(u\).
~~~~

**Evidence**

~~~~text
No \(f\) is defined there; the immediately preceding identity is \(d*du=\Delta u\,dx\wedge dy\). Reviewer check: The displayed calculation is \(d{*}du=\Delta u\,dx\wedge dy\), so the equivalence concerns the harmonicity of \(u\).
~~~~

**Scope**  
What still holds: The displayed differential identity and its proof are valid.

**Attribution**  
Independent observations, explicitly later corroboration and the two separately qualified nonactive readings are distinguished. No human expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FM219\_DILLER\_01

## PDE9-S9_FM219_DILLER_02

**Documented** · range of the harmonic-conjugate additive constant

Physical p. 1, solution to Problem 1(c).

*Version*  
03

**Reading or claim**

~~~~text
The real harmonic conjugate is written \(\theta+C\) with \(C\) called a complex constant.
~~~~

**Correction or proposal**

~~~~text
Use a real additive constant in this formula.
~~~~

**Evidence**

~~~~text
The problem specifies \(v:\Omega\to\mathbb R\). An imaginary nonzero additive constant, for example \(C=i\), does not give such a real-valued conjugate. Reviewer check: The problem declares \(v:\Omega\to\mathbb R\). If \(v=\theta+C\), a nonreal \(C\) violates that declared range.
~~~~

**Scope**  
What still holds: The conjugate differential remains the angular differential.

**Attribution**  
Independent observations, explicitly later corroboration and the two separately qualified nonactive readings are distinguished. No human expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FM219\_DILLER\_02

## PDE9-S9_FM219_DILLER_05

**Documented** · midpoint convexity without a regularity hypothesis

Physical p. 2, Problem 2, definition and continuity sentence.

*Version*  
03

**Reading or claim**

~~~~text
Convexity is defined only by the midpoint inequality, and automatic continuity is then asserted.
~~~~

**Correction or proposal**

~~~~text
Use ordinary convexity with all real weights on a convex domain, or add a regularity hypothesis such as local boundedness above to midpoint convexity.
~~~~

**Evidence**

~~~~text
A discontinuous additive function on \(\mathbb R\), extended by \(\psi(x,y)=A(x)\), satisfies the midpoint equality but is not continuous. Such additive functions are obtained from a non-linear assignment on a Hamel basis. The midpoint hypothesis alone therefore does not justify the asserted regularity or the circle integration. Reviewer check: A discontinuous additive function \(A:\mathbb R\to\mathbb R\), constructed from a nonstandard linear map on a Hamel basis, gives \(\psi(x,y)=A(x)\). It satisfies midpoint equality everywhere but is not continuous or upper semicontinuous, hence is not subharmonic.
~~~~

**Scope**  
What still holds: For the ordinary finite convex functions intended by the exercise, continuity and the circle proof are valid. The present entries use full extended concavity and prove continuity of finite caps.

**Attribution**  
Independent observations, explicitly later corroboration and the two separately qualified nonactive readings are distinguished. No human expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FM219\_DILLER\_05

## PDE9-S9_FM219_DILLER_06

**Documented** · convexity arguments outside the declared domain

Physical p. 2, Problem 2, domain of the quantified endpoint pair.

*Version*  
03

**Reading or claim**

~~~~text
The function is defined on an arbitrary open \(\Omega\), but the midpoint inequality is quantified over all \(z,w\in\mathbb R^2\).
~~~~

**Correction or proposal**

~~~~text
Quantify over segments contained in \(\Omega\), or specify a convex domain and take \(z,w\in\Omega\); use interior comparison disks.
~~~~

**Evidence**

~~~~text
For a proper open disk, many of these values are undefined. The later circle proof needs a disk with closure inside the function domain. Reviewer check: For a proper open domain, values outside \(\Omega\) are not defined. The local submean proof works on every compactly contained disk once the domain is stated correctly.
~~~~

**Scope**  
What still holds: The local convex-to-subharmonic construction is unaffected by this domain correction.

**Attribution**  
Independent observations, explicitly later corroboration and the two separately qualified nonactive readings are distinguished. No human expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FM219\_DILLER\_06

## PDE9-S9_FM219_DILLER_03

**Documented** · right-normal directional derivative sign

Physical p. 2, first displayed normal derivative in Problem 1(d).

*Version*  
03

**Reading or claim**

~~~~text
After correctly defining the right normal as \((\gamma_2^{\prime},-\gamma_1^{\prime})/|\gamma^{\prime}|\), the source prints the opposite dot-product numerator.
~~~~

**Correction or proposal**

~~~~text
Use \((u_x\gamma_2^{\prime}-u_y\gamma_1^{\prime})/|\gamma^{\prime}|\).
~~~~

**Evidence**

~~~~text
For \(\gamma(t)=(t,0)\) and \(u(x,y)=y\), the right normal is \((0,-1)\) and the derivative is \(-1\); the printed numerator gives \(+1\). The subsequent line integral has the correct orientation. Reviewer check: On the curve \(\gamma(t)=(t,0)\) with \(u(x,y)=y\), the right-hand normal derivative is \(-1\), while the printed numerator gives \(+1\). The subsequent integral formula uses the correct orientation.
~~~~

**Scope**  
What still holds: The flux identity in the problem and the subsequent integral expression remain valid.

**Attribution**  
Independent observations, explicitly later corroboration and the two separately qualified nonactive readings are distinguished. No human expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FM219\_DILLER\_03

## PDE9-S9_FM219_DILLER_07

**Documented** · strict logarithmic concavity at equal arguments

Physical p. 2, last line of the solution to Problem 2.

*Version*  
03

**Reading or claim**

~~~~text
The strict logarithmic midpoint inequality is stated for every positive pair \(x,y\).
~~~~

**Correction or proposal**

~~~~text
Require \(x\ne y\) for the strict version, or use a non-strict inequality for all positive pairs.
~~~~

**Evidence**

~~~~text
At \(x=y=1\), both sides are zero, so the printed strict inequality is false. Reviewer check: At \(x=y=1\), both sides are zero. Distinct positive pairs still prove the intended failure of convexity.
~~~~

**Scope**  
What still holds: The nonconvexity example only needs one unequal pair and remains valid.

**Attribution**  
Independent observations, explicitly later corroboration and the two separately qualified nonactive readings are distinguished. No human expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FM219\_DILLER\_07

## PDE9-S9_FM219_DILLER_04

**Documented** · Leibniz sign in Green identity

Physical p. 2, solution to Problem 1(e), expanded exterior derivative.

*Version*  
03

**Reading or claim**

~~~~text
The final term of \(d(u*dv-v*du)\) is printed as \(+v\,d*du\).
~~~~

**Correction or proposal**

~~~~text
Use \(-v\,d*du\).
~~~~

**Evidence**

~~~~text
The product rule gives \(-d(v*du)=-dv\wedge*du-v\,d*du\). With \(v=1\) and \(u=x^2+y^2\), the printed last term has the opposite sign from the derivative of \(-*du\). Reviewer check: The product rule gives \(du\wedge {*}dv+u\,d{*}dv-dv\wedge {*}du-v\,d{*}du\). The source’s next line and the stated Green identity already require this minus sign.
~~~~

**Scope**  
What still holds: The stated Green identity and its final Laplacian expression are correct.

**Attribution**  
Independent observations, explicitly later corroboration and the two separately qualified nonactive readings are distinguished. No human expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FM219\_DILLER\_04

## PDE9-S9_FM219_DILLER_09

**Documented** · target domain in the local pullback proof

Physical p. 3, solution to Problem 5, local invertible image.

*Version*  
03

**Reading or claim**

~~~~text
The image \(f(V)\) is placed in \(\Omega^{\prime}\).
~~~~

**Correction or proposal**

~~~~text
Use \(f(V)\subset\Omega\).
~~~~

**Evidence**

~~~~text
The standing map is \(f:\Omega^{\prime}\to\Omega\); its image is in the target \(\Omega\), not generally the source. A translation between disjoint disks already distinguishes them. Reviewer check: The map in the problem has type \(f:\Omega'\to\Omega\). For disjoint translated disks the printed target inclusion is false even for a biholomorphism.
~~~~

**Scope**  
What still holds: The local invertibility argument is otherwise unchanged.

**Attribution**  
Independent observations, explicitly later corroboration and the two separately qualified nonactive readings are distinguished. No human expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FM219\_DILLER\_09

## PDE9-S9_FM219_DILLER_12

**Documented** · power-map radial scaling at two occurrences

Physical p. 4, Problem 5 solution: the second integrand and the last two integrands of the same angular-substitution display.

*Version*  
03

**Reading or claim**

~~~~text
First occurrence: The angular multiple is introduced while the radius stays \(r\). Second occurrence: After changing the angle, the integrands become \(u(e^{i\phi})\), with no radius factor.
~~~~

**Correction or proposal**

~~~~text
First occurrence: Use \(u(r^ke^{ik\theta})\). Subsequent occurrences: Keep \(u(r^ke^{i\phi})\) throughout the angular substitution and periodicity step.
~~~~

**Evidence**

~~~~text
First occurrence check: The identity \((re^{i\theta})^k=r^ke^{ik\theta}\) requires radius \(r^k\). For \(u(z)=|z|^2\), \(k=2\), and \(r=1/2\), the composed value is \(1/16\), not \(1/4\). Second occurrence check: Even after repairing the preceding power, the circle has radius \(r^k\), not one. For \(u(z)=|z|^2\) and \(0<r<1\), these averages differ. A unit circle need not even lie in the local target domain. Reviewer check: For \(u(z)=|z|^2\), the correct average is \(r^{2k}\), not \(r^2\) or one. The radius must stay below the target disk after the normal form is chosen.
~~~~

**Scope**  
What still holds: The change-of-variable proof works at the correctly powered radius. The local argument then remains inside its small target disk.

**Attribution**  
Independent observations, explicitly later corroboration and the two separately qualified nonactive readings are distinguished. No human expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FM219\_DILLER\_12

## PDE9-S9_FM219_DILLER_15

**Documented** · missing normalized-circle factor in the submean step

Physical p. 4, final lower bound in the same averaging display.

*Version*  
03

**Reading or claim**

~~~~text
The unnormalized angular integral is compared directly with \(u(0)\).
~~~~

**Correction or proposal**

~~~~text
Put \(1/(2\pi)\) before the angular averages, or compare the unnormalized final integral with \(2\pi u(0)\).
~~~~

**Evidence**

~~~~text
For the harmonic constant \(u\equiv-1\), the printed inequality is \(-2\pi\ge-1\), which is false. The normalized circle average equals \(-1\). Reviewer check: For \(u\equiv-1\), the printed last inequality says \(-2\pi\ge-1\), which is false. The normalized submean inequality is correct.
~~~~

**Scope**  
What still holds: The intended submean inequality and pullback conclusion remain valid.

**Attribution**  
Independent observations, explicitly later corroboration and the two separately qualified nonactive readings are distinguished. No human expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FM219\_DILLER\_15

## PDE9-S9_FM219_DILLER_11

**Documented** · power applied to the value instead of the argument

Physical p. 4, first integrand in the power-map averaging display.

*Version*  
03

**Reading or claim**

~~~~text
The first integrand is printed as \(u(re^{i\theta})^k\).
~~~~

**Correction or proposal**

~~~~text
Use \(u((re^{i\theta})^k)\).
~~~~

**Evidence**

~~~~text
The function under study is \(w\mapsto u(w^k)\). For \(u\equiv2\) and \(k=2\), the printed value power is \(4\), while the intended composed function is \(2\). Reviewer check: For \(u\equiv2\) and \(k=2\), the printed left integral has value \(8\pi\), while the next integral has value \(4\pi\).
~~~~

**Scope**  
What still holds: This restores the intended composition calculation.

**Attribution**  
Independent observations, explicitly later corroboration and the two separately qualified nonactive readings are distinguished. No human expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FM219\_DILLER\_11

## PDE9-S9_FM219_DILLER_14

**Documented** · imaginary factor in a real angular endpoint

Physical p. 4, upper endpoint of the substituted angular integral.

*Version*  
03

**Reading or claim**

~~~~text
The upper endpoint is \(2\pi i k\).
~~~~

**Correction or proposal**

~~~~text
Use \(2\pi k\).
~~~~

**Evidence**

~~~~text
The real substitution \(\phi=k\theta\), \(0\le\theta\le2\pi\), has upper endpoint \(2\pi k\). No complex contour is introduced in this real averaging calculation. Reviewer check: The change of real variable sends the interval \([0,2\pi]\) to \([0,2\pi k]\), not a complex segment.
~~~~

**Scope**  
What still holds: The periodicity reduction to one angular period is then valid.

**Attribution**  
Independent observations, explicitly later corroboration and the two separately qualified nonactive readings are distinguished. No human expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FM219\_DILLER\_14

## PDE9-S9_FM219_DILLER_10

**Documented** · missing critical value in the local power normal form

Physical pp. 3--4, critical-point normal form in Problem 5.

*Version*  
03

**Reading or claim**

~~~~text
The source writes \(f=g^k\) with \(g(P)=0\), without first assuming \(f(P)=0\).
~~~~

**Correction or proposal**

~~~~text
Use \(f=f(P)+g^k\), or translate the target and the subharmonic function before writing the power normal form.
~~~~

**Evidence**

~~~~text
For \(f(z)=1+z^2\) at \(P=0\), the stated equality would give \(1=f(0)=g(0)^2=0\). Reviewer check: For \(f(z)=1+z^2\) at \(P=0\), a conformal \(g\) satisfying \(f=g^k\) would have \(g(P)=0\) from the critical derivative and therefore \(f(P)=0\), a contradiction.
~~~~

**Scope**  
What still holds: The holomorphic pullback theorem survives with the standard translation.

**Attribution**  
Independent observations, explicitly later corroboration and the two separately qualified nonactive readings are distinguished. No human expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FM219\_DILLER\_10
