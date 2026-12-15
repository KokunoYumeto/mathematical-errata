# Alexander Grothendieck, cote72; separately identified supplied dossier

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

4 documented

## T4-IV-SF-C72-ORIGINAL275

**Documented** · typed line dual and adjacent-range correction

Cote72 physical15,25,26; archive folios one less

*Version*  
Complete113-page primaryPDF with exact cancelled and active source stages

**Reading or claim**

~~~~text
\subsubsection*{The domains of the line pairings}
\label{ldp:sf-line-duals}
The full originals of cote72, physical15,25,26 (archive folios14,24,25),
and their supplied French transcriptions were read. Grothendieck's
adjacent evaluation has domain $L_i\otimes P_{i+1}$, with
$0\leq i<n$. His rank-one factorization supplies a frame of
$L_i\otimes P_i$ on the strict indices. The inverse contraction in
Proposition~\ref{ldp:prop-line-pairings} is the exact map that identifies
$P_i$ with $L_i^\vee$ \cite{Grothendieck72LineDualsC7}.
The chain construction uses the tensor frames at indices $1,\ldots,n$;
it requires no extra strictness at index zero. This preserves the
nonstrict initial-operator option in the preceding source definitions.

Primes and dual signs on15 are overwritten. The supplied transcription
has a line comparing $L'_i$ with $L_i^{\prime\vee}$; that literal
notation is not silently replaced by the proved pairing. On26 the
normalization range is printed through $i=n$, although its adjacent
functional would then have index $n+1$ beyond the defined family.
The range of the actual adjacent evaluation ends at $n-1$.
The parenthesis there identifies $F/\Delta$ with $L'_0$.
The displayed evaluation instead gives
$[x]\mapsto(p\mapsto p(x))$ into $(L'_0)^\vee$; the local-lift inverse
and the projective-line example in the reader proof verify the exact
replacement, including the obstruction to a line isomorphism with
$L'_0$ in that example. The last sentence on26 is unfinished.

The earlier assessment already records these dual and range issues
\cite{PriorRankOnePairingDualsC7}. Its cited proof file and literature
audit were not opened for this block. It supplies no individual
historical author, model or mode. Grothendieck receives credit for
the source constructions; the complete printed inverse-map proof is
by GPT-6 Astra (OpenAI), ChatGPT Pro mode. The separate statement-only
derivation used no cote72 primary image or inherited/current proof
before its fixation.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The domains of the line pairings}
\label{ldp:sf-line-duals}
The full originals of cote72, physical15,25,26 (archive folios14,24,25),
and their supplied French transcriptions were read. Grothendieck's
adjacent evaluation has domain $L_i\otimes P_{i+1}$, with
$0\leq i<n$. His rank-one factorization supplies a frame of
$L_i\otimes P_i$ on the strict indices. The inverse contraction in
Proposition~\ref{ldp:prop-line-pairings} is the exact map that identifies
$P_i$ with $L_i^\vee$ \cite{Grothendieck72LineDualsC7}.
The chain construction uses the tensor frames at indices $1,\ldots,n$;
it requires no extra strictness at index zero. This preserves the
nonstrict initial-operator option in the preceding source definitions.

