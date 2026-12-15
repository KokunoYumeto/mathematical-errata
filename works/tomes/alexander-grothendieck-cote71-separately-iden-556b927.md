# Alexander Grothendieck, cote71; separately identified supplied assessment and retained corrections

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## T4-IV-SF-C71-SF_HURWITZ

**Documented** · specified product-relation comparison with inverse presentations

Cote71 physical11, both full orientations; no full local transcript

*Version*  
Complete primaryPDF; exact active/cancelled/questioned stages retained

**Reading or claim**

~~~~text
\subsubsection*{The Hurwitz word and the unnamed product relation}
\label{hrf:sf-hurwitz}

Physical11 of cote71 contains the word calculation in one
orientation and faint associated-space diagrams in the
opposite orientation. We viewed the complete original and
its complete half-turn. We found no full local French
transcript of this leaf. The underlined conjugation by
\(\lambda_0\), the later conjugation by
\(\lambda_0^{-1}\), cancellations and faint operator
choices are retained in the reading scope
\cite{Grothendieck71HurwitzC7,PriorHurwitzSquareC7}.

Theorem~\ref{hrf:thm-hurwitz} gives the complete free-word
square and its inverse. Equality with either of those
conjugations is expressed by the exact centralizer
condition. The two explicitly stated product relations
give the two possible signs, with the inverse presentation
isomorphism \(c\mapsto c^{-1}\). Thus the comparison is
proved by actual maps, without selecting an unstated
relation for the manuscript.
The associated-action paragraph gives a complete
induction--restriction adjunction for the defined
homomorphism of groups. It does not assign that
homomorphism or its objects to an unreadable arrow.
The earlier supplied assessment gives no individual
historical author, model, mode or assessment date.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The Hurwitz word and the unnamed product relation}
\label{hrf:sf-hurwitz}

Physical11 of cote71 contains the word calculation in one
orientation and faint associated-space diagrams in the
opposite orientation. We viewed the complete original and
its complete half-turn. We found no full local French
transcript of this leaf. The underlined conjugation by
\(\lambda_0\), the later conjugation by
\(\lambda_0^{-1}\), cancellations and faint operator
choices are retained in the reading scope
\cite{Grothendieck71HurwitzC7,PriorHurwitzSquareC7}.

Theorem~\ref{hrf:thm-hurwitz} gives the complete free-word
square and its inverse. Equality with either of those
conjugations is expressed by the exact centralizer
condition. The two explicitly stated product relations
give the two possible signs, with the inverse presentation
isomorphism \(c\mapsto c^{-1}\). Thus the comparison is
proved by actual maps, without selecting an unstated
relation for the manuscript.
The associated-action paragraph gives a complete
induction--restriction adjunction for the defined
homomorphism of groups. It does not assign that
homomorphism or its objects to an unreadable arrow.
The earlier supplied assessment gives no individual
historical author, model, mode or assessment date.

\begin{theorem}[The Hurwitz square with its inverse maps]
\label{hrf:thm-hurwitz}
The automorphism of the free group \(F(a,b)\) specified by
\[
 t(a)=aba^{-1},\qquad t(b)=a
\]
has inverse \(a\mapsto b,\ b\mapsto b^{-1}ab\).
It fixes \(ab\) and, for every integer \(k\), satisfies
\[
 t^{2k}=\operatorname{Int}((ab)^k),\qquad
 t^{2k+1}=\operatorname{Int}((ab)^k)t.
\]
On every group \(G\), its word map on ordered pairs is
\[
 H(x,y)=(xyx^{-1},x),\qquad
 H^{-1}(u,v)=(v,v^{-1}uv).
\]
It preserves the product, and \(H^2\) is simultaneous
conjugation by \(xy\). These maps are natural for group
homomorphisms and for simultaneous conjugation.
On the conjugation groupoid the component
\((xy)^{-1}\) gives a natural isomorphism \(H^2\to1\).

