# Alexander Grothendieck, Montpellier manuscript; separately identified supplied dossier

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented

## T4-IV-SF-C71-ORIGINAL268

**Documented** · missing-density counterexample and complete corrected equivalence

Physical pages 10; archive folios one less

*Version*  
Complete primaryPDF; exact source stages and bounded human/index scopes retained

**Reading or claim**

~~~~text
\subsubsection*{The omitted density and the local-closedness criterion}
\label{rop:sf-regular-complements}
Cote 71, physical page 10, archive page 9, lists conditions on open
$U,V$ beginning with $U=X\setminus\overline V$ and its symmetric
companion. Its fourth line equates the two boundaries with
$\overline U\cap\overline V$, without a density clause. The second
part considers $X\setminus O$ for $O$ relatively open in a closed $K$
\cite{Grothendieck71RegularOpensC7}.

The earlier record already isolates the missing density and supplies
the correct local-closedness interpretation. It retains an uncertain
item number $2\mid3$, the phi-shaped empty-set sign, and the written
ambient $X$; the reported supplied TeX chooses 3 and expands the wording
\cite{PriorRegularOpenConditionsC7}. The original image was read here,
but the full local cote71 transcript was unavailable. The unresolved
number is therefore not silently replaced by the reported TeX choice.

Theorem~\ref{rop:thm-regular-local-closed} proves equivalence after
adding exactly $\overline{U\cup V}=X$ to the fourth condition. The
following discrete example has $X=\{0,1,2\}$, $U=\{0\}$ and
$V=\{1\}$: both boundaries and the intersection of closures are empty,
whereas the point $2$ lies outside the closure of their union. It also
lies in $X\setminus\overline V$ and not in $U$, giving the precise
failure of the first comparison. For the other source assertion, the
identity maps in \eqref{rop:eq-relative-closures} and
\eqref{rop:eq-locally-closed} prove the equivalence with closedness of
$O\cap\partial K$. All maps and boundary cases are printed in the
proof. This completion is by GPT-6 Astra (OpenAI), ChatGPT Pro mode;
the missing-density observation is credited to the supplied earlier
record as well as being verified by the explicit example here.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The omitted density and the local-closedness criterion}
\label{rop:sf-regular-complements}
Cote 71, physical page 10, archive page 9, lists conditions on open
$U,V$ beginning with $U=X\setminus\overline V$ and its symmetric
companion. Its fourth line equates the two boundaries with
$\overline U\cap\overline V$, without a density clause. The second
part considers $X\setminus O$ for $O$ relatively open in a closed $K$
\cite{Grothendieck71RegularOpensC7}.

The earlier record already isolates the missing density and supplies
the correct local-closedness interpretation. It retains an uncertain
item number $2\mid3$, the phi-shaped empty-set sign, and the written
ambient $X$; the reported supplied TeX chooses 3 and expands the wording
\cite{PriorRegularOpenConditionsC7}. The original image was read here,
but the full local cote71 transcript was unavailable. The unresolved
number is therefore not silently replaced by the reported TeX choice.

Theorem~\ref{rop:thm-regular-local-closed} proves equivalence after
adding exactly $\overline{U\cup V}=X$ to the fourth condition. The
following discrete example has $X=\{0,1,2\}$, $U=\{0\}$ and
$V=\{1\}$: both boundaries and the intersection of closures are empty,
whereas the point $2$ lies outside the closure of their union. It also
lies in $X\setminus\overline V$ and not in $U$, giving the precise
failure of the first comparison. For the other source assertion, the
identity maps in \eqref{rop:eq-relative-closures} and
\eqref{rop:eq-locally-closed} prove the equivalence with closedness of
$O\cap\partial K$. All maps and boundary cases are printed in the
proof. This completion is by GPT-6 Astra (OpenAI), ChatGPT Pro mode;
the missing-density observation is credited to the supplied earlier
record as well as being verified by the explicit example here.

\begin{theorem}[Complementary regular opens and local closedness]
\label{rop:thm-regular-local-closed}
Let $X$ be a topological space and $U,V\subset X$ open. The following
four conditions are equivalent:
\begin{enumerate}
\item $U=X\setminus\overline V$ and $V=X\setminus\overline U$;
\item $U\cap V=\varnothing$ and
$X\setminus(U\cup V)\subset\overline U\cap\overline V$;
\item $U\cap V=\varnothing$, $\overline{U\cup V}=X$ and
$\partial U=\partial V$;
\item $\overline U\cap\overline V=\partial U=\partial V$ and
$\overline{U\cup V}=X$.
\end{enumerate}
Under these conditions the inclusion in (2) is an equality. For a fixed
open $U$, such a $V$ exists exactly when
$U=\operatorname{Int}_X\overline U$; it is uniquely
$V=X\setminus\overline U$. Thus, writing $\mathcal R(X)$ for regular
open subsets and $\mathcal C(X)$ for the ordered pairs in (1), the maps
\[
 \mathcal R(X)\longrightarrow\mathcal C(X),\quad
 U\longmapsto(U,X\setminus\overline U),
 \qquad (U,V)\longmapsto U
\]
are inverse bijections. On $\mathcal R(X)$, the map
$U\mapsto X\setminus\overline U$ is an involution, corresponding
to interchanging the two members of a pair. For this prescribed $V$,
density in the closed subspace $X\setminus U$ is equivalent to
$U=\operatorname{Int}_X\overline U$.

