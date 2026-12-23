# Lorenz Halbeisen and Norbert Hungerbühler; C6AHalbeisenHungerbuhler2023

Lorenz Halbeisen, Norbert Hungerbühler

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

18 documented

## T3A-err-hh-example-family

**Documented** · typographical polynomial error

p.1, final paragraph of Introduction

*Version*  
Undated six-page ETH author PDF, SHA256 4d9083f0ba47f130e02900812de4457fd66b8ffc580bf75aae4baeefa7c72470; arXiv:2302.00568v1 (1 February 2023) checked for the two Corollary 2 findings and displayed formulas

**Reading or claim**

~~~~text
The example family is written \(y^2=x^3-n^2+x\).
~~~~

**Correction or proposal**

~~~~text
Use \(y^2=x^3-n^2x\).
~~~~

**Evidence**

~~~~text
Example 1 uses the congruent-number curve \(y^2=x^3-n^2x\), with roots \(0,n,-n\).
~~~~

**Scope**  
What still holds: The full halving criterion is valid and proved in lem:aq-complete-halving. The listed local formula repairs do not refute that criterion; the branch repair specifies a valid root selection.

**Attribution**  
No independent whole-paper proof or human review. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-7e282997e10b2a) · err:hh-example-family

## T3B-E10-err-hh-example-family

**Documented** · typographical polynomial error

p.1, final paragraph of Introduction

*Version*  
Undated six-page ETH author PDF, SHA256 4d9083f0ba47f130e02900812de4457fd66b8ffc580bf75aae4baeefa7c72470; arXiv:2302.00568v1 (1 February 2023) checked for the two Corollary 2 findings and displayed formulas

**Reading or claim**

~~~~text
The example family is written \(y^2=x^3-n^2+x\).
~~~~

**Correction or proposal**

~~~~text
Use \(y^2=x^3-n^2x\).
~~~~

**Evidence**

~~~~text
Example 1 uses the congruent-number curve \(y^2=x^3-n^2x\), with roots \(0,n,-n\).
~~~~

**Scope**  
Recorded in checkpoint 10 of the run; not in its later checkpoint (records), and the records do not say why

**Attribution**  
No independent whole-paper proof or human review. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-d82047445c3827) · err:hh-example-family

## T3A-err-hh-cardano-branch

**Documented** · missing branch condition in a root-selection formula

p.2, Theorem 1, definitions of r and d

*Version*  
Undated six-page ETH author PDF, SHA256 4d9083f0ba47f130e02900812de4457fd66b8ffc580bf75aae4baeefa7c72470; arXiv:2302.00568v1 (1 February 2023) checked for the two Corollary 2 findings and displayed formulas

**Reading or claim**

~~~~text
The root-selection expression divides by \(r=-9a_6+\sqrt3\sqrt{4a_4^3+27a_6^2}\) without a nonzero branch condition.
~~~~

**Correction or proposal**

~~~~text
Choose the discriminant-square-root sign so \(r\ne0\), and choose \(u^3=r/18\), \(d=u-a_4/(3u)\). Such a sign exists on a nonsingular cubic. Equivalently handle \(a_4=0\) by choosing \(d^3=-a_6\). The halving formulas for valid distinct roots are unchanged.
~~~~

**Evidence**

~~~~text
For the nonsingular curve \(y^2=x^3+1\), positive real square roots give \(r=0\), so the written expression contains the undefined term \(0(2/0)^{1/3}\).
~~~~

**Scope**  
What still holds: The full halving criterion is valid and proved in lem:aq-complete-halving. The listed local formula repairs do not refute that criterion; the branch repair specifies a valid root selection.

**Attribution**  
No independent whole-paper proof or human review. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-7e282997e10b2a) · err:hh-cardano-branch

## T3B-E10-err-hh-cardano-branch

**Documented** · missing branch condition in a root-selection formula

p.2, Theorem 1, definitions of r and d

*Version*  
Undated six-page ETH author PDF, SHA256 4d9083f0ba47f130e02900812de4457fd66b8ffc580bf75aae4baeefa7c72470; arXiv:2302.00568v1 (1 February 2023) checked for the two Corollary 2 findings and displayed formulas

**Reading or claim**

~~~~text
The root-selection expression divides by \(r=-9a_6+\sqrt3\sqrt{4a_4^3+27a_6^2}\) without a nonzero branch condition.
~~~~

