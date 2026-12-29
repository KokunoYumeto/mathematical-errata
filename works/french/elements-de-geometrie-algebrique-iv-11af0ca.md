# Éléments de géométrie algébrique · IV

Alexander Grothendieck, with Jean Dieudonné

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

29 reported

## PRINT-EGA-1169

**Reported** · printed reading

p. 334 · entry 16.11.1, the binomial (p q)

*Version*  
French print · EGA

**Reading or claim**

~~~~text
a fraction bar between the bold p and q inside the parentheses (8x crop p334_binom8.png: a separate rule on the axis, under the foot serif of p); the binomials of the body (16.11.1.3)-(16.11.1.6), p. 53, have no bar
~~~~

**Correction or proposal**

~~~~text
\binom{\mathbf p}{\mathbf q}
~~~~

**Evidence**

~~~~text
The TeX silently corrects. \genfrac with an empty thickness gives the default fraction rule: the printed binomial with a bar.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:1168 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:1168

## PRINT-EGA-1168

**Reported** · printed reading

p. 334 · entry 16.3.1, second Omega

*Version*  
French print · EGA

**Reading or claim**

~~~~text
Ω^1_X: subscript X alone, no '/S' (crop p334_l1to4_left.png)
~~~~

**Correction or proposal**

~~~~text
$\varOmega^{1}_{X/S}$
~~~~

**Evidence**

~~~~text
The TeX silently corrects. (16.3.1) defines only Ω^1_f and Ω^1_{X/S}; the index drops '/S'. The fix changes only the subscript and does not overlap the font fix of the previous finding.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:1167 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:1167

## PRINT-EGA-1170

**Reported** · printed reading

p. 334 · entry 20.1.11, before M\_f(F)

*Version*  
French print · EGA

**Reading or claim**

~~~~text
'(u section méromorphe de F) M_f(F) : 20.1.11.': no comma after the parenthesis (crop p334_s4_c.png)
~~~~

**Correction or proposal**

~~~~text
de $\mathcal F$), $\mathcal M_f(\mathcal F)$
~~~~

**Evidence**

~~~~text
The TeX silently supplies the comma that separates the notations.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:1169 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:1169

## PRINT-EGA-1171

**Reported** · printed reading

p. 335 · entry 21.6.4

*Version*  
French print · EGA

**Reading or claim**

~~~~text
the c is a bold italic c: heavy strokes and a large ball terminal; ink 126 px in a 13x17 px box, as much as the closed italic o of o_x on the 21.6.7 line (126 px, 13x16), while the italic c of the body (21.6.4.1-2, p. 272) is light (side-by-side crop p335_c_vs_o_vs_roman_c.png, 6x crop p335_c_entry.png)
~~~~

**Correction or proposal**

~~~~text
$c$
~~~~

**Evidence**

~~~~text
Wrong-fount letter (GLOBAL_ISSUES 29/97: a single letter visibly bolder than its kind nearby; at the start of the line, not the line-end case of item 100). The TeX silently corrects; the fix restores the printed bold italic c.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:1170 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:1170

## PRINT-EGA-1172

**Reported** · printed reading

p. 337 · entry 'Espace tangent ... : 16.5.13.'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
'Espace tangent en un préschéma en un point' (crop p337_espace.png)
~~~~

**Correction or proposal**

~~~~text
Espace tangent à un préschéma
~~~~

**Evidence**

~~~~text
The TeX silently corrects. The body of (16.5.13) says 'espace tangent à X au point x'.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:1171 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:1171

## PRINT-EGA-1173

**Reported** · printed reading

p. 337 · entry 'Idéal quasi-régulier d'un faisceau d'anneaux : 16.9.1.'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
the final x of 'anneaux' is a bold x, mid-line (followed by ' : 16.9.1.'): ink about 211 px against 159 px for the x of 'anneaux' two lines lower (entry 'Idéal régulier d'un faisceau d'anneaux'), while the e and a of the two words match (124 and 160 px against 128 and 161 px) (side-by-side crop p337_anneaux_x_side_by_side.png)
~~~~

