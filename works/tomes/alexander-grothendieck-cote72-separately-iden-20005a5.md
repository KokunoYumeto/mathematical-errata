# Alexander Grothendieck, cote72; separately identified supplied assessment and retained corrections

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented · 2 unresolved

## T4-IV-SF-C72-SF_FRAME

**Documented** · dependent-line counterexample and exact determinant open

Cote72 physical33 and additional question34

*Version*  
Complete primaryPDF; exact active/cancelled/questioned stages retained

**Reading or claim**

~~~~text
\subsubsection*{The missing frame condition and the later rotation condition}
\label{hrf:sf-frame}

Physical33 of cote72 lists invertible quadratic values
on the lines, orthogonality of nonadjacent lines,
nonvanishing adjacent pairings in every fiber, and
a norm-one initial vector. Physical34 then poses
a more restrictive rotation reconstruction question
\cite{Grothendieck72RotationRecoveryC7}.
The earlier supplied assessment already gives the
rational dependent-line example
\cite{PriorReflectionFrameC7}.

Proposition~\ref{hrf:prop-frame-locus} verifies every
listed local quadratic condition, computes the
nonzero kernel of the sum map, and supplies the
exact determinant open with its adjugate inverse.
Its two rotation matrices are equal. Consequently
the example fails the later noncommutation condition,
as their actual commutator calculation proves.
We use it for the local frame implication on33;
we do not assign it the additional condition on34.
The source's \emph{lisse} word and cancelled elaboration
are retained without silently choosing a definition
in characteristic two; the rational example has
the displayed unit norm and polar values.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The missing frame condition and the later rotation condition}
\label{hrf:sf-frame}

Physical33 of cote72 lists invertible quadratic values
on the lines, orthogonality of nonadjacent lines,
nonvanishing adjacent pairings in every fiber, and
a norm-one initial vector. Physical34 then poses
a more restrictive rotation reconstruction question
\cite{Grothendieck72RotationRecoveryC7}.
The earlier supplied assessment already gives the
rational dependent-line example
\cite{PriorReflectionFrameC7}.

Proposition~\ref{hrf:prop-frame-locus} verifies every
listed local quadratic condition, computes the
nonzero kernel of the sum map, and supplies the
exact determinant open with its adjugate inverse.
Its two rotation matrices are equal. Consequently
the example fails the later noncommutation condition,
as their actual commutator calculation proves.
We use it for the local frame implication on33;
we do not assign it the additional condition on34.
The source's \emph{lisse} word and cancelled elaboration
are retained without silently choosing a definition
in characteristic two; the rational example has
the displayed unit norm and polar values.

\begin{proposition}[The determinant open for an ordered family of lines]
\label{hrf:prop-frame-locus}
Let \(E\) have rank \(n+1\), and let
\(L_0,\ldots,L_n\subset E\) be locally direct lines.
The sum map
\[
 A:\bigoplus_{i=0}^nL_i\longrightarrow E
\]
is an isomorphism exactly where its determinant section
of \(\det(E)\otimes(\bigotimes_iL_i)^\vee\) is invertible.
This defines an open subfunctor of
\((\mathbf P_{\mathrm{lin}}E)^{n+1}\), with its universal
lines. Its inverse maps commute with all changes of frame,
bundle isomorphisms and arbitrary base changes.

For a specified quadratic form, the conditions that
its restrictions to the lines and its adjacent polar
pairings be invertible are open, and the vanishing
of the nonadjacent polar pairings is closed.
The determinant open restricts to that parameter locus.
Those quadratic conditions alone do not force the sum
map to lie in the determinant open, as witnessed by
\[
 \begin{gathered}
 E=\mathbb Q^3,\quad Q=x_1^2+x_2^2+x_3^2,\quad a_0=e_1,\\
 L_0=\mathbb Qe_1,\quad
 L_1=\mathbb Q(e_1+e_2),\quad L_2=\mathbb Qe_2 .
 \end{gathered}
\]
\end{proposition}
~~~~

**Evidence**

