# Alexander Grothendieck, cote72; separately bounded supplied historical assessment

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

14 documented

## T4-IV-SF-C72-ORIGINAL309-C7

**Documented** · Local primed scope confirmed with explicit coordinate-range repair

Cote72 physical103,104,105,106; handwritten folios102,103,104,105

*Version*  
Complete original and French; later strong/primed conventions retained, uncertain overwritten glyphs kept open

**Reading or claim**

~~~~text
\subsubsection*{The local primed criterion and its finite localization}
\label{sec:source-local-primed}
The complete originals cote72 physical103--106 and their full
supplied French transcripts were read
\cite{GrothCote72}. The source develops the
full-basis version, then the local criterion through the kernel of
\(\phi_1,\ldots,\phi_n\). Its proof on105 explicitly changes to
\(\overline{\mathrm B}'\). Theorem~\ref{thm:local-primed-starts}
preserves that one-sided primed scope and adds the opposite zero
pairings only through the exact application of
Theorem~\ref{thm:split-pinning-equivalence}.

The source's kernel and complementary-coordinate construction is
printed with its complete inverse maps in
\eqref{eq:local-start-projection}--\eqref{eq:local-start-kernel-inverse}.
In particular the elimination submodule is exactly
\(U=R(a_0,\ldots,a_{n-1})\), of rank \(n\), and the residual
kernel is free of rank2. The late span/subscript lists on106, including
the supplied list reaching \(a_{n+1}\) and its following
codimension wording, are not silently regularized. Our \(H\)-matrix
and the two surviving coordinates specify the exact repair. Any
faint original endpoint glyph remains uncertain; no claim that an
unread or overwritten symbol was decided is needed for these maps.

The project under Michel Hua's name gives this exact local primed
criterion and the three-candidate proof in Theorem68.7
\cite{Hua2026}. Its complete stated argument, adjacent68.5 and the
explicit scope exclusions were actually read on printed348--349.
The declared Claude Opus5.5 proof/prose contribution, Michel Hua's
direction and responsibility, unspecified effort, and absence of a
current Lean execution remain as in
Section~\ref{sec:source-strong-pinning}. The start-scheme presentation,
its coordinate inverses and the finite denominator/equation/unit
clearing are proved explicitly in the reader. These extend the cited
bounded local scope through actual localization maps; no broader
projective pinning or proof-assistant scope is asserted.

The supplied earlier assessment \cite{PriorLocalPrimedPinningC7}
reports a proof sketch and this local-versus-localization boundary.
No inherited proof or search audit was opened. The full primary
images and transcripts were read by00:56:13.274374 UTC on
14 December2026. Individual page clocks were not captured, and the
inventory's1978 cote date supplies no exact date for every leaf.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The local primed criterion and its finite localization}
\label{sec:source-local-primed}
The complete originals cote72 physical103--106 and their full
supplied French transcripts were read
\cite{GrothCote72}. The source develops the
full-basis version, then the local criterion through the kernel of
\(\phi_1,\ldots,\phi_n\). Its proof on105 explicitly changes to
\(\overline{\mathrm B}'\). Theorem~\ref{thm:local-primed-starts}
preserves that one-sided primed scope and adds the opposite zero
pairings only through the exact application of
Theorem~\ref{thm:split-pinning-equivalence}.

The source's kernel and complementary-coordinate construction is
printed with its complete inverse maps in
\eqref{eq:local-start-projection}--\eqref{eq:local-start-kernel-inverse}.
In particular the elimination submodule is exactly
\(U=R(a_0,\ldots,a_{n-1})\), of rank \(n\), and the residual
kernel is free of rank2. The late span/subscript lists on106, including
the supplied list reaching \(a_{n+1}\) and its following
codimension wording, are not silently regularized. Our \(H\)-matrix
and the two surviving coordinates specify the exact repair. Any
faint original endpoint glyph remains uncertain; no claim that an
unread or overwritten symbol was decided is needed for these maps.

The project under Michel Hua's name gives this exact local primed
criterion and the three-candidate proof in Theorem68.7
\cite{Hua2026}. Its complete stated argument, adjacent68.5 and the
explicit scope exclusions were actually read on printed348--349.
The declared Claude Opus5.5 proof/prose contribution, Michel Hua's
direction and responsibility, unspecified effort, and absence of a
current Lean execution remain as in
Section~\ref{sec:source-strong-pinning}. The start-scheme presentation,
its coordinate inverses and the finite denominator/equation/unit
clearing are proved explicitly in the reader. These extend the cited
bounded local scope through actual localization maps; no broader
projective pinning or proof-assistant scope is asserted.

The supplied earlier assessment \cite{PriorLocalPrimedPinningC7}
reports a proof sketch and this local-versus-localization boundary.
No inherited proof or search audit was opened. The full primary
images and transcripts were read by00:56:13.274374 UTC on
14 December2026. Individual page clocks were not captured, and the
inventory's1978 cote date supplies no exact date for every leaf.


\section{Split pinning and the local primed criterion}
\label{sec:split-pinning}

Here \emph{strongly free} means that the column map of the displayed
finite family has a linear left inverse. Equivalently, the family is
independent and its span is a direct summand. A left inverse is chosen
when a projection is needed; no preferred complementary module is
implicit. This records the manuscript's later
\emph{strictement libre} convention, including its direct-summand
requirement \cite{GrothCote72}.

Let \(R\) be a commutative ring, \(E\) any \(R\)-module, and
\(n\geq0\). For \(0\leq i\leq n\), choose \(a_i\in E\) and
\(\phi_i:E\to R\), with \(\lambda_i=1+\phi_i(a_i)\) a unit. Put
\begin{equation}\label{eq:pinning-rank-one-inverse}
 \tau_i=I+a_i\phi_i,
 \qquad \tau_i^{-1}=I-\lambda_i^{-1}a_i\phi_i.
\end{equation}
The two products are the identity because
\((a_i\phi_i)^2=\phi_i(a_i)a_i\phi_i\).
For a chosen \(s_0\), define
\begin{equation}\label{eq:pinning-chain-scalars}
 \begin{gathered}
 s_{i+1}=\tau_i s_i,\qquad
 c_{-1}=\phi_0(s_0),\qquad c_i=\phi_{i+1}(a_i)\ (0\leq i<n),\\
 \nu_i=c_{-1}c_0\cdots c_{i-1}\quad(0\leq i\leq n).
 \end{gathered}
\end{equation}
The manuscript uses \(\lambda_i\) for this last product on physical97;
our exact notation map is \(\lambda_i^{\rm source}\mapsto\nu_i\).
The present \(\lambda_i\) continues the earlier convention
\(1+\phi_i(a_i)\) for the invertible diagonal parameter. These two
assignments keep every scalar's definition explicit.

\section{Local primed starts and their parameter scheme}
\label{sec:local-primed-starts}
Continue the notation of Section~\ref{sec:split-pinning}, now with
\(E\) free of rank \(n+2\). The primed conditions retain only the
upper half of the distant pairings:
\begin{equation}\label{eq:primed-start-conditions}
 \begin{gathered}
 \phi_j(a_i)=0\quad(i+2\leq j),\qquad
 \phi_j(x)=0\quad(1\leq j\leq n),\\
 (x,a_0,\ldots,a_n)\text{ is a basis},\qquad
 \phi_0(x)c_0\cdots c_{n-1}\in R^\times .
 \end{gathered}
\end{equation}
Here and below an empty product is1. We call such an \(x\) a
\emph{primed start}. The distinction between the two pairing lists
is expressed by the exact commutator in
Section~\ref{sec:one-sided-pinning-example}.

\begin{theorem}\label{thm:local-primed-starts}
Over a local ring, a primed start exists exactly when the following
four requirements hold: the direction family \((a_0,\ldots,a_n)\)
completes to a basis by one vector; the map
\(\Phi=(\phi_0,\ldots,\phi_n):E\to R^{n+1}\) is surjective;
\(\phi_j(a_i)=0\) for \(i+2\leq j\); and each
\(c_i=\phi_{i+1}(a_i)\), \(0\leq i<n\), is a unit.
The basis-completion requirement is equivalent to strong freeness
of the direction family, and surjectivity of \(\Phi\) is equivalent
to strong freeness of its dual covector family. The latter equivalence
holds over every ring for finite free \(E\).

More explicitly, over any ring choose a basis
\((v,a_0,\ldots,a_n)\) and assume the displayed upper zero pairings
and predecessor units. Put
\begin{equation}\label{eq:local-start-projection}
 \begin{gathered}
 U=R(a_0,\ldots,a_{n-1}),\qquad
 \Phi_1=(\phi_1,\ldots,\phi_n),\\
 H=(\phi_j(a_i))_{1\leq j\leq n,\,0\leq i<n},\qquad
 P=I-\iota_UH^{-1}\Phi_1,\qquad F=\ker\Phi_1,\\
 s=P(v),\qquad t=P(a_n),\qquad A=\phi_0(s),\qquad B=\phi_0(t).
 \end{gathered}
\end{equation}
The columns of \(\iota_U\) are \(a_0,\ldots,a_{n-1}\).
For \(n=0\), the inverse of the empty matrix is the unique map
between zero modules. Then
\[
 R^2\xrightarrow{\sim}F,\qquad (X,Y)\longmapsto Xs+Yt
\]
has inverse the \(v,a_n\)-coordinates in the specified basis.
The map \(\Phi\) is onto exactly when \((A,B)=R\), and the complete
primed-start functor is represented by
\begin{equation}\label{eq:primed-start-scheme}
 \operatorname{Spec}R[X,Y,(X(AX+BY))^{-1}].
\end{equation}
The correspondence is \((X,Y)\mapsto Xs+Yt\), with the preceding
coordinate inverse. All these maps commute with arbitrary scalar
extension. On \(D(A)\), \(s\) is a start; on \(D(B)\),
\(s+(1-A)B^{-1}t\) is a start. These opens cover when \(\Phi\)
is onto. A primed start over \(R_{\mathfrak p}\) extends to
\(R_f\) for some \(f\notin\mathfrak p\). In particular the locus
of points admitting a primed start is open, and the local criterion
gives Zariski-local starts without a choice of a global start.
\end{theorem}
~~~~

**Evidence**

~~~~text
\section{Split pinning and the local primed criterion}
\label{sec:split-pinning}

Here \emph{strongly free} means that the column map of the displayed
finite family has a linear left inverse. Equivalently, the family is
independent and its span is a direct summand. A left inverse is chosen
when a projection is needed; no preferred complementary module is
implicit. This records the manuscript's later
\emph{strictement libre} convention, including its direct-summand
requirement \cite{GrothCote72}.

Let \(R\) be a commutative ring, \(E\) any \(R\)-module, and
\(n\geq0\). For \(0\leq i\leq n\), choose \(a_i\in E\) and
\(\phi_i:E\to R\), with \(\lambda_i=1+\phi_i(a_i)\) a unit. Put
\begin{equation}\label{eq:pinning-rank-one-inverse}
 \tau_i=I+a_i\phi_i,
 \qquad \tau_i^{-1}=I-\lambda_i^{-1}a_i\phi_i.
\end{equation}
The two products are the identity because
\((a_i\phi_i)^2=\phi_i(a_i)a_i\phi_i\).
For a chosen \(s_0\), define
\begin{equation}\label{eq:pinning-chain-scalars}
 \begin{gathered}
 s_{i+1}=\tau_i s_i,\qquad
 c_{-1}=\phi_0(s_0),\qquad c_i=\phi_{i+1}(a_i)\ (0\leq i<n),\\
 \nu_i=c_{-1}c_0\cdots c_{i-1}\quad(0\leq i\leq n).
 \end{gathered}
\end{equation}
The manuscript uses \(\lambda_i\) for this last product on physical97;
our exact notation map is \(\lambda_i^{\rm source}\mapsto\nu_i\).
The present \(\lambda_i\) continues the earlier convention
\(1+\phi_i(a_i)\) for the invertible diagonal parameter. These two
assignments keep every scalar's definition explicit.

\section{Local primed starts and their parameter scheme}
\label{sec:local-primed-starts}
Continue the notation of Section~\ref{sec:split-pinning}, now with
\(E\) free of rank \(n+2\). The primed conditions retain only the
upper half of the distant pairings:
\begin{equation}\label{eq:primed-start-conditions}
 \begin{gathered}
 \phi_j(a_i)=0\quad(i+2\leq j),\qquad
 \phi_j(x)=0\quad(1\leq j\leq n),\\
 (x,a_0,\ldots,a_n)\text{ is a basis},\qquad
 \phi_0(x)c_0\cdots c_{n-1}\in R^\times .
 \end{gathered}
\end{equation}
Here and below an empty product is1. We call such an \(x\) a
\emph{primed start}. The distinction between the two pairing lists
is expressed by the exact commutator in
Section~\ref{sec:one-sided-pinning-example}.

\begin{theorem}\label{thm:local-primed-starts}
Over a local ring, a primed start exists exactly when the following
four requirements hold: the direction family \((a_0,\ldots,a_n)\)
completes to a basis by one vector; the map
\(\Phi=(\phi_0,\ldots,\phi_n):E\to R^{n+1}\) is surjective;
\(\phi_j(a_i)=0\) for \(i+2\leq j\); and each
\(c_i=\phi_{i+1}(a_i)\), \(0\leq i<n\), is a unit.
The basis-completion requirement is equivalent to strong freeness
of the direction family, and surjectivity of \(\Phi\) is equivalent
to strong freeness of its dual covector family. The latter equivalence
holds over every ring for finite free \(E\).

More explicitly, over any ring choose a basis
\((v,a_0,\ldots,a_n)\) and assume the displayed upper zero pairings
and predecessor units. Put
\begin{equation}\label{eq:local-start-projection}
 \begin{gathered}
 U=R(a_0,\ldots,a_{n-1}),\qquad
 \Phi_1=(\phi_1,\ldots,\phi_n),\\
 H=(\phi_j(a_i))_{1\leq j\leq n,\,0\leq i<n},\qquad
 P=I-\iota_UH^{-1}\Phi_1,\qquad F=\ker\Phi_1,\\
 s=P(v),\qquad t=P(a_n),\qquad A=\phi_0(s),\qquad B=\phi_0(t).
 \end{gathered}
\end{equation}
The columns of \(\iota_U\) are \(a_0,\ldots,a_{n-1}\).
For \(n=0\), the inverse of the empty matrix is the unique map
between zero modules. Then
\[
 R^2\xrightarrow{\sim}F,\qquad (X,Y)\longmapsto Xs+Yt
\]
has inverse the \(v,a_n\)-coordinates in the specified basis.
The map \(\Phi\) is onto exactly when \((A,B)=R\), and the complete
primed-start functor is represented by
\begin{equation}\label{eq:primed-start-scheme}
 \operatorname{Spec}R[X,Y,(X(AX+BY))^{-1}].
\end{equation}
The correspondence is \((X,Y)\mapsto Xs+Yt\), with the preceding
coordinate inverse. All these maps commute with arbitrary scalar
extension. On \(D(A)\), \(s\) is a start; on \(D(B)\),
\(s+(1-A)B^{-1}t\) is a start. These opens cover when \(\Phi\)
is onto. A primed start over \(R_{\mathfrak p}\) extends to
\(R_f\) for some \(f\notin\mathfrak p\). In particular the locus
of points admitting a primed start is open, and the local criterion
gives Zariski-local starts without a choice of a global start.
\end{theorem}

\subsubsection*{The local primed criterion and its finite localization}
\label{sec:source-local-primed}
The complete originals cote72 physical103--106 and their full
supplied French transcripts were read
\cite{GrothCote72}. The source develops the
full-basis version, then the local criterion through the kernel of
\(\phi_1,\ldots,\phi_n\). Its proof on105 explicitly changes to
\(\overline{\mathrm B}'\). Theorem~\ref{thm:local-primed-starts}
preserves that one-sided primed scope and adds the opposite zero
pairings only through the exact application of
Theorem~\ref{thm:split-pinning-equivalence}.

The source's kernel and complementary-coordinate construction is
printed with its complete inverse maps in
\eqref{eq:local-start-projection}--\eqref{eq:local-start-kernel-inverse}.
In particular the elimination submodule is exactly
\(U=R(a_0,\ldots,a_{n-1})\), of rank \(n\), and the residual
kernel is free of rank2. The late span/subscript lists on106, including
the supplied list reaching \(a_{n+1}\) and its following
codimension wording, are not silently regularized. Our \(H\)-matrix
and the two surviving coordinates specify the exact repair. Any
faint original endpoint glyph remains uncertain; no claim that an
unread or overwritten symbol was decided is needed for these maps.

The project under Michel Hua's name gives this exact local primed
criterion and the three-candidate proof in Theorem68.7
\cite{Hua2026}. Its complete stated argument, adjacent68.5 and the
explicit scope exclusions were actually read on printed348--349.
The declared Claude Opus5.5 proof/prose contribution, Michel Hua's
direction and responsibility, unspecified effort, and absence of a
current Lean execution remain as in
Section~\ref{sec:source-strong-pinning}. The start-scheme presentation,
its coordinate inverses and the finite denominator/equation/unit
clearing are proved explicitly in the reader. These extend the cited
bounded local scope through actual localization maps; no broader
projective pinning or proof-assistant scope is asserted.

The supplied earlier assessment \cite{PriorLocalPrimedPinningC7}
reports a proof sketch and this local-versus-localization boundary.
No inherited proof or search audit was opened. The full primary
images and transcripts were read by00:56:13.274374 UTC on
14 December2026. Individual page clocks were not captured, and the
inventory's1978 cote date supplies no exact date for every leaf.
~~~~

**Scope**

~~~~text
What still holds: The local one-sided primed criterion is proved with the rank-two kernel, explicit start scheme \(\operatorname{Spec}R[X,Y,(X(AX+BY))^{-1}]\), its coordinate inverse, and finite localization of each actual start.
~~~~

**Attribution**  
Exact Hua68.4/68.6/68.7 statements and prose, adjacent68.5 and exclusions printed348--349 read at that bound. No historical proof/program/output/audit or Lean execution. Check events recorded: independent re-proof; targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C72-ORIGINAL309-C7

## T4-IV-SF-C72-ORIGINAL310-C7

**Documented** · Unprimed implication refuted; later primed proof retained

Cote72 physical103,104,105,106; handwritten folios102,103,104,105

*Version*  
Complete original and French; later strong/primed conventions retained, uncertain overwritten glyphs kept open

**Reading or claim**

~~~~text
\subsubsection*{The unprimed heading and the later primed proof}
\label{sec:source-one-sided-pinning}
The local proposition on physical103 of cote72 starts with an
unprimed heading, while physical104 supplies only the upper distant
zero pairings and parenthetically says that these imply the entire
distant-zero family. Its subsequent proof on105 explicitly uses the
primed condition \cite{GrothCote72}. Both
stages are retained. The mathematical obstruction is the exact map
\eqref{eq:one-sided-commutator-witness}, whose value on \(e_2\)
is \(e_1\). Every primed hypothesis and both split families are
proved in Section~\ref{sec:one-sided-pinning-example}; the opposite
pairing alone supplies this nonzero commutator.

The earlier dossier already gives this rational witness
\cite{PriorOneSidedPinningC7}; the current text preserves that credit.
Its reported program and output were not opened or executed here.
The exact local primed theorem in the Hua project is preserved with
its declared proof/prose provenance as recorded in
Section~\ref{sec:source-local-primed}. The false-as-stated disposition
is restricted to the unprimed implication and the104 parenthesis,
not extended to the corrected later proof. The actual input reading
covers full originals103--106 and all four full transcripts, by
00:56:13.274374 UTC on14 December2026. No individual historical
assessment author, model or mode is supplied by the dossier.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The unprimed heading and the later primed proof}
\label{sec:source-one-sided-pinning}
The local proposition on physical103 of cote72 starts with an
unprimed heading, while physical104 supplies only the upper distant
zero pairings and parenthetically says that these imply the entire
distant-zero family. Its subsequent proof on105 explicitly uses the
primed condition \cite{GrothCote72}. Both
stages are retained. The mathematical obstruction is the exact map
\eqref{eq:one-sided-commutator-witness}, whose value on \(e_2\)
is \(e_1\). Every primed hypothesis and both split families are
proved in Section~\ref{sec:one-sided-pinning-example}; the opposite
pairing alone supplies this nonzero commutator.

The earlier dossier already gives this rational witness
\cite{PriorOneSidedPinningC7}; the current text preserves that credit.
Its reported program and output were not opened or executed here.
The exact local primed theorem in the Hua project is preserved with
its declared proof/prose provenance as recorded in
Section~\ref{sec:source-local-primed}. The false-as-stated disposition
is restricted to the unprimed implication and the104 parenthesis,
not extended to the corrected later proof. The actual input reading
covers full originals103--106 and all four full transcripts, by
00:56:13.274374 UTC on14 December2026. No individual historical
assessment author, model or mode is supplied by the dossier.


\section{Split pinning and the local primed criterion}
\label{sec:split-pinning}

Here \emph{strongly free} means that the column map of the displayed
finite family has a linear left inverse. Equivalently, the family is
independent and its span is a direct summand. A left inverse is chosen
when a projection is needed; no preferred complementary module is
implicit. This records the manuscript's later
\emph{strictement libre} convention, including its direct-summand
requirement \cite{GrothCote72}.

Let \(R\) be a commutative ring, \(E\) any \(R\)-module, and
\(n\geq0\). For \(0\leq i\leq n\), choose \(a_i\in E\) and
\(\phi_i:E\to R\), with \(\lambda_i=1+\phi_i(a_i)\) a unit. Put
\begin{equation}\label{eq:pinning-rank-one-inverse}
 \tau_i=I+a_i\phi_i,
 \qquad \tau_i^{-1}=I-\lambda_i^{-1}a_i\phi_i.
\end{equation}
The two products are the identity because
\((a_i\phi_i)^2=\phi_i(a_i)a_i\phi_i\).
For a chosen \(s_0\), define
\begin{equation}\label{eq:pinning-chain-scalars}
 \begin{gathered}
 s_{i+1}=\tau_i s_i,\qquad
 c_{-1}=\phi_0(s_0),\qquad c_i=\phi_{i+1}(a_i)\ (0\leq i<n),\\
 \nu_i=c_{-1}c_0\cdots c_{i-1}\quad(0\leq i\leq n).
 \end{gathered}
\end{equation}
The manuscript uses \(\lambda_i\) for this last product on physical97;
our exact notation map is \(\lambda_i^{\rm source}\mapsto\nu_i\).
The present \(\lambda_i\) continues the earlier convention
\(1+\phi_i(a_i)\) for the invertible diagonal parameter. These two
assignments keep every scalar's definition explicit.

\subsection{The complete inverse maps}
\label{sec:proof-local-primed-starts}
\begin{proof}
The zero ring has zero modules, unique maps and the unique zero
matrix identities; every required unit is its identity element.
Its spectrum is empty. The formulas below include it. Arguments
using a maximal ideal are made for a nonzero local ring.

First prove the two split-freeness comparisons. If a direction
column map \(C:R^{n+1}\to E\) has left inverse \(r\), then its
reduction over the residue field is injective. Complete its
\(n+1\) columns by a vector \(\bar v\) to a basis of the
\((n+2)\)-dimensional residual vector space and lift \(\bar v\)
to \(v\in E\). Relative to any chosen basis of \(E\), the square
column matrix \(K=(v,a_0,\ldots,a_n)\) has determinant outside the
maximal ideal. Hence
\(K^{-1}=(\det K)^{-1}\operatorname{adj}(K)\) is its two-sided
inverse. Conversely the last \(n+1\) coordinates of \(K^{-1}\)
are a left inverse of the direction columns. These are actual
completion and retraction maps; no canonical complement is selected.

Write \(W=R^{n+1}\). A right inverse \(J:W\to E\) of \(\Phi\)
gives the left inverse \(J^\vee:E^\vee\to W^\vee\) of
\(\Phi^\vee\). Conversely, a left inverse
\(K:E^\vee\to W^\vee\) gives
\begin{equation}\label{eq:covector-splitting-inverse}
 J=\eta_E^{-1}K^\vee\eta_W,\qquad \Phi J=I_W,
\end{equation}
where \(\eta_M(m)(\ell)=\ell(m)\). For a finite free module
with basis \(e_i\), the inverse of \(\eta_M\) sends a functional
\(z\) on \(M^\vee\) to \(\sum_i z(e_i^*)e_i\).
The evaluation identity proves that this inverse is independent of
the displayed basis. Transposing twice with these evaluation maps
recovers \(J\) or \(K\), so the two constructions on chosen
splittings are mutually inverse. Surjectivity of \(\Phi\) supplies
\(J\) by choosing one preimage of every standard basis vector of
\(W\). This proves the claimed covector equivalence over every ring.

The matrix \(H\) is upper triangular: its entry in row \(j\)
and column \(i\) is zero when \(j>i+1\), and its diagonal entries
are \(c_i\). For \(y=(y_1,\ldots,y_n)\), solve \(Hz=y\) by
\begin{equation}\label{eq:local-start-triangular-inverse}
 z_i=c_i^{-1}\left(y_{i+1}
       -\sum_{k=i+1}^{n-1}\phi_{i+1}(a_k)z_k\right),
 \qquad i=n-1,n-2,\ldots,0.
\end{equation}
Substitution gives every row of \(Hz=y\); applying the same descending
recursion to \(Hz\) recovers \(z\). Thus this is a two-sided inverse,
including the empty recursion. Since \(\Phi_1\iota_U=H\),
\(\Phi_1P=0\), \(P\iota_U=0\), \(P^2=P\), and \(P|_F=I_F\).
The exact decomposition maps are
\begin{equation}\label{eq:local-start-kernel-inverse}
 \begin{aligned}
 E&\longrightarrow F\oplus R^n,
 &x&\longmapsto(Px,H^{-1}\Phi_1x),\\
 F\oplus R^n&\longrightarrow E,
 &(f,z)&\longmapsto f+\iota_Uz.
 \end{aligned}
\end{equation}
The two compositions are the identity by the three preceding
relations. Subtracting \(\iota_Uz\) changes neither the
\(v\)-coordinate nor the \(a_n\)-coordinate. Every vector of \(F\)
therefore equals \(Xs+Yt\), with those coordinates \(X,Y\): apply
\(P\) to its original basis expansion. This proves both inverse
identities for \(R^2\simeq F\).

If \(\Phi\) is onto, lift \((1,0,\ldots,0)\); its preimage
belongs to \(F\), so \(AX+BY=1\) for its two coordinates.
Conversely choose \(p,q\in R\) with \(Ap+Bq=1\) and put
\(z_0=ps+qt\). For \((y_0,y')\in R\oplus R^n\), set
\begin{equation}\label{eq:full-covector-right-inverse}
 u=\iota_UH^{-1}y',\qquad
 J(y_0,y')=u+(y_0-\phi_0(u))z_0.
\end{equation}
Then \(\Phi_1J=y'\) and \(\phi_0J=y_0\), proving surjectivity
with a specified right inverse.

A vector \(x=Xs+Yt\) has first basis coordinate \(X\). The column
matrix \((x,a_0,\ldots,a_n)\), expressed in
\((v,a_0,\ldots,a_n)\), has determinant \(X\); it is invertible
exactly when \(X\) is a unit. The other scalar required in
\eqref{eq:primed-start-conditions} is
\((AX+BY)c_0\cdots c_{n-1}\), whose final factors are units.
Thus the start conditions are exactly
\(X\in R^\times\) and \(AX+BY\in R^\times\). Their product is
invertible exactly when both are, since the inverse of \(x\) when
\(xy\) is invertible is \(y(xy)^{-1}\). This gives
\eqref{eq:primed-start-scheme} on every \(R\)-algebra \(S\).
The map from a point \((X,Y)\) to its algebra homomorphism sends the
inverted generator to \((X(AX+BY))^{-1}\); the inverse reads the
images of \(X,Y\). These inverse descriptions also prove
representability as a functor, not just a description of its
\(R\)-points.

The two local sections have coordinates \((1,0)\) and
\((1,(1-A)B^{-1})\); their \(\phi_0\)-values are \(A\) and1.
Their difference on the overlap is exactly
\((1-A)B^{-1}t\), and both are points of the same start scheme.
They need not be the same section. If \(R\) is local and
\((A,B)=R\), at least one of \(A,B\) is a unit, so one of these
sections gives a start.

There is also the stated three-candidate construction. For
\(s_1,z\in F\) with \(\pi(s_1)=1\), \(\phi_0(z)=1\), take
\(s_1\) when \(\phi_0(s_1)\) is a unit. Otherwise take \(z\)
when \(\pi(z)\) is a unit. In the remaining case both
\(\phi_0(s_1)\) and \(\pi(z)\) lie in the maximal ideal, so
\(\phi_0(s_1+z)=\phi_0(s_1)+1\) and
\(\pi(s_1+z)=1+\pi(z)\) are units. This proves the assertion
without an assumption on the size of the residue field.

For necessity of the local criterion, a primed start itself completes
the directions. Each predecessor scalar is a unit because it is a
factor of \(\nu_n\). In the domain basis
\((x,a_0,\ldots,a_{n-1})\), the restriction of \(\Phi\) to
these \(n+1\) columns is upper triangular with unit diagonal
\(\phi_0(x),c_0,\ldots,c_{n-1}\). Its descending-recursion inverse,
followed by these columns, is a right inverse of \(\Phi\).
The upper zero pairings are one of the defining conditions. This
establishes both directions of the local equivalence.

All constructions admit exact transport maps. For a ring map
\(R\to S\), send \(r^{-1}\) for each displayed unit to the inverse
of its image. The matrices, their finite recursions, and the formulas
for \(P,s,t,A,B\) then specialize entry by entry. In particular
\begin{equation}\label{eq:kernel-base-change-inverse}
 \begin{aligned}
 S\otimes_R F&\longrightarrow\ker(\Phi_{1,S}),
 &h\otimes f&\longmapsto h f_S,\\
 \ker(\Phi_{1,S})&\longrightarrow S\otimes_R F,
 &Xs_S+Yt_S&\longmapsto X\otimes s+Y\otimes t.
 \end{aligned}
\end{equation}
The already proved two-coordinate identities show these maps are
inverse. This kernel comparison uses the displayed splitting; it does
not require a general assertion that tensor products preserve kernels.
An isomorphism of the specified direction/covector/basis data intertwines
\(H,\iota_U,\Phi_1,P\) and hence every displayed map. If only the
completing vector changes to \(v'=rv+\sum h_i a_i\), with \(r\)
a unit, then
\[
 s'=rs+h_nt,\qquad t'=t,\qquad
 (X,Y)=(rX',h_nX'+Y').
\]
Its coordinate inverse is
\(X'=r^{-1}X\), \(Y'=Y-h_nr^{-1}X\), and
\(A'=rA+h_nB\), \(B'=B\). Substitution identifies the two
start functors and proves compatibility on overlapping choices of
completion; successive substitutions compose by matrix multiplication.
These equations also give the corresponding local sheaf maps.

Finally let a primed start be given over \(R_{\mathfrak p}\).
Write its finitely many coordinates as one vector divided by a common
\(d\notin\mathfrak p\). Each of the finitely many equations
\(\phi_j(x)=0\), and each required upper zero pairing, is an actual
zero in \(R_{\mathfrak p}\). Its numerator is therefore annihilated
by some element outside \(\mathfrak p\). Invert their finite product
along with \(d\). The determinant of the start-basis matrix and
\(\nu_n(x)\) are units in \(R_{\mathfrak p}\); write inverses as
fractions and invert their denominators and the finitely many factors
needed to make their product equalities true. The total product
\(f\notin\mathfrak p\) makes all equations and both unit identities
hold over \(R_f\). Its basis inverse is the adjugate divided by this
actual determinant. Restriction back to \(R_{\mathfrak p}\) recovers
the original coordinates and their inverse matrix.
For any \(R\)-algebra \(S\), the localization comparison is
\[
 S\otimes_R R_f\longleftrightarrow S_{f_S},\qquad
 h\otimes r/f^k\longmapsto hr_S/f_S^k,\qquad
 h/f_S^k\longmapsto h\otimes f^{-k}.
\]
The tensor balancing relation and the localization equivalence
relation make these maps well defined, and their pure-fraction
composites are the identity. Thus the extension and restriction maps
are compatible with arbitrary pullback. This argument uses equations
in the local ring, not only their reductions in its residue field.
\end{proof}

If the missing lower distant pairings also vanish, the primed start
satisfies conditionB of Theorem~\ref{thm:split-pinning-equivalence}.
The common column maps and their inverses there give conditionA and
its full flag conclusions. This is the precise interface to the
unprimed theorem.

\section{A one-sided start with a noncommuting distant pair}
\label{sec:one-sided-pinning-example}
Over \(\mathbb Q\), let \(E=\mathbb Q^4\),
\(a_0=e_1,a_1=e_2,a_2=e_3\), and
\[
 \phi_0=e_0^*+e_3^*,\qquad \phi_1=e_1^*,\qquad
 \phi_2=e_2^*,\qquad s_0=e_0.
\]
Each \(a_i\phi_i\) has square zero, so \(I-a_i\phi_i\)
is the inverse of \(\tau_i=I+a_i\phi_i\). Each matrix is a
shear adding to one coordinate a combination of other coordinates;
its determinant is1 by expansion along the unchanged rows.
The last three coordinate maps split the direction columns, and
\[
 \Phi(x)=(x_0+x_3,x_1,x_2),\qquad
 J(y_0,y_1,y_2)=(y_0,y_1,y_2,0),\qquad \Phi J=I.
\]
The only upper distant condition is \(\phi_2(a_0)=0\), and
\(\phi_1(a_0)=\phi_2(a_1)=1\). Also
\(\phi_1(s_0)=\phi_2(s_0)=0\) and \(\phi_0(s_0)=1\).
The orbit is \(s_j=\sum_{k=0}^j e_k\) for \(0\leq j\leq3\).
Its column map sends \((y_0,y_1,y_2,y_3)\) to
\((y_0+y_1+y_2+y_3,y_1+y_2+y_3,y_2+y_3,y_3)\);
its inverse sends \(x\) to
\((x_0-x_1,x_1-x_2,x_2-x_3,x_3)\). Thus this is a genuine
primed start and an actual orbit basis.

The opposite pairing is \(\phi_0(a_2)=1\). Multiplying the two
rank-one operators gives
\begin{equation}\label{eq:one-sided-commutator-witness}
 \tau_0\tau_2-\tau_2\tau_0
 =a_0\phi_0(a_2)\phi_2-a_2\phi_2(a_0)\phi_0
 =e_1e_2^*.
\end{equation}
It takes \(e_2\) to the nonzero vector \(e_1\), so these two
operators do not commute. The maps just computed prove exactly
which missing pairing prevents application of the unprimed criterion.
This bounded example creates no additional pinning theorem.

\paragraph{Source and external proof credit.}
The source's local argument constructs the rank-two kernel and the
starting vectors, and its later proof explicitly switches to the
primed conditions \cite{GrothCote72}.
The project under Michel Hua's name gives the full local criterion
and the three-candidate proof in Theorem68.7 \cite{Hua2026}.
Its actual proof provenance is the Claude Opus5.5 attribution stated
in Section~\ref{sec:weak-pinning-example}; no Lean execution is
claimed here. The present proof records the complete start scheme,
triangular and dual inverse maps, and localization comparisons, while
the explicit noncommutation witness retains the source's corrected
primed scope.
~~~~

**Evidence**

~~~~text
\section{Split pinning and the local primed criterion}
\label{sec:split-pinning}

Here \emph{strongly free} means that the column map of the displayed
finite family has a linear left inverse. Equivalently, the family is
independent and its span is a direct summand. A left inverse is chosen
when a projection is needed; no preferred complementary module is
implicit. This records the manuscript's later
\emph{strictement libre} convention, including its direct-summand
requirement \cite{GrothCote72}.

Let \(R\) be a commutative ring, \(E\) any \(R\)-module, and
\(n\geq0\). For \(0\leq i\leq n\), choose \(a_i\in E\) and
\(\phi_i:E\to R\), with \(\lambda_i=1+\phi_i(a_i)\) a unit. Put
\begin{equation}\label{eq:pinning-rank-one-inverse}
 \tau_i=I+a_i\phi_i,
 \qquad \tau_i^{-1}=I-\lambda_i^{-1}a_i\phi_i.
\end{equation}
The two products are the identity because
\((a_i\phi_i)^2=\phi_i(a_i)a_i\phi_i\).
For a chosen \(s_0\), define
\begin{equation}\label{eq:pinning-chain-scalars}
 \begin{gathered}
 s_{i+1}=\tau_i s_i,\qquad
 c_{-1}=\phi_0(s_0),\qquad c_i=\phi_{i+1}(a_i)\ (0\leq i<n),\\
 \nu_i=c_{-1}c_0\cdots c_{i-1}\quad(0\leq i\leq n).
 \end{gathered}
\end{equation}
The manuscript uses \(\lambda_i\) for this last product on physical97;
our exact notation map is \(\lambda_i^{\rm source}\mapsto\nu_i\).
The present \(\lambda_i\) continues the earlier convention
\(1+\phi_i(a_i)\) for the invertible diagonal parameter. These two
assignments keep every scalar's definition explicit.

\subsection{The complete inverse maps}
\label{sec:proof-local-primed-starts}
\begin{proof}
The zero ring has zero modules, unique maps and the unique zero
matrix identities; every required unit is its identity element.
Its spectrum is empty. The formulas below include it. Arguments
using a maximal ideal are made for a nonzero local ring.

First prove the two split-freeness comparisons. If a direction
column map \(C:R^{n+1}\to E\) has left inverse \(r\), then its
reduction over the residue field is injective. Complete its
\(n+1\) columns by a vector \(\bar v\) to a basis of the
\((n+2)\)-dimensional residual vector space and lift \(\bar v\)
to \(v\in E\). Relative to any chosen basis of \(E\), the square
column matrix \(K=(v,a_0,\ldots,a_n)\) has determinant outside the
maximal ideal. Hence
\(K^{-1}=(\det K)^{-1}\operatorname{adj}(K)\) is its two-sided
inverse. Conversely the last \(n+1\) coordinates of \(K^{-1}\)
are a left inverse of the direction columns. These are actual
completion and retraction maps; no canonical complement is selected.

Write \(W=R^{n+1}\). A right inverse \(J:W\to E\) of \(\Phi\)
gives the left inverse \(J^\vee:E^\vee\to W^\vee\) of
\(\Phi^\vee\). Conversely, a left inverse
\(K:E^\vee\to W^\vee\) gives
\begin{equation}\label{eq:covector-splitting-inverse}
 J=\eta_E^{-1}K^\vee\eta_W,\qquad \Phi J=I_W,
\end{equation}
where \(\eta_M(m)(\ell)=\ell(m)\). For a finite free module
with basis \(e_i\), the inverse of \(\eta_M\) sends a functional
\(z\) on \(M^\vee\) to \(\sum_i z(e_i^*)e_i\).
The evaluation identity proves that this inverse is independent of
the displayed basis. Transposing twice with these evaluation maps
recovers \(J\) or \(K\), so the two constructions on chosen
splittings are mutually inverse. Surjectivity of \(\Phi\) supplies
\(J\) by choosing one preimage of every standard basis vector of
\(W\). This proves the claimed covector equivalence over every ring.

The matrix \(H\) is upper triangular: its entry in row \(j\)
and column \(i\) is zero when \(j>i+1\), and its diagonal entries
are \(c_i\). For \(y=(y_1,\ldots,y_n)\), solve \(Hz=y\) by
\begin{equation}\label{eq:local-start-triangular-inverse}
 z_i=c_i^{-1}\left(y_{i+1}
       -\sum_{k=i+1}^{n-1}\phi_{i+1}(a_k)z_k\right),
 \qquad i=n-1,n-2,\ldots,0.
\end{equation}
Substitution gives every row of \(Hz=y\); applying the same descending
recursion to \(Hz\) recovers \(z\). Thus this is a two-sided inverse,
including the empty recursion. Since \(\Phi_1\iota_U=H\),
\(\Phi_1P=0\), \(P\iota_U=0\), \(P^2=P\), and \(P|_F=I_F\).
The exact decomposition maps are
\begin{equation}\label{eq:local-start-kernel-inverse}
 \begin{aligned}
 E&\longrightarrow F\oplus R^n,
 &x&\longmapsto(Px,H^{-1}\Phi_1x),\\
 F\oplus R^n&\longrightarrow E,
 &(f,z)&\longmapsto f+\iota_Uz.
 \end{aligned}
\end{equation}
The two compositions are the identity by the three preceding
relations. Subtracting \(\iota_Uz\) changes neither the
\(v\)-coordinate nor the \(a_n\)-coordinate. Every vector of \(F\)
therefore equals \(Xs+Yt\), with those coordinates \(X,Y\): apply
\(P\) to its original basis expansion. This proves both inverse
identities for \(R^2\simeq F\).

If \(\Phi\) is onto, lift \((1,0,\ldots,0)\); its preimage
belongs to \(F\), so \(AX+BY=1\) for its two coordinates.
Conversely choose \(p,q\in R\) with \(Ap+Bq=1\) and put
\(z_0=ps+qt\). For \((y_0,y')\in R\oplus R^n\), set
\begin{equation}\label{eq:full-covector-right-inverse}
 u=\iota_UH^{-1}y',\qquad
 J(y_0,y')=u+(y_0-\phi_0(u))z_0.
\end{equation}
Then \(\Phi_1J=y'\) and \(\phi_0J=y_0\), proving surjectivity
with a specified right inverse.

A vector \(x=Xs+Yt\) has first basis coordinate \(X\). The column
matrix \((x,a_0,\ldots,a_n)\), expressed in
\((v,a_0,\ldots,a_n)\), has determinant \(X\); it is invertible
exactly when \(X\) is a unit. The other scalar required in
\eqref{eq:primed-start-conditions} is
\((AX+BY)c_0\cdots c_{n-1}\), whose final factors are units.
Thus the start conditions are exactly
\(X\in R^\times\) and \(AX+BY\in R^\times\). Their product is
invertible exactly when both are, since the inverse of \(x\) when
\(xy\) is invertible is \(y(xy)^{-1}\). This gives
\eqref{eq:primed-start-scheme} on every \(R\)-algebra \(S\).
The map from a point \((X,Y)\) to its algebra homomorphism sends the
inverted generator to \((X(AX+BY))^{-1}\); the inverse reads the
images of \(X,Y\). These inverse descriptions also prove
representability as a functor, not just a description of its
\(R\)-points.

The two local sections have coordinates \((1,0)\) and
\((1,(1-A)B^{-1})\); their \(\phi_0\)-values are \(A\) and1.
Their difference on the overlap is exactly
\((1-A)B^{-1}t\), and both are points of the same start scheme.
They need not be the same section. If \(R\) is local and
\((A,B)=R\), at least one of \(A,B\) is a unit, so one of these
sections gives a start.

There is also the stated three-candidate construction. For
\(s_1,z\in F\) with \(\pi(s_1)=1\), \(\phi_0(z)=1\), take
\(s_1\) when \(\phi_0(s_1)\) is a unit. Otherwise take \(z\)
when \(\pi(z)\) is a unit. In the remaining case both
\(\phi_0(s_1)\) and \(\pi(z)\) lie in the maximal ideal, so
\(\phi_0(s_1+z)=\phi_0(s_1)+1\) and
\(\pi(s_1+z)=1+\pi(z)\) are units. This proves the assertion
without an assumption on the size of the residue field.

For necessity of the local criterion, a primed start itself completes
the directions. Each predecessor scalar is a unit because it is a
factor of \(\nu_n\). In the domain basis
\((x,a_0,\ldots,a_{n-1})\), the restriction of \(\Phi\) to
these \(n+1\) columns is upper triangular with unit diagonal
\(\phi_0(x),c_0,\ldots,c_{n-1}\). Its descending-recursion inverse,
followed by these columns, is a right inverse of \(\Phi\).
The upper zero pairings are one of the defining conditions. This
establishes both directions of the local equivalence.

All constructions admit exact transport maps. For a ring map
\(R\to S\), send \(r^{-1}\) for each displayed unit to the inverse
of its image. The matrices, their finite recursions, and the formulas
for \(P,s,t,A,B\) then specialize entry by entry. In particular
\begin{equation}\label{eq:kernel-base-change-inverse}
 \begin{aligned}
 S\otimes_R F&\longrightarrow\ker(\Phi_{1,S}),
 &h\otimes f&\longmapsto h f_S,\\
 \ker(\Phi_{1,S})&\longrightarrow S\otimes_R F,
 &Xs_S+Yt_S&\longmapsto X\otimes s+Y\otimes t.
 \end{aligned}
\end{equation}
The already proved two-coordinate identities show these maps are
inverse. This kernel comparison uses the displayed splitting; it does
not require a general assertion that tensor products preserve kernels.
An isomorphism of the specified direction/covector/basis data intertwines
\(H,\iota_U,\Phi_1,P\) and hence every displayed map. If only the
completing vector changes to \(v'=rv+\sum h_i a_i\), with \(r\)
a unit, then
\[
 s'=rs+h_nt,\qquad t'=t,\qquad
 (X,Y)=(rX',h_nX'+Y').
\]
Its coordinate inverse is
\(X'=r^{-1}X\), \(Y'=Y-h_nr^{-1}X\), and
\(A'=rA+h_nB\), \(B'=B\). Substitution identifies the two
start functors and proves compatibility on overlapping choices of
completion; successive substitutions compose by matrix multiplication.
These equations also give the corresponding local sheaf maps.

Finally let a primed start be given over \(R_{\mathfrak p}\).
Write its finitely many coordinates as one vector divided by a common
\(d\notin\mathfrak p\). Each of the finitely many equations
\(\phi_j(x)=0\), and each required upper zero pairing, is an actual
zero in \(R_{\mathfrak p}\). Its numerator is therefore annihilated
by some element outside \(\mathfrak p\). Invert their finite product
along with \(d\). The determinant of the start-basis matrix and
\(\nu_n(x)\) are units in \(R_{\mathfrak p}\); write inverses as
fractions and invert their denominators and the finitely many factors
needed to make their product equalities true. The total product
\(f\notin\mathfrak p\) makes all equations and both unit identities
hold over \(R_f\). Its basis inverse is the adjugate divided by this
actual determinant. Restriction back to \(R_{\mathfrak p}\) recovers
the original coordinates and their inverse matrix.
For any \(R\)-algebra \(S\), the localization comparison is
\[
 S\otimes_R R_f\longleftrightarrow S_{f_S},\qquad
 h\otimes r/f^k\longmapsto hr_S/f_S^k,\qquad
 h/f_S^k\longmapsto h\otimes f^{-k}.
\]
The tensor balancing relation and the localization equivalence
relation make these maps well defined, and their pure-fraction
composites are the identity. Thus the extension and restriction maps
are compatible with arbitrary pullback. This argument uses equations
in the local ring, not only their reductions in its residue field.
\end{proof}

If the missing lower distant pairings also vanish, the primed start
satisfies conditionB of Theorem~\ref{thm:split-pinning-equivalence}.
The common column maps and their inverses there give conditionA and
its full flag conclusions. This is the precise interface to the
unprimed theorem.

\section{A one-sided start with a noncommuting distant pair}
\label{sec:one-sided-pinning-example}
Over \(\mathbb Q\), let \(E=\mathbb Q^4\),
\(a_0=e_1,a_1=e_2,a_2=e_3\), and
\[
 \phi_0=e_0^*+e_3^*,\qquad \phi_1=e_1^*,\qquad
 \phi_2=e_2^*,\qquad s_0=e_0.
\]
Each \(a_i\phi_i\) has square zero, so \(I-a_i\phi_i\)
is the inverse of \(\tau_i=I+a_i\phi_i\). Each matrix is a
shear adding to one coordinate a combination of other coordinates;
its determinant is1 by expansion along the unchanged rows.
The last three coordinate maps split the direction columns, and
\[
 \Phi(x)=(x_0+x_3,x_1,x_2),\qquad
 J(y_0,y_1,y_2)=(y_0,y_1,y_2,0),\qquad \Phi J=I.
\]
The only upper distant condition is \(\phi_2(a_0)=0\), and
\(\phi_1(a_0)=\phi_2(a_1)=1\). Also
\(\phi_1(s_0)=\phi_2(s_0)=0\) and \(\phi_0(s_0)=1\).
The orbit is \(s_j=\sum_{k=0}^j e_k\) for \(0\leq j\leq3\).
Its column map sends \((y_0,y_1,y_2,y_3)\) to
\((y_0+y_1+y_2+y_3,y_1+y_2+y_3,y_2+y_3,y_3)\);
its inverse sends \(x\) to
\((x_0-x_1,x_1-x_2,x_2-x_3,x_3)\). Thus this is a genuine
primed start and an actual orbit basis.

The opposite pairing is \(\phi_0(a_2)=1\). Multiplying the two
rank-one operators gives
\begin{equation}\label{eq:one-sided-commutator-witness}
 \tau_0\tau_2-\tau_2\tau_0
 =a_0\phi_0(a_2)\phi_2-a_2\phi_2(a_0)\phi_0
 =e_1e_2^*.
\end{equation}
It takes \(e_2\) to the nonzero vector \(e_1\), so these two
operators do not commute. The maps just computed prove exactly
which missing pairing prevents application of the unprimed criterion.
This bounded example creates no additional pinning theorem.

\paragraph{Source and external proof credit.}
The source's local argument constructs the rank-two kernel and the
starting vectors, and its later proof explicitly switches to the
primed conditions \cite{GrothCote72}.
The project under Michel Hua's name gives the full local criterion
and the three-candidate proof in Theorem68.7 \cite{Hua2026}.
Its actual proof provenance is the Claude Opus5.5 attribution stated
in Section~\ref{sec:weak-pinning-example}; no Lean execution is
claimed here. The present proof records the complete start scheme,
triangular and dual inverse maps, and localization comparisons, while
the explicit noncommutation witness retains the source's corrected
primed scope.


\subsubsection*{The unprimed heading and the later primed proof}
\label{sec:source-one-sided-pinning}
The local proposition on physical103 of cote72 starts with an
unprimed heading, while physical104 supplies only the upper distant
zero pairings and parenthetically says that these imply the entire
distant-zero family. Its subsequent proof on105 explicitly uses the
primed condition \cite{GrothCote72}. Both
stages are retained. The mathematical obstruction is the exact map
\eqref{eq:one-sided-commutator-witness}, whose value on \(e_2\)
is \(e_1\). Every primed hypothesis and both split families are
proved in Section~\ref{sec:one-sided-pinning-example}; the opposite
pairing alone supplies this nonzero commutator.

The earlier dossier already gives this rational witness
\cite{PriorOneSidedPinningC7}; the current text preserves that credit.
Its reported program and output were not opened or executed here.
The exact local primed theorem in the Hua project is preserved with
its declared proof/prose provenance as recorded in
Section~\ref{sec:source-local-primed}. The false-as-stated disposition
is restricted to the unprimed implication and the104 parenthesis,
not extended to the corrected later proof. The actual input reading
covers full originals103--106 and all four full transcripts, by
00:56:13.274374 UTC on14 December2026. No individual historical
assessment author, model or mode is supplied by the dossier.
~~~~

**Scope**

~~~~text
What still holds: The unprimed implication fails over \(\mathbb Q\): both split families, all upper distant zero pairings and the full orbit basis hold, but the commutator is \(e_1e_2^*\). The later primed proof survives.
~~~~

**Attribution**  
Exact Hua68.4/68.6/68.7 statements and prose, adjacent68.5 and exclusions printed348--349 read at that bound. No historical proof/program/output/audit or Lean execution. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C72-ORIGINAL310-C7

## T4-IV-SF-C72-SF_CONDENSATION

**Documented** · The complete transfer-product theorem proves all four boundary entries and \\(\\sigma\\sigma^\\prime=b+\\gamma\\rho\\) integrally, with both inverse products on \\(D(b)\\).

Cote72 physical48,52,61,63,65,67;48/52 prior reading reused

*Version*  
Complete originalPDF and supplied French, with literal sign/subscript and graphical alternatives retained

**Reading or claim**

~~~~text
\label{pdm:sf-condensation}
Original296 concerns the boundary continuants on physical
48,52,61,63,65,67 \cite{PriorBoundaryCondensationC7}.
Complete reading of48 and52 was already recorded with
Originals287--289; we reuse that reading. The remaining full
originals and complete supplied French texts were read for the
present block. The equality
\(\sigma\sigma'=b+\gamma\rho\) is already displayed in the
manuscript, including its tentative and crossed working forms.
Theorem~\ref{pdm:thm-condensation} proves the four matrix entries
before taking determinants, over the integral coefficient ring.
The explicit reverse product of inverse transfer matrices records
the additional open \(D(b)\) without changing the integral identity.
~~~~

**Correction or proposal**

~~~~text
\label{pdm:sf-condensation}
Original296 concerns the boundary continuants on physical
48,52,61,63,65,67 \cite{PriorBoundaryCondensationC7}.
Complete reading of48 and52 was already recorded with
Originals287--289; we reuse that reading. The remaining full
originals and complete supplied French texts were read for the
present block. The equality
\(\sigma\sigma'=b+\gamma\rho\) is already displayed in the
manuscript, including its tentative and crossed working forms.
Theorem~\ref{pdm:thm-condensation} proves the four matrix entries
before taking determinants, over the integral coefficient ring.
The explicit reverse product of inverse transfer matrices records
the additional open \(D(b)\) without changing the integral identity.

Fix \(n\geq1\), put \(m=n+2\), and let \(R\) be a commutative ring.
We use the ordered bases
\[
 E=(a_{-1},a_0,\ldots,a_n),\qquad
 F=(b_0,b_1,\ldots,b_{n+1}).
\]
Matrix positions in either basis run from \(0\) to \(n+1\).
Let \(P\) have diagonal entries \(1\), entries \(-2\) immediately
below the diagonal, entries \(\beta_r\) in position \((r+2,r)\),
and all other entries zero. We define
\[
 \langle x,y\rangle=x^tPy,\qquad
 j_F:F\longrightarrow E^\vee,\quad y\longmapsto\langle -,y\rangle,
 \qquad
 j_E:E\longrightarrow F^\vee,\quad x\longmapsto\langle x,-\rangle .
\]
Thus the matrices of \(j_F,j_E\) are \(P,P^t\), respectively.
For \(0\leq i,j\leq n\), set
\[
 q_i=\prod_{k=0}^{i-1}\beta_k,\qquad
 r_j=\prod_{k=j}^{n-1}\beta_k,\qquad
 b=\prod_{k=0}^{n-1}\beta_k.
\]
Empty products are \(1\). Our quadratic polynomials are
\begin{align}
 Q_E(x)&=\sum_{i=0}^nq_ix_i^2-x_{-1}x_0
                    -\sum_{i=0}^{n-1}q_{i+1}x_ix_{i+1},
                    \label{pdm:eq-forms-e}\\
 Q_F(y)&=\sum_{j=0}^nr_jy_j^2-\sum_{j=0}^nr_jy_jy_{j+1}.
                    \label{pdm:eq-forms-f}
\end{align}
We write \(G:E\to E^\vee\) and \(G':F\to F^\vee\) for the
polar maps, so that \(G(x)(z)=Q_E(x+z)-Q_E(x)-Q_E(z)\).
The matrices \(G,G'\) are symmetric. We define
\[
 \Psi=j_F^{-1}G:E\longrightarrow F,\qquad
 \Psi'=j_E^{-1}G':F\longrightarrow E.
\]
Their matrices are \(P^{-1}G\) and \(P^{-t}G'\).
The inverses of \(j_E,j_F\) are established in the next proof.

\subsection{Integral dual bases and their changes of coordinates}

We use the continuants \(L_0=1,L_1=2\) of
Theorem~\ref{awc:thm-weighted-continuants}. Their right endpoint
recursion is
\[
 L_r(\beta_s,\ldots,\beta_{s+r-2})
 =2L_{r-1}(\beta_s,\ldots,\beta_{s+r-3})
  -\beta_{s+r-2}L_{r-2}(\beta_s,\ldots,\beta_{s+r-4}).
\]
The empty list in \(L_1\) is understood literally.

\subsection{The four boundary continuants}

We put
\[
 \begin{aligned}
 \rho&=L_{n+1}(\beta_0,\ldots,\beta_{n-1}),&
 \sigma&=L_n(\beta_1,\ldots,\beta_{n-1}),\\
 \sigma'&=L_n(\beta_0,\ldots,\beta_{n-2}),&
 \gamma&=L_{n-1}(\beta_1,\ldots,\beta_{n-2}).
 \end{aligned}
\]
At \(n=1\) these conventions give
\(\rho=4-\beta_0,\ \sigma=\sigma'=2,\ \gamma=1\).

\begin{theorem}[Boundary condensation with the full transfer matrix]
\label{pdm:thm-condensation}
Define
\[
 A_i=\begin{pmatrix}2&-\beta_i\\1&0\end{pmatrix},
 \qquad M=\begin{pmatrix}2&1\\1&0\end{pmatrix}.
\]
We have the integral matrix equality and its determinant identity
\[
 A_0A_1\cdots A_{n-1}M
   =\begin{pmatrix}\rho&\sigma'\\\sigma&\gamma\end{pmatrix},
 \qquad \sigma\sigma'=b+\gamma\rho .
\]
On \(D(b)\), both sides are invertible, and the inverse of the
displayed product is
\[
 M^{-1}A_{n-1}^{-1}\cdots A_0^{-1},\qquad
 M^{-1}=\begin{pmatrix}0&1\\1&-2\end{pmatrix},\qquad
 A_i^{-1}=\begin{pmatrix}0&1\\-\beta_i^{-1}&2\beta_i^{-1}\end{pmatrix}.
\]
These inverse products and the integral identity commute with
every base change.
\end{theorem}
~~~~

**Evidence**

~~~~text
Fix \(n\geq1\), put \(m=n+2\), and let \(R\) be a commutative ring.
We use the ordered bases
\[
 E=(a_{-1},a_0,\ldots,a_n),\qquad
 F=(b_0,b_1,\ldots,b_{n+1}).
\]
Matrix positions in either basis run from \(0\) to \(n+1\).
Let \(P\) have diagonal entries \(1\), entries \(-2\) immediately
below the diagonal, entries \(\beta_r\) in position \((r+2,r)\),
and all other entries zero. We define
\[
 \langle x,y\rangle=x^tPy,\qquad
 j_F:F\longrightarrow E^\vee,\quad y\longmapsto\langle -,y\rangle,
 \qquad
 j_E:E\longrightarrow F^\vee,\quad x\longmapsto\langle x,-\rangle .
\]
Thus the matrices of \(j_F,j_E\) are \(P,P^t\), respectively.
For \(0\leq i,j\leq n\), set
\[
 q_i=\prod_{k=0}^{i-1}\beta_k,\qquad
 r_j=\prod_{k=j}^{n-1}\beta_k,\qquad
 b=\prod_{k=0}^{n-1}\beta_k.
\]
Empty products are \(1\). Our quadratic polynomials are
\begin{align}
 Q_E(x)&=\sum_{i=0}^nq_ix_i^2-x_{-1}x_0
                    -\sum_{i=0}^{n-1}q_{i+1}x_ix_{i+1},
                    \label{pdm:eq-forms-e}\\
 Q_F(y)&=\sum_{j=0}^nr_jy_j^2-\sum_{j=0}^nr_jy_jy_{j+1}.
                    \label{pdm:eq-forms-f}
\end{align}
We write \(G:E\to E^\vee\) and \(G':F\to F^\vee\) for the
polar maps, so that \(G(x)(z)=Q_E(x+z)-Q_E(x)-Q_E(z)\).
The matrices \(G,G'\) are symmetric. We define
\[
 \Psi=j_F^{-1}G:E\longrightarrow F,\qquad
 \Psi'=j_E^{-1}G':F\longrightarrow E.
\]
Their matrices are \(P^{-1}G\) and \(P^{-t}G'\).
The inverses of \(j_E,j_F\) are established in the next proof.

\subsection{Integral dual bases and their changes of coordinates}

We use the continuants \(L_0=1,L_1=2\) of
Theorem~\ref{awc:thm-weighted-continuants}. Their right endpoint
recursion is
\[
 L_r(\beta_s,\ldots,\beta_{s+r-2})
 =2L_{r-1}(\beta_s,\ldots,\beta_{s+r-3})
  -\beta_{s+r-2}L_{r-2}(\beta_s,\ldots,\beta_{s+r-4}).
\]
The empty list in \(L_1\) is understood literally.

\subsection{The four boundary continuants}

We put
\[
 \begin{aligned}
 \rho&=L_{n+1}(\beta_0,\ldots,\beta_{n-1}),&
 \sigma&=L_n(\beta_1,\ldots,\beta_{n-1}),\\
 \sigma'&=L_n(\beta_0,\ldots,\beta_{n-2}),&
 \gamma&=L_{n-1}(\beta_1,\ldots,\beta_{n-2}).
 \end{aligned}
\]
At \(n=1\) these conventions give
\(\rho=4-\beta_0,\ \sigma=\sigma'=2,\ \gamma=1\).

\begin{theorem}[Boundary condensation with the full transfer matrix]
\label{pdm:thm-condensation}
Define
\[
 A_i=\begin{pmatrix}2&-\beta_i\\1&0\end{pmatrix},
 \qquad M=\begin{pmatrix}2&1\\1&0\end{pmatrix}.
\]
We have the integral matrix equality and its determinant identity
\[
 A_0A_1\cdots A_{n-1}M
   =\begin{pmatrix}\rho&\sigma'\\\sigma&\gamma\end{pmatrix},
 \qquad \sigma\sigma'=b+\gamma\rho .
\]
On \(D(b)\), both sides are invertible, and the inverse of the
displayed product is
\[
 M^{-1}A_{n-1}^{-1}\cdots A_0^{-1},\qquad
 M^{-1}=\begin{pmatrix}0&1\\1&-2\end{pmatrix},\qquad
 A_i^{-1}=\begin{pmatrix}0&1\\-\beta_i^{-1}&2\beta_i^{-1}\end{pmatrix}.
\]
These inverse products and the integral identity commute with
every base change.
\end{theorem}
~~~~

**Scope**

~~~~text
What still holds: The complete transfer-product theorem proves all four boundary entries and \(\sigma\sigma^\prime=b+\gamma\rho\) integrally, with both inverse products on \(D(b)\).
~~~~

**Attribution**  
Separate view-end clocks were not captured. The truncated first61/63 image and65/67/69 transcript result is excluded; successful later full calls supply the actual reading. Check events recorded: independent re-proof; targeted proof check; used and rechecked in this run. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C72-SF\_CONDENSATION

## T4-IV-SF-C72-SF_DUAL_BASES

**Documented** · The integral dual-basis theorem proves both inverse pairings, all basis-change and typed polar maps. The unsigned physical57 determinant and physical61 reversed length are refuted by the exact sign/transpose and rank/evaluation calculations. The general physical59 diagonal specializes by \\(\\lambda\_i=-1\\), with its coefficient quotient and section.

Cote72 physical57,59,61,63

*Version*  
Complete originalPDF and supplied French, with literal sign/subscript and graphical alternatives retained

**Reading or claim**

~~~~text
\label{pdm:sf-dual-bases}
For Original295 we have read the complete original images and the
complete supplied French text of cote72, physical pages57,59,61,63
\cite{GrothCote72,PriorDualPolarBasesC7}.
The source on page59 permits diagonal coefficients
\(\mu_i=\lambda_i-1\). Our reflection specialization is the explicit
ring homomorphism
\[
 \mathbb Z[\beta_0,\ldots,\beta_{n-1},\lambda_0,\ldots,\lambda_n]
 \longrightarrow\mathbb Z[\beta_0,\ldots,\beta_{n-1}],
 \qquad \lambda_i\longmapsto-1,\quad\beta_i\longmapsto\beta_i .
\]
The inclusion of the \(\beta\)-polynomial ring is a section, and
the quotient kernel is generated by the \(\lambda_i+1\).
It sends \(\mu_i\) to \(-2\) and gives exactly the matrix \(P\)
used in Theorem~\ref{pdm:thm-dual-bases}.

We preserve the source stars and distinguish their displayed
identifications through actual maps. For the coefficient functionals
\(a_i^\vee\in E^\vee\) and \(b_j^\vee\in F^\vee\), the vectors
represented by the two dual expansions are
\[
 j_F^{-1}(a_i^\vee)=P^{-1}e_{i+1}\in F,\qquad
 j_E^{-1}(b_j^\vee)=P^{-t}e_j\in E .
\]
Applying \(j_F\) or \(j_E\) gives the original coefficient functional,
and applying the displayed inverses again recovers the vector.
These two identity composites prove the precise interpretation
of each expansion, including its endpoint cases.
The early positive diagonal map on page57 sends \(a_i\) to
\(q_i b_i\), whereas the later polar formula sends \(a_i\) to
\(-q_i b_i\). On the span of \(a_0,\ldots,a_n\), their exact
comparison is multiplication by \(-1\) in \(F\), whose inverse
is itself. Under \(j_F\), the former map gives
\(-G|_{\langle a_0,\ldots,a_n\rangle}\) and the latter gives
\(G|_{\langle a_0,\ldots,a_n\rangle}\).
Thus we retain both written signs and supply their comparison.

The determinant displayed at the bottom of physical57 has
diagonal \(-2\), superdiagonal \(1\), and subdiagonal \(\beta_i\).
The source identifies it with \(\rho\). The precise matrix map is
\(H=-T^t\), and the proved determinant is
\((-1)^{n+1}\rho\). At \(n=2,\beta_0=\beta_1=1\), evaluation
in \(\mathbb Z\) gives \(\rho=4\) and \(\det H=-4\).
The evaluation homomorphism sends both sides of the claimed
unsigned polynomial identity to these explicit different integers.

Physical61 prints the forward interval length \(j-i+2\) and
the reversed interval length \(j-i+1\) with the same \(j-i+1\)
parameters. Our reversal has length \(j-i+2\) on both sides.
The index reversal \(k\mapsto j+i-k\) is its own inverse, and
the permutation-matrix identity of
Theorem~\ref{awc:thm-weighted-continuants} proves the determinant
equality. With \(j=i\), the forward value is \(4-\beta_i\);
the length-one continuant is the constant \(2\) and has no
parameter slot. Under evaluation \(\beta_i\mapsto0\), these
become \(4\) and \(2\). We record both the arity issue and this
explicit polynomial evaluation, rather than silently changing
the source subscript.
~~~~

**Correction or proposal**

~~~~text
\label{pdm:sf-dual-bases}
For Original295 we have read the complete original images and the
complete supplied French text of cote72, physical pages57,59,61,63
\cite{GrothCote72,PriorDualPolarBasesC7}.
The source on page59 permits diagonal coefficients
\(\mu_i=\lambda_i-1\). Our reflection specialization is the explicit
ring homomorphism
\[
 \mathbb Z[\beta_0,\ldots,\beta_{n-1},\lambda_0,\ldots,\lambda_n]
 \longrightarrow\mathbb Z[\beta_0,\ldots,\beta_{n-1}],
 \qquad \lambda_i\longmapsto-1,\quad\beta_i\longmapsto\beta_i .
\]
The inclusion of the \(\beta\)-polynomial ring is a section, and
the quotient kernel is generated by the \(\lambda_i+1\).
It sends \(\mu_i\) to \(-2\) and gives exactly the matrix \(P\)
used in Theorem~\ref{pdm:thm-dual-bases}.

We preserve the source stars and distinguish their displayed
identifications through actual maps. For the coefficient functionals
\(a_i^\vee\in E^\vee\) and \(b_j^\vee\in F^\vee\), the vectors
represented by the two dual expansions are
\[
 j_F^{-1}(a_i^\vee)=P^{-1}e_{i+1}\in F,\qquad
 j_E^{-1}(b_j^\vee)=P^{-t}e_j\in E .
\]
Applying \(j_F\) or \(j_E\) gives the original coefficient functional,
and applying the displayed inverses again recovers the vector.
These two identity composites prove the precise interpretation
of each expansion, including its endpoint cases.
The early positive diagonal map on page57 sends \(a_i\) to
\(q_i b_i\), whereas the later polar formula sends \(a_i\) to
\(-q_i b_i\). On the span of \(a_0,\ldots,a_n\), their exact
comparison is multiplication by \(-1\) in \(F\), whose inverse
is itself. Under \(j_F\), the former map gives
\(-G|_{\langle a_0,\ldots,a_n\rangle}\) and the latter gives
\(G|_{\langle a_0,\ldots,a_n\rangle}\).
Thus we retain both written signs and supply their comparison.

The determinant displayed at the bottom of physical57 has
diagonal \(-2\), superdiagonal \(1\), and subdiagonal \(\beta_i\).
The source identifies it with \(\rho\). The precise matrix map is
\(H=-T^t\), and the proved determinant is
\((-1)^{n+1}\rho\). At \(n=2,\beta_0=\beta_1=1\), evaluation
in \(\mathbb Z\) gives \(\rho=4\) and \(\det H=-4\).
The evaluation homomorphism sends both sides of the claimed
unsigned polynomial identity to these explicit different integers.

Physical61 prints the forward interval length \(j-i+2\) and
the reversed interval length \(j-i+1\) with the same \(j-i+1\)
parameters. Our reversal has length \(j-i+2\) on both sides.
The index reversal \(k\mapsto j+i-k\) is its own inverse, and
the permutation-matrix identity of
Theorem~\ref{awc:thm-weighted-continuants} proves the determinant
equality. With \(j=i\), the forward value is \(4-\beta_i\);
the length-one continuant is the constant \(2\) and has no
parameter slot. Under evaluation \(\beta_i\mapsto0\), these
become \(4\) and \(2\). We record both the arity issue and this
explicit polynomial evaluation, rather than silently changing
the source subscript.

Fix \(n\geq1\), put \(m=n+2\), and let \(R\) be a commutative ring.
We use the ordered bases
\[
 E=(a_{-1},a_0,\ldots,a_n),\qquad
 F=(b_0,b_1,\ldots,b_{n+1}).
\]
Matrix positions in either basis run from \(0\) to \(n+1\).
Let \(P\) have diagonal entries \(1\), entries \(-2\) immediately
below the diagonal, entries \(\beta_r\) in position \((r+2,r)\),
and all other entries zero. We define
\[
 \langle x,y\rangle=x^tPy,\qquad
 j_F:F\longrightarrow E^\vee,\quad y\longmapsto\langle -,y\rangle,
 \qquad
 j_E:E\longrightarrow F^\vee,\quad x\longmapsto\langle x,-\rangle .
\]
Thus the matrices of \(j_F,j_E\) are \(P,P^t\), respectively.
For \(0\leq i,j\leq n\), set
\[
 q_i=\prod_{k=0}^{i-1}\beta_k,\qquad
 r_j=\prod_{k=j}^{n-1}\beta_k,\qquad
 b=\prod_{k=0}^{n-1}\beta_k.
\]
Empty products are \(1\). Our quadratic polynomials are
\begin{align}
 Q_E(x)&=\sum_{i=0}^nq_ix_i^2-x_{-1}x_0
                    -\sum_{i=0}^{n-1}q_{i+1}x_ix_{i+1},
                    \label{pdm:eq-forms-e}\\
 Q_F(y)&=\sum_{j=0}^nr_jy_j^2-\sum_{j=0}^nr_jy_jy_{j+1}.
                    \label{pdm:eq-forms-f}
\end{align}
We write \(G:E\to E^\vee\) and \(G':F\to F^\vee\) for the
polar maps, so that \(G(x)(z)=Q_E(x+z)-Q_E(x)-Q_E(z)\).
The matrices \(G,G'\) are symmetric. We define
\[
 \Psi=j_F^{-1}G:E\longrightarrow F,\qquad
 \Psi'=j_E^{-1}G':F\longrightarrow E.
\]
Their matrices are \(P^{-1}G\) and \(P^{-t}G'\).
The inverses of \(j_E,j_F\) are established in the next proof.

\subsection{Integral dual bases and their changes of coordinates}

We use the continuants \(L_0=1,L_1=2\) of
Theorem~\ref{awc:thm-weighted-continuants}. Their right endpoint
recursion is
\[
 L_r(\beta_s,\ldots,\beta_{s+r-2})
 =2L_{r-1}(\beta_s,\ldots,\beta_{s+r-3})
  -\beta_{s+r-2}L_{r-2}(\beta_s,\ldots,\beta_{s+r-4}).
\]
The empty list in \(L_1\) is understood literally.

\begin{theorem}[Integral dual bases and typed polar maps]
\label{pdm:thm-dual-bases}
The two products \(PP^{-1}\) and \(P^{-1}P\) are the identity, where
\[
 (P^{-1})_{rs}=
 \begin{cases}
  0&r<s,\\
  1&r=s,\\
  L_{r-s}(\beta_s,\ldots,\beta_{r-2})&r>s.
 \end{cases}
\]
In particular \(j_F,j_E\) are isomorphisms over every \(R\).
For changes of basis \(x=Sx_{\mathrm{new}}\) and
\(y=Ty_{\mathrm{new}}\), with \(S,T\) invertible, the matrices are
\[
 \begin{aligned}
 P_{\mathrm{new}}&=S^tPT,&
 G_{\mathrm{new}}&=S^tGS,&
 G'_{\mathrm{new}}&=T^tG'T,\\
 \Psi_{\mathrm{new}}&=T^{-1}\Psi S,&
 \Psi'_{\mathrm{new}}&=S^{-1}\Psi'T .
 \end{aligned}
\]
The polar symmetries, with the displayed domains, are
\[
 \Psi^\vee j_E=j_F\Psi:E\longrightarrow E^\vee,\qquad
 (\Psi')^\vee j_F=j_E\Psi':F\longrightarrow F^\vee .
\]
All these formulas commute with arbitrary scalar extension.
Let \(H_{n+1}\) have diagonal \(-2\), superdiagonal \(1\), and
subdiagonal \(\beta_0,\ldots,\beta_{n-1}\). Put
\(\rho=L_{n+1}(\beta_0,\ldots,\beta_{n-1})\).
Then
\[
 H_{n+1}=-T_{n+1}(\beta_0,\ldots,\beta_{n-1})^t,\qquad
 \det H_{n+1}=(-1)^{n+1}\rho ,
\]
where \(T\) is the tridiagonal matrix of
Theorem~\ref{awc:thm-weighted-continuants}, with diagonal \(2\),
subdiagonal \(-1\), and superdiagonal \(-\beta_i\).
\end{theorem}
~~~~

**Evidence**

~~~~text
Fix \(n\geq1\), put \(m=n+2\), and let \(R\) be a commutative ring.
We use the ordered bases
\[
 E=(a_{-1},a_0,\ldots,a_n),\qquad
 F=(b_0,b_1,\ldots,b_{n+1}).
\]
Matrix positions in either basis run from \(0\) to \(n+1\).
Let \(P\) have diagonal entries \(1\), entries \(-2\) immediately
below the diagonal, entries \(\beta_r\) in position \((r+2,r)\),
and all other entries zero. We define
\[
 \langle x,y\rangle=x^tPy,\qquad
 j_F:F\longrightarrow E^\vee,\quad y\longmapsto\langle -,y\rangle,
 \qquad
 j_E:E\longrightarrow F^\vee,\quad x\longmapsto\langle x,-\rangle .
\]
Thus the matrices of \(j_F,j_E\) are \(P,P^t\), respectively.
For \(0\leq i,j\leq n\), set
\[
 q_i=\prod_{k=0}^{i-1}\beta_k,\qquad
 r_j=\prod_{k=j}^{n-1}\beta_k,\qquad
 b=\prod_{k=0}^{n-1}\beta_k.
\]
Empty products are \(1\). Our quadratic polynomials are
\begin{align}
 Q_E(x)&=\sum_{i=0}^nq_ix_i^2-x_{-1}x_0
                    -\sum_{i=0}^{n-1}q_{i+1}x_ix_{i+1},
                    \label{pdm:eq-forms-e}\\
 Q_F(y)&=\sum_{j=0}^nr_jy_j^2-\sum_{j=0}^nr_jy_jy_{j+1}.
                    \label{pdm:eq-forms-f}
\end{align}
We write \(G:E\to E^\vee\) and \(G':F\to F^\vee\) for the
polar maps, so that \(G(x)(z)=Q_E(x+z)-Q_E(x)-Q_E(z)\).
The matrices \(G,G'\) are symmetric. We define
\[
 \Psi=j_F^{-1}G:E\longrightarrow F,\qquad
 \Psi'=j_E^{-1}G':F\longrightarrow E.
\]
Their matrices are \(P^{-1}G\) and \(P^{-t}G'\).
The inverses of \(j_E,j_F\) are established in the next proof.

\subsection{Integral dual bases and their changes of coordinates}

We use the continuants \(L_0=1,L_1=2\) of
Theorem~\ref{awc:thm-weighted-continuants}. Their right endpoint
recursion is
\[
 L_r(\beta_s,\ldots,\beta_{s+r-2})
 =2L_{r-1}(\beta_s,\ldots,\beta_{s+r-3})
  -\beta_{s+r-2}L_{r-2}(\beta_s,\ldots,\beta_{s+r-4}).
\]
The empty list in \(L_1\) is understood literally.

\begin{theorem}[Integral dual bases and typed polar maps]
\label{pdm:thm-dual-bases}
The two products \(PP^{-1}\) and \(P^{-1}P\) are the identity, where
\[
 (P^{-1})_{rs}=
 \begin{cases}
  0&r<s,\\
  1&r=s,\\
  L_{r-s}(\beta_s,\ldots,\beta_{r-2})&r>s.
 \end{cases}
\]
In particular \(j_F,j_E\) are isomorphisms over every \(R\).
For changes of basis \(x=Sx_{\mathrm{new}}\) and
\(y=Ty_{\mathrm{new}}\), with \(S,T\) invertible, the matrices are
\[
 \begin{aligned}
 P_{\mathrm{new}}&=S^tPT,&
 G_{\mathrm{new}}&=S^tGS,&
 G'_{\mathrm{new}}&=T^tG'T,\\
 \Psi_{\mathrm{new}}&=T^{-1}\Psi S,&
 \Psi'_{\mathrm{new}}&=S^{-1}\Psi'T .
 \end{aligned}
\]
The polar symmetries, with the displayed domains, are
\[
 \Psi^\vee j_E=j_F\Psi:E\longrightarrow E^\vee,\qquad
 (\Psi')^\vee j_F=j_E\Psi':F\longrightarrow F^\vee .
\]
All these formulas commute with arbitrary scalar extension.
Let \(H_{n+1}\) have diagonal \(-2\), superdiagonal \(1\), and
subdiagonal \(\beta_0,\ldots,\beta_{n-1}\). Put
\(\rho=L_{n+1}(\beta_0,\ldots,\beta_{n-1})\).
Then
\[
 H_{n+1}=-T_{n+1}(\beta_0,\ldots,\beta_{n-1})^t,\qquad
 \det H_{n+1}=(-1)^{n+1}\rho ,
\]
where \(T\) is the tridiagonal matrix of
Theorem~\ref{awc:thm-weighted-continuants}, with diagonal \(2\),
subdiagonal \(-1\), and superdiagonal \(-\beta_i\).
\end{theorem}
~~~~

**Scope**

~~~~text
What still holds: The integral dual-basis theorem proves both inverse pairings, all basis-change and typed polar maps. The unsigned physical57 determinant and physical61 reversed length are refuted by the exact sign/transpose and rank/evaluation calculations. The general physical59 diagonal specializes by \(\lambda_i=-1\), with its coefficient quotient and section.
~~~~

**Attribution**  
Separate view-end clocks were not captured. The truncated first61/63 image and65/67/69 transcript result is excluded; successful later full calls supply the actual reading. Check events recorded: independent re-proof; targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C72-SF\_DUAL\_BASES

## T4-IV-SF-C72-SF_DUAL_VERTICES

**Documented** · The construction, all integral norms, every individual coefficient ideal \\((\\sigma,\\gamma)\\), exact zero scheme and linear rank-three coefficient \\(\\alpha\_1+2\\) are proved. The historical false-as-stated label remains historical metadata only: raw69 ink is ambiguous, the linear reading agrees, and both distinct squared candidates are refuted with their respective polynomial differences.

Cote72 physical63,65,67,69

*Version*  
Complete originalPDF and supplied French, with literal sign/subscript and graphical alternatives retained

**Reading or claim**

~~~~text
\label{pdm:sf-dual-vertices}
For Original298, physical63,65,67,69
\cite{PriorDualVerticesC7}, physical65 states the vanishing
criterion for an individually fixed \(t_i\).
Theorem~\ref{pdm:thm-dual-vertices} proves this stronger scope by
identifying each coefficient ideal with \((\sigma,\gamma)\).
The last two coefficients of \(t_{n+1}\) generate this ideal, and
the explicitly invertible reflection chain transports it to
each other vertex. The resulting equality is an equality of
closed subschemes over every base.

For the rank-three example, the inverse-column calculation gives
\[
 t_3=-\beta_0\beta_1a_{-1}+\beta_1a_1+2a_2 .
\]
The ring isomorphism \(\beta_i\mapsto\alpha_i+2\), with inverse
\(\alpha_i\mapsto\beta_i-2\), gives coefficient \(\alpha_1+2\).
The supplied French transcript preserves a graphical uncertainty
between \(\alpha_1\) and \(\alpha_1^2\) inside a coefficient
beginning with \(2+\). We retain this uncertainty after viewing
the full original. The linear reading agrees with the exact
calculation. For the alternative squared reading, the coefficient
difference is
\[
 (2+\alpha_1^2)-(2+\alpha_1)=\alpha_1^2-\alpha_1.
\]
Evaluation \(\alpha_1\mapsto2\) gives difference \(2\).
The historical index also abbreviates the rejected candidate as
\(\alpha_1^2\); its exact difference from the proved coefficient is
\(\alpha_1^2-\alpha_1-2\), which evaluates to \(-2\) at
\(\alpha_1=0\). We do not decide the ambiguous ink by identifying
these two candidate polynomials.
The norm follows from the same integral calculation:
\[
 Q_E(t_3)=\beta_0\beta_1(4-\beta_1)
       =(\alpha_0+2)(4-\alpha_1^2).
\]
The displayed substitution proves both expressions equal.
All divisions by \(2\) in this discussion denote the already
constructed integral half-continuants before specialization.

The four historical assessments are dated26 November2026 in the
supplied index. They cite previous written checks and finite
programs. Those checks, programs, and outputs have not been opened
or executed for this block. Their assertions retain their prior
credit, and the fresh proofs and independent comparisons have
their own recorded chronology. No individual historical author,
model, or mode is supplied at the four indexed claim locations.
The bounded Conley--Ovsienko primary reading already recorded
with Originals287--289 is reused for the determinant and transfer
framework \cite{ConleyOvsienkoContinuantsC7}. We claim no additional
complete human proof of the present compound results.
~~~~

**Correction or proposal**

~~~~text
\label{pdm:sf-dual-vertices}
For Original298, physical63,65,67,69
\cite{PriorDualVerticesC7}, physical65 states the vanishing
criterion for an individually fixed \(t_i\).
Theorem~\ref{pdm:thm-dual-vertices} proves this stronger scope by
identifying each coefficient ideal with \((\sigma,\gamma)\).
The last two coefficients of \(t_{n+1}\) generate this ideal, and
the explicitly invertible reflection chain transports it to
each other vertex. The resulting equality is an equality of
closed subschemes over every base.

For the rank-three example, the inverse-column calculation gives
\[
 t_3=-\beta_0\beta_1a_{-1}+\beta_1a_1+2a_2 .
\]
The ring isomorphism \(\beta_i\mapsto\alpha_i+2\), with inverse
\(\alpha_i\mapsto\beta_i-2\), gives coefficient \(\alpha_1+2\).
The supplied French transcript preserves a graphical uncertainty
between \(\alpha_1\) and \(\alpha_1^2\) inside a coefficient
beginning with \(2+\). We retain this uncertainty after viewing
the full original. The linear reading agrees with the exact
calculation. For the alternative squared reading, the coefficient
difference is
\[
 (2+\alpha_1^2)-(2+\alpha_1)=\alpha_1^2-\alpha_1.
\]
Evaluation \(\alpha_1\mapsto2\) gives difference \(2\).
The historical index also abbreviates the rejected candidate as
\(\alpha_1^2\); its exact difference from the proved coefficient is
\(\alpha_1^2-\alpha_1-2\), which evaluates to \(-2\) at
\(\alpha_1=0\). We do not decide the ambiguous ink by identifying
these two candidate polynomials.
The norm follows from the same integral calculation:
\[
 Q_E(t_3)=\beta_0\beta_1(4-\beta_1)
       =(\alpha_0+2)(4-\alpha_1^2).
\]
The displayed substitution proves both expressions equal.
All divisions by \(2\) in this discussion denote the already
constructed integral half-continuants before specialization.

The four historical assessments are dated26 November2026 in the
supplied index. They cite previous written checks and finite
programs. Those checks, programs, and outputs have not been opened
or executed for this block. Their assertions retain their prior
credit, and the fresh proofs and independent comparisons have
their own recorded chronology. No individual historical author,
model, or mode is supplied at the four indexed claim locations.
The bounded Conley--Ovsienko primary reading already recorded
with Originals287--289 is reused for the determinant and transfer
framework \cite{ConleyOvsienkoContinuantsC7}. We claim no additional
complete human proof of the present compound results.

Fix \(n\geq1\), put \(m=n+2\), and let \(R\) be a commutative ring.
We use the ordered bases
\[
 E=(a_{-1},a_0,\ldots,a_n),\qquad
 F=(b_0,b_1,\ldots,b_{n+1}).
\]
Matrix positions in either basis run from \(0\) to \(n+1\).
Let \(P\) have diagonal entries \(1\), entries \(-2\) immediately
below the diagonal, entries \(\beta_r\) in position \((r+2,r)\),
and all other entries zero. We define
\[
 \langle x,y\rangle=x^tPy,\qquad
 j_F:F\longrightarrow E^\vee,\quad y\longmapsto\langle -,y\rangle,
 \qquad
 j_E:E\longrightarrow F^\vee,\quad x\longmapsto\langle x,-\rangle .
\]
Thus the matrices of \(j_F,j_E\) are \(P,P^t\), respectively.
For \(0\leq i,j\leq n\), set
\[
 q_i=\prod_{k=0}^{i-1}\beta_k,\qquad
 r_j=\prod_{k=j}^{n-1}\beta_k,\qquad
 b=\prod_{k=0}^{n-1}\beta_k.
\]
Empty products are \(1\). Our quadratic polynomials are
\begin{align}
 Q_E(x)&=\sum_{i=0}^nq_ix_i^2-x_{-1}x_0
                    -\sum_{i=0}^{n-1}q_{i+1}x_ix_{i+1},
                    \label{pdm:eq-forms-e}\\
 Q_F(y)&=\sum_{j=0}^nr_jy_j^2-\sum_{j=0}^nr_jy_jy_{j+1}.
                    \label{pdm:eq-forms-f}
\end{align}
We write \(G:E\to E^\vee\) and \(G':F\to F^\vee\) for the
polar maps, so that \(G(x)(z)=Q_E(x+z)-Q_E(x)-Q_E(z)\).
The matrices \(G,G'\) are symmetric. We define
\[
 \Psi=j_F^{-1}G:E\longrightarrow F,\qquad
 \Psi'=j_E^{-1}G':F\longrightarrow E.
\]
Their matrices are \(P^{-1}G\) and \(P^{-t}G'\).
The inverses of \(j_E,j_F\) are established in the next proof.

\subsection{Integral dual bases and their changes of coordinates}

We use the continuants \(L_0=1,L_1=2\) of
Theorem~\ref{awc:thm-weighted-continuants}. Their right endpoint
recursion is
\[
 L_r(\beta_s,\ldots,\beta_{s+r-2})
 =2L_{r-1}(\beta_s,\ldots,\beta_{s+r-3})
  -\beta_{s+r-2}L_{r-2}(\beta_s,\ldots,\beta_{s+r-4}).
\]
The empty list in \(L_1\) is understood literally.

\subsection{The four boundary continuants}

We put
\[
 \begin{aligned}
 \rho&=L_{n+1}(\beta_0,\ldots,\beta_{n-1}),&
 \sigma&=L_n(\beta_1,\ldots,\beta_{n-1}),\\
 \sigma'&=L_n(\beta_0,\ldots,\beta_{n-2}),&
 \gamma&=L_{n-1}(\beta_1,\ldots,\beta_{n-2}).
 \end{aligned}
\]
At \(n=1\) these conventions give
\(\rho=4-\beta_0,\ \sigma=\sigma'=2,\ \gamma=1\).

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

\begin{theorem}[Polar compositions and the exact inverse locus]
\label{pdm:thm-composition}
The maps \(\tau_i,\tau'_i\) are quadratic isometries and involutions.
Their common fixed modules are \(Ru,Ru'\); the inverse coefficient
maps are the last coefficient in \(E\) and the first coefficient
in \(F\), respectively. These equalities hold after every base change.
For \(0\leq i\leq n\),
\[
 \begin{aligned}
 \Psi a_i&=-q_i b_i,& \Psi a_{-1}&=-h,&
 \Psi u&=-\sigma u',\\
 \Psi'b_i&=-r_i a_i,& \Psi'b_{n+1}&=-v,&
 \Psi'u'&=-\sigma'u .
 \end{aligned}
\]
We have the functional and intertwining identities
\[
 \begin{gathered}
 \pi'\Psi=-\sigma\pi,\qquad \pi\Psi'=-\sigma'\pi',\\
 \Psi\tau_i=\tau'_i\Psi,\qquad
 \Psi'\tau'_i=\tau_i\Psi'.
 \end{gathered}
\]
The full compositions are
\[
 \Psi'\Psi=bI_E+\gamma u\pi,\qquad
 \Psi\Psi'=bI_F+\gamma u'\pi'.
\]
Define the integral map
\[
 \Theta=\sigma\Psi'+\gamma u\pi':F\longrightarrow E.
\]
Then
\[
 \Theta\Psi=b\sigma I_E,\qquad
 \Psi\Theta=b\sigma I_F,\qquad
 \Theta u'=-bu,\qquad \Theta\tau'_i=\tau_i\Theta.
\]
The isomorphism locus of \(\Psi\) is exactly \(D(b\sigma)\), with
two-sided inverse \((b\sigma)^{-1}\Theta\). The determinants are
\[
 \det\Psi=-\left(\prod_{k=0}^{n-1}\beta_k^{\,n-k}\right)\sigma,
 \qquad
 \det\Psi'=-\left(\prod_{k=0}^{n-1}\beta_k^{\,k+1}\right)\sigma'.
\]
The basis reversal
\[
 J:F(\beta_0,\ldots,\beta_{n-1})
     \longrightarrow E(\beta_{n-1},\ldots,\beta_0),\qquad
 b_j\longmapsto a_{n-j}
\]
is an isometry \(Q_F=Q_{E,\mathrm{rev}}\circ J\).
Its inverse sends \(a_i\) to \(b_{n-i}\).
All displayed identities commute with arbitrary scalar extension.
\end{theorem}

\subsection{The dual vertices and their zero schemes}

For \(0\leq i\leq n+1\), define
\[
 s'_i=\sum_{j=i}^{n+1}b_j,\qquad t_i=\Theta s'_i .
\]
The suffix basis has inverse formulas
\[
 b_i=s'_i-s'_{i+1}\quad(0\leq i\leq n),\qquad
 b_{n+1}=s'_{n+1}.
\]
For a continuant of length \(r\), let
\(\widehat L_r=L_r\) for even \(r\), and let
\(\widehat L_r=L_r/2\) for odd \(r\), where the latter is the
integral polynomial supplied by
Theorem~\ref{awc:thm-matching-parity}.
We use \(\widehat\rho,\widehat\sigma,\widehat{\sigma'},
\widehat\gamma\) with their respective lengths \(n+1,n,n,n-1\).
Their products satisfy
\[
 \rho\sigma=2\widehat\rho\,\widehat\sigma,\qquad
 \sigma'\gamma=2\widehat{\sigma'}\,\widehat\gamma,\qquad
 \sigma\gamma=2\widehat\sigma\,\widehat\gamma .
\]

\begin{theorem}[Integral dual vertices, norms, and each zero ideal]
\label{pdm:thm-dual-vertices}
The vertices are given by
\[
 t_{n+1}=\gamma u-\sigma v,\qquad
 t_i=t_{n+1}-\sigma\sum_{j=i}^n r_ja_j
                      \quad(0\leq i\leq n).
\]
They satisfy \(\tau_i t_{i+1}=t_i\). The first, next, and last
coordinates of \(t_{n+1}\) are \(-b,0,\gamma\), respectively.
Their quadratic norms, including in characteristic two, are
\[
 Q_E(u)=-\widehat\rho\,\widehat\sigma,\qquad
 Q_E(v)=-\widehat{\sigma'}\,\widehat\gamma,\qquad
 Q_E(t_i)=b\widehat\sigma\,\widehat\gamma .
\]
For each fixed \(i\), the ideal generated by all coefficients of
\(t_i\) is exactly \((\sigma,\gamma)\). The coefficient ideal of
the whole family has the same value. Thus each zero scheme is
\(V(\sigma,\gamma)\), with its full scheme structure after every
base change, and the equation
\(b=\sigma\sigma'-\gamma\rho\) induces the closed immersion
\[
 V(\sigma,\gamma)\longrightarrow V(b).
\]
For \(n=2\), the last vertex is exactly
\[
 t_3=-\beta_0\beta_1a_{-1}+\beta_1a_1+2a_2 .
\]
Under the mutually inverse coordinate-ring changes
\(\beta_i=\alpha_i+2\) and \(\alpha_i=\beta_i-2\), its
\(a_1\) coefficient is \(\alpha_1+2\).
\end{theorem}
~~~~

**Evidence**

~~~~text
Fix \(n\geq1\), put \(m=n+2\), and let \(R\) be a commutative ring.
We use the ordered bases
\[
 E=(a_{-1},a_0,\ldots,a_n),\qquad
 F=(b_0,b_1,\ldots,b_{n+1}).
\]
Matrix positions in either basis run from \(0\) to \(n+1\).
Let \(P\) have diagonal entries \(1\), entries \(-2\) immediately
below the diagonal, entries \(\beta_r\) in position \((r+2,r)\),
and all other entries zero. We define
\[
 \langle x,y\rangle=x^tPy,\qquad
 j_F:F\longrightarrow E^\vee,\quad y\longmapsto\langle -,y\rangle,
 \qquad
 j_E:E\longrightarrow F^\vee,\quad x\longmapsto\langle x,-\rangle .
\]
Thus the matrices of \(j_F,j_E\) are \(P,P^t\), respectively.
For \(0\leq i,j\leq n\), set
\[
 q_i=\prod_{k=0}^{i-1}\beta_k,\qquad
 r_j=\prod_{k=j}^{n-1}\beta_k,\qquad
 b=\prod_{k=0}^{n-1}\beta_k.
\]
Empty products are \(1\). Our quadratic polynomials are
\begin{align}
 Q_E(x)&=\sum_{i=0}^nq_ix_i^2-x_{-1}x_0
                    -\sum_{i=0}^{n-1}q_{i+1}x_ix_{i+1},
                    \label{pdm:eq-forms-e}\\
 Q_F(y)&=\sum_{j=0}^nr_jy_j^2-\sum_{j=0}^nr_jy_jy_{j+1}.
                    \label{pdm:eq-forms-f}
\end{align}
We write \(G:E\to E^\vee\) and \(G':F\to F^\vee\) for the
polar maps, so that \(G(x)(z)=Q_E(x+z)-Q_E(x)-Q_E(z)\).
The matrices \(G,G'\) are symmetric. We define
\[
 \Psi=j_F^{-1}G:E\longrightarrow F,\qquad
 \Psi'=j_E^{-1}G':F\longrightarrow E.
\]
Their matrices are \(P^{-1}G\) and \(P^{-t}G'\).
The inverses of \(j_E,j_F\) are established in the next proof.

\subsection{Integral dual bases and their changes of coordinates}

We use the continuants \(L_0=1,L_1=2\) of
Theorem~\ref{awc:thm-weighted-continuants}. Their right endpoint
recursion is
\[
 L_r(\beta_s,\ldots,\beta_{s+r-2})
 =2L_{r-1}(\beta_s,\ldots,\beta_{s+r-3})
  -\beta_{s+r-2}L_{r-2}(\beta_s,\ldots,\beta_{s+r-4}).
\]
The empty list in \(L_1\) is understood literally.

\subsection{The four boundary continuants}

We put
\[
 \begin{aligned}
 \rho&=L_{n+1}(\beta_0,\ldots,\beta_{n-1}),&
 \sigma&=L_n(\beta_1,\ldots,\beta_{n-1}),\\
 \sigma'&=L_n(\beta_0,\ldots,\beta_{n-2}),&
 \gamma&=L_{n-1}(\beta_1,\ldots,\beta_{n-2}).
 \end{aligned}
\]
At \(n=1\) these conventions give
\(\rho=4-\beta_0,\ \sigma=\sigma'=2,\ \gamma=1\).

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

\begin{theorem}[Polar compositions and the exact inverse locus]
\label{pdm:thm-composition}
The maps \(\tau_i,\tau'_i\) are quadratic isometries and involutions.
Their common fixed modules are \(Ru,Ru'\); the inverse coefficient
maps are the last coefficient in \(E\) and the first coefficient
in \(F\), respectively. These equalities hold after every base change.
For \(0\leq i\leq n\),
\[
 \begin{aligned}
 \Psi a_i&=-q_i b_i,& \Psi a_{-1}&=-h,&
 \Psi u&=-\sigma u',\\
 \Psi'b_i&=-r_i a_i,& \Psi'b_{n+1}&=-v,&
 \Psi'u'&=-\sigma'u .
 \end{aligned}
\]
We have the functional and intertwining identities
\[
 \begin{gathered}
 \pi'\Psi=-\sigma\pi,\qquad \pi\Psi'=-\sigma'\pi',\\
 \Psi\tau_i=\tau'_i\Psi,\qquad
 \Psi'\tau'_i=\tau_i\Psi'.
 \end{gathered}
\]
The full compositions are
\[
 \Psi'\Psi=bI_E+\gamma u\pi,\qquad
 \Psi\Psi'=bI_F+\gamma u'\pi'.
\]
Define the integral map
\[
 \Theta=\sigma\Psi'+\gamma u\pi':F\longrightarrow E.
\]
Then
\[
 \Theta\Psi=b\sigma I_E,\qquad
 \Psi\Theta=b\sigma I_F,\qquad
 \Theta u'=-bu,\qquad \Theta\tau'_i=\tau_i\Theta.
\]
The isomorphism locus of \(\Psi\) is exactly \(D(b\sigma)\), with
two-sided inverse \((b\sigma)^{-1}\Theta\). The determinants are
\[
 \det\Psi=-\left(\prod_{k=0}^{n-1}\beta_k^{\,n-k}\right)\sigma,
 \qquad
 \det\Psi'=-\left(\prod_{k=0}^{n-1}\beta_k^{\,k+1}\right)\sigma'.
\]
The basis reversal
\[
 J:F(\beta_0,\ldots,\beta_{n-1})
     \longrightarrow E(\beta_{n-1},\ldots,\beta_0),\qquad
 b_j\longmapsto a_{n-j}
\]
is an isometry \(Q_F=Q_{E,\mathrm{rev}}\circ J\).
Its inverse sends \(a_i\) to \(b_{n-i}\).
All displayed identities commute with arbitrary scalar extension.
\end{theorem}

\subsection{The dual vertices and their zero schemes}

For \(0\leq i\leq n+1\), define
\[
 s'_i=\sum_{j=i}^{n+1}b_j,\qquad t_i=\Theta s'_i .
\]
The suffix basis has inverse formulas
\[
 b_i=s'_i-s'_{i+1}\quad(0\leq i\leq n),\qquad
 b_{n+1}=s'_{n+1}.
\]
For a continuant of length \(r\), let
\(\widehat L_r=L_r\) for even \(r\), and let
\(\widehat L_r=L_r/2\) for odd \(r\), where the latter is the
integral polynomial supplied by
Theorem~\ref{awc:thm-matching-parity}.
We use \(\widehat\rho,\widehat\sigma,\widehat{\sigma'},
\widehat\gamma\) with their respective lengths \(n+1,n,n,n-1\).
Their products satisfy
\[
 \rho\sigma=2\widehat\rho\,\widehat\sigma,\qquad
 \sigma'\gamma=2\widehat{\sigma'}\,\widehat\gamma,\qquad
 \sigma\gamma=2\widehat\sigma\,\widehat\gamma .
\]

\begin{theorem}[Integral dual vertices, norms, and each zero ideal]
\label{pdm:thm-dual-vertices}
The vertices are given by
\[
 t_{n+1}=\gamma u-\sigma v,\qquad
 t_i=t_{n+1}-\sigma\sum_{j=i}^n r_ja_j
                      \quad(0\leq i\leq n).
\]
They satisfy \(\tau_i t_{i+1}=t_i\). The first, next, and last
coordinates of \(t_{n+1}\) are \(-b,0,\gamma\), respectively.
Their quadratic norms, including in characteristic two, are
\[
 Q_E(u)=-\widehat\rho\,\widehat\sigma,\qquad
 Q_E(v)=-\widehat{\sigma'}\,\widehat\gamma,\qquad
 Q_E(t_i)=b\widehat\sigma\,\widehat\gamma .
\]
For each fixed \(i\), the ideal generated by all coefficients of
\(t_i\) is exactly \((\sigma,\gamma)\). The coefficient ideal of
the whole family has the same value. Thus each zero scheme is
\(V(\sigma,\gamma)\), with its full scheme structure after every
base change, and the equation
\(b=\sigma\sigma'-\gamma\rho\) induces the closed immersion
\[
 V(\sigma,\gamma)\longrightarrow V(b).
\]
For \(n=2\), the last vertex is exactly
\[
 t_3=-\beta_0\beta_1a_{-1}+\beta_1a_1+2a_2 .
\]
Under the mutually inverse coordinate-ring changes
\(\beta_i=\alpha_i+2\) and \(\alpha_i=\beta_i-2\), its
\(a_1\) coefficient is \(\alpha_1+2\).
\end{theorem}
~~~~

**Scope**

~~~~text
What still holds: The construction, all integral norms, every individual coefficient ideal \((\sigma,\gamma)\), exact zero scheme and linear rank-three coefficient \(\alpha_1+2\) are proved. The historical false-as-stated label remains historical metadata only: raw69 ink is ambiguous, the linear reading agrees, and both distinct squared candidates are refuted with their respective polynomial differences.
~~~~

**Attribution**  
Separate view-end clocks were not captured. The truncated first61/63 image and65/67/69 transcript result is excluded; successful later full calls supply the actual reading. Check events recorded: independent re-proof; targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C72-SF\_DUAL\_VERTICES

## T4-IV-SF-C72-SF_COMPOSITION

**Documented** · Both polar compositions, invariant modules, intertwiners, the integral inverse numerator, exact determinant/isomorphism locus \\(D(b\\sigma)\\), and reversal quadratic isometry are proved over every ring.

Cote72 physical63,67

*Version*  
Complete originalPDF and supplied French, with literal sign/subscript and graphical alternatives retained

**Reading or claim**

~~~~text
\label{pdm:sf-composition}
For Original297, physical63 and67
\cite{PriorPolarCompositionC7}, we retain the exact domains
\(\Psi:E\to F,\Psi':F\to E,\Theta:F\to E\).
Theorem~\ref{pdm:thm-composition} proves both rank-one compositions,
both products involving \(\Theta\), and \(\Theta u'=-bu\).
The two identity composites on \(D(b\sigma)\) are
\[
 ((b\sigma)^{-1}\Theta)\Psi=I_E,\qquad
 \Psi((b\sigma)^{-1}\Theta)=I_F .
\]
Its determinant calculation proves that this is precisely the
isomorphism locus. The integral equality
\(\Theta=\sigma\Psi'+\gamma u\pi'\) remains defined on the
whole coefficient scheme. On physical67 the last vector term
in \(\Theta(b_{n+1})\) is written only as \(\gamma\).
Our map \(R\to E,\ c\mapsto cu\), with inverse last-coordinate
evaluation on its image \(Ru\), makes that term exactly
\(\gamma u\). No inverse of \(\Psi\) outside its proved open
is used.
~~~~

**Correction or proposal**

~~~~text
\label{pdm:sf-composition}
For Original297, physical63 and67
\cite{PriorPolarCompositionC7}, we retain the exact domains
\(\Psi:E\to F,\Psi':F\to E,\Theta:F\to E\).
Theorem~\ref{pdm:thm-composition} proves both rank-one compositions,
both products involving \(\Theta\), and \(\Theta u'=-bu\).
The two identity composites on \(D(b\sigma)\) are
\[
 ((b\sigma)^{-1}\Theta)\Psi=I_E,\qquad
 \Psi((b\sigma)^{-1}\Theta)=I_F .
\]
Its determinant calculation proves that this is precisely the
isomorphism locus. The integral equality
\(\Theta=\sigma\Psi'+\gamma u\pi'\) remains defined on the
whole coefficient scheme. On physical67 the last vector term
in \(\Theta(b_{n+1})\) is written only as \(\gamma\).
Our map \(R\to E,\ c\mapsto cu\), with inverse last-coordinate
evaluation on its image \(Ru\), makes that term exactly
\(\gamma u\). No inverse of \(\Psi\) outside its proved open
is used.

Fix \(n\geq1\), put \(m=n+2\), and let \(R\) be a commutative ring.
We use the ordered bases
\[
 E=(a_{-1},a_0,\ldots,a_n),\qquad
 F=(b_0,b_1,\ldots,b_{n+1}).
\]
Matrix positions in either basis run from \(0\) to \(n+1\).
Let \(P\) have diagonal entries \(1\), entries \(-2\) immediately
below the diagonal, entries \(\beta_r\) in position \((r+2,r)\),
and all other entries zero. We define
\[
 \langle x,y\rangle=x^tPy,\qquad
 j_F:F\longrightarrow E^\vee,\quad y\longmapsto\langle -,y\rangle,
 \qquad
 j_E:E\longrightarrow F^\vee,\quad x\longmapsto\langle x,-\rangle .
\]
Thus the matrices of \(j_F,j_E\) are \(P,P^t\), respectively.
For \(0\leq i,j\leq n\), set
\[
 q_i=\prod_{k=0}^{i-1}\beta_k,\qquad
 r_j=\prod_{k=j}^{n-1}\beta_k,\qquad
 b=\prod_{k=0}^{n-1}\beta_k.
\]
Empty products are \(1\). Our quadratic polynomials are
\begin{align}
 Q_E(x)&=\sum_{i=0}^nq_ix_i^2-x_{-1}x_0
                    -\sum_{i=0}^{n-1}q_{i+1}x_ix_{i+1},
                    \label{pdm:eq-forms-e}\\
 Q_F(y)&=\sum_{j=0}^nr_jy_j^2-\sum_{j=0}^nr_jy_jy_{j+1}.
                    \label{pdm:eq-forms-f}
\end{align}
We write \(G:E\to E^\vee\) and \(G':F\to F^\vee\) for the
polar maps, so that \(G(x)(z)=Q_E(x+z)-Q_E(x)-Q_E(z)\).
The matrices \(G,G'\) are symmetric. We define
\[
 \Psi=j_F^{-1}G:E\longrightarrow F,\qquad
 \Psi'=j_E^{-1}G':F\longrightarrow E.
\]
Their matrices are \(P^{-1}G\) and \(P^{-t}G'\).
The inverses of \(j_E,j_F\) are established in the next proof.

\subsection{Integral dual bases and their changes of coordinates}

We use the continuants \(L_0=1,L_1=2\) of
Theorem~\ref{awc:thm-weighted-continuants}. Their right endpoint
recursion is
\[
 L_r(\beta_s,\ldots,\beta_{s+r-2})
 =2L_{r-1}(\beta_s,\ldots,\beta_{s+r-3})
  -\beta_{s+r-2}L_{r-2}(\beta_s,\ldots,\beta_{s+r-4}).
\]
The empty list in \(L_1\) is understood literally.

\subsection{The four boundary continuants}

We put
\[
 \begin{aligned}
 \rho&=L_{n+1}(\beta_0,\ldots,\beta_{n-1}),&
 \sigma&=L_n(\beta_1,\ldots,\beta_{n-1}),\\
 \sigma'&=L_n(\beta_0,\ldots,\beta_{n-2}),&
 \gamma&=L_{n-1}(\beta_1,\ldots,\beta_{n-2}).
 \end{aligned}
\]
At \(n=1\) these conventions give
\(\rho=4-\beta_0,\ \sigma=\sigma'=2,\ \gamma=1\).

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

\begin{theorem}[Polar compositions and the exact inverse locus]
\label{pdm:thm-composition}
The maps \(\tau_i,\tau'_i\) are quadratic isometries and involutions.
Their common fixed modules are \(Ru,Ru'\); the inverse coefficient
maps are the last coefficient in \(E\) and the first coefficient
in \(F\), respectively. These equalities hold after every base change.
For \(0\leq i\leq n\),
\[
 \begin{aligned}
 \Psi a_i&=-q_i b_i,& \Psi a_{-1}&=-h,&
 \Psi u&=-\sigma u',\\
 \Psi'b_i&=-r_i a_i,& \Psi'b_{n+1}&=-v,&
 \Psi'u'&=-\sigma'u .
 \end{aligned}
\]
We have the functional and intertwining identities
\[
 \begin{gathered}
 \pi'\Psi=-\sigma\pi,\qquad \pi\Psi'=-\sigma'\pi',\\
 \Psi\tau_i=\tau'_i\Psi,\qquad
 \Psi'\tau'_i=\tau_i\Psi'.
 \end{gathered}
\]
The full compositions are
\[
 \Psi'\Psi=bI_E+\gamma u\pi,\qquad
 \Psi\Psi'=bI_F+\gamma u'\pi'.
\]
Define the integral map
\[
 \Theta=\sigma\Psi'+\gamma u\pi':F\longrightarrow E.
\]
Then
\[
 \Theta\Psi=b\sigma I_E,\qquad
 \Psi\Theta=b\sigma I_F,\qquad
 \Theta u'=-bu,\qquad \Theta\tau'_i=\tau_i\Theta.
\]
The isomorphism locus of \(\Psi\) is exactly \(D(b\sigma)\), with
two-sided inverse \((b\sigma)^{-1}\Theta\). The determinants are
\[
 \det\Psi=-\left(\prod_{k=0}^{n-1}\beta_k^{\,n-k}\right)\sigma,
 \qquad
 \det\Psi'=-\left(\prod_{k=0}^{n-1}\beta_k^{\,k+1}\right)\sigma'.
\]
The basis reversal
\[
 J:F(\beta_0,\ldots,\beta_{n-1})
     \longrightarrow E(\beta_{n-1},\ldots,\beta_0),\qquad
 b_j\longmapsto a_{n-j}
\]
is an isometry \(Q_F=Q_{E,\mathrm{rev}}\circ J\).
Its inverse sends \(a_i\) to \(b_{n-i}\).
All displayed identities commute with arbitrary scalar extension.
\end{theorem}
~~~~

**Evidence**

~~~~text
Fix \(n\geq1\), put \(m=n+2\), and let \(R\) be a commutative ring.
We use the ordered bases
\[
 E=(a_{-1},a_0,\ldots,a_n),\qquad
 F=(b_0,b_1,\ldots,b_{n+1}).
\]
Matrix positions in either basis run from \(0\) to \(n+1\).
Let \(P\) have diagonal entries \(1\), entries \(-2\) immediately
below the diagonal, entries \(\beta_r\) in position \((r+2,r)\),
and all other entries zero. We define
\[
 \langle x,y\rangle=x^tPy,\qquad
 j_F:F\longrightarrow E^\vee,\quad y\longmapsto\langle -,y\rangle,
 \qquad
 j_E:E\longrightarrow F^\vee,\quad x\longmapsto\langle x,-\rangle .
\]
Thus the matrices of \(j_F,j_E\) are \(P,P^t\), respectively.
For \(0\leq i,j\leq n\), set
\[
 q_i=\prod_{k=0}^{i-1}\beta_k,\qquad
 r_j=\prod_{k=j}^{n-1}\beta_k,\qquad
 b=\prod_{k=0}^{n-1}\beta_k.
\]
Empty products are \(1\). Our quadratic polynomials are
\begin{align}
 Q_E(x)&=\sum_{i=0}^nq_ix_i^2-x_{-1}x_0
                    -\sum_{i=0}^{n-1}q_{i+1}x_ix_{i+1},
                    \label{pdm:eq-forms-e}\\
 Q_F(y)&=\sum_{j=0}^nr_jy_j^2-\sum_{j=0}^nr_jy_jy_{j+1}.
                    \label{pdm:eq-forms-f}
\end{align}
We write \(G:E\to E^\vee\) and \(G':F\to F^\vee\) for the
polar maps, so that \(G(x)(z)=Q_E(x+z)-Q_E(x)-Q_E(z)\).
The matrices \(G,G'\) are symmetric. We define
\[
 \Psi=j_F^{-1}G:E\longrightarrow F,\qquad
 \Psi'=j_E^{-1}G':F\longrightarrow E.
\]
Their matrices are \(P^{-1}G\) and \(P^{-t}G'\).
The inverses of \(j_E,j_F\) are established in the next proof.

\subsection{Integral dual bases and their changes of coordinates}

We use the continuants \(L_0=1,L_1=2\) of
Theorem~\ref{awc:thm-weighted-continuants}. Their right endpoint
recursion is
\[
 L_r(\beta_s,\ldots,\beta_{s+r-2})
 =2L_{r-1}(\beta_s,\ldots,\beta_{s+r-3})
  -\beta_{s+r-2}L_{r-2}(\beta_s,\ldots,\beta_{s+r-4}).
\]
The empty list in \(L_1\) is understood literally.

\subsection{The four boundary continuants}

We put
\[
 \begin{aligned}
 \rho&=L_{n+1}(\beta_0,\ldots,\beta_{n-1}),&
 \sigma&=L_n(\beta_1,\ldots,\beta_{n-1}),\\
 \sigma'&=L_n(\beta_0,\ldots,\beta_{n-2}),&
 \gamma&=L_{n-1}(\beta_1,\ldots,\beta_{n-2}).
 \end{aligned}
\]
At \(n=1\) these conventions give
\(\rho=4-\beta_0,\ \sigma=\sigma'=2,\ \gamma=1\).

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

\begin{theorem}[Polar compositions and the exact inverse locus]
\label{pdm:thm-composition}
The maps \(\tau_i,\tau'_i\) are quadratic isometries and involutions.
Their common fixed modules are \(Ru,Ru'\); the inverse coefficient
maps are the last coefficient in \(E\) and the first coefficient
in \(F\), respectively. These equalities hold after every base change.
For \(0\leq i\leq n\),
\[
 \begin{aligned}
 \Psi a_i&=-q_i b_i,& \Psi a_{-1}&=-h,&
 \Psi u&=-\sigma u',\\
 \Psi'b_i&=-r_i a_i,& \Psi'b_{n+1}&=-v,&
 \Psi'u'&=-\sigma'u .
 \end{aligned}
\]
We have the functional and intertwining identities
\[
 \begin{gathered}
 \pi'\Psi=-\sigma\pi,\qquad \pi\Psi'=-\sigma'\pi',\\
 \Psi\tau_i=\tau'_i\Psi,\qquad
 \Psi'\tau'_i=\tau_i\Psi'.
 \end{gathered}
\]
The full compositions are
\[
 \Psi'\Psi=bI_E+\gamma u\pi,\qquad
 \Psi\Psi'=bI_F+\gamma u'\pi'.
\]
Define the integral map
\[
 \Theta=\sigma\Psi'+\gamma u\pi':F\longrightarrow E.
\]
Then
\[
 \Theta\Psi=b\sigma I_E,\qquad
 \Psi\Theta=b\sigma I_F,\qquad
 \Theta u'=-bu,\qquad \Theta\tau'_i=\tau_i\Theta.
\]
The isomorphism locus of \(\Psi\) is exactly \(D(b\sigma)\), with
two-sided inverse \((b\sigma)^{-1}\Theta\). The determinants are
\[
 \det\Psi=-\left(\prod_{k=0}^{n-1}\beta_k^{\,n-k}\right)\sigma,
 \qquad
 \det\Psi'=-\left(\prod_{k=0}^{n-1}\beta_k^{\,k+1}\right)\sigma'.
\]
The basis reversal
\[
 J:F(\beta_0,\ldots,\beta_{n-1})
     \longrightarrow E(\beta_{n-1},\ldots,\beta_0),\qquad
 b_j\longmapsto a_{n-j}
\]
is an isometry \(Q_F=Q_{E,\mathrm{rev}}\circ J\).
Its inverse sends \(a_i\) to \(b_{n-i}\).
All displayed identities commute with arbitrary scalar extension.
\end{theorem}
~~~~

**Scope**

~~~~text
What still holds: Both polar compositions, invariant modules, intertwiners, the integral inverse numerator, exact determinant/isomorphism locus \(D(b\sigma)\), and reversal quadratic isometry are proved over every ring.
~~~~

**Attribution**  
Separate view-end clocks were not captured. The truncated first61/63 image and65/67/69 transcript result is excluded; successful later full calls supply the actual reading. Check events recorded: independent re-proof; targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C72-SF\_COMPOSITION

## T4-IV-SF-C72-ORIGINAL303-C7-1

**Documented** · Exact strict-normalization scope and separate geometric-realization question

Cote72 physical75--77,95

*Version*  
Complete original and French; historical-summary correction and uncertain general-index glyph distinguished

**Reading or claim**

~~~~text
\label{sec:npl-source}
For Original303 we read the complete original images and supplied
French text of cote~72, physical pages~75--77 and~95
\cite{GrothCote72,PriorProjectiveLiftsC7}.
The lemma on physical95 assumes vector rank at least three.
Theorem~\ref{thm:npl-normalization} proves its strict lifting
statement over every scheme, including bases with nilpotents.
The two maps are projectivization and the unique strict lift;
the proof gives both identity composites, the local scalar
calculation, descent and every base change.
For a specified fixed hyperplane, the normalized representative
is \(c^{-1}T\) when \(T|_H=cI_H\). This marked construction
also works in rank two. The two unmarked lifts
\(\operatorname{diag}(1,-1)\) and
\(\operatorname{diag}(-1,1)\) over \(\mathbb Q\) have the
same projective class under the scalar \(-1\), and have different
fixed hyperplanes. This exact comparison preserves the rank-two
warning already present on physical76.

The source on physical95 further places the image line inside a
subbundle \(W\subset E\). The quotient map
\(q:E\to E/W\) then satisfies \(qg=q\), since
\(q(g-I_E)=0\). For a hyperplane quotient identified with
\(\mathcal O_S\), our affine-complement maps are
\[
 q^{-1}(1)\longrightarrow
 \mathbf P_{\mathrm{lin}}(E)\setminus\mathbf P_{\mathrm{lin}}(W),
 \quad x\longmapsto\mathcal O_Sx,
 \qquad N\longmapsto(q|_N)^{-1}(1).
\]
The theorem proves these maps inverse on every base and
equivariant for the given operators. It also proves the full
normalization equivalence with line-twisted arrows, their
composition and their inverse arrows. Physical77 concerns the
larger category of geometric realizations and triples
\((C,Q_C,\varphi_G^C)\), with all the stated generating and
nondegeneracy conditions. Our present equivalence is the one
whose objects and arrows are explicitly defined in
Theorem~\ref{thm:npl-normalization}. A construction from those
larger triples to geometric realizations is not supplied by
that theorem; that source assertion retains its separate scope.
~~~~

**Correction or proposal**

~~~~text
\label{sec:npl-source}
For Original303 we read the complete original images and supplied
French text of cote~72, physical pages~75--77 and~95
\cite{GrothCote72,PriorProjectiveLiftsC7}.
The lemma on physical95 assumes vector rank at least three.
Theorem~\ref{thm:npl-normalization} proves its strict lifting
statement over every scheme, including bases with nilpotents.
The two maps are projectivization and the unique strict lift;
the proof gives both identity composites, the local scalar
calculation, descent and every base change.
For a specified fixed hyperplane, the normalized representative
is \(c^{-1}T\) when \(T|_H=cI_H\). This marked construction
also works in rank two. The two unmarked lifts
\(\operatorname{diag}(1,-1)\) and
\(\operatorname{diag}(-1,1)\) over \(\mathbb Q\) have the
same projective class under the scalar \(-1\), and have different
fixed hyperplanes. This exact comparison preserves the rank-two
warning already present on physical76.

The source on physical95 further places the image line inside a
subbundle \(W\subset E\). The quotient map
\(q:E\to E/W\) then satisfies \(qg=q\), since
\(q(g-I_E)=0\). For a hyperplane quotient identified with
\(\mathcal O_S\), our affine-complement maps are
\[
 q^{-1}(1)\longrightarrow
 \mathbf P_{\mathrm{lin}}(E)\setminus\mathbf P_{\mathrm{lin}}(W),
 \quad x\longmapsto\mathcal O_Sx,
 \qquad N\longmapsto(q|_N)^{-1}(1).
\]
The theorem proves these maps inverse on every base and
equivariant for the given operators. It also proves the full
normalization equivalence with line-twisted arrows, their
composition and their inverse arrows. Physical77 concerns the
larger category of geometric realizations and triples
\((C,Q_C,\varphi_G^C)\), with all the stated generating and
nondegeneracy conditions. Our present equivalence is the one
whose objects and arrows are explicitly defined in
Theorem~\ref{thm:npl-normalization}. A construction from those
larger triples to geometric realizations is not supplied by
that theorem; that source assertion retains its separate scope.

\section{Normalized projective lifts and their descent}
\label{sec:npl-projective-lifts}

We give explicit object and arrow maps for the lifting problem on
cote~72, physical pages~76--77 and~95
\cite{GrothCote72}. We use the line convention
\(\mathbf P_{\mathrm{lin}}(E)\): its points over a scheme over the
base are line subbundles of the pullback of \(E\).
Our projective linear group is the fppf quotient sheaf
\[
 \PGL(E)=\GL(E)/\mathbb G_m .
\]
Thus equality of projective classes means equality of linear
representatives up to an invertible scalar on an fppf cover.
The local-to-global comparison in this section will supply the
actual normalized representative.

Let \(E\) be a vector bundle of rank \(m\geq2\) on a scheme \(S\).
We call \(g\) a \emph{strict linear pseudo-reflection} when
\begin{equation}
 g=I_E+\iota\varphi,\qquad
 \iota:L\hookrightarrow E,\qquad \varphi:E\twoheadrightarrow L,
 \label{eq:npl-strict-data}
\end{equation}
where \(L\) is invertible, \(\iota\) is a line subbundle with
locally free quotient, and \(1+\varphi\iota\) is an invertible
endomorphism of \(L\). The image line of \(g-I_E\) is \(\iota L\)
and its fixed hyperplane is \(H=\ker\varphi\).
The scalar endomorphisms of \(L\) are identified with
\(\mathcal O_S\) by their values in any local generator; a change
of generator leaves those scalars unchanged.

A \emph{strict projective class} means a section of \(\PGL(E)\)
which fppf locally is the class of such a strict linear
pseudo-reflection. For a specified hyperplane subbundle
\(H\subset E\), a \emph{marked class} means a section having
local representatives \(T\) with \(T|_H=cI_H\), \(c\) a unit.
The strict marked classes are those for which the local difference
\(T-cI_E\) factors as a surjection to an invertible module followed
by its subbundle inclusion. These definitions are invariant
under replacing \(T,c\) by \(dT,dc\), for a unit \(d\).

\begin{theorem}[Projective normalization with objects, arrows and descent]
\label{thm:npl-normalization}
For \(m\geq3\), projectivization gives a bijection between strict
linear pseudo-reflections of \(E\) and strict projective classes.
The inverse is the unique strict lift and commutes with every
base change. Its image line and fixed hyperplane also commute
with every base change.

For every \(m\geq2\), with a specified hyperplane \(H\), the maps
\begin{equation}
 g\longmapsto[g],\qquad
 [T]\longmapsto c^{-1}T\quad(T|_H=cI_H)
 \label{eq:npl-marked-normalization}
\end{equation}
are inverse between automorphisms acting identically on \(H\)
and marked projective classes. They carry the specified strict
loci to each other.

These maps extend to inverse equivalences of the following
groupoids. In rank at least three, the objects are respectively
\((E,g)\) with \(g\) strict, and \((E,\bar g)\) with \(\bar g\)
a strict projective class. In the marked version, in every rank
at least two, the objects also carry \(H\), and the linear
automorphism is the identity on \(H\). An arrow is represented by
an invertible module \(M\) and an isomorphism
\[
 f:E\otimes M\longrightarrow E' .
\]
It preserves \(H\) in the marked version. Its compatibility
condition is, respectively,
\[
 f(g\otimes I_M)=g'f
\]
or the equality of the projective classes of those two maps.
Pairs \((M,f)\) are taken up to isomorphism of \(M\) compatible
with \(f\). Both functors keep the represented arrow \((M,f)\);
the object maps are projectivization and the specified lift.
They commute with arbitrary base change.

For \(k=\mathbb Q\) and \(m=2\), the strict matrices
\(\operatorname{diag}(1,-1)\) and
\(-\operatorname{diag}(1,-1)\) have the same projective class.
Their fixed hyperplanes are \(ke_1\) and \(ke_2\), respectively.
Each marked class has exactly its corresponding normalized lift.

For any rank and a subbundle \(W\subset E\) containing
\(\operatorname{im}(g-I_E)\), the induced action on \(E/W\)
is the identity. For a hyperplane \(W\), fix a quotient map
\(q:E\to\mathcal O_S\) with kernel \(W\). The maps
\begin{equation}
 \begin{gathered}
 q^{-1}(1)\longrightarrow
       \mathbf P_{\mathrm{lin}}(E)\setminus\mathbf P_{\mathrm{lin}}(W),
 \quad x\longmapsto\mathcal O_Sx,\\
 N\longmapsto(q|_N)^{-1}(1).
 \end{gathered}
 \label{eq:npl-affine-chart}
\end{equation}
are inverse isomorphisms and intertwine the linear and
projective actions.
\end{theorem}
~~~~

**Evidence**

~~~~text
\section{Normalized projective lifts and their descent}
\label{sec:npl-projective-lifts}

We give explicit object and arrow maps for the lifting problem on
cote~72, physical pages~76--77 and~95
\cite{GrothCote72}. We use the line convention
\(\mathbf P_{\mathrm{lin}}(E)\): its points over a scheme over the
base are line subbundles of the pullback of \(E\).
Our projective linear group is the fppf quotient sheaf
\[
 \PGL(E)=\GL(E)/\mathbb G_m .
\]
Thus equality of projective classes means equality of linear
representatives up to an invertible scalar on an fppf cover.
The local-to-global comparison in this section will supply the
actual normalized representative.

Let \(E\) be a vector bundle of rank \(m\geq2\) on a scheme \(S\).
We call \(g\) a \emph{strict linear pseudo-reflection} when
\begin{equation}
 g=I_E+\iota\varphi,\qquad
 \iota:L\hookrightarrow E,\qquad \varphi:E\twoheadrightarrow L,
 \label{eq:npl-strict-data}
\end{equation}
where \(L\) is invertible, \(\iota\) is a line subbundle with
locally free quotient, and \(1+\varphi\iota\) is an invertible
endomorphism of \(L\). The image line of \(g-I_E\) is \(\iota L\)
and its fixed hyperplane is \(H=\ker\varphi\).
The scalar endomorphisms of \(L\) are identified with
\(\mathcal O_S\) by their values in any local generator; a change
of generator leaves those scalars unchanged.

A \emph{strict projective class} means a section of \(\PGL(E)\)
which fppf locally is the class of such a strict linear
pseudo-reflection. For a specified hyperplane subbundle
\(H\subset E\), a \emph{marked class} means a section having
local representatives \(T\) with \(T|_H=cI_H\), \(c\) a unit.
The strict marked classes are those for which the local difference
\(T-cI_E\) factors as a surjection to an invertible module followed
by its subbundle inclusion. These definitions are invariant
under replacing \(T,c\) by \(dT,dc\), for a unit \(d\).

\begin{theorem}[Projective normalization with objects, arrows and descent]
\label{thm:npl-normalization}
For \(m\geq3\), projectivization gives a bijection between strict
linear pseudo-reflections of \(E\) and strict projective classes.
The inverse is the unique strict lift and commutes with every
base change. Its image line and fixed hyperplane also commute
with every base change.

For every \(m\geq2\), with a specified hyperplane \(H\), the maps
\begin{equation}
 g\longmapsto[g],\qquad
 [T]\longmapsto c^{-1}T\quad(T|_H=cI_H)
 \label{eq:npl-marked-normalization}
\end{equation}
are inverse between automorphisms acting identically on \(H\)
and marked projective classes. They carry the specified strict
loci to each other.

These maps extend to inverse equivalences of the following
groupoids. In rank at least three, the objects are respectively
\((E,g)\) with \(g\) strict, and \((E,\bar g)\) with \(\bar g\)
a strict projective class. In the marked version, in every rank
at least two, the objects also carry \(H\), and the linear
automorphism is the identity on \(H\). An arrow is represented by
an invertible module \(M\) and an isomorphism
\[
 f:E\otimes M\longrightarrow E' .
\]
It preserves \(H\) in the marked version. Its compatibility
condition is, respectively,
\[
 f(g\otimes I_M)=g'f
\]
or the equality of the projective classes of those two maps.
Pairs \((M,f)\) are taken up to isomorphism of \(M\) compatible
with \(f\). Both functors keep the represented arrow \((M,f)\);
the object maps are projectivization and the specified lift.
They commute with arbitrary base change.

For \(k=\mathbb Q\) and \(m=2\), the strict matrices
\(\operatorname{diag}(1,-1)\) and
\(-\operatorname{diag}(1,-1)\) have the same projective class.
Their fixed hyperplanes are \(ke_1\) and \(ke_2\), respectively.
Each marked class has exactly its corresponding normalized lift.

For any rank and a subbundle \(W\subset E\) containing
\(\operatorname{im}(g-I_E)\), the induced action on \(E/W\)
is the identity. For a hyperplane \(W\), fix a quotient map
\(q:E\to\mathcal O_S\) with kernel \(W\). The maps
\begin{equation}
 \begin{gathered}
 q^{-1}(1)\longrightarrow
       \mathbf P_{\mathrm{lin}}(E)\setminus\mathbf P_{\mathrm{lin}}(W),
 \quad x\longmapsto\mathcal O_Sx,\\
 N\longmapsto(q|_N)^{-1}(1).
 \end{gathered}
 \label{eq:npl-affine-chart}
\end{equation}
are inverse isomorphisms and intertwine the linear and
projective actions.
\end{theorem}

\label{sec:npl-source}
For Original303 we read the complete original images and supplied
French text of cote~72, physical pages~75--77 and~95
\cite{GrothCote72,PriorProjectiveLiftsC7}.
The lemma on physical95 assumes vector rank at least three.
Theorem~\ref{thm:npl-normalization} proves its strict lifting
statement over every scheme, including bases with nilpotents.
The two maps are projectivization and the unique strict lift;
the proof gives both identity composites, the local scalar
calculation, descent and every base change.
For a specified fixed hyperplane, the normalized representative
is \(c^{-1}T\) when \(T|_H=cI_H\). This marked construction
also works in rank two. The two unmarked lifts
\(\operatorname{diag}(1,-1)\) and
\(\operatorname{diag}(-1,1)\) over \(\mathbb Q\) have the
same projective class under the scalar \(-1\), and have different
fixed hyperplanes. This exact comparison preserves the rank-two
warning already present on physical76.

The source on physical95 further places the image line inside a
subbundle \(W\subset E\). The quotient map
\(q:E\to E/W\) then satisfies \(qg=q\), since
\(q(g-I_E)=0\). For a hyperplane quotient identified with
\(\mathcal O_S\), our affine-complement maps are
\[
 q^{-1}(1)\longrightarrow
 \mathbf P_{\mathrm{lin}}(E)\setminus\mathbf P_{\mathrm{lin}}(W),
 \quad x\longmapsto\mathcal O_Sx,
 \qquad N\longmapsto(q|_N)^{-1}(1).
\]
The theorem proves these maps inverse on every base and
equivariant for the given operators. It also proves the full
normalization equivalence with line-twisted arrows, their
composition and their inverse arrows. Physical77 concerns the
larger category of geometric realizations and triples
\((C,Q_C,\varphi_G^C)\), with all the stated generating and
nondegeneracy conditions. Our present equivalence is the one
whose objects and arrows are explicitly defined in
Theorem~\ref{thm:npl-normalization}. A construction from those
larger triples to geometric realizations is not supplied by
that theorem; that source assertion retains its separate scope.
~~~~

**Scope**  
What still holds: Unique strict lift in rank at least3, marked normalization in rank at least2, full defined line-twisted groupoid equivalence, descent/base change, quotient and affine-complement maps. The larger source77 geometric-realization/triple equivalence is separately unresolved and not promoted by this theorem.

**Attribution**  
Separate image clocks not captured. Hua68.2/68.3 complete statements and supplied proof prose, exclusions349 and declaration430 read at the same bounded scope; Check events recorded: independent re-proof; targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C72-ORIGINAL303-C7-1

## T4-IV-SF-C72-ORIGINAL307-C7

**Documented** · Orbit-span endpoint correction with exact triangular inverse

Cote72 physical93,97,98,99,100,103,104; handwritten folios92,96,97,98,99,102,103

*Version*  
Complete original and French; later strong/primed conventions retained, uncertain overwritten glyphs kept open

**Reading or claim**

~~~~text
\subsubsection*{Strong freeness, the exact orbit index, and the split maps}
\label{sec:source-strong-pinning}
We read the complete original cote72 pages93,97--100,103--104 and
their complete supplied French transcripts
\cite{GrothCote72}. Physical93 contains a large
cancelled preliminary argument; it is retained as a working stage.
The theorem on physical97 gives the orbit, its span and the two
conditions, while physical104 explicitly defines
\emph{strictement libre} by independence and the direct-summand
condition. Theorem~\ref{thm:split-pinning-equivalence} uses that
stated strong meaning. It proves each normalization factor a unit
by applying an actual left inverse to an orbit difference.
The source's product symbol \(\lambda_i\) on97 is our \(\nu_i\);
its definition is transported by \eqref{eq:pinning-chain-scalars},
without identifying it with the earlier diagonal parameter
\(1+\phi_i(a_i)\).

The source's displayed orbit-span equality on97 ends at
\(s_{i-1}\), although its preceding definition has
\(E_i=R(s_0,a_0,\ldots,a_{i-1})\). The exact equality proved in
Section~\ref{sec:pinning-flags-and-normalization} ends at \(s_i\).
Its forward map is the initial triangular column block and its
inverse is the adjacent-difference block from
\eqref{eq:pinning-triangular-inverse}. Already at \(i=0\), over a
nonzero ring, the first span contains the nonzero split vector
\(s_0\), whereas the literally empty list does not. This is the
bounded index correction; no later source qualification is removed.
The supplied transcript's overwritten \(E_{n=1}\) on100 and other
faint endpoint writing are retained as uncertain glyphs, rather than
silently treated as decided original indices. The reader's span and
restriction maps have their stated explicit ranges.

The project under Michel Hua's name gives the exact full-basis and
general-module statements in Theorems68.4 and68.6, with the
normalization comparison in68.5 \cite{Hua2026}. We actually read
those statements and their complete supplied prose on printed348--349
of version3, including the scope exclusions. The project's declaration
on printed430 attributes the Lean proofs and their prose to Claude
Opus5.5 (Anthropic), under Michel Hua's direction, with author review
and responsibility; no effort setting is given. That declaration was
actually read here. No Lean execution, local complete-PDF byte hash,
or direct Hua page-image view is claimed. Grothendieck's human
manuscript argument, the declared project proof, and the present
explicit inverse-map proof retain those separate credits.
The existing normalized model is reused through
\eqref{eq:pinning-normalized-interface}; no duplicate classification
or flag theorem is assigned to that interface.

The earlier assessment \cite{PriorStrongPinningC7} reports a proof
sketch and identifies the same project statements. Its inherited
proof, code, output and search audit were not opened for this block.
All listed original images, full transcripts and the bounded project
prose were read by00:56:13.274374 UTC on14 December2026; individual
image clocks were not captured. The later primary-declaration
provenance correction was recorded at00:57:25.463929 UTC without
changing the actual mathematical reading or proof times.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{Strong freeness, the exact orbit index, and the split maps}
\label{sec:source-strong-pinning}
We read the complete original cote72 pages93,97--100,103--104 and
their complete supplied French transcripts
\cite{GrothCote72}. Physical93 contains a large
cancelled preliminary argument; it is retained as a working stage.
The theorem on physical97 gives the orbit, its span and the two
conditions, while physical104 explicitly defines
\emph{strictement libre} by independence and the direct-summand
condition. Theorem~\ref{thm:split-pinning-equivalence} uses that
stated strong meaning. It proves each normalization factor a unit
by applying an actual left inverse to an orbit difference.
The source's product symbol \(\lambda_i\) on97 is our \(\nu_i\);
its definition is transported by \eqref{eq:pinning-chain-scalars},
without identifying it with the earlier diagonal parameter
\(1+\phi_i(a_i)\).

The source's displayed orbit-span equality on97 ends at
\(s_{i-1}\), although its preceding definition has
\(E_i=R(s_0,a_0,\ldots,a_{i-1})\). The exact equality proved in
Section~\ref{sec:pinning-flags-and-normalization} ends at \(s_i\).
Its forward map is the initial triangular column block and its
inverse is the adjacent-difference block from
\eqref{eq:pinning-triangular-inverse}. Already at \(i=0\), over a
nonzero ring, the first span contains the nonzero split vector
\(s_0\), whereas the literally empty list does not. This is the
bounded index correction; no later source qualification is removed.
The supplied transcript's overwritten \(E_{n=1}\) on100 and other
faint endpoint writing are retained as uncertain glyphs, rather than
silently treated as decided original indices. The reader's span and
restriction maps have their stated explicit ranges.

The project under Michel Hua's name gives the exact full-basis and
general-module statements in Theorems68.4 and68.6, with the
normalization comparison in68.5 \cite{Hua2026}. We actually read
those statements and their complete supplied prose on printed348--349
of version3, including the scope exclusions. The project's declaration
on printed430 attributes the Lean proofs and their prose to Claude
Opus5.5 (Anthropic), under Michel Hua's direction, with author review
and responsibility; no effort setting is given. That declaration was
actually read here. No Lean execution, local complete-PDF byte hash,
or direct Hua page-image view is claimed. Grothendieck's human
manuscript argument, the declared project proof, and the present
explicit inverse-map proof retain those separate credits.
The existing normalized model is reused through
\eqref{eq:pinning-normalized-interface}; no duplicate classification
or flag theorem is assigned to that interface.

The earlier assessment \cite{PriorStrongPinningC7} reports a proof
sketch and identifies the same project statements. Its inherited
proof, code, output and search audit were not opened for this block.
All listed original images, full transcripts and the bounded project
prose were read by00:56:13.274374 UTC on14 December2026; individual
image clocks were not captured. The later primary-declaration
provenance correction was recorded at00:57:25.463929 UTC without
changing the actual mathematical reading or proof times.


\section{Split pinning and the local primed criterion}
\label{sec:split-pinning}

Here \emph{strongly free} means that the column map of the displayed
finite family has a linear left inverse. Equivalently, the family is
independent and its span is a direct summand. A left inverse is chosen
when a projection is needed; no preferred complementary module is
implicit. This records the manuscript's later
\emph{strictement libre} convention, including its direct-summand
requirement \cite{GrothCote72}.

Let \(R\) be a commutative ring, \(E\) any \(R\)-module, and
\(n\geq0\). For \(0\leq i\leq n\), choose \(a_i\in E\) and
\(\phi_i:E\to R\), with \(\lambda_i=1+\phi_i(a_i)\) a unit. Put
\begin{equation}\label{eq:pinning-rank-one-inverse}
 \tau_i=I+a_i\phi_i,
 \qquad \tau_i^{-1}=I-\lambda_i^{-1}a_i\phi_i.
\end{equation}
The two products are the identity because
\((a_i\phi_i)^2=\phi_i(a_i)a_i\phi_i\).
For a chosen \(s_0\), define
\begin{equation}\label{eq:pinning-chain-scalars}
 \begin{gathered}
 s_{i+1}=\tau_i s_i,\qquad
 c_{-1}=\phi_0(s_0),\qquad c_i=\phi_{i+1}(a_i)\ (0\leq i<n),\\
 \nu_i=c_{-1}c_0\cdots c_{i-1}\quad(0\leq i\leq n).
 \end{gathered}
\end{equation}
The manuscript uses \(\lambda_i\) for this last product on physical97;
our exact notation map is \(\lambda_i^{\rm source}\mapsto\nu_i\).
The present \(\lambda_i\) continues the earlier convention
\(1+\phi_i(a_i)\) for the invertible diagonal parameter. These two
assignments keep every scalar's definition explicit.

\begin{theorem}[The strong split-pinning equivalence]
\label{thm:split-pinning-equivalence}
The following conditions are equivalent over every \(R\) and \(E\).

\(\mathrm A\): the operators \(\tau_i,\tau_j\) commute when
\(|i-j|\geq2\); \(\tau_i s_0=s_0\) for \(i\geq1\); and
\((s_0,\ldots,s_{n+1})\) is strongly free.

\(\mathrm B\): \(\phi_j(a_i)=0\) when \(|i-j|\geq2\);
\(\phi_i(s_0)=0\) for \(i\geq1\);
\((s_0,a_0,\ldots,a_n)\) is strongly free; and \(\nu_n\) is a unit.

No separate surjectivity of the covectors is required. Under either
condition all factors \(c_j\) and all \(\nu_i\) are units, and
\begin{equation}\label{eq:pinning-orbit-coordinates}
 \phi_i(s_i)=\nu_i,
 \qquad s_j=s_0+\sum_{k<j}\nu_ka_k.
\end{equation}
Let \(N\) be the common span, with column maps \(C_a,C_s\) from
\(R^{n+2}\) for \((s_0,a_0,\ldots,a_n)\) and
\((s_0,\ldots,s_{n+1})\). Then \(C_s=C_aT\), where
\[
 T_{0j}=1,\qquad
 T_{kj}=\begin{cases}\nu_{k-1}&1\leq k\leq j,\\0&k>j,\end{cases}
 \quad(1\leq k\leq n+1).
\]
Writing \(d_0=1,d_j=\nu_{j-1}\), its inverse is
\begin{equation}\label{eq:pinning-triangular-inverse}
 \begin{aligned}
 (T^{-1}x)_i&=x_i/d_i-x_{i+1}/d_{i+1}&& (0\leq i\leq n),\\
 (T^{-1}x)_{n+1}&=x_{n+1}/d_{n+1}.&&
 \end{aligned}
\end{equation}
Chosen left inverses transport as \(r_s=T^{-1}r_a\),
\(r_a=Tr_s\), and \(C_sr_s=C_ar_a\).
The full-basis version is the same equivalence with \(N=E\),
through these actual inverse basis maps. All assertions and these
chosen-splitting maps commute with arbitrary scalar extension and
isomorphisms of the displayed data.
\end{theorem}
~~~~

**Evidence**

~~~~text
\section{Split pinning and the local primed criterion}
\label{sec:split-pinning}

Here \emph{strongly free} means that the column map of the displayed
finite family has a linear left inverse. Equivalently, the family is
independent and its span is a direct summand. A left inverse is chosen
when a projection is needed; no preferred complementary module is
implicit. This records the manuscript's later
\emph{strictement libre} convention, including its direct-summand
requirement \cite{GrothCote72}.

Let \(R\) be a commutative ring, \(E\) any \(R\)-module, and
\(n\geq0\). For \(0\leq i\leq n\), choose \(a_i\in E\) and
\(\phi_i:E\to R\), with \(\lambda_i=1+\phi_i(a_i)\) a unit. Put
\begin{equation}\label{eq:pinning-rank-one-inverse}
 \tau_i=I+a_i\phi_i,
 \qquad \tau_i^{-1}=I-\lambda_i^{-1}a_i\phi_i.
\end{equation}
The two products are the identity because
\((a_i\phi_i)^2=\phi_i(a_i)a_i\phi_i\).
For a chosen \(s_0\), define
\begin{equation}\label{eq:pinning-chain-scalars}
 \begin{gathered}
 s_{i+1}=\tau_i s_i,\qquad
 c_{-1}=\phi_0(s_0),\qquad c_i=\phi_{i+1}(a_i)\ (0\leq i<n),\\
 \nu_i=c_{-1}c_0\cdots c_{i-1}\quad(0\leq i\leq n).
 \end{gathered}
\end{equation}
The manuscript uses \(\lambda_i\) for this last product on physical97;
our exact notation map is \(\lambda_i^{\rm source}\mapsto\nu_i\).
The present \(\lambda_i\) continues the earlier convention
\(1+\phi_i(a_i)\) for the invertible diagonal parameter. These two
assignments keep every scalar's definition explicit.

\begin{theorem}[The strong split-pinning equivalence]
\label{thm:split-pinning-equivalence}
The following conditions are equivalent over every \(R\) and \(E\).

\(\mathrm A\): the operators \(\tau_i,\tau_j\) commute when
\(|i-j|\geq2\); \(\tau_i s_0=s_0\) for \(i\geq1\); and
\((s_0,\ldots,s_{n+1})\) is strongly free.

\(\mathrm B\): \(\phi_j(a_i)=0\) when \(|i-j|\geq2\);
\(\phi_i(s_0)=0\) for \(i\geq1\);
\((s_0,a_0,\ldots,a_n)\) is strongly free; and \(\nu_n\) is a unit.

No separate surjectivity of the covectors is required. Under either
condition all factors \(c_j\) and all \(\nu_i\) are units, and
\begin{equation}\label{eq:pinning-orbit-coordinates}
 \phi_i(s_i)=\nu_i,
 \qquad s_j=s_0+\sum_{k<j}\nu_ka_k.
\end{equation}
Let \(N\) be the common span, with column maps \(C_a,C_s\) from
\(R^{n+2}\) for \((s_0,a_0,\ldots,a_n)\) and
\((s_0,\ldots,s_{n+1})\). Then \(C_s=C_aT\), where
\[
 T_{0j}=1,\qquad
 T_{kj}=\begin{cases}\nu_{k-1}&1\leq k\leq j,\\0&k>j,\end{cases}
 \quad(1\leq k\leq n+1).
\]
Writing \(d_0=1,d_j=\nu_{j-1}\), its inverse is
\begin{equation}\label{eq:pinning-triangular-inverse}
 \begin{aligned}
 (T^{-1}x)_i&=x_i/d_i-x_{i+1}/d_{i+1}&& (0\leq i\leq n),\\
 (T^{-1}x)_{n+1}&=x_{n+1}/d_{n+1}.&&
 \end{aligned}
\end{equation}
Chosen left inverses transport as \(r_s=T^{-1}r_a\),
\(r_a=Tr_s\), and \(C_sr_s=C_ar_a\).
The full-basis version is the same equivalence with \(N=E\),
through these actual inverse basis maps. All assertions and these
chosen-splitting maps commute with arbitrary scalar extension and
isomorphisms of the displayed data.
\end{theorem}

\subsubsection*{Strong freeness, the exact orbit index, and the split maps}
\label{sec:source-strong-pinning}
We read the complete original cote72 pages93,97--100,103--104 and
their complete supplied French transcripts
\cite{GrothCote72}. Physical93 contains a large
cancelled preliminary argument; it is retained as a working stage.
The theorem on physical97 gives the orbit, its span and the two
conditions, while physical104 explicitly defines
\emph{strictement libre} by independence and the direct-summand
condition. Theorem~\ref{thm:split-pinning-equivalence} uses that
stated strong meaning. It proves each normalization factor a unit
by applying an actual left inverse to an orbit difference.
The source's product symbol \(\lambda_i\) on97 is our \(\nu_i\);
its definition is transported by \eqref{eq:pinning-chain-scalars},
without identifying it with the earlier diagonal parameter
\(1+\phi_i(a_i)\).

The source's displayed orbit-span equality on97 ends at
\(s_{i-1}\), although its preceding definition has
\(E_i=R(s_0,a_0,\ldots,a_{i-1})\). The exact equality proved in
Section~\ref{sec:pinning-flags-and-normalization} ends at \(s_i\).
Its forward map is the initial triangular column block and its
inverse is the adjacent-difference block from
\eqref{eq:pinning-triangular-inverse}. Already at \(i=0\), over a
nonzero ring, the first span contains the nonzero split vector
\(s_0\), whereas the literally empty list does not. This is the
bounded index correction; no later source qualification is removed.
The supplied transcript's overwritten \(E_{n=1}\) on100 and other
faint endpoint writing are retained as uncertain glyphs, rather than
silently treated as decided original indices. The reader's span and
restriction maps have their stated explicit ranges.

The project under Michel Hua's name gives the exact full-basis and
general-module statements in Theorems68.4 and68.6, with the
normalization comparison in68.5 \cite{Hua2026}. We actually read
those statements and their complete supplied prose on printed348--349
of version3, including the scope exclusions. The project's declaration
on printed430 attributes the Lean proofs and their prose to Claude
Opus5.5 (Anthropic), under Michel Hua's direction, with author review
and responsibility; no effort setting is given. That declaration was
actually read here. No Lean execution, local complete-PDF byte hash,
or direct Hua page-image view is claimed. Grothendieck's human
manuscript argument, the declared project proof, and the present
explicit inverse-map proof retain those separate credits.
The existing normalized model is reused through
\eqref{eq:pinning-normalized-interface}; no duplicate classification
or flag theorem is assigned to that interface.

The earlier assessment \cite{PriorStrongPinningC7} reports a proof
sketch and identifies the same project statements. Its inherited
proof, code, output and search audit were not opened for this block.
All listed original images, full transcripts and the bounded project
prose were read by00:56:13.274374 UTC on14 December2026; individual
image clocks were not captured. The later primary-declaration
provenance correction was recorded at00:57:25.463929 UTC without
changing the actual mathematical reading or proof times.
~~~~

**Scope**

~~~~text
What still holds: The strong direct-summand pinning equivalence is proved with all scalar-unit extractions, orbit matrices and their inverse retractions; the exact orbit span ends at \(s_i\).
~~~~

**Attribution**  
Exact Hua68.4/68.6/68.7 statements and prose, adjacent68.5 and exclusions printed348--349 read at that bound. No historical proof/program/output/audit or Lean execution. Check events recorded: independent re-proof; targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C72-ORIGINAL307-C7

## T4-IV-SF-C72-ORIGINAL308-C7

**Documented** · Weak-independence interpretation refuted; later strong convention retained

Cote72 physical97,104; handwritten folios96,103

*Version*  
Complete original and French; later strong/primed conventions retained, uncertain overwritten glyphs kept open

**Reading or claim**

~~~~text
\subsubsection*{The weak reading and the source's later strong convention}
\label{sec:source-weak-pinning}
The source comparison is the early use of \emph{libre} on cote72
physical97 and its explicit direct-summand specification on104
\cite{GrothCote72}. The earlier dossier's
false-as-stated status concerns the interpretation as independence
alone; it does not refute the later strong theorem
\cite{PriorWeakPinningC7}. Section~\ref{sec:weak-pinning-example}
retains the dossier's surjective-covector refinement. Its precise
quotient and inverse are \eqref{eq:weak-pinning-quotient}; the
nonzero class killed by2 proves that this independent span does not
split. This supplies the exact obstruction to applying the strong
criterion, with no second pinning theorem.

The project theorem68.6 also records the role of strong freeness
\cite{Hua2026}. Its declared Claude Opus5.5 proof/prose provenance
and Michel Hua's direction and review are specified in
Section~\ref{sec:source-strong-pinning}, with no execution of Lean.
The earlier dossier reports exact program/output checks of its
integral witness, but neither file was opened or rerun here.
The current written calculations and separate derivation verify all
coordinates directly. Their comparison corrected one current prose
justification: this shear matrix is not triangular; it is obtained
from the identity by the two displayed row additions. The determinant
remains1, and no theorem or source claim was changed by that repair.
The comparison and correction occurred at01:09:46.435984 UTC on
14 December2026; historical individual author, model and mode of the
earlier assessment remain unspecified.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The weak reading and the source's later strong convention}
\label{sec:source-weak-pinning}
The source comparison is the early use of \emph{libre} on cote72
physical97 and its explicit direct-summand specification on104
\cite{GrothCote72}. The earlier dossier's
false-as-stated status concerns the interpretation as independence
alone; it does not refute the later strong theorem
\cite{PriorWeakPinningC7}. Section~\ref{sec:weak-pinning-example}
retains the dossier's surjective-covector refinement. Its precise
quotient and inverse are \eqref{eq:weak-pinning-quotient}; the
nonzero class killed by2 proves that this independent span does not
split. This supplies the exact obstruction to applying the strong
criterion, with no second pinning theorem.

The project theorem68.6 also records the role of strong freeness
\cite{Hua2026}. Its declared Claude Opus5.5 proof/prose provenance
and Michel Hua's direction and review are specified in
Section~\ref{sec:source-strong-pinning}, with no execution of Lean.
The earlier dossier reports exact program/output checks of its
integral witness, but neither file was opened or rerun here.
The current written calculations and separate derivation verify all
coordinates directly. Their comparison corrected one current prose
justification: this shear matrix is not triangular; it is obtained
from the identity by the two displayed row additions. The determinant
remains1, and no theorem or source claim was changed by that repair.
The comparison and correction occurred at01:09:46.435984 UTC on
14 December2026; historical individual author, model and mode of the
earlier assessment remain unspecified.


\section{Split pinning and the local primed criterion}
\label{sec:split-pinning}

Here \emph{strongly free} means that the column map of the displayed
finite family has a linear left inverse. Equivalently, the family is
independent and its span is a direct summand. A left inverse is chosen
when a projection is needed; no preferred complementary module is
implicit. This records the manuscript's later
\emph{strictement libre} convention, including its direct-summand
requirement \cite{GrothCote72}.

Let \(R\) be a commutative ring, \(E\) any \(R\)-module, and
\(n\geq0\). For \(0\leq i\leq n\), choose \(a_i\in E\) and
\(\phi_i:E\to R\), with \(\lambda_i=1+\phi_i(a_i)\) a unit. Put
\begin{equation}\label{eq:pinning-rank-one-inverse}
 \tau_i=I+a_i\phi_i,
 \qquad \tau_i^{-1}=I-\lambda_i^{-1}a_i\phi_i.
\end{equation}
The two products are the identity because
\((a_i\phi_i)^2=\phi_i(a_i)a_i\phi_i\).
For a chosen \(s_0\), define
\begin{equation}\label{eq:pinning-chain-scalars}
 \begin{gathered}
 s_{i+1}=\tau_i s_i,\qquad
 c_{-1}=\phi_0(s_0),\qquad c_i=\phi_{i+1}(a_i)\ (0\leq i<n),\\
 \nu_i=c_{-1}c_0\cdots c_{i-1}\quad(0\leq i\leq n).
 \end{gathered}
\end{equation}
The manuscript uses \(\lambda_i\) for this last product on physical97;
our exact notation map is \(\lambda_i^{\rm source}\mapsto\nu_i\).
The present \(\lambda_i\) continues the earlier convention
\(1+\phi_i(a_i)\) for the invertible diagonal parameter. These two
assignments keep every scalar's definition explicit.

\subsection{An independent family with a strict covector}
\label{sec:weak-pinning-example}
Take \(R=\mathbb Z\), \(E=\mathbb Z^3\),
\(s_0=e_0\), \(a_0=e_1\), and \(\phi_0(x)=2x_0+x_2\).
Then
\[
 \tau_0(x_0,x_1,x_2)=(x_0,x_1+2x_0+x_2,x_2),
 \qquad
 \tau_0^{-1}(x_0,x_1,x_2)=(x_0,x_1-2x_0-x_2,x_2).
\]
The matrix is obtained from the identity by adding twice its first
row and its third row to its second row, so its determinant is1;
the two displayed substitutions also directly give inverse maps.
The covector is onto because \(\phi_0(e_2)=1\). Nevertheless
\(\nu_0=2\), and \((s_0,s_1)=(e_0,e_0+2e_1)\) is only weakly
independent: a relation \(r e_0+t(e_0+2e_1)=0\) has \(2t=0\),
so \(t=r=0\).

Its span is \(N=\mathbb Ze_0+2\mathbb Ze_1\). The maps
\begin{equation}\label{eq:weak-pinning-quotient}
 E/N\longrightarrow(\mathbb Z/2)\oplus\mathbb Z,
 \quad[x]\longmapsto(x_1\bmod2,x_2),
 \qquad(\bar r,z)\longmapsto[re_1+ze_2]
\end{equation}
are well defined and inverse: changing \(r\) by2 changes its vector
by an element of \(N\), and the difference from an arbitrary \(x\)
is its \(e_0\)-component plus an even \(e_1\)-component.
The class of \(e_1\) is nonzero and has order2. If \(N\) were a
direct summand, its quotient would be isomorphic to a submodule of
\(\mathbb Z^3\), which has no nonzero element killed by2, as its
three coordinates show. Hence the family has no linear left inverse.
This bounded example keeps the surjective covector and isolates the
actual direct-summand requirement; it does not contradict the strong
criterion.

\paragraph{Source and external proof credit.}
The equivalence and its triangular proof are Grothendieck's working
argument \cite{GrothCote72}. The project published
under Michel Hua's name gives the full-basis and general-module
versions in Theorems68.4 and68.6, together with the normalized
interface in68.5 \cite{Hua2026}. Its declaration on printed430
attributes both Lean proofs and their prose to Claude Opus5.5 under
Michel Hua's direction, with the author's review and responsibility;
it gives no effort setting. These statements and their supplied prose
were read for this block, but no Lean file was executed here. The
proof above prints the inverse column and retraction maps explicitly,
and the strict-covector example refines the weak-independence witness
through its actual quotient maps.
~~~~

**Evidence**

~~~~text
\section{Split pinning and the local primed criterion}
\label{sec:split-pinning}

Here \emph{strongly free} means that the column map of the displayed
finite family has a linear left inverse. Equivalently, the family is
independent and its span is a direct summand. A left inverse is chosen
when a projection is needed; no preferred complementary module is
implicit. This records the manuscript's later
\emph{strictement libre} convention, including its direct-summand
requirement \cite{GrothCote72}.

Let \(R\) be a commutative ring, \(E\) any \(R\)-module, and
\(n\geq0\). For \(0\leq i\leq n\), choose \(a_i\in E\) and
\(\phi_i:E\to R\), with \(\lambda_i=1+\phi_i(a_i)\) a unit. Put
\begin{equation}\label{eq:pinning-rank-one-inverse}
 \tau_i=I+a_i\phi_i,
 \qquad \tau_i^{-1}=I-\lambda_i^{-1}a_i\phi_i.
\end{equation}
The two products are the identity because
\((a_i\phi_i)^2=\phi_i(a_i)a_i\phi_i\).
For a chosen \(s_0\), define
\begin{equation}\label{eq:pinning-chain-scalars}
 \begin{gathered}
 s_{i+1}=\tau_i s_i,\qquad
 c_{-1}=\phi_0(s_0),\qquad c_i=\phi_{i+1}(a_i)\ (0\leq i<n),\\
 \nu_i=c_{-1}c_0\cdots c_{i-1}\quad(0\leq i\leq n).
 \end{gathered}
\end{equation}
The manuscript uses \(\lambda_i\) for this last product on physical97;
our exact notation map is \(\lambda_i^{\rm source}\mapsto\nu_i\).
The present \(\lambda_i\) continues the earlier convention
\(1+\phi_i(a_i)\) for the invertible diagonal parameter. These two
assignments keep every scalar's definition explicit.

\subsection{An independent family with a strict covector}
\label{sec:weak-pinning-example}
Take \(R=\mathbb Z\), \(E=\mathbb Z^3\),
\(s_0=e_0\), \(a_0=e_1\), and \(\phi_0(x)=2x_0+x_2\).
Then
\[
 \tau_0(x_0,x_1,x_2)=(x_0,x_1+2x_0+x_2,x_2),
 \qquad
 \tau_0^{-1}(x_0,x_1,x_2)=(x_0,x_1-2x_0-x_2,x_2).
\]
The matrix is obtained from the identity by adding twice its first
row and its third row to its second row, so its determinant is1;
the two displayed substitutions also directly give inverse maps.
The covector is onto because \(\phi_0(e_2)=1\). Nevertheless
\(\nu_0=2\), and \((s_0,s_1)=(e_0,e_0+2e_1)\) is only weakly
independent: a relation \(r e_0+t(e_0+2e_1)=0\) has \(2t=0\),
so \(t=r=0\).

Its span is \(N=\mathbb Ze_0+2\mathbb Ze_1\). The maps
\begin{equation}\label{eq:weak-pinning-quotient}
 E/N\longrightarrow(\mathbb Z/2)\oplus\mathbb Z,
 \quad[x]\longmapsto(x_1\bmod2,x_2),
 \qquad(\bar r,z)\longmapsto[re_1+ze_2]
\end{equation}
are well defined and inverse: changing \(r\) by2 changes its vector
by an element of \(N\), and the difference from an arbitrary \(x\)
is its \(e_0\)-component plus an even \(e_1\)-component.
The class of \(e_1\) is nonzero and has order2. If \(N\) were a
direct summand, its quotient would be isomorphic to a submodule of
\(\mathbb Z^3\), which has no nonzero element killed by2, as its
three coordinates show. Hence the family has no linear left inverse.
This bounded example keeps the surjective covector and isolates the
actual direct-summand requirement; it does not contradict the strong
criterion.

\paragraph{Source and external proof credit.}
The equivalence and its triangular proof are Grothendieck's working
argument \cite{GrothCote72}. The project published
under Michel Hua's name gives the full-basis and general-module
versions in Theorems68.4 and68.6, together with the normalized
interface in68.5 \cite{Hua2026}. Its declaration on printed430
attributes both Lean proofs and their prose to Claude Opus5.5 under
Michel Hua's direction, with the author's review and responsibility;
it gives no effort setting. These statements and their supplied prose
were read for this block, but no Lean file was executed here. The
proof above prints the inverse column and retraction maps explicitly,
and the strict-covector example refines the weak-independence witness
through its actual quotient maps.


\subsubsection*{The weak reading and the source's later strong convention}
\label{sec:source-weak-pinning}
The source comparison is the early use of \emph{libre} on cote72
physical97 and its explicit direct-summand specification on104
\cite{GrothCote72}. The earlier dossier's
false-as-stated status concerns the interpretation as independence
alone; it does not refute the later strong theorem
\cite{PriorWeakPinningC7}. Section~\ref{sec:weak-pinning-example}
retains the dossier's surjective-covector refinement. Its precise
quotient and inverse are \eqref{eq:weak-pinning-quotient}; the
nonzero class killed by2 proves that this independent span does not
split. This supplies the exact obstruction to applying the strong
criterion, with no second pinning theorem.

The project theorem68.6 also records the role of strong freeness
\cite{Hua2026}. Its declared Claude Opus5.5 proof/prose provenance
and Michel Hua's direction and review are specified in
Section~\ref{sec:source-strong-pinning}, with no execution of Lean.
The earlier dossier reports exact program/output checks of its
integral witness, but neither file was opened or rerun here.
The current written calculations and separate derivation verify all
coordinates directly. Their comparison corrected one current prose
justification: this shear matrix is not triangular; it is obtained
from the identity by the two displayed row additions. The determinant
remains1, and no theorem or source claim was changed by that repair.
The comparison and correction occurred at01:09:46.435984 UTC on
14 December2026; historical individual author, model and mode of the
earlier assessment remain unspecified.
~~~~

**Scope**

~~~~text
What still holds: The weak independence interpretation fails over \(\mathbb Z\): the strict covector and independent orbit have normalization scalar \(2\), and the quotient \(\mathbb Z/2\mathbb Z\oplus\mathbb Z\) obstructs a splitting. The later strong convention is retained.
~~~~

**Attribution**  
Exact Hua68.4/68.6/68.7 statements and prose, adjacent68.5 and exclusions printed348--349 read at that bound. No historical proof/program/output/audit or Lean execution. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C72-ORIGINAL308-C7

## T4-IV-SF-C72-ORIGINAL306-C7-5

**Documented** · Historical summary omitted source rho credit

D17-1134 historical index; cote72 physical81,83

*Version*  
Complete original and French; historical-summary correction and uncertain general-index glyph distinguished

**Reading or claim**

~~~~text
\label{sec:ivs-source-irreducibility}
For Original306, the first assertion on physical83 explicitly
requires both \(\rho\ne0\) and all \(\beta_i\ne0\).
A crossed formulation on physical81 also contains
\(\rho\ne0\). We preserve this source credit. The supplied
historical index summarizes the page as omitting \(\rho\);
that summary does not describe the actual opening statement
on physical83 \cite{PriorInfinityIrreducibilityC7}.
Theorem~\ref{thm:ivs-irreducibility} proves the written criterion
and the exact boundary-coordinate interpretation of \(\rho\).

The parenthetical smoothness formulation on physical83 assigns
the characteristic-two restriction to odd \(n\).
The displayed polar matrix in
\eqref{eq:ivs-polar-matrix} has size \(n+1\), and the proved
matching calculation shows a one-dimensional radical for even
\(n\), when every \(\beta_i\ne0\). For odd \(n\), the
unique perfect matching gives the nonzero determinant
\(\beta_0\beta_2\cdots\beta_{n-1}\).
The explicit \(\mathbb F_4\) example in the theorem has a
smooth quadric, a nonzero polar radical and a proper fixed line
for the same operators. Its coordinate equations prove each
property and its relation to the irreducibility criterion.
~~~~

**Correction or proposal**

~~~~text
\label{sec:ivs-source-irreducibility}
For Original306, the first assertion on physical83 explicitly
requires both \(\rho\ne0\) and all \(\beta_i\ne0\).
A crossed formulation on physical81 also contains
\(\rho\ne0\). We preserve this source credit. The supplied
historical index summarizes the page as omitting \(\rho\);
that summary does not describe the actual opening statement
on physical83 \cite{PriorInfinityIrreducibilityC7}.
Theorem~\ref{thm:ivs-irreducibility} proves the written criterion
and the exact boundary-coordinate interpretation of \(\rho\).

The parenthetical smoothness formulation on physical83 assigns
the characteristic-two restriction to odd \(n\).
The displayed polar matrix in
\eqref{eq:ivs-polar-matrix} has size \(n+1\), and the proved
matching calculation shows a one-dimensional radical for even
\(n\), when every \(\beta_i\ne0\). For odd \(n\), the
unique perfect matching gives the nonzero determinant
\(\beta_0\beta_2\cdots\beta_{n-1}\).
The explicit \(\mathbb F_4\) example in the theorem has a
smooth quadric, a nonzero polar radical and a proper fixed line
for the same operators. Its coordinate equations prove each
property and its relation to the irreducibility criterion.

\section{Invariant subspaces, their coincidences and irreducibility}
\label{sec:ivs-invariants}

We work over a field \(k\), with \(n\geq1\), and put
\[
 E=ka_{-1}\oplus ka_0\oplus\cdots\oplus ka_n,
 \qquad V=ka_0\oplus\cdots\oplus ka_n.
\]
We choose \(\mu_0,\ldots,\mu_n\) and
\(\beta_0,\ldots,\beta_{n-1}\) in \(k\), with
\(1+\mu_i\ne0\) for every \(i\). The functionals and operators
are specified on the displayed basis by
\begin{equation}
 \begin{aligned}
 \varphi_i(a_{i-1})&=1,&
 \varphi_i(a_i)&=\mu_i,&
 \varphi_i(a_{i+1})&=\beta_i\quad(i<n),\\
 \varphi_i(a_j)&=0\quad(j\notin\{i-1,i,i+1\}),&
 \tau_i&=I_E+a_i\varphi_i .
 \end{aligned}
 \label{eq:ivs-data}
\end{equation}
For \(i=n\), there is no value on \(a_{n+1}\).
We use the subspaces
\begin{equation}
 A_i=\langle a_i,\ldots,a_n\rangle\quad(0\leq i\leq n),
 \quad A_{n+1}=0,\quad
 K_i=\bigcap_{j=0}^{i}\ker\varphi_j\quad(0\leq i\leq n).
 \label{eq:ivs-subspaces}
\end{equation}
Thus \(A_0=V\); we also put \(K_{-1}=E\).
Every assertion below concerns simultaneous invariance under all
the \(\tau_i\). The sources are cote~72, physical pages~80--83,
with the earlier coordinate conventions on physical pages~4,
19 and~58--59 \cite{GrothCote72}.

\begin{theorem}[Complete list of invariant subspaces]
\label{thm:ivs-classification}
The invariant subspaces of \(E\) are exactly the members of the
following list, with coincident members counted only once:
\begin{equation}
 0,\ E,\ K_n,\ V,
 \qquad A_{i+1},\ K_i
 \quad\text{for each }0\leq i<n\text{ with }\beta_i=0.
 \label{eq:ivs-complete-list}
\end{equation}
The coordinates \(x_i,\ldots,x_n\) give an isomorphism
\(K_i\simeq k^{n+1-i}\). Its inverse is the backward recurrence
\begin{equation}
 x_{j-1}=-\mu_jx_j-\beta_jx_{j+1}\quad(j=i,i-1,\ldots,0),
 \label{eq:ivs-kernel-recurrence}
\end{equation}
where the last summand is absent for \(j=n\).
In particular, \(\dim K_i=n+1-i\) and \(K_n\) is a line.
For every field extension \(k\subset k'\), the displayed
coordinate isomorphisms identify \(K_i\otimes_k k'\) with the
kernel intersection defined over \(k'\); the analogous basis
maps identify \(A_i\otimes_k k'\) with the corresponding tail.
These maps carry the whole list to the whole list over \(k'\).
\end{theorem}

\begin{theorem}[Boundary coordinate and the irreducibility criterion]
\label{thm:ivs-irreducibility}
There is a unique vector \(u\in K_n\) with \(a_n\)-coordinate
one. Its coordinates satisfy
\begin{equation}
 u_n=1,\qquad u_{n-1}=-\mu_n,\qquad
 u_{i-1}=-\mu_i u_i-\beta_i u_{i+1}\quad(0\leq i<n).
 \label{eq:ivs-boundary-vector}
\end{equation}
The matrix \(C=(\varphi_i(a_j))_{0\leq i,j\leq n}\) has
diagonal \(\mu_i\), subdiagonal one and superdiagonal
\(\beta_i\). With \(\rho=u_{-1}\), we have
\begin{equation}
 \rho=(-1)^{n+1}\det C,
 \qquad
 V\text{ is irreducible} 
 \Longleftrightarrow 
 \rho\ne0\text{ and every }\beta_i\ne0.
 \label{eq:ivs-irreducibility}
\end{equation}
Here irreducible means that its only invariant subspaces are
\(0\) and \(V\).

For the reflection specialization \(\mu_i=-2\), we have
\(\rho=L_{n+1}(\beta_0,\ldots,\beta_{n-1})\), with the
continuant convention of Theorem~\ref{awc:thm-weighted-continuants}.
In characteristic two with every \(\beta_i\ne0\), the polar
radical on \(V\) is a one-dimensional fixed line for even
\(n\), and is zero for odd \(n\). In the even case its
isomorphism with \(k\) sends \(t\) to \(tu\); the inverse
is the \(a_n\)-coordinate.

Over \(k=\mathbb F_2[\zeta]/(\zeta^2+\zeta+1)\), the
choice \(n=2\), \(\beta_0=1\), \(\beta_1=\zeta\),
\(\mu_i=0\) gives a smooth projective quadric whose ambient
representation on \(V\) has the proper fixed line
\(k(\zeta a_0+a_2)\).
\end{theorem}
~~~~

**Evidence**

~~~~text
\section{Invariant subspaces, their coincidences and irreducibility}
\label{sec:ivs-invariants}

We work over a field \(k\), with \(n\geq1\), and put
\[
 E=ka_{-1}\oplus ka_0\oplus\cdots\oplus ka_n,
 \qquad V=ka_0\oplus\cdots\oplus ka_n.
\]
We choose \(\mu_0,\ldots,\mu_n\) and
\(\beta_0,\ldots,\beta_{n-1}\) in \(k\), with
\(1+\mu_i\ne0\) for every \(i\). The functionals and operators
are specified on the displayed basis by
\begin{equation}
 \begin{aligned}
 \varphi_i(a_{i-1})&=1,&
 \varphi_i(a_i)&=\mu_i,&
 \varphi_i(a_{i+1})&=\beta_i\quad(i<n),\\
 \varphi_i(a_j)&=0\quad(j\notin\{i-1,i,i+1\}),&
 \tau_i&=I_E+a_i\varphi_i .
 \end{aligned}
 \label{eq:ivs-data}
\end{equation}
For \(i=n\), there is no value on \(a_{n+1}\).
We use the subspaces
\begin{equation}
 A_i=\langle a_i,\ldots,a_n\rangle\quad(0\leq i\leq n),
 \quad A_{n+1}=0,\quad
 K_i=\bigcap_{j=0}^{i}\ker\varphi_j\quad(0\leq i\leq n).
 \label{eq:ivs-subspaces}
\end{equation}
Thus \(A_0=V\); we also put \(K_{-1}=E\).
Every assertion below concerns simultaneous invariance under all
the \(\tau_i\). The sources are cote~72, physical pages~80--83,
with the earlier coordinate conventions on physical pages~4,
19 and~58--59 \cite{GrothCote72}.

\begin{theorem}[Complete list of invariant subspaces]
\label{thm:ivs-classification}
The invariant subspaces of \(E\) are exactly the members of the
following list, with coincident members counted only once:
\begin{equation}
 0,\ E,\ K_n,\ V,
 \qquad A_{i+1},\ K_i
 \quad\text{for each }0\leq i<n\text{ with }\beta_i=0.
 \label{eq:ivs-complete-list}
\end{equation}
The coordinates \(x_i,\ldots,x_n\) give an isomorphism
\(K_i\simeq k^{n+1-i}\). Its inverse is the backward recurrence
\begin{equation}
 x_{j-1}=-\mu_jx_j-\beta_jx_{j+1}\quad(j=i,i-1,\ldots,0),
 \label{eq:ivs-kernel-recurrence}
\end{equation}
where the last summand is absent for \(j=n\).
In particular, \(\dim K_i=n+1-i\) and \(K_n\) is a line.
For every field extension \(k\subset k'\), the displayed
coordinate isomorphisms identify \(K_i\otimes_k k'\) with the
kernel intersection defined over \(k'\); the analogous basis
maps identify \(A_i\otimes_k k'\) with the corresponding tail.
These maps carry the whole list to the whole list over \(k'\).
\end{theorem}

\begin{theorem}[Boundary coordinate and the irreducibility criterion]
\label{thm:ivs-irreducibility}
There is a unique vector \(u\in K_n\) with \(a_n\)-coordinate
one. Its coordinates satisfy
\begin{equation}
 u_n=1,\qquad u_{n-1}=-\mu_n,\qquad
 u_{i-1}=-\mu_i u_i-\beta_i u_{i+1}\quad(0\leq i<n).
 \label{eq:ivs-boundary-vector}
\end{equation}
The matrix \(C=(\varphi_i(a_j))_{0\leq i,j\leq n}\) has
diagonal \(\mu_i\), subdiagonal one and superdiagonal
\(\beta_i\). With \(\rho=u_{-1}\), we have
\begin{equation}
 \rho=(-1)^{n+1}\det C,
 \qquad
 V\text{ is irreducible} 
 \Longleftrightarrow 
 \rho\ne0\text{ and every }\beta_i\ne0.
 \label{eq:ivs-irreducibility}
\end{equation}
Here irreducible means that its only invariant subspaces are
\(0\) and \(V\).

For the reflection specialization \(\mu_i=-2\), we have
\(\rho=L_{n+1}(\beta_0,\ldots,\beta_{n-1})\), with the
continuant convention of Theorem~\ref{awc:thm-weighted-continuants}.
In characteristic two with every \(\beta_i\ne0\), the polar
radical on \(V\) is a one-dimensional fixed line for even
\(n\), and is zero for odd \(n\). In the even case its
isomorphism with \(k\) sends \(t\) to \(tu\); the inverse
is the \(a_n\)-coordinate.

Over \(k=\mathbb F_2[\zeta]/(\zeta^2+\zeta+1)\), the
choice \(n=2\), \(\beta_0=1\), \(\beta_1=\zeta\),
\(\mu_i=0\) gives a smooth projective quadric whose ambient
representation on \(V\) has the proper fixed line
\(k(\zeta a_0+a_2)\).
\end{theorem}

\label{sec:ivs-source-irreducibility}
For Original306, the first assertion on physical83 explicitly
requires both \(\rho\ne0\) and all \(\beta_i\ne0\).
A crossed formulation on physical81 also contains
\(\rho\ne0\). We preserve this source credit. The supplied
historical index summarizes the page as omitting \(\rho\);
that summary does not describe the actual opening statement
on physical83 \cite{PriorInfinityIrreducibilityC7}.
Theorem~\ref{thm:ivs-irreducibility} proves the written criterion
and the exact boundary-coordinate interpretation of \(\rho\).

The parenthetical smoothness formulation on physical83 assigns
the characteristic-two restriction to odd \(n\).
The displayed polar matrix in
\eqref{eq:ivs-polar-matrix} has size \(n+1\), and the proved
matching calculation shows a one-dimensional radical for even
\(n\), when every \(\beta_i\ne0\). For odd \(n\), the
unique perfect matching gives the nonzero determinant
\(\beta_0\beta_2\cdots\beta_{n-1}\).
The explicit \(\mathbb F_4\) example in the theorem has a
smooth quadric, a nonzero polar radical and a proper fixed line
for the same operators. Its coordinate equations prove each
property and its relation to the irreducibility criterion.
~~~~

**Scope**

~~~~text
What still holds: Source83 already has the proved irreducibility criterion, which is credited. Boundary determinant, reflection specialization, polar maps, corrected characteristic-two parity, and explicit smooth \(\mathbb F_4\) example proved. False-as-stated status refers to the source parity formulation, not to the already correct criterion.
~~~~

**Attribution**  
Separate image clocks not captured. Hua68.2/68.3 complete statements and supplied proof prose, exclusions349 and declaration430 read at the same bounded scope; Check events recorded: independent re-proof; targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C72-ORIGINAL306-C7-5

## T4-IV-SF-C72-ORIGINAL304-C7-3

**Documented** · Physical80 unqualified intermediate vertical arrows

cote72 physical80

*Version*  
Complete original and French; historical-summary correction and uncertain general-index glyph distinguished

**Reading or claim**

~~~~text
\label{sec:ivs-source-list}
For Original304 we read the complete original and French scopes
on physical4,19,58,73,74,80--83. The complete reading of physical59
was already recorded with Originals295--298 and is reused here
\cite{GrothCote72,PriorInvariantSubspacesC7}.
We specify the map from the source projective notation to our
linear notation. A vector subspace \(W\subset E\) is sent to
\(\mathbf P_{\mathrm{lin}}(W)\); its homogeneous ideal in
\(\operatorname{Sym}(E^\vee)\) is generated by the annihilator
\(W^\perp\subset E^\vee\). The inverse sends a linear
projective subspace with degree-one ideal \(I_1\) to
\(I_1^\perp\subset E\). Extend a basis of \(W\) to one of
\(E\): the complementary coefficient functionals are a basis
of \(W^\perp\), so \((W^\perp)^\perp=W\).
Applying the same argument to \(E^\vee\) gives the other
identity composite. This includes \(W=0\), whose projective
space is empty. The two maps commute with the action of an
invertible linear operator because
\((gW)^\perp=(g^{-1})^*(W^\perp)\).

Under these mutually inverse maps, the source symbols are
\[
 h_i=\mathbf P(ka_i),\quad H_i=\mathbf P(\ker\varphi_i),
 \quad c=\mathbf P(K_n),\quad C=\mathbf P(V),
 \quad Z_i^\sharp=\mathbf P(A_{i+1}),\quad
 Z_i'=\mathbf P(K_i).
\]
The dimension convention is
\(\dim\mathbf P(W)=\dim W-1\), including dimension \(-1\)
for the empty space. Theorem~\ref{thm:ivs-classification}
proves the exact list stated on physical80, with all admissible
diagonal parameters and in characteristic two.

Two local signs in the source require correction.
Physical82 prints \(h_{i+1}\notin H_i\) together with
\(\beta_i=0\). The coordinate evaluation is
\(\varphi_i(a_{i+1})=\beta_i\); hence the zero condition gives
\(h_{i+1}\in H_i\). The vertical intermediate inclusions
\(Z_i^\sharp\subset Z_i'\) in the physical80 diagram are
likewise equivalent to \(\beta_i=0\), by evaluating all
\(\varphi_j\), \(j\leq i\), on \(a_{i+1},\ldots,a_n\).
The source's adjacent marginal equivalence already records this
condition, whereas the sentence introducing the entire diagram
says that no hypothesis on the \(\beta_i\) is imposed.
For example, over \(\mathbb F_2\), take \(n=2\),
\(\mu_0=\mu_1=\mu_2=0\), \(\beta_0=1\), \(\beta_1=0\).
Then \(a_1\in A_1\) and \(\varphi_0(a_1)=1\), so
\(A_1\not\subset K_0\). This explicit evaluation corrects
the intermediate vertical arrow while retaining the two
horizontal chains and the invariant-subspace list.
~~~~

**Correction or proposal**

~~~~text
\label{sec:ivs-source-list}
For Original304 we read the complete original and French scopes
on physical4,19,58,73,74,80--83. The complete reading of physical59
was already recorded with Originals295--298 and is reused here
\cite{GrothCote72,PriorInvariantSubspacesC7}.
We specify the map from the source projective notation to our
linear notation. A vector subspace \(W\subset E\) is sent to
\(\mathbf P_{\mathrm{lin}}(W)\); its homogeneous ideal in
\(\operatorname{Sym}(E^\vee)\) is generated by the annihilator
\(W^\perp\subset E^\vee\). The inverse sends a linear
projective subspace with degree-one ideal \(I_1\) to
\(I_1^\perp\subset E\). Extend a basis of \(W\) to one of
\(E\): the complementary coefficient functionals are a basis
of \(W^\perp\), so \((W^\perp)^\perp=W\).
Applying the same argument to \(E^\vee\) gives the other
identity composite. This includes \(W=0\), whose projective
space is empty. The two maps commute with the action of an
invertible linear operator because
\((gW)^\perp=(g^{-1})^*(W^\perp)\).

Under these mutually inverse maps, the source symbols are
\[
 h_i=\mathbf P(ka_i),\quad H_i=\mathbf P(\ker\varphi_i),
 \quad c=\mathbf P(K_n),\quad C=\mathbf P(V),
 \quad Z_i^\sharp=\mathbf P(A_{i+1}),\quad
 Z_i'=\mathbf P(K_i).
\]
The dimension convention is
\(\dim\mathbf P(W)=\dim W-1\), including dimension \(-1\)
for the empty space. Theorem~\ref{thm:ivs-classification}
proves the exact list stated on physical80, with all admissible
diagonal parameters and in characteristic two.

Two local signs in the source require correction.
Physical82 prints \(h_{i+1}\notin H_i\) together with
\(\beta_i=0\). The coordinate evaluation is
\(\varphi_i(a_{i+1})=\beta_i\); hence the zero condition gives
\(h_{i+1}\in H_i\). The vertical intermediate inclusions
\(Z_i^\sharp\subset Z_i'\) in the physical80 diagram are
likewise equivalent to \(\beta_i=0\), by evaluating all
\(\varphi_j\), \(j\leq i\), on \(a_{i+1},\ldots,a_n\).
The source's adjacent marginal equivalence already records this
condition, whereas the sentence introducing the entire diagram
says that no hypothesis on the \(\beta_i\) is imposed.
For example, over \(\mathbb F_2\), take \(n=2\),
\(\mu_0=\mu_1=\mu_2=0\), \(\beta_0=1\), \(\beta_1=0\).
Then \(a_1\in A_1\) and \(\varphi_0(a_1)=1\), so
\(A_1\not\subset K_0\). This explicit evaluation corrects
the intermediate vertical arrow while retaining the two
horizontal chains and the invariant-subspace list.

\section{Invariant subspaces, their coincidences and irreducibility}
\label{sec:ivs-invariants}

We work over a field \(k\), with \(n\geq1\), and put
\[
 E=ka_{-1}\oplus ka_0\oplus\cdots\oplus ka_n,
 \qquad V=ka_0\oplus\cdots\oplus ka_n.
\]
We choose \(\mu_0,\ldots,\mu_n\) and
\(\beta_0,\ldots,\beta_{n-1}\) in \(k\), with
\(1+\mu_i\ne0\) for every \(i\). The functionals and operators
are specified on the displayed basis by
\begin{equation}
 \begin{aligned}
 \varphi_i(a_{i-1})&=1,&
 \varphi_i(a_i)&=\mu_i,&
 \varphi_i(a_{i+1})&=\beta_i\quad(i<n),\\
 \varphi_i(a_j)&=0\quad(j\notin\{i-1,i,i+1\}),&
 \tau_i&=I_E+a_i\varphi_i .
 \end{aligned}
 \label{eq:ivs-data}
\end{equation}
For \(i=n\), there is no value on \(a_{n+1}\).
We use the subspaces
\begin{equation}
 A_i=\langle a_i,\ldots,a_n\rangle\quad(0\leq i\leq n),
 \quad A_{n+1}=0,\quad
 K_i=\bigcap_{j=0}^{i}\ker\varphi_j\quad(0\leq i\leq n).
 \label{eq:ivs-subspaces}
\end{equation}
Thus \(A_0=V\); we also put \(K_{-1}=E\).
Every assertion below concerns simultaneous invariance under all
the \(\tau_i\). The sources are cote~72, physical pages~80--83,
with the earlier coordinate conventions on physical pages~4,
19 and~58--59 \cite{GrothCote72}.

\begin{theorem}[Complete list of invariant subspaces]
\label{thm:ivs-classification}
The invariant subspaces of \(E\) are exactly the members of the
following list, with coincident members counted only once:
\begin{equation}
 0,\ E,\ K_n,\ V,
 \qquad A_{i+1},\ K_i
 \quad\text{for each }0\leq i<n\text{ with }\beta_i=0.
 \label{eq:ivs-complete-list}
\end{equation}
The coordinates \(x_i,\ldots,x_n\) give an isomorphism
\(K_i\simeq k^{n+1-i}\). Its inverse is the backward recurrence
\begin{equation}
 x_{j-1}=-\mu_jx_j-\beta_jx_{j+1}\quad(j=i,i-1,\ldots,0),
 \label{eq:ivs-kernel-recurrence}
\end{equation}
where the last summand is absent for \(j=n\).
In particular, \(\dim K_i=n+1-i\) and \(K_n\) is a line.
For every field extension \(k\subset k'\), the displayed
coordinate isomorphisms identify \(K_i\otimes_k k'\) with the
kernel intersection defined over \(k'\); the analogous basis
maps identify \(A_i\otimes_k k'\) with the corresponding tail.
These maps carry the whole list to the whole list over \(k'\).
\end{theorem}
~~~~

**Evidence**

~~~~text
\section{Invariant subspaces, their coincidences and irreducibility}
\label{sec:ivs-invariants}

We work over a field \(k\), with \(n\geq1\), and put
\[
 E=ka_{-1}\oplus ka_0\oplus\cdots\oplus ka_n,
 \qquad V=ka_0\oplus\cdots\oplus ka_n.
\]
We choose \(\mu_0,\ldots,\mu_n\) and
\(\beta_0,\ldots,\beta_{n-1}\) in \(k\), with
\(1+\mu_i\ne0\) for every \(i\). The functionals and operators
are specified on the displayed basis by
\begin{equation}
 \begin{aligned}
 \varphi_i(a_{i-1})&=1,&
 \varphi_i(a_i)&=\mu_i,&
 \varphi_i(a_{i+1})&=\beta_i\quad(i<n),\\
 \varphi_i(a_j)&=0\quad(j\notin\{i-1,i,i+1\}),&
 \tau_i&=I_E+a_i\varphi_i .
 \end{aligned}
 \label{eq:ivs-data}
\end{equation}
For \(i=n\), there is no value on \(a_{n+1}\).
We use the subspaces
\begin{equation}
 A_i=\langle a_i,\ldots,a_n\rangle\quad(0\leq i\leq n),
 \quad A_{n+1}=0,\quad
 K_i=\bigcap_{j=0}^{i}\ker\varphi_j\quad(0\leq i\leq n).
 \label{eq:ivs-subspaces}
\end{equation}
Thus \(A_0=V\); we also put \(K_{-1}=E\).
Every assertion below concerns simultaneous invariance under all
the \(\tau_i\). The sources are cote~72, physical pages~80--83,
with the earlier coordinate conventions on physical pages~4,
19 and~58--59 \cite{GrothCote72}.

\begin{theorem}[Complete list of invariant subspaces]
\label{thm:ivs-classification}
The invariant subspaces of \(E\) are exactly the members of the
following list, with coincident members counted only once:
\begin{equation}
 0,\ E,\ K_n,\ V,
 \qquad A_{i+1},\ K_i
 \quad\text{for each }0\leq i<n\text{ with }\beta_i=0.
 \label{eq:ivs-complete-list}
\end{equation}
The coordinates \(x_i,\ldots,x_n\) give an isomorphism
\(K_i\simeq k^{n+1-i}\). Its inverse is the backward recurrence
\begin{equation}
 x_{j-1}=-\mu_jx_j-\beta_jx_{j+1}\quad(j=i,i-1,\ldots,0),
 \label{eq:ivs-kernel-recurrence}
\end{equation}
where the last summand is absent for \(j=n\).
In particular, \(\dim K_i=n+1-i\) and \(K_n\) is a line.
For every field extension \(k\subset k'\), the displayed
coordinate isomorphisms identify \(K_i\otimes_k k'\) with the
kernel intersection defined over \(k'\); the analogous basis
maps identify \(A_i\otimes_k k'\) with the corresponding tail.
These maps carry the whole list to the whole list over \(k'\).
\end{theorem}

\label{sec:ivs-source-list}
For Original304 we read the complete original and French scopes
on physical4,19,58,73,74,80--83. The complete reading of physical59
was already recorded with Originals295--298 and is reused here
\cite{GrothCote72,PriorInvariantSubspacesC7}.
We specify the map from the source projective notation to our
linear notation. A vector subspace \(W\subset E\) is sent to
\(\mathbf P_{\mathrm{lin}}(W)\); its homogeneous ideal in
\(\operatorname{Sym}(E^\vee)\) is generated by the annihilator
\(W^\perp\subset E^\vee\). The inverse sends a linear
projective subspace with degree-one ideal \(I_1\) to
\(I_1^\perp\subset E\). Extend a basis of \(W\) to one of
\(E\): the complementary coefficient functionals are a basis
of \(W^\perp\), so \((W^\perp)^\perp=W\).
Applying the same argument to \(E^\vee\) gives the other
identity composite. This includes \(W=0\), whose projective
space is empty. The two maps commute with the action of an
invertible linear operator because
\((gW)^\perp=(g^{-1})^*(W^\perp)\).

Under these mutually inverse maps, the source symbols are
\[
 h_i=\mathbf P(ka_i),\quad H_i=\mathbf P(\ker\varphi_i),
 \quad c=\mathbf P(K_n),\quad C=\mathbf P(V),
 \quad Z_i^\sharp=\mathbf P(A_{i+1}),\quad
 Z_i'=\mathbf P(K_i).
\]
The dimension convention is
\(\dim\mathbf P(W)=\dim W-1\), including dimension \(-1\)
for the empty space. Theorem~\ref{thm:ivs-classification}
proves the exact list stated on physical80, with all admissible
diagonal parameters and in characteristic two.

Two local signs in the source require correction.
Physical82 prints \(h_{i+1}\notin H_i\) together with
\(\beta_i=0\). The coordinate evaluation is
\(\varphi_i(a_{i+1})=\beta_i\); hence the zero condition gives
\(h_{i+1}\in H_i\). The vertical intermediate inclusions
\(Z_i^\sharp\subset Z_i'\) in the physical80 diagram are
likewise equivalent to \(\beta_i=0\), by evaluating all
\(\varphi_j\), \(j\leq i\), on \(a_{i+1},\ldots,a_n\).
The source's adjacent marginal equivalence already records this
condition, whereas the sentence introducing the entire diagram
says that no hypothesis on the \(\beta_i\) is imposed.
For example, over \(\mathbb F_2\), take \(n=2\),
\(\mu_0=\mu_1=\mu_2=0\), \(\beta_0=1\), \(\beta_1=0\).
Then \(a_1\in A_1\) and \(\varphi_0(a_1)=1\), so
\(A_1\not\subset K_0\). This explicit evaluation corrects
the intermediate vertical arrow while retaining the two
horizontal chains and the invariant-subspace list.
~~~~

**Scope**  
What still holds: Complete arbitrary-field list with all admissible diagonal parameters, inverse recurrence coordinates, field-extension and exact linear/projective maps. Source list retained; two local sign/inclusion qualifications corrected.

**Attribution**  
Separate image clocks not captured. Hua68.2/68.3 complete statements and supplied proof prose, exclusions349 and declaration430 read at the same bounded scope; Check events recorded: independent re-proof; targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C72-ORIGINAL304-C7-3

## T4-IV-SF-C72-ORIGINAL305-C7-4

**Documented** · Physical81 weaker characteristic-two reflection criterion

cote72 physical81

*Version*  
Complete original and French; historical-summary correction and uncertain general-index glyph distinguished

**Reading or claim**

~~~~text
\label{sec:ivs-source-counts}
Original305 concerns physical80--83
\cite{PriorInvariantCountsC7}. The coincidence conditions at
the top of physical81 and the stated criterion for attaining
the upper bound are retained exactly by
Theorem~\ref{thm:ivs-counts}. Its count \(4+2z-c\) removes
precisely the equal pairs already described there.
The source's sufficient condition that all \(\beta_i\ne0\)
gives four invariant subspaces. Its later characteristic-two
reflection case requires only the interior parameters
\(\beta_i\ne0\) for \(0<i<n-1\). At \(n=2\), there are
no such interior indices. Taking all \(\mu_i,\beta_i\) zero
over \(\mathbb F_2\) also satisfies the written endpoint
implications. The proved five-member chain in
Theorem~\ref{thm:ivs-counts} is therefore a counterexample to
that weaker case. We preserve the earlier stronger sufficient
condition and the correct coincidence and maximum formulas.
The general handwritten bound on the interior index has an
uncertain strictness in the supplied transcription; the
counterexample uses the separately explicit reflection case,
without choosing the uncertain glyph.
~~~~

**Correction or proposal**

~~~~text
\label{sec:ivs-source-counts}
Original305 concerns physical80--83
\cite{PriorInvariantCountsC7}. The coincidence conditions at
the top of physical81 and the stated criterion for attaining
the upper bound are retained exactly by
Theorem~\ref{thm:ivs-counts}. Its count \(4+2z-c\) removes
precisely the equal pairs already described there.
The source's sufficient condition that all \(\beta_i\ne0\)
gives four invariant subspaces. Its later characteristic-two
reflection case requires only the interior parameters
\(\beta_i\ne0\) for \(0<i<n-1\). At \(n=2\), there are
no such interior indices. Taking all \(\mu_i,\beta_i\) zero
over \(\mathbb F_2\) also satisfies the written endpoint
implications. The proved five-member chain in
Theorem~\ref{thm:ivs-counts} is therefore a counterexample to
that weaker case. We preserve the earlier stronger sufficient
condition and the correct coincidence and maximum formulas.
The general handwritten bound on the interior index has an
uncertain strictness in the supplied transcription; the
counterexample uses the separately explicit reflection case,
without choosing the uncertain glyph.

\section{Invariant subspaces, their coincidences and irreducibility}
\label{sec:ivs-invariants}

We work over a field \(k\), with \(n\geq1\), and put
\[
 E=ka_{-1}\oplus ka_0\oplus\cdots\oplus ka_n,
 \qquad V=ka_0\oplus\cdots\oplus ka_n.
\]
We choose \(\mu_0,\ldots,\mu_n\) and
\(\beta_0,\ldots,\beta_{n-1}\) in \(k\), with
\(1+\mu_i\ne0\) for every \(i\). The functionals and operators
are specified on the displayed basis by
\begin{equation}
 \begin{aligned}
 \varphi_i(a_{i-1})&=1,&
 \varphi_i(a_i)&=\mu_i,&
 \varphi_i(a_{i+1})&=\beta_i\quad(i<n),\\
 \varphi_i(a_j)&=0\quad(j\notin\{i-1,i,i+1\}),&
 \tau_i&=I_E+a_i\varphi_i .
 \end{aligned}
 \label{eq:ivs-data}
\end{equation}
For \(i=n\), there is no value on \(a_{n+1}\).
We use the subspaces
\begin{equation}
 A_i=\langle a_i,\ldots,a_n\rangle\quad(0\leq i\leq n),
 \quad A_{n+1}=0,\quad
 K_i=\bigcap_{j=0}^{i}\ker\varphi_j\quad(0\leq i\leq n).
 \label{eq:ivs-subspaces}
\end{equation}
Thus \(A_0=V\); we also put \(K_{-1}=E\).
Every assertion below concerns simultaneous invariance under all
the \(\tau_i\). The sources are cote~72, physical pages~80--83,
with the earlier coordinate conventions on physical pages~4,
19 and~58--59 \cite{GrothCote72}.

\begin{theorem}[Complete list of invariant subspaces]
\label{thm:ivs-classification}
The invariant subspaces of \(E\) are exactly the members of the
following list, with coincident members counted only once:
\begin{equation}
 0,\ E,\ K_n,\ V,
 \qquad A_{i+1},\ K_i
 \quad\text{for each }0\leq i<n\text{ with }\beta_i=0.
 \label{eq:ivs-complete-list}
\end{equation}
The coordinates \(x_i,\ldots,x_n\) give an isomorphism
\(K_i\simeq k^{n+1-i}\). Its inverse is the backward recurrence
\begin{equation}
 x_{j-1}=-\mu_jx_j-\beta_jx_{j+1}\quad(j=i,i-1,\ldots,0),
 \label{eq:ivs-kernel-recurrence}
\end{equation}
where the last summand is absent for \(j=n\).
In particular, \(\dim K_i=n+1-i\) and \(K_n\) is a line.
For every field extension \(k\subset k'\), the displayed
coordinate isomorphisms identify \(K_i\otimes_k k'\) with the
kernel intersection defined over \(k'\); the analogous basis
maps identify \(A_i\otimes_k k'\) with the corresponding tail.
These maps carry the whole list to the whole list over \(k'\).
\end{theorem}

\begin{theorem}[All coincidences and the exact count]
\label{thm:ivs-counts}
For \(0\leq i\leq n\), we have \(A_i=K_i\) exactly when
\(\mu_i=0\) and every incident parameter is zero: this means
\(\beta_{i-1}=0\) for \(i>0\) and \(\beta_i=0\) for \(i<n\).
These are all coincidences in \eqref{eq:ivs-complete-list}.
Put
\[
 z=\#\{i:0\leq i<n,\ \beta_i=0\},\qquad
 c=\#\{i:0\leq i\leq n,\ \mu_i=0
       \text{ and every incident }\beta\text{ is zero}\}.
\]
The number of distinct invariant subspaces is
\begin{equation}
                       4+2z-c.
 \label{eq:ivs-exact-count}
\end{equation}
It is at most \(2n+4\); equality holds exactly when every
\(\beta_i=0\) and every \(\mu_i\ne0\).
The upper bound is attained over every field having an element
outside \(\{0,-1\}\).
For \(n\geq2\), there are exactly four invariant subspaces
exactly when every \(\beta_i\ne0\).
For \(n=1\), there are exactly four exactly in the two cases
\(\beta_0\ne0\), or
\(\beta_0=\mu_0=\mu_1=0\).
\end{theorem}
~~~~

**Evidence**

~~~~text
\section{Invariant subspaces, their coincidences and irreducibility}
\label{sec:ivs-invariants}

We work over a field \(k\), with \(n\geq1\), and put
\[
 E=ka_{-1}\oplus ka_0\oplus\cdots\oplus ka_n,
 \qquad V=ka_0\oplus\cdots\oplus ka_n.
\]
We choose \(\mu_0,\ldots,\mu_n\) and
\(\beta_0,\ldots,\beta_{n-1}\) in \(k\), with
\(1+\mu_i\ne0\) for every \(i\). The functionals and operators
are specified on the displayed basis by
\begin{equation}
 \begin{aligned}
 \varphi_i(a_{i-1})&=1,&
 \varphi_i(a_i)&=\mu_i,&
 \varphi_i(a_{i+1})&=\beta_i\quad(i<n),\\
 \varphi_i(a_j)&=0\quad(j\notin\{i-1,i,i+1\}),&
 \tau_i&=I_E+a_i\varphi_i .
 \end{aligned}
 \label{eq:ivs-data}
\end{equation}
For \(i=n\), there is no value on \(a_{n+1}\).
We use the subspaces
\begin{equation}
 A_i=\langle a_i,\ldots,a_n\rangle\quad(0\leq i\leq n),
 \quad A_{n+1}=0,\quad
 K_i=\bigcap_{j=0}^{i}\ker\varphi_j\quad(0\leq i\leq n).
 \label{eq:ivs-subspaces}
\end{equation}
Thus \(A_0=V\); we also put \(K_{-1}=E\).
Every assertion below concerns simultaneous invariance under all
the \(\tau_i\). The sources are cote~72, physical pages~80--83,
with the earlier coordinate conventions on physical pages~4,
19 and~58--59 \cite{GrothCote72}.

\begin{theorem}[Complete list of invariant subspaces]
\label{thm:ivs-classification}
The invariant subspaces of \(E\) are exactly the members of the
following list, with coincident members counted only once:
\begin{equation}
 0,\ E,\ K_n,\ V,
 \qquad A_{i+1},\ K_i
 \quad\text{for each }0\leq i<n\text{ with }\beta_i=0.
 \label{eq:ivs-complete-list}
\end{equation}
The coordinates \(x_i,\ldots,x_n\) give an isomorphism
\(K_i\simeq k^{n+1-i}\). Its inverse is the backward recurrence
\begin{equation}
 x_{j-1}=-\mu_jx_j-\beta_jx_{j+1}\quad(j=i,i-1,\ldots,0),
 \label{eq:ivs-kernel-recurrence}
\end{equation}
where the last summand is absent for \(j=n\).
In particular, \(\dim K_i=n+1-i\) and \(K_n\) is a line.
For every field extension \(k\subset k'\), the displayed
coordinate isomorphisms identify \(K_i\otimes_k k'\) with the
kernel intersection defined over \(k'\); the analogous basis
maps identify \(A_i\otimes_k k'\) with the corresponding tail.
These maps carry the whole list to the whole list over \(k'\).
\end{theorem}

\begin{theorem}[All coincidences and the exact count]
\label{thm:ivs-counts}
For \(0\leq i\leq n\), we have \(A_i=K_i\) exactly when
\(\mu_i=0\) and every incident parameter is zero: this means
\(\beta_{i-1}=0\) for \(i>0\) and \(\beta_i=0\) for \(i<n\).
These are all coincidences in \eqref{eq:ivs-complete-list}.
Put
\[
 z=\#\{i:0\leq i<n,\ \beta_i=0\},\qquad
 c=\#\{i:0\leq i\leq n,\ \mu_i=0
       \text{ and every incident }\beta\text{ is zero}\}.
\]
The number of distinct invariant subspaces is
\begin{equation}
                       4+2z-c.
 \label{eq:ivs-exact-count}
\end{equation}
It is at most \(2n+4\); equality holds exactly when every
\(\beta_i=0\) and every \(\mu_i\ne0\).
The upper bound is attained over every field having an element
outside \(\{0,-1\}\).
For \(n\geq2\), there are exactly four invariant subspaces
exactly when every \(\beta_i\ne0\).
For \(n=1\), there are exactly four exactly in the two cases
\(\beta_0\ne0\), or
\(\beta_0=\mu_0=\mu_1=0\).
\end{theorem}

\label{sec:ivs-source-counts}
Original305 concerns physical80--83
\cite{PriorInvariantCountsC7}. The coincidence conditions at
the top of physical81 and the stated criterion for attaining
the upper bound are retained exactly by
Theorem~\ref{thm:ivs-counts}. Its count \(4+2z-c\) removes
precisely the equal pairs already described there.
The source's sufficient condition that all \(\beta_i\ne0\)
gives four invariant subspaces. Its later characteristic-two
reflection case requires only the interior parameters
\(\beta_i\ne0\) for \(0<i<n-1\). At \(n=2\), there are
no such interior indices. Taking all \(\mu_i,\beta_i\) zero
over \(\mathbb F_2\) also satisfies the written endpoint
implications. The proved five-member chain in
Theorem~\ref{thm:ivs-counts} is therefore a counterexample to
that weaker case. We preserve the earlier stronger sufficient
condition and the correct coincidence and maximum formulas.
The general handwritten bound on the interior index has an
uncertain strictness in the supplied transcription; the
counterexample uses the separately explicit reflection case,
without choosing the uncertain glyph.
~~~~

**Scope**  
What still holds: All coincidences, exact count, universal upper bound with precise fixed-field attainment, and full four-space characterization proved. The weaker source reflection criterion is refuted by the exact five-space chain.

**Attribution**  
Separate image clocks not captured. Hua68.2/68.3 complete statements and supplied proof prose, exclusions349 and declaration430 read at the same bounded scope; Check events recorded: independent re-proof; targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C72-ORIGINAL305-C7-4

## T4-IV-SF-C72-ORIGINAL304-C7-2

**Documented** · Physical82 membership sign

cote72 physical82

*Version*  
Complete original and French; historical-summary correction and uncertain general-index glyph distinguished

**Reading or claim**

~~~~text
\label{sec:ivs-source-list}
For Original304 we read the complete original and French scopes
on physical4,19,58,73,74,80--83. The complete reading of physical59
was already recorded with Originals295--298 and is reused here
\cite{GrothCote72,PriorInvariantSubspacesC7}.
We specify the map from the source projective notation to our
linear notation. A vector subspace \(W\subset E\) is sent to
\(\mathbf P_{\mathrm{lin}}(W)\); its homogeneous ideal in
\(\operatorname{Sym}(E^\vee)\) is generated by the annihilator
\(W^\perp\subset E^\vee\). The inverse sends a linear
projective subspace with degree-one ideal \(I_1\) to
\(I_1^\perp\subset E\). Extend a basis of \(W\) to one of
\(E\): the complementary coefficient functionals are a basis
of \(W^\perp\), so \((W^\perp)^\perp=W\).
Applying the same argument to \(E^\vee\) gives the other
identity composite. This includes \(W=0\), whose projective
space is empty. The two maps commute with the action of an
invertible linear operator because
\((gW)^\perp=(g^{-1})^*(W^\perp)\).

Under these mutually inverse maps, the source symbols are
\[
 h_i=\mathbf P(ka_i),\quad H_i=\mathbf P(\ker\varphi_i),
 \quad c=\mathbf P(K_n),\quad C=\mathbf P(V),
 \quad Z_i^\sharp=\mathbf P(A_{i+1}),\quad
 Z_i'=\mathbf P(K_i).
\]
The dimension convention is
\(\dim\mathbf P(W)=\dim W-1\), including dimension \(-1\)
for the empty space. Theorem~\ref{thm:ivs-classification}
proves the exact list stated on physical80, with all admissible
diagonal parameters and in characteristic two.

Two local signs in the source require correction.
Physical82 prints \(h_{i+1}\notin H_i\) together with
\(\beta_i=0\). The coordinate evaluation is
\(\varphi_i(a_{i+1})=\beta_i\); hence the zero condition gives
\(h_{i+1}\in H_i\). The vertical intermediate inclusions
\(Z_i^\sharp\subset Z_i'\) in the physical80 diagram are
likewise equivalent to \(\beta_i=0\), by evaluating all
\(\varphi_j\), \(j\leq i\), on \(a_{i+1},\ldots,a_n\).
The source's adjacent marginal equivalence already records this
condition, whereas the sentence introducing the entire diagram
says that no hypothesis on the \(\beta_i\) is imposed.
For example, over \(\mathbb F_2\), take \(n=2\),
\(\mu_0=\mu_1=\mu_2=0\), \(\beta_0=1\), \(\beta_1=0\).
Then \(a_1\in A_1\) and \(\varphi_0(a_1)=1\), so
\(A_1\not\subset K_0\). This explicit evaluation corrects
the intermediate vertical arrow while retaining the two
horizontal chains and the invariant-subspace list.
~~~~

**Correction or proposal**

~~~~text
\label{sec:ivs-source-list}
For Original304 we read the complete original and French scopes
on physical4,19,58,73,74,80--83. The complete reading of physical59
was already recorded with Originals295--298 and is reused here
\cite{GrothCote72,PriorInvariantSubspacesC7}.
We specify the map from the source projective notation to our
linear notation. A vector subspace \(W\subset E\) is sent to
\(\mathbf P_{\mathrm{lin}}(W)\); its homogeneous ideal in
\(\operatorname{Sym}(E^\vee)\) is generated by the annihilator
\(W^\perp\subset E^\vee\). The inverse sends a linear
projective subspace with degree-one ideal \(I_1\) to
\(I_1^\perp\subset E\). Extend a basis of \(W\) to one of
\(E\): the complementary coefficient functionals are a basis
of \(W^\perp\), so \((W^\perp)^\perp=W\).
Applying the same argument to \(E^\vee\) gives the other
identity composite. This includes \(W=0\), whose projective
space is empty. The two maps commute with the action of an
invertible linear operator because
\((gW)^\perp=(g^{-1})^*(W^\perp)\).

Under these mutually inverse maps, the source symbols are
\[
 h_i=\mathbf P(ka_i),\quad H_i=\mathbf P(\ker\varphi_i),
 \quad c=\mathbf P(K_n),\quad C=\mathbf P(V),
 \quad Z_i^\sharp=\mathbf P(A_{i+1}),\quad
 Z_i'=\mathbf P(K_i).
\]
The dimension convention is
\(\dim\mathbf P(W)=\dim W-1\), including dimension \(-1\)
for the empty space. Theorem~\ref{thm:ivs-classification}
proves the exact list stated on physical80, with all admissible
diagonal parameters and in characteristic two.

Two local signs in the source require correction.
Physical82 prints \(h_{i+1}\notin H_i\) together with
\(\beta_i=0\). The coordinate evaluation is
\(\varphi_i(a_{i+1})=\beta_i\); hence the zero condition gives
\(h_{i+1}\in H_i\). The vertical intermediate inclusions
\(Z_i^\sharp\subset Z_i'\) in the physical80 diagram are
likewise equivalent to \(\beta_i=0\), by evaluating all
\(\varphi_j\), \(j\leq i\), on \(a_{i+1},\ldots,a_n\).
The source's adjacent marginal equivalence already records this
condition, whereas the sentence introducing the entire diagram
says that no hypothesis on the \(\beta_i\) is imposed.
For example, over \(\mathbb F_2\), take \(n=2\),
\(\mu_0=\mu_1=\mu_2=0\), \(\beta_0=1\), \(\beta_1=0\).
Then \(a_1\in A_1\) and \(\varphi_0(a_1)=1\), so
\(A_1\not\subset K_0\). This explicit evaluation corrects
the intermediate vertical arrow while retaining the two
horizontal chains and the invariant-subspace list.

\section{Invariant subspaces, their coincidences and irreducibility}
\label{sec:ivs-invariants}

We work over a field \(k\), with \(n\geq1\), and put
\[
 E=ka_{-1}\oplus ka_0\oplus\cdots\oplus ka_n,
 \qquad V=ka_0\oplus\cdots\oplus ka_n.
\]
We choose \(\mu_0,\ldots,\mu_n\) and
\(\beta_0,\ldots,\beta_{n-1}\) in \(k\), with
\(1+\mu_i\ne0\) for every \(i\). The functionals and operators
are specified on the displayed basis by
\begin{equation}
 \begin{aligned}
 \varphi_i(a_{i-1})&=1,&
 \varphi_i(a_i)&=\mu_i,&
 \varphi_i(a_{i+1})&=\beta_i\quad(i<n),\\
 \varphi_i(a_j)&=0\quad(j\notin\{i-1,i,i+1\}),&
 \tau_i&=I_E+a_i\varphi_i .
 \end{aligned}
 \label{eq:ivs-data}
\end{equation}
For \(i=n\), there is no value on \(a_{n+1}\).
We use the subspaces
\begin{equation}
 A_i=\langle a_i,\ldots,a_n\rangle\quad(0\leq i\leq n),
 \quad A_{n+1}=0,\quad
 K_i=\bigcap_{j=0}^{i}\ker\varphi_j\quad(0\leq i\leq n).
 \label{eq:ivs-subspaces}
\end{equation}
Thus \(A_0=V\); we also put \(K_{-1}=E\).
Every assertion below concerns simultaneous invariance under all
the \(\tau_i\). The sources are cote~72, physical pages~80--83,
with the earlier coordinate conventions on physical pages~4,
19 and~58--59 \cite{GrothCote72}.

\begin{theorem}[Complete list of invariant subspaces]
\label{thm:ivs-classification}
The invariant subspaces of \(E\) are exactly the members of the
following list, with coincident members counted only once:
\begin{equation}
 0,\ E,\ K_n,\ V,
 \qquad A_{i+1},\ K_i
 \quad\text{for each }0\leq i<n\text{ with }\beta_i=0.
 \label{eq:ivs-complete-list}
\end{equation}
The coordinates \(x_i,\ldots,x_n\) give an isomorphism
\(K_i\simeq k^{n+1-i}\). Its inverse is the backward recurrence
\begin{equation}
 x_{j-1}=-\mu_jx_j-\beta_jx_{j+1}\quad(j=i,i-1,\ldots,0),
 \label{eq:ivs-kernel-recurrence}
\end{equation}
where the last summand is absent for \(j=n\).
In particular, \(\dim K_i=n+1-i\) and \(K_n\) is a line.
For every field extension \(k\subset k'\), the displayed
coordinate isomorphisms identify \(K_i\otimes_k k'\) with the
kernel intersection defined over \(k'\); the analogous basis
maps identify \(A_i\otimes_k k'\) with the corresponding tail.
These maps carry the whole list to the whole list over \(k'\).
\end{theorem}
~~~~

**Evidence**

~~~~text
\section{Invariant subspaces, their coincidences and irreducibility}
\label{sec:ivs-invariants}

We work over a field \(k\), with \(n\geq1\), and put
\[
 E=ka_{-1}\oplus ka_0\oplus\cdots\oplus ka_n,
 \qquad V=ka_0\oplus\cdots\oplus ka_n.
\]
We choose \(\mu_0,\ldots,\mu_n\) and
\(\beta_0,\ldots,\beta_{n-1}\) in \(k\), with
\(1+\mu_i\ne0\) for every \(i\). The functionals and operators
are specified on the displayed basis by
\begin{equation}
 \begin{aligned}
 \varphi_i(a_{i-1})&=1,&
 \varphi_i(a_i)&=\mu_i,&
 \varphi_i(a_{i+1})&=\beta_i\quad(i<n),\\
 \varphi_i(a_j)&=0\quad(j\notin\{i-1,i,i+1\}),&
 \tau_i&=I_E+a_i\varphi_i .
 \end{aligned}
 \label{eq:ivs-data}
\end{equation}
For \(i=n\), there is no value on \(a_{n+1}\).
We use the subspaces
\begin{equation}
 A_i=\langle a_i,\ldots,a_n\rangle\quad(0\leq i\leq n),
 \quad A_{n+1}=0,\quad
 K_i=\bigcap_{j=0}^{i}\ker\varphi_j\quad(0\leq i\leq n).
 \label{eq:ivs-subspaces}
\end{equation}
Thus \(A_0=V\); we also put \(K_{-1}=E\).
Every assertion below concerns simultaneous invariance under all
the \(\tau_i\). The sources are cote~72, physical pages~80--83,
with the earlier coordinate conventions on physical pages~4,
19 and~58--59 \cite{GrothCote72}.

\begin{theorem}[Complete list of invariant subspaces]
\label{thm:ivs-classification}
The invariant subspaces of \(E\) are exactly the members of the
following list, with coincident members counted only once:
\begin{equation}
 0,\ E,\ K_n,\ V,
 \qquad A_{i+1},\ K_i
 \quad\text{for each }0\leq i<n\text{ with }\beta_i=0.
 \label{eq:ivs-complete-list}
\end{equation}
The coordinates \(x_i,\ldots,x_n\) give an isomorphism
\(K_i\simeq k^{n+1-i}\). Its inverse is the backward recurrence
\begin{equation}
 x_{j-1}=-\mu_jx_j-\beta_jx_{j+1}\quad(j=i,i-1,\ldots,0),
 \label{eq:ivs-kernel-recurrence}
\end{equation}
where the last summand is absent for \(j=n\).
In particular, \(\dim K_i=n+1-i\) and \(K_n\) is a line.
For every field extension \(k\subset k'\), the displayed
coordinate isomorphisms identify \(K_i\otimes_k k'\) with the
kernel intersection defined over \(k'\); the analogous basis
maps identify \(A_i\otimes_k k'\) with the corresponding tail.
These maps carry the whole list to the whole list over \(k'\).
\end{theorem}

\label{sec:ivs-source-list}
For Original304 we read the complete original and French scopes
on physical4,19,58,73,74,80--83. The complete reading of physical59
was already recorded with Originals295--298 and is reused here
\cite{GrothCote72,PriorInvariantSubspacesC7}.
We specify the map from the source projective notation to our
linear notation. A vector subspace \(W\subset E\) is sent to
\(\mathbf P_{\mathrm{lin}}(W)\); its homogeneous ideal in
\(\operatorname{Sym}(E^\vee)\) is generated by the annihilator
\(W^\perp\subset E^\vee\). The inverse sends a linear
projective subspace with degree-one ideal \(I_1\) to
\(I_1^\perp\subset E\). Extend a basis of \(W\) to one of
\(E\): the complementary coefficient functionals are a basis
of \(W^\perp\), so \((W^\perp)^\perp=W\).
Applying the same argument to \(E^\vee\) gives the other
identity composite. This includes \(W=0\), whose projective
space is empty. The two maps commute with the action of an
invertible linear operator because
\((gW)^\perp=(g^{-1})^*(W^\perp)\).

Under these mutually inverse maps, the source symbols are
\[
 h_i=\mathbf P(ka_i),\quad H_i=\mathbf P(\ker\varphi_i),
 \quad c=\mathbf P(K_n),\quad C=\mathbf P(V),
 \quad Z_i^\sharp=\mathbf P(A_{i+1}),\quad
 Z_i'=\mathbf P(K_i).
\]
The dimension convention is
\(\dim\mathbf P(W)=\dim W-1\), including dimension \(-1\)
for the empty space. Theorem~\ref{thm:ivs-classification}
proves the exact list stated on physical80, with all admissible
diagonal parameters and in characteristic two.

Two local signs in the source require correction.
Physical82 prints \(h_{i+1}\notin H_i\) together with
\(\beta_i=0\). The coordinate evaluation is
\(\varphi_i(a_{i+1})=\beta_i\); hence the zero condition gives
\(h_{i+1}\in H_i\). The vertical intermediate inclusions
\(Z_i^\sharp\subset Z_i'\) in the physical80 diagram are
likewise equivalent to \(\beta_i=0\), by evaluating all
\(\varphi_j\), \(j\leq i\), on \(a_{i+1},\ldots,a_n\).
The source's adjacent marginal equivalence already records this
condition, whereas the sentence introducing the entire diagram
says that no hypothesis on the \(\beta_i\) is imposed.
For example, over \(\mathbb F_2\), take \(n=2\),
\(\mu_0=\mu_1=\mu_2=0\), \(\beta_0=1\), \(\beta_1=0\).
Then \(a_1\in A_1\) and \(\varphi_0(a_1)=1\), so
\(A_1\not\subset K_0\). This explicit evaluation corrects
the intermediate vertical arrow while retaining the two
horizontal chains and the invariant-subspace list.
~~~~

**Scope**  
What still holds: Complete arbitrary-field list with all admissible diagonal parameters, inverse recurrence coordinates, field-extension and exact linear/projective maps. Source list retained; two local sign/inclusion qualifications corrected.

**Attribution**  
Separate image clocks not captured. Hua68.2/68.3 complete statements and supplied proof prose, exclusions349 and declaration430 read at the same bounded scope; Check events recorded: independent re-proof; targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C72-ORIGINAL304-C7-2

## T4-IV-SF-C72-ORIGINAL306-C7-6

**Documented** · Physical83 characteristic-two parity

cote72 physical83

*Version*  
Complete original and French; historical-summary correction and uncertain general-index glyph distinguished

**Reading or claim**

~~~~text
\label{sec:ivs-source-irreducibility}
For Original306, the first assertion on physical83 explicitly
requires both \(\rho\ne0\) and all \(\beta_i\ne0\).
A crossed formulation on physical81 also contains
\(\rho\ne0\). We preserve this source credit. The supplied
historical index summarizes the page as omitting \(\rho\);
that summary does not describe the actual opening statement
on physical83 \cite{PriorInfinityIrreducibilityC7}.
Theorem~\ref{thm:ivs-irreducibility} proves the written criterion
and the exact boundary-coordinate interpretation of \(\rho\).

The parenthetical smoothness formulation on physical83 assigns
the characteristic-two restriction to odd \(n\).
The displayed polar matrix in
\eqref{eq:ivs-polar-matrix} has size \(n+1\), and the proved
matching calculation shows a one-dimensional radical for even
\(n\), when every \(\beta_i\ne0\). For odd \(n\), the
unique perfect matching gives the nonzero determinant
\(\beta_0\beta_2\cdots\beta_{n-1}\).
The explicit \(\mathbb F_4\) example in the theorem has a
smooth quadric, a nonzero polar radical and a proper fixed line
for the same operators. Its coordinate equations prove each
property and its relation to the irreducibility criterion.
~~~~

**Correction or proposal**

~~~~text
\label{sec:ivs-source-irreducibility}
For Original306, the first assertion on physical83 explicitly
requires both \(\rho\ne0\) and all \(\beta_i\ne0\).
A crossed formulation on physical81 also contains
\(\rho\ne0\). We preserve this source credit. The supplied
historical index summarizes the page as omitting \(\rho\);
that summary does not describe the actual opening statement
on physical83 \cite{PriorInfinityIrreducibilityC7}.
Theorem~\ref{thm:ivs-irreducibility} proves the written criterion
and the exact boundary-coordinate interpretation of \(\rho\).

The parenthetical smoothness formulation on physical83 assigns
the characteristic-two restriction to odd \(n\).
The displayed polar matrix in
\eqref{eq:ivs-polar-matrix} has size \(n+1\), and the proved
matching calculation shows a one-dimensional radical for even
\(n\), when every \(\beta_i\ne0\). For odd \(n\), the
unique perfect matching gives the nonzero determinant
\(\beta_0\beta_2\cdots\beta_{n-1}\).
The explicit \(\mathbb F_4\) example in the theorem has a
smooth quadric, a nonzero polar radical and a proper fixed line
for the same operators. Its coordinate equations prove each
property and its relation to the irreducibility criterion.

\section{Invariant subspaces, their coincidences and irreducibility}
\label{sec:ivs-invariants}

We work over a field \(k\), with \(n\geq1\), and put
\[
 E=ka_{-1}\oplus ka_0\oplus\cdots\oplus ka_n,
 \qquad V=ka_0\oplus\cdots\oplus ka_n.
\]
We choose \(\mu_0,\ldots,\mu_n\) and
\(\beta_0,\ldots,\beta_{n-1}\) in \(k\), with
\(1+\mu_i\ne0\) for every \(i\). The functionals and operators
are specified on the displayed basis by
\begin{equation}
 \begin{aligned}
 \varphi_i(a_{i-1})&=1,&
 \varphi_i(a_i)&=\mu_i,&
 \varphi_i(a_{i+1})&=\beta_i\quad(i<n),\\
 \varphi_i(a_j)&=0\quad(j\notin\{i-1,i,i+1\}),&
 \tau_i&=I_E+a_i\varphi_i .
 \end{aligned}
 \label{eq:ivs-data}
\end{equation}
For \(i=n\), there is no value on \(a_{n+1}\).
We use the subspaces
\begin{equation}
 A_i=\langle a_i,\ldots,a_n\rangle\quad(0\leq i\leq n),
 \quad A_{n+1}=0,\quad
 K_i=\bigcap_{j=0}^{i}\ker\varphi_j\quad(0\leq i\leq n).
 \label{eq:ivs-subspaces}
\end{equation}
Thus \(A_0=V\); we also put \(K_{-1}=E\).
Every assertion below concerns simultaneous invariance under all
the \(\tau_i\). The sources are cote~72, physical pages~80--83,
with the earlier coordinate conventions on physical pages~4,
19 and~58--59 \cite{GrothCote72}.

\begin{theorem}[Complete list of invariant subspaces]
\label{thm:ivs-classification}
The invariant subspaces of \(E\) are exactly the members of the
following list, with coincident members counted only once:
\begin{equation}
 0,\ E,\ K_n,\ V,
 \qquad A_{i+1},\ K_i
 \quad\text{for each }0\leq i<n\text{ with }\beta_i=0.
 \label{eq:ivs-complete-list}
\end{equation}
The coordinates \(x_i,\ldots,x_n\) give an isomorphism
\(K_i\simeq k^{n+1-i}\). Its inverse is the backward recurrence
\begin{equation}
 x_{j-1}=-\mu_jx_j-\beta_jx_{j+1}\quad(j=i,i-1,\ldots,0),
 \label{eq:ivs-kernel-recurrence}
\end{equation}
where the last summand is absent for \(j=n\).
In particular, \(\dim K_i=n+1-i\) and \(K_n\) is a line.
For every field extension \(k\subset k'\), the displayed
coordinate isomorphisms identify \(K_i\otimes_k k'\) with the
kernel intersection defined over \(k'\); the analogous basis
maps identify \(A_i\otimes_k k'\) with the corresponding tail.
These maps carry the whole list to the whole list over \(k'\).
\end{theorem}

\begin{theorem}[Boundary coordinate and the irreducibility criterion]
\label{thm:ivs-irreducibility}
There is a unique vector \(u\in K_n\) with \(a_n\)-coordinate
one. Its coordinates satisfy
\begin{equation}
 u_n=1,\qquad u_{n-1}=-\mu_n,\qquad
 u_{i-1}=-\mu_i u_i-\beta_i u_{i+1}\quad(0\leq i<n).
 \label{eq:ivs-boundary-vector}
\end{equation}
The matrix \(C=(\varphi_i(a_j))_{0\leq i,j\leq n}\) has
diagonal \(\mu_i\), subdiagonal one and superdiagonal
\(\beta_i\). With \(\rho=u_{-1}\), we have
\begin{equation}
 \rho=(-1)^{n+1}\det C,
 \qquad
 V\text{ is irreducible} 
 \Longleftrightarrow 
 \rho\ne0\text{ and every }\beta_i\ne0.
 \label{eq:ivs-irreducibility}
\end{equation}
Here irreducible means that its only invariant subspaces are
\(0\) and \(V\).

For the reflection specialization \(\mu_i=-2\), we have
\(\rho=L_{n+1}(\beta_0,\ldots,\beta_{n-1})\), with the
continuant convention of Theorem~\ref{awc:thm-weighted-continuants}.
In characteristic two with every \(\beta_i\ne0\), the polar
radical on \(V\) is a one-dimensional fixed line for even
\(n\), and is zero for odd \(n\). In the even case its
isomorphism with \(k\) sends \(t\) to \(tu\); the inverse
is the \(a_n\)-coordinate.

Over \(k=\mathbb F_2[\zeta]/(\zeta^2+\zeta+1)\), the
choice \(n=2\), \(\beta_0=1\), \(\beta_1=\zeta\),
\(\mu_i=0\) gives a smooth projective quadric whose ambient
representation on \(V\) has the proper fixed line
\(k(\zeta a_0+a_2)\).
\end{theorem}
~~~~

**Evidence**

~~~~text
\section{Invariant subspaces, their coincidences and irreducibility}
\label{sec:ivs-invariants}

We work over a field \(k\), with \(n\geq1\), and put
\[
 E=ka_{-1}\oplus ka_0\oplus\cdots\oplus ka_n,
 \qquad V=ka_0\oplus\cdots\oplus ka_n.
\]
We choose \(\mu_0,\ldots,\mu_n\) and
\(\beta_0,\ldots,\beta_{n-1}\) in \(k\), with
\(1+\mu_i\ne0\) for every \(i\). The functionals and operators
are specified on the displayed basis by
\begin{equation}
 \begin{aligned}
 \varphi_i(a_{i-1})&=1,&
 \varphi_i(a_i)&=\mu_i,&
 \varphi_i(a_{i+1})&=\beta_i\quad(i<n),\\
 \varphi_i(a_j)&=0\quad(j\notin\{i-1,i,i+1\}),&
 \tau_i&=I_E+a_i\varphi_i .
 \end{aligned}
 \label{eq:ivs-data}
\end{equation}
For \(i=n\), there is no value on \(a_{n+1}\).
We use the subspaces
\begin{equation}
 A_i=\langle a_i,\ldots,a_n\rangle\quad(0\leq i\leq n),
 \quad A_{n+1}=0,\quad
 K_i=\bigcap_{j=0}^{i}\ker\varphi_j\quad(0\leq i\leq n).
 \label{eq:ivs-subspaces}
\end{equation}
Thus \(A_0=V\); we also put \(K_{-1}=E\).
Every assertion below concerns simultaneous invariance under all
the \(\tau_i\). The sources are cote~72, physical pages~80--83,
with the earlier coordinate conventions on physical pages~4,
19 and~58--59 \cite{GrothCote72}.

\begin{theorem}[Complete list of invariant subspaces]
\label{thm:ivs-classification}
The invariant subspaces of \(E\) are exactly the members of the
following list, with coincident members counted only once:
\begin{equation}
 0,\ E,\ K_n,\ V,
 \qquad A_{i+1},\ K_i
 \quad\text{for each }0\leq i<n\text{ with }\beta_i=0.
 \label{eq:ivs-complete-list}
\end{equation}
The coordinates \(x_i,\ldots,x_n\) give an isomorphism
\(K_i\simeq k^{n+1-i}\). Its inverse is the backward recurrence
\begin{equation}
 x_{j-1}=-\mu_jx_j-\beta_jx_{j+1}\quad(j=i,i-1,\ldots,0),
 \label{eq:ivs-kernel-recurrence}
\end{equation}
where the last summand is absent for \(j=n\).
In particular, \(\dim K_i=n+1-i\) and \(K_n\) is a line.
For every field extension \(k\subset k'\), the displayed
coordinate isomorphisms identify \(K_i\otimes_k k'\) with the
kernel intersection defined over \(k'\); the analogous basis
maps identify \(A_i\otimes_k k'\) with the corresponding tail.
These maps carry the whole list to the whole list over \(k'\).
\end{theorem}

\begin{theorem}[Boundary coordinate and the irreducibility criterion]
\label{thm:ivs-irreducibility}
There is a unique vector \(u\in K_n\) with \(a_n\)-coordinate
one. Its coordinates satisfy
\begin{equation}
 u_n=1,\qquad u_{n-1}=-\mu_n,\qquad
 u_{i-1}=-\mu_i u_i-\beta_i u_{i+1}\quad(0\leq i<n).
 \label{eq:ivs-boundary-vector}
\end{equation}
The matrix \(C=(\varphi_i(a_j))_{0\leq i,j\leq n}\) has
diagonal \(\mu_i\), subdiagonal one and superdiagonal
\(\beta_i\). With \(\rho=u_{-1}\), we have
\begin{equation}
 \rho=(-1)^{n+1}\det C,
 \qquad
 V\text{ is irreducible} 
 \Longleftrightarrow 
 \rho\ne0\text{ and every }\beta_i\ne0.
 \label{eq:ivs-irreducibility}
\end{equation}
Here irreducible means that its only invariant subspaces are
\(0\) and \(V\).

For the reflection specialization \(\mu_i=-2\), we have
\(\rho=L_{n+1}(\beta_0,\ldots,\beta_{n-1})\), with the
continuant convention of Theorem~\ref{awc:thm-weighted-continuants}.
In characteristic two with every \(\beta_i\ne0\), the polar
radical on \(V\) is a one-dimensional fixed line for even
\(n\), and is zero for odd \(n\). In the even case its
isomorphism with \(k\) sends \(t\) to \(tu\); the inverse
is the \(a_n\)-coordinate.

Over \(k=\mathbb F_2[\zeta]/(\zeta^2+\zeta+1)\), the
choice \(n=2\), \(\beta_0=1\), \(\beta_1=\zeta\),
\(\mu_i=0\) gives a smooth projective quadric whose ambient
representation on \(V\) has the proper fixed line
\(k(\zeta a_0+a_2)\).
\end{theorem}

\label{sec:ivs-source-irreducibility}
For Original306, the first assertion on physical83 explicitly
requires both \(\rho\ne0\) and all \(\beta_i\ne0\).
A crossed formulation on physical81 also contains
\(\rho\ne0\). We preserve this source credit. The supplied
historical index summarizes the page as omitting \(\rho\);
that summary does not describe the actual opening statement
on physical83 \cite{PriorInfinityIrreducibilityC7}.
Theorem~\ref{thm:ivs-irreducibility} proves the written criterion
and the exact boundary-coordinate interpretation of \(\rho\).

The parenthetical smoothness formulation on physical83 assigns
the characteristic-two restriction to odd \(n\).
The displayed polar matrix in
\eqref{eq:ivs-polar-matrix} has size \(n+1\), and the proved
matching calculation shows a one-dimensional radical for even
\(n\), when every \(\beta_i\ne0\). For odd \(n\), the
unique perfect matching gives the nonzero determinant
\(\beta_0\beta_2\cdots\beta_{n-1}\).
The explicit \(\mathbb F_4\) example in the theorem has a
smooth quadric, a nonzero polar radical and a proper fixed line
for the same operators. Its coordinate equations prove each
property and its relation to the irreducibility criterion.
~~~~

**Scope**

~~~~text
What still holds: Source83 already has the proved irreducibility criterion, which is credited. Boundary determinant, reflection specialization, polar maps, corrected characteristic-two parity, and explicit smooth \(\mathbb F_4\) example proved. False-as-stated status refers to the source parity formulation, not to the already correct criterion.
~~~~

**Attribution**  
Separate image clocks not captured. Hua68.2/68.3 complete statements and supplied proof prose, exclusions349 and declaration430 read at the same bounded scope; Check events recorded: independent re-proof; targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C72-ORIGINAL306-C7-6
