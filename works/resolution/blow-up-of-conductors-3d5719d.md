# Blow up of conductors

Corina Birghila and Mathias Schulze

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

16 documented

## RES-CAN10

**Documented** · missing hypothesis

Corollary~7.8, p.~10, proof.

*Version*  
arXiv:1608.04525v3, 5 December 2018

**Reading or claim**

~~~~text
The proof invokes invertibility of any fractional ideal on the normalization of the reduced curve.
~~~~

**Correction or proposal**

~~~~text
Use a nonzero rank-one fractional ideal. The conductor here has rank one by finite birationality, and at every point of the normalization a rank-one fractional ideal over the field or discrete valuation ring is invertible. The corollary follows.
~~~~

**Evidence**

~~~~text
Under the rank convention the zero fractional ideal is not invertible, even over a discrete valuation ring.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-canonical-finite

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · CAN10

## RES-CAN15

**Documented** · misprint

Corollary~7.8, p.~10, start of proof.

*Version*  
arXiv:1608.04525v3, 5 December 2018

**Reading or claim**

~~~~text
The text prints \(\mathcal O_{\widetilde X}\) followed immediately by the words \emph{a sheaf}.
~~~~

**Correction or proposal**

~~~~text
Use \(\mathcal O_{\widetilde X}\) \emph{is a sheaf}. No change to the mathematical assertion.
~~~~

**Evidence**

~~~~text
The words naming the sheaf form a predicate. The sentence needs a linking verb.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-canonical-finite

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · CAN15

## RES-CAN13

**Documented** · misprint

Definition~4.1(ii), p.~6.

*Version*  
arXiv:1608.04525v3, 5 December 2018

**Reading or claim**

~~~~text
The text prints \emph{a bifractional}.
~~~~

**Correction or proposal**

~~~~text
Use \emph{a bifractional morphism}. No change to the mathematical assertion.
~~~~

**Evidence**

~~~~text
The adjective bifractional modifies the morphism in Definition~4.1(ii). The noun is missing.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-canonical-finite

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · CAN13

## RES-CAN6

**Documented** · missing hypothesis

Definition~7.1(a), p.~9, last sentence.

*Version*  
arXiv:1608.04525v3, 5 December 2018

**Reading or claim**

~~~~text
For a finite morphism \(f:Y\to X\), \(\mathcal H om_{\mathcal O_X}(f_*\mathcal O_Y,\mathcal O_X)\) is called an ideal of \(\mathcal O_X\).
~~~~

**Correction or proposal**

~~~~text
For the finite birational inclusions of reduced rings used here, \(A\subseteq B\subseteq Q(A)\). Every \(A\)-linear map \(B\to A\) is multiplication by its value at \(1\), by clearing regular denominators. The Hom is then the ordinary conductor ideal.
~~~~

**Evidence**

~~~~text
For the fold map of two copies of \(\operatorname{Spec}k\) onto \(\operatorname{Spec}k\) the Hom is two-dimensional over \(k\), hence cannot be an ideal of \(k\).
~~~~

**Scope**  
Used in the resolution argument · lem:c3-canonical-finite

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · CAN6

## RES-CAN7

**Documented** · false as stated

Lemma~2.1, p.~2, first implication.

*Version*  
arXiv:1608.04525v3, 5 December 2018

**Reading or claim**

~~~~text
From \(\mathfrak p A_{\mathfrak p}=\operatorname{Ann}_{A_{\mathfrak p}}(g/1)\) the proof asserts \(g\in\mathfrak p\).
~~~~

**Correction or proposal**

~~~~text
Delete that assertion. Each generator of \(\mathfrak p\) kills \(g\) after multiplication by a denominator outside \(\mathfrak p\). The product of the denominators gives the required element with annihilator \(\mathfrak p\), as in the rest of the proof.
~~~~

**Evidence**

~~~~text
For a field, \(\mathfrak p=0\) and \(g=1\) satisfy the antecedent but \(1\notin\mathfrak p\).
~~~~

**Scope**  
Used in the resolution argument · lem:c3-canonical-finite

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · CAN7

## RES-CAN1

**Documented** · false as stated

Lemma~2.6(a),(c), pp.~4--5, (2.8) and (2.13).

*Version*  
arXiv:1608.04525v3, 5 December 2018

**Reading or claim**

~~~~text
For a coherent \(\mathcal M\) the rational tensor product is asserted to equal \(i_*i^{-1}\mathcal M\), with stalks computed by an inverse limit over associated points.
~~~~

**Correction or proposal**

~~~~text
Assume there are no embedded associated points. On each affine open the total quotient ring is then a finite product of the local rings at the minimal primes. Tensoring with a finite product commutes with the product, and restriction retains the factors of the remaining generics. This proves the stated identities in particular for reduced schemes.
~~~~

