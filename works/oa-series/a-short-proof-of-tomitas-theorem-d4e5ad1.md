# A short proof of Tomita’s theorem

Jonathan Sorce

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## OA-BOOK2-SORCE-2024-THM-3.3

**Documented** · false statement in a proof; the main theorem is not affected

Proposition 3.1, Theorem 3.3 and Remark 3.4

*Version*  
J. Funct. Anal. 286 (2024), no. 12, 110420; arXiv:2309.16762v3

**Reading or claim**

~~~~text
Let Ω be cyclic and separating for A, λ > 0 and n ≥ 0. For every a′ in A′ there is a bounded operator a in A with aΩ = Δ^n Θ(λ−Δ)a′Ω, whose norm is at most an explicit multiple of the norm of a′.
~~~~

**Correction or proposal**

~~~~text
Use smooth functions g with compact support in (0, ∞) in the place of the step functions. With an almost analytic extension of g and the bound of Lemma 2.6 of the first paper one gets for every a′ an operator a in A with aΩ = Δ^n g(Δ)a′Ω and a bound for its norm. With g(Δ) in the place of Θ(λ_2−Δ)Θ(Δ−λ_1) the rest of the proof works without change.
~~~~

**Evidence**

~~~~text
The functions f_k(z) = 1/(1 + e^{k(z−λ)}) have poles at λ + (2m+1)πi/k. For k > 1/2 some of them lie inside the contour, so the contour integral of z^n f_k(z)(z−Δ)^{−1} is not Δ^n f_k(Δ). A counterexample to the statement: 2 × 2 matrices with the density h = diag(1, 3.9), λ = 4, n = 0, and a′ the right multiplication by the matrix unit e_21. Then a = √3.9·e_21 has the norm 1.975, and the bound of the theorem is 1.371. No other constant helps: for N × N matrices with eigenvalues of h that are close to each other the map a′ ↦ a is close to the triangular truncation, whose norm grows like log N. For the direct sum of these algebras there is an a′ for which Θ(1−Δ)a′Ω does not belong to AΩ.
~~~~

**Scope**  
Tomita’s theorem and the other steps of the paper are not affected. The corrigendum (J. Funct. Anal. 288 (2025), no. 7, 110806) concerns Proposition 3.12 and not this point.

**Attribution**  
Found by Anthropic Claude Opus 5.6 at effort max on 22 December 2026, while writing the proofs of Tomita’s theorem for the book Modular Theory and Noncommutative Integration. A second run of the same model checked it the same day with a program of its own. The author was told on 22 December 2026. No human has checked it.

[Source](../../SOURCES.md#src-12bf897332d032) · Theorem 3.3 · [Original passage or record](https://arxiv.org/abs/2309.16762)
