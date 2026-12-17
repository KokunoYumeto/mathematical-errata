# Diophantine approximation and the subspace theorem

S. Goel, R. Lunia, A. Ray

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## T4-IN17-GOEL-LUNIA-RAY2025-PROP-2.16-LOG-PLUS

**Documented** · misprint

Section 2.2, proof of Proposition 2.16 (H(α) = M(α)^{1/n}), p. 8 of v1: the middle line of the computation of h(α)

*Version*  
arXiv:2502.00731v1 (2 February 2025). Version 2 (21 July 2026) carries the journal reference La Matematica 5 (2026), article 52; the journal’s text was not seen

**Reading or claim**

~~~~text
The proof writes the archimedean part of h(α) = Σ_v log⁺|α|_v as (1/[K:Q])·([K:Q]/n) Σ_j log|α_j|, with log in place of log⁺. With log the sum is log|a_0/a_n|, not a term of the Mahler measure, and the next line, which has max{1, |α_j|}, does not follow from it.
~~~~

**Correction or proposal**

~~~~text
The archimedean sum is (1/n) Σ_j log⁺|α_j| = (1/n) Σ_j log max{1, |α_j|}, as the next line of the computation has it.
~~~~

**Evidence**

~~~~text
For α = 1/2, with minimal polynomial 2X − 1 (n = 1, a_n = 2), the printed line gives log(1/2) + log 2 = 0, while h(1/2) = log 2.
~~~~

**Scope**  
What still holds: the proposition. Corrected by the authors: v2 (21 July 2026), Proposition 2.17, p. 10, has log⁺ in that line and adds the argument at the nonarchimedean places through Gauss’s lemma.

**Attribution**  
Found by OpenAI GPT-6 Astra (ChatGPT Pro mode) in the series run for Book IV (December 2026), with the example in that text. On 17 December 2026 Anthropic Claude Opus 5.5 at effort max read the proof on rendered images of p. 8 of v1 and p. 10 of v2. No human expert has checked it.

[Source](../../SOURCES.md#src-058199256545e1) · lem:arith-enumeration:proof · [Original passage or record](https://arxiv.org/abs/2502.00731v1)