**Correction or proposal**

~~~~text
Choose the discriminant-square-root sign so \(r\ne0\), and choose \(u^3=r/18\), \(d=u-a_4/(3u)\). Such a sign exists on a nonsingular cubic. Equivalently handle \(a_4=0\) by choosing \(d^3=-a_6\). The halving formulas for valid distinct roots are unchanged.
~~~~

**Evidence**

~~~~text
For the nonsingular curve \(y^2=x^3+1\), positive real square roots give \(r=0\), so the written expression contains the undefined term \(0(2/0)^{1/3}\).
~~~~

**Scope**  
Recorded in checkpoint 10 of the run; not in its later checkpoint (records), and the records do not say why

**Attribution**  
No independent whole-paper proof or human review. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-d82047445c3827) · err:hh-cardano-branch

## T3A-err-hh-curve-variable

**Documented** · typographical error

p.2, Theorem 1, displayed split curve equation

*Version*  
Undated six-page ETH author PDF, SHA256 4d9083f0ba47f130e02900812de4457fd66b8ffc580bf75aae4baeefa7c72470; arXiv:2302.00568v1 (1 February 2023) checked for the two Corollary 2 findings and displayed formulas

**Reading or claim**

~~~~text
The curve is written \(y^2=(x_0-e_0)(x_0-e_1)(x_0-e_2)\).
~~~~

**Correction or proposal**

~~~~text
Use \(y^2=(x-e_0)(x-e_1)(x-e_2)\).
~~~~

**Evidence**

~~~~text
The right side is constant in the curve variable; the three specified roots are roots of the cubic in \(x\).
~~~~

**Scope**  
What still holds: The full halving criterion is valid and proved in lem:aq-complete-halving. The listed local formula repairs do not refute that criterion; the branch repair specifies a valid root selection.

**Attribution**  
No independent whole-paper proof or human review. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-7e282997e10b2a) · err:hh-curve-variable

## T3B-E10-err-hh-curve-variable

**Documented** · typographical error

p.2, Theorem 1, displayed split curve equation

*Version*  
Undated six-page ETH author PDF, SHA256 4d9083f0ba47f130e02900812de4457fd66b8ffc580bf75aae4baeefa7c72470; arXiv:2302.00568v1 (1 February 2023) checked for the two Corollary 2 findings and displayed formulas

**Reading or claim**

~~~~text
The curve is written \(y^2=(x_0-e_0)(x_0-e_1)(x_0-e_2)\).
~~~~

**Correction or proposal**

~~~~text
Use \(y^2=(x-e_0)(x-e_1)(x-e_2)\).
~~~~

**Evidence**

~~~~text
The right side is constant in the curve variable; the three specified roots are roots of the cubic in \(x\).
~~~~

**Scope**  
Recorded in checkpoint 10 of the run; not in its later checkpoint (records), and the records do not say why

**Attribution**  
No independent whole-paper proof or human review. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-d82047445c3827) · err:hh-curve-variable

## T3A-err-hh-coefficient

**Documented** · typographical coefficient error

p.3, Theorem 1 proof, coefficient substitution after the four products

*Version*  
Undated six-page ETH author PDF, SHA256 4d9083f0ba47f130e02900812de4457fd66b8ffc580bf75aae4baeefa7c72470; arXiv:2302.00568v1 (1 February 2023) checked for the two Corollary 2 findings and displayed formulas

**Reading or claim**

~~~~text
The source writes \(a_6=(\alpha^2-\gamma^2)(\beta^2-\gamma^2)\).
~~~~

**Correction or proposal**

~~~~text
Replace \(a_6\) by \(a_4\).
~~~~

**Evidence**

~~~~text
After \(e_0=0\), the cubic is \(x(x-e_1)(x-e_2)\). Its linear coefficient is \(e_1e_2=(\alpha^2-\gamma^2)(\beta^2-\gamma^2)\), whereas its constant coefficient is zero.
~~~~

**Scope**  
What still holds: The full halving criterion is valid and proved in lem:aq-complete-halving. The listed local formula repairs do not refute that criterion; the branch repair specifies a valid root selection.

**Attribution**  
No independent whole-paper proof or human review. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-7e282997e10b2a) · err:hh-coefficient

## T3B-E10-err-hh-coefficient

