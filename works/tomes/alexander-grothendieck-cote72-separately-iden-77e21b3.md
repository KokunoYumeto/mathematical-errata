# Alexander Grothendieck, cote72; separately identified supplied assessment

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented

## T4-IV-SF-C72-SF_SPHERE

**Documented** · The integral common-radius formulas and exact unit-homothety scheme \\(R\[\\lambda,\\lambda^{-1}\]/(H\\lambda^2-M)\\) are proved. The final physical75 norm-one choice in \\(D\_0\\) has an explicit counterexample and exact comparison with \\(L\_0\\); the earlier corrected \\(L\_0\\) condition is retained. The shared formal is counted once at299.

Cote72 physical53,73,75,78; folios one less

*Version*  
Complete originalPDF and supplied72 French; original working stages and unresolved glyphs retained

**Reading or claim**

~~~~text
\subsubsection*{The common norm, the first sum and the endpoint line}
\label{csp:sf-sphere}
The full cote72 originals53,73,75,78 and their complete supplied French
transcriptions were read \cite{GrothCote72}.
Physical78 already gives the integral common norm of the scaled
vertices and the later correct translated increment. Its parity
notation distinguishes the integral halves of the two continuants.
Theorem~\ref{csp:thm-centered-sphere} preserves those integral
polynomials and proves the scaled and unscaled identities through the
actual multiplication maps.

The calculation \(4H-\rho^2\) is the norm of the first sum, whereas
the first difference has norm \(\rho^2\). The supplied transcription
labels the next parity display as a difference. On the enlarged
original the small sign in that repeated left-hand label is faint;
we retain that literal transcription and its uncertainty rather than
certifying a new glyph decision. The right-hand calculation and the
following sphere-of-sums prose agree with the first-sum identity.
The overwritten sign in the preceding expansion is likewise retained
as uncertain. The parameter scheme
\eqref{csp:eq-homothety-functor} supplies the precise meaning of the
subsequent square-root rescaling: it includes the required unit and
the exact equation, with its coordinate-ring inverse. No arbitrary
choice of a square root or division by a nonunit is implicit.

Physical75 first alters the nonvanishing restriction from \(D_0\)
to \(L_0\), and its margin names the strict orthogonal-reflection
condition. Its last sentence nevertheless asks for a norm-one
\(a_0\) in \(D_0\). The example
\((\beta_0,\beta_1)=(1,4)\) over \(\mathbb Q\) in
\S\ref{csp:subsec-radius-boundary} satisfies \(\rho=-2\) invertible,
but its \(D_0\) is explicitly isotropic. The maps
\(ra_0\leftrightarrow r(2a_1+a_2)\) compare the two free lines and
show exactly why this line isomorphism does not preserve their
quadratic forms. Thus the final norm-one choice cannot be made on
that \(D_0\). The earlier corrected \(L_0\) condition is preserved;
the finding concerns the last endpoint choice.

The full-image reading was complete by00:38:42.967517 UTC on
14 December2026; the lower78 crop was additionally viewed by
00:42:11.739808 UTC. The earlier dossier
\cite{PriorCenteredSphereC7} reports the common-radius formulas and
finite checks; no historical code, output, proof or literature audit
was opened or rerun for this block. Its proof-sketch status and unknown
individual author/model/mode remain recorded. Grothendieck receives
credit for the centered-sphere and first-edge constructions; the
present exact morphisms and witnesses are by GPT-6 Astra (OpenAI),
ChatGPT Pro mode.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The common norm, the first sum and the endpoint line}
\label{csp:sf-sphere}
The full cote72 originals53,73,75,78 and their complete supplied French
transcriptions were read \cite{GrothCote72}.
Physical78 already gives the integral common norm of the scaled
vertices and the later correct translated increment. Its parity
notation distinguishes the integral halves of the two continuants.
Theorem~\ref{csp:thm-centered-sphere} preserves those integral
polynomials and proves the scaled and unscaled identities through the
actual multiplication maps.

The calculation \(4H-\rho^2\) is the norm of the first sum, whereas
the first difference has norm \(\rho^2\). The supplied transcription
labels the next parity display as a difference. On the enlarged
original the small sign in that repeated left-hand label is faint;
we retain that literal transcription and its uncertainty rather than
certifying a new glyph decision. The right-hand calculation and the
following sphere-of-sums prose agree with the first-sum identity.
The overwritten sign in the preceding expansion is likewise retained
as uncertain. The parameter scheme
\eqref{csp:eq-homothety-functor} supplies the precise meaning of the
subsequent square-root rescaling: it includes the required unit and
the exact equation, with its coordinate-ring inverse. No arbitrary
choice of a square root or division by a nonunit is implicit.

Physical75 first alters the nonvanishing restriction from \(D_0\)
to \(L_0\), and its margin names the strict orthogonal-reflection
condition. Its last sentence nevertheless asks for a norm-one
\(a_0\) in \(D_0\). The example
\((\beta_0,\beta_1)=(1,4)\) over \(\mathbb Q\) in
\S\ref{csp:subsec-radius-boundary} satisfies \(\rho=-2\) invertible,
but its \(D_0\) is explicitly isotropic. The maps
\(ra_0\leftrightarrow r(2a_1+a_2)\) compare the two free lines and
show exactly why this line isomorphism does not preserve their
quadratic forms. Thus the final norm-one choice cannot be made on
that \(D_0\). The earlier corrected \(L_0\) condition is preserved;
the finding concerns the last endpoint choice.

The full-image reading was complete by00:38:42.967517 UTC on
14 December2026; the lower78 crop was additionally viewed by
00:42:11.739808 UTC. The earlier dossier
\cite{PriorCenteredSphereC7} reports the common-radius formulas and
finite checks; no historical code, output, proof or literature audit
was opened or rerun for this block. Its proof-sketch status and unknown
individual author/model/mode remain recorded. Grothendieck receives
credit for the centered-sphere and first-edge constructions; the
present exact morphisms and witnesses are by GPT-6 Astra (OpenAI),
ChatGPT Pro mode.

\section{Centered coordinates and the exact sphere comparisons}
\label{csp:sec-centered}

We keep the matrix size and the ordered basis from the preceding
continuant calculations. Thus
\(E=Rs\oplus V\), \(V=\bigoplus_{i=0}^nRa_i\), \(n\geq1\),
\(\pi(s)=1\), and \(\pi(a_i)=0\). Put
\(q_i=\prod_{j<i}\beta_j\), including \(q_0=1\), and write
\[
 q_E=\sum_{i=0}^nq_ix_i^2-x_{-1}x_0
                 -\sum_{i=0}^{n-1}q_{i+1}x_ix_{i+1},
 \qquad q_V=q_E|_V.
\]
The involution \(\tau_i=I+a_i\varphi_i\) has coefficients
\(\varphi_i(a_i)=-2\), \(\varphi_i(a_{i-1})=1\), and
\(\varphi_i(a_{i+1})=\beta_i\) when the latter index exists;
here \(a_{-1}=s\). The polar form is
\(B_q(x,y)=q_E(x+y)-q_E(x)-q_E(y)\).

Use the continuants of Theorem~\ref{awc:thm-weighted-continuants} and
the integral halves of Theorem~\ref{awc:thm-matching-parity}. Set
\begin{equation}\label{csp:eq-constants}
\begin{gathered}
 \rho=L_{n+1}(\beta_0,\ldots,\beta_{n-1}),\qquad
 \sigma=L_n(\beta_1,\ldots,\beta_{n-1}),\\
 \sigma'=L_n(\beta_0,\ldots,\beta_{n-2}),\qquad
 \gamma=L_{n-1}(\beta_1,\ldots,\beta_{n-2}),\qquad
 b=\prod_{i=0}^{n-1}\beta_i,\\
 H=\widehat\rho\widehat\sigma,\qquad 2H=\rho\sigma.
\end{gathered}
\end{equation}
In particular \(H\) is defined before specialization to a ring with
2-torsion. The fixed vector \(w\) of
Theorem~\ref{cbi:thm-boundary-vector} satisfies
\begin{equation}\label{csp:eq-boundary-input}
 \pi(w)=\rho,\quad \tau_iw=w,\quad
 B_q(w,-)=-\sigma\pi,\quad q_E(w)=-H.
\end{equation}
Its last two coefficients are \(1,2\), in that order, and its
\(a_0\)-coefficient is \(\sigma\). These facts, including their inverse
coefficient maps, are reused here through the identity on the named
basis. No further invariant-form or fixed-module classification is
needed.

