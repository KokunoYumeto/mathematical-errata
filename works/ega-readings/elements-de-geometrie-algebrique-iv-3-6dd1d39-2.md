# Éléments de géométrie algébrique · IV-3

Alexander Grothendieck, with Jean Dieudonné

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented · 22 reported · 2 unresolved

## EGA4-CORR-059

**Reported** · wrong reference

EGA IV\_3, 12.2.1, proof, p. 180

*Version*  
French print · EGA

**Reading or claim**

~~~~text
The print has: ((x) se déduisant aussitôt de (xi) et de (4.7.14))
~~~~

**Correction or proposal**

~~~~text
((x) se déduisant aussitôt de (xi) et de (4.7.13))
~~~~

**Evidence**

~~~~text
There is no (4.7.14); n° 4.7 ends with Proposition (4.7.13), which gives the criterion by total multiplicity 1 for a Module to be geometrically integral at a point.
~~~~

**Attribution**  
Found by OpenAI Codex in August and September 2026, while it transcribed and translated the volumes. Anthropic Claude Opus 5.6 at effort high compared it with the page of the print and wrote the reason, 30 December 2026. Not yet reviewed by a human reader.

[Source](../../SOURCES.md#src-701e0e638b3117) · EGA4-CORR-059 · [Original passage or record](http://www.numdam.org/item/PMIHES_1966__28__5_0/)

## EGA4-CORR-060

**Documented** · error in the mathematics

EGA IV\_3, 12.3.2, (ii), p. 184

*Version*  
French print · EGA

**Reading or claim**

~~~~text
The print has: où $\operatorname{Tor.dim}_B(M)$ est le plus petit entier $i$ tel que $\operatorname{Tor}^B_j(M,N)=0$ pour tout $j\geqslant i$ et tout B-module $N$
~~~~

**Correction or proposal**

~~~~text
où $\operatorname{Tor.dim}_B(M)$ est le plus petit entier $i$ tel que $\operatorname{Tor}^B_j(M,N)=0$ pour tout $j>i$ et tout B-module $N$
~~~~

**Evidence**

~~~~text
With $j\geqslant i$ the number is one too large and the equality (12.3.2.1) is false. For $A=B=M=k$ a field, the projective dimension is 0, but $\operatorname{Tor}_0(k,k)=k\neq0$, so the smallest $i$ of the text is 1. The proof uses the definition with $j>i$: from $\operatorname{Tor.dim}_B(M)=n$ it takes $\operatorname{Tor}^B_{n+1}(M,N)=0$ and no more.
~~~~

**Scope**  
With this definition the formula (12.3.2.1) and its proof are right.

**Attribution**  
Found by OpenAI Codex in August and September 2026, while it transcribed and translated the volumes. Anthropic Claude Opus 5.6 at effort high compared it with the page of the print and wrote the reason, 30 December 2026. Claude Opus 5.6 at effort max followed the argument once more at the page. Not yet reviewed by a human reader.

[Source](../../SOURCES.md#src-701e0e638b3117) · EGA4-CORR-060 · [Original passage or record](http://www.numdam.org/item/PMIHES_1966__28__5_0/)

## EGA4-CORR-061

**Reported** · wrong reference

EGA IV\_3, 15.2.3, (v), p. 228

*Version*  
French print · EGA

**Reading or claim**

~~~~text
The print has: dont le corps résiduel est extension séparable de $\boldsymbol{k}(y)$, en vertu de (11.6.4)
~~~~

**Correction or proposal**

~~~~text
dont le corps résiduel est extension séparable de $\boldsymbol{k}(y)$, en vertu de (11.6.2)
~~~~

**Evidence**

~~~~text
There is no (11.6.4); n° 11.6 ends with Corollary (11.6.2). That corollary is the descent of flatness for a unibranch integral local ring and a local ring dominating it, which is the situation here.
~~~~

**Attribution**  
Found by OpenAI Codex in August and September 2026, while it transcribed and translated the volumes. Anthropic Claude Opus 5.6 at effort high compared it with the page of the print and wrote the reason, 30 December 2026. Not yet reviewed by a human reader.

[Source](../../SOURCES.md#src-701e0e638b3117) · EGA4-CORR-061 · [Original passage or record](http://www.numdam.org/item/PMIHES_1966__28__5_0/)

## EGA4-CORR-062

**Documented** · error in the mathematics

EGA IV\_3, 15.6.4, proof, p. 238

*Version*  
French print · EGA

**Reading or claim**

~~~~text
The print has: $f'=f_{(Y')}:X'\to Y'$, qui est un morphisme de type fini universellement ouvert aux points de $f'^{-1}(z)$
~~~~

**Correction or proposal**

~~~~text
$f'=f_{(Y')}:X'\to Y'$, qui est un morphisme de type fini universellement ouvert aux points de $f'^{-1}(z)$ au-dessus de $X_y^0$
~~~~

