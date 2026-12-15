# Oh, S.-J. (2024, March 19). Lecture notes for Math 222A \[Course notes, Fall 2023\]. University of California, Berkeley.

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

10 documented

## PDE10-S9_EK191_OH_03

**Documented** · missing derivative in Jacobian determinant

Printed/physical p. 92, proof of Proposition 6.3, the four local-coordinate Jacobian denominators.

*Version*  
06

**Reading or claim**

~~~~text
The denominator is displayed as \(|\det\Phi(\Phi^{-1}(\cdot))|\) for the coordinate map \(\Phi\).
~~~~

**Correction or proposal**

~~~~text
Use \(|\det D\Phi(\Phi^{-1}(\cdot))|\) in all four denominators.
~~~~

**Evidence**

~~~~text
The definition immediately above makes \(\Phi\) a vector-valued coordinate map, so its value is not a square derivative matrix. In one dimension with \(\Phi(x)=2x\), the printed expression becomes \(|s|\), whereas the change-of-variables denominator must be \(2\). The actual page image confirms that the derivative marker is absent in all four instances.
~~~~

**Scope**  
What still holds: The local pullback construction of Proposition 6.3 is valid after the Jacobian notation is corrected. The EK191 point-support reconstruction does not rely on this neighboring formula.

**Attribution**  
No author corroboration, human-expert review or formal-machine verification is claimed. Check events recorded: targeted proof check. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EK191\_OH\_03

## PDE9-S9_EK191_OH_03

**Documented** · missing derivative in Jacobian determinant

Printed/physical p. 92, proof of Proposition 6.3, the four local-coordinate Jacobian denominators.

*Version*  
06

**Reading or claim**

~~~~text
The denominator is displayed as \(|\det\Phi(\Phi^{-1}(\cdot))|\) for the coordinate map \(\Phi\).
~~~~

**Correction or proposal**

~~~~text
Use \(|\det D\Phi(\Phi^{-1}(\cdot))|\) in all four denominators.
~~~~

**Evidence**

~~~~text
The definition immediately above makes \(\Phi\) a vector-valued coordinate map, so its value is not a square derivative matrix. In one dimension with \(\Phi(x)=2x\), the printed expression becomes \(|s|\), whereas the change-of-variables denominator must be \(2\). The actual page image confirms that the derivative marker is absent in all four instances.
~~~~

**Scope**  
What still holds: The local pullback construction of Proposition 6.3 is valid after the Jacobian notation is corrected. The EK191 point-support reconstruction does not rely on this neighboring formula.

**Attribution**  
No author corroboration, human-expert review or formal-machine verification is claimed. Check events recorded: targeted proof check. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EK191\_OH\_03

## PDE10-S9_EK191_OH_04

**Documented** · undefined input symbol

Printed/physical p. 92, statement of Proposition 6.3, compatibility with ordinary composition.

*Version*  
06

**Reading or claim**

