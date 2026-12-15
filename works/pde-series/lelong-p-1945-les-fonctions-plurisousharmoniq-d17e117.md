# Lelong, P. (1945). Les fonctions plurisousharmoniques. Annales scientifiques de l’École Normale Supérieure, 3(62), 301–338. https://doi.org/10.24033/asens.927

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

8 documented

## PDE9-S9_FR224_LL_06

**Documented** · Missing negative logarithm in the introductory distance assertion

Printed304 / physical5, final introductory paragraph; correct final Theorem13 printed337–338 / physical38–39.

*Version*  
06

**Reading or claim**

~~~~text
The introduction calls the directional distance to the boundary itself plurisubharmonic.
~~~~

**Correction or proposal**

~~~~text
Insert the negative logarithm: \(-\log d\) is the function in the theorem.
~~~~

**Evidence**

~~~~text
For the unit disk in one complex dimension, the directional distance is \(d(z)=1-|z|\). At \(0<|z|<1\), \(\Delta d(z)=-1/|z|<0\), so it is not subharmonic. The actual final Theorem13 states the correct function \(-\log d\), and its complete proof retains that function throughout. The defect is confined to this introductory description.
~~~~

**Scope**  
What still holds: The intended human construction and the selected original mathematics remain valid after this bounded local correction. No selected-original error is inferred.

**Attribution**  
Check events recorded: targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FR224\_LL\_06

## PDE9-S9_FR224_LL_07

**Documented** · Complex dimension confused with Jacobian codimension

Printed305 / physical6, numbered paragraph4, last paragraph defining regular points from Jacobian rank.

*Version*  
06

**Reading or claim**

~~~~text
After declaring the variety to have complex dimension \(q\), the paragraph calls points with Jacobian rank \(N=q\) regular and uses \(N<q\) for the exceptional rank condition.
~~~~

**Correction or proposal**

~~~~text
Use the codimension \(n-q\) in these rank thresholds, under the intended regular defining-equation convention.
~~~~

**Evidence**

~~~~text
For \(E=\{z_2=z_3=0\}\subset\mathbb C^3\), the variety has complex dimension \(q=1\) and its displayed defining Jacobian has rank2 at every point. The regular defining rank is the codimension \(n-q\), not the dimension \(q\). This tests the literal rank convention on a smooth reduced complete intersection; no general rank theorem for arbitrary nonreduced defining equations is asserted.
~~~~

**Scope**  
What still holds: The intended human construction and the selected original mathematics remain valid after this bounded local correction. No selected-original error is inferred.

**Attribution**  
Check events recorded: targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FR224\_LL\_07

## PDE9-S9_FR224_LL_01

**Documented** · Incorrect section reference

Printed308 / physical9, paragraph below integral(1).

*Version*  
06

**Reading or claim**

~~~~text
The slice alternative cites remarque 1°, §IV.
~~~~

**Correction or proposal**

~~~~text
Refer to remark1° in §II (printed307).
~~~~

**Evidence**

~~~~text
The exact slice alternative is remark1° immediately after Definition1 in §II, printed307. SectionIV begins only on printed315 and is the later real-subharmonic comparison.
~~~~

**Scope**  
What still holds: The intended human construction and the selected original mathematics remain valid after this bounded local correction. No selected-original error is inferred.

**Attribution**  
Check events recorded: targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FR224\_LL\_01

## PDE9-S9_FR224_LL_05

**Documented** · Incorrect preceding paragraph number

Printed310 / physical11, first sentence of paragraph7, and the repeated locator on printed311 / physical12 before Lemma4.

*Version*  
06

**Reading or claim**

~~~~text
The argument invokes remarque6°, n°4.
~~~~

**Correction or proposal**

~~~~text
Use remarque6°, n°5 (printed307).
~~~~

**Evidence**

~~~~text
The no-interior property of the minus-infinity set is remark6° in numbered paragraph5, printed307, after Definition1. Paragraph4 precedes that definition and contains no such numbered remark.
~~~~

**Scope**  
What still holds: The intended human construction and the selected original mathematics remain valid after this bounded local correction. No selected-original error is inferred.

**Attribution**  
Check events recorded: targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FR224\_LL\_05

## PDE9-S9_FR224_LL_03

