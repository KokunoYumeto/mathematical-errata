# The Analysis of Linear Partial Differential Operators IV

Lars Hörmander

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## MA-REF-HORM4-26-5-8

**Documented** · a proportionality that fails when the Hessian is semidefinite

Chapter XXVI, Section 26.5, the paragraphs before Proposition 26.5.8, and the proposition, p. 116

*Version*  
Springer, reprint of the 1994 edition, Classics in Mathematics, ISBN 978-3-642-00117-8

**Reading or claim**

~~~~text
Let γ be a one-dimensional bicharacteristic and Q_t the Hessian of Im p at γ(t) in the plane dp = 0, modulo H_p. If γ(t₀) lies in N₁₂, the pullback of Q_t to the tangent space at t₀ is said to have the form h₀(t)Q_{t₀}. The form h₀(t)dt then defines the affine structure of Proposition 26.5.8 on every bicharacteristic in N₁₂^e.
~~~~

**Correction or proposal**

~~~~text
This holds if the remainder r in Proposition 26.5.7 is zero, in particular if the Hessian is indefinite, that is, on N^{ie}₁₂. For a semidefinite Hessian r need not vanish, Q_t need not be proportional to Q_{t₀}, and the construction does not define an affine structure.
~~~~

**Evidence**

~~~~text
On T*ℝ³ with coordinates (t,x,y; τ,η,κ), κ > 0, let p = τ + iκ(x² + t²y² + y⁴). Im p ≥ 0 does not depend on τ, so condition (P) holds. The characteristic set is τ = x = y = 0. The curve γ(t) = (t,0,0; 0,0,1) is a one-dimensional bicharacteristic, and all its points lie in N₁₂. The Hessian on dp = 0 is 2dx² + 2t²dy². It has rank 1 for t = 0 and rank 2 for t ≠ 0. An invertible linear map does not change the rank, so no pullback of Q_t is a multiple of Q₀. In Proposition 26.5.7 with t₀ = 0 the factor h is not determined either: g = κ(x² + y⁴) is never negative, so every h ≥ 0 is allowed, with r = f − gh.
~~~~

**Scope**  
The indefinite case is not affected. Theorem 26.9.7, p. 146, uses the affine structure for semidefinite end points; in that case its statement needs the structure to be specified. We do not claim that its estimate fails.

**Attribution**  
Reported in an entry of the free reference Linear PDE and microlocal analysis (December 2026), written by OpenAI GPT-6 Astra (ChatGPT Pro mode). Put into this form by a run of Anthropic Claude Opus 5.6 at effort xhigh and read again by a run at effort max, 23 December 2026. The Hessians and the position of the curve in the classification of the characteristic points were computed by hand. Pages 114 to 117, 146 and 147 were seen. No human has checked it.

[Source](../../SOURCES.md#src-0bcc818c682619) · MA-REF-HORM4-26-5-8 · [Original passage or record](https://kokunoyumeto.github.io/microlocal-analysis-reference/t/0BDB/)
