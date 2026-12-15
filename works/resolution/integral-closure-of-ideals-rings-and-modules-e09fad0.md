# Integral Closure of Ideals, Rings, and Modules

Irena Swanson and Craig Huneke

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

22 documented

## RES-SW10

**Documented** · missing hypothesis

Discussion~10.1.3, p.~196, opening argument

*Version*  
Author-hosted online text, PDF dated 5 July 2024

**Reading or claim**

~~~~text
For a nonzero ideal of a domain, extension to a Noetherian valuation overring is treated as primary for the maximal ideal.
~~~~

**Correction or proposal**

~~~~text
Require \(0\ne IV\subseteq\mathfrak m_V\). A unit extension contributes no test and can be removed from a candidate family. This is harmless for irredundant tests.
~~~~

**Evidence**

~~~~text
For \(R=k[t]\), \(I=(t-1)\), \(V=k[t]_{(t)}\), one has \(IV=V\), which is not primary.
~~~~

**Scope**  
Used in the resolution argument · thm:c3-disc-order

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · SW10

## RES-SW11

**Documented** · missing hypothesis

Example~10.1.2, pp.~195--196

*Version*  
Author-hosted online text, PDF dated 5 July 2024

**Reading or claim**

~~~~text
For a principal ideal \((x)\) in a normal Noetherian domain, the localizations at primes minimal over \((x)\) are presented as the Rees valuation rings.
~~~~

**Correction or proposal**

~~~~text
Use \(x\ne0\). For a proper principal ideal the minimal primes then have height one. For the zero ideal of a nonfield domain choose any one discrete rank-one valuation overring, and handle fields separately.
~~~~

**Evidence**

~~~~text
Take \(R=k[t]\), \(x=0\). The unique minimal prime over zero is zero, with localization \(k(t)\), of rank zero. It gives the correct contraction but violates the rank requirement of Definition~10.1.1.
~~~~

**Scope**  
Used in the resolution argument · thm:c3-disc-order

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · SW11

## RES-SW8

**Documented** · false as stated

Gloss following Definition~10.1.1, p.~195

*Version*  
Author-hosted online text, PDF dated 5 July 2024

**Reading or claim**

~~~~text
For the zero ideal every valuation ring between a domain and its fraction field is said to be a Rees valuation ring.
~~~~

**Correction or proposal**

~~~~text
Qualify the gloss by the rank-one discreteness condition. In a nonfield Noetherian domain such a ring exists by domination at a nonzero maximal ideal.
~~~~

**Evidence**

~~~~text
The fraction field itself is a valuation overring, for example \(k(t)\) over \(k[t]\), of rank zero. The definition requires discrete rank one.
~~~~

**Scope**  
Used in the resolution argument · thm:c3-disc-order

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · SW8

## RES-SH1

**Documented** · misprint

Page~11, second and third paragraphs through (1.4.5), immediately before Proposition~1.4.6. Compare the first paragraph on that page.

*Version*  
Cambridge, London Mathematical Society Lecture Note Series 336 (2006), Purdue online text read 12 December 2026

**Reading or claim**

~~~~text
For an ideal with generators \(m_1,\ldots,m_s\) in \(d\) variables the text asks for coefficients \(c_1,\ldots,c_d\) and, after clearing denominators, writes \(r^i=b m_1^{k_1}\cdots m_d^{k_d}\).
~~~~

**Correction or proposal**

~~~~text
Use \(c_1,\ldots,c_s\) indexed by the generators, and \(r^i=b\prod_{j=1}^s m_j^{k_j}\) with \(\sum_j k_j=i\). Keep \(d\) coordinates in each exponent vector. The power test in the first paragraph and the convex hull statement in Proposition~1.4.6 stand.
~~~~

**Evidence**