**Correction or proposal**

~~~~text
Idéal quasi-régulier d'un faisceau d'anneaux}
~~~~

**Evidence**

~~~~text
Wrong-fount letter (GLOBAL_ISSUES 29/97). The TeX silently corrects; the fix restores the bold x. It shows only once the \EGAIVterm macro no longer sets the whole term bold (p. 336 finding).
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:1172 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:1172

## PRINT-EGA-1186

**Reported** · printed reading

p. 339 · Index terminologique, entry 'Suite de sections transversalement régulière relativement à S : 19.1.2.'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
19.1.2 (enlarged crop crops_338_343/p339_suite.png)
~~~~

**Correction or proposal**

~~~~text
{\hyperlink{ega4.c04.def.19-2-1}{19.2.1}}
~~~~

**Evidence**

~~~~text
The notion is defined in Définition (19.2.1) ('une suite (f_i) de sections de F ... transversalement F-régulière relativement à S'); (19.1.2) is the corollary on a regular local ring A/J (print p. 185, checked on run_IV4 page_185). Transposed digits; the neighbouring entries 'Idéal transversalement régulier ... : 19.2.1' cite the same definition. The diplomatic link could point to def.19-2-1, as the EGA II index's transposed 3.8.1 does; left as printed here.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:1185 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:1185

## PRINT-EGA-1187

**Reported** · printed reading

p. 341 · Table des matières, line 17.4 'Caractérisations des morphismes non ramifiés ... 65', page number

*Version*  
French print · EGA

**Reading or claim**

~~~~text
65
~~~~

**Correction or proposal**

~~~~text
63
~~~~

**Evidence**

~~~~text
Section 17.4 begins at the top of printed p. 63 (run_IV4 page_063_s1: running head with 63, then the heading '17.4. Caractérisations des morphismes non ramifiés.'), where ega4-17-fr.tex has it after \oldpage[IV-4]{63}. All other contents page numbers of pp. 341-343 agree with the page markers of the section headings except § 20, 20.0 and 20.1 (p. 342).
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:1186 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:1186

## PRINT-EGA-1189

**Reported** · printed reading

p. 342 · Table des matières, line '20.0. Introduction ... 223', page number

*Version*  
French print · EGA

**Reading or claim**

~~~~text
223
~~~~

**Correction or proposal**

~~~~text
225
~~~~

**Evidence**

~~~~text
The heading '20.0. Introduction.' is on printed p. 225 (run_IV4 page_225_s3), as for § 20 above.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:1188 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:1188

## PRINT-EGA-1190

**Reported** · printed reading

p. 342 · Table des matières, line '20.1. Fonctions méromorphes ... 224', page number

*Version*  
French print · EGA

**Reading or claim**

~~~~text
224
~~~~

**Correction or proposal**

~~~~text
226
~~~~

**Evidence**

~~~~text
The heading '20.1. Fonctions méromorphes.' is on printed p. 226 (run_IV4 page_226_s3, running head 226), after \oldpage[IV-4]{226} in ega4-20-fr.tex.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:1189 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:1189

## PRINT-EGA-1188

**Reported** · printed reading

p. 342 · Table des matières, line '§ 20. Fonctions méromorphes et pseudo-morphismes ... 223', page number

*Version*  
French print · EGA

**Reading or claim**

~~~~text
223
~~~~

**Correction or proposal**

~~~~text
225
~~~~

**Evidence**

~~~~text
§ 20 and n° 20.0 begin on printed p. 225, below Remarque (19.9.9) (run_IV4 page_225_s3-s4; pp. 223-224 carry the end of 19.9); \oldpage[IV-4]{225} is the last marker of ega4-18-fr.tex and ega4-20-fr.tex starts on that page. The printed numbers of § 20, 20.0 and 20.1 are all 2 too small; 20.2 (231) and the later ones agree.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:1187 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:1187

## PRINT-EGA-1193

**Reported** · printed reading

p. 345 · (II, 6.5.2), second sentence

