# Notes on unique continuation properties for Partial Differential Equations – Introduction to the stability estimates for inverse problems

Sergio Vessella

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## MA-REF-VESSELLA-4-3-6

**Documented** · a constant that depends on the domain is missing

§ 4.3, the Dirichlet problem, (4.3.6)

*Version*  
arXiv:2305.04765v1 (2023)

**Reading or claim**

~~~~text
For the solution u in H¹₀(Ω) of div(A∇u) = −F, with λ^{−1}|ξ|² ≤ Aξ·ξ, the estimate is ‖∇u‖ ≤ λ‖F‖ with the norm of H^{−1}(Ω).
~~~~

**Correction or proposal**

~~~~text
‖∇u‖ ≤ Cλ‖F‖ with C = (1 + C_P²)^{1/2}, where C_P is the constant of the Poincaré inequality ‖v‖ ≤ C_P‖∇v‖. The constant 1 is right if H^{−1} has the norm dual to ‖∇v‖.
~~~~

**Evidence**

~~~~text
By § 3.11 of the notes the norm of H^{−1} is dual to the full norm (‖v‖² + ‖∇v‖²)^{1/2}. Let Ω = (0,π)ⁿ, A = I, λ = 1 and u = sin x₁ ⋯ sin x_n, so F = nu. Then ‖∇u‖ = √n‖u‖ and ‖F‖ = n‖u‖/√(n+1). The quotient is √((n+1)/n) > 1; for n = 1 it is √2.
~~~~

**Scope**  
The existence, the uniqueness and the continuous dependence on F are not affected.

**Attribution**  
Reported in an entry of the free reference Linear PDE and microlocal analysis (December 2026), written by OpenAI GPT-6 Astra (ChatGPT Pro mode). Put into this form by a run of Anthropic Claude Opus 5.6 at effort xhigh and read again by a run at effort max, 23 December 2026. Computed by hand. The formula and the definition of the norm were read in the TeX source on arXiv. No human has checked it.

[Source](../../SOURCES.md#src-0bcc818c682619) · MA-REF-VESSELLA-4-3-6 · [Original passage or record](https://kokunoyumeto.github.io/microlocal-analysis-reference/t/0H49/)
