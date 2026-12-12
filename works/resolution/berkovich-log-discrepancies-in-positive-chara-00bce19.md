# Berkovich log discrepancies in positive characteristic

Eric Canton

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

13 documented

## RES-CA9

**Documented** · misprint

Corollary 3.5, p.~1486, first sentence of the proof, parenthesis specifying rank.

*Version*  
Pure and Applied Mathematics Quarterly 16 (2020), no.~5, pp.~1465--1532, journal version

**Reading or claim**

~~~~text
For a discrete valuation ring \(R\) with finite Frobenius and fraction field \(L\), the rank of \(R\) over \(R^{p^e}\) is printed as \(p^{e[L:L^p]}\).
~~~~

**Correction or proposal**

~~~~text
The module is finite torsion-free over the discrete valuation ring \(R^{p^e}\), hence free. Its rank is \([L:L^{p^e}]=[L:L^p]^e\) by localization and the tower law. This correction leaves the discrepancy formula intact.
~~~~

**Evidence**

~~~~text
For \(R=\mathbf F_2[t]_{(t)}\) and \(e=1\), the basis \(1,t\) over \(R^2\) gives rank two. Indeed clear a square denominator and separate even and odd powers. The same basis over \(L^2\) gives \([L:L^2]=2\), so the printed expression is four.
~~~~

**Scope**  
Used in the resolution argument · cor:c6-local-discrepancy

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · CA9

## RES-CA11

**Documented** · gap in a proof

Corollary 3.5, p.~1486, last line of the proof of the claim on the image of a power of the maximal ideal.

*Version*  
Pure and Applied Mathematics Quarterly 16 (2020), no.~5, pp.~1465--1532, journal version

**Reading or claim**

~~~~text
The proof calls \(\varpi^{(n+1)p^e-1}R\) the smallest ideal of \(R\) sent into \(\varpi^n R\) by \(\Phi^e\).
~~~~

**Correction or proposal**

~~~~text
The largest ideal mapped into \(\varpi^n R\) is \(\varpi^{nQ}R\). The inclusion follows by inverse Frobenius linearity, and for \(n\ge1\) the element \(\varpi^{nQ-1}\) maps to \(\varpi^{n-1}\). More generally \(\Phi^e(\varpi^sR)=\varpi^{\lfloor s/Q\rfloor}R\) for \(s\ge0\), by the inclusion and the test at exponent \((\lfloor s/Q\rfloor+1)Q-1\). In particular an input mapping to one has order at most \(Q-1\). The claim and the corollary follow.
~~~~

**Evidence**

~~~~text
Set \(Q=p^e\). Every strictly smaller nonzero power ideal also maps into \(\varpi^nR\) if the displayed one does. In fact \(\varpi^{(n+1)Q}R\) maps onto \(\varpi^{n+1}R\). The displayed exponent is the largest exponent with image equal to \(\varpi^nR\), a different condition.
~~~~

**Scope**  
Used in the resolution argument · cor:c6-local-discrepancy

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · CA11

## RES-CA10

**Documented** · misprint

Corollary 3.5, p.~1486, second paragraph of proof, equality with \\(E(\\varpi,\\Phi,v)\\) and subsequent threshold.

*Version*  
Pure and Applied Mathematics Quarterly 16 (2020), no.~5, pp.~1465--1532, journal version

**Reading or claim**

~~~~text
For a uniformizer \(\varpi\) and projection \(\Phi\) splitting \(\varpi^{p-1}\), the proof uses \(v(\varpi)=E(\varpi,\Phi,v)\).
~~~~

**Correction or proposal**

~~~~text
Use \(E(\varpi^{p-1},\Phi,v)=v(\varpi)\) in both places. Its output is one. The corresponding test at degree \(e\) uses \(\varpi^{p^e-1}\). The lower bound stands, with the upper bound from CA11.
~~~~

**Evidence**

~~~~text
For \(R=\mathbf F_3[t]_{(t)}\), \(\varpi=t\), \(v=\operatorname{ord}_t\) and \(\Phi(a^3+tb^3+t^2c^3)=c\), we have \(\Phi(t)=0\). Thus \(E(t,\Phi,v)=-\infty\) by (3), while \(v(t)=1\).
~~~~

**Scope**  
Used in the resolution argument · cor:c6-local-discrepancy

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · CA10

## RES-CA13

**Documented** · missing hypothesis

Definition 2.20(4), p.~1480, and Proposition 4.1, p.~1495, first paragraph of proof. Compare Example 3.7, pp.~1487--1488.

