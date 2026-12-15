# Alexander Grothendieck, Montpellier manuscript cote72

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented

## T4-IV-SF-C8-319

**Documented** · answered manuscript question or explicit normalization extension

cote72,physical112–113,folios111–112

*Version*  
Original archivePDF with supplied Frenchtranscription

**Reading or claim**

~~~~text
Question about independence of ten products
~~~~

**Correction or proposal**

~~~~text
Exactly five independent relations in the 15-dimensional symmetric square, a ten-dimensional cup-product image and both coefficient inverse composites. The source four-class image has dimension seven. No presentation of all H2 and no generic restriction injectivity are asserted.
~~~~

**Evidence**

~~~~text
\section{Degree-two Kummer products on the ternary parameter surface}
\label{sec:degree-two-kummer-products}

We put
\[
 R=\mathbb Z\!\left[x,y,\frac{1}{2xy(4-x-y)}\right],
 \qquad S=\operatorname{Spec}R,\qquad d=4-x-y,
\]
and identify every tensor power of \(\mu_2\) with the constant sheaf
\(\mathbb F_2\) by its generator \(-1\).  For a unit \(u\), we write
\(\{u\}\) for its Kummer class.  Put
\[
 \varepsilon=\{-1\},\qquad \kappa=\{2\},\qquad
 a=\{x\},\qquad b=\{y\},\qquad c=\{d\}.
\]
The preceding calculation of the units and Picard group gives
\[
 R^\times=\{(-1)^e2^r x^s y^t d^u:
 e\in\{0,1\},\ r,s,t,u\in\mathbb Z\},\qquad
 \operatorname{Pic}(R)=0,
\]
with unique exponents.  Kummer theory therefore identifies
\(H^1(S,\mathbb F_2)\) with the five-dimensional vector space with
ordered basis \((\varepsilon,\kappa,a,b,c)\).
We retain both the exponent map and its inverse from that calculation.

\begin{theorem}
\label{thm:degree-two-kummer-products}
Let
\[
 m:\operatorname{Sym}^2_{\mathbb F_2}H^1(S,\mathbb F_2)
       \longrightarrow H^2(S,\mathbb F_2)
\]
be the cup-product map, and put \(W=\operatorname{im}m\).
Its kernel has the following basis:
\[
 \kappa^2,\quad \varepsilon\kappa,\quad
 a^2+\varepsilon a,\quad b^2+\varepsilon b,\quad
 c^2+\varepsilon c.
\]
The ordered list
\[
 \mathcal B=
 (\varepsilon^2,\varepsilon a,\varepsilon b,\varepsilon c,
       \kappa a,\kappa b,\kappa c,ab,ac,bc)
\]
is a basis of \(W\).  We construct below a linear map
\(\Lambda:H^2(S,\mathbb F_2)\to\mathbb F_2^{10}\) whose restriction
to \(W\) is the inverse of the coordinate map defined by
\(\mathcal B\).

For \(E_0=\langle\varepsilon,a,b,c\rangle\), the restriction
\(\operatorname{Sym}^2E_0\to H^2(S,\mathbb F_2)\) has kernel
\[
 \langle a^2+\varepsilon a,\ b^2+\varepsilon b,\
                         c^2+\varepsilon c\rangle
\]
and image with basis
\[
 \varepsilon^2,\quad \varepsilon a,\quad
 \varepsilon b,\quad \varepsilon c,\quad ab,\quad ac,\quad bc.
\]
In particular, the ten products of these four degree-one generators
have a seven-dimensional span.
\end{theorem}
~~~~

**Scope**  
What still holds: Exactly five independent relations in the 15-dimensional symmetric square, a ten-dimensional cup-product image and both coefficient inverse composites. The source four-class image has dimension seven. No presentation of all H2 and no generic restriction injectivity are asserted.

**Attribution**  
Original images actually viewed; exact equal-characteristic residue and characteristic-class inputs retain their named scopes. Check events recorded: independent re-proof; targeted proof check; used and rechecked in this run; computation or formal certificate. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C8-319

## T4-IV-SF-C8-320

**Documented** · answered manuscript question or explicit normalization extension

cote72,physical113,folio112

*Version*  
Original archivePDF with supplied Frenchtranscription

**Reading or claim**

~~~~text
Universal quadratic classes and terminal primed notation
~~~~

**Correction or proposal**

~~~~text
The explicitly specified symmetric-matrix family over Z[1/2] has the three Kummer generators and nonzero higher w_i outside its degree-one algebra. The detecting iterated residue is one. The manuscript terminal primed normalization is not silently identified.
~~~~

**Evidence**

