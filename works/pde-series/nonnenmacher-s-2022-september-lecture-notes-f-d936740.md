# Nonnenmacher, S. (2022, September). Lecture notes for the course Distributions and Partial Differential Equations. Université Paris-Saclay.

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

12 documented

## PDE10-S9_FB208_NON_01

**Documented** · Missing test-value qualification in separate principal-value divergences

Printed p. 22 / physical p. 23, Section 1.3.5, final sentence.

*Version*  
06

**Reading or claim**

~~~~text
The prose says that both one-sided integrals of \(\varphi(x)/x\) diverge.
~~~~

**Correction or proposal**

~~~~text
Qualify the sentence by a nonzero test value at zero; otherwise the individual halves may converge. The paired principal-value formula is valid for every compact smooth test.
~~~~

**Evidence**

~~~~text
Choose \(\varphi(x)=x\chi(x)\), where \(\chi\) is a nonzero compact smooth function. Then \(\varphi(x)/x=\chi(x)\) away from zero, and both one-sided integrals are absolutely convergent. The asserted divergence requires \(\varphi(0)\ne0\). Independent comparison: Take \(\phi(x)=x\rho(x)\), with \(\rho\) compactly supported smooth and nonzero. Then \(\phi(0)=0\), and both one-sided integrals are ordinary finite integrals of \(\rho\). More generally, if \(\phi(0)=0\), smooth division removes the singularity. For a test with \(\phi(0)\ne0\), the divergent logarithmic terms have opposite signs.
~~~~

**Scope**  
What still holds: The principal-value definition and its first-derivative estimate remain valid.

**Attribution**  
Source-only exchange and later corroboration are disclosed; historical priority is not asserted. These local source findings change none of the eight original outcomes. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_FB208\_NON\_01

## PDE9-S9_FB208_NON_01

**Documented** · Missing test-value qualification in separate principal-value divergences

Printed p. 22 / physical p. 23, Section 1.3.5, final sentence.

*Version*  
06

**Reading or claim**

~~~~text
The prose says that both one-sided integrals of \(\varphi(x)/x\) diverge.
~~~~

**Correction or proposal**

~~~~text
Qualify the sentence by a nonzero test value at zero; otherwise the individual halves may converge. The paired principal-value formula is valid for every compact smooth test.
~~~~

**Evidence**

~~~~text
Choose \(\varphi(x)=x\chi(x)\), where \(\chi\) is a nonzero compact smooth function. Then \(\varphi(x)/x=\chi(x)\) away from zero, and both one-sided integrals are absolutely convergent. The asserted divergence requires \(\varphi(0)\ne0\). Independent comparison: Take \(\phi(x)=x\rho(x)\), with \(\rho\) compactly supported smooth and nonzero. Then \(\phi(0)=0\), and both one-sided integrals are ordinary finite integrals of \(\rho\). More generally, if \(\phi(0)=0\), smooth division removes the singularity. For a test with \(\phi(0)\ne0\), the divergent logarithmic terms have opposite signs.
~~~~

**Scope**  
What still holds: The principal-value definition and its first-derivative estimate remain valid.

**Attribution**  
Source-only exchange and later corroboration are disclosed; historical priority is not asserted. These local source findings change none of the eight original outcomes. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FB208\_NON\_01

## PDE10-S9_FB208_NON_02

**Documented** · Exact derivative-order overstatement at order zero

Printed p. 24 / physical p. 25, concluding sentence of the proof of Proposition 1.4.1; exact-order convention on printed p. 17.

*Version*  
06

**Reading or claim**

~~~~text
The proof concludes that differentiation takes a distribution of finite order \(m\) to order \(m+1\).
~~~~

**Correction or proposal**

~~~~text
Write that the derivative has order at most \(m+1\). An exact increase at positive one-dimensional order needs the additional primitive argument; it does not repair the unqualified zero-order claim.
~~~~

**Evidence**

~~~~text
Definition 1.3.2 uses the least order. The regular nonzero distribution \(T=e^x\) has exact order zero, while \(T^{\prime}=e^x\) still has exact order zero. Thus equality fails at the endpoint; the displayed continuity proof establishes only an upper bound. Independent comparison: On the real line let \(T\) be the regular distribution defined by \(e^x\). Both \(T\) and \(T^\prime=T\) have exact order zero, contradicting the asserted exact order one. The displayed calculation proves only an upper bound. The Heaviside example printed immediately below is another pair of order-zero distributions before and after differentiation.
~~~~

**Scope**  
What still holds: The derivative construction is correct. The exact pole and point-jet lower bounds in the edition are proved independently.

