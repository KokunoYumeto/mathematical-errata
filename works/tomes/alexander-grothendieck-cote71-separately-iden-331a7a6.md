# Alexander Grothendieck, cote71; separately identified supplied dossier

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented · 1 rejected · 2 unresolved

## T4-IV-SF-C71-ORIGINAL266

**Documented** · complete explicitly specified local-gluing construction

Physical8/archive7

*Version*  
Complete48-page original PDF; exact documentary and historical date limits retained

**Reading or claim**

~~~~text
\subsubsection*{The explicit local gluing and the unresolved primes}
\label{cgl:sf-local-gluing}
Cote 71, physical page 8, archive page 7, begins with a closed $K$,
pairwise disjoint relatively open subsets covering its frontier, and
$C_i=\overline{U_i}\setminus U_i$. It visibly adds the condition that
$C_i$ lie in the closure of $K\setminus\overline{U_i}$. It then writes
local pieces $X_i$, closure and interior identities, and a decomposition
of each $X_i$ from $\overline W\cap X_i$ and $\overline{U_i}$ along
$B_i$. The final sentence begins the amalgamated sum and breaks off
\cite{Grothendieck71LocalGluingC7}.

The primes, several overwritten indices and the second symbol in the
sentence about complementary open subsets remain uncertain. The earlier
dossier also records uncertainty in a prime or $q$-like glyph, a quantifier
and cancelled indices, despite more definite choices in its supplied TeX
\cite{PriorLocalGluingFragmentC7}. That TeX file was not locally available
and is not claimed to have been read. The current images and enlarged
regions do not authorize homogenizing those stages into a definite
literal sentence.

Theorem~\ref{cgl:thm-local-cut-gluing} explicitly defines
$U_i'=K\setminus\overline{U_i}$ and retains the visible condition
$C_i\subset\overline{U_i'}$. With precisely these definitions it proves
all local identities and both quotient homeomorphisms. Its maps identify
the open gluing with the closed-piece construction on physical page 6.
The counterexample following the proof gives the exact failed interior
identity after the regularity condition is removed. No statement about
arbitrary continuous pullbacks of closure or the source's unspecified
shrinking operation is inferred.

The complete proofs, representative maps, inverse maps and the explicit
counterexample in this reader formulation are by GPT-6 Astra (OpenAI),
ChatGPT Pro mode. Grothendieck's construction and self-flagged limits,
the supplied earlier textual judgments, and the present completion have
the separate scopes just described.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The explicit local gluing and the unresolved primes}
\label{cgl:sf-local-gluing}
Cote 71, physical page 8, archive page 7, begins with a closed $K$,
pairwise disjoint relatively open subsets covering its frontier, and
$C_i=\overline{U_i}\setminus U_i$. It visibly adds the condition that
$C_i$ lie in the closure of $K\setminus\overline{U_i}$. It then writes
local pieces $X_i$, closure and interior identities, and a decomposition
of each $X_i$ from $\overline W\cap X_i$ and $\overline{U_i}$ along
$B_i$. The final sentence begins the amalgamated sum and breaks off
\cite{Grothendieck71LocalGluingC7}.

The primes, several overwritten indices and the second symbol in the
sentence about complementary open subsets remain uncertain. The earlier
dossier also records uncertainty in a prime or $q$-like glyph, a quantifier
and cancelled indices, despite more definite choices in its supplied TeX
\cite{PriorLocalGluingFragmentC7}. That TeX file was not locally available
and is not claimed to have been read. The current images and enlarged
regions do not authorize homogenizing those stages into a definite
literal sentence.

