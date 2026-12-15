# Some thoughts on the Cauchy transform and on the Hilbert transform

Wagner, P.

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

10 documented

## PDE10-S9_ET200_WAG_01

**Documented** · example input-sign mismatch

Example 3.7(a), PDF pp. 9--10, compared with Proposition 3.5 on p. 9.

*Version*  
06 · 2026

**Reading or claim**

~~~~text
The example starts with \(S(\xi)=\pi e^{-|\xi|}\), but assigns \(Q^{-1}S=\pi(Y(\xi)e^{-\xi},Y(-\xi)e^\xi)\), where the preceding definition is \(Q(S^+,S^-)=S^+-S^-\).
~~~~

**Correction or proposal**

~~~~text
Either change the example's initial \(S\) to \(\pi\operatorname{sgn}(\xi)e^{-|\xi|}\), preserving its subsequent formulas, or negate the lower component and recompute its lower half-plane value and jump for the even input.
~~~~

**Evidence**

~~~~text
The inverse pair displayed in Example3.7(a) subtracts to \(\pi\operatorname{sign}(\xi)e^{-|\xi|}\). It does not subtract to the stated even function. The printed analytic functions have jump \(ix/(1+x^2)\), whose Fourier transform is precisely the odd signed expression. Changing the input to that expression preserves the following calculations; retaining the even input requires changing the lower component and the jump instead.
~~~~

**Scope**  
What still holds: The checked general Fourier--Laplace and Cauchy-transform rules in Tags 00CM and 01KC remain valid. Their direct proofs do not use this example.

**Attribution**  
Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_ET200\_WAG\_01

## PDE9-S9_ET200_WAG_01

**Documented** · example input-sign mismatch

Example 3.7(a), PDF pp. 9--10, compared with Proposition 3.5 on p. 9.

*Version*  
06 · 2026

**Reading or claim**

~~~~text
The example starts with \(S(\xi)=\pi e^{-|\xi|}\), but assigns \(Q^{-1}S=\pi(Y(\xi)e^{-\xi},Y(-\xi)e^\xi)\), where the preceding definition is \(Q(S^+,S^-)=S^+-S^-\).
~~~~

**Correction or proposal**

~~~~text
Either change the example's initial \(S\) to \(\pi\operatorname{sgn}(\xi)e^{-|\xi|}\), preserving its subsequent formulas, or negate the lower component and recompute its lower half-plane value and jump for the even input.
~~~~

**Evidence**

~~~~text
The inverse pair displayed in Example3.7(a) subtracts to \(\pi\operatorname{sign}(\xi)e^{-|\xi|}\). It does not subtract to the stated even function. The printed analytic functions have jump \(ix/(1+x^2)\), whose Fourier transform is precisely the odd signed expression. Changing the input to that expression preserves the following calculations; retaining the even input requires changing the lower component and the jump instead.
~~~~

**Scope**  
What still holds: The checked general Fourier--Laplace and Cauchy-transform rules in Tags 00CM and 01KC remain valid. Their direct proofs do not use this example.

**Attribution**  
Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_ET200\_WAG\_01

## PDE10-S9_ET200_WAG_02

**Documented** · second example input-sign mismatch

Example 3.7(d), PDF p. 10, with the same difference definition on p. 9.

*Version*  
06 · 2026

**Reading or claim**

~~~~text
The source takes \(S=2\pi(\delta_1+\delta_{-1})\) but gives the inverse pair \((2\pi\delta_1,2\pi\delta_{-1})\) and the jump \(2i\sin x\).
~~~~

**Correction or proposal**

~~~~text
Change the starting sum to the difference if retaining the example's stated half-plane functions and sine jump.
~~~~

**Evidence**

~~~~text
The defined difference map sends the displayed pair to \(2\pi(\delta_1-\delta_{-1})\). Its two Laplace values are \(e^{iz}\) and \(e^{-iz}\), with sine jump. Thus changing the stated input sum to a difference is the exact local repair when retaining the printed outputs.
~~~~

**Scope**  
What still holds: The later discontinuity example using the sine jump has the correct represented distribution. The repair concerns the input line of Example 3.7(d).

**Attribution**  
Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_ET200\_WAG\_02

## PDE9-S9_ET200_WAG_02