*Version*  
Pure and Applied Mathematics Quarterly 16 (2020), no.~5, pp.~1465--1532, journal version

**Reading or claim**

~~~~text
The definition designates valuations with discrete value group in \(\mathbf R\) as divisorial. The proof takes such a valuation to be a positive multiple of the order at a prime divisor on a normal birational model and its ring to be \(F\)-finite.
~~~~

**Correction or proposal**

~~~~text
Use the geometric definition for Proposition 4.1, requiring \(v=C\operatorname{ord}_E\), \(C>0\), for a prime divisor \(E\) on a normal birational model. Its local ring is then essentially of finite type over a perfect field and has finite Frobenius. This restores the stated argument for geometric divisors. The supremum in Theorem 4.7 still treats arbitrary centred valuations.
~~~~

**Evidence**

~~~~text
Over \(k=\overline{\mathbf F}_p\), put \(x=t,\ y=b(t)\) in \(k((t))\), choosing \(b\in tk[[t]]\) transcendental over \(k(t)\) by countability as in CA8. The restriction of \(\operatorname{ord}_t\) to \(L=k(x,y)\) has value group \(\mathbf Z\) and residue field \(k\). A prime divisor on a surface has residue transcendence degree one. If its valuation ring \(R\) were finite over \(R^p\), it would be free of rank \([L:L^p]=p^2\), since \(x,y\) give the rational function field basis of \(p\)-monomials. But \(R/t^pR\) has dimension \(p\) over the perfect residue field \(k\), by successive powers of \(t\), whereas freeness would give \(p^2\).
~~~~

**Scope**  
Used in the resolution argument · cor:c6-local-discrepancy

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · CA13

## RES-CA6

**Documented** · missing hypothesis

Definition 4.3(1), p.~1497, with the fixed canonical Weil divisor on p.~1495, equation (7) and Theorem 4.7 on p.~1500.

*Version*  
Pure and Applied Mathematics Quarterly 16 (2020), no.~5, pp.~1465--1532, journal version

**Reading or claim**

~~~~text
Domination requires the support of \(\pi^*(K_X+\Delta)\) to lie in the support of \(K_Y+D\), with \(D\) reduced. Interpreting the latter as the support of the divisor sum after cancellation can invalidate the equality in Theorem 4.7.
~~~~

**Correction or proposal**

~~~~text
Use \(\operatorname{Supp}(K_Y)\cup\operatorname{Supp}(D)\) in condition (1), retaining the exceptional divisors and strict transform of the boundary in \(D\) by (2). Off these components the canonical divisors agree and \(\Delta\) has no transform there. Thus \(\Delta_Y=\pi^*(K_X+\Delta)-K_Y\) is supported in \(D\). The model comparison works with this convention and the resolution and index hypotheses of Theorem 4.7. This objection concerns the cancellation reading.
~~~~

**Evidence**

~~~~text
Let \(X=\mathbb A^1_k\) over algebraically closed \(k\) of characteristic \(p\), \(\Delta=0,\ K_X=\operatorname{div}(dt/t)=-[0]\), \(v=\operatorname{ord}_0\). Proper smooth birational curve models are isomorphisms. If \(0\in D\), the coefficient at zero in \(K_Y+D\) vanishes, excluding that pair under this reading. If \(0\notin D\), the retraction is trivial. The empty boundary qualifies, so (7) gives zero. Projection on \(t^{p-1}\) gives Cartier discrepancy one by CA2.
~~~~

**Scope**  
Used in the resolution argument · cor:c6-local-discrepancy

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · CA6

## RES-CA4

**Documented** · missing hypothesis

Lemma 4.4, p.~1498, paragraph introducing the equations \\(f\_1,\\ldots,f\_t\\), after the first display of discrepancies. Compare Example 2.12, p.~1477.

*Version*  
Pure and Applied Mathematics Quarterly 16 (2020), no.~5, pp.~1465--1532, journal version

**Reading or claim**

~~~~text
At \(y=c_Y(v)\) for \(v\in\mathrm{QM}(Y,D)\), the proof uses the monomials in the local parameters \(f_1,\ldots,f_s\) with exponents below \(Q=p^e\) as a free basis of \(\mathcal O_{Y,y}\) over its \(Q\)-th powers.
~~~~

**Correction or proposal**

