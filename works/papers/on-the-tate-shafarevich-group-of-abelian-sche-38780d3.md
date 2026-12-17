# On the Tate-Shafarevich group of Abelian schemes over higher dimensional bases over finite fields

T. Keller

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## ART-KELLER-2016

**Documented** · argument or statement

Lemma 2.17 (the closure of a closed point of the generic fibre is finite over the base), used in the proofs of Corollary 2.18 and Theorem 4.27

*Version*  
Manuscripta Math. 150 (2016), 211–245; read in arXiv:1410.5293v2, which has the same numbering

**Reading or claim**

~~~~text
Lemma 2.17 states that for a proper relative curve π: C → X with X integral, the closure D̄ in C of a closed point D of the generic fibre is finite over X. This fails when dim X ≥ 2. Take X = A^2 over a field, C = P^1 × X, and D the point [u:v] = [x:y] of the generic fibre: D̄ is uy − vx = 0, the blow-up of A^2 at the origin, which is integral and contains the whole fibre over the origin, so D̄ → X is not finite. The last step of the proof, that a whole fibre inside D̄ would make D̄ reducible, is correct only when dim X ≤ 1. The lemma is used to show that the index δ kills the groups K_2 and K_3 of Corollary 2.18, and that d divides δ in Theorem 4.27.
~~~~

**Correction or proposal**

~~~~text
The author’s erratum replaces the lemma by Lemma 2.17′: if X is regular, integral and Noetherian and π is smooth and proper with connected one-dimensional fibres, then D̄ is an effective Cartier divisor, the set Z of points of X over which D̄ has a positive-dimensional fibre is closed and has codimension at least 2, and D̄ is finite locally free of rank deg D over X ∖ Z. The norm argument then runs over X ∖ Z, and restriction from X to X ∖ Z is injective on H^2(X, G_m), as X is regular and integral, and on H^3(X, G_m), by purity for the Brauer group. For d | δ the erratum uses only that D̄ is a Cartier divisor whose fibre degree is δ. Corollary 2.18 and Theorem 4.27 hold as stated, and no other result of the paper uses the lemma.
~~~~

**Evidence**

~~~~text
Over a point (a, b) ≠ (0, 0) of A^2 the equation uy − vx = 0 cuts out the single point [a:b] of P^1, and over (0, 0) it cuts out all of P^1; as uy − vx is irreducible, D̄ is this whole surface. The author’s Example A is the same construction over X = P^2: the closure of [u:v] = [x_1:x_2] is the blow-up of P^2 at [1:0:0].
~~~~

**Scope**

~~~~text
Corrected by the author: his erratum (6 pp., https://timo-keller.de/articles/TateShafarevich-Erratum.pdf, linked from his list of publications) gives the counterexample, Lemma 2.17′ and the new proofs. The same erratum also says that the nondegeneracy of the pairing in Theorem 4.32 is not proved, and replaces that theorem by Theorem 4.32′; that point is the author’s own.
~~~~

**Attribution**  
Found by OpenAI GPT-6 Astra (ChatGPT Pro mode) in a research run on Grothendieck’s archive (run RESEARCH\_SA05, November 2026), with the example. On 22 November 2026 Anthropic Claude Opus 5.5 at effort max read Lemma 2.17, Corollary 2.18 and the use in Theorem 4.27 in the arXiv source of v2 and checked the example. On 17 December 2026 Anthropic Claude Opus 5.5 at effort max read the author’s erratum. No human expert has checked our reading.

[Source](../../SOURCES.md#src-19a92563cff77c) · section 8 (Keller 2016, Lemma 2.17) · [Original passage or record](https://arxiv.org/abs/1410.5293v2)