**Documented** · second example input-sign mismatch

Example 3.7(d), PDF p. 10, with the same difference definition on p. 9.

*Version*  
06 · 2026

**Reading or claim**

~~~~text
The source takes \(S=2\pi(\delta_1+\delta_{-1})\) but gives the inverse pair \((2\pi\delta_1,2\pi\delta_{-1})\) and the jump \(2i\sin x\).
~~~~

**Correction or proposal**

~~~~text
Change the starting sum to the difference if retaining the example's stated half-plane functions and sine jump.
~~~~

**Evidence**

~~~~text
The defined difference map sends the displayed pair to \(2\pi(\delta_1-\delta_{-1})\). Its two Laplace values are \(e^{iz}\) and \(e^{-iz}\), with sine jump. Thus changing the stated input sum to a difference is the exact local repair when retaining the printed outputs.
~~~~

**Scope**  
What still holds: The later discontinuity example using the sine jump has the correct represented distribution. The repair concerns the input line of Example 3.7(d).

**Attribution**  
Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_ET200\_WAG\_02

## PDE10-S9_ET200_WAG_04

**Documented** · zero-distribution exception to a membership iff

Example 4.8 continuation, first paragraph after the opening sentence on PDF p. 18.

*Version*  
06 · 2026

**Reading or claim**

~~~~text
The source states \(T_{0,\zeta}=(x+i0)^\zeta-(x-i0)^\zeta\in\widetilde W_0\) if and only if \(\operatorname{Re}\zeta<0\).
~~~~

**Correction or proposal**

~~~~text
Add the exceptional set \(\zeta\in\mathbb N_0\) to this membership sentence. The displayed Hilbert-transform formula remains stated on its valid negative-real-part range; membership of a zero jump does not identify a polynomial with its canonical Cauchy representative.
~~~~

**Evidence**

~~~~text
For every nonnegative integer \(k\), both boundary powers are the polynomial \(x^k\); their difference is zero and belongs to every \(W_\alpha\) and to \(\widetilde W_0\). Hence the printed only-if direction omits this exceptional case. For a nonzero homogeneous jump the scaling exclusion is valid. Add \(\zeta\in\mathbb N_0\) to the membership sentence and keep the Hilbert formula on its stated negative-real-part domain.
~~~~

**Scope**  
What still holds: No selected entry uses this homogeneous-transform example. The local exception does not affect the compact Cauchy-transform domain.

**Attribution**  
Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_ET200\_WAG\_04

## PDE9-S9_ET200_WAG_04

**Documented** · zero-distribution exception to a membership iff

Example 4.8 continuation, first paragraph after the opening sentence on PDF p. 18.

*Version*  
06 · 2026

**Reading or claim**

~~~~text
The source states \(T_{0,\zeta}=(x+i0)^\zeta-(x-i0)^\zeta\in\widetilde W_0\) if and only if \(\operatorname{Re}\zeta<0\).
~~~~

**Correction or proposal**

~~~~text
Add the exceptional set \(\zeta\in\mathbb N_0\) to this membership sentence. The displayed Hilbert-transform formula remains stated on its valid negative-real-part range; membership of a zero jump does not identify a polynomial with its canonical Cauchy representative.
~~~~

**Evidence**

~~~~text
For every nonnegative integer \(k\), both boundary powers are the polynomial \(x^k\); their difference is zero and belongs to every \(W_\alpha\) and to \(\widetilde W_0\). Hence the printed only-if direction omits this exceptional case. For a nonzero homogeneous jump the scaling exclusion is valid. Add \(\zeta\in\mathbb N_0\) to the membership sentence and keep the Hilbert formula on its stated negative-real-part domain.
~~~~

**Scope**  
What still holds: No selected entry uses this homogeneous-transform example. The local exception does not affect the compact Cauchy-transform domain.

**Attribution**  
Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_ET200\_WAG\_04

## PDE10-S9_ET200_WAG_03

**Documented** · integration-variable typo

Last displayed integral in the proof of Proposition 3.12, PDF p. 13.

*Version*  
06 · 2026

**Reading or claim**

~~~~text
The formula for the convolution at zero writes \(\int_0^\infty T^+(x)e^{i\zeta\xi}\,dx\).
~~~~

**Correction or proposal**

