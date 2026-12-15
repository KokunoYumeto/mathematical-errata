# Alexander Grothendieck, cote72; separately identified supplied assessment and human continuant scope

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

4 documented

## T4-IV-SF-C72-SF_AMBIENT

**Documented** · ambient all-ring coefficient classification and exact restriction

Cote72 physical45,46,48,53; all45--53 context read

*Version*  
Complete originalPDF and supplied72 transcripts; both small inequality readings and prior source corrections retained

**Reading or claim**

~~~~text
\subsubsection*{The ambient quadratic and its two coefficient parameters}
\label{awc:sf-ambient}

We read all complete original images of cote72, physical45--53,
and their complete supplied French transcripts
\cite{Grothendieck72AmbientContinuantsC7}.
Physical45 characterizes the quadratic by invariance,
its zero value at \(s_0=a_{-1}\), and its value one at
\(a_0\). Physical46 and48 print the ambient quadratic and
its polar matrix. Theorem~\ref{awc:thm-ambient-invariants}
proves these assertions for every commutative base ring
and classifies all invariant quadratic polynomials:
\[
 Q=u x_{-1}^2+cq_E,\qquad
 (u,c)=\bigl(Q(a_{-1}),Q(a_0)\bigr).
\]
The predecessor coefficient \(1\) supplies the injective
polynomial multiplication used in the proof. Restriction
to the previously proved edge coefficient scheme is the
exact morphism \((u,c)\mapsto(c,0)\), with its displayed
kernel and section. Thus the comparison with the earlier
annihilator parameter is made by an actual coefficient map.

The supplied assessment already contains the ambient polynomial
and reports finite symbolic checks in several ranks
\cite{PriorAmbientQuadraticC7}. We have read its exact index
statement, not its historical proof, program or output.
The present all-rank proof and separate derivation have their
own records. No execution of the historical program, or
proof-assistant verification, is assigned to this work.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The ambient quadratic and its two coefficient parameters}
\label{awc:sf-ambient}

We read all complete original images of cote72, physical45--53,
and their complete supplied French transcripts
\cite{Grothendieck72AmbientContinuantsC7}.
Physical45 characterizes the quadratic by invariance,
its zero value at \(s_0=a_{-1}\), and its value one at
\(a_0\). Physical46 and48 print the ambient quadratic and
its polar matrix. Theorem~\ref{awc:thm-ambient-invariants}
proves these assertions for every commutative base ring
and classifies all invariant quadratic polynomials:
\[
 Q=u x_{-1}^2+cq_E,\qquad
 (u,c)=\bigl(Q(a_{-1}),Q(a_0)\bigr).
\]
The predecessor coefficient \(1\) supplies the injective
polynomial multiplication used in the proof. Restriction
to the previously proved edge coefficient scheme is the
exact morphism \((u,c)\mapsto(c,0)\), with its displayed
kernel and section. Thus the comparison with the earlier
annihilator parameter is made by an actual coefficient map.

The supplied assessment already contains the ambient polynomial
and reports finite symbolic checks in several ranks
\cite{PriorAmbientQuadraticC7}. We have read its exact index
statement, not its historical proof, program or output.
The present all-rank proof and separate derivation have their
own records. No execution of the historical program, or
proof-assistant verification, is assigned to this work.

Fix a commutative ring \(R\), an integer \(n\geq0\), and elements
\(\beta_0,\ldots,\beta_{n-1}\in R\). We put
\[
 E=Ra_{-1}\oplus\bigoplus_{i=0}^nRa_i,\qquad
 V=\bigoplus_{i=0}^nRa_i,\qquad
 q_0=1,\quad q_i=\prod_{k=0}^{i-1}\beta_k .
\]
The coordinates dual to the displayed basis are \(x_{-1},x_0,\ldots,x_n\).
For \(0\leq i\leq n\), we specify the functional \(\varphi_i\) by
\[
 \varphi_i(a_{i-1})=1,\qquad \varphi_i(a_i)=-2,\qquad
 \varphi_i(a_{i+1})=\beta_i\quad(i<n);
\]
its other coefficients are zero. We set \(\tau_i=1+a_i\varphi_i\).
These definitions include the coefficient
\(\varphi_0(a_{-1})=1\).

\begin{theorem}[The ambient invariant coefficient scheme]
\label{awc:thm-ambient-invariants}
Each \(\tau_i\) is an involution. Define
\[
 q_E(x)=\sum_{i=0}^n q_i x_i^2-x_{-1}x_0
                  -\sum_{i=0}^{n-1}q_{i+1}x_ix_{i+1}.
\]
For every \(R\)-algebra \(A\), the homogeneous quadratic polynomials on
\(E_A\) preserved by all the \(\tau_i\) are exactly
\[
 Q=u x_{-1}^2+cq_E,\qquad (u,c)\in A^2 .
\]
The inverse coefficient maps are
\[
 \begin{aligned}
 A^2&\longrightarrow\operatorname{InvQuad}(E_A),&
 (u,c)&\longmapsto ux_{-1}^2+cq_E,\\
 \operatorname{InvQuad}(E_A)&\longrightarrow A^2,&
 Q&\longmapsto\bigl(Q(a_{-1}),Q(a_0)\bigr).
 \end{aligned}
\]
They represent the coefficient functor by
\(\operatorname{Spec}R[u,c]\) and commute with every base change.
The equations \(Q(a_{-1})=0\), \(Q(a_0)=1\) select \(q_E\) uniquely.
The polar matrix of \(q_E\) has diagonal
\((0,2q_0,\ldots,2q_n)\), first adjacent entry \(-1\), and
subsequent adjacent entries \(-q_{i+1}\) between \(a_i,a_{i+1}\).

For \(n\geq1\), use the edge coefficient coordinates \((c,d)\) of
Theorem~\ref{qrd:thm-invariant-forms}. In these coordinates restriction
to \(V_A\) is precisely
\[
 (u,c)\longmapsto(c,0).
\]
Its image is the closed coefficient subfunctor \(d=0\), its kernel is
\(A x_{-1}^2\), and the section of its map onto that image is
\(c\mapsto cq_E\). These maps and the kernel description hold after
every \(R\)-algebra extension.
\end{theorem}
~~~~

**Evidence**