Now let $K\subset X$ be closed, let $O\subset K$ be relatively open,
and put
\[
 A=X\setminus O,\qquad B=O\cap\partial_XK.
\]
Then
\begin{equation}
 \operatorname{Int}_X O=O\cap\operatorname{Int}_XK,
 \qquad \overline A=A\amalg B\quad\hbox{as sets}.
 \label{rop:eq-relative-closures}
\end{equation}
The subspace $A$ is locally closed exactly when $B$ is closed in $X$,
equivalently when it is closed in $\partial_XK$. In that case the
identity map gives the exact subspace identification
\begin{equation}
 A=\overline A\cap(X\setminus B).
 \label{rop:eq-locally-closed}
\end{equation}
All these correspondences transport by homeomorphisms and restrict to
open subsets by the maps specified in the proof.
\end{theorem}
~~~~

**Evidence**

~~~~text
\begin{theorem}[Complementary regular opens and local closedness]
\label{rop:thm-regular-local-closed}
Let $X$ be a topological space and $U,V\subset X$ open. The following
four conditions are equivalent:
\begin{enumerate}
\item $U=X\setminus\overline V$ and $V=X\setminus\overline U$;
\item $U\cap V=\varnothing$ and
$X\setminus(U\cup V)\subset\overline U\cap\overline V$;
\item $U\cap V=\varnothing$, $\overline{U\cup V}=X$ and
$\partial U=\partial V$;
\item $\overline U\cap\overline V=\partial U=\partial V$ and
$\overline{U\cup V}=X$.
\end{enumerate}
Under these conditions the inclusion in (2) is an equality. For a fixed
open $U$, such a $V$ exists exactly when
$U=\operatorname{Int}_X\overline U$; it is uniquely
$V=X\setminus\overline U$. Thus, writing $\mathcal R(X)$ for regular
open subsets and $\mathcal C(X)$ for the ordered pairs in (1), the maps
\[
 \mathcal R(X)\longrightarrow\mathcal C(X),\quad
 U\longmapsto(U,X\setminus\overline U),
 \qquad (U,V)\longmapsto U
\]
are inverse bijections. On $\mathcal R(X)$, the map
$U\mapsto X\setminus\overline U$ is an involution, corresponding
to interchanging the two members of a pair. For this prescribed $V$,
density in the closed subspace $X\setminus U$ is equivalent to
$U=\operatorname{Int}_X\overline U$.

Now let $K\subset X$ be closed, let $O\subset K$ be relatively open,
and put
\[
 A=X\setminus O,\qquad B=O\cap\partial_XK.
\]
Then
\begin{equation}
 \operatorname{Int}_X O=O\cap\operatorname{Int}_XK,
 \qquad \overline A=A\amalg B\quad\hbox{as sets}.
 \label{rop:eq-relative-closures}
\end{equation}
The subspace $A$ is locally closed exactly when $B$ is closed in $X$,
equivalently when it is closed in $\partial_XK$. In that case the
identity map gives the exact subspace identification
\begin{equation}
 A=\overline A\cap(X\setminus B).
 \label{rop:eq-locally-closed}
\end{equation}
All these correspondences transport by homeomorphisms and restrict to
open subsets by the maps specified in the proof.
\end{theorem}
~~~~

**Scope**

~~~~text
What still holds: The regular-complement theorem proves the four equivalent conditions with the missing density term \(\overline{U\cup V}=X\), the exact partner involution, and the local-closedness criterion \(X\setminus O=\overline{X\setminus O}\cap(X\setminus(O\cap\partial K))\), with inverse maps, open restrictions and empty cases. The literal fourth condition is refuted by the displayed three-point example.
~~~~

**Attribution**  
The complete local71 transcript was unavailable and unread; the exact index reports retain the uncertain item number. Check events recorded: independent re-proof; targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C71-ORIGINAL268

## T4-IV-SF-C72-ORIGINAL269

**Documented** · known normalized classification with exact scalar and prefix comparisons

Physical pages 14,15,16,92,93,97,98,99,100,103; archive folios one less

*Version*  
Complete primaryPDF; exact source stages and bounded human/index scopes retained

**Reading or claim**

~~~~text
\subsubsection*{The full-basis model and its two scalar conventions}
\label{pin:sf-rigid-model}
Grothendieck's cote72 gives the parameter count in the margin of physical
page14, the normalized pairings on16, and later linear criteria and
coordinate calculations on92--93 and97--100. Page103 strengthens the
basis requirement. The selected statement retains a complete basis;
its operators have the displayed rank-one factorizations and only the
specified distant commutations \cite{Grothendieck72PinnedModelsC7}.
The earlier assessment, dated 26 November 2026, already assigns the
normalized classification to Hua's exact result
\cite{PriorNormalizedPinnedModelC7}.

