# Alexander Grothendieck, Montpellier manuscript cote 72

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

6 documented · 1 unresolved

## T4-IV-SF-C8-ORIGINAL311

**Documented** · manuscript correction or bounded source clarification

cote72 physical101--102, folios100--101

*Version*  
Original archive PDF; cancelled and uncertain stages retained

**Reading or claim**

~~~~text
The literal moved-prefix equality \(\tau_iN_i=N_{i-1}\oplus Ra_i\) omits \(a_{i-1}\), and the displayed scaled commutator omits the three \((1-r)\) terms.
~~~~

**Correction or proposal**

~~~~text
\section{The moved prefix and the scaled commutator in the manuscript}
\label{sec:source-flag-motion}
On cote 72, physical pages 101--102 (manuscript folios 100--101),
the moved-prefix calculation omits the original \(a_{i-1}\) term.
The graph in \eqref{eq:moved-prefix-identities} gives its exact replacement.
Its abstract isomorphism with a vertical line does not identify their
inclusions in the two-dimensional quotient: the two lines have zero
intersection. In the scaled commutator, \eqref{eq:full-scaled-commutator}
retains the three \((1-r)\) terms. The coefficient argument proves the
stated projective noncommutation for \(0\leq i<n\) without an additional
reverse-pairing unit. The source's conclusion survives these repairs.
Overwritten endpoints and cancellations are retained as reading uncertainties.
\cite[physical pp.~101--102]{GrothCote72}
The earlier dossier records these bounded corrections
\cite{PriorFlagMotionC7}.
~~~~

**Evidence**

~~~~text
We use Theorem~\ref{thm:split-pinning-equivalence} at its stated scope. Let \(R\) be a commutative ring, \(E\) an \(R\)-module, and let
\[
a_{-1}=s_0,a_0,\ldots,a_n
\]
be the given basis of a free direct summand of \(E\). Write
\(A_i=a_i\varphi_i\), \(\tau_i=I+A_i\).
The covectors satisfy the stated distant vanishings,
\(\varphi_i(a_j)=0\) for \(|i-j|\ge2\), and
\(\varphi_i(s_0)=0\) for \(i\ge1\). Put
\(d_i=\varphi_i(a_{i-1})\); these elements are units by the imported
strong-pinning equivalence. The \(\tau_i\) are the given automorphisms.
Define
\[
N_{-1}=0,\qquad
N_i=\sum_{j=-1}^{i-1}Ra_j\quad(0\le i\le n+1).
\]
Then, for every \(0\le i\le n\),
\begin{equation}\label{eq:moved-prefix-identities}
 \tau_iN_i=N_{i-1}\oplus R(a_{i-1}+d_i a_i),\qquad
 \tau_iN_i\cap N_i=N_{i-1},\qquad
 \ker(A_i|_{N_i})=N_{i-1}.
\end{equation}
Moreover \(\ker A_i=\ker\varphi_i\) and
\(\operatorname{im}A_i=Ra_i\).
For \(0\le i<n\) and every nonzero coefficient test ring, no unit
\(r\) satisfies \(\tau_i\tau_{i+1}=r\tau_{i+1}\tau_i\).
For arbitrary indices the full difference is
\[
(1-r)I+(1-r)a_i\varphi_i+(1-r)a_j\varphi_j+
\varphi_i(a_j)a_i\varphi_j-r\varphi_j(a_i)a_j\varphi_i.
\]
~~~~

**Scope**

~~~~text
What still holds: The omitted graph vector and scaled-commutator terms are repaired. Split coordinates distinguish the actual graph line from the vertical line, and the complete evaluation proves adjacent projective noncommutation over every nonzero test ring for \(0\le i<n\). This is bounded reuse of thm:split-pinning-equivalence, not a second classification theorem.
~~~~

**Attribution**  
Check events recorded: targeted proof check; computation or formal certificate; refuted, with the refined statement's id. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C8-ORIGINAL311

