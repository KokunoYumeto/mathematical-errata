# Lechner, K. (2016). Dynamics of self-interacting strings and energy-momentum conservation (arXiv:1605.00159v1). arXiv.

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

4 documented

## PDE10-S9_FC209_LECHNER_01

**Documented** · Missing evenization or principal-value interpretation in the final finite-part integral

arXiv1605.00159v1, printed23 / physical24, explicit integral following(5.18), with the general Schwartz-test setup on printed22.

*Version*  
06

**Reading or claim**

~~~~text
The explicit expression for \(\mathcal T(\varphi)\) is written as \(\int(\varphi(x)-\varphi(0)-x^2\varphi^{\prime\prime}(0)/2)x^{-4}\,dx\), with no principal-value label, for general \(\varphi\in\mathcal S(\mathbb R)\).
~~~~

**Correction or proposal**

~~~~text
Replace \(\varphi(x)\) in the numerator by \((\varphi(x)+\varphi(-x))/2\), or explicitly mark the displayed expression as a symmetric principal value. The evenized numerator gives an ordinary absolutely convergent integral.
~~~~

**Evidence**

~~~~text
Choose an even compact smooth cutoff \(\chi\) equal to one near zero and put \(\varphi(x)=x\chi(x)\). Both subtracted even jets vanish, leaving \(\chi(x)/x^3\), which has neither an ordinary Lebesgue integral nor separate finite one-sided improper integrals. The symmetric principal value is zero, consistently with the actual regularized limit and the source footnote derivative formula. For \(\varphi(x)=x\chi(x)\), with \(\chi\) an even smooth compact cutoff equal to one near zero, both subtracted even jets vanish. The printed integrand is \(x^{-3}\) near zero; its two one-sided integrals and its absolute integral diverge. Its symmetric principal value is zero, consistently with the even regularized kernels and the derivative expression in footnote 9.
~~~~

**Scope**  
What still holds: This corrects the interpretation of one explicit formula, not the distributional limit(5.18), its counterterms, or the derivative normalization. The source remains a related quartic model, not the whole complex-parameter result.

**Attribution**  
Their own source observations preceded comparison. Shared source bytes do not replace personal reading; independent discovery is not asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_FC209\_LECHNER\_01

## PDE9-S9_FC209_LECHNER_01

**Documented** · Missing evenization or principal-value interpretation in the final finite-part integral

arXiv1605.00159v1, printed23 / physical24, explicit integral following(5.18), with the general Schwartz-test setup on printed22.

*Version*  
06

**Reading or claim**

~~~~text
The explicit expression for \(\mathcal T(\varphi)\) is written as \(\int(\varphi(x)-\varphi(0)-x^2\varphi^{\prime\prime}(0)/2)x^{-4}\,dx\), with no principal-value label, for general \(\varphi\in\mathcal S(\mathbb R)\).
~~~~

**Correction or proposal**

~~~~text
Replace \(\varphi(x)\) in the numerator by \((\varphi(x)+\varphi(-x))/2\), or explicitly mark the displayed expression as a symmetric principal value. The evenized numerator gives an ordinary absolutely convergent integral.
~~~~

**Evidence**

~~~~text
Choose an even compact smooth cutoff \(\chi\) equal to one near zero and put \(\varphi(x)=x\chi(x)\). Both subtracted even jets vanish, leaving \(\chi(x)/x^3\), which has neither an ordinary Lebesgue integral nor separate finite one-sided improper integrals. The symmetric principal value is zero, consistently with the actual regularized limit and the source footnote derivative formula. For \(\varphi(x)=x\chi(x)\), with \(\chi\) an even smooth compact cutoff equal to one near zero, both subtracted even jets vanish. The printed integrand is \(x^{-3}\) near zero; its two one-sided integrals and its absolute integral diverge. Its symmetric principal value is zero, consistently with the even regularized kernels and the derivative expression in footnote 9.
~~~~

