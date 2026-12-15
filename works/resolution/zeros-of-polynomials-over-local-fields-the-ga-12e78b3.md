# Zeros of polynomials over local fields---The Galois action

James Ax

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## RES-AX1

**Documented** · false as stated

Proposition \\(2^{\\prime}\\)(b), p.~425, traced to Corollary 2 to Lemma 6, p.~424. Endpoint checked through F.-V. Kuhlmann, \\emph{The defect}, arXiv:1004.2135v1, Example 3.12, pp.~11--12 and following paragraph. Original access was partial.

*Version*  
J. Algebra 15 (1970), 417--428, doi:10.1016/0021-8693(70)90069-4

**Reading or claim**

~~~~text
In a perfect henselian valued field \((K,v)\) of rank one, for \(a\in\widetilde K\setminus K\) there exists \(c\in K\) with \(v(a-c)\ge\min_{a^{\prime}\ne a}v(a-a^{\prime})\), over conjugates of \(a\).
~~~~

**Correction or proposal**

~~~~text
Allow arbitrary positive slack in the valuation bound. Here the \(n\)-term partial sums give valuation \(-1/p^{n+1}\), tending to zero without attaining it. The approximation argument used in the article proves the slack version independently. The example concerns endpoint attainment.
~~~~

**Evidence**

~~~~text
Take the perfect hull \(K=\bigcup_{n\ge0}\mathbf F_p((t^{1/p^n}))\), henselian as an algebraic extension of a complete discretely valued field, still of rank one. In the Hahn field put \(a=\sum_{j\ge1}t^{-1/p^j}\), so \(a^p-a=t^{-1}\). Every \(c\in K\) has support in \(p^{-n}\mathbf Z\) for some \(n\), hence misses the exponent \(-1/p^{n+1}\) and has \(v(a-c)<0\). In particular \(a\notin K\). Its distinct conjugates differ by nonzero elements of \(\mathbf F_p\), giving minimum zero.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-near-perfect

**Attribution**

~~~~text
Sudesh K. Khanduja, \emph{A note on a result of J. Ax}, J. Algebra 140 (1991), 360--361, as credited by Kuhlmann on p.~12. The displayed version follows Kuhlmann. Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).
~~~~

[Source](../../SOURCES.md#src-e4b6e1a477a148) · AX1