~~~~text
\begin{proposition}[The determinant open for an ordered family of lines]
\label{hrf:prop-frame-locus}
Let \(E\) have rank \(n+1\), and let
\(L_0,\ldots,L_n\subset E\) be locally direct lines.
The sum map
\[
 A:\bigoplus_{i=0}^nL_i\longrightarrow E
\]
is an isomorphism exactly where its determinant section
of \(\det(E)\otimes(\bigotimes_iL_i)^\vee\) is invertible.
This defines an open subfunctor of
\((\mathbf P_{\mathrm{lin}}E)^{n+1}\), with its universal
lines. Its inverse maps commute with all changes of frame,
bundle isomorphisms and arbitrary base changes.

For a specified quadratic form, the conditions that
its restrictions to the lines and its adjacent polar
pairings be invertible are open, and the vanishing
of the nonadjacent polar pairings is closed.
The determinant open restricts to that parameter locus.
Those quadratic conditions alone do not force the sum
map to lie in the determinant open, as witnessed by
\[
 \begin{gathered}
 E=\mathbb Q^3,\quad Q=x_1^2+x_2^2+x_3^2,\quad a_0=e_1,\\
 L_0=\mathbb Qe_1,\quad
 L_1=\mathbb Q(e_1+e_2),\quad L_2=\mathbb Qe_2 .
 \end{gathered}
\]
\end{proposition}
~~~~

**Scope**  
What still holds: The frame proposition proves the determinant open, its adjugate inverse and every frame/base-change map. The rational dependent-line example satisfies all the listed local quadratic conditions while the sum map has rank two; its equal quarter-turn products explicitly fail the later additional noncommutation condition.

**Attribution**  
Individual-view clocks were not captured. No full local71 transcript was found. Check events recorded: independent re-proof; targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C72-SF\_FRAME

## T4-IV-SF-C72-SF_ANGLE

**Documented** · exact retained angle correction application

Cote72 upper34 and lower36; exact retained angle correction

*Version*  
Complete primaryPDF; exact active/cancelled/questioned stages retained

**Reading or claim**

~~~~text
\subsubsection*{The existing angle repair and its exact reuse}
\label{hrf:sf-angle}

The upper display on physical34 already gives
the quadratic ratio and the trace translation.
The lower display on36 changes the ratio's
letter and gives incompatible double-angle
expressions. Both full original images and
their complete French transcripts were read.
The correction is already printed and proved
in Propositions~\ref{pr:prop-reflection-ratio}
and~\ref{pr:prop-euclidean-control}; the present
entry supplies their exact coefficient
substitution and creates no duplicate theorem
or new discovery claim.

We preserve the earlier angle correction's
credit to Claude Opus~5.5 (Anthropic), effort
max, as recorded with the retained proof.
The separate supplied assessment has its own
unspecified historical author/model/mode
\cite{PriorAngleConventionC7}. Those are
separate provenance records.
The human convention was freshly read in
Definition3.1 and the following reflection
and rescaling discussion of
\cite{DGKLMReflectionConventionC7}.
Its Cartan product is related to the current
ratio by the explicit covectors
\(\alpha_i=B(a_i,-)/c_i\).
This bounded definition/convention reading
supplies no whole human proof of the new
frame, image-reconstruction or extension
theorems. The present full proof expansions
are by GPT-6 Astra (OpenAI), ChatGPT Pro mode.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The existing angle repair and its exact reuse}
\label{hrf:sf-angle}

The upper display on physical34 already gives
the quadratic ratio and the trace translation.
The lower display on36 changes the ratio's
letter and gives incompatible double-angle
expressions. Both full original images and
their complete French transcripts were read.
The correction is already printed and proved
in Propositions~\ref{pr:prop-reflection-ratio}
and~\ref{pr:prop-euclidean-control}; the present
entry supplies their exact coefficient
substitution and creates no duplicate theorem
or new discovery claim.

We preserve the earlier angle correction's
credit to Claude Opus~5.5 (Anthropic), effort
max, as recorded with the retained proof.
The separate supplied assessment has its own
unspecified historical author/model/mode
\cite{PriorAngleConventionC7}. Those are
separate provenance records.
The human convention was freshly read in
Definition3.1 and the following reflection
and rescaling discussion of
\cite{DGKLMReflectionConventionC7}.
Its Cartan product is related to the current
ratio by the explicit covectors
\(\alpha_i=B(a_i,-)/c_i\).
This bounded definition/convention reading
supplies no whole human proof of the new
frame, image-reconstruction or extension
theorems. The present full proof expansions
are by GPT-6 Astra (OpenAI), ChatGPT Pro mode.