Hua's Theorems68.4--68.5 and their supplied prose arguments were read
in the primary PDF extraction, printed p.~348. They give the basis
criterion and normalized classification used here
\cite[Theorems68.4--68.5, p.~348]{Hua2026}. Adjacent statements and the
formalization-scope paragraph were exposed by the same retrieval.
No Lean execution or actual Hua PDF-image inspection is claimed.
Theorem~\ref{pin:thm-rigid-model} prints the maps, inverse arrows and
scalar extensions in full.

The symbol called $\lambda_i$ in the chain product on physical97 has
the value $\nu_i=\psi_0(s_0)\prod_{j=1}^i\psi_j(v_{j-1})$ in the
notation of \eqref{pin:eq-factorization-rescaling}. Its normalized
value is $1$. The diagonal parameter is instead
$1+\psi_i(v_i)$, as in the earlier matrix convention. The unit
$t_i=\psi_i(s_i)$ and the two inverse rescalings in that equation
prove the exact comparison; they do not identify the two scalar values.

The displayed prefix on physical97, formula14, stops at $s_{i-1}$,
although the member indexed $i$ has rank $i+1$. The complete basis maps
in \eqref{pin:eq-basis-transition} give the corrected prefix
$\operatorname{span}(s_0,\ldots,s_i)$ and its coefficient inverse.
Already at $i=0$ over a nonzero ring, the printed shorter list is empty,
whereas the marked member contains the unimodular vector $s_0$.
This is the bounded index correction used in the reader proof.

The cancelled argument on93 remains a cancelled source stage. Primes
and dual signs on15, and overwritten indices in the later criteria,
are retained as source uncertainties where the literal choice is not
settled. Physical17 displays both a threshold $n\geq2$ and a nearby
exception reading $n=2$. No projective-category theorem is selected
from those inconsistent threshold annotations. The proved groupoid has
the specified linear module, global complete basis and marked arrows.
The original construction and the AI-produced project classification receive their
separate credits above; the complete printed proof and inverse-map expansion
are by GPT-6 Astra (OpenAI), ChatGPT Pro mode.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The full-basis model and its two scalar conventions}
\label{pin:sf-rigid-model}
Grothendieck's cote72 gives the parameter count in the margin of physical
page14, the normalized pairings on16, and later linear criteria and
coordinate calculations on92--93 and97--100. Page103 strengthens the
basis requirement. The selected statement retains a complete basis;
its operators have the displayed rank-one factorizations and only the
specified distant commutations \cite{Grothendieck72PinnedModelsC7}.
The earlier assessment, dated 26 November 2026, already assigns the
normalized classification to Hua's exact result
\cite{PriorNormalizedPinnedModelC7}.

Hua's Theorems68.4--68.5 and their supplied prose arguments were read
in the primary PDF extraction, printed p.~348. They give the basis
criterion and normalized classification used here
\cite[Theorems68.4--68.5, p.~348]{Hua2026}. Adjacent statements and the
formalization-scope paragraph were exposed by the same retrieval.
No Lean execution or actual Hua PDF-image inspection is claimed.
Theorem~\ref{pin:thm-rigid-model} prints the maps, inverse arrows and
scalar extensions in full.

The symbol called $\lambda_i$ in the chain product on physical97 has
the value $\nu_i=\psi_0(s_0)\prod_{j=1}^i\psi_j(v_{j-1})$ in the
notation of \eqref{pin:eq-factorization-rescaling}. Its normalized
value is $1$. The diagonal parameter is instead
$1+\psi_i(v_i)$, as in the earlier matrix convention. The unit
$t_i=\psi_i(s_i)$ and the two inverse rescalings in that equation
prove the exact comparison; they do not identify the two scalar values.

The displayed prefix on physical97, formula14, stops at $s_{i-1}$,
although the member indexed $i$ has rank $i+1$. The complete basis maps
in \eqref{pin:eq-basis-transition} give the corrected prefix
$\operatorname{span}(s_0,\ldots,s_i)$ and its coefficient inverse.
Already at $i=0$ over a nonzero ring, the printed shorter list is empty,
whereas the marked member contains the unimodular vector $s_0$.
This is the bounded index correction used in the reader proof.

The cancelled argument on93 remains a cancelled source stage. Primes
and dual signs on15, and overwritten indices in the later criteria,
are retained as source uncertainties where the literal choice is not
settled. Physical17 displays both a threshold $n\geq2$ and a nearby
exception reading $n=2$. No projective-category theorem is selected
from those inconsistent threshold annotations. The proved groupoid has
the specified linear module, global complete basis and marked arrows.
The original construction and the AI-produced project classification receive their
separate credits above; the complete printed proof and inverse-map expansion
are by GPT-6 Astra (OpenAI), ChatGPT Pro mode.

Fix $n\ge0$. A \emph{pinned full-basis object} over $R$ consists of
\[
 (E,s_0,\tau_0,\ldots,\tau_n)
\]
with $E$ free of rank $n+2$ and $\tau_i\in\operatorname{Aut}_R(E)$.
For each $i$, the image of $\tau_i-I$ must be contained in a locally
direct rank-one submodule of $E$. The remaining conditions are
\begin{align}
 \tau_i\tau_j&=\tau_j\tau_i&&(|i-j|>1),\\
 \tau_js_0&=s_0&&(j>0),\\
 s_{i+1}&=\tau_i s_i&&(0\le i\le n),
 \label{pin:eq-object}