~~~~text
The example on the same page lists \(m_1=X^4,m_2=XY^2,m_3=Y^3\). Here \(s=3,d=2\). The element \(r=Y^3\) belongs to the ideal. Yet any convex combination of the first two exponent vectors has first coordinate at least one. Equivalently for \(k_1+k_2=i>0\) the printed product has positive \(X\)-degree whereas \(r^i\) has none.
~~~~

**Scope**  
Used in the resolution argument · thm:c3-adic-mono

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · SH1

## RES-SW6

**Documented** · gap in a proof

Proof of Corollary~6.8.5, pp.~140--141

*Version*  
Author-hosted online text, PDF dated 5 July 2024

**Reading or claim**

~~~~text
The proof of \(\bar I=\bigcap_{n\ge1}\overline{I+\mathfrak m^n}\) chooses a discrete valuation centred at \(\mathfrak m\) witnessing failure.
~~~~

**Correction or proposal**

~~~~text
For fields \(\mathfrak m=0\) gives the identity immediately. Use the cited proof for nonfields.
~~~~

**Evidence**

~~~~text
In a field \(R=k\) take \(I=0\). Then \(\bar I=0\) but there is no discrete valuation ring of rank one between \(k\) and itself. Definition~6.6.1, p.~130, reads rank by dimension. The intersection without tests is \(k\). With candidate \(1\), the indicated choice cannot be made.
~~~~

**Scope**  
Used in the resolution argument · prop:c3-d13-test

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · SW6

## RES-SW7

**Documented** · gap in a proof

Proof of Corollary~6.8.7, p.~141

*Version*  
Author-hosted online text, PDF dated 5 July 2024

**Reading or claim**

~~~~text
In an arbitrary integral domain the proof infers membership in \(\bar J\) from membership in \(JV\) for all discrete rank-one valuation overrings, by Proposition~6.8.2.
~~~~

**Correction or proposal**

~~~~text
Use all valuation overrings. The finite nonzero ideal \(I\) extends to a nonzero principal ideal generated by one of the given generators. Extend the colon bounds and cancel that generator. Then apply the all-valuations criterion to \(J\). The inference fails without this change, while the identity survives.
~~~~

**Evidence**

~~~~text
Take the natural valuation ring in the nested union \(\bigcup_{n\ge1}k((t^{1/n!}))\). Its value group is \(\mathbb Q\). Every proper enlargement inside this field inverts a positive-value element and hence all nonzero elements by the Archimedean property. Thus there are no discrete rank-one tests. Yet \(1\notin\overline{(t)}\) by reduction modulo the maximal ideal.
~~~~

**Scope**  
Used in the resolution argument · prop:c3-d13-test

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · SW7

## RES-SW17

**Documented** · misprint

Proof of Proposition 5.2.1, Cambridge p.~96, online p.~102, line expanding the coefficients of the integral equation

*Version*  
Cambridge, 2006, and author-hosted online version of 5 July 2024. Authors’ errata of 5 July 2024, p.~6, checked for the entries on pp.~95--97

**Reading or claim**

~~~~text
The proof expands each \(a_i\) of an integral equation for a homogeneous element \(s=s_k t^k\) as a polynomial of degree at most \(ki\).
~~~~

**Correction or proposal**

~~~~text
Expand over all degrees, or take the homogeneous part of degree \(kn\) first for an equation of monic degree \(n\). Only degree \(ki\) of \(a_i\) contributes, with coefficient in \(I^{ki}\). Both relative closure formulas stand.
~~~~

**Evidence**

~~~~text
This bound only applies after projection to the relevant degrees. Take a field \(R\), \(I=R\) and \(s=t\). The monic relation \(s^2+t^3s-t^2-t^4=0\) has degrees three and four in its two coefficients, exceeding one and two respectively.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-ordinary-veronese

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · SW17

## RES-SW15

**Documented** · misprint

Proof of Theorem~2.3.2, p.~35, definitions of \\(S^\\prime,R^\\prime\\)

*Version*  
Author-hosted online text, PDF dated 5 July 2024

