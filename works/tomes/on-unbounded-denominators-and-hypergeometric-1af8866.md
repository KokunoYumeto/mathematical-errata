# On unbounded denominators and hypergeometric series

C. Franc, T. Gannon, G. Mason

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## T5-IN17-FRANC-GANNON-MASON2018-THM-4.2-CASE-B

**Documented** · error

Theorem 4.2, proof that (i) implies (ii), case (b), p. 12: the carry counts c\_p(c − 1, m\_r) ≥ (r + 1)(j − k) and c\_p(b − 1, m\_r) ≤ (r + 1)(j − k − 1)

*Version*  
J. Number Theory 192 (2018), 197–220; doi:10.1016/j.jnt.2018.04.009. Read in arXiv:1708.04213v1 (14 August 2017), the only arXiv version, whose page numbers are given; the journal version was not seen

**Reading or claim**

~~~~text
In case (b) the proof sets m_r = Σ_{s=0}^{r} ((p − c_{k−1})p^{k−1} + Σ_{i=k}^{j−1} (p − c_i − 1)p^i) p^{Ms}, whose blocks have j − k + 1 digits, and states c_p(c − 1, m_r) ≥ (r + 1)(j − k) (written with n_r) and, since c_{j−1} > b_{j−1}, c_p(b − 1, m_r) ≤ (r + 1)(j − k − 1). Each printed count is r + 1 below the right one: the lower bound for c − 1 still holds, the upper bound for b − 1 is false.
~~~~

**Correction or proposal**

~~~~text
c_p(c − 1, m_r) ≥ (r + 1)(j − k + 1) and c_p(b − 1, m_r) ≤ (r + 1)(j − k). Adding a block to c − 1 carries at each of its j − k + 1 digits; adding it to b − 1 can carry only at its first j − k digits, because c_{j−1} > b_{j−1} stops the carry at the last one. With c_p(a − 1, m_r) = 0, as printed, Theorem 3.4 gives v_p(A_{m_r}) ≤ (r + 1)(j − k) − (r + 1)(j − k + 1) = −r − 1, the bound the proof displays.
~~~~

**Evidence**

~~~~text
Take p = 5 and (a, b; c) = (13/24, 5/8; 1/2): admissible, 5 is a good prime, and the period is M = 2. The 5-adic digits of a − 1, b − 1 and c − 1 are 1, 2, 1, 2, …; 4, 1, 4, 1, …; and 2, 2, 2, …. So j = 2, case (b) holds with k = 1, and m_r = 13(1 + 25 + ⋯ + 25^r). Adding m_0 = 13 to b − 1 carries once, against the printed bound 0, and adding it to c − 1 carries twice, so v_5(A_13) = 0 + 1 − 2 = −1. For r = 1 and 2 the counts are 2 and 3 for b − 1 (printed bound 0) and 4 and 6 for c − 1, and v_5(A_{m_r}) = −2 and −3. Each valuation was also computed exactly from A_m = (13/24)_m (5/8)_m / ((1/2)_m m!).
~~~~

**Scope**  
What still holds: Theorem 4.2 and the proof of case (b). The two printed counts are short by the same amount, so their difference, and with it the displayed bound v\_p(A\_{m\_r}) ≤ −r − 1, is unchanged. The first count is written with n\_r for the m\_r defined just above it.

**Attribution**  
Found by OpenAI GPT-6 Astra (ChatGPT Pro mode) in the series run for Book V (December 2026), with the corrected counts and their proof in that text. On 17 December 2026 Anthropic Claude Opus 5.5 at effort max read the proof in the arXiv source and on page 12 of the arXiv PDF, and checked the example by exact computation. No human expert has checked it.

[Source](../../SOURCES.md#src-18d3ddbdb566ca) · c4-fgm-carry-repair · [Original passage or record](https://arxiv.org/abs/1708.04213v1)
