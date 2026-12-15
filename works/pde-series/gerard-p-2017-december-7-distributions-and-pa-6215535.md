# Gérard, P. (2017, December 7). Distributions and partial differential equations (Lecture notes; footer Fall 2016, Version 2.06). Université Paris-Sud.

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## PDE10-S10_FZ232_GERARD_MEAN_NORMALIZATION_03

**Documented** · Duplicated sphere-radius normalization

Proposition3.4.11 proof, printed106 / physical107, first zero-equals display

*Version*  
06

**Reading or claim**

~~~~text
The proof writes \[0=\frac1{|S(R)|}\int_{S(R)}\phi(x)\frac{d\sigma(x)}{R^{d-1}}-\frac1{|S(\varepsilon)|}\int_{S(\varepsilon)}\phi(x)\frac{d\sigma(x)}{\varepsilon^{d-1}}.\]
~~~~

**Correction or proposal**

~~~~text
Either replace both outside denominators by \(|S^{d-1}_1|\) while retaining the radius powers inside, or delete both radius powers inside and retain the outside denominators \(|S(R)|\) and \(|S(\varepsilon)|\). The corrected equation equates the two spherical averages and yields the printed mean-value conclusion.
~~~~

**Evidence**

~~~~text
For the harmonic function \(\phi\equiv1\), dimension \(d\ge2\), and \(0<\varepsilon<R\), the displayed right side equals \(R^{1-d}-\varepsilon^{1-d}\ne0\). The preceding derivative formula has the fixed unit-sphere denominator \(|S^{d-1}_1|\); the radius powers have already supplied the area scaling.
~~~~

**Scope**  
What still holds: The harmonic mean-value theorem remains true. Either stated normalization repair restores equality of the two sphere averages. The current accepted mean proofs do not use the erroneous display.

**Attribution**

~~~~text
No human expert or formal-machine certification is claimed. Both substituted the constant harmonic function in the printed display, obtaining \(R^{1-d}-\varepsilon^{1-d}\ne0\), and compared the preceding fixed unit-sphere denominator to check both equivalent normalization repairs. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).
~~~~

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_FZ232\_GERARD\_MEAN\_NORMALIZATION\_03

## PDE10-S10_FZ232_GERARD_CUTOFF_SYMBOL_02

**Documented** · Incorrect remainder symbol in a cutoff-support condition

Theorem3.4.8 proof, printed103 / physical104, cutoff choice in final paragraph

*Version*  
06

**Reading or claim**

~~~~text
After defining \(R=P(\chi u)-\chi Pu\) and observing \(x_0\notin\operatorname{supp}R\), the proof asks that \(x_0\notin\operatorname{supp}T+\operatorname{supp}\theta\).
~~~~

**Correction or proposal**

~~~~text
Replace \(T\) by \(R\) in that cutoff-support condition. Then \(\operatorname{supp}((\theta E)*R)\subset\operatorname{supp}\theta+\operatorname{supp}R\) avoids a neighborhood of \(x_0\), and the local smoothing proof has the stated conclusion.
~~~~

**Evidence**

~~~~text
The smoothing remainder being localized is \(E*R\), and the following page uses exactly \(\operatorname{supp}\theta+\operatorname{supp}R\). The letter \(T\) in the displayed cutoff condition is not the remainder defined in this proof. The preceding fact \(x_0\notin\operatorname{supp}R\) justifies shrinking \(\theta\) for \(R\).
~~~~

**Scope**  
What still holds: The local hypoellipticity theorem and its intended proof remain valid when the cutoff condition names the already defined remainder. The following page already uses the correct symbol.

**Attribution**

~~~~text
No human expert or formal-machine certification is claimed. Both compared the defined remainder \(R\), the final cutoff sentence and the next page, identifying the isolated \(T\)-for-\(R\) slip and checking the corrected support inclusion. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).
~~~~

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_FZ232\_GERARD\_CUTOFF\_SYMBOL\_02
