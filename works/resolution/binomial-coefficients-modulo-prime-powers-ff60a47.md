# Binomial coefficients modulo prime powers

Andrew Granville

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

9 documented

## RES-GV7

**Documented** · misprint

P.~10, first paragraph after the power series, and the proof of Proposition~2.

*Version*  
Rochester copy of the author text, printed pagination, \\S3.

**Reading or claim**

~~~~text
The logarithm of \((1-x)(1-y)\) is given as the product of the two logarithms for \(p\mid x,y\).
~~~~

**Correction or proposal**

~~~~text
Add the logarithms. The formal series identity follows by differentiating in each variable and comparing the constant term. Convergence permits evaluation on \(p\mathbb Z_p\). This gives the difference of logarithms needed for the quotient in Proposition~2.
~~~~

**Evidence**

~~~~text
Take \(p=3,\ x=0,\ y=3\). The product of logarithms is zero, while \(\log_3(1-3)\equiv-3\pmod{9}\), since \(i-v_3(i)\ge2\) for \(i\ge2\).
~~~~

**Scope**  
Used in the resolution argument · prop:c6-digit

**Attribution**  
Reported or compared by OpenAI GPT-6.3 Astra at reasoning effort max. Review attributed to OpenAI GPT-6.3 Astra at reasoning effort max.

