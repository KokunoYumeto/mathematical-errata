# Alexander Grothendieck, cote84; separately identified supplied dossier

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

60 documented · 2 rejected · 2 unresolved

## T4-IV-SF-C84-ORIGINAL259

**Documented** · retained torsor/trace datum with exact coefficient maps

84 physical87--90

*Version*  
Complete primary PDF at recorded hash; precise historical assessment metadata retained

**Reading or claim**

~~~~text
\subsubsection*{The zero-parameter pushout and the typed trace condition}
\label{aqp:sf-zero-and-trace}
Cote~84, physical pages~87--89, folios~86--88, specializes the extension
product to zero parameter. Page~88 identifies the intermediate extension
with the fiber product of the two rows, and its last display gives
\((u_1,u_2)\mapsto u_1b_2+b_1u_2\). Page~89 calls the resulting torsor
the torsor induced by this homomorphism
\citep{Grothendieck84AdmissibleFormsC7,PriorZeroParameterTorsorC7}.
The inverse maps on p.~\pageref{aqp:case-zero-torsors} identify this
construction with the already proved quotient product.

The slanted margin on physical page~89 then returns to a
two-trivialized extension with invertible kernel and an admissible
quadratic form. It visibly writes \(T_Q=Q\). Here the left side is
the complementary trace section, while \(Q\) is the displayed quadratic
law. The typed condition is \(T_Q=T\).
The canonical multiplication isomorphism
\(L\cong\operatorname{Hom}(L,L^{\otimes2})\), its inverse, and the
complementary-section correspondence in
Proof~\ref{aqp:proof-admissible-product} give the exact repair:
\[
 B_Q(y,a u)=\pi(y)u
 \quad\Longleftrightarrow\quad
 \pi_Q=\pi
 \quad\Longleftrightarrow\quad T_Q=T.
\]
The same calculation proves the source's local coefficient torsor
assertion. The explicit two-chart example over
\(\mathbf P^1_{\mathbf F_2}\) proves that a global section need not
exist. The source's expression inside \(\operatorname{Sym}^2E\)
is recovered by the inverse formula \(N=x^2-bx+c\), with its full
origin substitution printed in the proof.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The zero-parameter pushout and the typed trace condition}
\label{aqp:sf-zero-and-trace}
Cote~84, physical pages~87--89, folios~86--88, specializes the extension
product to zero parameter. Page~88 identifies the intermediate extension
with the fiber product of the two rows, and its last display gives
\((u_1,u_2)\mapsto u_1b_2+b_1u_2\). Page~89 calls the resulting torsor
the torsor induced by this homomorphism
\citep{Grothendieck84AdmissibleFormsC7,PriorZeroParameterTorsorC7}.
The inverse maps on p.~\pageref{aqp:case-zero-torsors} identify this
construction with the already proved quotient product.

The slanted margin on physical page~89 then returns to a
two-trivialized extension with invertible kernel and an admissible
quadratic form. It visibly writes \(T_Q=Q\). Here the left side is
the complementary trace section, while \(Q\) is the displayed quadratic
law. The typed condition is \(T_Q=T\).
The canonical multiplication isomorphism
\(L\cong\operatorname{Hom}(L,L^{\otimes2})\), its inverse, and the
complementary-section correspondence in
Proof~\ref{aqp:proof-admissible-product} give the exact repair:
\[
 B_Q(y,a u)=\pi(y)u
 \quad\Longleftrightarrow\quad
 \pi_Q=\pi
 \quad\Longleftrightarrow\quad T_Q=T.
\]
The same calculation proves the source's local coefficient torsor
assertion. The explicit two-chart example over
\(\mathbf P^1_{\mathbf F_2}\) proves that a global section need not
exist. The source's expression inside \(\operatorname{Sym}^2E\)
is recovered by the inverse formula \(N=x^2-bx+c\), with its full
origin substitution printed in the proof.

\subsection{The zero-parameter pushout}
\label{aqp:case-zero-torsors}
We first specialize Theorem~\ref{chi:thm-product-functors} to
\(\chi=0\). Write
\[
 0\longrightarrow L_i\xrightarrow{a_i}E_i
   \xrightarrow{q_i}\mathcal O\longrightarrow0,
 \qquad
 \pi_i=b_iq_i,\qquad
 J=L_1\otimes L_2 .
\]
Here \(b_i\) is a section of \(L_i\). All statements are local on the
base and glue; no invertibility of \(L_i\) is required in this subsection.
There is an isomorphism
\[
 \Phi:(E_1\otimes E_2)/J
       \longrightarrow E_1\times_{\mathcal O}E_2,
 \qquad
 [x\otimes y]\longmapsto
       \bigl(q_2(y)x,q_1(x)y\bigr).
\]
To specify its inverse, choose \(q_i(x_i)=1\). A pair in the fiber product
has a unique expression
\((r x_1+a_1u_1,r x_2+a_2u_2)\). We send it to
\[
 [\,r x_1\otimes x_2+
       a_1u_1\otimes x_2+x_1\otimes a_2u_2\,].
\]
The two composites are the identity: on a tensor
\((r_1x_1+a_1u_1)\otimes(r_2x_2+a_2u_2)\), their difference from the
original tensor is its \(a_1u_1\otimes a_2u_2\) term, which is zero in
the quotient. On the displayed pair the two projections give precisely
its two entries. Thus the inverse is independent of the chosen lifts.

Put \(P_i=q_i^{-1}(1)\). On the kernel of this fiber-product row the
pushout map is
\[
 h:L_1\oplus L_2\longrightarrow J,\qquad
 h(u_1,u_2)=u_1\otimes b_2+b_1\otimes u_2 .
\]
Consequently the product torsor is
\[
 (P_1\times P_2)\mathbin{\times^{L_1\oplus L_2}}J.
\]
We use the relation
\([p+u,j]=[p,j+h(u)]\). Its exact comparison with the extension-product
torsor is
\[
 [(p_1,p_2),j]\longmapsto \tau(p_1,p_2)+a_P(j).
\]
It is well defined because the already proved tensor formula at
\(\chi=0\) gives
\(\tau(p_1+a_1u_1,p_2+a_2u_2)
=\tau(p_1,p_2)+a_P h(u_1,u_2)\).
Relative to a chosen pair \(p^0=(p_1^0,p_2^0)\), its inverse sends
\(\tau(p^0)+a_P(j)\) to \([p^0,j]\). Changing \(p^0\) changes \(j\)
by the negative of \(h\) of the same translation, so the inverse glues.
For compatible row maps \(\beta_i\) with quotient maps multiplication
by \(f_i\), the fiber-product map is
\[
 (e_1,e_2)\longmapsto
       (f_2\beta_1(e_1),f_1\beta_2(e_2)).
\]
Its two quotients both equal \(f_1f_2q\), and applying \(\Phi\) to
\(\beta_1\otimes\beta_2\) gives precisely this pair. This proves the
full linear naturality square. On the unit-fiber torsors we use
quotient-identity row maps; their maps on \(P_i\) and on the kernel
give the displayed torsor square, whose inverse is the same local
formula. General quotient maps are retained in the linear square,
without asserting that they preserve the unit fibers. Tensoring the
defining quotients gives the same formulas after arbitrary pullback,
as in the cited theorem.

\subsection{The integral quadratic formula}

We now take \(\chi=2\), and assume that \(L\) is an invertible module.
For an exact row
\[
 0\longrightarrow L\xrightarrow{a}E
   \xrightarrow{q}\mathcal O\longrightarrow0
 \quad\text{with}\quad \pi a=2\operatorname{id}_L,
\]
an admissible quadratic form means a homogeneous quadratic polynomial
law \(Q:E\to L^{\otimes2}\) with
\[
 Q(a u)=u^2,\qquad
 B_Q(y,a u)=\pi(y)u,\qquad
 B_Q(y,z)=Q(y+z)-Q(y)-Q(z).
\]
Products of line-valued sections in this section use the canonical
shuffle
\[
 (l_1\otimes l_1')\otimes(l_2\otimes l_2')
 \longmapsto(l_1\otimes l_2)\otimes(l_1'\otimes l_2')
\]
from \(L_1^{\otimes2}\otimes L_2^{\otimes2}\) to
\((L_1\otimes L_2)^{\otimes2}\). Its inverse groups the first and
third factors, and the second and fourth factors, respectively.
The two composites fix every pure tensor and hence every section.
The polynomial-law convention makes the identities valid on every
scalar extension, including rings with two elements.

\begin{theorem}[Admissible forms and their integral product]
\label{aqp:thm-admissible-product}
The sheaf of admissible forms on the fixed retracted row is a torsor
under \(L^{\otimes2}\), with action
\[
 (h,Q)\longmapsto Q+hq^2 .
\]
For \(q(x)=1\), put \(b=\pi(x)\). Its complete local parametrization is
\[
 Q(r x+a u)=u^2+rbu+r^2c,\qquad c\in L^{\otimes2}.
\]
Replacing \(x\) by \(x+a v\) sends
\[
 b\longmapsto b+2v,\qquad
 c\longmapsto c+bv+v^2.
\]
This is a torsor of local sections; a global admissible form is not
asserted to exist.

For two such rows and specified admissible forms \(Q_i\), let
\(P=E_1*E_2\) be the product of
Theorem~\ref{chi:thm-product-functors}, with kernel
\(J=L_1\otimes L_2\), quotient \(q_P\), retraction \(\Pi\),
and tensor map \(\tau\).
There is a unique admissible form \(Q:P\to J^{\otimes2}\) such that
\begin{align}
 Q\bigl(\tau(y_1,y_2)\bigr)
  ={}&q_2(y_2)^2Q_1(y_1)\delta_2
       +q_1(y_1)^2Q_2(y_2)\delta_1 \notag\\
     &+4Q_1(y_1)Q_2(y_2),
 \label{aqp:eq-homogenized}
\end{align}
where \(\delta_i=b_i^2-4c_i\).
At the product origin \(z=\tau(x_1,x_2)\), its coefficients are
\[
 b=b_1b_2,\qquad
 c=c_1b_2^2+c_2b_1^2-4c_1c_2,\qquad
 Q(rz+a_Pu)=u^2+rbu+r^2c .
\]
Its discriminant is \(\delta_1\delta_2\).
The construction commutes with compatible row isomorphisms preserving
the forms, and with arbitrary base change.
\end{theorem}
~~~~

**Evidence**

~~~~text
\subsection{The zero-parameter pushout}
\label{aqp:case-zero-torsors}
We first specialize Theorem~\ref{chi:thm-product-functors} to
\(\chi=0\). Write
\[
 0\longrightarrow L_i\xrightarrow{a_i}E_i
   \xrightarrow{q_i}\mathcal O\longrightarrow0,
 \qquad
 \pi_i=b_iq_i,\qquad
 J=L_1\otimes L_2 .
\]
Here \(b_i\) is a section of \(L_i\). All statements are local on the
base and glue; no invertibility of \(L_i\) is required in this subsection.
There is an isomorphism
\[
 \Phi:(E_1\otimes E_2)/J
       \longrightarrow E_1\times_{\mathcal O}E_2,
 \qquad
 [x\otimes y]\longmapsto
       \bigl(q_2(y)x,q_1(x)y\bigr).
\]
To specify its inverse, choose \(q_i(x_i)=1\). A pair in the fiber product
has a unique expression
\((r x_1+a_1u_1,r x_2+a_2u_2)\). We send it to
\[
 [\,r x_1\otimes x_2+
       a_1u_1\otimes x_2+x_1\otimes a_2u_2\,].
\]
The two composites are the identity: on a tensor
\((r_1x_1+a_1u_1)\otimes(r_2x_2+a_2u_2)\), their difference from the
original tensor is its \(a_1u_1\otimes a_2u_2\) term, which is zero in
the quotient. On the displayed pair the two projections give precisely
its two entries. Thus the inverse is independent of the chosen lifts.

Put \(P_i=q_i^{-1}(1)\). On the kernel of this fiber-product row the
pushout map is
\[
 h:L_1\oplus L_2\longrightarrow J,\qquad
 h(u_1,u_2)=u_1\otimes b_2+b_1\otimes u_2 .
\]
Consequently the product torsor is
\[
 (P_1\times P_2)\mathbin{\times^{L_1\oplus L_2}}J.
\]
We use the relation
\([p+u,j]=[p,j+h(u)]\). Its exact comparison with the extension-product
torsor is
\[
 [(p_1,p_2),j]\longmapsto \tau(p_1,p_2)+a_P(j).
\]
It is well defined because the already proved tensor formula at
\(\chi=0\) gives
\(\tau(p_1+a_1u_1,p_2+a_2u_2)
=\tau(p_1,p_2)+a_P h(u_1,u_2)\).
Relative to a chosen pair \(p^0=(p_1^0,p_2^0)\), its inverse sends
\(\tau(p^0)+a_P(j)\) to \([p^0,j]\). Changing \(p^0\) changes \(j\)
by the negative of \(h\) of the same translation, so the inverse glues.
For compatible row maps \(\beta_i\) with quotient maps multiplication
by \(f_i\), the fiber-product map is
\[
 (e_1,e_2)\longmapsto
       (f_2\beta_1(e_1),f_1\beta_2(e_2)).
\]
Its two quotients both equal \(f_1f_2q\), and applying \(\Phi\) to
\(\beta_1\otimes\beta_2\) gives precisely this pair. This proves the
full linear naturality square. On the unit-fiber torsors we use
quotient-identity row maps; their maps on \(P_i\) and on the kernel
give the displayed torsor square, whose inverse is the same local
formula. General quotient maps are retained in the linear square,
without asserting that they preserve the unit fibers. Tensoring the
defining quotients gives the same formulas after arbitrary pullback,
as in the cited theorem.

\subsection{The integral quadratic formula}

We now take \(\chi=2\), and assume that \(L\) is an invertible module.
For an exact row
\[
 0\longrightarrow L\xrightarrow{a}E
   \xrightarrow{q}\mathcal O\longrightarrow0
 \quad\text{with}\quad \pi a=2\operatorname{id}_L,
\]
an admissible quadratic form means a homogeneous quadratic polynomial
law \(Q:E\to L^{\otimes2}\) with
\[
 Q(a u)=u^2,\qquad
 B_Q(y,a u)=\pi(y)u,\qquad
 B_Q(y,z)=Q(y+z)-Q(y)-Q(z).
\]
Products of line-valued sections in this section use the canonical
shuffle
\[
 (l_1\otimes l_1')\otimes(l_2\otimes l_2')
 \longmapsto(l_1\otimes l_2)\otimes(l_1'\otimes l_2')
\]
from \(L_1^{\otimes2}\otimes L_2^{\otimes2}\) to
\((L_1\otimes L_2)^{\otimes2}\). Its inverse groups the first and
third factors, and the second and fourth factors, respectively.
The two composites fix every pure tensor and hence every section.
The polynomial-law convention makes the identities valid on every
scalar extension, including rings with two elements.

\begin{theorem}[Admissible forms and their integral product]
\label{aqp:thm-admissible-product}
The sheaf of admissible forms on the fixed retracted row is a torsor
under \(L^{\otimes2}\), with action
\[
 (h,Q)\longmapsto Q+hq^2 .
\]
For \(q(x)=1\), put \(b=\pi(x)\). Its complete local parametrization is
\[
 Q(r x+a u)=u^2+rbu+r^2c,\qquad c\in L^{\otimes2}.
\]
Replacing \(x\) by \(x+a v\) sends
\[
 b\longmapsto b+2v,\qquad
 c\longmapsto c+bv+v^2.
\]
This is a torsor of local sections; a global admissible form is not
asserted to exist.

For two such rows and specified admissible forms \(Q_i\), let
\(P=E_1*E_2\) be the product of
Theorem~\ref{chi:thm-product-functors}, with kernel
\(J=L_1\otimes L_2\), quotient \(q_P\), retraction \(\Pi\),
and tensor map \(\tau\).
There is a unique admissible form \(Q:P\to J^{\otimes2}\) such that
\begin{align}
 Q\bigl(\tau(y_1,y_2)\bigr)
  ={}&q_2(y_2)^2Q_1(y_1)\delta_2
       +q_1(y_1)^2Q_2(y_2)\delta_1 \notag\\
     &+4Q_1(y_1)Q_2(y_2),
 \label{aqp:eq-homogenized}
\end{align}
where \(\delta_i=b_i^2-4c_i\).
At the product origin \(z=\tau(x_1,x_2)\), its coefficients are
\[
 b=b_1b_2,\qquad
 c=c_1b_2^2+c_2b_1^2-4c_1c_2,\qquad
 Q(rz+a_Pu)=u^2+rbu+r^2c .
\]
Its discriminant is \(\delta_1\delta_2\).
The construction commutes with compatible row isomorphisms preserving
the forms, and with arbitrary base change.
\end{theorem}
~~~~

**Scope**

~~~~text
What still holds: The zero-parameter product torsor has both explicit quotient/fibre-product inverses and the complete row-map square. The admissible-form sheaf is an \(L^{\otimes2}\)-torsor with exact trace datum, origin maps and the stated projective-line obstruction to a global section; the symmetric-square interpretation has both coefficient inverses.
~~~~

**Attribution**  
No undecided glyph is used as a hypothesis. Check events recorded: independent re-proof; targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL259

## T4-IV-SF-C84-ORIGINAL260

**Documented** · complete integral verification of the stated homogeneous identity

84 physical90--92

*Version*  
Complete primary PDF at recorded hash; precise historical assessment metadata retained

**Reading or claim**

~~~~text
\subsubsection*{The integral substitution left to be checked}
\label{aqp:sf-integral-product}
Physical page~90, folio~89, gives the product formula on affine
sections; its slanted addition gives the full homogeneous version
with both squared augmentations. Page~91 computes the product
discriminant. Physical page~92 expressly calls division by four
heuristic and says that the full substitution must be proved
\citep{Grothendieck84AdmissibleFormsC7,PriorAdmissibleQuadraticProductC7}.
Thus its source status is a sketched proof, with that computation
still requested. Equation~\eqref{aqp:eq-homogenized} and its complete
coefficient expansion supply the computation without dividing by
four. The origin-change identities prove that the local construction
glues. Its identity-basis comparison and inverse identify the
resulting cover with the existing integral algebra product of
Proposition~\ref{qap:prop-integral-product}; that earlier construction
and its human-source comparison are reused rather than counted as
another product theorem.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The integral substitution left to be checked}
\label{aqp:sf-integral-product}
Physical page~90, folio~89, gives the product formula on affine
sections; its slanted addition gives the full homogeneous version
with both squared augmentations. Page~91 computes the product
discriminant. Physical page~92 expressly calls division by four
heuristic and says that the full substitution must be proved
\citep{Grothendieck84AdmissibleFormsC7,PriorAdmissibleQuadraticProductC7}.
Thus its source status is a sketched proof, with that computation
still requested. Equation~\eqref{aqp:eq-homogenized} and its complete
coefficient expansion supply the computation without dividing by
four. The origin-change identities prove that the local construction
glues. Its identity-basis comparison and inverse identify the
resulting cover with the existing integral algebra product of
Proposition~\ref{qap:prop-integral-product}; that earlier construction
and its human-source comparison are reused rather than counted as
another product theorem.

\subsection{The integral quadratic formula}

We now take \(\chi=2\), and assume that \(L\) is an invertible module.
For an exact row
\[
 0\longrightarrow L\xrightarrow{a}E
   \xrightarrow{q}\mathcal O\longrightarrow0
 \quad\text{with}\quad \pi a=2\operatorname{id}_L,
\]
an admissible quadratic form means a homogeneous quadratic polynomial
law \(Q:E\to L^{\otimes2}\) with
\[
 Q(a u)=u^2,\qquad
 B_Q(y,a u)=\pi(y)u,\qquad
 B_Q(y,z)=Q(y+z)-Q(y)-Q(z).
\]
Products of line-valued sections in this section use the canonical
shuffle
\[
 (l_1\otimes l_1')\otimes(l_2\otimes l_2')
 \longmapsto(l_1\otimes l_2)\otimes(l_1'\otimes l_2')
\]
from \(L_1^{\otimes2}\otimes L_2^{\otimes2}\) to
\((L_1\otimes L_2)^{\otimes2}\). Its inverse groups the first and
third factors, and the second and fourth factors, respectively.
The two composites fix every pure tensor and hence every section.
The polynomial-law convention makes the identities valid on every
scalar extension, including rings with two elements.

\begin{theorem}[Admissible forms and their integral product]
\label{aqp:thm-admissible-product}
The sheaf of admissible forms on the fixed retracted row is a torsor
under \(L^{\otimes2}\), with action
\[
 (h,Q)\longmapsto Q+hq^2 .
\]
For \(q(x)=1\), put \(b=\pi(x)\). Its complete local parametrization is
\[
 Q(r x+a u)=u^2+rbu+r^2c,\qquad c\in L^{\otimes2}.
\]
Replacing \(x\) by \(x+a v\) sends
\[
 b\longmapsto b+2v,\qquad
 c\longmapsto c+bv+v^2.
\]
This is a torsor of local sections; a global admissible form is not
asserted to exist.

For two such rows and specified admissible forms \(Q_i\), let
\(P=E_1*E_2\) be the product of
Theorem~\ref{chi:thm-product-functors}, with kernel
\(J=L_1\otimes L_2\), quotient \(q_P\), retraction \(\Pi\),
and tensor map \(\tau\).
There is a unique admissible form \(Q:P\to J^{\otimes2}\) such that
\begin{align}
 Q\bigl(\tau(y_1,y_2)\bigr)
  ={}&q_2(y_2)^2Q_1(y_1)\delta_2
       +q_1(y_1)^2Q_2(y_2)\delta_1 \notag\\
     &+4Q_1(y_1)Q_2(y_2),
 \label{aqp:eq-homogenized}
\end{align}
where \(\delta_i=b_i^2-4c_i\).
At the product origin \(z=\tau(x_1,x_2)\), its coefficients are
\[
 b=b_1b_2,\qquad
 c=c_1b_2^2+c_2b_1^2-4c_1c_2,\qquad
 Q(rz+a_Pu)=u^2+rbu+r^2c .
\]
Its discriminant is \(\delta_1\delta_2\).
The construction commutes with compatible row isomorphisms preserving
the forms, and with arbitrary base change.
\end{theorem}
~~~~

**Evidence**

~~~~text
\subsection{The integral quadratic formula}

We now take \(\chi=2\), and assume that \(L\) is an invertible module.
For an exact row
\[
 0\longrightarrow L\xrightarrow{a}E
   \xrightarrow{q}\mathcal O\longrightarrow0
 \quad\text{with}\quad \pi a=2\operatorname{id}_L,
\]
an admissible quadratic form means a homogeneous quadratic polynomial
law \(Q:E\to L^{\otimes2}\) with
\[
 Q(a u)=u^2,\qquad
 B_Q(y,a u)=\pi(y)u,\qquad
 B_Q(y,z)=Q(y+z)-Q(y)-Q(z).
\]
Products of line-valued sections in this section use the canonical
shuffle
\[
 (l_1\otimes l_1')\otimes(l_2\otimes l_2')
 \longmapsto(l_1\otimes l_2)\otimes(l_1'\otimes l_2')
\]
from \(L_1^{\otimes2}\otimes L_2^{\otimes2}\) to
\((L_1\otimes L_2)^{\otimes2}\). Its inverse groups the first and
third factors, and the second and fourth factors, respectively.
The two composites fix every pure tensor and hence every section.
The polynomial-law convention makes the identities valid on every
scalar extension, including rings with two elements.

\begin{theorem}[Admissible forms and their integral product]
\label{aqp:thm-admissible-product}
The sheaf of admissible forms on the fixed retracted row is a torsor
under \(L^{\otimes2}\), with action
\[
 (h,Q)\longmapsto Q+hq^2 .
\]
For \(q(x)=1\), put \(b=\pi(x)\). Its complete local parametrization is
\[
 Q(r x+a u)=u^2+rbu+r^2c,\qquad c\in L^{\otimes2}.
\]
Replacing \(x\) by \(x+a v\) sends
\[
 b\longmapsto b+2v,\qquad
 c\longmapsto c+bv+v^2.
\]
This is a torsor of local sections; a global admissible form is not
asserted to exist.

For two such rows and specified admissible forms \(Q_i\), let
\(P=E_1*E_2\) be the product of
Theorem~\ref{chi:thm-product-functors}, with kernel
\(J=L_1\otimes L_2\), quotient \(q_P\), retraction \(\Pi\),
and tensor map \(\tau\).
There is a unique admissible form \(Q:P\to J^{\otimes2}\) such that
\begin{align}
 Q\bigl(\tau(y_1,y_2)\bigr)
  ={}&q_2(y_2)^2Q_1(y_1)\delta_2
       +q_1(y_1)^2Q_2(y_2)\delta_1 \notag\\
     &+4Q_1(y_1)Q_2(y_2),
 \label{aqp:eq-homogenized}
\end{align}
where \(\delta_i=b_i^2-4c_i\).
At the product origin \(z=\tau(x_1,x_2)\), its coefficients are
\[
 b=b_1b_2,\qquad
 c=c_1b_2^2+c_2b_1^2-4c_1c_2,\qquad
 Q(rz+a_Pu)=u^2+rbu+r^2c .
\]
Its discriminant is \(\delta_1\delta_2\).
The construction commutes with compatible row isomorphisms preserving
the forms, and with arbitrary base change.
\end{theorem}
~~~~

**Scope**  
What still holds: The complete integral homogeneous product identity retains both augmentation squares, all origin/frame transitions, discriminant multiplication, isometry and arbitrary base change. Its identity-basis comparison with the existing quadratic-algebra product is explicit; the product theorem itself is a declared exact input.

**Attribution**  
No undecided glyph is used as a hypothesis. Check events recorded: independent re-proof; targeted proof check; used and rechecked in this run. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL260

## T4-IV-SF-C84-ORIGINAL261

**Documented** · retained source correction and precise geometric flatness locus

84 physical93

*Version*  
Complete primary PDF at recorded hash; precise historical assessment metadata retained

**Reading or claim**

~~~~text
\subsubsection*{The author's deleted characteristic restriction}
\label{aqp:sf-flat-locus}
The end of physical page~92 and the first lines of page~93,
folios~91--92, assert faithful flatness away from the simultaneous
nonétale locus. On page~93 the restriction to \(V(2)\), and the
words specifying characteristic two, are deleted. The subsequent
calculation on that leaf is crossed out
\citep{Grothendieck84AdmissibleFormsC7,PriorQuadraticFlatLocusC7}.
We retain the corrected all-characteristic assertion. The good-open
isomorphisms on p.~\pageref{aqp:case-flat-locus} are exactly those of
Proposition~\ref{qap:prop-relative-trace}. The remaining calculation
identifies the two double-root fibers and the failed tensor map,
including its nonzero kernel class. It does not revive the crossed-out
calculation as a completed source proof.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The author's deleted characteristic restriction}
\label{aqp:sf-flat-locus}
The end of physical page~92 and the first lines of page~93,
folios~91--92, assert faithful flatness away from the simultaneous
nonétale locus. On page~93 the restriction to \(V(2)\), and the
words specifying characteristic two, are deleted. The subsequent
calculation on that leaf is crossed out
\citep{Grothendieck84AdmissibleFormsC7,PriorQuadraticFlatLocusC7}.
We retain the corrected all-characteristic assertion. The good-open
isomorphisms on p.~\pageref{aqp:case-flat-locus} are exactly those of
Proposition~\ref{qap:prop-relative-trace}. The remaining calculation
identifies the two double-root fibers and the failed tensor map,
including its nonzero kernel class. It does not revive the crossed-out
calculation as a completed source proof.

\subsection{The integral quadratic formula}

We now take \(\chi=2\), and assume that \(L\) is an invertible module.
For an exact row
\[
 0\longrightarrow L\xrightarrow{a}E
   \xrightarrow{q}\mathcal O\longrightarrow0
 \quad\text{with}\quad \pi a=2\operatorname{id}_L,
\]
an admissible quadratic form means a homogeneous quadratic polynomial
law \(Q:E\to L^{\otimes2}\) with
\[
 Q(a u)=u^2,\qquad
 B_Q(y,a u)=\pi(y)u,\qquad
 B_Q(y,z)=Q(y+z)-Q(y)-Q(z).
\]
Products of line-valued sections in this section use the canonical
shuffle
\[
 (l_1\otimes l_1')\otimes(l_2\otimes l_2')
 \longmapsto(l_1\otimes l_2)\otimes(l_1'\otimes l_2')
\]
from \(L_1^{\otimes2}\otimes L_2^{\otimes2}\) to
\((L_1\otimes L_2)^{\otimes2}\). Its inverse groups the first and
third factors, and the second and fourth factors, respectively.
The two composites fix every pure tensor and hence every section.
The polynomial-law convention makes the identities valid on every
scalar extension, including rings with two elements.

\subsection{The exact flatness locus}
\label{aqp:case-flat-locus}
We retain the same map \(C\to B=A_1\otimes_R A_2\).
On \(D(\delta_1)\), Proposition~\ref{qap:prop-relative-trace} gives
\[
 F:C\otimes_R A_1\xrightarrow{\sim}B,\qquad
 c\otimes a\longmapsto i(c)(a\otimes1).
\]
For completeness, its exact inverse is already fixed by the following
values. In \(C\otimes A_1\), put
\[
 x=1\otimes u_1,\quad V=U\otimes1-b_2x,\quad
 W=(U\otimes1)x+b_1b_2x+b_2c_1 .
\]
Then
\[
 u_1\longmapsto x,\qquad
 u_2\longmapsto\frac{b_1V+2W}{\delta_1},\qquad
 u_1u_2\longmapsto\frac{-2c_1V-b_1W}{\delta_1}.
\]
The numerator matrix
\[
 M=\begin{pmatrix}b_1&2\\-2c_1&-b_1\end{pmatrix}
\]
satisfies \(M^2=\delta_1 I_2\), so its inverse is
\(\delta_1^{-1}M\).
This is the previously proved inverse, not a second product
construction. It makes \(B\) free of rank two over \(C\). Interchanging
the indices proves the same assertion on \(D(\delta_2)\).
The discriminant criterion of Proposition~\ref{etp:prop-etale-product}
therefore gives a finite faithfully flat cover of rank two over the
base open where at least one input cover is étale.

We prove the necessity on every geometric base fiber, including
characteristic two. Over an algebraically closed field \(k\), a
nonétale quadratic polynomial has a double root \(r_i\). Translation
\(u_i=\epsilon_i+r_i\) identifies it, with inverse
\(\epsilon_i=u_i-r_i\), with \(k[\epsilon_i]/(\epsilon_i^2)\).
The induced affine-generator change
\(U'=U+2r_1r_2\) identifies the product and its tensor map with
\[
 C_k=k[U']/((U')^2),\qquad
 B_k=k[\epsilon_1,\epsilon_2]/(\epsilon_1^2,\epsilon_2^2),
 \qquad i(U')=2\epsilon_1\epsilon_2 .
\]
These substitutions have the displayed additive inverses.

The injection \((U')\hookrightarrow C_k\), after tensoring with \(B_k\),
is the map
\[
 B_k/U'B_k\longrightarrow B_k,\qquad
 [b]\longmapsto 2\epsilon_1\epsilon_2 b .
\]
Indeed, the isomorphism
\((U')\otimes_{C_k}B_k\cong B_k/U'B_k\) sends \(U'\otimes b\) to
\([b]\), with inverse \([b]\mapsto U'\otimes b\); its inverse is well
defined because \((U')^2=0\). The nonzero class of \(\epsilon_1\)
is killed. It is nonzero since \(U'B_k\) is contained in the span of
\(\epsilon_1\epsilon_2\), whereas
\(1,\epsilon_1,\epsilon_2,\epsilon_1\epsilon_2\) is a basis.
This remains true when two is zero, in which case \(U'B_k=0\).
Thus this tensor map is not injective, and \(B_k\) is not flat over
\(C_k\).

The coefficient-base-change comparison used here is the isomorphism
\[
 B\otimes_C(C\otimes_R k)\longrightarrow B\otimes_R k,\qquad
 b\otimes(c\otimes\lambda)\longmapsto bc\otimes\lambda .
\]
Its inverse sends \(b\otimes\lambda\) to
\(b\otimes(1\otimes\lambda)\); the balancing relations give both
inverse identities. Flatness is preserved under this comparison:
an injection of \(C\otimes_R k\)-modules is also an injection of
\(C\)-modules, and tensoring it with a flat \(C\)-module is injective.
Hence no base open containing such a geometric fiber can make the
cover flat.
The maximal base open on which this finite morphism is faithfully
flat is exactly \(D(\delta_1)\cup D(\delta_2)\).
This is the source's corrected scope; no characteristic restriction
survives.
~~~~

**Evidence**

~~~~text
\subsection{The integral quadratic formula}

We now take \(\chi=2\), and assume that \(L\) is an invertible module.
For an exact row
\[
 0\longrightarrow L\xrightarrow{a}E
   \xrightarrow{q}\mathcal O\longrightarrow0
 \quad\text{with}\quad \pi a=2\operatorname{id}_L,
\]
an admissible quadratic form means a homogeneous quadratic polynomial
law \(Q:E\to L^{\otimes2}\) with
\[
 Q(a u)=u^2,\qquad
 B_Q(y,a u)=\pi(y)u,\qquad
 B_Q(y,z)=Q(y+z)-Q(y)-Q(z).
\]
Products of line-valued sections in this section use the canonical
shuffle
\[
 (l_1\otimes l_1')\otimes(l_2\otimes l_2')
 \longmapsto(l_1\otimes l_2)\otimes(l_1'\otimes l_2')
\]
from \(L_1^{\otimes2}\otimes L_2^{\otimes2}\) to
\((L_1\otimes L_2)^{\otimes2}\). Its inverse groups the first and
third factors, and the second and fourth factors, respectively.
The two composites fix every pure tensor and hence every section.
The polynomial-law convention makes the identities valid on every
scalar extension, including rings with two elements.

\subsection{The exact flatness locus}
\label{aqp:case-flat-locus}
We retain the same map \(C\to B=A_1\otimes_R A_2\).
On \(D(\delta_1)\), Proposition~\ref{qap:prop-relative-trace} gives
\[
 F:C\otimes_R A_1\xrightarrow{\sim}B,\qquad
 c\otimes a\longmapsto i(c)(a\otimes1).
\]
For completeness, its exact inverse is already fixed by the following
values. In \(C\otimes A_1\), put
\[
 x=1\otimes u_1,\quad V=U\otimes1-b_2x,\quad
 W=(U\otimes1)x+b_1b_2x+b_2c_1 .
\]
Then
\[
 u_1\longmapsto x,\qquad
 u_2\longmapsto\frac{b_1V+2W}{\delta_1},\qquad
 u_1u_2\longmapsto\frac{-2c_1V-b_1W}{\delta_1}.
\]
The numerator matrix
\[
 M=\begin{pmatrix}b_1&2\\-2c_1&-b_1\end{pmatrix}
\]
satisfies \(M^2=\delta_1 I_2\), so its inverse is
\(\delta_1^{-1}M\).
This is the previously proved inverse, not a second product
construction. It makes \(B\) free of rank two over \(C\). Interchanging
the indices proves the same assertion on \(D(\delta_2)\).
The discriminant criterion of Proposition~\ref{etp:prop-etale-product}
therefore gives a finite faithfully flat cover of rank two over the
base open where at least one input cover is étale.

We prove the necessity on every geometric base fiber, including
characteristic two. Over an algebraically closed field \(k\), a
nonétale quadratic polynomial has a double root \(r_i\). Translation
\(u_i=\epsilon_i+r_i\) identifies it, with inverse
\(\epsilon_i=u_i-r_i\), with \(k[\epsilon_i]/(\epsilon_i^2)\).
The induced affine-generator change
\(U'=U+2r_1r_2\) identifies the product and its tensor map with
\[
 C_k=k[U']/((U')^2),\qquad
 B_k=k[\epsilon_1,\epsilon_2]/(\epsilon_1^2,\epsilon_2^2),
 \qquad i(U')=2\epsilon_1\epsilon_2 .
\]
These substitutions have the displayed additive inverses.

The injection \((U')\hookrightarrow C_k\), after tensoring with \(B_k\),
is the map
\[
 B_k/U'B_k\longrightarrow B_k,\qquad
 [b]\longmapsto 2\epsilon_1\epsilon_2 b .
\]
Indeed, the isomorphism
\((U')\otimes_{C_k}B_k\cong B_k/U'B_k\) sends \(U'\otimes b\) to
\([b]\), with inverse \([b]\mapsto U'\otimes b\); its inverse is well
defined because \((U')^2=0\). The nonzero class of \(\epsilon_1\)
is killed. It is nonzero since \(U'B_k\) is contained in the span of
\(\epsilon_1\epsilon_2\), whereas
\(1,\epsilon_1,\epsilon_2,\epsilon_1\epsilon_2\) is a basis.
This remains true when two is zero, in which case \(U'B_k=0\).
Thus this tensor map is not injective, and \(B_k\) is not flat over
\(C_k\).

The coefficient-base-change comparison used here is the isomorphism
\[
 B\otimes_C(C\otimes_R k)\longrightarrow B\otimes_R k,\qquad
 b\otimes(c\otimes\lambda)\longmapsto bc\otimes\lambda .
\]
Its inverse sends \(b\otimes\lambda\) to
\(b\otimes(1\otimes\lambda)\); the balancing relations give both
inverse identities. Flatness is preserved under this comparison:
an injection of \(C\otimes_R k\)-modules is also an injection of
\(C\)-modules, and tensoring it with a flat \(C\)-module is injective.
Hence no base open containing such a geometric fiber can make the
cover flat.
The maximal base open on which this finite morphism is faithfully
flat is exactly \(D(\delta_1)\cup D(\delta_2)\).
This is the source's corrected scope; no characteristic restriction
survives.
~~~~

**Scope**  
What still holds: The maximal base open with at least one étale input gives finite faithful flatness through the already proved relative-trace inverse. When both geometric inputs are nonétale, the displayed ideal tensor map fails injectivity in every characteristic. This is a bounded deduction using the exact earlier inverse, not another whole-product theorem.

**Attribution**  
No undecided glyph is used as a hypothesis. Check events recorded: independent re-proof; targeted proof check. The record names 4 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL261

## T4-IV-SF-C84-ORIGINAL216

**Documented** · known source assertion with bounded type/sign repair

Physical12--14/18

*Version*  
Complete193-page primary PDF; historical assessments26November2026

**Reading or claim**

~~~~text
\subsubsection*{The scalar tensor, the determinant twist and the opposite sign}
\label{swf:sf-wedge-sign}
We read the complete original images and supplied
transcriptions of physical pages~12,13,14,18,
folios~11,12,13,17
\citep{Grothendieck84SimilarityWedgeC7}.
The determinant duality, the alternating-tensor
sequence and the scalar quotient are stated there.
Theorem~\ref{swf:thm-wedge} credits their mathematical
content and gives every inverse map
\citep{IV216EarlierDossier}.
In particular the scalar identity maps to
\[
 (e_1\otimes e_2-e_2\otimes e_1)\otimes
          (e_1\wedge e_2)^\vee ,
\]
which is exactly the alternating inclusion of the
unit in the twisted tensor sequence.

The boxed formula on physical page~18 has wedge order
\(u(x)\wedge x\), followed by an explicit sign-check
remark. The retained coefficient row is
\((c,d-a,-b)\), and the displayed reciprocal matrix
has the same signs as that row.
The chapter proves that this row represents
\(x\wedge u(x)\).
The symmetric quotient of the full tensor map has
coefficients \((b,d-a,-c)\); the determinant-duality
comparison sends them to
\[
 (-c,a-d,b)=-(c,d-a,-b).
\]
Thus target multiplication by \(-1\), with itself
as inverse, relates the two wedge orders exactly.
The integral matrix example in the chapter evaluates
both orders on the same vector and verifies the sign.
The source's marginal exponent qualifications on
physical page~13 are preserved; the twist in the
chapter is established by its displayed tensor maps.

The four historical assessments are dated 26 November
2026. Entries 213 and 214 name argument 84P01 and checks
R84-23 and R84-22, respectively. Entries 215 and 216
name argument 84P02 and checks R84-02/R84-03 and
R84-01, respectively. Their shared programs were not
rerun here. Missing historical author, model and settings
mentions are listed in the checkpoint note.
The current full proofs and separate derivations are
by GPT-6 Astra (OpenAI), ChatGPT Pro mode; reused
quadratic discriminant and determinant-duality inputs
retain their earlier attribution and check events.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The scalar tensor, the determinant twist and the opposite sign}
\label{swf:sf-wedge-sign}
We read the complete original images and supplied
transcriptions of physical pages~12,13,14,18,
folios~11,12,13,17
\citep{Grothendieck84SimilarityWedgeC7}.
The determinant duality, the alternating-tensor
sequence and the scalar quotient are stated there.
Theorem~\ref{swf:thm-wedge} credits their mathematical
content and gives every inverse map
\citep{IV216EarlierDossier}.
In particular the scalar identity maps to
\[
 (e_1\otimes e_2-e_2\otimes e_1)\otimes
          (e_1\wedge e_2)^\vee ,
\]
which is exactly the alternating inclusion of the
unit in the twisted tensor sequence.

The boxed formula on physical page~18 has wedge order
\(u(x)\wedge x\), followed by an explicit sign-check
remark. The retained coefficient row is
\((c,d-a,-b)\), and the displayed reciprocal matrix
has the same signs as that row.
The chapter proves that this row represents
\(x\wedge u(x)\).
The symmetric quotient of the full tensor map has
coefficients \((b,d-a,-c)\); the determinant-duality
comparison sends them to
\[
 (-c,a-d,b)=-(c,d-a,-b).
\]
Thus target multiplication by \(-1\), with itself
as inverse, relates the two wedge orders exactly.
The integral matrix example in the chapter evaluates
both orders on the same vector and verifies the sign.
The source's marginal exponent qualifications on
physical page~13 are preserved; the twist in the
chapter is established by its displayed tensor maps.

The four historical assessments are dated 26 November
2026. Entries 213 and 214 name argument 84P01 and checks
R84-23 and R84-22, respectively. Entries 215 and 216
name argument 84P02 and checks R84-02/R84-03 and
R84-01, respectively. Their shared programs were not
rerun here. Missing historical author, model and settings
mentions are listed in the checkpoint note.
The current full proofs and separate derivations are
by GPT-6 Astra (OpenAI), ChatGPT Pro mode; reused
quadratic discriminant and determinant-duality inputs
retain their earlier attribution and check events.

\subsection{The determinant value line and the wedge sign}

Let \(E\) have rank two and put \(L=\bigwedge^2E\).
Define the intrinsic determinant-duality map
\[
 j:E\longrightarrow E^\vee\otimes L,\qquad
 j(x)(y)=x\wedge y .
                                                               \tag{12}
\]
For a basis \(e_1,e_2\), with \(d=e_1\wedge e_2\),
its two inverse formulas are
\[
\begin{split}
 ae_1+be_2&\longmapsto(-b e_1^\vee+a e_2^\vee)\otimes d,\\
 (r e_1^\vee+s e_2^\vee)\otimes d
       &\longmapsto se_1-re_2 .
\end{split}                                                     \tag{13}
\]
Substituting in either order gives the starting
coefficients. The wedge definition makes this the
same determinant duality already used in the paired
product constructions.

\begin{theorem}[The scalar kernel and its exact wedge quotient]
\label{swf:thm-wedge}
The map
\[
 F:\operatorname{End}(E)\longrightarrow
       \operatorname{Sym}^2(E^\vee)\otimes L,\qquad
 F(u)(x)=x\wedge u(x)
                                                               \tag{14}
\]
gives the exact sequence of sheaves
\[
 0\longrightarrow\mathcal O_X
   \xrightarrow{\,r\mapsto rI\,}\operatorname{End}(E)
   \xrightarrow{\,F\,}\operatorname{Sym}^2(E^\vee)\otimes L
   \longrightarrow0 .
                                                               \tag{15}
\]
For \(u=\begin{pmatrix}a&b\\c&d_0\end{pmatrix}\),
the coefficient map in the basis \(e_1,e_2\) is
\[
 u\longmapsto(c,d_0-a,-b).
                                                               \tag{16}
\]
An inverse on the quotient by scalar endomorphisms is
\[
 (\alpha,\beta,\gamma)\longmapsto
 \left[\begin{pmatrix}0&-\gamma\\\alpha&\beta\end{pmatrix}\right].
                                                               \tag{17}
\]
These maps are natural under isomorphisms of \(E\) and
commute with arbitrary base change.
The opposite wedge order is obtained by the target
automorphism \(-1\), whose inverse is itself.

The symmetric square of (12) gives the exact
determinant-twisted comparison
\[
 J:\operatorname{Sym}^2(E)\otimes L^\vee
      \xrightarrow{\ \sim\ }
      \operatorname{Sym}^2(E^\vee)\otimes L,
 \qquad (A,B,C)\longmapsto(C,-B,A).
                                                               \tag{18}
\]
Its inverse has the same coefficient formula.
Under the tensor isomorphism induced by \(j^{-1}\),
the scalar identity corresponds to the alternating
tensor. Composing its symmetric quotient with \(J\)
gives the map \(u\mapsto(x\mapsto u(x)\wedge x)=-F(u)\).
\end{theorem}
~~~~

**Evidence**

~~~~text
\subsection{The determinant value line and the wedge sign}

Let \(E\) have rank two and put \(L=\bigwedge^2E\).
Define the intrinsic determinant-duality map
\[
 j:E\longrightarrow E^\vee\otimes L,\qquad
 j(x)(y)=x\wedge y .
                                                               \tag{12}
\]
For a basis \(e_1,e_2\), with \(d=e_1\wedge e_2\),
its two inverse formulas are
\[
\begin{split}
 ae_1+be_2&\longmapsto(-b e_1^\vee+a e_2^\vee)\otimes d,\\
 (r e_1^\vee+s e_2^\vee)\otimes d
       &\longmapsto se_1-re_2 .
\end{split}                                                     \tag{13}
\]
Substituting in either order gives the starting
coefficients. The wedge definition makes this the
same determinant duality already used in the paired
product constructions.

\begin{theorem}[The scalar kernel and its exact wedge quotient]
\label{swf:thm-wedge}
The map
\[
 F:\operatorname{End}(E)\longrightarrow
       \operatorname{Sym}^2(E^\vee)\otimes L,\qquad
 F(u)(x)=x\wedge u(x)
                                                               \tag{14}
\]
gives the exact sequence of sheaves
\[
 0\longrightarrow\mathcal O_X
   \xrightarrow{\,r\mapsto rI\,}\operatorname{End}(E)
   \xrightarrow{\,F\,}\operatorname{Sym}^2(E^\vee)\otimes L
   \longrightarrow0 .
                                                               \tag{15}
\]
For \(u=\begin{pmatrix}a&b\\c&d_0\end{pmatrix}\),
the coefficient map in the basis \(e_1,e_2\) is
\[
 u\longmapsto(c,d_0-a,-b).
                                                               \tag{16}
\]
An inverse on the quotient by scalar endomorphisms is
\[
 (\alpha,\beta,\gamma)\longmapsto
 \left[\begin{pmatrix}0&-\gamma\\\alpha&\beta\end{pmatrix}\right].
                                                               \tag{17}
\]
These maps are natural under isomorphisms of \(E\) and
commute with arbitrary base change.
The opposite wedge order is obtained by the target
automorphism \(-1\), whose inverse is itself.

The symmetric square of (12) gives the exact
determinant-twisted comparison
\[
 J:\operatorname{Sym}^2(E)\otimes L^\vee
      \xrightarrow{\ \sim\ }
      \operatorname{Sym}^2(E^\vee)\otimes L,
 \qquad (A,B,C)\longmapsto(C,-B,A).
                                                               \tag{18}
\]
Its inverse has the same coefficient formula.
Under the tensor isomorphism induced by \(j^{-1}\),
the scalar identity corresponds to the alternating
tensor. Composing its symmetric quotient with \(J\)
gives the map \(u\mapsto(x\mapsto u(x)\wedge x)=-F(u)\).
\end{theorem}
~~~~

**Scope**  
What still holds: The source determinant-duality and scalar-quotient assertion is credited. The full matrix inverse, alternating scalar tensor, symmetric coefficient comparison, tensor-order flip, wedge sign, naturality and arbitrary base change are proved without division by two. The retained opposite wedge order and coefficient row are related by the actual target sign map.

**Attribution**  
Individual clocks not separately retained. The E target in the first display on physical 9 and the omitted dual decoration in paragraph 1.3 on physical 10 are confirmed in enlarged original images. Check events recorded: independent re-proof; targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL216

## T4-IV-SF-C84-ORIGINAL207

**Documented** · exact proof or source comparison

Physical146

*Version*  
Complete193-page primary PDF; historical assessments26November2026

**Reading or claim**

~~~~text
\subsubsection*{Grothendieck: complementary matrices and their coordinate order}
\label{bwf:sf-complementary-matrices}
The top of cote 84 physical page 146, handwritten folio 145,
has the entries
\(\left(\begin{smallmatrix}2&0\\-b_1&0\end{smallmatrix}\right)\)
and
\(\left(\begin{smallmatrix}0&0\\b_1&2\end{smallmatrix}\right)\).
The overwritten notation before the first matrix and the
right-hand operator name remain qualified source readings
\citep{Grothendieck84FinalFragmentsC7}.
The source index records the sum, squares and mixed products
as implications of these displayed matrices
\citep{IV207EarlierDossier}.

The reader names its operators \(T_b,P_b\) and specifies
their order on \(M\oplus L\).  The exchange
\(\tau(m,\ell)=(\ell,m)\), with its displayed inverse,
conjugates them to \(W_b,A_b\) of
Proposition~\ref{ecd:prop-shifted-operator}.
Equations (13)--(17) on
p.~\pageref{bwf:case-complementary-matrices} give the exact
conjugations, boundary maps and full-row relations.
This reuses the already completed proof, including
arbitrary scalar extension; it introduces no new formal
theorem or independent proof event.

% READER-PARAGRAPH: errata_scope
The complete primary image and the complete supplied French
transcription were reread by 20:41:45 UTC on
13 December 2026.  This was a rereading of a page already
viewed during the earlier parameter work; the individual
reading clock was not separately captured.
The supplied dossier names items SA02-203 and SA02-228,
claims-record lines 47999--48048, check R84-47 and argument
84P09.  Its assessment is 26 November 2026; historical
author, model and mode are not supplied.  No listed
shared program was rerun.
The matrices retain Grothendieck's authorship.  The complete
coordinate comparison and its present exposition are by
GPT-6 Astra (OpenAI), ChatGPT Pro mode.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{Grothendieck: complementary matrices and their coordinate order}
\label{bwf:sf-complementary-matrices}
The top of cote 84 physical page 146, handwritten folio 145,
has the entries
\(\left(\begin{smallmatrix}2&0\\-b_1&0\end{smallmatrix}\right)\)
and
\(\left(\begin{smallmatrix}0&0\\b_1&2\end{smallmatrix}\right)\).
The overwritten notation before the first matrix and the
right-hand operator name remain qualified source readings
\citep{Grothendieck84FinalFragmentsC7}.
The source index records the sum, squares and mixed products
as implications of these displayed matrices
\citep{IV207EarlierDossier}.

The reader names its operators \(T_b,P_b\) and specifies
their order on \(M\oplus L\).  The exchange
\(\tau(m,\ell)=(\ell,m)\), with its displayed inverse,
conjugates them to \(W_b,A_b\) of
Proposition~\ref{ecd:prop-shifted-operator}.
Equations (13)--(17) on
p.~\pageref{bwf:case-complementary-matrices} give the exact
conjugations, boundary maps and full-row relations.
This reuses the already completed proof, including
arbitrary scalar extension; it introduces no new formal
theorem or independent proof event.

% READER-PARAGRAPH: errata_scope
The complete primary image and the complete supplied French
transcription were reread by 20:41:45 UTC on
13 December 2026.  This was a rereading of a page already
viewed during the earlier parameter work; the individual
reading clock was not separately captured.
The supplied dossier names items SA02-203 and SA02-228,
claims-record lines 47999--48048, check R84-47 and argument
84P09.  Its assessment is 26 November 2026; historical
author, model and mode are not supplied.  No listed
shared program was rerun.
The matrices retain Grothendieck's authorship.  The complete
coordinate comparison and its present exposition are by
GPT-6 Astra (OpenAI), ChatGPT Pro mode.

\subsection{The two complementary matrices in their written order}
\label{bwf:case-complementary-matrices}

Physical page 146 displays the two matrices
\[
 \begin{pmatrix}2&0\\-b&0\end{pmatrix},
       \qquad
 \begin{pmatrix}0&0\\b&2\end{pmatrix}.
 \tag{11}
\]
Their exact relation to the complementary operators already
proved in Proposition~\ref{ecd:prop-shifted-operator}
uses the following coordinate exchange.
Let \(b:M\to L\), let \(E=M\oplus L\), and write
\[
 \begin{aligned}
 T_b(m,\ell)&=(\chi m,-bm),&
 P_b(m,\ell)&=(0,bm+\chi\ell),\\
 \tau:E&\longrightarrow L\oplus M,&
       \tau(m,\ell)&=(\ell,m).
 \end{aligned}
 \tag{12}
\]
The inverse of \(\tau\) is \((\ell,m)\mapsto(m,\ell)\).
In the latter coordinate order, the operators of that proposition
are
\[
 A_b=\begin{pmatrix}\chi&b\\0&0\end{pmatrix},
 \qquad
 W_b=\begin{pmatrix}0&-b\\0&\chi\end{pmatrix}.
 \]
Evaluation on \((\ell,m)\) gives the exact conjugations
\[
            \tau P_b\tau^{-1}=A_b,\qquad
            \tau T_b\tau^{-1}=W_b .
 \tag{13}
\]
The proved identities therefore give
\[
 \begin{gathered}
 T_b+P_b=\chi I,\qquad
 T_bP_b=P_bT_b=0,\\
 T_b^2=\chi T_b,\qquad P_b^2=\chi P_b .
 \end{gathered}
 \tag{14}
\]
They specialize to (11) at \(\chi=2\), including over rings in
which \(2\) vanishes or is a zero divisor.
With \(a(\ell)=(0,\ell)\), \(q(m,\ell)=m\), their boundary maps are
\[
        T_ba=0,\quad qT_b=\chi q,\qquad
        P_ba=\chi a,\quad qP_b=0.
 \tag{15}
\]
Thus the order of the two endpoint modules and the order of the
two complementary operators are both specified.

For completeness, a full row map in this order is
\[
 F(m,\ell)=(fm,g\ell+wm),\qquad
                  gb=b'f+\chi w .
 \tag{16}
\]
The already proved full-row compatibility becomes
\[
          FT_b=T_{b'}F,\qquad FP_b=P_{b'}F.
 \tag{17}
\]
Indeed their second coordinates respectively compare
\(-gbm+\chi wm=-b'fm\) and
\(gbm+\chi g\ell=b'fm+\chi wm+\chi g\ell\).
The first coordinates agree directly.
These formulas also transport through every scalar extension:
the direct-sum maps and their inverses send
\((m,\ell)\otimes s\) to \((m\otimes s,\ell\otimes s)\).
This is an exact application of the previous proof, on
p.~\pageref{ecd:proof-shifted-operator}, with the maps
(12)--(13); it does not introduce a second formal theorem.
The overwritten source labels are retained on
p.~\pageref{bwf:sf-complementary-matrices}.
~~~~

**Evidence**

~~~~text
\subsection{The two complementary matrices in their written order}
\label{bwf:case-complementary-matrices}

Physical page 146 displays the two matrices
\[
 \begin{pmatrix}2&0\\-b&0\end{pmatrix},
       \qquad
 \begin{pmatrix}0&0\\b&2\end{pmatrix}.
 \tag{11}
\]
Their exact relation to the complementary operators already
proved in Proposition~\ref{ecd:prop-shifted-operator}
uses the following coordinate exchange.
Let \(b:M\to L\), let \(E=M\oplus L\), and write
\[
 \begin{aligned}
 T_b(m,\ell)&=(\chi m,-bm),&
 P_b(m,\ell)&=(0,bm+\chi\ell),\\
 \tau:E&\longrightarrow L\oplus M,&
       \tau(m,\ell)&=(\ell,m).
 \end{aligned}
 \tag{12}
\]
The inverse of \(\tau\) is \((\ell,m)\mapsto(m,\ell)\).
In the latter coordinate order, the operators of that proposition
are
\[
 A_b=\begin{pmatrix}\chi&b\\0&0\end{pmatrix},
 \qquad
 W_b=\begin{pmatrix}0&-b\\0&\chi\end{pmatrix}.
 \]
Evaluation on \((\ell,m)\) gives the exact conjugations
\[
            \tau P_b\tau^{-1}=A_b,\qquad
            \tau T_b\tau^{-1}=W_b .
 \tag{13}
\]
The proved identities therefore give
\[
 \begin{gathered}
 T_b+P_b=\chi I,\qquad
 T_bP_b=P_bT_b=0,\\
 T_b^2=\chi T_b,\qquad P_b^2=\chi P_b .
 \end{gathered}
 \tag{14}
\]
They specialize to (11) at \(\chi=2\), including over rings in
which \(2\) vanishes or is a zero divisor.
With \(a(\ell)=(0,\ell)\), \(q(m,\ell)=m\), their boundary maps are
\[
        T_ba=0,\quad qT_b=\chi q,\qquad
        P_ba=\chi a,\quad qP_b=0.
 \tag{15}
\]
Thus the order of the two endpoint modules and the order of the
two complementary operators are both specified.

For completeness, a full row map in this order is
\[
 F(m,\ell)=(fm,g\ell+wm),\qquad
                  gb=b'f+\chi w .
 \tag{16}
\]
The already proved full-row compatibility becomes
\[
          FT_b=T_{b'}F,\qquad FP_b=P_{b'}F.
 \tag{17}
\]
Indeed their second coordinates respectively compare
\(-gbm+\chi wm=-b'fm\) and
\(gbm+\chi g\ell=b'fm+\chi wm+\chi g\ell\).
The first coordinates agree directly.
These formulas also transport through every scalar extension:
the direct-sum maps and their inverses send
\((m,\ell)\otimes s\) to \((m\otimes s,\ell\otimes s)\).
This is an exact application of the previous proof, on
p.~\pageref{ecd:proof-shifted-operator}, with the maps
(12)--(13); it does not introduce a second formal theorem.
The overwritten source labels are retained on
p.~\pageref{bwf:sf-complementary-matrices}.
~~~~

**Scope**

~~~~text
What still holds: The complementary-matrix paragraph gives the inverse coordinate exchange \(\tau(m,\ell)=(\ell,m)\), both conjugation identities, all boundary maps and the full-row compatibility. It exactly reuses the established shifted-operator proposition without a duplicate formal or independent event.
~~~~

**Attribution**  
Supplied full146/150/192 transcriptions read; no local189 transcription was available or claimed read. Actual146/150/192 images had been viewed for earlier entries and were reread.189 was freshly viewed for206. Check events recorded: independent re-proof; targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL207

## T4-IV-SF-C84-ORIGINAL210

**Documented** · exact proof and source comparison

Physical148/160

*Version*  
Complete193-page primary PDF; historical assessment26November2026

**Reading or claim**

~~~~text
\subsubsection*{The tensor--Hom arrow and the asserted duality}
\label{rhm:sf-tensor-hom}
Physical page~148, folio~147, ends with a tensor--Hom arrow.
Physical page~160, folio~159, specifies that the quotient modules
are finite locally free and then writes the product-duality
isomorphism \citep{Grothendieck84ParityInterfacesC7,
PriorTensorHomDualityC7}.
The finite-projective tensor--Hom map and its inverse are printed
on p.~\pageref{rhm:case-tensor-hom}. Its proof requires finite
projectivity of its two domain modules and permits arbitrary
target modules.

The full duality is connected to that arrow by the quotient
pairing and inverse of
Theorem~\ref{ecd:thm-perfect-product-duality}, with its stated
finite projective endpoints and actual scalar data
\(\gamma\chi=2\). The infinite-kernel bilinear-form example and
the integral equation \(3h=2\) in that proof retain the exact
obstructions to broader fixed-endpoint assertions.
For line endpoints, Proposition~\ref{ecd:prop-determinant-twist}
gives the alternating determinant map and the explicit involution
relating it to the symmetric product pairing. We reuse those
complete proofs and their inverse maps. The present source
identification and typed tensor shuffle are by GPT-6 Astra
(OpenAI), ChatGPT Pro mode.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The tensor--Hom arrow and the asserted duality}
\label{rhm:sf-tensor-hom}
Physical page~148, folio~147, ends with a tensor--Hom arrow.
Physical page~160, folio~159, specifies that the quotient modules
are finite locally free and then writes the product-duality
isomorphism \citep{Grothendieck84ParityInterfacesC7,
PriorTensorHomDualityC7}.
The finite-projective tensor--Hom map and its inverse are printed
on p.~\pageref{rhm:case-tensor-hom}. Its proof requires finite
projectivity of its two domain modules and permits arbitrary
target modules.

The full duality is connected to that arrow by the quotient
pairing and inverse of
Theorem~\ref{ecd:thm-perfect-product-duality}, with its stated
finite projective endpoints and actual scalar data
\(\gamma\chi=2\). The infinite-kernel bilinear-form example and
the integral equation \(3h=2\) in that proof retain the exact
obstructions to broader fixed-endpoint assertions.
For line endpoints, Proposition~\ref{ecd:prop-determinant-twist}
gives the alternating determinant map and the explicit involution
relating it to the symmetric product pairing. We reuse those
complete proofs and their inverse maps. The present source
identification and typed tensor shuffle are by GPT-6 Astra
(OpenAI), ChatGPT Pro mode.

\subsection{The tensor--Hom arrow and the full duality map}
\label{rhm:case-tensor-hom}
The arrow on physical page~148 has a complete finite-projective
interpretation. Let \(M,M'\) be finite projective modules over a
commutative ring \(R\), and let \(L,L'\) be arbitrary modules. We use
\begin{equation}
 \begin{split}
 \Phi:\operatorname{Hom}(M,L)\otimes\operatorname{Hom}(M',L')
 &\longrightarrow\operatorname{Hom}(M\otimes M',L\otimes L'),\\
 \Phi(f\otimes g)(m\otimes m')&=f(m)\otimes g(m').
 \end{split}
 \label{rhm:eq-hom-map}
\end{equation}
We give its inverse to identify the precise scope of the source's
finite locally free quotient assumption on physical page~160
\citep{Grothendieck84ParityInterfacesC7,PriorTensorHomDualityC7}.
Choose finite dual bases \((e_i,\varphi_i)\) and
\((e'_j,\varphi'_j)\). For \(F\) in the target, write
\(F(e_i\otimes e'_j)=\sum_r\ell_{ijr}\otimes\ell'_{ijr}\).
Then
\begin{equation}
 \Phi^{-1}(F)=\sum_{i,j,r}
 \bigl(m\mapsto\varphi_i(m)\ell_{ijr}\bigr)
 \otimes
 \bigl(m'\mapsto\varphi'_j(m')\ell'_{ijr}\bigr).
 \label{rhm:eq-hom-inverse}
\end{equation}
This expression is independent of each tensor presentation:
the rule from \(L\otimes L'\) to the displayed tensor of Hom modules
is the linear map induced by the two linear maps
\(\ell\mapsto(m\mapsto\varphi_i(m)\ell)\) and its primed analogue.
Applying \(\Phi\) to the expression gives
\(\sum_{i,j}\varphi_i(m)\varphi'_j(m')F(e_i\otimes e'_j)
=F(m\otimes m')\).
Conversely, its value on \(\Phi(f\otimes g)\) is
\[
 \left(\sum_i\varphi_i(-)f(e_i)\right)
 \otimes
 \left(\sum_j\varphi'_j(-)g(e'_j)\right)=f\otimes g.
\]
Both composites are identities, so the inverse also does not depend
on the dual bases. Equivalently, these maps factor through
\(\operatorname{Hom}(M,L)\simeq M^\vee\otimes L\), whose inverse
sends \(f\) to \(\sum_i\varphi_i\otimes f(e_i)\), and the shuffle
\[
 (M^\vee\otimes L)\otimes(M'^\vee\otimes L')
 \longrightarrow (M^\vee\otimes M'^\vee)\otimes(L\otimes L').
\]
The shuffle sends
\((\varphi\otimes\ell)\otimes(\psi\otimes\ell')\) to
\((\varphi\otimes\psi)\otimes(\ell\otimes\ell')\); reversing
this order gives its inverse. All formulas commute with scalar
extension; the same maps on local finite dual bases glue on a scheme.

The full product duality on page~160 is related to this arrow by
the actual quotient maps of Theorem~\ref{ecd:thm-perfect-product-duality}.
For its finite projective endpoints and specified scalars
\(\gamma\chi=2\), it is
\[
 \Psi(\eta,\lambda)=(\eta+\gamma B^\vee\lambda,\lambda),
 \qquad
 \Psi^{-1}(\eta_0,\lambda)
       =(\eta_0-\gamma B^\vee\lambda,\lambda)
\]
in the kernel-first split coordinates of that theorem.
Its proof checks both entire relation families in each variable.
The infinite-kernel example there shows that quotient freeness
alone misses the bilinear form with matrix \((\delta_{ij})\);
the integral example with \(\chi=3\) and \(B=1\) gives the exact
fixed-endpoint equation \(3h=2\). These proved examples specify the
limits of that asserted full comparison.

For line endpoints, the determinant identification is also explicit.
For a basis \((\ell,m)\) of \(E\) and
\(\theta=(\ell\wedge m)^\vee\), the alternating map is
\[
 J_E(v\otimes\theta)(w)=\theta(v\wedge w),\qquad
 J_E^{-1}(\alpha\ell^\vee+\beta m^\vee)
       =(\beta\ell-\alpha m)\otimes\theta.
\]
Evaluation on \(\ell,m\) proves both composites. The intrinsic wedge
formula makes these expressions independent of the frame.
Proposition~\ref{ecd:prop-determinant-twist} identifies the product
of these maps with the preceding pairing by
\[
 \begin{gathered}
 \Psi K=J_P\circ(R_P\otimes I),\qquad R_P=\gamma j\Pi-I,\\
 R_P(\ell,m)=(\ell+\gamma Bm,-m),\qquad R_P^2=I.
 \end{gathered}
\]
Thus the precise determinant twist and the intervening involution
are retained. We reuse the complete quotient, inverse and gluing
proofs of those two results.
~~~~

**Evidence**

~~~~text
\subsection{The tensor--Hom arrow and the full duality map}
\label{rhm:case-tensor-hom}
The arrow on physical page~148 has a complete finite-projective
interpretation. Let \(M,M'\) be finite projective modules over a
commutative ring \(R\), and let \(L,L'\) be arbitrary modules. We use
\begin{equation}
 \begin{split}
 \Phi:\operatorname{Hom}(M,L)\otimes\operatorname{Hom}(M',L')
 &\longrightarrow\operatorname{Hom}(M\otimes M',L\otimes L'),\\
 \Phi(f\otimes g)(m\otimes m')&=f(m)\otimes g(m').
 \end{split}
 \label{rhm:eq-hom-map}
\end{equation}
We give its inverse to identify the precise scope of the source's
finite locally free quotient assumption on physical page~160
\citep{Grothendieck84ParityInterfacesC7,PriorTensorHomDualityC7}.
Choose finite dual bases \((e_i,\varphi_i)\) and
\((e'_j,\varphi'_j)\). For \(F\) in the target, write
\(F(e_i\otimes e'_j)=\sum_r\ell_{ijr}\otimes\ell'_{ijr}\).
Then
\begin{equation}
 \Phi^{-1}(F)=\sum_{i,j,r}
 \bigl(m\mapsto\varphi_i(m)\ell_{ijr}\bigr)
 \otimes
 \bigl(m'\mapsto\varphi'_j(m')\ell'_{ijr}\bigr).
 \label{rhm:eq-hom-inverse}
\end{equation}
This expression is independent of each tensor presentation:
the rule from \(L\otimes L'\) to the displayed tensor of Hom modules
is the linear map induced by the two linear maps
\(\ell\mapsto(m\mapsto\varphi_i(m)\ell)\) and its primed analogue.
Applying \(\Phi\) to the expression gives
\(\sum_{i,j}\varphi_i(m)\varphi'_j(m')F(e_i\otimes e'_j)
=F(m\otimes m')\).
Conversely, its value on \(\Phi(f\otimes g)\) is
\[
 \left(\sum_i\varphi_i(-)f(e_i)\right)
 \otimes
 \left(\sum_j\varphi'_j(-)g(e'_j)\right)=f\otimes g.
\]
Both composites are identities, so the inverse also does not depend
on the dual bases. Equivalently, these maps factor through
\(\operatorname{Hom}(M,L)\simeq M^\vee\otimes L\), whose inverse
sends \(f\) to \(\sum_i\varphi_i\otimes f(e_i)\), and the shuffle
\[
 (M^\vee\otimes L)\otimes(M'^\vee\otimes L')
 \longrightarrow (M^\vee\otimes M'^\vee)\otimes(L\otimes L').
\]
The shuffle sends
\((\varphi\otimes\ell)\otimes(\psi\otimes\ell')\) to
\((\varphi\otimes\psi)\otimes(\ell\otimes\ell')\); reversing
this order gives its inverse. All formulas commute with scalar
extension; the same maps on local finite dual bases glue on a scheme.

The full product duality on page~160 is related to this arrow by
the actual quotient maps of Theorem~\ref{ecd:thm-perfect-product-duality}.
For its finite projective endpoints and specified scalars
\(\gamma\chi=2\), it is
\[
 \Psi(\eta,\lambda)=(\eta+\gamma B^\vee\lambda,\lambda),
 \qquad
 \Psi^{-1}(\eta_0,\lambda)
       =(\eta_0-\gamma B^\vee\lambda,\lambda)
\]
in the kernel-first split coordinates of that theorem.
Its proof checks both entire relation families in each variable.
The infinite-kernel example there shows that quotient freeness
alone misses the bilinear form with matrix \((\delta_{ij})\);
the integral example with \(\chi=3\) and \(B=1\) gives the exact
fixed-endpoint equation \(3h=2\). These proved examples specify the
limits of that asserted full comparison.

For line endpoints, the determinant identification is also explicit.
For a basis \((\ell,m)\) of \(E\) and
\(\theta=(\ell\wedge m)^\vee\), the alternating map is
\[
 J_E(v\otimes\theta)(w)=\theta(v\wedge w),\qquad
 J_E^{-1}(\alpha\ell^\vee+\beta m^\vee)
       =(\beta\ell-\alpha m)\otimes\theta.
\]
Evaluation on \(\ell,m\) proves both composites. The intrinsic wedge
formula makes these expressions independent of the frame.
Proposition~\ref{ecd:prop-determinant-twist} identifies the product
of these maps with the preceding pairing by
\[
 \begin{gathered}
 \Psi K=J_P\circ(R_P\otimes I),\qquad R_P=\gamma j\Pi-I,\\
 R_P(\ell,m)=(\ell+\gamma Bm,-m),\qquad R_P^2=I.
 \end{gathered}
\]
Thus the precise determinant twist and the intervening involution
are retained. We reuse the complete quotient, inverse and gluing
proofs of those two results.
~~~~

**Scope**

~~~~text
What still holds: The finite-projective tensor--Hom arrow has its explicit dual-basis inverse and tensor shuffle. The complete product duality and determinant involution are exact190 reuses with their actual finite-projective endpoints and \(\gamma\chi=2\) data; existing obstruction examples retain the limits of broader assertions.
~~~~

**Attribution**  
Exact supplied index records and primary84 pages2--3,148,156,160 plus supplied French transcripts read before author proofs. Earlier190/191/194 complete proofs reused for209/210. Check events recorded: independent re-proof; targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL210

## T4-IV-SF-C84-ORIGINAL217

**Documented** · retained source assertion with precise maps and bounded literal flags

Physical15

*Version*  
Complete193-page primary PDF; historical assessment26November2026

**Reading or claim**

~~~~text
% READER-PARAGRAPH: errata
\subsubsection*{Grothendieck: local generation and Cayley--Hamilton}
\label{cwm:sf-generated-algebra}
Cote~84 physical page~15, manuscript/archive folio~14, states the
three local generation conditions and explains closure under
multiplication by the rank-two Cayley--Hamilton equation in its
margin \citep{Grothendieck84CyclicModulesC7}.
The paragraph on p.~\pageref{cwm:case-generated-algebra} prints that
argument, the exact generator substitutions, and the algebra map
from the monic quadratic quotient.  Independence of the two
module generators is required only for that quotient map to be
an isomorphism.  The literal final adjective following the source's
commutative ring phrase is transcribed with uncertainty; its intended
unital claim is proved by the included identity itself.

The full original images and complete supplied French transcriptions
of physical pages 15--19 were actually read by 21:12:12 UTC on
13 December 2026.  No separate clock was captured for each image.
The current chapter of Originals 215--216 was read in full before
writing this block.  No inherited proof at the dossier's
\texttt{root84\_checks.md} locator was read for this authoring.
The exact index record \citep{IV217EarlierDossier} identifies
item D17-6011, claims-record lines 48478--48526, assessment
26 November 2026, named check R84-02 and argument R84-02;84P02.
Its shared program paths were not rerun and supply no new executed
certificate here.  Historical author, model and mode are not
supplied.  Its Roby, Wood and Voight references are retained at their
supplied dossier scope; no new reading of those works is claimed
for this block.  The source statement and Cayley--Hamilton method
are credited to Grothendieck; the explicit current exposition and
inverse-map completion are credited to the named current model.

The current author proof was fixed at 21:15:57 UTC on
13 December 2026.  A separate worker fixed its statement-only
proof of Originals 217--218 at 21:15:31 UTC, and its proof of
Originals 219--220 at 21:16:29 UTC.  That worker had read the
completed proofs of Originals 215--216 and their reported page~18
wedge-order finding, but had not opened the current or inherited
217--220 proofs or actual primary images 15--19.  The author
processed the worker's two brief cyclic-vector/fiber observations
only after the complete author file had been fixed; they did not
cause an amendment.  The full comparison passed at 21:17:01 UTC
without mathematical amendment.  Two punctuation-only edits to
the independent 217--218 file do not change its mathematical
fixation; the last, removing an extra comma, occurred at 21:17:16.
Both current actors are GPT-6 Astra (OpenAI), ChatGPT Pro mode.
The exact reused wedge and similarity maps keep their earlier
proof events; no fresh proof event is claimed for those inputs.
~~~~

**Correction or proposal**

~~~~text
% READER-PARAGRAPH: errata
\subsubsection*{Grothendieck: local generation and Cayley--Hamilton}
\label{cwm:sf-generated-algebra}
Cote~84 physical page~15, manuscript/archive folio~14, states the
three local generation conditions and explains closure under
multiplication by the rank-two Cayley--Hamilton equation in its
margin \citep{Grothendieck84CyclicModulesC7}.
The paragraph on p.~\pageref{cwm:case-generated-algebra} prints that
argument, the exact generator substitutions, and the algebra map
from the monic quadratic quotient.  Independence of the two
module generators is required only for that quotient map to be
an isomorphism.  The literal final adjective following the source's
commutative ring phrase is transcribed with uncertainty; its intended
unital claim is proved by the included identity itself.

The full original images and complete supplied French transcriptions
of physical pages 15--19 were actually read by 21:12:12 UTC on
13 December 2026.  No separate clock was captured for each image.
The current chapter of Originals 215--216 was read in full before
writing this block.  No inherited proof at the dossier's
\texttt{root84\_checks.md} locator was read for this authoring.
The exact index record \citep{IV217EarlierDossier} identifies
item D17-6011, claims-record lines 48478--48526, assessment
26 November 2026, named check R84-02 and argument R84-02;84P02.
Its shared program paths were not rerun and supply no new executed
certificate here.  Historical author, model and mode are not
supplied.  Its Roby, Wood and Voight references are retained at their
supplied dossier scope; no new reading of those works is claimed
for this block.  The source statement and Cayley--Hamilton method
are credited to Grothendieck; the explicit current exposition and
inverse-map completion are credited to the named current model.

The current author proof was fixed at 21:15:57 UTC on
13 December 2026.  A separate worker fixed its statement-only
proof of Originals 217--218 at 21:15:31 UTC, and its proof of
Originals 219--220 at 21:16:29 UTC.  That worker had read the
completed proofs of Originals 215--216 and their reported page~18
wedge-order finding, but had not opened the current or inherited
217--220 proofs or actual primary images 15--19.  The author
processed the worker's two brief cyclic-vector/fiber observations
only after the complete author file had been fixed; they did not
cause an amendment.  The full comparison passed at 21:17:01 UTC
without mathematical amendment.  Two punctuation-only edits to
the independent 217--218 file do not change its mathematical
fixation; the last, removing an extra comma, occurred at 21:17:16.
Both current actors are GPT-6 Astra (OpenAI), ChatGPT Pro mode.
The exact reused wedge and similarity maps keep their earlier
proof events; no fresh proof event is claimed for those inputs.


\section{Cyclic quadratic actions and their value and discriminant lines}
\label{cwm:sec-cyclic-wedge-modules}

The homothety algebra on cote~84 physical pages~15--17 is obtained
from the scalar quotient of endomorphisms.  Its cyclic vectors, the
dual value line, and the determinant calculation on pages~18--19
are treated together here \citep{Grothendieck84CyclicModulesC7}.
We use the exact wedge quotient of
Theorem~\ref{swf:thm-wedge}, with the convention
\(F(u)(x)=x\wedge u(x)\).  The map multiplying the value line
by \(-1\), whose inverse is itself, gives the source's other wedge
order.  We retain that map in every comparison below.

Throughout, \(X\) is a locally ringed space with commutative
structure sheaf, \(E\) is locally free of rank two, and
\(L=\bigwedge^2E\).  Local generation and local freeness over an
algebra sheaf below are taken on open subsets of \(X\).
A subbundle means an included locally free module with locally free
quotient.  The empty space satisfies these local assertions
vacuously.  On a zero-ring chart all the displayed maps are the
unique maps between zero modules; the same inverse identities hold.

\subsection{The algebra generated by a scalar and an endomorphism}
\label{cwm:case-generated-algebra}

Let \(A\subset\operatorname{End}(E)\) be an
\(\mathcal O_X\)-submodule containing \(\mathcal O_X I\).
The following three descriptions have the same local meaning:
\[
\begin{gathered}
 A/\mathcal O_X I\text{ is cyclic},\qquad
 A=\mathcal O_X I+\mathcal O_X u,\\
 A\text{ is generated by two sections}.
\end{gathered}                                                 \tag{1}
\]
A local generator of the quotient lifts locally to a section \(u\),
proving the first implication, and the middle description gives the
last.  Here is the inverse construction from two generators, without
assuming their independence.  On a free chart let
\(\ell(z)=z_{11}\), so \(\ell(I)=1\), and write
\(A=Ra+Rb\), \(I=ra+sb\).  Put \(x=\ell(a)\),
\(y=\ell(b)\).  The equation \(rx+sy=1\) covers the chart by
loci where \(x\) or \(y\) is invertible.  Where \(x\) is a unit,
set
\[
 u=b-yx^{-1}a.                                                 \tag{2}
\]
Then \(a=xI-xs u\) and \(b=yI+(1-ys)u\).  These equations,
together with (2), express each generating pair in the other pair
and show \(A=RI+Ru\).  Interchange \(a,b\) on the other chart.
This proves all three assertions in (1), with the local maps specified.

Write \(u=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)\),
\(t=a+d\), and \(n=ad-bc\).  Multiplication of the four matrix
entries gives
\[
 u^2-tu+nI=0.                                                  \tag{3}
\]
For example its off-diagonal entries are
\(ab+bd-(a+d)b=0\) and \(ca+dc-(a+d)c=0\);
its diagonal entries are
\(a^2+bc-(a+d)a+ad-bc=0\) and
\(cb+d^2-(a+d)d+ad-bc=0\).
Consequently the submodule in (1) is a commutative unital subalgebra,
with the actual multiplication formula
\[
 (r+su)(r'+s'u)
   =(rr'-ss'n)+(rs'+sr'+ss't)u.                                \tag{4}
\]
There is a surjective algebra map
\[
 R[T]/(T^2-tT+n)\longrightarrow A,\qquad T\longmapsto u.         \tag{5}
\]
Division by the monic polynomial identifies its source, as a module,
with \(R\oplus RT\); its inverse sends \((r,s)\) to \(r+sT\).
Thus (5) is an isomorphism exactly when \(I,u\) are independent,
and in that case its inverse sends \(rI+su\) to \(r+sT\).
The closure formula (4) holds before imposing that independence.
It is the full Cayley--Hamilton argument indicated in the source
margin, with the multiplication and quotient maps printed explicitly.
~~~~

**Evidence**

~~~~text
\section{Cyclic quadratic actions and their value and discriminant lines}
\label{cwm:sec-cyclic-wedge-modules}

The homothety algebra on cote~84 physical pages~15--17 is obtained
from the scalar quotient of endomorphisms.  Its cyclic vectors, the
dual value line, and the determinant calculation on pages~18--19
are treated together here \citep{Grothendieck84CyclicModulesC7}.
We use the exact wedge quotient of
Theorem~\ref{swf:thm-wedge}, with the convention
\(F(u)(x)=x\wedge u(x)\).  The map multiplying the value line
by \(-1\), whose inverse is itself, gives the source's other wedge
order.  We retain that map in every comparison below.

Throughout, \(X\) is a locally ringed space with commutative
structure sheaf, \(E\) is locally free of rank two, and
\(L=\bigwedge^2E\).  Local generation and local freeness over an
algebra sheaf below are taken on open subsets of \(X\).
A subbundle means an included locally free module with locally free
quotient.  The empty space satisfies these local assertions
vacuously.  On a zero-ring chart all the displayed maps are the
unique maps between zero modules; the same inverse identities hold.

\subsection{The algebra generated by a scalar and an endomorphism}
\label{cwm:case-generated-algebra}

Let \(A\subset\operatorname{End}(E)\) be an
\(\mathcal O_X\)-submodule containing \(\mathcal O_X I\).
The following three descriptions have the same local meaning:
\[
\begin{gathered}
 A/\mathcal O_X I\text{ is cyclic},\qquad
 A=\mathcal O_X I+\mathcal O_X u,\\
 A\text{ is generated by two sections}.
\end{gathered}                                                 \tag{1}
\]
A local generator of the quotient lifts locally to a section \(u\),
proving the first implication, and the middle description gives the
last.  Here is the inverse construction from two generators, without
assuming their independence.  On a free chart let
\(\ell(z)=z_{11}\), so \(\ell(I)=1\), and write
\(A=Ra+Rb\), \(I=ra+sb\).  Put \(x=\ell(a)\),
\(y=\ell(b)\).  The equation \(rx+sy=1\) covers the chart by
loci where \(x\) or \(y\) is invertible.  Where \(x\) is a unit,
set
\[
 u=b-yx^{-1}a.                                                 \tag{2}
\]
Then \(a=xI-xs u\) and \(b=yI+(1-ys)u\).  These equations,
together with (2), express each generating pair in the other pair
and show \(A=RI+Ru\).  Interchange \(a,b\) on the other chart.
This proves all three assertions in (1), with the local maps specified.

Write \(u=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)\),
\(t=a+d\), and \(n=ad-bc\).  Multiplication of the four matrix
entries gives
\[
 u^2-tu+nI=0.                                                  \tag{3}
\]
For example its off-diagonal entries are
\(ab+bd-(a+d)b=0\) and \(ca+dc-(a+d)c=0\);
its diagonal entries are
\(a^2+bc-(a+d)a+ad-bc=0\) and
\(cb+d^2-(a+d)d+ad-bc=0\).
Consequently the submodule in (1) is a commutative unital subalgebra,
with the actual multiplication formula
\[
 (r+su)(r'+s'u)
   =(rr'-ss'n)+(rs'+sr'+ss't)u.                                \tag{4}
\]
There is a surjective algebra map
\[
 R[T]/(T^2-tT+n)\longrightarrow A,\qquad T\longmapsto u.         \tag{5}
\]
Division by the monic polynomial identifies its source, as a module,
with \(R\oplus RT\); its inverse sends \((r,s)\) to \(r+sT\).
Thus (5) is an isomorphism exactly when \(I,u\) are independent,
and in that case its inverse sends \(rI+su\) to \(r+sT\).
The closure formula (4) holds before imposing that independence.
It is the full Cayley--Hamilton argument indicated in the source
margin, with the multiplication and quotient maps printed explicitly.
~~~~

**Scope**  
What still holds: All three local-generation criteria, integral Cayley-Hamilton multiplication, exact monic quotient map and its inverse under independence.

**Attribution**  
Separate per-image clocks were not captured. No inherited proof or historical executable was opened or rerun; Check events recorded: independent re-proof; targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL217

## T4-IV-SF-C84-ORIGINAL218

**Documented** · retained source assertion with precise maps and bounded literal flags

Physical16,17,18

*Version*  
Complete193-page primary PDF; historical assessment26November2026

**Reading or claim**

~~~~text
% READER-PARAGRAPH: errata
\subsubsection*{Grothendieck: the primitive and cyclic criteria}
\label{cwm:sf-primitive-cyclic}
Cote~84 physical page~16, folio~15, lists the residual nonscalar,
rank-two subbundle, invertible-module, cyclic-module and left
endomorphism-module conditions.  Physical page~17, folio~16,
lists the test for a specified generating vector.  Physical
page~18, folio~17, gives the wedge coefficients
\citep{Grothendieck84CyclicModulesC7}.
Theorem~\ref{cwm:thm-primitive-cyclic} proves every listed local
module criterion and supplies the actual inverse maps.  It uses
the included algebra \(A\subset\operatorname{End}(E)\) and the
primitive locus exactly as stated, in all characteristics.
The small question mark accompanying the local two-generation
phrase on page~16 is retained as a feature of the source; the
current proof supplies its complete implication by the residual
four-dimensional endomorphism space.

On page~17 the comparison sign between the provisional algebra
letter and \(A_\Sigma\) is not resolved from the source image.
The current theorem uses the canonical included algebra constructed
from the scalar quotient, and attributes no assertion to an
unspecified enlargement.  The supplied transcription's scalar test
uses a variable which may be read as \(u\) where the surrounding
paragraph concerns \(x\); the current reader explicitly tests
\(Q(x)\).  This small glyph is not promoted to an additional
confirmed source error.  The separate dual-line parenthesis is
handled on p.~\pageref{cwm:sf-value-line}.

All three original images and their full supplied transcriptions
were read within the bound 21:12:12 UTC stated above.
The exact earlier record \citep{IV218EarlierDossier} names
item D17-6012, claims-record lines 48527--48579, check R84-03,
argument R84-03;84P02, and assessment 26 November 2026.
Its historical author/model/mode are not supplied.
The listed shared programs were not rerun.  Listed Wood, Voight
and Dallaporta references were not newly read for this block.
Grothendieck receives credit for the complete listed equivalence;
the current model supplies the printed proofs, cyclic bases,
quotient inverses and arbitrary-base-change maps.

The current author proof was fixed at 21:15:57 UTC on
13 December 2026.  A separate worker fixed its statement-only
proof of Originals 217--218 at 21:15:31 UTC, and its proof of
Originals 219--220 at 21:16:29 UTC.  That worker had read the
completed proofs of Originals 215--216 and their reported page~18
wedge-order finding, but had not opened the current or inherited
217--220 proofs or actual primary images 15--19.  The author
processed the worker's two brief cyclic-vector/fiber observations
only after the complete author file had been fixed; they did not
cause an amendment.  The full comparison passed at 21:17:01 UTC
without mathematical amendment.  Two punctuation-only edits to
the independent 217--218 file do not change its mathematical
fixation; the last, removing an extra comma, occurred at 21:17:16.
Both current actors are GPT-6 Astra (OpenAI), ChatGPT Pro mode.
The exact reused wedge and similarity maps keep their earlier
proof events; no fresh proof event is claimed for those inputs.
~~~~

**Correction or proposal**

~~~~text
% READER-PARAGRAPH: errata
\subsubsection*{Grothendieck: the primitive and cyclic criteria}
\label{cwm:sf-primitive-cyclic}
Cote~84 physical page~16, folio~15, lists the residual nonscalar,
rank-two subbundle, invertible-module, cyclic-module and left
endomorphism-module conditions.  Physical page~17, folio~16,
lists the test for a specified generating vector.  Physical
page~18, folio~17, gives the wedge coefficients
\citep{Grothendieck84CyclicModulesC7}.
Theorem~\ref{cwm:thm-primitive-cyclic} proves every listed local
module criterion and supplies the actual inverse maps.  It uses
the included algebra \(A\subset\operatorname{End}(E)\) and the
primitive locus exactly as stated, in all characteristics.
The small question mark accompanying the local two-generation
phrase on page~16 is retained as a feature of the source; the
current proof supplies its complete implication by the residual
four-dimensional endomorphism space.

On page~17 the comparison sign between the provisional algebra
letter and \(A_\Sigma\) is not resolved from the source image.
The current theorem uses the canonical included algebra constructed
from the scalar quotient, and attributes no assertion to an
unspecified enlargement.  The supplied transcription's scalar test
uses a variable which may be read as \(u\) where the surrounding
paragraph concerns \(x\); the current reader explicitly tests
\(Q(x)\).  This small glyph is not promoted to an additional
confirmed source error.  The separate dual-line parenthesis is
handled on p.~\pageref{cwm:sf-value-line}.

All three original images and their full supplied transcriptions
were read within the bound 21:12:12 UTC stated above.
The exact earlier record \citep{IV218EarlierDossier} names
item D17-6012, claims-record lines 48527--48579, check R84-03,
argument R84-03;84P02, and assessment 26 November 2026.
Its historical author/model/mode are not supplied.
The listed shared programs were not rerun.  Listed Wood, Voight
and Dallaporta references were not newly read for this block.
Grothendieck receives credit for the complete listed equivalence;
the current model supplies the printed proofs, cyclic bases,
quotient inverses and arbitrary-base-change maps.

The current author proof was fixed at 21:15:57 UTC on
13 December 2026.  A separate worker fixed its statement-only
proof of Originals 217--218 at 21:15:31 UTC, and its proof of
Originals 219--220 at 21:16:29 UTC.  That worker had read the
completed proofs of Originals 215--216 and their reported page~18
wedge-order finding, but had not opened the current or inherited
217--220 proofs or actual primary images 15--19.  The author
processed the worker's two brief cyclic-vector/fiber observations
only after the complete author file had been fixed; they did not
cause an amendment.  The full comparison passed at 21:17:01 UTC
without mathematical amendment.  Two punctuation-only edits to
the independent 217--218 file do not change its mathematical
fixation; the last, removing an extra comma, occurred at 21:17:16.
Both current actors are GPT-6 Astra (OpenAI), ChatGPT Pro mode.
The exact reused wedge and similarity maps keep their earlier
proof events; no fresh proof event is claimed for those inputs.


\section{Cyclic quadratic actions and their value and discriminant lines}
\label{cwm:sec-cyclic-wedge-modules}

The homothety algebra on cote~84 physical pages~15--17 is obtained
from the scalar quotient of endomorphisms.  Its cyclic vectors, the
dual value line, and the determinant calculation on pages~18--19
are treated together here \citep{Grothendieck84CyclicModulesC7}.
We use the exact wedge quotient of
Theorem~\ref{swf:thm-wedge}, with the convention
\(F(u)(x)=x\wedge u(x)\).  The map multiplying the value line
by \(-1\), whose inverse is itself, gives the source's other wedge
order.  We retain that map in every comparison below.

Throughout, \(X\) is a locally ringed space with commutative
structure sheaf, \(E\) is locally free of rank two, and
\(L=\bigwedge^2E\).  Local generation and local freeness over an
algebra sheaf below are taken on open subsets of \(X\).
A subbundle means an included locally free module with locally free
quotient.  The empty space satisfies these local assertions
vacuously.  On a zero-ring chart all the displayed maps are the
unique maps between zero modules; the same inverse identities hold.

\subsection{The algebra generated by a scalar and an endomorphism}
\label{cwm:case-generated-algebra}

Let \(A\subset\operatorname{End}(E)\) be an
\(\mathcal O_X\)-submodule containing \(\mathcal O_X I\).
The following three descriptions have the same local meaning:
\[
\begin{gathered}
 A/\mathcal O_X I\text{ is cyclic},\qquad
 A=\mathcal O_X I+\mathcal O_X u,\\
 A\text{ is generated by two sections}.
\end{gathered}                                                 \tag{1}
\]

Write \(u=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)\),
\(t=a+d\), and \(n=ad-bc\).

\subsection{Primitive wedge forms and cyclic modules}

For a local generator \(u\) in (1), put
\[
 q_u(x)=x\wedge u(x)\in L.
\]
In a basis \(e_1,e_2\), with \(l=e_1\wedge e_2\), it has the
already proved coefficient formula
\[
 q_u(Xe_1+Ye_2)=\bigl(cX^2+(d-a)XY-bY^2\bigr)l.                \tag{6}
\]
A line-valued form is called primitive when its values generate its
value line locally.  By the coefficient/value comparison in
Theorem~\ref{swf:thm-similarity}, this is precisely the unit-ideal
condition on the three coefficients of (6).

\begin{theorem}[The complete cyclic-action equivalence]
\label{cwm:thm-primitive-cyclic}
For a submodule \(A\) satisfying (1), the following seven conditions
are equivalent:
\begin{enumerate}
\item The local wedge form \(q_u\) is primitive.
\item Every residual endomorphism \(u(s)\) is nonscalar.
\item \(A\) is a rank-two subbundle of \(\operatorname{End}(E)\),
      containing the scalar line as a direct summand locally.
\item \(E\) is locally free of rank one as an \(A\)-module.
\item \(E\) is locally generated by one element as an \(A\)-module.
\item \(\operatorname{End}(E)\), with \(A\) acting on outputs,
      is locally free of rank two over \(A\).
\item The same left \(A\)-module \(\operatorname{End}(E)\)
      is locally generated by two elements.
\end{enumerate}
For a specified local section \(x\), on this locus the following
conditions are equivalent:
\[
\begin{split}
 Ax=E
 &\quad\Longleftrightarrow\quad
 c_x:A\longrightarrow E,\quad a\longmapsto ax,
       \text{ is an isomorphism}\\
 &\quad\Longleftrightarrow\quad (x,ux)\text{ is a basis of }E\\
 &\quad\Longleftrightarrow\quad q_u(x)\text{ generates }L.
\end{split}                                                     \tag{7}
\]
The last condition is also equivalent to the independence of
\(x(s),u(s)x(s)\) at every residual fiber of the open set in question.
All the included bundles, action maps and inverse maps in these
statements commute with arbitrary base change on this primitive locus.
\end{theorem}
~~~~

**Evidence**

~~~~text
\section{Cyclic quadratic actions and their value and discriminant lines}
\label{cwm:sec-cyclic-wedge-modules}

The homothety algebra on cote~84 physical pages~15--17 is obtained
from the scalar quotient of endomorphisms.  Its cyclic vectors, the
dual value line, and the determinant calculation on pages~18--19
are treated together here \citep{Grothendieck84CyclicModulesC7}.
We use the exact wedge quotient of
Theorem~\ref{swf:thm-wedge}, with the convention
\(F(u)(x)=x\wedge u(x)\).  The map multiplying the value line
by \(-1\), whose inverse is itself, gives the source's other wedge
order.  We retain that map in every comparison below.

Throughout, \(X\) is a locally ringed space with commutative
structure sheaf, \(E\) is locally free of rank two, and
\(L=\bigwedge^2E\).  Local generation and local freeness over an
algebra sheaf below are taken on open subsets of \(X\).
A subbundle means an included locally free module with locally free
quotient.  The empty space satisfies these local assertions
vacuously.  On a zero-ring chart all the displayed maps are the
unique maps between zero modules; the same inverse identities hold.

\subsection{The algebra generated by a scalar and an endomorphism}
\label{cwm:case-generated-algebra}

Let \(A\subset\operatorname{End}(E)\) be an
\(\mathcal O_X\)-submodule containing \(\mathcal O_X I\).
The following three descriptions have the same local meaning:
\[
\begin{gathered}
 A/\mathcal O_X I\text{ is cyclic},\qquad
 A=\mathcal O_X I+\mathcal O_X u,\\
 A\text{ is generated by two sections}.
\end{gathered}                                                 \tag{1}
\]

Write \(u=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)\),
\(t=a+d\), and \(n=ad-bc\).

\subsection{Primitive wedge forms and cyclic modules}

For a local generator \(u\) in (1), put
\[
 q_u(x)=x\wedge u(x)\in L.
\]
In a basis \(e_1,e_2\), with \(l=e_1\wedge e_2\), it has the
already proved coefficient formula
\[
 q_u(Xe_1+Ye_2)=\bigl(cX^2+(d-a)XY-bY^2\bigr)l.                \tag{6}
\]
A line-valued form is called primitive when its values generate its
value line locally.  By the coefficient/value comparison in
Theorem~\ref{swf:thm-similarity}, this is precisely the unit-ideal
condition on the three coefficients of (6).

\begin{theorem}[The complete cyclic-action equivalence]
\label{cwm:thm-primitive-cyclic}
For a submodule \(A\) satisfying (1), the following seven conditions
are equivalent:
\begin{enumerate}
\item The local wedge form \(q_u\) is primitive.
\item Every residual endomorphism \(u(s)\) is nonscalar.
\item \(A\) is a rank-two subbundle of \(\operatorname{End}(E)\),
      containing the scalar line as a direct summand locally.
\item \(E\) is locally free of rank one as an \(A\)-module.
\item \(E\) is locally generated by one element as an \(A\)-module.
\item \(\operatorname{End}(E)\), with \(A\) acting on outputs,
      is locally free of rank two over \(A\).
\item The same left \(A\)-module \(\operatorname{End}(E)\)
      is locally generated by two elements.
\end{enumerate}
For a specified local section \(x\), on this locus the following
conditions are equivalent:
\[
\begin{split}
 Ax=E
 &\quad\Longleftrightarrow\quad
 c_x:A\longrightarrow E,\quad a\longmapsto ax,
       \text{ is an isomorphism}\\
 &\quad\Longleftrightarrow\quad (x,ux)\text{ is a basis of }E\\
 &\quad\Longleftrightarrow\quad q_u(x)\text{ generates }L.
\end{split}                                                     \tag{7}
\]
The last condition is also equivalent to the independence of
\(x(s),u(s)x(s)\) at every residual fiber of the open set in question.
All the included bundles, action maps and inverse maps in these
statements commute with arbitrary base change on this primitive locus.
\end{theorem}
~~~~

**Scope**  
What still holds: All seven primitive/cyclic/bundle/left-End-module criteria; specified-vector equivalence; full inverse maps and primitive-locus arbitrary base change.

**Attribution**  
Separate per-image clocks were not captured. No inherited proof or historical executable was opened or rerun; Check events recorded: independent re-proof; targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL218

## T4-IV-SF-C84-ORIGINAL219

**Documented** · confirmed dual-line parenthesis repair

Physical17

*Version*  
Complete193-page primary PDF; historical assessment26November2026

**Reading or claim**

~~~~text
% READER-PARAGRAPH: errata
\subsubsection*{Grothendieck: the dual line repeated without dualization}
\label{cwm:sf-value-line}
At the bottom of physical page~16, folio~15, the original gives
\(\Delta=(A/\mathcal O)\otimes L^\vee\) and then
\(\Delta^\vee=(A/\mathcal O)^\vee\otimes L\).
At the start of physical page~17, folio~16, its displayed value
line is \(\Delta^\vee=\Delta'\), but the following parenthesis
repeats \((A/\mathcal O)\otimes L^\vee\)
\citep{Grothendieck84CyclicModulesC7}.
Both full images were actually viewed, and an enlarged original
crop of the latter display was viewed by 21:16:38 UTC.
The missing dualization in that parenthesis is therefore confirmed
from the primary image, extending the earlier dossier's ink-check
alarm without replacing the literal text.

Proposition~\ref{cwm:prop-value-line} gives the evaluation map,
its coevaluation inverse, the generator transitions and the exact
naturality identity.  The diagonal-algebra example proves the
specific obstruction to a natural identification with the repeated
expression: the bundle automorphism \(2I\) acts by \(1/4\) and
\(4\) on the two displayed lines.  No claim excluding chosen
noncanonical linear isomorphisms is made.  The separate wedge sign
is carried by the target map \(-1\), with inverse itself, using
Theorem~\ref{swf:thm-wedge}.

The exact earlier record \citep{IV219EarlierDossier} names
item D17-6025, claims-record lines 48580--48628, physical page~17
transcript line~6, check R84-01 and argument R84-01;84P02.
Its assessment is 26 November 2026 and its literal source status
is false as stated.  Historical author/model/mode are not supplied;
shared programs were not rerun.  Listed Roby, Wood and Voight
references retain their metadata scope, with no new reading for
this block.  Grothendieck's correct page~16 dualization is credited
explicitly; the current model supplies the printed inverse maps
and the precise equivariance obstruction.

The current author proof was fixed at 21:15:57 UTC on
13 December 2026.  A separate worker fixed its statement-only
proof of Originals 217--218 at 21:15:31 UTC, and its proof of
Originals 219--220 at 21:16:29 UTC.  That worker had read the
completed proofs of Originals 215--216 and their reported page~18
wedge-order finding, but had not opened the current or inherited
217--220 proofs or actual primary images 15--19.  The author
processed the worker's two brief cyclic-vector/fiber observations
only after the complete author file had been fixed; they did not
cause an amendment.  The full comparison passed at 21:17:01 UTC
without mathematical amendment.  Two punctuation-only edits to
the independent 217--218 file do not change its mathematical
fixation; the last, removing an extra comma, occurred at 21:17:16.
Both current actors are GPT-6 Astra (OpenAI), ChatGPT Pro mode.
The exact reused wedge and similarity maps keep their earlier
proof events; no fresh proof event is claimed for those inputs.
~~~~

**Correction or proposal**

~~~~text
% READER-PARAGRAPH: errata
\subsubsection*{Grothendieck: the dual line repeated without dualization}
\label{cwm:sf-value-line}
At the bottom of physical page~16, folio~15, the original gives
\(\Delta=(A/\mathcal O)\otimes L^\vee\) and then
\(\Delta^\vee=(A/\mathcal O)^\vee\otimes L\).
At the start of physical page~17, folio~16, its displayed value
line is \(\Delta^\vee=\Delta'\), but the following parenthesis
repeats \((A/\mathcal O)\otimes L^\vee\)
\citep{Grothendieck84CyclicModulesC7}.
Both full images were actually viewed, and an enlarged original
crop of the latter display was viewed by 21:16:38 UTC.
The missing dualization in that parenthesis is therefore confirmed
from the primary image, extending the earlier dossier's ink-check
alarm without replacing the literal text.

Proposition~\ref{cwm:prop-value-line} gives the evaluation map,
its coevaluation inverse, the generator transitions and the exact
naturality identity.  The diagonal-algebra example proves the
specific obstruction to a natural identification with the repeated
expression: the bundle automorphism \(2I\) acts by \(1/4\) and
\(4\) on the two displayed lines.  No claim excluding chosen
noncanonical linear isomorphisms is made.  The separate wedge sign
is carried by the target map \(-1\), with inverse itself, using
Theorem~\ref{swf:thm-wedge}.

The exact earlier record \citep{IV219EarlierDossier} names
item D17-6025, claims-record lines 48580--48628, physical page~17
transcript line~6, check R84-01 and argument R84-01;84P02.
Its assessment is 26 November 2026 and its literal source status
is false as stated.  Historical author/model/mode are not supplied;
shared programs were not rerun.  Listed Roby, Wood and Voight
references retain their metadata scope, with no new reading for
this block.  Grothendieck's correct page~16 dualization is credited
explicitly; the current model supplies the printed inverse maps
and the precise equivariance obstruction.

The current author proof was fixed at 21:15:57 UTC on
13 December 2026.  A separate worker fixed its statement-only
proof of Originals 217--218 at 21:15:31 UTC, and its proof of
Originals 219--220 at 21:16:29 UTC.  That worker had read the
completed proofs of Originals 215--216 and their reported page~18
wedge-order finding, but had not opened the current or inherited
217--220 proofs or actual primary images 15--19.  The author
processed the worker's two brief cyclic-vector/fiber observations
only after the complete author file had been fixed; they did not
cause an amendment.  The full comparison passed at 21:17:01 UTC
without mathematical amendment.  Two punctuation-only edits to
the independent 217--218 file do not change its mathematical
fixation; the last, removing an extra comma, occurred at 21:17:16.
Both current actors are GPT-6 Astra (OpenAI), ChatGPT Pro mode.
The exact reused wedge and similarity maps keep their earlier
proof events; no fresh proof event is claimed for those inputs.


\section{Cyclic quadratic actions and their value and discriminant lines}
\label{cwm:sec-cyclic-wedge-modules}

The homothety algebra on cote~84 physical pages~15--17 is obtained
from the scalar quotient of endomorphisms.  Its cyclic vectors, the
dual value line, and the determinant calculation on pages~18--19
are treated together here \citep{Grothendieck84CyclicModulesC7}.
We use the exact wedge quotient of
Theorem~\ref{swf:thm-wedge}, with the convention
\(F(u)(x)=x\wedge u(x)\).  The map multiplying the value line
by \(-1\), whose inverse is itself, gives the source's other wedge
order.  We retain that map in every comparison below.

Throughout, \(X\) is a locally ringed space with commutative
structure sheaf, \(E\) is locally free of rank two, and
\(L=\bigwedge^2E\).  Local generation and local freeness over an
algebra sheaf below are taken on open subsets of \(X\).
A subbundle means an included locally free module with locally free
quotient.  The empty space satisfies these local assertions
vacuously.  On a zero-ring chart all the displayed maps are the
unique maps between zero modules; the same inverse identities hold.

\subsection{The algebra generated by a scalar and an endomorphism}
\label{cwm:case-generated-algebra}

Let \(A\subset\operatorname{End}(E)\) be an
\(\mathcal O_X\)-submodule containing \(\mathcal O_X I\).
The following three descriptions have the same local meaning:
\[
\begin{gathered}
 A/\mathcal O_X I\text{ is cyclic},\qquad
 A=\mathcal O_X I+\mathcal O_X u,\\
 A\text{ is generated by two sections}.
\end{gathered}                                                 \tag{1}
\]

Write \(u=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)\),
\(t=a+d\), and \(n=ad-bc\).

\subsection{The dual value line and its transition maps}

Assume the equivalent conditions of
Theorem~\ref{cwm:thm-primitive-cyclic}, and put \(D=A/\mathcal O_XI\).
The included scalar form line is
\[
 \Delta=D\otimes L^\vee\longrightarrow
        \operatorname{Sym}^2(E^\vee),\qquad
 \bar a\otimes\lambda\longmapsto
        \bigl(x\mapsto\lambda(x\wedge a(x))\bigr).              \tag{12}
\]
Adding a scalar to \(a\) has no effect on (12).
The wedge-quotient inverse (17) of
Theorem~\ref{swf:thm-wedge} and the local frame of \(L\) recover
\(\bar a\otimes\lambda\) from its image.  Primitiveness makes
(12) an included line with locally free quotient, as in
Theorem~\ref{swf:thm-similarity}.

\begin{proposition}[The value line with its evaluation inverse]
\label{cwm:prop-value-line}
There are canonical inverse identifications
\[
 J=\Delta^\vee\simeq D^\vee\otimes L
                    \simeq\operatorname{Hom}(D,L),              \tag{13}
\]
and the associated value-line form is
\[
 Q:E\longrightarrow J,
 \qquad Q(x)(\bar a)=x\wedge a(x).                              \tag{14}
\]
For local frames \(d=\bar u\) of \(D\) and \(l\) of \(L\),
write \(q_u(x)=f_u(x)l\).  Then
\[
 Q(x)=f_u(x)d^\vee\otimes l.                                   \tag{15}
\]
For \(u'=rI+su\), \(s\) a unit, and \(l'=vl\), \(v\) a unit,
the exact frame changes are
\[
 f_{u'}^{\,l'}=(s/v)f_u^{\,l},\qquad
 (\bar u')^\vee\otimes l'=(v/s)(\bar u^\vee\otimes l).          \tag{16}
\]
Thus (15) defines the same global form.  These identifications are
natural under isomorphisms of the included action \(A\subset
\operatorname{End}(E)\) and under arbitrary base change.
The opposite wedge order is obtained by the value-line map \(-1\).
\end{proposition}
~~~~

**Evidence**

~~~~text
\section{Cyclic quadratic actions and their value and discriminant lines}
\label{cwm:sec-cyclic-wedge-modules}

The homothety algebra on cote~84 physical pages~15--17 is obtained
from the scalar quotient of endomorphisms.  Its cyclic vectors, the
dual value line, and the determinant calculation on pages~18--19
are treated together here \citep{Grothendieck84CyclicModulesC7}.
We use the exact wedge quotient of
Theorem~\ref{swf:thm-wedge}, with the convention
\(F(u)(x)=x\wedge u(x)\).  The map multiplying the value line
by \(-1\), whose inverse is itself, gives the source's other wedge
order.  We retain that map in every comparison below.

Throughout, \(X\) is a locally ringed space with commutative
structure sheaf, \(E\) is locally free of rank two, and
\(L=\bigwedge^2E\).  Local generation and local freeness over an
algebra sheaf below are taken on open subsets of \(X\).
A subbundle means an included locally free module with locally free
quotient.  The empty space satisfies these local assertions
vacuously.  On a zero-ring chart all the displayed maps are the
unique maps between zero modules; the same inverse identities hold.

\subsection{The algebra generated by a scalar and an endomorphism}
\label{cwm:case-generated-algebra}

Let \(A\subset\operatorname{End}(E)\) be an
\(\mathcal O_X\)-submodule containing \(\mathcal O_X I\).
The following three descriptions have the same local meaning:
\[
\begin{gathered}
 A/\mathcal O_X I\text{ is cyclic},\qquad
 A=\mathcal O_X I+\mathcal O_X u,\\
 A\text{ is generated by two sections}.
\end{gathered}                                                 \tag{1}
\]

Write \(u=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)\),
\(t=a+d\), and \(n=ad-bc\).

\subsection{The dual value line and its transition maps}

Assume the equivalent conditions of
Theorem~\ref{cwm:thm-primitive-cyclic}, and put \(D=A/\mathcal O_XI\).
The included scalar form line is
\[
 \Delta=D\otimes L^\vee\longrightarrow
        \operatorname{Sym}^2(E^\vee),\qquad
 \bar a\otimes\lambda\longmapsto
        \bigl(x\mapsto\lambda(x\wedge a(x))\bigr).              \tag{12}
\]
Adding a scalar to \(a\) has no effect on (12).
The wedge-quotient inverse (17) of
Theorem~\ref{swf:thm-wedge} and the local frame of \(L\) recover
\(\bar a\otimes\lambda\) from its image.  Primitiveness makes
(12) an included line with locally free quotient, as in
Theorem~\ref{swf:thm-similarity}.

\begin{proposition}[The value line with its evaluation inverse]
\label{cwm:prop-value-line}
There are canonical inverse identifications
\[
 J=\Delta^\vee\simeq D^\vee\otimes L
                    \simeq\operatorname{Hom}(D,L),              \tag{13}
\]
and the associated value-line form is
\[
 Q:E\longrightarrow J,
 \qquad Q(x)(\bar a)=x\wedge a(x).                              \tag{14}
\]
For local frames \(d=\bar u\) of \(D\) and \(l\) of \(L\),
write \(q_u(x)=f_u(x)l\).  Then
\[
 Q(x)=f_u(x)d^\vee\otimes l.                                   \tag{15}
\]
For \(u'=rI+su\), \(s\) a unit, and \(l'=vl\), \(v\) a unit,
the exact frame changes are
\[
 f_{u'}^{\,l'}=(s/v)f_u^{\,l},\qquad
 (\bar u')^\vee\otimes l'=(v/s)(\bar u^\vee\otimes l).          \tag{16}
\]
Thus (15) defines the same global form.  These identifications are
natural under isomorphisms of the included action \(A\subset
\operatorname{End}(E)\) and under arbitrary base change.
The opposite wedge order is obtained by the value-line map \(-1\).
\end{proposition}
~~~~

**Scope**  
What still holds: Correct dual line, evaluation/coevaluation inverses, transition maps, isomorphism naturality, arbitrary base change and exact equivariance obstruction to the repeated undualized expression.

**Attribution**  
Separate per-image clocks were not captured. No inherited proof or historical executable was opened or rerun; Check events recorded: independent re-proof; targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL219

## T4-IV-SF-C84-ORIGINAL198

**Documented** · exact proof or source comparison

Physical176

*Version*  
Complete193-page primary PDF; historical assessments26November2026

**Reading or claim**

~~~~text
\subsubsection*{The blank after the trace multiplier}
\label{psi:sf-unfinished-multiplier}
Cote~84 physical scan~176, folio~175, calculates the two
coordinates of \(u_1*u_2\). The earlier factor \(2\)
beside the normalized generator is struck through, while
the final trace reformulation stops after a multiplier
\(2\), with no expression supplied after it
\citep{Grothendieck84PairingInterfacesC7,PriorUnfinishedTraceMultiplierC7}.
We retain the end of that display as unfinished.

The exact coordinate maps of
Proposition~\ref{qap:prop-integral-product} identify its
normalized generator with \(U=w-t_1t_2e\), where
\(w=q(u_1\otimes u_2)\).
Proposition~\ref{psi:prop-halving} then answers the separate,
fully specified equation \(2v=U\): its solution exists exactly
when \(2\) is a unit. The inverse coordinate recovery, the
localized coefficient-ring maps and the nonzero
characteristic-two generator are all proved there.
Thus a right-hand side of the displayed doubled form cannot
be supplied over every base ring. This conclusion specifies
the algebraic obstruction without assigning an unwritten
formula to the manuscript.

The normalized generator and product presentation reuse the
earlier complete proofs cited in that proposition. The
halving criterion, its functor and the bounded comparison with
the original image are by GPT-6 Astra (OpenAI), ChatGPT Pro mode.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The blank after the trace multiplier}
\label{psi:sf-unfinished-multiplier}
Cote~84 physical scan~176, folio~175, calculates the two
coordinates of \(u_1*u_2\). The earlier factor \(2\)
beside the normalized generator is struck through, while
the final trace reformulation stops after a multiplier
\(2\), with no expression supplied after it
\citep{Grothendieck84PairingInterfacesC7,PriorUnfinishedTraceMultiplierC7}.
We retain the end of that display as unfinished.

The exact coordinate maps of
Proposition~\ref{qap:prop-integral-product} identify its
normalized generator with \(U=w-t_1t_2e\), where
\(w=q(u_1\otimes u_2)\).
Proposition~\ref{psi:prop-halving} then answers the separate,
fully specified equation \(2v=U\): its solution exists exactly
when \(2\) is a unit. The inverse coordinate recovery, the
localized coefficient-ring maps and the nonzero
characteristic-two generator are all proved there.
Thus a right-hand side of the displayed doubled form cannot
be supplied over every base ring. This conclusion specifies
the algebraic obstruction without assigning an unwritten
formula to the manuscript.

The normalized generator and product presentation reuse the
earlier complete proofs cited in that proposition. The
halving criterion, its functor and the bounded comparison with
the original image are by GPT-6 Astra (OpenAI), ChatGPT Pro mode.

\section{The unfinished multiplier and the four pairing boundaries}
\label{psi:sec-pairing-interfaces}

The calculations on cote~84 physical pages~176, 178, 180 and~190
use the two pushout modules of
Theorem~\ref{bp:thm-paired-pushouts}. We retain those modules
and their already proved inverse duality maps. The purpose here
is to identify every displayed pairing and to settle the
unfinished multiplier on page~176
\citep[physical scans~176, 178, 180 and~190]{Grothendieck84PairingInterfacesC7}.

Let \(R\) be commutative and write, in chosen quadratic bases,
\[
 A_i=R[u_i]/(u_i^2-t_i u_i+n_i),\qquad
 B=A_1\otimes_R A_2.
\]
Put \(C=A_1\otimes1+1\otimes A_2\), and let
\(\tau:C\to R\) be the sum of the two trace maps on this
amalgamated boundary. The first pushout is
\[
 P=(B\oplus R)/\{(c,-\tau(c)):c\in C\},\qquad
 q(b)=[b,0],\qquad e=[0,1].
\]
Theorem~\ref{bp:thm-tensor-norm} gives the basis
\(e,w\), where \(w=q(u_1\otimes u_2)\).
Define the normalized element
\[
 U=w-t_1t_2e.                                                   \tag{1}
\]
The coordinate changes
\[
 (a,d)\longmapsto ae+dU=(a-dt_1t_2)e+dw,
 \qquad
 ce+dw\longmapsto(c+dt_1t_2,d)
\]
are inverse. Thus \(e,U\) is another basis of the same
module. These are precisely the generator maps in
Proposition~\ref{qap:prop-integral-product}, with
\(b_i=-t_i\) and \(c_i=n_i\). Its module isomorphism sends
\(1\) to \(e\) and its polynomial generator to \(U\);
the inverse sends \(ae+dw\) to \(a+d(U+t_1t_2)\).

On physical page~176 the source's product \(u_1*u_2\)
is \(q(u_1\otimes u_2)=w\), and its scalar unit is \(e\).
Since \(\operatorname{Tr}_i(u_i)=t_i\), the exact relation is
\[
 u_1*u_2-\operatorname{Tr}_1(u_1)
                 \operatorname{Tr}_2(u_2)e=U.                  \tag{2}
\]
This gives an identity between the actual specified elements.
The final manuscript line stops after a multiplier \(2\).
The next proposition determines whether an element can fill
that place while retaining its displayed left side.

\begin{proposition}[Halving the normalized generator]
\label{psi:prop-halving}
The equation \(2v=U\) in \(P\) has a solution exactly when
\(2\) is a unit of \(R\). In that event the unique solution
is \(v=2^{-1}U\).
Over the coefficient ring \(R_0=\mathbb Z[t_1,t_2,n_1,n_2]\),
these solutions on quadratic presentations are represented by
\(R_0[1/2]\). Equivalently, for each such presentation over
\(R\), they correspond naturally to ring maps
\(\mathbb Z[1/2]\to R\). The maps in the correspondence and
their inverses are given in the proof.

For \(R=\mathbb F_2\) and
\(A_i=\mathbb F_2[u_i]/u_i^2\), the element \(U=w\)
is nonzero, but every \(2v\) is zero. In the product-algebra
description the same example is \(\mathbb F_2[U]/U^2\),
under the inverse generator maps just specified.
\end{proposition}

\begin{proof}\leavevmode\phantomsection
\label{psi:proof-halving}
Write \(v=ae+dU\) in the basis \(e,U\).
The equation \(2v=U\) is exactly
\[
 2a=0,\qquad 2d=1.                                            \tag{3}
\]
The second equation says that \(d\) is an inverse of \(2\)
in the commutative ring \(R\). Multiplying the first equation
by \(d\) gives \(a=0\). Conversely an inverse \(d\) of \(2\)
gives the solution \(dU\). Inverses of a fixed unit are unique,
so this proves the full existence and uniqueness assertion.
In the original basis it is equivalently
\(v=ae+dw\), with \(2a=-t_1t_2\) and \(2d=1\);
the coordinate change in~(1) carries these equations to~(3).

From a solution, extract its \(U\)-coefficient \(d\) and
define
\[
 \mathbb Z[1/2]\longrightarrow R,
       \qquad \frac{m}{2^r}\longmapsto m d^r.                 \tag{4}
\]
The equality \(2d=1\) makes this independent of the chosen
fraction and preserves addition, multiplication and the unit.
Conversely a unital ring map \(h:\mathbb Z[1/2]\to R\)
gives \(v=h(1/2)U\). The two constructions are inverse:
one recovers the coefficient \(d\), while a ring map from
\(\mathbb Z[1/2]\) is determined by the image of \(1/2\).
For the coefficient-ring formulation, the corresponding map
\(R_0[1/2]\to R\) sends \(f/2^r\) to
\(f(t_1,t_2,n_1,n_2)d^r\), with the specified coefficient
images. It is the unique extension of the given map
\(R_0\to R\). For any \(R\to R'\), the coefficient and the displayed
generator maps extend to their images in \(R'\), and~(4)
is composed with that ring map. This proves naturality.

In the stated characteristic-two example, the basis result
identifies \(P\) with \(\mathbb F_2e\oplus\mathbb F_2w\).
Thus \(w\ne0\), while doubling is zero on both summands.
Proposition~\ref{qap:prop-integral-product}, evaluated at
\(t_i=n_i=0\), gives the polynomial relation \(U^2=0\).
Its maps \(1\mapsto e\), \(U\mapsto w\), and
\(ae+dw\mapsto a+dU\) are inverse and verify the claimed
identification of this example.
\end{proof}

\sourcecredit{The blank after the multiplier on physical page~176
is preserved as a blank. The earlier dossier records this
unfinished line \citep{PriorUnfinishedTraceMultiplierC7}.
The normalized generator and its inverse coordinate maps were
already established in the tensor-pushout and product-algebra
proofs cited above. The exact halving criterion and its solution
functor are proved here by GPT-6 Astra (OpenAI), ChatGPT Pro mode.}
~~~~

**Evidence**

~~~~text
\section{The unfinished multiplier and the four pairing boundaries}
\label{psi:sec-pairing-interfaces}

The calculations on cote~84 physical pages~176, 178, 180 and~190
use the two pushout modules of
Theorem~\ref{bp:thm-paired-pushouts}. We retain those modules
and their already proved inverse duality maps. The purpose here
is to identify every displayed pairing and to settle the
unfinished multiplier on page~176
\citep[physical scans~176, 178, 180 and~190]{Grothendieck84PairingInterfacesC7}.

Let \(R\) be commutative and write, in chosen quadratic bases,
\[
 A_i=R[u_i]/(u_i^2-t_i u_i+n_i),\qquad
 B=A_1\otimes_R A_2.
\]
Put \(C=A_1\otimes1+1\otimes A_2\), and let
\(\tau:C\to R\) be the sum of the two trace maps on this
amalgamated boundary. The first pushout is
\[
 P=(B\oplus R)/\{(c,-\tau(c)):c\in C\},\qquad
 q(b)=[b,0],\qquad e=[0,1].
\]
Theorem~\ref{bp:thm-tensor-norm} gives the basis
\(e,w\), where \(w=q(u_1\otimes u_2)\).
Define the normalized element
\[
 U=w-t_1t_2e.                                                   \tag{1}
\]
The coordinate changes
\[
 (a,d)\longmapsto ae+dU=(a-dt_1t_2)e+dw,
 \qquad
 ce+dw\longmapsto(c+dt_1t_2,d)
\]
are inverse. Thus \(e,U\) is another basis of the same
module. These are precisely the generator maps in
Proposition~\ref{qap:prop-integral-product}, with
\(b_i=-t_i\) and \(c_i=n_i\). Its module isomorphism sends
\(1\) to \(e\) and its polynomial generator to \(U\);
the inverse sends \(ae+dw\) to \(a+d(U+t_1t_2)\).

On physical page~176 the source's product \(u_1*u_2\)
is \(q(u_1\otimes u_2)=w\), and its scalar unit is \(e\).
Since \(\operatorname{Tr}_i(u_i)=t_i\), the exact relation is
\[
 u_1*u_2-\operatorname{Tr}_1(u_1)
                 \operatorname{Tr}_2(u_2)e=U.                  \tag{2}
\]
This gives an identity between the actual specified elements.
The final manuscript line stops after a multiplier \(2\).
The next proposition determines whether an element can fill
that place while retaining its displayed left side.

\begin{proposition}[Halving the normalized generator]
\label{psi:prop-halving}
The equation \(2v=U\) in \(P\) has a solution exactly when
\(2\) is a unit of \(R\). In that event the unique solution
is \(v=2^{-1}U\).
Over the coefficient ring \(R_0=\mathbb Z[t_1,t_2,n_1,n_2]\),
these solutions on quadratic presentations are represented by
\(R_0[1/2]\). Equivalently, for each such presentation over
\(R\), they correspond naturally to ring maps
\(\mathbb Z[1/2]\to R\). The maps in the correspondence and
their inverses are given in the proof.

For \(R=\mathbb F_2\) and
\(A_i=\mathbb F_2[u_i]/u_i^2\), the element \(U=w\)
is nonzero, but every \(2v\) is zero. In the product-algebra
description the same example is \(\mathbb F_2[U]/U^2\),
under the inverse generator maps just specified.
\end{proposition}

\begin{proof}\leavevmode\phantomsection
\label{psi:proof-halving}
Write \(v=ae+dU\) in the basis \(e,U\).
The equation \(2v=U\) is exactly
\[
 2a=0,\qquad 2d=1.                                            \tag{3}
\]
The second equation says that \(d\) is an inverse of \(2\)
in the commutative ring \(R\). Multiplying the first equation
by \(d\) gives \(a=0\). Conversely an inverse \(d\) of \(2\)
gives the solution \(dU\). Inverses of a fixed unit are unique,
so this proves the full existence and uniqueness assertion.
In the original basis it is equivalently
\(v=ae+dw\), with \(2a=-t_1t_2\) and \(2d=1\);
the coordinate change in~(1) carries these equations to~(3).

From a solution, extract its \(U\)-coefficient \(d\) and
define
\[
 \mathbb Z[1/2]\longrightarrow R,
       \qquad \frac{m}{2^r}\longmapsto m d^r.                 \tag{4}
\]
The equality \(2d=1\) makes this independent of the chosen
fraction and preserves addition, multiplication and the unit.
Conversely a unital ring map \(h:\mathbb Z[1/2]\to R\)
gives \(v=h(1/2)U\). The two constructions are inverse:
one recovers the coefficient \(d\), while a ring map from
\(\mathbb Z[1/2]\) is determined by the image of \(1/2\).
For the coefficient-ring formulation, the corresponding map
\(R_0[1/2]\to R\) sends \(f/2^r\) to
\(f(t_1,t_2,n_1,n_2)d^r\), with the specified coefficient
images. It is the unique extension of the given map
\(R_0\to R\). For any \(R\to R'\), the coefficient and the displayed
generator maps extend to their images in \(R'\), and~(4)
is composed with that ring map. This proves naturality.

In the stated characteristic-two example, the basis result
identifies \(P\) with \(\mathbb F_2e\oplus\mathbb F_2w\).
Thus \(w\ne0\), while doubling is zero on both summands.
Proposition~\ref{qap:prop-integral-product}, evaluated at
\(t_i=n_i=0\), gives the polynomial relation \(U^2=0\).
Its maps \(1\mapsto e\), \(U\mapsto w\), and
\(ae+dw\mapsto a+dU\) are inverse and verify the claimed
identification of this example.
\end{proof}

\sourcecredit{The blank after the multiplier on physical page~176
is preserved as a blank. The earlier dossier records this
unfinished line \citep{PriorUnfinishedTraceMultiplierC7}.
The normalized generator and its inverse coordinate maps were
already established in the tensor-pushout and product-algebra
proofs cited above. The exact halving criterion and its solution
functor are proved here by GPT-6 Astra (OpenAI), ChatGPT Pro mode.}
~~~~

**Scope**

~~~~text
What still holds: The halving proposition proves that \(2v=U\) has a solution exactly for invertible \(2\), gives the unique coefficient and both inverse localization maps, and exhibits the nonzero characteristic-two generator. The unfinished manuscript multiplier remains unfinished.
~~~~

**Attribution**  
Original images176,178,180,190 and supplied index assessment read before author proof; complete earlier130--132 and131 pairing proof reused. No inherited root84\_checks.md opened. Check events recorded: independent re-proof; targeted proof check; used and rechecked in this run. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL198

## T4-IV-SF-C84-ORIGINAL204

**Documented** · exact proof or source comparison

Physical176/190

*Version*  
Complete193-page primary PDF; historical assessments26November2026

**Reading or claim**

~~~~text
\subsubsection*{The trace--norm signs, coefficient order and tensor index}
\label{ppc:sf-trace-norm}
We read the complete original images and transcriptions
of physical pages~176 and~190, together with an enlarged
view of the footer of page~190
\citep{Grothendieck84PairingCoordinatesC7}.
For \(A=R[U]/(U^2+\beta U+c)\) and
\(x=\lambda U+\mu\), the retained trace and norm signs
are those proved from the multiplication matrix:
\[
 \operatorname{Tr}(x)=2\mu-\lambda\beta,\qquad
 N(x)=\mu^2-\lambda\mu\beta+\lambda^2c .
\]
These source formulas are credited to Grothendieck
\citep{IV204EarlierDossier}.
The current chapter supplies the exact module maps to
the paired pushout, the transported algebra structure,
and its compatibility with the generator transitions
already proved for the product algebra.

Page~176 orders the two coefficients as
\(\lambda_{176}1+\mu_{176}U\), whereas page~190 orders
them as \(\lambda_{190}U+\mu_{190}1\).
The coordinate map
\[
 (\lambda_{176},\mu_{176})
       \longmapsto(\mu_{176},\lambda_{176})
       =(\lambda_{190},\mu_{190})
\]
is its own inverse, and substitution preserves the actual
element. The source's trace and norm are compared through
this map, rather than through an identification of the
letter names.

The enlarged footer confirms the repeated factor
\(e_1\otimes e_1\). On the chosen line frames, the
map \(v_1\mapsto v_2\), with inverse \(v_2\mapsto v_1\),
carries \(v_1\otimes v_1\) to \(v_1\otimes v_2\)
after tensoring the identity on the first factor.
This is the explicit framed correction to the tensor
line element. The intrinsic source construction continues
to use \(L_1\otimes L_2\), as in the paired pushout theorem.
The less certain middle pairing glyph and the last
subscripted footer expression are not assigned a new
literal reading by this check.

The four earlier assessments are dated 26 November 2026
and name argument 84P09. Entries 201, 202 and 204 also
name shared check programs; these were not rerun here.
Entry 203 has no attached executable check.
Missing historical author, model and settings mentions
are listed in the checkpoint note.
The current coordinate calculations are by GPT-6 Astra
(OpenAI), ChatGPT Pro mode. The full pairing and product
theorems retain their earlier proofs and check events.
The separate worker read the complete current fragment
before its targeted comparison, including the final
algebra-gluing addition; no fresh independent proof of
those reused theorems is claimed.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The trace--norm signs, coefficient order and tensor index}
\label{ppc:sf-trace-norm}
We read the complete original images and transcriptions
of physical pages~176 and~190, together with an enlarged
view of the footer of page~190
\citep{Grothendieck84PairingCoordinatesC7}.
For \(A=R[U]/(U^2+\beta U+c)\) and
\(x=\lambda U+\mu\), the retained trace and norm signs
are those proved from the multiplication matrix:
\[
 \operatorname{Tr}(x)=2\mu-\lambda\beta,\qquad
 N(x)=\mu^2-\lambda\mu\beta+\lambda^2c .
\]
These source formulas are credited to Grothendieck
\citep{IV204EarlierDossier}.
The current chapter supplies the exact module maps to
the paired pushout, the transported algebra structure,
and its compatibility with the generator transitions
already proved for the product algebra.

Page~176 orders the two coefficients as
\(\lambda_{176}1+\mu_{176}U\), whereas page~190 orders
them as \(\lambda_{190}U+\mu_{190}1\).
The coordinate map
\[
 (\lambda_{176},\mu_{176})
       \longmapsto(\mu_{176},\lambda_{176})
       =(\lambda_{190},\mu_{190})
\]
is its own inverse, and substitution preserves the actual
element. The source's trace and norm are compared through
this map, rather than through an identification of the
letter names.

The enlarged footer confirms the repeated factor
\(e_1\otimes e_1\). On the chosen line frames, the
map \(v_1\mapsto v_2\), with inverse \(v_2\mapsto v_1\),
carries \(v_1\otimes v_1\) to \(v_1\otimes v_2\)
after tensoring the identity on the first factor.
This is the explicit framed correction to the tensor
line element. The intrinsic source construction continues
to use \(L_1\otimes L_2\), as in the paired pushout theorem.
The less certain middle pairing glyph and the last
subscripted footer expression are not assigned a new
literal reading by this check.

The four earlier assessments are dated 26 November 2026
and name argument 84P09. Entries 201, 202 and 204 also
name shared check programs; these were not rerun here.
Entry 203 has no attached executable check.
Missing historical author, model and settings mentions
are listed in the checkpoint note.
The current coordinate calculations are by GPT-6 Astra
(OpenAI), ChatGPT Pro mode. The full pairing and product
theorems retain their earlier proofs and check events.
The separate worker read the complete current fragment
before its targeted comparison, including the final
algebra-gluing addition; no fresh independent proof of
those reused theorems is claimed.

\subsection{The coefficient swap and the trace--norm matrix}
\label{ppc:case-trace-norm}

Let
\[
 A=R[U]/(U^2+\beta U+c).
\]
For \(x=\lambda U+\mu\), multiplication by \(x\) in
the basis \(1,U\) has matrix
\[
 m_x=
 \begin{pmatrix}
 \mu&-\lambda c\\
 \lambda&\mu-\lambda\beta
 \end{pmatrix}.                                                \tag{13}
\]
Its first column is the coordinate vector of \(x\), and
its second follows by substituting \(U^2=-\beta U-c\).
The trace and determinant are consequently
\[
 \operatorname{Tr}(x)=2\mu-\lambda\beta,\qquad
 N(x)=\mu^2-\lambda\mu\beta+\lambda^2c.                         \tag{14}
\]
This reproduces exactly the retained trace and norm signs
on physical page~190.
The full dual-coordinate correspondence is
\[
 \lambda U+\mu\longleftrightarrow
 \bigl(\langle\lambda U+\mu,\epsilon\rangle,
       \langle\lambda U+\mu,x_0\rangle\bigr)=(\lambda,\mu),
                                                               \tag{15}
\]
where \((x_0,\epsilon)\) is dual to \((1,U)\).
Its inverse sends \((\lambda,\mu)\) to \(\lambda U+\mu\).
Evaluation on that basis proves both directions and
uniqueness of the characterized generator \(U\).
For the product algebra of
Proposition~\ref{qap:prop-integral-product}, its coefficients are
\[
 \beta=t_1t_2,\qquad
 c=t_1^2n_2+t_2^2n_1-4n_1n_2.
\]
The two inverse module maps relating it to the paired pushout are
\[
 \vartheta:A\longrightarrow P,\quad
       r+sU\longmapsto re+s\widehat w,\qquad
 re+s\widehat w\longmapsto r+sU.
\]
Their composites fix the displayed bases.
The map on dual modules takes the basis dual to \(1,U\)
to \(z,\ell\), by~(3)--(4).
Thus~(15) is the already constructed perfect duality
through these actual inverse maps.

These module maps also specify the product algebra structure
on \(P\): put
\[
 x\cdot_P y=\vartheta\bigl(\vartheta^{-1}(x)
                              \vartheta^{-1}(y)\bigr).
\]
Then \(e\) is its unit and
\(\widehat w^2=-\beta\widehat w-ce\); the displayed inverse
maps are algebra isomorphisms for this multiplication.
They glue with the existing product algebra.
Indeed, for \(u_i'=a_i u_i+r_i\), the quotient relations give
\[
\begin{gathered}
 w'=a_1a_2w+K e,\qquad
 K=a_1r_2t_1+r_1a_2t_2+2r_1r_2,\\
 t_i'=a_it_i+2r_i,\qquad
 \widehat w'=a_1a_2\widehat w-K e .
\end{gathered}
\]
The established product-generator transformation, after
the substitution \(b_i=-t_i\), is
\(U'=a_1a_2U-K\).
It is therefore carried to exactly the last displayed
formula by \(\vartheta\), with inverse using the units
\(a_i^{-1}\). This proves the claimed gluing of both maps
and their transported multiplication.
In particular no injectivity of the tensor-image map
is used to infer this algebra identification.

Page~176 writes the same element as
\(\lambda_{176}1+\mu_{176}U\); page~190 writes it as
\(\lambda_{190}U+\mu_{190}1\).
The coordinate map relating them is
\[
 (\lambda_{176},\mu_{176})
       \longmapsto(\lambda_{190},\mu_{190})
       =(\mu_{176},\lambda_{176}).
\]
Its inverse is the same permutation, and substitution
in the two linear combinations gives exactly the same
element of \(A\).
Applying this permutation to~(14) gives the earlier
coefficient convention with its correct trace and norm.
No coefficient identification is inferred from the
letter names alone.

The tensor line element in~(15) is
\(\epsilon=j_L(v_1\otimes v_2)\).
On a chosen pair of line frames, the isomorphism
\(L_1\to L_2\), \(v_1\mapsto v_2\), with inverse
\(v_2\mapsto v_1\), carries \(v_1\otimes v_1\) to
\(v_1\otimes v_2\) after tensoring the identity on the
first factor.
The displayed target tensor and its coordinate evaluations
are what occur in the perfect pairing.
This explicit frame map specifies the correction to the
repeated second factor at the foot of page~190; the
intrinsic construction remains \(j_L:L_1\otimes L_2\to Q\).
~~~~

**Evidence**

~~~~text
\subsection{The coefficient swap and the trace--norm matrix}
\label{ppc:case-trace-norm}

Let
\[
 A=R[U]/(U^2+\beta U+c).
\]
For \(x=\lambda U+\mu\), multiplication by \(x\) in
the basis \(1,U\) has matrix
\[
 m_x=
 \begin{pmatrix}
 \mu&-\lambda c\\
 \lambda&\mu-\lambda\beta
 \end{pmatrix}.                                                \tag{13}
\]
Its first column is the coordinate vector of \(x\), and
its second follows by substituting \(U^2=-\beta U-c\).
The trace and determinant are consequently
\[
 \operatorname{Tr}(x)=2\mu-\lambda\beta,\qquad
 N(x)=\mu^2-\lambda\mu\beta+\lambda^2c.                         \tag{14}
\]
This reproduces exactly the retained trace and norm signs
on physical page~190.
The full dual-coordinate correspondence is
\[
 \lambda U+\mu\longleftrightarrow
 \bigl(\langle\lambda U+\mu,\epsilon\rangle,
       \langle\lambda U+\mu,x_0\rangle\bigr)=(\lambda,\mu),
                                                               \tag{15}
\]
where \((x_0,\epsilon)\) is dual to \((1,U)\).
Its inverse sends \((\lambda,\mu)\) to \(\lambda U+\mu\).
Evaluation on that basis proves both directions and
uniqueness of the characterized generator \(U\).
For the product algebra of
Proposition~\ref{qap:prop-integral-product}, its coefficients are
\[
 \beta=t_1t_2,\qquad
 c=t_1^2n_2+t_2^2n_1-4n_1n_2.
\]
The two inverse module maps relating it to the paired pushout are
\[
 \vartheta:A\longrightarrow P,\quad
       r+sU\longmapsto re+s\widehat w,\qquad
 re+s\widehat w\longmapsto r+sU.
\]
Their composites fix the displayed bases.
The map on dual modules takes the basis dual to \(1,U\)
to \(z,\ell\), by~(3)--(4).
Thus~(15) is the already constructed perfect duality
through these actual inverse maps.

These module maps also specify the product algebra structure
on \(P\): put
\[
 x\cdot_P y=\vartheta\bigl(\vartheta^{-1}(x)
                              \vartheta^{-1}(y)\bigr).
\]
Then \(e\) is its unit and
\(\widehat w^2=-\beta\widehat w-ce\); the displayed inverse
maps are algebra isomorphisms for this multiplication.
They glue with the existing product algebra.
Indeed, for \(u_i'=a_i u_i+r_i\), the quotient relations give
\[
\begin{gathered}
 w'=a_1a_2w+K e,\qquad
 K=a_1r_2t_1+r_1a_2t_2+2r_1r_2,\\
 t_i'=a_it_i+2r_i,\qquad
 \widehat w'=a_1a_2\widehat w-K e .
\end{gathered}
\]
The established product-generator transformation, after
the substitution \(b_i=-t_i\), is
\(U'=a_1a_2U-K\).
It is therefore carried to exactly the last displayed
formula by \(\vartheta\), with inverse using the units
\(a_i^{-1}\). This proves the claimed gluing of both maps
and their transported multiplication.
In particular no injectivity of the tensor-image map
is used to infer this algebra identification.

Page~176 writes the same element as
\(\lambda_{176}1+\mu_{176}U\); page~190 writes it as
\(\lambda_{190}U+\mu_{190}1\).
The coordinate map relating them is
\[
 (\lambda_{176},\mu_{176})
       \longmapsto(\lambda_{190},\mu_{190})
       =(\mu_{176},\lambda_{176}).
\]
Its inverse is the same permutation, and substitution
in the two linear combinations gives exactly the same
element of \(A\).
Applying this permutation to~(14) gives the earlier
coefficient convention with its correct trace and norm.
No coefficient identification is inferred from the
letter names alone.

The tensor line element in~(15) is
\(\epsilon=j_L(v_1\otimes v_2)\).
On a chosen pair of line frames, the isomorphism
\(L_1\to L_2\), \(v_1\mapsto v_2\), with inverse
\(v_2\mapsto v_1\), carries \(v_1\otimes v_1\) to
\(v_1\otimes v_2\) after tensoring the identity on the
first factor.
The displayed target tensor and its coordinate evaluations
are what occur in the perfect pairing.
This explicit frame map specifies the correction to the
repeated second factor at the foot of page~190; the
intrinsic construction remains \(j_L:L_1\otimes L_2\to Q\).
~~~~

**Scope**  
What still holds: The trace and norm at the literal source scope are credited. The exact multiplication matrix, coefficient swap and framed tensor-index correction are proved. The existing product algebra is related to the paired pushout by inverse basis maps, transported multiplication and matching generator gluing maps.

**Attribution**  
Individual view clocks were not separately retained. Cancelled half-trace and unfinished equality on 182; unfinished top pairing on 188; the repeated mixed tensor factor confirmed on enlarged 186; repeated e\_1 tensor e\_1 confirmed on enlarged 190. Check events recorded: independent re-proof; targeted proof check; used and rechecked in this run. The record names 4 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL204

## T4-IV-SF-C84-ORIGINAL199

**Documented** · exact proof or source comparison

Physical178/180

*Version*  
Complete193-page primary PDF; historical assessments26November2026

**Reading or claim**

~~~~text
\subsubsection*{The plus sign and the four relation tests}
\label{psi:sf-four-compatibilities}
Physical scan~178, folio~177, announces four compatibilities
but has only three numbered clauses. Its second numbered
clause contains a plus sign between the two displayed terms;
this sign was read in an enlarged image of the original leaf.
The supplied current French transcription also has plus.
The earlier dossier's assertion that the current text reads
minus is therefore superseded at this exact locator
\citep{PriorFourPairingCompatibilitiesC7}.
The superscript decorations and corrections elsewhere on the
leaf are not needed to identify the binary sign. We write
\(\sigma_A\) for conjugation and \(N_A=I+\sigma_A\)
throughout the mathematical comparison.

Physical scan~180, folio~179, gives both quotient presentations
and the tensor, scalar and line blocks of the pairing.
The pairing~\eqref{bp:eq-full-pairing} and the generator maps on
p.~\pageref{psi:case-four-relations} identify these actual
quotients with the complete construction of
Theorem~\ref{bp:thm-paired-pushouts}.
The four tests printed there separately evaluate the first
relation family against each of the two second-variable
summands and the second relation family against each of the
two first-variable summands. They are the full mathematical
descent tests; their enumeration does not claim that a fourth
numbered clause was written on page~178.

The exact defect from replacing \(I+\sigma_A\) by
\(I-\sigma_A\), while retaining the other blocks, is
\(-2\langle\sigma_Ac,x\rangle\). The integral dual-number
example makes it \(-2\). These calculations relate the two
possible formulas by their explicit difference and identify
which one kills the displayed quotient relation.
The complete pairing proof is reused; the bounded original-image
finding and the explicit defect are by GPT-6 Astra (OpenAI),
ChatGPT Pro mode.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The plus sign and the four relation tests}
\label{psi:sf-four-compatibilities}
Physical scan~178, folio~177, announces four compatibilities
but has only three numbered clauses. Its second numbered
clause contains a plus sign between the two displayed terms;
this sign was read in an enlarged image of the original leaf.
The supplied current French transcription also has plus.
The earlier dossier's assertion that the current text reads
minus is therefore superseded at this exact locator
\citep{PriorFourPairingCompatibilitiesC7}.
The superscript decorations and corrections elsewhere on the
leaf are not needed to identify the binary sign. We write
\(\sigma_A\) for conjugation and \(N_A=I+\sigma_A\)
throughout the mathematical comparison.

Physical scan~180, folio~179, gives both quotient presentations
and the tensor, scalar and line blocks of the pairing.
The pairing~\eqref{bp:eq-full-pairing} and the generator maps on
p.~\pageref{psi:case-four-relations} identify these actual
quotients with the complete construction of
Theorem~\ref{bp:thm-paired-pushouts}.
The four tests printed there separately evaluate the first
relation family against each of the two second-variable
summands and the second relation family against each of the
two first-variable summands. They are the full mathematical
descent tests; their enumeration does not claim that a fourth
numbered clause was written on page~178.

The exact defect from replacing \(I+\sigma_A\) by
\(I-\sigma_A\), while retaining the other blocks, is
\(-2\langle\sigma_Ac,x\rangle\). The integral dual-number
example makes it \(-2\). These calculations relate the two
possible formulas by their explicit difference and identify
which one kills the displayed quotient relation.
The complete pairing proof is reused; the bounded original-image
finding and the explicit defect are by GPT-6 Astra (OpenAI),
ChatGPT Pro mode.

\subsection{The four complete relation tests}
\label{psi:case-four-relations}

We now use the intrinsic data of
Theorem~\ref{bp:thm-paired-pushouts}; the quadratic algebras
may be finite locally free without chosen global bases.
Let \(E_i=A_i^\vee\), let \(\psi_i(x)=x(1_i)\), and put
\[
 L_i=\ker\psi_i,\qquad F=E_1\otimes E_2,\qquad
 L=L_1\otimes L_2,\qquad \psi=\psi_1\otimes\psi_2.
\]
Write \(T_i\in E_i\) for the trace functional and set
\[
 \begin{split}
 \sigma_i^A(a)&=\operatorname{Tr}_i(a)1_i-a,\\
 \sigma_i^E(x)&=\psi_i(x)T_i-x,\\
 \pi_i(x)&=2x-\psi_i(x)T_i.
 \end{split}
\]
The tensor conjugations are
\(\sigma_A=\sigma_1^A\otimes\sigma_2^A\) and
\(\sigma_E=\sigma_1^E\otimes\sigma_2^E\), with
\(N_A=I+\sigma_A\), \(N_E=I+\sigma_E\).
The second boundary and pushout are
\[
 \begin{split}
 D&=(E_1\otimes L_2)+(L_1\otimes E_2)\subset F,\\
 Q&=(F\oplus L)/\{(d,-\pi(d)):d\in D\},
 \end{split}
\]
where \(\pi\) has restrictions \(\pi_1\otimes I\) and
\(I\otimes\pi_2\). Also let
\(\beta:B\to(A_1/R)\otimes(A_2/R)=L^\vee\) be the quotient
map with its tensor-evaluation identification.

These are the two quotient presentations on physical
page~180. More precisely, the source's boundary
\(A_1\otimes_0A_2\) maps to \(C\) by
\([a,b]\mapsto a\otimes1+1\otimes b\); its inverse is the
boundary inverse in Theorem~\ref{bp:thm-tensor-norm}.
The source's boundary \(E_1\otimes_0E_2\) maps to \(D\)
by addition of its two summands; its inverse is the
amalgamated-boundary inverse of
Theorem~\ref{bp:thm-paired-pushouts}.
Consequently the maps from its displayed products to \(P,Q\)
are
\[
 [b,r]_{\mathrm{source}}\longmapsto[b,r],\qquad
 [x,l]_{\mathrm{source}}\longmapsto[x,l].                       \tag{5}
\]
The reverse maps use the same representatives. The boundary
identifications carry precisely the defining relation
submodules to one another, so both composites fix all classes.
This is the exact relation between the source's products and
the previously proved ones.

The four blocks of the pairing on the direct sums are
\[
 \widetilde K((b,r),(x,l))
   =\langle N_A b,x\rangle+\langle\beta(b),l\rangle+r\psi(x).
                                                                    \tag{6}
\]
Here brackets between \(B\) and \(F\) mean ordinary tensor
evaluation. The four complete relation tests, with all
variables on their specified modules, are
\begin{align*}
 \widetilde K((c,-\tau(c)),(x,0))
    &=\langle N_Ac,x\rangle-\tau(c)\psi(x)=0,\\
 \widetilde K((c,-\tau(c)),(0,l))
    &=\langle\beta(c),l\rangle=0,\\
 \widetilde K((b,0),(d,-\pi(d)))
    &=\langle N_Ab,d\rangle-\langle\beta(b),\pi(d)\rangle=0,\\
 \widetilde K((0,r),(d,-\pi(d)))
    &=r\psi(d)=0.
 \end{align*}
They follow, respectively, from the exact identities
\[
 N_Ac=\tau(c)1_B,\qquad \beta(c)=0,\qquad
 N_Ed=\pi(d)\text{ in }F,\qquad \psi(d)=0.                    \tag{7}
\]
In the third test, transposition gives
\(\langle N_Ab,d\rangle=\langle b,N_Ed\rangle\), and
evaluation on \(L\subset F\) is the same as evaluation of
\(\beta(b)\) on \(L\). These identities and all four tests
are the already established descent proof in
Theorem~\ref{bp:thm-paired-pushouts}. Splitting each arbitrary
pair \((x,l)\) or \((b,r)\) into its two summands proves
that these four tests kill both full relation families.
Conversely descent makes each test zero by evaluation on
the indicated summand. Thus these are necessary and sufficient
tests for this direct-sum formula to descend.

The resulting \(K:P\times Q\to R\) is therefore exactly the
previous perfect pairing, under~(5). Its two inverse duality
maps are \eqref{bp:eq-pairing-inverse-a} and
\eqref{bp:eq-pairing-inverse-e}; no additional pairing is
being chosen. The identity maps on the presentations in~(5)
also identify all their arbitrary base changes.

\paragraph{The sign and its exact defect.}\leavevmode\phantomsection
\label{psi:proof-four-relations}
The enlarged original image of physical page~178 shows
\(f+f^{\leftrightarrow}\) in its second numbered condition;
the current French transcription has the same plus sign.
The earlier dossier's report of a current minus reading is
superseded by this image comparison
\citep{PriorFourPairingCompatibilitiesC7}.
The mathematical role of the sign can be checked without
changing any other block of~(6). Replacing \(N_A\) by
\(I-\sigma_A\) changes the first relation test to
\[
 \langle(I-\sigma_A)c,x\rangle-\tau(c)\psi(x)
       =-2\langle\sigma_Ac,x\rangle.                          \tag{8}
\]
Indeed subtract the first zero identity in~(7), paired with
\(x\), and use \((I-\sigma_A)-(I+\sigma_A)=-2\sigma_A\).
This proves the full defect formula.
For \(R=\mathbb Z\), take \(A_i=\mathbb Z[u_i]/u_i^2\)
and the functional \(x_i(a+bu_i)=a\).
For \(c=1_B\) and \(x=x_1\otimes x_2\), one has
\(\sigma_Ac=c\) and \(\langle c,x\rangle=1\).
The defect is \(-2\ne0\). Thus that altered tensor block
does not kill the stated first relation in this exact example.
The actual plus formula kills all four tests by~(7).
~~~~

**Evidence**

~~~~text
\subsection{The four complete relation tests}
\label{psi:case-four-relations}

We now use the intrinsic data of
Theorem~\ref{bp:thm-paired-pushouts}; the quadratic algebras
may be finite locally free without chosen global bases.
Let \(E_i=A_i^\vee\), let \(\psi_i(x)=x(1_i)\), and put
\[
 L_i=\ker\psi_i,\qquad F=E_1\otimes E_2,\qquad
 L=L_1\otimes L_2,\qquad \psi=\psi_1\otimes\psi_2.
\]
Write \(T_i\in E_i\) for the trace functional and set
\[
 \begin{split}
 \sigma_i^A(a)&=\operatorname{Tr}_i(a)1_i-a,\\
 \sigma_i^E(x)&=\psi_i(x)T_i-x,\\
 \pi_i(x)&=2x-\psi_i(x)T_i.
 \end{split}
\]
The tensor conjugations are
\(\sigma_A=\sigma_1^A\otimes\sigma_2^A\) and
\(\sigma_E=\sigma_1^E\otimes\sigma_2^E\), with
\(N_A=I+\sigma_A\), \(N_E=I+\sigma_E\).
The second boundary and pushout are
\[
 \begin{split}
 D&=(E_1\otimes L_2)+(L_1\otimes E_2)\subset F,\\
 Q&=(F\oplus L)/\{(d,-\pi(d)):d\in D\},
 \end{split}
\]
where \(\pi\) has restrictions \(\pi_1\otimes I\) and
\(I\otimes\pi_2\). Also let
\(\beta:B\to(A_1/R)\otimes(A_2/R)=L^\vee\) be the quotient
map with its tensor-evaluation identification.

These are the two quotient presentations on physical
page~180. More precisely, the source's boundary
\(A_1\otimes_0A_2\) maps to \(C\) by
\([a,b]\mapsto a\otimes1+1\otimes b\); its inverse is the
boundary inverse in Theorem~\ref{bp:thm-tensor-norm}.
The source's boundary \(E_1\otimes_0E_2\) maps to \(D\)
by addition of its two summands; its inverse is the
amalgamated-boundary inverse of
Theorem~\ref{bp:thm-paired-pushouts}.
Consequently the maps from its displayed products to \(P,Q\)
are
\[
 [b,r]_{\mathrm{source}}\longmapsto[b,r],\qquad
 [x,l]_{\mathrm{source}}\longmapsto[x,l].                       \tag{5}
\]
The reverse maps use the same representatives. The boundary
identifications carry precisely the defining relation
submodules to one another, so both composites fix all classes.
This is the exact relation between the source's products and
the previously proved ones.

The four blocks of the pairing on the direct sums are
\[
 \widetilde K((b,r),(x,l))
   =\langle N_A b,x\rangle+\langle\beta(b),l\rangle+r\psi(x).
                                                                    \tag{6}
\]
Here brackets between \(B\) and \(F\) mean ordinary tensor
evaluation. The four complete relation tests, with all
variables on their specified modules, are
\begin{align*}
 \widetilde K((c,-\tau(c)),(x,0))
    &=\langle N_Ac,x\rangle-\tau(c)\psi(x)=0,\\
 \widetilde K((c,-\tau(c)),(0,l))
    &=\langle\beta(c),l\rangle=0,\\
 \widetilde K((b,0),(d,-\pi(d)))
    &=\langle N_Ab,d\rangle-\langle\beta(b),\pi(d)\rangle=0,\\
 \widetilde K((0,r),(d,-\pi(d)))
    &=r\psi(d)=0.
 \end{align*}
They follow, respectively, from the exact identities
\[
 N_Ac=\tau(c)1_B,\qquad \beta(c)=0,\qquad
 N_Ed=\pi(d)\text{ in }F,\qquad \psi(d)=0.                    \tag{7}
\]
In the third test, transposition gives
\(\langle N_Ab,d\rangle=\langle b,N_Ed\rangle\), and
evaluation on \(L\subset F\) is the same as evaluation of
\(\beta(b)\) on \(L\). These identities and all four tests
are the already established descent proof in
Theorem~\ref{bp:thm-paired-pushouts}. Splitting each arbitrary
pair \((x,l)\) or \((b,r)\) into its two summands proves
that these four tests kill both full relation families.
Conversely descent makes each test zero by evaluation on
the indicated summand. Thus these are necessary and sufficient
tests for this direct-sum formula to descend.

The resulting \(K:P\times Q\to R\) is therefore exactly the
previous perfect pairing, under~(5). Its two inverse duality
maps are \eqref{bp:eq-pairing-inverse-a} and
\eqref{bp:eq-pairing-inverse-e}; no additional pairing is
being chosen. The identity maps on the presentations in~(5)
also identify all their arbitrary base changes.

\paragraph{The sign and its exact defect.}\leavevmode\phantomsection
\label{psi:proof-four-relations}
The enlarged original image of physical page~178 shows
\(f+f^{\leftrightarrow}\) in its second numbered condition;
the current French transcription has the same plus sign.
The earlier dossier's report of a current minus reading is
superseded by this image comparison
\citep{PriorFourPairingCompatibilitiesC7}.
The mathematical role of the sign can be checked without
changing any other block of~(6). Replacing \(N_A\) by
\(I-\sigma_A\) changes the first relation test to
\[
 \langle(I-\sigma_A)c,x\rangle-\tau(c)\psi(x)
       =-2\langle\sigma_Ac,x\rangle.                          \tag{8}
\]
Indeed subtract the first zero identity in~(7), paired with
\(x\), and use \((I-\sigma_A)-(I+\sigma_A)=-2\sigma_A\).
This proves the full defect formula.
For \(R=\mathbb Z\), take \(A_i=\mathbb Z[u_i]/u_i^2\)
and the functional \(x_i(a+bu_i)=a\).
For \(c=1_B\) and \(x=x_1\otimes x_2\), one has
\(\sigma_Ac=c\) and \(\langle c,x\rangle=1\).
The defect is \(-2\ne0\). Thus that altered tensor block
does not kill the stated first relation in this exact example.
The actual plus formula kills all four tests by~(7).
~~~~

**Scope**

~~~~text
What still holds: The four pairing-boundary tests are proved on the exact two quotient presentations by identity maps on generators and relations. The complete pairing and inverse duality are reused; the bounded sign-defect calculation is \(-2\langle\sigma_Ac,x\rangle\), with its integral witness. The source plus sign supersedes the older reported minus reading.
~~~~

**Attribution**  
Original images176,178,180,190 and supplied index assessment read before author proof; complete earlier130--132 and131 pairing proof reused. No inherited root84\_checks.md opened. Check events recorded: independent re-proof; targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL199

## T4-IV-SF-C84-ORIGINAL200

**Documented** · exact proof or source comparison

Physical180/190

*Version*  
Complete193-page primary PDF; historical assessments26November2026

**Reading or claim**

~~~~text
\subsubsection*{The adjoint tensor block and the repeated brackets}
\label{psi:sf-adjoint-evaluation}
Physical scan~180 states that the conjugations on
\(A_1\otimes A_2\) and \(E_1\otimes E_2\) are transposes.
Its subsequent bracket display uses the new product pairing
alongside the original tensor evaluation. Physical scan~190,
folio~189, repeats the transposition identity in the diagram
of the product and its return map
\citep{Grothendieck84PairingInterfacesC7,PriorTensorAdjointBlocksC7}.

The precise comparison on p.~\pageref{psi:case-adjoint-blocks}
uses the finite dual-basis evaluation isomorphism and its
inverse. It identifies \(N_E=N_A^\vee\), then identifies
\(\iota=q_E^\vee\) and \(\iota_E=q^\vee\) under the
already proved perfect pairing. All three scalar or line
blocks are retained in these equations.
On tensor generators the new pairing is
\(K(q(b),q_E(x))=\langle N_Ab,x\rangle\).
Its exact difference from ordinary evaluation is
\(\langle\sigma_Ab,x\rangle\); the unit example has
difference \(1_R\) over every nonzero base ring.
These are the actual maps and values interpreting the
manuscript's bracket reuse.

The full pushout pairing, both inverse duality maps and their
base-change compatibility reuse
Theorem~\ref{bp:thm-paired-pushouts}. The present generator
identification, explicit evaluation defect and bounded reading
of the original images are by GPT-6 Astra (OpenAI),
ChatGPT Pro mode. The trace and norm calculation elsewhere
on page~190 is treated in its own subsequent source entry.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The adjoint tensor block and the repeated brackets}
\label{psi:sf-adjoint-evaluation}
Physical scan~180 states that the conjugations on
\(A_1\otimes A_2\) and \(E_1\otimes E_2\) are transposes.
Its subsequent bracket display uses the new product pairing
alongside the original tensor evaluation. Physical scan~190,
folio~189, repeats the transposition identity in the diagram
of the product and its return map
\citep{Grothendieck84PairingInterfacesC7,PriorTensorAdjointBlocksC7}.

The precise comparison on p.~\pageref{psi:case-adjoint-blocks}
uses the finite dual-basis evaluation isomorphism and its
inverse. It identifies \(N_E=N_A^\vee\), then identifies
\(\iota=q_E^\vee\) and \(\iota_E=q^\vee\) under the
already proved perfect pairing. All three scalar or line
blocks are retained in these equations.
On tensor generators the new pairing is
\(K(q(b),q_E(x))=\langle N_Ab,x\rangle\).
Its exact difference from ordinary evaluation is
\(\langle\sigma_Ab,x\rangle\); the unit example has
difference \(1_R\) over every nonzero base ring.
These are the actual maps and values interpreting the
manuscript's bracket reuse.

The full pushout pairing, both inverse duality maps and their
base-change compatibility reuse
Theorem~\ref{bp:thm-paired-pushouts}. The present generator
identification, explicit evaluation defect and bounded reading
of the original images are by GPT-6 Astra (OpenAI),
ChatGPT Pro mode. The trace and norm calculation elsewhere
on page~190 is treated in its own subsequent source entry.

\subsection{Adjoint operators and the ordinary evaluation}
\label{psi:case-adjoint-blocks}

Physical pages~180 and~190 state the transposition relation
for the conjugations and their tensor sums. The exact identity
on one factor is
\[
 \langle\sigma_i^A(a),x\rangle
   =\operatorname{Tr}_i(a)\psi_i(x)-x(a)
   =\langle a,\sigma_i^E(x)\rangle.                           \tag{9}
\]
Evaluation on pure tensors then gives
\[
 \langle\sigma_A b,x\rangle=\langle b,\sigma_E x\rangle,
 \qquad
 \langle N_A b,x\rangle=\langle b,N_E x\rangle.                \tag{10}
\]
Finite local dual bases identify \(F\) with \(B^\vee\):
\(x_1\otimes x_2\) acts by
\(a_1\otimes a_2\mapsto x_1(a_1)x_2(a_2)\).
For local bases \(a_{i,r}\) and their duals \(x_{i,r}\),
the inverse sends a functional \(h\) to
\(\sum_{r,s}h(a_{1,r}\otimes a_{2,s})x_{1,r}\otimes x_{2,s}\).
Evaluation on the basis tensors proves both inverse identities.
These maps agree on overlaps because they are inverse to
the intrinsic evaluation map. Hence~(10) means precisely
\(\sigma_E=\sigma_A^\vee\) and \(N_E=N_A^\vee\), globally
and after arbitrary base change.

At the product level, let
\[
 \begin{split}
 \iota:P\longrightarrow B,&\quad [b,r]\longmapsto N_Ab+r1_B,\\
 \iota_E:Q\longrightarrow F,&\quad [x,l]\longmapsto N_Ex+l,\\
 q_E:F\longrightarrow Q,&\quad x\longmapsto[x,0].
 \end{split}
\]
These are the maps of Theorem~\ref{bp:thm-paired-pushouts}.
Under its proved perfect pairings, their transpose equations
are the actual identities
\[
 \begin{split}
 \langle\iota(p),x\rangle&=K(p,q_E(x)),\\
 \langle b,\iota_E(y)\rangle&=K(q(b),y).
 \end{split}                                                   \tag{11}
\]
Substitution of~(6) proves each equation, with its scalar
and line terms. Thus the product maps in the paired diagram
on page~190 agree with these transposes through~(5).
The complete inverse duality maps remain the two inverse
formulas already cited.

\paragraph{The exact change in the tensor block.}\leavevmode\phantomsection
\label{psi:proof-adjoint-blocks}
The pairing induced on tensor generators is
\[
 K(q(b),q_E(x))=\langle N_Ab,x\rangle
                       =\langle b,N_Ex\rangle.                \tag{12}
\]
Its relation to ordinary evaluation is measured by
\[
 K(q(b),q_E(x))-\langle b,x\rangle
                      =\langle\sigma_Ab,x\rangle.            \tag{13}
\]
This follows by expanding \(N_A=I+\sigma_A\), so it holds
for every input. For the dual-number algebras and functionals
used above, over any nonzero commutative \(R\), set
\(b=1_B\) and \(x=x_1\otimes x_2\).
Ordinary evaluation is \(1_R\), whereas the product tensor
block is \(2_R\); the difference is \(1_R\ne0\).
This also covers characteristic two, where those two values
are \(1_R\) and \(0_R\).
Equations~(10)--(13), together with the other three blocks
in~(6), give the exact interpretation of the repeated brackets
on physical page~180. All maps and inverses here are those of
the established pushout pairing; the elementary defect
calculation identifies exactly what would change on keeping
ordinary evaluation in its tensor block.

\sourcecredit{Grothendieck writes the two pushout presentations,
the tensor transposition and the three remaining blocks on
physical page~180, and the adjoint diagram on page~190.
The earlier dossier preserves the need to check every block
\citep{PriorTensorAdjointBlocksC7}.
The complete descent, perfection and inverse transpose maps
are reused from Theorem~\ref{bp:thm-paired-pushouts}.
The generator identifications, four-test organization,
explicit defects and bounded original-image comparisons here
are by GPT-6 Astra (OpenAI), ChatGPT Pro mode.}
~~~~

**Evidence**

~~~~text
\subsection{Adjoint operators and the ordinary evaluation}
\label{psi:case-adjoint-blocks}

Physical pages~180 and~190 state the transposition relation
for the conjugations and their tensor sums. The exact identity
on one factor is
\[
 \langle\sigma_i^A(a),x\rangle
   =\operatorname{Tr}_i(a)\psi_i(x)-x(a)
   =\langle a,\sigma_i^E(x)\rangle.                           \tag{9}
\]
Evaluation on pure tensors then gives
\[
 \langle\sigma_A b,x\rangle=\langle b,\sigma_E x\rangle,
 \qquad
 \langle N_A b,x\rangle=\langle b,N_E x\rangle.                \tag{10}
\]
Finite local dual bases identify \(F\) with \(B^\vee\):
\(x_1\otimes x_2\) acts by
\(a_1\otimes a_2\mapsto x_1(a_1)x_2(a_2)\).
For local bases \(a_{i,r}\) and their duals \(x_{i,r}\),
the inverse sends a functional \(h\) to
\(\sum_{r,s}h(a_{1,r}\otimes a_{2,s})x_{1,r}\otimes x_{2,s}\).
Evaluation on the basis tensors proves both inverse identities.
These maps agree on overlaps because they are inverse to
the intrinsic evaluation map. Hence~(10) means precisely
\(\sigma_E=\sigma_A^\vee\) and \(N_E=N_A^\vee\), globally
and after arbitrary base change.

At the product level, let
\[
 \begin{split}
 \iota:P\longrightarrow B,&\quad [b,r]\longmapsto N_Ab+r1_B,\\
 \iota_E:Q\longrightarrow F,&\quad [x,l]\longmapsto N_Ex+l,\\
 q_E:F\longrightarrow Q,&\quad x\longmapsto[x,0].
 \end{split}
\]
These are the maps of Theorem~\ref{bp:thm-paired-pushouts}.
Under its proved perfect pairings, their transpose equations
are the actual identities
\[
 \begin{split}
 \langle\iota(p),x\rangle&=K(p,q_E(x)),\\
 \langle b,\iota_E(y)\rangle&=K(q(b),y).
 \end{split}                                                   \tag{11}
\]
Substitution of~(6) proves each equation, with its scalar
and line terms. Thus the product maps in the paired diagram
on page~190 agree with these transposes through~(5).
The complete inverse duality maps remain the two inverse
formulas already cited.

\paragraph{The exact change in the tensor block.}\leavevmode\phantomsection
\label{psi:proof-adjoint-blocks}
The pairing induced on tensor generators is
\[
 K(q(b),q_E(x))=\langle N_Ab,x\rangle
                       =\langle b,N_Ex\rangle.                \tag{12}
\]
Its relation to ordinary evaluation is measured by
\[
 K(q(b),q_E(x))-\langle b,x\rangle
                      =\langle\sigma_Ab,x\rangle.            \tag{13}
\]
This follows by expanding \(N_A=I+\sigma_A\), so it holds
for every input. For the dual-number algebras and functionals
used above, over any nonzero commutative \(R\), set
\(b=1_B\) and \(x=x_1\otimes x_2\).
Ordinary evaluation is \(1_R\), whereas the product tensor
block is \(2_R\); the difference is \(1_R\ne0\).
This also covers characteristic two, where those two values
are \(1_R\) and \(0_R\).
Equations~(10)--(13), together with the other three blocks
in~(6), give the exact interpretation of the repeated brackets
on physical page~180. All maps and inverses here are those of
the established pushout pairing; the elementary defect
calculation identifies exactly what would change on keeping
ordinary evaluation in its tensor block.

\sourcecredit{Grothendieck writes the two pushout presentations,
the tensor transposition and the three remaining blocks on
physical page~180, and the adjoint diagram on page~190.
The earlier dossier preserves the need to check every block
\citep{PriorTensorAdjointBlocksC7}.
The complete descent, perfection and inverse transpose maps
are reused from Theorem~\ref{bp:thm-paired-pushouts}.
The generator identifications, four-test organization,
explicit defects and bounded original-image comparisons here
are by GPT-6 Astra (OpenAI), ChatGPT Pro mode.}
~~~~

**Scope**

~~~~text
What still holds: The adjoint-block comparison supplies both tensor dual-basis maps and identifies the existing return maps by their actual transpose equations. Its exact difference from ordinary evaluation is \(\langle\sigma_A b,x\rangle\), taking value \(1_R\) on the unit witness. The full pairing theorem is reused.
~~~~

**Attribution**  
Original images176,178,180,190 and supplied index assessment read before author proof; complete earlier130--132 and131 pairing proof reused. No inherited root84\_checks.md opened. Check events recorded: independent re-proof; targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL200

## T4-IV-SF-C84-ORIGINAL201

**Documented** · exact proof or source comparison

Physical182/184/188

*Version*  
Complete193-page primary PDF; historical assessments26November2026

**Reading or claim**

~~~~text
\subsubsection*{The integral pairing behind the later coordinate pages}
\label{ppc:sf-perfect-pairing}
We read the complete original images of cote~84 physical
pages~182,184,188 and their full supplied French transcriptions
\citep{Grothendieck84PairingCoordinatesC7}.
The half-trace on physical page~182 is cancelled, and its
following equality remains unfinished. The equality near
the top of physical page~188 is likewise unfinished.
Those incomplete lines do not furnish a completed source
formula to quote.
The complete formula printed on
p.~\pageref{ppc:case-perfect-pairing} is the already proved
integral pairing of Theorem~\ref{bp:thm-paired-pushouts}.
The identities on the two generating modules and their
relation submodules induce the displayed identity maps
between the two quotient presentations. Its two inverse
duality maps therefore retain their original proof.

The later triangular and identity matrices are related by
the exact inverse changes
\[
 \widehat w=w-t_1t_2e,\qquad w=\widehat w+t_1t_2e .
\]
The two formulas for a dual functional follow by evaluating
on the displayed bases. This verifies the completed
coordinate assertion without attributing the completed
proof to either unfinished manuscript line.
The scalar cross-block variable on physical page~184 is
the same bounded reading already recorded with the
earlier pairing proof; no additional discovery is claimed
\citep{IV201EarlierDossier}.

% READER-PARAGRAPH: errata
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The integral pairing behind the later coordinate pages}
\label{ppc:sf-perfect-pairing}
We read the complete original images of cote~84 physical
pages~182,184,188 and their full supplied French transcriptions
\citep{Grothendieck84PairingCoordinatesC7}.
The half-trace on physical page~182 is cancelled, and its
following equality remains unfinished. The equality near
the top of physical page~188 is likewise unfinished.
Those incomplete lines do not furnish a completed source
formula to quote.
The complete formula printed on
p.~\pageref{ppc:case-perfect-pairing} is the already proved
integral pairing of Theorem~\ref{bp:thm-paired-pushouts}.
The identities on the two generating modules and their
relation submodules induce the displayed identity maps
between the two quotient presentations. Its two inverse
duality maps therefore retain their original proof.

The later triangular and identity matrices are related by
the exact inverse changes
\[
 \widehat w=w-t_1t_2e,\qquad w=\widehat w+t_1t_2e .
\]
The two formulas for a dual functional follow by evaluating
on the displayed bases. This verifies the completed
coordinate assertion without attributing the completed
proof to either unfinished manuscript line.
The scalar cross-block variable on physical page~184 is
the same bounded reading already recorded with the
earlier pairing proof; no additional discovery is claimed
\citep{IV201EarlierDossier}.

% READER-PARAGRAPH: errata

\subsection{The identity pairing matrix and its inverse basis change}
\label{ppc:case-perfect-pairing}

We retain the exact notation
\[
 A_i=R[u_i]/(u_i^2-t_i u_i+n_i),\qquad
 E_i=A_i^\vee,\qquad L_i=(A_i/R1_i)^\vee.
\]
Write \(p_i,v_i\) for the basis of \(E_i\) dual to \(1,u_i\).
In the pushout modules of Theorem~\ref{bp:thm-paired-pushouts},
put
\[
 \begin{gathered}
 e=[0,1]\in P,\qquad w=q(u_1\otimes u_2)\in P,\\
 z=q_E(p_1\otimes p_2)\in Q,\qquad
 \ell=j_L(v_1\otimes v_2)\in Q.
 \end{gathered}
\]
That theorem gives the perfect pairing matrix, with rows
\((e,w)\) and columns \((z,\ell)\),
\[
 \begin{pmatrix}1&0\\t_1t_2&1\end{pmatrix}.                     \tag{1}
\]
The two inverse basis transformations
\[
 \widehat w=w-t_1t_2e,\qquad w=\widehat w+t_1t_2e               \tag{2}
\]
fix \(e\). Substituting~(2) into~(1) gives
\[
 \begin{array}{c|cc}
       &z&\ell\\ \hline
 e&1&0\\
 \widehat w&0&1
 \end{array}.                                                  \tag{3}
\]
Both changes have determinant one, with their displayed
inverse over \(R\).
For \(f\in Q^\vee\) and \(g\in P^\vee\), the inverse
duality maps in these coordinates are therefore
\[
 f\longmapsto f(z)e+f(\ell)\widehat w,\qquad
 g\longmapsto g(e)z+g(\widehat w)\ell.                          \tag{4}
\]
Evaluation on the two bases verifies both composites.
After replacing \(\widehat w\) by its expression in~(2),
these become exactly the inverse formulas of
Theorem~\ref{bp:thm-paired-pushouts}.
Thus the identity matrix and the triangular matrix~(1)
are related by the actual maps~(2), with no scalar inverted.

The pairing itself is
\[
\begin{split}
 \langle[b,r],[x,l]\rangle
    =\langle\mathcal N b,x\rangle
       +\langle\beta(b),l\rangle+r\psi(x),
\end{split}                                                     \tag{5}
\]
where \(B=A_1\otimes A_2\), \(F=E_1\otimes E_2\),
\(\mathcal N=I+\sigma_1\otimes\sigma_2\),
\(\beta:B\to(A_1/R1)\otimes(A_2/R1)\), and
\(\psi=\psi_1\otimes\psi_2\).
The constructions on the later manuscript pages use the same
modules \(B,F\), boundaries \(C,D\), and relation submodules:
the identification on each of them is the identity.
Its induced maps on \(P\) and \(Q\) send a class to that
same class; they are their own inverse identifications.
Consequently the two relation-annihilation checks in the
proof of Theorem~\ref{bp:thm-paired-pushouts} apply to
precisely the two quotient presentations here.
Formula~(5) and the maps~(2)--(4) give the full integral
pairing sought on pages~182,184,188.
The cancelled half-trace and unfinished equality on those
pages are recorded in the source comparison, rather than
used as a proof of~(5).
~~~~

**Evidence**

~~~~text
\subsection{The identity pairing matrix and its inverse basis change}
\label{ppc:case-perfect-pairing}

We retain the exact notation
\[
 A_i=R[u_i]/(u_i^2-t_i u_i+n_i),\qquad
 E_i=A_i^\vee,\qquad L_i=(A_i/R1_i)^\vee.
\]
Write \(p_i,v_i\) for the basis of \(E_i\) dual to \(1,u_i\).
In the pushout modules of Theorem~\ref{bp:thm-paired-pushouts},
put
\[
 \begin{gathered}
 e=[0,1]\in P,\qquad w=q(u_1\otimes u_2)\in P,\\
 z=q_E(p_1\otimes p_2)\in Q,\qquad
 \ell=j_L(v_1\otimes v_2)\in Q.
 \end{gathered}
\]
That theorem gives the perfect pairing matrix, with rows
\((e,w)\) and columns \((z,\ell)\),
\[
 \begin{pmatrix}1&0\\t_1t_2&1\end{pmatrix}.                     \tag{1}
\]
The two inverse basis transformations
\[
 \widehat w=w-t_1t_2e,\qquad w=\widehat w+t_1t_2e               \tag{2}
\]
fix \(e\). Substituting~(2) into~(1) gives
\[
 \begin{array}{c|cc}
       &z&\ell\\ \hline
 e&1&0\\
 \widehat w&0&1
 \end{array}.                                                  \tag{3}
\]
Both changes have determinant one, with their displayed
inverse over \(R\).
For \(f\in Q^\vee\) and \(g\in P^\vee\), the inverse
duality maps in these coordinates are therefore
\[
 f\longmapsto f(z)e+f(\ell)\widehat w,\qquad
 g\longmapsto g(e)z+g(\widehat w)\ell.                          \tag{4}
\]
Evaluation on the two bases verifies both composites.
After replacing \(\widehat w\) by its expression in~(2),
these become exactly the inverse formulas of
Theorem~\ref{bp:thm-paired-pushouts}.
Thus the identity matrix and the triangular matrix~(1)
are related by the actual maps~(2), with no scalar inverted.

The pairing itself is
\[
\begin{split}
 \langle[b,r],[x,l]\rangle
    =\langle\mathcal N b,x\rangle
       +\langle\beta(b),l\rangle+r\psi(x),
\end{split}                                                     \tag{5}
\]
where \(B=A_1\otimes A_2\), \(F=E_1\otimes E_2\),
\(\mathcal N=I+\sigma_1\otimes\sigma_2\),
\(\beta:B\to(A_1/R1)\otimes(A_2/R1)\), and
\(\psi=\psi_1\otimes\psi_2\).
The constructions on the later manuscript pages use the same
modules \(B,F\), boundaries \(C,D\), and relation submodules:
the identification on each of them is the identity.
Its induced maps on \(P\) and \(Q\) send a class to that
same class; they are their own inverse identifications.
Consequently the two relation-annihilation checks in the
proof of Theorem~\ref{bp:thm-paired-pushouts} apply to
precisely the two quotient presentations here.
Formula~(5) and the maps~(2)--(4) give the full integral
pairing sought on pages~182,184,188.
The cancelled half-trace and unfinished equality on those
pages are recorded in the source comparison, rather than
used as a proof of~(5).
~~~~

**Scope**

~~~~text
What still holds: The same pushout presentations are identified by their identity maps. The inverse basis changes \(\widehat w=w-t_1t_2e\) and \(w=\widehat w+t_1t_2e\) give the identity pairing matrix and the explicit inverse duality formulas. The complete pairing and proof are reused.
~~~~

**Attribution**  
Individual view clocks were not separately retained. Cancelled half-trace and unfinished equality on 182; unfinished top pairing on 188; the repeated mixed tensor factor confirmed on enlarged 186; repeated e\_1 tensor e\_1 confirmed on enlarged 190. Check events recorded: independent re-proof; targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL201

## T4-IV-SF-C84-ORIGINAL202

**Documented** · exact proof or source comparison

Physical186

*Version*  
Complete193-page primary PDF; historical assessments26November2026

**Reading or claim**

~~~~text
\subsubsection*{Both zero traces and the second mixed tensor factor}
\label{ppc:sf-return-table}
The complete original image of physical page~186, its
transcription, and an enlarged view of its lower formulas
were read \citep{Grothendieck84PairingCoordinatesC7}.
The complete return table is the one on
p.~\pageref{ppc:case-return-table}.
The reduced four-entry table is recovered exactly by
\(t_1=t_2=0\). Projection onto the unit coefficient proves
that these two equations are also necessary.
The example \(t_1=1,t_2=0\) over \(\mathbb Z\) has
\(t_1t_2=0\) and a nonzero second table entry.
It fixes the scope of the compressed product-zero wording
in the earlier dossier, whose detailed statement retains
both zero coefficients \citep{IV202EarlierDossier}.

The earlier typed lift expansion on the manuscript page
has the correctly indexed second term. The later
compressed tensor line repeats the first factor:
\[
 b_1\otimes h_2+h_2\otimes b_1+2h_1\otimes h_2 .
\]
Here the notation \(h_i\) corresponds to the manuscript's
lift increments. The symmetry
\(L_2\otimes L_1\to L_1\otimes L_2\) sends its second
summand to another \(b_1\otimes h_2\), with inverse
given by the reverse factor interchange.
The actual bilinear expansion gives
\[
 b_1\otimes h_2+h_1\otimes b_2+2h_1\otimes h_2 .
\]
The integral values
\[
 t_1=0,\quad t_2=-1,\quad x_i=p_i,\quad
 h_1=v_1,\quad h_2=0
\]
make the corrected expression \(v_1\otimes v_2\) and
the repeated-factor expression zero. This proves the
precise failure after applying the stated symmetry map.
The subsequent scalar line has both coefficients
\(b_1h_2+b_2h_1\); that retained line agrees with the
corrected tensor expression in the chosen bases.

% READER-PARAGRAPH: errata
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{Both zero traces and the second mixed tensor factor}
\label{ppc:sf-return-table}
The complete original image of physical page~186, its
transcription, and an enlarged view of its lower formulas
were read \citep{Grothendieck84PairingCoordinatesC7}.
The complete return table is the one on
p.~\pageref{ppc:case-return-table}.
The reduced four-entry table is recovered exactly by
\(t_1=t_2=0\). Projection onto the unit coefficient proves
that these two equations are also necessary.
The example \(t_1=1,t_2=0\) over \(\mathbb Z\) has
\(t_1t_2=0\) and a nonzero second table entry.
It fixes the scope of the compressed product-zero wording
in the earlier dossier, whose detailed statement retains
both zero coefficients \citep{IV202EarlierDossier}.

The earlier typed lift expansion on the manuscript page
has the correctly indexed second term. The later
compressed tensor line repeats the first factor:
\[
 b_1\otimes h_2+h_2\otimes b_1+2h_1\otimes h_2 .
\]
Here the notation \(h_i\) corresponds to the manuscript's
lift increments. The symmetry
\(L_2\otimes L_1\to L_1\otimes L_2\) sends its second
summand to another \(b_1\otimes h_2\), with inverse
given by the reverse factor interchange.
The actual bilinear expansion gives
\[
 b_1\otimes h_2+h_1\otimes b_2+2h_1\otimes h_2 .
\]
The integral values
\[
 t_1=0,\quad t_2=-1,\quad x_i=p_i,\quad
 h_1=v_1,\quad h_2=0
\]
make the corrected expression \(v_1\otimes v_2\) and
the repeated-factor expression zero. This proves the
precise failure after applying the stated symmetry map.
The subsequent scalar line has both coefficients
\(b_1h_2+b_2h_1\); that retained line agrees with the
corrected tensor expression in the chosen bases.

% READER-PARAGRAPH: errata

\subsection{The complete return table and the change of lifts}
\label{ppc:case-return-table}

In the basis \(1,u_1,u_2,u_1u_2\) of \(B\), direct
application of \(\sigma_i(u_i)=t_i-u_i\) gives
\[
\begin{array}{c|l}
 b&\mathcal N(b)\\ \hline
 1&2\\
 u_1&t_1\\
 u_2&t_2\\
 u_1u_2&2u_1u_2-t_2u_1-t_1u_2+t_1t_2 .
\end{array}                                                     \tag{6}
\]
For example the last row is the expansion of
\(u_1u_2+(t_1-u_1)(t_2-u_2)\).
The map \(\iota:P\to B\) and its factorization
\(\iota q=\mathcal N\) are exactly those of
Theorem~\ref{bp:thm-tensor-norm}; thus~(6) computes that
specified return map on every tensor basis vector.

The reduced table \((2,0,0,2u_1u_2)\) holds exactly when
\(t_1=t_2=0\). Sufficiency follows by substitution in~(6).
For necessity, its second and third rows assert
\(t_1\cdot1=t_2\cdot1=0\) in the free module \(B\);
the coefficient projection onto \(1\) gives
\(t_1=t_2=0\) in \(R\).
The single equation \(t_1t_2=0\) does not give that table.
Over \(\mathbb Z\), take
\[
 A_1=\mathbb Z[u_1]/(u_1^2-u_1),\qquad
 A_2=\mathbb Z[u_2]/(u_2^2).
\]
Here \(t_1=1,t_2=0\), so their product is zero,
whereas the second row in~(6) is the nonzero basis vector \(1\).
This also fixes the precise interpretation of the earlier
dossier's compressed zero-coefficient phrase.

On the dual tensor module \(F\), let
\[
 T_i=2p_i+t_i v_i,\qquad
 \sigma_i^E(x)=\psi_i(x)T_i-x,\qquad
 \pi_i(x)=2x-\psi_i(x)T_i,
\]
where the value of \(\pi_i\) lies in the included \(L_i\).
The actual transpose return operator is
\(\mathcal N_E=I+\sigma_1^E\otimes\sigma_2^E\).
Its complete table is
\[
\begin{array}{c|l}
 x&\mathcal N_E(x)\\ \hline
 p_1p_2&2p_1p_2+t_1v_1p_2+t_2p_1v_2+t_1t_2v_1v_2\\
 v_1p_2&-t_2v_1v_2\\
 p_1v_2&-t_1v_1v_2\\
 v_1v_2&2v_1v_2 .
\end{array}                                                     \tag{7}
\]
Juxtaposition in~(7) means the tensor product of its two
displayed factors. To verify the first row, use
\(\sigma_i^E(p_i)=p_i+t_i v_i\); for the other rows,
use \(\sigma_i^E(v_i)=-v_i\).
These substitutions prove every component.
The return map on the dual pushout is
\[
 \iota_E:Q\to F,\qquad [x,l]\longmapsto\mathcal N_E x+l.        \tag{8}
\]
Its two boundary restrictions and transpose relation are
the already proved ones in
Theorem~\ref{bp:thm-paired-pushouts}.

For arbitrary \(x_i\in E_i\) and \(h_i\in L_i\), the full
change of lifts is
\[
\begin{split}
 &\mathcal N_E\bigl((x_1+h_1)\otimes(x_2+h_2)\bigr)
       -\mathcal N_E(x_1\otimes x_2)\\
 &\qquad=\pi_1(x_1)\otimes h_2
          +h_1\otimes\pi_2(x_2)+2h_1\otimes h_2 .
\end{split}                                                     \tag{9}
\]
Indeed bilinearity first gives the three mixed terms.
On \(x_1\otimes h_2\), the operator has value
\[
 x_1\otimes h_2
       -(\psi_1(x_1)T_1-x_1)\otimes h_2
       =\pi_1(x_1)\otimes h_2 .
\]
The other mixed term is computed by interchanging the
two explicitly named factors. On \(h_1\otimes h_2\),
both involutions act by their negatives, so the value is
\(2h_1\otimes h_2\). This proves~(9) integrally.
Writing \(b_i=\pi_i(x_i)\), the two mixed summands are
\(b_1\otimes h_2\) and \(h_1\otimes b_2\).
The symmetry isomorphism
\[
 L_2\otimes L_1\longrightarrow L_1\otimes L_2,\qquad
 h_2\otimes b_1\longmapsto b_1\otimes h_2
\]
has inverse interchanging the factors again.
It sends the repeated-factor expression in the compressed
manuscript line to a second copy of the first mixed term.
It does not supply the second term of~(9).
For an explicit test, take \(t_1=0,t_2=-1\),
\(x_i=p_i\), \(h_1=v_1,h_2=0\) over \(\mathbb Z\).
Then \(b_1=0,b_2=v_2\).
The right side of~(9) is the nonzero basis vector
\(v_1\otimes v_2\); the repeated-factor expression,
even after the displayed symmetry map, is zero.
~~~~

**Evidence**

~~~~text
\subsection{The complete return table and the change of lifts}
\label{ppc:case-return-table}

In the basis \(1,u_1,u_2,u_1u_2\) of \(B\), direct
application of \(\sigma_i(u_i)=t_i-u_i\) gives
\[
\begin{array}{c|l}
 b&\mathcal N(b)\\ \hline
 1&2\\
 u_1&t_1\\
 u_2&t_2\\
 u_1u_2&2u_1u_2-t_2u_1-t_1u_2+t_1t_2 .
\end{array}                                                     \tag{6}
\]
For example the last row is the expansion of
\(u_1u_2+(t_1-u_1)(t_2-u_2)\).
The map \(\iota:P\to B\) and its factorization
\(\iota q=\mathcal N\) are exactly those of
Theorem~\ref{bp:thm-tensor-norm}; thus~(6) computes that
specified return map on every tensor basis vector.

The reduced table \((2,0,0,2u_1u_2)\) holds exactly when
\(t_1=t_2=0\). Sufficiency follows by substitution in~(6).
For necessity, its second and third rows assert
\(t_1\cdot1=t_2\cdot1=0\) in the free module \(B\);
the coefficient projection onto \(1\) gives
\(t_1=t_2=0\) in \(R\).
The single equation \(t_1t_2=0\) does not give that table.
Over \(\mathbb Z\), take
\[
 A_1=\mathbb Z[u_1]/(u_1^2-u_1),\qquad
 A_2=\mathbb Z[u_2]/(u_2^2).
\]
Here \(t_1=1,t_2=0\), so their product is zero,
whereas the second row in~(6) is the nonzero basis vector \(1\).
This also fixes the precise interpretation of the earlier
dossier's compressed zero-coefficient phrase.

On the dual tensor module \(F\), let
\[
 T_i=2p_i+t_i v_i,\qquad
 \sigma_i^E(x)=\psi_i(x)T_i-x,\qquad
 \pi_i(x)=2x-\psi_i(x)T_i,
\]
where the value of \(\pi_i\) lies in the included \(L_i\).
The actual transpose return operator is
\(\mathcal N_E=I+\sigma_1^E\otimes\sigma_2^E\).
Its complete table is
\[
\begin{array}{c|l}
 x&\mathcal N_E(x)\\ \hline
 p_1p_2&2p_1p_2+t_1v_1p_2+t_2p_1v_2+t_1t_2v_1v_2\\
 v_1p_2&-t_2v_1v_2\\
 p_1v_2&-t_1v_1v_2\\
 v_1v_2&2v_1v_2 .
\end{array}                                                     \tag{7}
\]
Juxtaposition in~(7) means the tensor product of its two
displayed factors. To verify the first row, use
\(\sigma_i^E(p_i)=p_i+t_i v_i\); for the other rows,
use \(\sigma_i^E(v_i)=-v_i\).
These substitutions prove every component.
The return map on the dual pushout is
\[
 \iota_E:Q\to F,\qquad [x,l]\longmapsto\mathcal N_E x+l.        \tag{8}
\]
Its two boundary restrictions and transpose relation are
the already proved ones in
Theorem~\ref{bp:thm-paired-pushouts}.

For arbitrary \(x_i\in E_i\) and \(h_i\in L_i\), the full
change of lifts is
\[
\begin{split}
 &\mathcal N_E\bigl((x_1+h_1)\otimes(x_2+h_2)\bigr)
       -\mathcal N_E(x_1\otimes x_2)\\
 &\qquad=\pi_1(x_1)\otimes h_2
          +h_1\otimes\pi_2(x_2)+2h_1\otimes h_2 .
\end{split}                                                     \tag{9}
\]
Indeed bilinearity first gives the three mixed terms.
On \(x_1\otimes h_2\), the operator has value
\[
 x_1\otimes h_2
       -(\psi_1(x_1)T_1-x_1)\otimes h_2
       =\pi_1(x_1)\otimes h_2 .
\]
The other mixed term is computed by interchanging the
two explicitly named factors. On \(h_1\otimes h_2\),
both involutions act by their negatives, so the value is
\(2h_1\otimes h_2\). This proves~(9) integrally.
Writing \(b_i=\pi_i(x_i)\), the two mixed summands are
\(b_1\otimes h_2\) and \(h_1\otimes b_2\).
The symmetry isomorphism
\[
 L_2\otimes L_1\longrightarrow L_1\otimes L_2,\qquad
 h_2\otimes b_1\longmapsto b_1\otimes h_2
\]
has inverse interchanging the factors again.
It sends the repeated-factor expression in the compressed
manuscript line to a second copy of the first mixed term.
It does not supply the second term of~(9).
For an explicit test, take \(t_1=0,t_2=-1\),
\(x_i=p_i\), \(h_1=v_1,h_2=0\) over \(\mathbb Z\).
Then \(b_1=0,b_2=v_2\).
The right side of~(9) is the nonzero basis vector
\(v_1\otimes v_2\); the repeated-factor expression,
even after the displayed symmetry map, is zero.
~~~~

**Scope**

~~~~text
What still holds: Both four-entry return tables and the full lift-change expansion are proved. The reduced table is equivalent to \(t_1=t_2=0\), with the coefficient projections and the integral product-zero counterexample. The repeated second mixed tensor factor fails under the exact symmetry map, as the printed integral witness proves. The detailed two-zero-coefficient source statement is retained.
~~~~

**Attribution**  
Individual view clocks were not separately retained. Cancelled half-trace and unfinished equality on 182; unfinished top pairing on 188; the repeated mixed tensor factor confirmed on enlarged 186; repeated e\_1 tensor e\_1 confirmed on enlarged 190. Check events recorded: independent re-proof; targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL202

## T4-IV-SF-C84-ORIGINAL203

**Documented** · exact proof or source comparison

Physical188

*Version*  
Complete193-page primary PDF; historical assessments26November2026

**Reading or claim**

~~~~text
\subsubsection*{The paired dual description and the forgetting kernel}
\label{ppc:sf-paired-dual}
Physical page~188 gives the dual description with a linear
form and a retained scalar, subject to the two trace
restrictions \citep{Grothendieck84PairingCoordinatesC7}.
The compressed one-variable arguments are interpreted by
the actual embeddings
\[
 a_1\longmapsto a_1\otimes1,\qquad
 a_2\longmapsto1\otimes a_2 .
\]
Both restrictions agree on the shared scalar line,
where the two traces take the value \(2\lambda\).
The literal paired source assertion is credited to
Grothendieck \citep{IV203EarlierDossier}.

The chapter proves the two inverse maps
\[
 h\longmapsto(hq,h(e)),\qquad
 (f,\lambda)\longmapsto([b,r]\mapsto f(b)+\lambda r)
\]
using the precise relation \((c,-\tau c)\).
It also computes the additional forgetting map:
its kernel is the annihilator of the image ideal of
\(\tau\), which on a free chart is
\(\operatorname{Ann}_R(2,t_1,t_2)\).
Evaluation at \(e\) is the inverse of the displayed kernel
inclusion. The example over \(\mathbb Z/4\mathbb Z\)
and the quotient-to-image maps are proved in the chapter.
These additional calculations are current work based on
the source's paired description; they are not credited
as new human-source assertions.

% READER-PARAGRAPH: errata
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The paired dual description and the forgetting kernel}
\label{ppc:sf-paired-dual}
Physical page~188 gives the dual description with a linear
form and a retained scalar, subject to the two trace
restrictions \citep{Grothendieck84PairingCoordinatesC7}.
The compressed one-variable arguments are interpreted by
the actual embeddings
\[
 a_1\longmapsto a_1\otimes1,\qquad
 a_2\longmapsto1\otimes a_2 .
\]
Both restrictions agree on the shared scalar line,
where the two traces take the value \(2\lambda\).
The literal paired source assertion is credited to
Grothendieck \citep{IV203EarlierDossier}.

The chapter proves the two inverse maps
\[
 h\longmapsto(hq,h(e)),\qquad
 (f,\lambda)\longmapsto([b,r]\mapsto f(b)+\lambda r)
\]
using the precise relation \((c,-\tau c)\).
It also computes the additional forgetting map:
its kernel is the annihilator of the image ideal of
\(\tau\), which on a free chart is
\(\operatorname{Ann}_R(2,t_1,t_2)\).
Evaluation at \(e\) is the inverse of the displayed kernel
inclusion. The example over \(\mathbb Z/4\mathbb Z\)
and the quotient-to-image maps are proved in the chapter.
These additional calculations are current work based on
the source's paired description; they are not credited
as new human-source assertions.

% READER-PARAGRAPH: errata

\subsection{The paired dual of the quotient and its exact forgetting map}
\label{ppc:case-paired-dual}

The universal property in
Theorem~\ref{bp:thm-tensor-norm} gives inverse maps
\[
\begin{split}
 P^\vee&\longleftrightarrow
 \{(f,\lambda)\in B^\vee\oplus R:f|_C=\lambda\tau\},\\
 h&\longmapsto(hq,h(e)),\\
 (f,\lambda)&\longmapsto\bigl([b,r]\mapsto f(b)+\lambda r\bigr).
\end{split}                                                     \tag{10}
\]
The inverse formula kills the exact relation
\((c,-\tau c)\) because \(f(c)-\lambda\tau(c)=0\).
Taking its two restrictions recovers \(f,\lambda\);
conversely the two restrictions of \(h\) reconstruct it
on the generating images of \(B\) and \(R\).
This verifies both inverse composites on the full domain.

A linear form on \(B=A_1\otimes A_2\) is the same as
an \(R\)-bilinear form on \(A_1\times A_2\): the maps
are \(f\mapsto((a,b)\mapsto f(a\otimes b))\) and its
unique balanced linear extension.
They are inverse because elementary tensors generate \(B\).
Under these maps the restriction in~(10) is exactly
\[
 f(a_1\otimes1)=\lambda T_1(a_1),\qquad
 f(1\otimes a_2)=\lambda T_2(a_2).                              \tag{11}
\]
Both formulas agree on \(R(1\otimes1)\), where the trace
is multiplication by \(2\).
The compressed one-variable notation on physical page~188
means precisely these two embeddings.

The map forgetting the scalar is
\[
 \rho:P^\vee\longrightarrow B^\vee,\qquad h\longmapsto hq .
\]
On a free chart the image of \(\tau\) is
\(I=(2,t_1,t_2)\), since \(1,u_1,u_2\) form a basis of \(C\).
Formula~(10) therefore gives its exact kernel:
\[
 \ker\rho
   =\{(0,\lambda):\lambda I=0\}
   \simeq\operatorname{Ann}_R(I).                              \tag{12}
\]
The map from the last module sends \(\lambda\) to
\([b,r]\mapsto\lambda r\), and its inverse evaluates at \(e\).
These formulas prove both the asserted kernel and its
identification without a scalar cancellation.
The induced map
\[
 P^\vee/\ker\rho\longrightarrow\operatorname{im}\rho
\]
sends a class to its underlying \(f\); its inverse takes
the class of any \((f,\lambda)\) satisfying~(11).
Two such scalars differ by the exact annihilator in~(12),
proving that this inverse is well defined.

For example, over \(R=\mathbb Z/4\mathbb Z\), take
\(A_i=R[u_i]/(u_i^2)\).
Then \(t_1=t_2=0\), \(I=(2)\), and \(\lambda=2\)
is a nonzero annihilator. The functional specified by
\[
 h(e)=2,\qquad h(w)=0
\]
is nonzero, while its composite with \(q\) is zero:
the four tensor basis values are \(4,0,0,0\).
This directly verifies the loss of the retained scalar
under the particular forgetting map.
The modules \(P\) and \(P^\vee\) themselves remain free of
rank two, as their explicit bases prove.
For general finite locally free inputs the sheaf version
uses the image ideal of \(\tau\); the local descriptions
agree because that image is intrinsic.
~~~~

**Evidence**

~~~~text
\subsection{The paired dual of the quotient and its exact forgetting map}
\label{ppc:case-paired-dual}

The universal property in
Theorem~\ref{bp:thm-tensor-norm} gives inverse maps
\[
\begin{split}
 P^\vee&\longleftrightarrow
 \{(f,\lambda)\in B^\vee\oplus R:f|_C=\lambda\tau\},\\
 h&\longmapsto(hq,h(e)),\\
 (f,\lambda)&\longmapsto\bigl([b,r]\mapsto f(b)+\lambda r\bigr).
\end{split}                                                     \tag{10}
\]
The inverse formula kills the exact relation
\((c,-\tau c)\) because \(f(c)-\lambda\tau(c)=0\).
Taking its two restrictions recovers \(f,\lambda\);
conversely the two restrictions of \(h\) reconstruct it
on the generating images of \(B\) and \(R\).
This verifies both inverse composites on the full domain.

A linear form on \(B=A_1\otimes A_2\) is the same as
an \(R\)-bilinear form on \(A_1\times A_2\): the maps
are \(f\mapsto((a,b)\mapsto f(a\otimes b))\) and its
unique balanced linear extension.
They are inverse because elementary tensors generate \(B\).
Under these maps the restriction in~(10) is exactly
\[
 f(a_1\otimes1)=\lambda T_1(a_1),\qquad
 f(1\otimes a_2)=\lambda T_2(a_2).                              \tag{11}
\]
Both formulas agree on \(R(1\otimes1)\), where the trace
is multiplication by \(2\).
The compressed one-variable notation on physical page~188
means precisely these two embeddings.

The map forgetting the scalar is
\[
 \rho:P^\vee\longrightarrow B^\vee,\qquad h\longmapsto hq .
\]
On a free chart the image of \(\tau\) is
\(I=(2,t_1,t_2)\), since \(1,u_1,u_2\) form a basis of \(C\).
Formula~(10) therefore gives its exact kernel:
\[
 \ker\rho
   =\{(0,\lambda):\lambda I=0\}
   \simeq\operatorname{Ann}_R(I).                              \tag{12}
\]
The map from the last module sends \(\lambda\) to
\([b,r]\mapsto\lambda r\), and its inverse evaluates at \(e\).
These formulas prove both the asserted kernel and its
identification without a scalar cancellation.
The induced map
\[
 P^\vee/\ker\rho\longrightarrow\operatorname{im}\rho
\]
sends a class to its underlying \(f\); its inverse takes
the class of any \((f,\lambda)\) satisfying~(11).
Two such scalars differ by the exact annihilator in~(12),
proving that this inverse is well defined.

For example, over \(R=\mathbb Z/4\mathbb Z\), take
\(A_i=R[u_i]/(u_i^2)\).
Then \(t_1=t_2=0\), \(I=(2)\), and \(\lambda=2\)
is a nonzero annihilator. The functional specified by
\[
 h(e)=2,\qquad h(w)=0
\]
is nonzero, while its composite with \(q\) is zero:
the four tensor basis values are \(4,0,0,0\).
This directly verifies the loss of the retained scalar
under the particular forgetting map.
The modules \(P\) and \(P^\vee\) themselves remain free of
rank two, as their explicit bases prove.
For general finite locally free inputs the sheaf version
uses the image ideal of \(\tau\); the local descriptions
agree because that image is intrinsic.
~~~~

**Scope**

~~~~text
What still holds: Grothendieck\'s literal paired \((f,\lambda)\) description and two trace restrictions are credited. The current proof gives both inverse restriction maps, the exact forgetting kernel \(\operatorname{Ann}_R(2,t_1,t_2)\), the quotient-to-image inverse, and the \(\mathbb Z/4\) witness. Those additional calculations retain current authorship.
~~~~

**Attribution**  
Individual view clocks were not separately retained. Cancelled half-trace and unfinished equality on 182; unfinished top pairing on 188; the repeated mixed tensor factor confirmed on enlarged 186; repeated e\_1 tensor e\_1 confirmed on enlarged 190. Check events recorded: independent re-proof; targeted proof check; used and rechecked in this run. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL203

## T4-IV-SF-C84-ORIGINAL206

**Documented** · exact proof or source comparison

Physical189; printed typescript497

*Version*  
Complete193-page primary PDF; historical assessments26November2026

**Reading or claim**

~~~~text
\subsubsection*{Grothendieck: the six binary signs in the reused typescript}
\label{bwf:sf-six-symbols}
Physical page 189 of cote 84 is a typescript leaf printed
as page 497, with manuscript/archive page 188.
Its footnote explicitly gives \(2^6\) combinations of six
yin/yang signs and includes the two constant extreme words
\citep{Grothendieck84FinalFragmentsC7}.
These finite data are the source statement of
Lemma~\ref{bwf:lem-six-symbols}.
The position numbering, binary encoding, floor-coordinate
inverse and subset comparison in the reader are explicitly
specified mathematical maps.  The source page imposes no
position ordering used by that proof.

The complete original image was actually viewed by
20:41:45 UTC on 13 December 2026; no separate clock was
captured for that image.  A local French transcription of
physical page 189 was not present among the supplied
\texttt{his\_french/84} files, so no reading of such a file
is claimed.  The exact supplied index record was read.
The earlier dossier \citep{IV206EarlierDossier} records
item SA02-383, claims-record lines 47950--47998,
assessment 26 November 2026, check R84-60 and argument
84P09, with shared program paths.  Those programs were not
rerun.  Historical author, model and mode are not supplied.
Its listed Roby, Wood and Voight references are retained
as dossier metadata; no new reading of those works is
claimed for this finite enumeration.

The author proof was fixed at 20:44:10 UTC.
A separate worker, using only the finite statement packet
and before opening the current or inherited proof or primary
source, fixed its derivation at 20:42:31 UTC.
The full comparison passed at 20:44:15 UTC without amendment.
Both current workers are GPT-6 Astra (OpenAI), ChatGPT Pro mode.
The finite source count is credited to Grothendieck; the
complete explicit bijections and their current proofs
are credited to the named current model.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{Grothendieck: the six binary signs in the reused typescript}
\label{bwf:sf-six-symbols}
Physical page 189 of cote 84 is a typescript leaf printed
as page 497, with manuscript/archive page 188.
Its footnote explicitly gives \(2^6\) combinations of six
yin/yang signs and includes the two constant extreme words
\citep{Grothendieck84FinalFragmentsC7}.
These finite data are the source statement of
Lemma~\ref{bwf:lem-six-symbols}.
The position numbering, binary encoding, floor-coordinate
inverse and subset comparison in the reader are explicitly
specified mathematical maps.  The source page imposes no
position ordering used by that proof.

The complete original image was actually viewed by
20:41:45 UTC on 13 December 2026; no separate clock was
captured for that image.  A local French transcription of
physical page 189 was not present among the supplied
\texttt{his\_french/84} files, so no reading of such a file
is claimed.  The exact supplied index record was read.
The earlier dossier \citep{IV206EarlierDossier} records
item SA02-383, claims-record lines 47950--47998,
assessment 26 November 2026, check R84-60 and argument
84P09, with shared program paths.  Those programs were not
rerun.  Historical author, model and mode are not supplied.
Its listed Roby, Wood and Voight references are retained
as dossier metadata; no new reading of those works is
claimed for this finite enumeration.

The author proof was fixed at 20:44:10 UTC.
A separate worker, using only the finite statement packet
and before opening the current or inherited proof or primary
source, fixed its derivation at 20:42:31 UTC.
The full comparison passed at 20:44:15 UTC without amendment.
Both current workers are GPT-6 Astra (OpenAI), ChatGPT Pro mode.
The finite source count is credited to Grothendieck; the
complete explicit bijections and their current proofs
are credited to the named current model.

\subsection{Six ordered positions with two symbols}

The footnote on physical page 189 of cote 84, a reused typescript
leaf bearing printed page 497, counts the sequences of six
yin/yang signs and includes the two constant sequences
\citep{Grothendieck84FinalFragmentsC7}.
For the finite statement we use two formal symbols and explicitly
number their positions.  This numbering is a convention for the
following bijections.

\begin{lemma}[The exact six-symbol enumeration]
\label{bwf:lem-six-symbols}
Let \(S=\{\mathsf{yin},\mathsf{yang}\}\) be a two-element set,
let \(W=S^{\{1,\ldots,6\}}\), and put
\(\epsilon(\mathsf{yin})=0\),
\(\epsilon(\mathsf{yang})=1\).  The map
\[
 c:W\longrightarrow\{0,\ldots,63\},\qquad
 c(w)=\sum_{j=1}^{6}\epsilon(w_j)2^{j-1}
 \tag{5}
\]
is a bijection.  Its inverse has the coordinates
\[
 \epsilon(w_j(n))
   =\left\lfloor\frac{n}{2^{j-1}}\right\rfloor
       -2\left\lfloor\frac{n}{2^j}\right\rfloor .
 \tag{6}
\]
In particular \(W\) has exactly \(64\) elements; the constant
yin and yang words have values \(0\) and \(63\).
The maps
\[
 \begin{split}
 W&\longleftrightarrow\mathcal P(\{1,\ldots,6\}),\\
 w&\longmapsto\{j:w_j=\mathsf{yang}\},\\
 J&\longmapsto
   \bigl(\mathsf{yang}\text{ at }j\in J,\
         \mathsf{yin}\text{ at }j\notin J\bigr)
 \end{split}
 \tag{7}
\]
are inverse.  Exchanging the two symbols, complementing the
subset, and the map \(n\mapsto63-n\) correspond under (5)--(7);
each of the three operations is an involution.
\end{lemma}

\begin{proof}\leavevmode\phantomsection
\label{bwf:proof-six-symbols}
The sum in (5) lies between \(0\) and
\(1+2+4+8+16+32=63\).
For any nonnegative integer \(n\) and \(1\leq j\leq6\), division
by \(2^j\) gives \(n=2^j q+r\), \(0\leq r<2^j\).
Consequently the expression in (6) is
\(\lfloor r/2^{j-1}\rfloor\), which is either \(0\) or \(1\).
This proves that (6) specifies one of the two symbols at every
position.

Put \(d_j(n)\) equal to the right-hand side of (6).
The weighted sum telescopes:
\[
 \begin{split}
 \sum_{j=1}^{6}2^{j-1}d_j(n)
 &=\sum_{j=1}^{6}
   \left(
     2^{j-1}\left\lfloor\frac{n}{2^{j-1}}\right\rfloor
      -2^j\left\lfloor\frac{n}{2^j}\right\rfloor
   \right)\\
 &=n-64\left\lfloor\frac n{64}\right\rfloor=n
       \qquad(0\leq n\leq63).
 \end{split}
 \tag{8}
\]
This proves \(c(w(n))=n\).
Conversely fix a word \(w\), set \(a_j=\epsilon(w_j)\), and
fix a position \(j\).  Its encoded integer has the form
\[
 c(w)=L+2^{j-1}a_j+2^j H,\qquad
 L=\sum_{i<j}a_i2^{i-1},\qquad 0\leq L<2^{j-1},
 \tag{9}
\]
where \(H\) is an integer.  Thus
\(\lfloor c(w)/2^{j-1}\rfloor=a_j+2H\) and
\(\lfloor c(w)/2^j\rfloor=H\).
Formula (6) returns \(a_j\) for every \(j\), so
\(w(c(w))=w\).  Both inverse identities are proved.
The target has the \(64\) consecutive integers from \(0\)
through \(63\), and the all-zero and all-one coordinates give
the stated constant words.

For (7), the set recovered from its membership word is exactly
the original \(J\); the membership word recovered from a given
word has the same symbol in every position.
Exchanging symbols replaces every \(a_j\) by \(1-a_j\).
It therefore complements the subset in (7), and its encoded
integer is
\[
       \sum_{j=1}^{6}(1-a_j)2^{j-1}=63-c(w).
 \tag{10}
\]
Exchanging twice fixes every symbol; taking the set complement
twice fixes every subset; and \(63-(63-n)=n\).
These verify both the asserted correspondences and all inverse
operations.
\end{proof}

The source supplies the finite count.  The explicit enumeration,
coordinate inverses and comparison (7) are written here by
GPT-6 Astra (OpenAI), ChatGPT Pro mode.
The surrounding historical prose is retained at its source
location; the maps in (5)--(10) concern the stated finite sets.
The precise source scope and earlier dossier record are on
p.~\pageref{bwf:sf-six-symbols}.
~~~~

**Evidence**

~~~~text
\subsection{Six ordered positions with two symbols}

The footnote on physical page 189 of cote 84, a reused typescript
leaf bearing printed page 497, counts the sequences of six
yin/yang signs and includes the two constant sequences
\citep{Grothendieck84FinalFragmentsC7}.
For the finite statement we use two formal symbols and explicitly
number their positions.  This numbering is a convention for the
following bijections.

\begin{lemma}[The exact six-symbol enumeration]
\label{bwf:lem-six-symbols}
Let \(S=\{\mathsf{yin},\mathsf{yang}\}\) be a two-element set,
let \(W=S^{\{1,\ldots,6\}}\), and put
\(\epsilon(\mathsf{yin})=0\),
\(\epsilon(\mathsf{yang})=1\).  The map
\[
 c:W\longrightarrow\{0,\ldots,63\},\qquad
 c(w)=\sum_{j=1}^{6}\epsilon(w_j)2^{j-1}
 \tag{5}
\]
is a bijection.  Its inverse has the coordinates
\[
 \epsilon(w_j(n))
   =\left\lfloor\frac{n}{2^{j-1}}\right\rfloor
       -2\left\lfloor\frac{n}{2^j}\right\rfloor .
 \tag{6}
\]
In particular \(W\) has exactly \(64\) elements; the constant
yin and yang words have values \(0\) and \(63\).
The maps
\[
 \begin{split}
 W&\longleftrightarrow\mathcal P(\{1,\ldots,6\}),\\
 w&\longmapsto\{j:w_j=\mathsf{yang}\},\\
 J&\longmapsto
   \bigl(\mathsf{yang}\text{ at }j\in J,\
         \mathsf{yin}\text{ at }j\notin J\bigr)
 \end{split}
 \tag{7}
\]
are inverse.  Exchanging the two symbols, complementing the
subset, and the map \(n\mapsto63-n\) correspond under (5)--(7);
each of the three operations is an involution.
\end{lemma}

\begin{proof}\leavevmode\phantomsection
\label{bwf:proof-six-symbols}
The sum in (5) lies between \(0\) and
\(1+2+4+8+16+32=63\).
For any nonnegative integer \(n\) and \(1\leq j\leq6\), division
by \(2^j\) gives \(n=2^j q+r\), \(0\leq r<2^j\).
Consequently the expression in (6) is
\(\lfloor r/2^{j-1}\rfloor\), which is either \(0\) or \(1\).
This proves that (6) specifies one of the two symbols at every
position.

Put \(d_j(n)\) equal to the right-hand side of (6).
The weighted sum telescopes:
\[
 \begin{split}
 \sum_{j=1}^{6}2^{j-1}d_j(n)
 &=\sum_{j=1}^{6}
   \left(
     2^{j-1}\left\lfloor\frac{n}{2^{j-1}}\right\rfloor
      -2^j\left\lfloor\frac{n}{2^j}\right\rfloor
   \right)\\
 &=n-64\left\lfloor\frac n{64}\right\rfloor=n
       \qquad(0\leq n\leq63).
 \end{split}
 \tag{8}
\]
This proves \(c(w(n))=n\).
Conversely fix a word \(w\), set \(a_j=\epsilon(w_j)\), and
fix a position \(j\).  Its encoded integer has the form
\[
 c(w)=L+2^{j-1}a_j+2^j H,\qquad
 L=\sum_{i<j}a_i2^{i-1},\qquad 0\leq L<2^{j-1},
 \tag{9}
\]
where \(H\) is an integer.  Thus
\(\lfloor c(w)/2^{j-1}\rfloor=a_j+2H\) and
\(\lfloor c(w)/2^j\rfloor=H\).
Formula (6) returns \(a_j\) for every \(j\), so
\(w(c(w))=w\).  Both inverse identities are proved.
The target has the \(64\) consecutive integers from \(0\)
through \(63\), and the all-zero and all-one coordinates give
the stated constant words.

For (7), the set recovered from its membership word is exactly
the original \(J\); the membership word recovered from a given
word has the same symbol in every position.
Exchanging symbols replaces every \(a_j\) by \(1-a_j\).
It therefore complements the subset in (7), and its encoded
integer is
\[
       \sum_{j=1}^{6}(1-a_j)2^{j-1}=63-c(w).
 \tag{10}
\]
Exchanging twice fixes every symbol; taking the set complement
twice fixes every subset; and \(63-(63-n)=n\).
These verify both the asserted correspondences and all inverse
operations.
\end{proof}

The source supplies the finite count.  The explicit enumeration,
coordinate inverses and comparison (7) are written here by
GPT-6 Astra (OpenAI), ChatGPT Pro mode.
The surrounding historical prose is retained at its source
location; the maps in (5)--(10) concern the stated finite sets.
The precise source scope and earlier dossier record are on
p.~\pageref{bwf:sf-six-symbols}.
~~~~

**Scope**

~~~~text
What still holds: The six-symbol lemma proves both inverse binary-coordinate formulas, the exact count \(64\), the constant words, the inverse subset correspondence and the three corresponding involutions. The complete explicit-map lemma is a current compound refinement of the read finite source count.
~~~~

**Attribution**  
Supplied full146/150/192 transcriptions read; no local189 transcription was available or claimed read. Actual146/150/192 images had been viewed for earlier entries and were reread.189 was freshly viewed for206. Check events recorded: independent re-proof; targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL206

## T4-IV-SF-C84-ORIGINAL220

**Documented** · retained source assertion with precise maps and bounded literal flags

Physical19

*Version*  
Complete193-page primary PDF; historical assessment26November2026

**Reading or claim**

~~~~text
% READER-PARAGRAPH: errata
\subsubsection*{Grothendieck: the polar determinant and its value line}
\label{cwm:sf-discriminant-line}
Physical page~19 of cote~84, manuscript/archive folio~18, first
boxes the endomorphism discriminant as minus the quadratic-form
symbol, and immediately emphasizes the minus sign.  It then
defines that quadratic-form symbol by the exterior square of the
polarization map \citep{Grothendieck84CyclicModulesC7}.
With that construction, the symbol is \(D_Q\) in
Proposition~\ref{cwm:prop-discriminant-line}; its boxed minus sign
is exactly (22) there.  The coefficient convention
\(\beta^2-4\alpha\gamma\) is related to it by the proved line
map \(-1\).  Neither convention changes under reversing the
wedge order, since both coefficients enter quadratically.

The full page was actually viewed within the 21:12:12 UTC bound,
and its determinant-line displays were viewed in an enlarged
original crop by 21:16:38 UTC.  The preliminary target displays
\(L^{\otimes2}\) without the dual mark.  In the subsequent
exterior-square calculation, the image of \(\det E=L\) lies in
\(\det(E^\vee)\otimes(\Delta')^2\), and the final first factor
is visibly \(L^{\vee\otimes2}\).  Value-line letters are
successively overwritten, a surviving \(M\) remains inside
\(\operatorname{Hom}(E,M)\), and the final second factor resembles
\(L'\); the grouped expression identifies the intended squared
value-line twist.  These literal letter uncertainties are retained.
The current reader denotes the value line consistently by \(J\)
and proves the actual maps and inverses into
\(J^{\otimes2}\otimes L^{\vee\otimes2}\), without inferring an
extra trivialization from the overwritten glyphs.

The earlier record \citep{IV220EarlierDossier} names item
D17-6042, claims-record lines 48629--48677, transcript locations
19:13,25,31--37, check R84-04 and argument R84-04;84P02.
Its assessment is 26 November 2026 and its core determinant
calculation is recorded as proved on the source page.
Historical author/model/mode are not supplied; listed shared
programs were not rerun.  Roby, Wood and Voight references were
not newly read for this block.  Grothendieck is credited for the
polar-determinant construction.  The current model supplies the
complete contraction inverses, naturality, arbitrary base change,
and the resulting \((A/\mathcal O)^{\vee\otimes2}\) section.

The current author proof was fixed at 21:15:57 UTC on
13 December 2026.  A separate worker fixed its statement-only
proof of Originals 217--218 at 21:15:31 UTC, and its proof of
Originals 219--220 at 21:16:29 UTC.  That worker had read the
completed proofs of Originals 215--216 and their reported page~18
wedge-order finding, but had not opened the current or inherited
217--220 proofs or actual primary images 15--19.  The author
processed the worker's two brief cyclic-vector/fiber observations
only after the complete author file had been fixed; they did not
cause an amendment.  The full comparison passed at 21:17:01 UTC
without mathematical amendment.  Two punctuation-only edits to
the independent 217--218 file do not change its mathematical
fixation; the last, removing an extra comma, occurred at 21:17:16.
Both current actors are GPT-6 Astra (OpenAI), ChatGPT Pro mode.
The exact reused wedge and similarity maps keep their earlier
proof events; no fresh proof event is claimed for those inputs.
~~~~

**Correction or proposal**

~~~~text
% READER-PARAGRAPH: errata
\subsubsection*{Grothendieck: the polar determinant and its value line}
\label{cwm:sf-discriminant-line}
Physical page~19 of cote~84, manuscript/archive folio~18, first
boxes the endomorphism discriminant as minus the quadratic-form
symbol, and immediately emphasizes the minus sign.  It then
defines that quadratic-form symbol by the exterior square of the
polarization map \citep{Grothendieck84CyclicModulesC7}.
With that construction, the symbol is \(D_Q\) in
Proposition~\ref{cwm:prop-discriminant-line}; its boxed minus sign
is exactly (22) there.  The coefficient convention
\(\beta^2-4\alpha\gamma\) is related to it by the proved line
map \(-1\).  Neither convention changes under reversing the
wedge order, since both coefficients enter quadratically.

The full page was actually viewed within the 21:12:12 UTC bound,
and its determinant-line displays were viewed in an enlarged
original crop by 21:16:38 UTC.  The preliminary target displays
\(L^{\otimes2}\) without the dual mark.  In the subsequent
exterior-square calculation, the image of \(\det E=L\) lies in
\(\det(E^\vee)\otimes(\Delta')^2\), and the final first factor
is visibly \(L^{\vee\otimes2}\).  Value-line letters are
successively overwritten, a surviving \(M\) remains inside
\(\operatorname{Hom}(E,M)\), and the final second factor resembles
\(L'\); the grouped expression identifies the intended squared
value-line twist.  These literal letter uncertainties are retained.
The current reader denotes the value line consistently by \(J\)
and proves the actual maps and inverses into
\(J^{\otimes2}\otimes L^{\vee\otimes2}\), without inferring an
extra trivialization from the overwritten glyphs.

The earlier record \citep{IV220EarlierDossier} names item
D17-6042, claims-record lines 48629--48677, transcript locations
19:13,25,31--37, check R84-04 and argument R84-04;84P02.
Its assessment is 26 November 2026 and its core determinant
calculation is recorded as proved on the source page.
Historical author/model/mode are not supplied; listed shared
programs were not rerun.  Roby, Wood and Voight references were
not newly read for this block.  Grothendieck is credited for the
polar-determinant construction.  The current model supplies the
complete contraction inverses, naturality, arbitrary base change,
and the resulting \((A/\mathcal O)^{\vee\otimes2}\) section.

The current author proof was fixed at 21:15:57 UTC on
13 December 2026.  A separate worker fixed its statement-only
proof of Originals 217--218 at 21:15:31 UTC, and its proof of
Originals 219--220 at 21:16:29 UTC.  That worker had read the
completed proofs of Originals 215--216 and their reported page~18
wedge-order finding, but had not opened the current or inherited
217--220 proofs or actual primary images 15--19.  The author
processed the worker's two brief cyclic-vector/fiber observations
only after the complete author file had been fixed; they did not
cause an amendment.  The full comparison passed at 21:17:01 UTC
without mathematical amendment.  Two punctuation-only edits to
the independent 217--218 file do not change its mathematical
fixation; the last, removing an extra comma, occurred at 21:17:16.
Both current actors are GPT-6 Astra (OpenAI), ChatGPT Pro mode.
The exact reused wedge and similarity maps keep their earlier
proof events; no fresh proof event is claimed for those inputs.


\section{Cyclic quadratic actions and their value and discriminant lines}
\label{cwm:sec-cyclic-wedge-modules}

The homothety algebra on cote~84 physical pages~15--17 is obtained
from the scalar quotient of endomorphisms.  Its cyclic vectors, the
dual value line, and the determinant calculation on pages~18--19
are treated together here \citep{Grothendieck84CyclicModulesC7}.
We use the exact wedge quotient of
Theorem~\ref{swf:thm-wedge}, with the convention
\(F(u)(x)=x\wedge u(x)\).  The map multiplying the value line
by \(-1\), whose inverse is itself, gives the source's other wedge
order.  We retain that map in every comparison below.

Throughout, \(X\) is a locally ringed space with commutative
structure sheaf, \(E\) is locally free of rank two, and
\(L=\bigwedge^2E\).  Local generation and local freeness over an
algebra sheaf below are taken on open subsets of \(X\).
A subbundle means an included locally free module with locally free
quotient.  The empty space satisfies these local assertions
vacuously.  On a zero-ring chart all the displayed maps are the
unique maps between zero modules; the same inverse identities hold.

\subsection{The algebra generated by a scalar and an endomorphism}
\label{cwm:case-generated-algebra}

Let \(A\subset\operatorname{End}(E)\) be an
\(\mathcal O_X\)-submodule containing \(\mathcal O_X I\).
The following three descriptions have the same local meaning:
\[
\begin{gathered}
 A/\mathcal O_X I\text{ is cyclic},\qquad
 A=\mathcal O_X I+\mathcal O_X u,\\
 A\text{ is generated by two sections}.
\end{gathered}                                                 \tag{1}
\]

Write \(u=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)\),
\(t=a+d\), and \(n=ad-bc\).

\subsection{Polar determinants and discriminant sections}

Let now \(J\) be any invertible module and \(Q:E\to J\) any
quadratic form.  Its polarization gives
\[
 B_Q:E\longrightarrow E^\vee\otimes J,
 \qquad B_Q(x)(y)=Q(x+y)-Q(x)-Q(y).                              \tag{20}
\]

\begin{proposition}[The discriminant line and the two sign conventions]
\label{cwm:prop-discriminant-line}
The determinant of (20) is a canonical section
\[
 D_Q\in J^{\otimes2}\otimes L^{\vee\otimes2}.
\]
Define \(\operatorname{Disc}(Q)=-D_Q\) in the same line.
For \(Q(Xe_1+Ye_2)=(\alpha X^2+\beta XY+\gamma Y^2)j\),
\(l=e_1\wedge e_2\), the exact formulas are
\[
\begin{split}
 D_Q&=(4\alpha\gamma-\beta^2)j^{\otimes2}\otimes l^{\vee\otimes2},\\
 \operatorname{Disc}(Q)&=(\beta^2-4\alpha\gamma)
                 j^{\otimes2}\otimes l^{\vee\otimes2}.
\end{split}                                                     \tag{21}
\]
These sections are natural under isomorphisms of the source and
value line and commute with arbitrary base change.
For the determinant-valued wedge form \(q_u(x)=x\wedge u(x)\),
the evaluation identification \(L^{\otimes2}\otimes
L^{\vee\otimes2}\simeq\mathcal O_X\) gives
\[
\begin{split}
 \operatorname{Disc}(q_u)&=(\operatorname{tr}u)^2-4\det u,\\
 D_{q_u}&=-\bigl((\operatorname{tr}u)^2-4\det u\bigr).
\end{split}                                                     \tag{22}
\]
Both equations have the same values for the opposite wedge order.
For (14), its discriminant line is canonically \(D^{\vee\otimes2}\),
and in the frame \(d=\bar u\) its discriminant section is
\[
 \operatorname{Disc}(Q)=
       \bigl((\operatorname{tr}u)^2-4\det u\bigr)d^{\vee\otimes2}.
                                                               \tag{23}
\]
\end{proposition}
~~~~

**Evidence**

~~~~text
\section{Cyclic quadratic actions and their value and discriminant lines}
\label{cwm:sec-cyclic-wedge-modules}

The homothety algebra on cote~84 physical pages~15--17 is obtained
from the scalar quotient of endomorphisms.  Its cyclic vectors, the
dual value line, and the determinant calculation on pages~18--19
are treated together here \citep{Grothendieck84CyclicModulesC7}.
We use the exact wedge quotient of
Theorem~\ref{swf:thm-wedge}, with the convention
\(F(u)(x)=x\wedge u(x)\).  The map multiplying the value line
by \(-1\), whose inverse is itself, gives the source's other wedge
order.  We retain that map in every comparison below.

Throughout, \(X\) is a locally ringed space with commutative
structure sheaf, \(E\) is locally free of rank two, and
\(L=\bigwedge^2E\).  Local generation and local freeness over an
algebra sheaf below are taken on open subsets of \(X\).
A subbundle means an included locally free module with locally free
quotient.  The empty space satisfies these local assertions
vacuously.  On a zero-ring chart all the displayed maps are the
unique maps between zero modules; the same inverse identities hold.

\subsection{The algebra generated by a scalar and an endomorphism}
\label{cwm:case-generated-algebra}

Let \(A\subset\operatorname{End}(E)\) be an
\(\mathcal O_X\)-submodule containing \(\mathcal O_X I\).
The following three descriptions have the same local meaning:
\[
\begin{gathered}
 A/\mathcal O_X I\text{ is cyclic},\qquad
 A=\mathcal O_X I+\mathcal O_X u,\\
 A\text{ is generated by two sections}.
\end{gathered}                                                 \tag{1}
\]

Write \(u=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)\),
\(t=a+d\), and \(n=ad-bc\).

\subsection{Polar determinants and discriminant sections}

Let now \(J\) be any invertible module and \(Q:E\to J\) any
quadratic form.  Its polarization gives
\[
 B_Q:E\longrightarrow E^\vee\otimes J,
 \qquad B_Q(x)(y)=Q(x+y)-Q(x)-Q(y).                              \tag{20}
\]

\begin{proposition}[The discriminant line and the two sign conventions]
\label{cwm:prop-discriminant-line}
The determinant of (20) is a canonical section
\[
 D_Q\in J^{\otimes2}\otimes L^{\vee\otimes2}.
\]
Define \(\operatorname{Disc}(Q)=-D_Q\) in the same line.
For \(Q(Xe_1+Ye_2)=(\alpha X^2+\beta XY+\gamma Y^2)j\),
\(l=e_1\wedge e_2\), the exact formulas are
\[
\begin{split}
 D_Q&=(4\alpha\gamma-\beta^2)j^{\otimes2}\otimes l^{\vee\otimes2},\\
 \operatorname{Disc}(Q)&=(\beta^2-4\alpha\gamma)
                 j^{\otimes2}\otimes l^{\vee\otimes2}.
\end{split}                                                     \tag{21}
\]
These sections are natural under isomorphisms of the source and
value line and commute with arbitrary base change.
For the determinant-valued wedge form \(q_u(x)=x\wedge u(x)\),
the evaluation identification \(L^{\otimes2}\otimes
L^{\vee\otimes2}\simeq\mathcal O_X\) gives
\[
\begin{split}
 \operatorname{Disc}(q_u)&=(\operatorname{tr}u)^2-4\det u,\\
 D_{q_u}&=-\bigl((\operatorname{tr}u)^2-4\det u\bigr).
\end{split}                                                     \tag{22}
\]
Both equations have the same values for the opposite wedge order.
For (14), its discriminant line is canonically \(D^{\vee\otimes2}\),
and in the frame \(d=\bar u\) its discriminant section is
\[
 \operatorname{Disc}(Q)=
       \bigl((\operatorname{tr}u)^2-4\det u\bigr)d^{\vee\otimes2}.
                                                               \tag{23}
\]
\end{proposition}
~~~~

**Scope**  
What still holds: Polar determinant and coefficient discriminant with exact sign map; determinant-line inverses, full frame/naturality/base-change maps and D-dual-squared discriminant section.

**Attribution**  
Separate per-image clocks were not captured. No inherited proof or historical executable was opened or rerun; Check events recorded: independent re-proof; targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL220

## T4-IV-SF-C84-ORIGINAL212

**Documented** · exact proof and source comparison

Physical2

*Version*  
Complete193-page primary PDF; historical assessment26November2026

**Reading or claim**

~~~~text
\subsubsection*{The degree pullback and the normalization factor}
\label{pm:sf-degree}
On physical page~2, folio~1, the degree display writes a product
with \(\mathbb Z\) under the product sign and
\(\mathbb Z/2\) as the other displayed factor. The supplied
transcription reads it as \(R\times_{\mathbb Z}\mathbb Z/2\).
The displayed parity map has target \(\mathbb Z/2\); the typed
degree construction is therefore specified by the actual pairs
and universal maps in \eqref{pm:eq-degree-pullback}
\citep{Grothendieck84ParityInterfacesC7,PriorDegreeNormalizationC7}.
Both factors map to \(\mathbb Z/2\), and the integer-degree and
nonnegative-degree objects are related by the two inverse
localization maps proved in Theorem~\ref{pm:thm-degree}.

The source writes the even and odd weight formulas, a homomorphism
with degree, and coefficient formulas for a formal sum of line data.
Its subsequent characteristic-class notation does not supply an
equivalence relation on all presentations of quadratic bundles.
We prove the functions on the explicitly defined graded monoid
and on finite lists, with their actual relationship
\(w=\mathfrak A\zeta^{\lfloor n/2\rfloor}\).
The localization criterion proves exactly when negative powers
have values in the original monoid. The global line isomorphism
given by multiplication by \(1/2\) identifies \(\zeta\) with the
unit when \(2\) is invertible. Over \(\mathbb Z/16\), the two
displayed lists instead have equal weights and distinct parity
values; the proof checks the square action of every line unit.

The lower margin of this leaf contains further crossed-out and
unfinished normalization notes. No reading of those additional
marks is needed for the proved degree formulas, and we assign
them no completed invariant theorem. The typed pullback repair,
localization with both inverses, and exact finite-list comparison
are by GPT-6 Astra (OpenAI), ChatGPT Pro mode, retaining the
manuscript's credited parity construction.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The degree pullback and the normalization factor}
\label{pm:sf-degree}
On physical page~2, folio~1, the degree display writes a product
with \(\mathbb Z\) under the product sign and
\(\mathbb Z/2\) as the other displayed factor. The supplied
transcription reads it as \(R\times_{\mathbb Z}\mathbb Z/2\).
The displayed parity map has target \(\mathbb Z/2\); the typed
degree construction is therefore specified by the actual pairs
and universal maps in \eqref{pm:eq-degree-pullback}
\citep{Grothendieck84ParityInterfacesC7,PriorDegreeNormalizationC7}.
Both factors map to \(\mathbb Z/2\), and the integer-degree and
nonnegative-degree objects are related by the two inverse
localization maps proved in Theorem~\ref{pm:thm-degree}.

The source writes the even and odd weight formulas, a homomorphism
with degree, and coefficient formulas for a formal sum of line data.
Its subsequent characteristic-class notation does not supply an
equivalence relation on all presentations of quadratic bundles.
We prove the functions on the explicitly defined graded monoid
and on finite lists, with their actual relationship
\(w=\mathfrak A\zeta^{\lfloor n/2\rfloor}\).
The localization criterion proves exactly when negative powers
have values in the original monoid. The global line isomorphism
given by multiplication by \(1/2\) identifies \(\zeta\) with the
unit when \(2\) is invertible. Over \(\mathbb Z/16\), the two
displayed lists instead have equal weights and distinct parity
values; the proof checks the square action of every line unit.

The lower margin of this leaf contains further crossed-out and
unfinished normalization notes. No reading of those additional
marks is needed for the proved degree formulas, and we assign
them no completed invariant theorem. The typed pullback repair,
localization with both inverses, and exact finite-list comparison
are by GPT-6 Astra (OpenAI), ChatGPT Pro mode, retaining the
manuscript's credited parity construction.

\begin{theorem}[The parity monoid and its line-data model]
\label{pm:thm-parity}
Let \(R_0,R_1\) be commutative unital monoids, let
\(\alpha:R_0\to R_1\) be a unital monoid homomorphism, and let
\(\beta:R_1\to R_0\) be a map of sets. On the disjoint union
\(G=R_0\amalg R_1\), assign parity zero to \(R_0\) and parity one
to \(R_1\), and define
\begin{equation}
 \begin{gathered}
 x\star y=xy,\qquad x\star u=u\star x=\alpha(x)u,
 \qquad u\star v=\beta(uv)\\
 (x,y\in R_0,\ u,v\in R_1).
 \end{gathered}
 \label{pm:eq-products}
\end{equation}
This is a commutative associative unital parity-graded monoid
precisely for the maps satisfying
\begin{equation}
 \beta(\alpha(x)u)=x\beta(u),\qquad
 \alpha\beta(u)=u\alpha\beta(1_1).
 \label{pm:eq-conditions}
\end{equation}
Writing \(\zeta=\beta(1_1)\) and \(\eta=\alpha(\zeta)\), we have
\begin{equation}
 \beta\alpha(x)=x\zeta,\qquad
 \beta(u)\beta(v)=\zeta\beta(uv).
 \label{pm:eq-twist}
\end{equation}
In particular, \(\beta\) is a unital monoid homomorphism precisely
when \(\zeta=1_0\).

There is a concrete model on every scheme \(X\). Define \(R_1\) to
be the isomorphism classes of pairs \((L,\delta)\), with \(L\)
an invertible \(\mathcal O_X\)-module and
\(\delta\in\Gamma(X,L^{\otimes2})\). Define \(R_0\) to be the
isomorphism classes of triples \((L,\delta,t)\), where in addition
\(t\in\Gamma(X,L/2L)\). Isomorphisms are line isomorphisms
carrying every named section. Tensor product defines the two monoid
laws, and the maps are
\begin{equation}
 \alpha(L,\delta,t)=(L,\delta),\qquad
 \beta(L,\delta)=(L,4\delta,0).
 \label{pm:eq-line-maps}
\end{equation}
All preceding identities hold. They also hold on the submonoid
of triples satisfying
\begin{equation}
 \delta\bmod4=\operatorname{sq}(t),\qquad
 \operatorname{sq}:L/2L\longrightarrow L^{\otimes2}/4L^{\otimes2},
 \quad s\bmod2\longmapsto s\otimes s\bmod4.
 \label{pm:eq-square-reduction}
\end{equation}
The map \(\operatorname{sq}\) is a well-defined map of sheaves of
sets, compatible with line isomorphisms and tensor multiplication.
All constructions commute with scheme pullback.
\end{theorem}

\begin{theorem}[Degree pullback, localization and weights]
\label{pm:thm-degree}
Retain the monoids and maps of Theorem~\ref{pm:thm-parity}, and let
\(\epsilon:G\to\mathbb Z/2\) be the parity map. Define
\begin{equation}
 \begin{split}
 G_{\mathbb N}&=\mathbb N\times_{\mathbb Z/2}G
 =\{(n,r):\epsilon(r)=n\bmod2\},\\
 G_{\mathbb Z}&=\mathbb Z\times_{\mathbb Z/2}G,
 \qquad (n,r)(m,s)=(n+m,r\star s).
 \end{split}
 \label{pm:eq-degree-pullback}
\end{equation}
The weight map
\begin{equation}
 w_{\mathbb N}(2k,x)=x\zeta^k,\qquad
 w_{\mathbb N}(2k+1,u)=\beta(u)\zeta^k
 \quad(k\ge0)
 \label{pm:eq-weight}
\end{equation}
is a unital monoid homomorphism to \(R_0\), as is its pairing with
the degree map into \(\mathbb N\times R_0\).
For \(a=(2,1_0)\), there is an isomorphism
\begin{equation}
 G_{\mathbb N}[a^{-1}]\longrightarrow G_{\mathbb Z},
 \qquad [(n,r),k]\longmapsto(n-2k,r).
 \label{pm:eq-localization}
\end{equation}
The map \(w_{\mathbb N}\) extends to \(G_{\mathbb Z}\to R_0\)
precisely when \(\zeta\) is a unit; then the extension is unique
and the formulas in \eqref{pm:eq-weight} hold for every integer
\(k\). There is always the unique induced map
\(G_{\mathbb Z}\to R_0[\zeta^{-1}]\).

Define the parity value
\[
 \mathfrak A(n,r)=
 \begin{cases}r,&n\text{ even},\\ \beta(r),&n\text{ odd}.
 \end{cases}
\]
Then
\begin{equation}
 w_{\mathbb N}(n,r)=\mathfrak A(n,r)\zeta^{\lfloor n/2\rfloor}.
 \label{pm:eq-normalization}
\end{equation}
The product of two parity values equals the parity value of the
product when at least one degree is even, and equals \(\zeta\)
times that value when both degrees are odd.

For odd elements \(u_1,\ldots,u_n\), let
\(r_n=u_1\star\cdots\star u_n\). For \(n\ge1\),
\begin{equation}
\begin{aligned}
 r_{2k}&=\beta\!\left(\prod_{i=1}^{2k}u_i\right)\zeta^{k-1}
       &&(k\ge1),\\
 r_{2k+1}&=\left(\prod_{i=1}^{2k+1}u_i\right)\eta^k
       &&(k\ge0),\\
 w_{\mathbb N}(n,r_n)&=
       \beta\!\left(\prod_i u_i\right)\zeta^{n-1}
       =\prod_i\beta(u_i),\\
 \mathfrak A(n,r_n)&=
       \beta\!\left(\prod_i u_i\right)
       \zeta^{\lceil n/2\rceil-1}.
\end{aligned}
 \label{pm:eq-list-values}
\end{equation}
In the line-data model these last two values are respectively
\begin{equation}
 \left(\bigotimes_iL_i,4^n\prod_i\delta_i,0\right),
 \qquad
 \left(\bigotimes_iL_i,4^{\lceil n/2\rceil}\prod_i\delta_i,0\right).
 \label{pm:eq-line-weights}
\end{equation}
For the empty list both values are the unit. In this model
\(\zeta\) is a unit precisely when \(2\) is invertible in
\(\Gamma(X,\mathcal O_X)\). All the constructions commute with
the pullback maps of Theorem~\ref{pm:thm-parity}.
\end{theorem}
~~~~

**Evidence**

~~~~text
\begin{theorem}[The parity monoid and its line-data model]
\label{pm:thm-parity}
Let \(R_0,R_1\) be commutative unital monoids, let
\(\alpha:R_0\to R_1\) be a unital monoid homomorphism, and let
\(\beta:R_1\to R_0\) be a map of sets. On the disjoint union
\(G=R_0\amalg R_1\), assign parity zero to \(R_0\) and parity one
to \(R_1\), and define
\begin{equation}
 \begin{gathered}
 x\star y=xy,\qquad x\star u=u\star x=\alpha(x)u,
 \qquad u\star v=\beta(uv)\\
 (x,y\in R_0,\ u,v\in R_1).
 \end{gathered}
 \label{pm:eq-products}
\end{equation}
This is a commutative associative unital parity-graded monoid
precisely for the maps satisfying
\begin{equation}
 \beta(\alpha(x)u)=x\beta(u),\qquad
 \alpha\beta(u)=u\alpha\beta(1_1).
 \label{pm:eq-conditions}
\end{equation}
Writing \(\zeta=\beta(1_1)\) and \(\eta=\alpha(\zeta)\), we have
\begin{equation}
 \beta\alpha(x)=x\zeta,\qquad
 \beta(u)\beta(v)=\zeta\beta(uv).
 \label{pm:eq-twist}
\end{equation}
In particular, \(\beta\) is a unital monoid homomorphism precisely
when \(\zeta=1_0\).

There is a concrete model on every scheme \(X\). Define \(R_1\) to
be the isomorphism classes of pairs \((L,\delta)\), with \(L\)
an invertible \(\mathcal O_X\)-module and
\(\delta\in\Gamma(X,L^{\otimes2})\). Define \(R_0\) to be the
isomorphism classes of triples \((L,\delta,t)\), where in addition
\(t\in\Gamma(X,L/2L)\). Isomorphisms are line isomorphisms
carrying every named section. Tensor product defines the two monoid
laws, and the maps are
\begin{equation}
 \alpha(L,\delta,t)=(L,\delta),\qquad
 \beta(L,\delta)=(L,4\delta,0).
 \label{pm:eq-line-maps}
\end{equation}
All preceding identities hold. They also hold on the submonoid
of triples satisfying
\begin{equation}
 \delta\bmod4=\operatorname{sq}(t),\qquad
 \operatorname{sq}:L/2L\longrightarrow L^{\otimes2}/4L^{\otimes2},
 \quad s\bmod2\longmapsto s\otimes s\bmod4.
 \label{pm:eq-square-reduction}
\end{equation}
The map \(\operatorname{sq}\) is a well-defined map of sheaves of
sets, compatible with line isomorphisms and tensor multiplication.
All constructions commute with scheme pullback.
\end{theorem}

\begin{theorem}[Degree pullback, localization and weights]
\label{pm:thm-degree}
Retain the monoids and maps of Theorem~\ref{pm:thm-parity}, and let
\(\epsilon:G\to\mathbb Z/2\) be the parity map. Define
\begin{equation}
 \begin{split}
 G_{\mathbb N}&=\mathbb N\times_{\mathbb Z/2}G
 =\{(n,r):\epsilon(r)=n\bmod2\},\\
 G_{\mathbb Z}&=\mathbb Z\times_{\mathbb Z/2}G,
 \qquad (n,r)(m,s)=(n+m,r\star s).
 \end{split}
 \label{pm:eq-degree-pullback}
\end{equation}
The weight map
\begin{equation}
 w_{\mathbb N}(2k,x)=x\zeta^k,\qquad
 w_{\mathbb N}(2k+1,u)=\beta(u)\zeta^k
 \quad(k\ge0)
 \label{pm:eq-weight}
\end{equation}
is a unital monoid homomorphism to \(R_0\), as is its pairing with
the degree map into \(\mathbb N\times R_0\).
For \(a=(2,1_0)\), there is an isomorphism
\begin{equation}
 G_{\mathbb N}[a^{-1}]\longrightarrow G_{\mathbb Z},
 \qquad [(n,r),k]\longmapsto(n-2k,r).
 \label{pm:eq-localization}
\end{equation}
The map \(w_{\mathbb N}\) extends to \(G_{\mathbb Z}\to R_0\)
precisely when \(\zeta\) is a unit; then the extension is unique
and the formulas in \eqref{pm:eq-weight} hold for every integer
\(k\). There is always the unique induced map
\(G_{\mathbb Z}\to R_0[\zeta^{-1}]\).

Define the parity value
\[
 \mathfrak A(n,r)=
 \begin{cases}r,&n\text{ even},\\ \beta(r),&n\text{ odd}.
 \end{cases}
\]
Then
\begin{equation}
 w_{\mathbb N}(n,r)=\mathfrak A(n,r)\zeta^{\lfloor n/2\rfloor}.
 \label{pm:eq-normalization}
\end{equation}
The product of two parity values equals the parity value of the
product when at least one degree is even, and equals \(\zeta\)
times that value when both degrees are odd.

For odd elements \(u_1,\ldots,u_n\), let
\(r_n=u_1\star\cdots\star u_n\). For \(n\ge1\),
\begin{equation}
\begin{aligned}
 r_{2k}&=\beta\!\left(\prod_{i=1}^{2k}u_i\right)\zeta^{k-1}
       &&(k\ge1),\\
 r_{2k+1}&=\left(\prod_{i=1}^{2k+1}u_i\right)\eta^k
       &&(k\ge0),\\
 w_{\mathbb N}(n,r_n)&=
       \beta\!\left(\prod_i u_i\right)\zeta^{n-1}
       =\prod_i\beta(u_i),\\
 \mathfrak A(n,r_n)&=
       \beta\!\left(\prod_i u_i\right)
       \zeta^{\lceil n/2\rceil-1}.
\end{aligned}
 \label{pm:eq-list-values}
\end{equation}
In the line-data model these last two values are respectively
\begin{equation}
 \left(\bigotimes_iL_i,4^n\prod_i\delta_i,0\right),
 \qquad
 \left(\bigotimes_iL_i,4^{\lceil n/2\rceil}\prod_i\delta_i,0\right).
 \label{pm:eq-line-weights}
\end{equation}
For the empty list both values are the unit. In this model
\(\zeta\) is a unit precisely when \(2\) is invertible in
\(\Gamma(X,\mathcal O_X)\). All the constructions commute with
the pullback maps of Theorem~\ref{pm:thm-parity}.
\end{theorem}
~~~~

**Scope**  
What still holds: The degree theorem proves the typed fiber-product maps and inverse localization, the unique weight-extension criterion, every finite-list exponent and line-unit witness, and all pullback comparisons. The reversed source display is repaired through actual universal maps; no additional invariant classification is assigned to unfinished margin notes.

**Attribution**  
Exact supplied index records and primary84 pages2--3,148,156,160 plus supplied French transcripts read before author proofs. Earlier190/191/194 complete proofs reused for209/210. Check events recorded: independent re-proof; targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL212

## T4-IV-SF-C84-ORIGINAL211

**Documented** · exact proof and source comparison

Physical2--3

*Version*  
Complete193-page primary PDF; historical assessment26November2026

**Reading or claim**

~~~~text
\subsubsection*{The opening parity monoid}
\label{pm:sf-parity}
Physical pages~2--3, folios~1--2, define the two monoids,
the maps \(\alpha,\beta\), the four parity products and the
two identities controlling associativity. Page~2 checks the
eight parity patterns, and page~3 repeats the concrete line-data
products \citep{Grothendieck84ParityInterfacesC7,PriorParityMonoidC7}.
We credit this construction and its associativity argument to
Alexander Grothendieck.

Theorem~\ref{pm:thm-parity} gives both directions of the exact
criterion and spells out the tensor, unit, reduction and inverse
maps. It defines the full line-data monoids used in its statement
and separately proves preservation of the specified square-reduction
submonoid. The source's initial tuple notation on these sheets does
not itself provide a classification of quadratic algebras or bundles;
our theorem makes no such classification claim. Its concrete maps
are the maps \((L,\delta,t)\mapsto(L,\delta)\) and
\((L,\delta)\mapsto(L,4\delta,0)\) actually written there.
The exact product defect of the latter map is
\(\beta(u)\beta(v)=\zeta\beta(uv)\); the integral example in
the proof checks every possible isomorphism of its trivial lines.
The complete inverse-map presentation, square-reduction verification
and bounded example are by GPT-6 Astra (OpenAI), ChatGPT Pro mode.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The opening parity monoid}
\label{pm:sf-parity}
Physical pages~2--3, folios~1--2, define the two monoids,
the maps \(\alpha,\beta\), the four parity products and the
two identities controlling associativity. Page~2 checks the
eight parity patterns, and page~3 repeats the concrete line-data
products \citep{Grothendieck84ParityInterfacesC7,PriorParityMonoidC7}.
We credit this construction and its associativity argument to
Alexander Grothendieck.

Theorem~\ref{pm:thm-parity} gives both directions of the exact
criterion and spells out the tensor, unit, reduction and inverse
maps. It defines the full line-data monoids used in its statement
and separately proves preservation of the specified square-reduction
submonoid. The source's initial tuple notation on these sheets does
not itself provide a classification of quadratic algebras or bundles;
our theorem makes no such classification claim. Its concrete maps
are the maps \((L,\delta,t)\mapsto(L,\delta)\) and
\((L,\delta)\mapsto(L,4\delta,0)\) actually written there.
The exact product defect of the latter map is
\(\beta(u)\beta(v)=\zeta\beta(uv)\); the integral example in
the proof checks every possible isomorphism of its trivial lines.
The complete inverse-map presentation, square-reduction verification
and bounded example are by GPT-6 Astra (OpenAI), ChatGPT Pro mode.

\section{Parity multiplication and degree normalization}
\label{pm:sec-parity}

The opening two sheets of cote~84 give a parity multiplication and
check its associativity. We first specify all its maps and then
identify the integer-degree construction and its required
localization \citep{Grothendieck84ParityInterfacesC7,
PriorParityMonoidC7,PriorDegreeNormalizationC7}.

\begin{theorem}[The parity monoid and its line-data model]
\label{pm:thm-parity}
Let \(R_0,R_1\) be commutative unital monoids, let
\(\alpha:R_0\to R_1\) be a unital monoid homomorphism, and let
\(\beta:R_1\to R_0\) be a map of sets. On the disjoint union
\(G=R_0\amalg R_1\), assign parity zero to \(R_0\) and parity one
to \(R_1\), and define
\begin{equation}
 \begin{gathered}
 x\star y=xy,\qquad x\star u=u\star x=\alpha(x)u,
 \qquad u\star v=\beta(uv)\\
 (x,y\in R_0,\ u,v\in R_1).
 \end{gathered}
 \label{pm:eq-products}
\end{equation}
This is a commutative associative unital parity-graded monoid
precisely for the maps satisfying
\begin{equation}
 \beta(\alpha(x)u)=x\beta(u),\qquad
 \alpha\beta(u)=u\alpha\beta(1_1).
 \label{pm:eq-conditions}
\end{equation}
Writing \(\zeta=\beta(1_1)\) and \(\eta=\alpha(\zeta)\), we have
\begin{equation}
 \beta\alpha(x)=x\zeta,\qquad
 \beta(u)\beta(v)=\zeta\beta(uv).
 \label{pm:eq-twist}
\end{equation}
In particular, \(\beta\) is a unital monoid homomorphism precisely
when \(\zeta=1_0\).

There is a concrete model on every scheme \(X\). Define \(R_1\) to
be the isomorphism classes of pairs \((L,\delta)\), with \(L\)
an invertible \(\mathcal O_X\)-module and
\(\delta\in\Gamma(X,L^{\otimes2})\). Define \(R_0\) to be the
isomorphism classes of triples \((L,\delta,t)\), where in addition
\(t\in\Gamma(X,L/2L)\). Isomorphisms are line isomorphisms
carrying every named section. Tensor product defines the two monoid
laws, and the maps are
\begin{equation}
 \alpha(L,\delta,t)=(L,\delta),\qquad
 \beta(L,\delta)=(L,4\delta,0).
 \label{pm:eq-line-maps}
\end{equation}
All preceding identities hold. They also hold on the submonoid
of triples satisfying
\begin{equation}
 \delta\bmod4=\operatorname{sq}(t),\qquad
 \operatorname{sq}:L/2L\longrightarrow L^{\otimes2}/4L^{\otimes2},
 \quad s\bmod2\longmapsto s\otimes s\bmod4.
 \label{pm:eq-square-reduction}
\end{equation}
The map \(\operatorname{sq}\) is a well-defined map of sheaves of
sets, compatible with line isomorphisms and tensor multiplication.
All constructions commute with scheme pullback.
\end{theorem}
~~~~

**Evidence**

~~~~text
\section{Parity multiplication and degree normalization}
\label{pm:sec-parity}

The opening two sheets of cote~84 give a parity multiplication and
check its associativity. We first specify all its maps and then
identify the integer-degree construction and its required
localization \citep{Grothendieck84ParityInterfacesC7,
PriorParityMonoidC7,PriorDegreeNormalizationC7}.

\begin{theorem}[The parity monoid and its line-data model]
\label{pm:thm-parity}
Let \(R_0,R_1\) be commutative unital monoids, let
\(\alpha:R_0\to R_1\) be a unital monoid homomorphism, and let
\(\beta:R_1\to R_0\) be a map of sets. On the disjoint union
\(G=R_0\amalg R_1\), assign parity zero to \(R_0\) and parity one
to \(R_1\), and define
\begin{equation}
 \begin{gathered}
 x\star y=xy,\qquad x\star u=u\star x=\alpha(x)u,
 \qquad u\star v=\beta(uv)\\
 (x,y\in R_0,\ u,v\in R_1).
 \end{gathered}
 \label{pm:eq-products}
\end{equation}
This is a commutative associative unital parity-graded monoid
precisely for the maps satisfying
\begin{equation}
 \beta(\alpha(x)u)=x\beta(u),\qquad
 \alpha\beta(u)=u\alpha\beta(1_1).
 \label{pm:eq-conditions}
\end{equation}
Writing \(\zeta=\beta(1_1)\) and \(\eta=\alpha(\zeta)\), we have
\begin{equation}
 \beta\alpha(x)=x\zeta,\qquad
 \beta(u)\beta(v)=\zeta\beta(uv).
 \label{pm:eq-twist}
\end{equation}
In particular, \(\beta\) is a unital monoid homomorphism precisely
when \(\zeta=1_0\).

There is a concrete model on every scheme \(X\). Define \(R_1\) to
be the isomorphism classes of pairs \((L,\delta)\), with \(L\)
an invertible \(\mathcal O_X\)-module and
\(\delta\in\Gamma(X,L^{\otimes2})\). Define \(R_0\) to be the
isomorphism classes of triples \((L,\delta,t)\), where in addition
\(t\in\Gamma(X,L/2L)\). Isomorphisms are line isomorphisms
carrying every named section. Tensor product defines the two monoid
laws, and the maps are
\begin{equation}
 \alpha(L,\delta,t)=(L,\delta),\qquad
 \beta(L,\delta)=(L,4\delta,0).
 \label{pm:eq-line-maps}
\end{equation}
All preceding identities hold. They also hold on the submonoid
of triples satisfying
\begin{equation}
 \delta\bmod4=\operatorname{sq}(t),\qquad
 \operatorname{sq}:L/2L\longrightarrow L^{\otimes2}/4L^{\otimes2},
 \quad s\bmod2\longmapsto s\otimes s\bmod4.
 \label{pm:eq-square-reduction}
\end{equation}
The map \(\operatorname{sq}\) is a well-defined map of sheaves of
sets, compatible with line isomorphisms and tensor multiplication.
All constructions commute with scheme pullback.
\end{theorem}
~~~~

**Scope**  
What still holds: The parity theorem proves both directions of the associativity criterion, all eight parity cases, the exact twisted multiplication law, and the complete line-data model with tensor/reduction inverses, square-compatible submonoid and pullback maps. The basic construction and source associativity proof remain credited to Grothendieck.

**Attribution**  
Exact supplied index records and primary84 pages2--3,148,156,160 plus supplied French transcripts read before author proofs. Earlier190/191/194 complete proofs reused for209/210. Check events recorded: independent re-proof; targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL211

## T4-IV-SF-C84-ORIGINAL221

**Documented** · retained source construction and completed explicit maps

Physical20--23

*Version*  
Complete193-page primary PDF; historical assessments26November2026

**Reading or claim**

~~~~text
\subsubsection*{The pullback algebra, its image and the zero form}
\label{cfa:sf-canonical-algebra}
We read the complete original images and supplied
French transcriptions of cote~84 physical pages~20--23,
folios~19--22 \citep{Grothendieck84CanonicalAlgebraC7}.
The source specifies the extension pulled back from
\(\operatorname{End}(E)/\mathcal O_X\), its unit and
its determinant norm. Theorem~\ref{cfa:thm-canonical-algebra}
proves that construction for every line-valued form,
including the unit-and-norm uniqueness and gluing.
For \(q=0\) the exact map to the action image is
\[
 \mathcal O_X\oplus\Lambda\longrightarrow\mathcal O_X,
 \qquad(r,\lambda)\longmapsto r,
\]
with section \(r\mapsto(r,0)\), kernel \(\Lambda\),
and square-zero multiplication on that kernel.
This retains the source's explicit example with its
actual algebra-to-image morphism.
The coefficient annihilator gives the precise action
kernel for every form.

The primitive equivalences on physical page~22 concern
universal injectivity. Formula (15) in the theorem
is a split left inverse on that locus.
For \(q=2X^2\) over \(\mathbb Z\), the action kernel
is zero and the residue action kernel is
\(\mathbb F_2U\). The natural kernel comparison is the
map \(0\to\mathbb F_2U\), whose cokernel is displayed
in the proof. Thus the statements about algebra
base change and action kernels have exact maps at
their respective scopes
\citep{IV221EarlierDossier}.

% READER-PARAGRAPH: errata
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The pullback algebra, its image and the zero form}
\label{cfa:sf-canonical-algebra}
We read the complete original images and supplied
French transcriptions of cote~84 physical pages~20--23,
folios~19--22 \citep{Grothendieck84CanonicalAlgebraC7}.
The source specifies the extension pulled back from
\(\operatorname{End}(E)/\mathcal O_X\), its unit and
its determinant norm. Theorem~\ref{cfa:thm-canonical-algebra}
proves that construction for every line-valued form,
including the unit-and-norm uniqueness and gluing.
For \(q=0\) the exact map to the action image is
\[
 \mathcal O_X\oplus\Lambda\longrightarrow\mathcal O_X,
 \qquad(r,\lambda)\longmapsto r,
\]
with section \(r\mapsto(r,0)\), kernel \(\Lambda\),
and square-zero multiplication on that kernel.
This retains the source's explicit example with its
actual algebra-to-image morphism.
The coefficient annihilator gives the precise action
kernel for every form.

The primitive equivalences on physical page~22 concern
universal injectivity. Formula (15) in the theorem
is a split left inverse on that locus.
For \(q=2X^2\) over \(\mathbb Z\), the action kernel
is zero and the residue action kernel is
\(\mathbb F_2U\). The natural kernel comparison is the
map \(0\to\mathbb F_2U\), whose cokernel is displayed
in the proof. Thus the statements about algebra
base change and action kernels have exact maps at
their respective scopes
\citep{IV221EarlierDossier}.

% READER-PARAGRAPH: errata

\section{The algebra of a binary form and its affine generator changes}
\label{cfa:sec-canonical-form-algebra}

We construct the algebra indicated on cote~84 physical
pages~20--23 and supply the general frame calculation
postponed at the beginning of physical page~24
\citep{Grothendieck84CanonicalAlgebraC7}.
We use the scalar-wedge quotient, with its proved inverse,
from Theorem~\ref{swf:thm-wedge}. All constructions in this
section are over an arbitrary scheme \(X\).

Let \(E\) be finite locally free of rank two and let \(J\)
be invertible. Put \(L=\det E\) and
\(\Lambda=J^\vee\otimes L\).
For a quadratic map \(q:E\to J\), define
\[
 \delta:\Lambda\longrightarrow\operatorname{End}(E)/\mathcal O_X,
 \qquad
 F(\delta(\lambda))(x)=\lambda(q(x)),\qquad
 F([u])(x)=x\wedge u(x).
                                                               \tag{1}
\]
Here \(\lambda\) denotes the corresponding homomorphism
\(J\to L\). Define the pullback module and its action by
\[
\begin{split}
 A_q&=\{(u,\lambda)\in\operatorname{End}(E)\oplus\Lambda:
                      [u]=\delta(\lambda)\},\\
 \rho(u,\lambda)&=u,\qquad 1=(I_E,0).
\end{split}                                                     \tag{2}
\]
The quotient coordinate in (2) gives an exact sequence
\[
 0\longrightarrow\mathcal O_X
 \xrightarrow{r\mapsto(rI_E,0)} A_q
 \xrightarrow{(u,\lambda)\mapsto\lambda}\Lambda
 \longrightarrow0.                                             \tag{3}
\]
Local lifts exist because \(\operatorname{End}(E)\to
\operatorname{End}(E)/\mathcal O_X\) is locally split.
Thus \(A_q\) is locally free of rank two and its unit
section is primitive.

\begin{theorem}[Canonical algebra, traceable action and its kernel]
\label{cfa:thm-canonical-algebra}
There is a unique quadratic algebra structure on \(A_q\)
with unit \(1\) and norm \(N=\det\rho\).
For frames \(e_1,e_2\) of \(E\) and \(j\) of \(J\), write
\[
\begin{gathered}
 q(Xe_1+Ye_2)=(\alpha X^2+\beta XY+\gamma Y^2)j,\qquad
 \ell=j^\vee\otimes(e_1\wedge e_2),\\
 C=\begin{pmatrix}0&-\gamma\\\alpha&\beta\end{pmatrix},
 \qquad U=(C,\ell).
\end{gathered}
\]
Then \(1,U\) is a basis and
\[
 A_q=\mathcal O_X[U]/(U^2-\beta U+\alpha\gamma),
 \qquad \rho(U)=C.                                               \tag{4}
\]
The map \(\rho\) is an algebra homomorphism. It carries
the norm, regular trace and conjugation to determinant,
matrix trace and matrix adjugation. In particular \(E\)
is a traceable \(A_q\)-module: its action trace equals
the trace of the regular \(A_q\)-module.

The quotient coordinate induces the isomorphism
\[
 \ker\rho\xrightarrow{\sim}\ker\delta,\qquad
 (0,\lambda)\longmapsto\lambda,                                  \tag{5}
\]
whose inverse is \(\lambda\mapsto(0,\lambda)\).
On the displayed chart,
\[
 \ker\rho=\operatorname{Ann}(\alpha,\beta,\gamma)\,U.              \tag{6}
\]
The action is universally injective exactly on the
primitive locus \((\alpha,\beta,\gamma)=\mathcal O_X\).
For the zero form, the inverse maps
\[
 (r,\lambda)\longmapsto(rI_E,\lambda),\qquad
 (u,\lambda)\longmapsto(r,\lambda)\quad(u=rI_E)
                                                               \tag{7}
\]
identify \(A_0\) with \(\mathcal O_X\oplus\Lambda\), with
\[
 (r,\lambda)(s,\mu)=(rs,r\mu+s\lambda),\qquad
 \rho(r,\lambda)=rI_E,\qquad \ker\rho=\Lambda.
                                                               \tag{8}
\]
The algebra, its action, the displayed zero-form
identification and the coordinate identities commute
with arbitrary base change. The kernel formulas describe
the kernel over each resulting base.
\end{theorem}
~~~~

**Evidence**

~~~~text
\section{The algebra of a binary form and its affine generator changes}
\label{cfa:sec-canonical-form-algebra}

We construct the algebra indicated on cote~84 physical
pages~20--23 and supply the general frame calculation
postponed at the beginning of physical page~24
\citep{Grothendieck84CanonicalAlgebraC7}.
We use the scalar-wedge quotient, with its proved inverse,
from Theorem~\ref{swf:thm-wedge}. All constructions in this
section are over an arbitrary scheme \(X\).

Let \(E\) be finite locally free of rank two and let \(J\)
be invertible. Put \(L=\det E\) and
\(\Lambda=J^\vee\otimes L\).
For a quadratic map \(q:E\to J\), define
\[
 \delta:\Lambda\longrightarrow\operatorname{End}(E)/\mathcal O_X,
 \qquad
 F(\delta(\lambda))(x)=\lambda(q(x)),\qquad
 F([u])(x)=x\wedge u(x).
                                                               \tag{1}
\]
Here \(\lambda\) denotes the corresponding homomorphism
\(J\to L\). Define the pullback module and its action by
\[
\begin{split}
 A_q&=\{(u,\lambda)\in\operatorname{End}(E)\oplus\Lambda:
                      [u]=\delta(\lambda)\},\\
 \rho(u,\lambda)&=u,\qquad 1=(I_E,0).
\end{split}                                                     \tag{2}
\]
The quotient coordinate in (2) gives an exact sequence
\[
 0\longrightarrow\mathcal O_X
 \xrightarrow{r\mapsto(rI_E,0)} A_q
 \xrightarrow{(u,\lambda)\mapsto\lambda}\Lambda
 \longrightarrow0.                                             \tag{3}
\]
Local lifts exist because \(\operatorname{End}(E)\to
\operatorname{End}(E)/\mathcal O_X\) is locally split.
Thus \(A_q\) is locally free of rank two and its unit
section is primitive.

\begin{theorem}[Canonical algebra, traceable action and its kernel]
\label{cfa:thm-canonical-algebra}
There is a unique quadratic algebra structure on \(A_q\)
with unit \(1\) and norm \(N=\det\rho\).
For frames \(e_1,e_2\) of \(E\) and \(j\) of \(J\), write
\[
\begin{gathered}
 q(Xe_1+Ye_2)=(\alpha X^2+\beta XY+\gamma Y^2)j,\qquad
 \ell=j^\vee\otimes(e_1\wedge e_2),\\
 C=\begin{pmatrix}0&-\gamma\\\alpha&\beta\end{pmatrix},
 \qquad U=(C,\ell).
\end{gathered}
\]
Then \(1,U\) is a basis and
\[
 A_q=\mathcal O_X[U]/(U^2-\beta U+\alpha\gamma),
 \qquad \rho(U)=C.                                               \tag{4}
\]
The map \(\rho\) is an algebra homomorphism. It carries
the norm, regular trace and conjugation to determinant,
matrix trace and matrix adjugation. In particular \(E\)
is a traceable \(A_q\)-module: its action trace equals
the trace of the regular \(A_q\)-module.

The quotient coordinate induces the isomorphism
\[
 \ker\rho\xrightarrow{\sim}\ker\delta,\qquad
 (0,\lambda)\longmapsto\lambda,                                  \tag{5}
\]
whose inverse is \(\lambda\mapsto(0,\lambda)\).
On the displayed chart,
\[
 \ker\rho=\operatorname{Ann}(\alpha,\beta,\gamma)\,U.              \tag{6}
\]
The action is universally injective exactly on the
primitive locus \((\alpha,\beta,\gamma)=\mathcal O_X\).
For the zero form, the inverse maps
\[
 (r,\lambda)\longmapsto(rI_E,\lambda),\qquad
 (u,\lambda)\longmapsto(r,\lambda)\quad(u=rI_E)
                                                               \tag{7}
\]
identify \(A_0\) with \(\mathcal O_X\oplus\Lambda\), with
\[
 (r,\lambda)(s,\mu)=(rs,r\mu+s\lambda),\qquad
 \rho(r,\lambda)=rI_E,\qquad \ker\rho=\Lambda.
                                                               \tag{8}
\]
The algebra, its action, the displayed zero-form
identification and the coordinate identities commute
with arbitrary base change. The kernel formulas describe
the kernel over each resulting base.
\end{theorem}
~~~~

**Scope**  
What still holds: The manuscript pullback, unit/norm and zero-form core is actually read. The full determinant/traceable action, exact kernels, primitive retraction, inverse gluing and precisely scoped base change are proved.

**Attribution**

~~~~text
Individual clocks not separately retained; truncated image calls are not credited. The supplied exponent \(\alpha\lambda^1\) and repeated lower-right \(u_{12}\) on23 retain uncertainty after enlarged original inspection. Check events recorded: independent re-proof; targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.
~~~~

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL221

## T4-IV-SF-C84-ORIGINAL222

**Documented** · retained source construction and completed explicit maps

Physical23--24

*Version*  
Complete193-page primary PDF; historical assessments26November2026

**Reading or claim**

~~~~text
\subsubsection*{The postponed frame computation and two retained glyph readings}
\label{cfa:sf-frame-change}
Physical page~23 gives the local algebra and action
matrix, and physical page~24 expressly postpones
the general frame formula
\citep{Grothendieck84CanonicalAlgebraC7}.
Theorem~\ref{cfa:thm-frame-change} supplies it:
\[
 U'=h+kU,\qquad
 k=\frac{ps-q_0r}{v},\qquad
 h=\frac{\alpha p q_0+\beta q_0r+\gamma rs}{v}.
\]
Its inverse, relation check, norm compatibility and
two-coordinate cocycle are printed in full.
These calculations complete the postponed formula
and preserve the determinant orientation.
The earlier dossier's assertion of naturality is
credited at its actual stated scope
\citep{IV222EarlierDossier}.

The supplied transcription on physical page~23 has
\(\alpha\lambda^1\) in the form display and repeats
\(u_{12}\) as a lower right matrix entry. We inspected
enlarged original views of both loci. The small
exponent and the last subscript remain too uncertain
here for a fresh literal identification; both
transcription readings retain that qualification.
Our formula is defined through the quadratic identity
\[
 q(\lambda e_1+\mu e_2)
 =\lambda^2q(e_1)+\lambda\mu B_q(e_1,e_2)+\mu^2q(e_2),
\]
and through the explicitly named entries \(p,q_0,r,s\).
In particular no identification of these uncertain
glyphs is used to establish the proved frame map.

% READER-PARAGRAPH: errata
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The postponed frame computation and two retained glyph readings}
\label{cfa:sf-frame-change}
Physical page~23 gives the local algebra and action
matrix, and physical page~24 expressly postpones
the general frame formula
\citep{Grothendieck84CanonicalAlgebraC7}.
Theorem~\ref{cfa:thm-frame-change} supplies it:
\[
 U'=h+kU,\qquad
 k=\frac{ps-q_0r}{v},\qquad
 h=\frac{\alpha p q_0+\beta q_0r+\gamma rs}{v}.
\]
Its inverse, relation check, norm compatibility and
two-coordinate cocycle are printed in full.
These calculations complete the postponed formula
and preserve the determinant orientation.
The earlier dossier's assertion of naturality is
credited at its actual stated scope
\citep{IV222EarlierDossier}.

The supplied transcription on physical page~23 has
\(\alpha\lambda^1\) in the form display and repeats
\(u_{12}\) as a lower right matrix entry. We inspected
enlarged original views of both loci. The small
exponent and the last subscript remain too uncertain
here for a fresh literal identification; both
transcription readings retain that qualification.
Our formula is defined through the quadratic identity
\[
 q(\lambda e_1+\mu e_2)
 =\lambda^2q(e_1)+\lambda\mu B_q(e_1,e_2)+\mu^2q(e_2),
\]
and through the explicitly named entries \(p,q_0,r,s\).
In particular no identification of these uncertain
glyphs is used to establish the proved frame map.

% READER-PARAGRAPH: errata

\section{The algebra of a binary form and its affine generator changes}
\label{cfa:sec-canonical-form-algebra}

We construct the algebra indicated on cote~84 physical
pages~20--23 and supply the general frame calculation
postponed at the beginning of physical page~24
\citep{Grothendieck84CanonicalAlgebraC7}.
We use the scalar-wedge quotient, with its proved inverse,
from Theorem~\ref{swf:thm-wedge}. All constructions in this
section are over an arbitrary scheme \(X\).

Let \(E\) be finite locally free of rank two and let \(J\)
be invertible. Put \(L=\det E\) and
\(\Lambda=J^\vee\otimes L\).
For a quadratic map \(q:E\to J\), define
\[
 \delta:\Lambda\longrightarrow\operatorname{End}(E)/\mathcal O_X,
 \qquad
 F(\delta(\lambda))(x)=\lambda(q(x)),\qquad
 F([u])(x)=x\wedge u(x).
                                                               \tag{1}
\]
Here \(\lambda\) denotes the corresponding homomorphism
\(J\to L\). Define the pullback module and its action by
\[
\begin{split}
 A_q&=\{(u,\lambda)\in\operatorname{End}(E)\oplus\Lambda:
                      [u]=\delta(\lambda)\},\\
 \rho(u,\lambda)&=u,\qquad 1=(I_E,0).
\end{split}                                                     \tag{2}
\]
The quotient coordinate in (2) gives an exact sequence
\[
 0\longrightarrow\mathcal O_X
 \xrightarrow{r\mapsto(rI_E,0)} A_q
 \xrightarrow{(u,\lambda)\mapsto\lambda}\Lambda
 \longrightarrow0.                                             \tag{3}
\]
Local lifts exist because \(\operatorname{End}(E)\to
\operatorname{End}(E)/\mathcal O_X\) is locally split.
Thus \(A_q\) is locally free of rank two and its unit
section is primitive.

\begin{theorem}[Canonical algebra, traceable action and its kernel]
\label{cfa:thm-canonical-algebra}
There is a unique quadratic algebra structure on \(A_q\)
with unit \(1\) and norm \(N=\det\rho\).
For frames \(e_1,e_2\) of \(E\) and \(j\) of \(J\), write
\[
\begin{gathered}
 q(Xe_1+Ye_2)=(\alpha X^2+\beta XY+\gamma Y^2)j,\qquad
 \ell=j^\vee\otimes(e_1\wedge e_2),\\
 C=\begin{pmatrix}0&-\gamma\\\alpha&\beta\end{pmatrix},
 \qquad U=(C,\ell).
\end{gathered}
\]
Then \(1,U\) is a basis and
\[
 A_q=\mathcal O_X[U]/(U^2-\beta U+\alpha\gamma),
 \qquad \rho(U)=C.                                               \tag{4}
\]
The map \(\rho\) is an algebra homomorphism. It carries
the norm, regular trace and conjugation to determinant,
matrix trace and matrix adjugation. In particular \(E\)
is a traceable \(A_q\)-module: its action trace equals
the trace of the regular \(A_q\)-module.

The quotient coordinate induces the isomorphism
\[
 \ker\rho\xrightarrow{\sim}\ker\delta,\qquad
 (0,\lambda)\longmapsto\lambda,                                  \tag{5}
\]
whose inverse is \(\lambda\mapsto(0,\lambda)\).
On the displayed chart,
\[
 \ker\rho=\operatorname{Ann}(\alpha,\beta,\gamma)\,U.              \tag{6}
\]
The action is universally injective exactly on the
primitive locus \((\alpha,\beta,\gamma)=\mathcal O_X\).
For the zero form, the inverse maps
\[
 (r,\lambda)\longmapsto(rI_E,\lambda),\qquad
 (u,\lambda)\longmapsto(r,\lambda)\quad(u=rI_E)
                                                               \tag{7}
\]
identify \(A_0\) with \(\mathcal O_X\oplus\Lambda\), with
\[
 (r,\lambda)(s,\mu)=(rs,r\mu+s\lambda),\qquad
 \rho(r,\lambda)=rI_E,\qquad \ker\rho=\Lambda.
                                                               \tag{8}
\]
The algebra, its action, the displayed zero-form
identification and the coordinate identities commute
with arbitrary base change. The kernel formulas describe
the kernel over each resulting base.
\end{theorem}

\section{The algebra of a binary form and its affine generator changes}
\label{cfa:sec-canonical-form-algebra}

We construct the algebra indicated on cote~84 physical
pages~20--23 and supply the general frame calculation
postponed at the beginning of physical page~24
\citep{Grothendieck84CanonicalAlgebraC7}.
We use the scalar-wedge quotient, with its proved inverse,
from Theorem~\ref{swf:thm-wedge}. All constructions in this
section are over an arbitrary scheme \(X\).

Let \(E\) be finite locally free of rank two and let \(J\)
be invertible. Put \(L=\det E\) and
\(\Lambda=J^\vee\otimes L\).
For a quadratic map \(q:E\to J\), define
\[
 \delta:\Lambda\longrightarrow\operatorname{End}(E)/\mathcal O_X,
 \qquad
 F(\delta(\lambda))(x)=\lambda(q(x)),\qquad
 F([u])(x)=x\wedge u(x).
                                                               \tag{1}
\]
Here \(\lambda\) denotes the corresponding homomorphism
\(J\to L\). Define the pullback module and its action by
\[
\begin{split}
 A_q&=\{(u,\lambda)\in\operatorname{End}(E)\oplus\Lambda:
                      [u]=\delta(\lambda)\},\\
 \rho(u,\lambda)&=u,\qquad 1=(I_E,0).
\end{split}                                                     \tag{2}
\]
The quotient coordinate in (2) gives an exact sequence
\[
 0\longrightarrow\mathcal O_X
 \xrightarrow{r\mapsto(rI_E,0)} A_q
 \xrightarrow{(u,\lambda)\mapsto\lambda}\Lambda
 \longrightarrow0.                                             \tag{3}
\]
Local lifts exist because \(\operatorname{End}(E)\to
\operatorname{End}(E)/\mathcal O_X\) is locally split.
Thus \(A_q\) is locally free of rank two and its unit
section is primitive.

\subsection{The frame calculation in full}

\begin{theorem}[Affine generator transition]
\label{cfa:thm-frame-change}
On a free chart change the frames by
\[
 \begin{gathered}
 (e'_1,e'_2)=(e_1,e_2)g,\qquad
 g=\begin{pmatrix}p&q_0\\r&s\end{pmatrix},\\
 D=ps-q_0r\in R^\times,\qquad j'=v j,\quad v\in R^\times .
 \end{gathered}
\]
The new form coefficients are
\[
\begin{aligned}
 \alpha'&=v^{-1}(\alpha p^2+\beta pr+\gamma r^2),\\
 \beta'&=v^{-1}(2\alpha p q_0+\beta(ps+q_0r)+2\gamma rs),\\
 \gamma'&=v^{-1}(\alpha q_0^2+\beta q_0s+\gamma s^2).
\end{aligned}                                                    \tag{16}
\]
Put
\[
 k=D/v,\qquad h=v^{-1}(\alpha p q_0+\beta q_0r+\gamma rs).
                                                               \tag{17}
\]
The exact algebra maps between the two presentations are
\[
 U'\longmapsto h+kU,\qquad
 U\longmapsto k^{-1}(U'-h).                                      \tag{18}
\]
They are inverse, preserve norms and actions, and
satisfy the frame cocycle. In particular
\[
\begin{gathered}
 gC'g^{-1}=hI+kC,\qquad \beta'=2h+k\beta,\\
 \alpha'\gamma'=h^2+hk\beta+k^2\alpha\gamma.
\end{gathered}                                                    \tag{19}
\]
They commute with arbitrary base change.
For multiplication of the form by a unit \(a\),
the corresponding algebra isomorphism and inverse are
\[
 A_{aq}\longrightarrow A_q,\quad U_{aq}\longmapsto aU_q,
 \qquad U_q\longmapsto a^{-1}U_{aq}.                            \tag{20}
\]
\end{theorem}
~~~~

**Evidence**

~~~~text
\section{The algebra of a binary form and its affine generator changes}
\label{cfa:sec-canonical-form-algebra}

We construct the algebra indicated on cote~84 physical
pages~20--23 and supply the general frame calculation
postponed at the beginning of physical page~24
\citep{Grothendieck84CanonicalAlgebraC7}.
We use the scalar-wedge quotient, with its proved inverse,
from Theorem~\ref{swf:thm-wedge}. All constructions in this
section are over an arbitrary scheme \(X\).

Let \(E\) be finite locally free of rank two and let \(J\)
be invertible. Put \(L=\det E\) and
\(\Lambda=J^\vee\otimes L\).
For a quadratic map \(q:E\to J\), define
\[
 \delta:\Lambda\longrightarrow\operatorname{End}(E)/\mathcal O_X,
 \qquad
 F(\delta(\lambda))(x)=\lambda(q(x)),\qquad
 F([u])(x)=x\wedge u(x).
                                                               \tag{1}
\]
Here \(\lambda\) denotes the corresponding homomorphism
\(J\to L\). Define the pullback module and its action by
\[
\begin{split}
 A_q&=\{(u,\lambda)\in\operatorname{End}(E)\oplus\Lambda:
                      [u]=\delta(\lambda)\},\\
 \rho(u,\lambda)&=u,\qquad 1=(I_E,0).
\end{split}                                                     \tag{2}
\]
The quotient coordinate in (2) gives an exact sequence
\[
 0\longrightarrow\mathcal O_X
 \xrightarrow{r\mapsto(rI_E,0)} A_q
 \xrightarrow{(u,\lambda)\mapsto\lambda}\Lambda
 \longrightarrow0.                                             \tag{3}
\]
Local lifts exist because \(\operatorname{End}(E)\to
\operatorname{End}(E)/\mathcal O_X\) is locally split.
Thus \(A_q\) is locally free of rank two and its unit
section is primitive.

\begin{theorem}[Canonical algebra, traceable action and its kernel]
\label{cfa:thm-canonical-algebra}
There is a unique quadratic algebra structure on \(A_q\)
with unit \(1\) and norm \(N=\det\rho\).
For frames \(e_1,e_2\) of \(E\) and \(j\) of \(J\), write
\[
\begin{gathered}
 q(Xe_1+Ye_2)=(\alpha X^2+\beta XY+\gamma Y^2)j,\qquad
 \ell=j^\vee\otimes(e_1\wedge e_2),\\
 C=\begin{pmatrix}0&-\gamma\\\alpha&\beta\end{pmatrix},
 \qquad U=(C,\ell).
\end{gathered}
\]
Then \(1,U\) is a basis and
\[
 A_q=\mathcal O_X[U]/(U^2-\beta U+\alpha\gamma),
 \qquad \rho(U)=C.                                               \tag{4}
\]
The map \(\rho\) is an algebra homomorphism. It carries
the norm, regular trace and conjugation to determinant,
matrix trace and matrix adjugation. In particular \(E\)
is a traceable \(A_q\)-module: its action trace equals
the trace of the regular \(A_q\)-module.

The quotient coordinate induces the isomorphism
\[
 \ker\rho\xrightarrow{\sim}\ker\delta,\qquad
 (0,\lambda)\longmapsto\lambda,                                  \tag{5}
\]
whose inverse is \(\lambda\mapsto(0,\lambda)\).
On the displayed chart,
\[
 \ker\rho=\operatorname{Ann}(\alpha,\beta,\gamma)\,U.              \tag{6}
\]
The action is universally injective exactly on the
primitive locus \((\alpha,\beta,\gamma)=\mathcal O_X\).
For the zero form, the inverse maps
\[
 (r,\lambda)\longmapsto(rI_E,\lambda),\qquad
 (u,\lambda)\longmapsto(r,\lambda)\quad(u=rI_E)
                                                               \tag{7}
\]
identify \(A_0\) with \(\mathcal O_X\oplus\Lambda\), with
\[
 (r,\lambda)(s,\mu)=(rs,r\mu+s\lambda),\qquad
 \rho(r,\lambda)=rI_E,\qquad \ker\rho=\Lambda.
                                                               \tag{8}
\]
The algebra, its action, the displayed zero-form
identification and the coordinate identities commute
with arbitrary base change. The kernel formulas describe
the kernel over each resulting base.
\end{theorem}

\section{The algebra of a binary form and its affine generator changes}
\label{cfa:sec-canonical-form-algebra}

We construct the algebra indicated on cote~84 physical
pages~20--23 and supply the general frame calculation
postponed at the beginning of physical page~24
\citep{Grothendieck84CanonicalAlgebraC7}.
We use the scalar-wedge quotient, with its proved inverse,
from Theorem~\ref{swf:thm-wedge}. All constructions in this
section are over an arbitrary scheme \(X\).

Let \(E\) be finite locally free of rank two and let \(J\)
be invertible. Put \(L=\det E\) and
\(\Lambda=J^\vee\otimes L\).
For a quadratic map \(q:E\to J\), define
\[
 \delta:\Lambda\longrightarrow\operatorname{End}(E)/\mathcal O_X,
 \qquad
 F(\delta(\lambda))(x)=\lambda(q(x)),\qquad
 F([u])(x)=x\wedge u(x).
                                                               \tag{1}
\]
Here \(\lambda\) denotes the corresponding homomorphism
\(J\to L\). Define the pullback module and its action by
\[
\begin{split}
 A_q&=\{(u,\lambda)\in\operatorname{End}(E)\oplus\Lambda:
                      [u]=\delta(\lambda)\},\\
 \rho(u,\lambda)&=u,\qquad 1=(I_E,0).
\end{split}                                                     \tag{2}
\]
The quotient coordinate in (2) gives an exact sequence
\[
 0\longrightarrow\mathcal O_X
 \xrightarrow{r\mapsto(rI_E,0)} A_q
 \xrightarrow{(u,\lambda)\mapsto\lambda}\Lambda
 \longrightarrow0.                                             \tag{3}
\]
Local lifts exist because \(\operatorname{End}(E)\to
\operatorname{End}(E)/\mathcal O_X\) is locally split.
Thus \(A_q\) is locally free of rank two and its unit
section is primitive.

\subsection{The frame calculation in full}

\begin{theorem}[Affine generator transition]
\label{cfa:thm-frame-change}
On a free chart change the frames by
\[
 \begin{gathered}
 (e'_1,e'_2)=(e_1,e_2)g,\qquad
 g=\begin{pmatrix}p&q_0\\r&s\end{pmatrix},\\
 D=ps-q_0r\in R^\times,\qquad j'=v j,\quad v\in R^\times .
 \end{gathered}
\]
The new form coefficients are
\[
\begin{aligned}
 \alpha'&=v^{-1}(\alpha p^2+\beta pr+\gamma r^2),\\
 \beta'&=v^{-1}(2\alpha p q_0+\beta(ps+q_0r)+2\gamma rs),\\
 \gamma'&=v^{-1}(\alpha q_0^2+\beta q_0s+\gamma s^2).
\end{aligned}                                                    \tag{16}
\]
Put
\[
 k=D/v,\qquad h=v^{-1}(\alpha p q_0+\beta q_0r+\gamma rs).
                                                               \tag{17}
\]
The exact algebra maps between the two presentations are
\[
 U'\longmapsto h+kU,\qquad
 U\longmapsto k^{-1}(U'-h).                                      \tag{18}
\]
They are inverse, preserve norms and actions, and
satisfy the frame cocycle. In particular
\[
\begin{gathered}
 gC'g^{-1}=hI+kC,\qquad \beta'=2h+k\beta,\\
 \alpha'\gamma'=h^2+hk\beta+k^2\alpha\gamma.
\end{gathered}                                                    \tag{19}
\]
They commute with arbitrary base change.
For multiplication of the form by a unit \(a\),
the corresponding algebra isomorphism and inverse are
\[
 A_{aq}\longrightarrow A_q,\quad U_{aq}\longmapsto aU_q,
 \qquad U_q\longmapsto a^{-1}U_{aq}.                            \tag{20}
\]
\end{theorem}
~~~~

**Scope**

~~~~text
What still holds: The source explicitly postpones the general frame calculation. The full \(h+kU\) formula, inverse, four matrix entries, norm/polynomial relation and two-coordinate cocycle are current completed proof with the read source naturality core credited.
~~~~

**Attribution**

~~~~text
Individual clocks not separately retained; truncated image calls are not credited. The supplied exponent \(\alpha\lambda^1\) and repeated lower-right \(u_{12}\) on23 retain uncertainty after enlarged original inspection. Check events recorded: independent re-proof; targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.
~~~~

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL222

## T4-IV-SF-C84-ORIGINAL223

**Documented** · retained source construction and completed explicit maps

Physical24--25

*Version*  
Complete193-page primary PDF; historical assessments26November2026

**Reading or claim**

~~~~text
\subsubsection*{Primitivity, the norm line and the two inverse constructions}
\label{pfe:sf-equivalence}
We read physical pages~24--25, folios~23--24, including
the inserted primitive qualification and the norm-line
formula \citep{Grothendieck84PrimitiveNormC7}.
Theorem~\ref{pfe:thm-equivalence} gives the two functors
and their actual natural inverse isomorphisms:
\[
 (E,J,q)\longmapsto(A_q,E),\qquad
 (A,M)\longmapsto
 \bigl(M,\det M\otimes(\det A)^\vee,\det(a\mapsto ax)\bigr).
\]
The cyclic-frame inverse, quotient map
\(\bar a\mapsto1\wedge a\), determinant-line contractions,
and base-line twists specify all maps in the source
recapitulation. The mathematical core is credited
both to the manuscript and to Wood's primitive
correspondence, with the supplied earlier assessment
kept separately
\citep{Wood2011GaussC7,IV223EarlierDossier}.

The comparison to Wood is the inverse pair
\[
 (\alpha,\beta,\gamma)\longleftrightarrow(\gamma,-\beta,\alpha),
 \qquad \tau\longleftrightarrow\beta-U ,
\]
using \(V=E\) and \(L_W=J\otimes(\det E)^{-2}\).
The coefficient map comes from exterior duality and
the second substitution is checked on both the
algebra relation and the action matrix. It also
identifies the affine transitions on overlaps.

% READER-PARAGRAPH: errata
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{Primitivity, the norm line and the two inverse constructions}
\label{pfe:sf-equivalence}
We read physical pages~24--25, folios~23--24, including
the inserted primitive qualification and the norm-line
formula \citep{Grothendieck84PrimitiveNormC7}.
Theorem~\ref{pfe:thm-equivalence} gives the two functors
and their actual natural inverse isomorphisms:
\[
 (E,J,q)\longmapsto(A_q,E),\qquad
 (A,M)\longmapsto
 \bigl(M,\det M\otimes(\det A)^\vee,\det(a\mapsto ax)\bigr).
\]
The cyclic-frame inverse, quotient map
\(\bar a\mapsto1\wedge a\), determinant-line contractions,
and base-line twists specify all maps in the source
recapitulation. The mathematical core is credited
both to the manuscript and to Wood's primitive
correspondence, with the supplied earlier assessment
kept separately
\citep{Wood2011GaussC7,IV223EarlierDossier}.

The comparison to Wood is the inverse pair
\[
 (\alpha,\beta,\gamma)\longleftrightarrow(\gamma,-\beta,\alpha),
 \qquad \tau\longleftrightarrow\beta-U ,
\]
using \(V=E\) and \(L_W=J\otimes(\det E)^{-2}\).
The coefficient map comes from exterior duality and
the second substitution is checked on both the
algebra relation and the action matrix. It also
identifies the affine transitions on overlaps.

% READER-PARAGRAPH: errata

\section{Primitive forms, invertible modules and norm frames}
\label{pfe:sec-primitive-form-equivalence}

We give the inverse constructions in the recapitulatory
statement on cote~84 physical pages~24--25, and then
examine the torsor assertion on physical pages~26--27
\citep{Grothendieck84PrimitiveNormC7}.
The primitive correspondence is also Theorem~1.5 of
Wood's \emph{Gauss composition over an arbitrary base};
the local construction and primitive proof are in
Sections~2 and~2.1 of the supplied text
\citep{Wood2011GaussC7}.
We specify below the determinant duality and the
generator change relating her formulas to ours.

\subsection{The two functors and their inverse identifications}

Let \(\mathcal F(X)\) be the groupoid of triples
\((E,J,q)\), where \(E\) has rank two, \(J\) is
invertible, and the values of the quadratic map
\(q:E\to J\) generate \(J\).
A morphism is a pair of isomorphisms
\((g:E\to E',j_0:J\to J')\) with \(q'g=j_0q\).
Let \(\mathcal M(X)\) have objects \((A,M)\), with
\(A\) a finite locally free quadratic algebra and
\(M\) an invertible \(A\)-module. A morphism
\((f,g):(A,M)\to(A',M')\) consists of an algebra
isomorphism \(f\) and an isomorphism \(g\) satisfying
\(g(am)=f(a)g(m)\).

\subsection{The two functors and their inverse identifications}

Let \(\mathcal F(X)\) be the groupoid of triples
\((E,J,q)\), where \(E\) has rank two, \(J\) is
invertible, and the values of the quadratic map
\(q:E\to J\) generate \(J\).
A morphism is a pair of isomorphisms
\((g:E\to E',j_0:J\to J')\) with \(q'g=j_0q\).
Let \(\mathcal M(X)\) have objects \((A,M)\), with
\(A\) a finite locally free quadratic algebra and
\(M\) an invertible \(A\)-module. A morphism
\((f,g):(A,M)\to(A',M')\) consists of an algebra
isomorphism \(f\) and an isomorphism \(g\) satisfying
\(g(am)=f(a)g(m)\).

\begin{theorem}[Primitive form and invertible-module equivalence]
\label{pfe:thm-equivalence}
The assignments
\[
\begin{aligned}
 \mathcal F(X)&\longrightarrow\mathcal M(X),
       &(E,J,q)&\longmapsto(A_q,E),\\
 \mathcal M(X)&\longrightarrow\mathcal F(X),
       &(A,M)&\longmapsto(M,J_M,q_M),\\
 J_M&=\det_{\mathcal O_X}M\otimes
                    (\det_{\mathcal O_X}A)^\vee,
       &q_M(x)&=\det(m_x),\qquad m_x(a)=ax
\end{aligned}                                                     \tag{1}
\]
are inverse equivalences through the natural
identifications proved below.
The map on pullback algebras associated to \((g,j_0)\) is
\[
 (u,\lambda)\longmapsto
 \bigl(gug^{-1},(j_0^{-\vee}\otimes\det g)\lambda\bigr).
                                                               \tag{2}
\]
The reverse map on value lines associated to \((f,g)\) is
\[
 \det g\otimes(\det f)^{-\vee}:J_M\longrightarrow J_{M'}.
                                                               \tag{3}
\]
For a local \(A\)-frame \(m\) of \(M\), the norm formula is
\[
 q_M(am)=N_A(a)n_m,\qquad n_m=\det(m_m).                          \tag{4}
\]
All these constructions and inverse identifications
commute with arbitrary base change.

For an invertible base module \(K\), the exact twist
formulas are
\[
\begin{split}
 M'&=M\otimes_{\mathcal O_X}K,\qquad
 J_{M'}\simeq J_M\otimes K^{\otimes2},\\
 q_{M'}(m\otimes k)&=q_M(m)\otimes k^{\otimes2}.
\end{split}                                                     \tag{5}
\]
The inverse twist uses \(K^\vee\) and evaluation.
Under (5) the associated algebra is identified with \(A\).
\end{theorem}
~~~~

**Evidence**

~~~~text
\section{Primitive forms, invertible modules and norm frames}
\label{pfe:sec-primitive-form-equivalence}

We give the inverse constructions in the recapitulatory
statement on cote~84 physical pages~24--25, and then
examine the torsor assertion on physical pages~26--27
\citep{Grothendieck84PrimitiveNormC7}.
The primitive correspondence is also Theorem~1.5 of
Wood's \emph{Gauss composition over an arbitrary base};
the local construction and primitive proof are in
Sections~2 and~2.1 of the supplied text
\citep{Wood2011GaussC7}.
We specify below the determinant duality and the
generator change relating her formulas to ours.

\subsection{The two functors and their inverse identifications}

Let \(\mathcal F(X)\) be the groupoid of triples
\((E,J,q)\), where \(E\) has rank two, \(J\) is
invertible, and the values of the quadratic map
\(q:E\to J\) generate \(J\).
A morphism is a pair of isomorphisms
\((g:E\to E',j_0:J\to J')\) with \(q'g=j_0q\).
Let \(\mathcal M(X)\) have objects \((A,M)\), with
\(A\) a finite locally free quadratic algebra and
\(M\) an invertible \(A\)-module. A morphism
\((f,g):(A,M)\to(A',M')\) consists of an algebra
isomorphism \(f\) and an isomorphism \(g\) satisfying
\(g(am)=f(a)g(m)\).

\subsection{The two functors and their inverse identifications}

Let \(\mathcal F(X)\) be the groupoid of triples
\((E,J,q)\), where \(E\) has rank two, \(J\) is
invertible, and the values of the quadratic map
\(q:E\to J\) generate \(J\).
A morphism is a pair of isomorphisms
\((g:E\to E',j_0:J\to J')\) with \(q'g=j_0q\).
Let \(\mathcal M(X)\) have objects \((A,M)\), with
\(A\) a finite locally free quadratic algebra and
\(M\) an invertible \(A\)-module. A morphism
\((f,g):(A,M)\to(A',M')\) consists of an algebra
isomorphism \(f\) and an isomorphism \(g\) satisfying
\(g(am)=f(a)g(m)\).

\begin{theorem}[Primitive form and invertible-module equivalence]
\label{pfe:thm-equivalence}
The assignments
\[
\begin{aligned}
 \mathcal F(X)&\longrightarrow\mathcal M(X),
       &(E,J,q)&\longmapsto(A_q,E),\\
 \mathcal M(X)&\longrightarrow\mathcal F(X),
       &(A,M)&\longmapsto(M,J_M,q_M),\\
 J_M&=\det_{\mathcal O_X}M\otimes
                    (\det_{\mathcal O_X}A)^\vee,
       &q_M(x)&=\det(m_x),\qquad m_x(a)=ax
\end{aligned}                                                     \tag{1}
\]
are inverse equivalences through the natural
identifications proved below.
The map on pullback algebras associated to \((g,j_0)\) is
\[
 (u,\lambda)\longmapsto
 \bigl(gug^{-1},(j_0^{-\vee}\otimes\det g)\lambda\bigr).
                                                               \tag{2}
\]
The reverse map on value lines associated to \((f,g)\) is
\[
 \det g\otimes(\det f)^{-\vee}:J_M\longrightarrow J_{M'}.
                                                               \tag{3}
\]
For a local \(A\)-frame \(m\) of \(M\), the norm formula is
\[
 q_M(am)=N_A(a)n_m,\qquad n_m=\det(m_m).                          \tag{4}
\]
All these constructions and inverse identifications
commute with arbitrary base change.

For an invertible base module \(K\), the exact twist
formulas are
\[
\begin{split}
 M'&=M\otimes_{\mathcal O_X}K,\qquad
 J_{M'}\simeq J_M\otimes K^{\otimes2},\\
 q_{M'}(m\otimes k)&=q_M(m)\otimes k^{\otimes2}.
\end{split}                                                     \tag{5}
\]
The inverse twist uses \(K^\vee\) and evaluation.
Under (5) the associated algebra is identified with \(A\).
\end{theorem}
~~~~

**Scope**  
What still holds: The actually read manuscript recapitulatory equivalence and Wood Theorem1.5/Section2.1 primitive correspondence are human provenance. Full functors, cyclic-frame inverse, norm line, natural inverse maps, line twist and exact Wood convention comparison are proved.

**Attribution**

~~~~text
Individual clocks not separately retained; truncated image calls are not credited. The supplied exponent \(\alpha\lambda^1\) and repeated lower-right \(u_{12}\) on23 retain uncertainty after enlarged original inspection. Check events recorded: independent re-proof; targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.
~~~~

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL223

## T4-IV-SF-C84-ORIGINAL224

**Documented** · counterexample to the literal topology parenthesis

Physical26--27

*Version*  
Complete193-page primary PDF; historical assessments26November2026

**Reading or claim**

~~~~text
\subsubsection*{The norm-one torsor and the literal topology parenthesis}
\label{pfe:sf-norm-torsor}
We read the complete images and transcriptions of
physical pages~26--27, folios~25--26
\citep{Grothendieck84PrimitiveNormC7}.
The margin on physical page~27 equates the flat and
etale torsor formulations. Theorem~\ref{pfe:thm-norm-torsor}
gives the exact comparison map from etale torsors to
fppf torsors and the explicit class outside its image.
For \(k=\mathbb F_2(t)\), the primitive form
\[
 q(x+y\epsilon)=tx^2,\qquad \epsilon^2=0
\]
has canonical algebra identified by
\(U\mapsto t\epsilon\), with inverse
\(\epsilon\mapsto t^{-1}U\).
The norm-frame equation \(x^2=t^{-1}\) has the explicit
finite free trivializing cover and the inverse
torsor maps printed in the theorem.
The valuation of \(t^{-1}\) and the separability
argument exclude a section on every nonempty
etale cover. An equivariant isomorphism from a
torsor trivialized there would transport its
section and contradict this computation.
This verifies the counterexample specified by the
earlier dossier, without assigning that AI assessment
human provenance \citep{IV224EarlierDossier}.
The full fixed-algebra torsor correspondence of the
next original entry has its own continuation.

% READER-PARAGRAPH: errata
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The norm-one torsor and the literal topology parenthesis}
\label{pfe:sf-norm-torsor}
We read the complete images and transcriptions of
physical pages~26--27, folios~25--26
\citep{Grothendieck84PrimitiveNormC7}.
The margin on physical page~27 equates the flat and
etale torsor formulations. Theorem~\ref{pfe:thm-norm-torsor}
gives the exact comparison map from etale torsors to
fppf torsors and the explicit class outside its image.
For \(k=\mathbb F_2(t)\), the primitive form
\[
 q(x+y\epsilon)=tx^2,\qquad \epsilon^2=0
\]
has canonical algebra identified by
\(U\mapsto t\epsilon\), with inverse
\(\epsilon\mapsto t^{-1}U\).
The norm-frame equation \(x^2=t^{-1}\) has the explicit
finite free trivializing cover and the inverse
torsor maps printed in the theorem.
The valuation of \(t^{-1}\) and the separability
argument exclude a section on every nonempty
etale cover. An equivariant isomorphism from a
torsor trivialized there would transport its
section and contradict this computation.
This verifies the counterexample specified by the
earlier dossier, without assigning that AI assessment
human provenance \citep{IV224EarlierDossier}.
The full fixed-algebra torsor correspondence of the
next original entry has its own continuation.

% READER-PARAGRAPH: errata

\section{Primitive forms, invertible modules and norm frames}
\label{pfe:sec-primitive-form-equivalence}

We give the inverse constructions in the recapitulatory
statement on cote~84 physical pages~24--25, and then
examine the torsor assertion on physical pages~26--27
\citep{Grothendieck84PrimitiveNormC7}.
The primitive correspondence is also Theorem~1.5 of
Wood's \emph{Gauss composition over an arbitrary base};
the local construction and primitive proof are in
Sections~2 and~2.1 of the supplied text
\citep{Wood2011GaussC7}.
We specify below the determinant duality and the
generator change relating her formulas to ours.

\subsection{The two functors and their inverse identifications}

Let \(\mathcal F(X)\) be the groupoid of triples
\((E,J,q)\), where \(E\) has rank two, \(J\) is
invertible, and the values of the quadratic map
\(q:E\to J\) generate \(J\).
A morphism is a pair of isomorphisms
\((g:E\to E',j_0:J\to J')\) with \(q'g=j_0q\).
Let \(\mathcal M(X)\) have objects \((A,M)\), with
\(A\) a finite locally free quadratic algebra and
\(M\) an invertible \(A\)-module. A morphism
\((f,g):(A,M)\to(A',M')\) consists of an algebra
isomorphism \(f\) and an isomorphism \(g\) satisfying
\(g(am)=f(a)g(m)\).

\subsection{Norm frames and the inseparable fiber}

For a primitive scalar-valued form \(q:E\to\mathcal O_X\),
put \(A=A_q\), let \(U_A\) be its sheaf of units and
put \(T_A=\ker(N:U_A\to\mathbb G_m)\).
All torsors below are sheaves for the indicated topology.

\begin{theorem}[Norm-one frames and a characteristic-two obstruction]
\label{pfe:thm-norm-torsor}
The sheaf
\[
 P_q=\{x\in E:q(x)=1\}
\]
is an fppf \(T_A\)-torsor under the \(A\)-action.
For a cyclic \(A\)-frame \(m\) with \(q(m)=a\) a unit,
the inverse coordinate maps are
\[
 \{u\in A^\times:N(u)=a^{-1}\}\longleftrightarrow P_q,
 \qquad u\longmapsto um,\quad x\longmapsto x/m.
                                                               \tag{18}
\]
The torsor map and its inverse are
\[
\begin{aligned}
 P_q\times T_A&\longrightarrow P_q\times P_q,
       &(x,t)&\longmapsto(x,tx),\\
 P_q\times P_q&\longrightarrow P_q\times T_A,
       &(x,y)&\longmapsto(x,y/x).
\end{aligned}                                                     \tag{19}
\]
Here each division is computed in the cyclic-frame
coordinates specified in the proof.

Over \(k=\mathbb F_2(t)\), take
\[
 A=k[\epsilon]/(\epsilon^2),\qquad E=A,\qquad
 q(x+y\epsilon)=t x^2 .
                                                               \tag{20}
\]
This form is primitive and its associated quadratic
algebra is \(A\). Its torsor has equation
\[
 P_q=\operatorname{Spec}k[x,y]/(x^2-t^{-1}).                     \tag{21}
\]
It has an fppf local point and has no point on any
nonempty étale cover of \(\operatorname{Spec}k\).
In particular its fppf torsor class is outside the
image of the natural map from étale \(T_A\)-torsors
to fppf \(T_A\)-torsors.
\end{theorem}
~~~~

**Evidence**

~~~~text
\section{Primitive forms, invertible modules and norm frames}
\label{pfe:sec-primitive-form-equivalence}

We give the inverse constructions in the recapitulatory
statement on cote~84 physical pages~24--25, and then
examine the torsor assertion on physical pages~26--27
\citep{Grothendieck84PrimitiveNormC7}.
The primitive correspondence is also Theorem~1.5 of
Wood's \emph{Gauss composition over an arbitrary base};
the local construction and primitive proof are in
Sections~2 and~2.1 of the supplied text
\citep{Wood2011GaussC7}.
We specify below the determinant duality and the
generator change relating her formulas to ours.

\subsection{The two functors and their inverse identifications}

Let \(\mathcal F(X)\) be the groupoid of triples
\((E,J,q)\), where \(E\) has rank two, \(J\) is
invertible, and the values of the quadratic map
\(q:E\to J\) generate \(J\).
A morphism is a pair of isomorphisms
\((g:E\to E',j_0:J\to J')\) with \(q'g=j_0q\).
Let \(\mathcal M(X)\) have objects \((A,M)\), with
\(A\) a finite locally free quadratic algebra and
\(M\) an invertible \(A\)-module. A morphism
\((f,g):(A,M)\to(A',M')\) consists of an algebra
isomorphism \(f\) and an isomorphism \(g\) satisfying
\(g(am)=f(a)g(m)\).

\subsection{Norm frames and the inseparable fiber}

For a primitive scalar-valued form \(q:E\to\mathcal O_X\),
put \(A=A_q\), let \(U_A\) be its sheaf of units and
put \(T_A=\ker(N:U_A\to\mathbb G_m)\).
All torsors below are sheaves for the indicated topology.

\begin{theorem}[Norm-one frames and a characteristic-two obstruction]
\label{pfe:thm-norm-torsor}
The sheaf
\[
 P_q=\{x\in E:q(x)=1\}
\]
is an fppf \(T_A\)-torsor under the \(A\)-action.
For a cyclic \(A\)-frame \(m\) with \(q(m)=a\) a unit,
the inverse coordinate maps are
\[
 \{u\in A^\times:N(u)=a^{-1}\}\longleftrightarrow P_q,
 \qquad u\longmapsto um,\quad x\longmapsto x/m.
                                                               \tag{18}
\]
The torsor map and its inverse are
\[
\begin{aligned}
 P_q\times T_A&\longrightarrow P_q\times P_q,
       &(x,t)&\longmapsto(x,tx),\\
 P_q\times P_q&\longrightarrow P_q\times T_A,
       &(x,y)&\longmapsto(x,y/x).
\end{aligned}                                                     \tag{19}
\]
Here each division is computed in the cyclic-frame
coordinates specified in the proof.

Over \(k=\mathbb F_2(t)\), take
\[
 A=k[\epsilon]/(\epsilon^2),\qquad E=A,\qquad
 q(x+y\epsilon)=t x^2 .
                                                               \tag{20}
\]
This form is primitive and its associated quadratic
algebra is \(A\). Its torsor has equation
\[
 P_q=\operatorname{Spec}k[x,y]/(x^2-t^{-1}).                     \tag{21}
\]
It has an fppf local point and has no point on any
nonempty étale cover of \(\operatorname{Spec}k\).
In particular its fppf torsor class is outside the
image of the natural map from étale \(T_A\)-torsors
to fppf \(T_A\)-torsors.
\end{theorem}
~~~~

**Scope**  
What still holds: The literal manuscript topology parenthesis is false in the supplied counterexample. Complete current proof gives exact canonical-algebra and torsor maps, finite free trivialization, valuation/separability obstruction and actual topology-comparison image. The earlier AI example is separately credited.

**Attribution**

~~~~text
Individual clocks not separately retained; truncated image calls are not credited. The supplied exponent \(\alpha\lambda^1\) and repeated lower-right \(u_{12}\) on23 retain uncertainty after enlarged original inspection. Check events recorded: independent re-proof; targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.
~~~~

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL224

## T4-IV-SF-C84-ORIGINAL225

**Documented** · retained source construction with precise inverse maps and scope

Physical26--27

*Version*  
Complete193-page primary PDF; historical assessments26November2026

**Reading or claim**

~~~~text
\subsubsection*{Norm-one frames and the topology of their torsors}
\label{ntc:sf-torsors}
Cote~84, physical pages~26--27, folios~25--26, writes the
unit-group torsor, its norm character, and the norm-one group
\(U_A\). The next corollary identifies primitive scalar forms
with pairs consisting of a quadratic algebra and such a torsor.
The original images also confirm the unqualified assertion
about étale and flat local triviality on page~27
\citep{Grothendieck84NormAzumayaC7,PriorNormTorsorEquivalenceC7}.
We retain the fppf norm sequence proved in
Theorem~\ref{fnt:thm-norm-quotient} and the explicit
characteristic-two frame obstruction of
Theorem~\ref{pfe:thm-norm-torsor}.

Theorem~\ref{ntc:thm-torsors} completes the source's
classification with the specified algebra identification,
the actual associated-module quotient, both natural inverses,
semilinear arrows when the algebra varies, and all pullback
maps. Smoothness of \(T_A\) supplies étale local sections
by the stated Stacks Project inputs. It does not change the
previously computed inseparable frame equation in the
unrestricted example. We credit the torsor formulation to
Alexander Grothendieck; the complete inverse-map presentation
and bounded topology comparison are by GPT-6 Astra (OpenAI),
ChatGPT Pro mode. The supplied earlier assessment and its
named calculations are retained through the cited record;
no new execution of those calculations is claimed.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{Norm-one frames and the topology of their torsors}
\label{ntc:sf-torsors}
Cote~84, physical pages~26--27, folios~25--26, writes the
unit-group torsor, its norm character, and the norm-one group
\(U_A\). The next corollary identifies primitive scalar forms
with pairs consisting of a quadratic algebra and such a torsor.
The original images also confirm the unqualified assertion
about étale and flat local triviality on page~27
\citep{Grothendieck84NormAzumayaC7,PriorNormTorsorEquivalenceC7}.
We retain the fppf norm sequence proved in
Theorem~\ref{fnt:thm-norm-quotient} and the explicit
characteristic-two frame obstruction of
Theorem~\ref{pfe:thm-norm-torsor}.

Theorem~\ref{ntc:thm-torsors} completes the source's
classification with the specified algebra identification,
the actual associated-module quotient, both natural inverses,
semilinear arrows when the algebra varies, and all pullback
maps. Smoothness of \(T_A\) supplies étale local sections
by the stated Stacks Project inputs. It does not change the
previously computed inseparable frame equation in the
unrestricted example. We credit the torsor formulation to
Alexander Grothendieck; the complete inverse-map presentation
and bounded topology comparison are by GPT-6 Astra (OpenAI),
ChatGPT Pro mode. The supplied earlier assessment and its
named calculations are retained through the cited record;
no new execution of those calculations is claimed.

\section{Norm frames and the quadratic zero divisor}
\label{ntc:sec-norm-torsors}

We complete the torsor and zero-divisor constructions on cote~84,
physical pages~26--29. We retain the fppf topology in the general
torsor statement and give the precise smooth case in which the same
objects admit étale local frames
\citep{Grothendieck84NormAzumayaC7,PriorNormTorsorEquivalenceC7,
PriorQuadraticZeroCoverC7}.

We use the already proved exact sequence of fppf sheaves
\[
 1\longrightarrow T_A\longrightarrow
 \operatorname{Res}_{A/X}\mathbb G_m
 \xrightarrow{N_A}\mathbb G_m\longrightarrow1
\]
from Theorem~\ref{fnt:thm-norm-quotient}. Its local lift of
a unit \(c\) is the scalar \(z\) over
\(R[z]/(z^2-c)\): its norm is \(c\), and its inverse is
\(z/c\). Thus the sequence here uses that actual norm map
and the same finite free cover.

\begin{theorem}[Norm-one torsors and normed quadratic lines]
\label{ntc:thm-torsors}
Let \(X\) be a scheme, let \(A\) be a commutative locally free
\(\mathcal O_X\)-algebra of rank two, and put
\[
 T_A=\ker\bigl(N_A:\operatorname{Res}_{A/X}\mathbb G_m
                  \longrightarrow\mathbb G_m\bigr).
\]
A normed \(A\)-line is an invertible \(A\)-module \(M\) together
with a primitive scalar-valued quadratic form \(\nu\) satisfying
\(\nu(am)=N_A(a)\nu(m)\). Its arrows are \(A\)-linear isometries.
There are inverse equivalences between this groupoid and the
groupoid of fppf right \(T_A\)-torsors. Their object maps are
\begin{equation}
 \begin{aligned}
 P&\longmapsto M_P=P\mathbin{\times^{T_A}}A,
       &\nu_P([p,a])&=N_A(a),\\
 (M,\nu)&\longmapsto P_\nu=\{m:\nu(m)=1\}.
 \end{aligned}
 \label{ntc:eq-torsor-functors}
\end{equation}
We use the relation \((pt,a)\sim(p,ta)\). The inverse comparisons
are
\begin{equation}
 [p,a]\longmapsto ap,
 \qquad
 p\longmapsto[p,1].
 \label{ntc:eq-torsor-inverses}
\end{equation}
The equivalence also holds with varying \(A\): an algebra
isomorphism \(f:A\to A'\) and an equivariant torsor isomorphism
\(\varphi(pt)=\varphi(p)f(t)\) induce
\([p,a]\mapsto[\varphi(p),f(a)]\). Through the marked
primitive-form equivalence of Theorem~\ref{pfe:thm-equivalence},
these are exactly primitive scalar forms with a specified
identification of their canonical algebra with \(A\).

All these maps commute with arbitrary change of base. On the
subcategory of quadratic algebras for which \(T_A\to X\) is
smooth, the same equivalence can be formed with étale torsors:
extension to the fppf site gives an equivalence with the fppf
torsor groupoid.
\end{theorem}
~~~~

**Evidence**

~~~~text
\section{Norm frames and the quadratic zero divisor}
\label{ntc:sec-norm-torsors}

We complete the torsor and zero-divisor constructions on cote~84,
physical pages~26--29. We retain the fppf topology in the general
torsor statement and give the precise smooth case in which the same
objects admit étale local frames
\citep{Grothendieck84NormAzumayaC7,PriorNormTorsorEquivalenceC7,
PriorQuadraticZeroCoverC7}.

We use the already proved exact sequence of fppf sheaves
\[
 1\longrightarrow T_A\longrightarrow
 \operatorname{Res}_{A/X}\mathbb G_m
 \xrightarrow{N_A}\mathbb G_m\longrightarrow1
\]
from Theorem~\ref{fnt:thm-norm-quotient}. Its local lift of
a unit \(c\) is the scalar \(z\) over
\(R[z]/(z^2-c)\): its norm is \(c\), and its inverse is
\(z/c\). Thus the sequence here uses that actual norm map
and the same finite free cover.

\begin{theorem}[Norm-one torsors and normed quadratic lines]
\label{ntc:thm-torsors}
Let \(X\) be a scheme, let \(A\) be a commutative locally free
\(\mathcal O_X\)-algebra of rank two, and put
\[
 T_A=\ker\bigl(N_A:\operatorname{Res}_{A/X}\mathbb G_m
                  \longrightarrow\mathbb G_m\bigr).
\]
A normed \(A\)-line is an invertible \(A\)-module \(M\) together
with a primitive scalar-valued quadratic form \(\nu\) satisfying
\(\nu(am)=N_A(a)\nu(m)\). Its arrows are \(A\)-linear isometries.
There are inverse equivalences between this groupoid and the
groupoid of fppf right \(T_A\)-torsors. Their object maps are
\begin{equation}
 \begin{aligned}
 P&\longmapsto M_P=P\mathbin{\times^{T_A}}A,
       &\nu_P([p,a])&=N_A(a),\\
 (M,\nu)&\longmapsto P_\nu=\{m:\nu(m)=1\}.
 \end{aligned}
 \label{ntc:eq-torsor-functors}
\end{equation}
We use the relation \((pt,a)\sim(p,ta)\). The inverse comparisons
are
\begin{equation}
 [p,a]\longmapsto ap,
 \qquad
 p\longmapsto[p,1].
 \label{ntc:eq-torsor-inverses}
\end{equation}
The equivalence also holds with varying \(A\): an algebra
isomorphism \(f:A\to A'\) and an equivariant torsor isomorphism
\(\varphi(pt)=\varphi(p)f(t)\) induce
\([p,a]\mapsto[\varphi(p),f(a)]\). Through the marked
primitive-form equivalence of Theorem~\ref{pfe:thm-equivalence},
these are exactly primitive scalar forms with a specified
identification of their canonical algebra with \(A\).

All these maps commute with arbitrary change of base. On the
subcategory of quadratic algebras for which \(T_A\to X\) is
smooth, the same equivalence can be formed with étale torsors:
extension to the fppf site gives an equivalence with the fppf
torsor groupoid.
\end{theorem}
~~~~

**Scope**  
What still holds: Proved full fixed-A normed-line/torsor equivalence, marked scalar-form comparison, varying-A functor, inverse maps, base change and smooth-T etale comparison. Existing214 exact norm sequence and224 counterexample reused.

**Attribution**  
Unneeded ambiguous marginal topology shorthand on26 is not assigned an additional assertion. Check events recorded: independent re-proof; targeted proof check; used and rechecked in this run. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL225

## T4-IV-SF-C84-ORIGINAL226

**Documented** · retained source construction with precise inverse maps and scope

Physical27--29

*Version*  
Complete193-page primary PDF; historical assessments26November2026

**Reading or claim**

~~~~text
\subsubsection*{The quadratic cover and the projective convention}
\label{ntc:sf-cover}
Physical pages~27--29, folios~26--28, identify the quadratic
cover with the zero divisor and reduce the calculation to
\(E=A\) with its norm. Page~28 constructs a null line
from the kernel of a character and recovers the character
from the line \citep{Grothendieck84NormAzumayaC7,
PriorQuadraticZeroCoverC7}.
Theorem~\ref{ntc:thm-cover} uses the projective bundle of
included lines. Its map is \(\chi\mapsto(\ker\chi)M\),
and its inverse is the action of \(A\) on the quotient
line. The two local algebra maps \eqref{ntc:eq-cover-rings}
fix the sign and scheme structure. Both maps work on all
test rings, and the proof gives the Cartier equation and
the split kernel maps under arbitrary base change.
The original reduction and character construction are
credited to Alexander Grothendieck. The full coordinate,
nilpotent-base and inverse-map verification is by GPT-6
Astra (OpenAI), ChatGPT Pro mode.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The quadratic cover and the projective convention}
\label{ntc:sf-cover}
Physical pages~27--29, folios~26--28, identify the quadratic
cover with the zero divisor and reduce the calculation to
\(E=A\) with its norm. Page~28 constructs a null line
from the kernel of a character and recovers the character
from the line \citep{Grothendieck84NormAzumayaC7,
PriorQuadraticZeroCoverC7}.
Theorem~\ref{ntc:thm-cover} uses the projective bundle of
included lines. Its map is \(\chi\mapsto(\ker\chi)M\),
and its inverse is the action of \(A\) on the quotient
line. The two local algebra maps \eqref{ntc:eq-cover-rings}
fix the sign and scheme structure. Both maps work on all
test rings, and the proof gives the Cartier equation and
the split kernel maps under arbitrary base change.
The original reduction and character construction are
credited to Alexander Grothendieck. The full coordinate,
nilpotent-base and inverse-map verification is by GPT-6
Astra (OpenAI), ChatGPT Pro mode.

\section{Norm frames and the quadratic zero divisor}
\label{ntc:sec-norm-torsors}

We complete the torsor and zero-divisor constructions on cote~84,
physical pages~26--29. We retain the fppf topology in the general
torsor statement and give the precise smooth case in which the same
objects admit étale local frames
\citep{Grothendieck84NormAzumayaC7,PriorNormTorsorEquivalenceC7,
PriorQuadraticZeroCoverC7}.

We use the already proved exact sequence of fppf sheaves
\[
 1\longrightarrow T_A\longrightarrow
 \operatorname{Res}_{A/X}\mathbb G_m
 \xrightarrow{N_A}\mathbb G_m\longrightarrow1
\]
from Theorem~\ref{fnt:thm-norm-quotient}. Its local lift of
a unit \(c\) is the scalar \(z\) over
\(R[z]/(z^2-c)\): its norm is \(c\), and its inverse is
\(z/c\). Thus the sequence here uses that actual norm map
and the same finite free cover.

\begin{theorem}[The zero divisor is the quadratic cover]
\label{ntc:thm-cover}
Let \(A\) be a quadratic algebra on \(X\), let \(M\) be an
invertible \(A\)-module, and let
\[
 J_M=\det M\otimes(\det A)^\vee,
 \qquad q_M(x)=\det(a\mapsto ax).
\]
We use \(\mathbb P_{\mathrm{lines}}(M)\) for the bundle
representing locally split rank-one submodules of \(M\).
The zero scheme \(Z(q_M)\) is an effective Cartier divisor,
finite locally free of degree two over \(X\). There is a
canonical isomorphism
\begin{equation}
 \operatorname{Spec}_X A\longrightarrow Z(q_M),
 \qquad
 (\chi:A_T\to\mathcal O_T)
 \longmapsto (\ker\chi)M_T.
 \label{ntc:eq-character-line}
\end{equation}
Its inverse recovers the unique character with that kernel
line after an \(A\)-frame of \(M\). These maps are independent
of the frame and commute with arbitrary base change.
\end{theorem}
~~~~

**Evidence**

~~~~text
\section{Norm frames and the quadratic zero divisor}
\label{ntc:sec-norm-torsors}

We complete the torsor and zero-divisor constructions on cote~84,
physical pages~26--29. We retain the fppf topology in the general
torsor statement and give the precise smooth case in which the same
objects admit étale local frames
\citep{Grothendieck84NormAzumayaC7,PriorNormTorsorEquivalenceC7,
PriorQuadraticZeroCoverC7}.

We use the already proved exact sequence of fppf sheaves
\[
 1\longrightarrow T_A\longrightarrow
 \operatorname{Res}_{A/X}\mathbb G_m
 \xrightarrow{N_A}\mathbb G_m\longrightarrow1
\]
from Theorem~\ref{fnt:thm-norm-quotient}. Its local lift of
a unit \(c\) is the scalar \(z\) over
\(R[z]/(z^2-c)\): its norm is \(c\), and its inverse is
\(z/c\). Thus the sequence here uses that actual norm map
and the same finite free cover.

\begin{theorem}[The zero divisor is the quadratic cover]
\label{ntc:thm-cover}
Let \(A\) be a quadratic algebra on \(X\), let \(M\) be an
invertible \(A\)-module, and let
\[
 J_M=\det M\otimes(\det A)^\vee,
 \qquad q_M(x)=\det(a\mapsto ax).
\]
We use \(\mathbb P_{\mathrm{lines}}(M)\) for the bundle
representing locally split rank-one submodules of \(M\).
The zero scheme \(Z(q_M)\) is an effective Cartier divisor,
finite locally free of degree two over \(X\). There is a
canonical isomorphism
\begin{equation}
 \operatorname{Spec}_X A\longrightarrow Z(q_M),
 \qquad
 (\chi:A_T\to\mathcal O_T)
 \longmapsto (\ker\chi)M_T.
 \label{ntc:eq-character-line}
\end{equation}
Its inverse recovers the unique character with that kernel
line after an \(A\)-frame of \(M\). These maps are independent
of the frame and commute with arbitrary base change.
\end{theorem}
~~~~

**Scope**  
What still holds: Proved canonical Spec(A) zero-divisor comparison with the included-line projective convention, both inverse character maps, exact u/-z ring maps, Cartier regularity and arbitrary base change.

**Attribution**  
Unneeded ambiguous marginal topology shorthand on26 is not assigned an additional assertion. Check events recorded: independent re-proof; targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL226

## T4-IV-SF-C84-ORIGINAL227

**Documented** · retained source construction with precise inverse maps and scope

Physical28--29

*Version*  
Complete193-page primary PDF; historical assessments26November2026

**Reading or claim**

~~~~text
\subsubsection*{The Azumaya formulation}
\label{azc:sf-cover}
Physical page~28 replaces a rank-two module by its
endomorphism algebra. Page~29 uses the scalar quotient,
its included line and the reduced-norm quadric, and
distinguishes the faithful line from its strictly faithful
subbundle case \citep{Grothendieck84NormAzumayaC7,
PriorAzumayaQuadraticCoverC7}.
The locally cyclic algebra calculation is already proved
on p.~\pageref{cwm:case-generated-algebra}.
Theorem~\ref{azc:thm-cover} treats the primitive subbundle
case through the actual inverse image under
\(B\to B/\mathcal O\), the right-ideal scheme, and the
closed left-stability equation. Its inverse character is
recovered from \(A/(A\cap I)\) by the unit map. The
matrix-unit proof gives the exact projective line chart
and its conjugation transitions. The real Hamilton
example gives both a complex splitting and a proof that
a real rank-two splitting module does not exist.
We credit the proposed reduced-norm formulation to
Alexander Grothendieck; the complete maps, gluing and
explicit example are by GPT-6 Astra (OpenAI), ChatGPT
Pro mode. The freshly read Stacks definition of Azumaya
algebras is used at its stated étale-local matrix scope.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The Azumaya formulation}
\label{azc:sf-cover}
Physical page~28 replaces a rank-two module by its
endomorphism algebra. Page~29 uses the scalar quotient,
its included line and the reduced-norm quadric, and
distinguishes the faithful line from its strictly faithful
subbundle case \citep{Grothendieck84NormAzumayaC7,
PriorAzumayaQuadraticCoverC7}.
The locally cyclic algebra calculation is already proved
on p.~\pageref{cwm:case-generated-algebra}.
Theorem~\ref{azc:thm-cover} treats the primitive subbundle
case through the actual inverse image under
\(B\to B/\mathcal O\), the right-ideal scheme, and the
closed left-stability equation. Its inverse character is
recovered from \(A/(A\cap I)\) by the unit map. The
matrix-unit proof gives the exact projective line chart
and its conjugation transitions. The real Hamilton
example gives both a complex splitting and a proof that
a real rank-two splitting module does not exist.
We credit the proposed reduced-norm formulation to
Alexander Grothendieck; the complete maps, gluing and
explicit example are by GPT-6 Astra (OpenAI), ChatGPT
Pro mode. The freshly read Stacks definition of Azumaya
algebras is used at its stated étale-local matrix scope.

\section{Azumaya covers and the surviving quotient line}
\label{azc:sec-azumaya-cover}

We now express the quadratic cover using the algebra of
endomorphisms. This also supplies a precise formulation when
that algebra has no global rank-two splitting module. We then
compute the quotient module proposed on the following leaves
and prove the obstruction recorded in the source
\citep{Grothendieck84NormAzumayaC7,PriorAzumayaQuadraticCoverC7,
PriorQuotientSquareCorrectionC7}.

\begin{theorem}[A quadratic cover in a degree-two Azumaya algebra]
\label{azc:thm-cover}
Let \(B\) be an Azumaya algebra of degree two on a scheme
\(X\), and set \(\Sigma=B/\mathcal O_X\cdot1\).
Locally split line subbundles \(D\subset\Sigma\) correspond
bijectively to rank-two subalgebras \(A\subset B\) that are
subbundles and contain the scalar line as a direct summand.
The maps are inverse image under \(B\to\Sigma\) and quotient
by the scalar line. Each such \(A\) is commutative, and
\(N_{B}|_A=N_A\), where \(N_B\) is the reduced norm.

Let \(\operatorname{SB}(B)\) represent rank-two direct
summand right ideals of \(B\). The closed subfunctor of
\(A\)-stable right ideals is a degree-two effective Cartier
divisor in \(\operatorname{SB}(B)\), canonically isomorphic
to \(\operatorname{Spec}_X A\). Its maps and inverse are
\begin{equation}
 \begin{aligned}
 \chi:A_T\to\mathcal O_T&\longmapsto I=(\ker\chi)B_T,\\
 I&\longmapsto
 \bigl(A_T\to A_T/(A_T\cap I)\simeq\mathcal O_T\bigr).
 \end{aligned}
 \label{azc:eq-cover-maps}
\end{equation}
The last isomorphism is the inverse of the unit map.
The same cover is the zero divisor of the reduced norm on
\(\mathbb P_{\mathrm{lines}}(A)\). All constructions commute
with arbitrary base change and with algebra isomorphisms.
\end{theorem}
~~~~

**Evidence**

~~~~text
\section{Azumaya covers and the surviving quotient line}
\label{azc:sec-azumaya-cover}

We now express the quadratic cover using the algebra of
endomorphisms. This also supplies a precise formulation when
that algebra has no global rank-two splitting module. We then
compute the quotient module proposed on the following leaves
and prove the obstruction recorded in the source
\citep{Grothendieck84NormAzumayaC7,PriorAzumayaQuadraticCoverC7,
PriorQuotientSquareCorrectionC7}.

\begin{theorem}[A quadratic cover in a degree-two Azumaya algebra]
\label{azc:thm-cover}
Let \(B\) be an Azumaya algebra of degree two on a scheme
\(X\), and set \(\Sigma=B/\mathcal O_X\cdot1\).
Locally split line subbundles \(D\subset\Sigma\) correspond
bijectively to rank-two subalgebras \(A\subset B\) that are
subbundles and contain the scalar line as a direct summand.
The maps are inverse image under \(B\to\Sigma\) and quotient
by the scalar line. Each such \(A\) is commutative, and
\(N_{B}|_A=N_A\), where \(N_B\) is the reduced norm.

Let \(\operatorname{SB}(B)\) represent rank-two direct
summand right ideals of \(B\). The closed subfunctor of
\(A\)-stable right ideals is a degree-two effective Cartier
divisor in \(\operatorname{SB}(B)\), canonically isomorphic
to \(\operatorname{Spec}_X A\). Its maps and inverse are
\begin{equation}
 \begin{aligned}
 \chi:A_T\to\mathcal O_T&\longmapsto I=(\ker\chi)B_T,\\
 I&\longmapsto
 \bigl(A_T\to A_T/(A_T\cap I)\simeq\mathcal O_T\bigr).
 \end{aligned}
 \label{azc:eq-cover-maps}
\end{equation}
The last isomorphism is the inverse of the unit map.
The same cover is the zero divisor of the reduced norm on
\(\mathbb P_{\mathrm{lines}}(A)\). All constructions commute
with arbitrary base change and with algebra isomorphisms.
\end{theorem}
~~~~

**Scope**  
What still holds: Proved primitive Azumaya subbundle formulation, reduced norm restriction, full right-ideal/line maps, closed degree-two divisor, inverse character and Hamilton nonsplit example. Locally cyclic nonprimitive algebra calculation is exact217 reuse.

**Attribution**  
Unneeded ambiguous marginal topology shorthand on26 is not assigned an additional assertion. Check events recorded: independent re-proof; targeted proof check; used and rechecked in this run. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL227

## T4-IV-SF-C84-ORIGINAL228

**Documented** · source rejection with complete surviving quotient formula

Physical30--32

*Version*  
Complete193-page primary PDF; historical assessments26November2026

**Reading or claim**

~~~~text
\subsubsection*{The rejected recovery and the surviving square}
\label{azc:sf-quotient-square}
Physical page~30, folio~29, proposes recovering \(E\)
from \(\operatorname{End}(E)/A\) up to a line from the
base and crosses out further projective and trace-zero
formulations. Page~31 computes the left-action quotient
with one base determinant dual. Page~32 explicitly rejects
the opening supposition
\citep{Grothendieck84NormAzumayaC7,PriorQuotientSquareCorrectionC7}.
We preserve that rejection and assign no surviving open
assertion to its exact recovery claim.

Theorem~\ref{azc:thm-quotient-square} proves the retained
left-action formula by \([V]\mapsto I\wedge_A V\), its
explicit basis inverse, and the evaluation--determinant
comparison. It fixes the action on outputs throughout.
The source's discussion of right and dual actions does
not replace that chosen action inside this proof.
For \(E=\mathcal O\oplus\mathcal O(1)\), the two
off-diagonal matrix entries give the actual quotient
\(\mathcal O(-1)\oplus\mathcal O(1)\), with inverse.
The transition exponent proves that no line twist of
\(E\) has that quotient. The manuscript's surviving
formula and rejection are credited to Alexander
Grothendieck. The supplied earlier counterexample
assessment is credited through its record. The full
action-specific inverse maps and transition proof are
by GPT-6 Astra (OpenAI), ChatGPT Pro mode.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The rejected recovery and the surviving square}
\label{azc:sf-quotient-square}
Physical page~30, folio~29, proposes recovering \(E\)
from \(\operatorname{End}(E)/A\) up to a line from the
base and crosses out further projective and trace-zero
formulations. Page~31 computes the left-action quotient
with one base determinant dual. Page~32 explicitly rejects
the opening supposition
\citep{Grothendieck84NormAzumayaC7,PriorQuotientSquareCorrectionC7}.
We preserve that rejection and assign no surviving open
assertion to its exact recovery claim.

Theorem~\ref{azc:thm-quotient-square} proves the retained
left-action formula by \([V]\mapsto I\wedge_A V\), its
explicit basis inverse, and the evaluation--determinant
comparison. It fixes the action on outputs throughout.
The source's discussion of right and dual actions does
not replace that chosen action inside this proof.
For \(E=\mathcal O\oplus\mathcal O(1)\), the two
off-diagonal matrix entries give the actual quotient
\(\mathcal O(-1)\oplus\mathcal O(1)\), with inverse.
The transition exponent proves that no line twist of
\(E\) has that quotient. The manuscript's surviving
formula and rejection are credited to Alexander
Grothendieck. The supplied earlier counterexample
assessment is credited through its record. The full
action-specific inverse maps and transition proof are
by GPT-6 Astra (OpenAI), ChatGPT Pro mode.

\section{Azumaya covers and the surviving quotient line}
\label{azc:sec-azumaya-cover}

We now express the quadratic cover using the algebra of
endomorphisms. This also supplies a precise formulation when
that algebra has no global rank-two splitting module. We then
compute the quotient module proposed on the following leaves
and prove the obstruction recorded in the source
\citep{Grothendieck84NormAzumayaC7,PriorAzumayaQuadraticCoverC7,
PriorQuotientSquareCorrectionC7}.

\begin{theorem}[The quotient is the square of the module with a determinant twist]
\label{azc:thm-quotient-square}
Let \(A\subset\operatorname{End}_{\mathcal O_X}(E)\) be
the algebra of a primitive binary form, so that \(E\) is
an invertible \(A\)-module. Put \(L=\det_{\mathcal O_X}E\)
and \(C=\operatorname{End}_{\mathcal O_X}(E)/A\). Give
the endomorphism bundle and \(C\) the left \(A\)-action
on outputs. There are canonical \(A\)-linear isomorphisms
\begin{equation}
 \begin{aligned}
 C&\longrightarrow
       \det_A\operatorname{End}_{\mathcal O_X}(E),
       &[V]&\longmapsto I\wedge_A V,\\
 \det_A\operatorname{End}_{\mathcal O_X}(E)
   &\longrightarrow E^{\otimes_A2}\otimes_{\mathcal O_X}L^\vee.
 \end{aligned}
 \label{azc:eq-quotient-square}
\end{equation}
They commute with arbitrary base change and with isomorphisms
of the pair \((A,E)\). Twisting \(E\) by a line from
\(X\) leaves both \(\operatorname{End}(E)\) and \(C\)
canonically unchanged. The stronger assertion that \(E\)
can always be recovered from \(C\) by such a twist is false:
on \(\mathbb P^1_{\mathbb Q}\), the diagonal algebra on
\(E=\mathcal O\oplus\mathcal O(1)\) has
\(C=\mathcal O(-1)\oplus\mathcal O(1)\), and no line
\(K\) makes \(E\otimes K\simeq C\), even as
\(\mathcal O\)-modules.
\end{theorem}
~~~~

**Evidence**

~~~~text
\section{Azumaya covers and the surviving quotient line}
\label{azc:sec-azumaya-cover}

We now express the quadratic cover using the algebra of
endomorphisms. This also supplies a precise formulation when
that algebra has no global rank-two splitting module. We then
compute the quotient module proposed on the following leaves
and prove the obstruction recorded in the source
\citep{Grothendieck84NormAzumayaC7,PriorAzumayaQuadraticCoverC7,
PriorQuotientSquareCorrectionC7}.

\begin{theorem}[The quotient is the square of the module with a determinant twist]
\label{azc:thm-quotient-square}
Let \(A\subset\operatorname{End}_{\mathcal O_X}(E)\) be
the algebra of a primitive binary form, so that \(E\) is
an invertible \(A\)-module. Put \(L=\det_{\mathcal O_X}E\)
and \(C=\operatorname{End}_{\mathcal O_X}(E)/A\). Give
the endomorphism bundle and \(C\) the left \(A\)-action
on outputs. There are canonical \(A\)-linear isomorphisms
\begin{equation}
 \begin{aligned}
 C&\longrightarrow
       \det_A\operatorname{End}_{\mathcal O_X}(E),
       &[V]&\longmapsto I\wedge_A V,\\
 \det_A\operatorname{End}_{\mathcal O_X}(E)
   &\longrightarrow E^{\otimes_A2}\otimes_{\mathcal O_X}L^\vee.
 \end{aligned}
 \label{azc:eq-quotient-square}
\end{equation}
They commute with arbitrary base change and with isomorphisms
of the pair \((A,E)\). Twisting \(E\) by a line from
\(X\) leaves both \(\operatorname{End}(E)\) and \(C\)
canonically unchanged. The stronger assertion that \(E\)
can always be recovered from \(C\) by such a twist is false:
on \(\mathbb P^1_{\mathbb Q}\), the diagonal algebra on
\(E=\mathcal O\oplus\mathcal O(1)\) has
\(C=\mathcal O(-1)\oplus\mathcal O(1)\), and no line
\(K\) makes \(E\otimes K\simeq C\), even as
\(\mathcal O\)-modules.
\end{theorem}
~~~~

**Scope**  
What still holds: Original recovery assertion disproved exactly, with no surviving open component. Proved its surviving left-action square/determinant formula, exact inverse maps and all-twist P1 counterexample. This left-square core will be reused in229 rather than counted again.

**Attribution**  
Unneeded ambiguous marginal topology shorthand on26 is not assigned an additional assertion. Check events recorded: independent re-proof; targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL228

## T4-IV-SF-C84-ORIGINAL229

**Documented** · retained quotient square with exact action conventions

Physical31--32

*Version*  
Complete193-page primary PDF; historical assessments26November2026

**Reading or claim**

~~~~text
\subsubsection*{The quotient square with its two actions}
\label{qpa:sf-quotient-actions}
We read the complete original images and supplied
French transcriptions of cote~84 physical pages~31--32,
folios~30--31 \citep{Grothendieck84QuotientAdjointsC7}.
The source distinguishes the left and right
multiplications before its final bracketed quotient
formula. The previously completed
Theorem~\ref{azc:thm-quotient-square} proves the
left-action square and determinant comparison.
Theorem~\ref{qpa:thm-actions} identifies that map with
the balanced exterior-duality tensor map and proves
the exact right-action formula
\[
 [Ta]=\bar a[T].
\]
The two quotient inverses agree on their displayed
local generator.

The dual-line expression is specified by the actual
evaluation convention. Exterior duality obeys
\[
 j(ax)(y)=j(x)(\bar a y).
\]
Thus the dual action by precomposition with
\(\bar a\) gives the left \(A\)-module \(Q\),
whereas ordinary precomposition with \(a\) gives
\(\bar Q\). The theorem writes both inverse maps.
This supplies the action convention needed in the
dual-module formulas on the two source leaves
\citep{IV229EarlierDossier}.
We retain the single determinant dual in the final
bracketed formula. The extra superscripts and
overwritten annotations in the preliminary lines
receive no new confident literal reading.

% READER-PARAGRAPH: errata
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The quotient square with its two actions}
\label{qpa:sf-quotient-actions}
We read the complete original images and supplied
French transcriptions of cote~84 physical pages~31--32,
folios~30--31 \citep{Grothendieck84QuotientAdjointsC7}.
The source distinguishes the left and right
multiplications before its final bracketed quotient
formula. The previously completed
Theorem~\ref{azc:thm-quotient-square} proves the
left-action square and determinant comparison.
Theorem~\ref{qpa:thm-actions} identifies that map with
the balanced exterior-duality tensor map and proves
the exact right-action formula
\[
 [Ta]=\bar a[T].
\]
The two quotient inverses agree on their displayed
local generator.

The dual-line expression is specified by the actual
evaluation convention. Exterior duality obeys
\[
 j(ax)(y)=j(x)(\bar a y).
\]
Thus the dual action by precomposition with
\(\bar a\) gives the left \(A\)-module \(Q\),
whereas ordinary precomposition with \(a\) gives
\(\bar Q\). The theorem writes both inverse maps.
This supplies the action convention needed in the
dual-module formulas on the two source leaves
\citep{IV229EarlierDossier}.
We retain the single determinant dual in the final
bracketed formula. The extra superscripts and
overwritten annotations in the preliminary lines
receive no new confident literal reading.

% READER-PARAGRAPH: errata

\section{The quotient actions and the polar adjoint}
\label{qpa:sec-actions-adjoints}

We continue the quotient calculation of
Theorem~\ref{azc:thm-quotient-square} by making both
algebra actions and the dual conventions explicit.
We then compute the polar adjoint and the intertwiner
module on cote~84 physical pages~33--34
\citep{Grothendieck84QuotientAdjointsC7}.
Throughout the first part, \(A\) is a quadratic algebra
on \(X\), \(E\) is an invertible \(A\)-module,
\(B=\operatorname{End}_{\mathcal O_X}(E)\),
\(L=\det_{\mathcal O_X}E\), and \(Q=B/A\).
The embedding of \(A\) is its faithful action on \(E\).

\subsection{The balanced tensor map and both dual actions}

\begin{theorem}[The right action and the precise dual convention]
\label{qpa:thm-actions}
Under the canonical left \(A\)-linear isomorphism
\[
 Q\xrightarrow{\sim}E\otimes_A E\otimes L^\vee
                                                               \tag{1}
\]
of Theorem~\ref{azc:thm-quotient-square}, right
multiplication satisfies
\[
 [Ta]=\bar a[T].                                                 \tag{2}
\]
Let \(D=\operatorname{Hom}_{\mathcal O_X}(E,\mathcal O_X)\)
have its ordinary dual action
\((a\phi)(x)=\phi(ax)\). Let \(E^\dagger\) have the
same underlying module with action
\((a\phi)(x)=\phi(\bar a x)\).
There are canonical inverse identifications
\[
 Q\simeq E^\dagger\otimes_A E^\dagger\otimes L,\qquad
 \bar Q\simeq D\otimes_A D\otimes L,                             \tag{3}
\]
where \(a\) acts on \(\bar Q\) as \(\bar a\) acts
on \(Q\).
The quotient determinant identification is
\[
 Q\xrightarrow{\sim}\det_A B,\qquad [T]\longmapsto I\wedge_A T.
                                                               \tag{4}
\]
All these maps, with the inverses in the proof,
commute with arbitrary base change.
\end{theorem}
~~~~

**Evidence**

~~~~text
\section{The quotient actions and the polar adjoint}
\label{qpa:sec-actions-adjoints}

We continue the quotient calculation of
Theorem~\ref{azc:thm-quotient-square} by making both
algebra actions and the dual conventions explicit.
We then compute the polar adjoint and the intertwiner
module on cote~84 physical pages~33--34
\citep{Grothendieck84QuotientAdjointsC7}.
Throughout the first part, \(A\) is a quadratic algebra
on \(X\), \(E\) is an invertible \(A\)-module,
\(B=\operatorname{End}_{\mathcal O_X}(E)\),
\(L=\det_{\mathcal O_X}E\), and \(Q=B/A\).
The embedding of \(A\) is its faithful action on \(E\).

\subsection{The balanced tensor map and both dual actions}

\begin{theorem}[The right action and the precise dual convention]
\label{qpa:thm-actions}
Under the canonical left \(A\)-linear isomorphism
\[
 Q\xrightarrow{\sim}E\otimes_A E\otimes L^\vee
                                                               \tag{1}
\]
of Theorem~\ref{azc:thm-quotient-square}, right
multiplication satisfies
\[
 [Ta]=\bar a[T].                                                 \tag{2}
\]
Let \(D=\operatorname{Hom}_{\mathcal O_X}(E,\mathcal O_X)\)
have its ordinary dual action
\((a\phi)(x)=\phi(ax)\). Let \(E^\dagger\) have the
same underlying module with action
\((a\phi)(x)=\phi(\bar a x)\).
There are canonical inverse identifications
\[
 Q\simeq E^\dagger\otimes_A E^\dagger\otimes L,\qquad
 \bar Q\simeq D\otimes_A D\otimes L,                             \tag{3}
\]
where \(a\) acts on \(\bar Q\) as \(\bar a\) acts
on \(Q\).
The quotient determinant identification is
\[
 Q\xrightarrow{\sim}\det_A B,\qquad [T]\longmapsto I\wedge_A T.
                                                               \tag{4}
\]
All these maps, with the inverses in the proof,
commute with arbitrary base change.
\end{theorem}
~~~~

**Scope**  
What still holds: The human final quotient-square and two-action discussion on31–32 are actually read and credited. The existing228 theorem is reused for its left square. The complete compound statement adds the balanced tensor comparison, right-action formula, both explicitly twisted dual conventions and full coordinate inverses.

**Attribution**  
The final bracketed quotient expression on31 is read with one base determinant dual. Overwritten preliminary exponents remain unassigned. Check events recorded: independent re-proof; targeted proof check; used and rechecked in this run. The record names 4 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL229

## T4-IV-SF-C84-ORIGINAL230

**Documented** · confirmed trace-sign repair with retained correctly barred polar method

Physical33--34

*Version*  
Complete193-page primary PDF; historical assessments26November2026

**Reading or claim**

~~~~text
\subsubsection*{The actual polar pairing and the trace sign}
\label{qpa:sf-polar-interface}
We read the complete original images and transcriptions
of physical pages~33--34, folios~32--33, and enlarged
views of the pairing and the final trace line
\citep{Grothendieck84QuotientAdjointsC7}.
Physical page~33 explicitly writes
\[
 \langle\theta,\theta'\rangle
 =\operatorname{Tr}(\theta\overline{\theta'})
 =\operatorname{Tr}(\theta'\bar\theta).
\]
The conjugation mark is present in the original.
The two adjoint multiplication formulas and the
subsequent skew-adjoint conclusion are correct
with this pairing.
Theorem~\ref{qpa:thm-polar-intertwiner} proves them
with the perfect-pairing inverse and the alternating
identity in every characteristic.
Its comparison to the ordinary trace pairing is
the actual adjoint map \(R_u-L_{\bar u}\), with
the integral defect \(-2\) at the displayed
diagonal-matrix example. This comparison does not
replace the pairing actually written on the source
page by an unbarred one.

At the bottom of physical page~34, the relation
\(u^2+bu+c=0\) is followed by the value
\(\operatorname{Tr}(u)=\operatorname{Tr}(\bar u)=b\).
The regular matrices on
p.~\pageref{qpa:case-trace-sign} give instead
\[
 \operatorname{Tr}(u)=\operatorname{Tr}(\bar u)=-b,
 \qquad N(u)=N(\bar u)=c.
\]
For \(u^2+u+1=0\) over \(\mathbb Z\), the actual
trace is \(-1\) and the displayed source value is
\(+1\). This exact representation verifies the
trace correction while preserving the source's
conjugating-unit construction
\citep{IV230EarlierDossier}.

% READER-PARAGRAPH: errata
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The actual polar pairing and the trace sign}
\label{qpa:sf-polar-interface}
We read the complete original images and transcriptions
of physical pages~33--34, folios~32--33, and enlarged
views of the pairing and the final trace line
\citep{Grothendieck84QuotientAdjointsC7}.
Physical page~33 explicitly writes
\[
 \langle\theta,\theta'\rangle
 =\operatorname{Tr}(\theta\overline{\theta'})
 =\operatorname{Tr}(\theta'\bar\theta).
\]
The conjugation mark is present in the original.
The two adjoint multiplication formulas and the
subsequent skew-adjoint conclusion are correct
with this pairing.
Theorem~\ref{qpa:thm-polar-intertwiner} proves them
with the perfect-pairing inverse and the alternating
identity in every characteristic.
Its comparison to the ordinary trace pairing is
the actual adjoint map \(R_u-L_{\bar u}\), with
the integral defect \(-2\) at the displayed
diagonal-matrix example. This comparison does not
replace the pairing actually written on the source
page by an unbarred one.

At the bottom of physical page~34, the relation
\(u^2+bu+c=0\) is followed by the value
\(\operatorname{Tr}(u)=\operatorname{Tr}(\bar u)=b\).
The regular matrices on
p.~\pageref{qpa:case-trace-sign} give instead
\[
 \operatorname{Tr}(u)=\operatorname{Tr}(\bar u)=-b,
 \qquad N(u)=N(\bar u)=c.
\]
For \(u^2+u+1=0\) over \(\mathbb Z\), the actual
trace is \(-1\) and the displayed source value is
\(+1\). This exact representation verifies the
trace correction while preserving the source's
conjugating-unit construction
\citep{IV230EarlierDossier}.

% READER-PARAGRAPH: errata

\section{The quotient actions and the polar adjoint}
\label{qpa:sec-actions-adjoints}

We continue the quotient calculation of
Theorem~\ref{azc:thm-quotient-square} by making both
algebra actions and the dual conventions explicit.
We then compute the polar adjoint and the intertwiner
module on cote~84 physical pages~33--34
\citep{Grothendieck84QuotientAdjointsC7}.
Throughout the first part, \(A\) is a quadratic algebra
on \(X\), \(E\) is an invertible \(A\)-module,
\(B=\operatorname{End}_{\mathcal O_X}(E)\),
\(L=\det_{\mathcal O_X}E\), and \(Q=B/A\).
The embedding of \(A\) is its faithful action on \(E\).

\subsection{The balanced tensor map and both dual actions}

\begin{theorem}[Polar skew adjointness and the intertwiner line]
\label{qpa:thm-polar-intertwiner}
For any rank-two bundle \(E\), the form on \(B=\operatorname{End}(E)\)
\[
 \beta(T,S)=\operatorname{tr}(T\bar S),\qquad
 \bar S=\operatorname{tr}(S)I-S
                                                               \tag{9}
\]
is the perfect symmetric polar form of determinant.
The adjoints of left and right multiplication are
\[
 (L_v)^*=L_{\bar v},\qquad(R_v)^*=R_{\bar v}.                    \tag{10}
\]
Consequently
\[
 \phi_u(T)=uT-T\bar u,\qquad
 \phi_u^*=\phi_{\bar u}=-\phi_u,\qquad
 \beta(\phi_u(T),T)=0.                                         \tag{11}
\]
These identities hold in every characteristic.

For \(A,E,Q\) as in the first part and a local
basis \(1,u\) of \(A\), the image of \(\phi_u\)
is exactly the embedded \(A\), its cokernel is \(Q\),
and its kernel is the invertible \(A\)-module
\[
 K=\{T:T(ax)=\bar a T(x)\}
   =\operatorname{Hom}_A(\bar E,E).
                                                               \tag{12}
\]
The equality in (12) is the identity on the underlying
maps with the conjugate action on \(\bar E\).
The polar form gives the inverse isomorphisms
\[
 \bar K\simeq Q^\vee_{\mathcal O_X}
       \simeq \operatorname{Hom}_A(Q,A)
                    \otimes_{\mathcal O_X}(A/\mathcal O_X)^\vee.
                                                               \tag{13}
\]
In the first map the underlying function of \(\eta\)
is \([T]\mapsto\beta(T,\eta)\).

For an \(A\)-frame \(e\), put \(c_e(ae)=\bar a e\).
Then
\[
 K=A c_e,\quad c_e^2=I,\quad
 c_{be}=(b/\bar b)c_e,\quad
 \det(a c_e)=-N_A(a).
                                                               \tag{14}
\]
The invertible elements of \(K\) form a torsor
under the centralizer \(A^\times\) of \(A\) in
\(B^\times\), locally parametrized by
\(a\mapsto a c_e\). Their conjugations act on
\(A\) as its canonical conjugation.
All maps in (12)--(14), including the exact images,
kernels and cokernels just specified, commute with
arbitrary base change.
\end{theorem}
~~~~

**Evidence**

~~~~text
\section{The quotient actions and the polar adjoint}
\label{qpa:sec-actions-adjoints}

We continue the quotient calculation of
Theorem~\ref{azc:thm-quotient-square} by making both
algebra actions and the dual conventions explicit.
We then compute the polar adjoint and the intertwiner
module on cote~84 physical pages~33--34
\citep{Grothendieck84QuotientAdjointsC7}.
Throughout the first part, \(A\) is a quadratic algebra
on \(X\), \(E\) is an invertible \(A\)-module,
\(B=\operatorname{End}_{\mathcal O_X}(E)\),
\(L=\det_{\mathcal O_X}E\), and \(Q=B/A\).
The embedding of \(A\) is its faithful action on \(E\).

\subsection{The balanced tensor map and both dual actions}

\begin{theorem}[Polar skew adjointness and the intertwiner line]
\label{qpa:thm-polar-intertwiner}
For any rank-two bundle \(E\), the form on \(B=\operatorname{End}(E)\)
\[
 \beta(T,S)=\operatorname{tr}(T\bar S),\qquad
 \bar S=\operatorname{tr}(S)I-S
                                                               \tag{9}
\]
is the perfect symmetric polar form of determinant.
The adjoints of left and right multiplication are
\[
 (L_v)^*=L_{\bar v},\qquad(R_v)^*=R_{\bar v}.                    \tag{10}
\]
Consequently
\[
 \phi_u(T)=uT-T\bar u,\qquad
 \phi_u^*=\phi_{\bar u}=-\phi_u,\qquad
 \beta(\phi_u(T),T)=0.                                         \tag{11}
\]
These identities hold in every characteristic.

For \(A,E,Q\) as in the first part and a local
basis \(1,u\) of \(A\), the image of \(\phi_u\)
is exactly the embedded \(A\), its cokernel is \(Q\),
and its kernel is the invertible \(A\)-module
\[
 K=\{T:T(ax)=\bar a T(x)\}
   =\operatorname{Hom}_A(\bar E,E).
                                                               \tag{12}
\]
The equality in (12) is the identity on the underlying
maps with the conjugate action on \(\bar E\).
The polar form gives the inverse isomorphisms
\[
 \bar K\simeq Q^\vee_{\mathcal O_X}
       \simeq \operatorname{Hom}_A(Q,A)
                    \otimes_{\mathcal O_X}(A/\mathcal O_X)^\vee.
                                                               \tag{13}
\]
In the first map the underlying function of \(\eta\)
is \([T]\mapsto\beta(T,\eta)\).

For an \(A\)-frame \(e\), put \(c_e(ae)=\bar a e\).
Then
\[
 K=A c_e,\quad c_e^2=I,\quad
 c_{be}=(b/\bar b)c_e,\quad
 \det(a c_e)=-N_A(a).
                                                               \tag{14}
\]
The invertible elements of \(K\) form a torsor
under the centralizer \(A^\times\) of \(A\) in
\(B^\times\), locally parametrized by
\(a\mapsto a c_e\). Their conjugations act on
\(A\) as its canonical conjugation.
All maps in (12)--(14), including the exact images,
kernels and cokernels just specified, commute with
arbitrary base change.
\end{theorem}
~~~~

**Scope**  
What still holds: The actually read source polar pairing contains conjugation and its adjoint argument is credited. The displayed positive coefficient trace sign is false for the written polynomial, and the ordinary algebra-dual wording requires the proved conjugate action. The full corrected compound statement gives perfect-pairing inverses, both adjoint comparisons, split image/kernel/cokernel maps, the intertwiner torsor, exact base and algebra duals and the matrix-presentation descent.

**Attribution**  
The final bracketed quotient expression on31 is read with one base determinant dual. Overwritten preliminary exponents remain unassigned. Check events recorded: independent re-proof; targeted proof check; used and rechecked in this run. The record names 4 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL230

## T4-IV-SF-C84-ORIGINAL231

**Documented** · retained qualified source theorem with exact map comparison

Physical35 and39

*Version*  
Complete193-page primary PDF; historical assessments26November2026

**Reading or claim**

~~~~text
\subsubsection*{The two near-conjugation equations}
\label{nca:sf-parameters}
Cote~84, physical page~35, folio~34, uses
\(u^2+bu+c=0\), \(\bar u=-b-u\), and
\(u'=\bar u+\alpha\). The original image visibly
prints \(2\alpha=0\) and \(\alpha(\alpha-b)=0\).
Physical page~39, folio~38, completes the local
uniqueness argument and then computes automorphisms
of the dual-number algebra
\citep{Grothendieck84NearConjugationC7,
PriorNearConjugationEquationsC7}.
We retain the minus sign in the source convention.
The alternative plus sign is related to it by the
exact difference \(2\alpha b\), as proved in
Theorem~\ref{nca:thm-parameters}.

That theorem gives the full solution functor,
its representing algebra, both generator-change
maps, their cocycle, and the intrinsic functional
on the scalar quotient. The dual-number example
uses the explicitly nonzero scalar \(e\) in
\(\mathbb F_2[e]/e^2\), so its extra map is proved
to differ from conjugation on the actual algebra.
The source equations and dual-number calculation
are credited to Alexander Grothendieck. The full
parameter, inverse-map and base-change presentation
is by GPT-6 Astra (OpenAI), ChatGPT Pro mode.
The earlier named calculation in the supplied
assessment is credited through its record and was
not rerun for this symbolic proof.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The two near-conjugation equations}
\label{nca:sf-parameters}
Cote~84, physical page~35, folio~34, uses
\(u^2+bu+c=0\), \(\bar u=-b-u\), and
\(u'=\bar u+\alpha\). The original image visibly
prints \(2\alpha=0\) and \(\alpha(\alpha-b)=0\).
Physical page~39, folio~38, completes the local
uniqueness argument and then computes automorphisms
of the dual-number algebra
\citep{Grothendieck84NearConjugationC7,
PriorNearConjugationEquationsC7}.
We retain the minus sign in the source convention.
The alternative plus sign is related to it by the
exact difference \(2\alpha b\), as proved in
Theorem~\ref{nca:thm-parameters}.

That theorem gives the full solution functor,
its representing algebra, both generator-change
maps, their cocycle, and the intrinsic functional
on the scalar quotient. The dual-number example
uses the explicitly nonzero scalar \(e\) in
\(\mathbb F_2[e]/e^2\), so its extra map is proved
to differ from conjugation on the actual algebra.
The source equations and dual-number calculation
are credited to Alexander Grothendieck. The full
parameter, inverse-map and base-change presentation
is by GPT-6 Astra (OpenAI), ChatGPT Pro mode.
The earlier named calculation in the supplied
assessment is credited through its record and was
not rerun for this symbolic proof.

\section{Automorphisms near canonical conjugation}
\label{nca:sec-near-conjugation}

We keep the presentation convention of cote~84,
\(A=R[u]/(u^2+bu+c)\). In this convention the canonical
conjugation is \(\sigma(u)=-b-u\). The calculations on
physical pages~35 and~39 give its possible scalar
translations. The intervening uniqueness statement retains
the nonidentity qualification written in the proposition
on page~36
\citep{Grothendieck84NearConjugationC7,
PriorNearConjugationEquationsC7,PriorQualifiedConjugationC7}.

\begin{theorem}[The complete near-conjugation parameter]
\label{nca:thm-parameters}
For every commutative ring \(R\), the \(R\)-algebra
automorphisms of \(A=R[u]/(u^2+bu+c)\) inducing
\(-1\) on \(A/R\) are exactly
\begin{equation}
 \theta_\alpha(u)=-b-u+\alpha,
 \qquad 2\alpha=0,
 \qquad \alpha(\alpha-b)=0.
 \label{nca:eq-parameters}
\end{equation}
The parameter is uniquely recovered by
\(\alpha=\theta(u)-\sigma(u)\). Every such automorphism
is an involution. Its parameter functor on \(R\)-algebras
is represented by
\(R[z]/(2z,z(z-b))\).

The parameters form an additive group killed by two.
Translations \(\tau_\alpha(u)=u+\alpha\) give its
isomorphism with the group of automorphisms inducing
\(+1\) on \(A/R\); the near-conjugation family is
\(\theta_\alpha=\sigma\tau_\alpha\).
For a generator change \(u'=r+su\), with \(s\) a unit,
the exact transformations are
\begin{equation}
 b'=sb-2r,\qquad
 c'=r^2-sbr+s^2c,\qquad
 \alpha'=s\alpha.
 \label{nca:eq-generator-change}
\end{equation}
These maps and their inverses glue the classification
on a scheme and commute with arbitrary base change.
Intrinsically, \(\theta-\sigma\) factors uniquely
through a linear map \(A/\mathcal O\to\mathcal O\).
\end{theorem}
~~~~

**Evidence**

~~~~text
\section{Automorphisms near canonical conjugation}
\label{nca:sec-near-conjugation}

We keep the presentation convention of cote~84,
\(A=R[u]/(u^2+bu+c)\). In this convention the canonical
conjugation is \(\sigma(u)=-b-u\). The calculations on
physical pages~35 and~39 give its possible scalar
translations. The intervening uniqueness statement retains
the nonidentity qualification written in the proposition
on page~36
\citep{Grothendieck84NearConjugationC7,
PriorNearConjugationEquationsC7,PriorQualifiedConjugationC7}.

\begin{theorem}[The complete near-conjugation parameter]
\label{nca:thm-parameters}
For every commutative ring \(R\), the \(R\)-algebra
automorphisms of \(A=R[u]/(u^2+bu+c)\) inducing
\(-1\) on \(A/R\) are exactly
\begin{equation}
 \theta_\alpha(u)=-b-u+\alpha,
 \qquad 2\alpha=0,
 \qquad \alpha(\alpha-b)=0.
 \label{nca:eq-parameters}
\end{equation}
The parameter is uniquely recovered by
\(\alpha=\theta(u)-\sigma(u)\). Every such automorphism
is an involution. Its parameter functor on \(R\)-algebras
is represented by
\(R[z]/(2z,z(z-b))\).

The parameters form an additive group killed by two.
Translations \(\tau_\alpha(u)=u+\alpha\) give its
isomorphism with the group of automorphisms inducing
\(+1\) on \(A/R\); the near-conjugation family is
\(\theta_\alpha=\sigma\tau_\alpha\).
For a generator change \(u'=r+su\), with \(s\) a unit,
the exact transformations are
\begin{equation}
 b'=sb-2r,\qquad
 c'=r^2-sbr+s^2c,\qquad
 \alpha'=s\alpha.
 \label{nca:eq-generator-change}
\end{equation}
These maps and their inverses glue the classification
on a scheme and commute with arbitrary base change.
Intrinsically, \(\theta-\sigma\) factors uniquely
through a linear map \(A/\mathcal O\to\mathcal O\).
\end{theorem}
~~~~

**Scope**  
What still holds: Proved exact all-ring near-conjugation equations, both signs through their difference2alpha b, full automorphism inverse, representing algebra and point inverse, affine generator changes/cocycle, intrinsic quotient functional, arbitrary base change, composition/additive group and full dual-number automorphisms with explicit extra map.

**Attribution**  
The original terminal corollary line ends after the minus-one quotient action; the supplied French transcript appends the nonidentity condition there. The text preserves the actual qualification and records this exact source/transcript placement boundary. Check events recorded: independent re-proof; targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL231

## T4-IV-SF-C84-ORIGINAL232

**Documented** · retained qualified source theorem with exact map comparison

Physical36

*Version*  
Complete193-page primary PDF; historical assessments26November2026

**Reading or claim**

~~~~text
\subsubsection*{The qualification and its exact placement}
\label{nca:sf-qualified-uniqueness}
Physical page~36, folio~35, inserts the requirement
that the automorphism not be the identity on a
neighborhood of a point. The proposition and its
following remark explicitly retain this condition;
the proof on pages~35 and~39 excludes precisely
the identity-neighborhood branch
\citep{Grothendieck84NearConjugationC7,
PriorQualifiedConjugationC7}.
The original lower corollary line ends after its
minus-one quotient action. The supplied French
transcription appends the nonidentity clause to
that corollary. We record this placement boundary
and print the condition explicitly in the
self-contained statement of
Theorem~\ref{nca:thm-qualified-uniqueness}.

The actual étaleness assumption concerns the
fibers over \(V(2)\). The proof identifies it
locally with \((2,b)=R\), and proves that an
identity fiber in the indicated automorphism
family extends to an identity neighborhood.
Thus its fiber formulation and the source's
neighborhood formulation are related by a proved
equivalence. The qualified parameter open
\(D(2)\cup D(z-b)\) is identified with the base
by the zero section and projection, with inverse
ring maps on both charts.

The identity on \(\mathbb F_2\times\mathbb F_2\)
violates this condition. The explicit two-root
algebra maps on p.~\pageref{nca:case-unqualified-identity}
show exactly why it disproves the unqualified
sentence, while leaving the qualified source
proposition intact. We preserve the earlier
assessment's withdrawal of that example as a
refutation of the qualified reading. The
manuscript's qualified argument is credited to
Alexander Grothendieck. The full fiber--neighborhood,
parameter-open and base-change verification is
by GPT-6 Astra (OpenAI), ChatGPT Pro mode.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The qualification and its exact placement}
\label{nca:sf-qualified-uniqueness}
Physical page~36, folio~35, inserts the requirement
that the automorphism not be the identity on a
neighborhood of a point. The proposition and its
following remark explicitly retain this condition;
the proof on pages~35 and~39 excludes precisely
the identity-neighborhood branch
\citep{Grothendieck84NearConjugationC7,
PriorQualifiedConjugationC7}.
The original lower corollary line ends after its
minus-one quotient action. The supplied French
transcription appends the nonidentity clause to
that corollary. We record this placement boundary
and print the condition explicitly in the
self-contained statement of
Theorem~\ref{nca:thm-qualified-uniqueness}.

The actual étaleness assumption concerns the
fibers over \(V(2)\). The proof identifies it
locally with \((2,b)=R\), and proves that an
identity fiber in the indicated automorphism
family extends to an identity neighborhood.
Thus its fiber formulation and the source's
neighborhood formulation are related by a proved
equivalence. The qualified parameter open
\(D(2)\cup D(z-b)\) is identified with the base
by the zero section and projection, with inverse
ring maps on both charts.

The identity on \(\mathbb F_2\times\mathbb F_2\)
violates this condition. The explicit two-root
algebra maps on p.~\pageref{nca:case-unqualified-identity}
show exactly why it disproves the unqualified
sentence, while leaving the qualified source
proposition intact. We preserve the earlier
assessment's withdrawal of that example as a
refutation of the qualified reading. The
manuscript's qualified argument is credited to
Alexander Grothendieck. The full fiber--neighborhood,
parameter-open and base-change verification is
by GPT-6 Astra (OpenAI), ChatGPT Pro mode.

\section{Automorphisms near canonical conjugation}
\label{nca:sec-near-conjugation}

We keep the presentation convention of cote~84,
\(A=R[u]/(u^2+bu+c)\). In this convention the canonical
conjugation is \(\sigma(u)=-b-u\). The calculations on
physical pages~35 and~39 give its possible scalar
translations. The intervening uniqueness statement retains
the nonidentity qualification written in the proposition
on page~36
\citep{Grothendieck84NearConjugationC7,
PriorNearConjugationEquationsC7,PriorQualifiedConjugationC7}.

\begin{theorem}[The qualified uniqueness of conjugation]
\label{nca:thm-qualified-uniqueness}
Let \(A\) be a quadratic algebra on a scheme \(X\)
whose fibers are étale at every point of
\(X_0=V(2)\). Among its algebra automorphisms inducing
\(-1\) on \(A/\mathcal O_X\), canonical conjugation
is the unique one that is nonidentity on each fiber
over \(X_0\). Within this family, identity on such a
fiber is equivalent to identity on some neighborhood
of that point. Consequently the same uniqueness holds
with the source's neighborhood formulation. Canonical
conjugation itself satisfies both qualifications.

These assertions are preserved by arbitrary base
change. The functor of qualified solutions is the
terminal \(X\)-functor, with the mutually inverse
maps given by canonical conjugation and the structure
projection. The condition on \(A\) concerns its
fibers over \(V(2)\); it does not require étaleness
at the other points.
\end{theorem}
~~~~

**Evidence**

~~~~text
\section{Automorphisms near canonical conjugation}
\label{nca:sec-near-conjugation}

We keep the presentation convention of cote~84,
\(A=R[u]/(u^2+bu+c)\). In this convention the canonical
conjugation is \(\sigma(u)=-b-u\). The calculations on
physical pages~35 and~39 give its possible scalar
translations. The intervening uniqueness statement retains
the nonidentity qualification written in the proposition
on page~36
\citep{Grothendieck84NearConjugationC7,
PriorNearConjugationEquationsC7,PriorQualifiedConjugationC7}.

\begin{theorem}[The qualified uniqueness of conjugation]
\label{nca:thm-qualified-uniqueness}
Let \(A\) be a quadratic algebra on a scheme \(X\)
whose fibers are étale at every point of
\(X_0=V(2)\). Among its algebra automorphisms inducing
\(-1\) on \(A/\mathcal O_X\), canonical conjugation
is the unique one that is nonidentity on each fiber
over \(X_0\). Within this family, identity on such a
fiber is equivalent to identity on some neighborhood
of that point. Consequently the same uniqueness holds
with the source's neighborhood formulation. Canonical
conjugation itself satisfies both qualifications.

These assertions are preserved by arbitrary base
change. The functor of qualified solutions is the
terminal \(X\)-functor, with the mutually inverse
maps given by canonical conjugation and the structure
projection. The condition on \(A\) concerns its
fibers over \(V(2)\); it does not require étaleness
at the other points.
\end{theorem}
~~~~

**Scope**  
What still holds: Proved qualified uniqueness for algebras etale along V(2), the exact fiber/germ/neighborhood equivalence, canonical nonidentity, terminal qualified functor and its affine inverse maps. The splitF2 identity is the explicit unqualified boundary and is not used to refute the qualified source proposition. Original corollary/transcript clause placement is recorded separately.

**Attribution**  
The original terminal corollary line ends after the minus-one quotient action; the supplied French transcript appends the nonidentity condition there. The text preserves the actual qualification and records this exact source/transcript placement boundary. Check events recorded: independent re-proof; targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL232

## T4-IV-SF-C84-ORIGINAL233

**Documented** · retained qualified source theorem with exact map comparison

Physical37--38 and40

*Version*  
Complete193-page primary PDF; historical assessments26November2026

**Reading or claim**

~~~~text
\subsubsection*{The transported reflection and its value-line frame}
\label{rnc:sf-reflection}
We read the complete original images and supplied
French transcriptions of cote~84 physical pages~37--38
and~40, folios~36--37 and~39
\citep{Grothendieck84ReflectionCovarianceC7}.
The source transports algebra conjugation through
the norm-frame map \(a\mapsto ae\) and writes
\(\sigma_e(x)=B_q(e,x)e-x\) after \(q(e)=1\).
Theorem~\ref{rnc:thm-reflection} follows that
explicit source method and proves its inverse
maps with the existing cyclic-frame matrix.
For a general value line, the exact formula is
\[
 \sigma_D(x)=q(e)^{-1}(B_q(e,x))e-x.
\]
The unit-scaling calculation proves its
independence of \(e\); the projective-chart
matrix proves that it is a morphism in \(D\).
The determinant, quotient action and canonical
conjugation identity are verified through the
same transport, with no division by \(2\)
\citep{IV233EarlierDossier}.

% READER-PARAGRAPH: errata
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The transported reflection and its value-line frame}
\label{rnc:sf-reflection}
We read the complete original images and supplied
French transcriptions of cote~84 physical pages~37--38
and~40, folios~36--37 and~39
\citep{Grothendieck84ReflectionCovarianceC7}.
The source transports algebra conjugation through
the norm-frame map \(a\mapsto ae\) and writes
\(\sigma_e(x)=B_q(e,x)e-x\) after \(q(e)=1\).
Theorem~\ref{rnc:thm-reflection} follows that
explicit source method and proves its inverse
maps with the existing cyclic-frame matrix.
For a general value line, the exact formula is
\[
 \sigma_D(x)=q(e)^{-1}(B_q(e,x))e-x.
\]
The unit-scaling calculation proves its
independence of \(e\); the projective-chart
matrix proves that it is a morphism in \(D\).
The determinant, quotient action and canonical
conjugation identity are verified through the
same transport, with no division by \(2\)
\citep{IV233EarlierDossier}.

% READER-PARAGRAPH: errata

\section{Reflections, determinant fibers and norm covariance}
\label{rnc:sec-reflections}

We follow the symmetry defined on cote~84 physical
pages~37--38 and its conjugation identity and covariance
on physical pages~40--42
\citep{Grothendieck84ReflectionCovarianceC7}.
We retain the determinant sign of the later proposition
and calculate the exact multiplier in the covariance
parenthesis.
Let \((E,J,q)\) be primitive binary-form data,
let \(A=A_q\), and let \(B_q\) denote the symmetric
polar form of \(q\).
Write \(P^*\) for the open of
\(\mathbb P_{\mathrm{lines}}(E)\) consisting of
line subbundles \(D\) for which
\(q|_D:D^{\otimes2}\to J\) is an isomorphism.

\begin{theorem}[The reflection of a nonisotropic line]
\label{rnc:thm-reflection}
For a local frame \(e\) of \(D\in P^*\), let
\(q(e)^{-1}:J\to\mathcal O_X\) be the inverse
of the value-line frame \(1\mapsto q(e)\).
The formula
\[
 \sigma_D(x)=q(e)^{-1}\bigl(B_q(e,x)\bigr)e-x                 \tag{1}
\]
is independent of the frame and defines a morphism
from \(P^*\) to the endomorphism bundle.
It is an involution preserving \(q\), fixes \(D\),
induces \(-1\) on \(E/D\), and has determinant \(-1\).
Its conjugation on the associated algebra is
\[
 \sigma_D a\sigma_D^{-1}=\bar a\qquad(a\in A).                \tag{2}
\]
All assertions commute with arbitrary base change.
\end{theorem}
~~~~

**Evidence**

~~~~text
\section{Reflections, determinant fibers and norm covariance}
\label{rnc:sec-reflections}

We follow the symmetry defined on cote~84 physical
pages~37--38 and its conjugation identity and covariance
on physical pages~40--42
\citep{Grothendieck84ReflectionCovarianceC7}.
We retain the determinant sign of the later proposition
and calculate the exact multiplier in the covariance
parenthesis.
Let \((E,J,q)\) be primitive binary-form data,
let \(A=A_q\), and let \(B_q\) denote the symmetric
polar form of \(q\).
Write \(P^*\) for the open of
\(\mathbb P_{\mathrm{lines}}(E)\) consisting of
line subbundles \(D\) for which
\(q|_D:D^{\otimes2}\to J\) is an isomorphism.

\begin{theorem}[The reflection of a nonisotropic line]
\label{rnc:thm-reflection}
For a local frame \(e\) of \(D\in P^*\), let
\(q(e)^{-1}:J\to\mathcal O_X\) be the inverse
of the value-line frame \(1\mapsto q(e)\).
The formula
\[
 \sigma_D(x)=q(e)^{-1}\bigl(B_q(e,x)\bigr)e-x                 \tag{1}
\]
is independent of the frame and defines a morphism
from \(P^*\) to the endomorphism bundle.
It is an involution preserving \(q\), fixes \(D\),
induces \(-1\) on \(E/D\), and has determinant \(-1\).
Its conjugation on the associated algebra is
\[
 \sigma_D a\sigma_D^{-1}=\bar a\qquad(a\in A).                \tag{2}
\]
All assertions commute with arbitrary base change.
\end{theorem}
~~~~

**Scope**  
What still holds: The actually read human source gives the norm-frame transport, polar reflection formula and normalizer identity. The current proof gives all inverse maps, frame independence, projective-chart morphism, determinant and arbitrary base change.

**Attribution**  
Check events recorded: independent re-proof; targeted proof check. The record names 4 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL233

## T4-IV-SF-C84-ORIGINAL234

**Documented** · retained qualified source theorem with exact map comparison

Physical38 and40--41

*Version*  
Complete193-page primary PDF; historical assessments26November2026

**Reading or claim**

~~~~text
\subsubsection*{The two determinant fibers in the successive formulations}
\label{rnc:sf-determinant-fibers}
The preliminary locus on physical page~38 uses
norm \(+1\) for the conjugating endomorphism.
The later proposition on physical pages~40--41
uses determinant \(-1\), and its margin states
Zariski local triviality
\citep{Grothendieck84ReflectionCovarianceC7}.
The exact intertwiner coordinates are
\[
 K=A c_e,\qquad \det(a c_e)=-N_A(a).
\]
Thus the determinant-minus-one locus is the
norm-one fiber in these coordinates and contains
the local section \(c_e\).
Corollary~\ref{rnc:cor-norm-intertwiners}
gives the action-pair map, inverse and cocycle.
This proves the later stated torsor assertion
at the recorded Zariski scope
\citep{IV234EarlierDossier}.

The preliminary determinant-plus-one locus is
the other specified norm fiber \(N_A(a)=-1\).
The comparison to the later locus is given
on \(R[z]/(z^2+1)\) by multiplication by \(z\),
with inverse multiplication by \(-z\).
The scalar determinant is \(z^2=-1\), and the
two composites multiply by \(-z^2=1\).
This records both source formulations together
with their exact comparison on the finite free cover.

% READER-PARAGRAPH: errata
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The two determinant fibers in the successive formulations}
\label{rnc:sf-determinant-fibers}
The preliminary locus on physical page~38 uses
norm \(+1\) for the conjugating endomorphism.
The later proposition on physical pages~40--41
uses determinant \(-1\), and its margin states
Zariski local triviality
\citep{Grothendieck84ReflectionCovarianceC7}.
The exact intertwiner coordinates are
\[
 K=A c_e,\qquad \det(a c_e)=-N_A(a).
\]
Thus the determinant-minus-one locus is the
norm-one fiber in these coordinates and contains
the local section \(c_e\).
Corollary~\ref{rnc:cor-norm-intertwiners}
gives the action-pair map, inverse and cocycle.
This proves the later stated torsor assertion
at the recorded Zariski scope
\citep{IV234EarlierDossier}.

The preliminary determinant-plus-one locus is
the other specified norm fiber \(N_A(a)=-1\).
The comparison to the later locus is given
on \(R[z]/(z^2+1)\) by multiplication by \(z\),
with inverse multiplication by \(-z\).
The scalar determinant is \(z^2=-1\), and the
two composites multiply by \(-z^2=1\).
This records both source formulations together
with their exact comparison on the finite free cover.

% READER-PARAGRAPH: errata

\section{Reflections, determinant fibers and norm covariance}
\label{rnc:sec-reflections}

We follow the symmetry defined on cote~84 physical
pages~37--38 and its conjugation identity and covariance
on physical pages~40--42
\citep{Grothendieck84ReflectionCovarianceC7}.
We retain the determinant sign of the later proposition
and calculate the exact multiplier in the covariance
parenthesis.
Let \((E,J,q)\) be primitive binary-form data,
let \(A=A_q\), and let \(B_q\) denote the symmetric
polar form of \(q\).
Write \(P^*\) for the open of
\(\mathbb P_{\mathrm{lines}}(E)\) consisting of
line subbundles \(D\) for which
\(q|_D:D^{\otimes2}\to J\) is an isomorphism.

\begin{corollary}[The determinant-minus-one intertwiner torsor]
\label{rnc:cor-norm-intertwiners}
Let \(K=\operatorname{Hom}_A(\bar E,E)\) be the
intertwiner line of
Theorem~\ref{qpa:thm-polar-intertwiner}, and put
\[
 T_A=\ker(N:A^\times\to\mathbb G_m),\qquad
 \Pi_-=\{\theta\in K:\det\theta=-1\}.
\]
The determinant condition makes each \(\theta\)
invertible. The sheaf \(\Pi_-\) is a Zariski
locally trivial \(T_A\)-torsor.
For an \(A\)-frame \(e\), its inverse coordinates are
\[
 T_A\longleftrightarrow\Pi_-,
 \qquad a\longmapsto a c_e,\quad
 \theta\longmapsto\theta(e)/e,
 \qquad c_e(ae)=\bar a e.                                    \tag{5}
\]
The left action-pair map and inverse are
\[
 (\theta,a)\longmapsto(\theta,a\theta),\qquad
 (\theta,\theta')\longmapsto
                  (\theta,\theta'\theta^{-1}).               \tag{6}
\]
Right multiplication by \(a\in T_A\) is left
multiplication by \(\bar a=a^{-1}\).

The determinant-plus-one locus has the frame equation
\[
 \Pi_+=\{a c_e:N_A(a)=-1\}.
\]
Over the finite free cover \(R[z]/(z^2+1)\),
the maps \(\theta\mapsto z\theta\) and
\(\eta\mapsto-z\eta\) are inverse equivariant
isomorphisms \(\Pi_-\leftrightarrow\Pi_+\).
\end{corollary}
~~~~

**Evidence**

~~~~text
\section{Reflections, determinant fibers and norm covariance}
\label{rnc:sec-reflections}

We follow the symmetry defined on cote~84 physical
pages~37--38 and its conjugation identity and covariance
on physical pages~40--42
\citep{Grothendieck84ReflectionCovarianceC7}.
We retain the determinant sign of the later proposition
and calculate the exact multiplier in the covariance
parenthesis.
Let \((E,J,q)\) be primitive binary-form data,
let \(A=A_q\), and let \(B_q\) denote the symmetric
polar form of \(q\).
Write \(P^*\) for the open of
\(\mathbb P_{\mathrm{lines}}(E)\) consisting of
line subbundles \(D\) for which
\(q|_D:D^{\otimes2}\to J\) is an isomorphism.

\begin{corollary}[The determinant-minus-one intertwiner torsor]
\label{rnc:cor-norm-intertwiners}
Let \(K=\operatorname{Hom}_A(\bar E,E)\) be the
intertwiner line of
Theorem~\ref{qpa:thm-polar-intertwiner}, and put
\[
 T_A=\ker(N:A^\times\to\mathbb G_m),\qquad
 \Pi_-=\{\theta\in K:\det\theta=-1\}.
\]
The determinant condition makes each \(\theta\)
invertible. The sheaf \(\Pi_-\) is a Zariski
locally trivial \(T_A\)-torsor.
For an \(A\)-frame \(e\), its inverse coordinates are
\[
 T_A\longleftrightarrow\Pi_-,
 \qquad a\longmapsto a c_e,\quad
 \theta\longmapsto\theta(e)/e,
 \qquad c_e(ae)=\bar a e.                                    \tag{5}
\]
The left action-pair map and inverse are
\[
 (\theta,a)\longmapsto(\theta,a\theta),\qquad
 (\theta,\theta')\longmapsto
                  (\theta,\theta'\theta^{-1}).               \tag{6}
\]
Right multiplication by \(a\in T_A\) is left
multiplication by \(\bar a=a^{-1}\).

The determinant-plus-one locus has the frame equation
\[
 \Pi_+=\{a c_e:N_A(a)=-1\}.
\]
Over the finite free cover \(R[z]/(z^2+1)\),
the maps \(\theta\mapsto z\theta\) and
\(\eta\mapsto-z\eta\) are inverse equivariant
isomorphisms \(\Pi_-\leftrightarrow\Pi_+\).
\end{corollary}
~~~~

**Scope**  
What still holds: The actual source gives the norm-one torsor and Zariski triviality. The compound corollary reuses the established intertwiner module, supplies every action inverse and transition, and relates the two successive determinant fibers by an explicit finite free cover and inverse scalar maps.

**Attribution**  
Check events recorded: independent re-proof; targeted proof check. The record names 4 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL234

## T4-IV-SF-C84-ORIGINAL213

**Documented** · counterexample with complete surviving repair

Physical4

*Version*  
Complete193-page primary PDF; historical assessments26November2026

**Reading or claim**

~~~~text
\subsubsection*{The monomial table, the fixed coefficients and the etale locus}
\label{fnt:sf-fano}
We read the complete original image of cote~84 physical
page~4, folio~3, and its full supplied French transcription
\citep{Grothendieck84FanoNormC7}.
The seven quadratic bases, seven quartic bases and
incidence table are retained through the explicit vector
and normal-vector assignments of
Theorem~\ref{fnt:thm-fano}.
The inverse indices recover the unique nonzero vector
or linear form. The dot-product test verifies every
listed incidence, including the row for \(B_2\).

We denote the three coefficients of the displayed
relations by \(c_i\). When the opening coefficient
symbols are written \(e_i\), the precise renaming is
the polynomial-ring isomorphism
\[
 \mathbb Z[e_1,e_2,e_3]\longrightarrow
       \mathbb Z[c_1,c_2,c_3],\qquad e_i\longmapsto c_i,
\]
with inverse \(c_i\mapsto e_i\). Sending \(u_i\) to
\(u_i\) then identifies the corresponding presented
algebras after this coefficient change.
No inference about an uncertain letter is needed
for the multiplication calculation.

The source equates invertible coefficients with
etaleness in the lower tensor-product line.
The proof gives the exact diagonal map for
\(B_0\otimes B'_0\to A\), whose nontrivial coefficients
are \(c_2c_3,c_1c_3,c_1c_2\).
Their inverses prove the coefficient-unit criterion.
The discriminants of the original quadratic factors
are \(-4c_i\), which also require \(2\) to be a unit.
The manuscript's fixed-algebra descriptions are compared
by the actual inclusion
\[
 A_{K^\perp}\hookrightarrow A^K
   =A_{K^\perp}\oplus
        \bigoplus_{v\notin K^\perp}\operatorname{Ann}_R(2)m_v.
\]
Over \(\mathbb F_2\) with all \(c_i=1\), this formula
and the complete diagonal map compute the discrepancy,
the surviving multiplication isomorphism and the
non-etaleness. These calculations verify the earlier
dossier's stated characteristic scope
\citep{IV213EarlierDossier}.

% READER-PARAGRAPH: errata
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The monomial table, the fixed coefficients and the etale locus}
\label{fnt:sf-fano}
We read the complete original image of cote~84 physical
page~4, folio~3, and its full supplied French transcription
\citep{Grothendieck84FanoNormC7}.
The seven quadratic bases, seven quartic bases and
incidence table are retained through the explicit vector
and normal-vector assignments of
Theorem~\ref{fnt:thm-fano}.
The inverse indices recover the unique nonzero vector
or linear form. The dot-product test verifies every
listed incidence, including the row for \(B_2\).

We denote the three coefficients of the displayed
relations by \(c_i\). When the opening coefficient
symbols are written \(e_i\), the precise renaming is
the polynomial-ring isomorphism
\[
 \mathbb Z[e_1,e_2,e_3]\longrightarrow
       \mathbb Z[c_1,c_2,c_3],\qquad e_i\longmapsto c_i,
\]
with inverse \(c_i\mapsto e_i\). Sending \(u_i\) to
\(u_i\) then identifies the corresponding presented
algebras after this coefficient change.
No inference about an uncertain letter is needed
for the multiplication calculation.

The source equates invertible coefficients with
etaleness in the lower tensor-product line.
The proof gives the exact diagonal map for
\(B_0\otimes B'_0\to A\), whose nontrivial coefficients
are \(c_2c_3,c_1c_3,c_1c_2\).
Their inverses prove the coefficient-unit criterion.
The discriminants of the original quadratic factors
are \(-4c_i\), which also require \(2\) to be a unit.
The manuscript's fixed-algebra descriptions are compared
by the actual inclusion
\[
 A_{K^\perp}\hookrightarrow A^K
   =A_{K^\perp}\oplus
        \bigoplus_{v\notin K^\perp}\operatorname{Ann}_R(2)m_v.
\]
Over \(\mathbb F_2\) with all \(c_i=1\), this formula
and the complete diagonal map compute the discrepancy,
the surviving multiplication isomorphism and the
non-etaleness. These calculations verify the earlier
dossier's stated characteristic scope
\citep{IV213EarlierDossier}.

% READER-PARAGRAPH: errata

\subsection{The fourteen subalgebras and their incidence maps}

Let \(R\ne0\) be a commutative ring, and put
\[
 A=\bigotimes_{i=1}^{3}R[u_i]/(u_i^2+c_i),\qquad
 V=\mathbb F_2^3,\qquad
 m_v=\prod_{i=1}^{3}u_i^{v_i}.
\]
The eight \(m_v\) form an \(R\)-basis of \(A\). For a vector
subspace \(H\le V\), write
\[
 A_H=\bigoplus_{h\in H}Rm_h\ \subset A.
\]
The source's quadratic subalgebra names are fixed by the
following table. The last column also records the normal
vector defining the quartic algebra with the corresponding
primed name.
\[
\begin{array}{c|c|c}
 \text{quadratic name}&v&\text{quartic name and normal}\\ \hline
 A_1&100&A'_1:\ 100\\
 A_2&010&A'_2:\ 010\\
 A_3&001&A'_3:\ 001\\
 B_1&011&B'_1:\ 011\\
 B_2&101&B'_2:\ 101\\
 B_3&110&B'_3:\ 110\\
 B_0&111&B'_0:\ 111
\end{array}                                                     \tag{1}
\]
Thus the quadratic algebra in a row is
\(A_{\langle v\rangle}\), while its primed name denotes
\(A_{\ker(v\cdot-)}\). These two assignments use the
specified dot product on \(V\).

\begin{theorem}[Monomial incidence and exact fixed modules]
\label{fnt:thm-fano}
The modules \(A_H\) are subalgebras, with multiplication
\[
 m_vm_w=\left(\prod_{\{i:v_i=w_i=1\}}(-c_i)\right)m_{v+w}.
                                                               \tag{2}
\]
The seven nonzero vectors give seven distinct rank-two
subalgebras, and the seven nonzero linear forms give seven
distinct rank-four subalgebras. Their containment is exactly
\[
 A_{\langle v\rangle}\subset A_{\ker(a\cdot-)}
       \quad\Longleftrightarrow\quad a\cdot v=0.                 \tag{3}
\]
Each quadratic algebra belongs to three of these quartic
algebras, and each quartic algebra contains three of these
quadratic algebras.

Let \(G=V\) act on \(A\) by the sign automorphisms
\(\sigma_s(m_v)=(-1)^{s\cdot v}m_v\).
For every subgroup \(K\le G\), its exact fixed module is
\[
 A^K=
 \bigoplus_{v\in K^\perp}Rm_v
 \ \oplus\
 \bigoplus_{v\notin K^\perp}\operatorname{Ann}_R(2)m_v.
                                                               \tag{4}
\]
The inclusion of \(A_{K^\perp}\) in this module is the
identity on its displayed monomial summands.

Multiplication gives an isomorphism
\[
 A_i\otimes A'_i\longrightarrow A
                                                               \tag{5}
\]
for each \(i\), with no coefficient inverted.
Multiplication also gives
\[
 B_0\otimes B'_0\longrightarrow A,                              \tag{6}
\]
and this map is an isomorphism exactly when all three
\(c_i\) are units. All three original quadratic factors are
etale exactly when \(2,c_1,c_2,c_3\) are units.
The monomial tensor maps and their displayed inverses
commute with coefficient base change on their unit loci.
The index-recovery and incidence identifications are
preserved for nonzero coefficient targets.
\end{theorem}
~~~~

**Evidence**

~~~~text
\subsection{The fourteen subalgebras and their incidence maps}

Let \(R\ne0\) be a commutative ring, and put
\[
 A=\bigotimes_{i=1}^{3}R[u_i]/(u_i^2+c_i),\qquad
 V=\mathbb F_2^3,\qquad
 m_v=\prod_{i=1}^{3}u_i^{v_i}.
\]
The eight \(m_v\) form an \(R\)-basis of \(A\). For a vector
subspace \(H\le V\), write
\[
 A_H=\bigoplus_{h\in H}Rm_h\ \subset A.
\]
The source's quadratic subalgebra names are fixed by the
following table. The last column also records the normal
vector defining the quartic algebra with the corresponding
primed name.
\[
\begin{array}{c|c|c}
 \text{quadratic name}&v&\text{quartic name and normal}\\ \hline
 A_1&100&A'_1:\ 100\\
 A_2&010&A'_2:\ 010\\
 A_3&001&A'_3:\ 001\\
 B_1&011&B'_1:\ 011\\
 B_2&101&B'_2:\ 101\\
 B_3&110&B'_3:\ 110\\
 B_0&111&B'_0:\ 111
\end{array}                                                     \tag{1}
\]
Thus the quadratic algebra in a row is
\(A_{\langle v\rangle}\), while its primed name denotes
\(A_{\ker(v\cdot-)}\). These two assignments use the
specified dot product on \(V\).

\begin{theorem}[Monomial incidence and exact fixed modules]
\label{fnt:thm-fano}
The modules \(A_H\) are subalgebras, with multiplication
\[
 m_vm_w=\left(\prod_{\{i:v_i=w_i=1\}}(-c_i)\right)m_{v+w}.
                                                               \tag{2}
\]
The seven nonzero vectors give seven distinct rank-two
subalgebras, and the seven nonzero linear forms give seven
distinct rank-four subalgebras. Their containment is exactly
\[
 A_{\langle v\rangle}\subset A_{\ker(a\cdot-)}
       \quad\Longleftrightarrow\quad a\cdot v=0.                 \tag{3}
\]
Each quadratic algebra belongs to three of these quartic
algebras, and each quartic algebra contains three of these
quadratic algebras.

Let \(G=V\) act on \(A\) by the sign automorphisms
\(\sigma_s(m_v)=(-1)^{s\cdot v}m_v\).
For every subgroup \(K\le G\), its exact fixed module is
\[
 A^K=
 \bigoplus_{v\in K^\perp}Rm_v
 \ \oplus\
 \bigoplus_{v\notin K^\perp}\operatorname{Ann}_R(2)m_v.
                                                               \tag{4}
\]
The inclusion of \(A_{K^\perp}\) in this module is the
identity on its displayed monomial summands.

Multiplication gives an isomorphism
\[
 A_i\otimes A'_i\longrightarrow A
                                                               \tag{5}
\]
for each \(i\), with no coefficient inverted.
Multiplication also gives
\[
 B_0\otimes B'_0\longrightarrow A,                              \tag{6}
\]
and this map is an isomorphism exactly when all three
\(c_i\) are units. All three original quadratic factors are
etale exactly when \(2,c_1,c_2,c_3\) are units.
The monomial tensor maps and their displayed inverses
commute with coefficient base change on their unit loci.
The index-recovery and incidence identifications are
preserved for nonzero coefficient targets.
\end{theorem}
~~~~

**Scope**  
What still holds: The exact seven-plus-seven indexing, incidence table, fixed-module annihilator summands, diagonal product map and inverse, unit criterion and characteristic-two computation are proved. The already verified discriminant criterion is reused with its original human attribution. The full compound scope is current work; the literal monomial arrangement is Grothendieck’s.

**Attribution**  
Individual clocks not separately retained. The E target in the first display on physical 9 and the omitted dual decoration in paragraph 1.3 on physical 10 are confirmed in enlarged original images. Check events recorded: independent re-proof; targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL213

## T4-IV-SF-C84-ORIGINAL235

**Documented** · bounded missing covariance denominator with exact surviving source formula

Physical42

*Version*  
Complete193-page primary PDF; historical assessments26November2026

**Reading or claim**

~~~~text
\subsubsection*{The covariance parenthesis and its norm denominator}
\label{rnc:sf-covariance}
We read the complete original image and supplied
French transcription of physical page~42,
folio~41 \citep{Grothendieck84ReflectionCovarianceC7}.
Its main covariance formula is
\(f(uD)=(u/\bar u)f(D)\) for \(u\in A^\times\).
The inserted parenthesis writes the right
multiplier \(\bar u^2\), before the subsequent
restriction to the norm-one group.
The full comparison proved in
Theorem~\ref{rnc:thm-covariance} is
\[
 (u/\bar u)f(D)
 =f(D)(\bar u/u)
 =f(D)\bar u^2/N_A(u).
\]
The stated norm-one restriction makes the last
denominator \(1\), and gives the square map
printed at the bottom of the source page.

For \(A=\mathbb Q\times\mathbb Q\), \(q(X,Y)=XY\),
and \(D=\mathbb Q(1,1)\), the reflection is
\(S=(\begin{smallmatrix}0&1\\1&0\end{smallmatrix})\).
The scalar unit \(u=2\) preserves the line and
has norm \(4\). Hence \(f(2D)=S\), while the
unqualified parenthetical expression is \(4S\),
with nonzero defect \(3S\).
This verifies the earlier dossier's scalar
counterexample through the explicit canonical
algebra isomorphism as well
\citep{IV235EarlierDossier}.
The same theorem supplies both inverse maps
between nonisotropic lines and
\(A^\times/\mathbb G_m\), and identifies the
reflection map with conjugation division.
Its characteristic-two dual-number calculation
specifies the constant reflection map and the
norm-one point outside its image on every
faithfully flat cover.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The covariance parenthesis and its norm denominator}
\label{rnc:sf-covariance}
We read the complete original image and supplied
French transcription of physical page~42,
folio~41 \citep{Grothendieck84ReflectionCovarianceC7}.
Its main covariance formula is
\(f(uD)=(u/\bar u)f(D)\) for \(u\in A^\times\).
The inserted parenthesis writes the right
multiplier \(\bar u^2\), before the subsequent
restriction to the norm-one group.
The full comparison proved in
Theorem~\ref{rnc:thm-covariance} is
\[
 (u/\bar u)f(D)
 =f(D)(\bar u/u)
 =f(D)\bar u^2/N_A(u).
\]
The stated norm-one restriction makes the last
denominator \(1\), and gives the square map
printed at the bottom of the source page.

For \(A=\mathbb Q\times\mathbb Q\), \(q(X,Y)=XY\),
and \(D=\mathbb Q(1,1)\), the reflection is
\(S=(\begin{smallmatrix}0&1\\1&0\end{smallmatrix})\).
The scalar unit \(u=2\) preserves the line and
has norm \(4\). Hence \(f(2D)=S\), while the
unqualified parenthetical expression is \(4S\),
with nonzero defect \(3S\).
This verifies the earlier dossier's scalar
counterexample through the explicit canonical
algebra isomorphism as well
\citep{IV235EarlierDossier}.
The same theorem supplies both inverse maps
between nonisotropic lines and
\(A^\times/\mathbb G_m\), and identifies the
reflection map with conjugation division.
Its characteristic-two dual-number calculation
specifies the constant reflection map and the
norm-one point outside its image on every
faithfully flat cover.

\section{Reflections, determinant fibers and norm covariance}
\label{rnc:sec-reflections}

We follow the symmetry defined on cote~84 physical
pages~37--38 and its conjugation identity and covariance
on physical pages~40--42
\citep{Grothendieck84ReflectionCovarianceC7}.
We retain the determinant sign of the later proposition
and calculate the exact multiplier in the covariance
parenthesis.
Let \((E,J,q)\) be primitive binary-form data,
let \(A=A_q\), and let \(B_q\) denote the symmetric
polar form of \(q\).
Write \(P^*\) for the open of
\(\mathbb P_{\mathrm{lines}}(E)\) consisting of
line subbundles \(D\) for which
\(q|_D:D^{\otimes2}\to J\) is an isomorphism.

\begin{theorem}[Reflection covariance and the exact norm denominator]
\label{rnc:thm-covariance}
The map \(f:P^*\to\Pi_-\), \(D\mapsto\sigma_D\),
satisfies
\[
\begin{split}
 f(uD)&=u f(D)u^{-1}
       =(u/\bar u)f(D)\\
      &=f(D)(\bar u/u)
       =f(D)\bar u^{\,2}/N_A(u)
             \qquad(u\in A^\times).
\end{split}                                                     \tag{7}
\]
On the norm-one group these multipliers become
\(u^2\) on the left and \(\bar u^2\) on the right.
The denominator in the last expression of (7)
is required for general units.

In an \(A\)-frame \(e\), the inverse sheaf maps
\[
\begin{split}
 A^\times/\mathbb G_m&\longleftrightarrow P^*,\\
 [u]&\longmapsto\mathcal O_X(ue),\\
 D=\mathcal O_Xx&\longmapsto[\theta_e^{-1}(x)]
\end{split}                                                     \tag{8}
\]
identify \(f\), using (5), with the actual group map
\[
 [u]\longmapsto u/\bar u.                                      \tag{9}
\]
For the characteristic-two dual numbers, every
reflection in (1) is the identity; under the
explicit coordinates
\[
 T_A\simeq\mu_2\times\mathbb G_a,\qquad
 (a,t)\longleftrightarrow a(1+t\epsilon),
\]
the point \(1+\epsilon\) is outside the image
of (9), including after every faithfully flat
base change from the nonzero field.
All the displayed maps commute with arbitrary
base change.
\end{theorem}
~~~~

**Evidence**

~~~~text
\section{Reflections, determinant fibers and norm covariance}
\label{rnc:sec-reflections}

We follow the symmetry defined on cote~84 physical
pages~37--38 and its conjugation identity and covariance
on physical pages~40--42
\citep{Grothendieck84ReflectionCovarianceC7}.
We retain the determinant sign of the later proposition
and calculate the exact multiplier in the covariance
parenthesis.
Let \((E,J,q)\) be primitive binary-form data,
let \(A=A_q\), and let \(B_q\) denote the symmetric
polar form of \(q\).
Write \(P^*\) for the open of
\(\mathbb P_{\mathrm{lines}}(E)\) consisting of
line subbundles \(D\) for which
\(q|_D:D^{\otimes2}\to J\) is an isomorphism.

\begin{theorem}[Reflection covariance and the exact norm denominator]
\label{rnc:thm-covariance}
The map \(f:P^*\to\Pi_-\), \(D\mapsto\sigma_D\),
satisfies
\[
\begin{split}
 f(uD)&=u f(D)u^{-1}
       =(u/\bar u)f(D)\\
      &=f(D)(\bar u/u)
       =f(D)\bar u^{\,2}/N_A(u)
             \qquad(u\in A^\times).
\end{split}                                                     \tag{7}
\]
On the norm-one group these multipliers become
\(u^2\) on the left and \(\bar u^2\) on the right.
The denominator in the last expression of (7)
is required for general units.

In an \(A\)-frame \(e\), the inverse sheaf maps
\[
\begin{split}
 A^\times/\mathbb G_m&\longleftrightarrow P^*,\\
 [u]&\longmapsto\mathcal O_X(ue),\\
 D=\mathcal O_Xx&\longmapsto[\theta_e^{-1}(x)]
\end{split}                                                     \tag{8}
\]
identify \(f\), using (5), with the actual group map
\[
 [u]\longmapsto u/\bar u.                                      \tag{9}
\]
For the characteristic-two dual numbers, every
reflection in (1) is the identity; under the
explicit coordinates
\[
 T_A\simeq\mu_2\times\mathbb G_a,\qquad
 (a,t)\longleftrightarrow a(1+t\epsilon),
\]
the point \(1+\epsilon\) is outside the image
of (9), including after every faithfully flat
base change from the nonzero field.
All the displayed maps commute with arbitrary
base change.
\end{theorem}
~~~~

**Scope**  
What still holds: The main source covariance and later norm-one square are correct and credited. The inserted unrestricted right square lacks the proved norm denominator, with explicit split-algebra scalar counterexample. The compound theorem adds complete projective quotient inverses, the exact norm-quotient comparison and the characteristic-two reflection fiber.

**Attribution**  
Check events recorded: independent re-proof; targeted proof check. The record names 4 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL235

## T4-IV-SF-C84-ORIGINAL236

**Documented** · retained source construction with precise inverse maps and scope

Physical44

*Version*  
Complete193-page primary PDF; historical assessments26November2026

**Reading or claim**

~~~~text
\subsubsection*{Trace, norm, and discriminant with their dual frames}
\label{dpr:sf-trace-data}
Cote~84, physical page~44, folio~43, displays
\(\delta=T^2-4N\) and \(\delta=(x'-x'')^2\).
Physical page~46, folio~45, defines the admissible dual polynomial;
page~48, folio~47, gives its conjugation and trace parity
\citep{Grothendieck84DiscriminantParityC7,
PriorQuadraticTraceDataC7}.
We retain the established trace, norm, conjugation, and discriminant
results through the inverse dual-frame maps on
p.~\pageref{dpr:case-trace-data}. This introduces no second formal
claim for those formulas. The manuscript receives credit for the
source construction; the earlier named calculations remain credited
through their supplied record and were not rerun here.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{Trace, norm, and discriminant with their dual frames}
\label{dpr:sf-trace-data}
Cote~84, physical page~44, folio~43, displays
\(\delta=T^2-4N\) and \(\delta=(x'-x'')^2\).
Physical page~46, folio~45, defines the admissible dual polynomial;
page~48, folio~47, gives its conjugation and trace parity
\citep{Grothendieck84DiscriminantParityC7,
PriorQuadraticTraceDataC7}.
We retain the established trace, norm, conjugation, and discriminant
results through the inverse dual-frame maps on
p.~\pageref{dpr:case-trace-data}. This introduces no second formal
claim for those formulas. The manuscript receives credit for the
source construction; the earlier named calculations remain credited
through their supplied record and were not rerun here.

\section{Discriminant, parity, and reconstruction}
\label{dpr:sec-reconstruction}

We use the trace and norm of multiplication in a quadratic algebra.
The dual form on physical pages~46--47 of cote~84 fixes the sign needed
for the reconstruction on pages~48--50
\citep{Grothendieck84DiscriminantParityC7,
PriorQuadraticTraceDataC7,PriorDualPolarSignC7,
PriorParityReconstructionC7,PriorCongruenceRootsC7}.
The affine reconstruction and the negative polar identity also occur in
\citet[Theorems~46.2--46.3]{Hua2026}. We give the maps on a scheme,
including the inverse on morphisms. The valid-triple classification in
the supplied April~2024 version of \citet{DallaportaTypeClassification2024C7}
provides a human comparison for this construction.

\subsection{The retained trace and discriminant maps}
\label{dpr:case-trace-data}
For a finite locally free quadratic algebra \(A\), put
\[
 E=A^\vee,\qquad \psi(x)=x(1),\qquad
 D=A/\mathcal O,\qquad L=D^\vee=\ker\psi.
\]
We identify the last two descriptions of \(L\) by composition with the
quotient \(A\to D\); the inverse factors a functional vanishing on
\(1\) through that quotient. Locally \(1\) extends to a basis:
its image in each residual algebra is nonzero, and hence is a unimodular
vector in a local free module. Thus \(D\) and \(L\) are invertible.

We retain the trace, norm, conjugation, and generator transformations
already established in Theorems~\ref{cfa:thm-canonical-algebra} and
\ref{cfa:thm-frame-change}, Proposition~\ref{cwm:prop-discriminant-line},
and Theorem~\ref{nca:thm-parameters}. In the convention
\(A=R[u]/(u^2+bu+c)\), with dual basis \((e_0,e_1)\), their exact
expressions are
\begin{equation}
 \begin{aligned}
 T&=2e_0-be_1,&
 N&=e_0^2-be_0e_1+ce_1^2,\\
 \sigma(u)&=-b-u,&
 \delta&=T^2-4N=(b^2-4c)e_1^2\in L^{\otimes2}.
 \end{aligned}
 \label{dpr:eq-trace-data}
\end{equation}
Here the regular multiplication matrix of \(a+du\) is
\(\left(\begin{smallmatrix}a&-cd\\d&a-bd\end{smallmatrix}\right)\),
so its trace and determinant give the displayed formulas without a
choice of a scalar square root. For \(u'=r+su\), \(s\in R^\times\),
the exact basis maps are
\[
 e_0'=e_0-rs^{-1}e_1,\qquad e_1'=s^{-1}e_1,
 \qquad u=s^{-1}(u'-r).
\]
Together with
\[
 b'=sb-2r,\qquad c'=r^2-sbr+s^2c,
 \qquad b'^2-4c'=s^2(b^2-4c),
\]
these identify both sides of \eqref{dpr:eq-trace-data} on overlaps.
This paragraph uses those proved maps; it adds no second classification
of trace or norm.

\subsection{The sign of the dual polar form}
~~~~

**Evidence**

~~~~text
\section{Discriminant, parity, and reconstruction}
\label{dpr:sec-reconstruction}

We use the trace and norm of multiplication in a quadratic algebra.
The dual form on physical pages~46--47 of cote~84 fixes the sign needed
for the reconstruction on pages~48--50
\citep{Grothendieck84DiscriminantParityC7,
PriorQuadraticTraceDataC7,PriorDualPolarSignC7,
PriorParityReconstructionC7,PriorCongruenceRootsC7}.
The affine reconstruction and the negative polar identity also occur in
\citet[Theorems~46.2--46.3]{Hua2026}. We give the maps on a scheme,
including the inverse on morphisms. The valid-triple classification in
the supplied April~2024 version of \citet{DallaportaTypeClassification2024C7}
provides a human comparison for this construction.

\subsection{The retained trace and discriminant maps}
\label{dpr:case-trace-data}
For a finite locally free quadratic algebra \(A\), put
\[
 E=A^\vee,\qquad \psi(x)=x(1),\qquad
 D=A/\mathcal O,\qquad L=D^\vee=\ker\psi.
\]
We identify the last two descriptions of \(L\) by composition with the
quotient \(A\to D\); the inverse factors a functional vanishing on
\(1\) through that quotient. Locally \(1\) extends to a basis:
its image in each residual algebra is nonzero, and hence is a unimodular
vector in a local free module. Thus \(D\) and \(L\) are invertible.

We retain the trace, norm, conjugation, and generator transformations
already established in Theorems~\ref{cfa:thm-canonical-algebra} and
\ref{cfa:thm-frame-change}, Proposition~\ref{cwm:prop-discriminant-line},
and Theorem~\ref{nca:thm-parameters}. In the convention
\(A=R[u]/(u^2+bu+c)\), with dual basis \((e_0,e_1)\), their exact
expressions are
\begin{equation}
 \begin{aligned}
 T&=2e_0-be_1,&
 N&=e_0^2-be_0e_1+ce_1^2,\\
 \sigma(u)&=-b-u,&
 \delta&=T^2-4N=(b^2-4c)e_1^2\in L^{\otimes2}.
 \end{aligned}
 \label{dpr:eq-trace-data}
\end{equation}
Here the regular multiplication matrix of \(a+du\) is
\(\left(\begin{smallmatrix}a&-cd\\d&a-bd\end{smallmatrix}\right)\),
so its trace and determinant give the displayed formulas without a
choice of a scalar square root. For \(u'=r+su\), \(s\in R^\times\),
the exact basis maps are
\[
 e_0'=e_0-rs^{-1}e_1,\qquad e_1'=s^{-1}e_1,
 \qquad u=s^{-1}(u'-r).
\]
Together with
\[
 b'=sb-2r,\qquad c'=r^2-sbr+s^2c,
 \qquad b'^2-4c'=s^2(b^2-4c),
\]
these identify both sides of \eqref{dpr:eq-trace-data} on overlaps.
This paragraph uses those proved maps; it adds no second classification
of trace or norm.

\subsection{The sign of the dual polar form}
~~~~

**Scope**  
What still holds: Proved by exact reuse of canonical trace, determinant norm, conjugation, discriminant and affine generator maps; explicit dual frames and inverse supplied. No new formal or independent proof event.

**Attribution**  
Its later Q corresponds to -N is legible.48 square-lift congruence,49 explicit2-regular hypothesis and50 inverse x=(T+z)/2 plus both cancellations are actually viewed. No full-image reading of45 or other unlisted pages is claimed. Check events recorded: independent re-proof; targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL236

## T4-IV-SF-C84-ORIGINAL247

**Documented** · retained source construction with complete inverse maps and precise value line

Physical44/46/59--63

*Version*  
Complete193-page primary PDF; historical assessments26November2026

**Reading or claim**

~~~~text
\subsubsection*{Grothendieck: the affine equivalence and its value line}
\label{aqe:sf-four-groupoids}
We read the complete original images and supplied French
transcriptions of cote84, physical pages44,46,59--63,
for the four descriptions in Original247
\citep{Grothendieck84AffineQuadraticC7,IV247EarlierDossier}.
Page46 gives the affine triple and its zero scheme;
pages59--63 give the normed-unit and extension
constructions and the origin formulas. We retain the
unit-and-norm reconstruction already proved in
Theorem~\ref{cfa:thm-canonical-algebra}.
Theorem~\ref{aqe:thm-four-groupoids} supplies the complete
inverse maps, arrow compositions, descent matrices and
base-change comparisons for all four groupoids.
These additional proofs are credited to GPT-6 Astra
(OpenAI), ChatGPT Pro mode.

The last sentence of page46 describes the polynomial
as a structural-sheaf section on the affine bundle.
Its exact global value is the pulled-back line
\(p^*L^{\otimes2}\), where \(p:P\to S\).
In a frame \(\ell\), write \(Q=q\ell^2\). For the new
frame \(\ell'=a\ell\), with \(a\) invertible, its scalar
function is \(q'=a^{-2}q\), with inverse \(q=a^2q'\).
Thus the local zero ideals \((q')\) and \((q)\) are
equal and glue to the zero scheme of the line-valued
section. The character maps and their inverses in the
theorem give the precise comparison with the quadratic
cover. This repair retains the value line with its
actual local frame changes.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{Grothendieck: the affine equivalence and its value line}
\label{aqe:sf-four-groupoids}
We read the complete original images and supplied French
transcriptions of cote84, physical pages44,46,59--63,
for the four descriptions in Original247
\citep{Grothendieck84AffineQuadraticC7,IV247EarlierDossier}.
Page46 gives the affine triple and its zero scheme;
pages59--63 give the normed-unit and extension
constructions and the origin formulas. We retain the
unit-and-norm reconstruction already proved in
Theorem~\ref{cfa:thm-canonical-algebra}.
Theorem~\ref{aqe:thm-four-groupoids} supplies the complete
inverse maps, arrow compositions, descent matrices and
base-change comparisons for all four groupoids.
These additional proofs are credited to GPT-6 Astra
(OpenAI), ChatGPT Pro mode.

The last sentence of page46 describes the polynomial
as a structural-sheaf section on the affine bundle.
Its exact global value is the pulled-back line
\(p^*L^{\otimes2}\), where \(p:P\to S\).
In a frame \(\ell\), write \(Q=q\ell^2\). For the new
frame \(\ell'=a\ell\), with \(a\) invertible, its scalar
function is \(q'=a^{-2}q\), with inverse \(q=a^2q'\).
Thus the local zero ideals \((q')\) and \((q)\) are
equal and glue to the zero scheme of the line-valued
section. The character maps and their inverses in the
theorem give the precise comparison with the quadratic
cover. This repair retains the value line with its
actual local frame changes.

\section{Affine quadratic polynomials and their homogeneous extensions}
\label{aqe:sec-affine-quadratic}

We work over a scheme \(S\), and all modules in this section are
\(\mathcal O_S\)-modules. For an invertible module \(L\), the square
of a section of \(L\) takes its value in \(L^{\otimes2}\).
An affine quadratic polynomial on an \(L\)-torsor means a polynomial
law whose expression in an affine coordinate has quadratic
coefficient the identity of \(L^{\otimes2}\). In particular, we
retain its linear and constant coefficients, including over bases
with \(2\)-torsion. All arrows in the following four groupoids are
isomorphisms.

\begin{theorem}[Four explicit quadratic groupoids]
\label{aqe:thm-four-groupoids}
There are equivalences, commuting with arbitrary base change,
between the following groupoids:
\begin{enumerate}
\item quadratic locally free algebras \(A\);
\item rank-two locally free modules \(A\), quadratic forms
 \(N:A\to\mathcal O_S\), and sections \(e\) with \(N(e)=1\),
 with arrows the isometries carrying \(e\) to \(e'\);
\item invertible modules \(L\), additive fppf \(L\)-torsors \(P\),
 and affine quadratic polynomials \(Q:P\to L^{\otimes2}\)
 with quadratic part \(u\mapsto u^2\);
\item exact rows
 \[
 0\longrightarrow L\xrightarrow{i}E
   \xrightarrow{\psi}\mathcal O_S\longrightarrow0
 \]
 with \(L\) invertible and a homogeneous quadratic form
 \(Q:E\to L^{\otimes2}\) satisfying \(Q(iu)=u^2\).
\end{enumerate}
In the last groupoid, an arrow is a pair of isomorphisms
\((g,F):(L,E)\to(L',E')\) with \(Fi=i'g\),
\(\psi'F=\psi\), and \(Q'F=g^{\otimes2}Q\). In the affine
groupoid it is an affine isomorphism \(F:P\to P'\) with linear
part \(g:L\to L'\) and the same polynomial identity.

The algebra gives
\[
 E=A^\vee,\qquad
 \psi(f)=f(1),\qquad
 L=(A/\mathcal O_S1)^\vee,\qquad P=\psi^{-1}(1).
\]
The passage between the affine and homogeneous polynomials is
restriction to \(P\) and homogenization. For a local origin
\(x_0\in P\), write
\[
 Q(x_0+u)=u^2+bu+c,\qquad b\in L,\quad c\in L^{\otimes2}.
 \tag{1}
\]
Then
\[
 Q(sx_0+u)=u^2+sbu+s^2c,\qquad
 T=2x_0-b,\qquad N=x_0^2-bx_0+c\in\operatorname{Sym}^2E.
 \tag{2}
\]
Here \(T\) and \(N\) are independent of \(x_0\), and the algebra
is recovered on \(A=E^\vee\) with unit \(\psi\) and norm \(N\).
In a frame of \(L\), its generator \(u_A\), dual to that frame,
satisfies
\[
 u_A^2+b u_A+c=0. \tag{3}
\]
The zero scheme of \(Q\) on \(P\) is the corresponding quadratic
cover, through evaluation of algebra characters.
\end{theorem}
~~~~

**Evidence**

~~~~text
\section{Affine quadratic polynomials and their homogeneous extensions}
\label{aqe:sec-affine-quadratic}

We work over a scheme \(S\), and all modules in this section are
\(\mathcal O_S\)-modules. For an invertible module \(L\), the square
of a section of \(L\) takes its value in \(L^{\otimes2}\).
An affine quadratic polynomial on an \(L\)-torsor means a polynomial
law whose expression in an affine coordinate has quadratic
coefficient the identity of \(L^{\otimes2}\). In particular, we
retain its linear and constant coefficients, including over bases
with \(2\)-torsion. All arrows in the following four groupoids are
isomorphisms.

\begin{theorem}[Four explicit quadratic groupoids]
\label{aqe:thm-four-groupoids}
There are equivalences, commuting with arbitrary base change,
between the following groupoids:
\begin{enumerate}
\item quadratic locally free algebras \(A\);
\item rank-two locally free modules \(A\), quadratic forms
 \(N:A\to\mathcal O_S\), and sections \(e\) with \(N(e)=1\),
 with arrows the isometries carrying \(e\) to \(e'\);
\item invertible modules \(L\), additive fppf \(L\)-torsors \(P\),
 and affine quadratic polynomials \(Q:P\to L^{\otimes2}\)
 with quadratic part \(u\mapsto u^2\);
\item exact rows
 \[
 0\longrightarrow L\xrightarrow{i}E
   \xrightarrow{\psi}\mathcal O_S\longrightarrow0
 \]
 with \(L\) invertible and a homogeneous quadratic form
 \(Q:E\to L^{\otimes2}\) satisfying \(Q(iu)=u^2\).
\end{enumerate}
In the last groupoid, an arrow is a pair of isomorphisms
\((g,F):(L,E)\to(L',E')\) with \(Fi=i'g\),
\(\psi'F=\psi\), and \(Q'F=g^{\otimes2}Q\). In the affine
groupoid it is an affine isomorphism \(F:P\to P'\) with linear
part \(g:L\to L'\) and the same polynomial identity.

The algebra gives
\[
 E=A^\vee,\qquad
 \psi(f)=f(1),\qquad
 L=(A/\mathcal O_S1)^\vee,\qquad P=\psi^{-1}(1).
\]
The passage between the affine and homogeneous polynomials is
restriction to \(P\) and homogenization. For a local origin
\(x_0\in P\), write
\[
 Q(x_0+u)=u^2+bu+c,\qquad b\in L,\quad c\in L^{\otimes2}.
 \tag{1}
\]
Then
\[
 Q(sx_0+u)=u^2+sbu+s^2c,\qquad
 T=2x_0-b,\qquad N=x_0^2-bx_0+c\in\operatorname{Sym}^2E.
 \tag{2}
\]
Here \(T\) and \(N\) are independent of \(x_0\), and the algebra
is recovered on \(A=E^\vee\) with unit \(\psi\) and norm \(N\).
In a frame of \(L\), its generator \(u_A\), dual to that frame,
satisfies
\[
 u_A^2+b u_A+c=0. \tag{3}
\]
The zero scheme of \(Q\) on \(P\) is the corresponding quadratic
cover, through evaluation of algebra characters.
\end{theorem}
~~~~

**Scope**  
What still holds: Four full equivalences of groupoids, including primitive unit, affine descent matrices and inverses, homogeneous polynomial comparison, full arrow inverses/composition, bidual inverse identifications, zero-scheme characters and arbitrary base change. The unit-and-norm reconstruction is the exact earlier cfa input. Human source constructions and the current full arrow/descent elaboration are separately credited.

**Attribution**  
Enlarged original coefficient table63, constant box64 and final product box65 actually viewed before the aggregate completion bound. An earlier truncated65/66 image response received no viewing credit; both full images were subsequently actually viewed. Check events recorded: independent re-proof; targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL247

## T4-IV-SF-C84-ORIGINAL237

**Documented** · bounded signed-form correction with exact retained source formulas

Physical46--47

*Version*  
Complete193-page primary PDF; historical assessments26November2026

**Reading or claim**

~~~~text
\subsubsection*{The overwritten box and the negative polar identity}
\label{dpr:sf-signed-polar}
On physical page~47, folio~46, the coefficient or sign immediately
before \(N(x)\delta\) in the boxed polar formula is heavily
overwritten. We do not assign an unambiguous positive glyph to that
altered portion of the image. The supplied transcription and its
assessment retain a positive-sign reading; the later sentence on
the same original page visibly identifies \(Q\) with \(-N\)
after the discriminant trivialization
\citep{Grothendieck84DiscriminantParityC7,PriorDualPolarSignC7}.
With the preceding definition \(\delta=T^2-4N\),
Theorem~\ref{dpr:thm-signed-polar} proves
\(Q\phi_N=-\delta N\) and supplies an integral counterexample to
the positive reading. The target involution \(-1\), with its
identical inverse, is the exact comparison of sign conventions.

Michel Hua states the same negative identity in
\citet[Theorem~46.3(5)]{Hua2026}. We retain the precise affine
coordinate and invertible-line scope of that theorem and its
following qualification. The full coordinate, inverse-matrix,
naturality, and base-change verification printed here is by
GPT-6 Astra (OpenAI), ChatGPT Pro mode. The supplied earlier
sign assessment is acknowledged separately; its named numerical
calculation was not rerun.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The overwritten box and the negative polar identity}
\label{dpr:sf-signed-polar}
On physical page~47, folio~46, the coefficient or sign immediately
before \(N(x)\delta\) in the boxed polar formula is heavily
overwritten. We do not assign an unambiguous positive glyph to that
altered portion of the image. The supplied transcription and its
assessment retain a positive-sign reading; the later sentence on
the same original page visibly identifies \(Q\) with \(-N\)
after the discriminant trivialization
\citep{Grothendieck84DiscriminantParityC7,PriorDualPolarSignC7}.
With the preceding definition \(\delta=T^2-4N\),
Theorem~\ref{dpr:thm-signed-polar} proves
\(Q\phi_N=-\delta N\) and supplies an integral counterexample to
the positive reading. The target involution \(-1\), with its
identical inverse, is the exact comparison of sign conventions.

Michel Hua states the same negative identity in
\citet[Theorem~46.3(5)]{Hua2026}. We retain the precise affine
coordinate and invertible-line scope of that theorem and its
following qualification. The full coordinate, inverse-matrix,
naturality, and base-change verification printed here is by
GPT-6 Astra (OpenAI), ChatGPT Pro mode. The supplied earlier
sign assessment is acknowledged separately; its named numerical
calculation was not rerun.

\section{Discriminant, parity, and reconstruction}
\label{dpr:sec-reconstruction}

We use the trace and norm of multiplication in a quadratic algebra.
The dual form on physical pages~46--47 of cote~84 fixes the sign needed
for the reconstruction on pages~48--50
\citep{Grothendieck84DiscriminantParityC7,
PriorQuadraticTraceDataC7,PriorDualPolarSignC7,
PriorParityReconstructionC7,PriorCongruenceRootsC7}.
The affine reconstruction and the negative polar identity also occur in
\citet[Theorems~46.2--46.3]{Hua2026}. We give the maps on a scheme,
including the inverse on morphisms. The valid-triple classification in
the supplied April~2024 version of \citet{DallaportaTypeClassification2024C7}
provides a human comparison for this construction.

\subsection{The retained trace and discriminant maps}
\label{dpr:case-trace-data}
For a finite locally free quadratic algebra \(A\), put
\[
 E=A^\vee,\qquad \psi(x)=x(1),\qquad
 D=A/\mathcal O,\qquad L=D^\vee=\ker\psi.
\]
We identify the last two descriptions of \(L\) by composition with the
quotient \(A\to D\); the inverse factors a functional vanishing on
\(1\) through that quotient. Locally \(1\) extends to a basis:
its image in each residual algebra is nonzero, and hence is a unimodular
vector in a local free module. Thus \(D\) and \(L\) are invertible.

We retain the trace, norm, conjugation, and generator transformations
already established in Theorems~\ref{cfa:thm-canonical-algebra} and
\ref{cfa:thm-frame-change}, Proposition~\ref{cwm:prop-discriminant-line},
and Theorem~\ref{nca:thm-parameters}. In the convention
\(A=R[u]/(u^2+bu+c)\), with dual basis \((e_0,e_1)\), their exact
expressions are
\begin{equation}
 \begin{aligned}
 T&=2e_0-be_1,&
 N&=e_0^2-be_0e_1+ce_1^2,\\
 \sigma(u)&=-b-u,&
 \delta&=T^2-4N=(b^2-4c)e_1^2\in L^{\otimes2}.
 \end{aligned}
 \label{dpr:eq-trace-data}
\end{equation}
Here the regular multiplication matrix of \(a+du\) is
\(\left(\begin{smallmatrix}a&-cd\\d&a-bd\end{smallmatrix}\right)\),
so its trace and determinant give the displayed formulas without a
choice of a scalar square root. For \(u'=r+su\), \(s\in R^\times\),
the exact basis maps are
\[
 e_0'=e_0-rs^{-1}e_1,\qquad e_1'=s^{-1}e_1,
 \qquad u=s^{-1}(u'-r).
\]
Together with
\[
 b'=sb-2r,\qquad c'=r^2-sbr+s^2c,
 \qquad b'^2-4c'=s^2(b^2-4c),
\]
these identify both sides of \eqref{dpr:eq-trace-data} on overlaps.
This paragraph uses those proved maps; it adds no second classification
of trace or norm.

\subsection{The sign of the dual polar form}

\begin{theorem}[The dual form and its exact polar comparison]
\label{dpr:thm-signed-polar}
For every finite locally free quadratic algebra over a commutative
base, the expression
\begin{equation}
 Q(x)=x^2-\psi(x)Tx+\psi(x)^2N
 \label{dpr:eq-dual-form}
\end{equation}
defines a quadratic map \(E\to L^{\otimes2}\), with
\(Q|_L(x)=x^2\). If \(\phi_N:A\to E\) is the polar map of the norm,
then
\begin{equation}
 Q(\phi_N(a))=-\delta N(a).
 \label{dpr:eq-negative-polar}
\end{equation}
The constructions commute with algebra isomorphisms and arbitrary
base change. Where \(\delta\) generates \(L^{\otimes2}\), the polar
map is an isomorphism, and the trivialization sending \(\delta\) to
\(1\) identifies \(Q\phi_N\) with \(-N\).
\end{theorem}
~~~~

**Evidence**

~~~~text
\section{Discriminant, parity, and reconstruction}
\label{dpr:sec-reconstruction}

We use the trace and norm of multiplication in a quadratic algebra.
The dual form on physical pages~46--47 of cote~84 fixes the sign needed
for the reconstruction on pages~48--50
\citep{Grothendieck84DiscriminantParityC7,
PriorQuadraticTraceDataC7,PriorDualPolarSignC7,
PriorParityReconstructionC7,PriorCongruenceRootsC7}.
The affine reconstruction and the negative polar identity also occur in
\citet[Theorems~46.2--46.3]{Hua2026}. We give the maps on a scheme,
including the inverse on morphisms. The valid-triple classification in
the supplied April~2024 version of \citet{DallaportaTypeClassification2024C7}
provides a human comparison for this construction.

\subsection{The retained trace and discriminant maps}
\label{dpr:case-trace-data}
For a finite locally free quadratic algebra \(A\), put
\[
 E=A^\vee,\qquad \psi(x)=x(1),\qquad
 D=A/\mathcal O,\qquad L=D^\vee=\ker\psi.
\]
We identify the last two descriptions of \(L\) by composition with the
quotient \(A\to D\); the inverse factors a functional vanishing on
\(1\) through that quotient. Locally \(1\) extends to a basis:
its image in each residual algebra is nonzero, and hence is a unimodular
vector in a local free module. Thus \(D\) and \(L\) are invertible.

We retain the trace, norm, conjugation, and generator transformations
already established in Theorems~\ref{cfa:thm-canonical-algebra} and
\ref{cfa:thm-frame-change}, Proposition~\ref{cwm:prop-discriminant-line},
and Theorem~\ref{nca:thm-parameters}. In the convention
\(A=R[u]/(u^2+bu+c)\), with dual basis \((e_0,e_1)\), their exact
expressions are
\begin{equation}
 \begin{aligned}
 T&=2e_0-be_1,&
 N&=e_0^2-be_0e_1+ce_1^2,\\
 \sigma(u)&=-b-u,&
 \delta&=T^2-4N=(b^2-4c)e_1^2\in L^{\otimes2}.
 \end{aligned}
 \label{dpr:eq-trace-data}
\end{equation}
Here the regular multiplication matrix of \(a+du\) is
\(\left(\begin{smallmatrix}a&-cd\\d&a-bd\end{smallmatrix}\right)\),
so its trace and determinant give the displayed formulas without a
choice of a scalar square root. For \(u'=r+su\), \(s\in R^\times\),
the exact basis maps are
\[
 e_0'=e_0-rs^{-1}e_1,\qquad e_1'=s^{-1}e_1,
 \qquad u=s^{-1}(u'-r).
\]
Together with
\[
 b'=sb-2r,\qquad c'=r^2-sbr+s^2c,
 \qquad b'^2-4c'=s^2(b^2-4c),
\]
these identify both sides of \eqref{dpr:eq-trace-data} on overlaps.
This paragraph uses those proved maps; it adds no second classification
of trace or norm.

\subsection{The sign of the dual polar form}

\begin{theorem}[The dual form and its exact polar comparison]
\label{dpr:thm-signed-polar}
For every finite locally free quadratic algebra over a commutative
base, the expression
\begin{equation}
 Q(x)=x^2-\psi(x)Tx+\psi(x)^2N
 \label{dpr:eq-dual-form}
\end{equation}
defines a quadratic map \(E\to L^{\otimes2}\), with
\(Q|_L(x)=x^2\). If \(\phi_N:A\to E\) is the polar map of the norm,
then
\begin{equation}
 Q(\phi_N(a))=-\delta N(a).
 \label{dpr:eq-negative-polar}
\end{equation}
The constructions commute with algebra isomorphisms and arbitrary
base change. Where \(\delta\) generates \(L^{\otimes2}\), the polar
map is an isomorphism, and the trivialization sending \(\delta\) to
\(1\) identifies \(Q\phi_N\) with \(-N\).
\end{theorem}
~~~~

**Scope**  
What still holds: The positive transcription is false; the exact negative identity Q(phi\_N(a))=-delta N(a) is fully proved, with dual-form landing, matrix and inverse, isomorphism naturality, arbitrary base change and integral split-algebra counterexample. Actual overwritten source sign is left as a reading flag; later -N is legible.

**Attribution**  
Its later Q corresponds to -N is legible.48 square-lift congruence,49 explicit2-regular hypothesis and50 inverse x=(T+z)/2 plus both cancellations are actually viewed. No full-image reading of45 or other unlisted pages is claimed. Check events recorded: independent re-proof; targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL237

## T4-IV-SF-C84-ORIGINAL238

**Documented** · retained source construction with precise inverse maps and scope

Physical48--49

*Version*  
Complete193-page primary PDF; historical assessments26November2026

**Reading or claim**

~~~~text
\subsubsection*{The regularity and gluing in the parity classification}
\label{dpr:sf-parity-classification}
Physical page~48 defines the local-lift congruence modulo four.
The lower part of page~49, folio~48, expressly assumes that two
is regular before stating the classification by the invertible
line, discriminant, and trace parity. Page~50 begins the lattice
reconstruction
\citep{Grothendieck84DiscriminantParityC7,
PriorParityReconstructionC7}.
Theorem~\ref{dpr:thm-parity-classification} retains that hypothesis
and gives the full algebra, all arrow maps, both natural inverse
identifications, and their base changes between bases on which two
remains injective.

The supplied April~2024 text of William Dallaporta gives valid
triples, their local construction, and the classification on a
scheme in its sections labelled \texttt{defpargen},
\texttt{constr}, and \texttt{uniqueness}
\citep{DallaportaTypeClassification2024C7}.
Its local generator \(\omega\), with
\(\omega^2+p\omega+(p^2-d)/4=0\), is identified with our
trace-positive generator by \(u=-\omega\), \(t=p\),
\(n=(p^2-d)/4\). The inverse is \(\omega=-u\);
substitution verifies both relations and both compositions.
The dual quotient frame changes by minus one, which preserves the
squared discriminant frame and the parity class modulo two.
This gives the exact comparison used for the human attribution.
Hua's Theorem~46.2 also gives the affine line-data morphisms;
our proof prints their global inverse and overlap maps explicitly.
No claim about an unchecked final published version of Dallaporta's
text, or a separately executed formal certificate, is made.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The regularity and gluing in the parity classification}
\label{dpr:sf-parity-classification}
Physical page~48 defines the local-lift congruence modulo four.
The lower part of page~49, folio~48, expressly assumes that two
is regular before stating the classification by the invertible
line, discriminant, and trace parity. Page~50 begins the lattice
reconstruction
\citep{Grothendieck84DiscriminantParityC7,
PriorParityReconstructionC7}.
Theorem~\ref{dpr:thm-parity-classification} retains that hypothesis
and gives the full algebra, all arrow maps, both natural inverse
identifications, and their base changes between bases on which two
remains injective.

The supplied April~2024 text of William Dallaporta gives valid
triples, their local construction, and the classification on a
scheme in its sections labelled \texttt{defpargen},
\texttt{constr}, and \texttt{uniqueness}
\citep{DallaportaTypeClassification2024C7}.
Its local generator \(\omega\), with
\(\omega^2+p\omega+(p^2-d)/4=0\), is identified with our
trace-positive generator by \(u=-\omega\), \(t=p\),
\(n=(p^2-d)/4\). The inverse is \(\omega=-u\);
substitution verifies both relations and both compositions.
The dual quotient frame changes by minus one, which preserves the
squared discriminant frame and the parity class modulo two.
This gives the exact comparison used for the human attribution.
Hua's Theorem~46.2 also gives the affine line-data morphisms;
our proof prints their global inverse and overlap maps explicitly.
No claim about an unchecked final published version of Dallaporta's
text, or a separately executed formal certificate, is made.

\section{Discriminant, parity, and reconstruction}
\label{dpr:sec-reconstruction}

We use the trace and norm of multiplication in a quadratic algebra.
The dual form on physical pages~46--47 of cote~84 fixes the sign needed
for the reconstruction on pages~48--50
\citep{Grothendieck84DiscriminantParityC7,
PriorQuadraticTraceDataC7,PriorDualPolarSignC7,
PriorParityReconstructionC7,PriorCongruenceRootsC7}.
The affine reconstruction and the negative polar identity also occur in
\citet[Theorems~46.2--46.3]{Hua2026}. We give the maps on a scheme,
including the inverse on morphisms. The valid-triple classification in
the supplied April~2024 version of \citet{DallaportaTypeClassification2024C7}
provides a human comparison for this construction.

\subsection{The retained trace and discriminant maps}
\label{dpr:case-trace-data}
For a finite locally free quadratic algebra \(A\), put
\[
 E=A^\vee,\qquad \psi(x)=x(1),\qquad
 D=A/\mathcal O,\qquad L=D^\vee=\ker\psi.
\]
We identify the last two descriptions of \(L\) by composition with the
quotient \(A\to D\); the inverse factors a functional vanishing on
\(1\) through that quotient. Locally \(1\) extends to a basis:
its image in each residual algebra is nonzero, and hence is a unimodular
vector in a local free module. Thus \(D\) and \(L\) are invertible.

We retain the trace, norm, conjugation, and generator transformations
already established in Theorems~\ref{cfa:thm-canonical-algebra} and
\ref{cfa:thm-frame-change}, Proposition~\ref{cwm:prop-discriminant-line},
and Theorem~\ref{nca:thm-parameters}. In the convention
\(A=R[u]/(u^2+bu+c)\), with dual basis \((e_0,e_1)\), their exact
expressions are
\begin{equation}
 \begin{aligned}
 T&=2e_0-be_1,&
 N&=e_0^2-be_0e_1+ce_1^2,\\
 \sigma(u)&=-b-u,&
 \delta&=T^2-4N=(b^2-4c)e_1^2\in L^{\otimes2}.
 \end{aligned}
 \label{dpr:eq-trace-data}
\end{equation}
Here the regular multiplication matrix of \(a+du\) is
\(\left(\begin{smallmatrix}a&-cd\\d&a-bd\end{smallmatrix}\right)\),
so its trace and determinant give the displayed formulas without a
choice of a scalar square root. For \(u'=r+su\), \(s\in R^\times\),
the exact basis maps are
\[
 e_0'=e_0-rs^{-1}e_1,\qquad e_1'=s^{-1}e_1,
 \qquad u=s^{-1}(u'-r).
\]
Together with
\[
 b'=sb-2r,\qquad c'=r^2-sbr+s^2c,
 \qquad b'^2-4c'=s^2(b^2-4c),
\]
these identify both sides of \eqref{dpr:eq-trace-data} on overlaps.
This paragraph uses those proved maps; it adds no second classification
of trace or norm.

\subsection{The sign of the dual polar form}

\subsection{Reconstruction from a line, discriminant, and parity}

We call a scheme \(2\)-regular when multiplication by \(2\) on its
structure sheaf is injective. For an invertible module \(L\), there is
a well-defined square map
\[
 \operatorname{sq}:L/2L\longrightarrow L^{\otimes2}/4L^{\otimes2},
 \qquad \overline t\longmapsto\overline{t\otimes t}.
\]
Indeed replacing a local lift \(t\) by \(t+2h\) changes its square
by \(4(th+h^2)\); the equality \(t\otimes h=h\otimes t\) holds in
a local line frame and hence globally. This defines the map even when
\(2\) has torsion. Its use in the reconstruction below has the stated
\(2\)-regular scope.



\begin{theorem}[The full discriminant--parity groupoid]
\label{dpr:thm-parity-classification}
On a \(2\)-regular scheme \(X\), quadratic finite locally free
commutative unital \(\mathcal O_X\)-algebras, with algebra
isomorphisms, are equivalent to the following groupoid:
\[
 \begin{gathered}
 (L,\delta,\tau),\qquad L\text{ invertible},\\
 \delta\in\Gamma(X,L^{\otimes2}),\qquad
 \tau\in\Gamma(X,L/2L),\\
 \operatorname{sq}(\tau)=\delta\pmod4.
 \end{gathered}
\]
A morphism is a line isomorphism preserving \(\delta\) and \(\tau\).
The extraction functor is
\[
 L=(A/\mathcal O_X)^\vee,\qquad
 \delta=T^2-4N,\qquad
 \tau=\operatorname{Tr}\pmod2.
\]
In the last formula trace modulo two factors through
\(A/\mathcal O_X\), and we use the canonical dual comparison modulo
two. The inverse functor, with \(D=L^\vee\), is
\begin{equation}
 A_{L,\delta,\tau}=
 \{(\lambda,v)\in\mathcal O_X\oplus D:
             \lambda\bmod2=\tau(v)\}.
 \label{dpr:eq-trace-lattice}
\end{equation}
Its unit and multiplication are
\begin{equation}
 \begin{aligned}
 1_A&=(2,0),\\
 (\lambda,v)(\mu,w)
   &=\left(\frac{\lambda\mu+\delta(v,w)}2,
            \frac{\lambda w+\mu v}2\right).
 \end{aligned}
 \label{dpr:eq-lattice-product}
\end{equation}
Both halves exist uniquely as sections of the indicated modules.
The trace, conjugation, and norm are
\begin{equation}
 \operatorname{Tr}(\lambda,v)=\lambda,
 \qquad \sigma(\lambda,v)=(\lambda,-v),
 \qquad N(\lambda,v)=\frac{\lambda^2-\delta(v,v)}4.
 \label{dpr:eq-lattice-invariants}
\end{equation}
These functors, both natural inverse maps, and the displayed formulas
commute with base changes between \(2\)-regular schemes, without a
flatness requirement on the base-change morphism.
\end{theorem}
~~~~

**Evidence**

~~~~text
\section{Discriminant, parity, and reconstruction}
\label{dpr:sec-reconstruction}

We use the trace and norm of multiplication in a quadratic algebra.
The dual form on physical pages~46--47 of cote~84 fixes the sign needed
for the reconstruction on pages~48--50
\citep{Grothendieck84DiscriminantParityC7,
PriorQuadraticTraceDataC7,PriorDualPolarSignC7,
PriorParityReconstructionC7,PriorCongruenceRootsC7}.
The affine reconstruction and the negative polar identity also occur in
\citet[Theorems~46.2--46.3]{Hua2026}. We give the maps on a scheme,
including the inverse on morphisms. The valid-triple classification in
the supplied April~2024 version of \citet{DallaportaTypeClassification2024C7}
provides a human comparison for this construction.

\subsection{The retained trace and discriminant maps}
\label{dpr:case-trace-data}
For a finite locally free quadratic algebra \(A\), put
\[
 E=A^\vee,\qquad \psi(x)=x(1),\qquad
 D=A/\mathcal O,\qquad L=D^\vee=\ker\psi.
\]
We identify the last two descriptions of \(L\) by composition with the
quotient \(A\to D\); the inverse factors a functional vanishing on
\(1\) through that quotient. Locally \(1\) extends to a basis:
its image in each residual algebra is nonzero, and hence is a unimodular
vector in a local free module. Thus \(D\) and \(L\) are invertible.

We retain the trace, norm, conjugation, and generator transformations
already established in Theorems~\ref{cfa:thm-canonical-algebra} and
\ref{cfa:thm-frame-change}, Proposition~\ref{cwm:prop-discriminant-line},
and Theorem~\ref{nca:thm-parameters}. In the convention
\(A=R[u]/(u^2+bu+c)\), with dual basis \((e_0,e_1)\), their exact
expressions are
\begin{equation}
 \begin{aligned}
 T&=2e_0-be_1,&
 N&=e_0^2-be_0e_1+ce_1^2,\\
 \sigma(u)&=-b-u,&
 \delta&=T^2-4N=(b^2-4c)e_1^2\in L^{\otimes2}.
 \end{aligned}
 \label{dpr:eq-trace-data}
\end{equation}
Here the regular multiplication matrix of \(a+du\) is
\(\left(\begin{smallmatrix}a&-cd\\d&a-bd\end{smallmatrix}\right)\),
so its trace and determinant give the displayed formulas without a
choice of a scalar square root. For \(u'=r+su\), \(s\in R^\times\),
the exact basis maps are
\[
 e_0'=e_0-rs^{-1}e_1,\qquad e_1'=s^{-1}e_1,
 \qquad u=s^{-1}(u'-r).
\]
Together with
\[
 b'=sb-2r,\qquad c'=r^2-sbr+s^2c,
 \qquad b'^2-4c'=s^2(b^2-4c),
\]
these identify both sides of \eqref{dpr:eq-trace-data} on overlaps.
This paragraph uses those proved maps; it adds no second classification
of trace or norm.

\subsection{The sign of the dual polar form}

\subsection{Reconstruction from a line, discriminant, and parity}

We call a scheme \(2\)-regular when multiplication by \(2\) on its
structure sheaf is injective. For an invertible module \(L\), there is
a well-defined square map
\[
 \operatorname{sq}:L/2L\longrightarrow L^{\otimes2}/4L^{\otimes2},
 \qquad \overline t\longmapsto\overline{t\otimes t}.
\]
Indeed replacing a local lift \(t\) by \(t+2h\) changes its square
by \(4(th+h^2)\); the equality \(t\otimes h=h\otimes t\) holds in
a local line frame and hence globally. This defines the map even when
\(2\) has torsion. Its use in the reconstruction below has the stated
\(2\)-regular scope.



\begin{theorem}[The full discriminant--parity groupoid]
\label{dpr:thm-parity-classification}
On a \(2\)-regular scheme \(X\), quadratic finite locally free
commutative unital \(\mathcal O_X\)-algebras, with algebra
isomorphisms, are equivalent to the following groupoid:
\[
 \begin{gathered}
 (L,\delta,\tau),\qquad L\text{ invertible},\\
 \delta\in\Gamma(X,L^{\otimes2}),\qquad
 \tau\in\Gamma(X,L/2L),\\
 \operatorname{sq}(\tau)=\delta\pmod4.
 \end{gathered}
\]
A morphism is a line isomorphism preserving \(\delta\) and \(\tau\).
The extraction functor is
\[
 L=(A/\mathcal O_X)^\vee,\qquad
 \delta=T^2-4N,\qquad
 \tau=\operatorname{Tr}\pmod2.
\]
In the last formula trace modulo two factors through
\(A/\mathcal O_X\), and we use the canonical dual comparison modulo
two. The inverse functor, with \(D=L^\vee\), is
\begin{equation}
 A_{L,\delta,\tau}=
 \{(\lambda,v)\in\mathcal O_X\oplus D:
             \lambda\bmod2=\tau(v)\}.
 \label{dpr:eq-trace-lattice}
\end{equation}
Its unit and multiplication are
\begin{equation}
 \begin{aligned}
 1_A&=(2,0),\\
 (\lambda,v)(\mu,w)
   &=\left(\frac{\lambda\mu+\delta(v,w)}2,
            \frac{\lambda w+\mu v}2\right).
 \end{aligned}
 \label{dpr:eq-lattice-product}
\end{equation}
Both halves exist uniquely as sections of the indicated modules.
The trace, conjugation, and norm are
\begin{equation}
 \operatorname{Tr}(\lambda,v)=\lambda,
 \qquad \sigma(\lambda,v)=(\lambda,-v),
 \qquad N(\lambda,v)=\frac{\lambda^2-\delta(v,v)}4.
 \label{dpr:eq-lattice-invariants}
\end{equation}
These functors, both natural inverse maps, and the displayed formulas
commute with base changes between \(2\)-regular schemes, without a
flatness requirement on the base-change morphism.
\end{theorem}
~~~~

**Scope**  
What still holds: Proved complete groupoid equivalence on2-regular schemes: trace lattice, unit, half-product, quarter-norm, conjugation, both inverse functors and every arrow, lift/frame cocycles and nonflat base changes between2-regular schemes. F2 same-data/nonisomorphic pair proves exact regularity boundary.

**Attribution**  
Its later Q corresponds to -N is legible.48 square-lift congruence,49 explicit2-regular hypothesis and50 inverse x=(T+z)/2 plus both cancellations are actually viewed. No full-image reading of45 or other unlisted pages is claimed. Check events recorded: independent re-proof; targeted proof check; used and rechecked in this run. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL238

## T4-IV-SF-C84-ORIGINAL240

**Documented** · retained source construction with precise inverse maps and scope

Physical49

*Version*  
Complete193-page primary PDF; historical assessments26November2026

**Reading or claim**

~~~~text
\subsubsection*{The congruence sheaf and the invertible-discriminant torsor}
\label{crd:sf-congruence}
We read the whole original image and supplied French
transcription of cote~84 physical page~49, folio~48,
including an enlarged, rotated reading of its margin
\citep{Grothendieck84DualLatticeC7}.
The margin asserts nonrepresentability of the
congruence group at a local point with
\(0\ne2\in\mathfrak m\). The ensuing text explicitly
requires an invertible discriminant for the root
sheaf's torsor assertion.
Theorem~\ref{crd:thm-congruence} supplies the
scheme-level proof and the exact torsor transfer
in that scope. Its obstruction is the missing
element over \(R\times_{R/2R}R\) restricting to
\(1,-1\). The resulting equation
\[
 1\in2R+\operatorname{Ann}_R(2)\subset\mathfrak m
\]
is impossible. The root comparison uses the actual
unit \(2u-t\) on the finite free cover.
The earlier dossier's stated invertible-discriminant
scope is retained \citep{IV240EarlierDossier}.
We do not infer a verdict for every nonunit-discriminant
root sheaf from this torsor argument.

% READER-PARAGRAPH: errata
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The congruence sheaf and the invertible-discriminant torsor}
\label{crd:sf-congruence}
We read the whole original image and supplied French
transcription of cote~84 physical page~49, folio~48,
including an enlarged, rotated reading of its margin
\citep{Grothendieck84DualLatticeC7}.
The margin asserts nonrepresentability of the
congruence group at a local point with
\(0\ne2\in\mathfrak m\). The ensuing text explicitly
requires an invertible discriminant for the root
sheaf's torsor assertion.
Theorem~\ref{crd:thm-congruence} supplies the
scheme-level proof and the exact torsor transfer
in that scope. Its obstruction is the missing
element over \(R\times_{R/2R}R\) restricting to
\(1,-1\). The resulting equation
\[
 1\in2R+\operatorname{Ann}_R(2)\subset\mathfrak m
\]
is impossible. The root comparison uses the actual
unit \(2u-t\) on the finite free cover.
The earlier dossier's stated invertible-discriminant
scope is retained \citep{IV240EarlierDossier}.
We do not infer a verdict for every nonunit-discriminant
root sheaf from this torsor argument.

% READER-PARAGRAPH: errata

\section{Congruence roots and the dual trace lattice}
\label{crd:sec-congruence-dual}

The trace parity retains information on the closed subscheme
defined by \(2\). We first prove the representability obstruction
for its congruence group, and then express evaluation on the
quadratic algebra in the same trace coordinates.

\begin{theorem}[The congruence group and its root torsor]
\label{crd:thm-congruence}
For a scheme \(X\), write \(X_0=V(2)\). On \(X\)-schemes set
\[
 G(Y)=\{\lambda\in\Gamma(Y,\mathcal O_Y)^\times:
                  \lambda^2=1,\ \lambda|_{Y_0}=1\}.
\]
This is an fpqc sheaf of abelian groups. A point \(x\in X\)
with
\[
 0\ne2\in\mathfrak m_{X,x}
\]
precludes its representation by an \(X\)-scheme.

On an affine chart let
\[
 A=R[u]/(u^2-tu+n),\qquad \delta=t^2-4n\in R^\times,
\]
and define
\[
 C(S)=\{z\in S:z^2=\delta,\ z\equiv t\pmod{2S}\}.
\]
Multiplication makes \(C\) an fpqc \(G\)-torsor. The map
\[
 C\times G\longrightarrow C\times C,\qquad
 (z,\lambda)\longmapsto(z,\lambda z)
\]
has inverse \((z,z')\mapsto(z,z'/z)\). The finite faithfully
flat extension \(R\longrightarrow A\) trivializes it by
\(z_0=2u-t\). At a local base point as above, \(C\) has no
representing scheme either. These assertions also apply to
the corresponding line-valued root sheaf by trivializing its
value line near that point.
\end{theorem}
~~~~

**Evidence**

~~~~text
\section{Congruence roots and the dual trace lattice}
\label{crd:sec-congruence-dual}

The trace parity retains information on the closed subscheme
defined by \(2\). We first prove the representability obstruction
for its congruence group, and then express evaluation on the
quadratic algebra in the same trace coordinates.

\begin{theorem}[The congruence group and its root torsor]
\label{crd:thm-congruence}
For a scheme \(X\), write \(X_0=V(2)\). On \(X\)-schemes set
\[
 G(Y)=\{\lambda\in\Gamma(Y,\mathcal O_Y)^\times:
                  \lambda^2=1,\ \lambda|_{Y_0}=1\}.
\]
This is an fpqc sheaf of abelian groups. A point \(x\in X\)
with
\[
 0\ne2\in\mathfrak m_{X,x}
\]
precludes its representation by an \(X\)-scheme.

On an affine chart let
\[
 A=R[u]/(u^2-tu+n),\qquad \delta=t^2-4n\in R^\times,
\]
and define
\[
 C(S)=\{z\in S:z^2=\delta,\ z\equiv t\pmod{2S}\}.
\]
Multiplication makes \(C\) an fpqc \(G\)-torsor. The map
\[
 C\times G\longrightarrow C\times C,\qquad
 (z,\lambda)\longmapsto(z,\lambda z)
\]
has inverse \((z,z')\mapsto(z,z'/z)\). The finite faithfully
flat extension \(R\longrightarrow A\) trivializes it by
\(z_0=2u-t\). At a local base point as above, \(C\) has no
representing scheme either. These assertions also apply to
the corresponding line-valued root sheaf by trivializing its
value line near that point.
\end{theorem}
~~~~

**Scope**  
What still holds: The human source states the congruence-group obstruction without a proof on the page. The current compound theorem proves it for every possible representing scheme by explicit closed gluing, and gives the exact invertible-discriminant torsor maps, finite faithfully flat trivialization and local transfer. The general closed gluing method is credited to the actually read Stacks discussion; the exact theorem is proved here. No nonunit-discriminant root-sheaf assertion is inferred from this transfer.

**Attribution**  
No entire51--66 source reading is claimed. Check events recorded: independent re-proof; targeted proof check; used and rechecked in this run. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL240

## T4-IV-SF-C84-ORIGINAL239

**Documented** · retained source construction with precise inverse maps and scope

Physical49--50

*Version*  
Complete193-page primary PDF; historical assessments26November2026

**Reading or claim**

~~~~text
\subsubsection*{The answer to the congruence-root question}
\label{dpr:sf-congruence-roots}
Physical page~50, folio~49, asks for the condition on \(z\), then
answers it by \(z\equiv T_0\pmod2\) and
\(x=(T+z)/2\). The source explicitly cancels two to show
\(\psi(x)=1\), and four to show \(Q(x)=0\)
\citep{Grothendieck84DiscriminantParityC7,
PriorCongruenceRootsC7}.
We retain the regularity assumption from the preceding page.
Theorem~\ref{dpr:thm-congruence-roots} supplies both inverse maps,
the conjugation square, and their gluing. The concrete maps on
\(\mathbb F_2\)- and \(\mathbb Z/8\mathbb Z\)-points prove the
stated failures after extending the formula to all test schemes.
These computations do not add a claim about representability of
another functor. The source's root construction is credited to
Alexander Grothendieck; the complete map and test-scheme comparison
is by GPT-6 Astra (OpenAI), ChatGPT Pro mode.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The answer to the congruence-root question}
\label{dpr:sf-congruence-roots}
Physical page~50, folio~49, asks for the condition on \(z\), then
answers it by \(z\equiv T_0\pmod2\) and
\(x=(T+z)/2\). The source explicitly cancels two to show
\(\psi(x)=1\), and four to show \(Q(x)=0\)
\citep{Grothendieck84DiscriminantParityC7,
PriorCongruenceRootsC7}.
We retain the regularity assumption from the preceding page.
Theorem~\ref{dpr:thm-congruence-roots} supplies both inverse maps,
the conjugation square, and their gluing. The concrete maps on
\(\mathbb F_2\)- and \(\mathbb Z/8\mathbb Z\)-points prove the
stated failures after extending the formula to all test schemes.
These computations do not add a claim about representability of
another functor. The source's root construction is credited to
Alexander Grothendieck; the complete map and test-scheme comparison
is by GPT-6 Astra (OpenAI), ChatGPT Pro mode.

\section{Discriminant, parity, and reconstruction}
\label{dpr:sec-reconstruction}

We use the trace and norm of multiplication in a quadratic algebra.
The dual form on physical pages~46--47 of cote~84 fixes the sign needed
for the reconstruction on pages~48--50
\citep{Grothendieck84DiscriminantParityC7,
PriorQuadraticTraceDataC7,PriorDualPolarSignC7,
PriorParityReconstructionC7,PriorCongruenceRootsC7}.
The affine reconstruction and the negative polar identity also occur in
\citet[Theorems~46.2--46.3]{Hua2026}. We give the maps on a scheme,
including the inverse on morphisms. The valid-triple classification in
the supplied April~2024 version of \citet{DallaportaTypeClassification2024C7}
provides a human comparison for this construction.

\subsection{The retained trace and discriminant maps}
\label{dpr:case-trace-data}
For a finite locally free quadratic algebra \(A\), put
\[
 E=A^\vee,\qquad \psi(x)=x(1),\qquad
 D=A/\mathcal O,\qquad L=D^\vee=\ker\psi.
\]
We identify the last two descriptions of \(L\) by composition with the
quotient \(A\to D\); the inverse factors a functional vanishing on
\(1\) through that quotient. Locally \(1\) extends to a basis:
its image in each residual algebra is nonzero, and hence is a unimodular
vector in a local free module. Thus \(D\) and \(L\) are invertible.

We retain the trace, norm, conjugation, and generator transformations
already established in Theorems~\ref{cfa:thm-canonical-algebra} and
\ref{cfa:thm-frame-change}, Proposition~\ref{cwm:prop-discriminant-line},
and Theorem~\ref{nca:thm-parameters}. In the convention
\(A=R[u]/(u^2+bu+c)\), with dual basis \((e_0,e_1)\), their exact
expressions are
\begin{equation}
 \begin{aligned}
 T&=2e_0-be_1,&
 N&=e_0^2-be_0e_1+ce_1^2,\\
 \sigma(u)&=-b-u,&
 \delta&=T^2-4N=(b^2-4c)e_1^2\in L^{\otimes2}.
 \end{aligned}
 \label{dpr:eq-trace-data}
\end{equation}
Here the regular multiplication matrix of \(a+du\) is
\(\left(\begin{smallmatrix}a&-cd\\d&a-bd\end{smallmatrix}\right)\),
so its trace and determinant give the displayed formulas without a
choice of a scalar square root. For \(u'=r+su\), \(s\in R^\times\),
the exact basis maps are
\[
 e_0'=e_0-rs^{-1}e_1,\qquad e_1'=s^{-1}e_1,
 \qquad u=s^{-1}(u'-r).
\]
Together with
\[
 b'=sb-2r,\qquad c'=r^2-sbr+s^2c,
 \qquad b'^2-4c'=s^2(b^2-4c),
\]
these identify both sides of \eqref{dpr:eq-trace-data} on overlaps.
This paragraph uses those proved maps; it adds no second classification
of trace or norm.

\subsection{The sign of the dual polar form}

\begin{equation}
 Q(x)=x^2-\psi(x)Tx+\psi(x)^2N
 \label{dpr:eq-dual-form}
\end{equation}

The extraction functor is
\[
 L=(A/\mathcal O_X)^\vee,\qquad
 \delta=T^2-4N,\qquad
 \tau=\operatorname{Tr}\pmod2.
\]
In the last formula trace modulo two factors through
\(A/\mathcal O_X\), and we use the canonical dual comparison modulo
two.

\begin{theorem}[The exact inverse from a congruence root]
\label{dpr:thm-congruence-roots}
For a quadratic algebra on a \(2\)-regular scheme, its algebra
characters \(\chi:A\to\mathcal O_X\) are in natural bijection with
\[
 \{z\in\Gamma(X,L):z^{\otimes2}=\delta,
                              \ z\bmod2=\tau\}.
\]
The inverse maps are
\begin{equation}
 z(\overline a)=2\chi(a)-\operatorname{Tr}(a),
 \qquad
 \chi_z(a)=\frac{\operatorname{Tr}(a)+z(\overline a)}2.
 \label{dpr:eq-character-inverses}
\end{equation}
Equivalently, on the affine hyperplane \(P=\psi^{-1}(1)\subset E\),
characters are exactly the zeros of \(Q\), and the bijection is
\(z=2x-T\), \(x=(T+z)/2\). It commutes with restrictions and all
base changes between \(2\)-regular test schemes. Canonical
conjugation of a character corresponds to \(z\mapsto-z\).
On arbitrary test schemes the forward map still exists naturally,
but it need not be injective or surjective.
\end{theorem}
~~~~

**Evidence**

~~~~text
\section{Discriminant, parity, and reconstruction}
\label{dpr:sec-reconstruction}

We use the trace and norm of multiplication in a quadratic algebra.
The dual form on physical pages~46--47 of cote~84 fixes the sign needed
for the reconstruction on pages~48--50
\citep{Grothendieck84DiscriminantParityC7,
PriorQuadraticTraceDataC7,PriorDualPolarSignC7,
PriorParityReconstructionC7,PriorCongruenceRootsC7}.
The affine reconstruction and the negative polar identity also occur in
\citet[Theorems~46.2--46.3]{Hua2026}. We give the maps on a scheme,
including the inverse on morphisms. The valid-triple classification in
the supplied April~2024 version of \citet{DallaportaTypeClassification2024C7}
provides a human comparison for this construction.

\subsection{The retained trace and discriminant maps}
\label{dpr:case-trace-data}
For a finite locally free quadratic algebra \(A\), put
\[
 E=A^\vee,\qquad \psi(x)=x(1),\qquad
 D=A/\mathcal O,\qquad L=D^\vee=\ker\psi.
\]
We identify the last two descriptions of \(L\) by composition with the
quotient \(A\to D\); the inverse factors a functional vanishing on
\(1\) through that quotient. Locally \(1\) extends to a basis:
its image in each residual algebra is nonzero, and hence is a unimodular
vector in a local free module. Thus \(D\) and \(L\) are invertible.

We retain the trace, norm, conjugation, and generator transformations
already established in Theorems~\ref{cfa:thm-canonical-algebra} and
\ref{cfa:thm-frame-change}, Proposition~\ref{cwm:prop-discriminant-line},
and Theorem~\ref{nca:thm-parameters}. In the convention
\(A=R[u]/(u^2+bu+c)\), with dual basis \((e_0,e_1)\), their exact
expressions are
\begin{equation}
 \begin{aligned}
 T&=2e_0-be_1,&
 N&=e_0^2-be_0e_1+ce_1^2,\\
 \sigma(u)&=-b-u,&
 \delta&=T^2-4N=(b^2-4c)e_1^2\in L^{\otimes2}.
 \end{aligned}
 \label{dpr:eq-trace-data}
\end{equation}
Here the regular multiplication matrix of \(a+du\) is
\(\left(\begin{smallmatrix}a&-cd\\d&a-bd\end{smallmatrix}\right)\),
so its trace and determinant give the displayed formulas without a
choice of a scalar square root. For \(u'=r+su\), \(s\in R^\times\),
the exact basis maps are
\[
 e_0'=e_0-rs^{-1}e_1,\qquad e_1'=s^{-1}e_1,
 \qquad u=s^{-1}(u'-r).
\]
Together with
\[
 b'=sb-2r,\qquad c'=r^2-sbr+s^2c,
 \qquad b'^2-4c'=s^2(b^2-4c),
\]
these identify both sides of \eqref{dpr:eq-trace-data} on overlaps.
This paragraph uses those proved maps; it adds no second classification
of trace or norm.

\subsection{The sign of the dual polar form}

\begin{equation}
 Q(x)=x^2-\psi(x)Tx+\psi(x)^2N
 \label{dpr:eq-dual-form}
\end{equation}

The extraction functor is
\[
 L=(A/\mathcal O_X)^\vee,\qquad
 \delta=T^2-4N,\qquad
 \tau=\operatorname{Tr}\pmod2.
\]
In the last formula trace modulo two factors through
\(A/\mathcal O_X\), and we use the canonical dual comparison modulo
two.

\begin{theorem}[The exact inverse from a congruence root]
\label{dpr:thm-congruence-roots}
For a quadratic algebra on a \(2\)-regular scheme, its algebra
characters \(\chi:A\to\mathcal O_X\) are in natural bijection with
\[
 \{z\in\Gamma(X,L):z^{\otimes2}=\delta,
                              \ z\bmod2=\tau\}.
\]
The inverse maps are
\begin{equation}
 z(\overline a)=2\chi(a)-\operatorname{Tr}(a),
 \qquad
 \chi_z(a)=\frac{\operatorname{Tr}(a)+z(\overline a)}2.
 \label{dpr:eq-character-inverses}
\end{equation}
Equivalently, on the affine hyperplane \(P=\psi^{-1}(1)\subset E\),
characters are exactly the zeros of \(Q\), and the bijection is
\(z=2x-T\), \(x=(T+z)/2\). It commutes with restrictions and all
base changes between \(2\)-regular test schemes. Canonical
conjugation of a character corresponds to \(z\mapsto-z\).
On arbitrary test schemes the forward map still exists naturally,
but it need not be injective or surjective.
\end{theorem}
~~~~

**Scope**  
What still holds: Proved character/congruence-root bijection with both inverse maps and all unique halves/cancellations, hyperplane-zero identification, conjugation and gluing/naturality on2-regular tests. Forward map on arbitrary tests is explicitly noninjective overF2 and nonsurjective overZ/8. No general nonrepresentability theorem asserted.

**Attribution**  
Its later Q corresponds to -N is legible.48 square-lift congruence,49 explicit2-regular hypothesis and50 inverse x=(T+z)/2 plus both cancellations are actually viewed. No full-image reading of45 or other unlisted pages is claimed. Check events recorded: independent re-proof; targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL239

## T4-IV-SF-C84-ORIGINAL241

**Documented** · retained source construction with precise inverse maps and scope

Physical51--52 with49 context

*Version*  
Complete193-page primary PDF; historical assessments26November2026

**Reading or claim**

~~~~text
\subsubsection*{The trace lattice and its normalization}
\label{crd:sf-trace-lattice}
The full original images and French transcriptions
of physical pages~51--52, folios~50--51, give
\[
 A=\{(b,r):b\equiv rt\pmod2\},\qquad 1_A=(2,0),
\]
together with the half-product and quarter-norm
\citep{Grothendieck84DualLatticeC7}.
The regularity of \(2\), stated in the surrounding
construction on page~49, makes those divisions unique.
The explicit algebra isomorphism
\[
 a+ru\longmapsto(2a+rt,r),\qquad
 (b,r)\longmapsto (b-rt)/2+ru
\]
identifies every source formula with
Theorem~\ref{dpr:thm-parity-classification}.
This is an application of that proved reconstruction,
with no additional whole-theorem reproof
\citep{IV241EarlierDossier}.

% READER-PARAGRAPH: errata
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The trace lattice and its normalization}
\label{crd:sf-trace-lattice}
The full original images and French transcriptions
of physical pages~51--52, folios~50--51, give
\[
 A=\{(b,r):b\equiv rt\pmod2\},\qquad 1_A=(2,0),
\]
together with the half-product and quarter-norm
\citep{Grothendieck84DualLatticeC7}.
The regularity of \(2\), stated in the surrounding
construction on page~49, makes those divisions unique.
The explicit algebra isomorphism
\[
 a+ru\longmapsto(2a+rt,r),\qquad
 (b,r)\longmapsto (b-rt)/2+ru
\]
identifies every source formula with
Theorem~\ref{dpr:thm-parity-classification}.
This is an application of that proved reconstruction,
with no additional whole-theorem reproof
\citep{IV241EarlierDossier}.

% READER-PARAGRAPH: errata

\subsection{The algebra lattice already determined by parity}
\label{crd:case-trace-lattice}

We apply Theorem~\ref{dpr:thm-parity-classification} in the
local notation \(A=R[u]/(u^2-tu+n)\), with \(2\) regular
on \(R\). Its exact algebra comparison is
\[
 \begin{aligned}
 A&\longrightarrow M
       =\{(b,r)\in R^2:b\equiv rt\pmod{2R}\},\\
 a+ru&\longmapsto(2a+rt,r),\\
 (b,r)&\longmapsto (b-rt)/2+ru.
 \end{aligned}
\]
The unit is \((2,0)\), conjugation is \((b,r)\mapsto(b,-r)\),
and the product and norm are
\[
 \begin{aligned}
 (b,r)(b',r')&=
 \left(\frac{bb'+rr'\delta}{2},
       \frac{br'+b'r}{2}\right),\\
 N(b,r)&=\frac{b^2-r^2\delta}{4}.
 \end{aligned}
\]
These are precisely that theorem's reconstruction maps,
with its quotient line generated by the class of \(u\).
In particular every displayed half and quarter is a unique
element of \(R\). We use that proof without repeating it.
Grothendieck's trace lattice, its unit and its product are
the same formulas in
\cite[cote 84, physical pages 51--52]{Grothendieck84DualLatticeC7}.
~~~~

**Evidence**

~~~~text
\subsection{The algebra lattice already determined by parity}
\label{crd:case-trace-lattice}

We apply Theorem~\ref{dpr:thm-parity-classification} in the
local notation \(A=R[u]/(u^2-tu+n)\), with \(2\) regular
on \(R\). Its exact algebra comparison is
\[
 \begin{aligned}
 A&\longrightarrow M
       =\{(b,r)\in R^2:b\equiv rt\pmod{2R}\},\\
 a+ru&\longmapsto(2a+rt,r),\\
 (b,r)&\longmapsto (b-rt)/2+ru.
 \end{aligned}
\]
The unit is \((2,0)\), conjugation is \((b,r)\mapsto(b,-r)\),
and the product and norm are
\[
 \begin{aligned}
 (b,r)(b',r')&=
 \left(\frac{bb'+rr'\delta}{2},
       \frac{br'+b'r}{2}\right),\\
 N(b,r)&=\frac{b^2-r^2\delta}{4}.
 \end{aligned}
\]
These are precisely that theorem's reconstruction maps,
with its quotient line generated by the class of \(u\).
In particular every displayed half and quarter is a unique
element of \(R\). We use that proof without repeating it.
Grothendieck's trace lattice, its unit and its product are
the same formulas in
\cite[cote 84, physical pages 51--52]{Grothendieck84DualLatticeC7}.
~~~~

**Scope**  
What still holds: Exact238 trace-lattice/product/unit/norm/conjugation theorem reused through the printed mutually inverse algebra maps. The source full51--52 proof and context49 were actually read. No new formal or duplicate independent event.

**Attribution**  
No entire51--66 source reading is claimed. Check events recorded: independent re-proof; targeted proof check; used and rechecked in this run. The record names 4 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL241

## T4-IV-SF-C84-ORIGINAL242

**Documented** · bounded signed-form correction with exact retained source formulas

Physical53--54

*Version*  
Complete193-page primary PDF; historical assessments26November2026

**Reading or claim**

~~~~text
\subsubsection*{The polarity sign and the final trace check}
\label{crd:sf-dual-signs}
We read the complete original images and French
transcriptions of physical pages~53--54,
folios~52--53 \citep{Grothendieck84DualLatticeC7}.
Page~53 gives the pairing
\((\lambda b+r\zeta)/2\), the polarity
\((b,r)\mapsto(b,-r\delta)\), and a boxed final
form \(Q(\lambda,\zeta)=(\zeta^2-\lambda^2\delta)/4\).
In the intervening argument the displayed
\(Q(f_N(x))=+N(x)\delta\) conflicts with these
formulas. Page~54 calculates \(Q(T)=-\delta\)
but its final comparison uses the positive
numerator \(0+4\delta\). Several overwritten signs
remain visible; the positive numerator and the
negative preceding calculation are the two
readable expressions being compared here.

Proposition~\ref{crd:prop-dual} proves the coordinate
maps with their inverses and obtains
\[
 Q(f_N(x))=-\delta N(x),\qquad
 Q(T)=\frac{0-4\delta}{4}=-\delta.
\]
For the explicit algebra
\(A=\mathbb Z[u]/(u^2-u)\), take \(t=1,n=0,\delta=1\).
Then \(N(1)=1\), \(\phi_N(1)=T=(2,0)\), and
\(Q(T)=-1\); each positive formula would give \(1\).
Their difference is the nonzero integer \(2\).
The pairing, boxed negative form, and correctly
computed negative trace value remain valid.
This confirms the specified earlier sign finding
\citep{IV242EarlierDossier} through the complete
dual-coordinate comparison.

% READER-PARAGRAPH: errata
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The polarity sign and the final trace check}
\label{crd:sf-dual-signs}
We read the complete original images and French
transcriptions of physical pages~53--54,
folios~52--53 \citep{Grothendieck84DualLatticeC7}.
Page~53 gives the pairing
\((\lambda b+r\zeta)/2\), the polarity
\((b,r)\mapsto(b,-r\delta)\), and a boxed final
form \(Q(\lambda,\zeta)=(\zeta^2-\lambda^2\delta)/4\).
In the intervening argument the displayed
\(Q(f_N(x))=+N(x)\delta\) conflicts with these
formulas. Page~54 calculates \(Q(T)=-\delta\)
but its final comparison uses the positive
numerator \(0+4\delta\). Several overwritten signs
remain visible; the positive numerator and the
negative preceding calculation are the two
readable expressions being compared here.

Proposition~\ref{crd:prop-dual} proves the coordinate
maps with their inverses and obtains
\[
 Q(f_N(x))=-\delta N(x),\qquad
 Q(T)=\frac{0-4\delta}{4}=-\delta.
\]
For the explicit algebra
\(A=\mathbb Z[u]/(u^2-u)\), take \(t=1,n=0,\delta=1\).
Then \(N(1)=1\), \(\phi_N(1)=T=(2,0)\), and
\(Q(T)=-1\); each positive formula would give \(1\).
Their difference is the nonzero integer \(2\).
The pairing, boxed negative form, and correctly
computed negative trace value remain valid.
This confirms the specified earlier sign finding
\citep{IV242EarlierDossier} through the complete
dual-coordinate comparison.

% READER-PARAGRAPH: errata

\section{Congruence roots and the dual trace lattice}
\label{crd:sec-congruence-dual}

The trace parity retains information on the closed subscheme
defined by \(2\). We first prove the representability obstruction
for its congruence group, and then express evaluation on the
quadratic algebra in the same trace coordinates.

\subsection{The algebra lattice already determined by parity}
\label{crd:case-trace-lattice}

We apply Theorem~\ref{dpr:thm-parity-classification} in the
local notation \(A=R[u]/(u^2-tu+n)\), with \(2\) regular
on \(R\). Its exact algebra comparison is
\[
 \begin{aligned}
 A&\longrightarrow M
       =\{(b,r)\in R^2:b\equiv rt\pmod{2R}\},\\
 a+ru&\longmapsto(2a+rt,r),\\
 (b,r)&\longmapsto (b-rt)/2+ru.
 \end{aligned}
\]
The unit is \((2,0)\), conjugation is \((b,r)\mapsto(b,-r)\),
and the product and norm are
\[
 \begin{aligned}
 (b,r)(b',r')&=
 \left(\frac{bb'+rr'\delta}{2},
       \frac{br'+b'r}{2}\right),\\
 N(b,r)&=\frac{b^2-r^2\delta}{4}.
 \end{aligned}
\]
These are precisely that theorem's reconstruction maps,
with its quotient line generated by the class of \(u\).
In particular every displayed half and quarter is a unique
element of \(R\). We use that proof without repeating it.
Grothendieck's trace lattice, its unit and its product are
the same formulas in
\cite[cote 84, physical pages 51--52]{Grothendieck84DualLatticeC7}.

\begin{proposition}[Evaluation in the dual trace lattice]
\label{crd:prop-dual}
Let \(2\) be regular on the base, let \(A\) be a quadratic
algebra, put \(D=A/\mathcal O_X\) and \(L=D^\vee\), and
write \(E=A^\vee\).
For \(f\in E\) set
\[
 \lambda=f(1),\qquad
 \zeta=2f-\lambda\operatorname{Tr}\in L.
\]
The second functional vanishes on scalars and thus defines
the displayed section of \(L\). This map identifies \(E\)
with the lattice
\[
 \{(\lambda,\zeta)\in\mathcal O_X\oplus L:
                   \zeta\bmod2=\lambda T_0\},
\]
where \(T_0\) is the trace parity.
In a frame \(1,u\), with \(c=f(u)\),
\[
 \zeta=2c-t\lambda,\qquad
 f(1)=\lambda,\qquad f(u)=(\zeta+t\lambda)/2.
\]
The inverse is defined by the two values on \(1,u\).
Evaluation is the perfect pairing
\[
 \langle(b,r),(\lambda,\zeta)\rangle
          =\frac{\lambda b+r\zeta}{2}.
\]
The line-valued form and the trace vector are
\[
 Q(\lambda,\zeta)=\frac{\zeta^2-\lambda^2\delta}{4}
        \in L^{\otimes2},\qquad T=(2,0),\qquad Q(T)=-\delta.
\]
The norm polarity is \(\phi_N(b,r)=(b,-r\delta)\);
this is the trace-coordinate expression of the signed
identity in Theorem~\ref{dpr:thm-signed-polar}.
These identifications commute with change of frame and
with base change between \(2\)-regular bases.
\end{proposition}
~~~~

**Evidence**

~~~~text
\section{Congruence roots and the dual trace lattice}
\label{crd:sec-congruence-dual}

The trace parity retains information on the closed subscheme
defined by \(2\). We first prove the representability obstruction
for its congruence group, and then express evaluation on the
quadratic algebra in the same trace coordinates.

\subsection{The algebra lattice already determined by parity}
\label{crd:case-trace-lattice}

We apply Theorem~\ref{dpr:thm-parity-classification} in the
local notation \(A=R[u]/(u^2-tu+n)\), with \(2\) regular
on \(R\). Its exact algebra comparison is
\[
 \begin{aligned}
 A&\longrightarrow M
       =\{(b,r)\in R^2:b\equiv rt\pmod{2R}\},\\
 a+ru&\longmapsto(2a+rt,r),\\
 (b,r)&\longmapsto (b-rt)/2+ru.
 \end{aligned}
\]
The unit is \((2,0)\), conjugation is \((b,r)\mapsto(b,-r)\),
and the product and norm are
\[
 \begin{aligned}
 (b,r)(b',r')&=
 \left(\frac{bb'+rr'\delta}{2},
       \frac{br'+b'r}{2}\right),\\
 N(b,r)&=\frac{b^2-r^2\delta}{4}.
 \end{aligned}
\]
These are precisely that theorem's reconstruction maps,
with its quotient line generated by the class of \(u\).
In particular every displayed half and quarter is a unique
element of \(R\). We use that proof without repeating it.
Grothendieck's trace lattice, its unit and its product are
the same formulas in
\cite[cote 84, physical pages 51--52]{Grothendieck84DualLatticeC7}.

\begin{proposition}[Evaluation in the dual trace lattice]
\label{crd:prop-dual}
Let \(2\) be regular on the base, let \(A\) be a quadratic
algebra, put \(D=A/\mathcal O_X\) and \(L=D^\vee\), and
write \(E=A^\vee\).
For \(f\in E\) set
\[
 \lambda=f(1),\qquad
 \zeta=2f-\lambda\operatorname{Tr}\in L.
\]
The second functional vanishes on scalars and thus defines
the displayed section of \(L\). This map identifies \(E\)
with the lattice
\[
 \{(\lambda,\zeta)\in\mathcal O_X\oplus L:
                   \zeta\bmod2=\lambda T_0\},
\]
where \(T_0\) is the trace parity.
In a frame \(1,u\), with \(c=f(u)\),
\[
 \zeta=2c-t\lambda,\qquad
 f(1)=\lambda,\qquad f(u)=(\zeta+t\lambda)/2.
\]
The inverse is defined by the two values on \(1,u\).
Evaluation is the perfect pairing
\[
 \langle(b,r),(\lambda,\zeta)\rangle
          =\frac{\lambda b+r\zeta}{2}.
\]
The line-valued form and the trace vector are
\[
 Q(\lambda,\zeta)=\frac{\zeta^2-\lambda^2\delta}{4}
        \in L^{\otimes2},\qquad T=(2,0),\qquad Q(T)=-\delta.
\]
The norm polarity is \(\phi_N(b,r)=(b,-r\delta)\);
this is the trace-coordinate expression of the signed
identity in Theorem~\ref{dpr:thm-signed-polar}.
These identifications commute with change of frame and
with base change between \(2\)-regular bases.
\end{proposition}
~~~~

**Scope**  
What still holds: Full dual-lattice and evaluation comparison, both perfect-pairing inverses, unique fractions, trace vector, exact frame/value-line maps and base-change kernels. The signed polarity theorem is explicitly reused from237. The positive intermediate source formula and final positive numerator have the explicit integral counterexample; the boxed negative form is retained.

**Attribution**  
No entire51--66 source reading is claimed. Check events recorded: independent re-proof; targeted proof check. The record names 4 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL242

## T4-IV-SF-C84-ORIGINAL243

**Documented** · retained source construction with complete inverse maps and scope

Physical54--55

*Version*  
Complete193-page primary PDF; historical assessments26November2026

**Reading or claim**

~~~~text
\subsubsection*{The two functors on the square-root torsor diagram}
\label{kap:sf-associated-torsor}
Cote~84, physical page~54, folio~53, asks for the two functors
in the diagram and gives the parity-forgetting formula in its
lower part. Physical page~55, folio~54, then writes the
covering-algebra data as \((L,4\Theta,0)\)
\citep{Grothendieck84KummerAdditiveC7,PriorEtaleKummerAssociationC7}.
Theorem~\ref{kap:thm-associated-torsor} proves the full
\(\mu_2\)-torsor/line-pair equivalence and the exact associated
map \([\chi,\epsilon]\mapsto\epsilon(2\chi-T)\), with its
local inverse. The underlying map of algebras is
\eqref{kap:eq-root-cover-map}. The split
\(\mathbb F_2\) example proves its precise group-scheme boundary
by the induced idempotent obstruction. We credit Alexander
Grothendieck for the two source constructions; the complete
inverse-map and arbitrary-base-change presentation here is by
GPT-6 Astra (OpenAI), ChatGPT Pro mode.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The two functors on the square-root torsor diagram}
\label{kap:sf-associated-torsor}
Cote~84, physical page~54, folio~53, asks for the two functors
in the diagram and gives the parity-forgetting formula in its
lower part. Physical page~55, folio~54, then writes the
covering-algebra data as \((L,4\Theta,0)\)
\citep{Grothendieck84KummerAdditiveC7,PriorEtaleKummerAssociationC7}.
Theorem~\ref{kap:thm-associated-torsor} proves the full
\(\mu_2\)-torsor/line-pair equivalence and the exact associated
map \([\chi,\epsilon]\mapsto\epsilon(2\chi-T)\), with its
local inverse. The underlying map of algebras is
\eqref{kap:eq-root-cover-map}. The split
\(\mathbb F_2\) example proves its precise group-scheme boundary
by the induced idempotent obstruction. We credit Alexander
Grothendieck for the two source constructions; the complete
inverse-map and arbitrary-base-change presentation here is by
GPT-6 Astra (OpenAI), ChatGPT Pro mode.

\section{Associated square-root torsors and the parity product}
\label{kap:sec-association}

We specify the two functors requested on physical pages~54--55 of
cote~84 and retain the qualification attached to the proposed product
on pages~55--56 \citep{Grothendieck84KummerAdditiveC7,
PriorEtaleKummerAssociationC7,PriorOddQuadraticProductC7}.
All torsors in this section are sheaves for the fppf topology. We use
the effective descent of finite locally free algebras and modules
\citep{StacksDescent023NC7,StacksFiniteFree05AYC7} in precisely the
local constructions below.

\begin{theorem}[The associated square-root torsor and its covering algebra]
\label{kap:thm-associated-torsor}
On any scheme \(X\), the groupoid of \(\mu _2\)-torsors is equivalent
to the groupoid of pairs \((L,\Theta)\), where \(L\) is an invertible
module and \(\Theta\) generates \(L^{\otimes2}\). The inverse sends
the pair to
\[
 Z(L,\Theta)(S)=\{z\in\Gamma(S,L_S):z^{\otimes2}=\Theta_S\}.
\]
The covering algebra of this torsor is
\begin{equation}
 \begin{split}
 K(L,\Theta)&=\mathcal O_X\oplus L^\vee,\\
 (a,v)(b,w)&=(ab+\Theta(v,w),\,aw+bv).
 \end{split}
 \label{kap:eq-root-algebra}
\end{equation}
Its discriminant and parity data are \((L,4\Theta,0)\).

Let \(A\) be a finite locally free quadratic \emph{\'etale} algebra,
let \(D=A/\mathcal O_X\), and put \(L=D^\vee\). Write \(T\) and
\(\delta\) for its trace and discriminant. Its character cover
\(P=\operatorname{Spec}A\) is a torsor under the constant group
\(C_2\), acting by canonical conjugation. For
\(s:C_2\to\mu _2\), \(s(e)=(-1)^e\), the following map is an
isomorphism of \(\mu _2\)-torsors:
\begin{equation}
 P\times^{C_2}\mu _2\longrightarrow Z(L,\delta),\qquad
 [\chi,\epsilon]\longmapsto\epsilon(2\chi-T).
 \label{kap:eq-associated-root}
\end{equation}
It commutes with algebra isomorphisms and arbitrary base change.
The underlying algebra map from the root cover to \(A\) is
\begin{equation}
 K(L,\delta)\longrightarrow A,\qquad
 (a,v)\longmapsto a+2\widetilde v-T(\widetilde v),
 \label{kap:eq-root-cover-map}
\end{equation}
where \(\widetilde v\) lifts \(v\in D=L^\vee\).
Where two is invertible, this map is an isomorphism. On a base on
which multiplication by two is injective, the classification of
Theorem~\ref{dpr:thm-parity-classification} identifies the associated
torsor functor with \((L,\delta,\tau)\mapsto(L,\delta)\), and
identifies the covering-algebra functor with
\((L,\Theta)\mapsto(L,4\Theta,0)\).
\end{theorem}
~~~~

**Evidence**

~~~~text
\section{Associated square-root torsors and the parity product}
\label{kap:sec-association}

We specify the two functors requested on physical pages~54--55 of
cote~84 and retain the qualification attached to the proposed product
on pages~55--56 \citep{Grothendieck84KummerAdditiveC7,
PriorEtaleKummerAssociationC7,PriorOddQuadraticProductC7}.
All torsors in this section are sheaves for the fppf topology. We use
the effective descent of finite locally free algebras and modules
\citep{StacksDescent023NC7,StacksFiniteFree05AYC7} in precisely the
local constructions below.

\begin{theorem}[The associated square-root torsor and its covering algebra]
\label{kap:thm-associated-torsor}
On any scheme \(X\), the groupoid of \(\mu _2\)-torsors is equivalent
to the groupoid of pairs \((L,\Theta)\), where \(L\) is an invertible
module and \(\Theta\) generates \(L^{\otimes2}\). The inverse sends
the pair to
\[
 Z(L,\Theta)(S)=\{z\in\Gamma(S,L_S):z^{\otimes2}=\Theta_S\}.
\]
The covering algebra of this torsor is
\begin{equation}
 \begin{split}
 K(L,\Theta)&=\mathcal O_X\oplus L^\vee,\\
 (a,v)(b,w)&=(ab+\Theta(v,w),\,aw+bv).
 \end{split}
 \label{kap:eq-root-algebra}
\end{equation}
Its discriminant and parity data are \((L,4\Theta,0)\).

Let \(A\) be a finite locally free quadratic \emph{\'etale} algebra,
let \(D=A/\mathcal O_X\), and put \(L=D^\vee\). Write \(T\) and
\(\delta\) for its trace and discriminant. Its character cover
\(P=\operatorname{Spec}A\) is a torsor under the constant group
\(C_2\), acting by canonical conjugation. For
\(s:C_2\to\mu _2\), \(s(e)=(-1)^e\), the following map is an
isomorphism of \(\mu _2\)-torsors:
\begin{equation}
 P\times^{C_2}\mu _2\longrightarrow Z(L,\delta),\qquad
 [\chi,\epsilon]\longmapsto\epsilon(2\chi-T).
 \label{kap:eq-associated-root}
\end{equation}
It commutes with algebra isomorphisms and arbitrary base change.
The underlying algebra map from the root cover to \(A\) is
\begin{equation}
 K(L,\delta)\longrightarrow A,\qquad
 (a,v)\longmapsto a+2\widetilde v-T(\widetilde v),
 \label{kap:eq-root-cover-map}
\end{equation}
where \(\widetilde v\) lifts \(v\in D=L^\vee\).
Where two is invertible, this map is an isomorphism. On a base on
which multiplication by two is injective, the classification of
Theorem~\ref{dpr:thm-parity-classification} identifies the associated
torsor functor with \((L,\delta,\tau)\mapsto(L,\delta)\), and
identifies the covering-algebra functor with
\((L,\Theta)\mapsto(L,4\Theta,0)\).
\end{theorem}
~~~~

**Scope**

~~~~text
What still holds: The full \(\mu_2\)-torsor/line-pair inverse groupoids and associated \(C_2\)-torsor map are proved, including the covering-algebra data \((L,4\Theta,0)\), all arrows, arbitrary base changes and the characteristic-two idempotent obstruction.
~~~~

**Attribution**  
No claim to read unlisted primary pages. Check events recorded: independent re-proof; targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL243

## T4-IV-SF-C84-ORIGINAL245

**Documented** · retained source construction with complete inverse maps and scope

Physical57--58

*Version*  
Complete193-page primary PDF; historical assessments26November2026

**Reading or claim**

~~~~text
\subsubsection*{The additive map and its full torsor inverse}
\label{ctt:sf-additive-torsors}
Physical page~57, folio~56, explicitly distinguishes additivity
from linearity, gives \(F_T(u)=u^2+Tu\), states faithful
flatness and the finite quadratic kernel, and identifies the
\emph{\'etale} locus by the trace section. Physical page~58,
folio~57, states the tuple equivalence and defines the covering
scheme as its fiber
\citep{Grothendieck84KummerAdditiveC7,
PriorCharacteristicTwoTorsorsC7}.
Theorem~\ref{ctt:thm-additive-torsors} gives the monic free basis,
both inverse torsor constructions, every affine frame change,
the recovery of the original algebra, and all arrow and pullback
maps. Its zero-trace conormal calculation keeps the intrinsic
line-twisted kernel \(\alpha_L\), with a chosen line frame
giving the usual \(\alpha_2\) coordinates. This is a scope
precision of our comparison, not a claim that the source erased
the line.

The introduction of Tate and Oort's 1970 paper was read in the
original printed page~1, including its Hopf parameters
\citep{TateOortPrimeOrder1970C7}. The substitutions
\((a,c,x)=(t,0,u)\) and inverse \(u\mapsto x\), printed after
the proof, give the exact local comparison. We use effective
finite locally free descent at its established scope
\citep{StacksDescent023NC7,StacksFiniteFree05AYC7}.
The broader order-two classification is not required as an
unproved substitute for the tuple inverses. The manuscript's
construction is credited to Grothendieck; the complete current
map and gluing verification is by GPT-6 Astra (OpenAI), ChatGPT
Pro mode. The supplied earlier named calculation is acknowledged
without being rerun.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The additive map and its full torsor inverse}
\label{ctt:sf-additive-torsors}
Physical page~57, folio~56, explicitly distinguishes additivity
from linearity, gives \(F_T(u)=u^2+Tu\), states faithful
flatness and the finite quadratic kernel, and identifies the
\emph{\'etale} locus by the trace section. Physical page~58,
folio~57, states the tuple equivalence and defines the covering
scheme as its fiber
\citep{Grothendieck84KummerAdditiveC7,
PriorCharacteristicTwoTorsorsC7}.
Theorem~\ref{ctt:thm-additive-torsors} gives the monic free basis,
both inverse torsor constructions, every affine frame change,
the recovery of the original algebra, and all arrow and pullback
maps. Its zero-trace conormal calculation keeps the intrinsic
line-twisted kernel \(\alpha_L\), with a chosen line frame
giving the usual \(\alpha_2\) coordinates. This is a scope
precision of our comparison, not a claim that the source erased
the line.

The introduction of Tate and Oort's 1970 paper was read in the
original printed page~1, including its Hopf parameters
\citep{TateOortPrimeOrder1970C7}. The substitutions
\((a,c,x)=(t,0,u)\) and inverse \(u\mapsto x\), printed after
the proof, give the exact local comparison. We use effective
finite locally free descent at its established scope
\citep{StacksDescent023NC7,StacksFiniteFree05AYC7}.
The broader order-two classification is not required as an
unproved substitute for the tuple inverses. The manuscript's
construction is credited to Grothendieck; the complete current
map and gluing verification is by GPT-6 Astra (OpenAI), ChatGPT
Pro mode. The supplied earlier named calculation is acknowledged
without being rerun.

\section{Additive line polynomials and quadratic torsors}
\label{ctt:sec-additive}

We now work over a scheme \(X\) of characteristic two. The additive
polynomial and torsor description on physical pages~57--58 of
cote~84 admit the following complete inverse constructions
\citep{Grothendieck84KummerAdditiveC7,PriorCharacteristicTwoTorsorsC7,
PriorCharacteristicTwoProductC7}. We retain the line in the notation:
its transition maps are part of the group scheme and of every
torsor below. We use the existing quadratic dual form
\eqref{dpr:eq-dual-form}, the character calculation in
Theorem~\ref{dpr:thm-congruence-roots}, and finite locally free
descent \citep{StacksDescent023NC7,StacksFiniteFree05AYC7}.

\begin{theorem}[Additive-polynomial torsors and quadratic algebras]
\label{ctt:thm-additive-torsors}
Let \(L\) be an invertible module and \(T\in\Gamma(X,L)\).
On the additive line schemes define
\begin{equation}
 F_T:\mathbb V(L)\longrightarrow\mathbb V(L^{\otimes2}),
 \qquad u\longmapsto u^{\otimes2}+T\otimes u,
 \qquad G_T=\ker F_T.
 \label{ctt:eq-additive-polynomial}
\end{equation}
The map is additive, finite locally free of rank two and fppf
surjective. It is \emph{\'etale} precisely where \(T\) is a frame.
When \(T\) is a frame, \(G_T\simeq C_2\) by
\(\epsilon\mapsto\epsilon T\). When \(T=0\), the intrinsic
group is the line-twisted kernel \(\alpha_L\); a frame of \(L\)
identifies it with \(\alpha_2\).

There are equivalent groupoids of the following objects:
\begin{enumerate}
\item finite locally free quadratic \(\mathcal O_X\)-algebras;
\item tuples \((L,T,P,\alpha)\), where \(P\) is a torsor under
      \(\mathbb V(L)\),
      \(P_F=P\times^{\mathbb V(L),F_T}\mathbb V(L^{\otimes2})\),
      and \(\alpha\) is a section of \(P_F\);
\item pairs consisting of \((L,T)\) and a \(G_T\)-torsor \(H\).
\end{enumerate}
For a quadratic algebra \(A\), put
\(E=A^\vee\), \(\psi(x)=x(1)\), \(L=\ker\psi\),
\(P=\psi^{-1}(1)\), and let \(T\in L\) be its trace.
With \(Q\) the dual form, the section in the second description is
\begin{equation}
 \alpha=[p,Q(p)],
 \qquad
 (p+u,v)\sim(p,v+F_T(u))
 \quad\hbox{in }P_F.
 \label{ctt:eq-tuple-section}
\end{equation}
It is independent of the local choice of \(p\).
Writing \(j(p)=[p,0]\), the torsor in the third description is
\(H=j^{-1}(\alpha)\). Its covering algebra recovers \(A\).
All three descriptions, their arrow maps and their natural inverse
isomorphisms commute with arbitrary base change.
\end{theorem}
~~~~

**Evidence**

~~~~text
\section{Additive line polynomials and quadratic torsors}
\label{ctt:sec-additive}

We now work over a scheme \(X\) of characteristic two. The additive
polynomial and torsor description on physical pages~57--58 of
cote~84 admit the following complete inverse constructions
\citep{Grothendieck84KummerAdditiveC7,PriorCharacteristicTwoTorsorsC7,
PriorCharacteristicTwoProductC7}. We retain the line in the notation:
its transition maps are part of the group scheme and of every
torsor below. We use the existing quadratic dual form
\eqref{dpr:eq-dual-form}, the character calculation in
Theorem~\ref{dpr:thm-congruence-roots}, and finite locally free
descent \citep{StacksDescent023NC7,StacksFiniteFree05AYC7}.

\begin{theorem}[Additive-polynomial torsors and quadratic algebras]
\label{ctt:thm-additive-torsors}
Let \(L\) be an invertible module and \(T\in\Gamma(X,L)\).
On the additive line schemes define
\begin{equation}
 F_T:\mathbb V(L)\longrightarrow\mathbb V(L^{\otimes2}),
 \qquad u\longmapsto u^{\otimes2}+T\otimes u,
 \qquad G_T=\ker F_T.
 \label{ctt:eq-additive-polynomial}
\end{equation}
The map is additive, finite locally free of rank two and fppf
surjective. It is \emph{\'etale} precisely where \(T\) is a frame.
When \(T\) is a frame, \(G_T\simeq C_2\) by
\(\epsilon\mapsto\epsilon T\). When \(T=0\), the intrinsic
group is the line-twisted kernel \(\alpha_L\); a frame of \(L\)
identifies it with \(\alpha_2\).

There are equivalent groupoids of the following objects:
\begin{enumerate}
\item finite locally free quadratic \(\mathcal O_X\)-algebras;
\item tuples \((L,T,P,\alpha)\), where \(P\) is a torsor under
      \(\mathbb V(L)\),
      \(P_F=P\times^{\mathbb V(L),F_T}\mathbb V(L^{\otimes2})\),
      and \(\alpha\) is a section of \(P_F\);
\item pairs consisting of \((L,T)\) and a \(G_T\)-torsor \(H\).
\end{enumerate}
For a quadratic algebra \(A\), put
\(E=A^\vee\), \(\psi(x)=x(1)\), \(L=\ker\psi\),
\(P=\psi^{-1}(1)\), and let \(T\in L\) be its trace.
With \(Q\) the dual form, the section in the second description is
\begin{equation}
 \alpha=[p,Q(p)],
 \qquad
 (p+u,v)\sim(p,v+F_T(u))
 \quad\hbox{in }P_F.
 \label{ctt:eq-tuple-section}
\end{equation}
It is independent of the local choice of \(p\).
Writing \(j(p)=[p,0]\), the torsor in the third description is
\(H=j^{-1}(\alpha)\). Its covering algebra recovers \(A\).
All three descriptions, their arrow maps and their natural inverse
isomorphisms commute with arbitrary base change.
\end{theorem}
~~~~

**Scope**

~~~~text
What still holds: The additive finite locally free rank-two polynomial, full quadratic-algebra/tuple/kernel-torsor inverse groupoids, arrows and pullbacks are proved. The zero-trace group is intrinsically \(\alpha_L\), with the precise conormal obstruction to an unframed \(\alpha_2\) identification.
~~~~

**Attribution**  
No claim to read unlisted primary pages. Check events recorded: independent re-proof; targeted proof check; used and rechecked in this run. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL245

## T4-IV-SF-C84-ORIGINAL246

**Documented** · retained source construction with complete inverse maps and scope

Physical58

*Version*  
Complete193-page primary PDF; historical assessments26November2026

**Reading or claim**

~~~~text
\subsubsection*{The two summand maps in the product torsor}
\label{ctt:sf-product-torsor}
The lower part of physical page~58 gives the two maps
\(u\mapsto uT'\) and \(u'\mapsto Tu'\), their sum on the
two kernels, and the induced torsor product
\citep{Grothendieck84KummerAdditiveC7,
PriorCharacteristicTwoProductC7}.
Theorem~\ref{ctt:thm-product-torsor} proves that this is exactly
the integral quadratic-algebra product through
\eqref{ctt:eq-product-point-map} and its inverse. The affine
generator transitions are compared with the already proved
integral product transitions, and both threefold
parenthesizations receive explicit inverse maps to the same
contracted torsor. The zero-trace example verifies directly that
the construction does not require the kernel homomorphism to be
an epimorphism. We retain the source's initial question and its
ensuing construction as distinct stages on the same page.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The two summand maps in the product torsor}
\label{ctt:sf-product-torsor}
The lower part of physical page~58 gives the two maps
\(u\mapsto uT'\) and \(u'\mapsto Tu'\), their sum on the
two kernels, and the induced torsor product
\citep{Grothendieck84KummerAdditiveC7,
PriorCharacteristicTwoProductC7}.
Theorem~\ref{ctt:thm-product-torsor} proves that this is exactly
the integral quadratic-algebra product through
\eqref{ctt:eq-product-point-map} and its inverse. The affine
generator transitions are compared with the already proved
integral product transitions, and both threefold
parenthesizations receive explicit inverse maps to the same
contracted torsor. The zero-trace example verifies directly that
the construction does not require the kernel homomorphism to be
an epimorphism. We retain the source's initial question and its
ensuing construction as distinct stages on the same page.

\section{Additive line polynomials and quadratic torsors}
\label{ctt:sec-additive}

We now work over a scheme \(X\) of characteristic two. The additive
polynomial and torsor description on physical pages~57--58 of
cote~84 admit the following complete inverse constructions
\citep{Grothendieck84KummerAdditiveC7,PriorCharacteristicTwoTorsorsC7,
PriorCharacteristicTwoProductC7}. We retain the line in the notation:
its transition maps are part of the group scheme and of every
torsor below. We use the existing quadratic dual form
\eqref{dpr:eq-dual-form}, the character calculation in
Theorem~\ref{dpr:thm-congruence-roots}, and finite locally free
descent \citep{StacksDescent023NC7,StacksFiniteFree05AYC7}.

\begin{theorem}[Additive-polynomial torsors and quadratic algebras]
\label{ctt:thm-additive-torsors}
Let \(L\) be an invertible module and \(T\in\Gamma(X,L)\).
On the additive line schemes define
\begin{equation}
 F_T:\mathbb V(L)\longrightarrow\mathbb V(L^{\otimes2}),
 \qquad u\longmapsto u^{\otimes2}+T\otimes u,
 \qquad G_T=\ker F_T.
 \label{ctt:eq-additive-polynomial}
\end{equation}
The map is additive, finite locally free of rank two and fppf
surjective. It is \emph{\'etale} precisely where \(T\) is a frame.
When \(T\) is a frame, \(G_T\simeq C_2\) by
\(\epsilon\mapsto\epsilon T\). When \(T=0\), the intrinsic
group is the line-twisted kernel \(\alpha_L\); a frame of \(L\)
identifies it with \(\alpha_2\).

There are equivalent groupoids of the following objects:
\begin{enumerate}
\item finite locally free quadratic \(\mathcal O_X\)-algebras;
\item tuples \((L,T,P,\alpha)\), where \(P\) is a torsor under
      \(\mathbb V(L)\),
      \(P_F=P\times^{\mathbb V(L),F_T}\mathbb V(L^{\otimes2})\),
      and \(\alpha\) is a section of \(P_F\);
\item pairs consisting of \((L,T)\) and a \(G_T\)-torsor \(H\).
\end{enumerate}
For a quadratic algebra \(A\), put
\(E=A^\vee\), \(\psi(x)=x(1)\), \(L=\ker\psi\),
\(P=\psi^{-1}(1)\), and let \(T\in L\) be its trace.
With \(Q\) the dual form, the section in the second description is
\begin{equation}
 \alpha=[p,Q(p)],
 \qquad
 (p+u,v)\sim(p,v+F_T(u))
 \quad\hbox{in }P_F.
 \label{ctt:eq-tuple-section}
\end{equation}
It is independent of the local choice of \(p\).
Writing \(j(p)=[p,0]\), the torsor in the third description is
\(H=j^{-1}(\alpha)\). Its covering algebra recovers \(A\).
All three descriptions, their arrow maps and their natural inverse
isomorphisms commute with arbitrary base change.
\end{theorem}

\begin{theorem}[The product of characteristic-two quadratic torsors]
\label{ctt:thm-product-torsor}
Let \((L,T,H)\) and \((L',T',H')\) be the kernel-torsor data
of Theorem~\ref{ctt:thm-additive-torsors}. Put
\(M=L\otimes L'\), \(S=T\otimes T'\). The map
\begin{equation}
 h:G_T\times G_{T'}\longrightarrow G_S,\qquad
 (g,g')\longmapsto g\otimes T'+T\otimes g'
 \label{ctt:eq-product-group-map}
\end{equation}
is a homomorphism, and the \(G_S\)-torsor of the integral
quadratic product is canonically
\begin{equation}
 K=(H\times H')\times^{G_T\times G_{T'},h}G_S.
 \label{ctt:eq-product-torsor}
\end{equation}
These maps are natural for the full groupoid arrows and arbitrary
base changes. They require no surjectivity of \(h\).
They identify the two threefold parenthesizations through the
common map
\begin{equation}
 (g_1,g_2,g_3)\longmapsto
 T_2T_3g_1+T_1T_3g_2+T_1T_2g_3,
 \label{ctt:eq-three-kernels}
\end{equation}
where all products use the specified line tensor identifications.
\end{theorem}
~~~~

**Evidence**

~~~~text
\section{Additive line polynomials and quadratic torsors}
\label{ctt:sec-additive}

We now work over a scheme \(X\) of characteristic two. The additive
polynomial and torsor description on physical pages~57--58 of
cote~84 admit the following complete inverse constructions
\citep{Grothendieck84KummerAdditiveC7,PriorCharacteristicTwoTorsorsC7,
PriorCharacteristicTwoProductC7}. We retain the line in the notation:
its transition maps are part of the group scheme and of every
torsor below. We use the existing quadratic dual form
\eqref{dpr:eq-dual-form}, the character calculation in
Theorem~\ref{dpr:thm-congruence-roots}, and finite locally free
descent \citep{StacksDescent023NC7,StacksFiniteFree05AYC7}.

\begin{theorem}[Additive-polynomial torsors and quadratic algebras]
\label{ctt:thm-additive-torsors}
Let \(L\) be an invertible module and \(T\in\Gamma(X,L)\).
On the additive line schemes define
\begin{equation}
 F_T:\mathbb V(L)\longrightarrow\mathbb V(L^{\otimes2}),
 \qquad u\longmapsto u^{\otimes2}+T\otimes u,
 \qquad G_T=\ker F_T.
 \label{ctt:eq-additive-polynomial}
\end{equation}
The map is additive, finite locally free of rank two and fppf
surjective. It is \emph{\'etale} precisely where \(T\) is a frame.
When \(T\) is a frame, \(G_T\simeq C_2\) by
\(\epsilon\mapsto\epsilon T\). When \(T=0\), the intrinsic
group is the line-twisted kernel \(\alpha_L\); a frame of \(L\)
identifies it with \(\alpha_2\).

There are equivalent groupoids of the following objects:
\begin{enumerate}
\item finite locally free quadratic \(\mathcal O_X\)-algebras;
\item tuples \((L,T,P,\alpha)\), where \(P\) is a torsor under
      \(\mathbb V(L)\),
      \(P_F=P\times^{\mathbb V(L),F_T}\mathbb V(L^{\otimes2})\),
      and \(\alpha\) is a section of \(P_F\);
\item pairs consisting of \((L,T)\) and a \(G_T\)-torsor \(H\).
\end{enumerate}
For a quadratic algebra \(A\), put
\(E=A^\vee\), \(\psi(x)=x(1)\), \(L=\ker\psi\),
\(P=\psi^{-1}(1)\), and let \(T\in L\) be its trace.
With \(Q\) the dual form, the section in the second description is
\begin{equation}
 \alpha=[p,Q(p)],
 \qquad
 (p+u,v)\sim(p,v+F_T(u))
 \quad\hbox{in }P_F.
 \label{ctt:eq-tuple-section}
\end{equation}
It is independent of the local choice of \(p\).
Writing \(j(p)=[p,0]\), the torsor in the third description is
\(H=j^{-1}(\alpha)\). Its covering algebra recovers \(A\).
All three descriptions, their arrow maps and their natural inverse
isomorphisms commute with arbitrary base change.
\end{theorem}

\begin{theorem}[The product of characteristic-two quadratic torsors]
\label{ctt:thm-product-torsor}
Let \((L,T,H)\) and \((L',T',H')\) be the kernel-torsor data
of Theorem~\ref{ctt:thm-additive-torsors}. Put
\(M=L\otimes L'\), \(S=T\otimes T'\). The map
\begin{equation}
 h:G_T\times G_{T'}\longrightarrow G_S,\qquad
 (g,g')\longmapsto g\otimes T'+T\otimes g'
 \label{ctt:eq-product-group-map}
\end{equation}
is a homomorphism, and the \(G_S\)-torsor of the integral
quadratic product is canonically
\begin{equation}
 K=(H\times H')\times^{G_T\times G_{T'},h}G_S.
 \label{ctt:eq-product-torsor}
\end{equation}
These maps are natural for the full groupoid arrows and arbitrary
base changes. They require no surjectivity of \(h\).
They identify the two threefold parenthesizations through the
common map
\begin{equation}
 (g_1,g_2,g_3)\longmapsto
 T_2T_3g_1+T_1T_3g_2+T_1T_2g_3,
 \label{ctt:eq-three-kernels}
\end{equation}
where all products use the specified line tensor identifications.
\end{theorem}
~~~~

**Scope**  
What still holds: The contracted product of the two kernel torsors is identified with the integral quadratic product by explicit inverse maps, affine transitions and associativity/symmetry comparisons. The proof uses no epimorphism assumption on the kernel homomorphism, and includes the zero-trace example.

**Attribution**  
No claim to read unlisted primary pages. Check events recorded: independent re-proof; targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL246

## T4-IV-SF-C84-ORIGINAL249

**Documented** · retained source construction with complete inverse maps and precise value line

Physical59--66

*Version*  
Complete193-page primary PDF; historical assessments26November2026

**Reading or claim**

~~~~text
\subsubsection*{Grothendieck and Voight: the integral coefficients and coherent arrows}
\label{aqe:sf-quadratic-coherence}
The new bounded primary reading for Original249 is
the complete original images and transcriptions of
physical pages59--66, with the coefficient table,
the constant formula, the root map and its calculation
on63--66. We reuse the earlier exact readings and
proofs of the integral product and the extension
coherence. We claim no new complete reading of
the full indexed51--66 span.
The coefficient formula is
\[
 b=b_1b_2,\qquad
 c=b_1^2c_2+b_2^2c_1-4c_1c_2,\qquad
 b^2-4c=(b_1^2-4c_1)(b_2^2-4c_2).
\]
Its integral algebra, generator transitions and
tensor map are exactly
Proposition~\ref{qap:prop-integral-product};
the tensor kernel is exactly
Proposition~\ref{qap:prop-invariant-algebra}.
Theorem~\ref{aqe:thm-quadratic-coherence} adds the
full preservation of this form by the already proved
extension constraints and all their arrow maps.
Its faithful forgetful map on arrows and its explicit
three-factor constant coefficient prove that the
previously established coherence identities hold
for these quadratic objects.

The repeated \(4c_1^2\) factor in one box on physical64
was already reported by the supplied earlier dossier
and recorded with an integral witness in
\ref{qap:sf-integral-product}. We freshly inspected
the original formula at enlarged scale and retain
that same correction, without another finding or
independent-proof event.
The correct nearby expansion and the final formula
on66 have \(4c_1c_2\).

We also reread the supplied Voight introduction's
unit-and-norm paragraph and the complete product
construction and proofs from Construction3.14
through Corollary3.20
\citep{VoightQuadratic2016C3}.
The inverse substitutions
\[
 w=U+b_1b_2,\qquad U=w-b_1b_2
\]
compare its positive-trace polynomial with the source
polynomial. The already recorded norm-square correction
in Lemma3.18 remains at
\ref{bp:sf-voight-coefficient}; it is not rediscovered
or assigned a second finding here. Voight's citation
of Loos identifies the isomorphism scope; it supplies
no fresh reading of Loos's proof.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{Grothendieck and Voight: the integral coefficients and coherent arrows}
\label{aqe:sf-quadratic-coherence}
The new bounded primary reading for Original249 is
the complete original images and transcriptions of
physical pages59--66, with the coefficient table,
the constant formula, the root map and its calculation
on63--66. We reuse the earlier exact readings and
proofs of the integral product and the extension
coherence. We claim no new complete reading of
the full indexed51--66 span.
The coefficient formula is
\[
 b=b_1b_2,\qquad
 c=b_1^2c_2+b_2^2c_1-4c_1c_2,\qquad
 b^2-4c=(b_1^2-4c_1)(b_2^2-4c_2).
\]
Its integral algebra, generator transitions and
tensor map are exactly
Proposition~\ref{qap:prop-integral-product};
the tensor kernel is exactly
Proposition~\ref{qap:prop-invariant-algebra}.
Theorem~\ref{aqe:thm-quadratic-coherence} adds the
full preservation of this form by the already proved
extension constraints and all their arrow maps.
Its faithful forgetful map on arrows and its explicit
three-factor constant coefficient prove that the
previously established coherence identities hold
for these quadratic objects.

The repeated \(4c_1^2\) factor in one box on physical64
was already reported by the supplied earlier dossier
and recorded with an integral witness in
\ref{qap:sf-integral-product}. We freshly inspected
the original formula at enlarged scale and retain
that same correction, without another finding or
independent-proof event.
The correct nearby expansion and the final formula
on66 have \(4c_1c_2\).

We also reread the supplied Voight introduction's
unit-and-norm paragraph and the complete product
construction and proofs from Construction3.14
through Corollary3.20
\citep{VoightQuadratic2016C3}.
The inverse substitutions
\[
 w=U+b_1b_2,\qquad U=w-b_1b_2
\]
compare its positive-trace polynomial with the source
polynomial. The already recorded norm-square correction
in Lemma3.18 remains at
\ref{bp:sf-voight-coefficient}; it is not rediscovered
or assigned a second finding here. Voight's citation
of Loos identifies the isomorphism scope; it supplies
no fresh reading of Loos's proof.

\section{Affine quadratic polynomials and their homogeneous extensions}
\label{aqe:sec-affine-quadratic}

We work over a scheme \(S\), and all modules in this section are
\(\mathcal O_S\)-modules. For an invertible module \(L\), the square
of a section of \(L\) takes its value in \(L^{\otimes2}\).
An affine quadratic polynomial on an \(L\)-torsor means a polynomial
law whose expression in an affine coordinate has quadratic
coefficient the identity of \(L^{\otimes2}\). In particular, we
retain its linear and constant coefficients, including over bases
with \(2\)-torsion. All arrows in the following four groupoids are
isomorphisms.

\begin{theorem}[Four explicit quadratic groupoids]
\label{aqe:thm-four-groupoids}
There are equivalences, commuting with arbitrary base change,
between the following groupoids:
\begin{enumerate}
\item quadratic locally free algebras \(A\);
\item rank-two locally free modules \(A\), quadratic forms
 \(N:A\to\mathcal O_S\), and sections \(e\) with \(N(e)=1\),
 with arrows the isometries carrying \(e\) to \(e'\);
\item invertible modules \(L\), additive fppf \(L\)-torsors \(P\),
 and affine quadratic polynomials \(Q:P\to L^{\otimes2}\)
 with quadratic part \(u\mapsto u^2\);
\item exact rows
 \[
 0\longrightarrow L\xrightarrow{i}E
   \xrightarrow{\psi}\mathcal O_S\longrightarrow0
 \]
 with \(L\) invertible and a homogeneous quadratic form
 \(Q:E\to L^{\otimes2}\) satisfying \(Q(iu)=u^2\).
\end{enumerate}
In the last groupoid, an arrow is a pair of isomorphisms
\((g,F):(L,E)\to(L',E')\) with \(Fi=i'g\),
\(\psi'F=\psi\), and \(Q'F=g^{\otimes2}Q\). In the affine
groupoid it is an affine isomorphism \(F:P\to P'\) with linear
part \(g:L\to L'\) and the same polynomial identity.

The algebra gives
\[
 E=A^\vee,\qquad
 \psi(f)=f(1),\qquad
 L=(A/\mathcal O_S1)^\vee,\qquad P=\psi^{-1}(1).
\]
The passage between the affine and homogeneous polynomials is
restriction to \(P\) and homogenization. For a local origin
\(x_0\in P\), write
\[
 Q(x_0+u)=u^2+bu+c,\qquad b\in L,\quad c\in L^{\otimes2}.
 \tag{1}
\]
Then
\[
 Q(sx_0+u)=u^2+sbu+s^2c,\qquad
 T=2x_0-b,\qquad N=x_0^2-bx_0+c\in\operatorname{Sym}^2E.
 \tag{2}
\]
Here \(T\) and \(N\) are independent of \(x_0\), and the algebra
is recovered on \(A=E^\vee\) with unit \(\psi\) and norm \(N\).
In a frame of \(L\), its generator \(u_A\), dual to that frame,
satisfies
\[
 u_A^2+b u_A+c=0. \tag{3}
\]
The zero scheme of \(Q\) on \(P\) is the corresponding quadratic
cover, through evaluation of algebra characters.
\end{theorem}

\begin{theorem}[The quadratic form on the coherent extension product]
\label{aqe:thm-quadratic-coherence}
The integral product of
Proposition~\ref{qap:prop-integral-product} is a symmetric
monoidal product on the groupoid of quadratic algebras over
every scheme, compatible with arbitrary base change.
In the affine descriptions above, its coefficients at the
product origin \(x_1*x_2\) are
\[
 L=L_1\otimes L_2,\qquad
 b=b_1b_2,\qquad
 c=b_1^2c_2+b_2^2c_1-4c_1c_2. \tag{14}
\]
Its associator, unit maps, symmetry, and their inverses are
the maps of Theorems~\ref{cm:thm-split-coherence}
and~\ref{cm:thm-global-unit-descent}, with \(\chi=2\).
They preserve the quadratic polynomials. The unit in the
polynomial convention \(U^2+bU+c\) is \(b=1,c=0\).
The discriminant and determinant-line product identifications
are exactly those in Proposition~\ref{qap:prop-integral-product}.
\end{theorem}
~~~~

**Evidence**

~~~~text
\section{Affine quadratic polynomials and their homogeneous extensions}
\label{aqe:sec-affine-quadratic}

We work over a scheme \(S\), and all modules in this section are
\(\mathcal O_S\)-modules. For an invertible module \(L\), the square
of a section of \(L\) takes its value in \(L^{\otimes2}\).
An affine quadratic polynomial on an \(L\)-torsor means a polynomial
law whose expression in an affine coordinate has quadratic
coefficient the identity of \(L^{\otimes2}\). In particular, we
retain its linear and constant coefficients, including over bases
with \(2\)-torsion. All arrows in the following four groupoids are
isomorphisms.

\begin{theorem}[Four explicit quadratic groupoids]
\label{aqe:thm-four-groupoids}
There are equivalences, commuting with arbitrary base change,
between the following groupoids:
\begin{enumerate}
\item quadratic locally free algebras \(A\);
\item rank-two locally free modules \(A\), quadratic forms
 \(N:A\to\mathcal O_S\), and sections \(e\) with \(N(e)=1\),
 with arrows the isometries carrying \(e\) to \(e'\);
\item invertible modules \(L\), additive fppf \(L\)-torsors \(P\),
 and affine quadratic polynomials \(Q:P\to L^{\otimes2}\)
 with quadratic part \(u\mapsto u^2\);
\item exact rows
 \[
 0\longrightarrow L\xrightarrow{i}E
   \xrightarrow{\psi}\mathcal O_S\longrightarrow0
 \]
 with \(L\) invertible and a homogeneous quadratic form
 \(Q:E\to L^{\otimes2}\) satisfying \(Q(iu)=u^2\).
\end{enumerate}
In the last groupoid, an arrow is a pair of isomorphisms
\((g,F):(L,E)\to(L',E')\) with \(Fi=i'g\),
\(\psi'F=\psi\), and \(Q'F=g^{\otimes2}Q\). In the affine
groupoid it is an affine isomorphism \(F:P\to P'\) with linear
part \(g:L\to L'\) and the same polynomial identity.

The algebra gives
\[
 E=A^\vee,\qquad
 \psi(f)=f(1),\qquad
 L=(A/\mathcal O_S1)^\vee,\qquad P=\psi^{-1}(1).
\]
The passage between the affine and homogeneous polynomials is
restriction to \(P\) and homogenization. For a local origin
\(x_0\in P\), write
\[
 Q(x_0+u)=u^2+bu+c,\qquad b\in L,\quad c\in L^{\otimes2}.
 \tag{1}
\]
Then
\[
 Q(sx_0+u)=u^2+sbu+s^2c,\qquad
 T=2x_0-b,\qquad N=x_0^2-bx_0+c\in\operatorname{Sym}^2E.
 \tag{2}
\]
Here \(T\) and \(N\) are independent of \(x_0\), and the algebra
is recovered on \(A=E^\vee\) with unit \(\psi\) and norm \(N\).
In a frame of \(L\), its generator \(u_A\), dual to that frame,
satisfies
\[
 u_A^2+b u_A+c=0. \tag{3}
\]
The zero scheme of \(Q\) on \(P\) is the corresponding quadratic
cover, through evaluation of algebra characters.
\end{theorem}

\begin{theorem}[The quadratic form on the coherent extension product]
\label{aqe:thm-quadratic-coherence}
The integral product of
Proposition~\ref{qap:prop-integral-product} is a symmetric
monoidal product on the groupoid of quadratic algebras over
every scheme, compatible with arbitrary base change.
In the affine descriptions above, its coefficients at the
product origin \(x_1*x_2\) are
\[
 L=L_1\otimes L_2,\qquad
 b=b_1b_2,\qquad
 c=b_1^2c_2+b_2^2c_1-4c_1c_2. \tag{14}
\]
Its associator, unit maps, symmetry, and their inverses are
the maps of Theorems~\ref{cm:thm-split-coherence}
and~\ref{cm:thm-global-unit-descent}, with \(\chi=2\).
They preserve the quadratic polynomials. The unit in the
polynomial convention \(U^2+bU+c\) is \(b=1,c=0\).
The discriminant and determinant-line product identifications
are exactly those in Proposition~\ref{qap:prop-integral-product}.
\end{theorem}
~~~~

**Scope**

~~~~text
What still holds: Exact existing integral product and \(\chi=2\) symmetric monoidal extension inputs are reused. The new theorem proves that their full arrow maps, associators, unit maps and symmetries preserve the quadratic form, with exact generator comparisons and inverse maps, symmetric three-factor constant term, faithful arrow comparison and arbitrary base change. No tensor-image injectivity is used.
~~~~

**Attribution**  
Enlarged original coefficient table63, constant box64 and final product box65 actually viewed before the aggregate completion bound. An earlier truncated65/66 image response received no viewing credit; both full images were subsequently actually viewed. Check events recorded: independent re-proof; targeted proof check; refuted, with the refined statement's id; used and rechecked in this run. The record names 4 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL249

## T4-IV-SF-C84-ORIGINAL214

**Documented** · counterexample with complete surviving repair

Physical6

*Version*  
Complete193-page primary PDF; historical assessments26November2026

**Reading or claim**

~~~~text
\subsubsection*{The two actual maps out of the norm-one group}
\label{fnt:sf-norm}
We read the complete original image of physical page~6,
folio~5, and its supplied transcription
\citep{Grothendieck84FanoNormC7}.
The implication from \(N(v)=1\) to a representation
\(v=u\bar u^{-1}\) is written without a topology or
an etaleness qualification.
The lower diagram also displays the norm-one quotient
by \(\mu_2\) and the unit quotient by scalar units.
Theorem~\ref{fnt:thm-norm-quotient} supplies the exact
maps relating these assertions.

The norm is locally surjective in the fppf topology
by the finite free cover adjoining a square root of
a unit. Normalizing a unit by such a square root
constructs the inverse of
\[
 \alpha:T/\mu_2\longrightarrow U/\mathbb G_m .
\]
This proves the diagram's quotient isomorphism for
the stated arbitrary quadratic algebra.
The map on the second quotient induced by
\(u\mapsto u/\bar u\) composes with \(\alpha\) as
\[
 [v]\longmapsto v^2 .
\]
Thus the two source assertions have this explicit
morphism between them.

The etale splitting identifies \(h\) with
\((x,y)\mapsto(x/y,y/x)\), whose inverse on quotient
classes is \((t,t^{-1})\mapsto[(t,1)]\).
For the characteristic-two dual numbers, the
inverse coordinates
\[
 (a,t)\longleftrightarrow a(1+t\epsilon)
\]
identify \(T\) with \(\mu_2\times\mathbb G_a\).
Conjugation and its base changes are the identity;
both \(h\) and the indicated square map have constant
value \(1\). The nonzero coefficient of \(\epsilon\)
in \(1+\epsilon\) persists on a faithfully flat cover,
so the asserted unqualified preimage fails.
The earlier dossier's counterexample is thereby
retained with its full quotient comparison
\citep{IV214EarlierDossier}.
The overwritten scalar norm signs on the middle
of page~6 are not assigned a new literal reading here.

% READER-PARAGRAPH: errata
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The two actual maps out of the norm-one group}
\label{fnt:sf-norm}
We read the complete original image of physical page~6,
folio~5, and its supplied transcription
\citep{Grothendieck84FanoNormC7}.
The implication from \(N(v)=1\) to a representation
\(v=u\bar u^{-1}\) is written without a topology or
an etaleness qualification.
The lower diagram also displays the norm-one quotient
by \(\mu_2\) and the unit quotient by scalar units.
Theorem~\ref{fnt:thm-norm-quotient} supplies the exact
maps relating these assertions.

The norm is locally surjective in the fppf topology
by the finite free cover adjoining a square root of
a unit. Normalizing a unit by such a square root
constructs the inverse of
\[
 \alpha:T/\mu_2\longrightarrow U/\mathbb G_m .
\]
This proves the diagram's quotient isomorphism for
the stated arbitrary quadratic algebra.
The map on the second quotient induced by
\(u\mapsto u/\bar u\) composes with \(\alpha\) as
\[
 [v]\longmapsto v^2 .
\]
Thus the two source assertions have this explicit
morphism between them.

The etale splitting identifies \(h\) with
\((x,y)\mapsto(x/y,y/x)\), whose inverse on quotient
classes is \((t,t^{-1})\mapsto[(t,1)]\).
For the characteristic-two dual numbers, the
inverse coordinates
\[
 (a,t)\longleftrightarrow a(1+t\epsilon)
\]
identify \(T\) with \(\mu_2\times\mathbb G_a\).
Conjugation and its base changes are the identity;
both \(h\) and the indicated square map have constant
value \(1\). The nonzero coefficient of \(\epsilon\)
in \(1+\epsilon\) persists on a faithfully flat cover,
so the asserted unqualified preimage fails.
The earlier dossier's counterexample is thereby
retained with its full quotient comparison
\citep{IV214EarlierDossier}.
The overwritten scalar norm signs on the middle
of page~6 are not assigned a new literal reading here.

% READER-PARAGRAPH: errata

\subsection{The norm quotient and the conjugation quotient}

Let \(A\) now be an arbitrary finite locally free commutative
quadratic algebra over \(R\), with its canonical conjugation
\(u\mapsto\bar u\) and norm \(N\).
On the fppf site of \(R\), write
\[
 U(S)=(A\otimes_R S)^\times,\qquad
 T(S)=\{v\in U(S):N(v)=1\}.
\]
We take all the quotients below as sheaf quotients.
The map on units
\[
 h:U\longrightarrow T,\qquad h(u)=u\bar u^{-1}
                                                               \tag{11}
\]
is defined because \(N(\bar u)=N(u)\), so its value has
norm one. Scalar units are in its kernel.

\begin{theorem}[The two norm quotients and their exact comparison]
\label{fnt:thm-norm-quotient}
The norm \(N:U\to\mathbb G_m\) is an fppf epimorphism.
The inclusion of \(T\) into \(U\) induces an isomorphism
\[
 \alpha:T/\mu_2\xrightarrow{\ \sim\ }U/\mathbb G_m .
                                                               \tag{12}
\]
The map induced by (11) satisfies the exact equation
\[
 \bar h\,\alpha([v])=v^2.                                      \tag{13}
\]

For quadratic etale \(A/R\), \(h\) is an fppf epimorphism
with kernel exactly the scalar \(\mathbb G_m\). It induces
an isomorphism \(U/\mathbb G_m\to T\).
For \(v\in T(S)\), the fiber
\[
 P_v=\{u\in U:u=v\bar u\}
                                                               \tag{14}
\]
is a \(\mathbb G_m\)-torsor on the fppf site of \(S\).

For \(R=\mathbb F_2\) and
\(A=R[\epsilon]/(\epsilon^2)\), there are inverse group
isomorphisms
\[
\begin{split}
 \mu_2\times\mathbb G_a&\longleftrightarrow T,\\
 (a,t)&\longmapsto a(1+t\epsilon),\\
 a+b\epsilon&\longmapsto(a,a^{-1}b).
\end{split}                                                     \tag{15}
\]
On every base change of this algebra, \(h\) is the constant
identity map. The element \(1+\epsilon\) has no fppf-local
preimage under \(h\).
The isomorphism (12) still holds, and (13) identifies this
map \(h\) with the square map, which is also constant
identity on this \(T\).
\end{theorem}
~~~~

**Evidence**

~~~~text
\subsection{The norm quotient and the conjugation quotient}

Let \(A\) now be an arbitrary finite locally free commutative
quadratic algebra over \(R\), with its canonical conjugation
\(u\mapsto\bar u\) and norm \(N\).
On the fppf site of \(R\), write
\[
 U(S)=(A\otimes_R S)^\times,\qquad
 T(S)=\{v\in U(S):N(v)=1\}.
\]
We take all the quotients below as sheaf quotients.
The map on units
\[
 h:U\longrightarrow T,\qquad h(u)=u\bar u^{-1}
                                                               \tag{11}
\]
is defined because \(N(\bar u)=N(u)\), so its value has
norm one. Scalar units are in its kernel.

\begin{theorem}[The two norm quotients and their exact comparison]
\label{fnt:thm-norm-quotient}
The norm \(N:U\to\mathbb G_m\) is an fppf epimorphism.
The inclusion of \(T\) into \(U\) induces an isomorphism
\[
 \alpha:T/\mu_2\xrightarrow{\ \sim\ }U/\mathbb G_m .
                                                               \tag{12}
\]
The map induced by (11) satisfies the exact equation
\[
 \bar h\,\alpha([v])=v^2.                                      \tag{13}
\]

For quadratic etale \(A/R\), \(h\) is an fppf epimorphism
with kernel exactly the scalar \(\mathbb G_m\). It induces
an isomorphism \(U/\mathbb G_m\to T\).
For \(v\in T(S)\), the fiber
\[
 P_v=\{u\in U:u=v\bar u\}
                                                               \tag{14}
\]
is a \(\mathbb G_m\)-torsor on the fppf site of \(S\).

For \(R=\mathbb F_2\) and
\(A=R[\epsilon]/(\epsilon^2)\), there are inverse group
isomorphisms
\[
\begin{split}
 \mu_2\times\mathbb G_a&\longleftrightarrow T,\\
 (a,t)&\longmapsto a(1+t\epsilon),\\
 a+b\epsilon&\longmapsto(a,a^{-1}b).
\end{split}                                                     \tag{15}
\]
On every base change of this algebra, \(h\) is the constant
identity map. The element \(1+\epsilon\) has no fppf-local
preimage under \(h\).
The isomorphism (12) still holds, and (13) identifies this
map \(h\) with the square map, which is also constant
identity on this \(T\).
\end{theorem}
~~~~

**Scope**  
What still holds: The general fppf norm epimorphism and quotient isomorphism have explicit local inverses. Their relation to conjugation division is the exact square map. The etale split-cover torsor and characteristic-two dual-number failure are proved with actual inverse coordinates and descent. The printed source norm-quotient diagram is separately credited.

**Attribution**  
Individual clocks not separately retained. The E target in the first display on physical 9 and the omitted dual decoration in paragraph 1.3 on physical 10 are confirmed in enlarged original images. Check events recorded: independent re-proof; targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL214

## T4-IV-SF-C84-ORIGINAL248

**Documented** · retained correct source criterion with exact extended parameter

Physical61--62

*Version*  
Complete193-page primary PDF; historical assessments26November2026

**Reading or claim**

~~~~text
\subsubsection*{Grothendieck: the trace criterion already corrected in the source}
\label{aqe:sf-trace-condition}
Original248 records the insufficiency of the condition
\(4N-T^2\in L^{\otimes2}\) in the presence of torsion,
followed by the actual polar-trace condition.
The complete original images and transcriptions of
physical pages61--62 were read. Page61 states
\(T=B_N(-,1)\); page62 explicitly rejects the weaker
condition and computes \(t=-b\)
\citep{Grothendieck84AffineQuadraticC7,IV248EarlierDossier}.
We preserve that correct human argument and assign
the original claim the disposition \emph{known, cited}.

Proposition~\ref{aqe:prop-trace-condition} gives the
complete parameter comparison. In the source coordinates
\[
 N=x_0^2-bx_0+c,\qquad T=2x_0+t,
\]
the mixed components of \(Q_{T,N}(x_0)\) and
\(4N-T^2\) are respectively
\[
 -x_0(b+t),\qquad -4x_0(b+t).
\]
The inverse parameters are
\(T\mapsto T-T_N\) and \(\tau\mapsto T_N+\tau\),
with \(\tau\in L[4]\); the exact criterion sets
\(\tau=0\). The nonzero mixed term
\(x_0\ell\) in the displayed \(\mathbb F_2\) example
is a basis vector of the symmetric square.
This additional parameter description and witness
are credited to the present checked proof, without
turning the source's corrected assertion into a false one.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{Grothendieck: the trace criterion already corrected in the source}
\label{aqe:sf-trace-condition}
Original248 records the insufficiency of the condition
\(4N-T^2\in L^{\otimes2}\) in the presence of torsion,
followed by the actual polar-trace condition.
The complete original images and transcriptions of
physical pages61--62 were read. Page61 states
\(T=B_N(-,1)\); page62 explicitly rejects the weaker
condition and computes \(t=-b\)
\citep{Grothendieck84AffineQuadraticC7,IV248EarlierDossier}.
We preserve that correct human argument and assign
the original claim the disposition \emph{known, cited}.

Proposition~\ref{aqe:prop-trace-condition} gives the
complete parameter comparison. In the source coordinates
\[
 N=x_0^2-bx_0+c,\qquad T=2x_0+t,
\]
the mixed components of \(Q_{T,N}(x_0)\) and
\(4N-T^2\) are respectively
\[
 -x_0(b+t),\qquad -4x_0(b+t).
\]
The inverse parameters are
\(T\mapsto T-T_N\) and \(\tau\mapsto T_N+\tau\),
with \(\tau\in L[4]\); the exact criterion sets
\(\tau=0\). The nonzero mixed term
\(x_0\ell\) in the displayed \(\mathbb F_2\) example
is a basis vector of the symmetric square.
This additional parameter description and witness
are credited to the present checked proof, without
turning the source's corrected assertion into a false one.

\section{Affine quadratic polynomials and their homogeneous extensions}
\label{aqe:sec-affine-quadratic}

We work over a scheme \(S\), and all modules in this section are
\(\mathcal O_S\)-modules. For an invertible module \(L\), the square
of a section of \(L\) takes its value in \(L^{\otimes2}\).
An affine quadratic polynomial on an \(L\)-torsor means a polynomial
law whose expression in an affine coordinate has quadratic
coefficient the identity of \(L^{\otimes2}\). In particular, we
retain its linear and constant coefficients, including over bases
with \(2\)-torsion. All arrows in the following four groupoids are
isomorphisms.

\begin{theorem}[Four explicit quadratic groupoids]
\label{aqe:thm-four-groupoids}
There are equivalences, commuting with arbitrary base change,
between the following groupoids:
\begin{enumerate}
\item quadratic locally free algebras \(A\);
\item rank-two locally free modules \(A\), quadratic forms
 \(N:A\to\mathcal O_S\), and sections \(e\) with \(N(e)=1\),
 with arrows the isometries carrying \(e\) to \(e'\);
\item invertible modules \(L\), additive fppf \(L\)-torsors \(P\),
 and affine quadratic polynomials \(Q:P\to L^{\otimes2}\)
 with quadratic part \(u\mapsto u^2\);
\item exact rows
 \[
 0\longrightarrow L\xrightarrow{i}E
   \xrightarrow{\psi}\mathcal O_S\longrightarrow0
 \]
 with \(L\) invertible and a homogeneous quadratic form
 \(Q:E\to L^{\otimes2}\) satisfying \(Q(iu)=u^2\).
\end{enumerate}
In the last groupoid, an arrow is a pair of isomorphisms
\((g,F):(L,E)\to(L',E')\) with \(Fi=i'g\),
\(\psi'F=\psi\), and \(Q'F=g^{\otimes2}Q\). In the affine
groupoid it is an affine isomorphism \(F:P\to P'\) with linear
part \(g:L\to L'\) and the same polynomial identity.

The algebra gives
\[
 E=A^\vee,\qquad
 \psi(f)=f(1),\qquad
 L=(A/\mathcal O_S1)^\vee,\qquad P=\psi^{-1}(1).
\]
The passage between the affine and homogeneous polynomials is
restriction to \(P\) and homogenization. For a local origin
\(x_0\in P\), write
\[
 Q(x_0+u)=u^2+bu+c,\qquad b\in L,\quad c\in L^{\otimes2}.
 \tag{1}
\]
Then
\[
 Q(sx_0+u)=u^2+sbu+s^2c,\qquad
 T=2x_0-b,\qquad N=x_0^2-bx_0+c\in\operatorname{Sym}^2E.
 \tag{2}
\]
Here \(T\) and \(N\) are independent of \(x_0\), and the algebra
is recovered on \(A=E^\vee\) with unit \(\psi\) and norm \(N\).
In a frame of \(L\), its generator \(u_A\), dual to that frame,
satisfies
\[
 u_A^2+b u_A+c=0. \tag{3}
\]
The zero scheme of \(Q\) on \(P\) is the corresponding quadratic
cover, through evaluation of algebra characters.
\end{theorem}

\begin{proposition}[The mixed coefficient and the extra \(4\)-torsion]
\label{aqe:prop-trace-condition}
Fix the extension in the preceding theorem, put
\(\epsilon=\psi\in A=E^\vee\), and let
\(N\in\operatorname{Sym}^2E\) satisfy \(N(\epsilon)=1\).
The polar trace
\[
 T_N=B_N(-,\epsilon)\in E
\]
satisfies \(\psi(T_N)=2\). Among sections \(T\in E\) with
\(\psi(T)=2\), the formula
\[
 Q_{T,N}(x)=x^2-\psi(x)xT+\psi(x)^2N \tag{11}
\]
takes its values in \(L^{\otimes2}\) exactly for \(T=T_N\).
For the weaker condition \(4N-T^2\in L^{\otimes2}\), the exact
parameter maps are
\[
 L[4]\longrightarrow\{T:\psi(T)=2,\ 4N-T^2\in L^{\otimes2}\},
 \quad \tau\longmapsto T_N+\tau,\qquad
 T\longmapsto T-T_N. \tag{12}
\]
Here \(L[4]=\ker(4:L\to L)\), as a sheaf on the given base.
\end{proposition}
~~~~

**Evidence**

~~~~text
\section{Affine quadratic polynomials and their homogeneous extensions}
\label{aqe:sec-affine-quadratic}

We work over a scheme \(S\), and all modules in this section are
\(\mathcal O_S\)-modules. For an invertible module \(L\), the square
of a section of \(L\) takes its value in \(L^{\otimes2}\).
An affine quadratic polynomial on an \(L\)-torsor means a polynomial
law whose expression in an affine coordinate has quadratic
coefficient the identity of \(L^{\otimes2}\). In particular, we
retain its linear and constant coefficients, including over bases
with \(2\)-torsion. All arrows in the following four groupoids are
isomorphisms.

\begin{theorem}[Four explicit quadratic groupoids]
\label{aqe:thm-four-groupoids}
There are equivalences, commuting with arbitrary base change,
between the following groupoids:
\begin{enumerate}
\item quadratic locally free algebras \(A\);
\item rank-two locally free modules \(A\), quadratic forms
 \(N:A\to\mathcal O_S\), and sections \(e\) with \(N(e)=1\),
 with arrows the isometries carrying \(e\) to \(e'\);
\item invertible modules \(L\), additive fppf \(L\)-torsors \(P\),
 and affine quadratic polynomials \(Q:P\to L^{\otimes2}\)
 with quadratic part \(u\mapsto u^2\);
\item exact rows
 \[
 0\longrightarrow L\xrightarrow{i}E
   \xrightarrow{\psi}\mathcal O_S\longrightarrow0
 \]
 with \(L\) invertible and a homogeneous quadratic form
 \(Q:E\to L^{\otimes2}\) satisfying \(Q(iu)=u^2\).
\end{enumerate}
In the last groupoid, an arrow is a pair of isomorphisms
\((g,F):(L,E)\to(L',E')\) with \(Fi=i'g\),
\(\psi'F=\psi\), and \(Q'F=g^{\otimes2}Q\). In the affine
groupoid it is an affine isomorphism \(F:P\to P'\) with linear
part \(g:L\to L'\) and the same polynomial identity.

The algebra gives
\[
 E=A^\vee,\qquad
 \psi(f)=f(1),\qquad
 L=(A/\mathcal O_S1)^\vee,\qquad P=\psi^{-1}(1).
\]
The passage between the affine and homogeneous polynomials is
restriction to \(P\) and homogenization. For a local origin
\(x_0\in P\), write
\[
 Q(x_0+u)=u^2+bu+c,\qquad b\in L,\quad c\in L^{\otimes2}.
 \tag{1}
\]
Then
\[
 Q(sx_0+u)=u^2+sbu+s^2c,\qquad
 T=2x_0-b,\qquad N=x_0^2-bx_0+c\in\operatorname{Sym}^2E.
 \tag{2}
\]
Here \(T\) and \(N\) are independent of \(x_0\), and the algebra
is recovered on \(A=E^\vee\) with unit \(\psi\) and norm \(N\).
In a frame of \(L\), its generator \(u_A\), dual to that frame,
satisfies
\[
 u_A^2+b u_A+c=0. \tag{3}
\]
The zero scheme of \(Q\) on \(P\) is the corresponding quadratic
cover, through evaluation of algebra characters.
\end{theorem}

\begin{proposition}[The mixed coefficient and the extra \(4\)-torsion]
\label{aqe:prop-trace-condition}
Fix the extension in the preceding theorem, put
\(\epsilon=\psi\in A=E^\vee\), and let
\(N\in\operatorname{Sym}^2E\) satisfy \(N(\epsilon)=1\).
The polar trace
\[
 T_N=B_N(-,\epsilon)\in E
\]
satisfies \(\psi(T_N)=2\). Among sections \(T\in E\) with
\(\psi(T)=2\), the formula
\[
 Q_{T,N}(x)=x^2-\psi(x)xT+\psi(x)^2N \tag{11}
\]
takes its values in \(L^{\otimes2}\) exactly for \(T=T_N\).
For the weaker condition \(4N-T^2\in L^{\otimes2}\), the exact
parameter maps are
\[
 L[4]\longrightarrow\{T:\psi(T)=2,\ 4N-T^2\in L^{\otimes2}\},
 \quad \tau\longmapsto T_N+\tau,\qquad
 T\longmapsto T-T_N. \tag{12}
\]
Here \(L[4]=\ker(4:L\to L)\), as a sheaf on the given base.
\end{proposition}
~~~~

**Scope**

~~~~text
What still holds: The human original correctly rejects the weaker discriminant condition and proves the polar-trace criterion. The new extended formal adds the exact inverse parametrization by \(L[4]\), a complete mixed-coefficient proof and the explicit \(\mathbb F_2\) witness. Original reading is tier a; the entire extended formal is current proved tier d, not human provenance.
~~~~

**Attribution**  
Enlarged original coefficient table63, constant box64 and final product box65 actually viewed before the aggregate completion bound. An earlier truncated65/66 image response received no viewing credit; both full images were subsequently actually viewed. Check events recorded: independent re-proof; targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL248

## T4-IV-SF-C84-ORIGINAL250

**Documented** · exact source-proved earlier theorem reuse

Physical66--68

*Version*  
Complete193-page primary PDF; historical assessments26November2026

**Reading or claim**

~~~~text
\subsubsection*{Grothendieck: the exact complementary-lift reuse}
\label{aqe:sf-complementary-lift}
For Original250 we read complete original images
and French transcriptions of physical66--68, including
the reverse factorization on67 and the local lift
of \(1\) at the opening of68
\citep{Grothendieck84AffineQuadraticC7,IV250EarlierDossier}.
The author proves the equivalence between a lift
of \(\chi\) and a \(\chi\)-retraction with no cancellation.
Our passage \ref{aqe:case-complementary-lift} is the
exact quotient-\(\mathcal O\) specialization of
Proposition~\ref{chi:prop-complementary-splittings},
through the inverse maps
\(\omega\mapsto\omega(1)\) and
\(T\mapsto(r\mapsto rT)\).
The inverse complementary formulas are printed there.
We assign the original claim \emph{known, cited} and
create no additional formal result or duplicate
independent event. The broader indexed66--82 range
is handled by its separate product entries.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{Grothendieck: the exact complementary-lift reuse}
\label{aqe:sf-complementary-lift}
For Original250 we read complete original images
and French transcriptions of physical66--68, including
the reverse factorization on67 and the local lift
of \(1\) at the opening of68
\citep{Grothendieck84AffineQuadraticC7,IV250EarlierDossier}.
The author proves the equivalence between a lift
of \(\chi\) and a \(\chi\)-retraction with no cancellation.
Our passage \ref{aqe:case-complementary-lift} is the
exact quotient-\(\mathcal O\) specialization of
Proposition~\ref{chi:prop-complementary-splittings},
through the inverse maps
\(\omega\mapsto\omega(1)\) and
\(T\mapsto(r\mapsto rT)\).
The inverse complementary formulas are printed there.
We assign the original claim \emph{known, cited} and
create no additional formal result or duplicate
independent event. The broader indexed66--82 range
is handled by its separate product entries.

\subsection{The arbitrary-scalar complementary lift}
\label{aqe:case-complementary-lift}

For the source's next passage, we apply
Proposition~\ref{chi:prop-complementary-splittings}
to the exact row
\[
 0\longrightarrow M\xrightarrow{i}E
   \xrightarrow{\psi}\mathcal O_S\longrightarrow0
\]
and a scalar \(\chi\). Its complementary section
\(\omega:\mathcal O_S\to E\) is determined by
\(T=\omega(1)\), with inverse \(T\mapsto(r\mapsto rT)\).
The cited theorem gives the inverse correspondences
\[
 i\pi(x)=\chi x-T\psi(x),\qquad
 T=\chi x_0-i\pi(x_0)\quad(\psi(x_0)=1).
 \tag{21}
\]
The second expression is independent of the lift: replacing
\(x_0\) by \(x_0+i(m)\) adds
\(\chi i(m)-i\pi i(m)=0\). It therefore glues when the
lift is chosen locally. The first expression lies in
\(\ker\psi=\operatorname{im}i\), and its unique preimage
under the monomorphism \(i\) is the stated \(\pi\).
These are exactly the formulas and inverse maps of the cited
proposition, specialized by \(\omega(r)=rT\); its full row
map comparison specializes with the identity on the quotient.
They use no cancellation of \(\chi\). We introduce no
additional formal result or independent-proof event for
this exact reuse. Grothendieck's derivation is on physical
pages66--68 of cote84.
~~~~

**Evidence**

~~~~text
\subsection{The arbitrary-scalar complementary lift}
\label{aqe:case-complementary-lift}

For the source's next passage, we apply
Proposition~\ref{chi:prop-complementary-splittings}
to the exact row
\[
 0\longrightarrow M\xrightarrow{i}E
   \xrightarrow{\psi}\mathcal O_S\longrightarrow0
\]
and a scalar \(\chi\). Its complementary section
\(\omega:\mathcal O_S\to E\) is determined by
\(T=\omega(1)\), with inverse \(T\mapsto(r\mapsto rT)\).
The cited theorem gives the inverse correspondences
\[
 i\pi(x)=\chi x-T\psi(x),\qquad
 T=\chi x_0-i\pi(x_0)\quad(\psi(x_0)=1).
 \tag{21}
\]
The second expression is independent of the lift: replacing
\(x_0\) by \(x_0+i(m)\) adds
\(\chi i(m)-i\pi i(m)=0\). It therefore glues when the
lift is chosen locally. The first expression lies in
\(\ker\psi=\operatorname{im}i\), and its unique preimage
under the monomorphism \(i\) is the stated \(\pi\).
These are exactly the formulas and inverse maps of the cited
proposition, specialized by \(\omega(r)=rT\); its full row
map comparison specializes with the identity on the quotient.
They use no cancellation of \(\chi\). We introduce no
additional formal result or independent-proof event for
this exact reuse. Grothendieck's derivation is on physical
pages66--68 of cote84.
~~~~

**Scope**

~~~~text
What still holds: Exact quotient-\(\mathcal O\) specialization through the inverse maps \(\omega\mapsto\omega(1)\) and \(T\mapsto(r\mapsto rT)\), with printed complementary formulas and full row-map specialization. The complete human proof on physical67--68 was read. No extra formal or duplicate independent event.
~~~~

**Attribution**  
Enlarged original coefficient table63, constant box64 and final product box65 actually viewed before the aggregate completion bound. An earlier truncated65/66 image response received no viewing credit; both full images were subsequently actually viewed. Check events recorded: independent re-proof; targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL250

## T4-IV-SF-C84-ORIGINAL251

**Documented** · exact retained theorem reuse and bounded typed source comparison

Physical68--71

*Version*  
Complete193-page primary PDF; historical assessments26November2026

**Reading or claim**

~~~~text
\subsubsection*{The early tensor filtration and the retained quotient}
\label{eup:sf-tensor-boundary}
Cote~84, physical pages~68--70, folios~67--69, construct the
tensor boundary, its map to \(L_1\otimes L_2\), and the
pushout equipped with the product retraction
\citep{Grothendieck84EarlyChiProductC7,PriorEarlyChiPushoutC7}.
The first subquotient is \(L_1\otimes L_2\), with injection
\(a_1\otimes a_2\); the repeated \(L_1\) in the displayed
filtration on page~68 is repaired by this typed map and the
explicit inverse boundary coordinates on
p.~\pageref{eup:case-tensor-boundary}. The source's pushout is
identified with \eqref{chi:eq-quotient-product} by the identity
on both presentation summands and the identity inverse.
The resulting retraction, all row maps and all local split
comparisons are the existing proved maps. We do not add another
formal product result for this earlier occurrence.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The early tensor filtration and the retained quotient}
\label{eup:sf-tensor-boundary}
Cote~84, physical pages~68--70, folios~67--69, construct the
tensor boundary, its map to \(L_1\otimes L_2\), and the
pushout equipped with the product retraction
\citep{Grothendieck84EarlyChiProductC7,PriorEarlyChiPushoutC7}.
The first subquotient is \(L_1\otimes L_2\), with injection
\(a_1\otimes a_2\); the repeated \(L_1\) in the displayed
filtration on page~68 is repaired by this typed map and the
explicit inverse boundary coordinates on
p.~\pageref{eup:case-tensor-boundary}. The source's pushout is
identified with \eqref{chi:eq-quotient-product} by the identity
on both presentation summands and the identity inverse.
The resulting retraction, all row maps and all local split
comparisons are the existing proved maps. We do not add another
formal product result for this earlier occurrence.

\section{The tensor boundary and its affine universal property}
\label{eup:sec-archival-product}

We identify the construction on physical pages~68--80 of cote~84
with the product and coherence maps already proved in
Theorems~\ref{chi:thm-product-functors},
\ref{cm:thm-split-coherence} and
\ref{cm:thm-global-unit-descent}
\citep{Grothendieck84EarlyChiProductC7,PriorEarlyChiPushoutC7,
PriorIntegralChiSectionC7,PriorAffinePairUniversalC7,
PriorEarlyChiCoherenceC7}. We retain the source's change of
parameter sign and give the affine restriction of the existing
linear pushout universal property with both its data present.
The affine quotient construction and split constraints have the
AI-produced project comparison in \citet[Theorems~46.4--46.5]{Hua2026} at the
previously read scope.

Throughout this section, \((X,\mathcal O_X)\) is a ringed space,
\(\chi\in\Gamma(X,\mathcal O_X)\), and
\[
 0\longrightarrow L_i\xrightarrow{a_i}E_i
   \xrightarrow{q_i}\mathcal O_X\longrightarrow0,
 \qquad \pi_i a_i=\chi\operatorname{id}_{L_i}
 \quad(i=1,2)
\]
are exact rows of module sheaves. The kernels are arbitrary
modules. Put \(J=L_1\otimes L_2\),
\(B=E_1\otimes E_2\), and write \(P_i=q_i^{-1}(1)\).

\subsection{The tensor filtration is the retained quotient product}
\label{eup:case-tensor-boundary}

Let
\[
 S=\frac{(L_1\otimes E_2)\oplus(E_1\otimes L_2)}
 {\langle(u\otimes a_2v,-a_1u\otimes v)\rangle}.
\]
The sum of the two inclusion maps gives \(S\to B\).
Locally choose \(x_i\in P_i\). The inverse coordinate maps
\[
 E_i\longrightarrow\mathcal O_X\oplus L_i,
 \quad e\longmapsto
 \bigl(q_i e,a_i^{-1}(e-q_i(e)x_i)\bigr),
 \qquad(r,u)\longmapsto rx_i+a_i u
\]
are those of Theorem~\ref{cm:thm-global-unit-descent}. Tensoring
these actual inverse maps identifies \(B\) with
\(\mathcal O_X\oplus L_1\oplus L_2\oplus J\), in the order
of quotient--quotient, kernel--quotient, quotient--kernel and
kernel--kernel factors. In these coordinates the map from \(S\)
is the inclusion of the last three summands. Its inverse on that
submodule sends
\((u,v,w)\in L_1\oplus L_2\oplus J\) to the class of
\[
 \bigl(u\otimes x_2+(\operatorname{id}\otimes a_2)w,
       x_1\otimes v\bigr).
\]
On the intersection the two representatives of \(w\) differ
by exactly the defining relation of \(S\). Expanding the two
input tensors verifies both inverse compositions. We obtain the
exact filtration
\[
 0\subset J\subset S\subset B,\qquad
 S/J\simeq L_1\oplus L_2,\qquad B/S\simeq\mathcal O_X.
\]
These are local direct-sum identifications, so no flatness of the
\(L_i\) is used. They identify sheaf kernels and quotients
globally because exactness is local.

The two maps
\[
 u\otimes e_2\longmapsto u\otimes\pi_2(e_2),
 \qquad
 e_1\otimes v\longmapsto\pi_1(e_1)\otimes v
\]
agree on \(J\), both restricting to \(\chi\operatorname{id}_J\).
They therefore give \(\mu:S\to J\). Its pushout is precisely
\begin{equation}
 P=\frac{B\oplus J}
 {\langle(a_1u\otimes e_2,-u\otimes\pi_2e_2),
 (e_1\otimes a_2v,-\pi_1e_1\otimes v)\rangle}.
 \label{eup:eq-product}
\end{equation}
The map from this quotient to \((B\oplus J)/(s,-\mu s)\)
and its inverse are both induced by the identity on \(B\oplus J\):
each relation of either presentation is a sum of the two displayed
boundary families. Thus this is the exact presentation of
\eqref{chi:eq-quotient-product}, with quotient
\(\mathcal O_X\otimes\mathcal O_X\simeq\mathcal O_X\)
identified by \(r\otimes s\mapsto rs\), inverse
\(r\mapsto r\otimes1\).

Write \(j(l)=[0,l]\), \(\tau(e_1,e_2)=[e_1\otimes e_2,0]\).
The retained structure maps are
\begin{equation}
 q_P[z,l]=(q_1\otimes q_2)z,\qquad
 \Pi_P[z,l]=(\pi_1\otimes\pi_2)z+\chi l.
 \label{eup:eq-product-structure}
\end{equation}
With \(b_i=\pi_i(x_i)\), put \(b_{12}=b_1\otimes b_2\).
The full product coordinate isomorphism is
\begin{equation}
 \begin{split}
 [e_1\otimes e_2,l]\longmapsto
 \bigl(r_1r_2,;&l+r_2u_1\otimes b_2
           +r_1b_1\otimes u_2+\chi u_1\otimes u_2\bigr),\\
 (r,l)&\longmapsto r\tau(x_1,x_2)+j(l),
 \end{split}
 \label{eup:eq-split-comparison}
\end{equation}
where \(e_i=r_ix_i+a_i u_i\), extending the first formula
linearly over tensor sums. These are exactly the inverse maps
\eqref{chi:eq-split-inverses}; in particular
\(\Pi_P(r,l)=r b_{12}+\chi l\). This proves the claimed
source coefficient by reuse of the established maps, including
the split exact row, full row morphisms and arbitrary ringed
pullbacks. It introduces no second product theorem.
~~~~

**Evidence**

~~~~text
\section{The tensor boundary and its affine universal property}
\label{eup:sec-archival-product}

We identify the construction on physical pages~68--80 of cote~84
with the product and coherence maps already proved in
Theorems~\ref{chi:thm-product-functors},
\ref{cm:thm-split-coherence} and
\ref{cm:thm-global-unit-descent}
\citep{Grothendieck84EarlyChiProductC7,PriorEarlyChiPushoutC7,
PriorIntegralChiSectionC7,PriorAffinePairUniversalC7,
PriorEarlyChiCoherenceC7}. We retain the source's change of
parameter sign and give the affine restriction of the existing
linear pushout universal property with both its data present.
The affine quotient construction and split constraints have the
AI-produced project comparison in \citet[Theorems~46.4--46.5]{Hua2026} at the
previously read scope.

Throughout this section, \((X,\mathcal O_X)\) is a ringed space,
\(\chi\in\Gamma(X,\mathcal O_X)\), and
\[
 0\longrightarrow L_i\xrightarrow{a_i}E_i
   \xrightarrow{q_i}\mathcal O_X\longrightarrow0,
 \qquad \pi_i a_i=\chi\operatorname{id}_{L_i}
 \quad(i=1,2)
\]
are exact rows of module sheaves. The kernels are arbitrary
modules. Put \(J=L_1\otimes L_2\),
\(B=E_1\otimes E_2\), and write \(P_i=q_i^{-1}(1)\).

\subsection{The tensor filtration is the retained quotient product}
\label{eup:case-tensor-boundary}

Let
\[
 S=\frac{(L_1\otimes E_2)\oplus(E_1\otimes L_2)}
 {\langle(u\otimes a_2v,-a_1u\otimes v)\rangle}.
\]
The sum of the two inclusion maps gives \(S\to B\).
Locally choose \(x_i\in P_i\). The inverse coordinate maps
\[
 E_i\longrightarrow\mathcal O_X\oplus L_i,
 \quad e\longmapsto
 \bigl(q_i e,a_i^{-1}(e-q_i(e)x_i)\bigr),
 \qquad(r,u)\longmapsto rx_i+a_i u
\]
are those of Theorem~\ref{cm:thm-global-unit-descent}. Tensoring
these actual inverse maps identifies \(B\) with
\(\mathcal O_X\oplus L_1\oplus L_2\oplus J\), in the order
of quotient--quotient, kernel--quotient, quotient--kernel and
kernel--kernel factors. In these coordinates the map from \(S\)
is the inclusion of the last three summands. Its inverse on that
submodule sends
\((u,v,w)\in L_1\oplus L_2\oplus J\) to the class of
\[
 \bigl(u\otimes x_2+(\operatorname{id}\otimes a_2)w,
       x_1\otimes v\bigr).
\]
On the intersection the two representatives of \(w\) differ
by exactly the defining relation of \(S\). Expanding the two
input tensors verifies both inverse compositions. We obtain the
exact filtration
\[
 0\subset J\subset S\subset B,\qquad
 S/J\simeq L_1\oplus L_2,\qquad B/S\simeq\mathcal O_X.
\]
These are local direct-sum identifications, so no flatness of the
\(L_i\) is used. They identify sheaf kernels and quotients
globally because exactness is local.

The two maps
\[
 u\otimes e_2\longmapsto u\otimes\pi_2(e_2),
 \qquad
 e_1\otimes v\longmapsto\pi_1(e_1)\otimes v
\]
agree on \(J\), both restricting to \(\chi\operatorname{id}_J\).
They therefore give \(\mu:S\to J\). Its pushout is precisely
\begin{equation}
 P=\frac{B\oplus J}
 {\langle(a_1u\otimes e_2,-u\otimes\pi_2e_2),
 (e_1\otimes a_2v,-\pi_1e_1\otimes v)\rangle}.
 \label{eup:eq-product}
\end{equation}
The map from this quotient to \((B\oplus J)/(s,-\mu s)\)
and its inverse are both induced by the identity on \(B\oplus J\):
each relation of either presentation is a sum of the two displayed
boundary families. Thus this is the exact presentation of
\eqref{chi:eq-quotient-product}, with quotient
\(\mathcal O_X\otimes\mathcal O_X\simeq\mathcal O_X\)
identified by \(r\otimes s\mapsto rs\), inverse
\(r\mapsto r\otimes1\).

Write \(j(l)=[0,l]\), \(\tau(e_1,e_2)=[e_1\otimes e_2,0]\).
The retained structure maps are
\begin{equation}
 q_P[z,l]=(q_1\otimes q_2)z,\qquad
 \Pi_P[z,l]=(\pi_1\otimes\pi_2)z+\chi l.
 \label{eup:eq-product-structure}
\end{equation}
With \(b_i=\pi_i(x_i)\), put \(b_{12}=b_1\otimes b_2\).
The full product coordinate isomorphism is
\begin{equation}
 \begin{split}
 [e_1\otimes e_2,l]\longmapsto
 \bigl(r_1r_2,;&l+r_2u_1\otimes b_2
           +r_1b_1\otimes u_2+\chi u_1\otimes u_2\bigr),\\
 (r,l)&\longmapsto r\tau(x_1,x_2)+j(l),
 \end{split}
 \label{eup:eq-split-comparison}
\end{equation}
where \(e_i=r_ix_i+a_i u_i\), extending the first formula
linearly over tensor sums. These are exactly the inverse maps
\eqref{chi:eq-split-inverses}; in particular
\(\Pi_P(r,l)=r b_{12}+\chi l\). This proves the claimed
source coefficient by reuse of the established maps, including
the split exact row, full row morphisms and arbitrary ringed
pullbacks. It introduces no second product theorem.
~~~~

**Scope**

~~~~text
What still holds: The product quotient, full boundary relations, split inverse maps and quotient-\(\mathcal O\) descent are exact existing theorem reuses. The identity-on-presentations comparison and full tensor filtration coordinates are printed.
~~~~

**Attribution**  
No current full-image read of67,78,81,82 claimed. Check events recorded: independent re-proof; targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL251

## T4-IV-SF-C84-ORIGINAL252

**Documented** · exact retained theorem reuse and bounded typed source comparison

Physical71--75

*Version*  
Complete193-page primary PDF; historical assessments26November2026

**Reading or claim**

~~~~text
\subsubsection*{The source's own replacement of the cancellation argument}
\label{eup:sf-integral-section}
Physical page~71, folio~70, expressly assumes that \(\chi\)
is regular on \(L_1\otimes L_2\) in the initial argument;
page~72 divides by \(\chi\). Physical page~73 changes the
local parameter to the value of the retraction and marks the
sign issue. The lower part of page~75, folio~74, then expands
\(T_1*T_2\) directly and obtains \(\chi T\)
\citep{Grothendieck84EarlyChiProductC7,PriorIntegralChiSectionC7}.
Equation~\eqref{eup:eq-no-cancellation} prints that integral
calculation using the retained boundary maps. Its exact parameter
translation is \(c_i=-b_i\), inverse \(b_i=-c_i\), with
the identity map on the underlying row. The displayed change
of local origins proves that the section itself is unchanged.
This retains both the qualified early argument and the author's
later unconditional computation, including zero-divisor
\(\chi\).
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The source's own replacement of the cancellation argument}
\label{eup:sf-integral-section}
Physical page~71, folio~70, expressly assumes that \(\chi\)
is regular on \(L_1\otimes L_2\) in the initial argument;
page~72 divides by \(\chi\). Physical page~73 changes the
local parameter to the value of the retraction and marks the
sign issue. The lower part of page~75, folio~74, then expands
\(T_1*T_2\) directly and obtains \(\chi T\)
\citep{Grothendieck84EarlyChiProductC7,PriorIntegralChiSectionC7}.
Equation~\eqref{eup:eq-no-cancellation} prints that integral
calculation using the retained boundary maps. Its exact parameter
translation is \(c_i=-b_i\), inverse \(b_i=-c_i\), with
the identity map on the underlying row. The displayed change
of local origins proves that the section itself is unchanged.
This retains both the qualified early argument and the author's
later unconditional computation, including zero-divisor
\(\chi\).

\section{The tensor boundary and its affine universal property}
\label{eup:sec-archival-product}

We identify the construction on physical pages~68--80 of cote~84
with the product and coherence maps already proved in
Theorems~\ref{chi:thm-product-functors},
\ref{cm:thm-split-coherence} and
\ref{cm:thm-global-unit-descent}
\citep{Grothendieck84EarlyChiProductC7,PriorEarlyChiPushoutC7,
PriorIntegralChiSectionC7,PriorAffinePairUniversalC7,
PriorEarlyChiCoherenceC7}. We retain the source's change of
parameter sign and give the affine restriction of the existing
linear pushout universal property with both its data present.
The affine quotient construction and split constraints have the
AI-produced project comparison in \citet[Theorems~46.4--46.5]{Hua2026} at the
previously read scope.

Throughout this section, \((X,\mathcal O_X)\) is a ringed space,
\(\chi\in\Gamma(X,\mathcal O_X)\), and
\[
 0\longrightarrow L_i\xrightarrow{a_i}E_i
   \xrightarrow{q_i}\mathcal O_X\longrightarrow0,
 \qquad \pi_i a_i=\chi\operatorname{id}_{L_i}
 \quad(i=1,2)
\]
are exact rows of module sheaves. The kernels are arbitrary
modules. Put \(J=L_1\otimes L_2\),
\(B=E_1\otimes E_2\), and write \(P_i=q_i^{-1}(1)\).

\subsection{The distinguished section without cancellation}
\label{eup:case-integral-section}

Let \(T_i\) be the value at one of the complementary section
of \(\pi_i\), and let \(T_{12}\) be that of \(\Pi_P\).
The established complementary maps give
\[
 T_i=\chi x_i-a_i b_i,\qquad
 T_{12}=\chi\tau(x_1,x_2)-j(b_1\otimes b_2).
\]
We now verify the exact identity required by the early source:
\begin{equation}
 \chi T_{12}=\tau(T_1,T_2).
 \label{eup:eq-no-cancellation}
\end{equation}
Bilinearity and the two boundary relations in
\eqref{eup:eq-product} give
\[
\begin{aligned}
 \tau(T_1,T_2)
 &=\chi^2\tau(x_1,x_2)
   -\chi j(b_1\otimes\pi_2x_2)
   -\chi j(\pi_1x_1\otimes b_2)
   +\chi j(b_1\otimes b_2)\\
 &=\chi^2\tau(x_1,x_2)-\chi j(b_1\otimes b_2)
 =\chi T_{12}.
\end{aligned}
\]
No scalar has been canceled. The calculation therefore includes
\(\chi=0\) and every zero divisor. Equivalently, the retained
coordinates give \(T_i=(\chi,-b_i)\),
\(T_{12}=(\chi,-b_{12})\), and both sides of
\eqref{eup:eq-no-cancellation} have coordinates
\((\chi^2,-\chi b_{12})\).

The sign change on physical page~73 is also an exact coordinate
comparison. If the preceding parameter \(c_i\) is defined by
\(T_i=\chi x_i+a_i c_i\), then \(c_i=-b_i\).
The identity map on \(E_i\) identifies the two descriptions,
since their retraction formulas are
\(\chi u-r c_i=\chi u+r b_i\); the inverse parameter
substitution is \(b_i=-c_i\). Changing the origin to
\(x_i'=x_i+a_i v_i\) gives
\begin{equation}
 \begin{gathered}
 b_i'=b_i+\chi v_i,\qquad
 \tau(x_1',x_2')=\tau(x_1,x_2)+j(U),\\
 U=v_1\otimes b_2+b_1\otimes v_2+\chi v_1\otimes v_2,
 \qquad b_{12}'=b_{12}+\chi U.
 \end{gathered}
 \label{eup:eq-origin-change}
\end{equation}
These follow by the same boundary expansion. They identify the
new and old expression for \(T_{12}\), since the added terms
\(\chi j(U)\) and \(-j(\chi U)\) cancel. In product
coordinates the forward change is \((r,l)\mapsto(r,l-rU)\),
with inverse adding \(rU\). These are the previously proved
transition and inverse maps, specialized to quotient
\(\mathcal O_X\). We retain the early proof's explicit
regularity hypothesis when describing its cancellation, and use
\eqref{eup:eq-no-cancellation} for the unconditional identity.
~~~~

**Evidence**

~~~~text
\section{The tensor boundary and its affine universal property}
\label{eup:sec-archival-product}

We identify the construction on physical pages~68--80 of cote~84
with the product and coherence maps already proved in
Theorems~\ref{chi:thm-product-functors},
\ref{cm:thm-split-coherence} and
\ref{cm:thm-global-unit-descent}
\citep{Grothendieck84EarlyChiProductC7,PriorEarlyChiPushoutC7,
PriorIntegralChiSectionC7,PriorAffinePairUniversalC7,
PriorEarlyChiCoherenceC7}. We retain the source's change of
parameter sign and give the affine restriction of the existing
linear pushout universal property with both its data present.
The affine quotient construction and split constraints have the
AI-produced project comparison in \citet[Theorems~46.4--46.5]{Hua2026} at the
previously read scope.

Throughout this section, \((X,\mathcal O_X)\) is a ringed space,
\(\chi\in\Gamma(X,\mathcal O_X)\), and
\[
 0\longrightarrow L_i\xrightarrow{a_i}E_i
   \xrightarrow{q_i}\mathcal O_X\longrightarrow0,
 \qquad \pi_i a_i=\chi\operatorname{id}_{L_i}
 \quad(i=1,2)
\]
are exact rows of module sheaves. The kernels are arbitrary
modules. Put \(J=L_1\otimes L_2\),
\(B=E_1\otimes E_2\), and write \(P_i=q_i^{-1}(1)\).

\subsection{The distinguished section without cancellation}
\label{eup:case-integral-section}

Let \(T_i\) be the value at one of the complementary section
of \(\pi_i\), and let \(T_{12}\) be that of \(\Pi_P\).
The established complementary maps give
\[
 T_i=\chi x_i-a_i b_i,\qquad
 T_{12}=\chi\tau(x_1,x_2)-j(b_1\otimes b_2).
\]
We now verify the exact identity required by the early source:
\begin{equation}
 \chi T_{12}=\tau(T_1,T_2).
 \label{eup:eq-no-cancellation}
\end{equation}
Bilinearity and the two boundary relations in
\eqref{eup:eq-product} give
\[
\begin{aligned}
 \tau(T_1,T_2)
 &=\chi^2\tau(x_1,x_2)
   -\chi j(b_1\otimes\pi_2x_2)
   -\chi j(\pi_1x_1\otimes b_2)
   +\chi j(b_1\otimes b_2)\\
 &=\chi^2\tau(x_1,x_2)-\chi j(b_1\otimes b_2)
 =\chi T_{12}.
\end{aligned}
\]
No scalar has been canceled. The calculation therefore includes
\(\chi=0\) and every zero divisor. Equivalently, the retained
coordinates give \(T_i=(\chi,-b_i)\),
\(T_{12}=(\chi,-b_{12})\), and both sides of
\eqref{eup:eq-no-cancellation} have coordinates
\((\chi^2,-\chi b_{12})\).

The sign change on physical page~73 is also an exact coordinate
comparison. If the preceding parameter \(c_i\) is defined by
\(T_i=\chi x_i+a_i c_i\), then \(c_i=-b_i\).
The identity map on \(E_i\) identifies the two descriptions,
since their retraction formulas are
\(\chi u-r c_i=\chi u+r b_i\); the inverse parameter
substitution is \(b_i=-c_i\). Changing the origin to
\(x_i'=x_i+a_i v_i\) gives
\begin{equation}
 \begin{gathered}
 b_i'=b_i+\chi v_i,\qquad
 \tau(x_1',x_2')=\tau(x_1,x_2)+j(U),\\
 U=v_1\otimes b_2+b_1\otimes v_2+\chi v_1\otimes v_2,
 \qquad b_{12}'=b_{12}+\chi U.
 \end{gathered}
 \label{eup:eq-origin-change}
\end{equation}
These follow by the same boundary expansion. They identify the
new and old expression for \(T_{12}\), since the added terms
\(\chi j(U)\) and \(-j(\chi U)\) cancel. In product
coordinates the forward change is \((r,l)\mapsto(r,l-rU)\),
with inverse adding \(rU\). These are the previously proved
transition and inverse maps, specialized to quotient
\(\mathcal O_X\). We retain the early proof's explicit
regularity hypothesis when describing its cancellation, and use
\eqref{eup:eq-no-cancellation} for the unconditional identity.
~~~~

**Scope**

~~~~text
What still holds: The integral identity \(\chi T_{12}=\tau(T_1,T_2)\) and the exact parameter change \(c=-b\) are proved without cancellation. The early regularity step and later source self-correction remain distinct.
~~~~

**Attribution**  
No current full-image read of67,78,81,82 claimed. Check events recorded: independent re-proof; targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL252

## T4-IV-SF-C84-ORIGINAL253

**Documented** · exact retained theorem reuse and bounded typed source comparison

Physical76--77

*Version*  
Complete193-page primary PDF; historical assessments26November2026

**Reading or claim**

~~~~text
\subsubsection*{The missing target map and the retained coefficient datum}
\label{eup:sf-affine-pair}
Physical page~76, folio~75, explicitly retains a pair
\((f,\alpha)\) after observing that the boundary coefficient
need not be recoverable from the affine map. Its edited formulas
alternate the letters used for the affine and linear maps;
we keep their domains explicit. On physical page~77, folio~76,
the additional target-trivialization equation has right side
\(\pi_1(x_1)\otimes\pi_2(x_2)\), without applying the
coefficient map to the target module
\citep{Grothendieck84EarlyChiProductC7,PriorAffinePairUniversalC7}.
The typed equation is
\[
 \rho(f(x_1,x_2))
   =\alpha\bigl(\pi_1(x_1)\otimes\pi_2(x_2)\bigr).
\]
The full inverse construction on
p.~\pageref{eup:case-affine-universality} proves this equation
equivalent to compatibility of the extended affine map. The
example with \(\alpha=2\) shows why even an accidental
identification of the two modules does not justify omitting
that map. The zero-scalar example gives two different
coefficients for the same \(f\), and the quotient
\eqref{eup:eq-forgotten-coefficients} gives its exact general
parameter space.

This is the affine restriction and inverse extension of the
pair pushout property already proved in
Theorem~\ref{chi:thm-product-functors}. Hua's
Theorem~46.5(4), at the previously read affine scope, also
retains the boundary map \citep{Hua2026}. We credit
Grothendieck's source definition and Hua's stated universal
property. The complete typed inverse, gluing and fixed-function
coefficient calculation printed here is by GPT-6 Astra
(OpenAI), ChatGPT Pro mode; the existing linear result is
reused rather than counted a second time.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The missing target map and the retained coefficient datum}
\label{eup:sf-affine-pair}
Physical page~76, folio~75, explicitly retains a pair
\((f,\alpha)\) after observing that the boundary coefficient
need not be recoverable from the affine map. Its edited formulas
alternate the letters used for the affine and linear maps;
we keep their domains explicit. On physical page~77, folio~76,
the additional target-trivialization equation has right side
\(\pi_1(x_1)\otimes\pi_2(x_2)\), without applying the
coefficient map to the target module
\citep{Grothendieck84EarlyChiProductC7,PriorAffinePairUniversalC7}.
The typed equation is
\[
 \rho(f(x_1,x_2))
   =\alpha\bigl(\pi_1(x_1)\otimes\pi_2(x_2)\bigr).
\]
The full inverse construction on
p.~\pageref{eup:case-affine-universality} proves this equation
equivalent to compatibility of the extended affine map. The
example with \(\alpha=2\) shows why even an accidental
identification of the two modules does not justify omitting
that map. The zero-scalar example gives two different
coefficients for the same \(f\), and the quotient
\eqref{eup:eq-forgotten-coefficients} gives its exact general
parameter space.

This is the affine restriction and inverse extension of the
pair pushout property already proved in
Theorem~\ref{chi:thm-product-functors}. Hua's
Theorem~46.5(4), at the previously read affine scope, also
retains the boundary map \citep{Hua2026}. We credit
Grothendieck's source definition and Hua's stated universal
property. The complete typed inverse, gluing and fixed-function
coefficient calculation printed here is by GPT-6 Astra
(OpenAI), ChatGPT Pro mode; the existing linear result is
reused rather than counted a second time.

\section{The tensor boundary and its affine universal property}
\label{eup:sec-archival-product}

We identify the construction on physical pages~68--80 of cote~84
with the product and coherence maps already proved in
Theorems~\ref{chi:thm-product-functors},
\ref{cm:thm-split-coherence} and
\ref{cm:thm-global-unit-descent}
\citep{Grothendieck84EarlyChiProductC7,PriorEarlyChiPushoutC7,
PriorIntegralChiSectionC7,PriorAffinePairUniversalC7,
PriorEarlyChiCoherenceC7}. We retain the source's change of
parameter sign and give the affine restriction of the existing
linear pushout universal property with both its data present.
The affine quotient construction and split constraints have the
AI-produced project comparison in \citet[Theorems~46.4--46.5]{Hua2026} at the
previously read scope.

Throughout this section, \((X,\mathcal O_X)\) is a ringed space,
\(\chi\in\Gamma(X,\mathcal O_X)\), and
\[
 0\longrightarrow L_i\xrightarrow{a_i}E_i
   \xrightarrow{q_i}\mathcal O_X\longrightarrow0,
 \qquad \pi_i a_i=\chi\operatorname{id}_{L_i}
 \quad(i=1,2)
\]
are exact rows of module sheaves. The kernels are arbitrary
modules. Put \(J=L_1\otimes L_2\),
\(B=E_1\otimes E_2\), and write \(P_i=q_i^{-1}(1)\).

\subsection{The affine universal property retains both maps}
\label{eup:case-affine-universality}

Let \(P_{12}=q_P^{-1}(1)\), a torsor under \(J\), and let
\(\mathcal T\) be a torsor under an arbitrary module \(N\).
The affine form of the existing linear pushout property is the
following bijection. On one side we have pairs
\((F:P_{12}\to\mathcal T,\alpha:J\to N)\), where
\(\alpha\) is linear and \(F(y+j(l))=F(y)+\alpha(l)\).
On the other side we have pairs
\((f:P_1\times P_2\to\mathcal T,\alpha:J\to N)\)
satisfying
\begin{equation}
\begin{aligned}
 f(x_1+a_1u,x_2)&=f(x_1,x_2)+\alpha(u\otimes\pi_2x_2),\\
 f(x_1,x_2+a_2v)&=f(x_1,x_2)+\alpha(\pi_1x_1\otimes v).
\end{aligned}
 \label{eup:eq-affine-boundaries}
\end{equation}
The forward map is \((F,\alpha)\mapsto(F\tau,\alpha)\).
We give its complete inverse rather than omit the coefficient
map from either side.

\paragraph{Inverse extension and its gluing.}
\label{eup:proof-affine-universality}
Choose local origins \(x_i\in P_i\), put
\(z_0=\tau(x_1,x_2)\), and let \(y_0=f(x_1,x_2)\).
Every section of \(P_{12}\) is uniquely \(z_0+j(l)\).
Define
\begin{equation}
 F(z_0+j(l))=y_0+\alpha(l).
 \label{eup:eq-affine-extension}
\end{equation}
This is \(\alpha\)-equivariant. Applying the two equations
\eqref{eup:eq-affine-boundaries} successively gives
\[
 f(x_1+a_1u,x_2+a_2v)
 =y_0+\alpha(u\otimes b_2+b_1\otimes v+\chi u\otimes v).
\]
The expression inside \(\alpha\) is exactly the change of
\(z_0\) in \eqref{eup:eq-origin-change}. Hence a change of
the two origins changes \(y_0\) by \(\alpha(U)\) and the
coordinate \(l\) by \(-U\). Formula
\eqref{eup:eq-affine-extension} is unchanged, so it glues.
The same expansion proves \(F\tau=f\). Conversely, the
boundary relations of the quotient show that \(F\tau\)
satisfies \eqref{eup:eq-affine-boundaries} for every equivariant
\(F\). The construction recovers its value at \(z_0\) and
its translation map \(\alpha\), so recovers \(F\) on all of
\(P_{12}\). Both inverse compositions have now been verified.

We identify this extension with the retained \emph{linear}
universal map as well. The affine envelope of \(\mathcal T\)
is the row \(0\to N\to E_{\mathcal T}\to\mathcal O_X\to0\)
obtained locally from coordinates \((r,n)\), where the fiber
at one sends \((1,n)\) to \(y_0+n\). Replacing \(y_0\) by
\(y_0+c\) changes coordinates by \((r,n)\mapsto(r,n-rc)\),
with inverse adding \(rc\). These actual linear transitions
glue the envelope and its affine fiber. Write \(\widetilde y_0\)
for the vector with coordinates \((1,0)\) and \(a_N\) for
the inclusion of \(N\). The bilinear map on the input rows is
\begin{equation}
\begin{gathered}
 h(r_1x_1+a_1u_1,r_2x_2+a_2u_2)\\
  =r_1r_2\widetilde y_0
   +a_N\alpha\bigl(r_2u_1\otimes b_2
         +r_1b_1\otimes u_2+\chi u_1\otimes u_2\bigr).
\end{gathered}
 \label{eup:eq-linear-envelope}
\end{equation}
Its first boundary value is
\(a_N\alpha(u_1\otimes\pi_2(e_2))\), and the second is
\(a_N\alpha(\pi_1(e_1)\otimes u_2)\), by direct substitution.
The pair \((h,a_N\alpha)\) therefore gives the existing
pushout map
\[
 P\longrightarrow E_{\mathcal T},\qquad
 [z,l]\longmapsto h(z)+a_N\alpha(l).
\]
It preserves the quotient and restricts at one to
\eqref{eup:eq-affine-extension}. Conversely, such a quotient
map restricts to \(F\), and its kernel map recovers \(\alpha\)
by cancellation of the injective \(a_N\). Changes of the local
origins give the same affine map and the same kernel map; in the
coordinates \((r,l)\) they give the same linear map
\((r,l)\mapsto r\widetilde y_0+a_N\alpha(l)\). Thus the
linear maps also glue. This gives the exact comparison with
the pair universal property already proved in
Theorem~\ref{chi:thm-product-functors}.

Suppose the target torsor has a \(\chi\)-trivialization
\(\rho:\mathcal T\to N\), so
\(\rho(y+n)=\rho(y)+\chi n\). The correctly typed extra
condition is
\begin{equation}
 \rho(f(x_1,x_2))
       =\alpha\bigl(\pi_1(x_1)\otimes\pi_2(x_2)\bigr).
 \label{eup:eq-typed-target}
\end{equation}
It is equivalent under the bijection to
\(\rho F=\alpha\Pi_P\) on \(P_{12}\). Indeed, at
\(z_0+j(l)\) the two values are respectively
\(\rho(y_0)+\chi\alpha(l)\) and
\(\alpha(b_{12})+\chi\alpha(l)\). Their equality is exactly
\eqref{eup:eq-typed-target} at the chosen origins. The boundary
expansion makes that condition the same at every other pair.
The linear map to the target in this equation is the actual
\(\alpha:J\to N\); there is no implicit identification of
these two modules.

For example, take \(R=\mathbb Z\), \(\chi=1\),
\(L_i=R\), \(E_i=R\oplus R\),
\(\pi_i(r,u)=r+u\), and identify \(P_i\) with its second
coordinate \(u\). Let \(\mathcal T=N=R\), \(\rho(y)=y\),
\(\alpha(l)=2l\), and
\(f(u,v)=2(1+u)(1+v)\). The two translation differences are
\(2a(1+v)\) and \(2(1+u)b\), so they satisfy
\eqref{eup:eq-affine-boundaries}. Equation
\eqref{eup:eq-typed-target} holds. At \((0,0)\) its value is
two, while omitting \(\alpha\) on the right would give one.
This verifies the necessity of the target map even when both
modules happen to be \(\mathbb Z\).

We can specify exactly how much information is lost by retaining
only \(f\). Let \(K\subset J\) be the subsheaf generated by
\(u\otimes\pi_2(x_2)\) and
\(\pi_1(x_1)\otimes v\) for all local \(x_i\in P_i\)
and kernel sections. Fix one permissible \(\alpha_0\).
Then all permissible coefficients for that same \(f\) are
\begin{equation}
 \alpha_0+\beta,\qquad
 \beta=\bar\beta\circ(J\to J/K),\qquad
 \bar\beta\in\operatorname{Hom}_{\mathcal O_X}(J/K,N).
 \label{eup:eq-forgotten-coefficients}
\end{equation}
Subtracting the two boundary equations gives precisely
\(\beta|_K=0\). The quotient factorization is unique:
\(\bar\beta(\bar l)=\beta(l)\), independently of the lift;
its inverse is composition with the quotient. Conversely this
factorization makes both differences zero, proving the displayed
parameterization and its inverse. With the target trivialization
condition also imposed, choose \(\alpha_0\) satisfying that
condition as well, and enlarge \(K\) by the local generators
\(\pi_1(x_1)\otimes\pi_2(x_2)\); the same proof applies to
that enlarged quotient.

In particular, over \(\mathbb Z\) with \(\chi=0\), take
\(L_i=\mathbb Z\), \(E_i=\mathbb Z\oplus\mathbb Z\),
\(\pi_i=0\), \(\mathcal T=N=\mathbb Z\), and \(f=0\).
Then \(K=0\), and both \(\alpha=0\) and
\(\alpha=\operatorname{id}_{\mathbb Z}\) are allowed.
Their extensions on \(P_{12}\) in the coordinates
\eqref{eup:eq-split-comparison} are
\(F(1,l)=0\) and \(F(1,l)=l\). The product of two affine
input points has kernel coordinate zero, so both restrictions
are the same \(f\). The maps are distinct at \(l=1\).
The target trivialization \(\rho=0\) is compatible with both.
Thus neither the boundary coefficient nor the extended affine
map is recoverable from the unadorned \(f\) in general.

For a target affine morphism \(g:\mathcal T\to\mathcal T'\)
with specified linear part \(k:N\to N'\), the maps on the two
sides of our bijection are
\((F,\alpha)\mapsto(gF,k\alpha)\) and
\((f,\alpha)\mapsto(gf,k\alpha)\). Formula
\eqref{eup:eq-affine-extension} shows directly that they commute
with the inverse construction. Compatible input row maps inducing
the identity on \(\mathcal O_X\) carry the affine fibers to
the affine fibers; their product map is the retained quotient
map, with kernel part the tensor of the two input kernel maps.
Precomposition of \(F\) and of \(\alpha\) by these maps
agrees with precomposition of \(f\) by the two affine input
maps, on every displayed representative. These formulas prove
the two naturality assertions, including identities and
composition.

Under arbitrary ringed pullback the rows stay locally split.
The tensor comparison and inverse in the retained product theorem
carry \([z,l]\) and each boundary relation to its pulled-back
counterpart. The inverse local origin formula
\eqref{eup:eq-affine-extension} is preserved, as are the linear
envelope changes and \eqref{eup:eq-typed-target}. This proves
the asserted transport of all maps. The coefficient
parameterization \eqref{eup:eq-forgotten-coefficients} is a
description on each base; it does not assert that a general
module \(\operatorname{Hom}\) commutes isomorphically with
tensor base change.
~~~~

**Evidence**

~~~~text
\section{The tensor boundary and its affine universal property}
\label{eup:sec-archival-product}

We identify the construction on physical pages~68--80 of cote~84
with the product and coherence maps already proved in
Theorems~\ref{chi:thm-product-functors},
\ref{cm:thm-split-coherence} and
\ref{cm:thm-global-unit-descent}
\citep{Grothendieck84EarlyChiProductC7,PriorEarlyChiPushoutC7,
PriorIntegralChiSectionC7,PriorAffinePairUniversalC7,
PriorEarlyChiCoherenceC7}. We retain the source's change of
parameter sign and give the affine restriction of the existing
linear pushout universal property with both its data present.
The affine quotient construction and split constraints have the
AI-produced project comparison in \citet[Theorems~46.4--46.5]{Hua2026} at the
previously read scope.

Throughout this section, \((X,\mathcal O_X)\) is a ringed space,
\(\chi\in\Gamma(X,\mathcal O_X)\), and
\[
 0\longrightarrow L_i\xrightarrow{a_i}E_i
   \xrightarrow{q_i}\mathcal O_X\longrightarrow0,
 \qquad \pi_i a_i=\chi\operatorname{id}_{L_i}
 \quad(i=1,2)
\]
are exact rows of module sheaves. The kernels are arbitrary
modules. Put \(J=L_1\otimes L_2\),
\(B=E_1\otimes E_2\), and write \(P_i=q_i^{-1}(1)\).

\subsection{The affine universal property retains both maps}
\label{eup:case-affine-universality}

Let \(P_{12}=q_P^{-1}(1)\), a torsor under \(J\), and let
\(\mathcal T\) be a torsor under an arbitrary module \(N\).
The affine form of the existing linear pushout property is the
following bijection. On one side we have pairs
\((F:P_{12}\to\mathcal T,\alpha:J\to N)\), where
\(\alpha\) is linear and \(F(y+j(l))=F(y)+\alpha(l)\).
On the other side we have pairs
\((f:P_1\times P_2\to\mathcal T,\alpha:J\to N)\)
satisfying
\begin{equation}
\begin{aligned}
 f(x_1+a_1u,x_2)&=f(x_1,x_2)+\alpha(u\otimes\pi_2x_2),\\
 f(x_1,x_2+a_2v)&=f(x_1,x_2)+\alpha(\pi_1x_1\otimes v).
\end{aligned}
 \label{eup:eq-affine-boundaries}
\end{equation}
The forward map is \((F,\alpha)\mapsto(F\tau,\alpha)\).
We give its complete inverse rather than omit the coefficient
map from either side.

\paragraph{Inverse extension and its gluing.}
\label{eup:proof-affine-universality}
Choose local origins \(x_i\in P_i\), put
\(z_0=\tau(x_1,x_2)\), and let \(y_0=f(x_1,x_2)\).
Every section of \(P_{12}\) is uniquely \(z_0+j(l)\).
Define
\begin{equation}
 F(z_0+j(l))=y_0+\alpha(l).
 \label{eup:eq-affine-extension}
\end{equation}
This is \(\alpha\)-equivariant. Applying the two equations
\eqref{eup:eq-affine-boundaries} successively gives
\[
 f(x_1+a_1u,x_2+a_2v)
 =y_0+\alpha(u\otimes b_2+b_1\otimes v+\chi u\otimes v).
\]
The expression inside \(\alpha\) is exactly the change of
\(z_0\) in \eqref{eup:eq-origin-change}. Hence a change of
the two origins changes \(y_0\) by \(\alpha(U)\) and the
coordinate \(l\) by \(-U\). Formula
\eqref{eup:eq-affine-extension} is unchanged, so it glues.
The same expansion proves \(F\tau=f\). Conversely, the
boundary relations of the quotient show that \(F\tau\)
satisfies \eqref{eup:eq-affine-boundaries} for every equivariant
\(F\). The construction recovers its value at \(z_0\) and
its translation map \(\alpha\), so recovers \(F\) on all of
\(P_{12}\). Both inverse compositions have now been verified.

We identify this extension with the retained \emph{linear}
universal map as well. The affine envelope of \(\mathcal T\)
is the row \(0\to N\to E_{\mathcal T}\to\mathcal O_X\to0\)
obtained locally from coordinates \((r,n)\), where the fiber
at one sends \((1,n)\) to \(y_0+n\). Replacing \(y_0\) by
\(y_0+c\) changes coordinates by \((r,n)\mapsto(r,n-rc)\),
with inverse adding \(rc\). These actual linear transitions
glue the envelope and its affine fiber. Write \(\widetilde y_0\)
for the vector with coordinates \((1,0)\) and \(a_N\) for
the inclusion of \(N\). The bilinear map on the input rows is
\begin{equation}
\begin{gathered}
 h(r_1x_1+a_1u_1,r_2x_2+a_2u_2)\\
  =r_1r_2\widetilde y_0
   +a_N\alpha\bigl(r_2u_1\otimes b_2
         +r_1b_1\otimes u_2+\chi u_1\otimes u_2\bigr).
\end{gathered}
 \label{eup:eq-linear-envelope}
\end{equation}
Its first boundary value is
\(a_N\alpha(u_1\otimes\pi_2(e_2))\), and the second is
\(a_N\alpha(\pi_1(e_1)\otimes u_2)\), by direct substitution.
The pair \((h,a_N\alpha)\) therefore gives the existing
pushout map
\[
 P\longrightarrow E_{\mathcal T},\qquad
 [z,l]\longmapsto h(z)+a_N\alpha(l).
\]
It preserves the quotient and restricts at one to
\eqref{eup:eq-affine-extension}. Conversely, such a quotient
map restricts to \(F\), and its kernel map recovers \(\alpha\)
by cancellation of the injective \(a_N\). Changes of the local
origins give the same affine map and the same kernel map; in the
coordinates \((r,l)\) they give the same linear map
\((r,l)\mapsto r\widetilde y_0+a_N\alpha(l)\). Thus the
linear maps also glue. This gives the exact comparison with
the pair universal property already proved in
Theorem~\ref{chi:thm-product-functors}.

Suppose the target torsor has a \(\chi\)-trivialization
\(\rho:\mathcal T\to N\), so
\(\rho(y+n)=\rho(y)+\chi n\). The correctly typed extra
condition is
\begin{equation}
 \rho(f(x_1,x_2))
       =\alpha\bigl(\pi_1(x_1)\otimes\pi_2(x_2)\bigr).
 \label{eup:eq-typed-target}
\end{equation}
It is equivalent under the bijection to
\(\rho F=\alpha\Pi_P\) on \(P_{12}\). Indeed, at
\(z_0+j(l)\) the two values are respectively
\(\rho(y_0)+\chi\alpha(l)\) and
\(\alpha(b_{12})+\chi\alpha(l)\). Their equality is exactly
\eqref{eup:eq-typed-target} at the chosen origins. The boundary
expansion makes that condition the same at every other pair.
The linear map to the target in this equation is the actual
\(\alpha:J\to N\); there is no implicit identification of
these two modules.

For example, take \(R=\mathbb Z\), \(\chi=1\),
\(L_i=R\), \(E_i=R\oplus R\),
\(\pi_i(r,u)=r+u\), and identify \(P_i\) with its second
coordinate \(u\). Let \(\mathcal T=N=R\), \(\rho(y)=y\),
\(\alpha(l)=2l\), and
\(f(u,v)=2(1+u)(1+v)\). The two translation differences are
\(2a(1+v)\) and \(2(1+u)b\), so they satisfy
\eqref{eup:eq-affine-boundaries}. Equation
\eqref{eup:eq-typed-target} holds. At \((0,0)\) its value is
two, while omitting \(\alpha\) on the right would give one.
This verifies the necessity of the target map even when both
modules happen to be \(\mathbb Z\).

We can specify exactly how much information is lost by retaining
only \(f\). Let \(K\subset J\) be the subsheaf generated by
\(u\otimes\pi_2(x_2)\) and
\(\pi_1(x_1)\otimes v\) for all local \(x_i\in P_i\)
and kernel sections. Fix one permissible \(\alpha_0\).
Then all permissible coefficients for that same \(f\) are
\begin{equation}
 \alpha_0+\beta,\qquad
 \beta=\bar\beta\circ(J\to J/K),\qquad
 \bar\beta\in\operatorname{Hom}_{\mathcal O_X}(J/K,N).
 \label{eup:eq-forgotten-coefficients}
\end{equation}
Subtracting the two boundary equations gives precisely
\(\beta|_K=0\). The quotient factorization is unique:
\(\bar\beta(\bar l)=\beta(l)\), independently of the lift;
its inverse is composition with the quotient. Conversely this
factorization makes both differences zero, proving the displayed
parameterization and its inverse. With the target trivialization
condition also imposed, choose \(\alpha_0\) satisfying that
condition as well, and enlarge \(K\) by the local generators
\(\pi_1(x_1)\otimes\pi_2(x_2)\); the same proof applies to
that enlarged quotient.

In particular, over \(\mathbb Z\) with \(\chi=0\), take
\(L_i=\mathbb Z\), \(E_i=\mathbb Z\oplus\mathbb Z\),
\(\pi_i=0\), \(\mathcal T=N=\mathbb Z\), and \(f=0\).
Then \(K=0\), and both \(\alpha=0\) and
\(\alpha=\operatorname{id}_{\mathbb Z}\) are allowed.
Their extensions on \(P_{12}\) in the coordinates
\eqref{eup:eq-split-comparison} are
\(F(1,l)=0\) and \(F(1,l)=l\). The product of two affine
input points has kernel coordinate zero, so both restrictions
are the same \(f\). The maps are distinct at \(l=1\).
The target trivialization \(\rho=0\) is compatible with both.
Thus neither the boundary coefficient nor the extended affine
map is recoverable from the unadorned \(f\) in general.

For a target affine morphism \(g:\mathcal T\to\mathcal T'\)
with specified linear part \(k:N\to N'\), the maps on the two
sides of our bijection are
\((F,\alpha)\mapsto(gF,k\alpha)\) and
\((f,\alpha)\mapsto(gf,k\alpha)\). Formula
\eqref{eup:eq-affine-extension} shows directly that they commute
with the inverse construction. Compatible input row maps inducing
the identity on \(\mathcal O_X\) carry the affine fibers to
the affine fibers; their product map is the retained quotient
map, with kernel part the tensor of the two input kernel maps.
Precomposition of \(F\) and of \(\alpha\) by these maps
agrees with precomposition of \(f\) by the two affine input
maps, on every displayed representative. These formulas prove
the two naturality assertions, including identities and
composition.

Under arbitrary ringed pullback the rows stay locally split.
The tensor comparison and inverse in the retained product theorem
carry \([z,l]\) and each boundary relation to its pulled-back
counterpart. The inverse local origin formula
\eqref{eup:eq-affine-extension} is preserved, as are the linear
envelope changes and \eqref{eup:eq-typed-target}. This proves
the asserted transport of all maps. The coefficient
parameterization \eqref{eup:eq-forgotten-coefficients} is a
description on each base; it does not assert that a general
module \(\operatorname{Hom}\) commutes isomorphically with
tensor base change.
~~~~

**Scope**

~~~~text
What still holds: The retained linear universal pair is restricted to affine fibers and recovered by explicit inverse extension, with full gluing, the specified target map \(\alpha\), exact fixed-map coefficient fiber and two concrete witnesses. The separate current derivation retains earlier related human-source exposure.
~~~~

**Attribution**  
No current full-image read of67,78,81,82 claimed. Check events recorded: independent re-proof; targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL253

## T4-IV-SF-C84-ORIGINAL254

**Documented** · exact retained theorem reuse and bounded typed source comparison

Physical79--80

*Version*  
Complete193-page primary PDF; historical assessments26November2026

**Reading or claim**

~~~~text
\subsubsection*{The two prescribed strata and the unfinished compatibility sentence}
\label{eup:sf-coherence}
Physical page~79, folio~78, specifies the symmetry and
associator on the affine product generators and on the kernel
tensors, and says these values characterize the maps.
Physical page~80, folio~79, gives the unit and begins a
compatibility sentence which remains unfinished
\citep{Grothendieck84EarlyChiProductC7,PriorEarlyChiCoherenceC7}.
The boundary relations prove that the two specified strata
generate the nested quotient, exactly as explained on
p.~\pageref{eup:case-coherence}. The coordinate flip
\((u,r)\mapsto(r,u)\), with the identical inverse, identifies
the printed unit with the unit of
Theorem~\ref{cm:thm-global-unit-descent}. We reuse that theorem's
complete unit, naturality, coherence and pullback proofs, and
Theorem~\ref{cm:thm-split-coherence} for its actual split
scope. The broader nonsplit general-quotient annex is not
included in this comparison. The unfinished source sentence
is preserved as such; its completion here is the already
proved collection of explicit constraint maps.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The two prescribed strata and the unfinished compatibility sentence}
\label{eup:sf-coherence}
Physical page~79, folio~78, specifies the symmetry and
associator on the affine product generators and on the kernel
tensors, and says these values characterize the maps.
Physical page~80, folio~79, gives the unit and begins a
compatibility sentence which remains unfinished
\citep{Grothendieck84EarlyChiProductC7,PriorEarlyChiCoherenceC7}.
The boundary relations prove that the two specified strata
generate the nested quotient, exactly as explained on
p.~\pageref{eup:case-coherence}. The coordinate flip
\((u,r)\mapsto(r,u)\), with the identical inverse, identifies
the printed unit with the unit of
Theorem~\ref{cm:thm-global-unit-descent}. We reuse that theorem's
complete unit, naturality, coherence and pullback proofs, and
Theorem~\ref{cm:thm-split-coherence} for its actual split
scope. The broader nonsplit general-quotient annex is not
included in this comparison. The unfinished source sentence
is preserved as such; its completion here is the already
proved collection of explicit constraint maps.

\section{The tensor boundary and its affine universal property}
\label{eup:sec-archival-product}

We identify the construction on physical pages~68--80 of cote~84
with the product and coherence maps already proved in
Theorems~\ref{chi:thm-product-functors},
\ref{cm:thm-split-coherence} and
\ref{cm:thm-global-unit-descent}
\citep{Grothendieck84EarlyChiProductC7,PriorEarlyChiPushoutC7,
PriorIntegralChiSectionC7,PriorAffinePairUniversalC7,
PriorEarlyChiCoherenceC7}. We retain the source's change of
parameter sign and give the affine restriction of the existing
linear pushout universal property with both its data present.
The affine quotient construction and split constraints have the
AI-produced project comparison in \citet[Theorems~46.4--46.5]{Hua2026} at the
previously read scope.

Throughout this section, \((X,\mathcal O_X)\) is a ringed space,
\(\chi\in\Gamma(X,\mathcal O_X)\), and
\[
 0\longrightarrow L_i\xrightarrow{a_i}E_i
   \xrightarrow{q_i}\mathcal O_X\longrightarrow0,
 \qquad \pi_i a_i=\chi\operatorname{id}_{L_i}
 \quad(i=1,2)
\]
are exact rows of module sheaves. The kernels are arbitrary
modules. Put \(J=L_1\otimes L_2\),
\(B=E_1\otimes E_2\), and write \(P_i=q_i^{-1}(1)\).

\subsection{The two generator strata determine the existing constraints}
\label{eup:case-coherence}

The statements on physical pages~79--80 are exactly the
constraints already proved in
Theorem~\ref{cm:thm-global-unit-descent}. The symmetry sends
\(\tau(x_1,x_2)\) to \(\tau(x_2,x_1)\) and sends
\(j(u_1\otimes u_2)\) to \(j(u_2\otimes u_1)\).
Its inverse is the same transposition. The associator sends
\(\tau(\tau(x_1,x_2),x_3)\) to
\(\tau(x_1,\tau(x_2,x_3))\), and reassociates the three
kernel factors. Its inverse reverses both prescriptions.
These two strata generate the nested product: an intermediate
term \(\tau(j(l),x)\) is
\(j(l\otimes\pi(x))\) by its boundary relation, so it
already lies in the kernel stratum. Thus the source's uniqueness
claim is the actual quotient universal property, with the
retained independent kernel prescription.

The source writes its unit in kernel-first order
\((u,r)\), with \(\pi(u,r)=r+\chi u\) and
\(T=(-1,\chi)\). The map \((u,r)\mapsto(r,u)\), inverse
itself, identifies it with the unit of
Theorem~\ref{cm:thm-global-unit-descent}. The exact left unit
map is
\[
 \tau((r,s),x)\longmapsto rx+a(s\pi x),\qquad
 j(u\otimes l)\longmapsto a(ul),
\]
with inverse \(x\mapsto\tau((1,0),x)\); the right unit
uses the reversed factors. These are the already proved maps
\eqref{cm:eq-left-unit}--\eqref{cm:eq-right-unit}, whose
boundary and inverse checks apply to arbitrary kernel modules
and arbitrary \(\chi\). The full naturality, all coherence
diagrams, and their locally split sheaf gluing and pullbacks
are precisely the conclusions of the retained theorems. For
general quotient modules, Theorem~\ref{cm:thm-split-coherence}
gives the split coordinates and their full constraints, while
Theorem~\ref{chi:thm-product-functors} gives the product and
chart changes on locally split sheaf rows. These are the precise
scopes reused here; no general nonsplit quotient claim is inferred
from this source comparison.
~~~~

**Evidence**

~~~~text
\section{The tensor boundary and its affine universal property}
\label{eup:sec-archival-product}

We identify the construction on physical pages~68--80 of cote~84
with the product and coherence maps already proved in
Theorems~\ref{chi:thm-product-functors},
\ref{cm:thm-split-coherence} and
\ref{cm:thm-global-unit-descent}
\citep{Grothendieck84EarlyChiProductC7,PriorEarlyChiPushoutC7,
PriorIntegralChiSectionC7,PriorAffinePairUniversalC7,
PriorEarlyChiCoherenceC7}. We retain the source's change of
parameter sign and give the affine restriction of the existing
linear pushout universal property with both its data present.
The affine quotient construction and split constraints have the
AI-produced project comparison in \citet[Theorems~46.4--46.5]{Hua2026} at the
previously read scope.

Throughout this section, \((X,\mathcal O_X)\) is a ringed space,
\(\chi\in\Gamma(X,\mathcal O_X)\), and
\[
 0\longrightarrow L_i\xrightarrow{a_i}E_i
   \xrightarrow{q_i}\mathcal O_X\longrightarrow0,
 \qquad \pi_i a_i=\chi\operatorname{id}_{L_i}
 \quad(i=1,2)
\]
are exact rows of module sheaves. The kernels are arbitrary
modules. Put \(J=L_1\otimes L_2\),
\(B=E_1\otimes E_2\), and write \(P_i=q_i^{-1}(1)\).

\subsection{The two generator strata determine the existing constraints}
\label{eup:case-coherence}

The statements on physical pages~79--80 are exactly the
constraints already proved in
Theorem~\ref{cm:thm-global-unit-descent}. The symmetry sends
\(\tau(x_1,x_2)\) to \(\tau(x_2,x_1)\) and sends
\(j(u_1\otimes u_2)\) to \(j(u_2\otimes u_1)\).
Its inverse is the same transposition. The associator sends
\(\tau(\tau(x_1,x_2),x_3)\) to
\(\tau(x_1,\tau(x_2,x_3))\), and reassociates the three
kernel factors. Its inverse reverses both prescriptions.
These two strata generate the nested product: an intermediate
term \(\tau(j(l),x)\) is
\(j(l\otimes\pi(x))\) by its boundary relation, so it
already lies in the kernel stratum. Thus the source's uniqueness
claim is the actual quotient universal property, with the
retained independent kernel prescription.

The source writes its unit in kernel-first order
\((u,r)\), with \(\pi(u,r)=r+\chi u\) and
\(T=(-1,\chi)\). The map \((u,r)\mapsto(r,u)\), inverse
itself, identifies it with the unit of
Theorem~\ref{cm:thm-global-unit-descent}. The exact left unit
map is
\[
 \tau((r,s),x)\longmapsto rx+a(s\pi x),\qquad
 j(u\otimes l)\longmapsto a(ul),
\]
with inverse \(x\mapsto\tau((1,0),x)\); the right unit
uses the reversed factors. These are the already proved maps
\eqref{cm:eq-left-unit}--\eqref{cm:eq-right-unit}, whose
boundary and inverse checks apply to arbitrary kernel modules
and arbitrary \(\chi\). The full naturality, all coherence
diagrams, and their locally split sheaf gluing and pullbacks
are precisely the conclusions of the retained theorems. For
general quotient modules, Theorem~\ref{cm:thm-split-coherence}
gives the split coordinates and their full constraints, while
Theorem~\ref{chi:thm-product-functors} gives the product and
chart changes on locally split sheaf rows. These are the precise
scopes reused here; no general nonsplit quotient claim is inferred
from this source comparison.
~~~~

**Scope**

~~~~text
What still holds: The existing symmetric monoidal quotient-\(\mathcal O\) theorem is applied through its two generator strata and exact unit coordinate flip. General quotients retain the proved split or locally split scope; no arbitrary nonsplit general-quotient claim is added.
~~~~

**Attribution**  
No current full-image read of67,78,81,82 claimed. Check events recorded: independent re-proof; targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL254

## T4-IV-SF-C84-ORIGINAL255

**Documented** · retained affine criterion with complete global inverse construction

Physical79--80

*Version*  
Complete193-page primary PDF; historical assessments26November2026

**Reading or claim**

~~~~text
\subsubsection*{Grothendieck and Hua: the inverse-extension criterion}
\label{iec:sf-invertible}
For Original255, a separate source reader actually
read the complete original cote84 images and French
transcripts of physical79--87, with the invertibility
margin on80 enlarged and rotated
\citep{Grothendieck84CoinvariantsC7,IV255EarlierDossier}.
Page80 states the line and residual-frame conditions.
It uses kernel-first unit coordinates
\[
 q(u,\lambda)=\lambda,\qquad
 \pi(u,\lambda)=\lambda+\chi u,\qquad
 T=(-1,\chi).
\]
The inverse coordinate maps
\[
 (u,\lambda)\longmapsto(\lambda,u),\qquad
 (r,l)\longmapsto(l,r)
\]
carry these formulas to the quotient-first unit in
Theorem~\ref{iec:thm-invertible}. They also give
the exact comparison to the previously proved
unit and inverse-unit maps. The parenthesis in
the margin containing an extra scalar factor
is treated separately below.

The same reader freshly read Hua's Theorem46.4,
all four clauses and its proof and final remark,
at printed230--231 of the primary version3 PDF
\citep{Hua2026}. Its inverse-object proof is affine:
it takes the quotient to be the base ring, proves
the invertible-line and residual-generator necessity,
and chooses a dual functional for the inverse.
In its sign convention this choice satisfies
\(\beta(b)=1+\chi c\). In our quotient-first
notation put \(d=-c\); then \(b\beta+\chi d=1\),
and the product-to-unit map is
\[
 (r,w)\longmapsto(r,w-dr),
 \qquad (r,z)\longmapsto(r,z+dr)
\]
for its inverse. These displayed substitutions
give the exact comparison with that AI-produced affine proof. The project's declaration attributes its Lean proofs and their prose to Claude Opus~5.5 (Anthropic), under Michel Hua's direction, review and responsibility; no effort setting is specified \citep[p.~430]{Hua2026}.
Our current theorem supplies the global inverse
descent for possibly nonsplit extensions, using
the earlier complete product coherence. The
separate derivation also constructs a direct
dual-frame descent and compares it to the
unit-cocycle construction. That global proof
is credited to GPT-6 Astra (OpenAI), ChatGPT Pro mode.

The fresh Hua access was a complete bounded
PDF-text reading, including its mathematical
formulas. A screenshot call returned no accessible
image payload and the primary TeX URL failed;
we claim neither a new typeset-image view nor a
local PDF-byte hash for that access. The earlier
inverse-block order finding at
\ref{scc:sf-hua-inverse-order} remains its exact
earlier finding and receives no duplicate event.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{Grothendieck and Hua: the inverse-extension criterion}
\label{iec:sf-invertible}
For Original255, a separate source reader actually
read the complete original cote84 images and French
transcripts of physical79--87, with the invertibility
margin on80 enlarged and rotated
\citep{Grothendieck84CoinvariantsC7,IV255EarlierDossier}.
Page80 states the line and residual-frame conditions.
It uses kernel-first unit coordinates
\[
 q(u,\lambda)=\lambda,\qquad
 \pi(u,\lambda)=\lambda+\chi u,\qquad
 T=(-1,\chi).
\]
The inverse coordinate maps
\[
 (u,\lambda)\longmapsto(\lambda,u),\qquad
 (r,l)\longmapsto(l,r)
\]
carry these formulas to the quotient-first unit in
Theorem~\ref{iec:thm-invertible}. They also give
the exact comparison to the previously proved
unit and inverse-unit maps. The parenthesis in
the margin containing an extra scalar factor
is treated separately below.

The same reader freshly read Hua's Theorem46.4,
all four clauses and its proof and final remark,
at printed230--231 of the primary version3 PDF
\citep{Hua2026}. Its inverse-object proof is affine:
it takes the quotient to be the base ring, proves
the invertible-line and residual-generator necessity,
and chooses a dual functional for the inverse.
In its sign convention this choice satisfies
\(\beta(b)=1+\chi c\). In our quotient-first
notation put \(d=-c\); then \(b\beta+\chi d=1\),
and the product-to-unit map is
\[
 (r,w)\longmapsto(r,w-dr),
 \qquad (r,z)\longmapsto(r,z+dr)
\]
for its inverse. These displayed substitutions
give the exact comparison with that AI-produced affine proof. The project's declaration attributes its Lean proofs and their prose to Claude Opus~5.5 (Anthropic), under Michel Hua's direction, review and responsibility; no effort setting is specified \citep[p.~430]{Hua2026}.
Our current theorem supplies the global inverse
descent for possibly nonsplit extensions, using
the earlier complete product coherence. The
separate derivation also constructs a direct
dual-frame descent and compares it to the
unit-cocycle construction. That global proof
is credited to GPT-6 Astra (OpenAI), ChatGPT Pro mode.

The fresh Hua access was a complete bounded
PDF-text reading, including its mathematical
formulas. A screenshot call returned no accessible
image payload and the primary TeX URL failed;
we claim neither a new typeset-image view nor a
local PDF-byte hash for that access. The earlier
inverse-block order finding at
\ref{scc:sf-hua-inverse-order} remains its exact
earlier finding and receives no duplicate event.

\section{Invertible extensions and the exact coinvariant comparison}
\label{iec:sec-extensions-coinvariants}

We use the symmetric monoidal product of
Theorem~\ref{cm:thm-global-unit-descent}. Its objects over a
scheme \(S\) are exact rows
\[
 0\longrightarrow L\xrightarrow{i}E
   \xrightarrow{\psi}\mathcal O_S\longrightarrow0,\qquad
 \pi:E\longrightarrow L,\qquad \pi i=\chi\mathrm{id}_L.
 \tag{1}
\]
The arrows in this section are isomorphisms inducing the identity
on the quotient. A local lift \(e\) of \(1\) gives coordinates
\[
 E=\mathcal O_Se\oplus L,\qquad
 \pi(re+i\ell)=rb+\chi\ell,\qquad b=\pi(e).
 \tag{2}
\]
The unit has \(L=\mathcal O_S\), \(b=1\).
We keep the positive retraction convention (2).
The property of admitting an inverse object also covers the
category allowing an invertible quotient scalar \(q\):
a full row isomorphism \((g,F,q)\) gives the strict row
isomorphism \((q^{-1}g,q^{-1}F,\mathrm{id})\).
Multiplication of the first two maps by \(q\) reverses this
assignment. The row and retraction squares remain equal
because every map is \(\mathcal O_S\)-linear.

\begin{theorem}[The invertible objects]
\label{iec:thm-invertible}
An object (1), with an arbitrary kernel module initially
allowed, is invertible for this product exactly when \(L\)
is an invertible module and the section
\(\bar b\in L/\chi L\) generates that quotient.
The section \(\bar b\) is intrinsic. These objects are locally
isomorphic to the unit, with the explicit inverse maps and
the global inverse descent construction below.
\end{theorem}
~~~~

**Evidence**

~~~~text
\section{Invertible extensions and the exact coinvariant comparison}
\label{iec:sec-extensions-coinvariants}

We use the symmetric monoidal product of
Theorem~\ref{cm:thm-global-unit-descent}. Its objects over a
scheme \(S\) are exact rows
\[
 0\longrightarrow L\xrightarrow{i}E
   \xrightarrow{\psi}\mathcal O_S\longrightarrow0,\qquad
 \pi:E\longrightarrow L,\qquad \pi i=\chi\mathrm{id}_L.
 \tag{1}
\]
The arrows in this section are isomorphisms inducing the identity
on the quotient. A local lift \(e\) of \(1\) gives coordinates
\[
 E=\mathcal O_Se\oplus L,\qquad
 \pi(re+i\ell)=rb+\chi\ell,\qquad b=\pi(e).
 \tag{2}
\]
The unit has \(L=\mathcal O_S\), \(b=1\).
We keep the positive retraction convention (2).
The property of admitting an inverse object also covers the
category allowing an invertible quotient scalar \(q\):
a full row isomorphism \((g,F,q)\) gives the strict row
isomorphism \((q^{-1}g,q^{-1}F,\mathrm{id})\).
Multiplication of the first two maps by \(q\) reverses this
assignment. The row and retraction squares remain equal
because every map is \(\mathcal O_S\)-linear.

\begin{theorem}[The invertible objects]
\label{iec:thm-invertible}
An object (1), with an arbitrary kernel module initially
allowed, is invertible for this product exactly when \(L\)
is an invertible module and the section
\(\bar b\in L/\chi L\) generates that quotient.
The section \(\bar b\) is intrinsic. These objects are locally
isomorphic to the unit, with the explicit inverse maps and
the global inverse descent construction below.
\end{theorem}
~~~~

**Scope**  
What still holds: Exact tensor-invertibility criterion for arbitrary starting kernel modules. The proof gives the finite dual-basis line necessity, residual-generator condition, all local unit maps and inverses, and a global inverse via the actual commutative unit-automorphism cocycle. Grothendieck's affine criterion retains its source credit; the separate project proof is AI-produced under Michel Hua's direction. The nonsplit global inverse descent is the current separately proved elaboration.

**Attribution**  
Final85 generators and the80/86 repaired expressions have actual enlarged-image reading. Source82--83 proof and86 final scope are retained literally. Check events recorded: independent re-proof; targeted proof check; used and rechecked in this run. The record names 4 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL255

## T4-IV-SF-C84-ORIGINAL256

**Documented** · retained source-proved cokernel and involution assertions

Physical81--83

*Version*  
Complete193-page primary PDF; historical assessments26November2026

**Reading or claim**

~~~~text
\subsubsection*{Grothendieck: the tensor cokernel and the simultaneous involution}
\label{iec:sf-tensor-cokernel}
For Original256, physical82 checks partial
conjugation and hence simultaneous conjugation
of the product, and physical83 computes the
cokernel and its surjectivity test
\citep{Grothendieck84CoinvariantsC7,IV256EarlierDossier}.
We retain those human arguments at their exact
module scope. Proposition~\ref{iec:prop-tensor-cokernel}
uses the previously proved tensor-pushout product,
gives both quotient inverses, and prints its
whole coordinate matrix and origin transitions.
The original assertion is \emph{known, cited};
the expanded transition and base-change proof
has the current proof credit.

In the split coordinates of physical81, the
boxed ordered pair \((2u,0)\) is the map
\(i\pi:E\to E\). The retraction has target \(L\)
and value \(2u\); its exact comparison with
the pair is the inclusion \(i(u)=(u,0)\).
The coordinate transposition above carries
this to our \((r,l)\) convention. Physical84
has an uncertain sign glyph on the scalar
summand; the fixed-splitting definition gives
the actual operator \(+1\) on that summand.
We keep the glyph uncertainty and use the
proved operator, without declaring an
unambiguous source misprint at that location.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{Grothendieck: the tensor cokernel and the simultaneous involution}
\label{iec:sf-tensor-cokernel}
For Original256, physical82 checks partial
conjugation and hence simultaneous conjugation
of the product, and physical83 computes the
cokernel and its surjectivity test
\citep{Grothendieck84CoinvariantsC7,IV256EarlierDossier}.
We retain those human arguments at their exact
module scope. Proposition~\ref{iec:prop-tensor-cokernel}
uses the previously proved tensor-pushout product,
gives both quotient inverses, and prints its
whole coordinate matrix and origin transitions.
The original assertion is \emph{known, cited};
the expanded transition and base-change proof
has the current proof credit.

In the split coordinates of physical81, the
boxed ordered pair \((2u,0)\) is the map
\(i\pi:E\to E\). The retraction has target \(L\)
and value \(2u\); its exact comparison with
the pair is the inclusion \(i(u)=(u,0)\).
The coordinate transposition above carries
this to our \((r,l)\) convention. Physical84
has an uncertain sign glyph on the scalar
summand; the fixed-splitting definition gives
the actual operator \(+1\) on that summand.
We keep the glyph uncertainty and use the
proved operator, without declaring an
unambiguous source misprint at that location.

\section{Invertible extensions and the exact coinvariant comparison}
\label{iec:sec-extensions-coinvariants}

We use the symmetric monoidal product of
Theorem~\ref{cm:thm-global-unit-descent}. Its objects over a
scheme \(S\) are exact rows
\[
 0\longrightarrow L\xrightarrow{i}E
   \xrightarrow{\psi}\mathcal O_S\longrightarrow0,\qquad
 \pi:E\longrightarrow L,\qquad \pi i=\chi\mathrm{id}_L.
 \tag{1}
\]
The arrows in this section are isomorphisms inducing the identity
on the quotient. A local lift \(e\) of \(1\) gives coordinates
\[
 E=\mathcal O_Se\oplus L,\qquad
 \pi(re+i\ell)=rb+\chi\ell,\qquad b=\pi(e).
 \tag{2}
\]
The unit has \(L=\mathcal O_S\), \(b=1\).
We keep the positive retraction convention (2).
The property of admitting an inverse object also covers the
category allowing an invertible quotient scalar \(q\):
a full row isomorphism \((g,F,q)\) gives the strict row
isomorphism \((q^{-1}g,q^{-1}F,\mathrm{id})\).
Multiplication of the first two maps by \(q\) reverses this
assignment. The row and retraction squares remain equal
because every map is \(\mathcal O_S\)-linear.

\subsection{The tensor quotient and its comparison map}
\label{iec:subsec-tensor-quotient}

We now put \(\chi=2\). For two objects (1), write
\[
 V=E_1\otimes E_2,\qquad K=L_1\otimes L_2,\qquad
 P=E_1*E_2 .
\]
The earlier product supplies \(\tau:V\to P\) and
the kernel inclusion \(j:K\to P\). Its involutions are
\(\sigma_i=\mathrm{id}_{E_i}-i_i\pi_i\).
The equation \(\pi_i i_i=2\) gives
\(\sigma_i^2=\mathrm{id}\) by direct expansion.

\begin{proposition}[Cokernel and simultaneous involution]
\label{iec:prop-tensor-cokernel}
For arbitrary kernel modules \(L_i\), there is a canonical
isomorphism, with the inverse maps below,
\[
 \operatorname{coker}\tau
   \simeq\operatorname{coker}\pi_1
                  \otimes\operatorname{coker}\pi_2.
 \tag{8}
\]
The simultaneous involution satisfies
\(\tau(\sigma_1\otimes\sigma_2-\mathrm{id})=0\).
Consequently it defines the comparison
\[
 C=\operatorname{coker}(\sigma_1\otimes\sigma_2-\mathrm{id})
       \xrightarrow{\kappa}P,\qquad
 [v]\longmapsto\tau(v).
 \tag{9}
\]
All these constructions and comparison maps commute with
arbitrary base change.
\end{proposition}
~~~~

**Evidence**

~~~~text
\section{Invertible extensions and the exact coinvariant comparison}
\label{iec:sec-extensions-coinvariants}

We use the symmetric monoidal product of
Theorem~\ref{cm:thm-global-unit-descent}. Its objects over a
scheme \(S\) are exact rows
\[
 0\longrightarrow L\xrightarrow{i}E
   \xrightarrow{\psi}\mathcal O_S\longrightarrow0,\qquad
 \pi:E\longrightarrow L,\qquad \pi i=\chi\mathrm{id}_L.
 \tag{1}
\]
The arrows in this section are isomorphisms inducing the identity
on the quotient. A local lift \(e\) of \(1\) gives coordinates
\[
 E=\mathcal O_Se\oplus L,\qquad
 \pi(re+i\ell)=rb+\chi\ell,\qquad b=\pi(e).
 \tag{2}
\]
The unit has \(L=\mathcal O_S\), \(b=1\).
We keep the positive retraction convention (2).
The property of admitting an inverse object also covers the
category allowing an invertible quotient scalar \(q\):
a full row isomorphism \((g,F,q)\) gives the strict row
isomorphism \((q^{-1}g,q^{-1}F,\mathrm{id})\).
Multiplication of the first two maps by \(q\) reverses this
assignment. The row and retraction squares remain equal
because every map is \(\mathcal O_S\)-linear.

\subsection{The tensor quotient and its comparison map}
\label{iec:subsec-tensor-quotient}

We now put \(\chi=2\). For two objects (1), write
\[
 V=E_1\otimes E_2,\qquad K=L_1\otimes L_2,\qquad
 P=E_1*E_2 .
\]
The earlier product supplies \(\tau:V\to P\) and
the kernel inclusion \(j:K\to P\). Its involutions are
\(\sigma_i=\mathrm{id}_{E_i}-i_i\pi_i\).
The equation \(\pi_i i_i=2\) gives
\(\sigma_i^2=\mathrm{id}\) by direct expansion.

\begin{proposition}[Cokernel and simultaneous involution]
\label{iec:prop-tensor-cokernel}
For arbitrary kernel modules \(L_i\), there is a canonical
isomorphism, with the inverse maps below,
\[
 \operatorname{coker}\tau
   \simeq\operatorname{coker}\pi_1
                  \otimes\operatorname{coker}\pi_2.
 \tag{8}
\]
The simultaneous involution satisfies
\(\tau(\sigma_1\otimes\sigma_2-\mathrm{id})=0\).
Consequently it defines the comparison
\[
 C=\operatorname{coker}(\sigma_1\otimes\sigma_2-\mathrm{id})
       \xrightarrow{\kappa}P,\qquad
 [v]\longmapsto\tau(v).
 \tag{9}
\]
All these constructions and comparison maps commute with
arbitrary base change.
\end{proposition}
~~~~

**Scope**  
What still holds: The source's exact tensor cokernel and simultaneous involution assertions are known and cited from the actually read primary proof. The extended new formal supplies both quotient maps and inverses, the full four-block matrix, both origin transition maps and arbitrary-base-change comparisons. The earlier product theorem is explicitly reused.

**Attribution**  
Final85 generators and the80/86 repaired expressions have actual enlarged-image reading. Source82--83 proof and86 final scope are retained literally. Check events recorded: independent re-proof; targeted proof check. The record names 4 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL256

## T4-IV-SF-C84-ORIGINAL257

**Documented** · rank-zero correction with exact all-ranks inverses

Physical83--86

*Version*  
Complete193-page primary PDF; historical assessments26November2026

**Reading or claim**

~~~~text
\subsubsection*{Grothendieck: the all-ranks boundary of the coinvariant criterion}
\label{iec:sf-all-ranks}
For Original257, the actual original images
and full French83--86 were read
\citep{Grothendieck84CoinvariantsC7,IV257EarlierDossier}.
Page83 proves the cokernel test for surjectivity.
The calculation on85 gives the three families
of involution differences. The proof on86
first assumes an invertible first kernel
generated by its distinguished vector.
The concluding proposition is stated for
locally free kernels of finite type, with
no visible positive-rank qualification.
Its alternative that one residual vector
generate its kernel includes a zero kernel.

Theorem~\ref{iec:thm-all-ranks} retains this
literal source scope and computes its failure:
\[
 k=\mathbb F_2,\quad L_1=0,\quad L_2=k,\quad
 b_1=b_2=0,\qquad
 \kappa:k\oplus k\longrightarrow k,\quad(r,l)\longmapsto r.
\]
Both involutions are identity, so the coinvariant
relation image is zero. The nonzero vector
\((0,1)\) lies in the displayed kernel. The
exact corrected criterion permits both ranks
zero, or a rank-one kernel generated by its
vector at each characteristic-two point.
The proof gives all local inverses and their
overlap identity; an equality of ranks is
not substituted for those inverse maps.

The enlarged first calculation on85 retains
an overwritten intermediate sign, while its
final generator expressions are readable.
We preserve that reading flag. The repeated
tensor index in the definition on86 is
treated separately below. Neither local
reading issue changes the explicit rank-zero
counterexample to the final assertion.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{Grothendieck: the all-ranks boundary of the coinvariant criterion}
\label{iec:sf-all-ranks}
For Original257, the actual original images
and full French83--86 were read
\citep{Grothendieck84CoinvariantsC7,IV257EarlierDossier}.
Page83 proves the cokernel test for surjectivity.
The calculation on85 gives the three families
of involution differences. The proof on86
first assumes an invertible first kernel
generated by its distinguished vector.
The concluding proposition is stated for
locally free kernels of finite type, with
no visible positive-rank qualification.
Its alternative that one residual vector
generate its kernel includes a zero kernel.

Theorem~\ref{iec:thm-all-ranks} retains this
literal source scope and computes its failure:
\[
 k=\mathbb F_2,\quad L_1=0,\quad L_2=k,\quad
 b_1=b_2=0,\qquad
 \kappa:k\oplus k\longrightarrow k,\quad(r,l)\longmapsto r.
\]
Both involutions are identity, so the coinvariant
relation image is zero. The nonzero vector
\((0,1)\) lies in the displayed kernel. The
exact corrected criterion permits both ranks
zero, or a rank-one kernel generated by its
vector at each characteristic-two point.
The proof gives all local inverses and their
overlap identity; an equality of ranks is
not substituted for those inverse maps.

The enlarged first calculation on85 retains
an overwritten intermediate sign, while its
final generator expressions are readable.
We preserve that reading flag. The repeated
tensor index in the definition on86 is
treated separately below. Neither local
reading issue changes the explicit rank-zero
counterexample to the final assertion.

\section{Invertible extensions and the exact coinvariant comparison}
\label{iec:sec-extensions-coinvariants}

We use the symmetric monoidal product of
Theorem~\ref{cm:thm-global-unit-descent}. Its objects over a
scheme \(S\) are exact rows
\[
 0\longrightarrow L\xrightarrow{i}E
   \xrightarrow{\psi}\mathcal O_S\longrightarrow0,\qquad
 \pi:E\longrightarrow L,\qquad \pi i=\chi\mathrm{id}_L.
 \tag{1}
\]
The arrows in this section are isomorphisms inducing the identity
on the quotient. A local lift \(e\) of \(1\) gives coordinates
\[
 E=\mathcal O_Se\oplus L,\qquad
 \pi(re+i\ell)=rb+\chi\ell,\qquad b=\pi(e).
 \tag{2}
\]
The unit has \(L=\mathcal O_S\), \(b=1\).
We keep the positive retraction convention (2).
The property of admitting an inverse object also covers the
category allowing an invertible quotient scalar \(q\):
a full row isomorphism \((g,F,q)\) gives the strict row
isomorphism \((q^{-1}g,q^{-1}F,\mathrm{id})\).
Multiplication of the first two maps by \(q\) reverses this
assignment. The row and retraction squares remain equal
because every map is \(\mathcal O_S\)-linear.

\subsection{The tensor quotient and its comparison map}
\label{iec:subsec-tensor-quotient}

We now put \(\chi=2\). For two objects (1), write
\[
 V=E_1\otimes E_2,\qquad K=L_1\otimes L_2,\qquad
 P=E_1*E_2 .
\]
The earlier product supplies \(\tau:V\to P\) and
the kernel inclusion \(j:K\to P\). Its involutions are
\(\sigma_i=\mathrm{id}_{E_i}-i_i\pi_i\).
The equation \(\pi_i i_i=2\) gives
\(\sigma_i^2=\mathrm{id}\) by direct expansion.

\begin{proposition}[Cokernel and simultaneous involution]
\label{iec:prop-tensor-cokernel}
For arbitrary kernel modules \(L_i\), there is a canonical
isomorphism, with the inverse maps below,
\[
 \operatorname{coker}\tau
   \simeq\operatorname{coker}\pi_1
                  \otimes\operatorname{coker}\pi_2.
 \tag{8}
\]
The simultaneous involution satisfies
\(\tau(\sigma_1\otimes\sigma_2-\mathrm{id})=0\).
Consequently it defines the comparison
\[
 C=\operatorname{coker}(\sigma_1\otimes\sigma_2-\mathrm{id})
       \xrightarrow{\kappa}P,\qquad
 [v]\longmapsto\tau(v).
 \tag{9}
\]
All these constructions and comparison maps commute with
arbitrary base change.
\end{proposition}

\begin{theorem}[The exact coinvariant criterion in all finite ranks]
\label{iec:thm-all-ranks}
Let the two kernel modules \(L_i\) be finite locally free,
of arbitrary nonnegative ranks. The comparison
\(\kappa:C\to P\) of (9) is an isomorphism exactly when,
at every point \(s\) with residue characteristic two,
one of the following holds:
\begin{enumerate}
\item both fibres \(L_1(s)\) and \(L_2(s)\) have rank zero;
\item one fibre \(L_i(s)\) has rank one and its vector
 \(b_i(s)\) generates it.
\end{enumerate}
This condition is also equivalent to \(\kappa\) being
an isomorphism after every base change. The inverses on
the open sets used below are explicit and agree on overlaps.
\end{theorem}
~~~~

**Evidence**

~~~~text
\section{Invertible extensions and the exact coinvariant comparison}
\label{iec:sec-extensions-coinvariants}

We use the symmetric monoidal product of
Theorem~\ref{cm:thm-global-unit-descent}. Its objects over a
scheme \(S\) are exact rows
\[
 0\longrightarrow L\xrightarrow{i}E
   \xrightarrow{\psi}\mathcal O_S\longrightarrow0,\qquad
 \pi:E\longrightarrow L,\qquad \pi i=\chi\mathrm{id}_L.
 \tag{1}
\]
The arrows in this section are isomorphisms inducing the identity
on the quotient. A local lift \(e\) of \(1\) gives coordinates
\[
 E=\mathcal O_Se\oplus L,\qquad
 \pi(re+i\ell)=rb+\chi\ell,\qquad b=\pi(e).
 \tag{2}
\]
The unit has \(L=\mathcal O_S\), \(b=1\).
We keep the positive retraction convention (2).
The property of admitting an inverse object also covers the
category allowing an invertible quotient scalar \(q\):
a full row isomorphism \((g,F,q)\) gives the strict row
isomorphism \((q^{-1}g,q^{-1}F,\mathrm{id})\).
Multiplication of the first two maps by \(q\) reverses this
assignment. The row and retraction squares remain equal
because every map is \(\mathcal O_S\)-linear.

\subsection{The tensor quotient and its comparison map}
\label{iec:subsec-tensor-quotient}

We now put \(\chi=2\). For two objects (1), write
\[
 V=E_1\otimes E_2,\qquad K=L_1\otimes L_2,\qquad
 P=E_1*E_2 .
\]
The earlier product supplies \(\tau:V\to P\) and
the kernel inclusion \(j:K\to P\). Its involutions are
\(\sigma_i=\mathrm{id}_{E_i}-i_i\pi_i\).
The equation \(\pi_i i_i=2\) gives
\(\sigma_i^2=\mathrm{id}\) by direct expansion.

\begin{proposition}[Cokernel and simultaneous involution]
\label{iec:prop-tensor-cokernel}
For arbitrary kernel modules \(L_i\), there is a canonical
isomorphism, with the inverse maps below,
\[
 \operatorname{coker}\tau
   \simeq\operatorname{coker}\pi_1
                  \otimes\operatorname{coker}\pi_2.
 \tag{8}
\]
The simultaneous involution satisfies
\(\tau(\sigma_1\otimes\sigma_2-\mathrm{id})=0\).
Consequently it defines the comparison
\[
 C=\operatorname{coker}(\sigma_1\otimes\sigma_2-\mathrm{id})
       \xrightarrow{\kappa}P,\qquad
 [v]\longmapsto\tau(v).
 \tag{9}
\]
All these constructions and comparison maps commute with
arbitrary base change.
\end{proposition}

\begin{theorem}[The exact coinvariant criterion in all finite ranks]
\label{iec:thm-all-ranks}
Let the two kernel modules \(L_i\) be finite locally free,
of arbitrary nonnegative ranks. The comparison
\(\kappa:C\to P\) of (9) is an isomorphism exactly when,
at every point \(s\) with residue characteristic two,
one of the following holds:
\begin{enumerate}
\item both fibres \(L_1(s)\) and \(L_2(s)\) have rank zero;
\item one fibre \(L_i(s)\) has rank one and its vector
 \(b_i(s)\) generates it.
\end{enumerate}
This condition is also equivalent to \(\kappa\) being
an isomorphism after every base change. The inverses on
the open sets used below are explicit and agree on overlaps.
\end{theorem}
~~~~

**Scope**  
What still holds: The literal finite-locally-free source conclusion has no positive-rank qualification. The new theorem proves the exact all-ranks fibre criterion, actual inverses on every covering locus, equality of those inverses on overlaps, base-change scope and the explicit rank-zero counterexample. No equality of ranks substitutes for an inverse.

**Attribution**  
Final85 generators and the80/86 repaired expressions have actual enlarged-image reading. Source82--83 proof and86 final scope are retained literally. Check events recorded: independent re-proof; targeted proof check. The record names 4 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL257

## T4-IV-SF-C84-ORIGINAL258

**Documented** · universal quantifiers retained with repaired inherited rank criterion

Physical87

*Version*  
Complete193-page primary PDF; historical assessments26November2026

**Reading or claim**

~~~~text
\subsubsection*{Grothendieck: the universal Hom and dual quantifiers}
\label{iec:sf-universal-hom}
For Original258, physical87 states the Hom
comparison for every target module, and gives
the dual converse with persistence after
every base change
\citep{Grothendieck84CoinvariantsC7,IV258EarlierDossier}.
We retain both quantifiers. Its inherited
unqualified rank-zero criterion has the
counterexample just printed; the corrected
criterion is the one used in
Proposition~\ref{iec:prop-universal-hom}.
The inverse on invariant maps and the
two-target converse using \(M=C\) and \(M=P\)
are written in that proof.

The integral example uses exactly the earlier
quadratic product and tensor homomorphism
through their displayed evaluation-dual maps:
\[
 R=\mathbb Z[X],\qquad U\longmapsto(2u_1+X)u_2.
\]
The proved invariant inverse sends
\(a+s(2u_1+X)u_2\) to \(a+sU\).
After \(X\mapsto0\) and reduction modulo \(2\),
the recomputed homomorphism kills \(U\);
its kernel and three missing target basis
classes are explicitly calculated. The
natural map from the base change of the
old invariant module is also printed, so
the comparison concerns actual morphisms,
with their exact domains and targets.
No new whole integral-product theorem is
claimed for this bounded use.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{Grothendieck: the universal Hom and dual quantifiers}
\label{iec:sf-universal-hom}
For Original258, physical87 states the Hom
comparison for every target module, and gives
the dual converse with persistence after
every base change
\citep{Grothendieck84CoinvariantsC7,IV258EarlierDossier}.
We retain both quantifiers. Its inherited
unqualified rank-zero criterion has the
counterexample just printed; the corrected
criterion is the one used in
Proposition~\ref{iec:prop-universal-hom}.
The inverse on invariant maps and the
two-target converse using \(M=C\) and \(M=P\)
are written in that proof.

The integral example uses exactly the earlier
quadratic product and tensor homomorphism
through their displayed evaluation-dual maps:
\[
 R=\mathbb Z[X],\qquad U\longmapsto(2u_1+X)u_2.
\]
The proved invariant inverse sends
\(a+s(2u_1+X)u_2\) to \(a+sU\).
After \(X\mapsto0\) and reduction modulo \(2\),
the recomputed homomorphism kills \(U\);
its kernel and three missing target basis
classes are explicitly calculated. The
natural map from the base change of the
old invariant module is also printed, so
the comparison concerns actual morphisms,
with their exact domains and targets.
No new whole integral-product theorem is
claimed for this bounded use.

\section{Invertible extensions and the exact coinvariant comparison}
\label{iec:sec-extensions-coinvariants}

We use the symmetric monoidal product of
Theorem~\ref{cm:thm-global-unit-descent}. Its objects over a
scheme \(S\) are exact rows
\[
 0\longrightarrow L\xrightarrow{i}E
   \xrightarrow{\psi}\mathcal O_S\longrightarrow0,\qquad
 \pi:E\longrightarrow L,\qquad \pi i=\chi\mathrm{id}_L.
 \tag{1}
\]
The arrows in this section are isomorphisms inducing the identity
on the quotient. A local lift \(e\) of \(1\) gives coordinates
\[
 E=\mathcal O_Se\oplus L,\qquad
 \pi(re+i\ell)=rb+\chi\ell,\qquad b=\pi(e).
 \tag{2}
\]
The unit has \(L=\mathcal O_S\), \(b=1\).
We keep the positive retraction convention (2).
The property of admitting an inverse object also covers the
category allowing an invertible quotient scalar \(q\):
a full row isomorphism \((g,F,q)\) gives the strict row
isomorphism \((q^{-1}g,q^{-1}F,\mathrm{id})\).
Multiplication of the first two maps by \(q\) reverses this
assignment. The row and retraction squares remain equal
because every map is \(\mathcal O_S\)-linear.

\subsection{The tensor quotient and its comparison map}
\label{iec:subsec-tensor-quotient}

We now put \(\chi=2\). For two objects (1), write
\[
 V=E_1\otimes E_2,\qquad K=L_1\otimes L_2,\qquad
 P=E_1*E_2 .
\]
The earlier product supplies \(\tau:V\to P\) and
the kernel inclusion \(j:K\to P\). Its involutions are
\(\sigma_i=\mathrm{id}_{E_i}-i_i\pi_i\).
The equation \(\pi_i i_i=2\) gives
\(\sigma_i^2=\mathrm{id}\) by direct expansion.

\begin{proposition}[Cokernel and simultaneous involution]
\label{iec:prop-tensor-cokernel}
For arbitrary kernel modules \(L_i\), there is a canonical
isomorphism, with the inverse maps below,
\[
 \operatorname{coker}\tau
   \simeq\operatorname{coker}\pi_1
                  \otimes\operatorname{coker}\pi_2.
 \tag{8}
\]
The simultaneous involution satisfies
\(\tau(\sigma_1\otimes\sigma_2-\mathrm{id})=0\).
Consequently it defines the comparison
\[
 C=\operatorname{coker}(\sigma_1\otimes\sigma_2-\mathrm{id})
       \xrightarrow{\kappa}P,\qquad
 [v]\longmapsto\tau(v).
 \tag{9}
\]
All these constructions and comparison maps commute with
arbitrary base change.
\end{proposition}

\begin{theorem}[The exact coinvariant criterion in all finite ranks]
\label{iec:thm-all-ranks}
Let the two kernel modules \(L_i\) be finite locally free,
of arbitrary nonnegative ranks. The comparison
\(\kappa:C\to P\) of (9) is an isomorphism exactly when,
at every point \(s\) with residue characteristic two,
one of the following holds:
\begin{enumerate}
\item both fibres \(L_1(s)\) and \(L_2(s)\) have rank zero;
\item one fibre \(L_i(s)\) has rank one and its vector
 \(b_i(s)\) generates it.
\end{enumerate}
This condition is also equivalent to \(\kappa\) being
an isomorphism after every base change. The inverses on
the open sets used below are explicit and agree on overlaps.
\end{theorem}

\begin{proposition}[The Hom comparison and its exact universal scope]
\label{iec:prop-universal-hom}
For the finite locally free kernel objects in the preceding
theorem, the following properties are equivalent:
the stated all-ranks fibre condition; \(\kappa:C\to P\)
being an isomorphism; and the map
\[
 \operatorname{Hom}(P,M)
 \longrightarrow
 \operatorname{Hom}(E_1\otimes E_2,M)^{\sigma_1\otimes\sigma_2},
 \qquad h\longmapsto h\tau
 \tag{24}
\]
being bijective for every module sheaf \(M\).
They are also equivalent to the dual comparison, as a
map of sheaves, being an isomorphism after every
base change \(T\to S\), with target \(\mathcal O_T\).
The maps and their inverses are the ones in the proof.

The dual comparison over the single base has a concrete
larger scope. For
\[
 \begin{gathered}
 R=\mathbb Z[X],\qquad
 A_1=R[u_1]/(u_1^2+Xu_1),\qquad A_2=R[u_2]/(u_2^2),\\
 B=R[U]/(U^2),\qquad
 D=(2u_1+X)u_2 ,
 \end{gathered} \tag{25}
\]
the homomorphism \(B\to(A_1\otimes A_2)^{\sigma_1\otimes\sigma_2}\),
\(U\mapsto D\), is an isomorphism with the explicit inverse
below. After \(R\to\mathbb F_2\), \(X\mapsto0\), its
recomputed map has kernel \(\mathbb F_2U\), image
the constants, and a three-dimensional cokernel.
\end{proposition}
~~~~

**Evidence**

~~~~text
\section{Invertible extensions and the exact coinvariant comparison}
\label{iec:sec-extensions-coinvariants}

We use the symmetric monoidal product of
Theorem~\ref{cm:thm-global-unit-descent}. Its objects over a
scheme \(S\) are exact rows
\[
 0\longrightarrow L\xrightarrow{i}E
   \xrightarrow{\psi}\mathcal O_S\longrightarrow0,\qquad
 \pi:E\longrightarrow L,\qquad \pi i=\chi\mathrm{id}_L.
 \tag{1}
\]
The arrows in this section are isomorphisms inducing the identity
on the quotient. A local lift \(e\) of \(1\) gives coordinates
\[
 E=\mathcal O_Se\oplus L,\qquad
 \pi(re+i\ell)=rb+\chi\ell,\qquad b=\pi(e).
 \tag{2}
\]
The unit has \(L=\mathcal O_S\), \(b=1\).
We keep the positive retraction convention (2).
The property of admitting an inverse object also covers the
category allowing an invertible quotient scalar \(q\):
a full row isomorphism \((g,F,q)\) gives the strict row
isomorphism \((q^{-1}g,q^{-1}F,\mathrm{id})\).
Multiplication of the first two maps by \(q\) reverses this
assignment. The row and retraction squares remain equal
because every map is \(\mathcal O_S\)-linear.

\subsection{The tensor quotient and its comparison map}
\label{iec:subsec-tensor-quotient}

We now put \(\chi=2\). For two objects (1), write
\[
 V=E_1\otimes E_2,\qquad K=L_1\otimes L_2,\qquad
 P=E_1*E_2 .
\]
The earlier product supplies \(\tau:V\to P\) and
the kernel inclusion \(j:K\to P\). Its involutions are
\(\sigma_i=\mathrm{id}_{E_i}-i_i\pi_i\).
The equation \(\pi_i i_i=2\) gives
\(\sigma_i^2=\mathrm{id}\) by direct expansion.

\begin{proposition}[Cokernel and simultaneous involution]
\label{iec:prop-tensor-cokernel}
For arbitrary kernel modules \(L_i\), there is a canonical
isomorphism, with the inverse maps below,
\[
 \operatorname{coker}\tau
   \simeq\operatorname{coker}\pi_1
                  \otimes\operatorname{coker}\pi_2.
 \tag{8}
\]
The simultaneous involution satisfies
\(\tau(\sigma_1\otimes\sigma_2-\mathrm{id})=0\).
Consequently it defines the comparison
\[
 C=\operatorname{coker}(\sigma_1\otimes\sigma_2-\mathrm{id})
       \xrightarrow{\kappa}P,\qquad
 [v]\longmapsto\tau(v).
 \tag{9}
\]
All these constructions and comparison maps commute with
arbitrary base change.
\end{proposition}

\begin{theorem}[The exact coinvariant criterion in all finite ranks]
\label{iec:thm-all-ranks}
Let the two kernel modules \(L_i\) be finite locally free,
of arbitrary nonnegative ranks. The comparison
\(\kappa:C\to P\) of (9) is an isomorphism exactly when,
at every point \(s\) with residue characteristic two,
one of the following holds:
\begin{enumerate}
\item both fibres \(L_1(s)\) and \(L_2(s)\) have rank zero;
\item one fibre \(L_i(s)\) has rank one and its vector
 \(b_i(s)\) generates it.
\end{enumerate}
This condition is also equivalent to \(\kappa\) being
an isomorphism after every base change. The inverses on
the open sets used below are explicit and agree on overlaps.
\end{theorem}

\begin{proposition}[The Hom comparison and its exact universal scope]
\label{iec:prop-universal-hom}
For the finite locally free kernel objects in the preceding
theorem, the following properties are equivalent:
the stated all-ranks fibre condition; \(\kappa:C\to P\)
being an isomorphism; and the map
\[
 \operatorname{Hom}(P,M)
 \longrightarrow
 \operatorname{Hom}(E_1\otimes E_2,M)^{\sigma_1\otimes\sigma_2},
 \qquad h\longmapsto h\tau
 \tag{24}
\]
being bijective for every module sheaf \(M\).
They are also equivalent to the dual comparison, as a
map of sheaves, being an isomorphism after every
base change \(T\to S\), with target \(\mathcal O_T\).
The maps and their inverses are the ones in the proof.

The dual comparison over the single base has a concrete
larger scope. For
\[
 \begin{gathered}
 R=\mathbb Z[X],\qquad
 A_1=R[u_1]/(u_1^2+Xu_1),\qquad A_2=R[u_2]/(u_2^2),\\
 B=R[U]/(U^2),\qquad
 D=(2u_1+X)u_2 ,
 \end{gathered} \tag{25}
\]
the homomorphism \(B\to(A_1\otimes A_2)^{\sigma_1\otimes\sigma_2}\),
\(U\mapsto D\), is an isomorphism with the explicit inverse
below. After \(R\to\mathbb F_2\), \(X\mapsto0\), its
recomputed map has kernel \(\mathbb F_2U\), image
the constants, and a three-dimensional cokernel.
\end{proposition}
~~~~

**Scope**

~~~~text
What still holds: The source's every-target and every-base-change quantifiers are retained, with the inherited rank-zero criterion repaired. The proof gives the complete Hom inverse and two-target converse, the universal dual equivalence, the exact evaluation-dual bridge to the already proved quadratic product, and the complete \(\mathbb Z[X]\) invariant isomorphism with its residue-field kernel/cokernel and original-base cokernel. No duplicate whole integral-product event.
~~~~

**Attribution**  
Final85 generators and the80/86 repaired expressions have actual enlarged-image reading. Source82--83 proof and86 final scope are retained literally. Check events recorded: independent re-proof; targeted proof check; used and rechecked in this run. The record names 4 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL258

## T4-IV-SF-C84-ORIGINAL215

**Documented** · known source assertion with bounded type/sign repair

Physical9--12

*Version*  
Complete193-page primary PDF; historical assessments26November2026

**Reading or claim**

~~~~text
\subsubsection*{The scalar target, the dual symbol and the value-line map}
\label{swf:sf-similarity}
We read the complete original images and transcriptions
of physical pages~9--12, folios~8--11
\citep{Grothendieck84SimilarityWedgeC7}.
They state the orbit-to-cyclic-submodule correspondence,
faithfulness, residual-fiber criterion and the canonical
evaluation into the dual value line.
Theorem~\ref{swf:thm-similarity} credits these source
assertions and proves the precise inverse maps.
The local-ring generator argument supplies the unit
relating two generators; faithfulness supplies uniqueness.
The split retraction and the residue-field obstruction
verify the universal-injectivity criterion.
The equality of the coefficient ideal and the ideal
generated by form values proves the marginal generation
criterion on physical page~12
\citep{IV215EarlierDossier}.

Two enlarged views retain the literal source types.
The first display on physical page~9 writes
\(\operatorname{Hom}(\Gamma^2(E),E)\), while the scalar
form discussion immediately uses
\(\operatorname{Sym}^2(E^\vee)\).
The scalar-target definition used in the theorem is
\[
 \operatorname{Quad}(E)=
       \operatorname{Hom}(\Gamma^2(E),\mathcal O_X).
\]
The relation to the printed target can be tested
by an actual split map. For \(E=\mathbb Q^2\),
projection onto the first coordinate gives
\[
\begin{split}
 \operatorname{Hom}(\Gamma^2(E),E)
    &\longrightarrow
       \operatorname{Hom}(\Gamma^2(E),\mathbb Q),\\
 (q_1,q_2)&\longmapsto q_1 .
\end{split}
\]
The map \(q\mapsto(q,0)\) is a section, and the
kernel is exactly the forms \((0,q)\).
Both coordinate projections and inclusions recover
the two summands. The source's subsequent scalar
evaluation is the target of this displayed projection.
Our scalar coefficient identification in the proof
is obtained by evaluation and the inverse coefficient
recovery formulas, with the value line expressly named.

The enlarged line in paragraph 1.3 on physical page~10
writes \(\operatorname{Sym}^2(E)\) without a dual
decoration; physical page~9 gives the dual expression.
In a chosen frame, the map \(e_i\mapsto e_i^\vee\)
and its inverse identify the two displayed symmetric
modules in coordinates.
The rank-two intrinsic comparison, including its
value-line twist, is instead the exact map proved in
Theorem~\ref{swf:thm-wedge}:
\[
 \operatorname{Sym}^2(E)\otimes L^\vee
    \longrightarrow\operatorname{Sym}^2(E^\vee)\otimes L,
 \qquad(A,B,C)\longmapsto(C,-B,A).
\]
Its inverse has the same formula.
These maps record the dual-symbol repair and the
line factor without silently identifying the two
source expressions.
The overwritten margin on page~10 retains its supplied
reading qualifications.

% READER-PARAGRAPH: errata
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The scalar target, the dual symbol and the value-line map}
\label{swf:sf-similarity}
We read the complete original images and transcriptions
of physical pages~9--12, folios~8--11
\citep{Grothendieck84SimilarityWedgeC7}.
They state the orbit-to-cyclic-submodule correspondence,
faithfulness, residual-fiber criterion and the canonical
evaluation into the dual value line.
Theorem~\ref{swf:thm-similarity} credits these source
assertions and proves the precise inverse maps.
The local-ring generator argument supplies the unit
relating two generators; faithfulness supplies uniqueness.
The split retraction and the residue-field obstruction
verify the universal-injectivity criterion.
The equality of the coefficient ideal and the ideal
generated by form values proves the marginal generation
criterion on physical page~12
\citep{IV215EarlierDossier}.

Two enlarged views retain the literal source types.
The first display on physical page~9 writes
\(\operatorname{Hom}(\Gamma^2(E),E)\), while the scalar
form discussion immediately uses
\(\operatorname{Sym}^2(E^\vee)\).
The scalar-target definition used in the theorem is
\[
 \operatorname{Quad}(E)=
       \operatorname{Hom}(\Gamma^2(E),\mathcal O_X).
\]
The relation to the printed target can be tested
by an actual split map. For \(E=\mathbb Q^2\),
projection onto the first coordinate gives
\[
\begin{split}
 \operatorname{Hom}(\Gamma^2(E),E)
    &\longrightarrow
       \operatorname{Hom}(\Gamma^2(E),\mathbb Q),\\
 (q_1,q_2)&\longmapsto q_1 .
\end{split}
\]
The map \(q\mapsto(q,0)\) is a section, and the
kernel is exactly the forms \((0,q)\).
Both coordinate projections and inclusions recover
the two summands. The source's subsequent scalar
evaluation is the target of this displayed projection.
Our scalar coefficient identification in the proof
is obtained by evaluation and the inverse coefficient
recovery formulas, with the value line expressly named.

The enlarged line in paragraph 1.3 on physical page~10
writes \(\operatorname{Sym}^2(E)\) without a dual
decoration; physical page~9 gives the dual expression.
In a chosen frame, the map \(e_i\mapsto e_i^\vee\)
and its inverse identify the two displayed symmetric
modules in coordinates.
The rank-two intrinsic comparison, including its
value-line twist, is instead the exact map proved in
Theorem~\ref{swf:thm-wedge}:
\[
 \operatorname{Sym}^2(E)\otimes L^\vee
    \longrightarrow\operatorname{Sym}^2(E^\vee)\otimes L,
 \qquad(A,B,C)\longmapsto(C,-B,A).
\]
Its inverse has the same formula.
These maps record the dual-symbol repair and the
line factor without silently identifying the two
source expressions.
The overwritten margin on page~10 retains its supplied
reading qualifications.

% READER-PARAGRAPH: errata

\subsection{The generator orbit and its included line}

Let \(X\) be a locally ringed space and \(W\) an
\(\mathcal O_X\)-module. We write
\(W/\mathcal O_X^\times\) for the sheafification of its
scalar-unit orbit presheaf.
A locally cyclic submodule of \(W\) means a submodule
sheaf locally generated by one section of \(W\).
An orbit is faithful when, for any local generator \(w\),
the map \(a\mapsto aw\) from \(\mathcal O_X\) is injective.
Multiplication of \(w\) by a unit preserves its annihilator,
so this definition is independent of the chosen generator.

\begin{theorem}[Cyclic submodules, primitive lines and quadratic values]
\label{swf:thm-similarity}
The two inverse assignments
\[
 [w]\longmapsto\mathcal O_Xw,\qquad
 \Delta\longmapsto\text{the local unit orbit of a generator}
                                                               \tag{1}
\]
identify scalar-unit orbit sections with locally cyclic
submodules of \(W\).
Faithful orbit sections correspond exactly to invertible
submodules. The stabilizer of \(w\) is
\[
 \{a\in\mathcal O_X^\times:(a-1)w=0\}.                          \tag{2}
\]

For finite locally free \(W\), write a local section in a
basis as \(w=(a_1,\ldots,a_n)\).
The map \(\mathcal O_X\to W\), \(1\mapsto w\), is
universally injective exactly when
\[
 (a_1,\ldots,a_n)=\mathcal O_X.                                \tag{3}
\]
This is also equivalent to nonvanishing on every residual
fiber. The resulting included lines correspond to
invertible quotients of \(W^\vee\) by dualizing the
inclusion, with inverse obtained by dualizing the
quotient and using \(W\simeq W^{\vee\vee}\).

Let \(E\) be finite locally free and \(\Delta\) invertible.
There are inverse correspondences
\[
\begin{split}
 \operatorname{Hom}(\Delta,\operatorname{Quad}(E))
 &\longleftrightarrow\operatorname{Quad}(E,\Delta^\vee),\\
 i&\longmapsto Q_i,\qquad Q_i(x)(d)=i(d)(x),\\
 Q&\longmapsto\bigl(d\mapsto(x\mapsto Q(x)(d))\bigr).
\end{split}                                                     \tag{4}
\]
The values of \(Q_i\) generate \(\Delta^\vee\) exactly
when the map \(i\), locally written from a line frame,
is universally injective.
A faithful scalar-similarity structure determines its
included line and its value-line form up to the unique
inclusion-preserving isomorphism.
The orbit and evaluation assignments commute with
restriction. Correspondence (4) commutes with base change
for finite locally free \(E\) and invertible \(\Delta\).
The included-line and invertible-quotient correspondence
retains its two inverse maps under arbitrary base change
on the universally injective locus.
\end{theorem}
~~~~

**Evidence**

~~~~text
\subsection{The generator orbit and its included line}

Let \(X\) be a locally ringed space and \(W\) an
\(\mathcal O_X\)-module. We write
\(W/\mathcal O_X^\times\) for the sheafification of its
scalar-unit orbit presheaf.
A locally cyclic submodule of \(W\) means a submodule
sheaf locally generated by one section of \(W\).
An orbit is faithful when, for any local generator \(w\),
the map \(a\mapsto aw\) from \(\mathcal O_X\) is injective.
Multiplication of \(w\) by a unit preserves its annihilator,
so this definition is independent of the chosen generator.

\begin{theorem}[Cyclic submodules, primitive lines and quadratic values]
\label{swf:thm-similarity}
The two inverse assignments
\[
 [w]\longmapsto\mathcal O_Xw,\qquad
 \Delta\longmapsto\text{the local unit orbit of a generator}
                                                               \tag{1}
\]
identify scalar-unit orbit sections with locally cyclic
submodules of \(W\).
Faithful orbit sections correspond exactly to invertible
submodules. The stabilizer of \(w\) is
\[
 \{a\in\mathcal O_X^\times:(a-1)w=0\}.                          \tag{2}
\]

For finite locally free \(W\), write a local section in a
basis as \(w=(a_1,\ldots,a_n)\).
The map \(\mathcal O_X\to W\), \(1\mapsto w\), is
universally injective exactly when
\[
 (a_1,\ldots,a_n)=\mathcal O_X.                                \tag{3}
\]
This is also equivalent to nonvanishing on every residual
fiber. The resulting included lines correspond to
invertible quotients of \(W^\vee\) by dualizing the
inclusion, with inverse obtained by dualizing the
quotient and using \(W\simeq W^{\vee\vee}\).

Let \(E\) be finite locally free and \(\Delta\) invertible.
There are inverse correspondences
\[
\begin{split}
 \operatorname{Hom}(\Delta,\operatorname{Quad}(E))
 &\longleftrightarrow\operatorname{Quad}(E,\Delta^\vee),\\
 i&\longmapsto Q_i,\qquad Q_i(x)(d)=i(d)(x),\\
 Q&\longmapsto\bigl(d\mapsto(x\mapsto Q(x)(d))\bigr).
\end{split}                                                     \tag{4}
\]
The values of \(Q_i\) generate \(\Delta^\vee\) exactly
when the map \(i\), locally written from a line frame,
is universally injective.
A faithful scalar-similarity structure determines its
included line and its value-line form up to the unique
inclusion-preserving isomorphism.
The orbit and evaluation assignments commute with
restriction. Correspondence (4) commutes with base change
for finite locally free \(E\) and invertible \(\Delta\).
The included-line and invertible-quotient correspondence
retains its two inverse maps under arbitrary base change
on the universally injective locus.
\end{theorem}
~~~~

**Scope**  
What still holds: Grothendieck’s local cyclic-similarity, faithful line, universal primitive and value-line assertions are credited at the read pages. All inverse maps, coefficient/value ideal equality, projective-quotient convention, unique faithful transport and exact base-change examples are fully proved. The two source-type comparisons retain their explicit projection, inclusion and determinant-twist maps.

**Attribution**  
Individual clocks not separately retained. The E target in the first display on physical 9 and the omitted dual decoration in paragraph 1.3 on physical 10 are confirmed in enlarged original images. Check events recorded: independent re-proof; targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL215

## T4-IV-SF-C84-ORIGINAL208

**Rejected** · unfinished or withdrawn source disposition

Physical150

*Version*  
Complete193-page primary PDF; historical assessments26November2026

> The review found grounds to keep the original reading. The proposal is included for reference.

**Reading or claim**

~~~~text
\subsubsection*{Grothendieck: the compatibility attempt crossed out on the page}
\label{bwf:sf-withdrawn-compatibility}
At the top of cote 84 physical page 150, handwritten
folio 149, the line requesting compatibility with the
indicated trivializations and the adjoining attempted
diagram are crossed out.
The first-person wording in that deleted line remains
uncertain in the supplied transcription.
The cancellation itself is visible in the complete
primary image \citep{Grothendieck84FinalFragmentsC7}.
The earlier dossier records this passage as withdrawn in
the same text and identifies no additional complete
live proposition in that deleted fragment
\citep{IV208EarlierDossier}.

The surviving bottom expression has the exact typed
expansion (18) on
p.~\pageref{bwf:case-withdrawn-compatibility}.
The substitution (19) identifies it with the previously
proved universal-coefficient operator for
\(\gamma\chi=2\), and the already established product
comparison supplies its maps and inverse.
Thus the relation to that later completed construction
is explicit.  The withdrawn top diagram remains
withdrawn; no omitted endpoint or compatibility equation
is restored from a conjectured intention.

% READER-PARAGRAPH: errata_scope
The full original image and the complete supplied French
transcription were reread by 20:41:45 UTC on
13 December 2026.  The same page had been viewed in the
earlier involution work; no separate clock for this
image was captured.  The exact index record names
item SA02-209, claims-record lines 48049--48087,
assessment 26 November 2026, short argument 84P09 and
no individual executable check or program.
Historical author, model and mode are not supplied.
No new mathematical proof event is assigned to the
withdrawal or to this exact reuse.
The historical text retains Grothendieck's authorship;
the explicit comparison and disposition are by
GPT-6 Astra (OpenAI), ChatGPT Pro mode.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{Grothendieck: the compatibility attempt crossed out on the page}
\label{bwf:sf-withdrawn-compatibility}
At the top of cote 84 physical page 150, handwritten
folio 149, the line requesting compatibility with the
indicated trivializations and the adjoining attempted
diagram are crossed out.
The first-person wording in that deleted line remains
uncertain in the supplied transcription.
The cancellation itself is visible in the complete
primary image \citep{Grothendieck84FinalFragmentsC7}.
The earlier dossier records this passage as withdrawn in
the same text and identifies no additional complete
live proposition in that deleted fragment
\citep{IV208EarlierDossier}.

The surviving bottom expression has the exact typed
expansion (18) on
p.~\pageref{bwf:case-withdrawn-compatibility}.
The substitution (19) identifies it with the previously
proved universal-coefficient operator for
\(\gamma\chi=2\), and the already established product
comparison supplies its maps and inverse.
Thus the relation to that later completed construction
is explicit.  The withdrawn top diagram remains
withdrawn; no omitted endpoint or compatibility equation
is restored from a conjectured intention.

% READER-PARAGRAPH: errata_scope
The full original image and the complete supplied French
transcription were reread by 20:41:45 UTC on
13 December 2026.  The same page had been viewed in the
earlier involution work; no separate clock for this
image was captured.  The exact index record names
item SA02-209, claims-record lines 48049--48087,
assessment 26 November 2026, short argument 84P09 and
no individual executable check or program.
Historical author, model and mode are not supplied.
No new mathematical proof event is assigned to the
withdrawal or to this exact reuse.
The historical text retains Grothendieck's authorship;
the explicit comparison and disposition are by
GPT-6 Astra (OpenAI), ChatGPT Pro mode.

\subsection{The withdrawn compatibility and the surviving operator}
\label{bwf:case-withdrawn-compatibility}

The top line and adjoining attempted diagram on physical
page 150 are crossed out.  The line asks for compatibility
with the indicated \(\pi\)-trivializations, but its deleted
diagram does not specify a complete additional map.
We record that passage as withdrawn in the same manuscript
\citep{Grothendieck84FinalFragmentsC7,IV208EarlierDossier}.

There is an exact comparison with the surviving calculation
lower on that page.  Put
\(A_i=a_i\pi_i\in\operatorname{End}(E_i)\), with
\(\pi_i a_i=\chi I_{L_i}\), and on \(E_1\otimes E_2\) put
\(P_1=A_1\otimes I\), \(P_2=I\otimes A_2\).
The displayed expression at the foot of the page has the
following typed form:
\[
 \begin{split}
 F&=(\chi-1)I+(I-A_1)\otimes(I-A_2)
                    +(\gamma-1)A_1\otimes A_2\\
  &=\chi I-P_1-P_2+\gamma P_1P_2 .
 \end{split}
 \tag{18}
\]
Expanding the tensor product gives the second line, term for
term, since \(P_1P_2=A_1\otimes A_2\).
For the scalar data \(\gamma\chi=2\), its coefficients are
exactly the coefficients already proved in
Theorem~\ref{sca:thm-universal-coefficients}:
\[
 \alpha=\chi,\qquad
 \beta_1=\beta_2=-1=1-\gamma\chi,\qquad
 \delta=\gamma .
 \tag{19}
\]
The whole quotient map and both boundary identities are those
of that theorem.  For split input rows, the resulting strict
product comparison and its inverse are printed in
Theorem~\ref{cbc:thm-block-comparison}; its same maps glue
for locally split module sheaves.
In particular the map in (18), with the kernel and quotient
blocks specified there, has an already proved mathematical
relation to the later comparison.
This explicit relation preserves the cancellation of the
earlier top diagram; it supplies no missing wording for that
diagram.  The source disposition and the actual reading
are recorded on p.~\pageref{bwf:sf-withdrawn-compatibility}.
~~~~

**Evidence**

~~~~text
\subsection{The withdrawn compatibility and the surviving operator}
\label{bwf:case-withdrawn-compatibility}

The top line and adjoining attempted diagram on physical
page 150 are crossed out.  The line asks for compatibility
with the indicated \(\pi\)-trivializations, but its deleted
diagram does not specify a complete additional map.
We record that passage as withdrawn in the same manuscript
\citep{Grothendieck84FinalFragmentsC7,IV208EarlierDossier}.

There is an exact comparison with the surviving calculation
lower on that page.  Put
\(A_i=a_i\pi_i\in\operatorname{End}(E_i)\), with
\(\pi_i a_i=\chi I_{L_i}\), and on \(E_1\otimes E_2\) put
\(P_1=A_1\otimes I\), \(P_2=I\otimes A_2\).
The displayed expression at the foot of the page has the
following typed form:
\[
 \begin{split}
 F&=(\chi-1)I+(I-A_1)\otimes(I-A_2)
                    +(\gamma-1)A_1\otimes A_2\\
  &=\chi I-P_1-P_2+\gamma P_1P_2 .
 \end{split}
 \tag{18}
\]
Expanding the tensor product gives the second line, term for
term, since \(P_1P_2=A_1\otimes A_2\).
For the scalar data \(\gamma\chi=2\), its coefficients are
exactly the coefficients already proved in
Theorem~\ref{sca:thm-universal-coefficients}:
\[
 \alpha=\chi,\qquad
 \beta_1=\beta_2=-1=1-\gamma\chi,\qquad
 \delta=\gamma .
 \tag{19}
\]
The whole quotient map and both boundary identities are those
of that theorem.  For split input rows, the resulting strict
product comparison and its inverse are printed in
Theorem~\ref{cbc:thm-block-comparison}; its same maps glue
for locally split module sheaves.
In particular the map in (18), with the kernel and quotient
blocks specified there, has an already proved mathematical
relation to the later comparison.
This explicit relation preserves the cancellation of the
earlier top diagram; it supplies no missing wording for that
diagram.  The source disposition and the actual reading
are recorded on p.~\pageref{bwf:sf-withdrawn-compatibility}.
~~~~

**Scope**  
What still holds: The compatibility diagram is visibly withdrawn and supplies no complete live additional assertion; its inventory status remains undecided. The surviving operator is related by explicit coefficient substitution to the completed universal-coefficient theorem and the strict comparison for split rows or locally split sheaves.

**Attribution**  
Supplied full146/150/192 transcriptions read; no local189 transcription was available or claimed read. Actual146/150/192 images had been viewed for earlier entries and were reread.189 was freshly viewed for206. Check events recorded: independent re-proof; targeted proof check. The record names 4 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL208

## T4-IV-SF-C84-ORIGINAL209

**Unresolved** · unfinished source disposition

Physical156

*Version*  
Complete193-page primary PDF; historical assessment26November2026

**Reading or claim**

~~~~text
\subsubsection*{The unfinished brace after conjugation}
\label{rhm:sf-conjugation}
Cote~84 physical page~156, folio~155, first completes the
specialization \(\chi=2\), \(\delta=1\), obtaining
\(x_1\otimes x_2+\overline x_1\otimes\overline x_2\).
The later line \(\overline x_i=x_i-\pi_i(x_i)\) stops after
an opening brace. The original image confirms this stopping point
\citep{Grothendieck84ParityInterfacesC7,PriorUnfinishedConjugationC7}.
We retain it; no additional right-hand identity is assigned to it.

The completed part is identified on
p.~\pageref{rhm:case-conjugation} by
\(\overline\sigma_i=I-a_i\pi_i=-S_i\), with inverse
\(S_i=-\overline\sigma_i\). Hence its tensor operator is the
same one already proved in
Proposition~\ref{ecd:prop-shifted-operator}, and its pure-row
comparison is the map in Theorem~\ref{ptb:thm-four-blocks} at
\((\chi,\gamma)=(2,1)\). This is an exact reuse of those proofs.
The bounded image comparison and the explicit sign identification
are by GPT-6 Astra (OpenAI), ChatGPT Pro mode.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The unfinished brace after conjugation}
\label{rhm:sf-conjugation}
Cote~84 physical page~156, folio~155, first completes the
specialization \(\chi=2\), \(\delta=1\), obtaining
\(x_1\otimes x_2+\overline x_1\otimes\overline x_2\).
The later line \(\overline x_i=x_i-\pi_i(x_i)\) stops after
an opening brace. The original image confirms this stopping point
\citep{Grothendieck84ParityInterfacesC7,PriorUnfinishedConjugationC7}.
We retain it; no additional right-hand identity is assigned to it.

The completed part is identified on
p.~\pageref{rhm:case-conjugation} by
\(\overline\sigma_i=I-a_i\pi_i=-S_i\), with inverse
\(S_i=-\overline\sigma_i\). Hence its tensor operator is the
same one already proved in
Proposition~\ref{ecd:prop-shifted-operator}, and its pure-row
comparison is the map in Theorem~\ref{ptb:thm-four-blocks} at
\((\chi,\gamma)=(2,1)\). This is an exact reuse of those proofs.
The bounded image comparison and the explicit sign identification
are by GPT-6 Astra (OpenAI), ChatGPT Pro mode.

\subsection{The unfinished conjugation line}
\label{rhm:case-conjugation}
We retain the unfinished brace on cote~84, physical page~156,
as an unfinished expression. The completed calculation immediately
above it has an exact interpretation in the operators already proved
in Proposition~\ref{ecd:prop-shifted-operator}
\citep{Grothendieck84ParityInterfacesC7,PriorUnfinishedConjugationC7}.
Take exact rows with \(2\)-retractions \(\pi_i\), and write
\[
 A_i=a_i\pi_i,\qquad S_i=A_i-I,\qquad
 \overline\sigma_i=I-A_i.
\]
The correspondence \(S_i\mapsto\overline\sigma_i=-S_i\) has inverse
\(\overline\sigma_i\mapsto-\overline\sigma_i=S_i\).
Thus on pure tensors, and hence on the
whole tensor product,
\begin{equation}
 \begin{aligned}
 \overline\sigma_1\otimes\overline\sigma_2&=S_1\otimes S_2,\\
 I+\overline\sigma_1\otimes\overline\sigma_2
 &=2I-A_1\otimes I-I\otimes A_2\\
 &\quad+A_1\otimes A_2.
 \end{aligned}
 \label{rhm:eq-conjugation-sign}
\end{equation}
Here both minus signs in the tensor of the two operators cancel.
Moreover \(A_i^2=2A_i\), so
\((I-A_i)^2=I\). This is the conjugation written on the leaf:
when \(\pi_i(x)=2x-T_i\psi_i(x)\), it is
\(x-\pi_i(x)=T_i\psi_i(x)-x\), with the kernel inclusion
understood in \(A_i=a_i\pi_i\).

The boundary tests in Proposition~\ref{ecd:prop-shifted-operator}
apply to this very operator. More explicitly, on
\(a_1\ell\otimes x\) it has value
\(a_1\ell\otimes A_2x\), and on
\(x\otimes a_2\ell'\) it has value
\(A_1x\otimes a_2\ell'\).
These are precisely the two values prescribed by the relation
families of the product pushout. For pure exact rows, the same
operator is the map \(U\) of Theorem~\ref{ptb:thm-four-blocks}
at \(\chi=2\), \(\gamma=1\); its quotient-to-pullback comparison
and inverse are therefore the already proved maps of that theorem.
We use those maps without adding a second formal result or supplying
an unwritten continuation of the brace.
~~~~

**Evidence**

~~~~text
\subsection{The unfinished conjugation line}
\label{rhm:case-conjugation}
We retain the unfinished brace on cote~84, physical page~156,
as an unfinished expression. The completed calculation immediately
above it has an exact interpretation in the operators already proved
in Proposition~\ref{ecd:prop-shifted-operator}
\citep{Grothendieck84ParityInterfacesC7,PriorUnfinishedConjugationC7}.
Take exact rows with \(2\)-retractions \(\pi_i\), and write
\[
 A_i=a_i\pi_i,\qquad S_i=A_i-I,\qquad
 \overline\sigma_i=I-A_i.
\]
The correspondence \(S_i\mapsto\overline\sigma_i=-S_i\) has inverse
\(\overline\sigma_i\mapsto-\overline\sigma_i=S_i\).
Thus on pure tensors, and hence on the
whole tensor product,
\begin{equation}
 \begin{aligned}
 \overline\sigma_1\otimes\overline\sigma_2&=S_1\otimes S_2,\\
 I+\overline\sigma_1\otimes\overline\sigma_2
 &=2I-A_1\otimes I-I\otimes A_2\\
 &\quad+A_1\otimes A_2.
 \end{aligned}
 \label{rhm:eq-conjugation-sign}
\end{equation}
Here both minus signs in the tensor of the two operators cancel.
Moreover \(A_i^2=2A_i\), so
\((I-A_i)^2=I\). This is the conjugation written on the leaf:
when \(\pi_i(x)=2x-T_i\psi_i(x)\), it is
\(x-\pi_i(x)=T_i\psi_i(x)-x\), with the kernel inclusion
understood in \(A_i=a_i\pi_i\).

The boundary tests in Proposition~\ref{ecd:prop-shifted-operator}
apply to this very operator. More explicitly, on
\(a_1\ell\otimes x\) it has value
\(a_1\ell\otimes A_2x\), and on
\(x\otimes a_2\ell'\) it has value
\(A_1x\otimes a_2\ell'\).
These are precisely the two values prescribed by the relation
families of the product pushout. For pure exact rows, the same
operator is the map \(U\) of Theorem~\ref{ptb:thm-four-blocks}
at \(\chi=2\), \(\gamma=1\); its quotient-to-pullback comparison
and inverse are therefore the already proved maps of that theorem.
We use those maps without adding a second formal result or supplying
an unwritten continuation of the brace.
~~~~

**Scope**

~~~~text
What still holds: The later conjugation brace remains unfinished and no complete additional assertion is selected, so this row stays undecided. The preceding operator is related by the inverse sign maps \(\overline\sigma_i=-S_i\) to the proved shifted operator and pure-row comparison, with the exact two boundary values retained.
~~~~

**Attribution**  
Exact supplied index records and primary84 pages2--3,148,156,160 plus supplied French transcripts read before author proofs. Earlier190/191/194 complete proofs reused for209/210. Check events recorded: independent re-proof; targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL209

## T4-IV-SF-C84-ORIGINAL205

**Rejected** · unfinished or withdrawn source disposition

Physical192

*Version*  
Complete193-page primary PDF; historical assessments26November2026

> The review found grounds to keep the original reading. The proposal is included for reference.

**Reading or claim**

~~~~text
\subsubsection*{Grothendieck: the incomplete final quadratic expression}
\label{bwf:sf-unfinished-product}
On cote 84 physical page 192, handwritten folio 191, the
upper tensor expansion visibly includes its final constant
\(b_1b_2\).  The lower line stops at the plus sign in the
supplied transcription \(u=2uu'+\).
The small indices in the second lower monic equation,
and in the associated lower correspondence, remain uncertain.
The supplied transcription writes a first-subscript coefficient
in one place and a second-subscript coefficient in the adjacent
correspondence; the original image does not settle all of those
small marks \citep{Grothendieck84FinalFragmentsC7}.
We preserve that uncertainty and the blank.

The complete upper formula has the exact previously proved
interpretation printed on
p.~\pageref{bwf:case-unfinished-product}.
In the product algebra, \(w=U+b_1b_2e\) has inverse
\(U=w-b_1b_2e\); its tensor image is the four-term source
expansion.  The identity on the underlying algebra, with
these inverse coordinate maps, is the comparison with the
established product.
The lower unfinished letters and the missing summand receive
no additional definition from that comparison.
This entry therefore retains an unfinished source expression,
with no selected complete assertion to prove or disprove.

% READER-PARAGRAPH: errata_scope
The complete primary image was reread, and the complete supplied
French transcription was read, by 20:41:45 UTC on
13 December 2026; the individual image-reading clock was
not separately captured.  Earlier actual reading of the same
page for the product work is retained.
The supplied dossier \citep{IV205EarlierDossier} records
items SA02-277 and SA02-278, claims-record lines 47910--47949,
assessment 26 November 2026, short argument 84P09 and no
individual executable check.  Its historical author, model
and mode are not supplied.  No program was rerun.
The source formulas retain Grothendieck's authorship; the
explicit reuse and source disposition are by GPT-6 Astra
(OpenAI), ChatGPT Pro mode.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{Grothendieck: the incomplete final quadratic expression}
\label{bwf:sf-unfinished-product}
On cote 84 physical page 192, handwritten folio 191, the
upper tensor expansion visibly includes its final constant
\(b_1b_2\).  The lower line stops at the plus sign in the
supplied transcription \(u=2uu'+\).
The small indices in the second lower monic equation,
and in the associated lower correspondence, remain uncertain.
The supplied transcription writes a first-subscript coefficient
in one place and a second-subscript coefficient in the adjacent
correspondence; the original image does not settle all of those
small marks \citep{Grothendieck84FinalFragmentsC7}.
We preserve that uncertainty and the blank.

The complete upper formula has the exact previously proved
interpretation printed on
p.~\pageref{bwf:case-unfinished-product}.
In the product algebra, \(w=U+b_1b_2e\) has inverse
\(U=w-b_1b_2e\); its tensor image is the four-term source
expansion.  The identity on the underlying algebra, with
these inverse coordinate maps, is the comparison with the
established product.
The lower unfinished letters and the missing summand receive
no additional definition from that comparison.
This entry therefore retains an unfinished source expression,
with no selected complete assertion to prove or disprove.

% READER-PARAGRAPH: errata_scope
The complete primary image was reread, and the complete supplied
French transcription was read, by 20:41:45 UTC on
13 December 2026; the individual image-reading clock was
not separately captured.  Earlier actual reading of the same
page for the product work is retained.
The supplied dossier \citep{IV205EarlierDossier} records
items SA02-277 and SA02-278, claims-record lines 47910--47949,
assessment 26 November 2026, short argument 84P09 and no
individual executable check.  Its historical author, model
and mode are not supplied.  No program was rerun.
The source formulas retain Grothendieck's authorship; the
explicit reuse and source disposition are by GPT-6 Astra
(OpenAI), ChatGPT Pro mode.

\subsection{The complete upper product and the unfinished lower expression}
\label{bwf:case-unfinished-product}

The last algebraic leaf of cote 84 contains a complete tensor
expansion near its top and an expression ending at a plus sign
lower down.  We retain both at their written scope
\citep{Grothendieck84FinalFragmentsC7,IV205EarlierDossier}.
Here is the exact relation of the complete expansion to the
quadratic product already constructed in
Proposition~\ref{qap:prop-integral-product}, whose proof is on
p.~\pageref{qap:proof-integral-product}.

In the established local coordinates, put
\[
 A_i=R[u_i]/(u_i^2+b_i u_i+c_i),\qquad
 \overline u_i=-b_i-u_i .
\]
Write \(e=1\) for the unit of their product \(A\), and use its
already proved basis \((e,U)\).  Its tensor map \(i:A\to
A_1\otimes_R A_2\) is
\[
 i(e)=1,\qquad
 i(U)=2u_1u_2+b_2u_1+b_1u_2 .
\]
Products on the right mean the indicated tensor factors.
The shifted generator
\[
 w=U+b_1b_2 e,\qquad U=w-b_1b_2 e
 \tag{1}
\]
therefore satisfies
\[
 \begin{split}
 i(w)
 &=u_1\otimes u_2+\overline u_1\otimes\overline u_2\\
 &=2u_1u_2+b_2u_1+b_1u_2+b_1b_2 .
 \end{split}
 \tag{2}
\]
These are exactly the complete terms in the upper source
expansion.  The two coordinate maps for this change of basis are
\[
 \begin{aligned}
 R^2_{(e,w)}&\longrightarrow R^2_{(e,U)},
       &(a,b)&\longmapsto(a+b\,b_1b_2,b),\\
 R^2_{(e,U)}&\longrightarrow R^2_{(e,w)},
       &(a,b)&\longmapsto(a-b\,b_1b_2,b).
 \end{aligned}
 \tag{3}
\]
Substituting either expression into the other returns \((a,b)\).
Thus (1)--(3) give the full comparison with the previously proved
product and its tensor map over every base ring; they do not
require \(i\) to be injective.  The exact kernel and the scalar
conditions for a split injection remain those of
Proposition~\ref{qap:prop-invariant-algebra} and the application
on p.~\pageref{etp:case-tensor-kernel}.

The lower source expression is transcribed as
\[
                    u=2uu'+
 \tag{4}
\]
with no following term on that line.  Its second monic
equation also retains uncertain coefficient indices.
Neither (1) nor (2) assigns a meaning to the unspecified
right-hand term of (4), or selects an intended identification of
the lower letters \(u,u'\).  The recorded disposition is an
unfinished expression.  Its source details are on
p.~\pageref{bwf:sf-unfinished-product}.
~~~~

**Evidence**

~~~~text
\subsection{The complete upper product and the unfinished lower expression}
\label{bwf:case-unfinished-product}

The last algebraic leaf of cote 84 contains a complete tensor
expansion near its top and an expression ending at a plus sign
lower down.  We retain both at their written scope
\citep{Grothendieck84FinalFragmentsC7,IV205EarlierDossier}.
Here is the exact relation of the complete expansion to the
quadratic product already constructed in
Proposition~\ref{qap:prop-integral-product}, whose proof is on
p.~\pageref{qap:proof-integral-product}.

In the established local coordinates, put
\[
 A_i=R[u_i]/(u_i^2+b_i u_i+c_i),\qquad
 \overline u_i=-b_i-u_i .
\]
Write \(e=1\) for the unit of their product \(A\), and use its
already proved basis \((e,U)\).  Its tensor map \(i:A\to
A_1\otimes_R A_2\) is
\[
 i(e)=1,\qquad
 i(U)=2u_1u_2+b_2u_1+b_1u_2 .
\]
Products on the right mean the indicated tensor factors.
The shifted generator
\[
 w=U+b_1b_2 e,\qquad U=w-b_1b_2 e
 \tag{1}
\]
therefore satisfies
\[
 \begin{split}
 i(w)
 &=u_1\otimes u_2+\overline u_1\otimes\overline u_2\\
 &=2u_1u_2+b_2u_1+b_1u_2+b_1b_2 .
 \end{split}
 \tag{2}
\]
These are exactly the complete terms in the upper source
expansion.  The two coordinate maps for this change of basis are
\[
 \begin{aligned}
 R^2_{(e,w)}&\longrightarrow R^2_{(e,U)},
       &(a,b)&\longmapsto(a+b\,b_1b_2,b),\\
 R^2_{(e,U)}&\longrightarrow R^2_{(e,w)},
       &(a,b)&\longmapsto(a-b\,b_1b_2,b).
 \end{aligned}
 \tag{3}
\]
Substituting either expression into the other returns \((a,b)\).
Thus (1)--(3) give the full comparison with the previously proved
product and its tensor map over every base ring; they do not
require \(i\) to be injective.  The exact kernel and the scalar
conditions for a split injection remain those of
Proposition~\ref{qap:prop-invariant-algebra} and the application
on p.~\pageref{etp:case-tensor-kernel}.

The lower source expression is transcribed as
\[
                    u=2uu'+
 \tag{4}
\]
with no following term on that line.  Its second monic
equation also retains uncertain coefficient indices.
Neither (1) nor (2) assigns a meaning to the unspecified
right-hand term of (4), or selects an intended identification of
the lower letters \(u,u'\).  The recorded disposition is an
unfinished expression.  Its source details are on
p.~\pageref{bwf:sf-unfinished-product}.
~~~~

**Scope**

~~~~text
What still holds: The upper product expansion is related to the established algebra by \(w=U+b_1b_2e\), its inverse and both coefficient maps. The lower expression ends at an unwritten summand and its indices remain uncertain; no complete live assertion is selected, so this source fragment remains undecided.
~~~~

**Attribution**  
Supplied full146/150/192 transcriptions read; no local189 transcription was available or claimed read. Actual146/150/192 images had been viewed for earlier entries and were reread.189 was freshly viewed for206. Check events recorded: independent re-proof; targeted proof check; used and rechecked in this run. The record names 4 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL205

## T4-IV-SF-C84-ORIGINAL244

**Unresolved** · retained unfinished proposal with precise proved reused comparisons

Physical55--56

*Version*  
Complete193-page primary PDF; historical assessments26November2026

**Reading or claim**

~~~~text
\subsubsection*{The factor four and the unfinished product proposal}
\label{kap:sf-odd-product}
The margin of physical page~55 computes the two values sixteen
and four and marks the ensuing discussion for reworking.
Physical page~56, folio~55, expressly uses regularity of two in
the odd--odd division by four and asks again for a categorical
construction without that regularity restriction
\citep{Grothendieck84KummerAdditiveC7,PriorOddQuadraticProductC7}.
The comparison on p.~\pageref{kap:case-products} reuses
Proposition~\ref{qap:prop-integral-product} and
Theorem~\ref{pm:thm-parity} through their exact generator,
tensor-line and inverse reconstruction maps. It supplies the
algebra morphism with odd coefficient multiplied by two, the
\(\mathbb Z/2\) cokernel, and the obstruction to an algebra
isomorphism in that example. The printed tagged-groupoid operation
is obtained by transporting the already proved parity product on
the stated regularity locus. We retain the source's broader
unfinished request. The quarter-choice independence of its
discriminant section is proved separately and is not used as a
regularity-free reconstruction of algebras.

The supplied assessment also points to work of Tate--Oort,
M\'ezard--Romagny--Tossici, Pirashvili and Loos. Those historical
pointers are retained in its credited record. We do not assign
a new full-paper reading or an unproved sign-convention comparison
to those pointers. In particular, the calculation here follows
from the displayed algebra maps, rather than a presumed
translation of an unexamined product convention.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The factor four and the unfinished product proposal}
\label{kap:sf-odd-product}
The margin of physical page~55 computes the two values sixteen
and four and marks the ensuing discussion for reworking.
Physical page~56, folio~55, expressly uses regularity of two in
the odd--odd division by four and asks again for a categorical
construction without that regularity restriction
\citep{Grothendieck84KummerAdditiveC7,PriorOddQuadraticProductC7}.
The comparison on p.~\pageref{kap:case-products} reuses
Proposition~\ref{qap:prop-integral-product} and
Theorem~\ref{pm:thm-parity} through their exact generator,
tensor-line and inverse reconstruction maps. It supplies the
algebra morphism with odd coefficient multiplied by two, the
\(\mathbb Z/2\) cokernel, and the obstruction to an algebra
isomorphism in that example. The printed tagged-groupoid operation
is obtained by transporting the already proved parity product on
the stated regularity locus. We retain the source's broader
unfinished request. The quarter-choice independence of its
discriminant section is proved separately and is not used as a
regularity-free reconstruction of algebras.

The supplied assessment also points to work of Tate--Oort,
M\'ezard--Romagny--Tossici, Pirashvili and Loos. Those historical
pointers are retained in its credited record. We do not assign
a new full-paper reading or an unproved sign-convention comparison
to those pointers. In particular, the calculation here follows
from the displayed algebra maps, rather than a presumed
translation of an unexamined product convention.

\subsection{The product comparison and the proposed odd product}
\label{kap:case-products}

The following comparisons use the existing integral product of
Proposition~\ref{qap:prop-integral-product} and the parity maps of
Theorem~\ref{pm:thm-parity}. They do not add a second product
classification. We allow arbitrary sections \(\Theta\) in the
algebra \eqref{kap:eq-root-algebra}; the root cover is a
\(\mu _2\)-torsor when \(\Theta\) is a frame.

Put \(M=L\otimes L'\), with the tensor-square shuffle
\eqref{pm:eq-shuffle}. Applying the integral product to the
presentations \(u^2-\theta\) and \(u'^2-\theta'\) gives
\begin{equation}
 K(L,\Theta)\star K(L',\Theta')
 \simeq K(M,4\Theta\Theta').
 \label{kap:eq-forgetful-product}
\end{equation}
The map sends the product generator \(U\) to the odd generator
of the algebra on the right, and its inverse sends that generator
to \(U\). Both relations are \(U^2=4\theta\theta'\).
The generator-change formulas of that proposition identify these
maps on every overlap, including their inverse line maps.

For generating sections, the contracted product of the two
\(\mu _2\)-torsors instead corresponds to \((M,\Theta\Theta')\).
The exact torsor map is
\[
 [(z,z'),\epsilon]\longmapsto\epsilon(z\otimes z').
\]
After choosing local roots \(z_0,z'_0\), its inverse sends a root
\(w\) to \([(z_0,z'_0),w/(z_0\otimes z'_0)]\).
Changing either root multiplies the ratio by precisely the inverse
contracted-product factor. Thus both maps descend and are inverse.
The comparison of the two covering algebras is
\begin{equation}
 K(M,4\Theta\Theta')\longrightarrow K(M,\Theta\Theta'),
 \qquad(a,v)\longmapsto(a,2v).
 \label{kap:eq-two-on-odd}
\end{equation}
Multiplying two odd summands verifies the factor four; the other
products are immediate from \eqref{kap:eq-root-algebra}. Where two
is invertible its inverse is \((a,v)\mapsto(a,v/2)\).
For \(R=\mathbb Z\) and \(\Theta=\Theta'=1\), its matrix in
the displayed free bases is \(\operatorname{diag}(1,2)\).
It is injective, and the cokernel is \(\mathbb Z/2\), recovered
by the odd coefficient modulo two. The discriminants of the two
algebras are respectively sixteen and four. An algebra isomorphism
would induce a line isomorphism of their dual quotients and carry
one discriminant to the other. The only line units over
\(\mathbb Z\) are \(1,-1\), whose squares are one, so no such
isomorphism exists. This is the exact algebra realization of the
already proved four-versus-sixteen example in
Theorem~\ref{pm:thm-parity}.

We now specify the proposed odd--odd operation on the locus where
two acts injectively on \(\mathcal O_X\). A quadratic algebra with
zero trace parity has a unique functional \(T/2\), with
\((T/2)(1)=1\). The maps
\[
 A\longrightarrow\mathcal O_X\oplus\ker T,
 \quad a\longmapsto(T(a)/2,\,a-T(a)/2),
 \qquad(c,v)\longmapsto c+v
\]
are inverse. The quotient map identifies \(\ker T\) with
\(A/\mathcal O_X\): its inverse sends the class of \(a\) to
\(a-T(a)/2\), independently of the lift. In a presentation
\(u^2-tu+n\), the centered generator \(u-t/2\) has square
\(\Theta=(t^2-4n)/4\). Thus this algebra is canonically
\(K(L,\Theta)\), and \(\delta=4\Theta\). This is the
zero-parity restriction of
Theorem~\ref{dpr:thm-parity-classification}, with its inverse now
expressed by the trace splitting.

Take a tagged groupoid with even objects all quadratic algebras and
odd objects quadratic algebras of zero trace parity. Send an even
object to its valid triple \((L,\delta,\tau)\), and an odd object
to \((L,\Theta=\delta/4)\). The inverses are the reconstruction
of that theorem and \(K(L,\Theta)\), respectively. A line
isomorphism \(f:L\to L'\) induces
\(k=(f^{-1})^\vee:L^\vee\to L'^\vee\). On an odd object
the inverse algebra arrow is \((a,v)\mapsto(a,kv)\); on the
trace-lattice reconstruction it is
\((\lambda,v)\mapsto(\lambda,kv)\). Replacing \(f\) by
\(f^{-1}\) gives their inverse maps. The equations defining the
lattice and its multiplication are preserved because the line
section and its parity are carried by \(f\).

Transporting the already proved parity product through these inverse
functors gives the following precise operations. The even--even
product is the integral quadratic product. An even object with
discriminant \(\delta\) and an odd object \(K(L',\Theta')\)
give the odd object \(K(M,\delta\Theta')\), also their integral
quadratic product. Two odd objects give the even object
\begin{equation}
 K(L,\Theta)\mathbin{\star_{\mathrm{odd}}}K(L',\Theta')
   =K(M,\Theta\Theta'),\qquad
 \delta_{\mathrm{out}}=\frac{\delta\delta'}4.
 \label{kap:eq-odd-product}
\end{equation}
For the mixed case the integral formula has constant coefficient
\(-\delta\theta'\), which proves the asserted identification
on the displayed generators. On arrows all these maps are the
tensor products of the line maps just specified. Associativity,
unit and symmetry maps are the tensor reassociations, evaluations
and flips in Theorem~\ref{pm:thm-parity}, transported by the two
inverse functors. Their inverses are the reverse reassociations,
unit insertions and flips. Both routes in each coherence diagram
agree on pure line tensors and on the scalar trace-lattice
coordinate; hence they agree on the reconstructed modules and
algebras. The eight parity equations already proved there are
exactly their section equations. This is an explicit reuse of those
equations, not a further eight-case proof event.

We can also write the transported constraints as actual composites.
Let \(F\) be the reconstruction from tagged line data, \(G\) the
extraction functor, and \(\eta:\mathrm{id}\to GF\),
\(\epsilon:FG\to\mathrm{id}\) the inverse line and algebra
identifications above. With \(A\odot B=F(GA\otimes GB)\), its
associator is
\[
\begin{aligned}
 F(GF(GA\otimes GB)\otimes GC)
 &\xrightarrow{F(\eta^{-1}\otimes1)}
 F((GA\otimes GB)\otimes GC)\\
 &\xrightarrow{F(a)} F(GA\otimes(GB\otimes GC))\\
 &\xrightarrow{F(1\otimes\eta)}
 F(GA\otimes GF(GB\otimes GC)).
\end{aligned}
\]
The inverse reverses the three arrows. For the even unit \(F(I)\),
the left unit map is \(F(\eta_I^{-1}\otimes1)\), followed by
\(F\) of the line unit and then \(\epsilon_A\); the right unit
uses the corresponding right maps. All their inverse maps have
already been specified on the scalar and line coefficients.
For example, the unit algebra is
\(R[v]/(v^2-v)\simeq R\times R\), with evaluation inverse
\((a,b)\mapsto a+(b-a)v\). For
\(A=R[u]/(u^2-tu+n)\), its ordinary product generator with
this unit is carried to \(u-t\), with inverse \(u\mapsto U+t\).
The relation becomes \(U^2+tU+n=0\) by substitution. More
generally, in the even--even comparison the trace-positive
reconstruction generator \(V\) and the integral product generator
\(U\) satisfy \(U=V-t_1t_2\), with inverse
\(V=U+t_1t_2\). These formulas make the unit and extraction
comparisons explicit in the two generator conventions.

There is a bounded assertion even without injectivity of two.
Whenever \(\delta=4\Theta\) and \(\delta'=4\Theta'\), the
section \(4\Theta\Theta'\) is independent of the choices of
quarters. Indeed replacing them by \(\Theta+h,\Theta'+h'\),
where \(4h=4h'=0\), changes it by
\(4h\Theta'+4\Theta h'+4hh'=0\). Local choices therefore glue
to this section. This identity does not supply the trace-half
inverse used above on bases with two-torsion. The manuscript's
request for a construction on arbitrary bases remains unfinished
at this point; we retain that request rather than assign it the
scope of \eqref{kap:eq-odd-product}. Every displayed algebra map
commutes with arbitrary scalar extension. The transported
classification and tagged-groupoid equivalence commute with base
change between bases on which two acts injectively, by the explicit
inverse comparisons of
Theorem~\ref{dpr:thm-parity-classification}.
~~~~

**Evidence**

~~~~text
\subsection{The product comparison and the proposed odd product}
\label{kap:case-products}

The following comparisons use the existing integral product of
Proposition~\ref{qap:prop-integral-product} and the parity maps of
Theorem~\ref{pm:thm-parity}. They do not add a second product
classification. We allow arbitrary sections \(\Theta\) in the
algebra \eqref{kap:eq-root-algebra}; the root cover is a
\(\mu _2\)-torsor when \(\Theta\) is a frame.

Put \(M=L\otimes L'\), with the tensor-square shuffle
\eqref{pm:eq-shuffle}. Applying the integral product to the
presentations \(u^2-\theta\) and \(u'^2-\theta'\) gives
\begin{equation}
 K(L,\Theta)\star K(L',\Theta')
 \simeq K(M,4\Theta\Theta').
 \label{kap:eq-forgetful-product}
\end{equation}
The map sends the product generator \(U\) to the odd generator
of the algebra on the right, and its inverse sends that generator
to \(U\). Both relations are \(U^2=4\theta\theta'\).
The generator-change formulas of that proposition identify these
maps on every overlap, including their inverse line maps.

For generating sections, the contracted product of the two
\(\mu _2\)-torsors instead corresponds to \((M,\Theta\Theta')\).
The exact torsor map is
\[
 [(z,z'),\epsilon]\longmapsto\epsilon(z\otimes z').
\]
After choosing local roots \(z_0,z'_0\), its inverse sends a root
\(w\) to \([(z_0,z'_0),w/(z_0\otimes z'_0)]\).
Changing either root multiplies the ratio by precisely the inverse
contracted-product factor. Thus both maps descend and are inverse.
The comparison of the two covering algebras is
\begin{equation}
 K(M,4\Theta\Theta')\longrightarrow K(M,\Theta\Theta'),
 \qquad(a,v)\longmapsto(a,2v).
 \label{kap:eq-two-on-odd}
\end{equation}
Multiplying two odd summands verifies the factor four; the other
products are immediate from \eqref{kap:eq-root-algebra}. Where two
is invertible its inverse is \((a,v)\mapsto(a,v/2)\).
For \(R=\mathbb Z\) and \(\Theta=\Theta'=1\), its matrix in
the displayed free bases is \(\operatorname{diag}(1,2)\).
It is injective, and the cokernel is \(\mathbb Z/2\), recovered
by the odd coefficient modulo two. The discriminants of the two
algebras are respectively sixteen and four. An algebra isomorphism
would induce a line isomorphism of their dual quotients and carry
one discriminant to the other. The only line units over
\(\mathbb Z\) are \(1,-1\), whose squares are one, so no such
isomorphism exists. This is the exact algebra realization of the
already proved four-versus-sixteen example in
Theorem~\ref{pm:thm-parity}.

We now specify the proposed odd--odd operation on the locus where
two acts injectively on \(\mathcal O_X\). A quadratic algebra with
zero trace parity has a unique functional \(T/2\), with
\((T/2)(1)=1\). The maps
\[
 A\longrightarrow\mathcal O_X\oplus\ker T,
 \quad a\longmapsto(T(a)/2,\,a-T(a)/2),
 \qquad(c,v)\longmapsto c+v
\]
are inverse. The quotient map identifies \(\ker T\) with
\(A/\mathcal O_X\): its inverse sends the class of \(a\) to
\(a-T(a)/2\), independently of the lift. In a presentation
\(u^2-tu+n\), the centered generator \(u-t/2\) has square
\(\Theta=(t^2-4n)/4\). Thus this algebra is canonically
\(K(L,\Theta)\), and \(\delta=4\Theta\). This is the
zero-parity restriction of
Theorem~\ref{dpr:thm-parity-classification}, with its inverse now
expressed by the trace splitting.

Take a tagged groupoid with even objects all quadratic algebras and
odd objects quadratic algebras of zero trace parity. Send an even
object to its valid triple \((L,\delta,\tau)\), and an odd object
to \((L,\Theta=\delta/4)\). The inverses are the reconstruction
of that theorem and \(K(L,\Theta)\), respectively. A line
isomorphism \(f:L\to L'\) induces
\(k=(f^{-1})^\vee:L^\vee\to L'^\vee\). On an odd object
the inverse algebra arrow is \((a,v)\mapsto(a,kv)\); on the
trace-lattice reconstruction it is
\((\lambda,v)\mapsto(\lambda,kv)\). Replacing \(f\) by
\(f^{-1}\) gives their inverse maps. The equations defining the
lattice and its multiplication are preserved because the line
section and its parity are carried by \(f\).

Transporting the already proved parity product through these inverse
functors gives the following precise operations. The even--even
product is the integral quadratic product. An even object with
discriminant \(\delta\) and an odd object \(K(L',\Theta')\)
give the odd object \(K(M,\delta\Theta')\), also their integral
quadratic product. Two odd objects give the even object
\begin{equation}
 K(L,\Theta)\mathbin{\star_{\mathrm{odd}}}K(L',\Theta')
   =K(M,\Theta\Theta'),\qquad
 \delta_{\mathrm{out}}=\frac{\delta\delta'}4.
 \label{kap:eq-odd-product}
\end{equation}
For the mixed case the integral formula has constant coefficient
\(-\delta\theta'\), which proves the asserted identification
on the displayed generators. On arrows all these maps are the
tensor products of the line maps just specified. Associativity,
unit and symmetry maps are the tensor reassociations, evaluations
and flips in Theorem~\ref{pm:thm-parity}, transported by the two
inverse functors. Their inverses are the reverse reassociations,
unit insertions and flips. Both routes in each coherence diagram
agree on pure line tensors and on the scalar trace-lattice
coordinate; hence they agree on the reconstructed modules and
algebras. The eight parity equations already proved there are
exactly their section equations. This is an explicit reuse of those
equations, not a further eight-case proof event.

We can also write the transported constraints as actual composites.
Let \(F\) be the reconstruction from tagged line data, \(G\) the
extraction functor, and \(\eta:\mathrm{id}\to GF\),
\(\epsilon:FG\to\mathrm{id}\) the inverse line and algebra
identifications above. With \(A\odot B=F(GA\otimes GB)\), its
associator is
\[
\begin{aligned}
 F(GF(GA\otimes GB)\otimes GC)
 &\xrightarrow{F(\eta^{-1}\otimes1)}
 F((GA\otimes GB)\otimes GC)\\
 &\xrightarrow{F(a)} F(GA\otimes(GB\otimes GC))\\
 &\xrightarrow{F(1\otimes\eta)}
 F(GA\otimes GF(GB\otimes GC)).
\end{aligned}
\]
The inverse reverses the three arrows. For the even unit \(F(I)\),
the left unit map is \(F(\eta_I^{-1}\otimes1)\), followed by
\(F\) of the line unit and then \(\epsilon_A\); the right unit
uses the corresponding right maps. All their inverse maps have
already been specified on the scalar and line coefficients.
For example, the unit algebra is
\(R[v]/(v^2-v)\simeq R\times R\), with evaluation inverse
\((a,b)\mapsto a+(b-a)v\). For
\(A=R[u]/(u^2-tu+n)\), its ordinary product generator with
this unit is carried to \(u-t\), with inverse \(u\mapsto U+t\).
The relation becomes \(U^2+tU+n=0\) by substitution. More
generally, in the even--even comparison the trace-positive
reconstruction generator \(V\) and the integral product generator
\(U\) satisfy \(U=V-t_1t_2\), with inverse
\(V=U+t_1t_2\). These formulas make the unit and extraction
comparisons explicit in the two generator conventions.

There is a bounded assertion even without injectivity of two.
Whenever \(\delta=4\Theta\) and \(\delta'=4\Theta'\), the
section \(4\Theta\Theta'\) is independent of the choices of
quarters. Indeed replacing them by \(\Theta+h,\Theta'+h'\),
where \(4h=4h'=0\), changes it by
\(4h\Theta'+4\Theta h'+4hh'=0\). Local choices therefore glue
to this section. This identity does not supply the trace-half
inverse used above on bases with two-torsion. The manuscript's
request for a construction on arbitrary bases remains unfinished
at this point; we retain that request rather than assign it the
scope of \eqref{kap:eq-odd-product}. Every displayed algebra map
commutes with arbitrary scalar extension. The transported
classification and tagged-groupoid equivalence commute with base
change between bases on which two acts injectively, by the explicit
inverse comparisons of
Theorem~\ref{dpr:thm-parity-classification}.
~~~~

**Scope**

~~~~text
What still holds: The exact four-versus-sixteen algebra map and cokernel are proved, and the already established parity product is transported with full inverse functors and constraints on bases where multiplication by \(2\) is injective. The broader regularity-free categorical request remains undecided. Independence of the quarter-choice section alone is proved on every base.
~~~~

**Attribution**  
No claim to read unlisted primary pages. Check events recorded: independent re-proof; targeted proof check; used and rechecked in this run. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C84-ORIGINAL244
