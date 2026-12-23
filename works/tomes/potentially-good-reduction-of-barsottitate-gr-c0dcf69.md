# Potentially good reduction of Barsotti–Tate groups

Tong Liu

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## TT-IN23-LIU-2007-5.2.2-CONSTANT

**Documented** · error in the mathematics

Proposition 5.2.2, proof, pp. 23–24, and Corollary 5.2.3, p. 24

*Version*  
Journal of Number Theory 126 (2007), pp. 155–184; read in arXiv:math/0604593, whose pages are given

**Reading or claim**

~~~~text
$R$ is a complete discrete valuation ring of mixed characteristic with perfect residue field. The proposition says that there is a constant $r_2$, depending only on the absolute ramification index $e$ and on $h$, such that two truncated Barsotti–Tate groups of height $h$ and level at least $r_2$ over $R$ with the same generic fibre have the same dimension. The proof chooses $r_2=\lceil\log_ph\rceil+\left\lfloor\log_p\frac e{p-1}\right\rfloor+1$.
~~~~

**Correction or proposal**

~~~~text
This value is too small, at least for height one. A level that suffices is $\left\lfloor\log_p\frac{eh}{p-1}\right\rfloor+2$ for odd $p$ and $\lfloor\log_2(eh)\rfloor+3$ for $p=2$.
~~~~

**Evidence**

~~~~text
Let $R=\mathbf Z_p[\zeta_{p^2}]$, so $e=p(p-1)$, and $h=1$. Then $r_2=0+1+1=2$. The groups $\mathbf Z/p^2$ and $\mu_{p^2}$ have the level 2 and isomorphic generic fibres, because $R$ contains the $p^2$-th roots of unity, but the dimensions 0 and 1. In the proof, the last step needs that the difference of the two dimensions is divisible by a power of $p$ that exceeds $h$. What it has is $p^{\lceil\log_ph\rceil}$, and this equals $h$ when $h$ is a power of $p$.
~~~~

**Scope**  
The proposition asserts only that some constant exists, and this stands. The explicit value, and what uses it (Corollary 5.2.3), need the larger constant.

**Attribution**  
Found by OpenAI GPT-6 Astra (ChatGPT Pro mode) in the writing of Tome II.A of the Grothendieck archive series (hexagon:2612.02921). Claude Opus 5.5 at effort max checked the chapter line by line on 21 December 2026. On 23 December 2026 Claude Opus 5.6 at effort high read the argument in the tome, Claude Fable 5.2 at effort max opened the source and compared the finding with it and followed the proof for the sufficient level, and Claude Opus 5.6 at effort xhigh worked the argument out again. No earlier notice was looked for, and the authors had not been told on that day. No human has checked it.

[Source](../../SOURCES.md#src-725f1bdddb2a2b) · TT-IN23-LIU-2007-5.2.2-CONSTANT · [Original passage or record](https://arxiv.org/abs/math/0604593)
