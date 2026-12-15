# Faris, W. G. (2009, January 2). Methods of applied mathematics: Second semester lecture notes. University of Arizona.

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

6 documented

## PDE10-S9_EP196_FARIS_03

**Documented** · misprint

printed13, first integral in(1.39)

*Version*  
06

**Reading or claim**

~~~~text
The inverse Fourier integral for \(\delta\) is printed with both limits \(+\infty\).
~~~~

**Correction or proposal**

~~~~text
The lower limit must be \(-\infty\): \(\delta(x)=(2\pi)^{-1}\int_{-\infty}^{\infty}e^{ikx}\,dk\), distributionally.
~~~~

**Evidence**

~~~~text
The Fourier inversion formula used earlier integrates over the whole real axis; equal displayed limits cannot give \(\delta\).
~~~~

**Scope**  
What still holds: The adopted Fourier convention and the principal-value transform(1.34) remain unchanged.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EP196\_FARIS\_03

## PDE9-S9_EP196_FARIS_03

**Documented** · misprint

printed13, first integral in(1.39)

*Version*  
06

**Reading or claim**

~~~~text
The inverse Fourier integral for \(\delta\) is printed with both limits \(+\infty\).
~~~~

**Correction or proposal**

~~~~text
The lower limit must be \(-\infty\): \(\delta(x)=(2\pi)^{-1}\int_{-\infty}^{\infty}e^{ikx}\,dk\), distributionally.
~~~~

**Evidence**

~~~~text
The Fourier inversion formula used earlier integrates over the whole real axis; equal displayed limits cannot give \(\delta\).
~~~~

**Scope**  
What still holds: The adopted Fourier convention and the principal-value transform(1.34) remain unchanged.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EP196\_FARIS\_03

## PDE10-S9_EP196_FARIS_04

**Documented** · normalization error

printed13, second integral in(1.39)

*Version*  
06

**Reading or claim**

~~~~text
The half-line cosine integral retains coefficient \(1/(2\pi)\).
~~~~

**Correction or proposal**

~~~~text
Use \(\delta(x)=\pi^{-1}\int_0^\infty\cos(kx)\,dk\) in the distributional sense.
~~~~

**Evidence**

~~~~text
Combining the positive and negative frequency halves doubles the cosine integral. With Abel damping, \((2\pi)^{-1}\int_0^\infty e^{-\epsilon k}\cos(kx)\,dk=\epsilon/(2\pi(\epsilon^2+x^2))\), which tends to \(\delta/2\).
~~~~

**Scope**  
What still holds: The adjacent sine representation of the principal value in(1.40) is correct; this finding is confined to the cosine coefficient.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EP196\_FARIS\_04

## PDE9-S9_EP196_FARIS_04

**Documented** · normalization error

printed13, second integral in(1.39)

*Version*  
06

**Reading or claim**

~~~~text
The half-line cosine integral retains coefficient \(1/(2\pi)\).
~~~~

**Correction or proposal**

~~~~text
Use \(\delta(x)=\pi^{-1}\int_0^\infty\cos(kx)\,dk\) in the distributional sense.
~~~~

**Evidence**

~~~~text
Combining the positive and negative frequency halves doubles the cosine integral. With Abel damping, \((2\pi)^{-1}\int_0^\infty e^{-\epsilon k}\cos(kx)\,dk=\epsilon/(2\pi(\epsilon^2+x^2))\), which tends to \(\delta/2\).
~~~~

**Scope**  
What still holds: The adjacent sine representation of the principal value in(1.40) is correct; this finding is confined to the cosine coefficient.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EP196\_FARIS\_04

## PDE10-S9_EP196_FARIS_02

**Documented** · misprint

printed9, equation(1.15)

*Version*  
06

**Reading or claim**

~~~~text
For \(g(x)=x^2-4\), the formula for \(g[\varphi](u)\) uses \(\sqrt{u^2+4}\).
~~~~

**Correction or proposal**

~~~~text
Replace each \(u^2+4\) by \(u+4\), on \(u>-4\).
~~~~

**Evidence**

~~~~text
The inverse equation \(x^2-4=u\) gives \(x=\pm\sqrt{u+4}\), and the Jacobian magnitude is \(2\sqrt{u+4}\). For example \(u=2\) requires \(\sqrt6\), not \(\sqrt8\).
~~~~

**Scope**

~~~~text
What still holds: The specialization at \(u=0\), including(1.16), remains correct because both radicands then equal4.
~~~~

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EP196\_FARIS\_02

## PDE9-S9_EP196_FARIS_02

**Documented** · misprint

printed9, equation(1.15)

*Version*  
06

**Reading or claim**

~~~~text
For \(g(x)=x^2-4\), the formula for \(g[\varphi](u)\) uses \(\sqrt{u^2+4}\).
~~~~

**Correction or proposal**

~~~~text
Replace each \(u^2+4\) by \(u+4\), on \(u>-4\).
~~~~

**Evidence**

~~~~text
The inverse equation \(x^2-4=u\) gives \(x=\pm\sqrt{u+4}\), and the Jacobian magnitude is \(2\sqrt{u+4}\). For example \(u=2\) requires \(\sqrt6\), not \(\sqrt8\).
~~~~

**Scope**

~~~~text
What still holds: The specialization at \(u=0\), including(1.16), remains correct because both radicands then equal4.
~~~~

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EP196\_FARIS\_02