**Evidence**

~~~~text
Let \(A=k[x,y,z,w]/(x^2,xy,xzw)\), \(M=A/(y)\). Its ring has associated primes \(r=(x), p=(x,y,z), q=(x,y,w)\). Indeed \((x)\simeq k[z,w]/(zw)\) as module with \(x,y\) acting as zero, and \(A/(x)\) is a domain. At the origin the limit is \(M_p\times M_q\), since \(M_r=0\). The pair \((1,0)\) cannot come from the rational tensor product. The two images of any such fraction agree in \(M_{(x,y)}\ne0\). The finite diagram has two incomparable branches. The cited limit argument does not allow this tensor product to commute with its equalizer.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-canonical-finite

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · CAN1

## RES-CAN2

**Documented** · false as stated

Lemma~2.6(b), p.~4, (2.9).

*Version*  
arXiv:1608.04525v3, 5 December 2018

**Reading or claim**

~~~~text
On an affine open, sections of the rational tensor product are identified with the tensor product on sections.
~~~~

**Correction or proposal**

~~~~text
With no embedded points and \(M=\Gamma(U,\mathcal M)\) use the finite product of generic localizations on \(U\).
~~~~

**Evidence**

~~~~text
Use \(A,M,p,q\) from CAN1 and take \(X=U=\operatorname{Spec}A[1/(z+w)]\). The sections \(1\) on \(D(w)\cap U\) and \(0\) on \(D(z)\cap U\) of \(\widetilde M\otimes\mathcal Q_X\) agree on \(D(zw)\cap U\), because \(x=0\) there and \(y\) becomes invertible in the total quotient ring. They glue. The resulting germs at \(p,q\) are \(1,0\), impossible for a global fraction as in CAN1.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-canonical-finite

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · CAN2

## RES-CAN3

**Documented** · misprint

Lemma~2.6(b), p.~4, notation for (2.9).

*Version*  
arXiv:1608.04525v3, 5 December 2018

**Reading or claim**

~~~~text
For \(U=\operatorname{Spec}A\subset X\), the text sets \(M=\Gamma(X,\mathcal M)\) in the right side of (2.9).
~~~~

**Correction or proposal**

~~~~text
Take \(M=\Gamma(U,\mathcal M)\) and apply the restriction in CAN2.
~~~~

**Evidence**

~~~~text
On \(X=\mathbf P^1_k\), \(U=\mathbf A^1_k\), \(\mathcal M=\mathcal O(-1)\), global sections vanish but the rational sections on \(U\) form a copy of \(k(t)\).
~~~~

**Scope**  
Used in the resolution argument · lem:c3-canonical-finite

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · CAN3

## RES-CAN8

**Documented** · gap in a proof

Lemma~3.3(d), pp.~5--6, implication (d2) to (d3).

*Version*  
arXiv:1608.04525v3, 5 December 2018

**Reading or claim**

~~~~text
The proof invokes Lemma~2.6(a) to compute a rational tensor product.
~~~~

**Correction or proposal**

~~~~text
On an affine open set \(A\), localize the inclusion \(M\subseteq Q(A)^r\) at the associated primes. It is an equality there by the free rank condition. Each maximal ideal of \(Q(A)\) comes from an associated prime by finite prime avoidance. Thus \(M\otimes_A Q(A)=Q(A)^r\). The equality on all affine opens proves the sheaf assertion by sheafification, independently of CAN1.
~~~~

**Evidence**

~~~~text
CAN1 prevents applying this argument indiscriminately to coherent modules. In this use the module embeds in \(\mathcal Q_X^r\), and the rank hypothesis gives more information.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-canonical-finite

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · CAN8

## RES-CAN4

**Documented** · missing hypothesis

Lemma~7.3, p.~9, read with Definition~3.1 on p.~5, Definition~4.1(i) and Remark~4.3(b) on p.~6.

*Version*  
arXiv:1608.04525v3, 5 December 2018

**Reading or claim**

~~~~text
The formula \(\operatorname{Hom}_A(J,I)\simeq I:_{Q(A)}J\) divides by a regular member of \(J\).
~~~~

**Correction or proposal**

~~~~text
Explicitly require \(J\) to have rank one, or read the ring term fractional ideal in that restricted sense. For regular \(a\in J\cap A\) and \(\varphi:J\to I\), clear a regular denominator \(d\) of \(b\in J\). Then \(da\varphi(b)=db\varphi(a)\), so \(\varphi\) is multiplication by \(\varphi(a)/a\).
~~~~

**Evidence**

~~~~text
The rank condition by itself permits rank zero. Using the usual colon \(\{u\in Q(A)\mid uJ\subseteq I\}\), take a field \(A=I=k\), \(J=0\). The Hom is zero and the colon is \(k\). There is no regular denominator in \(J\).
~~~~

