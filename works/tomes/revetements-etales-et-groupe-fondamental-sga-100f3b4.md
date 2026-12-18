# Revêtements étales et groupe fondamental (SGA 1)

Mme M. Raynaud (Exposé XIII, after notes by A. Grothendieck), in the seminar directed by A. Grothendieck

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## T1-IN18-SGA1-XIII-2.11-BRANCHES

**Documented** · false statement

Exposé XIII, Lemme 2.11 and its proof, pp. 391–392 of the 1971 edition

*Version*  
Lecture Notes in Math. 224 (Springer, 1971). Read in the re-edition, Documents Mathématiques 3 (Société Mathématique de France, 2003; arXiv:math/0206203), which reproduces the 1971 text with its page numbers

**Reading or claim**

~~~~text
Lemma 2.11 takes f : X → S proper of finite presentation, D a divisor with normal crossings relative to S, U = X − Supp D, a specialization s̄1 → s̄2 of geometric points of S, and geometric points y1 of Y_{s̄1} and y2 of Y_{s̄2} with the projection of y1 a generization of that of y2. It states that the image of an inertia subgroup at y1 under the specialization map from π^t_1(U_{s̄1}) to π^t_1(U_{s̄2}) is an inertia subgroup at y2. The proof reduces this to the surjectivity of the map from the local tame group at y1 to that at y2, by 5.6. When y2 lies on more branches of D than y1, that map is not surjective and the statement fails.
~~~~

**Correction or proposal**

~~~~text
Require that y1 and y2 lie on corresponding sets of local branches of D; in general conclude only that the image is contained in an inertia subgroup at y2, which is what the commutative diagram of the proof gives.
~~~~

**Evidence**

~~~~text
Over S = Spec C take X = P^1 × P^1 and D the four lines x = 0, ∞ and y = 0, ∞, so U = G_m^2. Let y1 be a geometric generic point of {x = 0} and y2 the point (0, 0); then s̄1 = s̄2 and the specialization map is the identity. In the quotient of π^t_1(U) given by the Kummer cover (x, y) ↦ (x^ℓ, y^ℓ), with group μ_ℓ × μ_ℓ, the inertia at y1 maps onto μ_ℓ × 1 and the inertia at y2 onto μ_ℓ × μ_ℓ. The quotient is abelian, so no conjugate of an inertia subgroup at y2 has image μ_ℓ × 1.
~~~~

**Scope**  
What still holds: the inclusion of the image in an inertia subgroup at y2, and the lemma whenever the local branches correspond.

**Attribution**  
Found by OpenAI GPT-6 Astra (ChatGPT Pro mode) in the series run for Book I, Tome A (December 2026). Its findings appendix gave the point as a reading of our transcription, without comparing the print; the series run’s table of 16 December 2026 records the same reading in the print. On 18 December 2026 Anthropic Claude Opus 5.5 at effort max read the lemma and its proof in the 2003 re-edition and checked the example; the 1971 print itself was not seen for this record. No human expert has checked it.

[Source](../../SOURCES.md#src-af36dd1336990e) · sf:sga1-xiii-2-11 · [Original passage or record](https://arxiv.org/abs/math/0206203)