**Documented** · typographical coefficient error

p.3, Theorem 1 proof, coefficient substitution after the four products

*Version*  
Undated six-page ETH author PDF, SHA256 4d9083f0ba47f130e02900812de4457fd66b8ffc580bf75aae4baeefa7c72470; arXiv:2302.00568v1 (1 February 2023) checked for the two Corollary 2 findings and displayed formulas

**Reading or claim**

~~~~text
The source writes \(a_6=(\alpha^2-\gamma^2)(\beta^2-\gamma^2)\).
~~~~

**Correction or proposal**

~~~~text
Replace \(a_6\) by \(a_4\).
~~~~

**Evidence**

~~~~text
After \(e_0=0\), the cubic is \(x(x-e_1)(x-e_2)\). Its linear coefficient is \(e_1e_2=(\alpha^2-\gamma^2)(\beta^2-\gamma^2)\), whereas its constant coefficient is zero.
~~~~

**Scope**  
Recorded in checkpoint 10 of the run; not in its later checkpoint (records), and the records do not say why

**Attribution**  
No independent whole-paper proof or human review. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-d82047445c3827) · err:hh-coefficient

## T3A-err-hh-half-index

**Documented** · repeated typographical index error

p.3, Theorem 1 proof, half ordinate and first duplication denominator

*Version*  
Undated six-page ETH author PDF, SHA256 4d9083f0ba47f130e02900812de4457fd66b8ffc580bf75aae4baeefa7c72470; arXiv:2302.00568v1 (1 February 2023) checked for the two Corollary 2 findings and displayed formulas

**Reading or claim**

~~~~text
The radicand and denominator contain \(a_2x_{11}^2+a_4x_{11}\) for a point with abscissa \(x_{ij}\).
~~~~

**Correction or proposal**

~~~~text
Use \(a_2x_{ij}^2+a_4x_{ij}\) in both occurrences.
~~~~

**Evidence**

~~~~text
The curve equation at that point requires the same abscissa in every term; the immediately following factorized denominator correctly uses \(x_{ij}\).
~~~~

**Scope**  
What still holds: The full halving criterion is valid and proved in lem:aq-complete-halving. The listed local formula repairs do not refute that criterion; the branch repair specifies a valid root selection.

**Attribution**  
No independent whole-paper proof or human review. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-7e282997e10b2a) · err:hh-half-index

## T3B-E10-err-hh-half-index

**Documented** · repeated typographical index error

p.3, Theorem 1 proof, half ordinate and first duplication denominator

*Version*  
Undated six-page ETH author PDF, SHA256 4d9083f0ba47f130e02900812de4457fd66b8ffc580bf75aae4baeefa7c72470; arXiv:2302.00568v1 (1 February 2023) checked for the two Corollary 2 findings and displayed formulas

**Reading or claim**

~~~~text
The radicand and denominator contain \(a_2x_{11}^2+a_4x_{11}\) for a point with abscissa \(x_{ij}\).
~~~~

**Correction or proposal**

~~~~text
Use \(a_2x_{ij}^2+a_4x_{ij}\) in both occurrences.
~~~~

**Evidence**

~~~~text
The curve equation at that point requires the same abscissa in every term; the immediately following factorized denominator correctly uses \(x_{ij}\).
~~~~

**Scope**  
Recorded in checkpoint 10 of the run; not in its later checkpoint (records), and the records do not say why

**Attribution**  
No independent whole-paper proof or human review. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-d82047445c3827) · err:hh-half-index

## T3A-err-hh-doubled-point

**Documented** · typographical missing doubling

p.3, Theorem 1 proof, sentence introducing the duplication formula

*Version*  
Undated six-page ETH author PDF, SHA256 4d9083f0ba47f130e02900812de4457fd66b8ffc580bf75aae4baeefa7c72470; arXiv:2302.00568v1 (1 February 2023) checked for the two Corollary 2 findings and displayed formulas

**Reading or claim**

~~~~text
The sentence asks for the abscissa of \(Q_{ij}\) to equal \(x_0\).
~~~~

**Correction or proposal**

~~~~text
Replace \(Q_{ij}\) by \(2Q_{ij}\) in that sentence.
~~~~

**Evidence**

~~~~text
The next displayed calculation computes \(x(2Q_{ij})\), which is the abscissa required for a half of \(P\).
~~~~