**Scope**  
Used in the resolution argument · lem:c3-canonical-finite

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · CAN4

## RES-CAN5

**Documented** · missing hypothesis

Lemma~7.4 and the definitions used by Lemma~7.6, pp.~9--10.

*Version*  
arXiv:1608.04525v3, 5 December 2018

**Reading or claim**

~~~~text
The sheaf conductor \(\mathcal C_{\mathcal J/\mathcal I}\) is defined by identifying the Hom and the colon, and the proof assumes the ideals nonzero.
~~~~

**Correction or proposal**

~~~~text
Use rank one for \(\mathcal J\). The case \(\mathcal I=0\) then gives zero in both descriptions. For the application here take \(\mathcal J=\mathcal O_N\) and \(\mathcal I=\nu_*(E^sD)\) generically unit. The equality of blowups in Lemma~7.6 holds by the common positive graded parts.
~~~~

**Evidence**

~~~~text
Apply the identity map of \(\operatorname{Spec} k\) with \(\mathcal J=0\), \(\mathcal I=\mathcal O_X\). This is finite bifractional. Under Definition~4.1(i) the zero sheaf has rank zero. The two prescriptions differ by CAN4. For \(\operatorname{Spec}k[t]\) the colon with the same choices gives the noncoherent rational function sheaf.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-canonical-finite

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · CAN5

## RES-CAN11

**Documented** · misprint

Opening conventions of Section~2, p.~2.

*Version*  
arXiv:1608.04525v3, 5 December 2018

**Reading or claim**

~~~~text
The text prints \emph{refered}.
~~~~

**Correction or proposal**

~~~~text
Use \emph{referred}. No change to the mathematical assertion.
~~~~

**Evidence**

~~~~text
The verb is the past participle of refer and takes a double r.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-canonical-finite

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · CAN11

## RES-CAN12

**Documented** · misprint

Order convention after Lemma~2.1, p.~2.

*Version*  
arXiv:1608.04525v3, 5 December 2018

**Reading or claim**

~~~~text
The text prints \emph{into poset}.
~~~~

**Correction or proposal**

~~~~text
Use \emph{into a poset}. No change to the mathematical assertion.
~~~~

**Evidence**

~~~~text
The phrase names a single partially ordered set and needs an indefinite article.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-canonical-finite

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · CAN12

## RES-CAN9

**Documented** · misprint

Proposition~6.4, p.~8, proof after the second display.

*Version*  
arXiv:1608.04525v3, 5 December 2018

**Reading or claim**

~~~~text
The map between the pulled back graded algebra and the powers of the invertible sheaf is called a morphism of graded \(\mathcal O_X\)-algebras.
~~~~

**Correction or proposal**

~~~~text
Read \(\mathcal O_Y\)-algebras. The surjection in degree one defines the map over \(X\).
~~~~

**Evidence**

~~~~text
Both sheaves in this display live on \(Y\) after pullback by \(f:Y\to X\).
~~~~

**Scope**  
Used in the resolution argument · lem:c3-canonical-finite

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · CAN9

## RES-CAN14

**Documented** · misprint

Remark~6.3(a), p.~8.

*Version*  
arXiv:1608.04525v3, 5 December 2018

**Reading or claim**

~~~~text
The text prints \emph{the} immediately before the symbol for the graded algebra in the generation argument.
~~~~

**Correction or proposal**

~~~~text
Use the symbol without the preceding article. No change to the mathematical assertion.
~~~~

**Evidence**

~~~~text
The symbol for the graded algebra is the subject of the clause. Its preceding article is redundant.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-canonical-finite

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · CAN14

## RES-CAN16

**Documented** · false as stated

Theorem~1.5 as stated on p.~2.

*Version*  
arXiv:1608.04525v3, 5 December 2018

**Reading or claim**

~~~~text
The conclusion identifies the blowup \(X^\prime\) along the conductor with \(X\).
~~~~

**Correction or proposal**

~~~~text
The conclusion is \(X^\prime\simeq\widetilde X\). Normal flatness makes the dimensions of the graded pieces of a blowup fibre constant along specialization in the centre. At its generic points the rings have dimension one, so these dimensions are uniformly bounded by the length modulo a regular element in the conductor. Hence the proper blowup is finite. The common-ideal formula makes it finite birational over the normalization, proving the claim. This concerns the restatement in this manuscript.
~~~~

**Evidence**

~~~~text
For \(A=k[t^2,t^3]\) the conductor in \(k[t]\) is \(I=(t^2,t^3)\). Its quotient is \(k\), so all graded pieces are flat over the centre, which has pure codimension one. The two blowup charts are \(k[t]\) and \(k[t,t^{-1}]\), the second an open of the first. The blowup is normal while \(A\) is not.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-canonical-finite

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · CAN16