**Attribution**  
Source-only exchange and later corroboration are disclosed; historical priority is not asserted. These local source findings change none of the eight original outcomes. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_FB208\_NON\_02

## PDE9-S9_FB208_NON_02

**Documented** · Exact derivative-order overstatement at order zero

Printed p. 24 / physical p. 25, concluding sentence of the proof of Proposition 1.4.1; exact-order convention on printed p. 17.

*Version*  
06

**Reading or claim**

~~~~text
The proof concludes that differentiation takes a distribution of finite order \(m\) to order \(m+1\).
~~~~

**Correction or proposal**

~~~~text
Write that the derivative has order at most \(m+1\). An exact increase at positive one-dimensional order needs the additional primitive argument; it does not repair the unqualified zero-order claim.
~~~~

**Evidence**

~~~~text
Definition 1.3.2 uses the least order. The regular nonzero distribution \(T=e^x\) has exact order zero, while \(T^{\prime}=e^x\) still has exact order zero. Thus equality fails at the endpoint; the displayed continuity proof establishes only an upper bound. Independent comparison: On the real line let \(T\) be the regular distribution defined by \(e^x\). Both \(T\) and \(T^\prime=T\) have exact order zero, contradicting the asserted exact order one. The displayed calculation proves only an upper bound. The Heaviside example printed immediately below is another pair of order-zero distributions before and after differentiation.
~~~~

**Scope**  
What still holds: The derivative construction is correct. The exact pole and point-jet lower bounds in the edition are proved independently.

**Attribution**  
Source-only exchange and later corroboration are disclosed; historical priority is not asserted. These local source findings change none of the eight original outcomes. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FB208\_NON\_02

## PDE10-S9_FB208_NON_03

**Documented** · Wrong proposition reference in a primitive corollary

Printed p. 28 / physical p. 29, proof of Corollary 1.4.9.

*Version*  
06

**Reading or claim**

~~~~text
The proof refers to Proposition 1.4.9 when concluding that a distribution with zero derivative is constant.
~~~~

**Correction or proposal**

~~~~text
Replace the reference by Proposition 1.4.8.
~~~~

**Evidence**

~~~~text
The numbered item 1.4.9 is the current corollary; the required zero-derivative theorem is Proposition 1.4.8 on printed p. 27. Independent comparison: The difference has zero derivative. The complete preceding Proposition1.4.8, read on printed p.27, is precisely the zero-derivative classification needed here. There is no Proposition1.4.9 at this location; that number labels the current corollary.
~~~~

**Scope**  
What still holds: The corollary and its argument remain valid. This correction was already documented in the inherited bibliography.

**Attribution**  
Source-only exchange and later corroboration are disclosed; historical priority is not asserted. These local source findings change none of the eight original outcomes. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_FB208\_NON\_03

## PDE9-S9_FB208_NON_03

**Documented** · Wrong proposition reference in a primitive corollary

Printed p. 28 / physical p. 29, proof of Corollary 1.4.9.

*Version*  
06

**Reading or claim**

~~~~text
The proof refers to Proposition 1.4.9 when concluding that a distribution with zero derivative is constant.
~~~~

**Correction or proposal**

~~~~text
Replace the reference by Proposition 1.4.8.
~~~~

**Evidence**

~~~~text
The numbered item 1.4.9 is the current corollary; the required zero-derivative theorem is Proposition 1.4.8 on printed p. 27. Independent comparison: The difference has zero derivative. The complete preceding Proposition1.4.8, read on printed p.27, is precisely the zero-derivative classification needed here. There is no Proposition1.4.9 at this location; that number labels the current corollary.
~~~~

**Scope**  
What still holds: The corollary and its argument remain valid. This correction was already documented in the inherited bibliography.

**Attribution**  
Source-only exchange and later corroboration are disclosed; historical priority is not asserted. These local source findings change none of the eight original outcomes. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FB208\_NON\_03

## PDE10-S9_FB208_NON_06

**Documented** · Missing zeroth summand in a point-jet representation

Printed p. 29 / physical p. 30, final point-jet representation, compared with formula (1.3.4) on printed p. 21.

*Version*  
06

**Reading or claim**

~~~~text
The final derivative-of-delta sum starts at \(n\ge1\), although the earlier defining sum starts at \(n=0\).
~~~~

**Correction or proposal**

~~~~text
Begin the final sum at \(n=0\), or separately assume that the zeroth coefficient is zero.
~~~~

**Evidence**