**Reading or claim**

~~~~text
The auxiliary rings invert \(t_j-t_i\) over the entire displayed range of \(i,j\).
~~~~

**Correction or proposal**

~~~~text
Invert the variables and only differences with \(i<j\). The Vandermonde is then invertible and the common denominator has a unit leading coefficient in any monomial order. Extract that coefficient after clearing denominators. The conclusion on compatible multigradings is unchanged.
~~~~

**Evidence**

~~~~text
Including \(i=j\) inverts zero, so the extension collapses even for the nonzero base field \(\mathbb F_p\). The required coefficient extraction cannot descend a monic equation from this zero ring.
~~~~

**Scope**  
Used in the resolution argument · thm:c7-graded

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · SW15

## RES-SW18

**Documented** · missing hypothesis

Proposition 5.2.4 and proof, Cambridge pp.~96--97, online pp.~102--103. Compare online notation p.~xi, Definition 2.1.4 p.~24, Exercise 2.3(i) p.~42 and Definition 5.1.1 p.~99

*Version*  
Cambridge, 2006, and author-hosted online version of 5 July 2024. Authors’ errata of 5 July 2024, p.~6, checked for the entries on pp.~95--97

**Reading or claim**

~~~~text
For a ring \(R\) and an ideal \(I\), both absolute normalizations in the total rings of fractions are given as homogeneous subrings of \(\bar R[t,t^{-1}]\), with only nonnegative degrees in the ordinary case.
~~~~

**Correction or proposal**

~~~~text
For the application take a domain \(R\) and nonzero ideal \(I\). Both fraction fields are then \(\operatorname{Frac}(R)(t)\). The polynomial algebra over the normalization is normal by Exercise 2.3(i) for domains, as is its Laurent localization. The relative calculation over \(\bar R\) proves the asserted domain formulas. Keep the relative formula of Proposition 5.2.1 when taking closure inside \(R[t]\).
~~~~

**Evidence**

~~~~text
The explicit relative phrase about total rings of fractions allows nonreduced rings. They are formed by inverting all nonzerodivisors. Only the shorter convention for absolute integral closure in Definition 2.1.4 presupposes reducedness. Let \(R=k[x,\epsilon]/(\epsilon^2)\), \(I=(x)\). In either Rees algebra \(1+xt\) is regular by its lowest Laurent term. Thus \(\epsilon/(1+xt)\) lies in its total ring of fractions and is integral, having square zero. Inverting \(x\) and then all regular constant denominators allows comparison inside the total quotient of \((k(x)[\epsilon]/(\epsilon^2))[t,t^{-1}]\). A nonzero Laurent polynomial with extreme degrees \(i\le j\) multiplied by \(1+xt\) has extreme degrees \(i,j+1\). Thus no such polynomial yields the nonzero constant \(\epsilon\), disproving both formulas.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-ordinary-veronese

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · SW18

## RES-SW1

**Documented** · false as stated

Proposition 5.2.5, online p.~103, first equivalence and converse proof. Cambridge p.~97. Errata p.~6, entry for p.~97.

*Version*  
Author-hosted online text, PDF dated 5 July 2024, also the Cambridge 2006 text and the authors' errata PDF dated 5 July 2024

**Reading or claim**

~~~~text
For \(R\) Noetherian, \(I\) an ideal, \(S=R[It]\) and an \(\mathbb N\)-graded overring \(T\), finiteness of \(T\) over \(S\) is said to be equivalent to \(T_n=I^{n-k}T_k\) in coefficient notation for all \(n\ge k\) and some \(k\).
~~~~

**Correction or proposal**

~~~~text
Require \(T_0,\ldots,T_k\) finite over \(R\). Their finite generating lists then work by the recurrence. Conversely homogeneous generators of degrees at most \(k\) give the recurrence because \(S\) is generated in degree one. The special case of relative closure in \(R[t]\) stands, as its coefficient ideals are finite. The erratum changing \(R\) to \(S\) at the start of the forward proof leaves the converse unchanged.
~~~~