\subsection{The exact retained angle and trace application}
\label{hrf:case-angle-application}

Proposition~\ref{pr:prop-reflection-ratio} already
proves the all-ring reflection matrices and trace,
with both parameter inverses and basis changes.
For the present successive-line convention the
substitution is exactly
\[
 a=c_i,\quad b=c_{i+1},\quad c=-c_{i+1},
 \qquad \frac{c^2}{ab}=\frac{c_{i+1}}{c_i}=\beta_i.
\]
It gives \(\alpha_i=\beta_i-2\), with inverse
\(\beta_i=\alpha_i+2\). The same two polynomial
translations commute with every scalar extension.
Their Euclidean realization, including both
ordered products and parallel normals, is
Proposition~\ref{pr:prop-euclidean-control}.
Thus
\[
 \beta_i=4\cos^2\theta_i,\qquad
 \alpha_i=2\cos(2\theta_i).
\]
At \(\theta_i=0\) these give \((\beta_i,\alpha_i)=(4,2)\);
at \(\theta_i=\pi/3\) they give \((1,-1)\).
The latter control gives, for the literal lower
display of physical36,
\[
 \alpha_{\mathrm{raw}}=1,\qquad
 \alpha_{\mathrm{raw}}+2=3,\qquad
 4\cos(2\theta_i)=-2 .
\]
The exact parameter comparison is
\[
 \beta=\alpha_{\mathrm{raw}},\qquad
 \alpha=\alpha_{\mathrm{raw}}-2,\qquad
 \alpha_{\mathrm{raw}}=\beta=\alpha+2 .
\]
We retain the earlier correction's credit to
Claude Opus~5.5 (Anthropic), effort max, and the
existing complete proof. This application creates
no duplicate theorem or fresh whole-proof claim.
The human reflection convention in
\cite[Definition3.1 and equation3.3]{DGKLMReflectionConventionC7}
uses the same quadratic ratio: with
\(\alpha_i=B(a_i,-)/c_i\) and \(v_i=a_i\),
\[
 \alpha_i(v_{i+1})\alpha_{i+1}(v_i)
 =\frac{B(a_i,a_{i+1})^2}{c_ic_{i+1}}=\beta_i.
\]
The maps identify the two displayed reflection
operators exactly.
~~~~

**Evidence**

~~~~text
\subsection{The exact retained angle and trace application}
\label{hrf:case-angle-application}

Proposition~\ref{pr:prop-reflection-ratio} already
proves the all-ring reflection matrices and trace,
with both parameter inverses and basis changes.
For the present successive-line convention the
substitution is exactly
\[
 a=c_i,\quad b=c_{i+1},\quad c=-c_{i+1},
 \qquad \frac{c^2}{ab}=\frac{c_{i+1}}{c_i}=\beta_i.
\]
It gives \(\alpha_i=\beta_i-2\), with inverse
\(\beta_i=\alpha_i+2\). The same two polynomial
translations commute with every scalar extension.
Their Euclidean realization, including both
ordered products and parallel normals, is
Proposition~\ref{pr:prop-euclidean-control}.
Thus
\[
 \beta_i=4\cos^2\theta_i,\qquad
 \alpha_i=2\cos(2\theta_i).
\]
At \(\theta_i=0\) these give \((\beta_i,\alpha_i)=(4,2)\);
at \(\theta_i=\pi/3\) they give \((1,-1)\).
The latter control gives, for the literal lower
display of physical36,
\[
 \alpha_{\mathrm{raw}}=1,\qquad
 \alpha_{\mathrm{raw}}+2=3,\qquad
 4\cos(2\theta_i)=-2 .
\]
The exact parameter comparison is
\[
 \beta=\alpha_{\mathrm{raw}},\qquad
 \alpha=\alpha_{\mathrm{raw}}-2,\qquad
 \alpha_{\mathrm{raw}}=\beta=\alpha+2 .
\]
We retain the earlier correction's credit to
Claude Opus~5.5 (Anthropic), effort max, and the
existing complete proof. This application creates
no duplicate theorem or fresh whole-proof claim.
The human reflection convention in
\cite[Definition3.1 and equation3.3]{DGKLMReflectionConventionC7}
uses the same quadratic ratio: with
\(\alpha_i=B(a_i,-)/c_i\) and \(v_i=a_i\),
\[
 \alpha_i(v_{i+1})\alpha_{i+1}(v_i)
 =\frac{B(a_i,a_{i+1})^2}{c_ic_{i+1}}=\beta_i.
\]
The maps identify the two displayed reflection
operators exactly.
~~~~

