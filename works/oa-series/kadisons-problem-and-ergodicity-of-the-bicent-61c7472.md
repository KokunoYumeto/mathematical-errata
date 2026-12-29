# Kadison’s problem and ergodicity of the bicentralizer flow

Amine Marrakchi

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## OABOOKS-03

**Documented** · error in the mathematics

Section 1, proof of Lemma 1.1, p. 5: "‖ξ‖ = ‖ξ−ξ∘E‖+‖ξ∘E‖"; Lemma 1.1, Lemma 1.2, Theorem A (1)

*Version*  
arXiv:2606.23636v2 (11 August 2026)

**Reading or claim**

~~~~text
For the conditional expectation E of M onto D'∩M only ≤ holds in general. Lemma 1.1 is false: P=M_2(C)⊗1 in M=M_2(C)⊗M_4(C), ξ=Tr(h·), h=(1/(2√3)) Σ_k σ_k⊗e_{k0} (k=1,2,3, Pauli matrices): ‖ξ‖=1, ξ=0 on P'∩M, and the norm of ξ on A'∩M is 1/√3>1/2 for every maximal abelian A in P. With the symmetric and antisymmetric tensors in C^n⊗C^n the constant has to be at least ((n−1)/(n+1))^{1/2}, so no constant below 1 works for all P.
~~~~

**Correction or proposal**

~~~~text
Theorem A (1) (N hyperfinite, no expectation) needs a further assumption: there is an irreducible R in R⊗B(ℓ²) such that A'∩M is of type II for every abelian A in R (hexagon:2612.11092, Theorem A). It holds for N⊗R in M⊗R, N any hyperfinite factor with separable predual.
~~~~

**Scope**  
Theorem A (1) is false as stated, and with it the sentence of the introduction that MASA-ergodic and R-ergodic are the same. Theorem A (2) stands (Theorem B with Theorem E (1) and Corollary 10.8 of arXiv:2308.15163), Theorems B and C do not use the lemma.

**Attribution**  
The example was calculated by hand by three runs (Anthropic Claude Opus 5.6 and 5.5 at effort max) and by program; the counterexample to Theorem A (1) was derived twice by one run and read in three rounds by another (Claude Opus 5.6 at effort max). The author was written to on 29 December 2026. No human has checked it.

[Source](../../SOURCES.md#src-3387ff5d86c852) · OABOOKS-03 · [Original passage or record](https://hexagonmath.org/2612.11092)
