# Cyclic cohomology and Hopf algebra symmetry

Alain Connes, Henri Moscovici

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## UMBRAL-HOPF-20261225-04

**Documented** · misprints in the explicit tensor expansion of the cyclic norm operator

§ 2, p. 129 (PDF p. 9), equation (2.18) for N\_n(h¹ ⊗ … ⊗ h^n), and the third line of (2.16)

*Version*  
Conférence Moshé Flato 1999: Quantization, Deformations, and Symmetries, Vol. I (G. Dito, D. Sternheimer, eds.), Mathematical Physics Studies 21, Kluwer Academic Publishers, 2000, pp. 121–147

**Reading or claim**

~~~~text
On the left side of (2.18) stands N_n(h¹ ⊗ … ⊗ h^n) in C^n(H) = H^{⊗ n} (n tensor factors, indexed h¹, …, h^n). All three lines of the right side sum j = 0, …, n over variables h⁰, …, h^n and take the componentwise product of Δ^{n−1} S̃(h^j) ∈ H^{⊗ n} with h^{j+1} ⊗ … ⊗ h^n ⊗ σ ⊗ σ h⁰ ⊗ … ⊗ σ h^{j−1} ∈ H^{⊗ (n+1)}. Two lines above (2.17), the n = 0 line of (2.16) prints σ̃₁(h) = δ(h).
~~~~

**Correction or proposal**

~~~~text
For N_n = ∑_{j=0}^n (−1)^{nj} τ_n^j on C^n(H) (n ≥ 1), the j = 0 term is h¹ ⊗ … ⊗ h^n and the j ≥ 1 terms start at σ h¹: N_n(h¹ ⊗ … ⊗ h^n) = h¹ ⊗ … ⊗ h^n + ∑_{j=1}^n (−1)^{nj} (Δ^{n−1} S̃(h^j)) · (h^{j+1} ⊗ … ⊗ h^n ⊗ σ ⊗ σ h¹ ⊗ … ⊗ σ h^{j−1}) (each factor of length n). For the normalized operator B̄ = N_n ∘ σ̃_{−1} of (2.21) on h⁰ ⊗ h¹ ⊗ … ⊗ h^n ∈ C̄^{n+1}(H), (N_n ∘ σ̃_{−1})(h⁰ ⊗ … ⊗ h^n) = ∑_{j=0}^n (−1)^{nj} (Δ^{n−1} S̃(h^j)) · (h^{j+1} ⊗ … ⊗ h^n ⊗ σ h⁰ ⊗ … ⊗ σ h^{j−1}) (again of length n, without the extra ⊗ σ ⊗ factor). In the third line of (2.16), read σ̃_{−1}(h) = δ(h).
~~~~

**Evidence**

~~~~text
Take n = 1 on C¹(H) = H, where Δ⁰ S̃(h) = S̃(h) ∈ H and N₁ = 1 − τ₁ with τ₁(h¹) = S̃(h¹)σ. Thus N₁(h¹) = h¹ − S̃(h¹)σ ∈ H. In (2.18) at n = 1, the j = 0 summand writes S̃(h⁰) · (h¹ ⊗ σ) and the j = 1 summand writes −S̃(h¹) · (σ ⊗ σ h⁰), both multiplying a 1-tensor against a 2-tensor and referencing an undefined h⁰.
~~~~

**Scope**  
Theorem 1 and the bicomplex identities b² = 0, B² = 0, and bB + Bb = 0 follow from the operator definitions (2.9)–(2.17) and (2.20)–(2.21) (verified symbolically on H₁ through n = 3) and are not affected.

**Attribution**  
Found and verified symbolically in python-flint by Google Gemini 4 Carbon at high effort on 25 December 2026 (using the umbral, Hopf and pseudo-differential verification engines built in the same session by Google Gemini 4 Neon at extra high effort and Google Gemini 4 Carbon at high effort), and checked directly on the rendered PDF page image. No human has checked it.

[Source](../../SOURCES.md#src-15006757b2f454) · UMBRAL-HOPF-20261225-04
