# Éléments de géométrie algébrique · III

Alexander Grothendieck, with Jean Dieudonné

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

7 documented · 48 reported · 3 unresolved

## EGA13-CORR-037

**Documented** · error in the mathematics

EGA III\_1, 2.2.5, (ii), p. 102

*Version*  
French print · EGA

**Reading or claim**

~~~~text
The print has: $H^r(X,\mathscr{O}_X^{\otimes n})=H^r(X,\mathscr{O}_X)=A\neq0$ pour tout $n$
~~~~

**Correction or proposal**

~~~~text
$H^r(X,\mathscr{O}_X^{\otimes n})=H^r(X,\mathscr{O}_X)\neq0$ pour tout $n$
~~~~

**Evidence**

~~~~text
No $A$ is defined in this remark, and for $r\geqslant1$ the group is neither $K$ nor the ring $K[T_0,\ldots,T_r]$. By (1.4.3.1) and (1.1.3.5) it is the inductive limit of the $K[T_0,\ldots,T_r]/(T_0^m,\ldots,T_r^m)$, a vector space over $K$ with the basis $T_0^{-a_0}\cdots T_r^{-a_r}$, all $a_i\geqslant1$. It has infinite dimension, and each of its elements is annihilated by a power of $T_0$. That the group is not 0 is all that the example needs.
~~~~

**Attribution**  
Found by OpenAI Codex in August and September 2026, while it transcribed and translated the volumes. Anthropic Claude Opus 5.6 at effort high compared it with the page of the print and wrote the reason, 30 December 2026. Claude Opus 5.6 at effort max followed the argument once more at the page. Not yet reviewed by a human reader.