~~~~text
Fix a commutative ring \(R\), an integer \(n\geq0\), and elements
\(\beta_0,\ldots,\beta_{n-1}\in R\). We put
\[
 E=Ra_{-1}\oplus\bigoplus_{i=0}^nRa_i,\qquad
 V=\bigoplus_{i=0}^nRa_i,\qquad
 q_0=1,\quad q_i=\prod_{k=0}^{i-1}\beta_k .
\]
The coordinates dual to the displayed basis are \(x_{-1},x_0,\ldots,x_n\).
For \(0\leq i\leq n\), we specify the functional \(\varphi_i\) by
\[
 \varphi_i(a_{i-1})=1,\qquad \varphi_i(a_i)=-2,\qquad
 \varphi_i(a_{i+1})=\beta_i\quad(i<n);
\]
its other coefficients are zero. We set \(\tau_i=1+a_i\varphi_i\).
These definitions include the coefficient
\(\varphi_0(a_{-1})=1\).

\begin{theorem}[The ambient invariant coefficient scheme]
\label{awc:thm-ambient-invariants}
Each \(\tau_i\) is an involution. Define
\[
 q_E(x)=\sum_{i=0}^n q_i x_i^2-x_{-1}x_0
                  -\sum_{i=0}^{n-1}q_{i+1}x_ix_{i+1}.
\]
For every \(R\)-algebra \(A\), the homogeneous quadratic polynomials on
\(E_A\) preserved by all the \(\tau_i\) are exactly
\[
 Q=u x_{-1}^2+cq_E,\qquad (u,c)\in A^2 .
\]
The inverse coefficient maps are
\[
 \begin{aligned}
 A^2&\longrightarrow\operatorname{InvQuad}(E_A),&
 (u,c)&\longmapsto ux_{-1}^2+cq_E,\\
 \operatorname{InvQuad}(E_A)&\longrightarrow A^2,&
 Q&\longmapsto\bigl(Q(a_{-1}),Q(a_0)\bigr).
 \end{aligned}
\]
They represent the coefficient functor by
\(\operatorname{Spec}R[u,c]\) and commute with every base change.
The equations \(Q(a_{-1})=0\), \(Q(a_0)=1\) select \(q_E\) uniquely.
The polar matrix of \(q_E\) has diagonal
\((0,2q_0,\ldots,2q_n)\), first adjacent entry \(-1\), and
subsequent adjacent entries \(-q_{i+1}\) between \(a_i,a_{i+1}\).

For \(n\geq1\), use the edge coefficient coordinates \((c,d)\) of
Theorem~\ref{qrd:thm-invariant-forms}. In these coordinates restriction
to \(V_A\) is precisely
\[
 (u,c)\longmapsto(c,0).
\]
Its image is the closed coefficient subfunctor \(d=0\), its kernel is
\(A x_{-1}^2\), and the section of its map onto that image is
\(c\mapsto cq_E\). These maps and the kernel description hold after
every \(R\)-algebra extension.
\end{theorem}
~~~~

**Scope**

~~~~text
What still holds: The ambient theorem proves the complete quadratic coefficient functor over every base, with inverse evaluations \(Q\mapsto(Q(a_{-1}),Q(a_0))\), the exact polar matrix and restriction \((u,c)\mapsto(c,0)\) to the retained271 functor. Its image, free kernel and section are explicitly proved; no repeated whole271 proof event.
~~~~

**Attribution**  
No full local71/12 French file was found. Historical checks71/checks72, check72.py and check72.json were not opened or executed. Check events recorded: independent re-proof; targeted proof check; used and rechecked in this run. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C72-SF\_AMBIENT

## T4-IV-SF-C72-SF_CONTINUANTS

**Documented** · determinant rank drop and exact argument substitution

Cote72 physical46--50,52; enlarged49/50 and both pair-inequality readings

*Version*  
Complete originalPDF and supplied72 transcripts; both small inequality readings and prior source corrections retained

**Reading or claim**

~~~~text
\subsubsection*{The determinant rank and the surviving edge variables}
\label{awc:sf-continuants}

The boxed formula on physical49 writes the second determinant
as
\[
 \Delta_{n-1}(C_2,\ldots,C_{n-1}),
\]
although this argument list has \(n-2\) entries. Expanding its actual
tridiagonal matrix gives
\[
 \begin{aligned}
 \Delta_n(C_0,\ldots,C_{n-1})
 &=2C_0\Delta_{n-1}(C_1,\ldots,C_{n-1})\\
 &\hspace{1em}-C_1^2\Delta_{n-2}(C_2,\ldots,C_{n-1}).
 \end{aligned}
\]
Here \(\Delta_s\) is the determinant of the \(s\)-by-\(s\)
symmetric matrix with diagonal \(2C_i\) and adjacent
entries \(-C_{i+1}\) on the listed consecutive block.
The first-row cofactor has a single remaining first-column
entry \(-C_1\); its product with the signed \(-C_1\)
entry in the original row gives \(-C_1^2\).
This proves the rank drop and its coefficient directly.
Physical52 gives the corrected continuant recurrence.

Under \(C_0=1\), \(C_i=B_1\cdots B_i\), the actual
matrix map in Theorem~\ref{awc:thm-weighted-continuants}
gives \(G_r=D_rT_r\). Its determinant is
\[
 \left(\prod_{k=1}^{r-1}B_k^{r-k}\right)
 L_r(B_1,\ldots,B_{r-1}).
\]
This fixes the argument count. In particular the
\(L_2(1,B_0)\) expression retained near the bottom of
physical50 is replaced, under the displayed
\(B_1\mapsto B_0\) substitution, by
\(L_2(B_0)=4-B_0\).
The polynomial rings and the exact substitution are specified;
an extra independent edge variable is not silently discarded.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The determinant rank and the surviving edge variables}
\label{awc:sf-continuants}

The boxed formula on physical49 writes the second determinant
as
\[
 \Delta_{n-1}(C_2,\ldots,C_{n-1}),
\]
although this argument list has \(n-2\) entries. Expanding its actual
tridiagonal matrix gives
\[
 \begin{aligned}
 \Delta_n(C_0,\ldots,C_{n-1})
 &=2C_0\Delta_{n-1}(C_1,\ldots,C_{n-1})\\
 &\hspace{1em}-C_1^2\Delta_{n-2}(C_2,\ldots,C_{n-1}).
 \end{aligned}
\]
Here \(\Delta_s\) is the determinant of the \(s\)-by-\(s\)
symmetric matrix with diagonal \(2C_i\) and adjacent
entries \(-C_{i+1}\) on the listed consecutive block.
The first-row cofactor has a single remaining first-column
entry \(-C_1\); its product with the signed \(-C_1\)
entry in the original row gives \(-C_1^2\).
This proves the rank drop and its coefficient directly.
Physical52 gives the corrected continuant recurrence.