## T4-IV-SF-C8-ORIGINAL314

**Documented** · manuscript correction or bounded source clarification

cote72 physical108--111, folios107--110

*Version*  
Original archive PDF; cancelled and uncertain stages retained

**Reading or claim**

~~~~text
The normalized-tail recurrence omits \(\beta_0\), claiming the Whitney invariant of \(q_{\rm lower}\) where that of \(\beta_0q_{\rm lower}\) is required.
~~~~

**Correction or proposal**

~~~~text
\section{The scale in the lower quadratic form}
\label{sec:source-whitney-scale}
The projection on cote 72, physical page 108, includes an inserted
nondegeneracy condition on the tail. The recurrence on physical pages
109--110, and its first ternary specialization on page 111, omit the
common \(\beta_0\) after normalizing the tail. The explicit map
\(e_i\mapsto a_{i+1}\) in Theorem~\ref{thm:scaled-whitney-recursion}
gives \(q|_{\mathrm{tail}}=\beta_0q_{\mathrm{lower}}\).
For \((\beta_0,\beta_1)=(-1,1)\), the actual invariant is
\(1+\epsilon^2\), whereas the unscaled recurrence gives one; the
nonvanishing and both coordinate comparisons are proved above.
The binary factor \(\beta(4-\beta)\) on page 109 is correct. The later
ternary calculation on page 111 also supplies the correct scale and
is credited in Theorem~\ref{thm:ternary-orthogonal-basis}. It is the same
scale correction, not an additional error.\cite[physical pp.~108--111]{GrothCote72}
The earlier dossier identifies the missing scale and its real witness
\cite{PriorWhitneyScaleC7}.
~~~~

**Evidence**

~~~~text
\section{The fully scaled Whitney recursion}
\label{sec:scaled-whitney-recursion}

Let \(R\) be a commutative ring in which \(2\) is invertible.
Fix units \(\beta_0,\ldots,\beta_{n-1}\), put
\(q_0=1\), \(q_i=\beta_0\cdots\beta_{i-1}\), and on the free module
with basis \(a_0,\ldots,a_n\) put
\begin{equation}\label{eq:whitney-weighted-form}
q\!\left(\sum_{i=0}^n x_i a_i\right)
 =\sum_{i=0}^nq_i x_i^2-\sum_{i=0}^{n-1}q_{i+1}x_i x_{i+1}.
\end{equation}
Use the tail continuants
\[
D_{n+1}=1,\quad D_n=2,\quad
D_i=2D_{i+1}-\beta_iD_{i+2}\quad(0\le i<n),
\]
and suppose these named \(D_i\) are units. These are precisely the
localizations used in the displayed inverse maps below.

\begin{theorem}\label{thm:scaled-whitney-recursion}
Define \(f_n=a_n\), and recursively
\begin{equation}\label{eq:whitney-orthogonal-basis}
 f_i=a_i+h_if_{i+1},\qquad h_i=D_{i+2}/D_{i+1}\quad(i<n).
\end{equation}
These vectors are an orthogonal basis and
\[
q(f_i)=d_i=\frac{q_iD_i}{2D_{i+1}}\quad(0\le i\le n).
\]
Its complete coordinate inverse is \(a_i=f_i-h_if_{i+1}\) for \(i<n\),
and \(a_n=f_n\).

For \(n\ge1\), let \(q_{\mathrm{lower}}\) be the same normalized
weighted form with parameters \(\beta_1,\ldots,\beta_{n-1}\), on a
basis \(e_0,\ldots,e_{n-1}\). The map \(J(e_i)=a_{i+1}\) gives
\(qJ=\beta_0q_{\mathrm{lower}}\), and the exact orthogonal splitting is
\begin{equation}\label{eq:fully-scaled-whitney}
(E,q)\simeq
\left(R,\left\langle\frac{D_0}{2D_1}\right\rangle\right)
\perp(E_{\mathrm{lower}},\beta_0q_{\mathrm{lower}}).
\end{equation}
For a field of characteristic different from2, Milnor's Whitney
invariant therefore satisfies
\[
 w(q)=\prod_{i=0}^n(1+\{d_i\})
 =\left(1+\left\{\frac{D_0}{2D_1}\right\}\right)
       w(\beta_0q_{\mathrm{lower}}).
\]
The same formulas hold after applying the named Bass--Tate symbol
homomorphism to mod-two Galois cohomology. The scale \(\beta_0\) in
the lower form is part of the exact displayed comparison.
\end{theorem}
~~~~

