# The Bloch conjecture

Vladimir Guletskii

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## TT-IN23-GULETSKII-2512.12451-THM-A

**Documented** · gap in a proof

p. 15, “Case 1: a = 0” in the proof of Theorem A (announced on p. 9); the same step on p. 21 in the proof of Theorem B

*Version*  
arXiv:2512.12451v1 (13 December 2025), the only version on 23 December 2026

**Reading or claim**

~~~~text
F is a surface in X × X that is finite over both factors, and P_F is the point of X over the function field of F given by a projection. If the class of F is balanced, the text concludes that P_F is rationally equivalent to a point of transcendence degree less than 2, and applies Theorem 2.3.1 (iv).
~~~~

**Correction or proposal**

~~~~text
A balanced class of F controls only the trace of P_F, that is, the sum of its conjugates over the generic point of the other factor. The proof would need a surface F of degree one over a factor, or a reason why the conjugates of P_F are rationally equivalent to each other. No repair is known to us.
~~~~

**Evidence**

~~~~text
A counterexample to the step: let X be a smooth quintic surface in P³ and F the intersection of two general divisors of the class m(h₁ + h₂) on X × X. Then [F] = m²(H² × X + 2H × H + X × H²) is balanced, and the trace of P_F is constant. If the class of P_F had transcendence degree less than 2, Theorem 2.3.1 would make the diagonal balanced and give p_g(X) = 0. But p_g(X) = 4.
~~~~

**Scope**  
The proofs of Theorems A and B are incomplete; what comes before p. 15, and Theorem 2.3.1, are not affected. The statement of Theorem A in characteristic 0 holds by the proof that OpenAI published on 24 September 2026 for surfaces with p\_g = 0. For Theorem B no other proof is known to us.

**Attribution**  
The counterexample was found by OpenAI GPT-6 Astra (ChatGPT Pro mode) in the writing of Tome II.B of the Grothendieck archive series (hexagon:2612.02985, Proposition 3.121). Two runs of Anthropic Claude Opus 5.6 at effort high followed the argument of the preprint on 23 December 2026, the second one before it saw the finding. The author was told on 23 December 2026. No human has checked it.

[Source](../../SOURCES.md#src-c704f5c1c68752) · TT-IN23-GULETSKII-2512.12451-THM-A · [Original passage or record](https://arxiv.org/abs/2512.12451)
