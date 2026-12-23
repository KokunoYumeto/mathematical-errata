# Norwegian University of Science and Technology, Department of Mathematical Sciences. (2009, March 30). Solutions for Problem Set Week 7 \[TMA4305 Partial Differential Equations course solutions\].

Norwegian University of Science and Technology, Department of Mathematical Sciences

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented

## PDE9-S9_FI215_NTNU_01

**Documented** · Missing unknown factor

p. 1, Exercise 2.3.10(a), first displayed equation

*Version*  
06

**Reading or claim**

~~~~text
The display is \(F^\prime-a=\delta\), omitting the unknown factor after \(a\).
~~~~

**Correction or proposal**

~~~~text
Write \(F^\prime-aF=\delta\).
~~~~

**Evidence**

~~~~text
The operator immediately above is \(D-a\), and the following integrating-factor identity is \((e^{-ax}F)^\prime=e^{-ax}\delta\). Thus the correct equation contains \(aF\), as the ensuing solution also requires. Reviewer check: The problem explicitly defines \(L=D-a\); the next integrating-factor line and the computed kernel both use the corrected equation. The omission is visible in the actual page image.
~~~~

**Scope**  
What still holds: The subsequent calculation proves the intended identity; this is a local displayed-factor correction.

**Attribution**  
Their independent discovery and later corroboration phases are retained separately; no human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FI215\_NTNU\_01

## PDE9-S9_FI215_NTNU_02

**Documented** · Missing test factor in the first-order pairing

p. 2, Exercise 2.3.10(a), both first-order test integrands

*Version*  
06

**Reading or claim**

~~~~text
The two integrands use \(-\phi^\prime(x)-a\), omitting the test factor in the coefficient term.
~~~~

**Correction or proposal**

~~~~text
Insert \(\phi(x)\) after \(a\) in both integrands.
~~~~

**Evidence**

~~~~text
The transpose of \(D-a\) is \(-D-a\), so its action on the test is \(-\phi^\prime-a\phi\). At the zero test the printed expression need not vanish and can fail to be integrable. The next product derivative in the source contains the intended test factor. Reviewer check: For the zero test the printed integrands would not even represent the zero pairing. The next product derivative \(-\partial_x(e^{ax}\phi(x))\) is the correct expression and identifies the intended repair.
~~~~

**Scope**  
What still holds: The subsequent calculation proves the intended identity; this is a local displayed-factor correction.

**Attribution**  
Their independent discovery and later corroboration phases are retained separately; no human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FI215\_NTNU\_02

## PDE9-S9_FI215_NTNU_03

**Documented** · Missing test factor in the second-order pairing

p. 2, Exercise 2.3.10(b), equation (2), first half-line integrand

*Version*  
06

**Reading or claim**

~~~~text
The half-line integrand contains \(\phi^{\prime\prime}(x)-a^2\), without the test factor after \(a^2\).
~~~~

**Correction or proposal**

~~~~text
Write \(\phi^{\prime\prime}(x)-a^2\phi(x)\).
~~~~

**Evidence**

~~~~text
The full-line pairing immediately before it and the split integrals immediately after it both use \(\phi^{\prime\prime}-a^2\phi\). The omission is visible in the actual page; the subsequent two integrations by parts establish the intended identity. Reviewer check: The preceding full-line pairing and the next split into two integrals both contain the correct test factor. The actual image confirms the isolated omission.
~~~~

**Scope**  
What still holds: The subsequent calculation proves the intended identity; this is a local displayed-factor correction.

**Attribution**  
Their independent discovery and later corroboration phases are retained separately; no human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FI215\_NTNU\_03
