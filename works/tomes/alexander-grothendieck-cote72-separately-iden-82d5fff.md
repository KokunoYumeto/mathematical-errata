# Alexander Grothendieck, cote72; separately identified supplied dossier and bounded Stacks inputs

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

5 documented

## T4-IV-SF-C72-SF_REPRESENTED_DESCENT

**Documented** · represented quotient and explicit twisted-group transport

Cote72 physical12--13,89--91; represented quotient and torsor stages

*Version*  
Complete113-page primaryPDF and supplied French text; exact cancelled and unfinished source stages retained

**Reading or claim**

~~~~text
\subsubsection*{The represented quotient and the inverse transport maps}
\label{qrd:sf-represented-descent}

Physical12 explicitly retains representations factoring through
its quotient, and physical13 proposes reconstruction by torsors.
Physical89--91 supplies the surrounding adapted-flag torsor
discussion, including sections that may coincide.
The full primary images and transcripts were read; the
ambiguous group indices and the unfinished broader source
formulation are not silently selected.
The earlier assessment records the representation condition
\cite{PriorRepresentedDescentC7}.

Theorem~\ref{qrd:thm-represented-descent} supplies the exact
functors and inverse maps for finite locally free objects
with specified tensors. Inflation has precisely the
objects with trivial kernel action as its essential image;
the inverse quotient action is independent of every local
lift. The printed free-group representation exhibits a
specific nontrivial kernel action and is used in this
representation category only.
Transport by a \(Q\)-torsor has acting group
\(Q_P=P\times^Q Q\), with its displayed conjugation
relation. Both inverse bitorsor maps, all arrows, and the
module, tensor, unit, dual and base-change comparisons
are proved. The automorphism torsor preserves the already
specified action by its definition; both uses of torsors
are thereby related by their actual action maps.

Effective module descent is the human input
\cite{StacksDescent023NC7}; the torsor definition is
\cite{StacksTorsorsQuadraticC7}. The earlier repeated-index
finding in the descent proof remains at
p.~\pageref{ntc:sf-descent-index}; the present reuse creates
no duplicate source finding. We credit Grothendieck's
construction, those human inputs and the earlier supplied
assessments separately. The complete present inverse-map
proofs and coefficient/kernel calculations are by
GPT-6 Astra (OpenAI), ChatGPT Pro mode.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The represented quotient and the inverse transport maps}
\label{qrd:sf-represented-descent}

Physical12 explicitly retains representations factoring through
its quotient, and physical13 proposes reconstruction by torsors.
Physical89--91 supplies the surrounding adapted-flag torsor
discussion, including sections that may coincide.
The full primary images and transcripts were read; the
ambiguous group indices and the unfinished broader source
formulation are not silently selected.
The earlier assessment records the representation condition
\cite{PriorRepresentedDescentC7}.

Theorem~\ref{qrd:thm-represented-descent} supplies the exact
functors and inverse maps for finite locally free objects
with specified tensors. Inflation has precisely the
objects with trivial kernel action as its essential image;
the inverse quotient action is independent of every local
lift. The printed free-group representation exhibits a
specific nontrivial kernel action and is used in this
representation category only.
Transport by a \(Q\)-torsor has acting group
\(Q_P=P\times^Q Q\), with its displayed conjugation
relation. Both inverse bitorsor maps, all arrows, and the
module, tensor, unit, dual and base-change comparisons
are proved. The automorphism torsor preserves the already
specified action by its definition; both uses of torsors
are thereby related by their actual action maps.

Effective module descent is the human input
\cite{StacksDescent023NC7}; the torsor definition is
\cite{StacksTorsorsQuadraticC7}. The earlier repeated-index
finding in the descent proof remains at
p.~\pageref{ntc:sf-descent-index}; the present reuse creates
no duplicate source finding. We credit Grothendieck's
construction, those human inputs and the earlier supplied
assessments separately. The complete present inverse-map
proofs and coefficient/kernel calculations are by
GPT-6 Astra (OpenAI), ChatGPT Pro mode.

\subsection{Forms and transport through the represented quotient}

We work on the fppf site. Our objects here are finite locally
free modules with specified tensors and group actions; arrows
are isomorphisms preserving all this data. A tuple of modules
is allowed for tensors with distinct source and target bundles.
The contracted product of a right torsor \(P\) and a left
object \(X\) uses the relation \([ph,x]=[p,hx]\).
The effective module descent used below is
\cite{StacksDescent023NC7}; the specified tensors and actions
descend through the same transition maps. We use the torsor
definition in \cite{StacksTorsorsQuadraticC7}.

\begin{theorem}[Forms, quotient actions and the inverse bitorsor transport]
\label{qrd:thm-represented-descent}
For a fixed object \(X_0\), put
\(H=\underline{\operatorname{Aut}}(X_0)\).
The following are inverse equivalences:
\[
 T\longmapsto T\times^H X_0,\qquad
 X\longmapsto\underline{\operatorname{Isom}}(X_0,X),
\]
between right \(H\)-torsors and objects fppf locally
isomorphic to \(X_0\). The right action on the latter
is precomposition.

For a surjection of group sheaves \(\Gamma\to Q\)
with kernel \(N\), inflation on represented objects
is fully faithful. Its essential image is exactly
the objects on which \(N\) acts identically.
The inverse action sends a local quotient class to
the action of any local lift.

For a right \(Q\)-torsor \(P\), set
\(Q_P=P\times^Q Q\), with the conjugation action on
the second factor. Then \(P\) is a
\((Q_P,Q)\)-bitorsor, and there are inverse equivalences
\begin{equation}
 X\longmapsto P\times^Q X,\qquad
 Y\longmapsto P^{\mathrm{op}}\times^{Q_P}Y
 \label{qrd:eq-bitorsor}
\end{equation}
between \(Q\)-objects and \(Q_P\)-objects.
The actions on \(P^{\mathrm{op}}\) are
\[
 q\,p^{\mathrm{op}}=(pq^{-1})^{\mathrm{op}},\qquad
 p^{\mathrm{op}}h=(h^{-1}p)^{\mathrm{op}}.
\]
All equivalences include the specified tensors, their
inverse isomorphisms, all action-compatible arrows and
arbitrary base changes.
\end{theorem}
~~~~

**Evidence**

~~~~text
\subsection{Forms and transport through the represented quotient}

We work on the fppf site. Our objects here are finite locally
free modules with specified tensors and group actions; arrows
are isomorphisms preserving all this data. A tuple of modules
is allowed for tensors with distinct source and target bundles.
The contracted product of a right torsor \(P\) and a left
object \(X\) uses the relation \([ph,x]=[p,hx]\).
The effective module descent used below is
\cite{StacksDescent023NC7}; the specified tensors and actions
descend through the same transition maps. We use the torsor
definition in \cite{StacksTorsorsQuadraticC7}.

\begin{theorem}[Forms, quotient actions and the inverse bitorsor transport]
\label{qrd:thm-represented-descent}
For a fixed object \(X_0\), put
\(H=\underline{\operatorname{Aut}}(X_0)\).
The following are inverse equivalences:
\[
 T\longmapsto T\times^H X_0,\qquad
 X\longmapsto\underline{\operatorname{Isom}}(X_0,X),
\]
between right \(H\)-torsors and objects fppf locally
isomorphic to \(X_0\). The right action on the latter
is precomposition.

For a surjection of group sheaves \(\Gamma\to Q\)
with kernel \(N\), inflation on represented objects
is fully faithful. Its essential image is exactly
the objects on which \(N\) acts identically.
The inverse action sends a local quotient class to
the action of any local lift.

For a right \(Q\)-torsor \(P\), set
\(Q_P=P\times^Q Q\), with the conjugation action on
the second factor. Then \(P\) is a
\((Q_P,Q)\)-bitorsor, and there are inverse equivalences
\begin{equation}
 X\longmapsto P\times^Q X,\qquad
 Y\longmapsto P^{\mathrm{op}}\times^{Q_P}Y
 \label{qrd:eq-bitorsor}
\end{equation}
between \(Q\)-objects and \(Q_P\)-objects.
The actions on \(P^{\mathrm{op}}\) are
\[
 q\,p^{\mathrm{op}}=(pq^{-1})^{\mathrm{op}},\qquad
 p^{\mathrm{op}}h=(h^{-1}p)^{\mathrm{op}}.
\]
All equivalences include the specified tensors, their
inverse isomorphisms, all action-compatible arrows and
arbitrary base changes.
\end{theorem}
~~~~

**Scope**  
What still holds: The defined finite-locally-free tensor/action groupoids have the exact torsor-of-forms equivalence, quotient-action essential image and inverse bitorsor transport, including the twisted acting group, tensor structures and arbitrary pullbacks. The free-group witness proves only its precise representation-descent failure; no unstated geometric equivalence is asserted.

**Attribution**  
Individual-image clocks were not captured. Two later crop returns were truncated and receive no view credit. Check events recorded: independent re-proof; targeted proof check; used and rechecked in this run. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C72-SF\_REPRESENTED\_DESCENT

## T4-IV-SF-C72-SF_POLAR_PAIR

**Documented** · exact restriction/polar comparisons with characteristic-two witness

Cote72 physical4--5,11; successive restriction and polar conditions

*Version*  
Complete113-page primaryPDF and supplied French text; exact cancelled and unfinished source stages retained

**Reading or claim**

~~~~text
\subsubsection*{The pairing, its polar map and the quadric equations}
\label{qrd:sf-polar-pair}

Physical11 first treats restriction from the annihilator of the
marked vector to the dual of the marked hyperplane, using
\(\rho=\ell(p)\); it then states a separate unit condition on
its parameter \(\beta\) for the quadratic comparison.
The earlier assessment retains these conditions but does not
supply their inverse formulas \cite{PriorPolarPairsC7}.
Proposition~\ref{qrd:prop-polar-pair} prints
\(r^{-1}(\lambda)=\lambda(1-p\ell/\rho)\), its two composites,
and the polar inverse pair \(r^{-1}b_Q,b_Q^{-1}r\).
The exact sequence~\eqref{qrd:eq-pairing-exact} computes the
kernel and cokernel without that localization.

For the second quadratic form the actual equation
\(Q'\phi=uQ\), with \(u\) a unit, gives equality of the
vanishing ideals. Our proof retains that equation.
The two affine charts for \(x_0^2+x_1x_2=0\) in
characteristic two prove smoothness and display the
nonzero polar kernel at the same time; the given polar map
therefore has no linear inverse in that example.
The point with coordinates \([1:0:0]\) has nonzero quadratic
value, which proves the stated assertion about that explicit
ambient embedding. We make no claim excluding other
mathematical correspondences.
The line/dual-quotient convention is the explicit double-dual
comparison following the opening definition
\cite{StacksProjectiveLinesQuadraticC7}.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The pairing, its polar map and the quadric equations}
\label{qrd:sf-polar-pair}

