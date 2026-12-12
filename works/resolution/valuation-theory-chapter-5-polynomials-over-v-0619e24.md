# Valuation Theory, Chapter 5. Polynomials over valued fields

Franz-Viktor Kuhlmann

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

5 documented

## RES-FKT9

**Documented** · misprint

Theorem~5.1, p.~120, display immediately before the words about a second equation, above (5.2). Compare p.~119 after (5.1).

*Version*  
Author PDF of 14 July 2011, book in preparation

**Reading or claim**

~~~~text
For terms of least value the text refers to a first equality to be proved and a second one following from \(vy_j=0\).
~~~~

**Correction or proposal**

~~~~text
Append \(=vc_1+\sum_i\mu_{1,i}vx_i\), which follows by multiplicativity. Formula (5.2) and its nonzero reduction prove the displayed first equality. Theorem~5.1 stands.
~~~~

**Evidence**

~~~~text
The display has only one equality. It says that the sum of these terms has the value of their first term \(c_1\prod_i x_i^{\mu_{1,i}}\prod_j y_j^{\nu_{1,j}}\). The condition \(vy_j=0\) alone need not exclude cancellation.
~~~~

**Scope**  
Used in the resolution argument · lem:hahn-residue-gauss

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · FKT9

## RES-FKT10

**Documented** · gap in a proof

Theorem~5.3, (5.3) on p.~121 and proof on p.~122, paragraphs for (VT) and (VH), especially the sentence after the product of the two least monomials and the line beginning with the value of \\(cc^\\prime\\).

*Version*  
Author PDF of 14 July 2011, book in preparation

**Reading or claim**

~~~~text
In the proof of multiplicativity the coefficient of the product of the two lexicographically first least-value terms of \(f,g\) is asserted to be \(c_1c_1^\prime\). For any pair contributing to exponents \((\kappa,\lambda)\) one also reads \(v(cc^\prime)=vf+vg-\sum_i\kappa_i\alpha_i\). The second individual estimate uses \(vf\) for the bound on \(vc^\prime\).
~~~~

**Correction or proposal**

~~~~text
Use \(\ge\) in the general bound on \(v(cc^\prime)\). At the distinguished exponent, any different contributing pair contains a term of strictly higher weight, by rational independence of the value classes and the lexicographic choice among the residual exponents. Thus the actual coefficient differs from \(c_1c_1^\prime\) by an element of strictly higher value and the two values are equal. This proves multiplicativity. In (VT) compare equal exponent vectors, so the second weighted sum uses the same exponents as the first. Read both verifications on \(K[x_i,y_j]\) and uniqueness on \(K(x_i,y_j)\). Theorem~5.3 holds. Bound \(vc^\prime\) below by \(vg-\sum_i\mu_i^\prime\alpha_i\).
~~~~

**Evidence**

~~~~text
Take \(K=\mathbf Q((t))\), \(vt=1\), no new independent values and one variable \(Y\) of value zero. For \(f=1+tY\), \(g=t+Y\), the two chosen terms are \(1,Y\). The coefficient of \(Y\) in \(fg\) is \(1+t^2\), not \(1\). The further product \(t\cdot t\) contributing there has value \(2>vf+vg=0\). For the individual estimate take \(f=t\), \(g=1\). Then \(vc^\prime=0<vf=1\).
~~~~

**Scope**  
Used in the resolution argument · thm:c7-gauss-values

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · FKT10

## RES-FKT17

**Documented** · missing hypothesis

\\S5.2, (5.5), p.~124, Lemma~5.6(d), p.~125, with the extremal-root calculation in the first paragraph there.

*Version*  
Author PDF of 14 July 2011, book in preparation

**Reading or claim**

~~~~text
For an arbitrary polynomial with roots counted with multiplicities, if \(va_m\) differs from every other root value, the conclusion is \(va_m\in vK\).
~~~~

**Correction or proposal**