Under \(C_0=1\), \(C_i=B_1\cdots B_i\), the actual
matrix map in Theorem~\ref{awc:thm-weighted-continuants}
gives \(G_r=D_rT_r\). Its determinant is
\[
 \left(\prod_{k=1}^{r-1}B_k^{r-k}\right)
 L_r(B_1,\ldots,B_{r-1}).
\]
This fixes the argument count. In particular the
\(L_2(1,B_0)\) expression retained near the bottom of
physical50 is replaced, under the displayed
\(B_1\mapsto B_0\) substitution, by
\(L_2(B_0)=4-B_0\).
The polynomial rings and the exact substitution are specified;
an extra independent edge variable is not silently discarded.

For \(r\geq1\), we index rows and columns by \(0,\ldots,r-1\).
Let \(T_r(B_1,\ldots,B_{r-1})\) be the matrix with diagonal \(2\),
subdiagonal \(-1\), and superdiagonal
\(-B_1,\ldots,-B_{r-1}\). We define
\[
 L_r(B_1,\ldots,B_{r-1})=\det T_r(B_1,\ldots,B_{r-1}),
 \qquad L_0=1 .
\]
Thus the number of edge variables in \(L_r\) is \(r-1\).

\begin{theorem}[Weighted continuants and the two polar determinants]
\label{awc:thm-weighted-continuants}
We have \(L_1=2\), and for \(r\geq2\),
\[
 \begin{aligned}
 L_r(B_1,\ldots,B_{r-1})
 &=2L_{r-1}(B_2,\ldots,B_{r-1})\\
 &\hspace{1em}-B_1L_{r-2}(B_3,\ldots,B_{r-1}).
 \end{aligned}
\]
The corresponding last-vertex recurrence is
\[
 \begin{aligned}
 L_r(B_1,\ldots,B_{r-1})
 &=2L_{r-1}(B_1,\ldots,B_{r-2})\\
 &\hspace{1em}-B_{r-1}L_{r-2}(B_1,\ldots,B_{r-3}),
 \end{aligned}
\]
with the empty \(L_0\) term understood at \(r=2\).
Reversal preserves the polynomial:
\[
 L_r(B_1,\ldots,B_{r-1})=L_r(B_{r-1},\ldots,B_1).
\]

Put \(C_0=1\), \(C_i=\prod_{k=1}^iB_k\), and
\(D_r=\operatorname{diag}(C_0,\ldots,C_{r-1})\).
The symmetric matrix \(G_r\) with diagonal \(2C_i\) and adjacent
entries \(-C_{i+1}\) satisfies
\[
 G_r=D_rT_r,\qquad
 \det G_r=\left(\prod_{k=1}^{r-1}B_k^{r-k}\right)L_r .
\]
These are identities over \(\mathbb Z[B_1,\ldots,B_{r-1}]\), hence
over every specialized commutative ring.
On the open set where \(\prod B_k\) is invertible, the codomain
map \(D_r\) has inverse
\(\operatorname{diag}(C_0^{-1},\ldots,C_{r-1}^{-1})\).

Let \(P_V,P_E\) denote the polar matrices of the preceding \(q_E|_V\)
and \(q_E\), respectively. Then
\[
 \det P_V=
 \left(\prod_{k=0}^{n-1}\beta_k^{n-k}\right)
 L_{n+1}(\beta_0,\ldots,\beta_{n-1}).
\]
For \(n\geq1\) we have
\[
 \det P_E=
 -\left(\prod_{k=0}^{n-1}\beta_k^{n-k}\right)
 L_n(\beta_1,\ldots,\beta_{n-1});
\]
for \(n=0\), this determinant is \(-1\).
\end{theorem}

\subsection{The exact comparison with the human continuant convention}

Conley and Ovsienko define the continuant as the determinant with
diagonal \(A_1,\ldots,A_r\) and both adjacent entries \(1\), and
give the adjacent-pair deletion rule in their Section2
\cite[determinant(1) and Section2]{ConleyOvsienkoContinuantsC7}.
We record the coefficient maps relating that convention to ours.
Over \(\mathbb Z[A_1,\ldots,A_r,B_1,\ldots,B_{r-1}]\), let
\(\mathcal T_r(A;B)\) have diagonal \(A_i\), subdiagonal \(-1\),
and superdiagonal \(-B_i\), with indices \(1,\ldots,r\).
The same permutation bijection in the preceding proof gives
\[
 \det\mathcal T_r(A;B)=
 \sum_{J\in\mathcal M_r}(-1)^{|J|}
       \left(\prod_{j\in J}B_j\right)
       \left(\prod_{\substack{1\leq i\leq r\\
                         i\notin\bigcup_{j\in J}\{j,j+1\}}}A_i\right).
\]
Indeed the selected pair of entries still has product \(B_j\);
each uncovered diagonal now contributes \(A_i\). Thus the
proof is the same explicit term-by-term bijection.
The coefficient homomorphism \(A_i\mapsto2\) gives \(L_r\).
The coefficient homomorphism \(B_j\mapsto1\), followed by
the basis map
\[
 S_re_i=(-1)^{i-1}e_i,\qquad S_r^{-1}=S_r,
\]
gives the human matrix exactly:
\[
 S_r\mathcal T_r(A;1)S_r=
 \begin{pmatrix}
 A_1&1&&\\
 1&A_2&\ddots&\\
 &\ddots&\ddots&1\\
 &&1&A_r
 \end{pmatrix}.
\]
Both composites of the basis change are the identity, and
its determinant square is one. The two coefficient
homomorphisms and this matrix conjugation supply the precise
comparison. They also show that the weighted formula is
proved by keeping the edge variables in the same determinant
expansion. We credit the stated human deletion rule at this
exact scope. The additional ambient coefficient scheme,
weighted specialization, and coefficient parity arguments
have their complete proofs above.
~~~~

**Evidence**

~~~~text
For \(r\geq1\), we index rows and columns by \(0,\ldots,r-1\).
Let \(T_r(B_1,\ldots,B_{r-1})\) be the matrix with diagonal \(2\),
subdiagonal \(-1\), and superdiagonal
\(-B_1,\ldots,-B_{r-1}\). We define
\[
 L_r(B_1,\ldots,B_{r-1})=\det T_r(B_1,\ldots,B_{r-1}),
 \qquad L_0=1 .
\]
Thus the number of edge variables in \(L_r\) is \(r-1\).

