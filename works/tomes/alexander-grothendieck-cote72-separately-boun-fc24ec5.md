# Alexander Grothendieck, cote72; separately bounded supplied assessment and human inputs

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

4 documented

## T4-IV-SF-C72-SF_ANTIPODE-2

**Documented** · Full antipodal action and isometry, all vector/projective fixed schemes, actual thickening ideal, binary sections, double-section algebra, all inverse maps and base changes.

Cote72 physical43,53,54,55; full originals and supplied transcripts

*Version*  
Complete originalPDF and supplied French; chronological revisions and actual positive/negative conventions retained

**Reading or claim**

~~~~text
\subsubsection*{The antipode, its fixed scheme, and the double section}
\label{apf:sf-antipode}
Complete originals72/43,53--55 and their supplied French transcriptions
were read \cite{Grothendieck72AntipodeSchemesC7}.
The parity-dependent definition of $o'$ is retained as the vector $v$
in \eqref{apf:eq-antipode}. The working margin on54 already recognizes
that the antipode is identity in the odd case in characteristic two.
The later sentence calling the characteristic-two fixed locus the
infinity hyperplane is broader than that qualified calculation.
Theorem~\ref{apf:thm-antipodal-schemes} gives both parity cases with
the exact operator, its inverse and all fixed-scheme equations.

For even $n$ in characteristic two, the full projective equalizer has
ideal $(rZ_1,\ldots,rZ_n,r^2)$. The inclusion of the infinity hyperplane
is the quotient by $r$, and over a field its reduction is that
hyperplane. The displayed dual-number point and its scalar
$1+\epsilon$ prove precisely the additional fixed-scheme structure.
For odd $n$ on the stated unit locus the operator is the identity,
so the equalizer is all of the projective space. Thus no reduced-point
reading is substituted for the full scheme assertion.

The binary restriction on54 gives two independent linear factors in
the even case. Their inverse coordinate substitution proves the two
sections disjoint without assuming $\widehat\rho$ invertible.
Physical55 treats the odd characteristic-two square as the tangent
double case; that valid stage is preserved by the exact chart
$R[z]/(z^2)$. The current55 reading is $o'-s_0$, already the value
$A(s)$ in the reader. The older $\beta_0$ interpretation mentioned
by the dossier is not reopened
\cite{PriorAntipodalFixedLocusC7}.

Physical43's successive unit and fiber-nonidentity qualifications
already have their bounded discussion on
p.~\pageref{qci:sf-quadratic-intersection}; this entry reuses that
source comparison without duplicating a finding. The present theorem
prints the complete projective and binary scheme maps, inverses and
base changes. Grothendieck's parity computations and the earlier
assessment retain their credits. The current proof and separate
statement-only derivation are by GPT-6 Astra (OpenAI), ChatGPT Pro
mode. The inherited proof file, old computational output and literature
audit were not opened, and the historical assessment supplies no
individual author, model or mode.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The antipode, its fixed scheme, and the double section}
\label{apf:sf-antipode}
Complete originals72/43,53--55 and their supplied French transcriptions
were read \cite{Grothendieck72AntipodeSchemesC7}.
The parity-dependent definition of $o'$ is retained as the vector $v$
in \eqref{apf:eq-antipode}. The working margin on54 already recognizes
that the antipode is identity in the odd case in characteristic two.
The later sentence calling the characteristic-two fixed locus the
infinity hyperplane is broader than that qualified calculation.
Theorem~\ref{apf:thm-antipodal-schemes} gives both parity cases with
the exact operator, its inverse and all fixed-scheme equations.

For even $n$ in characteristic two, the full projective equalizer has
ideal $(rZ_1,\ldots,rZ_n,r^2)$. The inclusion of the infinity hyperplane
is the quotient by $r$, and over a field its reduction is that
hyperplane. The displayed dual-number point and its scalar
$1+\epsilon$ prove precisely the additional fixed-scheme structure.
For odd $n$ on the stated unit locus the operator is the identity,
so the equalizer is all of the projective space. Thus no reduced-point
reading is substituted for the full scheme assertion.

The binary restriction on54 gives two independent linear factors in
the even case. Their inverse coordinate substitution proves the two
sections disjoint without assuming $\widehat\rho$ invertible.
Physical55 treats the odd characteristic-two square as the tangent
double case; that valid stage is preserved by the exact chart
$R[z]/(z^2)$. The current55 reading is $o'-s_0$, already the value
$A(s)$ in the reader. The older $\beta_0$ interpretation mentioned
by the dossier is not reopened
\cite{PriorAntipodalFixedLocusC7}.

Physical43's successive unit and fiber-nonidentity qualifications
already have their bounded discussion on
p.~\pageref{qci:sf-quadratic-intersection}; this entry reuses that
source comparison without duplicating a finding. The present theorem
prints the complete projective and binary scheme maps, inverses and
base changes. Grothendieck's parity computations and the earlier
assessment retain their credits. The current proof and separate
statement-only derivation are by GPT-6 Astra (OpenAI), ChatGPT Pro
mode. The inherited proof file, old computational output and literature
audit were not opened, and the historical assessment supplies no
individual author, model or mode.

For odd $r$, let $H_r\in\mathbb Z[B_1,\ldots,B_{r-1}]$ be the
integral polynomial satisfying $2H_r=L_r$, as constructed by
Theorem~\ref{awc:thm-matching-parity}. It specializes by coefficient
evaluation. This is a specified map even over rings with $2$-torsion.

\subsection{The two boundary minors and the quadratic norm}
Let $R$ be a commutative ring, $n\geq0$, and
\[
 E=Rs\oplus\bigoplus_{i=0}^nRa_i,
 \qquad a_{-1}=s,\qquad V=\bigoplus_{i=0}^nRa_i,
 \qquad \pi(s)=1,\quad\pi(V)=0.
\]
Put $q_0=1$ and $q_i=\prod_{k=0}^{i-1}\beta_k$ for $i\geq1$.
We use the ambient quadratic polynomial of
Theorem~\ref{awc:thm-ambient-invariants}:
\begin{equation}
 q_E(x)=\sum_{i=0}^nq_ix_i^2-x_{-1}x_0
           -\sum_{i=0}^{n-1}q_{i+1}x_ix_{i+1},
 \qquad q_V=q_E|_V.
 \label{cbi:eq-ambient-form}
\end{equation}
The functional $\phi_i$ has consecutive entries $1,-2,\beta_i$
on $a_{i-1},a_i,a_{i+1}$, the last entry being absent for $i=n$;
all other entries are zero. Let $\tau_i=I+a_i\phi_i$.
The already proved fixed-kernel maps in
Theorem~\ref{ucr:thm-centralizer} specialize to these reflections.
We give their complete continuant interface here.
Write
\[
 \widehat L_r=\begin{cases}L_r&r\text{ even},\\H_r&r\text{ odd}.
                  \end{cases}
\]
Every half in this notation was formed in the universal integral
polynomial ring before its present evaluation in $R$.

Set $w_n=1$, $w_{n+1}=0$, and, descending from $i=n$ to $i=0$, set
\begin{equation}
 w_{i-1}=2w_i-\beta_iw_{i+1},\qquad
 w=\sum_{j=-1}^nw_ja_j,
 \label{cbi:eq-recursion}
\end{equation}
with $\beta_n=0$. Then
\[
 E^{\tau_0,\ldots,\tau_n}=Rw,
 \qquad R\longrightarrow Rw,\ c\longmapsto cw,
 \qquad Rw\longrightarrow R,\ x\longmapsto x_n
\]
are inverse coefficient maps, and
\begin{equation}
 w_j=L_{n-j}(\beta_{j+1},\ldots,\beta_{n-1})
       \quad(-1\leq j\leq n).
 \label{cbi:eq-coordinates}
\end{equation}
Define
\begin{align*}
 \rho&=w_{-1}=L_{n+1}(\beta_0,\ldots,\beta_{n-1}),&
 \sigma&=w_0=L_n(\beta_1,\ldots,\beta_{n-1}),\\
 \widehat\rho&=\widehat L_{n+1}(\beta_0,\ldots,\beta_{n-1}),&
 \widehat\sigma&=\widehat L_n(\beta_1,\ldots,\beta_{n-1}).