\begin{theorem}[Centering, adjacent norms and homotheties]
\label{csp:thm-centered-sphere}
Over every commutative ring define
\[
 s_i=s+\sum_{j<i}a_j,\qquad S_i=w-\rho s_i
 \quad(0\leq i\leq n+1).
\]
Then \(S_i\in V\), and the following integral identities hold:
\begin{equation}\label{csp:eq-integral-norms}
\begin{gathered}
 \tau_i s_i=s_{i+1},\qquad \tau_iS_i=S_{i+1},\qquad q_E(s_i)=0,\\
 q_V(S_i)=H,\qquad
 q_V(S_{i+1}-S_i)=\rho^2q_i,\qquad
 q_V(S_{i+1}+S_i)=4H-\rho^2q_i\quad(0\leq i\leq n).
\end{gathered}
\end{equation}
On \(D(\rho)\) let \(c=w/\rho\). For every unit \(\lambda\), the maps
\begin{equation}\label{csp:eq-affine-inverses}
 \begin{aligned}
 p_\lambda:\pi^{-1}(\lambda)&\longrightarrow V,
       &x&\longmapsto\lambda^{-1}x-c,\\
 V&\longrightarrow\pi^{-1}(\lambda),
       &z&\longmapsto\lambda(z+c)
 \end{aligned}
\end{equation}
are inverse affine isomorphisms, equivariant for every \(\tau_i\).
In particular
\begin{equation}\label{csp:eq-centered-vertices}
 \widetilde s_i:=p_1(s_i)
  =\widetilde s_0+\sum_{j<i}a_j,
 \qquad S_i=-\rho\widetilde s_i,
 \qquad q_V(\widetilde s_i)=H/\rho^2.
\end{equation}
The inverse of the displayed scaling is multiplication by
\(-\rho^{-1}\). Restriction of \(p_1\) gives an isomorphism of affine
schemes
\begin{equation}\label{csp:eq-quadric-comparison}
 \{x\in E:\pi(x)=1, q_E(x)=0\}
       \longleftrightarrow
 \{z\in V:q_V(z)=H/\rho^2\},
 \qquad x\mapsto x-c,\quad z\mapsto z+c.
\end{equation}

Put \(M=4H-\rho^2\), the norm of the sum of the first two scaled
vertices. If 2 is a unit, their midpoint has norm \(M/4\), and their
half-difference has norm \(\rho^2/4\). For \(A\in R\) write
\(\mathcal S_A=\operatorname{Spec}R[x_0,\ldots,x_n]/(q_V-A)\).
For a unit \(\lambda\), multiplication by \(\lambda\) induces an
isomorphism \(\mathcal S_H\to\mathcal S_M\) precisely when
\(H\lambda^2=M\); its inverse is multiplication by \(\lambda^{-1}\).
The exact parameter scheme, including all nilpotent test rings, is
\begin{equation}\label{csp:eq-homothety-functor}
 \operatorname{Spec}R[\lambda,\lambda^{-1}]/(H\lambda^2-M).
\end{equation}
On \(D(H)\) its equation is \(\lambda^2=4-\rho^2/H\).
All displayed identities, maps, inverses and localized comparisons
commute with arbitrary coefficient extension.
\end{theorem}

\subsection{The first-edge sphere and the two distinguished lines}
\label{csp:subsec-radius-boundary}
Equations~\eqref{csp:eq-integral-norms} and
\eqref{csp:eq-homothety-functor} state the common norm and the exact
rescaling datum. In particular a square root in a radius expression
means an actual unit solution of that parameter equation. On \(D(H)\)
and when 2 is a unit, its parity forms are
\[
 \lambda^2=4\bigl(1-\widehat\rho/\widehat\sigma\bigr)
       \quad(n\text{ even}),\qquad
 \lambda^2=4\bigl(1-\rho/(4\widehat\sigma)\bigr)
       \quad(n\text{ odd}).
\]
The second formula explicitly uses the inverse of 4. Both are simply
rewritings of \(\lambda^2=4-\rho^2/H\), and any chosen unit
\(\lambda\) acts through the coordinate-ring isomorphism already
proved. No choice of a square root is made implicitly.

For the source's line comparison, put
\(D_0=\bigcap_{i=1}^n\ker(\varphi_i|_V)\) and \(d=w-\rho s\).
Backward substitution from \(\varphi_n(x)=\cdots=\varphi_1(x)=0\)
expresses every coefficient in terms of \(x_n\); it gives exactly
\(x=x_nd\). Thus
\[
 R\longleftrightarrow D_0,\qquad r\mapsto rd,\quad x\mapsto x_n
\]
are inverse maps. The coefficient projection \(V\to D_0\),
\(x\mapsto x_nd\), retracts the inclusion because \(d_n=1\).
Also \(\varphi_0(d)=-\rho\), and on \(D(\rho)\),
\(\widetilde s_0=-d/\rho\) has \(\varphi_0(\widetilde s_0)=1\).
The line \(L_0=Ra_0\) instead has the inclusion \(r\mapsto ra_0\)
and inverse \(a_0\)-coefficient; its norm is \(r\mapsto r^2\).
These coordinate maps specify both lines without identifying their
restricted quadratic forms.

Take \(R=\mathbb Q\), \(n=2\), \((\beta_0,\beta_1)=(1,4)\).
Then
\[
 \rho=-2,\quad \sigma=H=0,\quad M=-4,\qquad
 q_V=x_0^2+x_1^2+4x_2^2-x_0x_1-4x_1x_2.
\]
The two kernel equations are
\(x_0-2x_1+4x_2=0\), \(x_1-2x_2=0\).
Their exact solution is \(x_0=0,x_1=2x_2\), so
\(D_0=\mathbb Q(2a_1+a_2)\), and its norm is identically zero.
Its inverse coefficient map is \(x\mapsto x_2\). The linear map
\(L_0\to D_0\), \(ra_0\mapsto r(2a_1+a_2)\), has inverse
\(x\mapsto x_2a_0\). It sends the norm-one generator to a norm-zero
generator, so this exact line isomorphism does not preserve the
restricted quadratic forms. Since
\(q_V(a_0)=1\), there is no norm-one vector in \(D_0\), even though
\(L_0\) has the displayed norm-one vector. In this example
\eqref{csp:eq-homothety-functor} has relation \(4=0\) over
\(\mathbb Q\), hence is empty. The integral common-radius formulas
remain valid; it is the requested unit homothety that has no point.
~~~~

**Evidence**

~~~~text
\section{Centered coordinates and the exact sphere comparisons}
\label{csp:sec-centered}

We keep the matrix size and the ordered basis from the preceding
continuant calculations. Thus
\(E=Rs\oplus V\), \(V=\bigoplus_{i=0}^nRa_i\), \(n\geq1\),
\(\pi(s)=1\), and \(\pi(a_i)=0\). Put
\(q_i=\prod_{j<i}\beta_j\), including \(q_0=1\), and write
\[
 q_E=\sum_{i=0}^nq_ix_i^2-x_{-1}x_0
                 -\sum_{i=0}^{n-1}q_{i+1}x_ix_{i+1},
 \qquad q_V=q_E|_V.
\]
The involution \(\tau_i=I+a_i\varphi_i\) has coefficients
\(\varphi_i(a_i)=-2\), \(\varphi_i(a_{i-1})=1\), and
\(\varphi_i(a_{i+1})=\beta_i\) when the latter index exists;
here \(a_{-1}=s\). The polar form is
\(B_q(x,y)=q_E(x+y)-q_E(x)-q_E(y)\).

Use the continuants of Theorem~\ref{awc:thm-weighted-continuants} and
the integral halves of Theorem~\ref{awc:thm-matching-parity}. Set
\begin{equation}\label{csp:eq-constants}
\begin{gathered}
 \rho=L_{n+1}(\beta_0,\ldots,\beta_{n-1}),\qquad
 \sigma=L_n(\beta_1,\ldots,\beta_{n-1}),\\
 \sigma'=L_n(\beta_0,\ldots,\beta_{n-2}),\qquad
 \gamma=L_{n-1}(\beta_1,\ldots,\beta_{n-2}),\qquad
 b=\prod_{i=0}^{n-1}\beta_i,\\
 H=\widehat\rho\widehat\sigma,\qquad 2H=\rho\sigma.
\end{gathered}
\end{equation}
In particular \(H\) is defined before specialization to a ring with
2-torsion. The fixed vector \(w\) of
Theorem~\ref{cbi:thm-boundary-vector} satisfies
\begin{equation}\label{csp:eq-boundary-input}
 \pi(w)=\rho,\quad \tau_iw=w,\quad
 B_q(w,-)=-\sigma\pi,\quad q_E(w)=-H.
\end{equation}
Its last two coefficients are \(1,2\), in that order, and its
\(a_0\)-coefficient is \(\sigma\). These facts, including their inverse
coefficient maps, are reused here through the identity on the named
basis. No further invariant-form or fixed-module classification is
needed.