On \(F(c,a,b)\), let \(t\) fix \(c\) and use the same
formulas on \(a,b\). Its square fixes \(c\) and restricts
to conjugation by \(ab\) on \(\langle a,b\rangle\).
For any specified image of these generators in a group,
this last conjugation equals conjugation by \(c\), or
by \(c^{-1}\), exactly when \(c^{-1}ab\), or \(cab\),
respectively centralizes \(\langle a,b\rangle\).

The two specified quotient presentations
\[
 P_-=\langle c,a,b\mid cab=1\rangle,\qquad
 P_+=\langle c,a,b\mid c^{-1}ab=1\rangle
\]
carry this automorphism, with squares
\(\operatorname{Int}(c^{-1})\) and
\(\operatorname{Int}(c)\), respectively.
The map between them fixing \(a,b\) and inverting \(c\)
is an isomorphism commuting with \(t\).
\end{theorem}

\subsubsection*{The associated-action adjunction with its two triangles}
\label{hrf:case-associated-action}

We can specify one complete associated-action construction
without assigning objects to the faint source diagram.
Let \(\phi:H\to G\) be a group homomorphism, and \(X\)
a left \(H\)-set. On \(G\times X\) use the right action
\[
 (g,x)\cdot h=(g\phi(h),h^{-1}x).
\]
Its orbit set is \(G\times^H X\), with left \(G\)-action
on the first coordinate and relation
\([g\phi(h),x]=[g,hx]\). An \(H\)-map \(f:X\to X'\)
induces \([g,x]\mapsto[g,f(x)]\), since \(f(hx)=hf(x)\).
Identities and compositions are preserved on representatives.
Restriction along \(\phi\) gives the other functor.

For a \(G\)-set \(Y\), the two maps
\[
 \begin{aligned}
 F&\longmapsto\bigl(x\longmapsto F[1,x]\bigr),\\
 u&\longmapsto\bigl([g,x]\longmapsto gu(x)\bigr)
 \end{aligned}
\]
identify
\(\operatorname{Hom}_G(G\times^H X,Y)\) with
\(\operatorname{Hom}_H(X,\operatorname{Res}_\phi Y)\).
For the first map,
\[
 F[1,hx]=F[\phi(h),x]=\phi(h)F[1,x],
\]
which is the required \(H\)-equivariance.
For the second, \(g\phi(h)u(x)=gu(hx)\), which verifies
the contracted relation; left multiplication verifies
\(G\)-equivariance. The composites recover \(u(x)\)
and \(gF[1,x]=F[g,x]\).
Precomposition by an \(H\)-map and postcomposition by
a \(G\)-map commute with these same representative
formulas, proving naturality in both variables.

The unit and counit are
\[
 \eta_X(x)=[1,x],\qquad
 \varepsilon_Y([g,y])=gy.
\]
The first triangle sends
\([g,x]\) to \([g,[1,x]]\) and then to
\(g[1,x]=[g,x]\). The second sends \(y\) to
\([1,y]\) and then to \(y\).
These calculations prove both triangles for this defined
adjunction, with no injectivity assumption on \(\phi\).
~~~~

**Evidence**

~~~~text
\begin{theorem}[The Hurwitz square with its inverse maps]
\label{hrf:thm-hurwitz}
The automorphism of the free group \(F(a,b)\) specified by
\[
 t(a)=aba^{-1},\qquad t(b)=a
\]
has inverse \(a\mapsto b,\ b\mapsto b^{-1}ab\).
It fixes \(ab\) and, for every integer \(k\), satisfies
\[
 t^{2k}=\operatorname{Int}((ab)^k),\qquad
 t^{2k+1}=\operatorname{Int}((ab)^k)t.
\]
On every group \(G\), its word map on ordered pairs is
\[
 H(x,y)=(xyx^{-1},x),\qquad
 H^{-1}(u,v)=(v,v^{-1}uv).
\]
It preserves the product, and \(H^2\) is simultaneous
conjugation by \(xy\). These maps are natural for group
homomorphisms and for simultaneous conjugation.
On the conjugation groupoid the component
\((xy)^{-1}\) gives a natural isomorphism \(H^2\to1\).

On \(F(c,a,b)\), let \(t\) fix \(c\) and use the same
formulas on \(a,b\). Its square fixes \(c\) and restricts
to conjugation by \(ab\) on \(\langle a,b\rangle\).
For any specified image of these generators in a group,
this last conjugation equals conjugation by \(c\), or
by \(c^{-1}\), exactly when \(c^{-1}ab\), or \(cab\),
respectively centralizes \(\langle a,b\rangle\).

The two specified quotient presentations
\[
 P_-=\langle c,a,b\mid cab=1\rangle,\qquad
 P_+=\langle c,a,b\mid c^{-1}ab=1\rangle
\]
carry this automorphism, with squares
\(\operatorname{Int}(c^{-1})\) and
\(\operatorname{Int}(c)\), respectively.
The map between them fixing \(a,b\) and inverting \(c\)
is an isomorphism commuting with \(t\).
\end{theorem}

\subsubsection*{The associated-action adjunction with its two triangles}
\label{hrf:case-associated-action}

We can specify one complete associated-action construction
without assigning objects to the faint source diagram.
Let \(\phi:H\to G\) be a group homomorphism, and \(X\)
a left \(H\)-set. On \(G\times X\) use the right action
\[
 (g,x)\cdot h=(g\phi(h),h^{-1}x).
\]
Its orbit set is \(G\times^H X\), with left \(G\)-action
on the first coordinate and relation
\([g\phi(h),x]=[g,hx]\). An \(H\)-map \(f:X\to X'\)
induces \([g,x]\mapsto[g,f(x)]\), since \(f(hx)=hf(x)\).
Identities and compositions are preserved on representatives.
Restriction along \(\phi\) gives the other functor.

For a \(G\)-set \(Y\), the two maps
\[
 \begin{aligned}
 F&\longmapsto\bigl(x\longmapsto F[1,x]\bigr),\\
 u&\longmapsto\bigl([g,x]\longmapsto gu(x)\bigr)
 \end{aligned}
\]
identify
\(\operatorname{Hom}_G(G\times^H X,Y)\) with
\(\operatorname{Hom}_H(X,\operatorname{Res}_\phi Y)\).
For the first map,
\[
 F[1,hx]=F[\phi(h),x]=\phi(h)F[1,x],
\]
which is the required \(H\)-equivariance.
For the second, \(g\phi(h)u(x)=gu(hx)\), which verifies
the contracted relation; left multiplication verifies
\(G\)-equivariance. The composites recover \(u(x)\)
and \(gF[1,x]=F[g,x]\).
Precomposition by an \(H\)-map and postcomposition by
a \(G\)-map commute with these same representative
formulas, proving naturality in both variables.

The unit and counit are
\[
 \eta_X(x)=[1,x],\qquad
 \varepsilon_Y([g,y])=gy.
\]
The first triangle sends
\([g,x]\) to \([g,[1,x]]\) and then to
\(g[1,x]=[g,x]\). The second sends \(y\) to
\([1,y]\) and then to \(y\).
These calculations prove both triangles for this defined
adjunction, with no injectivity assumption on \(\phi\).
~~~~

**Scope**  
What still holds: The Hurwitz theorem proves the free-word inverse, every integer power, the conjugation-groupoid natural isomorphism and both specified product-relation presentations with inverse maps. The associated-action paragraph proves its defined induction--restriction adjunction and both triangles, without assigning unspecified objects to faint source diagrams.

**Attribution**  
Individual-view clocks were not captured. No full local71 transcript was found. Check events recorded: independent re-proof; targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C71-SF\_HURWITZ