\end{align*}


\subsection{The antipode and its complete fixed schemes}
\label{apf:subsec-antipode}
We distinguish all objects below by explicit inclusions, quotient
rings and inverse coordinate maps. In particular the projective fixed
scheme retains its nilpotent structure.

\begin{theorem}[Antipodal action, parity, and binary sections]
\label{apf:thm-antipodal-schemes}
Over the base open $D(\widehat\rho)$ define
\begin{equation}
 v=\begin{cases}w/\widehat\rho&n\text{ even},\\
                 2w/\rho&n\text{ odd},\end{cases}
 \qquad A=-I+v\pi.
 \label{apf:eq-antipode}
\end{equation}
Then $\pi(v)=2$, $A^2=I$, $A\tau_i=\tau_iA$ for every $i$,
$q_EA=q_E$, and $A(s)=v-s$.
When $2$ is a unit the decomposition (\ref{cbi:eq-split}) identifies
$A$ with $(-I_V,+I_{Rw})$. Its fixed-vector module is $Rw$, and its
projective fixed scheme is canonically
\begin{equation}
 \operatorname{Fix}\bigl(\mathbf P(A)\bigr)
       =\mathbf P_{\rm lin}(V)\ \amalg\ \mathbf P_{\rm lin}(Rw).
 \label{apf:eq-fixed-two-pieces}
\end{equation}
In characteristic two with $n$ odd, $A=I$, so its vector and
projective fixed objects are all of $E$ and $\mathbf P_{\rm lin}(E)$.
In characteristic two with $n$ even, its fixed-vector module is $V$.
In the ordered basis
\[
 (v,a_0,\ldots,a_{n-1},s)
\]
with homogeneous coordinates $(Z_0,Z_1,\ldots,Z_n,r)$, its projective
fixed scheme is
\begin{equation}
 \operatorname{Proj}
 R[Z_0,Z_1,\ldots,Z_n,r]/(rZ_1,\ldots,rZ_n,r^2).
 \label{apf:eq-fixed-thickening}
\end{equation}
The inclusion of $\mathbf P(V)$ is the further quotient $r=0$.
Over a field its reduced scheme is $\mathbf P(V)$, but the displayed
scheme has the additional infinitesimal points described in the proof.

Without any localization, $D=Rs+Rw$ is a split rank-two submodule
of $E$, and its exact binary restriction is
\begin{equation}
 q_E(\lambda s+\mu w)
    =-\sigma\lambda\mu-\widehat\sigma\widehat\rho\mu^2.
 \label{apf:eq-binary-restriction}
\end{equation}
For even $n$ and $\sigma$ a unit, its projective zero scheme is the
disjoint union of the two sections
\begin{equation}
 [1:0],\qquad[-\widehat\rho:1].
 \label{apf:eq-even-sections}
\end{equation}
No unit condition on $\widehat\rho$ is required for this assertion.
On $D(\widehat\rho)$ the second section is $\mathbf P(A)[s]$.
For odd $n$ with $2$ and $\widehat\sigma$ units, the corresponding
two disjoint sections are
\begin{equation}
 [1:0],\qquad[-\rho/2:1];
 \label{apf:eq-odd-sections}
\end{equation}
on $D(\rho)$ the second is again $\mathbf P(A)[s]$.
For odd $n$ in characteristic two, with
$\widehat\sigma\rho$ a unit, the binary zero scheme is the doubled
section at $[1:0]$, with chart algebra $R[z]/(z^2)$.
All constructions include their actual inverse coordinate maps and
commute with arbitrary base change within the stated loci.
\end{theorem}
~~~~

**Evidence**

~~~~text
For odd $r$, let $H_r\in\mathbb Z[B_1,\ldots,B_{r-1}]$ be the
integral polynomial satisfying $2H_r=L_r$, as constructed by
Theorem~\ref{awc:thm-matching-parity}. It specializes by coefficient
evaluation. This is a specified map even over rings with $2$-torsion.

\subsection{The two boundary minors and the quadratic norm}
Let $R$ be a commutative ring, $n\geq0$, and
\[
 E=Rs\oplus\bigoplus_{i=0}^nRa_i,
 \qquad a_{-1}=s,\qquad V=\bigoplus_{i=0}^nRa_i,
 \qquad \pi(s)=1,\quad\pi(V)=0.
\]
Put $q_0=1$ and $q_i=\prod_{k=0}^{i-1}\beta_k$ for $i\geq1$.
We use the ambient quadratic polynomial of
Theorem~\ref{awc:thm-ambient-invariants}:
\begin{equation}
 q_E(x)=\sum_{i=0}^nq_ix_i^2-x_{-1}x_0
           -\sum_{i=0}^{n-1}q_{i+1}x_ix_{i+1},
 \qquad q_V=q_E|_V.
 \label{cbi:eq-ambient-form}
\end{equation}
The functional $\phi_i$ has consecutive entries $1,-2,\beta_i$
on $a_{i-1},a_i,a_{i+1}$, the last entry being absent for $i=n$;
all other entries are zero. Let $\tau_i=I+a_i\phi_i$.
The already proved fixed-kernel maps in
Theorem~\ref{ucr:thm-centralizer} specialize to these reflections.
We give their complete continuant interface here.
Write
\[
 \widehat L_r=\begin{cases}L_r&r\text{ even},\\H_r&r\text{ odd}.
                  \end{cases}
\]
Every half in this notation was formed in the universal integral
polynomial ring before its present evaluation in $R$.

Set $w_n=1$, $w_{n+1}=0$, and, descending from $i=n$ to $i=0$, set
\begin{equation}
 w_{i-1}=2w_i-\beta_iw_{i+1},\qquad
 w=\sum_{j=-1}^nw_ja_j,
 \label{cbi:eq-recursion}
\end{equation}
with $\beta_n=0$. Then
\[
 E^{\tau_0,\ldots,\tau_n}=Rw,
 \qquad R\longrightarrow Rw,\ c\longmapsto cw,
 \qquad Rw\longrightarrow R,\ x\longmapsto x_n
\]
are inverse coefficient maps, and
\begin{equation}
 w_j=L_{n-j}(\beta_{j+1},\ldots,\beta_{n-1})
       \quad(-1\leq j\leq n).
 \label{cbi:eq-coordinates}
\end{equation}
Define
\begin{align*}
 \rho&=w_{-1}=L_{n+1}(\beta_0,\ldots,\beta_{n-1}),&
 \sigma&=w_0=L_n(\beta_1,\ldots,\beta_{n-1}),\\
 \widehat\rho&=\widehat L_{n+1}(\beta_0,\ldots,\beta_{n-1}),&
 \widehat\sigma&=\widehat L_n(\beta_1,\ldots,\beta_{n-1}).
\end{align*}


\subsection{The antipode and its complete fixed schemes}
\label{apf:subsec-antipode}
We distinguish all objects below by explicit inclusions, quotient
rings and inverse coordinate maps. In particular the projective fixed
scheme retains its nilpotent structure.

\begin{theorem}[Antipodal action, parity, and binary sections]
\label{apf:thm-antipodal-schemes}
Over the base open $D(\widehat\rho)$ define
\begin{equation}
 v=\begin{cases}w/\widehat\rho&n\text{ even},\\
                 2w/\rho&n\text{ odd},\end{cases}
 \qquad A=-I+v\pi.
 \label{apf:eq-antipode}
\end{equation}
Then $\pi(v)=2$, $A^2=I$, $A\tau_i=\tau_iA$ for every $i$,
$q_EA=q_E$, and $A(s)=v-s$.
When $2$ is a unit the decomposition (\ref{cbi:eq-split}) identifies
$A$ with $(-I_V,+I_{Rw})$. Its fixed-vector module is $Rw$, and its
projective fixed scheme is canonically
\begin{equation}
 \operatorname{Fix}\bigl(\mathbf P(A)\bigr)
       =\mathbf P_{\rm lin}(V)\ \amalg\ \mathbf P_{\rm lin}(Rw).
 \label{apf:eq-fixed-two-pieces}