**Documented** · Dropped exponent in the coefficient reparameterization

Printed312 / physical13, coefficient substitution before(6′), compared with(6) on310.

*Version*  
06

**Reading or claim**

~~~~text
The prose sets \(B_\tau=1-\eta^{\prime}\), but(6′) uses \(1-\eta^{\prime}\) as the coefficient multiplying \(L(V,M,r_k)\).
~~~~

**Correction or proposal**

~~~~text
Define \(\eta^{\prime}=1-B_\tau^n\). Then(6′) is exactly(6), and \(\eta^{\prime}\to0\) when \(\tau\to0\).
~~~~

**Evidence**

~~~~text
Equation(6) has the coefficient \(B_\tau^n\). Even after the separate small-parameter direction is corrected, the displayed algebra from(6) to(6′) requires \(1-\eta^{\prime}=B_\tau^n\), not \(B_\tau\). For example, \(n=2\) and \(\tau=1/3\) give the respective coefficients1/4 and1/2. This is a local coefficient-identification error, not a claim that the final upper-semicontinuity theorem fails.
~~~~

**Scope**  
What still holds: The intended human construction and the selected original mathematics remain valid after this bounded local correction. No selected-original error is inferred.

**Attribution**  
Check events recorded: targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FR224\_LL\_03

## PDE9-S9_FR224_LL_02

**Documented** · Incorrect small-parameter substitution

Printed312 / physical13, reparameterization before(6′), with B\_tau defined in(4) on310.

*Version*  
06

**Reading or claim**

~~~~text
The text sets \(\tau=1-\eta\) and says \(B_\tau=1-\eta^{\prime}\) with \(\eta^{\prime}\to0\) as \(\eta\to0\).
~~~~

**Correction or proposal**

~~~~text
Take \(\tau=\eta\to0\), and define the coefficient in(6′) consistently from \(B_\tau^n\). The admissible polydisc then shrinks to its center.
~~~~

**Evidence**

~~~~text
Formula(4) defines \(B_\tau=(1-\tau)/(1+\tau)\). The printed substitution gives \(B_{1-\eta}=\eta/(2-\eta)\to0\), not1. The limiting comparison at the center requires \(\tau\to0\).
~~~~

**Scope**  
What still holds: The intended human construction and the selected original mathematics remain valid after this bounded local correction. No selected-original error is inferred.

**Attribution**  
Check events recorded: targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FR224\_LL\_02

## PDE9-S9_FR224_LL_09

**Documented** · Incorrect lemma number at the end of the proof

Printed314 / physical15, final sentence of the third case, immediately before the concluding regularization equality.

*Version*  
06

**Reading or claim**

~~~~text
The third case is said to establish Lemma7.
~~~~

**Correction or proposal**

~~~~text
Replace Lemma7 by Lemma6 in this final sentence.
~~~~

**Evidence**

~~~~text
The proof is the proof of Lemma6, stated on printed312; the first case on printed314 explicitly names Lemma6, and all three cases establish its common mean-limit assertion.
~~~~

**Scope**  
What still holds: The intended human construction and the selected original mathematics remain valid after this bounded local correction. No selected-original error is inferred.

**Attribution**  
Check events recorded: targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FR224\_LL\_09

## PDE9-S9_FR224_LL_08

**Documented** · Unnecessarily strict lower submean comparison

Printed314 / physical15, first displayed comparison in the finite-value case of Lemma6.

*Version*  
06

**Reading or claim**

~~~~text
The display starts \(0<L(V,M,r,\rho,\ldots,\rho)-V(M)<2\varepsilon\).
~~~~

**Correction or proposal**

~~~~text
Replace its first strict inequality by \(0\le L-V(M)\). The upper estimate and the lemma remain unchanged.
~~~~

**Evidence**

~~~~text
The admissible constant function \(V=0\) has every normalized mean equal to its center value, so the difference is0. The submean inequality supplies a nonnegative difference, not a strictly positive one. The convergence proof uses only nonnegativity.
~~~~

**Scope**  
What still holds: The intended human construction and the selected original mathematics remain valid after this bounded local correction. No selected-original error is inferred.

**Attribution**  
Check events recorded: targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FR224\_LL\_08