\begin{theorem}[Centering, adjacent norms and homotheties]
\label{csp:thm-centered-sphere}
Over every commutative ring define
\[
 s_i=s+\sum_{j<i}a_j,\qquad S_i=w-\rho s_i
 \quad(0\leq i\leq n+1).
\]
Then \(S_i\in V\), and the following integral identities hold:
\begin{equation}\label{csp:eq-integral-norms}
\begin{gathered}
 \tau_i s_i=s_{i+1},\qquad \tau_iS_i=S_{i+1},\qquad q_E(s_i)=0,\\
 q_V(S_i)=H,\qquad
 q_V(S_{i+1}-S_i)=\rho^2q_i,\qquad
 q_V(S_{i+1}+S_i)=4H-\rho^2q_i\quad(0\leq i\leq n).
\end{gathered}
\end{equation}
On \(D(\rho)\) let \(c=w/\rho\). For every unit \(\lambda\), the maps
\begin{equation}\label{csp:eq-affine-inverses}
 \begin{aligned}
 p_\lambda:\pi^{-1}(\lambda)&\longrightarrow V,
       &x&\longmapsto\lambda^{-1}x-c,\\
 V&\longrightarrow\pi^{-1}(\lambda),
       &z&\longmapsto\lambda(z+c)
 \end{aligned}
\end{equation}
are inverse affine isomorphisms, equivariant for every \(\tau_i\).
In particular
\begin{equation}\label{csp:eq-centered-vertices}
 \widetilde s_i:=p_1(s_i)
  =\widetilde s_0+\sum_{j<i}a_j,
 \qquad S_i=-\rho\widetilde s_i,
 \qquad q_V(\widetilde s_i)=H/\rho^2.
\end{equation}
The inverse of the displayed scaling is multiplication by
\(-\rho^{-1}\). Restriction of \(p_1\) gives an isomorphism of affine
schemes
\begin{equation}\label{csp:eq-quadric-comparison}
 \{x\in E:\pi(x)=1, q_E(x)=0\}
       \longleftrightarrow
 \{z\in V:q_V(z)=H/\rho^2\},
 \qquad x\mapsto x-c,\quad z\mapsto z+c.
\end{equation}

Put \(M=4H-\rho^2\), the norm of the sum of the first two scaled
vertices. If 2 is a unit, their midpoint has norm \(M/4\), and their
half-difference has norm \(\rho^2/4\). For \(A\in R\) write
\(\mathcal S_A=\operatorname{Spec}R[x_0,\ldots,x_n]/(q_V-A)\).
For a unit \(\lambda\), multiplication by \(\lambda\) induces an
isomorphism \(\mathcal S_H\to\mathcal S_M\) precisely when
\(H\lambda^2=M\); its inverse is multiplication by \(\lambda^{-1}\).
The exact parameter scheme, including all nilpotent test rings, is
\begin{equation}\label{csp:eq-homothety-functor}
 \operatorname{Spec}R[\lambda,\lambda^{-1}]/(H\lambda^2-M).
\end{equation}
On \(D(H)\) its equation is \(\lambda^2=4-\rho^2/H\).
All displayed identities, maps, inverses and localized comparisons
commute with arbitrary coefficient extension.
\end{theorem}

\subsection{The first-edge sphere and the two distinguished lines}
\label{csp:subsec-radius-boundary}
Equations~\eqref{csp:eq-integral-norms} and
\eqref{csp:eq-homothety-functor} state the common norm and the exact
rescaling datum. In particular a square root in a radius expression
means an actual unit solution of that parameter equation. On \(D(H)\)
and when 2 is a unit, its parity forms are
\[
 \lambda^2=4\bigl(1-\widehat\rho/\widehat\sigma\bigr)
       \quad(n\text{ even}),\qquad
 \lambda^2=4\bigl(1-\rho/(4\widehat\sigma)\bigr)
       \quad(n\text{ odd}).
\]
The second formula explicitly uses the inverse of 4. Both are simply
rewritings of \(\lambda^2=4-\rho^2/H\), and any chosen unit
\(\lambda\) acts through the coordinate-ring isomorphism already
proved. No choice of a square root is made implicitly.

For the source's line comparison, put
\(D_0=\bigcap_{i=1}^n\ker(\varphi_i|_V)\) and \(d=w-\rho s\).
Backward substitution from \(\varphi_n(x)=\cdots=\varphi_1(x)=0\)
expresses every coefficient in terms of \(x_n\); it gives exactly
\(x=x_nd\). Thus
\[
 R\longleftrightarrow D_0,\qquad r\mapsto rd,\quad x\mapsto x_n
\]
are inverse maps. The coefficient projection \(V\to D_0\),
\(x\mapsto x_nd\), retracts the inclusion because \(d_n=1\).
Also \(\varphi_0(d)=-\rho\), and on \(D(\rho)\),
\(\widetilde s_0=-d/\rho\) has \(\varphi_0(\widetilde s_0)=1\).
The line \(L_0=Ra_0\) instead has the inclusion \(r\mapsto ra_0\)
and inverse \(a_0\)-coefficient; its norm is \(r\mapsto r^2\).
These coordinate maps specify both lines without identifying their
restricted quadratic forms.

Take \(R=\mathbb Q\), \(n=2\), \((\beta_0,\beta_1)=(1,4)\).
Then
\[
 \rho=-2,\quad \sigma=H=0,\quad M=-4,\qquad
 q_V=x_0^2+x_1^2+4x_2^2-x_0x_1-4x_1x_2.
\]
The two kernel equations are
\(x_0-2x_1+4x_2=0\), \(x_1-2x_2=0\).
Their exact solution is \(x_0=0,x_1=2x_2\), so
\(D_0=\mathbb Q(2a_1+a_2)\), and its norm is identically zero.
Its inverse coefficient map is \(x\mapsto x_2\). The linear map
\(L_0\to D_0\), \(ra_0\mapsto r(2a_1+a_2)\), has inverse
\(x\mapsto x_2a_0\). It sends the norm-one generator to a norm-zero
generator, so this exact line isomorphism does not preserve the
restricted quadratic forms. Since
\(q_V(a_0)=1\), there is no norm-one vector in \(D_0\), even though
\(L_0\) has the displayed norm-one vector. In this example
\eqref{csp:eq-homothety-functor} has relation \(4=0\) over
\(\mathbb Q\), hence is empty. The integral common-radius formulas
remain valid; it is the requested unit homothety that has no point.
~~~~

**Scope**

~~~~text
What still holds: The integral common-radius formulas and exact unit-homothety scheme \(R[\lambda,\lambda^{-1}]/(H\lambda^2-M)\) are proved. The final physical75 norm-one choice in \(D_0\) has an explicit counterexample and exact comparison with \(L_0\); the earlier corrected \(L_0\) condition is retained. The shared formal is counted once at299.
~~~~

**Attribution**  
No local71/13 transcript was found. Historical checks72/checks71, programs, outputs, decided-reading files and audits were not opened or rerun. Check events recorded: independent re-proof; targeted proof check; used and rechecked in this run. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C72-SF\_SPHERE

## T4-IV-SF-C72-SF_CENTERED_COORDINATES

**Documented** · The literal physical71 translated increment and scaled suffix formulas are false as stated. The complete shared theorem proves integral and affine coordinate maps, all inverse scalings, exact localized suffix coefficients, adjacent norms and arbitrary coefficient extension; physical78 already corrects the translated increment and retains its chronology.

Cote72 physical65,69,71,73,75,78; folios one less

*Version*  
Complete originalPDF and supplied72 French; original working stages and unresolved glyphs retained

**Reading or claim**

~~~~text
\subsubsection*{The centered coordinates: increments, coefficients and scaling}
\label{csp:sf-centered-coordinates}
The full originals of cote72 physical65,69,71,73,75,78, together with
their complete supplied French transcriptions, were read
\cite{GrothCote72}. On physical71, handwritten
folio70, the page begins under the explicit assumption that \(\rho\)
is invertible and defines \(p_\lambda(x)=x/\lambda-\Pi/\rho\).
It then displays
\(\widetilde s_i=\widetilde s_0-\rho^{-1}(a_0+\cdots+a_{i-1})\).
With the page's actual definition \(\widetilde s_i=s_i-\Pi/\rho\),
the exact difference is instead the positive unscaled sum in
\eqref{csp:eq-centered-vertices}. The later physical78 already prints
that correct positive increment, followed by the negative
\(\rho\)-scaled increment. Both stages are preserved.