\begin{theorem}[Weighted continuants and the two polar determinants]
\label{awc:thm-weighted-continuants}
We have \(L_1=2\), and for \(r\geq2\),
\[
 \begin{aligned}
 L_r(B_1,\ldots,B_{r-1})
 &=2L_{r-1}(B_2,\ldots,B_{r-1})\\
 &\hspace{1em}-B_1L_{r-2}(B_3,\ldots,B_{r-1}).
 \end{aligned}
\]
The corresponding last-vertex recurrence is
\[
 \begin{aligned}
 L_r(B_1,\ldots,B_{r-1})
 &=2L_{r-1}(B_1,\ldots,B_{r-2})\\
 &\hspace{1em}-B_{r-1}L_{r-2}(B_1,\ldots,B_{r-3}),
 \end{aligned}
\]
with the empty \(L_0\) term understood at \(r=2\).
Reversal preserves the polynomial:
\[
 L_r(B_1,\ldots,B_{r-1})=L_r(B_{r-1},\ldots,B_1).
\]

Put \(C_0=1\), \(C_i=\prod_{k=1}^iB_k\), and
\(D_r=\operatorname{diag}(C_0,\ldots,C_{r-1})\).
The symmetric matrix \(G_r\) with diagonal \(2C_i\) and adjacent
entries \(-C_{i+1}\) satisfies
\[
 G_r=D_rT_r,\qquad
 \det G_r=\left(\prod_{k=1}^{r-1}B_k^{r-k}\right)L_r .
\]
These are identities over \(\mathbb Z[B_1,\ldots,B_{r-1}]\), hence
over every specialized commutative ring.
On the open set where \(\prod B_k\) is invertible, the codomain
map \(D_r\) has inverse
\(\operatorname{diag}(C_0^{-1},\ldots,C_{r-1}^{-1})\).

Let \(P_V,P_E\) denote the polar matrices of the preceding \(q_E|_V\)
and \(q_E\), respectively. Then
\[
 \det P_V=
 \left(\prod_{k=0}^{n-1}\beta_k^{n-k}\right)
 L_{n+1}(\beta_0,\ldots,\beta_{n-1}).
\]
For \(n\geq1\) we have
\[
 \det P_E=
 -\left(\prod_{k=0}^{n-1}\beta_k^{n-k}\right)
 L_n(\beta_1,\ldots,\beta_{n-1});
\]
for \(n=0\), this determinant is \(-1\).
\end{theorem}

\subsection{The exact comparison with the human continuant convention}

Conley and Ovsienko define the continuant as the determinant with
diagonal \(A_1,\ldots,A_r\) and both adjacent entries \(1\), and
give the adjacent-pair deletion rule in their Section2
\cite[determinant(1) and Section2]{ConleyOvsienkoContinuantsC7}.
We record the coefficient maps relating that convention to ours.
Over \(\mathbb Z[A_1,\ldots,A_r,B_1,\ldots,B_{r-1}]\), let
\(\mathcal T_r(A;B)\) have diagonal \(A_i\), subdiagonal \(-1\),
and superdiagonal \(-B_i\), with indices \(1,\ldots,r\).
The same permutation bijection in the preceding proof gives
\[
 \det\mathcal T_r(A;B)=
 \sum_{J\in\mathcal M_r}(-1)^{|J|}
       \left(\prod_{j\in J}B_j\right)
       \left(\prod_{\substack{1\leq i\leq r\\
                         i\notin\bigcup_{j\in J}\{j,j+1\}}}A_i\right).
\]
Indeed the selected pair of entries still has product \(B_j\);
each uncovered diagonal now contributes \(A_i\). Thus the
proof is the same explicit term-by-term bijection.
The coefficient homomorphism \(A_i\mapsto2\) gives \(L_r\).
The coefficient homomorphism \(B_j\mapsto1\), followed by
the basis map
\[
 S_re_i=(-1)^{i-1}e_i,\qquad S_r^{-1}=S_r,
\]
gives the human matrix exactly:
\[
 S_r\mathcal T_r(A;1)S_r=
 \begin{pmatrix}
 A_1&1&&\\
 1&A_2&\ddots&\\
 &\ddots&\ddots&1\\
 &&1&A_r
 \end{pmatrix}.
\]
Both composites of the basis change are the identity, and
its determinant square is one. The two coefficient
homomorphisms and this matrix conjugation supply the precise
comparison. They also show that the weighted formula is
proved by keeping the edge variables in the same determinant
expansion. We credit the stated human deletion rule at this
exact scope. The additional ambient coefficient scheme,
weighted specialization, and coefficient parity arguments
have their complete proofs above.
~~~~

**Scope**  
What still holds: The source rank/argument and fourth-continuant pair-sum expressions are false as stated. The complete integral weighted determinant theorem proves both recurrences, reversal, the actual diagonal codomain map and its inverse on the unit open, and both polar determinants. The weak and alternate strict pair-sum readings retain separate exact differences and integer evaluations.

**Attribution**  
No full local71/12 French file was found. Historical checks71/checks72, check72.py and check72.json were not opened or executed. Check events recorded: independent re-proof; targeted proof check; used and rechecked in this run. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C72-SF\_CONTINUANTS

## T4-IV-SF-C72-SF_FOURTH_CONTINUANT

**Documented** · two pair-inequality readings with distinct polynomial differences

Cote72 physical46--50,52; enlarged49/50 and both pair-inequality readings

*Version*  
Complete originalPDF and supplied72 transcripts; both small inequality readings and prior source corrections retained

**Reading or claim**

~~~~text
\subsubsection*{The fourth continuant and the literal pair sum}
\label{awc:sf-fourth-continuant}

The \(L_4\) line on physical50 retains a subtraction
containing \(B_3B_4\), while its surviving diagonal
sum has the variables \(B_1,B_2,B_3\).
The supplied French transcript writes the pair sum with
weak inequalities \(1\leq i\leq j\leq3\).
For this literal transcription, denote its polynomial by
\[
 \begin{aligned}
 P_{\leq}
 &=16-4(B_1+B_2+B_3)
       +\sum_{1\leq i\leq j\leq3}B_iB_j\\
 &\hspace{1em}-(B_1B_2+B_2B_3+B_3B_4).
 \end{aligned}
\]
Its exact difference from the proved continuant, embedded
in \(\mathbb Z[B_1,B_2,B_3,B_4]\), is
\[
 P_{\leq}-L_4=B_1^2+B_2^2+B_3^2-B_3B_4.
\]
The alternate strict-pair reading replaces \(i\leq j\)
by \(i<j\) and has difference \(-B_3B_4\).
The enlarged original was inspected alongside the transcript;
we retain both readings of this small inequality in the
source record. At \((B_1,B_2,B_3,B_4)=(0,0,1,2)\),
the two readings give \(11\) and \(10\), whereas
the proved \(L_4\) gives \(12\). The evaluation map
from the four-variable polynomial ring to \(\mathbb Z\)
supplies this explicit comparison.
The projection \(B_4\mapsto0\) leaves the sum of squares
as the discrepancy for the weak-pair reading and zero
for the strict-pair reading.
The retained theorem prints the exact three-variable
continuant and its inverse translation \(B_i=A_i+2\),
\(A_i=B_i-2\).

