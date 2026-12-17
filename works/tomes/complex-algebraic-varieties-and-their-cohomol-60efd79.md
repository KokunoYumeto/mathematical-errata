# Complex Algebraic Varieties and their Cohomology

D. Arapura

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 editorial

## T5-IN17-ARAPURA2003-THM-12.1.1-SUBMERSION

**Editorial** · reading: a hypothesis given in the surrounding text, not in the statement

Chapter 12, Theorem 12.1.1 (Ehresmann) and the sketch of its proof, p. 97

*Version*  
Lecture notes dated 16 July 2003, 143 pp., on the author’s web page

**Reading or claim**

~~~~text
As printed, the theorem assumes that f : X → Y is a proper smooth map of connected C∞ manifolds and concludes that f is a C∞ fibre bundle, so that its fibres are diffeomorphic. The paragraph before it defines a submersion, and the sketch of the proof uses that df vanishes nowhere, so the theorem is meant for proper submersions; the statement does not say so, and read literally it is false. The sketch also takes the time-one map of the flow with velocity ∇f to carry f^{−1}(0) to f^{−1}(1).
~~~~

**Correction or proposal**

~~~~text
Read the theorem for a proper submersion, as the surrounding text intends; the complete proof the notes cite, [MK, 4.1], is for that case. In the sketch, the flow with velocity ∇f/|∇f|² changes f at unit speed, so its time-one map carries f^{−1}(0) onto f^{−1}(1); along the flow of ∇f, f changes at the rate |∇f|².
~~~~

**Evidence**

~~~~text
Read literally: f(x) = x² on R is proper and smooth, and its fibres {0} and {−1, 1} are not diffeomorphic. A constant map from a circle to R is proper and smooth, with fibres a circle and the empty set.
~~~~

**Scope**  
What still holds: Ehresmann’s theorem for proper submersions, for which the notes refer to \[MK, 4.1\].

**Attribution**  
Found by OpenAI GPT-6 Astra (ChatGPT Pro mode) in the series run for Book V (December 2026), with both corrections in that text. On 17 December 2026 two sessions of Anthropic Claude Opus 5.5 at effort max read the theorem and the sketch on p. 97 of the notes as on the author’s web page; one of them also found that the errata on that page are for the author’s book of 2012 and do not mention this point. No human expert has checked it.

[Source](../../SOURCES.md#src-6edbb601f44d4e) · corr:arapura-proper-submersion; corr:arapura-unit-speed-flow · [Original passage or record](https://www.math.purdue.edu/~arapura/preprints/sheaves.pdf)
