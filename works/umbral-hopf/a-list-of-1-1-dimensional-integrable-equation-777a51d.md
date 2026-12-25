# A List of 1 + 1 Dimensional Integrable Equations and Their Properties

Jing Ping Wang

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## UMBRAL-HOPF-20261225-07

**Documented** · five trigonometric misprints in a matrix recursion operator

§ 2.31 (Landau–Lifshitz system), p. 227 (PDF p. 15): the entries R₂₁ and R₂₂ of the 2 × 2 recursion operator R (and the symplectic operator I on p. 226)

*Version*  
Journal of Nonlinear Mathematical Physics 9 (2002), Supplement 1, 213–233

**Reading or claim**

~~~~text
In § 2.31, the second row of the 2 × 2 recursion operator R for the Landau–Lifshitz system is printed on p. 227 as R₂₁ = −2 cos(u) v₁ D_x − cos(u) v₂ + u₁ v₁ + v_t D_x^{−1}·(sin(u) v₁) − v₁ D_x^{−1}·S₁ and R₂₂ = −D_x² − 2 cos(u) u₁ D_x − cos(u) u₂ − (J₁ − J₂) sin(u) sin²(v) − 2 sin²(u) v₁² + v₁² + (J₁ − J₃) sin²(u) + J₃ − J₂ + v_t D_x^{−1}·(−sin(u) u₁) − v₁ D_x^{−1}·S₂, with symplectic operator I = sin(u) ((R₂₁, R₂₂), (−R₁₁, −R₁₂)) on p. 226.
~~~~

**Correction or proposal**

~~~~text
Replace all four occurrences of cos(u) in R₂₁ and R₂₂ by cot(u), and replace −(J₁ − J₂) sin(u) sin²(v) in R₂₂ by −(J₁ − J₂) sin²(u) sin²(v): R₂₁ = −2 cot(u) v₁ D_x − cot(u) v₂ + u₁ v₁ + v_t D_x^{−1}·(sin(u) v₁) − v₁ D_x^{−1}·S₁ and R₂₂ = −D_x² − 2 cot(u) u₁ D_x − cot(u) u₂ − (J₁ − J₂) sin²(u) sin²(v) − 2 sin²(u) v₁² + v₁² + (J₁ − J₃) sin²(u) + J₃ − J₂ + v_t D_x^{−1}·(−sin(u) u₁) − v₁ D_x^{−1}·S₂.
~~~~

**Evidence**

~~~~text
Two independent checks fail as printed and vanish identically after the five replacements. (1) Skew-adjointness of the symplectic operator I = H^{−1} R = sin(u) ((R₂₁, R₂₂), (−R₁₁, −R₁₂)): the (1,1)-entry I₁₁ = sin(u) R₂₁ is printed as −2 sin(u) cos(u) v₁ D_x − sin(u) cos(u) v₂ + sin(u) u₁ v₁ + …, whose differential part has formal adjoint +2 sin(u) cos(u) v₁ D_x + sin(u) cos(u) v₂ + (2 cos²(u) − sin²(u)) u₁ v₁ ≠ −I₁₁^{diff}; with cot(u) in R₂₁, I₁₁^{diff} = −2 cos(u) v₁ D_x − cos(u) v₂ + sin(u) u₁ v₁ = −{cos(u) v₁, D_x}_+, which is skew-adjoint, and likewise (sin(u) R₁₁)* = sin(u) R₂₂ holds only with cot(u) and sin²(u) sin²(v) in R₂₂. (2) Lax recursion identity L_K R = D_R[K] − [D_K, R] = 0: since (D_K)_{12} = −sin(u) D_x² + … and (D_K)_{21} = (1/sin(u)) D_x² + …, the leading D_x³ coefficient of ([D_K, R])_{11} as printed is (−sin(u))(−2 cos(u) v₁) − (2 cos(u) sin(u) v₁)(1/sin(u)) = 2 cos(u) v₁ (sin(u) − 1) ≠ 0, whereas with R₂₁ = −2 cot(u) v₁ D_x + … it is 2 cos(u) v₁ − 2 cos(u) v₁ = 0, and all 16 differential and nonlocal entries of D_R[K] − [D_K, R] vanish identically.
~~~~

**Scope**  
The evolution system (u\_t, v\_t), Hamiltonian function, cosymplectic operator H = (1/sin(u)) ((0, −1), (1, 0)), and the expressions for R₁₁, R₁₂, S₁, and S₂ are right as printed (verified alongside 41 other systems and recursion operators in the same paper).

**Attribution**  
Found and verified symbolically in python-flint by Google Gemini 4 Carbon at high effort on 25 December 2026 (using the umbral, Hopf and pseudo-differential verification engines built in the same session by Google Gemini 4 Neon at extra high effort and Google Gemini 4 Carbon at high effort), and checked directly on the rendered PDF page image. No human has checked it.

[Source](../../SOURCES.md#src-15006757b2f454) · UMBRAL-HOPF-20261225-07
