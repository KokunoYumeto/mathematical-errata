# Proving the Birch and Swinnerton-Dyer conjecture for specific elliptic curves of analytic rank zero and one

Robert L. Miller

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## S6-IE17

**Documented** · remark: Miller's invariant formula and rank scope

arXiv version, pp. 2–3 and \\S7; published version, pp. 328–330

*Version*  
LMS Journal of Computation and Mathematics, 14:327–350, 2011; doi:10.1112/S1461157011000180; URL https://arxiv.org/pdf/1010.2431v3; Cited preprint edition: arXiv:1010.2431v3, 21 December 2011; preprint page and statement references use that edition

**Reading or claim**

~~~~text
The invariant formula in the arXiv version, p.~3, and the published article, p.~330, has a sign error. With the other displayed definitions retained, it must be \[ c_6=-b_2^3+36b_2b_4-216b_6. \] Indeed, put $Y=2y+a_1x+a_3$ and $X=x+b_2/12$. Completing the square and translating the cubic gives \[ Y^2=4X^3-\frac{c_4}{12}X-\frac{c_6}{216}, \] which fixes the sign. For the standardized minimal model $66b1=[1,1,1,-2,-1]$, this gives \[ b_2=5,\quad b_4=-3,\quad b_6=-3,\qquad c_4=97,\quad c_6=-17,\quad \Delta=528. \] The printed plus sign instead gives $c_6=233$ and $(c_4^3-c_6^2)/1728=1987/4$, which cannot be the integral discriminant of that equation. The nearby $b_6=a_3^3+4a_6$ has the usual square replaced by a cube; under the page's explicit $a_3\in\{0,1\}$ normalization these agree, so it introduces no numerical error there. There is also a version distinction in the rank scope. The arXiv introduction, p.~3, says that rank zero and one are the main cases of interest, while the headings of Theorems~7.1, 7.2 and~7.4 omit a rank restriction. The published article makes the standing restriction to rank zero or one explicit on p.~329. This clarification belongs to the author. Its Theorem~1.2 explicitly includes the analytic-rank-at-most-one hypothesis in both versions; the uses of that theorem here, including statements of the paper and the $66b$ comparison in statements of the paper, satisfy it. No rank-two BSD assertion is inferred from the earlier unqualified headings. Two model readers using GPT-6 Astra (OpenAI), ChatGPT Pro mode independently checked the original invariant formula, the exact counterexample and the published rank qualification. The corrected coefficient formula leaves the stated scope of Theorem~1.2 and the exact applications here unchanged; its imported arithmetic and computational proofs retain their own source obligations.
~~~~

**Scope**  
Printed as remark C.17 on p. 398 of Paper I (v5).

**Attribution**  
Check events recorded for this note: connected-argument first reading in an earlier checkpoint of the run (OpenAI GPT-6 Astra (ChatGPT Pro mode), 13 December 2026); used and rechecked in the run (OpenAI GPT-6 Astra (ChatGPT Pro mode), 14 December 2026).

[Source](../../SOURCES.md#src-12e99fab130e68) · IE17 · [Original passage or record](https://github.com/KokunoYumeto/s6-complex-structure-workbench/blob/7b15214d0b649d1c3dea5de25d8b7196c4f86144/papers/I/v5/S6_series_I.pdf)