**Scope**  
What still holds: The full halving criterion is valid and proved in lem:aq-complete-halving. The listed local formula repairs do not refute that criterion; the branch repair specifies a valid root selection.

**Attribution**  
No independent whole-paper proof or human review. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-7e282997e10b2a) · err:hh-doubled-point

## T3B-E10-err-hh-doubled-point

**Documented** · typographical missing doubling

p.3, Theorem 1 proof, sentence introducing the duplication formula

*Version*  
Undated six-page ETH author PDF, SHA256 4d9083f0ba47f130e02900812de4457fd66b8ffc580bf75aae4baeefa7c72470; arXiv:2302.00568v1 (1 February 2023) checked for the two Corollary 2 findings and displayed formulas

**Reading or claim**

~~~~text
The sentence asks for the abscissa of \(Q_{ij}\) to equal \(x_0\).
~~~~

**Correction or proposal**

~~~~text
Replace \(Q_{ij}\) by \(2Q_{ij}\) in that sentence.
~~~~

**Evidence**

~~~~text
The next displayed calculation computes \(x(2Q_{ij})\), which is the abscissa required for a half of \(P\).
~~~~

**Scope**  
Recorded in checkpoint 10 of the run; not in its later checkpoint (records), and the records do not say why

**Attribution**  
No independent whole-paper proof or human review. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-d82047445c3827) · err:hh-doubled-point

## T3A-err-hh-half-relation

**Documented** · typographical omitted equality

p.4, Corollary 2 proof, first sentence

*Version*  
Undated six-page ETH author PDF, SHA256 4d9083f0ba47f130e02900812de4457fd66b8ffc580bf75aae4baeefa7c72470; arXiv:2302.00568v1 (1 February 2023) checked for the two Corollary 2 findings and displayed formulas

**Reading or claim**

~~~~text
The sentence introducing the four halves prints only \(2*Q_i\), without its equality to the point being halved.
~~~~

**Correction or proposal**

~~~~text
Complete the relation as \(2Q_i=P\).
~~~~

**Evidence**

~~~~text
The quantified points are the four preimages of \(P\) under multiplication by two, as the corollary and the following proof specify.
~~~~

**Scope**  
What still holds: The full halving criterion is valid and proved in lem:aq-complete-halving. The listed local formula repairs do not refute that criterion; the branch repair specifies a valid root selection.

**Attribution**  
No independent whole-paper proof or human review. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-7e282997e10b2a) · err:hh-half-relation

## T3A-err-hh-torsion

**Documented** · false intermediate assertion

p.4, Corollary 2 proof, first sentence

*Version*  
Undated six-page ETH author PDF, SHA256 4d9083f0ba47f130e02900812de4457fd66b8ffc580bf75aae4baeefa7c72470; arXiv:2302.00568v1 (1 February 2023) checked for the two Corollary 2 findings and displayed formulas

**Reading or claim**

~~~~text
The full rational torsion group of a split cubic is \((\mathbb Z/2)^2\).
~~~~

**Correction or proposal**

~~~~text
Replace the full torsion group by \(E[2](\mathbb Q)\). Rationality of one half then implies rationality of all its translates by the four rational two-torsion points.
~~~~

**Evidence**

~~~~text
On \(y^2=x(x+1)(x+4)\), the point \(Q=(2,6)\) has slope \(3\) and doubles to \((0,0)\), so has order four.
~~~~

**Scope**  
What still holds: The full halving criterion is valid and proved in lem:aq-complete-halving. The listed local formula repairs do not refute that criterion; the branch repair specifies a valid root selection.

**Attribution**  
No independent whole-paper proof or human review. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-7e282997e10b2a) · err:hh-torsion

## T3B-E10-err-hh-half-relation

**Documented** · typographical omitted equality

p.4, Corollary 2 proof, first sentence

*Version*  
Undated six-page ETH author PDF, SHA256 4d9083f0ba47f130e02900812de4457fd66b8ffc580bf75aae4baeefa7c72470; arXiv:2302.00568v1 (1 February 2023) checked for the two Corollary 2 findings and displayed formulas

**Reading or claim**

~~~~text
The sentence introducing the four halves prints only \(2*Q_i\), without its equality to the point being halved.
~~~~

**Correction or proposal**