The earlier assessment had already identified the argument
and low-rank problems \cite{PriorWeightedContinuantsC7}.
Its related ledger statement and proof were not freshly read.
We do not assign an unproved relation to that ledger result.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The fourth continuant and the literal pair sum}
\label{awc:sf-fourth-continuant}

The \(L_4\) line on physical50 retains a subtraction
containing \(B_3B_4\), while its surviving diagonal
sum has the variables \(B_1,B_2,B_3\).
The supplied French transcript writes the pair sum with
weak inequalities \(1\leq i\leq j\leq3\).
For this literal transcription, denote its polynomial by
\[
 \begin{aligned}
 P_{\leq}
 &=16-4(B_1+B_2+B_3)
       +\sum_{1\leq i\leq j\leq3}B_iB_j\\
 &\hspace{1em}-(B_1B_2+B_2B_3+B_3B_4).
 \end{aligned}
\]
Its exact difference from the proved continuant, embedded
in \(\mathbb Z[B_1,B_2,B_3,B_4]\), is
\[
 P_{\leq}-L_4=B_1^2+B_2^2+B_3^2-B_3B_4.
\]
The alternate strict-pair reading replaces \(i\leq j\)
by \(i<j\) and has difference \(-B_3B_4\).
The enlarged original was inspected alongside the transcript;
we retain both readings of this small inequality in the
source record. At \((B_1,B_2,B_3,B_4)=(0,0,1,2)\),
the two readings give \(11\) and \(10\), whereas
the proved \(L_4\) gives \(12\). The evaluation map
from the four-variable polynomial ring to \(\mathbb Z\)
supplies this explicit comparison.
The projection \(B_4\mapsto0\) leaves the sum of squares
as the discrepancy for the weak-pair reading and zero
for the strict-pair reading.
The retained theorem prints the exact three-variable
continuant and its inverse translation \(B_i=A_i+2\),
\(A_i=B_i-2\).

The earlier assessment had already identified the argument
and low-rank problems \cite{PriorWeightedContinuantsC7}.
Its related ledger statement and proof were not freshly read.
We do not assign an unproved relation to that ledger result.

For \(r\geq1\), we index rows and columns by \(0,\ldots,r-1\).
Let \(T_r(B_1,\ldots,B_{r-1})\) be the matrix with diagonal \(2\),
subdiagonal \(-1\), and superdiagonal
\(-B_1,\ldots,-B_{r-1}\). We define
\[
 L_r(B_1,\ldots,B_{r-1})=\det T_r(B_1,\ldots,B_{r-1}),
 \qquad L_0=1 .
\]
Thus the number of edge variables in \(L_r\) is \(r-1\).

\begin{theorem}[Weighted continuants and the two polar determinants]
\label{awc:thm-weighted-continuants}
We have \(L_1=2\), and for \(r\geq2\),
\[
 \begin{aligned}
 L_r(B_1,\ldots,B_{r-1})
 &=2L_{r-1}(B_2,\ldots,B_{r-1})\\
 &\hspace{1em}-B_1L_{r-2}(B_3,\ldots,B_{r-1}).
 \end{aligned}
\]
The corresponding last-vertex recurrence is
\[
 \begin{aligned}
 L_r(B_1,\ldots,B_{r-1})
 &=2L_{r-1}(B_1,\ldots,B_{r-2})\\
 &\hspace{1em}-B_{r-1}L_{r-2}(B_1,\ldots,B_{r-3}),
 \end{aligned}
\]
with the empty \(L_0\) term understood at \(r=2\).
Reversal preserves the polynomial:
\[
 L_r(B_1,\ldots,B_{r-1})=L_r(B_{r-1},\ldots,B_1).
\]

Put \(C_0=1\), \(C_i=\prod_{k=1}^iB_k\), and
\(D_r=\operatorname{diag}(C_0,\ldots,C_{r-1})\).
The symmetric matrix \(G_r\) with diagonal \(2C_i\) and adjacent
entries \(-C_{i+1}\) satisfies
\[
 G_r=D_rT_r,\qquad
 \det G_r=\left(\prod_{k=1}^{r-1}B_k^{r-k}\right)L_r .
\]
These are identities over \(\mathbb Z[B_1,\ldots,B_{r-1}]\), hence
over every specialized commutative ring.
On the open set where \(\prod B_k\) is invertible, the codomain
map \(D_r\) has inverse
\(\operatorname{diag}(C_0^{-1},\ldots,C_{r-1}^{-1})\).

Let \(P_V,P_E\) denote the polar matrices of the preceding \(q_E|_V\)
and \(q_E\), respectively. Then
\[
 \det P_V=
 \left(\prod_{k=0}^{n-1}\beta_k^{n-k}\right)
 L_{n+1}(\beta_0,\ldots,\beta_{n-1}).
\]
For \(n\geq1\) we have
\[
 \det P_E=
 -\left(\prod_{k=0}^{n-1}\beta_k^{n-k}\right)
 L_n(\beta_1,\ldots,\beta_{n-1});
\]
for \(n=0\), this determinant is \(-1\).
\end{theorem}

\subsection{The exact comparison with the human continuant convention}

Conley and Ovsienko define the continuant as the determinant with
diagonal \(A_1,\ldots,A_r\) and both adjacent entries \(1\), and
give the adjacent-pair deletion rule in their Section2
\cite[determinant(1) and Section2]{ConleyOvsienkoContinuantsC7}.
We record the coefficient maps relating that convention to ours.
Over \(\mathbb Z[A_1,\ldots,A_r,B_1,\ldots,B_{r-1}]\), let
\(\mathcal T_r(A;B)\) have diagonal \(A_i\), subdiagonal \(-1\),
and superdiagonal \(-B_i\), with indices \(1,\ldots,r\).
The same permutation bijection in the preceding proof gives
\[
 \det\mathcal T_r(A;B)=
 \sum_{J\in\mathcal M_r}(-1)^{|J|}
       \left(\prod_{j\in J}B_j\right)
       \left(\prod_{\substack{1\leq i\leq r\\
                         i\notin\bigcup_{j\in J}\{j,j+1\}}}A_i\right).
\]
Indeed the selected pair of entries still has product \(B_j\);
each uncovered diagonal now contributes \(A_i\). Thus the
proof is the same explicit term-by-term bijection.
The coefficient homomorphism \(A_i\mapsto2\) gives \(L_r\).
The coefficient homomorphism \(B_j\mapsto1\), followed by
the basis map
\[
 S_re_i=(-1)^{i-1}e_i,\qquad S_r^{-1}=S_r,
\]
gives the human matrix exactly:
\[
 S_r\mathcal T_r(A;1)S_r=
 \begin{pmatrix}
 A_1&1&&\\
 1&A_2&\ddots&\\
 &\ddots&\ddots&1\\
 &&1&A_r
 \end{pmatrix}.
\]
Both composites of the basis change are the identity, and
its determinant square is one. The two coefficient
homomorphisms and this matrix conjugation supply the precise
comparison. They also show that the weighted formula is
proved by keeping the edge variables in the same determinant
expansion. We credit the stated human deletion rule at this
exact scope. The additional ambient coefficient scheme,
weighted specialization, and coefficient parity arguments
have their complete proofs above.
~~~~