Primes and dual signs on15 are overwritten. The supplied transcription
has a line comparing $L'_i$ with $L_i^{\prime\vee}$; that literal
notation is not silently replaced by the proved pairing. On26 the
normalization range is printed through $i=n$, although its adjacent
functional would then have index $n+1$ beyond the defined family.
The range of the actual adjacent evaluation ends at $n-1$.
The parenthesis there identifies $F/\Delta$ with $L'_0$.
The displayed evaluation instead gives
$[x]\mapsto(p\mapsto p(x))$ into $(L'_0)^\vee$; the local-lift inverse
and the projective-line example in the reader proof verify the exact
replacement, including the obstruction to a line isomorphism with
$L'_0$ in that example. The last sentence on26 is unfinished.

The earlier assessment already records these dual and range issues
\cite{PriorRankOnePairingDualsC7}. Its cited proof file and literature
audit were not opened for this block. It supplies no individual
historical author, model or mode. Grothendieck receives credit for
the source constructions; the complete printed inverse-map proof is
by GPT-6 Astra (OpenAI), ChatGPT Pro mode. The separate statement-only
derivation used no cote72 primary image or inherited/current proof
before its fixation.

\begin{proposition}[Contraction, adjacent transport and the quotient line]
\label{ldp:prop-line-pairings}
Let $E$ be finite locally free on a scheme $X$, and let $L_i\subset E$
and $P_i\subset E^\vee$ be line subbundles, for $0\leq i\leq n$.
Suppose that $t_i\in\Gamma(X,L_i\otimes P_i)$ is a frame, and that
evaluation $L_i\otimes P_{i+1}\to\mathcal O_X$ is perfect for
$0\leq i\leq n-1$. Suppose $V=\bigoplus_{i=0}^nL_i$ is a subbundle.
Contraction of $t_i$ gives canonical inverse identifications
\begin{equation}
 q_i:P_i^\vee\xrightarrow{\sim}L_i,
 \qquad P_i\xrightarrow{\sim}L_i^\vee.
 \label{ldp:eq-contraction}
\end{equation}
The adjacent evaluation maps followed by $q_{i+1}$ give isomorphisms
$g_i:L_i\xrightarrow{\sim}L_{i+1}$ and a canonical isomorphism
\begin{equation}
 L_0\otimes\mathcal O_X^{n+1}\xrightarrow{\sim}V.
 \label{ldp:eq-chain}
\end{equation}
A frame $a_0$ of $L_0$ thereby determines frames $a_i,p_i$ such that
$t_i=a_i\otimes p_i$ and $p_{i+1}(a_i)=1$ in the stated adjacent range.
The chain itself requires only the frames $t_1,\ldots,t_n$; its
construction makes no use of $t_0$.

Independently, let $F\subset E$ have rank two and suppose evaluation
$e:F\to P_0^\vee$ is surjective. Put $\Delta=\ker e$. Then
\begin{equation}
 F/\Delta\xrightarrow{\sim}P_0^\vee,
 \qquad [x]\longmapsto(p\longmapsto p(x))
 \label{ldp:eq-quotient-dual}
\end{equation}
is canonical. For a frame $p_0$ of $P_0$, the fiber
$\{x\in F:p_0(x)=1\}$ is a torsor under $\Delta$. All these maps,
their inverses and their coefficient formulas commute with compatible
bundle isomorphisms and arbitrary scheme pullback.
\end{proposition}
~~~~

**Evidence**

~~~~text
\begin{proposition}[Contraction, adjacent transport and the quotient line]
\label{ldp:prop-line-pairings}
Let $E$ be finite locally free on a scheme $X$, and let $L_i\subset E$
and $P_i\subset E^\vee$ be line subbundles, for $0\leq i\leq n$.
Suppose that $t_i\in\Gamma(X,L_i\otimes P_i)$ is a frame, and that
evaluation $L_i\otimes P_{i+1}\to\mathcal O_X$ is perfect for
$0\leq i\leq n-1$. Suppose $V=\bigoplus_{i=0}^nL_i$ is a subbundle.
Contraction of $t_i$ gives canonical inverse identifications
\begin{equation}
 q_i:P_i^\vee\xrightarrow{\sim}L_i,
 \qquad P_i\xrightarrow{\sim}L_i^\vee.
 \label{ldp:eq-contraction}
\end{equation}
The adjacent evaluation maps followed by $q_{i+1}$ give isomorphisms
$g_i:L_i\xrightarrow{\sim}L_{i+1}$ and a canonical isomorphism
\begin{equation}
 L_0\otimes\mathcal O_X^{n+1}\xrightarrow{\sim}V.
 \label{ldp:eq-chain}
\end{equation}
A frame $a_0$ of $L_0$ thereby determines frames $a_i,p_i$ such that
$t_i=a_i\otimes p_i$ and $p_{i+1}(a_i)=1$ in the stated adjacent range.
The chain itself requires only the frames $t_1,\ldots,t_n$; its
construction makes no use of $t_0$.

Independently, let $F\subset E$ have rank two and suppose evaluation
$e:F\to P_0^\vee$ is surjective. Put $\Delta=\ker e$. Then
\begin{equation}
 F/\Delta\xrightarrow{\sim}P_0^\vee,
 \qquad [x]\longmapsto(p\longmapsto p(x))
 \label{ldp:eq-quotient-dual}
\end{equation}
is canonical. For a frame $p_0$ of $P_0$, the fiber
$\{x\in F:p_0(x)=1\}$ is a torsor under $\Delta$. All these maps,
their inverses and their coefficient formulas commute with compatible
bundle isomorphisms and arbitrary scheme pullback.
\end{proposition}
~~~~

**Scope**

~~~~text
What still holds: The line-pairing proposition proves contraction and its inverse, the adjacent chain using only tensor frames at indices1 through n, the canonical quotient \(F/\Delta\simeq P_0^\vee\), its affine torsor, all compatible arrows/pullbacks and the explicit projective-line obstruction to replacing the dual by \(P_0\). The untyped dual/range reading is false as stated.
~~~~

**Attribution**  
Complete supplied transcripts15,20,25--31,94 read, with full92 previously read. No image27 was viewed in this block; individual-image clocks were not captured. Check events recorded: independent re-proof; targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C72-ORIGINAL275

## T4-IV-SF-C72-ORIGINAL276

**Documented** · proved regular odd-quadratic scalar quotient comparison

Cote72 physical20; archive folios one less

*Version*  
Complete113-page primaryPDF with exact cancelled and active source stages

**Reading or claim**

~~~~text
\subsubsection*{The scalar sign and the regular quadratic group}
\label{oqs:sf-odd-quotient}
Physical20 of cote72 (archive folio19), fully viewed together with its
complete supplied transcription, treats even $n\geq2$, hence the
odd-rank module $V$. It displays the scalar-sign decomposition and
maps the generators to $-\tau_i$ in the special orthogonal group
\cite{Grothendieck72OddOrthogonalC7}. Theorem~\ref{oqs:thm-odd-quotient}
proves the exact regular quadratic-module scope using the integral
half-discriminant as a frame, and constructs the full multiplier and
determinant inverse maps.

The selected target is the projective quotient defined by the scalar
inclusion. No unproved identification with every automorphism of the
abstract quadric is selected from the adjacent source discussion.
For this proved scope the group decompositions already supply global
sections of the quotient maps: both the point quotients and their
fppf sheafifications identify with $\operatorname{SO}(q)$ through the
same maps. The earlier assessment's general point/sheaf caution does
not furnish a failure example for this split quotient
\cite{PriorOddOrthogonalQuotientC7}.

In characteristic two the reader proof gives the identity-matrix
inclusion from quadratic isometries to polar-bilinear isometries and
an explicit matrix outside its image. Thus the group convention is
verified by an actual preservation equation and its failure, rather
than an untyped change of group. Grothendieck's source statement and
the earlier assessment are credited above. The integral extension,
all inverse maps and the full proof are by GPT-6 Astra (OpenAI),
ChatGPT Pro mode. No fresh reading of the historically cited Voight
or Stacks passages, and no computational certificate, is claimed.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The scalar sign and the regular quadratic group}
\label{oqs:sf-odd-quotient}
Physical20 of cote72 (archive folio19), fully viewed together with its
complete supplied transcription, treats even $n\geq2$, hence the
odd-rank module $V$. It displays the scalar-sign decomposition and
maps the generators to $-\tau_i$ in the special orthogonal group
\cite{Grothendieck72OddOrthogonalC7}. Theorem~\ref{oqs:thm-odd-quotient}
proves the exact regular quadratic-module scope using the integral
half-discriminant as a frame, and constructs the full multiplier and
determinant inverse maps.