\end{equation}
In characteristic two with $n$ odd, $A=I$, so its vector and
projective fixed objects are all of $E$ and $\mathbf P_{\rm lin}(E)$.
In characteristic two with $n$ even, its fixed-vector module is $V$.
In the ordered basis
\[
 (v,a_0,\ldots,a_{n-1},s)
\]
with homogeneous coordinates $(Z_0,Z_1,\ldots,Z_n,r)$, its projective
fixed scheme is
\begin{equation}
 \operatorname{Proj}
 R[Z_0,Z_1,\ldots,Z_n,r]/(rZ_1,\ldots,rZ_n,r^2).
 \label{apf:eq-fixed-thickening}
\end{equation}
The inclusion of $\mathbf P(V)$ is the further quotient $r=0$.
Over a field its reduced scheme is $\mathbf P(V)$, but the displayed
scheme has the additional infinitesimal points described in the proof.

Without any localization, $D=Rs+Rw$ is a split rank-two submodule
of $E$, and its exact binary restriction is
\begin{equation}
 q_E(\lambda s+\mu w)
    =-\sigma\lambda\mu-\widehat\sigma\widehat\rho\mu^2.
 \label{apf:eq-binary-restriction}
\end{equation}
For even $n$ and $\sigma$ a unit, its projective zero scheme is the
disjoint union of the two sections
\begin{equation}
 [1:0],\qquad[-\widehat\rho:1].
 \label{apf:eq-even-sections}
\end{equation}
No unit condition on $\widehat\rho$ is required for this assertion.
On $D(\widehat\rho)$ the second section is $\mathbf P(A)[s]$.
For odd $n$ with $2$ and $\widehat\sigma$ units, the corresponding
two disjoint sections are
\begin{equation}
 [1:0],\qquad[-\rho/2:1];
 \label{apf:eq-odd-sections}
\end{equation}
on $D(\rho)$ the second is again $\mathbf P(A)[s]$.
For odd $n$ in characteristic two, with
$\widehat\sigma\rho$ a unit, the binary zero scheme is the doubled
section at $[1:0]$, with chart algebra $R[z]/(z^2)$.
All constructions include their actual inverse coordinate maps and
commute with arbitrary base change within the stated loci.
\end{theorem}
~~~~

**Scope**  
What still holds: The unqualified characteristic-two infinity-hyperplane sentence is false as stated. The complete theorem proves both parity cases, the actual projective equalizer ideal, all vector fixed modules, binary sections and doubled-section algebra with inverse maps. The earlier source43 finding is reused without a duplicate source row.

**Attribution**  
The00:27:40.859535 update synchronizes render-time flags with the already recorded actual views and creates no reading event. No historical proof/program/output was opened or executed. Check events recorded: independent re-proof; targeted proof check; used and rechecked in this run. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C72-SF\_ANTIPODE

## T4-IV-SF-C72-SF_SMOOTHNESS

**Documented** · Exact all-characteristic maximal smoothness opens, universal halves, tridiagonal radical and its quadratic value, relative charts, low-rank cases and all base changes.

Cote72 physical46,51,52,53,75; full originals and supplied transcripts

*Version*  
Complete originalPDF and supplied French; chronological revisions and actual positive/negative conventions retained

**Reading or claim**

~~~~text
\subsubsection*{The ambient sign and the parity-sensitive smoothness test}
\label{pqs:sf-smoothness}
The full originals72/46,51--53,75 and their complete supplied French
transcriptions were read, with73 and108 read for their adjacent
localization and norm context
\cite{Grothendieck72QuadricSmoothnessC7}.
The actual polar matrix on46 expands at its boundary with a minus
sign. For that same coefficient convention its determinant is
$-W\sigma$, whereas the ambient expression on53 is printed with
$+W\sigma$. The matrix in the example following
Theorem~\ref{pqs:thm-smoothness} has determinant $-2$ over
$\mathbb Z$, giving an exact witness. The two displayed coefficients
are related by the line automorphism $d\mapsto-d$, whose inverse is
itself. The reader keeps the actual polar-determinant definition and
that comparison, rather than silently changing the coefficient sign.
The determinant theorem is reused through its exact boundary
specialization, without a second determinant-proof event.

The source already introduces parity halves and, on53, relates the
smoothness criteria to the corresponding half-continuants. We retain
that construction. The new proof gives the full radical map in odd
rank in characteristic two and the exact equation relating its
quadratic value to the integral half-discriminant. This explains
through explicit maps why a smooth projective quadric there can have
a singular polar matrix. The example over $\mathbb F_2$ has radical
value one and half-discriminant $-1$.

Physical75's shortened criterion for the infinity form must be read
with the preceding localization $\rho\in R^\times$ on73. On that
open, $\widehat\rho$ is already a unit: for even $n$,
$\rho=2\widehat\rho$ forces both factors to be units, and for odd
$n$ they coincide. Thus the criterion there reduces to invertibility
of the $\beta_i$ exactly as stated. We do not turn that contextual
abbreviation into a new source error. The source's overwritten signs
in its intermediate norm calculation remain recorded, while108 gives
the complete positive projected-norm calculation retained in the text.

The supplied earlier assessment identifies the ambient sign and the
characteristic-two qualification \cite{PriorQuadricDiscriminantsC7}.
The present proof gives the full base opens, all coefficient extensions
and the low-rank cases. Its relative-smoothness step uses the actually
read Stacks standard-smooth lemma and its proof, tag00T7, and the
flat finite-presentation smooth-fiber criterion and its proof referral,
tag01V8 \cite{StacksSmoothBoundaryC7}. Those are the precise human
inputs; no proof of a larger external classification is claimed.
The remaining tridiagonal radical and inverse-coordinate calculations
are printed in full by GPT-6 Astra (OpenAI), ChatGPT Pro mode.
No inherited numerical output or historically cited Voight/Conley
audit was freshly opened for this block.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The ambient sign and the parity-sensitive smoothness test}
\label{pqs:sf-smoothness}
The full originals72/46,51--53,75 and their complete supplied French
transcriptions were read, with73 and108 read for their adjacent
localization and norm context
\cite{Grothendieck72QuadricSmoothnessC7}.
The actual polar matrix on46 expands at its boundary with a minus
sign. For that same coefficient convention its determinant is
$-W\sigma$, whereas the ambient expression on53 is printed with
$+W\sigma$. The matrix in the example following
Theorem~\ref{pqs:thm-smoothness} has determinant $-2$ over
$\mathbb Z$, giving an exact witness. The two displayed coefficients
are related by the line automorphism $d\mapsto-d$, whose inverse is
itself. The reader keeps the actual polar-determinant definition and
that comparison, rather than silently changing the coefficient sign.
The determinant theorem is reused through its exact boundary
specialization, without a second determinant-proof event.

The source already introduces parity halves and, on53, relates the
smoothness criteria to the corresponding half-continuants. We retain
that construction. The new proof gives the full radical map in odd
rank in characteristic two and the exact equation relating its
quadratic value to the integral half-discriminant. This explains
through explicit maps why a smooth projective quadric there can have
a singular polar matrix. The example over $\mathbb F_2$ has radical
value one and half-discriminant $-1$.

Physical75's shortened criterion for the infinity form must be read
with the preceding localization $\rho\in R^\times$ on73. On that
open, $\widehat\rho$ is already a unit: for even $n$,
$\rho=2\widehat\rho$ forces both factors to be units, and for odd
$n$ they coincide. Thus the criterion there reduces to invertibility
of the $\beta_i$ exactly as stated. We do not turn that contextual
abbreviation into a new source error. The source's overwritten signs
in its intermediate norm calculation remain recorded, while108 gives
the complete positive projected-norm calculation retained in the text.

The supplied earlier assessment identifies the ambient sign and the
characteristic-two qualification \cite{PriorQuadricDiscriminantsC7}.
The present proof gives the full base opens, all coefficient extensions
and the low-rank cases. Its relative-smoothness step uses the actually
read Stacks standard-smooth lemma and its proof, tag00T7, and the
flat finite-presentation smooth-fiber criterion and its proof referral,
tag01V8 \cite{StacksSmoothBoundaryC7}. Those are the precise human
inputs; no proof of a larger external classification is claimed.
The remaining tridiagonal radical and inverse-coordinate calculations
are printed in full by GPT-6 Astra (OpenAI), ChatGPT Pro mode.
No inherited numerical output or historically cited Voight/Conley
audit was freshly opened for this block.