**Evidence**

~~~~text
For \(r\geq1\), we index rows and columns by \(0,\ldots,r-1\).
Let \(T_r(B_1,\ldots,B_{r-1})\) be the matrix with diagonal \(2\),
subdiagonal \(-1\), and superdiagonal
\(-B_1,\ldots,-B_{r-1}\). We define
\[
 L_r(B_1,\ldots,B_{r-1})=\det T_r(B_1,\ldots,B_{r-1}),
 \qquad L_0=1 .
\]
Thus the number of edge variables in \(L_r\) is \(r-1\).

\begin{theorem}[Weighted continuants and the two polar determinants]
\label{awc:thm-weighted-continuants}
We have \(L_1=2\), and for \(r\geq2\),
\[
 \begin{aligned}
 L_r(B_1,\ldots,B_{r-1})
 &=2L_{r-1}(B_2,\ldots,B_{r-1})\\
 &\hspace{1em}-B_1L_{r-2}(B_3,\ldots,B_{r-1}).
 \end{aligned}
\]
The corresponding last-vertex recurrence is
\[
 \begin{aligned}
 L_r(B_1,\ldots,B_{r-1})
 &=2L_{r-1}(B_1,\ldots,B_{r-2})\\
 &\hspace{1em}-B_{r-1}L_{r-2}(B_1,\ldots,B_{r-3}),
 \end{aligned}
\]
with the empty \(L_0\) term understood at \(r=2\).
Reversal preserves the polynomial:
\[
 L_r(B_1,\ldots,B_{r-1})=L_r(B_{r-1},\ldots,B_1).
\]

Put \(C_0=1\), \(C_i=\prod_{k=1}^iB_k\), and
\(D_r=\operatorname{diag}(C_0,\ldots,C_{r-1})\).
The symmetric matrix \(G_r\) with diagonal \(2C_i\) and adjacent
entries \(-C_{i+1}\) satisfies
\[
 G_r=D_rT_r,\qquad
 \det G_r=\left(\prod_{k=1}^{r-1}B_k^{r-k}\right)L_r .
\]
These are identities over \(\mathbb Z[B_1,\ldots,B_{r-1}]\), hence
over every specialized commutative ring.
On the open set where \(\prod B_k\) is invertible, the codomain
map \(D_r\) has inverse
\(\operatorname{diag}(C_0^{-1},\ldots,C_{r-1}^{-1})\).

Let \(P_V,P_E\) denote the polar matrices of the preceding \(q_E|_V\)
and \(q_E\), respectively. Then
\[
 \det P_V=
 \left(\prod_{k=0}^{n-1}\beta_k^{n-k}\right)
 L_{n+1}(\beta_0,\ldots,\beta_{n-1}).
\]
For \(n\geq1\) we have
\[
 \det P_E=
 -\left(\prod_{k=0}^{n-1}\beta_k^{n-k}\right)
 L_n(\beta_1,\ldots,\beta_{n-1});
\]
for \(n=0\), this determinant is \(-1\).
\end{theorem}

\subsection{The exact comparison with the human continuant convention}

Conley and Ovsienko define the continuant as the determinant with
diagonal \(A_1,\ldots,A_r\) and both adjacent entries \(1\), and
give the adjacent-pair deletion rule in their Section2
\cite[determinant(1) and Section2]{ConleyOvsienkoContinuantsC7}.
We record the coefficient maps relating that convention to ours.
Over \(\mathbb Z[A_1,\ldots,A_r,B_1,\ldots,B_{r-1}]\), let
\(\mathcal T_r(A;B)\) have diagonal \(A_i\), subdiagonal \(-1\),
and superdiagonal \(-B_i\), with indices \(1,\ldots,r\).
The same permutation bijection in the preceding proof gives
\[
 \det\mathcal T_r(A;B)=
 \sum_{J\in\mathcal M_r}(-1)^{|J|}
       \left(\prod_{j\in J}B_j\right)
       \left(\prod_{\substack{1\leq i\leq r\\
                         i\notin\bigcup_{j\in J}\{j,j+1\}}}A_i\right).
\]
Indeed the selected pair of entries still has product \(B_j\);
each uncovered diagonal now contributes \(A_i\). Thus the
proof is the same explicit term-by-term bijection.
The coefficient homomorphism \(A_i\mapsto2\) gives \(L_r\).
The coefficient homomorphism \(B_j\mapsto1\), followed by
the basis map
\[
 S_re_i=(-1)^{i-1}e_i,\qquad S_r^{-1}=S_r,
\]
gives the human matrix exactly:
\[
 S_r\mathcal T_r(A;1)S_r=
 \begin{pmatrix}
 A_1&1&&\\
 1&A_2&\ddots&\\
 &\ddots&\ddots&1\\
 &&1&A_r
 \end{pmatrix}.
\]
Both composites of the basis change are the identity, and
its determinant square is one. The two coefficient
homomorphisms and this matrix conjugation supply the precise
comparison. They also show that the weighted formula is
proved by keeping the edge variables in the same determinant
expansion. We credit the stated human deletion rule at this
exact scope. The additional ambient coefficient scheme,
weighted specialization, and coefficient parity arguments
have their complete proofs above.
~~~~

**Scope**  
What still holds: The source rank/argument and fourth-continuant pair-sum expressions are false as stated. The complete integral weighted determinant theorem proves both recurrences, reversal, the actual diagonal codomain map and its inverse on the unit open, and both polar determinants. The weak and alternate strict pair-sum readings retain separate exact differences and integer evaluations.