~~~~text
The parameter list suffices with perfect residue field. In general append lifts of a residue \(p\)-basis and use the full monomial box of side \(Q\). Modulo the \(Q\)-th powers of parameters the residue monomials and parameter monomials span by successive orders, so Nakayama gives generation. The polynomial associated graded ring gives independence by exponent classes and residue independence. Complementary monomials extract all coefficients from the full top projection. This restores the generator calculation, with the same weights since residue lifts are units. Lemma 4.4 retains its equality with compatible generators as in CA12.
~~~~

**Evidence**

~~~~text
Even over algebraically closed \(k\), take \(X=Y=\mathbb A_k^2,\ \Delta=0,\ D=(x=0)\), the identity and \(v=\operatorname{ord}_D\). Use the standard volume form. At the generic point of \(D\), \(R=k[x,y]_{(x)}\) has parameter \(x\). Reducing a proposed \(R^Q\)-linear expansion of \(y\) in powers of \(x\) modulo \(x\) would put \(y\) in \(k(y^Q)\), impossible since its order at zero is one.
~~~~

**Scope**  
Used in the resolution argument · cor:c6-local-discrepancy

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · CA4

## RES-CA12

**Documented** · gap in a proof

Lemma 4.4, p.~1498, second paragraph of proof, sentence preceding the display comparing the two local generators and sentence following it. Compare \\S2.6, pp.~1478--1479.

*Version*  
Pure and Applied Mathematics Quarterly 16 (2020), no.~5, pp.~1465--1532, journal version

**Reading or claim**

~~~~text
The proof asserts that the chosen local inverse Frobenius maps \(\psi_\Delta,\psi_{\Delta_Y}\) must agree on a dense isomorphism open, infers a unit comparison at \(y\), and then uses equality of the maps.
~~~~

**Correction or proposal**

~~~~text
Use one rational top form \(\omega=w\,dt_1\wedge\cdots\wedge dt_n\) and one local equation \(d\) of \((Q-1)(K_X+\Delta)\). In these coordinates take the top projection twisted by \(d w^{1-Q}\). The change of basis formula gives the same field map in either frame. On \(Y\) the multiplier has divisor \((Q-1)\Delta_Y\), by the pullback formula and the same top form. This makes it a local generator up to a unit at the required centre. Unit twists have cost zero. The equality in Lemma 4.4 follows with the residue basis in CA4.
~~~~

**Evidence**

~~~~text
Local generators are defined only up to units. Even for the identity model with \(\Delta=0\), a generator and its right multiple by \(c\in k^\times\setminus\{1\}\) define the same divisor but distinct field maps. Indeed their difference is a nonzero map composed with multiplication by \(c-1\). Moreover a unit on a dense open may vanish at a missing centre, as \(t\) does on the affine line at zero. Equality of rational maps would suffice, but must first be arranged.
~~~~

**Scope**  
Used in the resolution argument · cor:c6-local-discrepancy

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · CA12

## RES-CA3

**Documented** · gap in a proof

Proposition 3.11(1), pp.~1489--1490, definitions of \\(g\_m,u\_m\\) at the foot of p.~1489 and first display on p.~1490.

*Version*  
Pure and Applied Mathematics Quarterly 16 (2020), no.~5, pp.~1465--1532, journal version

**Reading or claim**

~~~~text
For \(R=\mathcal O_{X,x}\), uniformly compatible home \(\mathfrak p\), \(u=\psi^n(f)\in R\setminus\mathfrak p\), \(Q=p^{ne}\) and \(S_m=(Q^m-1)/(Q-1)\), the proof takes \(g_m=(u^{-Q}f)^{S_m}\), \(u_m=u^{QS_m}\) and claims \(\psi^{nm}(u_mg_m)=u\).
~~~~

**Correction or proposal**

~~~~text
In \(R/\mathfrak p\) take \(f_m=u^{2Q^m}g_m\), which is regular since \(QS_m\le2Q^m\). The normalized input \(u^{-Q}f\) maps to one under \(\psi^n\), hence \(g_m\) maps to one under its \(m\)-th iterate by \(S_m=1+QS_{m-1}\). Thus \(f_m\) maps to \(u^2\ne0\). Its numerator after subtracting \(Q^m\zeta(u^2)\) is \(S_m(\zeta(f)-Q\zeta(u))\). Lift to \(R\) using compatibility. This proves repetition and both limit supremum assertions.
~~~~

**Evidence**

~~~~text
Let \(R=\mathbf F_2[t]_{(t)}\), \(\mathfrak p=(0)\), \(\zeta=\operatorname{ord}_t\), and take the Cartier algebra generated by \(\psi(a^2+tb^2)=a\). The zero prime is compatible. For \(n=e=1,\ f=t^2,\ m=2\), one gets \(u=t,\ g_m=1,\ u_mg_m=t^6\). But \(\psi(t^6)=t^3\) and \(\psi(t^3)=0\).
~~~~