Physical11 first treats restriction from the annihilator of the
marked vector to the dual of the marked hyperplane, using
\(\rho=\ell(p)\); it then states a separate unit condition on
its parameter \(\beta\) for the quadratic comparison.
The earlier assessment retains these conditions but does not
supply their inverse formulas \cite{PriorPolarPairsC7}.
Proposition~\ref{qrd:prop-polar-pair} prints
\(r^{-1}(\lambda)=\lambda(1-p\ell/\rho)\), its two composites,
and the polar inverse pair \(r^{-1}b_Q,b_Q^{-1}r\).
The exact sequence~\eqref{qrd:eq-pairing-exact} computes the
kernel and cokernel without that localization.

For the second quadratic form the actual equation
\(Q'\phi=uQ\), with \(u\) a unit, gives equality of the
vanishing ideals. Our proof retains that equation.
The two affine charts for \(x_0^2+x_1x_2=0\) in
characteristic two prove smoothness and display the
nonzero polar kernel at the same time; the given polar map
therefore has no linear inverse in that example.
The point with coordinates \([1:0:0]\) has nonzero quadratic
value, which proves the stated assertion about that explicit
ambient embedding. We make no claim excluding other
mathematical correspondences.
The line/dual-quotient convention is the explicit double-dual
comparison following the opening definition
\cite{StacksProjectiveLinesQuadraticC7}.

Throughout, \(\mathbf P_{\mathrm{lin}}(E)\) parametrizes locally
direct lines in \(E\). In the quotient convention it is
\(\mathbf P(E^\vee)\): dualizing a locally direct line
\(A\hookrightarrow E\) gives \(E^\vee\twoheadrightarrow A^\vee\);
dualizing that quotient recovers the line. These inverse operations
also specify the arrows and commute with every base change.

\begin{proposition}[The exact projective-pair comparison]
\label{qrd:prop-polar-pair}
Let \(E\) be finite locally free of rank at least two,
let \(p:\mathcal O_S\hookrightarrow E\) specify a locally
direct line, and let \(\ell:E\twoheadrightarrow\mathcal O_S\)
be surjective. Set
\[
 \rho=\ell(p),\qquad V=\ker\ell,\qquad
 V'=\{\alpha\in E^\vee:\alpha(p)=0\}.
\]
Restriction \(r:V'\to V^\vee\) is an isomorphism precisely
on \(D(\rho)\). On this open its inverse is
\begin{equation}
 r^{-1}(\lambda)=\lambda\circ(1-p\ell/\rho).
 \label{qrd:eq-pairing-inverse}
\end{equation}
For a quadratic form \(Q\) on \(V\) with invertible polar
map \(b_Q:V\to V^\vee\), put
\[
 \phi=r^{-1}b_Q,\qquad
 \phi^{-1}=b_Q^{-1}r,\qquad
 Q^\vee=Q\circ\phi^{-1}.
\]
Projectivizing these two inverse linear maps gives inverse
isomorphisms of
\[
 (\mathbf P_{\mathrm{lin}}V,Z(Q))
 \quad\text{and}\quad
 (\mathbf P_{\mathrm{lin}}V',Z(Q^\vee)).
\]
An explicitly specified form \(Q'\) with
\(Q'\phi=uQ\), \(u\) invertible, has the same asserted
zero-quadric comparison. These formulas are natural under
isomorphisms preserving the displayed data and under arbitrary
base changes.
\end{proposition}
~~~~

**Evidence**

~~~~text
Throughout, \(\mathbf P_{\mathrm{lin}}(E)\) parametrizes locally
direct lines in \(E\). In the quotient convention it is
\(\mathbf P(E^\vee)\): dualizing a locally direct line
\(A\hookrightarrow E\) gives \(E^\vee\twoheadrightarrow A^\vee\);
dualizing that quotient recovers the line. These inverse operations
also specify the arrows and commute with every base change.

\begin{proposition}[The exact projective-pair comparison]
\label{qrd:prop-polar-pair}
Let \(E\) be finite locally free of rank at least two,
let \(p:\mathcal O_S\hookrightarrow E\) specify a locally
direct line, and let \(\ell:E\twoheadrightarrow\mathcal O_S\)
be surjective. Set
\[
 \rho=\ell(p),\qquad V=\ker\ell,\qquad
 V'=\{\alpha\in E^\vee:\alpha(p)=0\}.
\]
Restriction \(r:V'\to V^\vee\) is an isomorphism precisely
on \(D(\rho)\). On this open its inverse is
\begin{equation}
 r^{-1}(\lambda)=\lambda\circ(1-p\ell/\rho).
 \label{qrd:eq-pairing-inverse}
\end{equation}
For a quadratic form \(Q\) on \(V\) with invertible polar
map \(b_Q:V\to V^\vee\), put
\[
 \phi=r^{-1}b_Q,\qquad
 \phi^{-1}=b_Q^{-1}r,\qquad
 Q^\vee=Q\circ\phi^{-1}.
\]
Projectivizing these two inverse linear maps gives inverse
isomorphisms of
\[
 (\mathbf P_{\mathrm{lin}}V,Z(Q))
 \quad\text{and}\quad
 (\mathbf P_{\mathrm{lin}}V',Z(Q^\vee)).
\]
An explicitly specified form \(Q'\) with
\(Q'\phi=uQ\), \(u\) invertible, has the same asserted
zero-quadric comparison. These formulas are natural under
isomorphisms preserving the displayed data and under arbitrary
base changes.
\end{proposition}
~~~~

**Scope**

~~~~text
What still holds: The precise polar-pair proposition proves restriction exactly on \(D(\rho)\), its inverse, the kernel/cokernel sequence, the polar inverse pair and the required quadratic-form identity for zero quadrics. The smooth characteristic-two quadric has the explicitly singular polar map; no exclusion of other correspondences is asserted.
~~~~

**Attribution**  
Individual-image clocks were not captured. Two later crop returns were truncated and receive no view credit. Check events recorded: independent re-proof; targeted proof check; used and rechecked in this run. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C72-SF\_POLAR\_PAIR

## T4-IV-SF-C72-SF_INVARIANT_SIGNS

**Documented** · fixed-generator mixed-sign repair and full coefficient scheme

Cote72 physical5,17--18; unit-vector and coefficient conventions

*Version*  
Complete113-page primaryPDF and supplied French text; exact cancelled and unfinished source stages retained

**Reading or claim**

~~~~text
\subsubsection*{The invariant coefficients and the mixed signs}
\label{qrd:sf-invariant-signs}

Physical17 writes the associated-reflection coefficient equation;
physical18 derives the adjacent polar coefficient \(-c_{i+1}\)
and then prints positive adjacent mixed terms in the displayed
quadratic form. The full primary images and French transcripts
were read. We retain the source's overwritten indices, the
literal upper bound in its coefficient product and the cancelled
lower part of the final group diagram.

Theorem~\ref{qrd:thm-invariant-forms} fixes every generator and
computes all invariant quadratic polynomial laws over every ring.
The parameter \(d\) obeys \(2d=\beta_0d=0\), and the source's
additional associated-reflection equation at the initial
generator cuts out exactly \(d=0\). Its inclusion and inverse
projection are printed after the proof. Thus the strong equation
and bare invariance are related by an explicit closed subscheme.
The displayed characteristic-two forms and their value at
\([a_1]\) show the extra parameter in the stated fixed-operator
problem. We do not assign either form unstated orthogonal
reflection data.

For the mixed-sign issue, the example over \(\mathbb Q\) with both
adjacent parameters equal to \(1\) satisfies the source's unit
coefficient conditions. Its positive-sign polynomial takes
values \(1\) and \(3\) at \(a_0\) and \(\tau_1a_0\).
The negative-sign polynomial takes value \(1\) at both.
The inverse coordinate map \(J(a_i)=(-1)^ia_i\) exchanges
the polynomials while conjugating the generators and changing
both adjacent covector signs. This proves the exact correction
in the fixed generator convention, and the precise comparison
with the other convention. The unit coefficient scaling has
the inverse maps \((c,d)\mapsto(c,d/c)\) and
\((c,e)\mapsto(c,ce)\).
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The invariant coefficients and the mixed signs}
\label{qrd:sf-invariant-signs}

Physical17 writes the associated-reflection coefficient equation;
physical18 derives the adjacent polar coefficient \(-c_{i+1}\)
and then prints positive adjacent mixed terms in the displayed
quadratic form. The full primary images and French transcripts
were read. We retain the source's overwritten indices, the
literal upper bound in its coefficient product and the cancelled
lower part of the final group diagram.

Theorem~\ref{qrd:thm-invariant-forms} fixes every generator and
computes all invariant quadratic polynomial laws over every ring.
The parameter \(d\) obeys \(2d=\beta_0d=0\), and the source's
additional associated-reflection equation at the initial
generator cuts out exactly \(d=0\). Its inclusion and inverse
projection are printed after the proof. Thus the strong equation
and bare invariance are related by an explicit closed subscheme.
The displayed characteristic-two forms and their value at
\([a_1]\) show the extra parameter in the stated fixed-operator
problem. We do not assign either form unstated orthogonal
reflection data.

For the mixed-sign issue, the example over \(\mathbb Q\) with both
adjacent parameters equal to \(1\) satisfies the source's unit
coefficient conditions. Its positive-sign polynomial takes
values \(1\) and \(3\) at \(a_0\) and \(\tau_1a_0\).
The negative-sign polynomial takes value \(1\) at both.
The inverse coordinate map \(J(a_i)=(-1)^ia_i\) exchanges
the polynomials while conjugating the generators and changing
both adjacent covector signs. This proves the exact correction
in the fixed generator convention, and the precise comparison
with the other convention. The unit coefficient scaling has
the inverse maps \((c,d)\mapsto(c,d/c)\) and
\((c,e)\mapsto(c,ce)\).

\subsection{The torsor of unit vectors and its line twists}
\label{qrd:case-unit-vectors}

Let \(L\) be an invertible module on \(S\) and
\(q:L^{\otimes2}\xrightarrow{\sim}\mathcal O_S\). Put
\(\Theta=q^{-1}(1)\). A section \(\ell\) has norm one exactly
when \(\ell^{\otimes2}=\Theta\), so the identity on sections
identifies its unit-vector sheaf with
\(Z(L,\Theta)\) in Theorem~\ref{kap:thm-associated-torsor}.
The inverse identification sends \((L,\Theta)\) to the unique
map \(q\) carrying the generating section \(\Theta\) to \(1\).
An isomorphism carrying one \(\Theta\) to another is exactly
an isometry for these maps. We use the complete functors and
inverse arrows already proved there.

The covering algebra is
\[
 \mathcal O_S\oplus L^\vee,\qquad
 (a,v)(b,w)=\bigl(ab+(v\otimes w)(\Theta),\,aw+bv\bigr).
\]
In a frame \(e\) with \(q(e^2)=a\), its equation is
\(z^2=a^{-1}\). The basis \(1,z\) makes the cover finite
faithfully flat of rank two. Its torsor maps are
\((z,\epsilon)\mapsto(z,\epsilon z)\) and
\((z,w)\mapsto(z,w/z)\); \(z\) is a unit.
The module of relative differentials is
\[
 A\,dz/(2z\,dz)\simeq (A/2A)\,dz .
\]
Over \(D(2)\) the defining polynomial has invertible derivative,
so the cover is etale. In a fiber of characteristic two its
displayed module of differentials is nonzero, since the rank-two
fiber algebra is nonzero. Thus its etale locus over the base
is exactly \(D(2)\). These explicit constructions agree with
the Kummer covering argument \cite{StacksKummerQuadraticC7}.

A global unit vector need not exist. Over \(\mathbb Q\), the
form \(q(x)=2x^2\) would require \(2m^2=n^2\) for relatively
prime integers \(m,n\) with \(n\ne0\). The equation forces
\(n\) even and then \(m\) even, a contradiction.
Over \(\mathbb F_2\), the form \(q(x)=x^2\) instead has
the covering algebra \(\mathbb F_2[z]/((z-1)^2)\);
the displayed nonzero differential also records its infinitesimal
structure.

For another square-trivialized line \((M,t)\), tensoring unit
vectors induces
\begin{equation}
 P(L,q)\times^{\mu_2}P(M,t)
 \xrightarrow{\sim}P(L\otimes M,q\otimes t),\qquad
 [\ell,m]\longmapsto\ell\otimes m .
 \label{qrd:eq-unit-tensor}
\end{equation}
The relation is \([\epsilon\ell,m]=[\ell,\epsilon m]\).
To invert the map, choose an fppf local unit vector \(\ell\)
in \(L\), and write a given unit vector \(v\) uniquely as
\(\ell\otimes m\). Its norm equation gives \(t(m^2)=1\).
Replacing \(\ell\) by \(\epsilon\ell\) replaces \(m\) by
\(\epsilon^{-1}m\), giving the same class. The inverse therefore
descends. Both composites fix the displayed representatives.
Isometries of the two lines act on the two representatives,
and their inverse maps act by their inverse isometries.

This same tensor operation has an exact projective comparison.
For a quadratic bundle \((E,Q)\) with distinguished line \(L\),
tensor by \((M,t)\). The maps
\[
 \begin{aligned}
 \mathbf P_{\mathrm{lin}}(E\otimes M)&\longrightarrow
                 \mathbf P_{\mathrm{lin}}(E),
       &A&\longmapsto A\otimes M^\vee,\\
 \mathbf P_{\mathrm{lin}}(E)&\longrightarrow
                 \mathbf P_{\mathrm{lin}}(E\otimes M),
       &B&\longmapsto B\otimes M
 \end{aligned}
\]
are inverse by the evaluation isomorphism \(M\otimes M^\vee
\simeq\mathcal O\). On a frame of \(M\), the equation
\((Q\otimes t)|_A=0\) is the equation \(Q|_{A\otimes M^\vee}=0\)
multiplied by an invertible coefficient. Hence the maps identify
the zero subschemes, including after nonreduced base changes.
The comparison for rigidified bundles is
\[
 (E\otimes M)\otimes(L\otimes M)^\vee
 \longrightarrow E\otimes L^\vee,\qquad
 e\otimes m\otimes\lambda\otimes\mu
 \longmapsto\mu(m)e\otimes\lambda .
\]
Its inverse inserts the canonical identity tensor of
\(M\otimes M^\vee\), locally \(m\otimes m^\vee\).
Frame changes multiply these two factors by inverse units,
so this inverse is global. The two composites are the identity.
Together with \eqref{qrd:eq-unit-tensor}, these formulas give
the precise relationship between a square-trivialized line twist,
its unit-vector torsor and the induced projective comparison.
All formulas commute with bundle isomorphisms and arbitrary
base changes.

\subsubsection*{The rigidification product and its inverse functor}
\label{qrd:case-rigidification-product}

We let \(\mathcal A(S)\) be the groupoid of a finite locally free \(E\), an
invertible \(L\) with specified inclusion \(i:L\hookrightarrow E\), and
a quadratic form \(Q\) whose restriction
\(q=Q|_L:L^{\otimes2}\xrightarrow{\sim}\mathcal O_S\) is invertible.
Let \(\mathcal B(S)\) consist of triples \((E_0,e_0,Q_0)\) with
\(Q_0(e_0)=1\), and let \(\mathcal L_2(S)\) be the groupoid of
square-trivialized lines.  An arrow of \(\mathcal A\) is a pair
\((f,g)\) with \(fi=i'g\) and preserving the two forms.
An arrow in the product groupoid is \((h,g)\), where
\(h(e_0)=e_0'\) and \(Q_0'h=Q_0\), and \(g\) is a line isometry.

The two functors are
\[
 \begin{split}
 F(E,L,i,Q)&=(E\otimes L^\vee,\ i,\ Q_0;\ L,q),\\
 Q_0(v\otimes\lambda)&=Q(v)(\lambda\otimes\lambda)(q^{-1}(1)),\\
 G(E_0,e_0,Q_0;L,q)&=(E_0\otimes L,\ L,\ l\mapsto e_0\otimes l,\
                         Q_0\otimes q).
 \end{split}
\]
The section denoted \(i\) in the first line is the image of
\(\operatorname{Hom}(L,E)\simeq E\otimes L^\vee\) of the specified
inclusion; locally it is \(i(e)\otimes e^\vee\).
In a frame \(e\) with \(q(e^2)=a\), one has
\[
 Q_0(i(e)\otimes e^\vee)=a\,a^{-1}=1.
\]
The formula for the quadratic law is independent of the frame: changing
\(e\) to \(s e\) changes the two relevant factors by \(s^2\) and
\(s^{-2}\).  It therefore defines a law on the whole tensor product.
Conversely \(Q_0(e_0)=1\) makes \(e_0\) a primitive vector: locally
its coordinate ideal contains the unit \(Q_0(e_0)\).  Thus
\(l\mapsto e_0\otimes l\) is a locally direct line inclusion.
Its restricted form is exactly \(q\), so both functors land in the
stated groupoids.

On arrows the formulas are
\[
 F(f,g)=\bigl(f\otimes(g^{-1})^\vee,\ g\bigr),
 \qquad G(h,g)=\bigl(h\otimes g,\ g\bigr).
\]
The first map carries \(i(e)\otimes e^\vee\) to
\(i'(g e)\otimes(g e)^\vee\), hence preserves the distinguished section.
Writing \(\Theta=q^{-1}(1)\) and
\(\Theta'=(q')^{-1}(1)\), the line isometry gives
\(\Theta'=g^{\otimes2}\Theta\).  Therefore
\[
 Q_0'\bigl(f(v)\otimes(\lambda g^{-1})\bigr)
  =Q(v)(\lambda\otimes\lambda)(\Theta).
\]
This proves its exact form compatibility.  The compatibility of
\(h\otimes g\) follows directly from
\(Q_0'h=Q_0\) and \(q'g^{\otimes2}=q\).
Tensor composition gives the functor laws; the inverse arrow formulas
use \(f^{-1},g^{-1}\), or \(h^{-1},g^{-1}\), respectively.

For \(GF\), the comparison with the original object is
\[
 \begin{aligned}
 (E\otimes L^\vee)\otimes L&\longrightarrow E,
       &(v\otimes\lambda)\otimes l&\longmapsto\lambda(l)v,\\
 E&\longrightarrow(E\otimes L^\vee)\otimes L,
       &v&\longmapsto\sum_j(v\otimes\lambda_j)\otimes l_j,
 \end{aligned}
 \qquad \sum_jl_j\otimes\lambda_j=\operatorname{coev}_L(1).
\]
Both composites are the identity by evaluation and the identity tensor.
The distinguished line is sent by \(i\otimes l\mapsto i(l)\).
For every \(l,\lambda\), the line identity
\[
 q(l^2)(\lambda\otimes\lambda)(\Theta)=\lambda(l)^2
\]
holds: in a frame \(l=t e,\lambda=s e^\vee\), both sides are \(s^2t^2\).
It proves that the displayed evaluation isometry identifies the two
quadratic forms exactly.

For \(FG\), use the inverse pair
\[
 \begin{aligned}
 (E_0\otimes L)\otimes L^\vee&\longrightarrow E_0,
       &(x\otimes l)\otimes\lambda&\longmapsto\lambda(l)x,\\
 E_0&\longrightarrow(E_0\otimes L)\otimes L^\vee,
       &x&\longmapsto\sum_j(x\otimes l_j)\otimes\lambda_j .
 \end{aligned}
\]
The line component is the identity on \((L,q)\).
The distinguished section is \(e_0\otimes\operatorname{coev}_L(1)\),
which evaluates to \(e_0\).  The same line identity proves preservation
of \(Q_0\).  Both composites are again the identity.
Evaluation is natural under \(g\) and its inverse dual, so these two
comparisons commute with every displayed arrow.  The triangle
comparisons reduce locally to evaluation of a basis and its dual;
both are the identity.  This proves the claimed product equivalence
with complete inverse functors and natural comparisons.

For a base change \(f:S'\to S\), the dual comparison is locally
\[
 f^*(L^\vee)\longrightarrow(f^*L)^\vee,\qquad
 r\otimes\lambda\longmapsto
 \bigl(s\otimes l\longmapsto rs\,f^\sharp(\lambda(l))\bigr).
\]
In a frame \(e\) of \(L\), its inverse sends a functional \(\alpha\)
to \(\alpha(1\otimes e)\otimes e^\vee\). A change of frame
multiplies these two factors by opposite units, so the inverse
is independent of the frame. Both composites are the identity.
The same dual-basis formula applies to finite locally free bundles.
The identity tensor pulls back to the identity tensor, and both
evaluation inverses remain inverse. Thus the equivalence and
its arrows commute with arbitrary base change.

For specified group actions fixing \(L\) pointwise, give \(L\) its
trivial action.  Then \(F\) gives the action on the \(E\) factor of
\(E\otimes L^\vee\), and \(G\) gives the action on the \(E_0\) factor
of \(E_0\otimes L\).  The distinguished section is fixed, all specified
equivariant arrows remain equivariant, and both evaluation comparisons
commute with the action.
There is also an exact version retaining a specified nontrivial
isometric action \(\rho_L\) on the line: put
\(\rho_{E_0}=\rho_E\otimes(\rho_L^{-1})^\vee\), and reconstruct
\(\rho_E=\rho_{E_0}\otimes\rho_L\).  Equivariance of \(i\) makes the
section \(e_0\) fixed, and evaluation proves both inverse action
comparisons.  This latter version retains the line action as part of
the product data; it does not replace it by the trivial action.

\begin{theorem}[Invariant quadratic forms with their full coefficient scheme]
\label{qrd:thm-invariant-forms}
Let \(R\) be a commutative ring, \(n\geq1\), and
\(V=\bigoplus_{i=0}^n Ra_i\). Specify covectors by
\[
 \varphi_i(a_i)=-2,\qquad
 \varphi_i(a_{i-1})=1\ (i\geq1),\qquad
 \varphi_i(a_{i+1})=\beta_i\ (i<n),
\]
all other entries being zero, and set
\(\tau_i=1+a_i\varphi_i\).
These are involutions and nonconsecutive pairs commute.
Their invariant quadratic forms correspond bijectively to
\[
 (c,d)\in R^2,\qquad 2d=\beta_0d=0.
\]
The form and its inverse parameters are
\begin{align}
 c_0&=c,\quad c_1=\beta_0c+d,\quad
 c_i=(\beta_1\cdots\beta_{i-1})c_1\quad(i\geq2),\nonumber\\
 Q_{c,d}(x)&=\sum_{i=0}^n c_i x_i^2
             -\sum_{i=0}^{n-1}c_{i+1}x_i x_{i+1},
 \label{qrd:eq-invariant-form}\\
 c&=Q(a_0),\qquad d=Q(a_1)-\beta_0Q(a_0).\nonumber
\end{align}
On all \(R\)-algebras this functor is represented by
\(\operatorname{Spec}R[c,d]/(2d,\beta_0d)\).
The locus where \(Q(a_0)\) is a unit is \(D(c)\), and
the specified normalization \(Q(a_0)=1\) is the slice \(c=1\).
For \(n=0\) the answer is the single coefficient
\(Q=c_0x_0^2\). The coefficient maps are natural for
isomorphisms carrying the displayed based data to each other,
and the representing scheme commutes with arbitrary base change.
\end{theorem}
~~~~

**Evidence**

~~~~text
\subsection{The torsor of unit vectors and its line twists}
\label{qrd:case-unit-vectors}

Let \(L\) be an invertible module on \(S\) and
\(q:L^{\otimes2}\xrightarrow{\sim}\mathcal O_S\). Put
\(\Theta=q^{-1}(1)\). A section \(\ell\) has norm one exactly
when \(\ell^{\otimes2}=\Theta\), so the identity on sections
identifies its unit-vector sheaf with
\(Z(L,\Theta)\) in Theorem~\ref{kap:thm-associated-torsor}.
The inverse identification sends \((L,\Theta)\) to the unique
map \(q\) carrying the generating section \(\Theta\) to \(1\).
An isomorphism carrying one \(\Theta\) to another is exactly
an isometry for these maps. We use the complete functors and
inverse arrows already proved there.

The covering algebra is
\[
 \mathcal O_S\oplus L^\vee,\qquad
 (a,v)(b,w)=\bigl(ab+(v\otimes w)(\Theta),\,aw+bv\bigr).
\]
In a frame \(e\) with \(q(e^2)=a\), its equation is
\(z^2=a^{-1}\). The basis \(1,z\) makes the cover finite
faithfully flat of rank two. Its torsor maps are
\((z,\epsilon)\mapsto(z,\epsilon z)\) and
\((z,w)\mapsto(z,w/z)\); \(z\) is a unit.
The module of relative differentials is
\[
 A\,dz/(2z\,dz)\simeq (A/2A)\,dz .
\]
Over \(D(2)\) the defining polynomial has invertible derivative,
so the cover is etale. In a fiber of characteristic two its
displayed module of differentials is nonzero, since the rank-two
fiber algebra is nonzero. Thus its etale locus over the base
is exactly \(D(2)\). These explicit constructions agree with
the Kummer covering argument \cite{StacksKummerQuadraticC7}.

A global unit vector need not exist. Over \(\mathbb Q\), the
form \(q(x)=2x^2\) would require \(2m^2=n^2\) for relatively
prime integers \(m,n\) with \(n\ne0\). The equation forces
\(n\) even and then \(m\) even, a contradiction.
Over \(\mathbb F_2\), the form \(q(x)=x^2\) instead has
the covering algebra \(\mathbb F_2[z]/((z-1)^2)\);
the displayed nonzero differential also records its infinitesimal
structure.

For another square-trivialized line \((M,t)\), tensoring unit
vectors induces
\begin{equation}
 P(L,q)\times^{\mu_2}P(M,t)
 \xrightarrow{\sim}P(L\otimes M,q\otimes t),\qquad
 [\ell,m]\longmapsto\ell\otimes m .
 \label{qrd:eq-unit-tensor}
\end{equation}
The relation is \([\epsilon\ell,m]=[\ell,\epsilon m]\).
To invert the map, choose an fppf local unit vector \(\ell\)
in \(L\), and write a given unit vector \(v\) uniquely as
\(\ell\otimes m\). Its norm equation gives \(t(m^2)=1\).
Replacing \(\ell\) by \(\epsilon\ell\) replaces \(m\) by
\(\epsilon^{-1}m\), giving the same class. The inverse therefore
descends. Both composites fix the displayed representatives.
Isometries of the two lines act on the two representatives,
and their inverse maps act by their inverse isometries.

This same tensor operation has an exact projective comparison.
For a quadratic bundle \((E,Q)\) with distinguished line \(L\),
tensor by \((M,t)\). The maps
\[
 \begin{aligned}
 \mathbf P_{\mathrm{lin}}(E\otimes M)&\longrightarrow
                 \mathbf P_{\mathrm{lin}}(E),
       &A&\longmapsto A\otimes M^\vee,\\
 \mathbf P_{\mathrm{lin}}(E)&\longrightarrow
                 \mathbf P_{\mathrm{lin}}(E\otimes M),
       &B&\longmapsto B\otimes M
 \end{aligned}
\]
are inverse by the evaluation isomorphism \(M\otimes M^\vee
\simeq\mathcal O\). On a frame of \(M\), the equation
\((Q\otimes t)|_A=0\) is the equation \(Q|_{A\otimes M^\vee}=0\)
multiplied by an invertible coefficient. Hence the maps identify
the zero subschemes, including after nonreduced base changes.
The comparison for rigidified bundles is
\[
 (E\otimes M)\otimes(L\otimes M)^\vee
 \longrightarrow E\otimes L^\vee,\qquad
 e\otimes m\otimes\lambda\otimes\mu
 \longmapsto\mu(m)e\otimes\lambda .
\]
Its inverse inserts the canonical identity tensor of
\(M\otimes M^\vee\), locally \(m\otimes m^\vee\).
Frame changes multiply these two factors by inverse units,
so this inverse is global. The two composites are the identity.
Together with \eqref{qrd:eq-unit-tensor}, these formulas give
the precise relationship between a square-trivialized line twist,
its unit-vector torsor and the induced projective comparison.
All formulas commute with bundle isomorphisms and arbitrary
base changes.

\subsubsection*{The rigidification product and its inverse functor}
\label{qrd:case-rigidification-product}

We let \(\mathcal A(S)\) be the groupoid of a finite locally free \(E\), an
invertible \(L\) with specified inclusion \(i:L\hookrightarrow E\), and
a quadratic form \(Q\) whose restriction
\(q=Q|_L:L^{\otimes2}\xrightarrow{\sim}\mathcal O_S\) is invertible.
Let \(\mathcal B(S)\) consist of triples \((E_0,e_0,Q_0)\) with
\(Q_0(e_0)=1\), and let \(\mathcal L_2(S)\) be the groupoid of
square-trivialized lines.  An arrow of \(\mathcal A\) is a pair
\((f,g)\) with \(fi=i'g\) and preserving the two forms.
An arrow in the product groupoid is \((h,g)\), where
\(h(e_0)=e_0'\) and \(Q_0'h=Q_0\), and \(g\) is a line isometry.

The two functors are
\[
 \begin{split}
 F(E,L,i,Q)&=(E\otimes L^\vee,\ i,\ Q_0;\ L,q),\\
 Q_0(v\otimes\lambda)&=Q(v)(\lambda\otimes\lambda)(q^{-1}(1)),\\
 G(E_0,e_0,Q_0;L,q)&=(E_0\otimes L,\ L,\ l\mapsto e_0\otimes l,\
                         Q_0\otimes q).
 \end{split}
\]
The section denoted \(i\) in the first line is the image of
\(\operatorname{Hom}(L,E)\simeq E\otimes L^\vee\) of the specified
inclusion; locally it is \(i(e)\otimes e^\vee\).
In a frame \(e\) with \(q(e^2)=a\), one has
\[
 Q_0(i(e)\otimes e^\vee)=a\,a^{-1}=1.
\]
The formula for the quadratic law is independent of the frame: changing
\(e\) to \(s e\) changes the two relevant factors by \(s^2\) and
\(s^{-2}\).  It therefore defines a law on the whole tensor product.
Conversely \(Q_0(e_0)=1\) makes \(e_0\) a primitive vector: locally
its coordinate ideal contains the unit \(Q_0(e_0)\).  Thus
\(l\mapsto e_0\otimes l\) is a locally direct line inclusion.
Its restricted form is exactly \(q\), so both functors land in the
stated groupoids.

On arrows the formulas are
\[
 F(f,g)=\bigl(f\otimes(g^{-1})^\vee,\ g\bigr),
 \qquad G(h,g)=\bigl(h\otimes g,\ g\bigr).
\]
The first map carries \(i(e)\otimes e^\vee\) to
\(i'(g e)\otimes(g e)^\vee\), hence preserves the distinguished section.
Writing \(\Theta=q^{-1}(1)\) and
\(\Theta'=(q')^{-1}(1)\), the line isometry gives
\(\Theta'=g^{\otimes2}\Theta\).  Therefore
\[
 Q_0'\bigl(f(v)\otimes(\lambda g^{-1})\bigr)
  =Q(v)(\lambda\otimes\lambda)(\Theta).
\]
This proves its exact form compatibility.  The compatibility of
\(h\otimes g\) follows directly from
\(Q_0'h=Q_0\) and \(q'g^{\otimes2}=q\).
Tensor composition gives the functor laws; the inverse arrow formulas
use \(f^{-1},g^{-1}\), or \(h^{-1},g^{-1}\), respectively.

For \(GF\), the comparison with the original object is
\[
 \begin{aligned}
 (E\otimes L^\vee)\otimes L&\longrightarrow E,
       &(v\otimes\lambda)\otimes l&\longmapsto\lambda(l)v,\\
 E&\longrightarrow(E\otimes L^\vee)\otimes L,
       &v&\longmapsto\sum_j(v\otimes\lambda_j)\otimes l_j,
 \end{aligned}
 \qquad \sum_jl_j\otimes\lambda_j=\operatorname{coev}_L(1).
\]
Both composites are the identity by evaluation and the identity tensor.
The distinguished line is sent by \(i\otimes l\mapsto i(l)\).
For every \(l,\lambda\), the line identity
\[
 q(l^2)(\lambda\otimes\lambda)(\Theta)=\lambda(l)^2
\]
holds: in a frame \(l=t e,\lambda=s e^\vee\), both sides are \(s^2t^2\).
It proves that the displayed evaluation isometry identifies the two
quadratic forms exactly.

For \(FG\), use the inverse pair
\[
 \begin{aligned}
 (E_0\otimes L)\otimes L^\vee&\longrightarrow E_0,
       &(x\otimes l)\otimes\lambda&\longmapsto\lambda(l)x,\\
 E_0&\longrightarrow(E_0\otimes L)\otimes L^\vee,
       &x&\longmapsto\sum_j(x\otimes l_j)\otimes\lambda_j .
 \end{aligned}
\]
The line component is the identity on \((L,q)\).
The distinguished section is \(e_0\otimes\operatorname{coev}_L(1)\),
which evaluates to \(e_0\).  The same line identity proves preservation
of \(Q_0\).  Both composites are again the identity.
Evaluation is natural under \(g\) and its inverse dual, so these two
comparisons commute with every displayed arrow.  The triangle
comparisons reduce locally to evaluation of a basis and its dual;
both are the identity.  This proves the claimed product equivalence
with complete inverse functors and natural comparisons.

For a base change \(f:S'\to S\), the dual comparison is locally
\[
 f^*(L^\vee)\longrightarrow(f^*L)^\vee,\qquad
 r\otimes\lambda\longmapsto
 \bigl(s\otimes l\longmapsto rs\,f^\sharp(\lambda(l))\bigr).
\]
In a frame \(e\) of \(L\), its inverse sends a functional \(\alpha\)
to \(\alpha(1\otimes e)\otimes e^\vee\). A change of frame
multiplies these two factors by opposite units, so the inverse
is independent of the frame. Both composites are the identity.
The same dual-basis formula applies to finite locally free bundles.
The identity tensor pulls back to the identity tensor, and both
evaluation inverses remain inverse. Thus the equivalence and
its arrows commute with arbitrary base change.

For specified group actions fixing \(L\) pointwise, give \(L\) its
trivial action.  Then \(F\) gives the action on the \(E\) factor of
\(E\otimes L^\vee\), and \(G\) gives the action on the \(E_0\) factor
of \(E_0\otimes L\).  The distinguished section is fixed, all specified
equivariant arrows remain equivariant, and both evaluation comparisons
commute with the action.
There is also an exact version retaining a specified nontrivial
isometric action \(\rho_L\) on the line: put
\(\rho_{E_0}=\rho_E\otimes(\rho_L^{-1})^\vee\), and reconstruct
\(\rho_E=\rho_{E_0}\otimes\rho_L\).  Equivariance of \(i\) makes the
section \(e_0\) fixed, and evaluation proves both inverse action
comparisons.  This latter version retains the line action as part of
the product data; it does not replace it by the trivial action.

\begin{theorem}[Invariant quadratic forms with their full coefficient scheme]
\label{qrd:thm-invariant-forms}
Let \(R\) be a commutative ring, \(n\geq1\), and
\(V=\bigoplus_{i=0}^n Ra_i\). Specify covectors by
\[
 \varphi_i(a_i)=-2,\qquad
 \varphi_i(a_{i-1})=1\ (i\geq1),\qquad
 \varphi_i(a_{i+1})=\beta_i\ (i<n),
\]
all other entries being zero, and set
\(\tau_i=1+a_i\varphi_i\).
These are involutions and nonconsecutive pairs commute.
Their invariant quadratic forms correspond bijectively to
\[
 (c,d)\in R^2,\qquad 2d=\beta_0d=0.
\]
The form and its inverse parameters are
\begin{align}
 c_0&=c,\quad c_1=\beta_0c+d,\quad
 c_i=(\beta_1\cdots\beta_{i-1})c_1\quad(i\geq2),\nonumber\\
 Q_{c,d}(x)&=\sum_{i=0}^n c_i x_i^2
             -\sum_{i=0}^{n-1}c_{i+1}x_i x_{i+1},
 \label{qrd:eq-invariant-form}\\
 c&=Q(a_0),\qquad d=Q(a_1)-\beta_0Q(a_0).\nonumber
\end{align}
On all \(R\)-algebras this functor is represented by
\(\operatorname{Spec}R[c,d]/(2d,\beta_0d)\).
The locus where \(Q(a_0)\) is a unit is \(D(c)\), and
the specified normalization \(Q(a_0)=1\) is the slice \(c=1\).
For \(n=0\) the answer is the single coefficient
\(Q=c_0x_0^2\). The coefficient maps are natural for
isomorphisms carrying the displayed based data to each other,
and the representing scheme commutes with arbitrary base change.
\end{theorem}
~~~~

**Scope**

~~~~text
What still holds: The selected unit-vector/Kummer assertion is known and cited through the exact retained \(\Theta=q^{-1}(1)\) square-root equivalence. The new invariant-form theorem, tensor/projective maps and rigidification product retain separate current proof credit. Its all-ring parameter is \(2d=\beta_0d=0\), with exact scaling and base-change maps; the associated-reflection equation selects \(d=0\). No unspecified projective-lift category is classified.
~~~~

**Attribution**  
Individual-image clocks were not captured. Two later crop returns were truncated and receive no view credit. Check events recorded: independent re-proof; targeted proof check; used and rechecked in this run. The record names 4 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C72-SF\_INVARIANT\_SIGNS

## T4-IV-SF-C72-SF_UNIT_RIGIDIFICATION

**Documented** · known Kummer datum with proved rigidification product

Cote72 physical5,17--18; unit-vector and coefficient conventions

*Version*  
Complete113-page primaryPDF and supplied French text; exact cancelled and unfinished source stages retained

**Reading or claim**

~~~~text
\subsubsection*{Unit vectors and the exact rigidification product}
\label{qrd:sf-unit-rigidification}

Physical page5 of cote72 proposes unit vectors on the distinguished
line; pages17--18 discuss the invariant form and projective
rigidification \cite{Grothendieck72QuadraticRigidificationC7}.
The earlier assessment already attributes the local unit-vector
assertion to Kummer theory \cite{PriorUnitVectorsC7}.
We identify its datum with the retained theorem by
\(\Theta=q^{-1}(1)\); the inverse sends the generating square
\(\Theta\) to \(1\). The covering algebra, its two torsor maps,
the tensor-product comparison and both projective line maps
are printed on p.~\pageref{qrd:case-unit-vectors}.
The Kummer input is a human result with the bounded reading
scope stated in its citation \cite{StacksKummerQuadraticC7}.

We replace the earlier assessment's unproved categorical separation
by the product equivalence on
p.~\pageref{qrd:case-rigidification-product}. Its forward bundle
is \(E\otimes L^\vee\), its inverse is \(E_0\otimes L\), and
the two evaluations preserve the forms by
\[
 q(l^2)(\lambda\otimes\lambda)(q^{-1}(1))=\lambda(l)^2.
\]
The line action is retained, with inverse-dual action in the
rigidified factor. The version with trivial line action is
proved by the same displayed maps. No unspecified projective
lifting category is substituted for these defined groupoids.
The conflicting rank annotations on physical17 retain their
existing disposition on p.~\pageref{pin:sf-rigid-model};
we do not create a second finding for them.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{Unit vectors and the exact rigidification product}
\label{qrd:sf-unit-rigidification}

Physical page5 of cote72 proposes unit vectors on the distinguished
line; pages17--18 discuss the invariant form and projective
rigidification \cite{Grothendieck72QuadraticRigidificationC7}.
The earlier assessment already attributes the local unit-vector
assertion to Kummer theory \cite{PriorUnitVectorsC7}.
We identify its datum with the retained theorem by
\(\Theta=q^{-1}(1)\); the inverse sends the generating square
\(\Theta\) to \(1\). The covering algebra, its two torsor maps,
the tensor-product comparison and both projective line maps
are printed on p.~\pageref{qrd:case-unit-vectors}.
The Kummer input is a human result with the bounded reading
scope stated in its citation \cite{StacksKummerQuadraticC7}.

We replace the earlier assessment's unproved categorical separation
by the product equivalence on
p.~\pageref{qrd:case-rigidification-product}. Its forward bundle
is \(E\otimes L^\vee\), its inverse is \(E_0\otimes L\), and
the two evaluations preserve the forms by
\[
 q(l^2)(\lambda\otimes\lambda)(q^{-1}(1))=\lambda(l)^2.
\]
The line action is retained, with inverse-dual action in the
rigidified factor. The version with trivial line action is
proved by the same displayed maps. No unspecified projective
lifting category is substituted for these defined groupoids.
The conflicting rank annotations on physical17 retain their
existing disposition on p.~\pageref{pin:sf-rigid-model};
we do not create a second finding for them.

\subsection{The torsor of unit vectors and its line twists}
\label{qrd:case-unit-vectors}

Let \(L\) be an invertible module on \(S\) and
\(q:L^{\otimes2}\xrightarrow{\sim}\mathcal O_S\). Put
\(\Theta=q^{-1}(1)\). A section \(\ell\) has norm one exactly
when \(\ell^{\otimes2}=\Theta\), so the identity on sections
identifies its unit-vector sheaf with
\(Z(L,\Theta)\) in Theorem~\ref{kap:thm-associated-torsor}.
The inverse identification sends \((L,\Theta)\) to the unique
map \(q\) carrying the generating section \(\Theta\) to \(1\).
An isomorphism carrying one \(\Theta\) to another is exactly
an isometry for these maps. We use the complete functors and
inverse arrows already proved there.

The covering algebra is
\[
 \mathcal O_S\oplus L^\vee,\qquad
 (a,v)(b,w)=\bigl(ab+(v\otimes w)(\Theta),\,aw+bv\bigr).
\]
In a frame \(e\) with \(q(e^2)=a\), its equation is
\(z^2=a^{-1}\). The basis \(1,z\) makes the cover finite
faithfully flat of rank two. Its torsor maps are
\((z,\epsilon)\mapsto(z,\epsilon z)\) and
\((z,w)\mapsto(z,w/z)\); \(z\) is a unit.
The module of relative differentials is
\[
 A\,dz/(2z\,dz)\simeq (A/2A)\,dz .
\]
Over \(D(2)\) the defining polynomial has invertible derivative,
so the cover is etale. In a fiber of characteristic two its
displayed module of differentials is nonzero, since the rank-two
fiber algebra is nonzero. Thus its etale locus over the base
is exactly \(D(2)\). These explicit constructions agree with
the Kummer covering argument \cite{StacksKummerQuadraticC7}.

A global unit vector need not exist. Over \(\mathbb Q\), the
form \(q(x)=2x^2\) would require \(2m^2=n^2\) for relatively
prime integers \(m,n\) with \(n\ne0\). The equation forces
\(n\) even and then \(m\) even, a contradiction.
Over \(\mathbb F_2\), the form \(q(x)=x^2\) instead has
the covering algebra \(\mathbb F_2[z]/((z-1)^2)\);
the displayed nonzero differential also records its infinitesimal
structure.

For another square-trivialized line \((M,t)\), tensoring unit
vectors induces
\begin{equation}
 P(L,q)\times^{\mu_2}P(M,t)
 \xrightarrow{\sim}P(L\otimes M,q\otimes t),\qquad
 [\ell,m]\longmapsto\ell\otimes m .
 \label{qrd:eq-unit-tensor}
\end{equation}
The relation is \([\epsilon\ell,m]=[\ell,\epsilon m]\).
To invert the map, choose an fppf local unit vector \(\ell\)
in \(L\), and write a given unit vector \(v\) uniquely as
\(\ell\otimes m\). Its norm equation gives \(t(m^2)=1\).
Replacing \(\ell\) by \(\epsilon\ell\) replaces \(m\) by
\(\epsilon^{-1}m\), giving the same class. The inverse therefore
descends. Both composites fix the displayed representatives.
Isometries of the two lines act on the two representatives,
and their inverse maps act by their inverse isometries.

This same tensor operation has an exact projective comparison.
For a quadratic bundle \((E,Q)\) with distinguished line \(L\),
tensor by \((M,t)\). The maps
\[
 \begin{aligned}
 \mathbf P_{\mathrm{lin}}(E\otimes M)&\longrightarrow
                 \mathbf P_{\mathrm{lin}}(E),
       &A&\longmapsto A\otimes M^\vee,\\
 \mathbf P_{\mathrm{lin}}(E)&\longrightarrow
                 \mathbf P_{\mathrm{lin}}(E\otimes M),
       &B&\longmapsto B\otimes M
 \end{aligned}
\]
are inverse by the evaluation isomorphism \(M\otimes M^\vee
\simeq\mathcal O\). On a frame of \(M\), the equation
\((Q\otimes t)|_A=0\) is the equation \(Q|_{A\otimes M^\vee}=0\)
multiplied by an invertible coefficient. Hence the maps identify
the zero subschemes, including after nonreduced base changes.
The comparison for rigidified bundles is
\[
 (E\otimes M)\otimes(L\otimes M)^\vee
 \longrightarrow E\otimes L^\vee,\qquad
 e\otimes m\otimes\lambda\otimes\mu
 \longmapsto\mu(m)e\otimes\lambda .
\]
Its inverse inserts the canonical identity tensor of
\(M\otimes M^\vee\), locally \(m\otimes m^\vee\).
Frame changes multiply these two factors by inverse units,
so this inverse is global. The two composites are the identity.
Together with \eqref{qrd:eq-unit-tensor}, these formulas give
the precise relationship between a square-trivialized line twist,
its unit-vector torsor and the induced projective comparison.
All formulas commute with bundle isomorphisms and arbitrary
base changes.

\subsubsection*{The rigidification product and its inverse functor}
\label{qrd:case-rigidification-product}

We let \(\mathcal A(S)\) be the groupoid of a finite locally free \(E\), an
invertible \(L\) with specified inclusion \(i:L\hookrightarrow E\), and
a quadratic form \(Q\) whose restriction
\(q=Q|_L:L^{\otimes2}\xrightarrow{\sim}\mathcal O_S\) is invertible.
Let \(\mathcal B(S)\) consist of triples \((E_0,e_0,Q_0)\) with
\(Q_0(e_0)=1\), and let \(\mathcal L_2(S)\) be the groupoid of
square-trivialized lines.  An arrow of \(\mathcal A\) is a pair
\((f,g)\) with \(fi=i'g\) and preserving the two forms.
An arrow in the product groupoid is \((h,g)\), where
\(h(e_0)=e_0'\) and \(Q_0'h=Q_0\), and \(g\) is a line isometry.

The two functors are
\[
 \begin{split}
 F(E,L,i,Q)&=(E\otimes L^\vee,\ i,\ Q_0;\ L,q),\\
 Q_0(v\otimes\lambda)&=Q(v)(\lambda\otimes\lambda)(q^{-1}(1)),\\
 G(E_0,e_0,Q_0;L,q)&=(E_0\otimes L,\ L,\ l\mapsto e_0\otimes l,\
                         Q_0\otimes q).
 \end{split}
\]
The section denoted \(i\) in the first line is the image of
\(\operatorname{Hom}(L,E)\simeq E\otimes L^\vee\) of the specified
inclusion; locally it is \(i(e)\otimes e^\vee\).
In a frame \(e\) with \(q(e^2)=a\), one has
\[
 Q_0(i(e)\otimes e^\vee)=a\,a^{-1}=1.
\]
The formula for the quadratic law is independent of the frame: changing
\(e\) to \(s e\) changes the two relevant factors by \(s^2\) and
\(s^{-2}\).  It therefore defines a law on the whole tensor product.
Conversely \(Q_0(e_0)=1\) makes \(e_0\) a primitive vector: locally
its coordinate ideal contains the unit \(Q_0(e_0)\).  Thus
\(l\mapsto e_0\otimes l\) is a locally direct line inclusion.
Its restricted form is exactly \(q\), so both functors land in the
stated groupoids.

On arrows the formulas are
\[
 F(f,g)=\bigl(f\otimes(g^{-1})^\vee,\ g\bigr),
 \qquad G(h,g)=\bigl(h\otimes g,\ g\bigr).
\]
The first map carries \(i(e)\otimes e^\vee\) to
\(i'(g e)\otimes(g e)^\vee\), hence preserves the distinguished section.
Writing \(\Theta=q^{-1}(1)\) and
\(\Theta'=(q')^{-1}(1)\), the line isometry gives
\(\Theta'=g^{\otimes2}\Theta\).  Therefore
\[
 Q_0'\bigl(f(v)\otimes(\lambda g^{-1})\bigr)
  =Q(v)(\lambda\otimes\lambda)(\Theta).
\]
This proves its exact form compatibility.  The compatibility of
\(h\otimes g\) follows directly from
\(Q_0'h=Q_0\) and \(q'g^{\otimes2}=q\).
Tensor composition gives the functor laws; the inverse arrow formulas
use \(f^{-1},g^{-1}\), or \(h^{-1},g^{-1}\), respectively.

For \(GF\), the comparison with the original object is
\[
 \begin{aligned}
 (E\otimes L^\vee)\otimes L&\longrightarrow E,
       &(v\otimes\lambda)\otimes l&\longmapsto\lambda(l)v,\\
 E&\longrightarrow(E\otimes L^\vee)\otimes L,
       &v&\longmapsto\sum_j(v\otimes\lambda_j)\otimes l_j,
 \end{aligned}
 \qquad \sum_jl_j\otimes\lambda_j=\operatorname{coev}_L(1).
\]
Both composites are the identity by evaluation and the identity tensor.
The distinguished line is sent by \(i\otimes l\mapsto i(l)\).
For every \(l,\lambda\), the line identity
\[
 q(l^2)(\lambda\otimes\lambda)(\Theta)=\lambda(l)^2
\]
holds: in a frame \(l=t e,\lambda=s e^\vee\), both sides are \(s^2t^2\).
It proves that the displayed evaluation isometry identifies the two
quadratic forms exactly.

For \(FG\), use the inverse pair
\[
 \begin{aligned}
 (E_0\otimes L)\otimes L^\vee&\longrightarrow E_0,
       &(x\otimes l)\otimes\lambda&\longmapsto\lambda(l)x,\\
 E_0&\longrightarrow(E_0\otimes L)\otimes L^\vee,
       &x&\longmapsto\sum_j(x\otimes l_j)\otimes\lambda_j .
 \end{aligned}
\]
The line component is the identity on \((L,q)\).
The distinguished section is \(e_0\otimes\operatorname{coev}_L(1)\),
which evaluates to \(e_0\).  The same line identity proves preservation
of \(Q_0\).  Both composites are again the identity.
Evaluation is natural under \(g\) and its inverse dual, so these two
comparisons commute with every displayed arrow.  The triangle
comparisons reduce locally to evaluation of a basis and its dual;
both are the identity.  This proves the claimed product equivalence
with complete inverse functors and natural comparisons.

For a base change \(f:S'\to S\), the dual comparison is locally
\[
 f^*(L^\vee)\longrightarrow(f^*L)^\vee,\qquad
 r\otimes\lambda\longmapsto
 \bigl(s\otimes l\longmapsto rs\,f^\sharp(\lambda(l))\bigr).
\]
In a frame \(e\) of \(L\), its inverse sends a functional \(\alpha\)
to \(\alpha(1\otimes e)\otimes e^\vee\). A change of frame
multiplies these two factors by opposite units, so the inverse
is independent of the frame. Both composites are the identity.
The same dual-basis formula applies to finite locally free bundles.
The identity tensor pulls back to the identity tensor, and both
evaluation inverses remain inverse. Thus the equivalence and
its arrows commute with arbitrary base change.

For specified group actions fixing \(L\) pointwise, give \(L\) its
trivial action.  Then \(F\) gives the action on the \(E\) factor of
\(E\otimes L^\vee\), and \(G\) gives the action on the \(E_0\) factor
of \(E_0\otimes L\).  The distinguished section is fixed, all specified
equivariant arrows remain equivariant, and both evaluation comparisons
commute with the action.
There is also an exact version retaining a specified nontrivial
isometric action \(\rho_L\) on the line: put
\(\rho_{E_0}=\rho_E\otimes(\rho_L^{-1})^\vee\), and reconstruct
\(\rho_E=\rho_{E_0}\otimes\rho_L\).  Equivariance of \(i\) makes the
section \(e_0\) fixed, and evaluation proves both inverse action
comparisons.  This latter version retains the line action as part of
the product data; it does not replace it by the trivial action.

\begin{theorem}[Invariant quadratic forms with their full coefficient scheme]
\label{qrd:thm-invariant-forms}
Let \(R\) be a commutative ring, \(n\geq1\), and
\(V=\bigoplus_{i=0}^n Ra_i\). Specify covectors by
\[
 \varphi_i(a_i)=-2,\qquad
 \varphi_i(a_{i-1})=1\ (i\geq1),\qquad
 \varphi_i(a_{i+1})=\beta_i\ (i<n),
\]
all other entries being zero, and set
\(\tau_i=1+a_i\varphi_i\).
These are involutions and nonconsecutive pairs commute.
Their invariant quadratic forms correspond bijectively to
\[
 (c,d)\in R^2,\qquad 2d=\beta_0d=0.
\]
The form and its inverse parameters are
\begin{align}
 c_0&=c,\quad c_1=\beta_0c+d,\quad
 c_i=(\beta_1\cdots\beta_{i-1})c_1\quad(i\geq2),\nonumber\\
 Q_{c,d}(x)&=\sum_{i=0}^n c_i x_i^2
             -\sum_{i=0}^{n-1}c_{i+1}x_i x_{i+1},
 \label{qrd:eq-invariant-form}\\
 c&=Q(a_0),\qquad d=Q(a_1)-\beta_0Q(a_0).\nonumber
\end{align}
On all \(R\)-algebras this functor is represented by
\(\operatorname{Spec}R[c,d]/(2d,\beta_0d)\).
The locus where \(Q(a_0)\) is a unit is \(D(c)\), and
the specified normalization \(Q(a_0)=1\) is the slice \(c=1\).
For \(n=0\) the answer is the single coefficient
\(Q=c_0x_0^2\). The coefficient maps are natural for
isomorphisms carrying the displayed based data to each other,
and the representing scheme commutes with arbitrary base change.
\end{theorem}
~~~~

**Evidence**

~~~~text
\subsection{The torsor of unit vectors and its line twists}
\label{qrd:case-unit-vectors}

Let \(L\) be an invertible module on \(S\) and
\(q:L^{\otimes2}\xrightarrow{\sim}\mathcal O_S\). Put
\(\Theta=q^{-1}(1)\). A section \(\ell\) has norm one exactly
when \(\ell^{\otimes2}=\Theta\), so the identity on sections
identifies its unit-vector sheaf with
\(Z(L,\Theta)\) in Theorem~\ref{kap:thm-associated-torsor}.
The inverse identification sends \((L,\Theta)\) to the unique
map \(q\) carrying the generating section \(\Theta\) to \(1\).
An isomorphism carrying one \(\Theta\) to another is exactly
an isometry for these maps. We use the complete functors and
inverse arrows already proved there.

The covering algebra is
\[
 \mathcal O_S\oplus L^\vee,\qquad
 (a,v)(b,w)=\bigl(ab+(v\otimes w)(\Theta),\,aw+bv\bigr).
\]
In a frame \(e\) with \(q(e^2)=a\), its equation is
\(z^2=a^{-1}\). The basis \(1,z\) makes the cover finite
faithfully flat of rank two. Its torsor maps are
\((z,\epsilon)\mapsto(z,\epsilon z)\) and
\((z,w)\mapsto(z,w/z)\); \(z\) is a unit.
The module of relative differentials is
\[
 A\,dz/(2z\,dz)\simeq (A/2A)\,dz .
\]
Over \(D(2)\) the defining polynomial has invertible derivative,
so the cover is etale. In a fiber of characteristic two its
displayed module of differentials is nonzero, since the rank-two
fiber algebra is nonzero. Thus its etale locus over the base
is exactly \(D(2)\). These explicit constructions agree with
the Kummer covering argument \cite{StacksKummerQuadraticC7}.

A global unit vector need not exist. Over \(\mathbb Q\), the
form \(q(x)=2x^2\) would require \(2m^2=n^2\) for relatively
prime integers \(m,n\) with \(n\ne0\). The equation forces
\(n\) even and then \(m\) even, a contradiction.
Over \(\mathbb F_2\), the form \(q(x)=x^2\) instead has
the covering algebra \(\mathbb F_2[z]/((z-1)^2)\);
the displayed nonzero differential also records its infinitesimal
structure.

For another square-trivialized line \((M,t)\), tensoring unit
vectors induces
\begin{equation}
 P(L,q)\times^{\mu_2}P(M,t)
 \xrightarrow{\sim}P(L\otimes M,q\otimes t),\qquad
 [\ell,m]\longmapsto\ell\otimes m .
 \label{qrd:eq-unit-tensor}
\end{equation}
The relation is \([\epsilon\ell,m]=[\ell,\epsilon m]\).
To invert the map, choose an fppf local unit vector \(\ell\)
in \(L\), and write a given unit vector \(v\) uniquely as
\(\ell\otimes m\). Its norm equation gives \(t(m^2)=1\).
Replacing \(\ell\) by \(\epsilon\ell\) replaces \(m\) by
\(\epsilon^{-1}m\), giving the same class. The inverse therefore
descends. Both composites fix the displayed representatives.
Isometries of the two lines act on the two representatives,
and their inverse maps act by their inverse isometries.

This same tensor operation has an exact projective comparison.
For a quadratic bundle \((E,Q)\) with distinguished line \(L\),
tensor by \((M,t)\). The maps
\[
 \begin{aligned}
 \mathbf P_{\mathrm{lin}}(E\otimes M)&\longrightarrow
                 \mathbf P_{\mathrm{lin}}(E),
       &A&\longmapsto A\otimes M^\vee,\\
 \mathbf P_{\mathrm{lin}}(E)&\longrightarrow
                 \mathbf P_{\mathrm{lin}}(E\otimes M),
       &B&\longmapsto B\otimes M
 \end{aligned}
\]
are inverse by the evaluation isomorphism \(M\otimes M^\vee
\simeq\mathcal O\). On a frame of \(M\), the equation
\((Q\otimes t)|_A=0\) is the equation \(Q|_{A\otimes M^\vee}=0\)
multiplied by an invertible coefficient. Hence the maps identify
the zero subschemes, including after nonreduced base changes.
The comparison for rigidified bundles is
\[
 (E\otimes M)\otimes(L\otimes M)^\vee
 \longrightarrow E\otimes L^\vee,\qquad
 e\otimes m\otimes\lambda\otimes\mu
 \longmapsto\mu(m)e\otimes\lambda .
\]
Its inverse inserts the canonical identity tensor of
\(M\otimes M^\vee\), locally \(m\otimes m^\vee\).
Frame changes multiply these two factors by inverse units,
so this inverse is global. The two composites are the identity.
Together with \eqref{qrd:eq-unit-tensor}, these formulas give
the precise relationship between a square-trivialized line twist,
its unit-vector torsor and the induced projective comparison.
All formulas commute with bundle isomorphisms and arbitrary
base changes.

\subsubsection*{The rigidification product and its inverse functor}
\label{qrd:case-rigidification-product}

We let \(\mathcal A(S)\) be the groupoid of a finite locally free \(E\), an
invertible \(L\) with specified inclusion \(i:L\hookrightarrow E\), and
a quadratic form \(Q\) whose restriction
\(q=Q|_L:L^{\otimes2}\xrightarrow{\sim}\mathcal O_S\) is invertible.
Let \(\mathcal B(S)\) consist of triples \((E_0,e_0,Q_0)\) with
\(Q_0(e_0)=1\), and let \(\mathcal L_2(S)\) be the groupoid of
square-trivialized lines.  An arrow of \(\mathcal A\) is a pair
\((f,g)\) with \(fi=i'g\) and preserving the two forms.
An arrow in the product groupoid is \((h,g)\), where
\(h(e_0)=e_0'\) and \(Q_0'h=Q_0\), and \(g\) is a line isometry.

The two functors are
\[
 \begin{split}
 F(E,L,i,Q)&=(E\otimes L^\vee,\ i,\ Q_0;\ L,q),\\
 Q_0(v\otimes\lambda)&=Q(v)(\lambda\otimes\lambda)(q^{-1}(1)),\\
 G(E_0,e_0,Q_0;L,q)&=(E_0\otimes L,\ L,\ l\mapsto e_0\otimes l,\
                         Q_0\otimes q).
 \end{split}
\]
The section denoted \(i\) in the first line is the image of
\(\operatorname{Hom}(L,E)\simeq E\otimes L^\vee\) of the specified
inclusion; locally it is \(i(e)\otimes e^\vee\).
In a frame \(e\) with \(q(e^2)=a\), one has
\[
 Q_0(i(e)\otimes e^\vee)=a\,a^{-1}=1.
\]
The formula for the quadratic law is independent of the frame: changing
\(e\) to \(s e\) changes the two relevant factors by \(s^2\) and
\(s^{-2}\).  It therefore defines a law on the whole tensor product.
Conversely \(Q_0(e_0)=1\) makes \(e_0\) a primitive vector: locally
its coordinate ideal contains the unit \(Q_0(e_0)\).  Thus
\(l\mapsto e_0\otimes l\) is a locally direct line inclusion.
Its restricted form is exactly \(q\), so both functors land in the
stated groupoids.

On arrows the formulas are
\[
 F(f,g)=\bigl(f\otimes(g^{-1})^\vee,\ g\bigr),
 \qquad G(h,g)=\bigl(h\otimes g,\ g\bigr).
\]
The first map carries \(i(e)\otimes e^\vee\) to
\(i'(g e)\otimes(g e)^\vee\), hence preserves the distinguished section.
Writing \(\Theta=q^{-1}(1)\) and
\(\Theta'=(q')^{-1}(1)\), the line isometry gives
\(\Theta'=g^{\otimes2}\Theta\).  Therefore
\[
 Q_0'\bigl(f(v)\otimes(\lambda g^{-1})\bigr)
  =Q(v)(\lambda\otimes\lambda)(\Theta).
\]
This proves its exact form compatibility.  The compatibility of
\(h\otimes g\) follows directly from
\(Q_0'h=Q_0\) and \(q'g^{\otimes2}=q\).
Tensor composition gives the functor laws; the inverse arrow formulas
use \(f^{-1},g^{-1}\), or \(h^{-1},g^{-1}\), respectively.

For \(GF\), the comparison with the original object is
\[
 \begin{aligned}
 (E\otimes L^\vee)\otimes L&\longrightarrow E,
       &(v\otimes\lambda)\otimes l&\longmapsto\lambda(l)v,\\
 E&\longrightarrow(E\otimes L^\vee)\otimes L,
       &v&\longmapsto\sum_j(v\otimes\lambda_j)\otimes l_j,
 \end{aligned}
 \qquad \sum_jl_j\otimes\lambda_j=\operatorname{coev}_L(1).
\]
Both composites are the identity by evaluation and the identity tensor.
The distinguished line is sent by \(i\otimes l\mapsto i(l)\).
For every \(l,\lambda\), the line identity
\[
 q(l^2)(\lambda\otimes\lambda)(\Theta)=\lambda(l)^2
\]
holds: in a frame \(l=t e,\lambda=s e^\vee\), both sides are \(s^2t^2\).
It proves that the displayed evaluation isometry identifies the two
quadratic forms exactly.

For \(FG\), use the inverse pair
\[
 \begin{aligned}
 (E_0\otimes L)\otimes L^\vee&\longrightarrow E_0,
       &(x\otimes l)\otimes\lambda&\longmapsto\lambda(l)x,\\
 E_0&\longrightarrow(E_0\otimes L)\otimes L^\vee,
       &x&\longmapsto\sum_j(x\otimes l_j)\otimes\lambda_j .
 \end{aligned}
\]
The line component is the identity on \((L,q)\).
The distinguished section is \(e_0\otimes\operatorname{coev}_L(1)\),
which evaluates to \(e_0\).  The same line identity proves preservation
of \(Q_0\).  Both composites are again the identity.
Evaluation is natural under \(g\) and its inverse dual, so these two
comparisons commute with every displayed arrow.  The triangle
comparisons reduce locally to evaluation of a basis and its dual;
both are the identity.  This proves the claimed product equivalence
with complete inverse functors and natural comparisons.

For a base change \(f:S'\to S\), the dual comparison is locally
\[
 f^*(L^\vee)\longrightarrow(f^*L)^\vee,\qquad
 r\otimes\lambda\longmapsto
 \bigl(s\otimes l\longmapsto rs\,f^\sharp(\lambda(l))\bigr).
\]
In a frame \(e\) of \(L\), its inverse sends a functional \(\alpha\)
to \(\alpha(1\otimes e)\otimes e^\vee\). A change of frame
multiplies these two factors by opposite units, so the inverse
is independent of the frame. Both composites are the identity.
The same dual-basis formula applies to finite locally free bundles.
The identity tensor pulls back to the identity tensor, and both
evaluation inverses remain inverse. Thus the equivalence and
its arrows commute with arbitrary base change.

For specified group actions fixing \(L\) pointwise, give \(L\) its
trivial action.  Then \(F\) gives the action on the \(E\) factor of
\(E\otimes L^\vee\), and \(G\) gives the action on the \(E_0\) factor
of \(E_0\otimes L\).  The distinguished section is fixed, all specified
equivariant arrows remain equivariant, and both evaluation comparisons
commute with the action.
There is also an exact version retaining a specified nontrivial
isometric action \(\rho_L\) on the line: put
\(\rho_{E_0}=\rho_E\otimes(\rho_L^{-1})^\vee\), and reconstruct
\(\rho_E=\rho_{E_0}\otimes\rho_L\).  Equivariance of \(i\) makes the
section \(e_0\) fixed, and evaluation proves both inverse action
comparisons.  This latter version retains the line action as part of
the product data; it does not replace it by the trivial action.

\begin{theorem}[Invariant quadratic forms with their full coefficient scheme]
\label{qrd:thm-invariant-forms}
Let \(R\) be a commutative ring, \(n\geq1\), and
\(V=\bigoplus_{i=0}^n Ra_i\). Specify covectors by
\[
 \varphi_i(a_i)=-2,\qquad
 \varphi_i(a_{i-1})=1\ (i\geq1),\qquad
 \varphi_i(a_{i+1})=\beta_i\ (i<n),
\]
all other entries being zero, and set
\(\tau_i=1+a_i\varphi_i\).
These are involutions and nonconsecutive pairs commute.
Their invariant quadratic forms correspond bijectively to
\[
 (c,d)\in R^2,\qquad 2d=\beta_0d=0.
\]
The form and its inverse parameters are
\begin{align}
 c_0&=c,\quad c_1=\beta_0c+d,\quad
 c_i=(\beta_1\cdots\beta_{i-1})c_1\quad(i\geq2),\nonumber\\
 Q_{c,d}(x)&=\sum_{i=0}^n c_i x_i^2
             -\sum_{i=0}^{n-1}c_{i+1}x_i x_{i+1},
 \label{qrd:eq-invariant-form}\\
 c&=Q(a_0),\qquad d=Q(a_1)-\beta_0Q(a_0).\nonumber
\end{align}
On all \(R\)-algebras this functor is represented by
\(\operatorname{Spec}R[c,d]/(2d,\beta_0d)\).
The locus where \(Q(a_0)\) is a unit is \(D(c)\), and
the specified normalization \(Q(a_0)=1\) is the slice \(c=1\).
For \(n=0\) the answer is the single coefficient
\(Q=c_0x_0^2\). The coefficient maps are natural for
isomorphisms carrying the displayed based data to each other,
and the representing scheme commutes with arbitrary base change.
\end{theorem}
~~~~

**Scope**

~~~~text
What still holds: The selected unit-vector/Kummer assertion is known and cited through the exact retained \(\Theta=q^{-1}(1)\) square-root equivalence. The new invariant-form theorem, tensor/projective maps and rigidification product retain separate current proof credit. Its all-ring parameter is \(2d=\beta_0d=0\), with exact scaling and base-change maps; the associated-reflection equation selects \(d=0\). No unspecified projective-lift category is classified.
~~~~

**Attribution**  
Individual-image clocks were not captured. Two later crop returns were truncated and receive no view credit. Check events recorded: independent re-proof; targeted proof check; used and rechecked in this run. The record names 4 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C72-SF\_UNIT\_RIGIDIFICATION

## T4-IV-SF-C72-SF_ANTIPODE

**Documented** · opposite antipode sign and complete specified-data kernel repair

Cote72 physical6--10; unfinished8, cancelled9 and opposite10 sign

*Version*  
Complete113-page primaryPDF and supplied French text; exact cancelled and unfinished source stages retained

**Reading or claim**

~~~~text
\subsubsection*{The antipode and the unfinished zero-parameter calculation}
\label{qrd:sf-antipode}

Physical9 retains the formula
\(-1_E+2p\ell/\rho\) below a cancelled argument, together
with a sign-verification note. Physical10 prints its negative.
Physical8 leaves the \(\beta=\rho=0\) bracket unfinished.
These source stages are read in the original images and
retained as such. The earlier assessment already identifies
the sign problem \cite{PriorAntipodeKernelC7}.

Theorem~\ref{qrd:thm-projective-kernel} proves the complete
kernel for its specified vector, covector and quadratic form.
For unit \(\rho\) and the displayed orthogonality identity,
its isomorphism with \(\mu_2\) gives the sign that fixes
both tensors. Multiplication by the scalar \(-1\)
proves equality of the two induced projective maps.
The negative matrix sends the tensors to their negatives;
surjectivity of \(\ell\) proves that both fixing equations
hold exactly on \(2=0\). The rational diagonal example
and the infinitesimal characteristic-two example verify
these assertions in the printed coordinates.
The polynomial kernel equations also apply when \(\rho\)
vanishes, with every datum still specified. We do not
assign missing tensors or a missing conclusion to the
unfinished source bracket.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The antipode and the unfinished zero-parameter calculation}
\label{qrd:sf-antipode}

Physical9 retains the formula
\(-1_E+2p\ell/\rho\) below a cancelled argument, together
with a sign-verification note. Physical10 prints its negative.
Physical8 leaves the \(\beta=\rho=0\) bracket unfinished.
These source stages are read in the original images and
retained as such. The earlier assessment already identifies
the sign problem \cite{PriorAntipodeKernelC7}.

Theorem~\ref{qrd:thm-projective-kernel} proves the complete
kernel for its specified vector, covector and quadratic form.
For unit \(\rho\) and the displayed orthogonality identity,
its isomorphism with \(\mu_2\) gives the sign that fixes
both tensors. Multiplication by the scalar \(-1\)
proves equality of the two induced projective maps.
The negative matrix sends the tensors to their negatives;
surjectivity of \(\ell\) proves that both fixing equations
hold exactly on \(2=0\). The rational diagonal example
and the infinitesimal characteristic-two example verify
these assertions in the printed coordinates.
The polynomial kernel equations also apply when \(\rho\)
vanishes, with every datum still specified. We do not
assign missing tensors or a missing conclusion to the
unfinished source bracket.

Throughout, \(\mathbf P_{\mathrm{lin}}(E)\) parametrizes locally
direct lines in \(E\). In the quotient convention it is
\(\mathbf P(E^\vee)\): dualizing a locally direct line
\(A\hookrightarrow E\) gives \(E^\vee\twoheadrightarrow A^\vee\);
dualizing that quotient recovers the line. These inverse operations
also specify the arrows and commute with every base change.

\begin{theorem}[The kernel on the distinguished projective hyperplane]
\label{qrd:thm-projective-kernel}
Let \(E\) be finite locally free, let
\(\ell:E\twoheadrightarrow\mathcal O_S\), and suppose
\(V=\ker\ell\) has positive rank. Specify \(p\in E\),
\(\rho=\ell(p)\), and a quadratic form \(Q\) on \(E\).
The ideal locally generated by the values of \(Q|_V\)
is \(\mathcal O_S\). Let \(G\) be the group sheaf of
automorphisms preserving \(Q,p,\ell\).
The kernel of \(G\to\operatorname{Aut}
(\mathbf P_{\mathrm{lin}}V)\) is the closed subscheme
of \(\mu_2\times E\) with equations
\begin{equation}
 \rho a=(1-\epsilon)p,\qquad
 \ell(a)=1-\epsilon,\qquad
 Q(a)\ell+\epsilon b_Q(a,-)=0.
 \label{qrd:eq-kernel-equations}
\end{equation}
Its map to \(G\), group law and inverse are
\begin{align}
 (\epsilon,a)&\longmapsto
           \epsilon1_E+a\otimes\ell,\nonumber\\
 (\epsilon,a)(\eta,b)&=(\epsilon\eta,a+\epsilon b),&
 (\epsilon,a)^{-1}&=(\epsilon,-\epsilon a).
 \label{qrd:eq-kernel-group}
\end{align}
The inverse correspondence recovers \(\epsilon\) from
the restriction to \(V\), and recovers
\(a=(g-\epsilon1)(e)\) from any local \(\ell(e)=1\).
The kernel on \(V\) itself is the closed subfunctor
\(\epsilon=1\), with additive law on \(a\).
The correspondence, equations and inverses commute with
all base changes and all isometries preserving \(p,\ell\).

For the further specified data \(\rho\in\mathcal O_S^\times\)
and \(b_Q(p,V)=0\), the kernel is isomorphic to \(\mu_2\):
\begin{equation}
 \epsilon\longmapsto
     \epsilon1_E+(1-\epsilon)p\ell/\rho .
 \label{qrd:eq-mu2-kernel}
\end{equation}
Its value at \(\epsilon=-1\) is
\(A=-1_E+2p\ell/\rho\).
It fixes \(p,\ell,Q\), squares to the identity, and
restricts to \(-1\) on \(V\).
The map \(-A\) induces the same projective map as \(A\);
its fixing equations for \(p,\ell\) hold precisely on
the locus \(2=0\).
\end{theorem}
~~~~

**Evidence**

~~~~text
Throughout, \(\mathbf P_{\mathrm{lin}}(E)\) parametrizes locally
direct lines in \(E\). In the quotient convention it is
\(\mathbf P(E^\vee)\): dualizing a locally direct line
\(A\hookrightarrow E\) gives \(E^\vee\twoheadrightarrow A^\vee\);
dualizing that quotient recovers the line. These inverse operations
also specify the arrows and commute with every base change.

\begin{theorem}[The kernel on the distinguished projective hyperplane]
\label{qrd:thm-projective-kernel}
Let \(E\) be finite locally free, let
\(\ell:E\twoheadrightarrow\mathcal O_S\), and suppose
\(V=\ker\ell\) has positive rank. Specify \(p\in E\),
\(\rho=\ell(p)\), and a quadratic form \(Q\) on \(E\).
The ideal locally generated by the values of \(Q|_V\)
is \(\mathcal O_S\). Let \(G\) be the group sheaf of
automorphisms preserving \(Q,p,\ell\).
The kernel of \(G\to\operatorname{Aut}
(\mathbf P_{\mathrm{lin}}V)\) is the closed subscheme
of \(\mu_2\times E\) with equations
\begin{equation}
 \rho a=(1-\epsilon)p,\qquad
 \ell(a)=1-\epsilon,\qquad
 Q(a)\ell+\epsilon b_Q(a,-)=0.
 \label{qrd:eq-kernel-equations}
\end{equation}
Its map to \(G\), group law and inverse are
\begin{align}
 (\epsilon,a)&\longmapsto
           \epsilon1_E+a\otimes\ell,\nonumber\\
 (\epsilon,a)(\eta,b)&=(\epsilon\eta,a+\epsilon b),&
 (\epsilon,a)^{-1}&=(\epsilon,-\epsilon a).
 \label{qrd:eq-kernel-group}
\end{align}
The inverse correspondence recovers \(\epsilon\) from
the restriction to \(V\), and recovers
\(a=(g-\epsilon1)(e)\) from any local \(\ell(e)=1\).
The kernel on \(V\) itself is the closed subfunctor
\(\epsilon=1\), with additive law on \(a\).
The correspondence, equations and inverses commute with
all base changes and all isometries preserving \(p,\ell\).

For the further specified data \(\rho\in\mathcal O_S^\times\)
and \(b_Q(p,V)=0\), the kernel is isomorphic to \(\mu_2\):
\begin{equation}
 \epsilon\longmapsto
     \epsilon1_E+(1-\epsilon)p\ell/\rho .
 \label{qrd:eq-mu2-kernel}
\end{equation}
Its value at \(\epsilon=-1\) is
\(A=-1_E+2p\ell/\rho\).
It fixes \(p,\ell,Q\), squares to the identity, and
restricts to \(-1\) on \(V\).
The map \(-A\) induces the same projective map as \(A\);
its fixing equations for \(p,\ell\) hold precisely on
the locus \(2=0\).
\end{theorem}
~~~~

**Scope**

~~~~text
What still holds: The source negative-antipode fixing claim is false as stated. The complete polynomial group-scheme kernel, all inverse maps, the \(\rho\)-unit \(\mu_2\) comparison and the exact \(2=0\) fixing locus repair that claim, including nonreduced characteristic two. The unfinished zero-parameter bracket retains its unspecified tensors and conclusion.
~~~~

**Attribution**  
Individual-image clocks were not captured. Two later crop returns were truncated and receive no view credit. Check events recorded: independent re-proof; targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C72-SF\_ANTIPODE