**Attribution**  
No full local71/12 French file was found. Historical checks71/checks72, check72.py and check72.json were not opened or executed. Check events recorded: independent re-proof; targeted proof check; used and rechecked in this run. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C72-SF\_FOURTH\_CONTINUANT

## T4-IV-SF-C72-SF_MATCHINGS

**Documented** · matching/exponent corrections retained with integral parity comparison

Cote72 physical46--52; internal endpoint/empty corrections retained

*Version*  
Complete originalPDF and supplied72 transcripts; both small inequality readings and prior source corrections retained

**Reading or claim**

~~~~text
\subsubsection*{The empty matching, endpoint exponent and parity}
\label{awc:sf-matchings}

Physical47 derives the fixed-point and adjacent-transposition
description of the determinant terms. Physical49 includes
explicit reminders about the empty matching and the last
edge index, and its later factorization prints the final
baseline power \(B_{n-1}^1\). These corrections are already
visible on the original pages
\cite{Grothendieck72AmbientContinuantsC7,PriorMatchingParityC7}.
We retain their chronology within the leaf.

Theorem~\ref{awc:thm-matching-parity} proves the permutation,
subset and gap bijections with both inverse formulas. In
our zero-based matrix convention the exponent is exactly
\(r-k+\mathbf1_{k\in J}\), \(1\leq k<r\).
For example the rank-two determinant is
\[
 \det\begin{pmatrix}2&-B_1\\-B_1&2B_1\end{pmatrix}
 =4B_1-B_1^2=B_1(4-B_1).
\]
The explicit multiplication map by \(B_1\) relates it
to \(L_2=4-B_1\). Specializing \(B_1\mapsto0\) gives
zero for the weighted determinant and four for \(L_2\),
so the endpoint weight remains essential to that equality.

Physical51 writes the even and odd parity formulas.
Our proof constructs \(L_{2m+1}/2\) as an integer polynomial
before any reduction, and indexes its surviving monomials
by their unique uncovered odd vertex. It also gives the
identity inclusion of maximum-cardinality matchings into
inclusion-maximal matchings and the seven-vertex
\(\{2,5\}\) example, so the exact cardinality used by
the parity sum is stated.
The precise connection to the human continuant deletion
rule is supplied by the two coefficient specializations
and sign-basis conjugation in the chapter
\cite[determinant(1) and Section2]{ConleyOvsienkoContinuantsC7}.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The empty matching, endpoint exponent and parity}
\label{awc:sf-matchings}

Physical47 derives the fixed-point and adjacent-transposition
description of the determinant terms. Physical49 includes
explicit reminders about the empty matching and the last
edge index, and its later factorization prints the final
baseline power \(B_{n-1}^1\). These corrections are already
visible on the original pages
\cite{Grothendieck72AmbientContinuantsC7,PriorMatchingParityC7}.
We retain their chronology within the leaf.

Theorem~\ref{awc:thm-matching-parity} proves the permutation,
subset and gap bijections with both inverse formulas. In
our zero-based matrix convention the exponent is exactly
\(r-k+\mathbf1_{k\in J}\), \(1\leq k<r\).
For example the rank-two determinant is
\[
 \det\begin{pmatrix}2&-B_1\\-B_1&2B_1\end{pmatrix}
 =4B_1-B_1^2=B_1(4-B_1).
\]
The explicit multiplication map by \(B_1\) relates it
to \(L_2=4-B_1\). Specializing \(B_1\mapsto0\) gives
zero for the weighted determinant and four for \(L_2\),
so the endpoint weight remains essential to that equality.

Physical51 writes the even and odd parity formulas.
Our proof constructs \(L_{2m+1}/2\) as an integer polynomial
before any reduction, and indexes its surviving monomials
by their unique uncovered odd vertex. It also gives the
identity inclusion of maximum-cardinality matchings into
inclusion-maximal matchings and the seven-vertex
\(\{2,5\}\) example, so the exact cardinality used by
the parity sum is stated.
The precise connection to the human continuant deletion
rule is supplied by the two coefficient specializations
and sign-basis conjugation in the chapter
\cite[determinant(1) and Section2]{ConleyOvsienkoContinuantsC7}.

For \(r\geq1\), we index rows and columns by \(0,\ldots,r-1\).
Let \(T_r(B_1,\ldots,B_{r-1})\) be the matrix with diagonal \(2\),
subdiagonal \(-1\), and superdiagonal
\(-B_1,\ldots,-B_{r-1}\). We define
\[
 L_r(B_1,\ldots,B_{r-1})=\det T_r(B_1,\ldots,B_{r-1}),
 \qquad L_0=1 .
\]
Thus the number of edge variables in \(L_r\) is \(r-1\).

Put \(C_0=1\), \(C_i=\prod_{k=1}^iB_k\), and
\(D_r=\operatorname{diag}(C_0,\ldots,C_{r-1})\).
The symmetric matrix \(G_r\) with diagonal \(2C_i\) and adjacent
entries \(-C_{i+1}\) satisfies
\[
 G_r=D_rT_r,\qquad
 \det G_r=\left(\prod_{k=1}^{r-1}B_k^{r-k}\right)L_r .
\]

Let \(\mathcal M_r\) be the subsets \(J\subseteq\{1,\ldots,r-1\}\)
that contain no consecutive integers. An element \(j\in J\)
stands for the edge joining vertices \(j,j+1\) of the path with
vertices \(1,\ldots,r\).

\begin{theorem}[The matching expansion with inverse counting maps]
\label{awc:thm-matching-parity}
For every \(r\geq0\),
\[
 L_r=\sum_{J\in\mathcal M_r}
              (-1)^{|J|}2^{r-2|J|}\prod_{j\in J}B_j.
\]
The permutations supported on the tridiagonal matrix are exactly
\(\prod_{j\in J}(j\ j+1)\), \(J\in\mathcal M_r\).
For \(0\leq p\leq\lfloor r/2\rfloor\), the size-\(p\) matchings
are in bijection with the \(p\)-subsets of \(\{1,\ldots,r-p\}\):
\[
 \begin{aligned}
 \{j_1<\cdots<j_p\}&\longmapsto
       \{j_\ell-(\ell-1):1\leq\ell\leq p\},\\
 \{k_1<\cdots<k_p\}&\longmapsto
       \{k_\ell+\ell-1:1\leq\ell\leq p\}.
 \end{aligned}
\]
In particular there are \(\binom{r-p}{p}\) of them.
They are also in bijection with the nonnegative integer tuples
\((g_0,\ldots,g_p)\) of sum \(r-2p\), by
\[
 \begin{gathered}
 g_0=j_1-1,\qquad
 g_\ell=j_{\ell+1}-j_\ell-2\quad(1\leq\ell<p),\\
 g_p=r-j_p-1,\qquad
 j_\ell=2\ell-1+\sum_{i=0}^{\ell-1}g_i .
 \end{gathered}
\]
At \(p=0\) the matching is empty and its gap tuple is \((r)\).
The exponent of \(B_k\) in the corresponding term of
\(\det G_r\) is \(r-k+\mathbf1_{k\in J}\).