**Scope**

~~~~text
What still holds: The lower source angle chain is false as stated and is repaired by the exact retained reflection-ratio and Euclidean propositions. The present application gives \(\beta=c_{i+1}/c_i\), \(\alpha=\beta-2\), their inverse translation and the explicit angle witnesses. It adds no formal or duplicate source-unexposed whole-proof event; the earlier Claude Opus5.5 effort-max correction credit is retained.
~~~~

**Attribution**  
Individual-view clocks were not captured. No full local71 transcript was found. Check events recorded: targeted proof check; computation or formal certificate; used and rechecked in this run. The record names 4 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C72-SF\_ANGLE

## T4-IV-SF-C72-SF_EXTENSION

**Unresolved** · fully represented extension fiber; broader question retained open

Cote72 physical32,34--36; source questions preserved

*Version*  
Complete primaryPDF; exact active/cancelled/questioned stages retained

**Reading or claim**

~~~~text
\subsubsection*{The full extension fiber and the open projective question}
\label{hrf:sf-extension}

Physical32 announces recovery of the reflections
from the orientation-preserving data.
Physical34 marks the proposed restriction
bijection with question signs and adds conditions
on fixed projective subbundles; physical35
retains a further question about an invariant
smooth quadric. We retain those qualifications.

Theorem~\ref{hrf:thm-extension-fiber} proves the
isomorphism with the specified semidirect product.
For each fixed rotation pair the three polynomial
equations in the middle involution represent
the entire extension fiber. Extraction of that
middle involution and the three printed product
formulas are inverse on every base. Their
conjugation arrows, simultaneous centralizer
and descent equations are also proved.
These results supply the exact compatible
extension datum. They do not prove that the
broader projective conditions on34--35 give
a point or a unique point of that fiber.
That source question remains undecided here,
while both printed theorems retain their
complete proved scopes.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The full extension fiber and the open projective question}
\label{hrf:sf-extension}

Physical32 announces recovery of the reflections
from the orientation-preserving data.
Physical34 marks the proposed restriction
bijection with question signs and adds conditions
on fixed projective subbundles; physical35
retains a further question about an invariant
smooth quadric. We retain those qualifications.

Theorem~\ref{hrf:thm-extension-fiber} proves the
isomorphism with the specified semidirect product.
For each fixed rotation pair the three polynomial
equations in the middle involution represent
the entire extension fiber. Extraction of that
middle involution and the three printed product
formulas are inverse on every base. Their
conjugation arrows, simultaneous centralizer
and descent equations are also proved.
These results supply the exact compatible
extension datum. They do not prove that the
broader projective conditions on34--35 give
a point or a unique point of that fiber.
That source question remains undecided here,
while both printed theorems retain their
complete proved scopes.

\begin{theorem}[Image reconstruction over arbitrary rings]
\label{hrf:thm-image-reconstruction}
Let \(n\geq2\), \(E=\bigoplus_{i=0}^nRa_i\), and
let \(Q\) have polar form \(B\) and coefficients
\[
 \begin{gathered}
 Q(a_i)=c_i\in R^\times,\qquad
 B(a_i,a_{i+1})=-c_{i+1},\\
 c_{i+1}=\beta_i c_i,\qquad
 \beta_i\in R^\times,\qquad 4-\beta_i\in R^\times ,
 \end{gathered}
\]
with all nonadjacent polar pairings zero.
Define
\[
 s_i=1-a_iB(a_i,-)/c_i,\qquad
 \rho_i=s_i s_{i+1},\qquad W_i=Ra_i\oplus Ra_{i+1}.
\]
The \(s_i\) are involutive isometries, and distant
pairs commute. The rotation data recover
\[
 \operatorname{im}(\rho_i-1)=W_i,\qquad
 \ker(\rho_i-1)=W_i^\perp,\qquad
 W_{i-1}\cap W_i=Ra_i\quad(1\leq i<n).
\]
The associated reflection of each recovered interior
line is \(s_i\), and the endpoints are recovered by
\[
 s_0=\rho_0s_1,\qquad s_n=s_{n-1}\rho_{n-1}.
\]
These recoveries are independent of line generators,
are natural under isometries carrying the ordered
rotation data, and commute with arbitrary scalar
extensions. In particular the rotation assignment
has this explicit inverse on its image.
\end{theorem}