~~~~text
Replace \(e^{i\zeta\xi}\) by \(e^{i\zeta x}\) in that integral.
~~~~

**Evidence**

~~~~text
The convolution at zero integrates its first argument at \(x\) and its second at \(-x\). The exponential must therefore be \(e^{i\zeta x}\). The source instead leaves \(\xi\) free inside an integral in \(x\). The corrected integral agrees with the previously defined Laplace transform.
~~~~

**Scope**  
What still holds: The Cauchy reconstruction formula remains valid. The Tag 01KC literature note explicitly repairs this printed dummy-variable mismatch.

**Attribution**  
Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_ET200\_WAG\_03

## PDE9-S9_ET200_WAG_03

**Documented** · integration-variable typo

Last displayed integral in the proof of Proposition 3.12, PDF p. 13.

*Version*  
06 · 2026

**Reading or claim**

~~~~text
The formula for the convolution at zero writes \(\int_0^\infty T^+(x)e^{i\zeta\xi}\,dx\).
~~~~

**Correction or proposal**

~~~~text
Replace \(e^{i\zeta\xi}\) by \(e^{i\zeta x}\) in that integral.
~~~~

**Evidence**

~~~~text
The convolution at zero integrates its first argument at \(x\) and its second at \(-x\). The exponential must therefore be \(e^{i\zeta x}\). The source instead leaves \(\xi\) free inside an integral in \(x\). The corrected integral agrees with the previously defined Laplace transform.
~~~~

**Scope**  
What still holds: The Cauchy reconstruction formula remains valid. The Tag 01KC literature note explicitly repairs this printed dummy-variable mismatch.

**Attribution**  
Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_ET200\_WAG\_03

## PDE10-S9_ET200_WAG_05

**Documented** · local source correction

PDF p.9, sentence immediately preceding Proposition3.5.

*Version*  
06 · 2026

**Reading or claim**

~~~~text
The jump \([f]\) is assigned to \(\widetilde V_1\), although the defined map \(P\) applies the Fourier transform to that jump.
~~~~

**Correction or proposal**

~~~~text
Use \([f]\in\widetilde W_0\), or write \(\mathcal F[f]\in\widetilde V_1\). The displayed definition of \(P\) already has the correct Fourier transform.
~~~~

**Evidence**

~~~~text
The jump itself lies in \(\widetilde W_0=\mathcal F^{-1}\widetilde V_1\). For example \(C_{\delta_0}\) has jump \(\delta_0\); the latter is not in \(V_1\), since \(\lambda\delta_0(\lambda x)=\delta_0\). The Fourier transform of the jump, rather than the jump, is the object assigned to \(\widetilde V_1\).
~~~~

**Scope**  
What still holds: The Cauchy and Fourier–Laplace reconstruction rules remain valid; this is a local space-label slip.

**Attribution**  
No author corroboration, human-expert review, or formal-machine verification is asserted. Check events recorded: targeted proof check. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_ET200\_WAG\_05

## PDE9-S9_ET200_WAG_05

**Documented** · local source correction

PDF p.9, sentence immediately preceding Proposition3.5.

*Version*  
06 · 2026

**Reading or claim**

~~~~text
The jump \([f]\) is assigned to \(\widetilde V_1\), although the defined map \(P\) applies the Fourier transform to that jump.
~~~~

**Correction or proposal**

~~~~text
Use \([f]\in\widetilde W_0\), or write \(\mathcal F[f]\in\widetilde V_1\). The displayed definition of \(P\) already has the correct Fourier transform.
~~~~

**Evidence**

~~~~text
The jump itself lies in \(\widetilde W_0=\mathcal F^{-1}\widetilde V_1\). For example \(C_{\delta_0}\) has jump \(\delta_0\); the latter is not in \(V_1\), since \(\lambda\delta_0(\lambda x)=\delta_0\). The Fourier transform of the jump, rather than the jump, is the object assigned to \(\widetilde V_1\).
~~~~

**Scope**  
What still holds: The Cauchy and Fourier–Laplace reconstruction rules remain valid; this is a local space-label slip.

**Attribution**  
No author corroboration, human-expert review, or formal-machine verification is asserted. Check events recorded: targeted proof check. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_ET200\_WAG\_05