**Scope**  
Used in the resolution argument · cor:c6-frobenius

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · CA3

## RES-CA1

**Documented** · misprint

Proposition 3.3, proof, observation (3) on p.~1485 and the bijection at the top of p.~1486. Definition 3.2, equation (3), p.~1484.

*Version*  
Pure and Applied Mathematics Quarterly 16 (2020), no.~5, pp.~1465--1532, journal version

**Reading or claim**

~~~~text
For a nonzero \(p^{-e}\)-linear map \(\psi\) on \(L\), \(A(v;\psi)<\infty\), \(Q=p^e\), \(f\in L^\times\) and \(f_n=f^{(Q^n-1)/(Q-1)}\), the proof writes \(E(h,\psi^n,v)=E(f_n^{-1}h,\psi^n,v)+v(f)/(Q-1)\).
~~~~

**Correction or proposal**

~~~~text
Use \(E(f_n^{-1}h,(\psi\cdot f)^n,v)\) on the right. Indeed \((\psi\cdot f)^n=\psi^n\cdot f_n\), so the two outputs agree. Subtracting input valuations gives precisely the correction. The bijection from arguments for \(\psi^n\) to those for the twisted iterate divides by \(f_n\), with multiplication in the opposite direction. The stated twist formula follows.
~~~~

**Evidence**

~~~~text
On \(L=\mathbf F_2(t)\) with \(v=\operatorname{ord}_t\), take \(\psi(a^2+tb^2)=a\), \(f=t^2,\ h=1,\ n=1\). For every iterate the coefficient of residue class zero survives under projection and distinct classes cannot cancel, so \(A(v;\psi)=0\), attained at \(1\). But \(\psi(t^{-2})=t^{-1}\). Thus both printed \(E\)-values equal zero while the added term is \(2\).
~~~~

**Scope**  
Used in the resolution argument · cor:c6-frobenius

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · CA1

## RES-CA5

**Documented** · misprint

Proposition 3.4, p.~1486, proof, application of Proposition 3.3 to \\(\\phi=\\psi^n\\cdot f\\).

*Version*  
Pure and Applied Mathematics Quarterly 16 (2020), no.~5, pp.~1465--1532, journal version

**Reading or claim**

~~~~text
When \(\mathcal D_x\) is generated by \(\psi\) of degree \(e\), the proof writes \(A(v;\phi)=A(v;\psi)+(1-p^e)^{-1}v(f)\) for the regular right multiple \(\phi=\psi^n\cdot f\) in degree \(ne\).
~~~~

**Correction or proposal**

~~~~text
The denominator is \(1-p^{ne}\), the degree of the iterate determining the exponent. To see \(A(v;\psi^n)=A(v;\psi)\), repeat any normalized input for \(\psi^j\) with power \((p^{jne}-1)/(p^{je}-1)\), obtaining the same value at a multiple of \(n\). The reverse inequality is inclusion of the tests. The corrected twist term is nonpositive for regular \(f\ne0\), so the conclusion of Proposition 3.4 stands.
~~~~

**Evidence**

~~~~text
Take \(L=\mathbf F_2(t),\ v=\operatorname{ord}_t,\ \psi(a^2+tb^2)=a,\ n=2,\ f=t\). Here \(A(v;\psi)=0\) by CA1. The input \(t^{-1}\) maps to one under \(\psi^2\cdot t\), giving normalized value \(-1/3\), already greater than the printed answer \(-1\).
~~~~

**Scope**  
Used in the resolution argument · cor:c6-frobenius

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · CA5

## RES-CA2

**Documented** · gap in a proof

Proposition 3.8, p.~1488, last sentence of its proof. Compare Example 2.12, p.~1477, and Proposition 3.9, p.~1488.

*Version*  
Pure and Applied Mathematics Quarterly 16 (2020), no.~5, pp.~1465--1532, journal version

**Reading or claim**

~~~~text
For a regular \(F\)-finite local ring, regular parameters \(x_1,\ldots,x_n\) and the projection \(\Phi\) splitting \((x_1\cdots x_n)^{p-1}\), the proof claims that \(\Phi(f)=1\) forces \(\operatorname{ord}_{x_i}(f)=p-1\) for every \(i\).
~~~~

**Correction or proposal**