\begin{theorem}[The represented fiber of restriction to the even group]
\label{hrf:thm-extension-fiber}
Put
\[
 \begin{gathered}
 G_2=\langle s_0,s_1,s_2\mid
 s_0^2=s_1^2=s_2^2=(s_0s_2)^2=1\rangle,\\
 H=\langle r_0,r_1\mid(r_0r_1)^2=1\rangle .
 \end{gathered}
\]
The map \(\iota(r_i)=r_i^{-1}\) is an involutive
automorphism of \(H\), and
\[
 G_2\simeq H\rtimes_\iota C_2 .
\]
The maps are \(r_0=s_0s_1,\ r_1=s_1s_2,\ t=s_1\),
with inverse \(s_0=r_0t,\ s_1=t,\ s_2=tr_1\).
The subgroup \(H\) is the even subgroup of \(G_2\).

For a group object \(K\) and specified
\(R_0,R_1\in K\) with \((R_0R_1)^2=1\), define
\[
 J(R_0,R_1)=
 \{T\in K:T^2=1,\quad
       TR_0T=R_0^{-1},\quad TR_1T=R_1^{-1}\}.
\]
This is the exact functor of extensions of the
specified \(H\)-representation. Its inverse
correspondences are
\[
 T\longmapsto(R_0T,T,TR_1),\qquad
 (S_0,S_1,S_2)\longmapsto S_1 .
\]
For \(K=\operatorname{GL}(E)\), it is the closed
subscheme of \(\operatorname{End}(E)\) defined by
these equations. The condition \(T^2=1\) provides
the inverse matrix. The correspondences include
conjugation arrows, the centralizer action for fixed
\(R_0,R_1\), fppf descent and arbitrary base change.
\end{theorem}
~~~~

**Evidence**

~~~~text
\begin{theorem}[Image reconstruction over arbitrary rings]
\label{hrf:thm-image-reconstruction}
Let \(n\geq2\), \(E=\bigoplus_{i=0}^nRa_i\), and
let \(Q\) have polar form \(B\) and coefficients
\[
 \begin{gathered}
 Q(a_i)=c_i\in R^\times,\qquad
 B(a_i,a_{i+1})=-c_{i+1},\\
 c_{i+1}=\beta_i c_i,\qquad
 \beta_i\in R^\times,\qquad 4-\beta_i\in R^\times ,
 \end{gathered}
\]
with all nonadjacent polar pairings zero.
Define
\[
 s_i=1-a_iB(a_i,-)/c_i,\qquad
 \rho_i=s_i s_{i+1},\qquad W_i=Ra_i\oplus Ra_{i+1}.
\]
The \(s_i\) are involutive isometries, and distant
pairs commute. The rotation data recover
\[
 \operatorname{im}(\rho_i-1)=W_i,\qquad
 \ker(\rho_i-1)=W_i^\perp,\qquad
 W_{i-1}\cap W_i=Ra_i\quad(1\leq i<n).
\]
The associated reflection of each recovered interior
line is \(s_i\), and the endpoints are recovered by
\[
 s_0=\rho_0s_1,\qquad s_n=s_{n-1}\rho_{n-1}.
\]
These recoveries are independent of line generators,
are natural under isometries carrying the ordered
rotation data, and commute with arbitrary scalar
extensions. In particular the rotation assignment
has this explicit inverse on its image.
\end{theorem}