~~~~text
The earlier coefficients are arbitrary. Taking \(a_0=1\) and every other coefficient zero gives the nonzero distribution \(\delta_{x_0}\), while the printed final sum would vanish. Independent comparison: Take \(a_0=1\) and all remaining coefficients zero. The earlier definition gives \(\delta_{x_0}\), whereas the final displayed series gives zero. The derivative sign convention in the individual jet formula is correct; the lower index alone is missing.
~~~~

**Scope**  
What still holds: All individual jet derivative signs remain correct; the omitted zeroth summand is restored.

**Attribution**  
Source-only exchange and later corroboration are disclosed; historical priority is not asserted. These local source findings change none of the eight original outcomes. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_FB208\_NON\_06

## PDE9-S9_FB208_NON_06

**Documented** · Missing zeroth summand in a point-jet representation

Printed p. 29 / physical p. 30, final point-jet representation, compared with formula (1.3.4) on printed p. 21.

*Version*  
06

**Reading or claim**

~~~~text
The final derivative-of-delta sum starts at \(n\ge1\), although the earlier defining sum starts at \(n=0\).
~~~~

**Correction or proposal**

~~~~text
Begin the final sum at \(n=0\), or separately assume that the zeroth coefficient is zero.
~~~~

**Evidence**

~~~~text
The earlier coefficients are arbitrary. Taking \(a_0=1\) and every other coefficient zero gives the nonzero distribution \(\delta_{x_0}\), while the printed final sum would vanish. Independent comparison: Take \(a_0=1\) and all remaining coefficients zero. The earlier definition gives \(\delta_{x_0}\), whereas the final displayed series gives zero. The derivative sign convention in the individual jet formula is correct; the lower index alone is missing.
~~~~

**Scope**  
What still holds: All individual jet derivative signs remain correct; the omitted zeroth summand is restored.

**Attribution**  
Source-only exchange and later corroboration are disclosed; historical priority is not asserted. These local source findings change none of the eight original outcomes. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FB208\_NON\_06

## PDE10-S9_FB208_NON_04

**Documented** · Missing support-length dependence in test-primitive estimates

Printed p. 29 / physical p. 30, proof of Proposition 1.4.10, the bounds after the normalized test primitive.

*Version*  
06

**Reading or claim**

~~~~text
The estimate for \(\varphi_0=\varphi-\chi\int\varphi\) omits a support-length factor and then uses a constant depending only on the fixed normalizer.
~~~~

**Correction or proposal**

~~~~text
For support in a fixed interval \([a,b]\), use \(\|\varphi_0^{(j)}\|_\infty\le\|\varphi^{(j)}\|_\infty+(b-a)\|\chi^{(j)}\|_\infty\|\varphi\|_\infty\). The primitive estimate also keeps the length of one fixed interval containing both supports. Such support-dependent constants prove continuity on the test space.
~~~~

**Evidence**

~~~~text
Fix \(\chi\ge0\) of integral one supported in \((-1,1)\), with \(\chi(x_*)>0\). Let \(\psi\ge0\) be nonzero and supported in \((2,3)\), and set \(\varphi_L(x)=\psi(x/L)\). Its supremum is independent of \(L\), whereas \(\int\varphi_L=L\int\psi\) and \(\varphi_{L,0}(x_*)=-L\chi(x_*)\int\psi\). The printed zeroth-derivative bound therefore fails uniformly as supports grow. Independent comparison: Fix an integral-one reference \(\chi\). Choose nonnegative tests \(\phi_L\) supported far from \(\chi\), of supremum norm one and with integrals tending to infinity. On the support of \(\chi\), the corrected test equals \(-\chi\int\phi_L\), so its supremum cannot have the asserted support-independent bound. If a fixed interval \(J\) contains both supports, then \(|\int\phi|\le |J|\|\phi\|_\infty\), which supplies the missing factor and the subsequent primitive bound.
~~~~

**Scope**  
What still holds: The primitive existence proof survives with the displayed support constants. The inherited bibliography already records this omission.

**Attribution**  
Source-only exchange and later corroboration are disclosed; historical priority is not asserted. These local source findings change none of the eight original outcomes. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_FB208\_NON\_04

## PDE9-S9_FB208_NON_04

**Documented** · Missing support-length dependence in test-primitive estimates

Printed p. 29 / physical p. 30, proof of Proposition 1.4.10, the bounds after the normalized test primitive.

*Version*  
06

**Reading or claim**

~~~~text
The estimate for \(\varphi_0=\varphi-\chi\int\varphi\) omits a support-length factor and then uses a constant depending only on the fixed normalizer.
~~~~

**Correction or proposal**