~~~~text
\section{The universal symmetric form and its higher classes}
\label{sec:universal-symmetric-form}
Let \(n\ge2\), and set
\[
S=\mathbb Z[1/2],\qquad
A_n=S[b_{ij}:1\le i\le j\le n],\qquad
B=(b_{ij}),\quad b_{ji}=b_{ij},\quad
D=\det B,\quad R_n=A_n[1/D].
\]
The universal quadratic form is
\(q(X)=X^{\mathsf T}BX\) on \(E=R_n^n\).
We identify the sheaf \(\mu_2\) and its tensor powers with
\(\mathbb F_2\) by the element \(-1\), by the element chosen above.
For a unit \(u\), write \(\{u\}\) for its Kummer class, and use
\[
\varepsilon=\{-1\},\qquad \kappa=\{2\},\qquad \eta=\{D\}.
\]

\begin{theorem}\label{thm:universal-symmetric-form}
The rings \(A_n\) and \(R_n\) are factorial, \(D\) is prime in \(A_n\),
and
\[
R_n^\times
=\{(-1)^e2^rD^s:
 e\in\{0,1\},\ r,s\in\mathbb Z\},
\]
with unique exponents. Moreover
\(\operatorname{Pic}(R_n)=0\), and the map
\[
\mathbb F_2^3\longrightarrow
H^1(\operatorname{Spec}R_n,\mathbb F_2),\qquad
(e,\bar r,\bar s)\longmapsto
e\varepsilon+\bar r\kappa+\bar s\eta
\]
is an isomorphism with the explicit inverse given below.
For the usual etale Stiefel--Whitney classes,
\[
w_1(q)=\eta.
\]
Every \(w_i(q)\), \(2\le i\le n\), is nonzero and is outside the
graded \(\mathbb F_2\)-subalgebra generated by
\(H^1(\operatorname{Spec}R_n,\mathbb F_2)\).
The proof gives a single explicit diagonal specialization and an
iterated residue detecting each of these classes.
\end{theorem}
~~~~

**Scope**  
What still holds: The explicitly specified symmetric-matrix family over Z\[1/2\] has the three Kummer generators and nonzero higher w\_i outside its degree-one algebra. The detecting iterated residue is one. The manuscript terminal primed normalization is not silently identified.

**Attribution**  
Original images actually viewed; exact equal-characteristic residue and characteristic-class inputs retain their named scopes. Check events recorded: independent re-proof; targeted proof check; used and rechecked in this run. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C8-320

## T4-IV-SF-C8-REDUCED_POLAR

**Documented** · answered manuscript question or explicit normalization extension

cote72,physical49/folio48 andphysical113/folio112

*Version*  
Original archivePDF with supplied Frenchtranscription

**Reading or claim**

~~~~text
Specialized parity rule for the polar determinant
~~~~

**Correction or proposal**

~~~~text
The parity-divided polar determinant is an integral primitive prime polynomial. Exact coefficient/localizationan agent of the run maps and both inverse composites hold; the tridiagonal/enlarged/ternary comparisons were separately checked after the cold main theorem.
~~~~

**Evidence**

~~~~text
\section{The reduced polar determinant and the manuscript specialization}
\label{sec:reduced-polar-determinant}
We use the exact coefficient convention
\[
 q_c(X)=\sum_{i\leq j}c_{ij}X_iX_j,\qquad
 C_n=\mathbb Z[c_{ij}:1\leq i\leq j\leq n],
\]
whose polar matrix is
\[
 P_{ii}=2c_{ii},\qquad P_{ij}=P_{ji}=c_{ij}\quad(i<j).
\]
Put \(e=n\bmod2\) and \(h=\lfloor n/2\rfloor\), so \(n=2h+e\).

\begin{lemma}
\label{lem:reduced-polar-determinant}
For \(n\geq1\), the expression
\[
                         d'_n=2^{-e}\det P
\]
is an integral, primitive, prime polynomial in \(C_n\).
Under the inverse coefficient isomorphisms
\[
 \Phi(c_{ii})=b_{ii},\quad \Phi(c_{ij})=2b_{ij}\ (i<j),
 \qquad
 \Psi(b_{ii})=c_{ii},\quad \Psi(b_{ij})=c_{ij}/2\ (i<j)
\]
over \(\mathbb Z[1/2]\), with \(D=\det B\), it satisfies
\[
                            \Phi(d'_n)=2^{2h}D.
\]
These maps extend to inverse isomorphisms
\[
       C_n[1/(2d'_n)]\ \rightleftarrows\
                  \mathbb Z[1/2][b_{ij}:i\leq j][1/D].
\]
The two Kummer torsors of \(d'_n\) and \(D\) after this ring
comparison are isomorphic by the inverse changes of root
\[
                            z=2^h y,\qquad y=2^{-h}z.
\]
There is no additional sign in these formulas.
\end{lemma}
~~~~

**Scope**  
What still holds: The parity-divided polar determinant is an integral primitive prime polynomial. Exact coefficient/localizationan agent of the run maps and both inverse composites hold; the tridiagonal/enlarged/ternary comparisons were separately checked after the cold main theorem.

**Attribution**  
Original images actually viewed; exact equal-characteristic residue and characteristic-class inputs retain their named scopes. Check events recorded: independent re-proof; targeted proof check; used and rechecked in this run. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C8-REDUCED\_POLAR
