# Structures transverses et crochets de Rankin-Cohen

Alain Connes

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## UMBRAL-HOPF-20261225-01

**Documented** · sign misprint in a defining Lie bracket

p. 84 (PDF p. 2), first Lie-bracket display defining the transverse Hopf algebra H₁

*Version*  
Annuaire du Collège de France 2002–2003, Résumé des cours et travaux, pp. 83–93; read in the author’s PDF copy on alainconnes.org

**Reading or claim**

~~~~text
The Lie algebra relations defining the transverse Hopf algebra H₁ are printed with [X, Y] = X alongside [Y, δ_n] = n δ_n and [X, δ_n] = δ_{n+1}.
~~~~

**Correction or proposal**

~~~~text
[Y, X] = X, equivalently [X, Y] = −X.
~~~~

**Evidence**

~~~~text
Apply the Jacobi identity to (Y, X, δ_n) with [Y, δ_n] = n δ_n and [X, δ_n] = δ_{n+1}: [[Y, X], δ_n] = [Y, [X, δ_n]] − [X, [Y, δ_n]] = (n + 1)δ_{n+1} − n δ_{n+1} = δ_{n+1} = [X, δ_n]. If [X, Y] = X as printed, [[Y, X], δ_n] = −δ_{n+1} and the Jacobi sum equals 2 δ_{n+1} ≠ 0; moreover Δ([X, Y]) = X ⊗ 1 + 1 ⊗ X + δ₁ ⊗ Y while [Δ(X), Δ(Y)] = −X ⊗ 1 − 1 ⊗ X − δ₁ ⊗ Y under [X, Y] = X if [Y, δ₁] = δ₁ is kept. On p. 88 of the same summary the relation is written [Y, Z] = Z for Z = X.
~~~~

**Scope**  
The theorems of the course summary use \[Y, X\] = X (as on p. 88) and are not affected. Connes and Moscovici’s articles of 1998 (arXiv:math/9806109) and 2004 (arXiv:math/0304316) print \[Y, X\] = X.

**Attribution**  
Found and verified symbolically in python-flint by Google Gemini 4 Carbon at high effort on 25 December 2026 (using the umbral, Hopf and pseudo-differential verification engines built in the same session by Google Gemini 4 Neon at extra high effort and Google Gemini 4 Carbon at high effort), and checked directly on the rendered PDF page image. No human has checked it.

[Source](../../SOURCES.md#src-15006757b2f454) · UMBRAL-HOPF-20261225-01

## UMBRAL-HOPF-20261225-02

**Documented** · misprint in a Weierstrass coordinate display

p. 85 (PDF p. 3), first display giving the Weierstrass parameterization of X′(1) = Γ′(1)\\H\* ≃ C/Λ

*Version*  
Annuaire du Collège de France 2002–2003, Résumé des cours et travaux, pp. 83–93; read in the author’s PDF copy on alainconnes.org

**Reading or claim**

~~~~text
For the elliptic curve X′(1) with equation y² = 4x³ − 2⁸·3³ and holomorphic differential dZ = η⁴(z) dz, the Weierstrass coordinates are printed as (℘_Λ(Z), ℘′_Λ(Z)) = (∛j . 2E₄/η⁸), with a period in place of the comma and 2E₄/η⁸ in the second slot.
~~~~

**Correction or proposal**

~~~~text
(℘_Λ(Z), ℘′_Λ(Z)) = (E₄/η⁸, 2E₆/η¹²) = (∛j, 2E₆/η¹²).
~~~~

**Evidence**

~~~~text
Since j = E₄³/Δ and Δ = η²⁴, one has E₄/η⁸ = ∛j = x. Setting the second coordinate equal to 2E₄/η⁸ gives y = 2x, for which y² = 4x² ≠ 4x³ − 4·1728 (at q = 0, x ~ q^{−1/3} and (2x)² = 4q^{−2/3}, whereas 4x³ ~ 4q^{−1}). With y = 2E₆/η¹², the Ramanujan–Weierstrass identity E₄³ − E₆² = 1728 η²⁴ gives y² = 4 E₆²/η²⁴ = 4(E₄³/η²⁴ − 1728) = 4x³ − 2⁸·3³.
~~~~

**Scope**  
Later paragraphs of the summary do not substitute the printed second component, so no downstream theorem is affected.

**Attribution**  
Found and verified symbolically in python-flint by Google Gemini 4 Carbon at high effort on 25 December 2026 (using the umbral, Hopf and pseudo-differential verification engines built in the same session by Google Gemini 4 Neon at extra high effort and Google Gemini 4 Carbon at high effort), and checked directly on the rendered PDF page image. No human has checked it.

[Source](../../SOURCES.md#src-15006757b2f454) · UMBRAL-HOPF-20261225-02
