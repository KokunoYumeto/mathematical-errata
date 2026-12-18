# Goussarov–Polyak–Viro type formulas for $(4k-1)$-dimensional knots and links in $\\mathbbR^6k$

Neeti Gauniyal and Victor Turchin

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## S6-IVE10

**Documented** · remark: Local corrections in the lifted-link formulas

\\S2.1, Corollary 3.2, Example 3.11, Theorem 4.1 and Appendix A

*Version*  
Proceedings of the Edinburgh Mathematical Society, 69(4):1466–1505, 2026; doi:10.1017/S0013091526101485; URL https://doi.org/10.1017/S0013091526101485

**Reading or claim**

~~~~text
The graphing calculation in GauniyalTurchin2026Root (Example 3.11, p. 1485) prints two mixed linking numbers as $+2$. With the individual Ekholm orientations specified in \S2.1, both numbers are $-2$. The stated conclusion $W=(2,2)$ remains correct. Here is a direct orientation check. Put $n=4k-1$ and $d=2k$, and represent a two-point configuration by $(0,h(x))$, where $h:S^n\to S^d\subset\mathbb R^{d+1}$ is constant near infinity at a nonpolar point and has both poles as regular values. Its two long graphs are \[ X(x)=(x,0),\qquad Y(x)=(x,h(x)) \quad\text{in }\mathbb R^n\times\mathbb R^{d+1}. \] Project away the last normal coordinate and write $h'=(h_1,\ldots,h_d)$. Both projected components are embeddings; their mixed double locus consists of $h^{-1}(N)$ and $h^{-1}(S)$. Let $u$ be a basis of $\ker Dh'$ and choose a complementary basis $v$ with $(u,v)$ positive in the source. The intersection-orientation rule on p.~1470 tests the frame $(u,v,w)$, where $w=(v,Dh'v)$. Subtracting the first-graph complement from the second gives determinant $\det(Dh'|_v)$. Thus the individual Ekholm orientation is the kernel orientation for the standard target $\mathbb R^d$. The outward-normal-first orientation on $S^d$ agrees with the coordinates $h'$ at the north pole and reverses at the south pole, since $d$ is even. Exactly one of the two regular-fibre orientations is therefore reversed. The individual $L^+$ and $L^-$ have these Ekholm orientations. Only their adjusted union is $L=L^+\sqcup(-L^-)$, as stated on p.~1471; its additional minus must not be applied again to the individual mixed-link terms. Linking is symmetric here, since $d^2$ is even. If $H(h)$ is the Hopf invariant defined by linking the regularly oriented fibres, then \[ \operatorname{lk}_X(L^+_{XY},L^-_{XY}) =\operatorname{lk}_Y(L^+_{YX},L^-_{YX})=-H(h). \] There are no self-double terms. Equations~(3.9)--(3.10) consequently give \[ W(G_*h)=(H(h),H(h)). \] The positive Whitehead square has Hopf invariant $2$. This proves the correction, while retaining the stated graphing value, the positive Hopf-class value $(1,1)$, and the cabling value $(2m,2m)$ used on p.~1499. Six further local corrections in the same work are as follows. The local target-coordinate space on p.~1470 is $\mathbb R^{3\ell-1}$, rather than $\mathbb R^{2\ell-1}$, as its last coordinate index and the preceding map show. In Corollary~3.2, equation~(3.4), p.~1476, the multiplicity is $\binom mi$, rather than $\binom3i$: Proposition~3.1 indexes the choices by subsets of the $m$ components. The truncation $i\le3$ remains, with zero multiplicity for $i>m$. The pushed class on p.~1493 lies in $H_{2k-1}(S^{4k-1}\setminus L)$, rather than $H_1$; the case $k=1$ used here already has the correct degree. The variation display on p.~1497 requires $+\tfrac13\Delta\Omega_{S^{2k}}$, in agreement with (4.3), in place of its minus. Since $\Delta\Omega_{S^{2k}}=0$ in that argument, its invariance conclusion is unchanged. The item cited as Proposition~3.11 on p.~1499 is Example~3.11. Finally, the definition of $\Omega^n C(m,\mathbb R^q)$ on p.~1503 uses maps to $C(m,\mathbb R^q)$, rather than $C(k,\mathbb R^q)$. The graphing correction preserves the cabling input to the nearest proof of Theorem~4.1 and its coefficient $+\tfrac13\Omega_{S^{2k}}$. The lifted-link calibration in statements of the paper retains that formula and its stated orientation convention. Two model readers, both using GPT-6 Astra (OpenAI), ChatGPT Pro mode, independently read the actual pp.~1470--1471, 1476, 1484--1486, 1493, 1497, 1499 and 1503 and checked the seven corrections, including the graphing orientation calculation. One also read the complete nearest proofs of Theorem~3.9, Theorem~4.1 and Appendix~A, together with the surrounding text on pp.~1469--1478, 1483--1490 and 1492--1505; the second reader's scope is the specified actual pages and the independent local calculations. This does not certify every foundational input or the entire article, and no human review is recorded.
~~~~

**Scope**  
Printed as remark 34.10 on p. 1935 of Paper IV (v2).

**Attribution**  
The note states its own check: Two model readers, both using GPT-6 Astra (OpenAI), ChatGPT Pro mode, independently read the actual pp.~1470--1471, 1476, 1484--1486, 1493, 1497, 1499 and 1503 and checked the seven corrections, including the graphing orientation calculation.

[Source](../../SOURCES.md#src-4a8b5a6a4383da) · IVE10 · [Original passage or record](https://github.com/KokunoYumeto/s6-complex-structure-workbench/blob/7b15214d0b649d1c3dea5de25d8b7196c4f86144/papers/IV/v2/S6_series_IV.pdf)