[Source](../../SOURCES.md#src-ef1df31916b67b) · EGA13-CORR-037 · [Original passage or record](http://www.numdam.org/item/PMIHES_1961__11__5_0/)

## EGA13-CORR-038

**Documented** · error in the mathematics

EGA III\_2, 6.5.14, proof of (i), p. 152

*Version*  
French print · EGA

**Reading or claim**

~~~~text
The print has: Sous les hypothèses de (i), $S$, $X$ et $Z$ sont noethériens.
~~~~

**Correction or proposal**

~~~~text
Sous les hypothèses de (i), $X$ et $Z$ sont noethériens.
~~~~

**Evidence**

~~~~text
Condition (i) of (6.5.13) supposes $X$ and $Z=X\times_SY$ locally noetherian and $X$ flat over $S$, and says nothing about $S$. Let $S=Y$ be the spectrum of a valuation ring that is not noetherian and $X$ the spectrum of its field of fractions. Then $X$ is flat over $S$ and $X=Z$ is noetherian, but $S$ is not. The proof uses only that $X$ and $Z$ are noetherian, so the corollary is right.
~~~~

**Attribution**  
Found by OpenAI Codex in August and September 2026, while it transcribed and translated the volumes. Anthropic Claude Opus 5.6 at effort high compared it with the page of the print and wrote the reason, 30 December 2026. Claude Opus 5.6 at effort max followed the argument once more at the page. Not yet reviewed by a human reader.

[Source](../../SOURCES.md#src-ef1df31916b67b) · EGA13-CORR-038 · [Original passage or record](http://www.numdam.org/item/PMIHES_1963__17__5_0/)

## EGA13-CORR-041

**Documented** · error in the mathematics

EGA III\_2, 6.7.10, p. 163

*Version*  
French print · EGA

**Reading or claim**

~~~~text
The print has: Il est clair que le bicomplexe $C^\bullet(\mathfrak{U}^{(i)},\mathscr{P}_\bullet^{(i)})=L_{\bullet\bullet}^{(i)}$ peut être considéré canoniquement comme un sous-bicomplexe de $C^\bullet(u_i^{-1}(\mathfrak{U}^{(i)}),u_i^*(\mathscr{P}_\bullet^{(i)}))$
~~~~

**Correction or proposal**

~~~~text
Il est clair que l'on a un homomorphisme canonique du bicomplexe $C^\bullet(\mathfrak{U}^{(i)},\mathscr{P}_\bullet^{(i)})=L_{\bullet\bullet}^{(i)}$ dans $C^\bullet(u_i^{-1}(\mathfrak{U}^{(i)}),u_i^*(\mathscr{P}_\bullet^{(i)}))$
~~~~

**Evidence**

~~~~text
The map $\Gamma(U,\mathscr{P})\to\Gamma(u^{-1}(U),u^*(\mathscr{P}))$ need not be injective. For $X=\operatorname{Spec}(\mathbf{Z})$, $X'=\operatorname{Spec}(\mathbf{Z}/2\mathbf{Z})$, $\mathscr{P}=\mathscr{O}_X$ in degree 0 and the covering of $X$ by $X$ alone, it is $\mathbf{Z}\to\mathbf{Z}/2\mathbf{Z}$. The text uses only that there is a homomorphism, which is composed with another one, so the rest is not affected.
~~~~

**Attribution**  
Found by OpenAI Codex in August and September 2026, while it transcribed and translated the volumes. Anthropic Claude Opus 5.6 at effort high compared it with the page of the print and wrote the reason, 30 December 2026. Claude Opus 5.6 at effort max followed the argument once more at the page. Not yet reviewed by a human reader.

[Source](../../SOURCES.md#src-ef1df31916b67b) · EGA13-CORR-041 · [Original passage or record](http://www.numdam.org/item/PMIHES_1963__17__5_0/)

## EGA13-CORR-042

**Reported** · misprint in a word

EGA III\_2, 6.7.11, p. 164

*Version*  
French print · EGA

**Reading or claim**

~~~~text
The print has: pour chaque $i$ un complexe de $\mathscr{O}_{X^{(i)}}$-Modules quasi-cohérents $\mathscr{P}_\bullet^{(i)}$ limités inférieurement
~~~~

**Correction or proposal**

~~~~text
pour chaque $i$ un complexe de $\mathscr{O}_{X^{(i)}}$-Modules quasi-cohérents $\mathscr{P}_\bullet^{(i)}$ limité inférieurement
~~~~

**Evidence**

~~~~text
It is the complex that is bounded below, not the Modules, so the adjective is singular, as in (6.7.3).
~~~~

**Attribution**  
Found by OpenAI Codex in August and September 2026, while it transcribed and translated the volumes. Anthropic Claude Opus 5.6 at effort high compared it with the page of the print and wrote the reason, 30 December 2026. Not yet reviewed by a human reader.

[Source](../../SOURCES.md#src-ef1df31916b67b) · EGA13-CORR-042 · [Original passage or record](http://www.numdam.org/item/PMIHES_1963__17__5_0/)

## EGA13-CORR-039

**Reported** · misprint in a formula

EGA III\_2, 6.7.3, p. 158

*Version*  
French print · EGA

**Reading or claim**

~~~~text
The print has: $f_i:X_i\to Y_i$ un $S$-morphisme séparé et quasi-compact de $S$-préschémas
~~~~

**Correction or proposal**

~~~~text
$f_i:X^{(i)}\to Y^{(i)}$ un $S$-morphisme séparé et quasi-compact de $S$-préschémas
~~~~

**Evidence**

~~~~text
The preschemes are called $X^{(i)}$ and $Y^{(i)}$ in all of 6.7 and in the rest of this theorem, which goes on with « $\mathscr{O}_{X^{(i)}}$-Modules » and « $Y=Y^{(1)}\times_SY^{(2)}$ ».
~~~~

**Attribution**  
Found by OpenAI Codex in August and September 2026, while it transcribed and translated the volumes. Anthropic Claude Opus 5.6 at effort high compared it with the page of the print and wrote the reason, 30 December 2026. Not yet reviewed by a human reader.

[Source](../../SOURCES.md#src-ef1df31916b67b) · EGA13-CORR-039 · [Original passage or record](http://www.numdam.org/item/PMIHES_1963__17__5_0/)

## EGA13-CORR-040

**Documented** · error in the mathematics

EGA III\_2, 6.7.3, pp. 158-159

*Version*  
French print · EGA

**Reading or claim**

~~~~text
The print has: tel que si $V^{(i)}$ est un ouvert affine de $Y^{(i)}$ ($i=1,2$) et $V=V^{(1)}\times_SV^{(2)}$, on ait $\mathscr{T}\!or_\bullet^S(f_1,f_2;\mathscr{P}_\bullet^{(1)},\mathscr{P}_\bullet^{(2)})|V=(\mathbf{Tor}_\bullet^S(f_1^{-1}(V^{(1)}),f_2^{-1}(V^{(2)});\ldots))^\sim$
~~~~

**Correction or proposal**

~~~~text
tel que si $S_0$ est un ouvert affine de $S$, $V^{(i)}$ un ouvert affine de $Y^{(i)}$ au-dessus de $S_0$ ($i=1,2$) et $V=V^{(1)}\times_{S_0}V^{(2)}$, on ait $\mathscr{T}\!or_\bullet^S(f_1,f_2;\mathscr{P}_\bullet^{(1)},\mathscr{P}_\bullet^{(2)})|V=(\mathbf{Tor}_\bullet^{S_0}(f_1^{-1}(V^{(1)}),f_2^{-1}(V^{(2)});\ldots))^\sim$
~~~~

**Evidence**

~~~~text
The right side is the Module on an affine scheme $V$ that belongs to a module, and the $\mathbf{Tor}$ of preschemes was defined only over an affine base. For $S$ not separated $V$ need not be affine: if $S$ is the affine plane with doubled origin and $V^{(1)}=Y^{(1)}$, $V^{(2)}=Y^{(2)}$ are the two planes from which it is glued, then $V$ is the plane without the origin. The construction in (6.7.2), which the theorem sums up, takes the $Y^{(i)}$ over one affine open set of $S$. The existence of the functor is not affected.
~~~~

**Attribution**  
Found by OpenAI Codex in August and September 2026, while it transcribed and translated the volumes. Anthropic Claude Opus 5.6 at effort high compared it with the page of the print and wrote the reason, 30 December 2026. Claude Opus 5.6 at effort max followed the argument once more at the page. Not yet reviewed by a human reader.

[Source](../../SOURCES.md#src-ef1df31916b67b) · EGA13-CORR-040 · [Original passage or record](http://www.numdam.org/item/PMIHES_1963__17__5_0/)

## EGA13-CORR-043

**Reported** · misprint in a formula

EGA III\_2, 7.3.11, end of the proof, p. 185

*Version*  
French print · EGA

**Reading or claim**

~~~~text
The print has: $\operatorname{rang}_{\boldsymbol{k}(x_j)}(T_{q+1}(A)\otimes_A\boldsymbol{k}(x_j))=\operatorname{rang}_kT_{q+1}(k)$ pour tout $i$
~~~~

**Correction or proposal**

~~~~text
$\operatorname{rang}_{\boldsymbol{k}(x_j)}(T_{q+1}(A)\otimes_A\boldsymbol{k}(x_j))=\operatorname{rang}_kT_{q+1}(k)$ pour tout $j$
~~~~

**Evidence**

~~~~text
The generic points of the irreducible components are called $x_j$, and there is no $i$ in the formula.
~~~~

**Attribution**  
Found by OpenAI Codex in August and September 2026, while it transcribed and translated the volumes. Anthropic Claude Opus 5.6 at effort high compared it with the page of the print and wrote the reason, 30 December 2026. Not yet reviewed by a human reader.

[Source](../../SOURCES.md#src-ef1df31916b67b) · EGA13-CORR-043 · [Original passage or record](http://www.numdam.org/item/PMIHES_1963__17__5_0/)

## EGA13-CORR-044

**Documented** · error in the mathematics

EGA III\_2, 7.4.2, proof that b) implies c), p. 187

*Version*  
French print · EGA

**Reading or claim**

~~~~text
The print has: Comme les $P_i$ sont plats, on a $Z'_i(P_\bullet\otimes M)=Z'_i(P_\bullet)\otimes M$, $Z_i(P_\bullet\otimes M)=Z_i(P_\bullet)\otimes M$ et $B_i(P_\bullet\otimes M)=B_i(P_\bullet)\otimes M$
~~~~

**Correction or proposal**

~~~~text
Comme $P_p$, $Z'_p(P_\bullet)$ et $B_p(P_\bullet)$ sont plats, on a $Z'_p(P_\bullet\otimes M)=Z'_p(P_\bullet)\otimes M$, $Z_{p+1}(P_\bullet\otimes M)=Z_{p+1}(P_\bullet)\otimes M$ et $B_p(P_\bullet\otimes M)=B_p(P_\bullet)\otimes M$
~~~~

**Evidence**

~~~~text
Flatness of the $P_i$ gives the first formula, for all $i$, but not the other two. Take $A=\mathbf{Z}$, $M=\mathbf{Z}/2\mathbf{Z}$, $P_1=P_0=\mathbf{Z}$, all other $P_i=0$, and multiplication by 2 as differential; condition b) holds for $p=1$. Then $Z_1(P_\bullet)=0$, but $Z_1(P_\bullet\otimes M)=\mathbf{Z}/2\mathbf{Z}$; and $B_0(P_\bullet)\otimes M=\mathbf{Z}/2\mathbf{Z}$, but $B_0(P_\bullet\otimes M)=0$. In the degrees $p$ and $p+1$, where $P'_\bullet$ differs from $P_\bullet$, the formulas follow from the exact sequences $0\to B_p\to P_p\to Z'_p\to0$ and $0\to Z_{p+1}\to P_{p+1}\to B_p\to0$ with $Z'_p$ and $B_p$ flat, and this is enough for $H_i(P_\bullet\otimes M)=H_i(P'_\bullet\otimes M)$. The proposition is right. Under condition b) $B_p(P_\bullet)$ is flat, as the text notes after the proof.
~~~~

**Attribution**  
Found by OpenAI Codex in August and September 2026, while it transcribed and translated the volumes. Anthropic Claude Opus 5.6 at effort high compared it with the page of the print and wrote the reason, 30 December 2026. Claude Opus 5.6 at effort max followed the argument once more at the page. Not yet reviewed by a human reader.

[Source](../../SOURCES.md#src-ef1df31916b67b) · EGA13-CORR-044 · [Original passage or record](http://www.numdam.org/item/PMIHES_1963__17__5_0/)

## EGA13-CORR-045

**Documented** · error in the mathematics

EGA III\_2, 7.4.2, proof that b) implies c), p. 187

*Version*  
French print · EGA

**Reading or claim**

~~~~text
The print has: Si $Z_{p+1}(P_\bullet)=\operatorname{Ker}(P_{p+1}\to P_p)$, on a une suite exacte $0\to Z_{p+1}(P_\bullet)\to P_{p+1}\to Z'_p(P_\bullet)\to0$
~~~~

**Correction or proposal**

~~~~text
Si $Z_{p+1}(P_\bullet)=\operatorname{Ker}(P_{p+1}\to P_p)$, on a une suite exacte $0\to Z_{p+1}(P_\bullet)\to P_{p+1}\to P_p\to Z'_p(P_\bullet)\to0$
~~~~

**Evidence**

~~~~text
$Z'_p(P_\bullet)$ is the cokernel of $P_{p+1}\to P_p$, so there is no such map from $P_{p+1}$ onto it: for $P_{p+1}=P_p=A$ with the identity as differential, $Z_{p+1}$ and $Z'_p$ are 0, while $P_{p+1}$ is not. The conclusion that $Z_{p+1}(P_\bullet)$ is flat holds: the image $B_p$ of $P_{p+1}$ in $P_p$ is the kernel of $P_p\to Z'_p$ and is flat, and $Z_{p+1}$ is the kernel of $P_{p+1}\to B_p$.
~~~~

**Attribution**  
Seen by Anthropic Claude Opus 5.6 at effort high while it compared other places, 30 December 2026. Claude Opus 5.6 at effort max followed the argument once more at the page. Not yet reviewed by a human reader.

[Source](../../SOURCES.md#src-ef1df31916b67b) · EGA13-CORR-045 · [Original passage or record](http://www.numdam.org/item/PMIHES_1963__17__5_0/)

## EGA13-CORR-046

**Reported** · misprint in a formula

EGA III\_2, 7.6.11, proof that c) implies a), p. 197