\end{align}
and $(s_0,\ldots,s_{n+1})$ must be a complete basis of $E$.
An arrow is an $R$-linear isomorphism carrying the distinguished vector
to the distinguished vector and intertwining every operator.
There is no adjacent Coxeter-order relation in this definition.

\begin{theorem}[The rigid pinned model]
\label{pin:thm-rigid-model}
Put $a_i=s_{i+1}-s_i$ and $a_{-1}=s_0$. Every pinned full-basis object
has the canonical basis $(s_0,a_0,\ldots,a_n)$ and unique functionals
$\phi_i:E\to R$ with
\[
 \tau_i=I+a_i\phi_i.
\]
There are unique $\lambda_i\in R^\times$ and $\beta_i\in R$ such that
\begin{align}
 \phi_i(a_{i-1})&=1,&
 \phi_i(a_i)&=\lambda_i-1,\\
 \phi_i(a_{i+1})&=\beta_i&&(i<n),
 \label{pin:eq-normalized-pairings}
\end{align}
and every other pairing with this canonical basis is zero.
Conversely these formulas on $R^{n+2}$ construct every pinned
full-basis object. The groupoid is equivalent to the discrete groupoid
\[
 (R^\times)^{n+1}\times R^n.
\]
The isomorphism from a coordinate model to an object with its parameters
is unique as a marked isomorphism. The actual operator inverse and
determinant are
\begin{equation}
 \tau_i^{-1}=I-\lambda_i^{-1}a_i\phi_i,
 \qquad \det\tau_i=\lambda_i.
 \label{pin:eq-operator-inverse}
\end{equation}
The parameter functor is represented by
\[
 \operatorname{Spec}\mathbb Z[
 \lambda_0^{\pm1},\ldots,\lambda_n^{\pm1},
 \beta_0,\ldots,\beta_{n-1}].
\]
All correspondences and inverse maps commute with arbitrary scalar
extension. They also give the same classification on schemes for the
objects equipped with the displayed complete global basis.
\end{theorem}
~~~~

**Evidence**

~~~~text
Fix $n\ge0$. A \emph{pinned full-basis object} over $R$ consists of
\[
 (E,s_0,\tau_0,\ldots,\tau_n)
\]
with $E$ free of rank $n+2$ and $\tau_i\in\operatorname{Aut}_R(E)$.
For each $i$, the image of $\tau_i-I$ must be contained in a locally
direct rank-one submodule of $E$. The remaining conditions are
\begin{align}
 \tau_i\tau_j&=\tau_j\tau_i&&(|i-j|>1),\\
 \tau_js_0&=s_0&&(j>0),\\
 s_{i+1}&=\tau_i s_i&&(0\le i\le n),
 \label{pin:eq-object}
\end{align}
and $(s_0,\ldots,s_{n+1})$ must be a complete basis of $E$.
An arrow is an $R$-linear isomorphism carrying the distinguished vector
to the distinguished vector and intertwining every operator.
There is no adjacent Coxeter-order relation in this definition.

\begin{theorem}[The rigid pinned model]
\label{pin:thm-rigid-model}
Put $a_i=s_{i+1}-s_i$ and $a_{-1}=s_0$. Every pinned full-basis object
has the canonical basis $(s_0,a_0,\ldots,a_n)$ and unique functionals
$\phi_i:E\to R$ with
\[
 \tau_i=I+a_i\phi_i.
\]
There are unique $\lambda_i\in R^\times$ and $\beta_i\in R$ such that
\begin{align}
 \phi_i(a_{i-1})&=1,&
 \phi_i(a_i)&=\lambda_i-1,\\
 \phi_i(a_{i+1})&=\beta_i&&(i<n),
 \label{pin:eq-normalized-pairings}
\end{align}
and every other pairing with this canonical basis is zero.
Conversely these formulas on $R^{n+2}$ construct every pinned
full-basis object. The groupoid is equivalent to the discrete groupoid
\[
 (R^\times)^{n+1}\times R^n.
\]
The isomorphism from a coordinate model to an object with its parameters
is unique as a marked isomorphism. The actual operator inverse and
determinant are
\begin{equation}
 \tau_i^{-1}=I-\lambda_i^{-1}a_i\phi_i,
 \qquad \det\tau_i=\lambda_i.
 \label{pin:eq-operator-inverse}
\end{equation}
The parameter functor is represented by
\[
 \operatorname{Spec}\mathbb Z[
 \lambda_0^{\pm1},\ldots,\lambda_n^{\pm1},
 \beta_0,\ldots,\beta_{n-1}].
\]
All correspondences and inverse maps commute with arbitrary scalar
extension. They also give the same classification on schemes for the
objects equipped with the displayed complete global basis.
\end{theorem}
~~~~

**Scope**