For odd $r$, let $H_r\in\mathbb Z[B_1,\ldots,B_{r-1}]$ be the
integral polynomial satisfying $2H_r=L_r$, as constructed by
Theorem~\ref{awc:thm-matching-parity}. It specializes by coefficient
evaluation. This is a specified map even over rings with $2$-torsion.

\subsection{The two boundary minors and the quadratic norm}
Let $R$ be a commutative ring, $n\geq0$, and
\[
 E=Rs\oplus\bigoplus_{i=0}^nRa_i,
 \qquad a_{-1}=s,\qquad V=\bigoplus_{i=0}^nRa_i,
 \qquad \pi(s)=1,\quad\pi(V)=0.
\]
Put $q_0=1$ and $q_i=\prod_{k=0}^{i-1}\beta_k$ for $i\geq1$.
We use the ambient quadratic polynomial of
Theorem~\ref{awc:thm-ambient-invariants}:
\begin{equation}
 q_E(x)=\sum_{i=0}^nq_ix_i^2-x_{-1}x_0
           -\sum_{i=0}^{n-1}q_{i+1}x_ix_{i+1},
 \qquad q_V=q_E|_V.
 \label{cbi:eq-ambient-form}
\end{equation}
The functional $\phi_i$ has consecutive entries $1,-2,\beta_i$
on $a_{i-1},a_i,a_{i+1}$, the last entry being absent for $i=n$;
all other entries are zero. Let $\tau_i=I+a_i\phi_i$.
The already proved fixed-kernel maps in
Theorem~\ref{ucr:thm-centralizer} specialize to these reflections.
We give their complete continuant interface here.
Write
\[
 \widehat L_r=\begin{cases}L_r&r\text{ even},\\H_r&r\text{ odd}.
                  \end{cases}
\]
Every half in this notation was formed in the universal integral
polynomial ring before its present evaluation in $R$.

Set $w_n=1$, $w_{n+1}=0$, and, descending from $i=n$ to $i=0$, set
\begin{equation}
 w_{i-1}=2w_i-\beta_iw_{i+1},\qquad
 w=\sum_{j=-1}^nw_ja_j,
 \label{cbi:eq-recursion}
\end{equation}
with $\beta_n=0$. Then
\[
 E^{\tau_0,\ldots,\tau_n}=Rw,
 \qquad R\longrightarrow Rw,\ c\longmapsto cw,
 \qquad Rw\longrightarrow R,\ x\longmapsto x_n
\]
are inverse coefficient maps, and
\begin{equation}
 w_j=L_{n-j}(\beta_{j+1},\ldots,\beta_{n-1})
       \quad(-1\leq j\leq n).
 \label{cbi:eq-coordinates}
\end{equation}
Define
\begin{align*}
 \rho&=w_{-1}=L_{n+1}(\beta_0,\ldots,\beta_{n-1}),&
 \sigma&=w_0=L_n(\beta_1,\ldots,\beta_{n-1}),\\
 \widehat\rho&=\widehat L_{n+1}(\beta_0,\ldots,\beta_{n-1}),&
 \widehat\sigma&=\widehat L_n(\beta_1,\ldots,\beta_{n-1}).
\end{align*}


\subsection{Parity and the exact base opens of smoothness}
Let $P_E$ and $P_V$ denote the polar matrices of $q_E$ and $q_V$ in
their displayed bases. Put
\[
 W=\prod_{k=0}^{n-1}\beta_k^{n-k},\qquad
 d_E=\begin{cases}\det P_E&n+2\text{ even},\\
                  \frac12\det P_E&n+2\text{ odd},\end{cases}
 \qquad
 d_V=\begin{cases}\det P_V&n+1\text{ even},\\
                  \frac12\det P_V&n+1\text{ odd}.\end{cases}
\]
Each odd-rank half is an integral universal polynomial, formed before
coefficient specialization, as in Theorem~\ref{oqs:thm-odd-quotient}.
Thus these definitions make sense in every characteristic. They use
the fixed determinant frames; no unnoticed sign change of a determinant
line is made.

\begin{theorem}[Smoothness and the two boundary half-continuants]
\label{pqs:thm-smoothness}
For every commutative ring $R$ and $n\geq0$,
\begin{equation}
 d_E=-W\widehat\sigma,\qquad d_V=W\widehat\rho.
 \label{pqs:eq-discriminants}
\end{equation}
The projective quadric $Z(q_E)\subset\mathbf P_{\rm lin}(E)$ is smooth
over $R$ exactly when $d_E$ is a unit. The quadric
$Z(q_V)\subset\mathbf P_{\rm lin}(V)$ is smooth exactly when $d_V$
is a unit. Their maximal base opens over which the whole restricted
morphisms are smooth are, respectively,
\begin{equation}
 D(W\widehat\sigma),\qquad D(W\widehat\rho).
 \label{pqs:eq-smooth-opens}
\end{equation}
Equivalently, every $\beta_i$ and the indicated boundary
half-continuant must be units. Both quadrics are smooth exactly when
all $\beta_i$ and $q_E(w)$ are units. For $n=0$, the infinity quadric
is empty and the ambient quadric is the disjoint union of two sections;
then $d_V=1$ and $d_E=-1$. The constructions, equations and principal
opens commute with arbitrary scalar extension and glue for marked
quadratic modules with these local bases.
\end{theorem}
~~~~

**Evidence**

~~~~text
For odd $r$, let $H_r\in\mathbb Z[B_1,\ldots,B_{r-1}]$ be the
integral polynomial satisfying $2H_r=L_r$, as constructed by
Theorem~\ref{awc:thm-matching-parity}. It specializes by coefficient
evaluation. This is a specified map even over rings with $2$-torsion.

\subsection{The two boundary minors and the quadratic norm}
Let $R$ be a commutative ring, $n\geq0$, and
\[
 E=Rs\oplus\bigoplus_{i=0}^nRa_i,
 \qquad a_{-1}=s,\qquad V=\bigoplus_{i=0}^nRa_i,
 \qquad \pi(s)=1,\quad\pi(V)=0.
\]
Put $q_0=1$ and $q_i=\prod_{k=0}^{i-1}\beta_k$ for $i\geq1$.
We use the ambient quadratic polynomial of
Theorem~\ref{awc:thm-ambient-invariants}:
\begin{equation}
 q_E(x)=\sum_{i=0}^nq_ix_i^2-x_{-1}x_0
           -\sum_{i=0}^{n-1}q_{i+1}x_ix_{i+1},
 \qquad q_V=q_E|_V.
 \label{cbi:eq-ambient-form}
\end{equation}
The functional $\phi_i$ has consecutive entries $1,-2,\beta_i$
on $a_{i-1},a_i,a_{i+1}$, the last entry being absent for $i=n$;
all other entries are zero. Let $\tau_i=I+a_i\phi_i$.
The already proved fixed-kernel maps in
Theorem~\ref{ucr:thm-centralizer} specialize to these reflections.
We give their complete continuant interface here.
Write
\[
 \widehat L_r=\begin{cases}L_r&r\text{ even},\\H_r&r\text{ odd}.
                  \end{cases}
\]
Every half in this notation was formed in the universal integral
polynomial ring before its present evaluation in $R$.

Set $w_n=1$, $w_{n+1}=0$, and, descending from $i=n$ to $i=0$, set
\begin{equation}
 w_{i-1}=2w_i-\beta_iw_{i+1},\qquad
 w=\sum_{j=-1}^nw_ja_j,
 \label{cbi:eq-recursion}
\end{equation}
with $\beta_n=0$. Then
\[
 E^{\tau_0,\ldots,\tau_n}=Rw,
 \qquad R\longrightarrow Rw,\ c\longmapsto cw,
 \qquad Rw\longrightarrow R,\ x\longmapsto x_n
\]
are inverse coefficient maps, and
\begin{equation}
 w_j=L_{n-j}(\beta_{j+1},\ldots,\beta_{n-1})
       \quad(-1\leq j\leq n).
 \label{cbi:eq-coordinates}