*Version*  
French print · EGA

**Reading or claim**

~~~~text
The print has: appliquons (7.6.11.6) en remplaçant $P_0$ et $P_1$ par $P_p$ et $P_{p-1}$; l'hypothèse c) appliquée au module $Z'_p$ donne $\operatorname{rang}_kR\geqslant\operatorname{rang}_kS$
~~~~

**Correction or proposal**

~~~~text
appliquons (7.6.11.6) en remplaçant $P_0$ et $P_1$ par $P_{p-1}$ et $P_p$; l'hypothèse c) appliquée au module $Z'_{p-1}$ donne $\operatorname{rang}_kR\geqslant\operatorname{rang}_kS$
~~~~

**Evidence**

~~~~text
The lemma is about a complex $P_1\to P_0$, and here it is applied to $P_p\to P_{p-1}$, so $P_1$ becomes $P_p$ and $P_0$ becomes $P_{p-1}$. Then $Z'_0=\operatorname{Coker}(P_1\to P_0)$ becomes $Z'_{p-1}=\operatorname{Coker}(P_p\to P_{p-1})$. The exact sequence (7.6.11.7) reads $0\to\operatorname{Tor}_2^A(Z'_{p-1},k)\to S\to R\to\operatorname{Tor}_1^A(Z'_{p-1},k)\to0$, which gives the inequality.
~~~~

**Attribution**  
Found by OpenAI Codex in August and September 2026, while it transcribed and translated the volumes. Anthropic Claude Opus 5.6 at effort high compared it with the page of the print and wrote the reason, 30 December 2026. Not yet reviewed by a human reader.

[Source](../../SOURCES.md#src-ef1df31916b67b) · EGA13-CORR-046 · [Original passage or record](http://www.numdam.org/item/PMIHES_1963__17__5_0/)

## EGA13-CORR-047

**Reported** · misprint in a formula

EGA III\_2, 7.7.9, (i), p. 203

*Version*  
French print · EGA

**Reading or claim**

~~~~text
The print has: et $\mathscr{G}$ par $\mathscr{G}'=\mathscr{G}\otimes_{\mathscr{O}_Y}\mathscr{O}_{X'}$
~~~~

**Correction or proposal**

~~~~text
et $\mathscr{G}$ par $\mathscr{G}'=\mathscr{G}\otimes_{\mathscr{O}_X}\mathscr{O}_{X'}$
~~~~

**Evidence**