The selected target is the projective quotient defined by the scalar
inclusion. No unproved identification with every automorphism of the
abstract quadric is selected from the adjacent source discussion.
For this proved scope the group decompositions already supply global
sections of the quotient maps: both the point quotients and their
fppf sheafifications identify with $\operatorname{SO}(q)$ through the
same maps. The earlier assessment's general point/sheaf caution does
not furnish a failure example for this split quotient
\cite{PriorOddOrthogonalQuotientC7}.

In characteristic two the reader proof gives the identity-matrix
inclusion from quadratic isometries to polar-bilinear isometries and
an explicit matrix outside its image. Thus the group convention is
verified by an actual preservation equation and its failure, rather
than an untyped change of group. Grothendieck's source statement and
the earlier assessment are credited above. The integral extension,
all inverse maps and the full proof are by GPT-6 Astra (OpenAI),
ChatGPT Pro mode. No fresh reading of the historically cited Voight
or Stacks passages, and no computational certificate, is claimed.

For odd $m=2r+1\geq1$ and a quadratic polynomial
\[
 q(x)=\sum_i a_i x_i^2+\sum_{i<j}b_{ij}x_ix_j,
\]
let $B_q$ be its polar matrix, with diagonal $2a_i$ and off-diagonal
entries $b_{ij}$. In the universal integer coefficient ring define
$d(q)$ by $2d(q)=\det B_q$. The proof below establishes that this is
an integer polynomial, so its evaluation uses no division by $2$ in
the base ring. For a rank-$m$ bundle it gives a section
\[
 \delta(q)\in(\det E^\vee)^{\otimes2}.
\]
In this section an \emph{odd regular quadratic module} means such a
bundle and quadratic law for which this section is a frame.

\begin{theorem}[Odd-rank determinant splitting]
\label{oqs:thm-odd-quotient}
For an odd regular quadratic module, let $\operatorname{GO}(q)$
consist of pairs $(g,c)$ with $g$ a bundle automorphism, $c$ a unit,
and $q(gx)=c q(x)$ as quadratic laws. Let $\operatorname O(q)$ have
$c=1$, and let $\operatorname{SO}(q)$ be its subgroup with determinant
$1$. The multiplier $c$ is unique and
\begin{equation}
 (\det g)^2=c^{2r+1}.
 \label{oqs:eq-determinant}
\end{equation}
There are canonical group-functor isomorphisms
\begin{equation}
 \operatorname{GO}(q)\xrightarrow{\sim}
       \operatorname{SO}(q)\times\mathbf G_m,
 \qquad (g,c)\longmapsto(a^{-1}g,a),
 \label{oqs:eq-GO}
\end{equation}
where $a=\det(g)/c^r$, and
\begin{equation}
 \operatorname O(q)\xrightarrow{\sim}
       \operatorname{SO}(q)\times\mu_2,
 \qquad g\longmapsto((\det g)^{-1}g,\det g).
 \label{oqs:eq-O}
\end{equation}
Their inverses are $(h,a)\mapsto(ah,a^2)$ and
$(h,\epsilon)\mapsto\epsilon h$. Consequently the fppf sheaf
quotients $\operatorname{GO}(q)/\mathbf G_m$ and
$\operatorname O(q)/\mu_2$, with their specified scalar inclusions,
are canonically $\operatorname{SO}(q)$. The same formulas identify the
point quotients at every test scheme. For an isometry $\tau$ with
$\det\tau=-1$, its representative in this special orthogonal quotient
is $-\tau$. All maps and inverse maps are natural under isomorphism
of quadratic modules and arbitrary base change.
\end{theorem}
~~~~

**Evidence**

~~~~text
For odd $m=2r+1\geq1$ and a quadratic polynomial
\[
 q(x)=\sum_i a_i x_i^2+\sum_{i<j}b_{ij}x_ix_j,
\]
let $B_q$ be its polar matrix, with diagonal $2a_i$ and off-diagonal
entries $b_{ij}$. In the universal integer coefficient ring define
$d(q)$ by $2d(q)=\det B_q$. The proof below establishes that this is
an integer polynomial, so its evaluation uses no division by $2$ in
the base ring. For a rank-$m$ bundle it gives a section
\[
 \delta(q)\in(\det E^\vee)^{\otimes2}.
\]
In this section an \emph{odd regular quadratic module} means such a
bundle and quadratic law for which this section is a frame.