**Scope**

~~~~text
What still holds: The exact diagonal basis and both coordinate inverses retain the lower factor \(\beta_0\). For \(\beta=(-1,1)\), the actual invariant \(1+\epsilon^2\) differs from the unscaled recurrence one. The later correct ternary source computation is retained and credited; this is one scale finding.
~~~~

**Attribution**  
Check events recorded: independent re-proof; targeted proof check; computation or formal certificate; refuted, with the refined statement's id. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C8-ORIGINAL314

## T4-IV-SF-C8-ORIGINAL315

**Documented** · manuscript correction or bounded source clarification

cote72 physical110, folio109

*Version*  
Original archive PDF; cancelled and uncertain stages retained

**Reading or claim**

~~~~text
The top-class vanishing \(w_{n+1}(f_V)=0\) in the source margin.
~~~~

**Correction or proposal**

~~~~text
\section{The marginal top-class observation}
\label{sec:source-unit-vector-top-class}
The margin of cote 72, physical page 110, states the vanishing of the
top class. Theorem~\ref{thm:unit-vector-top-class} proves it from the
actual unit vector, using inverse orthogonal projections and the
Whitney formula. This conclusion survives the separate repair of the
lower-rank recurrence.\cite[physical p.~110]{GrothCote72}
~~~~

**Evidence**

~~~~text
\section{Unit vectors, orthogonal coordinates and ternary classes}
\label{sec:unit-vectors-ternary-classes}

We work over schemes on which \(2\) is invertible. For a quadratic
bundle \(q:E\longrightarrow\mathcal O_S\), we use
\[
 B_q(x,y)=q(x+y)-q(x)-q(y),\qquad b_q(x,y)=B_q(x,y)/2.
\]
The two conventions are related by actual inverse operations:
\(q(x)=b_q(x,x)\), and a symmetric bilinear form \(b\) gives
\(q_b(x)=b(x,x)\), whose polar form is \(2b\).
Indeed, \(B_q(x,x)=q(2x)-2q(x)=2q(x)\), and expansion of
\(b(x+y,x+y)\) proves the other composite. Nondegeneracy refers
to the isomorphism \(E\longrightarrow E^\vee\) defined by \(B_q\);
multiplication by the unit \(2\) identifies this condition with
the corresponding condition for \(b_q\).

We use the established étale Stiefel--Whitney classes of
quadratic bundles, with coefficients in the constant sheaf
\(\mathbf F_2\). The precise properties used below are base-change
functoriality, the Whitney identity
\(w(q\perp q')=w(q)w(q')\), the rank bound
\(w_i(q)=0\) for \(i>\operatorname{rank}E\), and the quadratic-line
identity \(w(\langle u\rangle)=1+\{u\}\).
Here \(\{u\}\) is the Kummer class of the torsor \(z^2=u\).
Laborde's construction and these properties are given in
\cite[sections II--III, pp.~49--50]{Laborde1976EtaleC7}.
The source's étale construction is stated in section III by
transporting the preceding construction; we use the established
class properties at precisely that scope. We do not present this
citation as a new proof of the underlying étale cohomology theorem.
For fields, the diagonal product and its invariance are also
given by Milnor's complete elementary argument
\cite[section 3, Lemma 3.1]{Milnor1970Quadratic}.