~~~~text
$\mathscr{G}'$ is the inverse image on $X'$ of the $\mathscr{O}_X$-Module $\mathscr{G}$, so the tensor product is over $\mathscr{O}_X$, as for $\mathscr{F}\otimes_{\mathscr{O}_X}\mathscr{O}_{X'}$ just before. With $\mathscr{O}_Y$ one would get a Module on $X\times_YX'$.
~~~~

**Attribution**  
Found by OpenAI Codex in August and September 2026, while it transcribed and translated the volumes. Anthropic Claude Opus 5.6 at effort high compared it with the page of the print and wrote the reason, 30 December 2026. Not yet reviewed by a human reader.

[Source](../../SOURCES.md#src-ef1df31916b67b) · EGA13-CORR-047 · [Original passage or record](http://www.numdam.org/item/PMIHES_1963__17__5_0/)

## EGA13-CORR-048

**Reported** · misprint in a formula

EGA III\_2, 7.7.9, (i), p. 203

*Version*  
French print · EGA

**Reading or claim**

~~~~text
The print has: $\mathscr{E}'_1\to\mathscr{E}'_0\to\mathscr{G}'\to0$ avec $\mathscr{E}'_i=\mathscr{E}_i\otimes_{\mathscr{O}_Y}\mathscr{O}_{X'}$
~~~~

**Correction or proposal**

~~~~text
$\mathscr{E}'_1\to\mathscr{E}'_0\to\mathscr{G}'\to0$ avec $\mathscr{E}'_i=\mathscr{E}_i\otimes_{\mathscr{O}_X}\mathscr{O}_{X'}$
~~~~

**Evidence**

~~~~text
The $\mathscr{E}_i$ are $\mathscr{O}_X$-Modules and the $\mathscr{E}'_i$ their inverse images on $X'$. The exact sequence is the inverse image of $\mathscr{E}_1\to\mathscr{E}_0\to\mathscr{G}\to0$.
~~~~

**Attribution**  
Found by OpenAI Codex in August and September 2026, while it transcribed and translated the volumes. Anthropic Claude Opus 5.6 at effort high compared it with the page of the print and wrote the reason, 30 December 2026. Not yet reviewed by a human reader.

[Source](../../SOURCES.md#src-ef1df31916b67b) · EGA13-CORR-048 · [Original passage or record](http://www.numdam.org/item/PMIHES_1963__17__5_0/)

## EGA13-CORR-049

**Documented** · error in the mathematics

EGA III\_2, Errata et Addenda, Liste 2, (Err\_III, 10), correction to (I, 5.3.9), p. 220 (88)

*Version*  
French print · EGA

**Reading or claim**

~~~~text
The print has: pour tout $x\in X$ et tout voisinage affine $U$ de $x$ dans $X$, $U\times_SU$ est un voisinage affine de $\Delta_X(x)$
~~~~

**Correction or proposal**

~~~~text
pour tout $x\in X$, tout voisinage affine $W$ de l'image de $x$ dans $S$ et tout voisinage affine $U$ de $x$ dans $X$ dont l'image dans $S$ est contenue dans $W$, $U\times_SU=U\times_WU$ est un voisinage affine de $\Delta_X(x)$
~~~~

**Evidence**

~~~~text
If $S$ is not separated, $U\times_SU$ need not be affine for $U$ affine. Let $S$ be the affine plane with doubled origin and $X=U$ the sum of the two affine planes $U_1,U_2$ from which it is glued. Then $U$ is affine, but $U_1\times_SU_2$, which is open and closed in $U\times_SU$, is the plane without the origin and is not affine. With $U$ over an affine open set $W$ of $S$ the argument is right, and $S$ may indeed be replaced by an affine scheme, as the text does next. The proposition (I, 5.3.9) is not affected.
~~~~

**Attribution**  
Found by OpenAI Codex in August and September 2026, while it transcribed and translated the volumes. Anthropic Claude Opus 5.6 at effort high compared it with the page of the print and wrote the reason, 30 December 2026. Claude Opus 5.6 at effort max followed the argument once more at the page. Not yet reviewed by a human reader.

[Source](../../SOURCES.md#src-ef1df31916b67b) · EGA13-CORR-049 · [Original passage or record](http://www.numdam.org/item/PMIHES_1963__17__5_0/)

## PRINT-EGA-0480

**Reported** · printed reading

p. 169 · Proof of (6.9.6): 'les complexes Tor^S\_{q\_i}(P^(i)., O\_S') sont nuls pour q ≠ 0 (6.5.8)'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
q ≠ 0, without the index i (crop)
~~~~

**Correction or proposal**

~~~~text
$q_i\ne0$
~~~~

**Evidence**

~~~~text
The index of the Tor is q_i. The TeX silently corrects; the fix restores the printed reading.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:479 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:479

## PRINT-EGA-0481

**Reported** · printed reading

p. 173 · Scholie (6.10.4), display: 'X = X\_1 ×\_S X\_2 × . . . ×\_S X\_n'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
X_1, X_2, X_n with subscripts; second × without S; baseline dots (enlarged crop)
~~~~

**Correction or proposal**

~~~~text
X=X^{(1)}\times_SX^{(2)}\times\ldots\times_SX^{(n)}
~~~~

**Evidence**

~~~~text
Misprint: the factors are the X^{(i)} of (6.10.1) (f_i : X^{(i)}→Y^{(i)}); the print has X_1, X_2, X_n. The TeX silently corrects it; the fix restores the printed reading. The bare × before the dots and the baseline dots are the printed reading, not part of the misprint (kept in 'corrected').
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:480 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:480

## PRINT-EGA-0482

**Reported** · printed reading

p. 173 · Théorème (6.10.5): 'des O\_Y-Modules de la forme O\_Y^{mi}'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
exponent 'mi': the i is on the line of the m, same size, not a subscript (crop at 8x)
~~~~

**Correction or proposal**

~~~~text
\mathscr O_Y^{m_i}
~~~~

**Evidence**

~~~~text
Misprint: the exponent is m_i (the rank of the term L_i). The TeX silently corrects it; the fix restores the printed reading.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:481 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:481

## PRINT-EGA-0483

**Reported** · printed reading

p. 174 · Théorème (6.10.5): '(qui est un complexe de O\_{Y'}-modules localement libres de type fini)'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
lower-case 'modules' after O_{Y'} (enlarged crop)
~~~~

**Correction or proposal**

~~~~text
$\mathscr O_{Y'}$-Modules localement
~~~~

**Evidence**

~~~~text
Misprint: sheaves of modules are O_Y-Modules with a capital M everywhere else. The TeX silently corrects it; the fix restores the printed reading.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:482 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:482

## PRINT-EGA-0484

**Reported** · printed reading

p. 174 · proof of (6.10.5): 'quasi-cohérents et Y-libres (6.10.3, (ii))'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
'(6.10.3, (ii))' (enlarged crop)
~~~~

**Correction or proposal**

~~~~text
(6.10.3, (iii))
~~~~

**Evidence**

~~~~text
Misprint: the freeness of R• comes from (6.10.3, (iii)); (ii) is the quasi-isomorphism remark, cited correctly twice later on the page. The TeX silently corrects it; the fix restores the printed reading.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:483 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:483

## PRINT-EGA-0469

**Reported** · printed reading

p. 181 · Proposition (7.3.1) f): 'T\_p(A\_s)→T\_p(k)', subscript of the last T

*Version*  
French print · EGA

**Reading or claim**

~~~~text
the third p of the line is bold italic: heavier strokes than the two p's before it (enlarged crop; dark pixels 160 against 107 and 110 at the same size, stroke 4 px against 3 px)
~~~~

**Correction or proposal**

~~~~text
T_p(k)
~~~~

**Evidence**

~~~~text
Wrong-fount bold p in the print; the TeX silently corrects it. The fix restores the printed reading (apply after the display-to-inline edit above; its old string survives that edit).
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:468 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:468

## PRINT-EGA-0470

**Reported** · printed reading

p. 189 · Lemme (7.4.7.2): 'Pour tout A-module de type fini, posons K(M)=...'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
'Pour tout A-module de type fini' (no M; enlarged crop)
~~~~

**Correction or proposal**

~~~~text
Pour tout $A$-module $M$ de type fini
~~~~

**Evidence**

~~~~text
The TeX keeps the printed reading. The variable M used in K(M), C(M) is never introduced.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:469 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:469

## PRINT-EGA-0474

**Reported** · printed reading

p. 193 · Remarques (7.6.4)(i): 'E^2\_{pq}=Tor\_q^A(H\_q(P\_•), M)=Tor\_p^A(T\_q(A), M)'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
the first Tor has the index q: Tor_q^A(H_q(P_•), M) (enlarged crop)
~~~~

**Correction or proposal**

~~~~text
\operatorname{Tor}_p^A\bigl(H_q(P_\bullet),M\bigr)
~~~~

**Evidence**

~~~~text
Misprint in the print: E^2_{pq}=Tor_p^A(H_q(P_•),M), as the second member Tor_p^A(T_q(A),M) shows. The TeX silently corrected it; the fix restores the printed reading.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:473 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:473

## PRINT-EGA-0475

**Reported** · printed reading

p. 195 · proof of (7.6.9)(i): 'on ait f(a)=x et f(b)=y (II, 7.1.9)'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
f(b)=y (enlarged crop)
~~~~

**Correction or proposal**

~~~~text
$f(b)=x'$
~~~~

**Evidence**

~~~~text
Misprint in the print: the generic point b must map to the generization x' (no y is defined; the inequality to prove is d_p(x')<=d_p(x)). The TeX keeps the printed reading.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:474 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:474

## PRINT-EGA-0486

**Reported** · printed reading

p. 197 · 'le dual M̌ d'un A-module M de type fini M est réflexif'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
an extra M after 'de type fini' (no check accent; enlarged crop): 'de type fini M est réflexif'
~~~~

**Correction or proposal**

~~~~text
le dual $\check M$ d'un $A$-module $M$ de type fini est réflexif
~~~~

**Evidence**

~~~~text
Misprint in the print: M is repeated. The TeX silently corrected it; the fix restores the printed reading.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:485 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:485

## PRINT-EGA-0487

**Reported** · printed reading

p. 198 · (7.7.1), 'le terme de degré j est P\_{-j}'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
roman P_{-j}, not script (enlarged crop)
~~~~

**Correction or proposal**

~~~~text
$\mathscr P_{-j}$
~~~~

**Evidence**

~~~~text
Wrong-font letter in the print (the term of the complex script P^• is script P_{-j}). The TeX silently corrected it; the fix restores the printed reading.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:486 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:486

## PRINT-EGA-0489

**Reported** · printed reading

p. 200 · proof of (7.7.5), 'F' en un sous-O\_X-Module G' de G'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
O_X (enlarged crop)
~~~~

**Correction or proposal**

~~~~text
sous-$\mathscr O_Y$-Module
~~~~

**Evidence**

~~~~text
Misprint in the print (same as the previous finding). The TeX silently corrected it; the fix restores the printed reading.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:488 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:488

## PRINT-EGA-0488

**Reported** · printed reading

p. 200 · proof of (7.7.5), 'on prolonge en effet F en un O\_X-Module quasi-cohérent G'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
O_X (enlarged crop)
~~~~

**Correction or proposal**

~~~~text
$\mathscr F$ en un $\mathscr O_Y$-Module
~~~~

**Evidence**

~~~~text
Misprint in the print: G extends the (O_Y|U)-Module F to Y, so it is an O_Y-Module (as the sentence before says). The TeX silently corrected it; the fix restores the printed reading.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:487 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:487

## PRINT-EGA-0491

**Reported** · printed reading

p. 202 · Corollaire (7.7.8), first display line: 'T(M) = f\_\*(Hom\_{O\_Y}(G, F⊗\_{O\_Y} M))'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
script Hom with subscript O_Y (enlarged crop)
~~~~

**Correction or proposal**

~~~~text
\mathscr{H}\!om_{\mathscr O_X}(\mathscr G,\mathscr F\otimes_{\mathscr O_Y}\mathscr M)
~~~~

**Evidence**

~~~~text
G and F⊗M are O_X-Modules (the next line and the proof have Hom_{O_X}); the TeX silently corrects O_Y to O_X. The edit restores the printed O_Y.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:490 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:490

## PRINT-EGA-0490

**Reported** · printed reading

p. 202 · Corollaire (7.7.8): 'F est Y-plat : (ii) G est isomorphe'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
a colon after 'Y-plat' (checked on a 5x crop: two round dots, no comma tail)
~~~~

**Correction or proposal**

~~~~text
$Y$-plat ;
~~~~

**Evidence**

~~~~text
The print separates the conditions (i), (ii) with a colon where a semicolon is meant; the TeX silently corrects it. The edit restores the printed colon.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:489 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:489

## PRINT-EGA-0492

**Reported** · printed reading

p. 203 · Remarques (7.7.9) (i): right side 'Ě\_i⊗\_{O\_X}(F⊗\_{O\_Y} M)'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
M without a prime on the right side (enlarged crop)
~~~~

**Correction or proposal**

~~~~text
\check{\mathscr E}_i\otimes_{\mathscr O_X}(\mathscr F\otimes_{\mathscr O_Y}\mathscr M')
~~~~

**Evidence**

~~~~text
Both sides concern the O_{Y'}-Module M' (M is not in play here); the TeX silently corrects. The edit restores the printed M.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:491 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:491

## PRINT-EGA-0493

**Reported** · printed reading

p. 204 · Remarques (7.7.12) (i): right side of 'H\_i(L'\_•⊗M)=H\_i(L'\_•⊗M) pour i&lt;i\_1-1'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
L'_• with a prime on the right side too (enlarged crop)
~~~~

**Correction or proposal**

~~~~text
\mathscr H_i(\mathscr L_\bullet\otimes_{\mathscr O_Y}\mathscr M)
~~~~

**Evidence**

~~~~text
The comparison is between L'_• and L_• (as in the case i=i_1-1 two lines later); the TeX silently corrects. The edit restores the printed prime.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:492 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:492

## PRINT-EGA-0494

**Reported** · printed reading

p. 205 · (7.8.4.2), left side: '(H^{-p}(f, P^•))\|U)⊗\_{O\_Y\|U} M'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
two opening and three closing parentheses (enlarged crop)
~~~~

**Correction or proposal**

~~~~text
((\mathscr H^{-p}(f,\mathscr P^\bullet))|U)\otimes_{\mathscr O_Y|U}\mathscr M
~~~~

**Evidence**

~~~~text
Unbalanced parentheses in the print; the TeX silently adds the missing one. The edit restores the printed reading (it removes the first of the two opening parentheses).
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:493 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:493

## PRINT-EGA-0495

**Reported** · printed reading

p. 206 · same sentence: 'cohérent F plat sur Y'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
roman capital F (enlarged crop)
~~~~

**Correction or proposal**

~~~~text
$\mathscr F$
~~~~

**Evidence**

~~~~text
Wrong-font letter in the print (the sheaf is script F, as in the formula that follows); the TeX silently corrects. Roman capitals are italic in the TeX (GLOBAL_ISSUES item 17).
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:494 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:494

## PRINT-EGA-0505

**Reported** · printed reading

p. 207 · Corollaire (7.8.9), first line: '(7.8.6), il existe un voisinage ouvert U de y,'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
the comma after (7.8.6) and 'il' in bold (bold italic 'il'; 2.5x crop beside the normal 'existe' and the normal comma after 'y')
~~~~

**Correction or proposal**

~~~~text
, il existe un voisinage ouvert $U$ de $y$, un
~~~~

**Evidence**

~~~~text
Wrong-fount sorts. The TeX silently corrects; the fix reproduces the bold (\textbf inside the italic statement gives bold italic).
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:504 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:504

## PRINT-EGA-0506

**Reported** · printed reading

p. 207 · Corollaire (7.8.9): 'un isomorphisme de foncteurs en le O\_U-Module quasi-cohérent M :'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
bold upright roman M (side-by-side crop with the normal roman A and U); the formula (7.8.9.1) has script M
~~~~

**Correction or proposal**

~~~~text
quasi-cohérent
$\mathscr M$ :
~~~~

**Evidence**

~~~~text
Wrong-fount letter for script M. The TeX silently corrects; the fix restores the printed bold M.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:505 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:505

## PRINT-EGA-0507

**Reported** · printed reading

p. 208 · (7.9.1.1), second member 'rang\_p(M\_p)'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
the subscript p of this rang looks bold Fraktur (8x stack: about 1.24x the ink of the first subscript, 1.12x that of M_p)
~~~~

**Correction or proposal**

~~~~text
=\operatorname{rang}_{\mathfrak p}(M_{\mathfrak p})
~~~~

**Evidence**

~~~~text
Possible wrong-fount sort; low confidence (ink gain, not a clear bold). Apply only after a look at the print.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:506 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:506

## PRINT-EGA-0508

**Reported** · printed reading

p. 208 · Proof of (7.9.2): 'la formule (7.9.1.2) n'est autre que'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
(7.9.1.2)
~~~~

**Correction or proposal**

~~~~text
(7.9.2.1)
~~~~

**Evidence**

~~~~text
Wrong formula number: the formula proved is (7.9.2.1); no (7.9.1.2) exists. The TeX keeps the printed reading.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:507 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:507

## PRINT-EGA-0509

**Reported** · printed reading

p. 208 · Théorème (7.9.4): 'T.(M) = H^.(f, P^. ⊗\_{O\_Y} M)'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
H with superscript bullet only, no minus (4x crop); (7.7.1.1) on p. 198 prints H^{-n}
~~~~

**Correction or proposal**

~~~~text
=\mathscr H^{-\bullet}
~~~~

**Evidence**

~~~~text
The print drops the minus of (7.7.1.1), which it cites. The TeX silently corrects; the fix restores the printed reading. Disjoint from the two display halves.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:508 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:508

## PRINT-EGA-0511

**Reported** · printed reading

p. 210 · Proof of (7.9.8), display 'rang\_{k(y)} T\_{i\_0}(k(y)) = EP(f, P.; y)'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
no sign factor
~~~~

**Correction or proposal**

~~~~text
=(-1)^{i_0}\operatorname{EP}(f,\mathscr P_\bullet;y)
~~~~

**Evidence**

~~~~text
Since EP(f, P.; y) = Σ(-1)^i rang T_i(k(y)) and T_i(k(y)) = 0 for i ≠ i_0, the rank equals (-1)^{i_0} EP(f, P.; y), as the statement says; the display omits the sign. The TeX keeps the printed reading.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:510 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:510

## PRINT-EGA-0513

**Reported** · printed reading

p. 211 · Proof of (7.9.11): 'on peut se borner au cas où P. est réduit'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
'au' and 'où' in bold, 'cas' normal (3x crop)
~~~~

**Correction or proposal**

~~~~text
se borner au cas
où $\mathscr P_\bullet$
~~~~

**Evidence**

~~~~text
Wrong-fount words. The TeX silently corrects; the fix reproduces the bold.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:512 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:512

## PRINT-EGA-0512

**Reported** · printed reading

p. 211 · Proposition (7.9.11): 'pour tous les points d'une même composante connexe'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
'd'une' in bold italic (crop beside the normal italic words of the line)
~~~~

**Correction or proposal**

~~~~text
points d'une même
~~~~

**Evidence**

~~~~text
Wrong-fount word. The TeX silently corrects; the fix reproduces the bold (bold italic in the statement).
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:511 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:511

## PRINT-EGA-0518

**Reported** · printed reading

p. 220 · (Err\_III, 12): 'dire que F est un faisceau de torsion'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
roman capital F (wrong fount) where the rest of the passage has the script 𝓕
~~~~

**Correction or proposal**

~~~~text
$\mathscr F$
~~~~

**Evidence**

~~~~text
Silent correction in the TeX; the fix restores the printed letter (the edition's $F$ for the print's upright capital). Checked on a 3x crop, next to 'type fini 𝓕' on the line above.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:517 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:517

## PRINT-EGA-0519

**Reported** · printed reading

p. 222 · (Err\_III, 29): 'dans (I, 9.3.4)'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
lower-case 'dans' after the label (every other item starts with a capital)
~~~~

**Correction or proposal**

~~~~text
Dans
~~~~

**Evidence**

~~~~text
The TeX keeps the printed reading.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:518 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:518

## PRINT-EGA-0318

**Reported** · printed reading

p. 84 · End of proof of (1.1.4): 'l'hypothèse de récurrence de ce lemme (1.1.4.1) donnent'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
l'hypothèse de récurrence de ce lemme ... donnent
~~~~

**Correction or proposal**

~~~~text
l'hypothèse de récurrence et ce lemme
~~~~

**Evidence**

~~~~text
Enlarged crop: the print has 'de' where the plural 'donnent' requires 'et'. The TeX silently corrects it; the fix restores the printed reading.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:317 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:317

## PRINT-EGA-0316

**Reported** · printed reading

p. 84 · Proof of (1.1.4.1): 'H\_p(K\_1⊗L\_•)=K\_1⊗H\_{v−1}(L\_•) pour tout p'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
K_1⊗H_{v−1}(L_•): the subscript letter is an italic v
~~~~

**Correction or proposal**

~~~~text
K_1\otimes H_{p-1}(L_\bullet)
~~~~

**Evidence**

~~~~text
Enlarged crop (3x): the print has an italic v without descender where p is meant. The TeX silently corrects it; the fix restores the printed reading.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:315 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:315

## PRINT-EGA-0317

**Reported** · printed reading

p. 84 · Proof of (1.1.4.1): 'de la définition de H\_0(K⊗H\_p(L\_•)) et de H\_1(K\_•⊗H\_{p−1}(L\_•))'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
H_0(K⊗H_p(L_•)): K without the bullet subscript
~~~~

**Correction or proposal**

~~~~text
H_0(K_\bullet\otimes H_p(L_\bullet))
~~~~

**Evidence**

~~~~text
Enlarged crop (2x): no bullet under K in the first term (the second term has it). The TeX silently corrects it; the fix restores the printed reading.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:316 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:316

## PRINT-EGA-0331

**Reported** · printed reading

p. 87 · Corollaire (1.2.4), line 7 of the page: 'qu'il existe des g\_i∈Γ(U, ℱ) tels que Σ g\_i(f\_i\|U)=1\|U'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
g_i∈Γ(U, ℱ) (script F)
~~~~

**Correction or proposal**

~~~~text
$g_i\in\Gamma(U,\mathcal O_X)$
~~~~

**Evidence**

~~~~text
The TeX keeps the printed reading. Authors' errata (EGA III, ega3-7-fr.tex, item (III, 1.2.4)): 'Ligne 7 de la p. 87, remplacer Γ(U, ℱ) par Γ(U, 𝒪_X)'. The g_i must be sections of the structure sheaf for Σ g_i(f_i|U)=1|U to make sense.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:330 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:330

## PRINT-EGA-0332

**Reported** · printed reading

p. 87 · Corollaire (1.2.4), line 7: 'pour tout (𝒪\_X\|U)-Module quasi-cohérent 𝒢,'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
𝒢 (script G)
~~~~

**Correction or proposal**

~~~~text
$(\mathcal O_X\vert U)$-Module quasi-cohérent $\mathcal F$
~~~~

**Evidence**

~~~~text
The TeX keeps the printed reading. Authors' errata (EGA III, ega3-7-fr.tex, item (III, 1.2.4)): line 7 of p. 87, 'remplacer 𝒢 par ℱ'.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:331 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:331

## PRINT-EGA-0333

**Reported** · printed reading

p. 87 · Corollaire (1.2.4), line 8: 'on a H^p(𝔘, 𝒢)=0 pour p&gt;0'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
H^p(𝔘, 𝒢)
~~~~

**Correction or proposal**

~~~~text
$H^p(\mathfrak U,\mathcal F)=0$
~~~~

**Evidence**

~~~~text
The TeX keeps the printed reading. Authors' errata (EGA III, ega3-7-fr.tex, item (III, 1.2.4)): 'Ligne 8 de la p. 87, remplacer H^p(𝔘, 𝒢) par H^p(𝔘, ℱ)'.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:332 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:332

## PRINT-EGA-0334

**Reported** · printed reading

p. 89 · Corollaire (1.4.3), first words: 'Soient. X un schéma dont l'espace sous-jacent'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
'Soient.' with a full stop before X
~~~~

**Correction or proposal**

~~~~text
Soient $X$ un schéma dont
~~~~

**Evidence**

~~~~text
The TeX silently corrects the print; the fix restores the printed reading. 4x crop: a full stop of the same size and shape as the one after (1.4.3), not a speck.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:333 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:333

## PRINT-EGA-0351

**Reported** · printed reading

p. 94 · proof of (1.4.16): 'Spec(B) → Spec(A) est plat, il résulte de (1.4.1) que l'on a' (1.4.16.1)

*Version*  
French print · EGA

**Reading or claim**

~~~~text
(1.4.1) (crop)
~~~~

**Correction or proposal**

~~~~text
(\hyperref[III.1.4.15-fr]{1.4.15})
~~~~

**Evidence**

~~~~text
The TeX keeps the printed reading. The isomorphism (1.4.16.1) H^i(X⊗_A B, F⊗_A B) = H^i(X, F)⊗_A B is the flat base change of (1.4.15) (X separated over A, Spec(B) → Spec(A) flat: exactly its hypotheses); (1.4.1) is the comparison of Čech and sheaf cohomology for affine covers. The corrected edition already reads (1.4.15).
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:350 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:350

## PRINT-EGA-0350

**Reported** · printed reading

p. 94 · same line: upper limit p of the second ∩ in U'\_s = ∩\_{k=0}^p U'\_{i\_k}

*Version*  
French print · EGA

**Reading or claim**

~~~~text
the second p looks bold italic (heavier strokes than the first limit p and than the p of C^p on this page; about 35% more ink at the same size, enlarged crops)
~~~~

**Correction or proposal**

~~~~text
p
~~~~

**Evidence**

~~~~text
Possibly a wrong-fount sort (the bold s of U_s is set next to it); possibly only heavier inking. The TeX has a plain p (silent correction if the bold is real). Apply after the inline 'posons' edit if both are accepted.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:349 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:349

## PRINT-EGA-0353

**Reported** · printed reading

p. 95 · end of the proof of (1.4.17): 'la restriction à D(f) de la section f^n t + u(f^n s) ∈ Γ(X, G)'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
f^n t + u(f^n s) (crop)
~~~~

**Correction or proposal**

~~~~text
$f^nt+u(s)\in\Gamma(X,\mathcal G)$
~~~~

**Evidence**

~~~~text
The TeX keeps the printed reading. s is the section of F over X that extends f^n s' (two lines above), so u(s) restricts to u(f^n s') and f^{m+n}t' = f^n t'' + u(f^n s') is the restriction of f^n t + u(s); u(f^n s) would restrict to u(f^{2n} s'). The corrected edition already reads f^nt+u(s).
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:352 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:352

## PRINT-EGA-0352

**Reported** · printed reading

p. 95 · proof of (1.4.17), second paragraph: 'Vérifions maintenant d2)'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
d 2) (crop)
~~~~

**Correction or proposal**

~~~~text
\textit{d}\,1)
~~~~

**Evidence**

~~~~text
The TeX keeps the printed reading. In (I, 1.4.1) d1) is the extension condition (f^n t extends to a section over V) and d2) the vanishing condition; the first paragraph has just verified d2), and this paragraph proves the extension property (f^{m+n}t' is the restriction of a section over X), i.e. d1). The corrected edition already reads d~1).
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:351 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:351

## PRINT-EGA-0355

**Reported** · printed reading

p. 99 · Prop. (2.1.15): 'X = P(E) le fibré projectif défini par E, f : X → Y'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
roman capital E (not script) after 'défini par'
~~~~

**Correction or proposal**

~~~~text
$\mathcal E$
~~~~

**Evidence**

~~~~text
Checked on a crop: script ℰ in P(ℰ) just before, roman E here; the bundle is defined by the sheaf ℰ (E is only introduced in the proof, ℰ = Ẽ). The TeX silently corrects; the fix restores the printed reading.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:354 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:354

## PRINT-EGA-0354

**Reported** · printed reading

p. 99 · proof of (2.1.12): 'l'application S → H^0(X, O\_X(\*)) de la suite exacte (2.1.5.1) et l'application canonique α'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
(2.1.5.1)
~~~~

**Correction or proposal**

~~~~text
(\hyperref[III.2.1.5.2-fr]{2.1.5.2})
~~~~

**Evidence**

~~~~text
Checked on a crop: the print reads (2.1.5.1). The map S → H^0 belongs to the exact sequence (2.1.5.2); (2.1.5.1) is the isomorphism H^p ≅ H^{p+1} for p⩾1, not an exact sequence, and the same sentence cites (2.1.5.2) for the sequence two lines earlier. The TeX silently corrects; the fix restores the printed reading.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:353 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:353

## PRINT-EGA-0382

**Unresolved** · printed reading

p. 102 · Proof of (2.2.4): 'comme Supp(G) est fermé dans X et contenu dans Supp(F) ∩ Supp(H)'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
Supp(F) ∩ Supp(H) (intersection sign; enlarged crop)
~~~~

**Correction or proposal**

~~~~text
\operatorname{Supp}(\mathcal F)\cup\operatorname{Supp}(\mathcal H)
~~~~

**Evidence**

~~~~text
In the exact sequence F -> G -> H, G_x = 0 wherever F_x = H_x = 0, so Supp(G) lies in the union Supp(F) ∪ Supp(H) (which is proper over Y, as the argument needs); it need not lie in the intersection (take H = 0, G = F). The TeX keeps the printed ∩. · Not found: the corrected edition gives (2.2.4) with the hypothesis 'le support de Im(F -> G) soit propre sur Y' and a proof through G_1 = Im(F -> G) and the reduction to H = 0; the sentence 'Supp(G) ... contenu dans Supp(F) ∩ Supp(H)' does not occur in it, so there is nothing to edit. (In the printed proof the union is the correct reading: G_x = 0 wherever F_x = H_x = 0.)
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:381 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:381

## PRINT-EGA-0510

**Unresolved** · printed reading

p. 210 · Proof of (7.9.7): 'et (1.4.14.5), la question étant locale'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
(1.4.14.5): old-style figure 1 (x-height, like the 1 of 6.2.1) and a full stop, not a bold I and a comma (4x crop); p. 212 prints the same (1.4.14.5)
~~~~

**Correction or proposal**

~~~~text
(I, 4.14.5)
~~~~

**Evidence**

~~~~text
The printed reference is defective: EGA III has no (1.4.14.5) ((1.4.14) has no sub-items) and EGA I (1960) has no 4.14.5. The TeX's (I, 4.14.5) is a conjectural correction; 'corrected' repeats it but the intended target is unverified. Treat p. 212 (TeX line 3777) the same way. · The print's (1.4.14.5) cites nothing (no such item in EGA III; EGA I has no 4.14.5), and the edition's (I, 4.14.5) is only a conjecture. The fact used (a quasi-coherent sheaf on an affine whose module is flat is flat over the base) is, per the checkers' note to MISPRINTS:484, Lemme (1.4.15.5) of EGA III; that target cannot be checked from this batch. Settle together with 484.
~~~~

**Scope**  
The edition retained the printed reading.

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:509 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:509

## PRINT-EGA-0485

**Unresolved** · printed reading

p. 212 · proof of (7.9.14), 'On en conclut (...) que F est Y-plat'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
On en conclut (1.4.14.5) que
~~~~

**Correction or proposal**

~~~~text
(1.4.15.5)
~~~~

**Evidence**

~~~~text
Checked on a 2x crop: the print has (1.4.14.5) in old-style figures; the first character is the digit 1 (x-height, the same glyph as in 14) followed by a full stop, not a bold I and a comma. The printed number is a misprint: EGA III has no (1.4.14.5) ((1.4.14) has no sub-items) and EGA I has no 4.14. The fact used (M_(g) a flat A-module, so the sheaf it defines on X_g is Y-flat) is Lemme (1.4.15.5) (ega3-1-fr.tex, label III.1.4.15.5-fr). The TeX's (I, 4.14.5) is neither the printed nor the correct reading; the diplomatic text takes the printed one. · Same defective (1.4.14.5) as p. 210 (MISPRINTS:509). The proposed (1.4.15.5) (Lemme, ega3-1-fr.tex) is plausible, but its content is not on this page or elsewhere in this batch, so it is not verified here; the edition still has the conjectural (I, 4.14.5).
~~~~

**Scope**  
The edition retained the printed reading.

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:484 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:484
