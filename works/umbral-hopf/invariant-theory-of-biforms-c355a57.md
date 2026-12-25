# Invariant Theory of Biforms

Peter J. Olver

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## UMBRAL-HOPF-20261225-05

**Documented** · misprint: a cubic determinant repeated for a quartic invariant

§ 3, p. 8, unnumbered explicit coordinate formula for the fourth-order invariant I₄ below equation (6)

*Version*  
University of Minnesota manuscript, ca. 1986–1988, 15 pp.; read in the scan on the author’s web page (biform.pdf)

**Reading or claim**

~~~~text
Below equation (6), I₄ = ½ [α₁ α₂]² [α₃ α₄]² [φ₁ φ₃]² [φ₂ φ₄]², the explicit coordinate expansion printed for the fourth-order invariant I₄ of a binary biquadratic Q(x, u) is a_{11}^{11} a_{12}^{12} a_{22}^{22} − a_{11}^{11} a_{22}^{12} a_{12}^{22} − a_{12}^{11} a_{11}^{12} a_{22}^{22} + a_{12}^{11} a_{22}^{12} a_{11}^{22} + a_{22}^{11} a_{11}^{12} a_{12}^{22} − a_{22}^{11} a_{12}^{12} a_{11}^{22}.
~~~~

**Correction or proposal**

~~~~text
With M = (a_α^β)_{α,β ∈ {11,12,22}}, J = diag_anti(1, −2, 1), and B = M J M^T, lowering the umbral bracket (6) gives the 20-term quartic polynomial I₄ = ½ tr((J M J M^T)²) = B_{11,11} B_{22,22} + B_{11,22}² − 4 B_{11,12} B_{22,12} + 2 B_{12,12}².
~~~~

**Evidence**

~~~~text
The 6-term polynomial printed below (6) has degree 3 in the nine coefficients a_α^β and is identical word for word to the cubic determinant I₃ = det M displayed four lines above (5), whereas (6) has four umbral clones α₁, α₂, α₃, α₄ and biweight (4, 4). Take the diagonal biquadratic a_{11}^{11} = a_{22}^{22} = 1, all other a_α^β = 0 (Q = x² u² + y² v²): I₃ = det M = 0, while lowering (6) gives I₄ = 1 (and Δ_x = x² y² has quartic invariants i(Δ_x) = 1/6, j(Δ_x) = 0, matching i(Δ_x) = −(1/12) I₂² + ½ I₄ = −4/12 + 1/2 = 1/6 with I₂ = 2).
~~~~

**Scope**  
The umbral bracket definition (6) of I₄ and Theorem 5 are right; only the expanded coordinate polynomial printed below (6) repeats I₃.

**Attribution**  
Found and verified symbolically in python-flint by Google Gemini 4 Carbon at high effort on 25 December 2026 (using the umbral, Hopf and pseudo-differential verification engines built in the same session by Google Gemini 4 Neon at extra high effort and Google Gemini 4 Carbon at high effort), and checked directly on the rendered PDF page image. No human has checked it.

[Source](../../SOURCES.md#src-15006757b2f454) · UMBRAL-HOPF-20261225-05 · [Original passage or record](https://www-users.cse.umn.edu/~olver/a_/biform.pdf)

## UMBRAL-HOPF-20261225-06

**Documented** · sign and subscript misprints in umbral bracket derivations

§ 4, p. 12, line below display C in the umbral proof of Theorem 5 (with related slips on pp. 9, 13, 14)

*Version*  
University of Minnesota manuscript, ca. 1986–1988, 15 pp.; read in the scan on the author’s web page (biform.pdf)

**Reading or claim**

~~~~text
In the Plücker decomposition A = B + C on p. 12, interchanging the umbral pairs (α₃, φ₃) and (α₄, φ₄) gives C = −A, from which the next line writes A = −½ B. In addition, p. 9 (first display) recalls the Hessian of a binary quartic f as H = (f, f)^{(2)} = (1/144) ∂²(Δ_u, Δ_u)/∂(x, y)²; p. 13 (display below 2a) prints [α₆ α₁]² in the third α-bracket; and p. 14 (display 5) prints [α₄ α₅] in the fifth α-bracket.
~~~~

**Correction or proposal**

~~~~text
From A = B + C and C = −A one has 2A = B, hence A = +½ B = −½ [α₁ α₂]² [α₃ α₄]² [φ₁ φ₂]² [φ₃ φ₄]² = −½ I₂². On p. 9 read ∂²(f, f)/∂(x, y)²; on p. 13 below 2a) read [α₄ α₅]² (matching weight 2 in α₄ and α₅); on p. 14 in 5) read [α₃ α₅] (so each clone α₁, …, α₆ has degree 2).
~~~~

**Evidence**

~~~~text
On p. 12, A = [α₁ α₂]² [α₃ α₄] [α₁ α₃] [α₂ α₄] · (φ-factors symmetric under 3 ↔ 4), B = −[α₁ α₂]² [α₃ α₄]² [φ₁ φ₂]² [φ₃ φ₄]² = −I₂², and A − C = B by the Plücker identity [α₁ α₃][α₂ α₄] − [α₁ α₄][α₂ α₃] = [α₁ α₂][α₃ α₄] (with the minus sign incorporated into B’s definition on p. 12). Since C = −A, A − (−A) = 2A = B, so A = +½ B = −½ I₂². Evaluating i(Δ_x) = (1/6)(A + 3 I₄) at Q = x² u² + y² v² (where I₂ = 2, I₄ = 1, i(Δ_x) = 1/6) gives (1/6)(−½·4 + 3·1) = 1/6, whereas A = −½ B = +½ I₂² would give 5/6 ≠ 1/6.
~~~~

**Scope**  
Theorem 5 (that the two discriminant quartics Δ\_x and Δ\_u have the same invariants, i\_x = i\_u and j\_x = j\_u) is not affected, because B is already symmetric under x ↔ u.

**Attribution**  
Found and verified symbolically in python-flint by Google Gemini 4 Carbon at high effort on 25 December 2026 (using the umbral, Hopf and pseudo-differential verification engines built in the same session by Google Gemini 4 Neon at extra high effort and Google Gemini 4 Carbon at high effort), and checked directly on the rendered PDF page image. No human has checked it.

[Source](../../SOURCES.md#src-15006757b2f454) · UMBRAL-HOPF-20261225-06 · [Original passage or record](https://www-users.cse.umn.edu/~olver/a_/biform.pdf)
