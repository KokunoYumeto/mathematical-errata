# van Zuijlen, W. (2020, July 22). Theory of function spaces. Weierstrass Institute.

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

10 documented

## PDE10-S9_EO195_VZ_03

**Documented** · false intermediate proof formula

Adjoining proof context, printed/physical p. 78

*Version*  
06

**Reading or claim**

~~~~text
The product-rule line in Lemma 14.14 uses \((\beta_i-1)x^{\beta-e_i}|x|^\ell\) for the derivative of the monomial factor.
~~~~

**Correction or proposal**

~~~~text
Replace the coefficient by \(\beta_i\). The ordinary product rule then proves the stated homogeneous derivative expansion by induction.
~~~~

**Evidence**

~~~~text
With \(\ell=0\) and \(\beta=e_i\), it predicts the derivative of \(x_i\) is zero.
~~~~

**Scope**  
What still holds: Source-context proof-line repair only. The selected dyadic partition proof does not use this multiplier or radial-derivative calculation.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EO195\_VZ\_03

## PDE10-S9_EO195_VZ_04

**Documented** · false intermediate proof formula

Adjoining proof context, printed/physical p. 78

*Version*  
06

**Reading or claim**

~~~~text
The preceding multiplier proof chooses its cutoff to be one outside radius \(\theta/(2r)\) and zero inside \(\theta/(4r)\), then asserts that it equals one on the support in \(\lambda A\), where \(\lambda>\theta\) and \(A=A(r,s)\).
~~~~

**Correction or proposal**

~~~~text
Use radii \(r\theta/2\) and \(r\theta/4\). Then \(|\xi|>r\lambda>r\theta\) on the support, so the cutoff is one there, consistently with the later seminorm threshold \(r\theta/4\).
~~~~

**Evidence**

~~~~text
For \(r=1/10\), \(s=1/5\), \(\theta=1\), and \(\lambda=2\), the allowed frequency annulus is inside the stated zero plateau of radius \(5/2\). A nonzero smooth Fourier test there contradicts the asserted multiplier equality.
~~~~

**Scope**  
What still holds: Source-context proof-line repair only. The selected dyadic partition proof does not use this multiplier or radial-derivative calculation.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EO195\_VZ\_04

## PDE9-S9_EO195_VZ_03

**Documented** · false intermediate proof formula

Adjoining proof context, printed/physical p. 78

*Version*  
06

**Reading or claim**

~~~~text
The product-rule line in Lemma 14.14 uses \((\beta_i-1)x^{\beta-e_i}|x|^\ell\) for the derivative of the monomial factor.
~~~~

**Correction or proposal**

~~~~text
Replace the coefficient by \(\beta_i\). The ordinary product rule then proves the stated homogeneous derivative expansion by induction.
~~~~

**Evidence**

~~~~text
With \(\ell=0\) and \(\beta=e_i\), it predicts the derivative of \(x_i\) is zero.
~~~~

**Scope**  
What still holds: Source-context proof-line repair only. The selected dyadic partition proof does not use this multiplier or radial-derivative calculation.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EO195\_VZ\_03

## PDE9-S9_EO195_VZ_04

**Documented** · false intermediate proof formula

Adjoining proof context, printed/physical p. 78

*Version*  
06

**Reading or claim**

~~~~text
The preceding multiplier proof chooses its cutoff to be one outside radius \(\theta/(2r)\) and zero inside \(\theta/(4r)\), then asserts that it equals one on the support in \(\lambda A\), where \(\lambda>\theta\) and \(A=A(r,s)\).
~~~~

**Correction or proposal**

~~~~text
Use radii \(r\theta/2\) and \(r\theta/4\). Then \(|\xi|>r\lambda>r\theta\) on the support, so the cutoff is one there, consistently with the later seminorm threshold \(r\theta/4\).
~~~~

**Evidence**

~~~~text
For \(r=1/10\), \(s=1/5\), \(\theta=1\), and \(\lambda=2\), the allowed frequency annulus is inside the stated zero plateau of radius \(5/2\). A nonzero smooth Fourier test there contradicts the asserted multiplier equality.
~~~~

**Scope**  
What still holds: Source-context proof-line repair only. The selected dyadic partition proof does not use this multiplier or radial-derivative calculation.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EO195\_VZ\_04

## PDE10-S9_EO195_VZ_01A

**Documented** · missing falling-factor coefficient

Preceding derivative-estimate proof, printed/physical p. 79

*Version*  
06

**Reading or claim**

~~~~text
The proof writes \(D^k(1+y)^m=(1+y)^{m-k}\) whenever the derivative is nonzero.
~~~~

**Correction or proposal**

~~~~text
Use \(D^k(1+y)^m=m(m-1)\cdots(m-k+1)(1+y)^{m-k}\) and retain the finite coefficients in the bound.
~~~~

**Evidence**

~~~~text
For \(k=1,m=2\), the derivative is \(2(1+y)\), so the coefficient cannot be one.
~~~~

**Scope**  
What still holds: This is adjoining context, not the dyadic partition construction cited in the packet.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EO195\_VZ\_01A

