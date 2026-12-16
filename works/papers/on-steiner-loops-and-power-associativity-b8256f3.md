# On Steiner loops and power associativity

Pl. Kannappan

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## ART-KANNAPPAN-2007

**Documented** · argument or statement

Section 2, the sentence after the H-condition (2.1) and its figure, p. 220

*Version*  
Banach J. Math. Anal. 1 (2007), no. 2, 216-220; doi:10.15352/bjma/1240336219

**Reading or claim**

~~~~text
After the H-condition (2.1) (x1y2 = x2y1 and x1y3 = x2y2 = x3y1 imply x2y3 = x3y2), the paper states that the H-condition implies power associativity in the form x·y^(n+m) = (x·y^n)·y^m for all x, y in G and all integers m, n. For arbitrary x this does not follow from (2.1): with n = m = 1 it is the right alternative law x·y^2 = (x·y)·y, which fails in a loop of order 8 whose multiplication satisfies (2.1).
~~~~

**Correction or proposal**

~~~~text
With x = e the display reads y^(n+m) = y^n·y^m, the power associativity the section speaks of. The identity for arbitrary x should be dropped.
~~~~

**Evidence**

~~~~text
On Q = F_2^2 × F_2, with s ≠ 0 fixed in F_2^2, put (u, a)(v, b) = (u + v, a + b + δ_{u,s}δ_{v,s}). This is a commutative loop of order 8 with identity (0, 0), every element generates an associative subloop, and its multiplication satisfies (2.1) (checked over all 8^6 choices of x1, x2, x3, y1, y2, y3). For t ∉ {0, s}, x = (t, 0) and y = (s, 0): y^2 = (0, 1) and x·y^2 = (t, 1), while x·y = (t + s, 0) and (x·y)·y = (t, 0).
~~~~

**Scope**  
What still holds: power associativity in the ordinary sense (the display with x = e), the sense of Theorem 2.1, which is classical for left Bol loops.

**Attribution**  
Found by OpenAI GPT-6 Astra (ChatGPT Pro mode) in a run on Grothendieck’s notes on three-nets (Montpellier archive, cote 74); the run’s record is dated 2 December 2026. On 16 December 2026 Anthropic Claude Opus 5.5 at effort max read Section 2 (pp. 219-220) of the published version and checked the example by computer. No human expert has checked it.

[Source](../../SOURCES.md#src-81d74a001493a7) · record of 2 December 2026, section 5 (classical hexagonal closure and the source correction) · [Original passage or record](https://doi.org/10.15352/bjma/1240336219)