*Version*  
French print · EGA

**Reading or claim**

~~~~text
(N_{ℬ/𝒜}ω_{λ_μ}): μ is a sub-subscript of λ
~~~~

**Correction or proposal**

~~~~text
\omega_{\lambda\mu}
~~~~

**Evidence**

~~~~text
The TeX silently corrects: the print sets μ below λ (side-by-side crop crops_345_349/p345_omega.png); EGA II (6.5.2) has the double index ω_{λμ}.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:1192 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:1192

## PRINT-EGA-1194

**Reported** · printed reading

p. 347 · Err\_IV 1, "est E^{p+r,-r+1}=0"

*Version*  
French print · EGA

**Reading or claim**

~~~~text
E^{p+r,—r+1}=0 without the subscript r
~~~~

**Correction or proposal**

~~~~text
$E_r^{p+r,-r+1}=0$
~~~~

**Evidence**

~~~~text
The TeX silently corrects; every other term of the argument is on page r of the spectral sequence. Crop crops_345_349/p347_err1e.png.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:1193 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:1193

## PRINT-EGA-1196

**Reported** · printed reading

p. 347 · Err\_IV 12, first half (printed p. 347; text in the page\_348 segment)

*Version*  
French print · EGA

**Reading or claim**

~~~~text
"remplacer p₂—p₁ par p₁—p₂"
~~~~

**Correction or proposal**

~~~~text
remplacer $p_1\setmin p_2$ par $p_2\setmin p_1$
~~~~

**Evidence**

~~~~text
Error of the print, kept in the diplomatic text (fix null): (0_IV, 20.4.6.1) prints d_{B/A}=p_1-p_2 (ega0-20-fr.tex line 782), so the erratum must replace p_1-p_2 by p_2-p_1, as its second half and Err_IV 13 confirm (GLOBAL_ISSUES 67).
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:1195 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:1195

## PRINT-EGA-1195

**Reported** · printed reading

p. 348 · Err\_IV 11 (printed p. 347; in the page\_348 segment until the p. 348 marker moves)

*Version*  
French print · EGA

**Reading or claim**

~~~~text
"Ligne 21 et 22" (singular)
~~~~

**Correction or proposal**

~~~~text
Lignes 21 et 22
~~~~

**Evidence**

~~~~text
The TeX silently corrects; elsewhere the list writes "Lignes 7, 8 et 9", "lignes 6 et 8", "Lignes 1 à 3". Crop crops_345_349/p347_ligne2122.png.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:1194 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:1194

## PRINT-EGA-1197

**Reported** · printed reading

p. 349 · (3.1.10.5), "alors F=𝒪\_X(—1)"

*Version*  
French print · EGA

**Reading or claim**

~~~~text
roman F (regular weight: stem 6 px like other roman capitals, bold P 9 px) where the script 𝓕 is meant
~~~~

**Correction or proposal**

~~~~text
$\sh{F}=
~~~~

**Evidence**

~~~~text
The TeX silently corrects. The edit touches only "\sh{F}" and is independent of the convention-7 edit on (-1). Crop crops_345_349/p349_F_zoom.png.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:1196 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:1196

## PRINT-EGA-1218

**Reported** · printed reading

p. 349 · (Err\_IV, 19), p. 349: K = k\[T\_1,...,T\_n\]

*Version*  
French print · EGA

**Reading or claim**

~~~~text
On peut donc se borner au cas où K = k[T_1, ..., T_n]; alors K⊗_kL est un anneau de fractions de (square brackets; run_IVback/page_349_s4.png)
~~~~

**Correction or proposal**

~~~~text
$K=k(T_1,\ldots,T_n)$
~~~~

**Evidence**