Our quadratic-line convention agrees with the Kummer torsor:
an isometry from \(\langle1\rangle\) to \(\langle u\rangle\)
has multiplier \(c\) with \(uc^2=1\). The maps
\(c\mapsto uc\) and \(z\mapsto z/u\) identify its torsor with
\(z^2=u\), commute with the sign action, and have both composites
equal to the identity. In particular \(\{1\}=0\).
The Kummer boundary is additive on units: choosing local roots
of \(u,v\), their products are roots of \(uv\), and their
transition signs multiply. Thus \(\{uv\}=\{u\}+\{v\}\).

\begin{theorem}[A unit vector and the top class]
\label{thm:unit-vector-top-class}
Let \(E\) have rank \(r\geq2\), let \(q\) be nondegenerate, and
let \(e\in\Gamma(S,E)\) satisfy \(q(e)=1\). Put
\(F=\ker(B_q(-,e))\). Then \(F\) is a nondegenerate quadratic
bundle of rank \(r-1\), and the maps
\begin{equation}
 \begin{aligned}
 \Phi:\mathcal O_S\perp F&\longrightarrow E,
       &(t,v)&\longmapsto te+v,\\
 \Psi:E&\longrightarrow\mathcal O_S\perp F,
       &x&\longmapsto
       \bigl(B_q(x,e)/2,\ x-B_q(x,e)e/2\bigr)
 \end{aligned}
 \label{eq:unit-vector-inverse-maps}
\end{equation}
are inverse isometries. These constructions commute with every
base change. Their characteristic classes satisfy
\[
                 w(q)=w(q|_F),\qquad w_r(q)=0.
\]
\end{theorem}
~~~~

**Scope**

~~~~text
What still holds: A unit vector splits off \(\langle1\rangle\) by explicit inverse sheaf morphisms. The complement is nondegenerate, the construction commutes with arbitrary base change, and the established Whitney/rank identities imply \(w_r=0\).
~~~~

**Attribution**  
Check events recorded: independent re-proof; targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C8-ORIGINAL315

## T4-IV-SF-C8-ORIGINAL316

**Documented** · manuscript correction or bounded source clarification

cote72 physical111, folio110

*Version*  
Original archive PDF; cancelled and uncertain stages retained

**Reading or claim**

~~~~text
The later ternary basis \(a_0,\beta_0a_0+2a_1+a_2,a_2\) and its class product, with \(q(u_1)=\beta_0(4-\beta_0-\beta_1)\).
~~~~

**Correction or proposal**

~~~~text
\section{The later ternary basis}
\label{sec:source-ternary-basis}
The second calculation on cote 72, physical page 111, gives
\(\beta_0a_0+2a_1+a_2\), its norm
\(\beta_0(4-\beta_0-\beta_1)\), and the correct characteristic-class
product. Theorem~\ref{thm:ternary-orthogonal-basis} verifies those
identities and supplies the inverse coordinate map. The displayed
basis is orthogonal with the stated values; obtaining values one
requires the explicitly stated finite étale square-root cover.
\cite[physical p.~111]{GrothCote72}
~~~~

**Evidence**

~~~~text
For a scheme with two invertible, write \(\{u\}\) for the Kummer class of \(z^2=u\), and \(w_i\) for étale Stiefel--Whitney classes. 
\begin{theorem}[The ternary orthogonal basis and its classes]
\label{thm:ternary-orthogonal-basis}
Let \(R\) be a commutative ring in which
\(2\beta_0\beta_1\Delta\) is a unit, where
\(\Delta=4-\beta_0-\beta_1\), and let
\begin{equation}
 q(x)=x_0^2+\beta_0x_1^2+\beta_0\beta_1x_2^2
           -\beta_0x_0x_1-\beta_0\beta_1x_1x_2 .
 \label{eq:ternary-tridiagonal-form}