~~~~text
What still holds: The pinned full-basis theorem proves the exact marked groupoid classification by \((R^\times)^{n+1}\times R^n\), the inverse basis/operator maps, the two distinct scalar conventions and all base changes. The exact AI-produced project classification was actually read in Hua68.5; no adjacent Coxeter relation or unmarked projective-form classification is asserted.
~~~~

**Attribution**  
No actual HuaPDF image or Lean execution claimed. Check events recorded: independent re-proof; targeted proof check; used and rechecked in this run. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C72-ORIGINAL269

## T4-IV-SF-C72-ORIGINAL270

**Documented** · proved fixed-model pencil with corrected labels and retained source uncertainty

Physical pages 3,14,16,17,74,85,86,87,88,93,97,98,99,100; archive folios one less

*Version*  
Complete primaryPDF; exact source stages and bounded human/index scopes retained

**Reading or claim**

~~~~text
\subsubsection*{The admissible pencil and the interchanged labels}
\label{pin:sf-flag-pencils}
Cote72 develops flags on physical3,14,16--17 and74, then gives the
later reconstruction on85--88 and93,97--100. The later pencil has two
excluded sections. Its correct submodule identities in the fixed
normalized model are precisely
\[
 Y_{i-1}+Rc=Z_{i+1}\cap D,\qquad
 Y_{i-1}+Rd=Z_{i+1}\cap C.
\]
The proof of Theorem~\ref{pin:thm-flag-pencils} derives them from the
quotient functionals $\eta_C(x)=x_{-1}$ and
$\eta_D(x)=x_{-1}+\kappa x_n$, with explicit inverse coordinate maps
\cite{Grothendieck72FlagPencilsC7}.

Physical87 interchanges $C$ and $D$ in the lower displayed comparisons.
On88 the first comparison is rewritten with $D$, while the final
$D\mid C$ glyph remains uncertain in the supplied transcription and
in the source-stage record. That uncertainty is preserved, rather than
reported as a definite second printed error. The rational example
following the theorem has $d=-a_0+a_1$ and
$c=s_0-a_0+a_1$: its $s_0$-coefficient proves $c\notin C$, and
$\eta_D(d)=-1$ proves $d\notin D$. Thus the exact two labels follow
from the maps, independently of the unsettled final glyph
\cite{PriorFlagPencilsC7}.

The last margin on88 starts its displayed span for $D$ with $h_1$,
whereas the preceding definition uses $Y_{n-1}$, whose generators
start with $h_0$. In the same $n=1$ example, omitting $a_0$ leaves
$Rc$, while $D=Ra_0\oplus Rc$; comparison of the $s_0$- and
$a_0$-coefficients proves $a_0\notin Rc$. The reader definition
therefore retains every generator of $Y_{n-1}$, with the direct-sum
inverse printed in the proof. The opposite containment sign in an
earlier line on74 is also not used as a pinning hypothesis: the
normalized map gives $\phi_{i+1}(a_i)=1$, so $Ra_i$ cannot be contained
in $H_{i+1}$ over a nonzero ring. This states the exact map at the
selected scope, without silently changing that earlier line.

The fully proved statement concerns the fixed marked linear model.
It recovers a flag from a pencil member indexed $0\leq j\leq n$;
the constant final member $E$ is outside that pencil range. It proves
the all-base normalization and the two Cartier-section complement,
including nilpotents and coincident sections. The broader earlier
suggestion of unrestricted replacement is repaired by the displayed
open condition: at the explicit value $z=1$ in the example,
$1+\kappa z=0$ and $\tau_0$ fixes the proposed initial line.
The arbitrary replacement thus fails by its actual operator action.
No claim about arbitrary unmarked projective forms is inferred.
Grothendieck's reconstruction and the earlier source comparison are
credited above; the complete inverse-map proof at this precise scope
is by GPT-6 Astra (OpenAI), ChatGPT Pro mode.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The admissible pencil and the interchanged labels}
\label{pin:sf-flag-pencils}
Cote72 develops flags on physical3,14,16--17 and74, then gives the
later reconstruction on85--88 and93,97--100. The later pencil has two
excluded sections. Its correct submodule identities in the fixed
normalized model are precisely
\[
 Y_{i-1}+Rc=Z_{i+1}\cap D,\qquad
 Y_{i-1}+Rd=Z_{i+1}\cap C.
\]
The proof of Theorem~\ref{pin:thm-flag-pencils} derives them from the
quotient functionals $\eta_C(x)=x_{-1}$ and
$\eta_D(x)=x_{-1}+\kappa x_n$, with explicit inverse coordinate maps
\cite{Grothendieck72FlagPencilsC7}.

Physical87 interchanges $C$ and $D$ in the lower displayed comparisons.
On88 the first comparison is rewritten with $D$, while the final
$D\mid C$ glyph remains uncertain in the supplied transcription and
in the source-stage record. That uncertainty is preserved, rather than
reported as a definite second printed error. The rational example
following the theorem has $d=-a_0+a_1$ and
$c=s_0-a_0+a_1$: its $s_0$-coefficient proves $c\notin C$, and
$\eta_D(d)=-1$ proves $d\notin D$. Thus the exact two labels follow
from the maps, independently of the unsettled final glyph
\cite{PriorFlagPencilsC7}.