~~~~text
K is a field extension of k with deg.tr_k K = n; as in the proof of (IV, 4.2.1), K is algebraic over a purely transcendental K' = k(T_1,...,T_n), and K⊗_kL is algebraic (integral) over K'⊗_kL, so one reduces to K = K' = k(T_1,...,T_n). Then K⊗_kL = S^{-1}(L[T_1,...,T_n]) with S = k[T]∖{0}, 'un anneau de fractions de k[T_1,...,T_n]⊗_kL = L[T_1,...,T_n]' as the sentence goes on. With the polynomial ring k[T] K would not be a field, and K⊗_kL would equal L[T] rather than be a ring of fractions of it. The English and Spanish already read k(T_1,...,T_n).
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:1217 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

## PRINT-EGA-1198

**Reported** · printed reading

p. 349 · Remarque (3.2.9), the bijection

*Version*  
French print · EGA

**Reading or claim**

~~~~text
(G(s)_{s∈S}): the closing parenthesis after the index
~~~~

**Correction or proposal**

~~~~text
(G(s))_{s\in S}
~~~~

**Evidence**

~~~~text
The TeX silently corrects; three lines later the print has the usual (G(s))_{s∈S}. The edit touches only the parenthesis (old is the occurrence that starts a line) and is independent of the arrow edit.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:1197 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:1197

## PRINT-EGA-1204

**Reported** · printed reading

p. 352 · (vi), 'il en est de même de A;'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
plain A without the hat ('il en est de même de A;'), while the 'Â' before and after carry it (crops p352s1_Ahat_b.png, p352s1_Ahat2_b.png)
~~~~

**Correction or proposal**

~~~~text
\widehat A
~~~~

**Evidence**

~~~~text
Misprint: 'if A is a discrete valuation ring, so is Â' needs Â. The TeX silently corrects it; the diplomatic text restores the printed A.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:1203 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:1203

## PRINT-EGA-1205

**Reported** · printed reading

p. 354 · 'et si f' coïncide avec f\_i dans chacun des X'\_i'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
f_i without the prime (crop p354s2_fi_zoom.png)
~~~~

**Correction or proposal**

~~~~text
f'_i
~~~~

**Evidence**

~~~~text
Misprint: f' coincides with the f'_i of the diagram on the X'_i. The TeX silently corrects it; the diplomatic text restores the printed f_i.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:1204 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:1204

## PRINT-EGA-1206

**Reported** · printed reading

p. 354 · display 'X'\_i -f\_i-&gt; X''\_sigma(i) -u\_sigma(i)-&gt; X'\_sigma(i)': first arrow label

*Version*  
French print · EGA

**Reading or claim**

~~~~text
label f_i with no primes (crop p354s3_label_zoom.png; the f'_i label of the first diagram shows its prime clearly)
~~~~

**Correction or proposal**

~~~~text
f''_i
~~~~

**Evidence**

~~~~text
Misprint: the text after the display names this map f''_i ('et f''_i une immersion ouverte'). The TeX silently corrects it; the diplomatic text restores the printed f_i.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:1205 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:1205

## PRINT-EGA-1199

**Reported** · printed reading

p. 356 · (Err\_IV, 33): '(l'ensemble des points fermés de Z étant identifié à C)'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
'identifié à C);' with no exponent 2 (crop p356_identC.png)
~~~~

**Correction or proposal**

~~~~text
$\mathbb C^2$
~~~~

**Evidence**

~~~~text
The TeX silently corrects: the closed points of the plane Z = Spec(C[U, V]) form C^2. The fix restores the printed reading (only the exponent is removed).
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:1198 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:1198

## PRINT-EGA-1200

**Reported** · printed reading

p. 357 · (Err\_IV, 35): 'ligne 4 du bas de la p. 94'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
'p. 94' (crop p357_p94.png)
~~~~

**Correction or proposal**

~~~~text
p.~194
~~~~

**Evidence**

~~~~text
The TeX keeps the printed reading. The title of (13.3) is near the foot of EGA IV p. 194 (ega4-13-fr.tex: \subsection 13.3 between \oldpage[IV-3]{194} and {195}; Err_IV 34 has the 13.2 changes up to p. 194).
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:1199 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:1199

## PRINT-EGA-1219

**Reported** · printed reading