~~~~text
Complete the relation as \(2Q_i=P\).
~~~~

**Evidence**

~~~~text
The quantified points are the four preimages of \(P\) under multiplication by two, as the corollary and the following proof specify.
~~~~

**Scope**  
Recorded in checkpoint 10 of the run; not in its later checkpoint (records), and the records do not say why

**Attribution**  
No independent whole-paper proof or human review. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-d82047445c3827) · err:hh-half-relation

## T3B-E10-err-hh-torsion

**Documented** · false intermediate assertion

p.4, Corollary 2 proof, first sentence

*Version*  
Undated six-page ETH author PDF, SHA256 4d9083f0ba47f130e02900812de4457fd66b8ffc580bf75aae4baeefa7c72470; arXiv:2302.00568v1 (1 February 2023) checked for the two Corollary 2 findings and displayed formulas

**Reading or claim**

~~~~text
The full rational torsion group of a split cubic is \((\mathbb Z/2)^2\).
~~~~

**Correction or proposal**

~~~~text
Replace the full torsion group by \(E[2](\mathbb Q)\). Rationality of one half then implies rationality of all its translates by the four rational two-torsion points.
~~~~

**Evidence**

~~~~text
On \(y^2=x(x+1)(x+4)\), the point \(Q=(2,6)\) has slope \(3\) and doubles to \((0,0)\), so has order four.
~~~~

**Scope**  
Recorded in checkpoint 10 of the run; not in its later checkpoint (records), and the records do not say why

**Attribution**  
No independent whole-paper proof or human review. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-d82047445c3827) · err:hh-torsion

## T3A-err-hh-ordinate

**Documented** · false intermediate implication at two-torsion; repaired proof

p.4, Corollary 2 proof, rationality inference and final implication

*Version*  
Undated six-page ETH author PDF, SHA256 4d9083f0ba47f130e02900812de4457fd66b8ffc580bf75aae4baeefa7c72470; arXiv:2302.00568v1 (1 February 2023) checked for the two Corollary 2 findings and displayed formulas

**Reading or claim**

~~~~text
A half has rational ordinate if and only if its abscissa is rational; four rational half-abscissae force all three square roots rational.
~~~~

**Correction or proposal**

~~~~text
Use the complete halving criterion with both coordinates and the product \(r_0r_1r_2=-y_P\), including the inverse root formula in Lemma lem:aq-complete-halving. The stated Corollary 2 remains valid.
~~~~

**Evidence**

~~~~text
On \(y^2=x(x-1)(x-4)\), the halves of \((0,0)\) are \((2,\pm2i)\) and \((-2,\pm6i)\). Direct duplication verifies all four; the abscissae are rational, the ordinates are not.
~~~~

**Scope**  
What still holds: The full halving criterion is valid and proved in lem:aq-complete-halving. The listed local formula repairs do not refute that criterion; the branch repair specifies a valid root selection.

**Attribution**  
No independent whole-paper proof or human review. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-7e282997e10b2a) · err:hh-ordinate

## T3B-E10-err-hh-ordinate

**Documented** · false intermediate implication at two-torsion; repaired proof

p.4, Corollary 2 proof, rationality inference and final implication

*Version*  
Undated six-page ETH author PDF, SHA256 4d9083f0ba47f130e02900812de4457fd66b8ffc580bf75aae4baeefa7c72470; arXiv:2302.00568v1 (1 February 2023) checked for the two Corollary 2 findings and displayed formulas

**Reading or claim**

~~~~text
A half has rational ordinate if and only if its abscissa is rational; four rational half-abscissae force all three square roots rational.
~~~~

**Correction or proposal**

~~~~text
Use the complete halving criterion with both coordinates and the product \(r_0r_1r_2=-y_P\), including the inverse root formula in Lemma lem:aq-complete-halving. The stated Corollary 2 remains valid.
~~~~

**Evidence**

~~~~text
On \(y^2=x(x-1)(x-4)\), the halves of \((0,0)\) are \((2,\pm2i)\) and \((-2,\pm6i)\). Direct duplication verifies all four; the abscissae are rational, the ordinates are not.
~~~~

**Scope**  
Recorded in checkpoint 10 of the run; not in its later checkpoint (records), and the records do not say why

**Attribution**  
No independent whole-paper proof or human review. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-d82047445c3827) · err:hh-ordinate
