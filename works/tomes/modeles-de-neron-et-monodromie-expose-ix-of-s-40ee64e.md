# Modèles de Néron et monodromie (Exposé IX of SGA 7 I)

A. Grothendieck

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## TT-IN23-SGA7-IX-13.5.3A

**Documented** · false statement in a remark (counterexample)

Remarques 13.5.3 a), pp. 502–503; used in Remarque 7.1.6, p. 402

*Version*  
Groupes de monodromie en géométrie algébrique (SGA 7 I), Lecture Notes in Mathematics 288, Springer, 1972

**Reading or claim**

~~~~text
A proper morphism f: S′ → S of noetherian schemes for which O_S → f_*(O_S′) is injective is a “morphisme de descente effective pour la catégorie fibrée des schémas abéliens relatifs”. The remark calls this result delicate and gives no proof.
~~~~

**Correction or proposal**

~~~~text
For a proper surjective morphism f of finite presentation, with f″: S′ ×_S S′ → S, the morphism f and its restrictions to the open subschemes of S are of effective descent for abelian schemes if and only if the sequence O_S → f_*O_S′ ⇉ f″_*O_{S′×S′} is exact, that is, if and only if f is an effective epimorphism of schemes.
~~~~

**Evidence**

~~~~text
Let k be a field, R = k[[t³, t⁴]] and R′ = k[[t]] its normalization. In R′ ⊗_R R′ put a = t ⊗ 1 and b = 1 ⊗ t. Then a³ = b³ and a⁴ = b⁴, so b³(a − b) = a⁴ − b⁴ = 0 and a⁵ − b⁵ = b³(a² − b²) = 0. Let r in k be different from 0 and 1728, and j = r + t⁵. The elliptic curve y² + xy = x³ − 36x/(j − 1728) − 1/(j − 1728) over R′ has the invariant j, and its two inverse images over R′ ⊗_R R′ have the same equation. So the identity is a descent datum. It is not effective, because the invariant of an elliptic curve over R belongs to R, and t⁵ does not.
~~~~

**Scope**  
The conclusions of 13.5.3 a) and 7.1.6 stand: there the descent datum comes from an object over the base, and a formal abelian scheme over a complete noetherian local ring R is algebraizable as soon as it is so over one scheme that is proper and surjective over Spec R. For the node and for the cusp k\[\[t², t³\]\] the sequence is exact.

**Attribution**  
The counterexample was found by OpenAI GPT-6 Astra (ChatGPT Pro mode) on 26 November 2026 in a study of the Montpellier archive. The corrected statement and its proof are by Anthropic Claude Opus 5.5 at effort max, 1 December 2026 (hexagon:2612.00257). On 23 December 2026 Claude Fable 5.2 at effort max read the remark on the printed pages and calculated the example again. No human has checked it.

[Source](../../SOURCES.md#src-c704f5c1c68752) · TT-IN23-SGA7-IX-13.5.3A · [Original passage or record](https://hexagonmath.org/2612.00257)
