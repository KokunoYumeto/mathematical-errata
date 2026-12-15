# Hensel's Lemma

Franz-Viktor Kuhlmann

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented

## RES-KHS3

**Documented** · misprint

Remark~9.2, p.~218, Taylor expansions at \\(b\\) and at \\(a\\).

*Version*  
Online Chapter 9, checked 12 December 2026

**Reading or claim**

~~~~text
The Taylor remainders at algebraic roots are placed in \(\mathcal O_K\).
~~~~

**Correction or proposal**

~~~~text
Use the valuation ring of the algebraic closure with the chosen extension of the valuation for both expansions. Integrality follows from that of the arguments and coefficients and is enough for the estimates.
~~~~

**Evidence**

~~~~text
For \(K=\mathbf Q\) with the \(5\)-adic valuation, \(f=X^3-2,\ b=3\), one has \(f(b)=25,\ f^\prime(b)=27\). The near root \(a\) is irrational. The first quadratic remainder coefficient is \(a+2b\notin K\).
~~~~

**Scope**  
Used in the resolution argument · lem:c3-wild-orbit

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · KHS3

## RES-KHS1

**Documented** · false as stated

Theorem~9.1(7), pp.~215--216, equation (9.1). Compare the converse on p.~218 and Theorem~9.9, p.~222.

*Version*  
Online Chapter 9, checked 12 December 2026

**Reading or claim**

~~~~text
Equivalence with henselianity is asserted with the approximating \(b\) restricted to \(K^{\rm sep}\setminus K\).
~~~~

**Correction or proposal**

~~~~text
Allow every \(b\in K^{\rm sep}\), including \(K\), and test only \(a\notin K\) to avoid the empty maximum. The isometry argument then gives the forward implication. The simple distinguished root gives the converse with \(b=-c_{n-1}\).
~~~~

**Evidence**

~~~~text
Let \(K\) be the real algebraic numbers with a fixed extension of the \(5\)-adic valuation. Every \(b\) in the indicated difference generates \(K^{\rm sep}=K(i)\), so the implication in (7) always holds. Yet \(X^2+1\) has the simple root \(2\) after reduction and no root in \(K\). The converse proof itself takes \(b=-c_{n-1}\) in \(K\).
~~~~

**Scope**  
Used in the resolution argument · thm:c3-wild-hensel

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · KHS1

## RES-KHS2

**Documented** · gap in a proof

Theorem~9.1, proof of (7) implying (2), p.~218.

*Version*  
Online Chapter 9, checked 12 December 2026

**Reading or claim**

~~~~text
The condition on the coefficient of degree \(n-1\) and the resulting nonzero derivative are used to infer separability of \(f\).
~~~~

**Correction or proposal**

~~~~text
The root \(a\) over the nonzero residue root is simple by reduction. Its irreducible factor has nonzero derivative at \(a\), so \(a\) is separable, which suffices.
~~~~

**Evidence**

~~~~text
Over \(\mathbf F_p((t))\), \(f=(X+1)(X^p-t)\) reduces to \(X^p(X+1)\), and \(f^\prime=X^p-t\ne0\). The factor \(X^p-t\) is inseparable, since \(t\) is not a \(p\)-th power by its valuation.
~~~~

**Scope**  
Used in the resolution argument · thm:c3-wild-hensel

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · KHS2