\begin{theorem}[The represented fiber of restriction to the even group]
\label{hrf:thm-extension-fiber}
Put
\[
 \begin{gathered}
 G_2=\langle s_0,s_1,s_2\mid
 s_0^2=s_1^2=s_2^2=(s_0s_2)^2=1\rangle,\\
 H=\langle r_0,r_1\mid(r_0r_1)^2=1\rangle .
 \end{gathered}
\]
The map \(\iota(r_i)=r_i^{-1}\) is an involutive
automorphism of \(H\), and
\[
 G_2\simeq H\rtimes_\iota C_2 .
\]
The maps are \(r_0=s_0s_1,\ r_1=s_1s_2,\ t=s_1\),
with inverse \(s_0=r_0t,\ s_1=t,\ s_2=tr_1\).
The subgroup \(H\) is the even subgroup of \(G_2\).

For a group object \(K\) and specified
\(R_0,R_1\in K\) with \((R_0R_1)^2=1\), define
\[
 J(R_0,R_1)=
 \{T\in K:T^2=1,\quad
       TR_0T=R_0^{-1},\quad TR_1T=R_1^{-1}\}.
\]
This is the exact functor of extensions of the
specified \(H\)-representation. Its inverse
correspondences are
\[
 T\longmapsto(R_0T,T,TR_1),\qquad
 (S_0,S_1,S_2)\longmapsto S_1 .
\]
For \(K=\operatorname{GL}(E)\), it is the closed
subscheme of \(\operatorname{End}(E)\) defined by
these equations. The condition \(T^2=1\) provides
the inverse matrix. The correspondences include
conjugation arrows, the centralizer action for fixed
\(R_0,R_1\), fppf descent and arbitrary base change.
\end{theorem}
~~~~

**Scope**  
What still holds: The image-reconstruction and represented-extension-fiber theorems are fully proved with exact inverse maps, arrows, arbitrary base changes and rational radical controls. The broader projective restriction-bijection existence/uniqueness question on72/34--35 remains undecided. The canonical original retains that open disposition; neither theorem asserts automatic existence or a singleton fiber for the wider conditions.

**Attribution**  
Individual-view clocks were not captured. No full local71 transcript was found. Check events recorded: independent re-proof; targeted proof check; computation or formal certificate. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C72-SF\_EXTENSION

## T4-IV-SF-C72-SF_ROTATION

**Unresolved** · image reconstruction and exact radical repair

Cote72 physical32,34--36; source questions preserved

*Version*  
Complete primaryPDF; exact active/cancelled/questioned stages retained

**Reading or claim**

~~~~text
\subsubsection*{Images, double perpendiculars and the ambient radical}
\label{hrf:sf-rotation}

Physical36 reconstructs the middle reflection from
two rotations and writes a double-perpendicular
comparison. It displays the adjacent and three-line
unit conditions and explicitly indicates the
resulting exclusion of characteristic two.
The earlier assessment already identifies the
rank-four counterexample with adjacent parameters
\((1,1,8/3)\) \cite{PriorRotationRecoveryC7}.

Theorem~\ref{hrf:thm-image-reconstruction} gives the
actual inverse of the rotation difference on each
image plane. Its determinant is \(4-\beta_i\);
the split image and kernel maps then prove every
base change, including nonreduced ones.
Consecutive image planes recover the common line
by their basis-coordinate maps.
The alternate projector yields the exact equality
\[
 W^{\perp\perp}=W\oplus\operatorname{rad}(B)
\]
for a perfect restricted plane in the displayed
orthogonal decomposition. The rational example
has all the stated consecutive minors nonzero,
but radical \(\mathbb Q(2,4,6,3)\).
The two double perpendiculars intersect in
\(\mathbb Qa_1+\mathbb Q(2,4,6,3)\); their image
planes intersect in \(\mathbb Qa_1\).
The printed maps and inverse coordinates give
their exact relationship.

The present exact-rational program independently
verifies this finite control, its ranks, minors
and rotation images. Its program and LaTeX output
are retained with actual execution metadata.
The inherited \texttt{check72.py} and its output
were not opened or executed. The general
reconstruction theorem has its separate written
proof and separate derivation.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{Images, double perpendiculars and the ambient radical}
\label{hrf:sf-rotation}

Physical36 reconstructs the middle reflection from
two rotations and writes a double-perpendicular
comparison. It displays the adjacent and three-line
unit conditions and explicitly indicates the
resulting exclusion of characteristic two.
The earlier assessment already identifies the
rank-four counterexample with adjacent parameters
\((1,1,8/3)\) \cite{PriorRotationRecoveryC7}.