\end{equation}
Define
\begin{align*}
 \rho&=w_{-1}=L_{n+1}(\beta_0,\ldots,\beta_{n-1}),&
 \sigma&=w_0=L_n(\beta_1,\ldots,\beta_{n-1}),\\
 \widehat\rho&=\widehat L_{n+1}(\beta_0,\ldots,\beta_{n-1}),&
 \widehat\sigma&=\widehat L_n(\beta_1,\ldots,\beta_{n-1}).
\end{align*}


\subsection{Parity and the exact base opens of smoothness}
Let $P_E$ and $P_V$ denote the polar matrices of $q_E$ and $q_V$ in
their displayed bases. Put
\[
 W=\prod_{k=0}^{n-1}\beta_k^{n-k},\qquad
 d_E=\begin{cases}\det P_E&n+2\text{ even},\\
                  \frac12\det P_E&n+2\text{ odd},\end{cases}
 \qquad
 d_V=\begin{cases}\det P_V&n+1\text{ even},\\
                  \frac12\det P_V&n+1\text{ odd}.\end{cases}
\]
Each odd-rank half is an integral universal polynomial, formed before
coefficient specialization, as in Theorem~\ref{oqs:thm-odd-quotient}.
Thus these definitions make sense in every characteristic. They use
the fixed determinant frames; no unnoticed sign change of a determinant
line is made.

\begin{theorem}[Smoothness and the two boundary half-continuants]
\label{pqs:thm-smoothness}
For every commutative ring $R$ and $n\geq0$,
\begin{equation}
 d_E=-W\widehat\sigma,\qquad d_V=W\widehat\rho.
 \label{pqs:eq-discriminants}
\end{equation}
The projective quadric $Z(q_E)\subset\mathbf P_{\rm lin}(E)$ is smooth
over $R$ exactly when $d_E$ is a unit. The quadric
$Z(q_V)\subset\mathbf P_{\rm lin}(V)$ is smooth exactly when $d_V$
is a unit. Their maximal base opens over which the whole restricted
morphisms are smooth are, respectively,
\begin{equation}
 D(W\widehat\sigma),\qquad D(W\widehat\rho).
 \label{pqs:eq-smooth-opens}
\end{equation}
Equivalently, every $\beta_i$ and the indicated boundary
half-continuant must be units. Both quadrics are smooth exactly when
all $\beta_i$ and $q_E(w)$ are units. For $n=0$, the infinity quadric
is empty and the ambient quadric is the disjoint union of two sections;
then $d_V=1$ and $d_E=-1$. The constructions, equations and principal
opens commute with arbitrary scalar extension and glue for marked
quadratic modules with these local bases.
\end{theorem}
~~~~

**Scope**  
What still holds: The positive full ambient determinant in the source is false as stated for its actual polar convention. The complete theorem proves both parity-sensitive maximal smoothness opens, the odd-rank radical and its quadratic value, all base changes and low-rank cases. The source53 half convention and source75 preceding unit localization remain valid at their stated scopes.

**Attribution**  
The00:27:40.859535 update synchronizes render-time flags with the already recorded actual views and creates no reading event. No historical proof/program/output was opened or executed. Check events recorded: independent re-proof; targeted proof check; used and rechecked in this run. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C72-SF\_SMOOTHNESS

## T4-IV-SF-C72-SF_BOUNDARY_VECTOR

**Documented** · Complete boundary-coordinate/minor comparison, minor relation, polar map, integral norm, projection and all coefficient/localization inverses.

Cote72 physical48,52,53,59,61,73,108; full originals and supplied transcripts

*Version*  
Complete originalPDF and supplied French; chronological revisions and actual positive/negative conventions retained

**Reading or claim**

~~~~text
\subsubsection*{The common fixed vector and the two uses of a prime}
\label{cbi:sf-boundary-vector}
The complete originals72/48,52,53,59,61,73,108 and their full French
transcriptions were read \cite{Grothendieck72BoundaryContinuantsC7}.
The backward equations on48 and52 have coefficient one on the next
unknown. This gives the fixed-vector map and its last-coordinate
inverse over every ring. The map is already part of
Theorem~\ref{ucr:thm-centralizer}; the pointwise fixed-vector statement
also occurs in the actually read Theorem68.1 of Hua
\cite[Theorem68.1, p.~347]{Hua2026}. The boundary-minor and quadratic-norm
interfaces of Theorem~\ref{cbi:thm-boundary-vector} are printed here
with their full maps.

On53 a prime marks the integral-half convention according to parity.
On61 the displayed definitions instead put
$\sigma'=L_n(\beta_0,\ldots,\beta_{n-2})$, the boundary minor at the
other end, while $\sigma=L_n(\beta_1,\ldots,\beta_{n-1})$.
We use $\sigma_{\rm head}$ and $\widehat\sigma$ and prove their actual
relationships: reversal exchanges the two boundary minors, and the
parity equations in the proof specify multiplication by two for the
integral half. The principal-submatrix inclusions and projections
make every index and determinant domain explicit.

The supplied transcript marks uncertainty in several overwritten
indices of61's dual-coordinate displays and in the zeta symbol on73.
Those uncertain glyphs are retained. The final tail lists on73 and108
also have endpoints that do not match the $n-1$-edge convention.
Formula~\eqref{cbi:eq-coordinates} supplies the exact list through
$\beta_{n-1}$ from the displayed backward equations. The later
physical108 calculation of
$q_V(s-\rho^{-1}w)=\widehat\rho\widehat\sigma/\rho^2$ agrees with
\eqref{cbi:eq-projected-norm}; it is preserved as an existing source
calculation, including its stated localization and the additional
unit restriction when taking a further orthogonal complement.

The earlier assessment already credits the backward-substitution
argument and the two boundary minors
\cite{PriorBoundaryMinorsC7}. Its reported checks for $n=1,\ldots,5$
are retained as historical metadata; no inherited proof, program or
output was opened in the present work. The current compound proof
adds the complete minor relation, inverse projections, norm identity
and arbitrary scalar-extension comparisons. Its author and separate
statement-packet checker are GPT-6 Astra (OpenAI), ChatGPT Pro mode;
Grothendieck's construction retains its human credit; Hua's project pointwise
proof retains its declared Claude Opus~5.5 authorship under Michel Hua's
direction, review and responsibility, with effort unspecified. No unspecified historical author or mode is
filled in.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The common fixed vector and the two uses of a prime}
\label{cbi:sf-boundary-vector}
The complete originals72/48,52,53,59,61,73,108 and their full French
transcriptions were read \cite{Grothendieck72BoundaryContinuantsC7}.
The backward equations on48 and52 have coefficient one on the next
unknown. This gives the fixed-vector map and its last-coordinate
inverse over every ring. The map is already part of
Theorem~\ref{ucr:thm-centralizer}; the pointwise fixed-vector statement
also occurs in the actually read Theorem68.1 of Hua
\cite[Theorem68.1, p.~347]{Hua2026}. The boundary-minor and quadratic-norm
interfaces of Theorem~\ref{cbi:thm-boundary-vector} are printed here
with their full maps.

On53 a prime marks the integral-half convention according to parity.
On61 the displayed definitions instead put
$\sigma'=L_n(\beta_0,\ldots,\beta_{n-2})$, the boundary minor at the
other end, while $\sigma=L_n(\beta_1,\ldots,\beta_{n-1})$.
We use $\sigma_{\rm head}$ and $\widehat\sigma$ and prove their actual
relationships: reversal exchanges the two boundary minors, and the
parity equations in the proof specify multiplication by two for the
integral half. The principal-submatrix inclusions and projections
make every index and determinant domain explicit.

The supplied transcript marks uncertainty in several overwritten
indices of61's dual-coordinate displays and in the zeta symbol on73.
Those uncertain glyphs are retained. The final tail lists on73 and108
also have endpoints that do not match the $n-1$-edge convention.
Formula~\eqref{cbi:eq-coordinates} supplies the exact list through
$\beta_{n-1}$ from the displayed backward equations. The later
physical108 calculation of
$q_V(s-\rho^{-1}w)=\widehat\rho\widehat\sigma/\rho^2$ agrees with
\eqref{cbi:eq-projected-norm}; it is preserved as an existing source
calculation, including its stated localization and the additional
unit restriction when taking a further orthogonal complement.