**Scope**  
What still holds: This corrects the interpretation of one explicit formula, not the distributional limit(5.18), its counterterms, or the derivative normalization. The source remains a related quartic model, not the whole complex-parameter result.

**Attribution**  
Their own source observations preceded comparison. Shared source bytes do not replace personal reading; independent discovery is not asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FC209\_LECHNER\_01

## PDE10-S9_FC209_LECHNER_02

**Documented** · Missing inverse in the stated transverse singularity

arXiv1605.00159v1, printed24 / physical25, prose immediately following(5.20), compared with §4.1 printed16 / physical17.

*Version*  
06

**Reading or claim**

~~~~text
The prose says the left side of(5.20) diverges as \(x_\perp^2\) near the world sheet.
~~~~

**Correction or proposal**

~~~~text
Replace \(x_\perp^2\) by \(x_\perp^{-2}\) in that prose description.
~~~~

**Evidence**

~~~~text
The numerator \(k^{\mu\alpha}k^{\nu\beta}x_\alpha x_\beta\) is quadratic in the transverse coordinates, whereas at \(\varepsilon=0\) the denominator is quartic. Along a ray with a nonzero component the ratio therefore scales as the inverse square of transverse distance. Section4.1 defines \(x_\perp\) as transverse coordinates and formula(4.4) also gives the inverse square when \(D=4\). A positive square tends to zero and cannot describe that divergence. At \(\varepsilon=0\), replacing the transverse coordinate by \(r\omega\) multiplies the quadratic numerator by \(r^2\) and the squared quadratic denominator by \(r^4\), giving \(r^{-2}\). In two transverse dimensions the radial measure then produces \(dr/r\), which explains the stated logarithmic divergence. A positive second power would be locally integrable.
~~~~

**Scope**  
What still holds: The displayed tensor, logarithmic divergence and renormalization formulas are not changed. This is outside the actual quartic scalar passage used for the selected entries and is recorded as a bounded adjacent-source typographic correction.

**Attribution**  
Their own source observations preceded comparison. Shared source bytes do not replace personal reading; independent discovery is not asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_FC209\_LECHNER\_02

## PDE9-S9_FC209_LECHNER_02

**Documented** · Missing inverse in the stated transverse singularity

arXiv1605.00159v1, printed24 / physical25, prose immediately following(5.20), compared with §4.1 printed16 / physical17.

*Version*  
06

**Reading or claim**

~~~~text
The prose says the left side of(5.20) diverges as \(x_\perp^2\) near the world sheet.
~~~~

**Correction or proposal**

~~~~text
Replace \(x_\perp^2\) by \(x_\perp^{-2}\) in that prose description.
~~~~

**Evidence**

~~~~text
The numerator \(k^{\mu\alpha}k^{\nu\beta}x_\alpha x_\beta\) is quadratic in the transverse coordinates, whereas at \(\varepsilon=0\) the denominator is quartic. Along a ray with a nonzero component the ratio therefore scales as the inverse square of transverse distance. Section4.1 defines \(x_\perp\) as transverse coordinates and formula(4.4) also gives the inverse square when \(D=4\). A positive square tends to zero and cannot describe that divergence. At \(\varepsilon=0\), replacing the transverse coordinate by \(r\omega\) multiplies the quadratic numerator by \(r^2\) and the squared quadratic denominator by \(r^4\), giving \(r^{-2}\). In two transverse dimensions the radial measure then produces \(dr/r\), which explains the stated logarithmic divergence. A positive second power would be locally integrable.
~~~~

**Scope**  
What still holds: The displayed tensor, logarithmic divergence and renormalization formulas are not changed. This is outside the actual quartic scalar passage used for the selected entries and is recorded as a bounded adjacent-source typographic correction.

**Attribution**  
Their own source observations preceded comparison. Shared source bytes do not replace personal reading; independent discovery is not asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FC209\_LECHNER\_02
