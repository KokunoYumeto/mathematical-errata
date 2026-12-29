# Homotopically stratified sets

F. Quinn

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## T5-IN17-QUINN1988-PROP-2.9-3-NEIGHBORHOOD-BASE

**Documented** · gap in a proof

§2, Proposition 2.9(3), p. 460, and the last paragraph of its proof, p. 463: the map from holink(X, Z) to the homotopy pushout

*Version*  
J. Amer. Math. Soc. 1 (1988), no. 2, 441–499; doi:10.1090/S0894-0347-1988-0928266-2. Read on page images of the journal printing

**Reading or claim**

~~~~text
Part (3) asserts that if Y ⊂ X is tame, the natural map from the homotopy pushout of holink(Y, Z) ← holink(X, Y, Z) → holink((X − Y) ∪ Z, Z) to holink(X, Z) is a fiber homotopy equivalence over Z. The proof maps a neighborhood V − Z to the pushout through the taming arcs S*(x, −), and ends: “This map of a neighborhood induces a map from holink(X, Z) to the pushout, which is easily seen to be a fiber homotopy inverse for the natural map.” A holink path γ, with γ(0) in Z, enters this construction at a point γ(τ) with τ > 0, and its image lies over the end of the taming arc of γ(τ) in Z, a point b(γ(τ)), not over γ(0). Taking τ small makes the two points close, not equal, so the induced map is not over Z as written, and the step that would make it a fiber homotopy inverse over Z is missing.
~~~~

**Correction or proposal**

~~~~text
What is missing is a correction of the base point from b(γ(τ)) to γ(0), continuous in γ and compatible with the pushout. Book V does not supply it in general: it makes the neighborhood map and its base motion explicit and proves directly the lifting consequence its induction needs, with an exact Hurewicz lift.
~~~~

**Evidence**

~~~~text
The end of the taming arc moves with x in general: in X = R² with Z the first axis, the deformation S*((u, v), t) = (u + tv, (1 − t)v) fixes Z, keeps X − Z off Z for t < 1 and ends in Z, and the arc of (0, τ) ends at (τ, 0), not at (0, 0), for every τ > 0. This illustrates the base motion; it is not a counterexample to (3).
~~~~

**Scope**  
What still holds: parts (1) and (2) of Proposition 2.9, which this does not touch. Book V claims neither a counterexample to (3) nor a proof of its general fiber homotopy equivalence, and gives its own proof of the case it needs, closed unions of whole strata.

**Attribution**  
Found by OpenAI GPT-6 Astra (ChatGPT Pro mode) in the series run for Book V (December 2026), which calls it a missing step in the written passage, not a counterexample to the proposition. On 17 December 2026 Anthropic Claude Opus 5.5 at effort max read Proposition 2.9 and its proof on page images of pp. 460–463 of the journal printing. No human expert has checked it.

[Source](../../SOURCES.md#src-18d3ddbdb566ca) · bv:c4:whole-strata:III.1 · [Original passage or record](https://doi.org/10.1090/S0894-0347-1988-0928266-2)

## T5-IN17-QUINN1988-LEMMA-3.3-RELATIVE-PARAMETERS

**Documented** · misprint

§3, proof of Lemma 3.3, the relative version, p. 470: g(a, s, t) = f(a, max{s + t, 1}) and the relative lift (a, t) ↦ G(a, st, (1 − s)t) with s = min{j(a), 1}

*Version*  
J. Amer. Math. Soc. 1 (1988), no. 2, 441–499; doi:10.1090/S0894-0347-1988-0928266-2. Read on page images of the journal printing

**Reading or claim**

~~~~text
The proof first derives a relative version of the lifting property. Given j: A → [0, ∞) and a lift on A × {0} ∪ j^{−1}([0, 1)) × I, it defines g on (A × {0} ∪ j^{−1}([0, 1)) × I) × I by g(a, s, t) = f(a, max{s + t, 1}), extends the given lift of g on (−) × {0} to a lift G, and takes (a, t) to G(a, st, (1 − s)t), where s = min{j(a), 1}. Since s and t lie in [0, 1], max{s + t, 1} lies in [1, 2], outside the interval on which f is defined, and at t = 0 it gives f(a, 1), not f(a, s). With s = min{j(a), 1}, a point with j(a) ≥ 1 and t > 0 goes to (a, t, 0), outside the domain of G, and at j(a) = 0 the lift is G(a, 0, t), not the prescribed G(a, t, 0).
~~~~

**Correction or proposal**

~~~~text
g(a, s, t) = f(a, min{s + t, 1}), so that g(a, s, 0) = f(a, s), and the relative lift (a, t) ↦ G(a, (1 − s)t, st) with s = min{j(a), 1}. At j(a) = 0 this is G(a, t, 0), the prescribed lift; where j(a) ≥ 1 it is G(a, 0, t), with (a, 0) in A × {0}; and it lies over g(a, (1 − s)t, st) = f(a, t), up to the small homotopy of g.
~~~~

**Evidence**

~~~~text
With s = t = 3/4, max{s + t, 1} = 3/2 is not in I = [0, 1]. For a point a with j(a) = 2 and t = 1/2, s = 1 and the printed formula evaluates G at (a, 1/2, 0); but (a, 1/2) is not in A × {0} ∪ j^{−1}([0, 1)) × I, since j(a) ≥ 1.
~~~~

**Scope**  
What still holds: Lemma 3.3 and its proof by induction on the number of strata; with both formulas corrected, the relative step gives the relative lift the induction uses. Correcting only the maximum would leave the second defect.

**Attribution**  
Found by OpenAI GPT-6 Astra (ChatGPT Pro mode) in the series run for Book V (December 2026), with the corrected parameters in that text, written there as s(a) = 1 − min{j(a), 1} and G((a, s(a)t), (1 − s(a))t). On 17 December 2026 Anthropic Claude Opus 5.5 at effort max read the passage on a page image of p. 470 of the journal printing. No human expert has checked it.

[Source](../../SOURCES.md#src-18d3ddbdb566ca) · bv:c4:whole-strata:VII · [Original passage or record](https://doi.org/10.1090/S0894-0347-1988-0928266-2)