The earlier assessment already credits the backward-substitution
argument and the two boundary minors
\cite{PriorBoundaryMinorsC7}. Its reported checks for $n=1,\ldots,5$
are retained as historical metadata; no inherited proof, program or
output was opened in the present work. The current compound proof
adds the complete minor relation, inverse projections, norm identity
and arbitrary scalar-extension comparisons. Its author and separate
statement-packet checker are GPT-6 Astra (OpenAI), ChatGPT Pro mode;
Grothendieck's construction retains its human credit; Hua's project pointwise
proof retains its declared Claude Opus~5.5 authorship under Michel Hua's
direction, review and responsibility, with effort unspecified. No unspecified historical author or mode is
filled in.

For odd $r$, let $H_r\in\mathbb Z[B_1,\ldots,B_{r-1}]$ be the
integral polynomial satisfying $2H_r=L_r$, as constructed by
Theorem~\ref{awc:thm-matching-parity}. It specializes by coefficient
evaluation. This is a specified map even over rings with $2$-torsion.

\subsection{The two boundary minors and the quadratic norm}
Let $R$ be a commutative ring, $n\geq0$, and
\[
 E=Rs\oplus\bigoplus_{i=0}^nRa_i,
 \qquad a_{-1}=s,\qquad V=\bigoplus_{i=0}^nRa_i,
 \qquad \pi(s)=1,\quad\pi(V)=0.
\]
Put $q_0=1$ and $q_i=\prod_{k=0}^{i-1}\beta_k$ for $i\geq1$.
We use the ambient quadratic polynomial of
Theorem~\ref{awc:thm-ambient-invariants}:
\begin{equation}
 q_E(x)=\sum_{i=0}^nq_ix_i^2-x_{-1}x_0
           -\sum_{i=0}^{n-1}q_{i+1}x_ix_{i+1},
 \qquad q_V=q_E|_V.
 \label{cbi:eq-ambient-form}
\end{equation}
The functional $\phi_i$ has consecutive entries $1,-2,\beta_i$
on $a_{i-1},a_i,a_{i+1}$, the last entry being absent for $i=n$;
all other entries are zero. Let $\tau_i=I+a_i\phi_i$.
The already proved fixed-kernel maps in
Theorem~\ref{ucr:thm-centralizer} specialize to these reflections.
We give their complete continuant interface here.
Write
\[
 \widehat L_r=\begin{cases}L_r&r\text{ even},\\H_r&r\text{ odd}.
                  \end{cases}
\]
Every half in this notation was formed in the universal integral
polynomial ring before its present evaluation in $R$.

\begin{theorem}[Boundary coordinates of the fixed vector]
\label{cbi:thm-boundary-vector}
Set $w_n=1$, $w_{n+1}=0$, and, descending from $i=n$ to $i=0$, set
\begin{equation}
 w_{i-1}=2w_i-\beta_iw_{i+1},\qquad
 w=\sum_{j=-1}^nw_ja_j,
 \label{cbi:eq-recursion}
\end{equation}
with $\beta_n=0$. Then
\[
 E^{\tau_0,\ldots,\tau_n}=Rw,
 \qquad R\longrightarrow Rw,\ c\longmapsto cw,
 \qquad Rw\longrightarrow R,\ x\longmapsto x_n
\]
are inverse coefficient maps, and
\begin{equation}
 w_j=L_{n-j}(\beta_{j+1},\ldots,\beta_{n-1})
       \quad(-1\leq j\leq n).
 \label{cbi:eq-coordinates}
\end{equation}
Define
\begin{align*}
 \rho&=w_{-1}=L_{n+1}(\beta_0,\ldots,\beta_{n-1}),&
 \sigma&=w_0=L_n(\beta_1,\ldots,\beta_{n-1}),\\
 \widehat\rho&=\widehat L_{n+1}(\beta_0,\ldots,\beta_{n-1}),&
 \widehat\sigma&=\widehat L_n(\beta_1,\ldots,\beta_{n-1}).
\end{align*}
For $n\geq1$, the opposite-boundary and interior minors are
\[
 \sigma_{\rm head}=L_n(\beta_0,\ldots,\beta_{n-2}),
 \qquad \gamma=L_{n-1}(\beta_1,\ldots,\beta_{n-2}).
\]
They satisfy
\begin{align}
 \rho\gamma-\sigma\sigma_{\rm head}
     &=-\prod_{i=0}^{n-1}\beta_i,\label{cbi:eq-minor-relation}\\
 \rho\sigma&=2\widehat\rho\widehat\sigma,\label{cbi:eq-half-product}\\
 B_{q_E}(w,-)&=-\sigma\pi,
 &q_E(w)&=-\widehat\rho\widehat\sigma.
 \label{cbi:eq-fixed-norm}
\end{align}
For $n=0$, the same fixed-vector and norm statements use
$w=2s+a_0$, $\rho=2$, $\sigma=1$ and
$\widehat\rho=\widehat\sigma=1$, without an interior minor.
On $D(\rho)$, the projector $p=I-\rho^{-1}w\pi$ and the maps
\begin{equation}
 E\longrightarrow V\oplus R,\quad
 x\longmapsto\bigl(p(x),\pi(x)/\rho\bigr),
 \qquad (v,c)\longmapsto v+cw
 \label{cbi:eq-split}
\end{equation}
are inverse, and
\begin{equation}
 \widetilde s=p(s),\qquad
 q_V(\widetilde s)=
       \frac{\widehat\rho\widehat\sigma}{\rho^2}.
 \label{cbi:eq-projected-norm}
\end{equation}
The boundary minors are the specified principal-minor maps of
$T_{n+1}$, and reversal interchanges its two boundary minors.
All identities and inverse maps commute with arbitrary scalar
extension and with isomorphisms carrying the displayed ordered basis
to the corresponding ordered basis.
\end{theorem}
~~~~

**Evidence**

~~~~text
For odd $r$, let $H_r\in\mathbb Z[B_1,\ldots,B_{r-1}]$ be the
integral polynomial satisfying $2H_r=L_r$, as constructed by
Theorem~\ref{awc:thm-matching-parity}. It specializes by coefficient
evaluation. This is a specified map even over rings with $2$-torsion.

\subsection{The two boundary minors and the quadratic norm}
Let $R$ be a commutative ring, $n\geq0$, and
\[
 E=Rs\oplus\bigoplus_{i=0}^nRa_i,
 \qquad a_{-1}=s,\qquad V=\bigoplus_{i=0}^nRa_i,
 \qquad \pi(s)=1,\quad\pi(V)=0.
\]
Put $q_0=1$ and $q_i=\prod_{k=0}^{i-1}\beta_k$ for $i\geq1$.
We use the ambient quadratic polynomial of
Theorem~\ref{awc:thm-ambient-invariants}:
\begin{equation}
 q_E(x)=\sum_{i=0}^nq_ix_i^2-x_{-1}x_0
           -\sum_{i=0}^{n-1}q_{i+1}x_ix_{i+1},
 \qquad q_V=q_E|_V.
 \label{cbi:eq-ambient-form}
\end{equation}
The functional $\phi_i$ has consecutive entries $1,-2,\beta_i$
on $a_{i-1},a_i,a_{i+1}$, the last entry being absent for $i=n$;
all other entries are zero. Let $\tau_i=I+a_i\phi_i$.
The already proved fixed-kernel maps in
Theorem~\ref{ucr:thm-centralizer} specialize to these reflections.
We give their complete continuant interface here.
Write
\[
 \widehat L_r=\begin{cases}L_r&r\text{ even},\\H_r&r\text{ odd}.
                  \end{cases}
\]
Every half in this notation was formed in the universal integral
polynomial ring before its present evaluation in $R$.