**Evidence**

~~~~text
Let \(R=F[x]\) for a field \(F\), \(I=(x)\), \(L=F(x)\) and \(T=R+tL[t]\). Then \(R[xt]\subset T\) are graded domains with common fraction field \(L(t)\), \(T_0=R\) and \(T_n=(xt)^{n-1}T_1\) for all \(n\ge1\), since \(xL=L\). A finite list of homogeneous module generators would make \(T_1=Lt\) finite over \(R\), using only degrees zero and one. Every finite list of coefficients has a common nonzero denominator \(d\) and spans a submodule of \(d^{-1}R\), which misses \(1/(xd)\). Any finite list can first be split into homogeneous parts.
~~~~

**Scope**  
Used in the resolution argument · prop:c6-rees-recurrence

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · SW1

**External comparison**  
[Different issue](https://www.math.purdue.edu/~iswanso/book/errata.pdf#page=6) · At Proposition 5.2.5 the authors correct a ring symbol. The local report concerns finite generation in the initial degrees.

## RES-SW2

**Documented** · gap in a proof

Proposition 5.3.4(1), pp.~105--106, last paragraph of the proof on p.~106, product just after the inclusion. Compare Theorem 4.3.4, p.~65, and Propositions 5.2.1 and 5.2.4, pp.~101--103.

*Version*  
Author-hosted online text, PDF dated 5 July 2024

**Reading or claim**

~~~~text
For \(R\) a complete local Noetherian domain and \(I=(a_1,\ldots,a_r)\), set \(S=R[It]\) and \(T=R[[a_1t,\ldots,a_rt]]\subset R[[t]]\). The proof identifies the normalization \(\overline T\) in its fraction field with \(\prod_{n\ge0}\overline{I^n}t^n\), using closures of ideals in \(R\).
~~~~

**Correction or proposal**

~~~~text
For \(I\ne0\) write \(H\) for the normalization of \(S\). Theorem 4.3.4 applies to the complete local domain \(T\), a quotient of \(R[[Y_1,\ldots,Y_r]]\). Hence \(TH\subseteq\overline T\) is a finite \(T\)-module. By Proposition 5.2.4 it is spanned by homogeneous elements of \(H\subseteq\operatorname{Frac}(R)[t]\). Choose finitely many. In degree \(n\) a generator of degree \(j\le n\) contributes only through \(I^{n-j}t^{n-j}\), so these generate \(H\) over \(S\). The corrected product uses \(\overline{I^n\overline R}\) in \(\overline R\), as proved here. The finite submodule \(H\cap R[t]\) gives the recurrence by SW1. Adjoin \(t^{-1}\) to \(H\) for the extended normalization. For \(I=0\) use \(\overline R\) and \(\overline R[t^{-1}]\) directly. Both conclusions stand, and cases (2) and (3) use separate finiteness arguments.
~~~~

**Evidence**

~~~~text
The inclusion for unbarred \(T\) is correct. Take \(R=F[[u^2,u^3]]\) and \(I=(u^2,u^3)\). This is a complete local Noetherian domain as the image of \(F[[X,Y]]\) under \(X\mapsto u^2,\ Y\mapsto u^3\). Then \(u=u^3/u^2\in\operatorname{Frac}(T)\) satisfies \(Z^2-u^2=0\), but the proposed constant coefficients lie in \(R\), which has no \(u\)-term. Thus the displayed product misses \(u\).
~~~~

**Scope**  
Used in the resolution argument · prop:c6-rees-series

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · SW2

**External comparison**  
[Different issue](https://www.math.purdue.edu/~iswanso/book/errata.pdf#page=6) · The list adds the domain hypothesis to Proposition 5.3.4. The local counterexample already uses a domain and concerns a different proof step.

## RES-FO24

**Documented** · misprint

Proposition~6.6.4(5), p.~131.

*Version*  
Author-hosted online text, PDF dated 5 July 2024

**Reading or claim**

~~~~text
The dimension is the supremum of the numbers of distinct convex subgroups.
~~~~

**Correction or proposal**

~~~~text
Count strict inclusions, equivalently use \(n+1\) distinct subgroups in the test for dimension at least \(n\).
~~~~

**Evidence**

~~~~text
For a DVR there are exactly two such subgroups, \(0\) and \(\mathbb Z\), and dimension one.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-d10-dominate

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · FO24

## RES-FO26

**Documented** · misprint

Proposition~6.6.4(6), proof on p.~132.

*Version*  
Author-hosted online text, PDF dated 5 July 2024

**Reading or claim**

~~~~text
For \(s\notin P_G\) the proof chooses \(g\in G\) with \(v(s)<g\), then refers to \(v(y)\).
~~~~

**Correction or proposal**

~~~~text
Use \(v(s)\le g\) and repeat for \(v(r)\).
~~~~

**Evidence**

~~~~text
For \(G=0\) and \(s=1\) strict inequality fails. The numerator in the proof is \(r\).
~~~~

**Scope**  
Used in the resolution argument · lem:c3-d10-dominate

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · FO26

## RES-SW3

**Documented** · missing hypothesis

Proposition~6.8.2, pp.~139--140

*Version*  
Author-hosted online text, PDF dated 5 July 2024

**Reading or claim**

~~~~text
For an ideal in a Noetherian domain, rank-one discrete tests suffice in the valuative criterion.
~~~~

**Correction or proposal**

~~~~text
Use a separate test on fields, allowing the trivial valuation. For nonfield Noetherian local domains and \(r\notin\bar I\), the ideal \((\mathfrak m,I/r)\) in \(R[I/r]\) is proper by clearing denominators and dividing by a unit. Dominate at a prime containing it by Theorem~6.4.3, p.~127. The prime is nonzero because it contains \(\mathfrak m\ne0\). Localize at a maximal ideal supporting failure first in the nonlocal case. The all-valuations criterion is unaffected.
~~~~

**Evidence**

~~~~text
In a field \(R=k\) take \(I=0\). Then \(\bar I=0\) but there is no discrete valuation ring of rank one between \(k\) and itself. Definition~6.6.1, p.~130, reads rank by dimension. The intersection without tests is \(k\).
~~~~

**Scope**  
Used in the resolution argument · prop:c3-d13-test

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · SW3

## RES-SW5

**Documented** · missing hypothesis

Proposition~6.8.4, p.~140

*Version*  
Author-hosted online text, PDF dated 5 July 2024

**Reading or claim**

~~~~text
The closure in a Noetherian domain is the intersection of contractions from rank-one discrete valuations centred on maximal ideals.
~~~~

**Correction or proposal**

~~~~text
Use a separate test on fields, allowing the trivial valuation. For nonfield Noetherian local domains and \(r\notin\bar I\), the ideal \((\mathfrak m,I/r)\) in \(R[I/r]\) is proper by clearing denominators and dividing by a unit. Dominate at a prime containing it by Theorem~6.4.3, p.~127. The prime is nonzero because it contains \(\mathfrak m\ne0\). For nonlocal domains first localize at a maximal ideal witnessing failure. The present chapter expressly uses the nonfield hypothesis.
~~~~

**Evidence**

~~~~text
In a field \(R=k\) take \(I=0\). Then \(\bar I=0\) but there is no discrete valuation ring of rank one between \(k\) and itself. Definition~6.6.1, p.~130, reads rank by dimension. The intersection without tests is \(k\).
~~~~

**Scope**  
Used in the resolution argument · prop:c3-d13-test

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · SW5

## RES-SW9

**Documented** · false as stated

Theorem~10.2.2(1), p.~200, and reduction in its proof

*Version*  
Author-hosted online text, PDF dated 5 July 2024

**Reading or claim**

~~~~text
Every ideal of a Noetherian ring admits a set of Rees valuations.
~~~~

**Correction or proposal**

~~~~text
Allow a trivial test on each field component or handle such components separately. In the domain construction with fractions take a nonzero ideal and omit zero generators. All boundary applications here contain a nonzero boundary power.
~~~~

**Evidence**

~~~~text
In a field \(R=k\) take \(I=0\). Then \(\bar I=0\) but there is no discrete valuation ring of rank one between \(k\) and itself. Definition~6.6.1, p.~130, reads rank by dimension. The intersection without tests is \(k\). Even the first power cannot have the prescribed intersection. The construction using \(R[I/a_i]\) cannot use a zero denominator.
~~~~

**Scope**  
Used in the resolution argument · thm:c3-disc-order

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · SW9

## RES-SW16

**Documented** · missing hypothesis

Theorem~10.2.2(2), p.~200, compared with the nonuniqueness noted after Definition~10.1.1, p.~195

*Version*  
Author-hosted online text, PDF dated 5 July 2024

**Reading or claim**

~~~~text
The family \(RV(I)\) is contained in the union of the component families \(RV(I(R/P))\) over minimal primes.
~~~~

**Correction or proposal**

~~~~text
Use compatible choices. Given component test families take their union and remove redundant tests by finiteness. Conversely a fixed irredundant family restricts to a test family on each component. If a candidate on that component passed its tests but failed integral closure, lift it and raise to a large power, multiplying once by an element vanishing on all other components and nonzero on that one. A witnessing valuation still gives failure, contradicting the full family. Irredundancy descends by the component criterion. Apply this where the required valuation families exist.
~~~~

**Evidence**

~~~~text
Let \(R=k[x]\times k[y]\) and \(I=(x)\times0\). Testing at \(x\) on the first component and at \(y\) on the second recovers \((x^n)\times0\) for each \(n\ge1\), irredundantly. Yet the zero ideal on the second component can instead use the valuation at \(y-1\). With that choice the displayed inclusion fails.
~~~~

**Scope**  
Used in the resolution argument · thm:c3-disc-order

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · SW16

## RES-SW12

**Documented** · missing hypothesis

Theorem~10.2.2(3), p.~200, and first construction in its proof

*Version*  
Author-hosted online text, PDF dated 5 July 2024

**Reading or claim**

~~~~text
For a generating list \(I=(a_1,\ldots,a_d)\) in a domain the formula forms \(S_i=R[I/a_i]\) for every index.
~~~~

**Correction or proposal**

~~~~text
First handle \(I=0\) separately. For \(I\ne0\) discard all zero generators before forming fractions. Their projective generator opens are empty.
~~~~

**Evidence**

~~~~text
Take \(R=k[t]\), \(I=(0,t)\). The first chart calls for \(t/0\) in \(k(t)\). Assuming only that \(I\ne0\), as at the start of the proof, still leaves this case.
~~~~

**Scope**  
Used in the resolution argument · thm:c3-disc-order

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · SW12

## RES-SW13

**Documented** · gap in a proof

Theorem~10.2.2, irredundancy proof on p.~201 after choosing \\(r=s/a\_1^m\\). Compare Lemma~10.2.1, p.~200, and the authors’ errata p.~8 for original p.~193.

*Version*  
Author-hosted online text, PDF dated 5 July 2024

**Reading or claim**

~~~~text
Any valuation ring containing \(\overline{S_1}\) is said to belong to \(T_1\) by Lemma~10.2.1.
~~~~

**Correction or proposal**

~~~~text
Restrict to \(V\in T=\bigcup_iT_i\), the only family needed. If it contains \(\overline{S_1}\), then \(a_1V=IV\). The hypothesis on its origin from another chart is now automatic, so Lemma~10.2.1 applies.
~~~~

**Evidence**

~~~~text
For \(I=(t)\) in \(k[t]\), the ring \(k[t]_{(t-1)}\) contains \(\overline{S_1}=k[t]\) but is not the localization at \((t)\). The erratum calls for using Lemma~10.2.1. The author text invokes it, but the lemma requires membership in the list coming from a chart.
~~~~

**Scope**  
Used in the resolution argument · thm:c3-disc-order

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · SW13

**External comparison**  
[Same passage](https://www.math.purdue.edu/~iswanso/book/errata.pdf#page=8) · Both accounts flag the case of valuation rings containing the first chart. The published list directs the reader to Lemma 10.2.1.

## RES-SW14

**Documented** · gap in a proof

Theorem~10.2.2, p.~201, irredundancy display for \\(V\\) not containing \\(\\overline{S\_1}\\)

*Version*  
Author-hosted online text, PDF dated 5 July 2024

**Reading or claim**

~~~~text
From \(a_1^n V\subseteq I^{n+1}V\) for large \(n\), the argument infers \(s^n V\subseteq I^{mn+1}V\) for \(s=r a_1^m\).
~~~~

**Correction or proposal**

~~~~text
After choosing a representation replace \((s,m)\) by \((a_1s,m+1)\). The new numerator has value strictly above the new exponent times \(v(I)\) for all the omitted rings since \(v(s)\ge m v(I)\) and \(v(a_1)>v(I)\). On the first chart the old equality and strict inequalities persist. A common large power now works by finiteness. The theorem for nonzero generators survives.
~~~~

**Evidence**

~~~~text
In \(R=k[x,y]\) take \(I=(x^2,xy,y^3)\). For \(a_1=x^2\), the first chart \(k[x,y/x]\) is normal and \(T_1=\{V_0\}\) at \((x)\). Take \(r=y/x\), a unit at \(V_0\), with \(s=xy,\ m=1\). The third chart is \(k[y,x/y^2]\), normal. Its valuation at \((y)\) has \(v(x)=2,v(y)=1\), so \(v(r)=-1\) and \(v(s)=v(I)=3\). The claimed bound fails for every positive \(n\).
~~~~

**Scope**  
Used in the resolution argument · thm:c3-disc-order

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · SW14

## RES-FO31

**Documented** · misprint

Theorem~6.6.7(2), p.~135, first paragraph. Compare errata p.~7, entry for original p.~127.

*Version*  
Author-hosted online text, PDF dated 5 July 2024

**Reading or claim**

~~~~text
The proof initially aims for \(\mathbb Z^n\) before reducing the residue transcendence degree, with \(n=\dim R\).
~~~~

**Correction or proposal**

~~~~text
Keep the exponent \(r=\operatorname{rat.rk}v\) until after the reduction.
~~~~

**Evidence**

~~~~text
The plane order valuation has group \(\mathbb Z\), dimension two and residue transcendence degree one. The corrected theorem statement on p.~133 already uses rational rank.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-d10-dominate

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · FO31

## RES-SW4

**Documented** · missing hypothesis

Theorem~6.8.3(3), p.~140

*Version*  
Author-hosted online text, PDF dated 5 July 2024

**Reading or claim**

~~~~text
One may test on the minimal components by rank-one discrete valuations in the Noetherian case.
~~~~

**Correction or proposal**

~~~~text
Check each field component directly. If the ideal has zero image there the candidate must vanish there. Use the nonfield criterion on the remaining components. The comparison with all valuations is unaffected.
~~~~

**Evidence**

~~~~text
Take \(R=k\times k[x]\), \(I=0\), \(r=(1,0)\). All tests on \(k[x]\) see zero and those on \(k\) are vacuous. Yet \(r\) is a nonzero idempotent, hence not integral over zero.
~~~~

**Scope**  
Used in the resolution argument · prop:c3-d13-test

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · SW4