Theorem~\ref{cgl:thm-local-cut-gluing} explicitly defines
$U_i'=K\setminus\overline{U_i}$ and retains the visible condition
$C_i\subset\overline{U_i'}$. With precisely these definitions it proves
all local identities and both quotient homeomorphisms. Its maps identify
the open gluing with the closed-piece construction on physical page 6.
The counterexample following the proof gives the exact failed interior
identity after the regularity condition is removed. No statement about
arbitrary continuous pullbacks of closure or the source's unspecified
shrinking operation is inferred.

The complete proofs, representative maps, inverse maps and the explicit
counterexample in this reader formulation are by GPT-6 Astra (OpenAI),
ChatGPT Pro mode. Grothendieck's construction and self-flagged limits,
the supplied earlier textual judgments, and the present completion have
the separate scopes just described.

\subsection{The two explicit topological quotients}

The following construction supplies the local gluing maps requested in
the surviving fragment. Every complement used in the statement is
defined explicitly. In particular, its symbol $U_i'$ means the complement
of $\overline{U_i}$ in $K$; this definition is not a silent decision about
an overwritten prime in the source. Closures below are taken in $X$.
For subsets of the closed subspace $K$, they equal closures in $K$.

\begin{theorem}[Local pieces and the two gluing quotients]
\label{cgl:thm-local-cut-gluing}
Let $X$ be a topological space, let $K\subset X$ be closed, and let
$(U_i)_{i\in I}$ be a possibly empty family of pairwise disjoint relatively
open subsets of $K$. Suppose that
\[
 \partial_XK\subset\bigcup_{i\in I}U_i.
\]
Define
\begin{align}
 W&=X\setminus K,&
 C_i&=\overline{U_i}\setminus U_i,&
 U_i'&=K\setminus\overline{U_i},\\
 B_i&=\partial_XK\cap U_i,&
 X_i&=W\cup\overline{U_i}=X\setminus U_i'.
 \label{cgl:eq-definitions}
\end{align}
Assume the explicit regularity condition
\begin{equation}
 C_i\subset\overline{U_i'}\qquad(i\in I).
 \label{cgl:eq-regularity}
\end{equation}
Then the following statements hold.

The $B_i$ form a disjoint clopen partition of $\partial_XK$, and
\begin{align}
 \partial_XK\cap\overline{U_i}&=B_i,&
 C_i&\subset\operatorname{Int}_XK,\\
 \overline{U_i'}&=K\setminus U_i,&
 \operatorname{Int}_X X_i&=W\cup U_i=X_i\setminus C_i,\\
 \overline{X_i}&=X_i\cup(\partial_XK\setminus B_i).
 \label{cgl:eq-closures}
\end{align}
In particular $X_i$ is locally closed. Its two closed subspaces
$W\cup B_i$ and $\overline{U_i}$ cover it and meet in $B_i$;
$W\cup B_i$ is also open in $\overline W$.

Give each of the following sets its indicated quotient topology:
\begin{align}
 Z&=(W\amalg\coprod_{i\in I}X_i)/
           \{w\sim(w,i):w\in W\},\\
 Y&=(\overline W\amalg\coprod_{i\in I}\overline{U_i})/
           \{b\sim(b,i):b\in B_i\}.
 \label{cgl:eq-quotients}
\end{align}
There are canonical inverse homeomorphisms
\begin{equation}
 H:Y\longrightarrow Z,\qquad J:Z\longrightarrow Y.
 \label{cgl:eq-comparison}
\end{equation}
They are the identity on the common $W$ and on each labeled copy of
$\overline{U_i}$. On a point of $\partial K$ in the $\overline W$
summand, $H$ uses the unique label $i$ for which the point lies in $B_i$.
Each $X_i\to Z$ and $W\to Z$ is an open embedding; each
$\overline{U_i}\to Z$ and $\overline W\to Z$ is a closed embedding.

The inclusions in $X$ induce a continuous map $p:Z\to X$. Away from
the disjoint copies of the $C_i$, this map is a local homeomorphism.
At a point of the copy of $C_i$, its open neighborhood
$X_i\cap\operatorname{Int}K$ maps as the closed inclusion
\[
 \overline{U_i}\cap\operatorname{Int}K
       \lhook\joinrel\longrightarrow\operatorname{Int}K.
\]
The fiber over $x\in W$ is a singleton. For $x\in K$ the map
\[
 \{i\in I:x\in\overline{U_i}\}\longrightarrow p^{-1}(x),
 \qquad i\longmapsto[(x,i)]
\]
is a bijection, with inverse the retained label.

For every topological space $T$, restriction is a bijection from
continuous maps $Y\to T$ to continuous maps $\overline W\to T$ and
$\overline{U_i}\to T$ that agree on every $B_i$. Its inverse is the
induced map on quotient classes. These maps, their inverse comparison,
and their local descriptions commute with the morphisms and open
restrictions specified in the proof.
\end{theorem}
~~~~

**Evidence**

~~~~text
\subsection{The two explicit topological quotients}

The following construction supplies the local gluing maps requested in
the surviving fragment. Every complement used in the statement is
defined explicitly. In particular, its symbol $U_i'$ means the complement
of $\overline{U_i}$ in $K$; this definition is not a silent decision about
an overwritten prime in the source. Closures below are taken in $X$.
For subsets of the closed subspace $K$, they equal closures in $K$.

\begin{theorem}[Local pieces and the two gluing quotients]
\label{cgl:thm-local-cut-gluing}
Let $X$ be a topological space, let $K\subset X$ be closed, and let
$(U_i)_{i\in I}$ be a possibly empty family of pairwise disjoint relatively
open subsets of $K$. Suppose that
\[
 \partial_XK\subset\bigcup_{i\in I}U_i.
\]
Define
\begin{align}
 W&=X\setminus K,&
 C_i&=\overline{U_i}\setminus U_i,&
 U_i'&=K\setminus\overline{U_i},\\
 B_i&=\partial_XK\cap U_i,&
 X_i&=W\cup\overline{U_i}=X\setminus U_i'.
 \label{cgl:eq-definitions}
\end{align}
Assume the explicit regularity condition
\begin{equation}
 C_i\subset\overline{U_i'}\qquad(i\in I).
 \label{cgl:eq-regularity}
\end{equation}
Then the following statements hold.

The $B_i$ form a disjoint clopen partition of $\partial_XK$, and
\begin{align}
 \partial_XK\cap\overline{U_i}&=B_i,&
 C_i&\subset\operatorname{Int}_XK,\\
 \overline{U_i'}&=K\setminus U_i,&
 \operatorname{Int}_X X_i&=W\cup U_i=X_i\setminus C_i,\\
 \overline{X_i}&=X_i\cup(\partial_XK\setminus B_i).
 \label{cgl:eq-closures}
\end{align}
In particular $X_i$ is locally closed. Its two closed subspaces
$W\cup B_i$ and $\overline{U_i}$ cover it and meet in $B_i$;
$W\cup B_i$ is also open in $\overline W$.

Give each of the following sets its indicated quotient topology:
\begin{align}
 Z&=(W\amalg\coprod_{i\in I}X_i)/
           \{w\sim(w,i):w\in W\},\\
 Y&=(\overline W\amalg\coprod_{i\in I}\overline{U_i})/
           \{b\sim(b,i):b\in B_i\}.
 \label{cgl:eq-quotients}
\end{align}
There are canonical inverse homeomorphisms
\begin{equation}
 H:Y\longrightarrow Z,\qquad J:Z\longrightarrow Y.
 \label{cgl:eq-comparison}
\end{equation}
They are the identity on the common $W$ and on each labeled copy of
$\overline{U_i}$. On a point of $\partial K$ in the $\overline W$
summand, $H$ uses the unique label $i$ for which the point lies in $B_i$.
Each $X_i\to Z$ and $W\to Z$ is an open embedding; each
$\overline{U_i}\to Z$ and $\overline W\to Z$ is a closed embedding.

The inclusions in $X$ induce a continuous map $p:Z\to X$. Away from
the disjoint copies of the $C_i$, this map is a local homeomorphism.
At a point of the copy of $C_i$, its open neighborhood
$X_i\cap\operatorname{Int}K$ maps as the closed inclusion
\[
 \overline{U_i}\cap\operatorname{Int}K
       \lhook\joinrel\longrightarrow\operatorname{Int}K.
\]
The fiber over $x\in W$ is a singleton. For $x\in K$ the map
\[
 \{i\in I:x\in\overline{U_i}\}\longrightarrow p^{-1}(x),
 \qquad i\longmapsto[(x,i)]
\]
is a bijection, with inverse the retained label.

For every topological space $T$, restriction is a bijection from
continuous maps $Y\to T$ to continuous maps $\overline W\to T$ and
$\overline{U_i}\to T$ that agree on every $B_i$. Its inverse is the
induced map on quotient classes. These maps, their inverse comparison,
and their local descriptions commute with the morphisms and open
restrictions specified in the proof.
\end{theorem}
~~~~

**Scope**  
What still holds: The explicitly defined local cut pieces, both gluing quotients, inverse homeomorphisms, local open/closed maps, exact fibres, covariance and open restriction are proved with the stated regularity condition. The source primes and the separate shrinking question remain unresolved; the induced maps between quotients are not assumed surjective.

**Attribution**  
No individual-image clock was captured. No full local71 transcript was found or read. Check events recorded: independent re-proof; targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C71-ORIGINAL266

## T4-IV-SF-C71-ORIGINAL262

**Unresolved** · literal union identities proved; intended geometry unselected

71 physical3/folio2

*Version*  
Complete primary PDF at recorded hash; precise historical assessment metadata retained

**Reading or claim**

~~~~text
\subsubsection*{The literal unions and the unselected geometrical repair}
\label{arc:sf-literal-unions}
Cote~71, physical page~3, printed page~2, displays the three unprimed
cyclic union equalities beside the primed arc and double-primed interior
notations
\citep{Grothendieck71C7,PriorThreeArcReadingC7}.
The complete sheet was read; its literal equalities are retained.
The diagonal-subset bijection on
p.~\pageref{arc:case-literal-unions} proves their exact consequence.
The supplied dossier records a reading question and says that the
final indices are decided; it does not license replacing them with
new indices. No intended Jordan decomposition is selected by the
literal set equations, so the geometrical reconstruction remains
undecided.

The present integral substitution, typed repairs and bounded inverse-map
calculations are by GPT-6 Astra (OpenAI), ChatGPT Pro mode. We retain
Grothendieck's source assertions, his own deletion, and the supplied
dossier's earlier assessments with their exact scopes.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The literal unions and the unselected geometrical repair}
\label{arc:sf-literal-unions}
Cote~71, physical page~3, printed page~2, displays the three unprimed
cyclic union equalities beside the primed arc and double-primed interior
notations
\citep{Grothendieck71C7,PriorThreeArcReadingC7}.
The complete sheet was read; its literal equalities are retained.
The diagonal-subset bijection on
p.~\pageref{arc:case-literal-unions} proves their exact consequence.
The supplied dossier records a reading question and says that the
final indices are decided; it does not license replacing them with
new indices. No intended Jordan decomposition is selected by the
literal set equations, so the geometrical reconstruction remains
undecided.

The present integral substitution, typed repairs and bounded inverse-map
calculations are by GPT-6 Astra (OpenAI), ChatGPT Pro mode. We retain
Grothendieck's source assertions, his own deletion, and the supplied
dossier's earlier assessments with their exact scopes.

\section{The literal three-arc equalities}
\label{arc:case-literal-unions}

The three-arc sheet places unprimed unions beside primed arcs and
double-primed arc interiors
\cite[physical page 3, printed page 2]{Grothendieck71C7}.
We retain its printed cyclic equalities:
\[
 \Gamma_1=\Gamma_2\cup\Gamma_3,\qquad
 \Gamma_2=\Gamma_3\cup\Gamma_1,\qquad
 \Gamma_3=\Gamma_1\cup\Gamma_2 .
\]
Their literal set-theoretic consequence is complete. For any ambient
set \(S\), let \(\mathcal C(S)\) be the set of triples of subsets
satisfying these equations. The maps
\[
 \mathcal C(S)\longrightarrow\mathcal P(S),\quad
 (\Gamma_1,\Gamma_2,\Gamma_3)\longmapsto\Gamma_1,
 \qquad
 D\longmapsto(D,D,D)
\]
are inverse bijections. The first equation gives
\(\Gamma_2,\Gamma_3\subseteq\Gamma_1\); the second gives
\(\Gamma_1\subseteq\Gamma_2\), and the third gives
\(\Gamma_1\subseteq\Gamma_3\). Thus all three sets are equal.
Conversely a diagonal triple satisfies the three unions. The two
composites are therefore the identity, with no topological assumption.

For a map of ambient sets \(f:S\to S'\), taking inverse images
commutes with these two maps, since inverse image preserves unions
and the three equal entries. Direct image commutes as well, by the
same union identity. These are the exact natural comparisons of
the literal solution sets.

The dossier records this reading question and warns against silently
changing its decided indices
\cite{PriorThreeArcReadingC7}. The preceding bijection settles the
literal equations. It does not select a replacement system involving
the separately written primed and double-primed symbols. We retain
the intended geometrical reconstruction as unresolved; no Jordan
decomposition or emendation of the final indices is asserted here.
~~~~

**Evidence**

~~~~text
\section{The literal three-arc equalities}
\label{arc:case-literal-unions}

The three-arc sheet places unprimed unions beside primed arcs and
double-primed arc interiors
\cite[physical page 3, printed page 2]{Grothendieck71C7}.
We retain its printed cyclic equalities:
\[
 \Gamma_1=\Gamma_2\cup\Gamma_3,\qquad
 \Gamma_2=\Gamma_3\cup\Gamma_1,\qquad
 \Gamma_3=\Gamma_1\cup\Gamma_2 .
\]
Their literal set-theoretic consequence is complete. For any ambient
set \(S\), let \(\mathcal C(S)\) be the set of triples of subsets
satisfying these equations. The maps
\[
 \mathcal C(S)\longrightarrow\mathcal P(S),\quad
 (\Gamma_1,\Gamma_2,\Gamma_3)\longmapsto\Gamma_1,
 \qquad
 D\longmapsto(D,D,D)
\]
are inverse bijections. The first equation gives
\(\Gamma_2,\Gamma_3\subseteq\Gamma_1\); the second gives
\(\Gamma_1\subseteq\Gamma_2\), and the third gives
\(\Gamma_1\subseteq\Gamma_3\). Thus all three sets are equal.
Conversely a diagonal triple satisfies the three unions. The two
composites are therefore the identity, with no topological assumption.

For a map of ambient sets \(f:S\to S'\), taking inverse images
commutes with these two maps, since inverse image preserves unions
and the three equal entries. Direct image commutes as well, by the
same union identity. These are the exact natural comparisons of
the literal solution sets.

The dossier records this reading question and warns against silently
changing its decided indices
\cite{PriorThreeArcReadingC7}. The preceding bijection settles the
literal equations. It does not select a replacement system involving
the separately written primed and double-primed symbols. We retain
the intended geometrical reconstruction as unresolved; no Jordan
decomposition or emendation of the final indices is asserted here.
~~~~

**Scope**  
What still holds: The literal cyclic union equations have the proved diagonal-triple bijection and its inverse, with direct- and inverse-image naturality. The intended geometrical reconstruction remains undecided. No final indices or Jordan decomposition are supplied in its place.

**Attribution**  
No71 transcription was available or read. Whole sheet with literal cyclic unprimed unions, primed arcs/double-prime interior notation and drawing read. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C71-ORIGINAL262

## T4-IV-SF-C71-ORIGINAL264

**Unresolved** · unfinished shrinking question with proved boundary equivalence

Physical6/archive5

*Version*  
Complete48-page original PDF; exact documentary and historical date limits retained

**Reading or claim**

~~~~text
\subsubsection*{The shrinking map is still to be specified}
\label{cgl:sf-shrinking-question}
Cote 71, physical page 6, archive page 5, first draws the gluing of
$\overline W$ and the closed pieces $\overline{U_i}$ along $B_i$.
It describes the resulting map as locally a homeomorphism off the
$C_i$ and as a closed inclusion near their copies. These are exactly
the topological map types proved, with their neighborhoods and inverses
onto their images, in Theorem~\ref{cgl:thm-local-cut-gluing}
\cite{Grothendieck71LocalGluingC7}.

Its lower paragraph proposes replacing $K$ by a smaller $K^*$.
The margin asks to verify the precise statement. A restriction involving
$K\setminus K'$ is crossed out; the decorations on the replacement
$U_i'$ and the neighboring $K$ are not uniformly resolved in the image.
The final question asks whether the $C_i$ must lie in the interior of
$K$, equivalently avoid its frontier. The equivalence is proved in
\eqref{cgl:eq-boundary-condition}; in the fully defined theorem it
follows from the disjoint boundary cover.

The current text does not select an unprinted class of admissible
shrinks or a comparison between its quotient spaces. This preserves
the unfinished source question and the earlier dossier's stated limit
\cite{PriorCutShrinkingQuestionC7}. Neither that earlier reading verdict
nor the present boundary calculation is counted as a proof of shrinking
invariance.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The shrinking map is still to be specified}
\label{cgl:sf-shrinking-question}
Cote 71, physical page 6, archive page 5, first draws the gluing of
$\overline W$ and the closed pieces $\overline{U_i}$ along $B_i$.
It describes the resulting map as locally a homeomorphism off the
$C_i$ and as a closed inclusion near their copies. These are exactly
the topological map types proved, with their neighborhoods and inverses
onto their images, in Theorem~\ref{cgl:thm-local-cut-gluing}
\cite{Grothendieck71LocalGluingC7}.

Its lower paragraph proposes replacing $K$ by a smaller $K^*$.
The margin asks to verify the precise statement. A restriction involving
$K\setminus K'$ is crossed out; the decorations on the replacement
$U_i'$ and the neighboring $K$ are not uniformly resolved in the image.
The final question asks whether the $C_i$ must lie in the interior of
$K$, equivalently avoid its frontier. The equivalence is proved in
\eqref{cgl:eq-boundary-condition}; in the fully defined theorem it
follows from the disjoint boundary cover.

The current text does not select an unprinted class of admissible
shrinks or a comparison between its quotient spaces. This preserves
the unfinished source question and the earlier dossier's stated limit
\cite{PriorCutShrinkingQuestionC7}. Neither that earlier reading verdict
nor the present boundary calculation is counted as a proof of shrinking
invariance.

\subsection{The boundary condition and the cancelled diagram}
\label{cgl:case-boundary-condition}

Let $K$ be a closed subspace of a topological space $X$. With the usual
boundary and interior taken in $X$, there is an exact disjoint decomposition as sets
\[
 K=\operatorname{Int}_XK\amalg\partial_XK.
\]
Consequently, for every subset $C\subset K$,
\begin{equation}
 C\cap\partial_XK=\varnothing
 \quad\Longleftrightarrow\quad C\subset\operatorname{Int}_XK.
 \label{cgl:eq-boundary-condition}
\end{equation}
Indeed $\partial_XK=\overline K\setminus\operatorname{Int}_XK
=K\setminus\operatorname{Int}_XK$; each implication is the corresponding
inclusion into the other member of the disjoint decomposition. This also
covers $C=\varnothing$ and $K=\varnothing$.

This is the precise side condition asked about at the end of physical
page 6. That leaf also proposes an invariance under replacing $K$ by a
smaller closed set, and asks for its precise statement. Its changing
superscripts, deleted restrictions and unfinished qualification are
retained in the source discussion. No shrinking map or class of admissible
shrinks has been specified by that question alone, and no invariance
assertion is assigned to it here
\cite{Grothendieck71LocalGluingC7,PriorCutShrinkingQuestionC7}.
~~~~

**Evidence**

~~~~text
\subsection{The boundary condition and the cancelled diagram}
\label{cgl:case-boundary-condition}

Let $K$ be a closed subspace of a topological space $X$. With the usual
boundary and interior taken in $X$, there is an exact disjoint decomposition as sets
\[
 K=\operatorname{Int}_XK\amalg\partial_XK.
\]
Consequently, for every subset $C\subset K$,
\begin{equation}
 C\cap\partial_XK=\varnothing
 \quad\Longleftrightarrow\quad C\subset\operatorname{Int}_XK.
 \label{cgl:eq-boundary-condition}
\end{equation}
Indeed $\partial_XK=\overline K\setminus\operatorname{Int}_XK
=K\setminus\operatorname{Int}_XK$; each implication is the corresponding
inclusion into the other member of the disjoint decomposition. This also
covers $C=\varnothing$ and $K=\varnothing$.

This is the precise side condition asked about at the end of physical
page 6. That leaf also proposes an invariance under replacing $K$ by a
smaller closed set, and asks for its precise statement. Its changing
superscripts, deleted restrictions and unfinished qualification are
retained in the source discussion. No shrinking map or class of admissible
shrinks has been specified by that question alone, and no invariance
assertion is assigned to it here
\cite{Grothendieck71LocalGluingC7,PriorCutShrinkingQuestionC7}.
~~~~

**Scope**

~~~~text
What still holds: The exact closed-set boundary equivalence \(C\cap\partial_XK=\varnothing\Longleftrightarrow C\subset\operatorname{Int}_XK\) is proved, including empty cases. The source shrinking class, comparison map and invariance statement remain unspecified and undecided.
~~~~

**Attribution**  
No individual-image clock was captured. No full local71 transcript was found or read. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C71-ORIGINAL264

## T4-IV-SF-C71-ORIGINAL265

**Rejected** · withdrawn cancelled construction

Physical7/archive6

*Version*  
Complete48-page original PDF; exact documentary and historical date limits retained

> The review found grounds to keep the original reading. The proposal is included for reference.

**Reading or claim**

~~~~text
\subsubsection*{The cancelled flag-diagram attempt}
\label{cgl:sf-cancelled-diagram}
The complete image of cote 71, physical page 7, archive page 6, contains
an ordered-set construction, minimal-element data, several flag diagrams
and the expression $\pi_0(\Sigma_d)=D(d)$. Long cancellation strokes
cross the working sheet \cite{Grothendieck71LocalGluingC7}. The present
reading preserves that withdrawal and leaves its intermediate diagrams
without an asserted realization theorem.

The supplied item reports that two earlier readings recorded the
whole-sheet cancellation and that the supplied TeX represented it by
diagonal strokes \cite{PriorCancelledFlagDiagramC7}. That report is
retained as earlier evidence: the complete TeX file was not locally
available in the present run. The actual image was viewed. The difference
between a drawn cancellation and a deletion environment supplies no
mathematical proof and is not used to revive the withdrawn construction.
The reader disposition is on p.~\pageref{cgl:case-cancelled-diagram}.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The cancelled flag-diagram attempt}
\label{cgl:sf-cancelled-diagram}
The complete image of cote 71, physical page 7, archive page 6, contains
an ordered-set construction, minimal-element data, several flag diagrams
and the expression $\pi_0(\Sigma_d)=D(d)$. Long cancellation strokes
cross the working sheet \cite{Grothendieck71LocalGluingC7}. The present
reading preserves that withdrawal and leaves its intermediate diagrams
without an asserted realization theorem.

The supplied item reports that two earlier readings recorded the
whole-sheet cancellation and that the supplied TeX represented it by
diagonal strokes \cite{PriorCancelledFlagDiagramC7}. That report is
retained as earlier evidence: the complete TeX file was not locally
available in the present run. The actual image was viewed. The difference
between a drawn cancellation and a deletion environment supplies no
mathematical proof and is not used to revive the withdrawn construction.
The reader disposition is on p.~\pageref{cgl:case-cancelled-diagram}.

The next leaf attempts a construction from an ordered set, its minimal
elements and flag data; it includes an expression
$\pi_0(\Sigma_d)=D(d)$. Long cancellation strokes cross the sheet.
We retain that cancellation and its incomplete diagram as a documentary
disposition, with no asserted realization theorem
\cite{Grothendieck71LocalGluingC7,PriorCancelledFlagDiagramC7}.
\label{cgl:case-cancelled-diagram}
~~~~

**Evidence**

~~~~text
The next leaf attempts a construction from an ordered set, its minimal
elements and flag data; it includes an expression
$\pi_0(\Sigma_d)=D(d)$. Long cancellation strokes cross the sheet.
We retain that cancellation and its incomplete diagram as a documentary
disposition, with no asserted realization theorem
\cite{Grothendieck71LocalGluingC7,PriorCancelledFlagDiagramC7}.
\label{cgl:case-cancelled-diagram}
~~~~

**Scope**  
What still holds: Withdrawn working sheet: the visible whole-sheet cancellation and incomplete flag diagram are retained. No realization theorem is revived or assigned a mathematical truth status.

**Attribution**  
No individual-image clock was captured. No full local71 transcript was found or read. Check events recorded: carried as background without fault found. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C71-ORIGINAL265