The last margin on88 starts its displayed span for $D$ with $h_1$,
whereas the preceding definition uses $Y_{n-1}$, whose generators
start with $h_0$. In the same $n=1$ example, omitting $a_0$ leaves
$Rc$, while $D=Ra_0\oplus Rc$; comparison of the $s_0$- and
$a_0$-coefficients proves $a_0\notin Rc$. The reader definition
therefore retains every generator of $Y_{n-1}$, with the direct-sum
inverse printed in the proof. The opposite containment sign in an
earlier line on74 is also not used as a pinning hypothesis: the
normalized map gives $\phi_{i+1}(a_i)=1$, so $Ra_i$ cannot be contained
in $H_{i+1}$ over a nonzero ring. This states the exact map at the
selected scope, without silently changing that earlier line.

The fully proved statement concerns the fixed marked linear model.
It recovers a flag from a pencil member indexed $0\leq j\leq n$;
the constant final member $E$ is outside that pencil range. It proves
the all-base normalization and the two Cartier-section complement,
including nilpotents and coincident sections. The broader earlier
suggestion of unrestricted replacement is repaired by the displayed
open condition: at the explicit value $z=1$ in the example,
$1+\kappa z=0$ and $\tau_0$ fixes the proposed initial line.
The arbitrary replacement thus fails by its actual operator action.
No claim about arbitrary unmarked projective forms is inferred.
Grothendieck's reconstruction and the earlier source comparison are
credited above; the complete inverse-map proof at this precise scope
is by GPT-6 Astra (OpenAI), ChatGPT Pro mode.

Fix $n\ge0$. A \emph{pinned full-basis object} over $R$ consists of
\[
 (E,s_0,\tau_0,\ldots,\tau_n)
\]
with $E$ free of rank $n+2$ and $\tau_i\in\operatorname{Aut}_R(E)$.
For each $i$, the image of $\tau_i-I$ must be contained in a locally
direct rank-one submodule of $E$. The remaining conditions are
\begin{align}
 \tau_i\tau_j&=\tau_j\tau_i&&(|i-j|>1),\\
 \tau_js_0&=s_0&&(j>0),\\
 s_{i+1}&=\tau_i s_i&&(0\le i\le n),
 \label{pin:eq-object}
\end{align}
and $(s_0,\ldots,s_{n+1})$ must be a complete basis of $E$.
An arrow is an $R$-linear isomorphism carrying the distinguished vector
to the distinguished vector and intertwining every operator.
There is no adjacent Coxeter-order relation in this definition.

\begin{theorem}[The rigid pinned model]
\label{pin:thm-rigid-model}
Put $a_i=s_{i+1}-s_i$ and $a_{-1}=s_0$. Every pinned full-basis object
has the canonical basis $(s_0,a_0,\ldots,a_n)$ and unique functionals
$\phi_i:E\to R$ with
\[
 \tau_i=I+a_i\phi_i.
\]
There are unique $\lambda_i\in R^\times$ and $\beta_i\in R$ such that
\begin{align}
 \phi_i(a_{i-1})&=1,&
 \phi_i(a_i)&=\lambda_i-1,\\
 \phi_i(a_{i+1})&=\beta_i&&(i<n),
 \label{pin:eq-normalized-pairings}
\end{align}
and every other pairing with this canonical basis is zero.
Conversely these formulas on $R^{n+2}$ construct every pinned
full-basis object. The groupoid is equivalent to the discrete groupoid
\[
 (R^\times)^{n+1}\times R^n.
\]
The isomorphism from a coordinate model to an object with its parameters
is unique as a marked isomorphism. The actual operator inverse and
determinant are
\begin{equation}
 \tau_i^{-1}=I-\lambda_i^{-1}a_i\phi_i,
 \qquad \det\tau_i=\lambda_i.
 \label{pin:eq-operator-inverse}
\end{equation}
The parameter functor is represented by
\[
 \operatorname{Spec}\mathbb Z[
 \lambda_0^{\pm1},\ldots,\lambda_n^{\pm1},
 \beta_0,\ldots,\beta_{n-1}].
\]
All correspondences and inverse maps commute with arbitrary scalar
extension. They also give the same classification on schemes for the
objects equipped with the displayed complete global basis.
\end{theorem}

\section{Flags and the two excluded sections of each pencil}
\label{pin:sec-flag-pencils}

The later manuscript reconstructs a flag through a pencil with two
excluded sections \cite{Grothendieck72FlagPencilsC7,PriorFlagPencilsC7}.
Keep the marked model and the basis of
Theorem~\ref{pin:thm-rigid-model}. Define
\[
 H_i=\ker\phi_i,\qquad C=\bigoplus_{j=0}^n Ra_j,
 \qquad Y_{i-1}=\bigoplus_{j<i}Ra_j\quad(0\leq i\leq n+1),
 \qquad Z_{i+1}=\bigcap_{j>i}H_j\quad(0\leq i\leq n).
\]
Thus $Y_{-1}=0$, $Z_{n+1}=E$, and $Z_1=\bigcap_{j\geq1}H_j$.
All sums and intersections here are submodules of this specified $E$.

