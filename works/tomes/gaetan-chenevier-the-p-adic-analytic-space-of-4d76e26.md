# Gaetan Chenevier, The p-adic analytic space of pseudocharacters of a profinite group and pseudorepresentations over arbitrary rings

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## T4-C7-SF-CHENEVIER-MATRIX-INDICES

**Documented** · Four bounded index/size errors in the 2013 preprint

Printed/PDF pages 34--35 (zero-based PDF 33--34), Theorem 2.22 proof and Corollary 2.23; supplied main.tex lines 1624--1682.

*Version*  
arXiv:0809.0415v2, 18 July 2013; supplied LaTeX agrees at the bounded locators. Published 2014 typesetting not checked for these glyphs.

**Reading or claim**

~~~~text
\subsubsection*{Four matrix indices in Chenevier's 2013 preprint}
\label{chd:sf-matrix-indices}
The following four corrections concern the version
arXiv:0809.0415v2, dated 18 July 2013, of Chenevier's paper
\citep{ChenevierDeterminants2014C7}.  They were verified in the
original images of printed pages~34--35, as well as the supplied
source text.  The version is specified because the published
2014 typesetting was not inspected for these four expressions.

In Theorem~2.22(i), the residual matrix algebra is \(M_d(k)\),
and the proof lifts its \(d^2\) matrix units.  The proof then
prints \(e_1+\cdots+e_s=1\), although \(s=1\) denotes the
number of residual simple factors in this case.  The diagonal
matrix-unit identity at this point is
\[
 e_1+\cdots+e_d=1.
\]
The identity with \(s\) is correct in the subsequent proof of
part~(ii), where the \(e_i\) instead lift the \(s\) central
idempotents of the residual product.  At the end of that second
argument, the corner matrix algebra printed as \(M_{d_i}(A)\)
is \(M_{n_i}(A)\): its determinant dimension and its residual
matrix size have both been defined to be \(n_i\).

Corollary~2.23(ii) prints \(x\in X(G,r)^{\mathrm{irr}}\),
followed by a representation into \(\mathrm{GL}_d(k(x))\).
The parameter in this statement is \(d\), so its point is
\(x\in X(G,d)^{\mathrm{irr}}\).  In the first paragraph of
the corollary's proof, the matrix algebra printed as
\(M_{d^2}(A)\) is \(M_d(A)\).  The accompanying module rank
\(d^2\) is already the correct rank of \(M_d(A)\).

\paragraph{The exact matrix map and its inverse.}
We verify the local linear algebra used in these corrections.
In the construction in Theorem~2.22(i), write \(E_{ij}\) for
the lifted matrix units, with \(1\le i,j\le d\), and
\(e_i=E_{ii}\).  They satisfy
\[
 E_{ij}E_{kl}=\delta_{jk}E_{il},\qquad
 e_iRe_i=Ae_i,
\]
where the map \(A\to Ae_i\), \(a\mapsto ae_i\), is an
isomorphism of \(A\)-modules.  The sum \(e=\sum_{i=1}^d e_i\)
is idempotent and reduces to the identity of \(M_d(k)\).
Thus \(1-e\) is an idempotent in the radical identified in
the proof.  The element \(e=1-(1-e)\) is invertible, and
\((1-e)e=0\) implies \(1-e=0\).  This proves the corrected
diagonal sum.  For example, in \(M_2(\mathbb Z)\) its first
diagonal unit alone is not the identity: their difference is
the second nonzero diagonal unit.

Define
\[
 \Psi:M_d(A)\longrightarrow R,
       \qquad(a_{ij})\longmapsto\sum_{i,j}a_{ij}E_{ij}.
\]
For \(x\in R\), define \(a_{ij}(x)\) by the unique equality
\[
 E_{1i}xE_{j1}=a_{ij}(x)e_1,
       \qquad \rho(x)=(a_{ij}(x))_{i,j}.
\]
The expression belongs to \(e_1Re_1\), so the coefficient
exists and is unique.  Matrix-unit multiplication gives
\[
 \Psi(\rho(x))
   =\sum_{i,j}E_{i1}(E_{1i}xE_{j1})E_{1j}
   =\Bigl(\sum_i e_i\Bigr)x\Bigl(\sum_j e_j\Bigr)=x.
\]
Conversely,
\(E_{1i}E_{kl}E_{j1}=\delta_{ik}\delta_{lj}e_1\),
so \(\rho\Psi\) is the identity on every matrix unit and
hence on every matrix.  The relation for the \(E_{ij}\)
proves that \(\Psi\) preserves multiplication; the corrected
diagonal sum proves preservation of the identity.  These are
mutually inverse \(A\)-algebra maps.  Applying the same
construction to the \(i\)-th corner in part~(ii), with its
\(n_i\) diagonal units, gives exactly \(M_{n_i}(A)\).

The free basis \(\{E_{ij}:1\le i,j\le d\}\) has \(d^2\)
elements.  The standard matrix basis of \(M_{d^2}(A)\) has
\(d^4\) elements.  Over the nonzero local ring in the source,
reduction to its residue field sends any module isomorphism
to a vector-space isomorphism.  Their dimensions differ for
\(d>1\), which proves that the printed larger matrix algebra
cannot supply the stated rank.  At \(d=1\) the two expressions
coincide.

The matrix description also gives the precise Azumaya map:
\[
 M_d(A)\otimes_A M_d(A)^{\mathrm{op}}
   \longrightarrow\operatorname{End}_A(M_d(A)),
       \qquad a\otimes b\longmapsto(x\mapsto axb).
\]
The tensor \(E_{ij}\otimes E_{kl}\) maps \(E_{uv}\) to
\(\delta_{ju}\delta_{vk}E_{il}\).  Thus its inverse sends
the elementary endomorphism taking \(E_{jk}\) to \(E_{il}\)
and annihilating the other matrix units to
\(E_{ij}\otimes E_{kl}\).  Both composites are identities
on the displayed bases.  Commuting with the diagonal matrix
units forces a central matrix to be diagonal, and commuting
with each \(E_{ij}\) forces all its diagonal entries to
agree.  Its center is therefore the scalar copy of \(A\).
This verifies the matrix size, module rank and local Azumaya
map at the corrected step of the corollary.

Finally, the point parameter agrees with the determinant
dimension by an actual scalar calculation.  For the residual
representation \(G\to\mathrm{GL}_d(k(x))\), the determinant
of \(T I_d\) is \(T^d\).  A point of \(X(G,r)\) represents
a determinant whose value on that scalar is \(T^r\).
These are the same residual determinant only when
\(T^r=T^d\) in the polynomial ring over the nonzero field
\(k(x)\), which forces \(r=d\).  The corrected point in
the corollary is consequently the point of \(X(G,d)\)
already used throughout its proof.

These are bounded source and linear-algebra corrections by
GPT-6 Astra (OpenAI), ChatGPT Pro mode.  The source formulas
were read before the calculations here; no independent
source-unexposed derivation is claimed.  Chenevier's henselian
lifting, determinant identification and deformation theorem
remain the human results cited at their stated scope.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{Four matrix indices in Chenevier's 2013 preprint}
\label{chd:sf-matrix-indices}
The following four corrections concern the version
arXiv:0809.0415v2, dated 18 July 2013, of Chenevier's paper
\citep{ChenevierDeterminants2014C7}.  They were verified in the
original images of printed pages~34--35, as well as the supplied
source text.  The version is specified because the published
2014 typesetting was not inspected for these four expressions.

In Theorem~2.22(i), the residual matrix algebra is \(M_d(k)\),
and the proof lifts its \(d^2\) matrix units.  The proof then
prints \(e_1+\cdots+e_s=1\), although \(s=1\) denotes the
number of residual simple factors in this case.  The diagonal
matrix-unit identity at this point is
\[
 e_1+\cdots+e_d=1.
\]
The identity with \(s\) is correct in the subsequent proof of
part~(ii), where the \(e_i\) instead lift the \(s\) central
idempotents of the residual product.  At the end of that second
argument, the corner matrix algebra printed as \(M_{d_i}(A)\)
is \(M_{n_i}(A)\): its determinant dimension and its residual
matrix size have both been defined to be \(n_i\).

Corollary~2.23(ii) prints \(x\in X(G,r)^{\mathrm{irr}}\),
followed by a representation into \(\mathrm{GL}_d(k(x))\).
The parameter in this statement is \(d\), so its point is
\(x\in X(G,d)^{\mathrm{irr}}\).  In the first paragraph of
the corollary's proof, the matrix algebra printed as
\(M_{d^2}(A)\) is \(M_d(A)\).  The accompanying module rank
\(d^2\) is already the correct rank of \(M_d(A)\).

\paragraph{The exact matrix map and its inverse.}
We verify the local linear algebra used in these corrections.
In the construction in Theorem~2.22(i), write \(E_{ij}\) for
the lifted matrix units, with \(1\le i,j\le d\), and
\(e_i=E_{ii}\).  They satisfy
\[
 E_{ij}E_{kl}=\delta_{jk}E_{il},\qquad
 e_iRe_i=Ae_i,
\]
where the map \(A\to Ae_i\), \(a\mapsto ae_i\), is an
isomorphism of \(A\)-modules.  The sum \(e=\sum_{i=1}^d e_i\)
is idempotent and reduces to the identity of \(M_d(k)\).
Thus \(1-e\) is an idempotent in the radical identified in
the proof.  The element \(e=1-(1-e)\) is invertible, and
\((1-e)e=0\) implies \(1-e=0\).  This proves the corrected
diagonal sum.  For example, in \(M_2(\mathbb Z)\) its first
diagonal unit alone is not the identity: their difference is
the second nonzero diagonal unit.

Define
\[
 \Psi:M_d(A)\longrightarrow R,
       \qquad(a_{ij})\longmapsto\sum_{i,j}a_{ij}E_{ij}.
\]
For \(x\in R\), define \(a_{ij}(x)\) by the unique equality
\[
 E_{1i}xE_{j1}=a_{ij}(x)e_1,
       \qquad \rho(x)=(a_{ij}(x))_{i,j}.
\]
The expression belongs to \(e_1Re_1\), so the coefficient
exists and is unique.  Matrix-unit multiplication gives
\[
 \Psi(\rho(x))
   =\sum_{i,j}E_{i1}(E_{1i}xE_{j1})E_{1j}
   =\Bigl(\sum_i e_i\Bigr)x\Bigl(\sum_j e_j\Bigr)=x.
\]
Conversely,
\(E_{1i}E_{kl}E_{j1}=\delta_{ik}\delta_{lj}e_1\),
so \(\rho\Psi\) is the identity on every matrix unit and
hence on every matrix.  The relation for the \(E_{ij}\)
proves that \(\Psi\) preserves multiplication; the corrected
diagonal sum proves preservation of the identity.  These are
mutually inverse \(A\)-algebra maps.  Applying the same
construction to the \(i\)-th corner in part~(ii), with its
\(n_i\) diagonal units, gives exactly \(M_{n_i}(A)\).

The free basis \(\{E_{ij}:1\le i,j\le d\}\) has \(d^2\)
elements.  The standard matrix basis of \(M_{d^2}(A)\) has
\(d^4\) elements.  Over the nonzero local ring in the source,
reduction to its residue field sends any module isomorphism
to a vector-space isomorphism.  Their dimensions differ for
\(d>1\), which proves that the printed larger matrix algebra
cannot supply the stated rank.  At \(d=1\) the two expressions
coincide.

The matrix description also gives the precise Azumaya map:
\[
 M_d(A)\otimes_A M_d(A)^{\mathrm{op}}
   \longrightarrow\operatorname{End}_A(M_d(A)),
       \qquad a\otimes b\longmapsto(x\mapsto axb).
\]
The tensor \(E_{ij}\otimes E_{kl}\) maps \(E_{uv}\) to
\(\delta_{ju}\delta_{vk}E_{il}\).  Thus its inverse sends
the elementary endomorphism taking \(E_{jk}\) to \(E_{il}\)
and annihilating the other matrix units to
\(E_{ij}\otimes E_{kl}\).  Both composites are identities
on the displayed bases.  Commuting with the diagonal matrix
units forces a central matrix to be diagonal, and commuting
with each \(E_{ij}\) forces all its diagonal entries to
agree.  Its center is therefore the scalar copy of \(A\).
This verifies the matrix size, module rank and local Azumaya
map at the corrected step of the corollary.

Finally, the point parameter agrees with the determinant
dimension by an actual scalar calculation.  For the residual
representation \(G\to\mathrm{GL}_d(k(x))\), the determinant
of \(T I_d\) is \(T^d\).  A point of \(X(G,r)\) represents
a determinant whose value on that scalar is \(T^r\).
These are the same residual determinant only when
\(T^r=T^d\) in the polynomial ring over the nonzero field
\(k(x)\), which forces \(r=d\).  The corrected point in
the corollary is consequently the point of \(X(G,d)\)
already used throughout its proof.

These are bounded source and linear-algebra corrections by
GPT-6 Astra (OpenAI), ChatGPT Pro mode.  The source formulas
were read before the calculations here; no independent
source-unexposed derivation is claimed.  Chenevier's henselian
lifting, determinant identification and deformation theorem
remain the human results cited at their stated scope.
~~~~

**Evidence**

~~~~text
The printed matrix-unit maps are mutual inverses, the diagonal sum is \(1\), the corrected corner size is \(n_i\), and residue-field dimensions \(d^2\) and \(d^4\) differ for \(d>1\). Scalar determinants \(T^r=T^d\) force \(r=d\).
~~~~

**Scope**  
What still holds: The displayed matrix algebra of Theorem 2.22(i) and rank of Corollary 2.23(i) agree after these corrections. The henselian lifting, determinant identification, global descent and deformation theorem are retained as Chenevier inputs at their stated scope; no new proof of their full statements is claimed.

**Attribution**  
Check events recorded: targeted proof check. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · C7-SF-CHENEVIER-MATRIX-INDICES

## T4-C7-SF-CHENEVIER-INFINITESIMAL-BASE-CHANGE

**Documented** · Base-change type error in the 2013 preprint

Section 2.24, printed/PDF page 35 (zero-based PDF 34), lifting condition and the following projection/fiber description; supplied main.tex around lines 1688--1695.

*Version*  
arXiv:0809.0415v2, 18 July 2013; supplied LaTeX agrees at the bounded locators. Published 2014 typesetting not checked for these glyphs.

**Reading or claim**

~~~~text
\subsubsection*{The specialization defining an infinitesimal lift}
\label{chd:sf-infinitesimal-specialization}
In Section~2.24 of Chenevier's arXiv:0809.0415v2, dated
18 July 2013, printed page~35, the determinant
\(D:R[\epsilon]\to A[\epsilon]\) is said to lift
\(D_0:R\to A\), followed by the printed condition
\(D\otimes_A A[\epsilon]=D_0\)
\citep{ChenevierDeterminants2014C7}.  Here
\(A[\epsilon]=A[T]/(T^2)\), with \(\epsilon\) the class
of \(T\), and \(R[\epsilon]=R\otimes_A A[\epsilon]\).
The base change defining a lift uses the quotient
\[
 \pi:A[\epsilon]\longrightarrow A,
      \qquad a+\epsilon b\longmapsto a.
\]
The typed condition is
\[
 D\otimes_{A[\epsilon],\pi}A=D_0.
\]
This agrees with the projection and inverse-image description
given in the immediately following sentences of the source.
The correction is confined to this displayed lifting condition
in the 2013 version; the corresponding published 2014 glyphs
have not been inspected.

The target identification in this specialization has the
explicit inverse pair
\[
 A[\epsilon]\otimes_{A[\epsilon],\pi}A
   \longrightarrow A,
       \qquad(a+\epsilon b)\otimes c\longmapsto ac,
       \qquad c\longmapsto1\otimes c.
\]
Balancedness follows from
\(\pi(xy)=\pi(x)\pi(y)\).  In the tensor product,
\(x\otimes c=1\otimes\pi(x)c\), proving both inverse
identities.  The corresponding domain identification and
inverse are
\[
\begin{gathered}
 (R\otimes_A A[\epsilon])
       \otimes_{A[\epsilon],\pi}A\longrightarrow R,\\
 (r\otimes(a+\epsilon b))\otimes c\longmapsto ac\,r,\\
 R\longrightarrow
 (R\otimes_A A[\epsilon])
       \otimes_{A[\epsilon],\pi}A,\\
 r\longmapsto(r\otimes1)\otimes1.
\end{gathered}
\]
Moving coefficients across the two tensor relations proves
the two composites are identities.  These maps are compatible
with multiplication and with every further base change.

The determinant assertion is an equality of polynomial laws,
so this specialization is applied after every test algebra.
In the equivalent \(A\)-polynomial-law description
\(\widetilde D:R\to A[\epsilon]\) used by the source,
the condition is precisely
\[
 \begin{gathered}
 \pi_S\circ\widetilde D_S=(D_0)_S
       \quad\text{for every commutative }A\text{-algebra }S,\\
 \pi_S:S[\epsilon]\to S,\qquad s+\epsilon t\mapsto s.
 \end{gathered}
\]
The section \(S\to S[\epsilon]\), \(s\mapsto s\),
is inverse to \(\pi_S\) on the constant subring; the kernel
of \(\pi_S\) is the copy \(\epsilon S\), with inverse
\(\epsilon t\mapsto t\) as an \(S\)-module map.
Consequently the expression
\(\widetilde D_S=(D_0)_S+\epsilon\Delta_S\) is exactly
equivalent to the reduction condition, and its coefficient
\(\Delta_S\) is unique.  All these coefficient maps commute
with homomorphisms of test algebras.  This verifies the actual
projection used in the source's fiber description
\((\pi^*)^{-1}(D_0)\).

For a direct type check, take \(A=R=\mathbb Z\), degree
\(d=1\), \(D_0=\operatorname{id}_{\mathbb Z}\) and
\(D=\operatorname{id}_{\mathbb Z[\epsilon]}\).
The corrected specialization is the identity law on
\(\mathbb Z\), under the inverse maps above.
Base changing this law over \(\mathbb Z\) to a second
dual-number ring instead gives the identity law over
\[
 \mathbb Z[\epsilon]\otimes_{\mathbb Z}\mathbb Z[\eta]
    \simeq\mathbb Z[\epsilon,\eta]/(\epsilon^2,\eta^2).
\]
The isomorphism sends \(x\otimes y\) to \(xy\), and
its inverse sends \(1,\epsilon,\eta,\epsilon\eta\)
respectively to \(1\otimes1,\epsilon\otimes1,
1\otimes\eta,\epsilon\otimes\eta\), extended linearly.
It is a free \(\mathbb Z\)-module of rank four, while
the target of \(D_0\) has rank one.  Thus the two written
base changes have different explicitly identified targets;
the projection \(\pi\) is the one defining the lift.

The original page and the supplied source text were read
before this calculation.  The type correction and inverse
maps are a bounded source-exposed verification by GPT-6 Astra
(OpenAI), ChatGPT Pro mode; the determinant deformation theory
is retained as Chenevier's human result.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The specialization defining an infinitesimal lift}
\label{chd:sf-infinitesimal-specialization}
In Section~2.24 of Chenevier's arXiv:0809.0415v2, dated
18 July 2013, printed page~35, the determinant
\(D:R[\epsilon]\to A[\epsilon]\) is said to lift
\(D_0:R\to A\), followed by the printed condition
\(D\otimes_A A[\epsilon]=D_0\)
\citep{ChenevierDeterminants2014C7}.  Here
\(A[\epsilon]=A[T]/(T^2)\), with \(\epsilon\) the class
of \(T\), and \(R[\epsilon]=R\otimes_A A[\epsilon]\).
The base change defining a lift uses the quotient
\[
 \pi:A[\epsilon]\longrightarrow A,
      \qquad a+\epsilon b\longmapsto a.
\]
The typed condition is
\[
 D\otimes_{A[\epsilon],\pi}A=D_0.
\]
This agrees with the projection and inverse-image description
given in the immediately following sentences of the source.
The correction is confined to this displayed lifting condition
in the 2013 version; the corresponding published 2014 glyphs
have not been inspected.

The target identification in this specialization has the
explicit inverse pair
\[
 A[\epsilon]\otimes_{A[\epsilon],\pi}A
   \longrightarrow A,
       \qquad(a+\epsilon b)\otimes c\longmapsto ac,
       \qquad c\longmapsto1\otimes c.
\]
Balancedness follows from
\(\pi(xy)=\pi(x)\pi(y)\).  In the tensor product,
\(x\otimes c=1\otimes\pi(x)c\), proving both inverse
identities.  The corresponding domain identification and
inverse are
\[
\begin{gathered}
 (R\otimes_A A[\epsilon])
       \otimes_{A[\epsilon],\pi}A\longrightarrow R,\\
 (r\otimes(a+\epsilon b))\otimes c\longmapsto ac\,r,\\
 R\longrightarrow
 (R\otimes_A A[\epsilon])
       \otimes_{A[\epsilon],\pi}A,\\
 r\longmapsto(r\otimes1)\otimes1.
\end{gathered}
\]
Moving coefficients across the two tensor relations proves
the two composites are identities.  These maps are compatible
with multiplication and with every further base change.

The determinant assertion is an equality of polynomial laws,
so this specialization is applied after every test algebra.
In the equivalent \(A\)-polynomial-law description
\(\widetilde D:R\to A[\epsilon]\) used by the source,
the condition is precisely
\[
 \begin{gathered}
 \pi_S\circ\widetilde D_S=(D_0)_S
       \quad\text{for every commutative }A\text{-algebra }S,\\
 \pi_S:S[\epsilon]\to S,\qquad s+\epsilon t\mapsto s.
 \end{gathered}
\]
The section \(S\to S[\epsilon]\), \(s\mapsto s\),
is inverse to \(\pi_S\) on the constant subring; the kernel
of \(\pi_S\) is the copy \(\epsilon S\), with inverse
\(\epsilon t\mapsto t\) as an \(S\)-module map.
Consequently the expression
\(\widetilde D_S=(D_0)_S+\epsilon\Delta_S\) is exactly
equivalent to the reduction condition, and its coefficient
\(\Delta_S\) is unique.  All these coefficient maps commute
with homomorphisms of test algebras.  This verifies the actual
projection used in the source's fiber description
\((\pi^*)^{-1}(D_0)\).

For a direct type check, take \(A=R=\mathbb Z\), degree
\(d=1\), \(D_0=\operatorname{id}_{\mathbb Z}\) and
\(D=\operatorname{id}_{\mathbb Z[\epsilon]}\).
The corrected specialization is the identity law on
\(\mathbb Z\), under the inverse maps above.
Base changing this law over \(\mathbb Z\) to a second
dual-number ring instead gives the identity law over
\[
 \mathbb Z[\epsilon]\otimes_{\mathbb Z}\mathbb Z[\eta]
    \simeq\mathbb Z[\epsilon,\eta]/(\epsilon^2,\eta^2).
\]
The isomorphism sends \(x\otimes y\) to \(xy\), and
its inverse sends \(1,\epsilon,\eta,\epsilon\eta\)
respectively to \(1\otimes1,\epsilon\otimes1,
1\otimes\eta,\epsilon\otimes\eta\), extended linearly.
It is a free \(\mathbb Z\)-module of rank four, while
the target of \(D_0\) has rank one.  Thus the two written
base changes have different explicitly identified targets;
the projection \(\pi\) is the one defining the lift.

The original page and the supplied source text were read
before this calculation.  The type correction and inverse
maps are a bounded source-exposed verification by GPT-6 Astra
(OpenAI), ChatGPT Pro mode; the determinant deformation theory
is retained as Chenevier's human result.
~~~~

**Evidence**

~~~~text
The subsequent source sentences explicitly define \(\pi:A[\epsilon]\to A\), \(\epsilon\mapsto0\), and the fiber \((\pi^*)^{-1}(D_0)\). The printed scalar extension has a second dual-number target, whereas specialization has target \(A\).
~~~~

**Scope**  
What still holds: The immediately following projection/fiber description and coefficient expansion are preserved. No new proof of the complete deformation theorem is claimed.

**Attribution**  
Observation and repair made after actually reading the same original page 35 already inspected for the matrix findings. Check events recorded: targeted proof check. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · C7-SF-CHENEVIER-INFINITESIMAL-BASE-CHANGE
