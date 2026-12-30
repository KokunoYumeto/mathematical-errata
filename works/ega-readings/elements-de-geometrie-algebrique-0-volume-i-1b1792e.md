# Éléments de géométrie algébrique · 0 (volume I)

Alexander Grothendieck, with Jean Dieudonné

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented · 33 reported

## EGA13-CORR-001

**Reported** · misprint in a formula

EGA 0\_I, 5.4.7, second paragraph, p. 51

*Version*  
French print · EGA

**Reading or claim**

~~~~text
The print has: l'automorphisme $u$ de $\mathscr{O}_X|U$ tel que $u_x(s_x)=\varepsilon_xs_x$ pour tout $x\in X$ et tout $s_x\in\mathscr{O}_x$
~~~~

**Correction or proposal**

~~~~text
l'automorphisme $u$ de $\mathscr{O}_X|U$ tel que $u_x(s_x)=\varepsilon_xs_x$ pour tout $x\in U$ et tout $s_x\in\mathscr{O}_x$
~~~~

**Evidence**

~~~~text
$\varepsilon$ is a section of $\mathscr{O}_X^*$ over $U$ and $u$ an automorphism of $\mathscr{O}_X|U$, so $\varepsilon_x$ and $u_x$ are defined only for $x\in U$.
~~~~

**Attribution**  
Found by OpenAI Codex in August and September 2026, while it transcribed and translated the volumes. Anthropic Claude Opus 5.6 at effort high compared it with the page of the print and wrote the reason, 30 December 2026. Not yet reviewed by a human reader.