\begin{theorem}[Flags in a normalized marked realization]
\label{pin:thm-flag-pencils}
There is a unique $d\in C\cap Z_1$ whose $a_n$-coefficient is $1$.
Put
\[
 \kappa=\phi_0(d),\qquad c=d-\kappa s_0,
 \qquad D=Y_{n-1}\oplus Rc.
\]
These modules have the explicit decompositions
\begin{equation}
 Z_1=Rs_0\oplus Rd,\qquad
 \bigcap_{j=0}^n H_j=Rc,\qquad
 Z_{i+1}=Y_{i-1}\oplus Z_1.
 \label{pin:eq-kernel-decompositions}
\end{equation}
For every $R$-algebra $S$, the complete locally direct flags
$F_0\subset\cdots\subset F_{n+1}=E_S$, with $F_i$ of rank $i+1$,
satisfying
\begin{equation}
 \tau_j F_i=F_i\quad(j\ne i),\qquad
 \tau_iF_i\ne F_i\text{ on every geometric fiber}\quad(0\leq i\leq n)
 \label{pin:eq-admissible-flags}
\end{equation}
are in natural bijection with
\[
 \{z\in S:1+\kappa z\in S^\times\}.
\]
The forward formula, including $i=n+1$, is
\begin{equation}
 F_i(z)=Y_{i-1,S}\oplus S(s_0+zd).
 \label{pin:eq-flag-parameter}
\end{equation}
Its inverse normalizes the generator of $F_0$ to have $s_0$-coefficient
$1$ and takes its $d$-coefficient. The representing scheme is
$\operatorname{Spec}R[z,(1+\kappa z)^{-1}]$.

For each $0\leq i\leq n$, subbundles $F$ of rank $i+1$ with
$Y_{i-1,S}\subset F\subset Z_{i+1,S}$ form the projective line of
line subbundles of $Z_{i+1,S}/Y_{i-1,S}$, with quotient basis $(s_0,d)$.
The two excluded sections are, with these precise labels,
\begin{equation}
 Y_{i-1}+Rc=Z_{i+1}\cap D,\qquad
 Y_{i-1}+Rd=Z_{i+1}\cap C.
 \label{pin:eq-two-sections}
\end{equation}
Their equations in homogeneous coordinates $[a:b]$ are respectively
$a+\kappa b=0$ and $a=0$. Each is an effective Cartier section;
they are allowed to coincide. Their common complement is exactly the
parameter scheme above. For $0\leq j\leq n$, the member $F_j(z)$ determines the flag by
\begin{equation}
 F_i(z)=F_j(z)\cap Z_{i+1,S}\quad(i<j),\qquad
 F_i(z)=F_j(z)+Y_{i-1,S}\quad(i>j).
 \label{pin:eq-recover-flag}
\end{equation}
All these identifications, their inverse maps, and their displayed
intersections commute with arbitrary scalar extension and with marked
isomorphisms from Theorem~\ref{pin:thm-rigid-model}.
\end{theorem}
~~~~

**Evidence**

~~~~text
Fix $n\ge0$. A \emph{pinned full-basis object} over $R$ consists of
\[
 (E,s_0,\tau_0,\ldots,\tau_n)
\]
with $E$ free of rank $n+2$ and $\tau_i\in\operatorname{Aut}_R(E)$.
For each $i$, the image of $\tau_i-I$ must be contained in a locally
direct rank-one submodule of $E$. The remaining conditions are
\begin{align}
 \tau_i\tau_j&=\tau_j\tau_i&&(|i-j|>1),\\
 \tau_js_0&=s_0&&(j>0),\\
 s_{i+1}&=\tau_i s_i&&(0\le i\le n),
 \label{pin:eq-object}
\end{align}
and $(s_0,\ldots,s_{n+1})$ must be a complete basis of $E$.
An arrow is an $R$-linear isomorphism carrying the distinguished vector
to the distinguished vector and intertwining every operator.
There is no adjacent Coxeter-order relation in this definition.

\begin{theorem}[The rigid pinned model]
\label{pin:thm-rigid-model}
Put $a_i=s_{i+1}-s_i$ and $a_{-1}=s_0$. Every pinned full-basis object
has the canonical basis $(s_0,a_0,\ldots,a_n)$ and unique functionals
$\phi_i:E\to R$ with
\[
 \tau_i=I+a_i\phi_i.
\]
There are unique $\lambda_i\in R^\times$ and $\beta_i\in R$ such that
\begin{align}
 \phi_i(a_{i-1})&=1,&
 \phi_i(a_i)&=\lambda_i-1,\\
 \phi_i(a_{i+1})&=\beta_i&&(i<n),
 \label{pin:eq-normalized-pairings}
\end{align}
and every other pairing with this canonical basis is zero.
Conversely these formulas on $R^{n+2}$ construct every pinned
full-basis object. The groupoid is equivalent to the discrete groupoid
\[
 (R^\times)^{n+1}\times R^n.
\]
The isomorphism from a coordinate model to an object with its parameters
is unique as a marked isomorphism. The actual operator inverse and
determinant are
\begin{equation}
 \tau_i^{-1}=I-\lambda_i^{-1}a_i\phi_i,
 \qquad \det\tau_i=\lambda_i.
 \label{pin:eq-operator-inverse}