\begin{theorem}[Odd-rank determinant splitting]
\label{oqs:thm-odd-quotient}
For an odd regular quadratic module, let $\operatorname{GO}(q)$
consist of pairs $(g,c)$ with $g$ a bundle automorphism, $c$ a unit,
and $q(gx)=c q(x)$ as quadratic laws. Let $\operatorname O(q)$ have
$c=1$, and let $\operatorname{SO}(q)$ be its subgroup with determinant
$1$. The multiplier $c$ is unique and
\begin{equation}
 (\det g)^2=c^{2r+1}.
 \label{oqs:eq-determinant}
\end{equation}
There are canonical group-functor isomorphisms
\begin{equation}
 \operatorname{GO}(q)\xrightarrow{\sim}
       \operatorname{SO}(q)\times\mathbf G_m,
 \qquad (g,c)\longmapsto(a^{-1}g,a),
 \label{oqs:eq-GO}
\end{equation}
where $a=\det(g)/c^r$, and
\begin{equation}
 \operatorname O(q)\xrightarrow{\sim}
       \operatorname{SO}(q)\times\mu_2,
 \qquad g\longmapsto((\det g)^{-1}g,\det g).
 \label{oqs:eq-O}
\end{equation}
Their inverses are $(h,a)\mapsto(ah,a^2)$ and
$(h,\epsilon)\mapsto\epsilon h$. Consequently the fppf sheaf
quotients $\operatorname{GO}(q)/\mathbf G_m$ and
$\operatorname O(q)/\mu_2$, with their specified scalar inclusions,
are canonically $\operatorname{SO}(q)$. The same formulas identify the
point quotients at every test scheme. For an isometry $\tau$ with
$\det\tau=-1$, its representative in this special orthogonal quotient
is $-\tau$. All maps and inverse maps are natural under isomorphism
of quadratic modules and arbitrary base change.
\end{theorem}
~~~~

**Scope**

~~~~text
What still holds: The odd-rank regular quadratic-module theorem proves the universal integral half-discriminant and determinant-line laws, the exact \(\operatorname{GO}(q)\simeq\operatorname{SO}(q)\times\mathbf G_m\) and \(\operatorname O(q)\simeq\operatorname{SO}(q)\times\mu_2\) maps and inverses, point and fppf scalar quotients and every base change. The comparison with polar isometries is given by the actual inclusion and a characteristic-two witness; no abstract-quadric automorphism classification is claimed.
~~~~

**Attribution**  
Complete supplied transcripts15,20,25--31,94 read, with full92 previously read. No image27 was viewed in this block; individual-image clocks were not captured. Check events recorded: independent re-proof; targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C72-ORIGINAL276

## T4-IV-SF-C72-ORIGINAL278

**Documented** · marked Hermitian recurrence repair with retained overwritten glyphs

Cote72 physical28,30; archive folios one less

*Version*  
Complete113-page primaryPDF with exact cancelled and active source stages

**Reading or claim**

~~~~text
\subsubsection*{The Hermitian zero, conjugation and norm indices}
\label{hrc:sf-hermitian-recurrence}
The complete originals72/28,30 (archive folios27,29), their complete
supplied transcriptions and the title-only transcription27 were read.
No primary image27 was viewed in this block. Physical28 uses a form
linear in the first variable and divides by $\mu_i=\lambda_i-1$.
Those units are retained in Theorem~\ref{hrc:thm-hermitian-recurrence}
\cite{Grothendieck72HermitianRecurrenceC7}.

The box on28 is overwritten between the terms
$c_i\ell_i(a_j)$ and $\mu_i\varphi(a_j,a_i)$ and ends with a visible
zero. The supplied reading treats it as an equality chain; the literal
overwritten relation is retained as uncertain. The typed invariant
identity is their difference equal to zero. The rational Gram matrix
in the reader text proves equality of two nonzero terms on actual
invariant data, so it fixes the mathematical meaning without claiming
that every overwritten stroke is settled.
The displayed recurrence
$d_{i+1}=\overline{\beta_i}\,\overline{d_i}$ gives conjugation of
$d_0$ at odd steps. The subsequent $d_3$ and general odd expression
omit that conjugation in the supplied source reading. The complex
example in the proof satisfies all hypotheses and has
$d_3=\overline{d_0}\ne d_0$.

The upper calculation on30 is crossed out. The later lower calculation
sets $\zeta_i=\beta_i/(\mu_i\mu_{i+1})$; this adjacent range ends at
$i=n-1$. Its fixedness inference is proved here with the exact condition
$c_i(\zeta_i-\overline{\zeta_i})=0$, so no zero-divisor coefficient is
cancelled. The diagonal norm product starts at $\mu_1$ after the stated
normalization. In the final supplied adjacent-pair transcription the
norm product starts at $\mu_0$ and the pairing index retains a minus-or-plus
uncertainty. The exact coordinate map in
\eqref{hrc:eq-adjacent-product} uses the previous index $i-1$, starts its
norm product at $\mu_1$ for $i\geq1$, and treats $d_0$ separately.
The full original was viewed, but no claim is made that every small
overwritten index in that terminal formula has thereby been resolved.