~~~~text
The proposition quantifies \(u\in\mathcal D'(J)\) but names \(f^*h\) in the smooth-input compatibility clause.
~~~~

**Correction or proposal**

~~~~text
Replace \(f^*h\) by \(f^*u\).
~~~~

**Evidence**

~~~~text
The symbol \(h\) is not introduced in this clause; the quantified input and the smoothness assumption both refer to \(u\). The actual image confirms the printed letter.
~~~~

**Scope**  
What still holds: The proposition's intended compatibility assertion is unchanged.

**Attribution**  
No author corroboration, human-expert review or formal-machine verification is claimed. Check events recorded: targeted proof check. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EK191\_OH\_04

## PDE9-S9_EK191_OH_04

**Documented** · undefined input symbol

Printed/physical p. 92, statement of Proposition 6.3, compatibility with ordinary composition.

*Version*  
06

**Reading or claim**

~~~~text
The proposition quantifies \(u\in\mathcal D'(J)\) but names \(f^*h\) in the smooth-input compatibility clause.
~~~~

**Correction or proposal**

~~~~text
Replace \(f^*h\) by \(f^*u\).
~~~~

**Evidence**

~~~~text
The symbol \(h\) is not introduced in this clause; the quantified input and the smoothness assumption both refer to \(u\). The actual image confirms the printed letter.
~~~~

**Scope**  
What still holds: The proposition's intended compatibility assertion is unchanged.

**Attribution**  
No author corroboration, human-expert review or formal-machine verification is claimed. Check events recorded: targeted proof check. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EK191\_OH\_04

## PDE10-S9_EK191_OH_01

**Documented** · incorrect integral Taylor remainder

Printed/physical p. 93, proof of Lemma 6.6, Taylor remainder display, ensuing ordered-coordinate display, and footnote 13.

*Version*  
06

**Reading or claim**

~~~~text
The Taylor remainder for the order-\(N\) polynomial uses \(\frac1{(N+1)!}\int_0^1\frac{d^{N+1}}{d\sigma^{N+1}}\psi(\sigma x)\,\sigma^{N+1}\,d\sigma\).
~~~~

**Correction or proposal**

~~~~text
Use \(\frac1{N!}\int_0^1(1-\sigma)^N\frac{d^{N+1}}{d\sigma^{N+1}}\psi(\sigma x)\,d\sigma\). The ordered-coordinate version has coefficient \(1/N!\), and the multiindex version has coefficient \((N+1)/\alpha!\) for \(|\alpha|=N+1\), with the same weight \((1-\sigma)^N\).
~~~~

**Evidence**

~~~~text
For \(N=0\) in one dimension, take a compactly supported smooth function equal to \(t\) near zero and choose \(x\) in that neighborhood. The displayed remainder gives \(x\int_0^1\sigma\,d\sigma=x/2\), whereas the function value is \(x\). More generally, a function equal to \(t^{N+1}\) near zero gives the erroneous factor \(1/(N+2)\). The actual image confirms the printed weight and factorial; the correct earlier formula (3.6), p. 56, was also read and image-checked.
~~~~

**Scope**  
What still holds: Lemma 6.6, Theorem 6.5, and the later homogeneous-point-support lemma remain valid using the correct Taylor formula; their local vanishing estimate follows unchanged.

**Attribution**  
No author corroboration, human-expert review or formal-machine verification is claimed. Check events recorded: targeted proof check. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EK191\_OH\_01

## PDE9-S9_EK191_OH_01

**Documented** · incorrect integral Taylor remainder

Printed/physical p. 93, proof of Lemma 6.6, Taylor remainder display, ensuing ordered-coordinate display, and footnote 13.

*Version*  
06

**Reading or claim**

~~~~text
The Taylor remainder for the order-\(N\) polynomial uses \(\frac1{(N+1)!}\int_0^1\frac{d^{N+1}}{d\sigma^{N+1}}\psi(\sigma x)\,\sigma^{N+1}\,d\sigma\).
~~~~

**Correction or proposal**

~~~~text
Use \(\frac1{N!}\int_0^1(1-\sigma)^N\frac{d^{N+1}}{d\sigma^{N+1}}\psi(\sigma x)\,d\sigma\). The ordered-coordinate version has coefficient \(1/N!\), and the multiindex version has coefficient \((N+1)/\alpha!\) for \(|\alpha|=N+1\), with the same weight \((1-\sigma)^N\).
~~~~

**Evidence**

~~~~text
For \(N=0\) in one dimension, take a compactly supported smooth function equal to \(t\) near zero and choose \(x\) in that neighborhood. The displayed remainder gives \(x\int_0^1\sigma\,d\sigma=x/2\), whereas the function value is \(x\). More generally, a function equal to \(t^{N+1}\) near zero gives the erroneous factor \(1/(N+2)\). The actual image confirms the printed weight and factorial; the correct earlier formula (3.6), p. 56, was also read and image-checked.
~~~~

**Scope**  
What still holds: Lemma 6.6, Theorem 6.5, and the later homogeneous-point-support lemma remain valid using the correct Taylor formula; their local vanishing estimate follows unchanged.

**Attribution**  
No author corroboration, human-expert review or formal-machine verification is claimed. Check events recorded: targeted proof check. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EK191\_OH\_01

## PDE10-S9_EK191_OH_02

**Documented** · ambient dimension mismatch

Printed/physical p. 94, Definition 6.7.

*Version*  
06

**Reading or claim**

~~~~text
The definition places distributions and tests on \(\mathbb R^{1+d}\) while using the normalization \(\lambda^{-d}\) for scalar dilation.
~~~~

**Correction or proposal**

~~~~text
Replace the occurrences of \(\mathbb R^{1+d}\) in Definition 6.7 by \(\mathbb R^d\), consistently with its Jacobian and the following statements.
~~~~

**Evidence**

~~~~text
The surrounding development and Lemma 6.8 use \(\mathbb R^d\), and the following delta example has degree \(-d\). In the printed ambient space \(\mathbb R^{d+1}\), applying the displayed normalization to the constant function gives \(\lambda^{-d}\int\phi(x/\lambda)\,dx=\lambda\int\phi\), so a degree-zero constant would acquire degree one. The actual image confirms the extra dimension in the definition.
~~~~

**Scope**  
What still holds: The intended dilation convention and Lemma 6.8 are valid after this ambient-space correction.

**Attribution**  
No author corroboration, human-expert review or formal-machine verification is claimed. Check events recorded: targeted proof check. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EK191\_OH\_02

## PDE9-S9_EK191_OH_02

**Documented** · ambient dimension mismatch

Printed/physical p. 94, Definition 6.7.

*Version*  
06

**Reading or claim**

~~~~text
The definition places distributions and tests on \(\mathbb R^{1+d}\) while using the normalization \(\lambda^{-d}\) for scalar dilation.
~~~~

**Correction or proposal**

~~~~text
Replace the occurrences of \(\mathbb R^{1+d}\) in Definition 6.7 by \(\mathbb R^d\), consistently with its Jacobian and the following statements.
~~~~

**Evidence**

~~~~text
The surrounding development and Lemma 6.8 use \(\mathbb R^d\), and the following delta example has degree \(-d\). In the printed ambient space \(\mathbb R^{d+1}\), applying the displayed normalization to the constant function gives \(\lambda^{-d}\int\phi(x/\lambda)\,dx=\lambda\int\phi\), so a degree-zero constant would acquire degree one. The actual image confirms the extra dimension in the definition.
~~~~

**Scope**  
What still holds: The intended dilation convention and Lemma 6.8 are valid after this ambient-space correction.

**Attribution**  
No author corroboration, human-expert review or formal-machine verification is claimed. Check events recorded: targeted proof check. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EK191\_OH\_02

## PDE10-S9_EK191_OH_05

**Documented** · minor prose misprint

Printed/physical p. 95, prose immediately after Lemma 6.8.

*Version*  
06

**Reading or claim**

~~~~text
The discussion uses the word many where the modal verb may is required.
~~~~

**Correction or proposal**

~~~~text
Replace many by may in that sentence.
~~~~

**Evidence**

~~~~text
The actual image reads an ungrammatical existential phrase with many followed by not and exist. The mathematical discussion concerns possible nonexistence of a homogeneous extension.
~~~~

**Scope**  
What still holds: All mathematical statements and formulas are unchanged.

**Attribution**  
No author corroboration, human-expert review or formal-machine verification is claimed. Check events recorded: targeted proof check. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EK191\_OH\_05

## PDE9-S9_EK191_OH_05

**Documented** · minor prose misprint

Printed/physical p. 95, prose immediately after Lemma 6.8.

*Version*  
06

**Reading or claim**

~~~~text
The discussion uses the word many where the modal verb may is required.
~~~~

**Correction or proposal**

~~~~text
Replace many by may in that sentence.
~~~~

**Evidence**

~~~~text
The actual image reads an ungrammatical existential phrase with many followed by not and exist. The mathematical discussion concerns possible nonexistence of a homogeneous extension.
~~~~

**Scope**  
What still holds: All mathematical statements and formulas are unchanged.

**Attribution**  
No author corroboration, human-expert review or formal-machine verification is claimed. Check events recorded: targeted proof check. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EK191\_OH\_05
