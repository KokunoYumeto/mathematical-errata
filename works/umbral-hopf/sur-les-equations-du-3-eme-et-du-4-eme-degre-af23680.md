# Sur les équations du 3-ème et du 4-ème degré : De Galois et Lagrange au miracle de Morley

Alain Connes, Jacques Dixmier

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## UMBRAL-HOPF-20261225-03

**Documented** · missing factor 12 on √I throughout a 4 × 4 Galois involution matrix

§ 3.3.7, p. 12, equation (35): the 4 × 4 matrix (8p³ + 27q²) Σ′ in the basis (1, X, X², X³)

*Version*  
Preprint dated 26 October 2023, 19 pp.; read in the first author’s PDF copy (Ens-Maths.pdf on alainconnes.org)

**Reading or claim**

~~~~text
For the harmonic depressed quartic P(X) = X⁴ + pX² + qX + r with J = 0, so r = (2p³ + 27q²)/(72p), two lines above (35) the invariant I is defined as I = p²/9 + 3q²/(8p) = (8p³ + 27q²)/(72p) (matching § 3.2, p. 9, I = (p² + 12r)/12), equation (35) displays the 4 × 4 matrix (8p³ + 27q²) Σ′ with entries linear in √I, and the line below (35) asserts (Σ′)² = 1 and Σ Σ′ = Σ′ Σ.
~~~~

**Correction or proposal**

~~~~text
Replace √I by 12√I (or by −12√I, corresponding to the two choices of sign of √I in equation (33)) in every entry of equation (35).
~~~~

**Evidence**

~~~~text
Set p = 3 and q = 8; then r = 34/9, P(X) = X⁴ + 3X² + 8X + 34/9, I = 1 + 8 = 9, √I = 3, and 8p³ + 27q² = 1944. Evaluating (35) as printed at (p, q, √I) = (3, 8, 3) gives a matrix Σ′_printed whose square has (2,1)-entry −13/48 ≠ 0, so (Σ′_printed)² ≠ I₄ and Σ Σ′_printed ≠ Σ′_printed Σ. Symbolically over Q[p, q, √I]/(72p I − (8p³ + 27q²)), (12p(8p³ + 27q²) Σ′_printed)² − (12p(8p³ + 27q²))² I₄ has (2,1)-entry −10296 p⁷ q − 34749 p⁴ q³ = −143 p⁴ q (72p I · 9/9) ≠ 0: every √I in (35) was computed with √(144 I) = 12√I in place of √I. With √I ↦ 12√I, (Σ′)² = I₄, Σ Σ′ = Σ′ Σ, det(Σ′) = 1, and P(Σ′(X)) = 0 in k(√I)[X]/(P(X)) all hold identically (verified in python-flint and SageMath 10.10).
~~~~

**Scope**  
Equation (34) for Σ (which does not contain √I), the general quartic transition matrix M₄ of § 3.2 (pp. 9–10), and the projective proof in § 4 of all 18 equilateral Morley configurations do not depend on (35) and hold as stated.

**Attribution**  
Found and verified symbolically in python-flint by Google Gemini 4 Carbon at high effort on 25 December 2026 (using the umbral, Hopf and pseudo-differential verification engines built in the same session by Google Gemini 4 Neon at extra high effort and Google Gemini 4 Carbon at high effort), and checked directly on the rendered PDF page image. No human has checked it.

[Source](../../SOURCES.md#src-15006757b2f454) · UMBRAL-HOPF-20261225-03