The earlier assessment had already identified the alternating
conjugation and normalization issues
\cite{PriorHermitianRecurrenceC7}. Its proof and historical Coxeter
literature audits were not freshly read. The present theorem is the
complete marked coefficient/Gram correspondence over the stated ring
with involution and units, including its exact base-change maps.
It makes no unproved classification assertion for a larger unmarked
category. Grothendieck's construction and the earlier correction receive
the credits above; the complete printed proof is by GPT-6 Astra
(OpenAI), ChatGPT Pro mode.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The Hermitian zero, conjugation and norm indices}
\label{hrc:sf-hermitian-recurrence}
The complete originals72/28,30 (archive folios27,29), their complete
supplied transcriptions and the title-only transcription27 were read.
No primary image27 was viewed in this block. Physical28 uses a form
linear in the first variable and divides by $\mu_i=\lambda_i-1$.
Those units are retained in Theorem~\ref{hrc:thm-hermitian-recurrence}
\cite{Grothendieck72HermitianRecurrenceC7}.

The box on28 is overwritten between the terms
$c_i\ell_i(a_j)$ and $\mu_i\varphi(a_j,a_i)$ and ends with a visible
zero. The supplied reading treats it as an equality chain; the literal
overwritten relation is retained as uncertain. The typed invariant
identity is their difference equal to zero. The rational Gram matrix
in the reader text proves equality of two nonzero terms on actual
invariant data, so it fixes the mathematical meaning without claiming
that every overwritten stroke is settled.
The displayed recurrence
$d_{i+1}=\overline{\beta_i}\,\overline{d_i}$ gives conjugation of
$d_0$ at odd steps. The subsequent $d_3$ and general odd expression
omit that conjugation in the supplied source reading. The complex
example in the proof satisfies all hypotheses and has
$d_3=\overline{d_0}\ne d_0$.

The upper calculation on30 is crossed out. The later lower calculation
sets $\zeta_i=\beta_i/(\mu_i\mu_{i+1})$; this adjacent range ends at
$i=n-1$. Its fixedness inference is proved here with the exact condition
$c_i(\zeta_i-\overline{\zeta_i})=0$, so no zero-divisor coefficient is
cancelled. The diagonal norm product starts at $\mu_1$ after the stated
normalization. In the final supplied adjacent-pair transcription the
norm product starts at $\mu_0$ and the pairing index retains a minus-or-plus
uncertainty. The exact coordinate map in
\eqref{hrc:eq-adjacent-product} uses the previous index $i-1$, starts its
norm product at $\mu_1$ for $i\geq1$, and treats $d_0$ separately.
The full original was viewed, but no claim is made that every small
overwritten index in that terminal formula has thereby been resolved.

The earlier assessment had already identified the alternating
conjugation and normalization issues
\cite{PriorHermitianRecurrenceC7}. Its proof and historical Coxeter
literature audits were not freshly read. The present theorem is the
complete marked coefficient/Gram correspondence over the stated ring
with involution and units, including its exact base-change maps.
It makes no unproved classification assertion for a larger unmarked
category. Grothendieck's construction and the earlier correction receive
the credits above; the complete printed proof is by GPT-6 Astra
(OpenAI), ChatGPT Pro mode.

Let $R$ be a commutative ring with involution $a\mapsto\bar a$.
Write $R^{\mathrm{fix}}=\{a:\bar a=a\}$ and $N(a)=a\bar a$.
Let $n\geq0$ and let $V$ be free on $a_{-1},a_0,\ldots,a_n$. Choose units $\lambda_i$
with $\lambda_i\bar\lambda_i=1$ and assume that
$\mu_i=\lambda_i-1$ is a unit. Define linear forms $\ell_i$ by
\[
 \ell_i(a_{i-1})=1,\qquad \ell_i(a_i)=\mu_i,
 \qquad \ell_i(a_{i+1})=\beta_i\quad(i<n),
\]
with all other pairings zero, and put $\tau_i=I+a_i\ell_i$.
A Hermitian form here is linear in its first variable, conjugate-linear
in its second, and satisfies $\varphi(y,x)=\overline{\varphi(x,y)}$.
We require $\varphi(a_{-1},a_{-1})=0$.

\begin{theorem}[The exact Hermitian recurrence]
\label{hrc:thm-hermitian-recurrence}
For such a form, put $c_i=\varphi(a_i,a_i)$.
Invariance under every $\tau_i$ is equivalent to the equations
\begin{equation}
 c_i\ell_i(x)-\mu_i\varphi(x,a_i)=0
       \qquad(0\leq i\leq n,\ x\in V).
 \label{hrc:eq-invariance}
\end{equation}
Put $d_i=c_i/\mu_i$. Then the complete coefficient description is
\begin{equation}
 \varphi(a_{i-1},a_i)=d_i,
 \qquad d_{i+1}=\overline{\beta_i}\,\overline{d_i}\quad(0\leq i<n),
 \label{hrc:eq-recurrence}
\end{equation}
with zero distant pairings, diagonal entries $c_i=\mu_i d_i$, and
opposite adjacent entries $\overline{d_i}$. Conversely any $d_0\in R$
whose recursively defined $d_i$ have $\mu_i d_i\in R^{\mathrm{fix}}$
determines exactly one such invariant Hermitian form. These are inverse
coefficient and Gram-matrix maps.

Writing $\sigma$ for the involution, the closed recurrence is
\begin{equation}
 d_j=\left(\prod_{h=0}^{j-1}\sigma^{j-h}(\beta_h)\right)
                   \sigma^j(d_0).
 \label{hrc:eq-closed-recurrence}