p. 358 · (Err\_IV, 44), p. 358: 'dont toute partie fermée admet donc un seul point générique'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
Y est un espace de Kolmogoroff localement noethérien, dont toute partie fermée admet donc un seul point générique (run_IVback/page_358_s1.png and _s2.png)
~~~~

**Correction or proposal**

~~~~text
dont toute partie fermée irréductible admet donc un seul point générique
~~~~

**Evidence**

~~~~text
A point y is a generic point of a closed set F when F is the closure of {y}; such an F is irreducible, so a reducible closed subset has no generic point and the printed sentence is false as it stands. What the Kolmogorov (T0) property gives ('donc') is uniqueness of the generic point of an irreducible closed subset, and that is what the paragraph uses: its first sentence ('toute partie fermée irréductible n'admet qu'un seul point générique') and its last ('toute partie fermée irréductible de X a un point générique unique') both say 'irréductible'. The word was dropped; the English and Spanish already have it.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:1218 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

## PRINT-EGA-1201

**Reported** · printed reading

p. 359 · I), l. 14: 'ℒ'' est un O\_{X'}-Module inversible'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
subscript X' with a prime (crop p359_Xp1.png)
~~~~

**Correction or proposal**

~~~~text
$\sh{O}_X$
~~~~

**Evidence**

~~~~text
The TeX silently corrects. In this proof f : X→Y and D' is a divisor on X; there is no X'. Three such primes on this page (also the next two entries).
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:1200 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:1200

## PRINT-EGA-1202

**Reported** · printed reading

p. 359 · I), l. 15: 'au-dessus de X''

*Version*  
French print · EGA

**Reading or claim**

~~~~text
X' with a prime (crop p359_Xp2.png)
~~~~

**Correction or proposal**

~~~~text
$X$
~~~~

**Evidence**

~~~~text
The TeX silently corrects.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:1201 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:1201

## PRINT-EGA-1203

**Reported** · printed reading

p. 359 · I), l. 17: 'ℒ' est un O\_{X'}-Module inversible isomorphe à ℒ'''

*Version*  
French print · EGA

**Reading or claim**

~~~~text
subscript X' with a prime (crop p359_Xp3.png)
~~~~

**Correction or proposal**

~~~~text
$\sh{O}_X$
~~~~

**Evidence**

~~~~text
The TeX silently corrects.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:1202 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:1202

## PRINT-EGA-1192

**Reported** · printed reading

p. 361 · proof of (21.4.13), end: 'que s induit sur X une section méromorphe régulière de L\_η égale à s\_η'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
'induit sur X' (last word of the line, at the right margin, no subscript; crop crops_360_361/p361_s3_induit_sur_X.png)
~~~~

**Correction or proposal**

~~~~text
que $s$ induit sur $X_\eta$
~~~~

**Evidence**

~~~~text
s is already a section over X; what it induces on the fibre X_η is a section of L_η, compared with s_η. Same slip as 'au-dessus de X' above. The fix restores the printed X; the corrected edition keeps X_η.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:1191 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:1191

## PRINT-EGA-1191

**Reported** · printed reading

p. 361 · proof of (21.4.13): 'Soit s\_η la section de L\_η au-dessus de X qui correspond par isomorphie'

*Version*  
French print · EGA

**Reading or claim**

~~~~text
'au-dessus de X', no subscript η: a normal word space follows the X (crop crops_360_361/p361_s2_section_de_L.png)
~~~~

**Correction or proposal**

~~~~text
au-dessus de $X_\eta$ qui correspond
~~~~

**Evidence**

~~~~text
L_η=L⊗O_{X_η} lives on the fibre X_η, and s_η corresponds to the unit section of O_{X_η}: the section is over X_η. The fix restores the printed X; the corrected edition keeps X_η.
~~~~

[Source](../../SOURCES.md#src-caed813f38f71d) · MISPRINTS:1190 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr/blob/1b47ea7d87fe/raw/scan_check_20261101/MISPRINTS.json)

[Edition decision](../../SOURCES.md#src-6bbddda29d1e68) · MISPRINTS:1190