\end{equation}
In the basis \(a_0,a_1,a_2\), set
\[
 u_0=a_0,\qquad
 u_1=\beta_0a_0+2a_1+a_2,\qquad
 u_2=a_2.
\]
These vectors form an orthogonal basis with diagonal values
\[
                    1,\quad\beta_0\Delta,\quad\beta_0\beta_1.
\]
For
\(\eta_0=\{\beta_0\}\), \(\eta_1=\{\beta_1\}\) and
\(\eta_2=\{\Delta\}\) on \(S=\operatorname{Spec}R\), we have
\begin{equation}
 \begin{aligned}
 w(q)&=(1+\eta_0+\eta_2)(1+\eta_0+\eta_1),\\
 w_1(q)&=\eta_1+\eta_2,\\
 w_2(q)&=(\eta_0+\eta_2)(\eta_0+\eta_1),\qquad w_3(q)=0.
 \end{aligned}
 \label{eq:ternary-total-class}
\end{equation}
The basis maps, their inverse maps and these identities commute
with every coefficient change.
\end{theorem}
~~~~

**Scope**

~~~~text
What still holds: The explicit triangular basis and inverse diagonalize the ternary form with norms \(1,\beta_0(4-\beta_0-\beta_1),\beta_0\beta_1\). The exact class product agrees with the later source formula. Values one require the separately stated finite étale square-root cover.
~~~~

**Attribution**  
Check events recorded: independent re-proof; targeted proof check; computation or formal certificate. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C8-ORIGINAL316

## T4-IV-SF-C8-ORIGINAL317

**Documented** · manuscript correction or bounded source clarification

cote72 physical112, folio111

*Version*  
Original archive PDF; cancelled and uncertain stages retained

**Reading or claim**

~~~~text
The unrestricted statement that \(c=w_2+w_1^2=0\) is equivalent to the constant standard conic, alongside the distinct Brauer-vanishing criterion for a projectivized rank-two bundle. The latter is retained with its exact obstruction map.
~~~~

**Correction or proposal**

~~~~text
\section{The two conic comparisons}
\label{sec:source-clifford-conic}
Cote 72, physical page 112, places two different assertions together.
The Brauer vanishing criterion for a projectivized rank-two bundle is
retained, with the exact obstruction map. Over fields the formula is
\(\kappa_k(w_2+w_1^2+\epsilon^2)\).
The preceding assertion that \(w_2+w_1^2=0\) determines the standard
constant conic fails on unrestricted bases: the explicit quadratic
bundle \((\operatorname{End}_0(\mathcal O(-1)\oplus\mathcal O(1)),-\det)\)
over \(\mathbb P^1_{\mathbb C}\) has a global unit vector and both
classes zero, while its conic has a section of normal degree \(-2\).
No section of the constant conic has negative normal degree.
This example does not assert that the same bundle belongs to the
particular affine family \(S_0\) introduced later on the source page.
\cite[physical p.~112]{GrothCote72}
~~~~

**Evidence**

~~~~text
\section{Even Clifford algebras, conics and the obstruction map}
\label{sec:even-clifford-conics}

We specify the maps used to interpret the calculation on
cote~72, physical pages~111--112
\cite{GrothCote72}.
For a scheme \(S\) with \(2\) invertible, write
\[
 \kappa_S:H^2_{\mathrm{\acute et}}(S,\mu_2)
                  \longrightarrow H^2_{\mathrm{\acute et}}(S,\mathbb G_m)
\]
for the map induced by \(\mu_2\hookrightarrow\mathbb G_m\).
The Kummer exact sequence gives
\begin{equation}
 0\longrightarrow\operatorname{Pic}(S)/2
 \longrightarrow H^2_{\mathrm{\acute et}}(S,\mu_2)
 \xrightarrow{\kappa_S}
 H^2_{\mathrm{\acute et}}(S,\mathbb G_m)[2]
 \longrightarrow0 .
 \label{eq:clifford-kummer-brauer-map}