**Evidence**

~~~~text
The proposition assumes that $f$ is universally open only at the points of $X_y^0$, the connected component of $f^{-1}(y)$ that contains $g(y)$. At other points of the fibre this may fail: let $Y$ be the spectrum of a discrete valuation ring with closed point $y$, $X$ the disjoint union of $Y$ and $\operatorname{Spec}(\boldsymbol{k}(y))$, and $g$ the section with values in $Y$; then $f$ is not open at the second point over $y$. The later part of the proof uses only the points over $X_y^0$, since the rest of the fibre is removed first.
~~~~

**Scope**  
The proposition and the rest of its proof are right.

**Attribution**  
Found by OpenAI Codex in August and September 2026, while it transcribed and translated the volumes. Anthropic Claude Opus 5.6 at effort high compared it with the page of the print and wrote the reason, 30 December 2026. Claude Opus 5.6 at effort max followed the argument once more at the page. Not yet reviewed by a human reader.

[Source](../../SOURCES.md#src-701e0e638b3117) · EGA4-CORR-062 · [Original passage or record](http://www.numdam.org/item/PMIHES_1966__28__5_0/)

## EGA4-CORR-058

**Documented** · error in the mathematics

EGA IV\_3, 8.11.5, proof that c) implies a), p. 43

*Version*  
French print · EGA

**Reading or claim**

~~~~text
The print has: l'homomorphisme correspondant $\boldsymbol{k}(y)=\mathscr{O}_y/\mathfrak{m}_y\to\mathscr{A}_y/\mathfrak{m}_y\mathscr{A}_y$ soit bijectif
~~~~

**Correction or proposal**

~~~~text
l'homomorphisme correspondant $\boldsymbol{k}(y)=\mathscr{O}_y/\mathfrak{m}_y\to\mathscr{A}_y/\mathfrak{m}_y\mathscr{A}_y$ soit surjectif
~~~~

**Evidence**

~~~~text
Condition c) allows the fibre $f^{-1}(y)$ to be empty. For such a point $\mathscr{A}_y/\mathfrak{m}_y\mathscr{A}_y=0$, and the map from $\boldsymbol{k}(y)$ is surjective but not injective; this happens for every closed immersion at the points outside its image. Surjectivity holds in both cases, and it is all that Nakayama's lemma needs.
~~~~

**Scope**  
The proposition is right.

**Attribution**  
Found by OpenAI Codex in August and September 2026, while it transcribed and translated the volumes. Anthropic Claude Opus 5.6 at effort high compared it with the page of the print and wrote the reason, 30 December 2026. Claude Opus 5.6 at effort max followed the argument once more at the page. Not yet reviewed by a human reader.

