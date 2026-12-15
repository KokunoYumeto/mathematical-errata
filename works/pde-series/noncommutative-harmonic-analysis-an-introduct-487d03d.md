# Noncommutative harmonic analysis: An introduction

Fabec, R. C., &amp; Ólafsson, G.

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented

## PDE10-S10_GL244_FABEC_SIGN_04

**Documented** · Wrong sign in the scalar derivative factor

Printed p. 125, equation (3.4), the scalar factor multiplying the weighted Fourier derivative.

*Version*  
07 · n.d.

**Reading or claim**

~~~~text
In equation (3.4), the weighted derivative formula has the factor \(i^{|\alpha|}(2\pi)^{|\alpha|-2N}\) where the differentiated Fourier convention requires \((-i)^{|\alpha|}(2\pi)^{|\alpha|-2N}\). In its one-dimensional case \(N=0\), \(\alpha=1\), the printed formula reads
\[
 \widehat f'(\omega)=2\pi i\,\mathcal F(xf)(\omega).
\]
~~~~

**Correction or proposal**

~~~~text
Replace the scalar factor \(i^{|\alpha|}\) by \((-i)^{|\alpha|}\). The correct identity
\[
 \partial_\omega^\alpha\widehat f
 =\mathcal F\bigl((-2\pi ix)^\alpha f\bigr)
\]
gives this sign before the weighted Laplacian identity is applied. The remaining factors in the weighted formula are unchanged.
~~~~

**Evidence**

~~~~text
For \(f(x)=e^{-\pi x^2}\), one has
\(\widehat f'(1)=-2\pi e^{-\pi}\) and
\(\mathcal F(xf)(1)=-ie^{-\pi}\). The printed right side therefore equals \(2\pi e^{-\pi}\), the opposite sign of the left side.
~~~~

**Scope**  
What still holds: The absolute-value continuity bound following equation (3.4) is unchanged because the corrected scalar has the same modulus. The stated coordinate identities and the current factorial expansion retain the correct sign, so no course theorem requires a mathematical change.

**Attribution**  
These are bounded mathematical checks, not human-expert or formal-machine certification. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_GL244\_FABEC\_SIGN\_04

## PDE10-S10_GL244_FABEC_PHASE_03

**Documented** · Missing frequency normalization in an intermediate phase

Printed p. 125, proof of Theorem 3.4(b), the derivative integral immediately after the words exists and.

*Version*  
07 · n.d.

**Reading or claim**

~~~~text
The source uses \(\widehat f(\omega)=\int e^{-2\pi ix\cdot\omega}f(x)\,dx\). In the derivative integral immediately after its dominated-convergence argument, the printed phase changes to \(e^{-ix\cdot\omega}\), while the multiplier remains \(-2\pi ix_j\). In dimension one this asserts
\[
 \widehat f'(\omega)=\int(-2\pi ix)f(x)e^{-ix\omega}\,dx.
\]
~~~~

**Correction or proposal**

~~~~text
Retain the original phase \(e^{-2\pi ix\omega}\) in the derivative integral. Dominated differentiation then gives
\[
 \widehat f'(\omega)=\int(-2\pi ix)f(x)e^{-2\pi ix\omega}\,dx,
\]
which is the correctly stated formula in Theorem 3.4(b). The same correction applies in each coordinate.
~~~~

**Evidence**

~~~~text
Take \(f(x)=e^{-\pi x^2}\). Its actual Fourier derivative is
\(-2\pi\omega e^{-\pi\omega^2}\), while the printed right side equals
\(-\omega e^{-\omega^2/(4\pi)}\). The derivatives of these two functions at \(\omega=0\) are \(-2\pi\) and \(-1\), respectively. Thus they cannot be equal.
~~~~

**Scope**  
What still holds: The theorem statement and the partial-transform coordinate identities in equations (3.5)–(3.6) retain the correct normalization. Only the intermediate derivative-integral display loses the phase factor; the current exact coordinate proof uses a single explicitly fixed convention.

**Attribution**  
These are bounded mathematical checks, not human-expert or formal-machine certification. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_GL244\_FABEC\_PHASE\_03

## PDE10-S10_GL244_FABEC_POWER_02

**Documented** · Missing power of the weighted differential operator

Printed p. 128, Theorem 3.11 proof, the two-line weighted partial-Fourier identity.

*Version*  
07 · n.d.

**Reading or claim**

~~~~text
In the partial Fourier convention
\(\mathcal F_1 f(\omega,y)=\int e^{-2\pi ix\cdot\omega}f(x,y)\,dx\),
the proof treats multiplication by \((1+|\omega|^2+|y|^2)^N\) as one application of
\[
 L=1-\frac{\Delta_x}{4\pi^2}+|y|^2
\]
inside the partial transform. The printed operator has no power \(N\), although the weight on the preceding line has that power.
~~~~

**Correction or proposal**

~~~~text
Use \(L^N\) in place of \(L\). For each Schwartz function \(g\), integration by parts gives
\[
 \mathcal F_1(Lg)=(1+|\omega|^2+|y|^2)\mathcal F_1g.
\]
Iterating this identity \(N\) times supplies the missing power. Apply it to the indicated polynomial-weighted passive derivative of \(f\), then use the printed integrable-weight estimate. This proves the claimed partial-transform continuity.
~~~~

**Evidence**

~~~~text
Take one transformed coordinate and one passive coordinate, zero derivative multiindices, \(N=2\), and \(f(x,y)=e^{-\pi(x^2+y^2)}\). At \((\omega,y)=(1,0)\), the absolute value of the weighted partial transform is \(4e^{-\pi}\). The absolute value of \(\mathcal F_1(Lf)(1,0)\) is only \(2e^{-\pi}\). Hence the displayed equality is false.
~~~~

**Scope**  
What still holds: Theorem 3.11 and its Schwartz continuity conclusion remain correct. The present mixed-monomial proof expands every derivative and weight explicitly, so it includes the full power required by the source argument.

**Attribution**  
These are bounded mathematical checks, not human-expert or formal-machine certification. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_GL244\_FABEC\_POWER\_02