\end{equation}
We identify \(\mu_2\) with \(\mathbf F_2\) by \(t\mapsto(-1)^t\).
The root-cover proof and the cohomology sequence are the
established inputs of
\cite[Lemma 59.28.1 and the ensuing sequence]{StacksKummerQuadraticC7}.
Over a field, \(\operatorname{Pic}(k)=0\), since a
one-dimensional vector space has a basis. Consequently
\(\kappa_k\) is an isomorphism onto the two-torsion subgroup.
We also use the established identification of the field
Brauer group with \(H^2(k,\mathbb G_m)\)
\cite[Theorem 59.61.6]{StacksBrauerFieldC7}.

Over schemes, an Azumaya algebra defines a class in
\(H^2(S,\mathbb G_m)\) by its local matrix-algebra
trivializations. The injective map from the Azumaya Brauer
group and the central-extension obstruction theorem are the
established inputs of
\cite[sections 1.3--1.4 and 2]{GrothendieckBrauerI1966C7}.
We give the local cocycle and the vector-bundle reconstruction
below; these specify exactly how that input is used.

\begin{theorem}[Clifford coordinates and the conic obstruction]
\label{thm:even-clifford-conic-obstruction}
Let \(q=\langle1,A,B\rangle\), where \(2AB\) is invertible.
Its even Clifford algebra is the quaternion Azumaya algebra
\[
 \mathcal A=(-A,-B)
   =\mathcal O_S\langle i,j\rangle/
             (i^2+A,\ j^2+B,\ ij+ji).
\]
For the conic \(C:q=0\) in
\(\mathbf P_{\mathrm{lin}}(\mathcal O_S^3)\), the rule
\begin{equation}
 [v]\longmapsto
 I_v=\ker\bigl(\mathcal A\xrightarrow{\,z\mapsto(e_0v)z\,}
                                      \mathcal A\bigr)
 \label{eq:clifford-conic-ideal}
\end{equation}
is an isomorphism from \(C\) to the scheme of rank-two
right ideals of \(\mathcal A\) whose quotients are locally free.
The map, its inverse and the presentation commute with every
base change.

Over a field \(k\) of characteristic different from two,
with \(\epsilon=\{-1\}\), the exact class identity is
\begin{equation}
 \begin{aligned}
 [C_0(q)]
 &=\kappa_k\bigl(\{-A\}\{-B\}\bigr)\\
 &=\kappa_k\bigl(w_2(q)+\epsilon w_1(q)+\epsilon^2\bigr)\\
 &=\kappa_k\bigl(w_2(q)+w_1(q)^2+\epsilon^2\bigr).
 \end{aligned}
 \label{eq:clifford-field-class}
\end{equation}
Over a scheme, vanishing of the Brauer obstruction of this
conic is equivalent to an expression
\(C\simeq\mathbf P_{\mathrm{lin}}(P)\) for a rank-two
vector bundle \(P\).
Under \(\mathcal A\simeq\mathcal End(P)\), the inverse ideal
maps are
\[
 L\longmapsto\mathcal Hom(P,L),\qquad
 I\longmapsto\operatorname{im}(I\otimes P\longrightarrow P).
\]

On \(S=\mathbf P^1_{\mathbb C}\), the two bundles
\(\mathbf P_{\mathrm{lin}}(\mathcal O\oplus\mathcal O(1))\)
and \(\mathbf P^1\times S\) have zero Brauer class and admit
no isomorphism over \(S\).
Moreover, put \(P=\mathcal O(-1)\oplus\mathcal O(1)\),
\(E=\mathcal End_0(P)\) and \(q_P=-\det|_E\).
This nondegenerate quadratic bundle has a global unit vector,
\[
 w_1(q_P)=w_2(q_P)=0,
\]
and its conic is \(\mathbf P_{\mathrm{lin}}(P)\), which
also admits no isomorphism with the standard constant conic
over \(S\). Thus the zero value of
\(w_2+w_1^2\) does not determine the conic over unrestricted
base schemes.
\end{theorem}
~~~~