Theorem~\ref{hrf:thm-image-reconstruction} gives the
actual inverse of the rotation difference on each
image plane. Its determinant is \(4-\beta_i\);
the split image and kernel maps then prove every
base change, including nonreduced ones.
Consecutive image planes recover the common line
by their basis-coordinate maps.
The alternate projector yields the exact equality
\[
 W^{\perp\perp}=W\oplus\operatorname{rad}(B)
\]
for a perfect restricted plane in the displayed
orthogonal decomposition. The rational example
has all the stated consecutive minors nonzero,
but radical \(\mathbb Q(2,4,6,3)\).
The two double perpendiculars intersect in
\(\mathbb Qa_1+\mathbb Q(2,4,6,3)\); their image
planes intersect in \(\mathbb Qa_1\).
The printed maps and inverse coordinates give
their exact relationship.

The present exact-rational program independently
verifies this finite control, its ranks, minors
and rotation images. Its program and LaTeX output
are retained with actual execution metadata.
The inherited \texttt{check72.py} and its output
were not opened or executed. The general
reconstruction theorem has its separate written
proof and separate derivation.

\begin{theorem}[Image reconstruction over arbitrary rings]
\label{hrf:thm-image-reconstruction}
Let \(n\geq2\), \(E=\bigoplus_{i=0}^nRa_i\), and
let \(Q\) have polar form \(B\) and coefficients
\[
 \begin{gathered}
 Q(a_i)=c_i\in R^\times,\qquad
 B(a_i,a_{i+1})=-c_{i+1},\\
 c_{i+1}=\beta_i c_i,\qquad
 \beta_i\in R^\times,\qquad 4-\beta_i\in R^\times ,
 \end{gathered}
\]
with all nonadjacent polar pairings zero.
Define
\[
 s_i=1-a_iB(a_i,-)/c_i,\qquad
 \rho_i=s_i s_{i+1},\qquad W_i=Ra_i\oplus Ra_{i+1}.
\]
The \(s_i\) are involutive isometries, and distant
pairs commute. The rotation data recover
\[
 \operatorname{im}(\rho_i-1)=W_i,\qquad
 \ker(\rho_i-1)=W_i^\perp,\qquad
 W_{i-1}\cap W_i=Ra_i\quad(1\leq i<n).
\]
The associated reflection of each recovered interior
line is \(s_i\), and the endpoints are recovered by
\[
 s_0=\rho_0s_1,\qquad s_n=s_{n-1}\rho_{n-1}.
\]
These recoveries are independent of line generators,
are natural under isometries carrying the ordered
rotation data, and commute with arbitrary scalar
extensions. In particular the rotation assignment
has this explicit inverse on its image.
\end{theorem}

\begin{theorem}[The represented fiber of restriction to the even group]
\label{hrf:thm-extension-fiber}
Put
\[
 \begin{gathered}
 G_2=\langle s_0,s_1,s_2\mid
 s_0^2=s_1^2=s_2^2=(s_0s_2)^2=1\rangle,\\
 H=\langle r_0,r_1\mid(r_0r_1)^2=1\rangle .
 \end{gathered}
\]
The map \(\iota(r_i)=r_i^{-1}\) is an involutive
automorphism of \(H\), and
\[
 G_2\simeq H\rtimes_\iota C_2 .
\]
The maps are \(r_0=s_0s_1,\ r_1=s_1s_2,\ t=s_1\),
with inverse \(s_0=r_0t,\ s_1=t,\ s_2=tr_1\).
The subgroup \(H\) is the even subgroup of \(G_2\).

For a group object \(K\) and specified
\(R_0,R_1\in K\) with \((R_0R_1)^2=1\), define
\[
 J(R_0,R_1)=
 \{T\in K:T^2=1,\quad
       TR_0T=R_0^{-1},\quad TR_1T=R_1^{-1}\}.
\]
This is the exact functor of extensions of the
specified \(H\)-representation. Its inverse
correspondences are
\[
 T\longmapsto(R_0T,T,TR_1),\qquad
 (S_0,S_1,S_2)\longmapsto S_1 .
\]
For \(K=\operatorname{GL}(E)\), it is the closed
subscheme of \(\operatorname{End}(E)\) defined by
these equations. The condition \(T^2=1\) provides
the inverse matrix. The correspondences include
conjugation arrows, the centralizer action for fixed
\(R_0,R_1\), fppf descent and arbitrary base change.
\end{theorem}
~~~~