~~~~text
For a monomial valuation \(v\) and \(Q=p^e\), use \(v(f)\le Qv(\Phi^e(f))+(Q-1)\sum_i v(x_i)\). Group the series in the completion by exponent classes modulo \(Q\) and by a basis of \(k\) over \(k^Q\). Distinct exponent classes cannot cancel, and at fixed exponent residue independence prevents cancellation. This bounds the value by that of the projected summand. Clear a \(Q\)-th power denominator for fractions. Equality on the top monomial gives \(A(v;\mathcal C^R)=\sum_i v(x_i)\), since regular right multipliers cannot increase the supremum. Proposition 3.9 follows by twisting.
~~~~

**Evidence**

~~~~text
In \(k[[x_1,\ldots,x_n]]\) with \(k\) perfect of characteristic \(p\) and \(n>0\), take \(f=1+(x_1\cdots x_n)^{p-1}\). The constant projects to zero, the second summand to one. Since \(f\) is a unit, every indicated order is zero.
~~~~

**Scope**  
Used in the resolution argument · cor:c6-local-discrepancy

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · CA2

## RES-CA8

**Documented** · gap in a proof

Theorem 4.7, last display on p.~1501 and first inequality argument on p.~1502, after (8).

*Version*  
Pure and Applied Mathematics Quarterly 16 (2020), no.~5, pp.~1465--1532, journal version

**Reading or claim**

~~~~text
The proof chooses \(n\ge1\) and \(f\in R\) with \(A(v;\psi)-\varepsilon<E(f,\psi^n,v)\) for each \(\varepsilon>0\), without a finiteness restriction.
~~~~

**Correction or proposal**

~~~~text
For each input with nonzero image use the stipulated log resolutions to include the zeros and poles of both the input and its image in a dominating boundary as in CA6. Their values are preserved by retraction since they are locally monomials times units. Thus each normalized value is bounded by the model supremum, using the local generator comparison. Take the supremum last. This covers infinity and retains the equality under the stated geometric assumptions and corrected support convention.
~~~~

**Evidence**

~~~~text
The choice is impossible at \(+\infty\). On \(\mathbb A^2_k\), \(k=\overline{\mathbf F}_p\), take \(\Delta=0\) and embed \(k(x,y)\) in \(k((t))\) by \(x=t,\ y=b(t)\) with \(b\in tk[[t]]\) transcendental over \(k(t)\). Such a series exists by countability of the algebraic elements and uncountability of the series. Restrict \(\operatorname{ord}_t\) to obtain \(v\) centred at the origin. For truncations \(b_N\), the degree-one top projection \(\psi\) sends \(x^{p-1}(y-b_N(x))^{p-1}\) to one, since only the term of degree \(p-1\) in \(y\) contributes. The normalized values are \(1+\operatorname{ord}_t(b-b_N)\to+\infty\). Each individual value is finite or \(-\infty\).
~~~~

**Scope**  
Used in the resolution argument · cor:c6-local-discrepancy

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · CA8

## RES-CA7

**Documented** · misprint

Theorem 4.7, p.~1502, display immediately following the invocation of Proposition 3.9 and final comparison of numerators.

*Version*  
Pure and Applied Mathematics Quarterly 16 (2020), no.~5, pp.~1465--1532, journal version

**Reading or claim**

~~~~text
For \(w=r_{(Y,D)}(v)\), \(Q=p^e\), \(h\) a unit times \(\prod_i f_i^{c_i}\), the proof equates \(w(D)-w(h)/(Q-1)\) with \((v(D)-v(h))/(Q-1)\) and with \(\sum_i v(D_i)(Q-1-c_i)\).
~~~~

**Correction or proposal**

~~~~text
Use \((Q-1)A(w;\psi)=(Q-1)v(D)-v(h)=\sum_i v(D_i)(Q-1-c_i)\). At the original centre divide the full top monomial in the parameters and residue lifts by the entire multiplier \(h\), including its unit, before projecting. The image is then one and the normalized value is \(A(w;\psi)+\sum_jv(g_j)\) for the additional parameters \(g_j\). This proves the required inequality with the same conclusion.
~~~~

**Evidence**

~~~~text
Take a smooth affine line in characteristic three, \(\Delta=0,\ K_X=0,\ D=[0],\ v=w=\operatorname{ord}_0,\ Q=3,\ h=1\). The three quantities are \(1,\ 1/2,\ 2\), respectively. The retraction preserves both \(v(D)\) and \(v(h)\).
~~~~

**Scope**  
Used in the resolution argument · cor:c6-local-discrepancy

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · CA7