**Scope**

~~~~text
What still holds: The Clifford presentation, both conic/right-ideal maps, field Kummer-to-Brauer identity and scheme lifting criterion are proved. The unrestricted implication from \(w_2+w_1^2=0\) to a constant conic is refuted by the global-unit example over \(\mathbb P^1_{\mathbb C}\). The source Brauer-to-projectivization criterion survives. No counterexample within the particular affine family \(S_0\) is asserted.
~~~~

**Attribution**  
Check events recorded: independent re-proof; targeted proof check; computation or formal certificate; refuted, with the refined statement's id. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C8-ORIGINAL317

## T4-IV-SF-C8-ORIGINAL318

**Documented** · manuscript correction or bounded source clarification

cote72 physical112--113, folios111--112

*Version*  
Original archive PDF; cancelled and uncertain stages retained

**Reading or claim**

~~~~text
The claim that \(\{-1\},\{x\},\{y\},\{4-x-y\}\) form a basis of \(H^1(\operatorname{Spec}\mathbb Z[x,y,1/(2xy(4-x-y))],\mathbb F_2)\).
~~~~

**Correction or proposal**

~~~~text
\section{The fifth class on the universal coefficient base}
\label{sec:source-fifth-kummer-class}
On cote 72, physical page 112, the four classes
\(\{-1\},\{x\},\{y\},\{4-x-y\}\) are said to form a degree-one
basis. They are independent but omit \(\{2\}\).
Theorem~\ref{thm:five-kummer-generators} gives the full basis and both
inverse maps. The separating functional is the prime-two valuation
modulo two in \(\mathbb Q(x,y)\); it does not use a characteristic-two
specialization of a ring in which two is already invertible.
The degree-two question continues on the following page and is
separate from this degree-one calculation.
\cite[physical pp.~112--113]{GrothCote72}
~~~~

**Evidence**

~~~~text
\section{The five Kummer generators of the universal base}
\label{sec:five-kummer-generators}

We compute the degree-one group on the base printed on
cote~72, physical page~112
\cite{GrothCote72}.
Set
\[
 A_0=\mathbb Z[x,y],\qquad \Delta=4-x-y,\qquad
 R=A_0[1/(2xy\Delta)],\qquad S=\operatorname{Spec}R.
\]
The substitution \(x=\beta_0,y=\beta_1\) identifies this
ring with the source's displayed coordinate ring; the inverse
sends \(\beta_0\) to \(x\) and \(\beta_1\) to \(y\).
Their composites fix the polynomial generators and the
inverted product, hence are identity ring homomorphisms.

\begin{theorem}[Units, torsors and the missing fifth generator]
\label{thm:five-kummer-generators}
The ring \(R\) is a unique factorization domain, and
\(\operatorname{Pic}(R)=0\). Its units have unique expressions
\begin{equation}
 u=(-1)^e2^a x^b y^c\Delta^d,\qquad
 e\in\{0,1\},\quad a,b,c,d\in\mathbb Z.
 \label{eq:kummer-unit-exponents}
\end{equation}
The map
\begin{equation}
 \begin{aligned}
 \mathbf F_2^5&\longrightarrow
 H^1_{\mathrm{\acute et}}(S,\mathbf F_2),\\
 (e,a,b,c,d)&\longmapsto
 \{(-1)^e2^a x^b y^c\Delta^d\}
 \end{aligned}
 \label{eq:kummer-five-map}
\end{equation}
is an isomorphism. Its inverse is obtained by expressing the
unit of the Kummer class as in
\eqref{eq:kummer-unit-exponents} and reducing all five
parameters modulo two. Equivalently, on a \(\mu_2\)-torsor
we first form its associated quadratic line, trivialize its
underlying line, and take the reciprocal of the value of
that trivializing generator. The choices change this unit
by a square and therefore leave the inverse unchanged.