**Evidence**

~~~~text
\begin{theorem}[Image reconstruction over arbitrary rings]
\label{hrf:thm-image-reconstruction}
Let \(n\geq2\), \(E=\bigoplus_{i=0}^nRa_i\), and
let \(Q\) have polar form \(B\) and coefficients
\[
 \begin{gathered}
 Q(a_i)=c_i\in R^\times,\qquad
 B(a_i,a_{i+1})=-c_{i+1},\\
 c_{i+1}=\beta_i c_i,\qquad
 \beta_i\in R^\times,\qquad 4-\beta_i\in R^\times ,
 \end{gathered}
\]
with all nonadjacent polar pairings zero.
Define
\[
 s_i=1-a_iB(a_i,-)/c_i,\qquad
 \rho_i=s_i s_{i+1},\qquad W_i=Ra_i\oplus Ra_{i+1}.
\]
The \(s_i\) are involutive isometries, and distant
pairs commute. The rotation data recover
\[
 \operatorname{im}(\rho_i-1)=W_i,\qquad
 \ker(\rho_i-1)=W_i^\perp,\qquad
 W_{i-1}\cap W_i=Ra_i\quad(1\leq i<n).
\]
The associated reflection of each recovered interior
line is \(s_i\), and the endpoints are recovered by
\[
 s_0=\rho_0s_1,\qquad s_n=s_{n-1}\rho_{n-1}.
\]
These recoveries are independent of line generators,
are natural under isometries carrying the ordered
rotation data, and commute with arbitrary scalar
extensions. In particular the rotation assignment
has this explicit inverse on its image.
\end{theorem}

\begin{theorem}[The represented fiber of restriction to the even group]
\label{hrf:thm-extension-fiber}
Put
\[
 \begin{gathered}
 G_2=\langle s_0,s_1,s_2\mid
 s_0^2=s_1^2=s_2^2=(s_0s_2)^2=1\rangle,\\
 H=\langle r_0,r_1\mid(r_0r_1)^2=1\rangle .
 \end{gathered}
\]
The map \(\iota(r_i)=r_i^{-1}\) is an involutive
automorphism of \(H\), and
\[
 G_2\simeq H\rtimes_\iota C_2 .
\]
The maps are \(r_0=s_0s_1,\ r_1=s_1s_2,\ t=s_1\),
with inverse \(s_0=r_0t,\ s_1=t,\ s_2=tr_1\).
The subgroup \(H\) is the even subgroup of \(G_2\).

For a group object \(K\) and specified
\(R_0,R_1\in K\) with \((R_0R_1)^2=1\), define
\[
 J(R_0,R_1)=
 \{T\in K:T^2=1,\quad
       TR_0T=R_0^{-1},\quad TR_1T=R_1^{-1}\}.
\]
This is the exact functor of extensions of the
specified \(H\)-representation. Its inverse
correspondences are
\[
 T\longmapsto(R_0T,T,TR_1),\qquad
 (S_0,S_1,S_2)\longmapsto S_1 .
\]
For \(K=\operatorname{GL}(E)\), it is the closed
subscheme of \(\operatorname{End}(E)\) defined by
these equations. The condition \(T^2=1\) provides
the inverse matrix. The correspondences include
conjugation arrows, the centralizer action for fixed
\(R_0,R_1\), fppf descent and arbitrary base change.
\end{theorem}
~~~~

**Scope**  
What still holds: The image-reconstruction and represented-extension-fiber theorems are fully proved with exact inverse maps, arrows, arbitrary base changes and rational radical controls. The broader projective restriction-bijection existence/uniqueness question on72/34--35 remains undecided. The canonical original retains that open disposition; neither theorem asserts automatic existence or a singleton fiber for the wider conditions.

**Attribution**  
Individual-view clocks were not captured. No full local71 transcript was found. Check events recorded: independent re-proof; targeted proof check; computation or formal certificate. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C72-SF\_ROTATION