\begin{theorem}[Boundary coordinates of the fixed vector]
\label{cbi:thm-boundary-vector}
Set $w_n=1$, $w_{n+1}=0$, and, descending from $i=n$ to $i=0$, set
\begin{equation}
 w_{i-1}=2w_i-\beta_iw_{i+1},\qquad
 w=\sum_{j=-1}^nw_ja_j,
 \label{cbi:eq-recursion}
\end{equation}
with $\beta_n=0$. Then
\[
 E^{\tau_0,\ldots,\tau_n}=Rw,
 \qquad R\longrightarrow Rw,\ c\longmapsto cw,
 \qquad Rw\longrightarrow R,\ x\longmapsto x_n
\]
are inverse coefficient maps, and
\begin{equation}
 w_j=L_{n-j}(\beta_{j+1},\ldots,\beta_{n-1})
       \quad(-1\leq j\leq n).
 \label{cbi:eq-coordinates}
\end{equation}
Define
\begin{align*}
 \rho&=w_{-1}=L_{n+1}(\beta_0,\ldots,\beta_{n-1}),&
 \sigma&=w_0=L_n(\beta_1,\ldots,\beta_{n-1}),\\
 \widehat\rho&=\widehat L_{n+1}(\beta_0,\ldots,\beta_{n-1}),&
 \widehat\sigma&=\widehat L_n(\beta_1,\ldots,\beta_{n-1}).
\end{align*}
For $n\geq1$, the opposite-boundary and interior minors are
\[
 \sigma_{\rm head}=L_n(\beta_0,\ldots,\beta_{n-2}),
 \qquad \gamma=L_{n-1}(\beta_1,\ldots,\beta_{n-2}).
\]
They satisfy
\begin{align}
 \rho\gamma-\sigma\sigma_{\rm head}
     &=-\prod_{i=0}^{n-1}\beta_i,\label{cbi:eq-minor-relation}\\
 \rho\sigma&=2\widehat\rho\widehat\sigma,\label{cbi:eq-half-product}\\
 B_{q_E}(w,-)&=-\sigma\pi,
 &q_E(w)&=-\widehat\rho\widehat\sigma.
 \label{cbi:eq-fixed-norm}
\end{align}
For $n=0$, the same fixed-vector and norm statements use
$w=2s+a_0$, $\rho=2$, $\sigma=1$ and
$\widehat\rho=\widehat\sigma=1$, without an interior minor.
On $D(\rho)$, the projector $p=I-\rho^{-1}w\pi$ and the maps
\begin{equation}
 E\longrightarrow V\oplus R,\quad
 x\longmapsto\bigl(p(x),\pi(x)/\rho\bigr),
 \qquad (v,c)\longmapsto v+cw
 \label{cbi:eq-split}
\end{equation}
are inverse, and
\begin{equation}
 \widetilde s=p(s),\qquad
 q_V(\widetilde s)=
       \frac{\widehat\rho\widehat\sigma}{\rho^2}.
 \label{cbi:eq-projected-norm}
\end{equation}
The boundary minors are the specified principal-minor maps of
$T_{n+1}$, and reversal interchanges its two boundary minors.
All identities and inverse maps commute with arbitrary scalar
extension and with isomorphisms carrying the displayed ordered basis
to the corresponding ordered basis.
\end{theorem}
~~~~

**Scope**  
What still holds: The boundary-vector theorem proves every coordinate/minor map, the opposite-boundary relation, exact polar map, integral norm and inverse localized projection over every ring. The earlier centralizer fixed-vector and continuant/matching results are explicit reused inputs, with their full chronology retained.

**Attribution**  
The00:27:40.859535 update synchronizes render-time flags with the already recorded actual views and creates no reading event. No historical proof/program/output was opened or executed. Check events recorded: independent re-proof; targeted proof check; used and rechecked in this run. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C72-SF\_BOUNDARY\_VECTOR

## T4-IV-SF-C72-SF_SHIFT

**Documented** · Exact reversal/parity reuse plus affine substitution, localized product and half-specialization witnesses.

Cote72 physical49,50,51,52,53,54,55,61; full originals and supplied transcripts

*Version*  
Complete originalPDF and supplied French; chronological revisions and actual positive/negative conventions retained

**Reading or claim**

~~~~text
\subsubsection*{Reversal and the factors in the shifted product}
\label{cbi:sf-shift}
The full originals of cote72, physical49--55 and61, and their full
supplied French transcriptions were read
\cite{Grothendieck72ShiftReversalC7}. On physical50 the equality
$B_i=B_i'+4$ is followed by the working adjacent relations
$B_i'B_{i+1}'=0$. The displayed product of $(2-B_i/2)$ then has
right side $(-1)^n/2^n$. Both that sign and that power of two are
visibly present. The product of the shifted variables is absent.
Equation~\eqref{cbi:eq-shift-localized} gives the exact substitution.
For instance $n=2$ and $B_1=B_2=B_3=4$ over $\mathbb Q$ satisfy
the displayed adjacent shifted relations, but the left product is zero
and the printed scalar right side is $1/4$. Thus those working
relations do not supply the missing factor.

The earlier assessment describes the sign and power of two as omitted
\cite{PriorShiftedContinuantsC7}. That characterization is not repeated
as an observation of the original: the current full image and supplied
transcript agree that both are present. The bounded correction here
is the missing shifted product. The reciprocal polynomial substitutions
$B_i\leftrightarrow B_i'+4$ and their localization maps prove precisely
what changes. They leave the source's cancelled computations and
uncertain intermediate coefficients visible in its documentary scope.

The reversal note on50 writes $L_{n-1}$ with a list of $n-1$
arguments, and the top line of61 changes the subscript from
$L_{j-i+2}$ to $L_{j-i+1}$ when reversing the same list. In the fixed
matrix convention $L_r$ has $r-1$ edge arguments; the involutions
$J_r$ and $B_i\mapsto B_{r-i}$ in
\S\ref{cbi:subsec-reversal} give the precise comparison with the same
$r$ on both sides. The integral-half polynomial is the one already
proved in Theorem~\ref{awc:thm-matching-parity}; its value after
reduction is specified by that evaluation map, as the printed
$H_3(0,1)$ example demonstrates. No new all-rank matching or divisibility
event is assigned to this reuse.

The earlier record reports exact computations in its existing
\texttt{check72.py} and output for path sizes through six in runs
$n=1,\ldots,5$. Neither the program, its output, the inherited
\texttt{checks72.md} proof nor its literature audit was opened or
rerun for this block. Those reported events remain historical.
The present bounded substitutions and source-image comparison are by
GPT-6 Astra (OpenAI), ChatGPT Pro mode. Grothendieck's matrices and
reversal construction, the earlier assessment, and the human continuant
input cited by the retained theorems keep their respective credits.
The supplied record gives no individual historical author, model or
mode for this assessment.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{Reversal and the factors in the shifted product}
\label{cbi:sf-shift}
The full originals of cote72, physical49--55 and61, and their full
supplied French transcriptions were read
\cite{Grothendieck72ShiftReversalC7}. On physical50 the equality
$B_i=B_i'+4$ is followed by the working adjacent relations
$B_i'B_{i+1}'=0$. The displayed product of $(2-B_i/2)$ then has
right side $(-1)^n/2^n$. Both that sign and that power of two are
visibly present. The product of the shifted variables is absent.
Equation~\eqref{cbi:eq-shift-localized} gives the exact substitution.
For instance $n=2$ and $B_1=B_2=B_3=4$ over $\mathbb Q$ satisfy
the displayed adjacent shifted relations, but the left product is zero
and the printed scalar right side is $1/4$. Thus those working
relations do not supply the missing factor.

The earlier assessment describes the sign and power of two as omitted
\cite{PriorShiftedContinuantsC7}. That characterization is not repeated
as an observation of the original: the current full image and supplied
transcript agree that both are present. The bounded correction here
is the missing shifted product. The reciprocal polynomial substitutions
$B_i\leftrightarrow B_i'+4$ and their localization maps prove precisely
what changes. They leave the source's cancelled computations and
uncertain intermediate coefficients visible in its documentary scope.