\end{equation}
In particular odd iterates conjugate the initial coefficient.
For $\zeta_i=\beta_i/(\mu_i\mu_{i+1})$, one has
\begin{equation}
 c_{i+1}=N(\mu_{i+1})\overline{\zeta_i}\,c_i.
 \label{hrc:eq-c-recurrence}
\end{equation}
Given $c_i\in R^{\mathrm{fix}}$, the next coefficient is fixed exactly
when $c_i(\zeta_i-\overline{\zeta_i})=0$.
When each $\zeta_i$ is fixed, the resulting exact formulas are
\begin{align}
 c_i&=c_0N(\mu_1\cdots\mu_i)\prod_{h<i}\zeta_h,
 \label{hrc:eq-norm-product}\\
 d_i&=c_0N(\mu_1\cdots\mu_{i-1})\overline{\mu_i}
                  \prod_{h<i}\zeta_h\quad(i\geq1),
 \qquad d_0=c_0/\mu_0.
 \label{hrc:eq-adjacent-product}
\end{align}
Every construction commutes with involution-compatible ring maps and
with marked changes of the specified basis. These assertions compare
construction and extraction over each target ring; they assert no
isomorphism between a tensor product of an old fixed-subring or
invariant-solution module and all new solutions.
\end{theorem}
~~~~

**Evidence**

~~~~text
Let $R$ be a commutative ring with involution $a\mapsto\bar a$.
Write $R^{\mathrm{fix}}=\{a:\bar a=a\}$ and $N(a)=a\bar a$.
Let $n\geq0$ and let $V$ be free on $a_{-1},a_0,\ldots,a_n$. Choose units $\lambda_i$
with $\lambda_i\bar\lambda_i=1$ and assume that
$\mu_i=\lambda_i-1$ is a unit. Define linear forms $\ell_i$ by
\[
 \ell_i(a_{i-1})=1,\qquad \ell_i(a_i)=\mu_i,
 \qquad \ell_i(a_{i+1})=\beta_i\quad(i<n),
\]
with all other pairings zero, and put $\tau_i=I+a_i\ell_i$.
A Hermitian form here is linear in its first variable, conjugate-linear
in its second, and satisfies $\varphi(y,x)=\overline{\varphi(x,y)}$.
We require $\varphi(a_{-1},a_{-1})=0$.

\begin{theorem}[The exact Hermitian recurrence]
\label{hrc:thm-hermitian-recurrence}
For such a form, put $c_i=\varphi(a_i,a_i)$.
Invariance under every $\tau_i$ is equivalent to the equations
\begin{equation}
 c_i\ell_i(x)-\mu_i\varphi(x,a_i)=0
       \qquad(0\leq i\leq n,\ x\in V).
 \label{hrc:eq-invariance}
\end{equation}
Put $d_i=c_i/\mu_i$. Then the complete coefficient description is
\begin{equation}
 \varphi(a_{i-1},a_i)=d_i,
 \qquad d_{i+1}=\overline{\beta_i}\,\overline{d_i}\quad(0\leq i<n),
 \label{hrc:eq-recurrence}
\end{equation}
with zero distant pairings, diagonal entries $c_i=\mu_i d_i$, and
opposite adjacent entries $\overline{d_i}$. Conversely any $d_0\in R$
whose recursively defined $d_i$ have $\mu_i d_i\in R^{\mathrm{fix}}$
determines exactly one such invariant Hermitian form. These are inverse
coefficient and Gram-matrix maps.

Writing $\sigma$ for the involution, the closed recurrence is
\begin{equation}
 d_j=\left(\prod_{h=0}^{j-1}\sigma^{j-h}(\beta_h)\right)
                   \sigma^j(d_0).
 \label{hrc:eq-closed-recurrence}
\end{equation}
In particular odd iterates conjugate the initial coefficient.
For $\zeta_i=\beta_i/(\mu_i\mu_{i+1})$, one has
\begin{equation}
 c_{i+1}=N(\mu_{i+1})\overline{\zeta_i}\,c_i.
 \label{hrc:eq-c-recurrence}
\end{equation}
Given $c_i\in R^{\mathrm{fix}}$, the next coefficient is fixed exactly
when $c_i(\zeta_i-\overline{\zeta_i})=0$.
When each $\zeta_i$ is fixed, the resulting exact formulas are
\begin{align}
 c_i&=c_0N(\mu_1\cdots\mu_i)\prod_{h<i}\zeta_h,
 \label{hrc:eq-norm-product}\\
 d_i&=c_0N(\mu_1\cdots\mu_{i-1})\overline{\mu_i}
                  \prod_{h<i}\zeta_h\quad(i\geq1),
 \qquad d_0=c_0/\mu_0.
 \label{hrc:eq-adjacent-product}
\end{align}
Every construction commutes with involution-compatible ring maps and
with marked changes of the specified basis. These assertions compare
construction and extraction over each target ring; they assert no
isomorphism between a tensor product of an old fixed-subring or
invariant-solution module and all new solutions.
\end{theorem}
~~~~

**Scope**  
What still holds: The marked Hermitian theorem proves the complete coefficient/Gram inverse construction over an involutive ring with the specified unit differences, alternating conjugation, exact annihilator condition and norm products. The rational, complex and integral witnesses prove the precise defects of the supplied equality-chain, odd-conjugation and normalization readings. New target solutions are recomputed under pullback; no general tensor comparison for invariant solution modules is asserted.