[Source](../../SOURCES.md#src-701e0e638b3117) · EGA4-CORR-058 · [Original passage or record](http://www.numdam.org/item/PMIHES_1966__28__5_0/)

## EGA4-CORR-050

**Reported** · misprint in a formula

EGA IV\_3, 8.2.4, proof, p. 9

*Version*  
French print · EGA

**Reading or claim**

~~~~text
The print has: L'hypothèse que les $u_\lambda$ sont des T-morphismes entraîne que les morphismes $f_\lambda\circ u_\lambda:S\to T$ sont tous les mêmes
~~~~

**Correction or proposal**

~~~~text
L'hypothèse que les $u_{\lambda\mu}$ sont des T-morphismes entraîne que les morphismes $f_\lambda\circ u_\lambda:S\to T$ sont tous les mêmes
~~~~

**Evidence**

~~~~text
At this point $S$ is a limit in $\boldsymbol{C}$ only and has no structure of object over $T$ yet; it gets one from this very sentence. The hypothesis is that $(S_\lambda,u_{\lambda\mu})$ is a projective system in $\boldsymbol{C}_T$, that is $f_\lambda\circ u_{\lambda\mu}=f_\mu$, and with $u_\lambda=u_{\lambda\mu}\circ u_\mu$ this gives $f_\lambda\circ u_\lambda=f_\mu\circ u_\mu$.
~~~~

**Attribution**  
Found by OpenAI Codex in August and September 2026, while it transcribed and translated the volumes. Anthropic Claude Opus 5.6 at effort high compared it with the page of the print and wrote the reason, 30 December 2026. Not yet reviewed by a human reader.

[Source](../../SOURCES.md#src-701e0e638b3117) · EGA4-CORR-050 · [Original passage or record](http://www.numdam.org/item/PMIHES_1966__28__5_0/)

## EGA4-CORR-051

**Reported** · misprint in a word

EGA IV\_3, 8.5.2, (ii), proof, p. 22

*Version*  
French print · EGA

**Reading or claim**

~~~~text
The print has: il existe pour tout couple $(i,j)$ un isomorphisme $\theta_{ij}:\mathscr{F}_i|U_{ij\lambda}\xrightarrow{\sim}\mathscr{F}_j|U_{ij\lambda}$, tels que $u_\lambda^*(\theta_{ij})$ soit l'automorphisme identique
~~~~

**Correction or proposal**

~~~~text
il existe pour tout couple $(i,j)$ un isomorphisme $\theta_{ij}:\mathscr{F}_i|U_{ij\lambda}\xrightarrow{\sim}\mathscr{F}_j|U_{ij\lambda}$, tel que $u_\lambda^*(\theta_{ij})$ soit l'automorphisme identique
~~~~

**Evidence**

~~~~text
« Tel » belongs to « un isomorphisme ». The same phrase six lines earlier has « tel que ».
~~~~

**Attribution**  
Found by OpenAI Codex in August and September 2026, while it transcribed and translated the volumes. Anthropic Claude Opus 5.6 at effort high compared it with the page of the print and wrote the reason, 30 December 2026. Not yet reviewed by a human reader.

[Source](../../SOURCES.md#src-701e0e638b3117) · EGA4-CORR-051 · [Original passage or record](http://www.numdam.org/item/PMIHES_1966__28__5_0/)

## EGA4-CORR-052

**Reported** · misprint in a formula

EGA IV\_3, 8.5.2, (ii), proof, p. 22

*Version*  
French print · EGA

**Reading or claim**

~~~~text
The print has: on a $u_\lambda^*(\theta'_{ij}\circ\theta'_{jk})=u_\lambda^*(\theta'_{ik})$ … $u_{\lambda\mu}^*(\theta'_{ik})=u_{\lambda\mu}^*(\theta'_{ij}\circ\theta'_{jk})$, donc les isomorphismes $u_{\lambda\mu}^*(\theta'_{ij}):u_{\lambda\mu}^*(\mathscr{F}_i)|U_{ij\mu}\xrightarrow{\sim}u_{\lambda\mu}^*(\mathscr{F}_j)|U_{ij\mu}$
~~~~

**Correction or proposal**

~~~~text
on a $u_\lambda^*(\theta'_{jk}\circ\theta'_{ij})=u_\lambda^*(\theta'_{ik})$ … $u_{\lambda\mu}^*(\theta'_{ik})=u_{\lambda\mu}^*(\theta'_{jk}\circ\theta'_{ij})$, donc les isomorphismes $u_{\lambda\mu}^*(\theta_{ij}):u_{\lambda\mu}^*(\mathscr{F}_i)|U_{ij\mu}\xrightarrow{\sim}u_{\lambda\mu}^*(\mathscr{F}_j)|U_{ij\mu}$
~~~~

**Evidence**

~~~~text
$\theta_{ij}$ goes from $\mathscr{F}_i$ to $\mathscr{F}_j$ and $\theta_{jk}$ from $\mathscr{F}_j$ to $\mathscr{F}_k$, so only $\theta'_{jk}\circ\theta'_{ij}$ can be formed. The $\theta'_{ij}$ are the restrictions to the triple intersections; the isomorphisms over $U_{ij\mu}$ with which one glues are those that come from $\theta_{ij}$.
~~~~

**Attribution**  
Found by OpenAI Codex in August and September 2026, while it transcribed and translated the volumes. Anthropic Claude Opus 5.6 at effort high compared it with the page of the print and wrote the reason, 30 December 2026. Not yet reviewed by a human reader.

[Source](../../SOURCES.md#src-701e0e638b3117) · EGA4-CORR-052 · [Original passage or record](http://www.numdam.org/item/PMIHES_1966__28__5_0/)

## EGA4-CORR-053

**Reported** · misprint in a formula

EGA IV\_3, 8.6.3.1, proof, p. 26

*Version*  
French print · EGA

**Reading or claim**

~~~~text
The print has: En recouvrant $S_\lambda$ par un nombre fini de voisinages $V(x_i)$
~~~~

**Correction or proposal**

~~~~text
En recouvrant $Z'_\lambda$ par un nombre fini de voisinages $V(x_i)$
~~~~

**Evidence**

~~~~text
The neighbourhoods $V(x)$ were constructed only for the points $x$ of the quasi-compact set $Z'_\lambda$, and what is wanted is an open set $U_\lambda$ containing $Z'_\lambda$. They need not cover $S_\lambda$: if $Z'_\lambda=Z''_\lambda$ is an affine line without the origin in the line, no neighbourhood of the origin meets it in a closed subset.
~~~~

**Attribution**  
Found by OpenAI Codex in August and September 2026, while it transcribed and translated the volumes. Anthropic Claude Opus 5.6 at effort high compared it with the page of the print and wrote the reason, 30 December 2026. Not yet reviewed by a human reader.

[Source](../../SOURCES.md#src-701e0e638b3117) · EGA4-CORR-053 · [Original passage or record](http://www.numdam.org/item/PMIHES_1966__28__5_0/)

## EGA4-CORR-055

**Reported** · omission

EGA IV\_3, 8.7.3, proof, p. 28

*Version*  
French print · EGA

**Reading or claim**

~~~~text
The print has: le corollaire résulte donc de (8.7.2) et de (8.4.3)
~~~~

**Correction or proposal**

~~~~text
le corollaire résulte donc de (8.7.2) et de (8.4.3) dans le cas a) ; dans le cas b), les $u_\lambda:S\to S_\lambda$ sont surjectifs (8.3.8), et il en résulte que, si $S$ est irréductible, tous les $S_\lambda$ le sont, et que, si les $S_\lambda$ sont irréductibles pour $\lambda\geqslant\lambda_0$, il en est de même de $S$
~~~~

**Evidence**

~~~~text
(8.4.3) supposes that the space $S$ is Noetherian, and in case b) of the corollary nothing of the kind is assumed. The corollary is true in this case: the inverse images of the open sets of the $S_\lambda$ form a base of the topology of $S$, two non-empty ones come from two non-empty open sets of one $S_\mu$, these meet if $S_\mu$ is irreducible, and the inverse image of their intersection is not empty because $u_\mu$ is surjective.
~~~~

**Attribution**  
Found by OpenAI Codex in August and September 2026, while it transcribed and translated the volumes. Anthropic Claude Opus 5.6 at effort high compared it with the page of the print and wrote the reason, 30 December 2026. Not yet reviewed by a human reader.

[Source](../../SOURCES.md#src-701e0e638b3117) · EGA4-CORR-055 · [Original passage or record](http://www.numdam.org/item/PMIHES_1966__28__5_0/)

## EGA4-CORR-054

**Reported** · wrong reference

EGA IV\_3, 8.7.4, p. 28

*Version*  
French print · EGA

**Reading or claim**

~~~~text
The print has: comme le montre l'exemple (8.4.4), où on prend l'anneau $A$ non réduit
~~~~

**Correction or proposal**

~~~~text
comme le montre l'exemple (8.4.6, (ii)), où on prend l'anneau $A$ non réduit
~~~~

**Evidence**

~~~~text
The example with $S_n=\operatorname{Spec}(A\times K)$ and $S=\operatorname{Spec}(K)$ is in Remark (8.4.6, (ii)). (8.4.4) is a proposition on connected limits and contains no ring $A$.
~~~~

**Attribution**  
Found by OpenAI Codex in August and September 2026, while it transcribed and translated the volumes. Anthropic Claude Opus 5.6 at effort high compared it with the page of the print and wrote the reason, 30 December 2026. Not yet reviewed by a human reader.

[Source](../../SOURCES.md#src-701e0e638b3117) · EGA4-CORR-054 · [Original passage or record](http://www.numdam.org/item/PMIHES_1966__28__5_0/)

## EGA4-CORR-056

**Reported** · misprint in a formula

EGA IV\_3, 8.8.2, (i), proof, p. 30

*Version*  
French print · EGA

**Reading or claim**

~~~~text
The print has: Comme les $V_{i\alpha}$ recouvrent $Y_\alpha$, on a $v_\alpha^{-1}(U_\alpha)=f'^{-1}(Y)=X$.
~~~~

**Correction or proposal**

~~~~text
Comme les $V_{i\alpha}$ recouvrent $f'_\alpha(X_\alpha)\cup f''_\alpha(X_\alpha)$, on a $v_\alpha^{-1}(U_\alpha)=X$.
~~~~

**Evidence**

~~~~text
The $V_{i\alpha}$ were chosen a few lines above as finitely many affine open sets whose union contains $f'_\alpha(X_\alpha)\cup f''_\alpha(X_\alpha)$. They do not cover $Y_\alpha$ in general, because $Y_\alpha$ is only locally of finite type and need not be quasi-compact. The conclusion $v_\alpha^{-1}(U_\alpha)=X$ needs only what was arranged.
~~~~

**Attribution**  
Found by OpenAI Codex in August and September 2026, while it transcribed and translated the volumes. Anthropic Claude Opus 5.6 at effort high compared it with the page of the print and wrote the reason, 30 December 2026. Not yet reviewed by a human reader.

[Source](../../SOURCES.md#src-701e0e638b3117) · EGA4-CORR-056 · [Original passage or record](http://www.numdam.org/item/PMIHES_1966__28__5_0/)

## EGA4-CORR-057

**Reported** · wrong reference

EGA IV\_3, 8.8.2, (ii), proof, p. 32

*Version*  
French print · EGA

**Reading or claim**

~~~~text
The print has: En vertu de (8.8.2.5), il existe un $\mu\geqslant\lambda$ et, pour tout couple $(r,s)$, un ouvert quasi-compact $Z_{rs\mu}$ de $Z_{r\mu}$
~~~~

**Correction or proposal**

~~~~text
En vertu de (8.2.11), il existe un $\mu\geqslant\lambda$ et, pour tout couple $(r,s)$, un ouvert quasi-compact $Z_{rs\mu}$ de $Z_{r\mu}$
~~~~

**Evidence**

~~~~text
That a quasi-compact open subset of the limit is the inverse image of one at a finite stage is (8.2.11). (8.8.2.5) is about isomorphisms between two preschemes of finite presentation.
~~~~

**Attribution**  
Found by OpenAI Codex in August and September 2026, while it transcribed and translated the volumes. Anthropic Claude Opus 5.6 at effort high compared it with the page of the print and wrote the reason, 30 December 2026. Not yet reviewed by a human reader.

[Source](../../SOURCES.md#src-701e0e638b3117) · EGA4-CORR-057 · [Original passage or record](http://www.numdam.org/item/PMIHES_1966__28__5_0/)

## PRINT-EGA-0810

**Reported** · printed reading

p. 69 · proof of (9.5.5): 'composantes irréductibles Z\_{iη}, qui sont localement fermées dans X.'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
localement fermées dans X. (no subscript η; the full stop follows X directly)
~~~~

**Correction or proposal**

~~~~text
X_\eta
~~~~

**Evidence**

~~~~text
The components Z_{iη} of Z_η are locally closed in X_η, not in general in X (X_η need not be locally closed in X); the next sentence deduces Z_i from local closedness in X_η. The TeX silently corrects; the diplomatic text takes the printed X.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:809 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:809

## PRINT-EGA-0811

**Reported** · printed reading

p. 69 · proof of (9.5.5): 'un sous-préschéma de X ayant Z\_i pour espace sous-jacent Z\_i (et encore noté Z\_i)'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
pour espace sous-jacent Z_i (et encore noté Z_i)
~~~~

**Correction or proposal**

~~~~text
pour espace sous-jacent (et encore
~~~~

**Evidence**

~~~~text
The print repeats Z_i ('ayant Z_i pour espace sous-jacent Z_i'). The TeX silently drops the second Z_i; the diplomatic text restores it.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:810 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:810

## PRINT-EGA-0808

**Reported** · printed reading

p. 70 · proof of (9.5.6): 'il y a un voisinage U de η dans S tel que pour s∈S, C\_s=C⊗\_A k(s) soit ... sans torsion'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
s∈S (crop p70_s2_sinS.png)
~~~~

**Correction or proposal**

~~~~text
$s\in U$
~~~~

**Evidence**

~~~~text
The neighbourhood U just obtained from (9.4.8) is where C_s is torsion-free; with 's∈S' the U is never used. The TeX keeps the printed S (also in the r20 corrected edition); the corrected edition should read s∈U.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:807 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:807

## PRINT-EGA-0816

**Reported** · printed reading

p. 75 · case 2 of E', end: 'n'est pas une immersion ce qui achève la démonstration dans le cas de E''

*Version*  
French print · EGA

**Reading or claim**

~~~~text
no comma after 'immersion' (line end; enlarged crops p75_s2_immersion*.png)
~~~~

**Correction or proposal**

~~~~text
immersion, ce qui achève
~~~~

**Evidence**

~~~~text
Comma dropped in the print (the parallel sentence above has ', ce qui prouve'). The TeX silently supplies it; the diplomatic text follows the print.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:815 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:815

## PRINT-EGA-0815

**Reported** · printed reading

p. 75 · case 2 of E', first sentence: 'mais que le morphisme X→P((f\_\*(L))\_η) ne soit pas une immersion'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
X→P((f_*(𝓛))_η): X without the subscript η (enlarged crop p75_s2_XP.png)
~~~~

**Correction or proposal**

~~~~text
$X_\eta\to\mathbf P((f_*(\mathcal L))_\eta)$
~~~~

**Evidence**

~~~~text
The morphism of the generic fibre is meant (cf. X_s→P((f_*(𝓛))_s) two lines below). The TeX silently corrects the print; the diplomatic text restores the printed X.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:814 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:814

## PRINT-EGA-0817

**Reported** · printed reading

p. 78 · 'dans un voisinage de η, on a V(𝔞\_x)=0, et par suite'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
V(𝔞_x)=0 with a zero (enlarged crop p78_s2_Vax.png), not Ø
~~~~

**Correction or proposal**

~~~~text
$V(\mathfrak a_x)=\varnothing$
~~~~

**Evidence**

~~~~text
The empty set is meant (Lemme (9.7.5.1) gives V(𝔞_s)=Ø; V(𝔞_η)=Ø two lines above). The TeX keeps the printed 0.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:816 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:816

## PRINT-EGA-0818

**Reported** · printed reading

p. 78 · proof of (9.7.6): 'chacun des (ℱ\_i)\_s est sans cycle premier associé pour s∈U'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
'sans cycle premier associé pour s∈U' (no 'immergé')
~~~~

**Correction or proposal**

~~~~text
sans cycle premier associé immergé pour $s\in U$
~~~~

**Evidence**

~~~~text
'immergé' is missing: what is to be proved is that (ℱ_i)_s has no embedded associated cycle (the next sentence uses that Ass((ℱ_i)_s) consists of the maximal points of (Y_i)_s). The TeX keeps the printed reading.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:817 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:817

## PRINT-EGA-0813

**Reported** · printed reading

p. 81 · 3°, 'on a (X\_{ν(j)})\_s∩(X\_{ν(j+1)})\_s≠∅ (9.5.1) pour 1≤j≤m'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
pour 1⩽j⩽m
~~~~

**Correction or proposal**

~~~~text
$1\leqslant j\leqslant m-1$
~~~~

**Evidence**

~~~~text
Same slip as above: j+1 must stay in [1, m]; correct reading 1⩽j⩽m−1. The TeX keeps the printed reading.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:812 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:812

## PRINT-EGA-0812

**Reported** · printed reading

p. 81 · 3°, 'telle que Z\_{ν(j)}∩Z\_{ν(j+1)}≠∅ pour 1≤j≤m'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
pour 1⩽j⩽m (enlarged crop p81_zcap.png)
~~~~

**Correction or proposal**

~~~~text
$1\leqslant j\leqslant m-1$
~~~~

**Evidence**

~~~~text
Slip of the print: ν is defined on [1, m], so ν(j+1) does not exist for j=m; the condition is for 1⩽j⩽m−1 (consecutive pairs of the chain). Same slip in the second occurrence below. The TeX keeps the printed reading (right for the diplomatic edition).
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:811 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:811

## PRINT-EGA-0833

**Reported** · printed reading

p. 87 · proof of (9.8.8): 'la longueur géométrique de F\_s en x\_isα est également à celle de F\_η en x\_i'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
'est également à celle de' (crop p87_egalement.png)
~~~~

**Correction or proposal**

~~~~text
est égale à celle de
~~~~

**Evidence**

~~~~text
Ungrammatical: 'également' for 'égale' (the statement (9.8.6) used here says 'est égale à la longueur géométrique'). Not in the errata list of EGA IV part 4. The current edition also keeps 'également'.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:832 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:832

## PRINT-EGA-0820

**Reported** · printed reading

p. 98 · end of the proof of (10.2.1): 'des x∈X tels que s\_x≠0\_x, et y est fermé dans X. C.Q.F.D.'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
lower-case italic y (enlarged crop)
~~~~

**Correction or proposal**

~~~~text
et $Y$ est fermé
~~~~

**Evidence**

~~~~text
The closed set is the set Y of the x∈X with s_x≠0_x, named in the same sentence; y is not defined. Diplomatic TeX already right; in the corrected edition replace 'et $y$ est fermé' by the corrected reading.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:819 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:819

## PRINT-EGA-0819

**Reported** · printed reading

p. 98 · proof of (10.2.1): 'soit F\_0 le faisceau sur X image directe par l'injection canonique Y\_0→X\_0'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
'le faisceau sur X' (no subscript; enlarged crop)
~~~~

**Correction or proposal**

~~~~text
sur $X_0$ image directe par l'injection canonique $Y_0\to X_0$
~~~~

**Evidence**

~~~~text
F_0 is the direct image of the constant sheaf Z on Y_0 by Y_0→X_0, a sheaf on X_0 (it is isomorphic to f^*(F) and has the section s_0 over X_0). Diplomatic TeX already right; in the corrected edition replace 'sur $X$ image directe par l'injection canonique $Y_0\to X_0$' (once on the page) by the corrected reading.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:818 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:818

## PRINT-EGA-0888

**Unresolved** · printed reading

p. 206 · proof of (14.3.6), l. 3: 'considérons un morphisme de type fini g : Y''→U, et soient X''=X×\_Y Y'''

*Version*  
French print · EGA

**Reading or claim**

~~~~text
g : Y''→U (enlarged crop p206_s1_U.png)
~~~~

**Correction or proposal**

~~~~text
g:Y''\to Y
~~~~

**Evidence**

~~~~text
The TeX keeps the printed reading. No U is introduced in (14.3.6) or its proof, and the next lines use Y'' as a Y-scheme (X'' = X ×_Y Y'', 'Puisque Y'' est localement noethérien'); the base changes needed for (14.3.3.1, (i)) via (8.10.2) are Y-schemes of finite type, so Y is probably meant. Low confidence: U may stand for an affine open neighbourhood of y, as in the proof of (8.10.2); not in the authors' errata. The corrected edition (r20 current) also reads U. Coordinator's decision. · No U appears in the visible part of (14.3.6) or its proof, and Y'' is used as a Y-scheme, so Y may be meant; but U may denote an affine open neighbourhood of y as in (14.3.3.1, (i)) and (8.10.2). The page does not settle it; no erratum.
~~~~

**Scope**  
The edition retained the printed reading.

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:887 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:887

## PRINT-EGA-0917

**Unresolved** · printed reading

p. 242 · Proposition (15.7.2) c), l. 1: 'et dominant O domine un anneau local O\_x de X'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
bare script O at the end of the line, no subscript (crop p242_domO.png)
~~~~

**Correction or proposal**

~~~~text
dominant $\mathcal O_y$ domine
~~~~

**Evidence**

~~~~text
The TeX keeps the printed reading. The local ring O_y is meant (b): Y_1=Spec(O_y); proof of (15.7.4): 'dominant O_y'). In the continuation of page_242.tex: ega4-15-terminal-fr.tex, text before its first page marker (\oldpage[IV-3]{243}). · The place is in ega4-15-terminal-fr.tex before its first page marker (IV-3 243), outside the page text given for IV-3 242, so no exact edit can be checked. The correction itself is certain: in (15.7.2) c) the valuation ring dominates O_y (proof: 'A domine aussi O_y, donc par hypothèse'); the corrected edition should read 'dominant O_y domine'.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:916 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:916