The reversal note on50 writes $L_{n-1}$ with a list of $n-1$
arguments, and the top line of61 changes the subscript from
$L_{j-i+2}$ to $L_{j-i+1}$ when reversing the same list. In the fixed
matrix convention $L_r$ has $r-1$ edge arguments; the involutions
$J_r$ and $B_i\mapsto B_{r-i}$ in
\S\ref{cbi:subsec-reversal} give the precise comparison with the same
$r$ on both sides. The integral-half polynomial is the one already
proved in Theorem~\ref{awc:thm-matching-parity}; its value after
reduction is specified by that evaluation map, as the printed
$H_3(0,1)$ example demonstrates. No new all-rank matching or divisibility
event is assigned to this reuse.

The earlier record reports exact computations in its existing
\texttt{check72.py} and output for path sizes through six in runs
$n=1,\ldots,5$. Neither the program, its output, the inherited
\texttt{checks72.md} proof nor its literature audit was opened or
rerun for this block. Those reported events remain historical.
The present bounded substitutions and source-image comparison are by
GPT-6 Astra (OpenAI), ChatGPT Pro mode. Grothendieck's matrices and
reversal construction, the earlier assessment, and the human continuant
input cited by the retained theorems keep their respective credits.
The supplied record gives no individual historical author, model or
mode for this assessment.

\subsection{The reversal and shifted-product interfaces}
\label{cbi:subsec-reversal}
Let $T_r(B_1,\ldots,B_{r-1})$ have diagonal $2$, lower adjacent entries
$-1$ and upper adjacent entries $-B_i$, and write $L_r=\det T_r$.
As before, $L_0=1$, $L_1=2$. If $J_r$ reverses the ordered basis, then
\[
 T_r(B_{r-1},\ldots,B_1)=J_rT_r(B_1,\ldots,B_{r-1})^tJ_r,
 \qquad J_r^2=I.
\]
The entry at $(i,i+1)$ on the right is $-B_{r-i}$, and the entry
at $(i+1,i)$ is $-1$; the diagonal is unchanged. This verifies the
comparison and its inverse entry by entry. Taking determinants gives
exactly the reversal already proved in
Theorem~\ref{awc:thm-weighted-continuants}. On its matching formula the
same map is $J\mapsto\{r-j:j\in J\}$: distinct nonadjacent edges stay
nonadjacent, and applying it twice recovers every edge. Thus no new
matching theorem is needed here.

The affine coefficient change and its inverse are
\[
 B_i=B_i'+4,\qquad B_i'=B_i-4.
\]
Substitution gives inverse homomorphisms between the two polynomial
rings over $\mathbb Z$. Consequently, for $m\geq0$,
\begin{equation}
 \prod_{i=1}^m(4-B_i)=(-1)^m\prod_{i=1}^mB_i'.
 \label{cbi:eq-shift-integral}
\end{equation}
Each factor on the left is $-B_i'$, which proves the identity,
including the empty product. On the localization where $2$ is a unit,
it is equivalently
\begin{equation}
 \prod_{i=1}^m\left(2-\frac{B_i}{2}\right)
   =\frac{(-1)^m}{2^m}\prod_{i=1}^mB_i'.
 \label{cbi:eq-shift-localized}
\end{equation}
The localization map sends $f/2^j$ to $f(B)/2^j$; its inverse in the
changed variables substitutes $B_i'+4$ for $B_i$. Both composites are
the identity on the coefficient generators and $2^{-1}$.
For $m=1$ and $B_1=4$ over $\mathbb Q$, the left side is zero,
whereas the expression $-1/2$ obtained by dropping the shifted factor
is nonzero. The source-stage comparison is recorded on
p.~\pageref{cbi:sf-shift}; the visible sign and power of two in the
original are retained.

For odd $r$, let $H_r\in\mathbb Z[B_1,\ldots,B_{r-1}]$ be the
integral polynomial satisfying $2H_r=L_r$, as constructed by
Theorem~\ref{awc:thm-matching-parity}. It specializes by coefficient
evaluation. This is a specified map even over rings with $2$-torsion.
For example,
\[
 H_3=4-B_1-B_2,
 \qquad H_3(0,1)=1\quad\hbox{in }\mathbb F_2,
 \qquad L_3(0,1)=0.
\]
In that field both $0$ and $1$ solve $2h=L_3(0,1)$, while evaluation
of the integral polynomial selects $1$. Thus the exact map used here
is evaluation of $H_r$, with no cancellation of $2$ in the target
ring. All the preceding polynomial substitutions commute with every
coefficient homomorphism.
~~~~

**Evidence**

~~~~text
\subsection{The reversal and shifted-product interfaces}
\label{cbi:subsec-reversal}
Let $T_r(B_1,\ldots,B_{r-1})$ have diagonal $2$, lower adjacent entries
$-1$ and upper adjacent entries $-B_i$, and write $L_r=\det T_r$.
As before, $L_0=1$, $L_1=2$. If $J_r$ reverses the ordered basis, then
\[
 T_r(B_{r-1},\ldots,B_1)=J_rT_r(B_1,\ldots,B_{r-1})^tJ_r,
 \qquad J_r^2=I.
\]
The entry at $(i,i+1)$ on the right is $-B_{r-i}$, and the entry
at $(i+1,i)$ is $-1$; the diagonal is unchanged. This verifies the
comparison and its inverse entry by entry. Taking determinants gives
exactly the reversal already proved in
Theorem~\ref{awc:thm-weighted-continuants}. On its matching formula the
same map is $J\mapsto\{r-j:j\in J\}$: distinct nonadjacent edges stay
nonadjacent, and applying it twice recovers every edge. Thus no new
matching theorem is needed here.

The affine coefficient change and its inverse are
\[
 B_i=B_i'+4,\qquad B_i'=B_i-4.
\]
Substitution gives inverse homomorphisms between the two polynomial
rings over $\mathbb Z$. Consequently, for $m\geq0$,
\begin{equation}
 \prod_{i=1}^m(4-B_i)=(-1)^m\prod_{i=1}^mB_i'.
 \label{cbi:eq-shift-integral}
\end{equation}
Each factor on the left is $-B_i'$, which proves the identity,
including the empty product. On the localization where $2$ is a unit,
it is equivalently
\begin{equation}
 \prod_{i=1}^m\left(2-\frac{B_i}{2}\right)
   =\frac{(-1)^m}{2^m}\prod_{i=1}^mB_i'.
 \label{cbi:eq-shift-localized}
\end{equation}
The localization map sends $f/2^j$ to $f(B)/2^j$; its inverse in the
changed variables substitutes $B_i'+4$ for $B_i$. Both composites are
the identity on the coefficient generators and $2^{-1}$.
For $m=1$ and $B_1=4$ over $\mathbb Q$, the left side is zero,
whereas the expression $-1/2$ obtained by dropping the shifted factor
is nonzero. The source-stage comparison is recorded on
p.~\pageref{cbi:sf-shift}; the visible sign and power of two in the
original are retained.

For odd $r$, let $H_r\in\mathbb Z[B_1,\ldots,B_{r-1}]$ be the
integral polynomial satisfying $2H_r=L_r$, as constructed by
Theorem~\ref{awc:thm-matching-parity}. It specializes by coefficient
evaluation. This is a specified map even over rings with $2$-torsion.
For example,
\[
 H_3=4-B_1-B_2,
 \qquad H_3(0,1)=1\quad\hbox{in }\mathbb F_2,
 \qquad L_3(0,1)=0.
\]
In that field both $0$ and $1$ solve $2h=L_3(0,1)$, while evaluation
of the integral polynomial selects $1$. Thus the exact map used here
is evaluation of $H_r$, with no cancellation of $2$ in the target
ring. All the preceding polynomial substitutions commute with every
coefficient homomorphism.
~~~~

**Scope**  
What still holds: The literal shifted product is false as stated without its shifted-variable factors. The image visibly retains the sign and power of two, correcting the older description of the omitted factors. Exact reversal/parity inputs are reused through inverse affine/localization substitutions and the integral-half evaluation; no new formal or all-rank cold proof.

**Attribution**  
The00:27:40.859535 update synchronizes render-time flags with the already recorded actual views and creates no reading event. No historical proof/program/output was opened or executed. Check events recorded: targeted proof check; used and rechecked in this run. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C72-SF\_SHIFT