## PDE10-S9_EO195_VZ_01B

**Documented** · nonradial derivative treated as a radial constant

Preceding derivative-estimate proof, printed/physical p. 79

*Version*  
06

**Reading or claim**

~~~~text
The proof writes \(D^\beta|x|^\ell=c_\beta|x|^{\ell-|\beta|}\) with a nonnegative constant.
~~~~

**Correction or proposal**

~~~~text
Use the homogeneous derivative estimate \(|D^\beta|x|^\ell|\leq C_{\beta,\ell}|x|^{\ell-|\beta|}\) away from zero. Its angular factor is bounded on the sphere.
~~~~

**Evidence**

~~~~text
For \(\ell=2\) and \(\beta=e_1\), the derivative is \(2x_1\), which is neither radial nor everywhere nonnegative.
~~~~

**Scope**  
What still holds: This is adjoining context, not the dyadic partition construction cited in the packet.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EO195\_VZ\_01B

## PDE9-S9_EO195_VZ_01A

**Documented** · missing falling-factor coefficient

Preceding derivative-estimate proof, printed/physical p. 79

*Version*  
06

**Reading or claim**

~~~~text
The proof writes \(D^k(1+y)^m=(1+y)^{m-k}\) whenever the derivative is nonzero.
~~~~

**Correction or proposal**

~~~~text
Use \(D^k(1+y)^m=m(m-1)\cdots(m-k+1)(1+y)^{m-k}\) and retain the finite coefficients in the bound.
~~~~

**Evidence**

~~~~text
For \(k=1,m=2\), the derivative is \(2(1+y)\), so the coefficient cannot be one.
~~~~

**Scope**  
What still holds: This is adjoining context, not the dyadic partition construction cited in the packet.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EO195\_VZ\_01A

## PDE9-S9_EO195_VZ_01B

**Documented** · nonradial derivative treated as a radial constant

Preceding derivative-estimate proof, printed/physical p. 79

*Version*  
06

**Reading or claim**

~~~~text
The proof writes \(D^\beta|x|^\ell=c_\beta|x|^{\ell-|\beta|}\) with a nonnegative constant.
~~~~

**Correction or proposal**

~~~~text
Use the homogeneous derivative estimate \(|D^\beta|x|^\ell|\leq C_{\beta,\ell}|x|^{\ell-|\beta|}\) away from zero. Its angular factor is bounded on the sphere.
~~~~

**Evidence**

~~~~text
For \(\ell=2\) and \(\beta=e_1\), the derivative is \(2x_1\), which is neither radial nor everywhere nonnegative.
~~~~

**Scope**  
What still holds: This is adjoining context, not the dyadic partition construction cited in the packet.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EO195\_VZ\_01B

## PDE10-S9_EO195_VZ_02

**Documented** · missing zero-extension qualification

Theorem 15.3 proof, printed/physical pp. 80--81

*Version*  
06

**Reading or claim**

~~~~text
The two-sided dyadic sum \(S(\xi)=\sum_{j\in\mathbb Z}\theta(2^{-j}\xi)\) is declared smooth on \(\mathbb R^d\), and \(\rho=\theta/S\) is defined there.
~~~~

**Correction or proposal**

~~~~text
Choose a nonnegative smooth annular cutoff, as the construction permits. Define \(S\) only on the punctured space. Define \(\rho=\theta/S\) there and extend it by zero across the neighborhood where \(\theta=0\). The resulting \(\rho\) is smooth, and the low-frequency cutoff follows as stated.
~~~~

**Evidence**

~~~~text
At zero every summand vanishes, so \(S(0)=0\); away from zero the partition construction gives \(S\geq1\). Thus the asserted continuity at zero fails and the quotient there is undefined.
~~~~

**Scope**  
What still holds: The dyadic-partition theorem is valid with the explicit zero extension. The candidate uses a direct telescoping formula without a quotient.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EO195\_VZ\_02

## PDE9-S9_EO195_VZ_02

**Documented** · missing zero-extension qualification

Theorem 15.3 proof, printed/physical pp. 80--81

*Version*  
06

**Reading or claim**

~~~~text
The two-sided dyadic sum \(S(\xi)=\sum_{j\in\mathbb Z}\theta(2^{-j}\xi)\) is declared smooth on \(\mathbb R^d\), and \(\rho=\theta/S\) is defined there.
~~~~

**Correction or proposal**

~~~~text
Choose a nonnegative smooth annular cutoff, as the construction permits. Define \(S\) only on the punctured space. Define \(\rho=\theta/S\) there and extend it by zero across the neighborhood where \(\theta=0\). The resulting \(\rho\) is smooth, and the low-frequency cutoff follows as stated.
~~~~

**Evidence**

~~~~text
At zero every summand vanishes, so \(S(0)=0\); away from zero the partition construction gives \(S\geq1\). Thus the asserted continuity at zero fails and the quotient there is undefined.
~~~~

**Scope**  
What still holds: The dyadic-partition theorem is valid with the explicit zero extension. The candidate uses a direct telescoping formula without a quotient.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EO195\_VZ\_02
