# Distribution theory

Cooper, J. B.

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

6 documented

## PDE10-S9_EQ197_COOP_02

**Documented** · boundary-condition error

Following supported-function space, printed/physical p. 37

*Version*  
06 · n.d.

**Reading or claim**

~~~~text
The space asserted to identify with smooth functions supported in \([a,b]\) is given by the endpoint conditions \(x^{(n)}(a)=x^{(n)}(b)\), copied from the preceding periodic space.
~~~~

**Correction or proposal**

~~~~text
Require \(x^{(n)}(a)=x^{(n)}(b)=0\) for every nonnegative integer \(n\).
~~~~

**Evidence**

~~~~text
The constant function on the interval satisfies every printed endpoint equality. Its zero extension is discontinuous. Requiring both endpoint jets to vanish at every order gives precisely the smooth supported functions; periodic equality alone does not.
~~~~

**Scope**  
What still holds: Adjacent context only. The candidate constructs its own test space and does not use this misprinted boundary condition.

**Attribution**  
Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EQ197\_COOP\_02

## PDE9-S9_EQ197_COOP_02

**Documented** · boundary-condition error

Following supported-function space, printed/physical p. 37

*Version*  
06 · n.d.

**Reading or claim**

~~~~text
The space asserted to identify with smooth functions supported in \([a,b]\) is given by the endpoint conditions \(x^{(n)}(a)=x^{(n)}(b)\), copied from the preceding periodic space.
~~~~

**Correction or proposal**

~~~~text
Require \(x^{(n)}(a)=x^{(n)}(b)=0\) for every nonnegative integer \(n\).
~~~~

**Evidence**

~~~~text
The constant function on the interval satisfies every printed endpoint equality. Its zero extension is discontinuous. Requiring both endpoint jets to vanish at every order gives precisely the smooth supported functions; periodic equality alone does not.
~~~~

**Scope**  
What still holds: Adjacent context only. The candidate constructs its own test space and does not use this misprinted boundary condition.

**Attribution**  
Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EQ197\_COOP\_02

## PDE10-S9_EQ197_COOP_03

**Documented** · local source correction

Section 1.12, printed/physical p.32, Fourier series of the periodic extension of \\(t^2-t\\)

*Version*  
06 · n.d.

**Reading or claim**

~~~~text
The displayed series has constant term \(-1/6\) and a minus sign before \(\sum_{n\ne0}e^{2\pi int}/(2\pi^2n^2)\).
~~~~

**Correction or proposal**

~~~~text
Use \(-1/6+\sum_{n\ne0}e^{2\pi int}/(2\pi^2n^2)\). The periodic function has second derivative \(2-2\sum_{j\in\mathbb Z}\delta_j\), which with the corrected coefficients yields the same valid Dirac-comb Fourier identity.
~~~~

**Evidence**

~~~~text
Twice integrating the Fourier coefficient by parts gives \(\int_0^1(t^2-t)e^{-2\pi int}\,dt=1/(2\pi^2n^2)\) for \(n\ne0\). The mean is \(-1/6\). The printed negative sign is therefore incorrect. Its absolutely convergent series has value \(-1/3\), instead of zero, at the endpoint.
~~~~

**Scope**  
What still holds: The final Dirac-comb identity survives; its stated starting Fourier expansion needs the sign repair. Adjacent Cooper source context, not a premise of the selected interval extension.

**Attribution**  
No author corroboration, human-expert review, or formal-machine verification is asserted. Check events recorded: targeted proof check. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EQ197\_COOP\_03

## PDE9-S9_EQ197_COOP_03

**Documented** · local source correction

Section 1.12, printed/physical p.32, Fourier series of the periodic extension of \\(t^2-t\\)

*Version*  
06 · n.d.

**Reading or claim**

~~~~text
The displayed series has constant term \(-1/6\) and a minus sign before \(\sum_{n\ne0}e^{2\pi int}/(2\pi^2n^2)\).
~~~~

**Correction or proposal**

~~~~text
Use \(-1/6+\sum_{n\ne0}e^{2\pi int}/(2\pi^2n^2)\). The periodic function has second derivative \(2-2\sum_{j\in\mathbb Z}\delta_j\), which with the corrected coefficients yields the same valid Dirac-comb Fourier identity.
~~~~

**Evidence**

~~~~text
Twice integrating the Fourier coefficient by parts gives \(\int_0^1(t^2-t)e^{-2\pi int}\,dt=1/(2\pi^2n^2)\) for \(n\ne0\). The mean is \(-1/6\). The printed negative sign is therefore incorrect. Its absolutely convergent series has value \(-1/3\), instead of zero, at the endpoint.
~~~~

**Scope**  
What still holds: The final Dirac-comb identity survives; its stated starting Fourier expansion needs the sign repair. Adjacent Cooper source context, not a premise of the selected interval extension.

**Attribution**  
No author corroboration, human-expert review, or formal-machine verification is asserted. Check events recorded: targeted proof check. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EQ197\_COOP\_03

## PDE10-S9_EQ197_COOP_01

**Documented** · zero-order definition omission

Section 2, printed/physical p. 35

*Version*  
06 · n.d.

**Reading or claim**

~~~~text
The displayed norm for the endpoint-vanishing function space takes the maximum over \(1\leq k\leq n\), although the order parameter includes zero.
~~~~

**Correction or proposal**

~~~~text
Use \(0\leq k\leq n\), or define the zero-order case separately by \(\|x\|_\infty\).
~~~~

**Evidence**

~~~~text
The p.35 maximum begins at one. With order zero its index set is empty. Endpoint vanishing makes the positive-order derivative norm adequate, but it does not define the zeroth case. Adding the zeroth supremum or defining that case separately repairs exactly this defect.
~~~~

**Scope**  
What still holds: The interval measure-derivative description remains valid. The selected one-measure proof explicitly handles order zero and the publication note states this qualification.

**Attribution**  
Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EQ197\_COOP\_01

## PDE9-S9_EQ197_COOP_01

**Documented** · zero-order definition omission

Section 2, printed/physical p. 35

*Version*  
06 · n.d.

**Reading or claim**

~~~~text
The displayed norm for the endpoint-vanishing function space takes the maximum over \(1\leq k\leq n\), although the order parameter includes zero.
~~~~

**Correction or proposal**

~~~~text
Use \(0\leq k\leq n\), or define the zero-order case separately by \(\|x\|_\infty\).
~~~~

**Evidence**

~~~~text
The p.35 maximum begins at one. With order zero its index set is empty. Endpoint vanishing makes the positive-order derivative norm adequate, but it does not define the zeroth case. Adding the zeroth supremum or defining that case separately repairs exactly this defect.
~~~~

**Scope**  
What still holds: The interval measure-derivative description remains valid. The selected one-measure proof explicitly handles order zero and the publication note states this qualification.

**Attribution**  
Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EQ197\_COOP\_01
