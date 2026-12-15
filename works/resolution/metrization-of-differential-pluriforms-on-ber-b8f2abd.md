# Metrization of differential pluriforms on Berkovich analytic spaces

Michael Temkin

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

5 documented

## RES-SL14

**Documented** · misprint

Lemma~4.1.5, p.~22, first and last lines of the proof.

*Version*  
arXiv:1410.3079v2, 18 September 2015

**Reading or claim**

~~~~text
For \(db=b\otimes1-1\otimes b\), the map with second component \(b\partial(b^\prime)\) on \(b\otimes b^\prime\) is claimed to induce \(h\) with \(h d=\partial\).
~~~~

**Correction or proposal**

~~~~text
Use the second component \(\partial(b)b^\prime\), which is equally nonexpansive and induces the required factorization. The isometry remains valid.
~~~~

**Evidence**

~~~~text
Direct substitution gives \(-\partial(b)\). For \(B=\mathbf Q[X]\) with the trivial norm over \(\mathbf Q\) and ordinary differentiation, \(X\) distinguishes the two maps.
~~~~

**Scope**  
Used in the resolution argument · cor:c3-d06-thin

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · SL14

## RES-TLG1

**Documented** · gap in a proof

Lemma~5.7.4, p.~39, proof after the display defining the logarithmic derivative of a polynomial unit.

*Version*  
arXiv:1410.3079v2, 18 September 2015

**Reading or claim**

~~~~text
For the Gauss field \(K(t)\) the proof writes a nonzero integral element as \(a t^\ell u/v\) with \(a\in K^\times\), integral exponent vector and ordinary polynomials \(u,v\) of Gauss norm one.
~~~~

**Correction or proposal**

~~~~text
Use Laurent polynomials of norm one by dividing numerator and denominator separately by a monomial of maximal norm, including its coefficient. The finite logarithmic derivative formula applies to signed exponents and proves the same assertion.
~~~~

**Evidence**

~~~~text
Over trivially valued \(\mathbf Q\) with \(|t|=2\), only nonzero constants among ordinary polynomials have norm one, while \((1+t)^{-1}\) is integral and is not a monomial. With \(|x|=|y|=1/2\), a similar obstruction applies to \(x+y\), since both norm-one polynomials would have nonzero constant term and hence zero orders along \(x,y\). The monomial factor would then be constant.
~~~~

**Scope**  
Used in the resolution argument · cor:c8-log-tests

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · TLG1

## RES-TLG2

**Documented** · gap in a proof

Lemma~5.7.6, p.~40, final inference from orthonormality.

*Version*  
arXiv:1410.3079v2, 18 September 2015

**Reading or claim**

~~~~text
The estimate for the differential in an orthonormal basis is applied directly to individual monomials in each coefficient.
~~~~

**Correction or proposal**

~~~~text
Among counterexamples with tied term norms minimize the number of terms and then the degree. If \(\alpha_i-\beta_i\) is a residue unit, \(t_i\partial_{t_i}-\beta_i\) preserves the upper norm bound, kills the \(\beta\)-term and retains the full \(\alpha\)-term. Drop smaller terms for a contradiction. Otherwise in positive residue characteristic \(p\), remove the common residue monomial, then use the approximate \(p\)-th roots in the proof. Mixed coefficients are divisible by \(p\), so the shorter polynomial is a counterexample of no more terms and smaller degree.
~~~~

**Evidence**

~~~~text
The coefficient of \(dt_i/t_i\) is the whole sum \(\sum_\ell\ell_i a_\ell t^\ell\). In the absence of the Gauss property under proof the norm of a sum need not dominate the individual norms.
~~~~

**Scope**  
Used in the resolution argument · cor:c8-all-tests

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · TLG2

## RES-SL15

**Documented** · misprint

Remark~4.3.4(i) and (ii), p.~24, both definitions of \\(J\\). Compare Lemma~4.1.5, p.~22.

*Version*  
arXiv:1410.3079v2, 18 September 2015

**Reading or claim**

~~~~text
The kernel defining the completed conormal module is written in the direction \(B\to B\widehat\otimes_A B\).
~~~~

**Correction or proposal**

~~~~text
Take \(J=\ker(B\widehat\otimes_A B\to B)\) for multiplication. In general quotient by the closure of \(J^2\), as in the displayed conclusion of (ii).
~~~~

**Evidence**

~~~~text
Each standard factor map is split by multiplication, hence has zero kernel. For the one-variable Tate algebra the completed differential of the variable is nonzero by bounded differentiation.
~~~~

**Scope**  
Used in the resolution argument · cor:c3-d06-thin

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · SL15

## RES-TLG3

**Documented** · misprint

\\S5.7.7, p.~40, first sentence defining monomiality relative to \\(K\\). Compare the convention on p.~6 and \\S5.7.3 on p.~39.

*Version*  
arXiv:1410.3079v2, 18 September 2015

**Reading or claim**

~~~~text
The polynomial ring used for the Gauss restriction is written with lowercase \(k\) although the relative field is \(K\).
~~~~

**Correction or proposal**

~~~~text
Read \(K[t]\), as required for the following equivalence with the specified valued subfield \(K(t)\) carrying the generalized Gauss norm.
~~~~

**Evidence**

~~~~text
Let \(k=\mathbb C\) and \(K=k(u)\) be trivially valued. Give \(L=K(t)\) the \((t-u)\)-adic valuation. Each nonzero polynomial in \(k[t]\) has nonzero residue in \(k(u)\), so the norm there is unit Gauss. On \(K[t]\) the element \(t-u\) has Gauss norm one but actual norm less than one.
~~~~

**Scope**  
Used in the resolution argument · cor:c8-all-tests

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · TLG3