The lower part of71 starts with the valid expression
\(-\,(2\gamma-\sigma)/b-2/\rho\) for the
\(a_{n-1}\)-coefficient of the centered last suffix vertex.
Its next numerator changes the sign of the \(\sigma\rho\) term,
and the later expression has \(-\sigma(2\sigma'+\rho)/(b\rho)\).
The exact replacement, through the same coordinates and the already
proved condensation identity, is
\(\sigma(\rho-2\sigma')/(b\rho)\); see
\eqref{csp:eq-last-coefficients}. The nearby \(a_0\) margin has
an overwritten prefix and an index qualifier whose equality/inequality
reading is uncertain. Its visible \(-1/\rho\) is therefore retained
as a bounded margin reading, while the actual last-vertex coefficient
is unambiguously \(-\sigma/\rho\) by the printed maps.

The final line of71 has the scaled increment
\(+\rho b\sum r_ja_j\). Equations
\eqref{csp:eq-undivided-suffix} and~\eqref{csp:eq-scaled-suffix}
show the exact polynomial comparison and the domain on which its
scaling has an inverse: the increment there is
\(-\rho\sum r_ja_j\). The rational example
\eqref{csp:eq-rational-witness} distinguishes the vectors themselves.
This comparison does not cancel \(\sigma\) on a ring where it is a
nonunit. The undivided polynomial identity is printed first.

The full originals were read by 14 December2026,
00:38:42.967517 UTC; separate individual image clocks were not captured.
The lower71 crop was additionally viewed by00:42:11.739808 UTC.
The complete cote72 PDF and all actual image hashes are retained in
the reading receipt. Grothendieck supplies the underlying construction
and the later correct increment. The earlier assessment
\cite{PriorCenteredCoordinatesC7} reports finite symbolic checks in
ranks1--5; its inherited proof, code, output and literature audit were
not opened or rerun for this block. Those reported checks remain
historical, with individual author, model and mode unspecified.
The present exact inverse-map comparisons are by GPT-6 Astra (OpenAI),
ChatGPT Pro mode.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The centered coordinates: increments, coefficients and scaling}
\label{csp:sf-centered-coordinates}
The full originals of cote72 physical65,69,71,73,75,78, together with
their complete supplied French transcriptions, were read
\cite{GrothCote72}. On physical71, handwritten
folio70, the page begins under the explicit assumption that \(\rho\)
is invertible and defines \(p_\lambda(x)=x/\lambda-\Pi/\rho\).
It then displays
\(\widetilde s_i=\widetilde s_0-\rho^{-1}(a_0+\cdots+a_{i-1})\).
With the page's actual definition \(\widetilde s_i=s_i-\Pi/\rho\),
the exact difference is instead the positive unscaled sum in
\eqref{csp:eq-centered-vertices}. The later physical78 already prints
that correct positive increment, followed by the negative
\(\rho\)-scaled increment. Both stages are preserved.

The lower part of71 starts with the valid expression
\(-\,(2\gamma-\sigma)/b-2/\rho\) for the
\(a_{n-1}\)-coefficient of the centered last suffix vertex.
Its next numerator changes the sign of the \(\sigma\rho\) term,
and the later expression has \(-\sigma(2\sigma'+\rho)/(b\rho)\).
The exact replacement, through the same coordinates and the already
proved condensation identity, is
\(\sigma(\rho-2\sigma')/(b\rho)\); see
\eqref{csp:eq-last-coefficients}. The nearby \(a_0\) margin has
an overwritten prefix and an index qualifier whose equality/inequality
reading is uncertain. Its visible \(-1/\rho\) is therefore retained
as a bounded margin reading, while the actual last-vertex coefficient
is unambiguously \(-\sigma/\rho\) by the printed maps.

The final line of71 has the scaled increment
\(+\rho b\sum r_ja_j\). Equations
\eqref{csp:eq-undivided-suffix} and~\eqref{csp:eq-scaled-suffix}
show the exact polynomial comparison and the domain on which its
scaling has an inverse: the increment there is
\(-\rho\sum r_ja_j\). The rational example
\eqref{csp:eq-rational-witness} distinguishes the vectors themselves.
This comparison does not cancel \(\sigma\) on a ring where it is a
nonunit. The undivided polynomial identity is printed first.

The full originals were read by 14 December2026,
00:38:42.967517 UTC; separate individual image clocks were not captured.
The lower71 crop was additionally viewed by00:42:11.739808 UTC.
The complete cote72 PDF and all actual image hashes are retained in
the reading receipt. Grothendieck supplies the underlying construction
and the later correct increment. The earlier assessment
\cite{PriorCenteredCoordinatesC7} reports finite symbolic checks in
ranks1--5; its inherited proof, code, output and literature audit were
not opened or rerun for this block. Those reported checks remain
historical, with individual author, model and mode unspecified.
The present exact inverse-map comparisons are by GPT-6 Astra (OpenAI),
ChatGPT Pro mode.

\section{Centered coordinates and the exact sphere comparisons}
\label{csp:sec-centered}

We keep the matrix size and the ordered basis from the preceding
continuant calculations. Thus
\(E=Rs\oplus V\), \(V=\bigoplus_{i=0}^nRa_i\), \(n\geq1\),
\(\pi(s)=1\), and \(\pi(a_i)=0\). Put
\(q_i=\prod_{j<i}\beta_j\), including \(q_0=1\), and write
\[
 q_E=\sum_{i=0}^nq_ix_i^2-x_{-1}x_0
                 -\sum_{i=0}^{n-1}q_{i+1}x_ix_{i+1},
 \qquad q_V=q_E|_V.
\]
The involution \(\tau_i=I+a_i\varphi_i\) has coefficients
\(\varphi_i(a_i)=-2\), \(\varphi_i(a_{i-1})=1\), and
\(\varphi_i(a_{i+1})=\beta_i\) when the latter index exists;
here \(a_{-1}=s\). The polar form is
\(B_q(x,y)=q_E(x+y)-q_E(x)-q_E(y)\).

Use the continuants of Theorem~\ref{awc:thm-weighted-continuants} and
the integral halves of Theorem~\ref{awc:thm-matching-parity}. Set
\begin{equation}\label{csp:eq-constants}
\begin{gathered}
 \rho=L_{n+1}(\beta_0,\ldots,\beta_{n-1}),\qquad
 \sigma=L_n(\beta_1,\ldots,\beta_{n-1}),\\
 \sigma'=L_n(\beta_0,\ldots,\beta_{n-2}),\qquad
 \gamma=L_{n-1}(\beta_1,\ldots,\beta_{n-2}),\qquad
 b=\prod_{i=0}^{n-1}\beta_i,\\
 H=\widehat\rho\widehat\sigma,\qquad 2H=\rho\sigma.
\end{gathered}
\end{equation}
In particular \(H\) is defined before specialization to a ring with
2-torsion. The fixed vector \(w\) of
Theorem~\ref{cbi:thm-boundary-vector} satisfies
\begin{equation}\label{csp:eq-boundary-input}
 \pi(w)=\rho,\quad \tau_iw=w,\quad
 B_q(w,-)=-\sigma\pi,\quad q_E(w)=-H.
\end{equation}
Its last two coefficients are \(1,2\), in that order, and its
\(a_0\)-coefficient is \(\sigma\). These facts, including their inverse
coefficient maps, are reused here through the identity on the named
basis. No further invariant-form or fixed-module classification is
needed.

\begin{theorem}[Centering, adjacent norms and homotheties]
\label{csp:thm-centered-sphere}
Over every commutative ring define
\[
 s_i=s+\sum_{j<i}a_j,\qquad S_i=w-\rho s_i
 \quad(0\leq i\leq n+1).
\]
Then \(S_i\in V\), and the following integral identities hold:
\begin{equation}\label{csp:eq-integral-norms}
\begin{gathered}
 \tau_i s_i=s_{i+1},\qquad \tau_iS_i=S_{i+1},\qquad q_E(s_i)=0,\\
 q_V(S_i)=H,\qquad
 q_V(S_{i+1}-S_i)=\rho^2q_i,\qquad
 q_V(S_{i+1}+S_i)=4H-\rho^2q_i\quad(0\leq i\leq n).
\end{gathered}
\end{equation}
On \(D(\rho)\) let \(c=w/\rho\). For every unit \(\lambda\), the maps
\begin{equation}\label{csp:eq-affine-inverses}
 \begin{aligned}
 p_\lambda:\pi^{-1}(\lambda)&\longrightarrow V,
       &x&\longmapsto\lambda^{-1}x-c,\\
 V&\longrightarrow\pi^{-1}(\lambda),
       &z&\longmapsto\lambda(z+c)
 \end{aligned}
\end{equation}
are inverse affine isomorphisms, equivariant for every \(\tau_i\).
In particular
\begin{equation}\label{csp:eq-centered-vertices}
 \widetilde s_i:=p_1(s_i)
  =\widetilde s_0+\sum_{j<i}a_j,
 \qquad S_i=-\rho\widetilde s_i,
 \qquad q_V(\widetilde s_i)=H/\rho^2.
\end{equation}
The inverse of the displayed scaling is multiplication by
\(-\rho^{-1}\). Restriction of \(p_1\) gives an isomorphism of affine
schemes
\begin{equation}\label{csp:eq-quadric-comparison}
 \{x\in E:\pi(x)=1, q_E(x)=0\}
       \longleftrightarrow
 \{z\in V:q_V(z)=H/\rho^2\},
 \qquad x\mapsto x-c,\quad z\mapsto z+c.
\end{equation}

Put \(M=4H-\rho^2\), the norm of the sum of the first two scaled
vertices. If 2 is a unit, their midpoint has norm \(M/4\), and their
half-difference has norm \(\rho^2/4\). For \(A\in R\) write
\(\mathcal S_A=\operatorname{Spec}R[x_0,\ldots,x_n]/(q_V-A)\).
For a unit \(\lambda\), multiplication by \(\lambda\) induces an
isomorphism \(\mathcal S_H\to\mathcal S_M\) precisely when
\(H\lambda^2=M\); its inverse is multiplication by \(\lambda^{-1}\).
The exact parameter scheme, including all nilpotent test rings, is
\begin{equation}\label{csp:eq-homothety-functor}
 \operatorname{Spec}R[\lambda,\lambda^{-1}]/(H\lambda^2-M).
\end{equation}
On \(D(H)\) its equation is \(\lambda^2=4-\rho^2/H\).
All displayed identities, maps, inverses and localized comparisons
commute with arbitrary coefficient extension.
\end{theorem}

\subsection{The rank-one terms and the inverse numerator}

Let \(e_r\) denote a coordinate column in the appropriate displayed
basis, and define
\[
 \begin{gathered}
 u=P^{-t}e_{n+1}\in E,\qquad u'=P^{-1}e_0\in F,\\
 h=P^{-1}e_1\in F,\qquad v=P^{-t}e_n\in E,\qquad
 \pi=e_0^t:E\to R,\quad \pi'=e_{n+1}^t:F\to R .
 \end{gathered}
\]
Thus \(\pi\) is the \(a_{-1}\) coefficient and \(\pi'\) is the
\(b_{n+1}\) coefficient. The dual basis formula gives
\begin{align}
 (u_0,u_1,u_{n+1})&=(\rho,\sigma,1),&
 (u'_0,u'_n,u'_{n+1})&=(1,\sigma',\rho),\label{pdm:eq-boundary-u}\\
 (h_0,h_n,h_{n+1})&=(0,\gamma,\sigma),&
 (v_0,v_1,v_{n+1})&=(\sigma',\gamma,0).\label{pdm:eq-boundary-hv}
\end{align}
At \(n=1\), the repeated positions in these lists agree.
We define the linear maps
\[
 \tau_i x=x+\langle x,b_i\rangle a_i,\qquad
 \tau'_i y=y+\langle a_i,y\rangle b_i
       \qquad(0\leq i\leq n).
\]

\subsection{The suffix vertices: preserving both scale and sign}
\label{csp:subsec-suffix}
Here we use the established boundary-transfer and inverse-numerator
maps of Theorems~\ref{pdm:thm-condensation},
\ref{pdm:thm-composition} and~\ref{pdm:thm-dual-vertices}, through their
exact common basis.
They give
\begin{equation}\label{csp:eq-suffix-input}
 \begin{gathered}
 \sigma\sigma'=b+\gamma\rho,\qquad
 t_{n+1}=\gamma w-\sigma v,\qquad
 t_i=t_{n+1}-\sigma\sum_{j=i}^n r_ja_j,\qquad
 r_j=\prod_{k=j}^{n-1}\beta_k.
 \end{gathered}
\end{equation}
The coefficients of \(t_{n+1}\) on \(s,a_0,a_{n-1},a_n\) are
\(-b,0,2\gamma-\sigma,\gamma\), respectively. At \(n=1\), the two
mentions of \(a_0\) agree because \(2\gamma-\sigma=0\).
On \(D(b\rho)\), the affine map \(p_{-b}\), with its inverse from
\eqref{csp:eq-affine-inverses}, gives
\begin{equation}\label{csp:eq-centered-suffix}
 \widetilde t_i=-b^{-1}t_i-w/\rho,
 \qquad
 \widetilde t_i=\widetilde t_{n+1}
                     +\frac{\sigma}{b}\sum_{j=i}^nr_ja_j.
\end{equation}
Its last-vertex coefficients are exactly
\begin{equation}\label{csp:eq-last-coefficients}
 \begin{aligned}
 [a_0]\widetilde t_{n+1}&=-\sigma/\rho,\\
 [a_n]\widetilde t_{n+1}&=-\gamma/b-1/\rho
                         =-\sigma\sigma'/(b\rho),\\
 [a_{n-1}]\widetilde t_{n+1}
     &=-(2\gamma-\sigma)/b-2/\rho
       =\sigma(\rho-2\sigma')/(b\rho).
 \end{aligned}
\end{equation}
Each last equality follows by substituting the first identity in
\eqref{csp:eq-suffix-input}; the minus sign before \(2\gamma-\sigma\)
changes the sign of its \(\sigma\)-term.

An identity requiring no inverse of \(b,\rho\), or \(\sigma\) is
\begin{equation}\label{csp:eq-undivided-suffix}
 Z_i:=\rho t_i+bw
   =\sigma(\sigma'w-\rho v)-\rho\sigma\sum_{j=i}^nr_ja_j.
\end{equation}
Indeed \(\rho t_{n+1}+bw=(\rho\gamma+b)w-\rho\sigma v\).
On \(D(b\rho)\), \(Z_i=-\rho b\widetilde t_i\), with inverse
\(\widetilde t_i=-Z_i/(\rho b)\). On \(D(b\rho\sigma)\), put
\(W_i=Z_i/\sigma\). Then
\begin{equation}\label{csp:eq-scaled-suffix}
 W_i=W_{n+1}-\rho\sum_{j=i}^nr_ja_j,
 \qquad W_{n+1}=\sigma'w-\rho v.
\end{equation}
Multiplication by \(\sigma\) recovers \(Z_i\). These are explicit
inverse scalings, with no division by a nonunit. They also show that
\(W_i\) has a polynomial expression before the inverses are introduced;
we do not recover \(Z_i\) from an arbitrary quotient by a nonunit.
The tensor basis maps in the preceding proof verify every scalar
extension square for these formulas.

For a concrete sign and scale check, take \(R=\mathbb Q\),
\(n=1\), \(\beta_0=1\). Then
\[
 \rho=3,\quad \sigma=\sigma'=2,\quad b=\gamma=1,
 \qquad w=3s+2a_0+a_1,\quad t_2=-s+a_1.
\]
The exact maps give
\begin{equation}\label{csp:eq-rational-witness}
 \begin{gathered}
 \widetilde s_0=-\tfrac23a_0-\tfrac13a_1,\qquad
 \widetilde s_1=\tfrac13a_0-\tfrac13a_1,\\
 \widetilde t_2=-\tfrac23a_0-\tfrac43a_1,\qquad
 W_2=a_0+2a_1,\qquad W_1=a_0-a_1.
 \end{gathered}
\end{equation}
Thus replacing the increment of \(\widetilde s_i\) by
\(-\rho^{-1}\sum a_j\), or the last increment in
\eqref{csp:eq-scaled-suffix} by \(+\rho b\sum r_ja_j\), changes the
actual vectors in this example. The exact coordinate maps above are
the comparisons with those source formulas.
~~~~

**Evidence**

~~~~text
\section{Centered coordinates and the exact sphere comparisons}
\label{csp:sec-centered}

We keep the matrix size and the ordered basis from the preceding
continuant calculations. Thus
\(E=Rs\oplus V\), \(V=\bigoplus_{i=0}^nRa_i\), \(n\geq1\),
\(\pi(s)=1\), and \(\pi(a_i)=0\). Put
\(q_i=\prod_{j<i}\beta_j\), including \(q_0=1\), and write
\[
 q_E=\sum_{i=0}^nq_ix_i^2-x_{-1}x_0
                 -\sum_{i=0}^{n-1}q_{i+1}x_ix_{i+1},
 \qquad q_V=q_E|_V.
\]
The involution \(\tau_i=I+a_i\varphi_i\) has coefficients
\(\varphi_i(a_i)=-2\), \(\varphi_i(a_{i-1})=1\), and
\(\varphi_i(a_{i+1})=\beta_i\) when the latter index exists;
here \(a_{-1}=s\). The polar form is
\(B_q(x,y)=q_E(x+y)-q_E(x)-q_E(y)\).

Use the continuants of Theorem~\ref{awc:thm-weighted-continuants} and
the integral halves of Theorem~\ref{awc:thm-matching-parity}. Set
\begin{equation}\label{csp:eq-constants}
\begin{gathered}
 \rho=L_{n+1}(\beta_0,\ldots,\beta_{n-1}),\qquad
 \sigma=L_n(\beta_1,\ldots,\beta_{n-1}),\\
 \sigma'=L_n(\beta_0,\ldots,\beta_{n-2}),\qquad
 \gamma=L_{n-1}(\beta_1,\ldots,\beta_{n-2}),\qquad
 b=\prod_{i=0}^{n-1}\beta_i,\\
 H=\widehat\rho\widehat\sigma,\qquad 2H=\rho\sigma.
\end{gathered}
\end{equation}
In particular \(H\) is defined before specialization to a ring with
2-torsion. The fixed vector \(w\) of
Theorem~\ref{cbi:thm-boundary-vector} satisfies
\begin{equation}\label{csp:eq-boundary-input}
 \pi(w)=\rho,\quad \tau_iw=w,\quad
 B_q(w,-)=-\sigma\pi,\quad q_E(w)=-H.
\end{equation}
Its last two coefficients are \(1,2\), in that order, and its
\(a_0\)-coefficient is \(\sigma\). These facts, including their inverse
coefficient maps, are reused here through the identity on the named
basis. No further invariant-form or fixed-module classification is
needed.

\begin{theorem}[Centering, adjacent norms and homotheties]
\label{csp:thm-centered-sphere}
Over every commutative ring define
\[
 s_i=s+\sum_{j<i}a_j,\qquad S_i=w-\rho s_i
 \quad(0\leq i\leq n+1).
\]
Then \(S_i\in V\), and the following integral identities hold:
\begin{equation}\label{csp:eq-integral-norms}
\begin{gathered}
 \tau_i s_i=s_{i+1},\qquad \tau_iS_i=S_{i+1},\qquad q_E(s_i)=0,\\
 q_V(S_i)=H,\qquad
 q_V(S_{i+1}-S_i)=\rho^2q_i,\qquad
 q_V(S_{i+1}+S_i)=4H-\rho^2q_i\quad(0\leq i\leq n).
\end{gathered}
\end{equation}
On \(D(\rho)\) let \(c=w/\rho\). For every unit \(\lambda\), the maps
\begin{equation}\label{csp:eq-affine-inverses}
 \begin{aligned}
 p_\lambda:\pi^{-1}(\lambda)&\longrightarrow V,
       &x&\longmapsto\lambda^{-1}x-c,\\
 V&\longrightarrow\pi^{-1}(\lambda),
       &z&\longmapsto\lambda(z+c)
 \end{aligned}
\end{equation}
are inverse affine isomorphisms, equivariant for every \(\tau_i\).
In particular
\begin{equation}\label{csp:eq-centered-vertices}
 \widetilde s_i:=p_1(s_i)
  =\widetilde s_0+\sum_{j<i}a_j,
 \qquad S_i=-\rho\widetilde s_i,
 \qquad q_V(\widetilde s_i)=H/\rho^2.
\end{equation}
The inverse of the displayed scaling is multiplication by
\(-\rho^{-1}\). Restriction of \(p_1\) gives an isomorphism of affine
schemes
\begin{equation}\label{csp:eq-quadric-comparison}
 \{x\in E:\pi(x)=1, q_E(x)=0\}
       \longleftrightarrow
 \{z\in V:q_V(z)=H/\rho^2\},
 \qquad x\mapsto x-c,\quad z\mapsto z+c.
\end{equation}

Put \(M=4H-\rho^2\), the norm of the sum of the first two scaled
vertices. If 2 is a unit, their midpoint has norm \(M/4\), and their
half-difference has norm \(\rho^2/4\). For \(A\in R\) write
\(\mathcal S_A=\operatorname{Spec}R[x_0,\ldots,x_n]/(q_V-A)\).
For a unit \(\lambda\), multiplication by \(\lambda\) induces an
isomorphism \(\mathcal S_H\to\mathcal S_M\) precisely when
\(H\lambda^2=M\); its inverse is multiplication by \(\lambda^{-1}\).
The exact parameter scheme, including all nilpotent test rings, is
\begin{equation}\label{csp:eq-homothety-functor}
 \operatorname{Spec}R[\lambda,\lambda^{-1}]/(H\lambda^2-M).
\end{equation}
On \(D(H)\) its equation is \(\lambda^2=4-\rho^2/H\).
All displayed identities, maps, inverses and localized comparisons
commute with arbitrary coefficient extension.
\end{theorem}

\subsection{The rank-one terms and the inverse numerator}

Let \(e_r\) denote a coordinate column in the appropriate displayed
basis, and define
\[
 \begin{gathered}
 u=P^{-t}e_{n+1}\in E,\qquad u'=P^{-1}e_0\in F,\\
 h=P^{-1}e_1\in F,\qquad v=P^{-t}e_n\in E,\qquad
 \pi=e_0^t:E\to R,\quad \pi'=e_{n+1}^t:F\to R .
 \end{gathered}
\]
Thus \(\pi\) is the \(a_{-1}\) coefficient and \(\pi'\) is the
\(b_{n+1}\) coefficient. The dual basis formula gives
\begin{align}
 (u_0,u_1,u_{n+1})&=(\rho,\sigma,1),&
 (u'_0,u'_n,u'_{n+1})&=(1,\sigma',\rho),\label{pdm:eq-boundary-u}\\
 (h_0,h_n,h_{n+1})&=(0,\gamma,\sigma),&
 (v_0,v_1,v_{n+1})&=(\sigma',\gamma,0).\label{pdm:eq-boundary-hv}
\end{align}
At \(n=1\), the repeated positions in these lists agree.
We define the linear maps
\[
 \tau_i x=x+\langle x,b_i\rangle a_i,\qquad
 \tau'_i y=y+\langle a_i,y\rangle b_i
       \qquad(0\leq i\leq n).
\]

\subsection{The suffix vertices: preserving both scale and sign}
\label{csp:subsec-suffix}
Here we use the established boundary-transfer and inverse-numerator
maps of Theorems~\ref{pdm:thm-condensation},
\ref{pdm:thm-composition} and~\ref{pdm:thm-dual-vertices}, through their
exact common basis.
They give
\begin{equation}\label{csp:eq-suffix-input}
 \begin{gathered}
 \sigma\sigma'=b+\gamma\rho,\qquad
 t_{n+1}=\gamma w-\sigma v,\qquad
 t_i=t_{n+1}-\sigma\sum_{j=i}^n r_ja_j,\qquad
 r_j=\prod_{k=j}^{n-1}\beta_k.
 \end{gathered}
\end{equation}
The coefficients of \(t_{n+1}\) on \(s,a_0,a_{n-1},a_n\) are
\(-b,0,2\gamma-\sigma,\gamma\), respectively. At \(n=1\), the two
mentions of \(a_0\) agree because \(2\gamma-\sigma=0\).
On \(D(b\rho)\), the affine map \(p_{-b}\), with its inverse from
\eqref{csp:eq-affine-inverses}, gives
\begin{equation}\label{csp:eq-centered-suffix}
 \widetilde t_i=-b^{-1}t_i-w/\rho,
 \qquad
 \widetilde t_i=\widetilde t_{n+1}
                     +\frac{\sigma}{b}\sum_{j=i}^nr_ja_j.
\end{equation}
Its last-vertex coefficients are exactly
\begin{equation}\label{csp:eq-last-coefficients}
 \begin{aligned}
 [a_0]\widetilde t_{n+1}&=-\sigma/\rho,\\
 [a_n]\widetilde t_{n+1}&=-\gamma/b-1/\rho
                         =-\sigma\sigma'/(b\rho),\\
 [a_{n-1}]\widetilde t_{n+1}
     &=-(2\gamma-\sigma)/b-2/\rho
       =\sigma(\rho-2\sigma')/(b\rho).
 \end{aligned}
\end{equation}
Each last equality follows by substituting the first identity in
\eqref{csp:eq-suffix-input}; the minus sign before \(2\gamma-\sigma\)
changes the sign of its \(\sigma\)-term.

An identity requiring no inverse of \(b,\rho\), or \(\sigma\) is
\begin{equation}\label{csp:eq-undivided-suffix}
 Z_i:=\rho t_i+bw
   =\sigma(\sigma'w-\rho v)-\rho\sigma\sum_{j=i}^nr_ja_j.
\end{equation}
Indeed \(\rho t_{n+1}+bw=(\rho\gamma+b)w-\rho\sigma v\).
On \(D(b\rho)\), \(Z_i=-\rho b\widetilde t_i\), with inverse
\(\widetilde t_i=-Z_i/(\rho b)\). On \(D(b\rho\sigma)\), put
\(W_i=Z_i/\sigma\). Then
\begin{equation}\label{csp:eq-scaled-suffix}
 W_i=W_{n+1}-\rho\sum_{j=i}^nr_ja_j,
 \qquad W_{n+1}=\sigma'w-\rho v.
\end{equation}
Multiplication by \(\sigma\) recovers \(Z_i\). These are explicit
inverse scalings, with no division by a nonunit. They also show that
\(W_i\) has a polynomial expression before the inverses are introduced;
we do not recover \(Z_i\) from an arbitrary quotient by a nonunit.
The tensor basis maps in the preceding proof verify every scalar
extension square for these formulas.

For a concrete sign and scale check, take \(R=\mathbb Q\),
\(n=1\), \(\beta_0=1\). Then
\[
 \rho=3,\quad \sigma=\sigma'=2,\quad b=\gamma=1,
 \qquad w=3s+2a_0+a_1,\quad t_2=-s+a_1.
\]
The exact maps give
\begin{equation}\label{csp:eq-rational-witness}
 \begin{gathered}
 \widetilde s_0=-\tfrac23a_0-\tfrac13a_1,\qquad
 \widetilde s_1=\tfrac13a_0-\tfrac13a_1,\\
 \widetilde t_2=-\tfrac23a_0-\tfrac43a_1,\qquad
 W_2=a_0+2a_1,\qquad W_1=a_0-a_1.
 \end{gathered}
\end{equation}
Thus replacing the increment of \(\widetilde s_i\) by
\(-\rho^{-1}\sum a_j\), or the last increment in
\eqref{csp:eq-scaled-suffix} by \(+\rho b\sum r_ja_j\), changes the
actual vectors in this example. The exact coordinate maps above are
the comparisons with those source formulas.
~~~~

**Scope**  
What still holds: The literal physical71 translated increment and scaled suffix formulas are false as stated. The complete shared theorem proves integral and affine coordinate maps, all inverse scalings, exact localized suffix coefficients, adjacent norms and arbitrary coefficient extension; physical78 already corrects the translated increment and retains its chronology.

**Attribution**  
No local71/13 transcript was found. Historical checks72/checks71, programs, outputs, decided-reading files and audits were not opened or rerun. Check events recorded: independent re-proof; targeted proof check; used and rechecked in this run. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C72-SF\_CENTERED\_COORDINATES

## T4-IV-SF-C72-SF_CENTERED_INVARIANTS

**Documented** · The invariant line on \\(D(\\rho)\\) is proved through the existing ambient classification and fixed-vector splitting, with inverse pullback/restriction and coefficient extraction. The boundary example retains the necessary \\(x\_0x\_1\\) term corrected in the current statement packet before author fixation. No new whole invariant-classification proof or formal environment is counted.

Cote72 physical73,74; folios one less

*Version*  
Complete originalPDF and supplied72 French; original working stages and unresolved glyphs retained

**Reading or claim**

~~~~text
\subsubsection*{The invariant line with its centering hypothesis}
\label{csp:sf-centered-invariants}
Physical73 of cote72 says that the invariant quadratic forms constitute
a locally free module of rank one and normalizes by \(q_V(a_0)=1\).
Physical74 repeats the condition that the center is finite in every
fiber, explicitly identifies it with invertibility of \(\rho\), and
lists the pinned linear data
\cite{GrothCote72}. The preceding cancelled
paragraphs and altered notation are retained as working stages; the
current statement does not discard that unit hypothesis.

The exact mathematical comparison is
\eqref{csp:eq-pullback-form}: pullback by \(p\) sends \(cq_V\) to
\(c(q_E+H\rho^{-2}\pi^2)\), and restriction to \(V\) is its inverse.
Evaluation on \(w\) gives precisely the coefficient graph described in
\S\ref{csp:subsec-invariant-reuse}. This proves the claimed line
through the already completed ambient classification and splitting,
without adding another whole invariant-classification event.
The characteristic-two example there lies outside the specified unit
locus and gives its exact three operators and extra invariant.

The initial current statement packet accidentally omitted the term
\(x_0x_1\) from that additional boundary polynomial. The separate
checker detected its nonzero transformation defect before either
current author proof was fixed, and the corrected polynomial was
accepted and printed. This is a correction to the current packet,
not an error attributed to Grothendieck. The complete comparison
subsequently agreed. The older dossier assessment
\cite{PriorCenteredInvariantLineC7} gives a proof-sketch status and
mentions earlier human literature; those inherited proofs and their
search audit were not opened for this block. The present primary scope
is the two full originals73--74 and their full supplied transcripts,
actually read by00:38:42.967517 UTC on14 December2026. Historical
individual author, model and mode remain unspecified.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The invariant line with its centering hypothesis}
\label{csp:sf-centered-invariants}
Physical73 of cote72 says that the invariant quadratic forms constitute
a locally free module of rank one and normalizes by \(q_V(a_0)=1\).
Physical74 repeats the condition that the center is finite in every
fiber, explicitly identifies it with invertibility of \(\rho\), and
lists the pinned linear data
\cite{GrothCote72}. The preceding cancelled
paragraphs and altered notation are retained as working stages; the
current statement does not discard that unit hypothesis.

The exact mathematical comparison is
\eqref{csp:eq-pullback-form}: pullback by \(p\) sends \(cq_V\) to
\(c(q_E+H\rho^{-2}\pi^2)\), and restriction to \(V\) is its inverse.
Evaluation on \(w\) gives precisely the coefficient graph described in
\S\ref{csp:subsec-invariant-reuse}. This proves the claimed line
through the already completed ambient classification and splitting,
without adding another whole invariant-classification event.
The characteristic-two example there lies outside the specified unit
locus and gives its exact three operators and extra invariant.

The initial current statement packet accidentally omitted the term
\(x_0x_1\) from that additional boundary polynomial. The separate
checker detected its nonzero transformation defect before either
current author proof was fixed, and the corrected polynomial was
accepted and printed. This is a correction to the current packet,
not an error attributed to Grothendieck. The complete comparison
subsequently agreed. The older dossier assessment
\cite{PriorCenteredInvariantLineC7} gives a proof-sketch status and
mentions earlier human literature; those inherited proofs and their
search audit were not opened for this block. The present primary scope
is the two full originals73--74 and their full supplied transcripts,
actually read by00:38:42.967517 UTC on14 December2026. Historical
individual author, model and mode remain unspecified.

\section{Centered coordinates and the exact sphere comparisons}
\label{csp:sec-centered}

We keep the matrix size and the ordered basis from the preceding
continuant calculations. Thus
\(E=Rs\oplus V\), \(V=\bigoplus_{i=0}^nRa_i\), \(n\geq1\),
\(\pi(s)=1\), and \(\pi(a_i)=0\). Put
\(q_i=\prod_{j<i}\beta_j\), including \(q_0=1\), and write
\[
 q_E=\sum_{i=0}^nq_ix_i^2-x_{-1}x_0
                 -\sum_{i=0}^{n-1}q_{i+1}x_ix_{i+1},
 \qquad q_V=q_E|_V.
\]
The involution \(\tau_i=I+a_i\varphi_i\) has coefficients
\(\varphi_i(a_i)=-2\), \(\varphi_i(a_{i-1})=1\), and
\(\varphi_i(a_{i+1})=\beta_i\) when the latter index exists;
here \(a_{-1}=s\). The polar form is
\(B_q(x,y)=q_E(x+y)-q_E(x)-q_E(y)\).

Use the continuants of Theorem~\ref{awc:thm-weighted-continuants} and
the integral halves of Theorem~\ref{awc:thm-matching-parity}. Set
\begin{equation}\label{csp:eq-constants}
\begin{gathered}
 \rho=L_{n+1}(\beta_0,\ldots,\beta_{n-1}),\qquad
 \sigma=L_n(\beta_1,\ldots,\beta_{n-1}),\\
 \sigma'=L_n(\beta_0,\ldots,\beta_{n-2}),\qquad
 \gamma=L_{n-1}(\beta_1,\ldots,\beta_{n-2}),\qquad
 b=\prod_{i=0}^{n-1}\beta_i,\\
 H=\widehat\rho\widehat\sigma,\qquad 2H=\rho\sigma.
\end{gathered}
\end{equation}
In particular \(H\) is defined before specialization to a ring with
2-torsion. The fixed vector \(w\) of
Theorem~\ref{cbi:thm-boundary-vector} satisfies
\begin{equation}\label{csp:eq-boundary-input}
 \pi(w)=\rho,\quad \tau_iw=w,\quad
 B_q(w,-)=-\sigma\pi,\quad q_E(w)=-H.
\end{equation}
Its last two coefficients are \(1,2\), in that order, and its
\(a_0\)-coefficient is \(\sigma\). These facts, including their inverse
coefficient maps, are reused here through the identity on the named
basis. No further invariant-form or fixed-module classification is
needed.

\subsection{Centered invariant forms through the existing ambient map}
\label{csp:subsec-invariant-reuse}
On \(D(\rho)\), the projection \(p=I-w\pi/\rho\) is equivariant.
A direct expansion using \eqref{csp:eq-boundary-input} gives
\begin{equation}\label{csp:eq-pullback-form}
 q_V(px)=q_E(x)+H\rho^{-2}\pi(x)^2.
\end{equation}
For an invariant quadratic polynomial \(Q\) on \(V\), the pullback
\(Q\circ p\) is therefore an ambient invariant. Theorem
\ref{awc:thm-ambient-invariants} expresses it uniquely as
\(u\pi^2+cq_E\), with \(c=Q(a_0)\). Since \(pw=0\), its value on
\(w\) is zero, so
\[
 u\rho^2-cH=0,\qquad u=cH\rho^{-2}.
\]
Restriction to \(V\) gives \(Q=cq_V\). Conversely this form is
invariant and its pullback is exactly
\(c(q_E+H\rho^{-2}\pi^2)\). Restriction and pullback have identity
composites on these displayed forms; the coefficient extraction has
inverse \(c\mapsto cq_V\). The vanishing-on-\(w\) subfunctor of
ambient invariants is thus exactly the graph
\((u,c)=(cH\rho^{-2},c)\). These are the actual maps of the previously
proved ambient classification and splitting, with coefficients
substituted after arbitrary base change. They do not add a second
classification theorem.

The unit domain matters. Over \(\mathbb F_2\), take \(n=2\) and
\((\beta_0,\beta_1)=(0,1)\). On \(V\), the three operators are
\[
 \tau_0(x_0,x_1,x_2)=(x_0,x_1,x_2),\quad
 \tau_1(x_0,x_1,x_2)=(x_0,x_1+x_0+x_2,x_2),\quad
 \tau_2(x_0,x_1,x_2)=(x_0,x_1,x_2+x_1).
\]
Here \(\rho=0\), \(q_V=x_0^2\), while
\[
 Q_*=x_1^2+x_2^2+x_0x_1+x_1x_2
\]
is also invariant. Under \(\tau_1\), the change is
\((x_0+x_2)^2+x_0(x_0+x_2)+(x_0+x_2)x_2=0\).
Under \(\tau_2\), the two changes are \(x_1^2\) and \(x_1^2\),
whose sum is zero. It is fixed by \(\tau_0=I\). Finally
\(Q_*(a_0)=0\) and \(Q_*(a_1)=1\), so coefficient extraction on
\(a_0\) cannot classify all invariants on this boundary.
~~~~

**Evidence**

~~~~text
\section{Centered coordinates and the exact sphere comparisons}
\label{csp:sec-centered}

We keep the matrix size and the ordered basis from the preceding
continuant calculations. Thus
\(E=Rs\oplus V\), \(V=\bigoplus_{i=0}^nRa_i\), \(n\geq1\),
\(\pi(s)=1\), and \(\pi(a_i)=0\). Put
\(q_i=\prod_{j<i}\beta_j\), including \(q_0=1\), and write
\[
 q_E=\sum_{i=0}^nq_ix_i^2-x_{-1}x_0
                 -\sum_{i=0}^{n-1}q_{i+1}x_ix_{i+1},
 \qquad q_V=q_E|_V.
\]
The involution \(\tau_i=I+a_i\varphi_i\) has coefficients
\(\varphi_i(a_i)=-2\), \(\varphi_i(a_{i-1})=1\), and
\(\varphi_i(a_{i+1})=\beta_i\) when the latter index exists;
here \(a_{-1}=s\). The polar form is
\(B_q(x,y)=q_E(x+y)-q_E(x)-q_E(y)\).

Use the continuants of Theorem~\ref{awc:thm-weighted-continuants} and
the integral halves of Theorem~\ref{awc:thm-matching-parity}. Set
\begin{equation}\label{csp:eq-constants}
\begin{gathered}
 \rho=L_{n+1}(\beta_0,\ldots,\beta_{n-1}),\qquad
 \sigma=L_n(\beta_1,\ldots,\beta_{n-1}),\\
 \sigma'=L_n(\beta_0,\ldots,\beta_{n-2}),\qquad
 \gamma=L_{n-1}(\beta_1,\ldots,\beta_{n-2}),\qquad
 b=\prod_{i=0}^{n-1}\beta_i,\\
 H=\widehat\rho\widehat\sigma,\qquad 2H=\rho\sigma.
\end{gathered}
\end{equation}
In particular \(H\) is defined before specialization to a ring with
2-torsion. The fixed vector \(w\) of
Theorem~\ref{cbi:thm-boundary-vector} satisfies
\begin{equation}\label{csp:eq-boundary-input}
 \pi(w)=\rho,\quad \tau_iw=w,\quad
 B_q(w,-)=-\sigma\pi,\quad q_E(w)=-H.
\end{equation}
Its last two coefficients are \(1,2\), in that order, and its
\(a_0\)-coefficient is \(\sigma\). These facts, including their inverse
coefficient maps, are reused here through the identity on the named
basis. No further invariant-form or fixed-module classification is
needed.

\subsection{Centered invariant forms through the existing ambient map}
\label{csp:subsec-invariant-reuse}
On \(D(\rho)\), the projection \(p=I-w\pi/\rho\) is equivariant.
A direct expansion using \eqref{csp:eq-boundary-input} gives
\begin{equation}\label{csp:eq-pullback-form}
 q_V(px)=q_E(x)+H\rho^{-2}\pi(x)^2.
\end{equation}
For an invariant quadratic polynomial \(Q\) on \(V\), the pullback
\(Q\circ p\) is therefore an ambient invariant. Theorem
\ref{awc:thm-ambient-invariants} expresses it uniquely as
\(u\pi^2+cq_E\), with \(c=Q(a_0)\). Since \(pw=0\), its value on
\(w\) is zero, so
\[
 u\rho^2-cH=0,\qquad u=cH\rho^{-2}.
\]
Restriction to \(V\) gives \(Q=cq_V\). Conversely this form is
invariant and its pullback is exactly
\(c(q_E+H\rho^{-2}\pi^2)\). Restriction and pullback have identity
composites on these displayed forms; the coefficient extraction has
inverse \(c\mapsto cq_V\). The vanishing-on-\(w\) subfunctor of
ambient invariants is thus exactly the graph
\((u,c)=(cH\rho^{-2},c)\). These are the actual maps of the previously
proved ambient classification and splitting, with coefficients
substituted after arbitrary base change. They do not add a second
classification theorem.

The unit domain matters. Over \(\mathbb F_2\), take \(n=2\) and
\((\beta_0,\beta_1)=(0,1)\). On \(V\), the three operators are
\[
 \tau_0(x_0,x_1,x_2)=(x_0,x_1,x_2),\quad
 \tau_1(x_0,x_1,x_2)=(x_0,x_1+x_0+x_2,x_2),\quad
 \tau_2(x_0,x_1,x_2)=(x_0,x_1,x_2+x_1).
\]
Here \(\rho=0\), \(q_V=x_0^2\), while
\[
 Q_*=x_1^2+x_2^2+x_0x_1+x_1x_2
\]
is also invariant. Under \(\tau_1\), the change is
\((x_0+x_2)^2+x_0(x_0+x_2)+(x_0+x_2)x_2=0\).
Under \(\tau_2\), the two changes are \(x_1^2\) and \(x_1^2\),
whose sum is zero. It is fixed by \(\tau_0=I\). Finally
\(Q_*(a_0)=0\) and \(Q_*(a_1)=1\), so coefficient extraction on
\(a_0\) cannot classify all invariants on this boundary.
~~~~

**Scope**

~~~~text
What still holds: The invariant line on \(D(\rho)\) is proved through the existing ambient classification and fixed-vector splitting, with inverse pullback/restriction and coefficient extraction. The boundary example retains the necessary \(x_0x_1\) term corrected in the current statement packet before author fixation. No new whole invariant-classification proof or formal environment is counted.
~~~~

**Attribution**  
No local71/13 transcript was found. Historical checks72/checks71, programs, outputs, decided-reading files and audits were not opened or rerun. Check events recorded: targeted proof check; used and rechecked in this run. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C72-SF\_CENTERED\_INVARIANTS