For \(r=2m\), reduction modulo two leaves exactly
\[
 L_{2m}\equiv B_1B_3\cdots B_{2m-1}\pmod2 .
\]
The empty product for \(m=0\) is one. For \(r=2m+1\) the integral
polynomial \(L_r\) is divisible by two, and
\[
 \frac{L_{2m+1}}2\equiv
 \sum_{s=0}^m
 \left(\prod_{j=1}^sB_{2j-1}\right)
 \left(\prod_{j=s+1}^mB_{2j}\right)\pmod2 .
\]
The summand indexed by \(s\) is the unique matching of size \(m\)
with uncovered vertex \(2s+1\).
\end{theorem}

The odd formula uses matchings of maximum cardinality.
Their inclusion into matchings maximal under inclusion is the
identity on edge subsets: a size-\(\lfloor r/2\rfloor\) matching
cannot acquire a further disjoint edge. For the seven-vertex
path, \(J=\{2,5\}\) is maximal under inclusion, because its
uncovered vertices are \(1,4,7\), with no adjacent pair.
It has size two, whereas the maximum size is three. Its
coefficient in \(L_7/2\) is \(2^{7-4}/2=4\), which reduces to
zero. This explicit inclusion and witness specify which
meaning of maximality enters the parity calculation.
~~~~

**Evidence**

~~~~text
For \(r\geq1\), we index rows and columns by \(0,\ldots,r-1\).
Let \(T_r(B_1,\ldots,B_{r-1})\) be the matrix with diagonal \(2\),
subdiagonal \(-1\), and superdiagonal
\(-B_1,\ldots,-B_{r-1}\). We define
\[
 L_r(B_1,\ldots,B_{r-1})=\det T_r(B_1,\ldots,B_{r-1}),
 \qquad L_0=1 .
\]
Thus the number of edge variables in \(L_r\) is \(r-1\).

Put \(C_0=1\), \(C_i=\prod_{k=1}^iB_k\), and
\(D_r=\operatorname{diag}(C_0,\ldots,C_{r-1})\).
The symmetric matrix \(G_r\) with diagonal \(2C_i\) and adjacent
entries \(-C_{i+1}\) satisfies
\[
 G_r=D_rT_r,\qquad
 \det G_r=\left(\prod_{k=1}^{r-1}B_k^{r-k}\right)L_r .
\]

Let \(\mathcal M_r\) be the subsets \(J\subseteq\{1,\ldots,r-1\}\)
that contain no consecutive integers. An element \(j\in J\)
stands for the edge joining vertices \(j,j+1\) of the path with
vertices \(1,\ldots,r\).

\begin{theorem}[The matching expansion with inverse counting maps]
\label{awc:thm-matching-parity}
For every \(r\geq0\),
\[
 L_r=\sum_{J\in\mathcal M_r}
              (-1)^{|J|}2^{r-2|J|}\prod_{j\in J}B_j.
\]
The permutations supported on the tridiagonal matrix are exactly
\(\prod_{j\in J}(j\ j+1)\), \(J\in\mathcal M_r\).
For \(0\leq p\leq\lfloor r/2\rfloor\), the size-\(p\) matchings
are in bijection with the \(p\)-subsets of \(\{1,\ldots,r-p\}\):
\[
 \begin{aligned}
 \{j_1<\cdots<j_p\}&\longmapsto
       \{j_\ell-(\ell-1):1\leq\ell\leq p\},\\
 \{k_1<\cdots<k_p\}&\longmapsto
       \{k_\ell+\ell-1:1\leq\ell\leq p\}.
 \end{aligned}
\]
In particular there are \(\binom{r-p}{p}\) of them.
They are also in bijection with the nonnegative integer tuples
\((g_0,\ldots,g_p)\) of sum \(r-2p\), by
\[
 \begin{gathered}
 g_0=j_1-1,\qquad
 g_\ell=j_{\ell+1}-j_\ell-2\quad(1\leq\ell<p),\\
 g_p=r-j_p-1,\qquad
 j_\ell=2\ell-1+\sum_{i=0}^{\ell-1}g_i .
 \end{gathered}
\]
At \(p=0\) the matching is empty and its gap tuple is \((r)\).
The exponent of \(B_k\) in the corresponding term of
\(\det G_r\) is \(r-k+\mathbf1_{k\in J}\).

For \(r=2m\), reduction modulo two leaves exactly
\[
 L_{2m}\equiv B_1B_3\cdots B_{2m-1}\pmod2 .
\]
The empty product for \(m=0\) is one. For \(r=2m+1\) the integral
polynomial \(L_r\) is divisible by two, and
\[
 \frac{L_{2m+1}}2\equiv
 \sum_{s=0}^m
 \left(\prod_{j=1}^sB_{2j-1}\right)
 \left(\prod_{j=s+1}^mB_{2j}\right)\pmod2 .
\]
The summand indexed by \(s\) is the unique matching of size \(m\)
with uncovered vertex \(2s+1\).
\end{theorem}

The odd formula uses matchings of maximum cardinality.
Their inclusion into matchings maximal under inclusion is the
identity on edge subsets: a size-\(\lfloor r/2\rfloor\) matching
cannot acquire a further disjoint edge. For the seven-vertex
path, \(J=\{2,5\}\) is maximal under inclusion, because its
uncovered vertices are \(1,4,7\), with no adjacent pair.
It has size two, whereas the maximum size is three. Its
coefficient in \(L_7/2\) is \(2^{7-4}/2=4\), which reduces to
zero. This explicit inclusion and witness specify which
meaning of maximality enters the parity calculation.
~~~~

**Scope**  
What still holds: The matching theorem proves every supported-permutation, subset and gap bijection with both inverses, all cardinalities and endpoint exponents, and the integral parity formulas. Maximum-cardinality matchings map into inclusion-maximal matchings by the identity inclusion, with the printed seven-vertex witness. Internal manuscript corrections retain their chronology.

**Attribution**  
No full local71/12 French file was found. Historical checks71/checks72, check72.py and check72.json were not opened or executed. Check events recorded: independent re-proof; targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C72-SF\_MATCHINGS