**Attribution**  
Complete supplied transcripts15,20,25--31,94 read, with full92 previously read. No image27 was viewed in this block; individual-image clocks were not captured. Check events recorded: independent re-proof; targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C72-ORIGINAL278

## T4-IV-SF-C72-ORIGINAL277

**Documented** · normalized trace-factor and active cross-term correction

Cote72 physical29,31,92,94; archive folios one less

*Version*  
Complete113-page primaryPDF with exact cancelled and active source stages

**Reading or claim**

~~~~text
\subsubsection*{The normalized trace factor and the later cross term}
\label{apt:sf-adjacent-products}
The complete originals72/29,31,92,94 and the full supplied transcripts
were read; the full92 transcription had already been read in the
preceding pinned-model work. The adjacent matrices and their integral
trace and determinant on29 agree with
Proposition~\ref{apt:prop-adjacent-product}
\cite{Grothendieck72AdjacentProductsC7}. After the substitution
$\beta=x\mu_0\mu_1$, its final equation writes a last term $-k$.
The inverse coordinate-algebra maps in the proof instead give the
term $-k\lambda_0\lambda_1/(\mu_0^2\mu_1^2)$. The rational example
there evaluates the two expressions to $0$ and $13/12$ on the same
specified operators. The integral example shows the exact failure of
the normalized substitution outside the unit locus.

Physical31 carries a long diagonal cancellation across the calculation.
Its readable intermediate matrices and boxed trace expression are
recorded as a cancelled source stage, not revived as an active theorem.
Physical92 supplies the later basis convention and includes deleted
pairing indices. On94 the boxed functional has tail coefficient
$1+\alpha_i$, and $a_{i+1}=s_{i+2}-s_{i+1}$. Evaluation therefore gives
$\beta_i=1+\alpha_i-\lambda_i$, with inverse
$\alpha_i=\beta_i+\lambda_i-1$. The lower product underbrace instead
shows $\alpha_i-\lambda_i$, whereas the adjacent pairing matrix includes
the additional $1$. Formula~\eqref{apt:eq-source-shift} and the exact
rank-one cross-term map prove this bounded internal comparison.
The witness changes only that cross-term coefficient and retains both
original operators. Overwritten or cancelled surrounding indices remain
unresolved where their literal choice is not fixed.

The supplied earlier assessment already identifies the normalized
missing factor and reports a symbolic multiplication program
\cite{PriorAdjacentProductTraceC7}. Neither that program, its output,
nor its inherited proof or literature audit was opened or executed
for the present proof. No fresh result is attributed to the historical
external references on that basis. The current proof, independent
statement-only derivation and separately dated cross-term supplement
are elementary exact calculations with the stated maps. The printed
proof and source comparison are by GPT-6 Astra (OpenAI), ChatGPT Pro
mode; Grothendieck and the earlier assessment retain their respective
construction and correction credits.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The normalized trace factor and the later cross term}
\label{apt:sf-adjacent-products}
The complete originals72/29,31,92,94 and the full supplied transcripts
were read; the full92 transcription had already been read in the
preceding pinned-model work. The adjacent matrices and their integral
trace and determinant on29 agree with
Proposition~\ref{apt:prop-adjacent-product}
\cite{Grothendieck72AdjacentProductsC7}. After the substitution
$\beta=x\mu_0\mu_1$, its final equation writes a last term $-k$.
The inverse coordinate-algebra maps in the proof instead give the
term $-k\lambda_0\lambda_1/(\mu_0^2\mu_1^2)$. The rational example
there evaluates the two expressions to $0$ and $13/12$ on the same
specified operators. The integral example shows the exact failure of
the normalized substitution outside the unit locus.

Physical31 carries a long diagonal cancellation across the calculation.
Its readable intermediate matrices and boxed trace expression are
recorded as a cancelled source stage, not revived as an active theorem.
Physical92 supplies the later basis convention and includes deleted
pairing indices. On94 the boxed functional has tail coefficient
$1+\alpha_i$, and $a_{i+1}=s_{i+2}-s_{i+1}$. Evaluation therefore gives
$\beta_i=1+\alpha_i-\lambda_i$, with inverse
$\alpha_i=\beta_i+\lambda_i-1$. The lower product underbrace instead
shows $\alpha_i-\lambda_i$, whereas the adjacent pairing matrix includes
the additional $1$. Formula~\eqref{apt:eq-source-shift} and the exact
rank-one cross-term map prove this bounded internal comparison.
The witness changes only that cross-term coefficient and retains both
original operators. Overwritten or cancelled surrounding indices remain
unresolved where their literal choice is not fixed.

The supplied earlier assessment already identifies the normalized
missing factor and reports a symbolic multiplication program
\cite{PriorAdjacentProductTraceC7}. Neither that program, its output,
nor its inherited proof or literature audit was opened or executed
for the present proof. No fresh result is attributed to the historical
external references on that basis. The current proof, independent
statement-only derivation and separately dated cross-term supplement
are elementary exact calculations with the stated maps. The printed
proof and source comparison are by GPT-6 Astra (OpenAI), ChatGPT Pro
mode; Grothendieck and the earlier assessment retain their respective
construction and correction credits.