~~~~text
For support in a fixed interval \([a,b]\), use \(\|\varphi_0^{(j)}\|_\infty\le\|\varphi^{(j)}\|_\infty+(b-a)\|\chi^{(j)}\|_\infty\|\varphi\|_\infty\). The primitive estimate also keeps the length of one fixed interval containing both supports. Such support-dependent constants prove continuity on the test space.
~~~~

**Evidence**

~~~~text
Fix \(\chi\ge0\) of integral one supported in \((-1,1)\), with \(\chi(x_*)>0\). Let \(\psi\ge0\) be nonzero and supported in \((2,3)\), and set \(\varphi_L(x)=\psi(x/L)\). Its supremum is independent of \(L\), whereas \(\int\varphi_L=L\int\psi\) and \(\varphi_{L,0}(x_*)=-L\chi(x_*)\int\psi\). The printed zeroth-derivative bound therefore fails uniformly as supports grow. Independent comparison: Fix an integral-one reference \(\chi\). Choose nonnegative tests \(\phi_L\) supported far from \(\chi\), of supremum norm one and with integrals tending to infinity. On the support of \(\chi\), the corrected test equals \(-\chi\int\phi_L\), so its supremum cannot have the asserted support-independent bound. If a fixed interval \(J\) contains both supports, then \(|\int\phi|\le |J|\|\phi\|_\infty\), which supplies the missing factor and the subsequent primitive bound.
~~~~

**Scope**  
What still holds: The primitive existence proof survives with the displayed support constants. The inherited bibliography already records this omission.

**Attribution**  
Source-only exchange and later corroboration are disclosed; historical priority is not asserted. These local source findings change none of the eight original outcomes. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FB208\_NON\_04

## PDE10-S9_FB208_NON_05

**Documented** · Missing comparison sign before a derivative-sum bound

Printed p. 29 / physical p. 30, proof of Proposition 1.4.10, the standalone constant-times-derivative-sum line immediately after the derivative estimate.

*Version*  
06

**Reading or claim**

~~~~text
The displayed line beginning with \(C_{\chi,k}\sum_{j=0}^k\|\varphi^{(j)}\|_\infty\) has no comparison sign connecting it to the preceding estimate.
~~~~

**Correction or proposal**

~~~~text
Insert \(\le\) before the constant-times-derivative-sum expression, with the separately corrected support-dependent constant.
~~~~

**Evidence**

~~~~text
The actual complete page shows that constant-times-sum expression on a separate line with no connector. The subsequent zeroth-primitive inequality does visibly contain its comparison sign and is not the location of this typography defect. The missing connector is distinct from the support-length omission. Independent comparison: The actual full-page image shows the constant and sum on their own next line. The proof uses an upper bound, so the intended connector is \(\le\). This typographic omission is distinct from the numerical support-length factor, which must also be restored.
~~~~

**Scope**  
What still holds: A bounded typesetting repair, already noted in the inherited bibliography; it introduces no additional theorem claim.

**Attribution**  
Source-only exchange and later corroboration are disclosed; historical priority is not asserted. These local source findings change none of the eight original outcomes. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_FB208\_NON\_05

## PDE9-S9_FB208_NON_05

**Documented** · Missing comparison sign before a derivative-sum bound

Printed p. 29 / physical p. 30, proof of Proposition 1.4.10, the standalone constant-times-derivative-sum line immediately after the derivative estimate.

*Version*  
06

**Reading or claim**

~~~~text
The displayed line beginning with \(C_{\chi,k}\sum_{j=0}^k\|\varphi^{(j)}\|_\infty\) has no comparison sign connecting it to the preceding estimate.
~~~~

**Correction or proposal**

~~~~text
Insert \(\le\) before the constant-times-derivative-sum expression, with the separately corrected support-dependent constant.
~~~~

**Evidence**

~~~~text
The actual complete page shows that constant-times-sum expression on a separate line with no connector. The subsequent zeroth-primitive inequality does visibly contain its comparison sign and is not the location of this typography defect. The missing connector is distinct from the support-length omission. Independent comparison: The actual full-page image shows the constant and sum on their own next line. The proof uses an upper bound, so the intended connector is \(\le\). This typographic omission is distinct from the numerical support-length factor, which must also be restored.
~~~~

**Scope**  
What still holds: A bounded typesetting repair, already noted in the inherited bibliography; it introduces no additional theorem claim.

**Attribution**  
Source-only exchange and later corroboration are disclosed; historical priority is not asserted. These local source findings change none of the eight original outcomes. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FB208\_NON\_05