[Source](../../SOURCES.md#src-e4b6e1a477a148) · GV7

## RES-GV9

**Documented** · missing hypothesis

P.~10, proof of Proposition~2, application of Lemma~2.

*Version*  
Rochester copy of the author text, printed pagination, \\S3.

**Reading or claim**

~~~~text
The relation \(b_j=j\alpha_j(u)/u\) is used for integer \(u\).
~~~~

**Correction or proposal**

~~~~text
Dispose of \(u=0\) directly or use the polynomial identity \(ub_j=j\alpha_j(u)\). The moment equations obtained by multiplying by \(u\) hold also at zero.
~~~~

**Evidence**

~~~~text
At \(u=0\) each \(\alpha_j(0)\) is zero by (21). The quotient used in the proof is undefined, although (22) has both sides equal to one.
~~~~

**Scope**  
Used in the resolution argument · prop:c6-digit

**Attribution**  
Reported or compared by OpenAI GPT-6.3 Astra at reasoning effort max. Review attributed to OpenAI GPT-6.3 Astra at reasoning effort max.

[Source](../../SOURCES.md#src-e4b6e1a477a148) · GV9

## RES-GV8

**Documented** · gap in a proof

P.~10, proof of Proposition~2, passage from (22) to the logarithm.

*Version*  
Rochester copy of the author text, printed pagination, \\S3.

**Reading or claim**

~~~~text
After excluding \(p^q=2\), the multiplicative congruence is treated as equivalent to the vanishing of the logarithm of the quotient modulo \(p^q\).
~~~~

**Correction or proposal**

~~~~text
For \(p=2,\ q\ge2\), interpolation of the linear polynomial at \(0,\ldots,q-1\) gives \(\sum_{j=1}^{q-1}j\alpha_j(u)=u\). Modulo \(4\) the product of the powers of \(1-2jy\) in (22) is therefore \(1-2uy\), also for negative integral exponents. The quotient lies in \(1+4\mathbb Z_2\), where the logarithm preserves the valuation of its difference from \(1\). The proof then applies.
~~~~

**Evidence**

~~~~text
For \(p=2\) a quotient in \(1+2\mathbb Z_2\) need not lie in \(1+4\mathbb Z_2\). For example \(-1\) has zero logarithm but differs from \(1\) modulo \(4\). The valuation statement in the preceding paragraph assumes divisibility by \(4\) in this case.
~~~~

**Scope**  
Used in the resolution argument · prop:c6-digit

**Attribution**  
Reported or compared by OpenAI GPT-6.3 Astra at reasoning effort max. Review attributed to OpenAI GPT-6.3 Astra at reasoning effort max.

[Source](../../SOURCES.md#src-e4b6e1a477a148) · GV8

## RES-GV3

**Documented** · misprint

P.~2, Theorem~1, definition of \\(N\_j,M\_j,R\_j\\), and p.~8, (20).

*Version*  
Rochester copy of the author text, printed pagination, \\S1.

**Reading or claim**

~~~~text
Each digit block is called the least positive residue of the corresponding quotient modulo \(p^q\).
~~~~

**Correction or proposal**

~~~~text
Use the least nonnegative residues, as in (20). This agrees with the digit expansions and leaves only finitely many nontrivial factors.
~~~~

**Evidence**

~~~~text
For \(n=3,\ p=3,\ q=1,\ j=0\) the block of one digit is zero. Its least positive representative is \(3\), giving restricted factorial \(2\) in place of \(1\) modulo \(3\). For all sufficiently large \(j\) each block should vanish.
~~~~

**Scope**  
Used in the resolution argument · prop:c6-digit

**Attribution**  
Reported or compared by OpenAI GPT-6.3 Astra at reasoning effort max. Review attributed to OpenAI GPT-6.3 Astra at reasoning effort max.

[Source](../../SOURCES.md#src-e4b6e1a477a148) · GV3

## RES-GV2

**Documented** · misprint

P.~2, Theorem~1, opening relation and (3).

*Version*  
Rochester copy of the author text, printed pagination, \\S1.

**Reading or claim**

~~~~text
The positive integers are related by \(m=n+r\) in the premise for a formula for \(\binom nm\).
~~~~

**Correction or proposal**

~~~~text
Read \(n=m+r\), as in the derivation of (19) on p.~7. Dividing the three instances of Proposition~1 on p.~8 then yields (3) with the carry count of GV1.
~~~~

**Evidence**

~~~~text
For \(p=3,\ q=1,\ n=r=1,\ m=2\) the binomial coefficient vanishes, but every restricted factorial on the right of (3) is a unit modulo \(3\).
~~~~

**Scope**  
Used in the resolution argument · prop:c6-digit

**Attribution**  
Reported or compared by OpenAI GPT-6.3 Astra at reasoning effort max. Review attributed to OpenAI GPT-6.3 Astra at reasoning effort max.

[Source](../../SOURCES.md#src-e4b6e1a477a148) · GV2

## RES-GV1

**Documented** · false as stated

P.~2, after the digit product equivalent to (1), and Theorem~1, definition of \\(e\_j\\). Compare p.~1 and (19) on p.~7.

*Version*  
Rochester copy of the author text, printed pagination, \\S1.

**Reading or claim**

~~~~text
The exponent of \(p\) in \(\binom nm\) is identified with the number of \(i\) such that \(n_i<m_i\). The definition of \(e_j\) uses that test for \(i\ge j\).
~~~~

**Correction or proposal**

~~~~text
Put \(r=n-m\), \(\varepsilon_{-1}=0\) and \(\varepsilon_i=1\) if \(n_i<m_i+\varepsilon_{i-1}\), zero otherwise. Use \(e_j=\sum_{i\ge j}\varepsilon_i\). These are the carries in \(m+r\), as on p.~1. The floor difference in (19) counts the carry into a digit. Summing gives the valuation by (17), and summing from the indicated digit gives the sign exponent in (3). The digit test still detects whether any carry occurs.
~~~~

**Evidence**

~~~~text
For \(p=2\), subtract \(m=(001)_2\) from \(n=(100)_2\). Only the units digit passes the printed test, but the borrow propagates through the next digit. Indeed \(\binom41=4\) has valuation two. At \(q=1\) dividing by just \(2\) gives zero modulo \(2\), whereas the product of units in (3) is odd.
~~~~

**Scope**  
Used in the resolution argument · prop:c6-digit

**Attribution**  
Reported or compared by OpenAI GPT-6.2 Astra at reasoning effort ultra. Review attributed to OpenAI GPT-6.2 Astra at reasoning effort ultra, OpenAI GPT-6.3 Astra at reasoning effort max.

[Source](../../SOURCES.md#src-e4b6e1a477a148) · GV1

## RES-GV5

**Documented** · misprint

P.~7, derivation of the number of carries between (18) and (19).

*Version*  
Rochester copy of the author text, printed pagination, \\S2.

**Reading or claim**

~~~~text
The numerator includes \(p\varepsilon_0\) followed by \(\sum_{j=0}^d(p\varepsilon_j-\varepsilon_{j-1})\).
~~~~

**Correction or proposal**

~~~~text
Start the sum at \(j=1\) after the separate units term. Since \(\varepsilon_d=0\), the sum telescopes to \((p-1)\sum_{j=0}^{d-1}\varepsilon_j\), giving the correct carry formula.
~~~~

**Evidence**

~~~~text
This repeats the outgoing carry at zero and introduces the undefined \(\varepsilon_{-1}\). Even with \(\varepsilon_{-1}=0\), adding \(1+1\) in base two gives \(2+2-1=3\) for the numerator instead of \(1\).
~~~~

**Scope**  
Used in the resolution argument · prop:c6-digit

**Attribution**  
Reported or compared by OpenAI GPT-6.3 Astra at reasoning effort max. Review attributed to OpenAI GPT-6.3 Astra at reasoning effort max.

[Source](../../SOURCES.md#src-e4b6e1a477a148) · GV5

## RES-GV4

**Documented** · misprint

P.~7, induction immediately after (18).

*Version*  
Rochester copy of the author text, printed pagination, \\S2.

**Reading or claim**

~~~~text
For \(n<p\), the two expressions said to vanish are numbered (17) and (23).
~~~~

**Correction or proposal**

~~~~text
The second reference is to (18), as in the inductive step. The two formulas for the valuation stand.
~~~~

**Evidence**

~~~~text
All the quotients in (17) have floor zero. The other expression being proved is \((n-\sigma_p(n))/(p-1)\) in (18), which vanishes because \(\sigma_p(n)=n\).
~~~~

**Scope**  
Used in the resolution argument · prop:c6-digit

**Attribution**  
Reported or compared by OpenAI GPT-6.3 Astra at reasoning effort max. Review attributed to OpenAI GPT-6.3 Astra at reasoning effort max.

[Source](../../SOURCES.md#src-e4b6e1a477a148) · GV4

## RES-GV6

**Documented** · misprint

P.~7, proof of (19), choice of residues.

*Version*  
Rochester copy of the author text, printed pagination, \\S2.

**Reading or claim**

~~~~text
The residues \(n^\prime,m^\prime,r^\prime\) modulo \(p^j\) are minimized in absolute value and then treated as the low \(j\) digits.
~~~~

**Correction or proposal**

~~~~text
Take representatives in \([0,p^j)\). Subtracting the three decompositions into quotient and remainder gives exactly (19).
~~~~

**Evidence**

~~~~text
For \(p=3,\ j=1,\ n=2,\ m=r=1\), the least absolute residues give \(-1-1-1=-3\). There is no carry and the claimed \(-p^j\varepsilon_{j-1}\) is zero.
~~~~

**Scope**  
Used in the resolution argument · prop:c6-digit

**Attribution**  
Reported or compared by OpenAI GPT-6.3 Astra at reasoning effort max. Review attributed to OpenAI GPT-6.3 Astra at reasoning effort max.

[Source](../../SOURCES.md#src-e4b6e1a477a148) · GV6