[Source](../../SOURCES.md#src-ef1df31916b67b) · EGA13-CORR-001 · [Original passage or record](http://www.numdam.org/item/PMIHES_1960__4__5_0/)

## EGA13-CORR-002

**Reported** · misprint in a formula

EGA 0\_I, 5.5.4, p. 54

*Version*  
French print · EGA

**Reading or claim**

~~~~text
The print has: On en conclut que l'ensemble des $x\in X$ tels que $s_1(x),\ldots,s_p(x)$ soient linéairement indépendants est ouvert dans $X$
~~~~

**Correction or proposal**

~~~~text
On en conclut que l'ensemble des $x\in U$ tels que $s_1(x),\ldots,s_p(x)$ soient linéairement indépendants est ouvert dans $X$
~~~~

**Evidence**

~~~~text
The sections $s_1,\ldots,s_p$ are given over an open set $U$ of $X$, so $s_i(x)$ is defined only for $x\in U$. The set in question is open in $U$ and therefore in $X$.
~~~~

**Attribution**  
Found by OpenAI Codex in August and September 2026, while it transcribed and translated the volumes. Anthropic Claude Opus 5.6 at effort high compared it with the page of the print and wrote the reason, 30 December 2026. Not yet reviewed by a human reader.

[Source](../../SOURCES.md#src-ef1df31916b67b) · EGA13-CORR-002 · [Original passage or record](http://www.numdam.org/item/PMIHES_1960__4__5_0/)

## EGA4-CORR-001

**Documented** · error in the mathematics

EGA I, Chapter 0, 4.1.5, p. 38

*Version*  
French print · EGA

**Reading or claim**

~~~~text
The print has: on vérifie aisément que l'application canonique du préfaisceau $U\to\bigwedge^p\Gamma(U,\mathscr{F})$ dans le faisceau associé $\bigwedge^p\mathscr{F}$ est injective, et que pour tout $x\in X$, on a $(\bigwedge^p\mathscr{F})_x=\bigwedge^p(\mathscr{F}_x)$
~~~~

**Correction or proposal**

~~~~text
on vérifie aisément que pour tout $x\in X$, on a $(\bigwedge^p\mathscr{F})_x=\bigwedge^p(\mathscr{F}_x)$
~~~~

**Evidence**

~~~~text
The map to the associated sheaf need not be injective. On the projective line $X$ over a field $k$ take $\mathscr{A}=\mathscr{O}_X$, $\mathscr{F}=\mathscr{O}_X(1)$, $p=2$, $U=X$. Then $\Gamma(X,\mathscr{F})$ has rank 2 over $\Gamma(X,\mathscr{O}_X)=k$, so $\bigwedge^2\Gamma(X,\mathscr{F})$ has rank 1; but the sheaf $\bigwedge^2\mathscr{F}$ is 0, because the fibres of $\mathscr{F}$ are free of rank 1. The statement on the fibres is right.
~~~~

**Scope**  
The definition of the exterior powers is not affected.

**Attribution**  
Found by OpenAI Codex in August and September 2026, while it transcribed and translated the volumes. Anthropic Claude Opus 5.6 at effort high compared it with the page of the print and wrote the reason, 30 December 2026. Claude Opus 5.6 at effort max followed the argument once more at the page. Not yet reviewed by a human reader.

[Source](../../SOURCES.md#src-701e0e638b3117) · EGA4-CORR-001 · [Original passage or record](http://www.numdam.org/item/PMIHES_1960__4__5_0/)

## PRINT-EGA-0100

**Reported** · printed reading

p. 19 · (1.6.1), 'est un A-homomorphisme de M=M\_n dans M\_f'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
M=M_ı: the subscript is an italic dotless i (no dot visible; narrower than the italic n of the other M_n on the page), not n
~~~~

**Correction or proposal**

~~~~text
M=M_n
~~~~

**Evidence**

~~~~text
The TeX silently corrects the printed subscript. The glyph is complete (entry serif, exit hook) in a well-inked part of the line, so a wrong sort (i without its dot) is likelier than a broken n; M_i is an alternative transcription of the same reading.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:99 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:99

## PRINT-EGA-0052

**Reported** · printed reading

p. 21 · (2.1.3), 3rd paragraph: 'd'ensembles fermés non vides a une intersection non vide)'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
une inter-section non vide (hyphen in the middle of the line, not at a line break)
~~~~

**Correction or proposal**

~~~~text
une intersection non vide
~~~~

**Evidence**

~~~~text
Stray word-division hyphen left mid-line in the print (enlarged crop); the TeX silently corrects it. The printed reading is certain; medium only because it is a typographical rather than a textual misprint.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:51 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:51

## PRINT-EGA-0053

**Reported** · printed reading

p. 22 · (2.1.8), last sentence: 'l'ensemble des composantes irréductibles Z∩f^{-1}(Y) de f^{-1}(y)'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
Z∩f^{-1}(Y) with an upright capital Y
~~~~

**Correction or proposal**

~~~~text
$Z\cap f^{-1}(y)$
~~~~

**Evidence**

~~~~text
The TeX silently corrects the print. f^{-1}(Y) is all of X; the components meant are those of the fibre f^{-1}(y), as in the rest of (2.1.8). Checked on an enlarged crop.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:52 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:52

## PRINT-EGA-0076

**Reported** · printed reading

p. 30 · heading of (3.4.5), page line 6 (diagram not counted)

*Version*  
French print · EGA

**Reading or claim**

~~~~text
3.4.5) (no opening parenthesis)
~~~~

**Correction or proposal**

~~~~text
\textbf{(3.4.5)}
~~~~

**Evidence**

~~~~text
The print omits the opening parenthesis of the heading. The TeX silently corrects it: the env environment prints \textbf{(#1)}, so no page-level edit can restore the printed reading; it needs an env variant without the opening parenthesis (coordinator).
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:75 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:75

## PRINT-EGA-0054

**Reported** · printed reading

p. 32 · (3.5.4): 'on a, d'après (3.5.3.3), (3.5.4.2) et la définition de u^♭'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
la définition de u^♭ (italic u, not v; flat sign; checked on a crop against the u and v of the same page)
~~~~

**Correction or proposal**

~~~~text
et la définition de $v^\flat$
~~~~

**Evidence**

~~~~text
The print's u^♭ is a slip: u : 𝒢_2→ψ_*(ℱ) has no ♭ (♭ is defined in (3.5.3) for v : ψ^*(𝒢)→ℱ), and the first equality of the next display applies the definition of v^♭ to v = u^♯∘ψ^*(w). The TeX silently corrects the letter to v (and writes the letter b for ♭); the fix restores the printed u^♭.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:53 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:53

## PRINT-EGA-0101

**Reported** · printed reading

p. 36 · (4.1.1), 'et d'un ψ-morphisme θ : 𝒢→ℱ (3.5.1) de faisceaux d'anneaux'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
θ : 𝒢→ℱ (script G and script F)
~~~~

**Correction or proposal**

~~~~text
\theta:\mathcal{B}\to\mathcal{A}
~~~~

**Evidence**

~~~~text
The TeX keeps the printed reading. The morphism is (X, 𝒜)→(Y, ℬ), so θ is a ψ-morphism ℬ→𝒜 (cf. (4.2.1): 'θ un homomorphisme ℬ→ψ_*(𝒜)'); 𝒢 and ℱ are the letters of (3.5.1), not defined here.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:100 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:100

## PRINT-EGA-0102

**Reported** · printed reading

p. 39 · (4.2.1), '; ψ\_\*(A) est donc un faisceau d'anneaux sur Y'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
ψ_*(A) with a roman capital A
~~~~

**Correction or proposal**

~~~~text
\psi_*(\mathcal{A})
~~~~

**Evidence**

~~~~text
The structure sheaf is 𝒜 (the next line prints ℬ→ψ_*(𝒜)); the TeX silently corrects the print. The fix restores the printed reading.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:101 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:101

## PRINT-EGA-0108

**Reported** · printed reading

p. 44 · (4.4.8): 'Soit H un C-Module, u' un homomorphisme de H dans G ; le composé v'' = v∘v' est par définition l'homomorphisme de H dans F défini par H →(v') Ψ'\_\*(G) →(Ψ'\_\*(v)) Ψ'\_\*(Ψ\_\*(F))'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
u' (italic u with a prime; checked on a crop)
~~~~

**Correction or proposal**

~~~~text
$v'$ un homomorphisme de $\mathcal{H}$ dans $\mathcal{G}$
~~~~

**Evidence**

~~~~text
The homomorphism introduced here is the v' of v'' = v∘v', of the arrow labelled v' and of Ψ*(v'^♯) in the next display; u' occurs nowhere else in (4.4.8). Not in the authors' errata lists (EGA II, III, IV). The TeX keeps the printed reading.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:107 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:107

## PRINT-EGA-0110

**Reported** · printed reading

p. 45 · (5.1.3), line 18 of p. 45: 'et que toute somme directe de O\_X-Modules quasi-cohérents est un O\_X-Module quasi-cohérent'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
toute somme directe
~~~~

**Correction or proposal**

~~~~text
et que toute somme directe finie de $\mathcal{O}_X$-Modules quasi-cohérents est un $\mathcal{O}_X$-Module quasi-cohérent
~~~~

**Evidence**

~~~~text
Authors' errata (EGA III, Err_III 1; ega3/ega3-7-fr.tex): 'Dans (0_I, 5.1.3), ligne 18 de la p. 45, remplacer « somme directe » par « somme directe finie ».' An authors' correction rather than a typesetting slip. The TeX keeps the printed reading.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:109 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:109

## PRINT-EGA-0109

**Reported** · printed reading

p. 45 · (5.1.3), lines 16-17 of p. 45: 'il y a un voisinage ouvert U de x tel que F\|V soit isomorphe au conoyau d'un homomorphisme de la forme O\_X^(I)\|V→O\_X^(J)\|V'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
voisinage ouvert U de x … F|V … O_X^(I)|V→O_X^(J)|V (checked on a crop)
~~~~

**Correction or proposal**

~~~~text
un voisinage ouvert $U$ de $x$ tel que $\mathcal{F}|U$ soit isomorphe au \emph{conoyau} d'un homomorphisme de la forme $\mathcal{O}_X^{(I)}|U\to\mathcal{O}_X^{(J)}|U$
~~~~

**Evidence**

~~~~text
Authors' errata (EGA III, A) Erreurs typographiques; ega3/ega3-7-fr.tex): '(0_I, 5.1.3) Ligne 16 de la p. 45, remplacer F|V par F|U.' The errata names only the F|V of line 16; the two |V of line 17 need the same change for the sentence to be consistent (V is never introduced). The TeX keeps the printed reading.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:108 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:108

## PRINT-EGA-0103

**Reported** · printed reading

p. 46 · (5.2.4), 'comme f\_U est exact a droite (4.3.1) et commute aux sommes directes (4.3.2)'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
comme f_U est exact à droite (f_U without asterisk)
~~~~

**Correction or proposal**

~~~~text
comme $f_U^*$ est exact à droite
~~~~

**Evidence**

~~~~text
TeX keeps the printed reading. Right exactness and commuting with direct sums are properties of the functor f_U^*; the same argument in (5.3.11), p. 48, prints 'comme f_U^* est exact à droite'.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:102 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:102

## PRINT-EGA-0104

**Reported** · printed reading

p. 48 · (5.3.9), statement: 'alors il existe un voisinage ouvert U de X'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
un voisinage ouvert U de X (capital X)
~~~~

**Correction or proposal**

~~~~text
voisinage ouvert $U$ de $x$
~~~~

**Evidence**

~~~~text
TeX keeps the printed reading. The neighbourhood is of the point x (M is an O_x-module and F_x is to be isomorphic to M).
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:103 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:103

## PRINT-EGA-0105

**Reported** · printed reading

p. 49 · (5.4.3), 'Or, pour tout O\_X-Module F, on a un homomorphisme canonique O\_X -&gt; Hom(F,F) (5.3.7)'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
homomorphisme canonique 𝒪_X ⥲ 𝓗om_{𝒪_X}(𝓕, 𝓕) (arrow with tilde above)
~~~~

**Correction or proposal**

~~~~text
$\mathcal{O}_X\to\mathcal{H}\!om_{\mathcal{O}_X}(\mathcal{F},\mathcal{F})$
~~~~

**Evidence**

~~~~text
TeX keeps the printed isomorphism arrow. For an arbitrary F this map is only a homomorphism; the next sentence proves bijectivity only when F = L is invertible.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:104 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:104

## PRINT-EGA-0106

**Reported** · printed reading

p. 50 · (5.4.5), 'et lorsque L est localement libre, cet homomorphisme est bijectif'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
lorsque L est localement libre (roman capital L, not script)
~~~~

**Correction or proposal**

~~~~text
lorsque $\mathcal{L}$ est localement libre
~~~~

**Evidence**

~~~~text
TeX keeps the printed reading.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:105 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:105

## PRINT-EGA-0107

**Reported** · printed reading

p. 50 · (5.4.6), first paragraph: 'ou s\_n in Gamma(X, L^{(x)n}), s\_m in Gamma(X, L^{(x)n})'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
s_m∈Γ(X, 𝓛^{⊗n})
~~~~

**Correction or proposal**

~~~~text
$s_m\in\Gamma(X,\mathcal{L}^{\otimes m})$
~~~~

**Evidence**

~~~~text
TeX silently corrects the print's exponent (x)n to (x)m; the fix restores the printed reading.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:106 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:106

## PRINT-EGA-0114

**Reported** · printed reading

p. 51 · (5.4.7), last lines: '…il suffit de le prouver pour les applications H¹(𝔘, 𝒪\_X)→𝔐, et cela résulte alors de (3.3.2)'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
H¹(𝔘, 𝒪_X)→𝔐 (no star on 𝒪_X; checked on a crop)
~~~~

**Correction or proposal**

~~~~text
$H^1(\mathfrak{U},\mathcal{O}_X^*)\to\mathfrak{M}$
~~~~

**Evidence**

~~~~text
The maps φ_𝔘 are defined on H¹(𝔘, 𝒪_X^*) a few lines above; the star is missing in the print. The TeX keeps the printed reading.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:113 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:113

## PRINT-EGA-0115

**Reported** · printed reading

p. 52 · (5.4.8): 'Le foncteur f\*(ℒ) dans la catégorie des 𝒪\_X-Modules libres définit une application … de l'ensemble 𝔐(X) dans l'ensemble 𝔐(Y)'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
𝒪_X-Modules libres
~~~~

**Correction or proposal**

~~~~text
inversibles
~~~~

**Evidence**

~~~~text
𝔐(X) is a set of invertible 𝒪_X-Modules (5.4.7), so the functor must be taken on invertible Modules; 'libres' reads as a slip for 'inversibles'. Low confidence: possibly an authorial slip rather than a typesetting error, for the coordinator to decide whether to record it.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:114 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:114

## PRINT-EGA-0116

**Reported** · printed reading

p. 54 · (5.5.4): 'Soient s\_1, …, s\_p des sections de F au-dessus d'un ouvert U de X'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
F (an upright roman capital F, not the script ℱ; checked on a crop)
~~~~

**Correction or proposal**

~~~~text
$\mathcal{F}$
~~~~

**Evidence**

~~~~text
The sections are sections of the Module ℱ of the paragraph. Upright F in the print against italic $F$ in the TeX is GLOBAL_ISSUES item 17, not a page fix.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:115 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:115

## PRINT-EGA-0118

**Reported** · printed reading

p. 54 · (5.5.5): 'Il existe alors (5.5.4) un voisinage U⊂V de x tel que les s\_i(y) (1⩽i⩽n) forment une base de ℱ\_y/𝔪\_yℱ\_y pour tout y∈V'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
pour tout y∈V (checked on a crop)
~~~~

**Correction or proposal**

~~~~text
pour tout $y\in U$
~~~~

**Evidence**

~~~~text
U⊂V is the neighbourhood that (5.5.4) provides on which the s_i(y) form a basis, and the isomorphism that follows is over U; 'y∈V' should read 'y∈U'.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:117 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:117

## PRINT-EGA-0117

**Reported** · printed reading

p. 54 · (5.5.5): 'Pour qu'il existe un voisinage u de x∈X tel que u\|U soit injectif…'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
voisinage u (italic lower-case u; checked on a crop)
~~~~

**Correction or proposal**

~~~~text
$U$
~~~~

**Evidence**

~~~~text
The neighbourhood is U (u|U follows immediately; u is the homomorphism).
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:116 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:116

## PRINT-EGA-0112

**Reported** · printed reading

p. 65 · proof of (7.2.9), last sentence: 'autrement dit que 𝔍^{(n)}M = 𝔍^nM est le noyau de M → M\_n.'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
est le noyau de M→M_n
~~~~

**Correction or proposal**

~~~~text
est le noyau de $M\to M_{n-1}$
~~~~

**Evidence**

~~~~text
Index slip in the original: with M^{(n)} = {y : y_k = 0 for k < n} (and 𝔍^{(n+1)} = ker(A → A_n), (7.2.7)), M^{(n)} = 𝔍^nM is the kernel of M → M_{n-1}; the kernel of v_n : M → M_n is 𝔍^{n+1}M, as the statement says. Equivalent correction: '𝔍^{(n+1)}M = 𝔍^{n+1}M est le noyau de M → M_n'. The printed reading is certain.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:111 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:111

## PRINT-EGA-0111

**Reported** · printed reading

p. 65 · proof of (7.2.9): 'On est donc ramené à montrer que les classes des z\_h mod. M^{(0)} engendrent le module gradué grad(M)'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
mod. M^{(0)} (enlarged crop: superscript (0))
~~~~

**Correction or proposal**

~~~~text
mod. $M^{(1)}$
~~~~

**Evidence**

~~~~text
The proof defines M^{(n)} as the y = (y_k) with y_k = 0 for k < n, so M^{(0)} = M and every class mod. M^{(0)} is zero; the degree-0 part of grad(M) is M^{(0)}/M^{(1)} = M_0, generated by the z_h0. The printed reading is certain; the correction follows from that definition.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:110 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:110

## PRINT-EGA-0140

**Reported** · printed reading

p. 66 · (7.3.1), 1st sentence: '(resp. M̂ = lim M/J^nM)'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
index u under the second lim (a turned n); the lim of Â on the same line has n
~~~~

**Correction or proposal**

~~~~text
\widehat M=\varprojlim_n M/\mathfrak J^nM
~~~~

**Evidence**

~~~~text
Checked on an enlarged crop. The TeX keeps the printed reading. The limit is taken over n, the exponent of J^n, as for Â = lim_n A/J^n just before.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:139 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:139

## PRINT-EGA-0141

**Reported** · printed reading

p. 70 · (7.5.1): 'on a φ\_{λ,α}(y\_μ) ∈ J\_λ pour J\_μ ⊂ J\_λ et α ∉ H\_λ'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
φ_{λ,α}(y_μ)
~~~~

**Correction or proposal**

~~~~text
\varphi_{\mu,\alpha}(y_\mu)\in\mathfrak J_\lambda
~~~~

**Evidence**

~~~~text
The TeX keeps the printed reading. φ_{λ,α} is defined on B_λ; the coefficient of T^α in y_μ ∈ B_μ is φ_{μ,α}(y_μ), and the passage to the limit giving φ_α(y) ∈ J_λ needs φ_{μ,α}(y_μ) ∈ J_λ (mod J_μ) for J_μ ⊂ J_λ and α ∉ H_λ; read through B_μ → B_λ, φ_{λ,α}(y_μ) is the coefficient of y_λ, which is 0 by the definition of H_λ. Not in the errata lists 1-3.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:140 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:140

## PRINT-EGA-0142

**Reported** · printed reading

p. 70 · (7.5.2), second display: '\[(A{T\_1,…,T\_r}){T\_{r+1},…,T\_s} ⥲ A{T\_1,…,T\_s}'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
a stray opening bracket before the display, with no closing bracket
~~~~

**Correction or proposal**

~~~~text
(A\{T_1,\ldots,T_r\})\{T_{r+1},\ldots,T_s\}\xrightarrow{\sim}A\{T_1,\ldots,T_s\}
~~~~

**Evidence**

~~~~text
The TeX keeps the mark. It has the shape of a bracket but is rough-edged, like the inked spacing after 'dont' in l. 7 of this page, so it may be a printing artefact rather than a character; either way the corrected edition drops it. Its height is about that of the braces, so a plain [ would match the print better than \Bigl[.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:141 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:141

## PRINT-EGA-0123

**Reported** · printed reading

p. 71 · (7.5.4), proof of (ii), page line 13: 'le noyau 𝔍'\_i de u\_{0i} est l'ensemble des polynômes de A\_i\[T\_1, ..., T\_r\]'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
u_{0i} without prime
~~~~

**Correction or proposal**

~~~~text
$u'_{0i}$
~~~~

**Evidence**

~~~~text
Enlarged crop. The TeX silently corrects the print. 𝔍'_i is a set of polynomials in A'_i = A_i[T_1, ..., T_r], the kernel of u'_{0i}: A'_i → A'_0; u_{0i}: A_i → A_0 is the map of coefficient rings, with kernel 𝔍/𝔍^{i+1}.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:122 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:122

## PRINT-EGA-0124

**Reported** · printed reading

p. 71 · (7.5.4), proof of (ii), page line 17: 'Montrons que le noyau de u\_{ij} est 𝔍'\_j^{i+1}'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
u_{ij} without prime
~~~~

**Correction or proposal**

~~~~text
$u'_{ij}$
~~~~

**Evidence**

~~~~text
Enlarged crop. The TeX silently corrects the print. 𝔍'_j^{i+1} is an ideal of A'_j, so the map is u'_{ij}: A'_j → A'_i (as in the preceding sentences); the kernel of u_{ij}: A_j → A_i is 𝔍^{i+1}/𝔍^{j+1}.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:123 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:123

## PRINT-EGA-0125

**Reported** · printed reading

p. 72 · after Corollaire (7.6.3), last sentence: 'pour tout λ il existe n tel que f^n ∈ J\_λ, donc'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
f^n∈J_λ with a roman capital J, not the Fraktur 𝔍 used in the same lines
~~~~

**Correction or proposal**

~~~~text
$f^n\in\mathfrak J_\lambda$
~~~~

**Evidence**

~~~~text
Enlarged crop. The TeX silently corrects the print; the ideals of the fundamental system are 𝔍_λ.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:124 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:124

## PRINT-EGA-0126

**Reported** · printed reading

p. 73 · (7.6.9), page line 30: 'de la forme S^{-1}𝔞, où 𝔞 ⊃ J\_λ.'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
𝔞⊃J_λ with a roman capital J
~~~~

**Correction or proposal**

~~~~text
$\mathfrak a\supset\mathfrak J_\lambda$
~~~~

**Evidence**

~~~~text
Enlarged crop; same slip as on p. 72 (f^n ∈ J_λ). The TeX silently corrects the print.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:125 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:125

## PRINT-EGA-0127

**Reported** · printed reading

p. 75 · (7.7.1), 1st line: 'Soient A un anneau linéairement topologisé, M, N, deux A-modules'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
bold M (wrong-font sort: thick stems and serifs; the N beside it and the later M's are normal weight)
~~~~

**Correction or proposal**

~~~~text
$M$
~~~~

**Evidence**

~~~~text
Crop at 3x. The TeX silently corrects it. Medium only because it is a typographical (wrong-font) rather than a textual misprint; drop the edit if such slips are not to be reproduced.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:126 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:126

## PRINT-EGA-0113

**Reported** · printed reading

p. 76 · (7.7.6): 'il existe un A-homomorphisme continu et un seul w : (B⊗\_A C)^→D et un seul tel que u=w∘ρ et v=w∘σ'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
'et un seul' printed twice: '... continu et un seul w : (B⊗_A C)^→D et un seul tel que ...'
~~~~

**Correction or proposal**

~~~~text
il existe un $A$-homomorphisme continu et un seul $w:(B\otimes_A C)^\wedge\to D$ tel que $u=w\circ\rho$ et $v=w\circ\sigma$
~~~~

**Evidence**

~~~~text
The TeX keeps the printed reading (checked on a crop; the doubled phrase is certainly printed). The second 'et un seul' duplicates the first; medium only because the duplication is a slip of wording rather than of type.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:112 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:112
