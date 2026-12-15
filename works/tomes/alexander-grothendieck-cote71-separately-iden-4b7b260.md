# Alexander Grothendieck, cote71; separately identified supplied assessment and human continuant scope

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## T4-IV-SF-C71-SF_THREE_REGIONS

**Documented** · boundary interpretation and exact regular-closed support repair

Cote71 physical12 and enlarged lower portion; no full local transcript found

*Version*  
Complete originalPDF and supplied72 transcripts; both small inequality readings and prior source corrections retained

**Reading or claim**

~~~~text
\subsubsection*{The boundary notation and the recoverable support}
\label{trc:sf-three-regions}

We read the complete original cote71, physical12, and an
enlarged rendering of its lower portion. No complete
local French transcript of this leaf was found
\cite{Grothendieck71ThreeRegionsC7}.
The dot notation on that page denotes boundary: the
displayed equalities identify the dotted \(U\) with
\(B\cup C\) and the dotted \(W\) with \(B\cup B'\).
The lower support condition is consequently
\(C\cap\partial K=\varnothing\).
The second relative-closure line has the written
\(W_K\) symbol noted by the earlier supplied assessment
\cite{PriorThreeRegionsC7}. We preserve that reading.

Theorem~\ref{trc:thm-three-regions} defines the two
relative open variables \(A,A'\) explicitly. Under
the renaming \(U_K\mapsto A\), \(U_K'\mapsto A'\),
with the inverse renaming \(A\mapsto U_K\),
\(A'\mapsto U_K'\), its two relative closure equations
are the stated complementary pair. The regular-closed
condition on \(K\) makes the ambient interior dense
in that support. The proof uses this density to
establish both inverse constructions and every
six-region identity, with each union carrying the
subspace topology in \(X\).

The counterexample \(K=\{0\}\subset\mathbb R\),
\(A=K\), \(A'=\varnothing\), is already supplied by
the earlier assessment. We verify its relative
closure equations, its empty common boundary,
the two empty recovered interiors, and the failure
of regular openness of \(\mathbb R\setminus\{0\}\).
The comparison therefore retains the prior counterexample's
credit while supplying the complete reconstruction
and both composites.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The boundary notation and the recoverable support}
\label{trc:sf-three-regions}

We read the complete original cote71, physical12, and an
enlarged rendering of its lower portion. No complete
local French transcript of this leaf was found
\cite{Grothendieck71ThreeRegionsC7}.
The dot notation on that page denotes boundary: the
displayed equalities identify the dotted \(U\) with
\(B\cup C\) and the dotted \(W\) with \(B\cup B'\).
The lower support condition is consequently
\(C\cap\partial K=\varnothing\).
The second relative-closure line has the written
\(W_K\) symbol noted by the earlier supplied assessment
\cite{PriorThreeRegionsC7}. We preserve that reading.

Theorem~\ref{trc:thm-three-regions} defines the two
relative open variables \(A,A'\) explicitly. Under
the renaming \(U_K\mapsto A\), \(U_K'\mapsto A'\),
with the inverse renaming \(A\mapsto U_K\),
\(A'\mapsto U_K'\), its two relative closure equations
are the stated complementary pair. The regular-closed
condition on \(K\) makes the ambient interior dense
in that support. The proof uses this density to
establish both inverse constructions and every
six-region identity, with each union carrying the
subspace topology in \(X\).

The counterexample \(K=\{0\}\subset\mathbb R\),
\(A=K\), \(A'=\varnothing\), is already supplied by
the earlier assessment. We verify its relative
closure equations, its empty common boundary,
the two empty recovered interiors, and the failure
of regular openness of \(\mathbb R\setminus\{0\}\).
The comparison therefore retains the prior counterexample's
credit while supplying the complete reconstruction
and both composites.

For an open subset \(O\) of a topological space \(X\), we write
\(\partial O=\overline O\setminus O\). For a closed subset \(K\)
we write \(\partial K=K\setminus\operatorname{Int}_XK\).
A set is regular open when it equals the interior of its
closure. A closed set is regular closed when it equals the
closure of its interior. All closures without a superscript
are taken in \(X\).
In the displayed disjoint unions, \(\amalg\) records disjointness
of subsets of \(X\); each union carries its subspace topology in \(X\).

\begin{theorem}[The two inverse three-region constructions]
\label{trc:thm-three-regions}
For every topological space \(X\), let \(\mathcal T(X)\) be the
set of ordered triples \((U,U',W)\) of pairwise disjoint
regular open subsets with dense union and
\[
 \overline U\cap\overline{U'}\cap\overline W=\varnothing.
\]
Let \(\mathcal K(X)\) be the set of triples \((K,A,A')\), where
\(K\) is regular closed, \(A,A'\) are open in \(K\), and
\[
 \begin{gathered}
 \overline A^{\,K}=K\setminus A',\qquad
 \overline{A'}^{\,K}=K\setminus A,\\
 C=\overline A^{\,K}\cap\overline{A'}^{\,K},\qquad
 C\cap\partial K=\varnothing .
 \end{gathered}
\]
There are inverse bijections
\[
 \begin{aligned}
 F:\mathcal T(X)&\longrightarrow\mathcal K(X),\\
 (U,U',W)&\longmapsto
 (X\setminus W,\ (X\setminus W)\setminus\overline{U'},\
                    (X\setminus W)\setminus\overline U),\\
 G:\mathcal K(X)&\longrightarrow\mathcal T(X),\\
 (K,A,A')&\longmapsto
 (\operatorname{Int}_XA,\operatorname{Int}_XA',X\setminus K).
 \end{aligned}
\]
They commute with direct images under homeomorphisms of
the underlying space.

For corresponding data set
\(B=\overline U\cap\overline W\) and
\(B'=\overline{U'}\cap\overline W\).
Then \(U,U',W,B,B',C\) form a partition of \(X\), with
\[
 \begin{gathered}
 A=U\amalg B,\qquad A'=U'\amalg B',\\
 \overline U=U\amalg B\amalg C,\qquad
 \overline{U'}=U'\amalg B'\amalg C,\\
 \overline W=W\amalg B\amalg B',\\
 K=\overline{U\cup U'},\qquad
 \operatorname{Int}_XK=U\amalg U'\amalg C,\\
 \partial U=B\amalg C,\qquad
 \partial U'=B'\amalg C,\qquad
 \partial W=B\amalg B'.
 \end{gathered}
\]
In the definition of \(\mathcal T(X)\), regular openness may
equivalently be expressed by the three boundary inclusions
\[
 \begin{gathered}
 \partial U\subseteq\overline{U'\cup W},\qquad
 \partial U'\subseteq\overline{U\cup W},\\
 \partial W\subseteq\overline{U\cup U'} .
 \end{gathered}
\]
No separation axiom on \(X\) is required.
\end{theorem}
~~~~

**Evidence**

~~~~text
For an open subset \(O\) of a topological space \(X\), we write
\(\partial O=\overline O\setminus O\). For a closed subset \(K\)
we write \(\partial K=K\setminus\operatorname{Int}_XK\).
A set is regular open when it equals the interior of its
closure. A closed set is regular closed when it equals the
closure of its interior. All closures without a superscript
are taken in \(X\).
In the displayed disjoint unions, \(\amalg\) records disjointness
of subsets of \(X\); each union carries its subspace topology in \(X\).

\begin{theorem}[The two inverse three-region constructions]
\label{trc:thm-three-regions}
For every topological space \(X\), let \(\mathcal T(X)\) be the
set of ordered triples \((U,U',W)\) of pairwise disjoint
regular open subsets with dense union and
\[
 \overline U\cap\overline{U'}\cap\overline W=\varnothing.
\]
Let \(\mathcal K(X)\) be the set of triples \((K,A,A')\), where
\(K\) is regular closed, \(A,A'\) are open in \(K\), and
\[
 \begin{gathered}
 \overline A^{\,K}=K\setminus A',\qquad
 \overline{A'}^{\,K}=K\setminus A,\\
 C=\overline A^{\,K}\cap\overline{A'}^{\,K},\qquad
 C\cap\partial K=\varnothing .
 \end{gathered}
\]
There are inverse bijections
\[
 \begin{aligned}
 F:\mathcal T(X)&\longrightarrow\mathcal K(X),\\
 (U,U',W)&\longmapsto
 (X\setminus W,\ (X\setminus W)\setminus\overline{U'},\
                    (X\setminus W)\setminus\overline U),\\
 G:\mathcal K(X)&\longrightarrow\mathcal T(X),\\
 (K,A,A')&\longmapsto
 (\operatorname{Int}_XA,\operatorname{Int}_XA',X\setminus K).
 \end{aligned}
\]
They commute with direct images under homeomorphisms of
the underlying space.

For corresponding data set
\(B=\overline U\cap\overline W\) and
\(B'=\overline{U'}\cap\overline W\).
Then \(U,U',W,B,B',C\) form a partition of \(X\), with
\[
 \begin{gathered}
 A=U\amalg B,\qquad A'=U'\amalg B',\\
 \overline U=U\amalg B\amalg C,\qquad
 \overline{U'}=U'\amalg B'\amalg C,\\
 \overline W=W\amalg B\amalg B',\\
 K=\overline{U\cup U'},\qquad
 \operatorname{Int}_XK=U\amalg U'\amalg C,\\
 \partial U=B\amalg C,\qquad
 \partial U'=B'\amalg C,\qquad
 \partial W=B\amalg B'.
 \end{gathered}
\]
In the definition of \(\mathcal T(X)\), regular openness may
equivalently be expressed by the three boundary inclusions
\[
 \begin{gathered}
 \partial U\subseteq\overline{U'\cup W},\qquad
 \partial U'\subseteq\overline{U\cup W},\\
 \partial W\subseteq\overline{U\cup U'} .
 \end{gathered}
\]
No separation axiom on \(X\) is required.
\end{theorem}
~~~~

**Scope**  
What still holds: The written arbitrary-closed support recovery is false as stated, as shown by its previously recorded singleton example. The exact theorem proves both region/support inverse constructions on regular-closed support data in every topological space, all six-region identities and homeomorphism naturality. Displayed disjoint unions are subset identities with ambient subspace topology.

**Attribution**  
No full local71/12 French file was found. Historical checks71/checks72, check72.py and check72.json were not opened or executed. Check events recorded: independent re-proof; targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C71-SF\_THREE\_REGIONS