~~~~text
Require \(a_m\ne0\), or conclude \(va_m\in vK\cup\{+\infty\}\). For finite \(va_m\), order the root values increasingly. At \(j=m-1,m\) the product of the first \(j\) roots is the unique term of least value in the elementary symmetric function, including the empty and full products at the endpoints. Hence \(vc_{n-j}-vc_n=\sum_{i\le j}va_i\) at both indices. Subtracting gives \(va_m\in vK\). Parts (b) and (c) need no such additional condition.
~~~~

**Evidence**

~~~~text
The polynomial \(X(X-1)\) has two simple roots of distinct values, \(+\infty\) and \(0\). The ordered value group \(vK\) does not include \(+\infty\). In (5.5) the constant coefficient may vanish.
~~~~

**Scope**  
Used in the resolution argument · lem:ffa-hasse

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · FKT17

## RES-FKT18

**Documented** · misprint

\\S5.2, p.~126, Gauss valuation display just before Lemma~5.7. Compare the reference on p.~125 immediately before the reduction display, and \\S5.4, Lemma~5.9, p.~127, first proof line.

*Version*  
Author PDF of 14 July 2011, book in preparation

**Reading or claim**

~~~~text
The coefficient minimum for \(f=\sum_{i=0}^n c_iX^i\) is printed with range \(1\le i\le n\). Both sums in the opening calculation for \(g\) and \(v(g(a)-f(a))\) also begin at \(1\). The construction of the valuation on p.~125 is ascribed to Lemma~5.3.
~~~~

**Correction or proposal**

~~~~text
Use \(0\le i\le n\) throughout these three expressions. This agrees with the preceding prose and with Theorem~5.3 on pp.~121--122, the intended reference on p.~125. The multiset count in Lemma~5.7 stands. In Lemma~5.9, with \(f\) monic, \(va\ge vf\) and \(vf\le0\) give \(iva\ge nvf\) for each \(1\le i\le n\), while the constant term contributes exponent zero. Thus the full sum gives the required bound.
~~~~

**Evidence**

~~~~text
Over \(\mathbf F_p((t))\) with \(vt=1\), the Gauss value of \(1+tX\) is \(0\), while the displayed range gives \(1\). In Lemma~5.9 take \(f=X\), \(g=X+t\), \(a=0\). Then \(g(a)-f(a)=t\) while the sum omitting constants is zero.
~~~~

**Scope**  
Used in the resolution argument · lem:ffa-hasse

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · FKT18

## RES-FKT19

**Documented** · false as stated

\\S5.4, Lemma~5.8, p.~126, display and proof, with the unrestricted polynomial in (5.5), p.~124.

*Version*  
Author PDF of 14 July 2011, book in preparation

**Reading or claim**

~~~~text
The asserted upper bound for any root \(a\) of \(f=\sum_{i=0}^n c_iX^i\) of degree \(n\) is \(va\le vc_0-(n-1)(vf-vc_n)\). The proof identifies \(vc_0\) with the sum of the root values. Its lower-bound calculation uses strict inequality after division of a negative difference by \(j\).
~~~~

**Correction or proposal**

~~~~text
Use \(vf-vc_n=v(c_n^{-1}f)\) and \(vc_0-vc_n=\sum_i va_i\). The upper bound is \(va\le vc_0-vc_n-(n-1)(vf-vc_n)\), by the lower bound \(va_i\ge vf-vc_n\) for all other roots. When \(c_0=0\) the upper bound is infinite. In the negative case use \((vc_{n-j}-vc_n)/j\ge vc_{n-j}-vc_n\). The lower estimates then follow from Lemma~5.6(c) with the full coefficient minimum. The original upper bound is valid for monic \(f\).
~~~~

**Evidence**

~~~~text
Over \(\mathbf Q_p\), \(v(p)=1\), let \(f=p^{-1}(X-1)\). The upper bound would give \(0\le-1\). The missing term is forced also by invariance under scalar multiplication. For \(X-p^{-1}\) and \(j=1\) the negative difference is unchanged on division.
~~~~

**Scope**  
Used in the resolution argument · lem:ffa-hasse

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · FKT19