In particular, the four classes
\(\{-1\},\{x\},\{y\},\{\Delta\}\) span a proper
four-dimensional subspace. The prime-two exponent modulo
two is zero on that subspace and is one on \(\{2\}\).
\end{theorem}
~~~~

**Scope**

~~~~text
What still holds: The UFD units, trivial Picard group and both Kummer torsor inverses prove five independent degree-one classes. The four source classes miss \(\{2\}\), detected by its prime-two valuation before localization. No claim that products exhaust degree-two cohomology is included here.
~~~~

**Attribution**  
Check events recorded: independent re-proof; targeted proof check; computation or formal certificate; refuted, with the refined statement's id. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C8-ORIGINAL318

## T4-IV-SF-C8-ORIGINAL313

**Unresolved** · manuscript correction or bounded source clarification

cote72 physical94--95, folios93--94

*Version*  
Original archive PDF; cancelled and uncertain stages retained

**Reading or claim**

~~~~text
The unfinished power expression and the questions asking for individual pseudo-reflection orders and orders of their products.
~~~~

**Correction or proposal**

~~~~text
\section{Individual powers and the remaining product-order question}
\label{sec:source-rank-one-orders}
Cote 72, physical page 94 (manuscript folio 93), leaves its power line
unfinished and omits the rank-one operator factor. It is not treated as
a completed assertion. The Laurent formula and annihilator in
Theorem~\ref{thm:rank-one-powers} supply the complete individual-power
statement, including torsion in the image. The strong \(\lambda=-1\)
involution calculation remains valid at its stated scope.
Physical page 95 separately asks for individual and product orders.
The two pairs over \(\mathbb F_2\) have the same individual orders and
product orders one and three. They show that those individual data do
not determine the product; they do not solve the general realization
question for several generators. That question remains open here.
\cite[physical pp.~94--95]{GrothCote72}\cite{PriorRankOneOrdersC7}
~~~~

**Evidence**

~~~~text
\begin{theorem}\label{thm:rank-one-powers}
Let \(E\) be an \(R\)-module, \(a\in E\), \(\varphi:E\to R\) linear,
\(A=a\varphi\), \(\mu=\varphi(a)\), and
\(\lambda=1+\mu\in R^\times\). Put \(\tau=I+A\).
For \(m\in\mathbb Z\), define Laurent polynomials
\[
S_0(z)=0,\quad S_m(z)=\sum_{j=0}^{m-1}z^j\ (m>0),\quad
S_m(z)=-\sum_{j=m}^{-1}z^j\ (m<0).
\]
Then
\begin{equation}\label{eq:rank-one-laurent-powers}
\tau^m=I+S_m(\lambda)A,\qquad
\tau^{-1}=I-\lambda^{-1}A.
\end{equation}
The exact order-dividing condition is
\begin{equation}\label{eq:rank-one-order-annihilator}
\tau^m=I\quad\Longleftrightarrow\quad
S_m(\lambda)\in\operatorname{Ann}_R(\operatorname{im}A).
\end{equation}
For finite free \(E\), the functor on \(R\)-algebras imposing
\(\tau^m=I\) is represented by
\(R/(S_m(\lambda)A_{ij}:i,j)\), independently of the chosen basis.
Over a field, \(A=0\) gives order1. For \(A\ne0\) and \(\lambda\ne1\),
the order is exactly the multiplicative order of \(\lambda\).
For \(A\ne0,\lambda=1\), the order is the characteristic when positive
and is infinite in characteristic zero.
\end{theorem}
~~~~

**Scope**

~~~~text
What still holds: Every integer power, the exact image-annihilator condition, the represented order-dividing scheme, and all individual field orders are proved. Two pairs with individual orders \((2,2)\) and product orders one and three refute determination by individual data. The general several-generator product-order realization problem remains open.
~~~~

**Attribution**  
Check events recorded: independent re-proof; targeted proof check; computation or formal certificate. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C8-ORIGINAL313