\end{equation}
The parameter functor is represented by
\[
 \operatorname{Spec}\mathbb Z[
 \lambda_0^{\pm1},\ldots,\lambda_n^{\pm1},
 \beta_0,\ldots,\beta_{n-1}].
\]
All correspondences and inverse maps commute with arbitrary scalar
extension. They also give the same classification on schemes for the
objects equipped with the displayed complete global basis.
\end{theorem}

\section{Flags and the two excluded sections of each pencil}
\label{pin:sec-flag-pencils}

The later manuscript reconstructs a flag through a pencil with two
excluded sections \cite{Grothendieck72FlagPencilsC7,PriorFlagPencilsC7}.
Keep the marked model and the basis of
Theorem~\ref{pin:thm-rigid-model}. Define
\[
 H_i=\ker\phi_i,\qquad C=\bigoplus_{j=0}^n Ra_j,
 \qquad Y_{i-1}=\bigoplus_{j<i}Ra_j\quad(0\leq i\leq n+1),
 \qquad Z_{i+1}=\bigcap_{j>i}H_j\quad(0\leq i\leq n).
\]
Thus $Y_{-1}=0$, $Z_{n+1}=E$, and $Z_1=\bigcap_{j\geq1}H_j$.
All sums and intersections here are submodules of this specified $E$.

\begin{theorem}[Flags in a normalized marked realization]
\label{pin:thm-flag-pencils}
There is a unique $d\in C\cap Z_1$ whose $a_n$-coefficient is $1$.
Put
\[
 \kappa=\phi_0(d),\qquad c=d-\kappa s_0,
 \qquad D=Y_{n-1}\oplus Rc.
\]
These modules have the explicit decompositions
\begin{equation}
 Z_1=Rs_0\oplus Rd,\qquad
 \bigcap_{j=0}^n H_j=Rc,\qquad
 Z_{i+1}=Y_{i-1}\oplus Z_1.
 \label{pin:eq-kernel-decompositions}
\end{equation}
For every $R$-algebra $S$, the complete locally direct flags
$F_0\subset\cdots\subset F_{n+1}=E_S$, with $F_i$ of rank $i+1$,
satisfying
\begin{equation}
 \tau_j F_i=F_i\quad(j\ne i),\qquad
 \tau_iF_i\ne F_i\text{ on every geometric fiber}\quad(0\leq i\leq n)
 \label{pin:eq-admissible-flags}
\end{equation}
are in natural bijection with
\[
 \{z\in S:1+\kappa z\in S^\times\}.
\]
The forward formula, including $i=n+1$, is
\begin{equation}
 F_i(z)=Y_{i-1,S}\oplus S(s_0+zd).
 \label{pin:eq-flag-parameter}
\end{equation}
Its inverse normalizes the generator of $F_0$ to have $s_0$-coefficient
$1$ and takes its $d$-coefficient. The representing scheme is
$\operatorname{Spec}R[z,(1+\kappa z)^{-1}]$.

For each $0\leq i\leq n$, subbundles $F$ of rank $i+1$ with
$Y_{i-1,S}\subset F\subset Z_{i+1,S}$ form the projective line of
line subbundles of $Z_{i+1,S}/Y_{i-1,S}$, with quotient basis $(s_0,d)$.
The two excluded sections are, with these precise labels,
\begin{equation}
 Y_{i-1}+Rc=Z_{i+1}\cap D,\qquad
 Y_{i-1}+Rd=Z_{i+1}\cap C.
 \label{pin:eq-two-sections}
\end{equation}
Their equations in homogeneous coordinates $[a:b]$ are respectively
$a+\kappa b=0$ and $a=0$. Each is an effective Cartier section;
they are allowed to coincide. Their common complement is exactly the
parameter scheme above. For $0\leq j\leq n$, the member $F_j(z)$ determines the flag by
\begin{equation}
 F_i(z)=F_j(z)\cap Z_{i+1,S}\quad(i<j),\qquad
 F_i(z)=F_j(z)+Y_{i-1,S}\quad(i>j).
 \label{pin:eq-recover-flag}
\end{equation}
All these identifications, their inverse maps, and their displayed
intersections commute with arbitrary scalar extension and with marked
isomorphisms from Theorem~\ref{pin:thm-rigid-model}.
\end{theorem}
~~~~

**Scope**

~~~~text
What still holds: The fixed normalized-model theorem proves all admissible flags, both excluded Cartier sections, the parameter \(z\) with \(1+\kappa z\) invertible, and both reconstruction inverses for a pencil member \(0\leq j\leq n\). It includes nilpotents, coincident sections and the explicit failure of unrestricted replacement; no new general centralizer or unmarked projective-form classification is asserted.
~~~~

**Attribution**  
The later pencil replaces unrestricted replacement by an open condition. Final88 label and17 threshold uncertainties remain recorded. Check events recorded: independent re-proof; targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C72-ORIGINAL270