\begin{proposition}[The product, its projective trace and its change of parameter]
\label{apt:prop-adjacent-product}
Let $R$ be a commutative ring, $\lambda_0,\lambda_1\in R^\times$ and
$\beta\in R$. On the specified basis of $R^2$, put
\[
 \tau_0=\begin{pmatrix}\lambda_0&\beta\\0&1\end{pmatrix},
 \qquad \tau_1=\begin{pmatrix}1&0\\1&\lambda_1\end{pmatrix}.
\]
Their two products are
\begin{align}
 M=\tau_0\tau_1&=
   \begin{pmatrix}\lambda_0+\beta&\beta\lambda_1\\1&\lambda_1\end{pmatrix},\\
 N=\tau_1\tau_0&=
   \begin{pmatrix}\lambda_0&\beta\\\lambda_0&\lambda_1+\beta\end{pmatrix},
 \label{apt:eq-products}
\end{align}
with $N=\tau_1M\tau_1^{-1}$. Each has trace
$\lambda_0+\lambda_1+\beta$ and determinant $\lambda_0\lambda_1$.
For an invertible rank-two operator, the function
\begin{equation}
 A(M)=\frac{\operatorname{tr}(M)^2}{\det M}-2
 \label{apt:eq-projective-trace}
\end{equation}
is invariant under $M\mapsto uPMP^{-1}$ for units $u$ and invertible
$P$. It descends to the projective-linear fppf quotient through its
local matrix lifts.

Put $\mu_i=\lambda_i-1$ and $m=\mu_0\mu_1$. For any $k\in R$,
$A(M)=k$ is exactly
\begin{equation}
 \beta^2+2(\lambda_0+\lambda_1)\beta
       +\lambda_0^2+\lambda_1^2-k\lambda_0\lambda_1=0.
 \label{apt:eq-integral-equation}
\end{equation}
On the open locus $D(m)$, the change $\beta=mx$, with inverse
$x=m^{-1}\beta$, identifies this solution functor with
\begin{equation}
 x^2+\frac{2(\lambda_0+\lambda_1)}{m}x
 +\frac{\lambda_0^2+\lambda_1^2}{m^2}
 -\frac{k\lambda_0\lambda_1}{m^2}=0.
 \label{apt:eq-normalized-equation}
\end{equation}
The product, inverse, quotient and parameter maps commute with every
scalar extension at the stated loci.
\end{proposition}
~~~~

**Evidence**

~~~~text
\begin{proposition}[The product, its projective trace and its change of parameter]
\label{apt:prop-adjacent-product}
Let $R$ be a commutative ring, $\lambda_0,\lambda_1\in R^\times$ and
$\beta\in R$. On the specified basis of $R^2$, put
\[
 \tau_0=\begin{pmatrix}\lambda_0&\beta\\0&1\end{pmatrix},
 \qquad \tau_1=\begin{pmatrix}1&0\\1&\lambda_1\end{pmatrix}.
\]
Their two products are
\begin{align}
 M=\tau_0\tau_1&=
   \begin{pmatrix}\lambda_0+\beta&\beta\lambda_1\\1&\lambda_1\end{pmatrix},\\
 N=\tau_1\tau_0&=
   \begin{pmatrix}\lambda_0&\beta\\\lambda_0&\lambda_1+\beta\end{pmatrix},
 \label{apt:eq-products}
\end{align}
with $N=\tau_1M\tau_1^{-1}$. Each has trace
$\lambda_0+\lambda_1+\beta$ and determinant $\lambda_0\lambda_1$.
For an invertible rank-two operator, the function
\begin{equation}
 A(M)=\frac{\operatorname{tr}(M)^2}{\det M}-2
 \label{apt:eq-projective-trace}
\end{equation}
is invariant under $M\mapsto uPMP^{-1}$ for units $u$ and invertible
$P$. It descends to the projective-linear fppf quotient through its
local matrix lifts.

Put $\mu_i=\lambda_i-1$ and $m=\mu_0\mu_1$. For any $k\in R$,
$A(M)=k$ is exactly
\begin{equation}
 \beta^2+2(\lambda_0+\lambda_1)\beta
       +\lambda_0^2+\lambda_1^2-k\lambda_0\lambda_1=0.
 \label{apt:eq-integral-equation}
\end{equation}
On the open locus $D(m)$, the change $\beta=mx$, with inverse
$x=m^{-1}\beta$, identifies this solution functor with
\begin{equation}
 x^2+\frac{2(\lambda_0+\lambda_1)}{m}x
 +\frac{\lambda_0^2+\lambda_1^2}{m^2}
 -\frac{k\lambda_0\lambda_1}{m^2}=0.
 \label{apt:eq-normalized-equation}
\end{equation}
The product, inverse, quotient and parameter maps commute with every
scalar extension at the stated loci.
\end{proposition}
~~~~

**Scope**

~~~~text
What still holds: The adjacent-product proposition proves both matrices and inverses, projective trace descent, the integral parameter equation and its normalized coordinate-algebra inverse on \(D(\mu_0\mu_1)\). The missing normalized factor and later cross-term coefficient are refuted by the exact rational witnesses. The subsequent affine change \(\beta_i=1+\alpha_i-\lambda_i\) and its inverse compare the fixed original operators.
~~~~

**Attribution**  
Complete supplied transcripts15,20,25--31,94 read, with full92 previously read. No image27 was viewed in this block; individual-image clocks were not captured. Check events recorded: independent re-proof; targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C72-ORIGINAL277
