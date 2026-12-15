# Grundzüge der Mengenlehre

Felix Hausdorff

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## OA7-C7-2326-01

**Documented** · false positive-distance assertion for closed bounded sibling sets

VIII, Section9, general dyadic-cell construction begun on p.321; p.322, the lower sibling distances and the parenthetical positivity assertion used for inverse continuity. The conclusion continues on p.323.

*Version*  
Hausdorff, F. (1914). Grundzüge der Mengenlehre. Veit &amp; Comp., Leipzig. Original1914 edition. · 1914 · Veit &amp; Comp., Leipzig · 1914 first edition, VIII §§8–9 pp.315–318

**Reading or claim**

~~~~text
The general construction assumes nonempty bounded closed nested cells, disjoint siblings and diameters tending to zero along every binary branch. For a fixed branch the source defines \(\delta_k\) as the infimum of distances between its two sibling cells, and expressly treats every \(\delta_k\) as positive when inferring that convergence of image points forces their first differing digits to tend to infinity. Disjoint bounded closed sets in a complete metric space need not have positive mutual distance.
~~~~

**Correction or proposal**

~~~~text
For a fixed image point \(x\) on branch \(t\), replace the mutual sibling distance at level \(k\) by \(\eta_k=d(x,A_{(t|k-1)(3-t_k)})\), the distance from \(x\) to the opposite sibling. That sibling is closed and excludes \(x\), so \(\eta_k>0\). If the first disagreement of \(x'\) with \(x\) occurs at \(k\), then \(d(x,x')\ge\eta_k\). For any fixed \(M\), the finite minimum \(\min_{1\le k\le M}\eta_k\) is positive; consequently \(x_n\to x\) forces the first disagreement indices to exceed every \(M\). Conversely, disagreement indices tending to infinity put both points in arbitrarily deep common cells, whose diameters tend to zero. This proves the claimed inverse continuity using exactly the stated closed-cell hypotheses. The specialized earlier ball construction may alternatively impose an explicit positive separation when choosing its radii, but that extra choice is not a hypothesis of the general321–323 construction.
~~~~

**Evidence**

~~~~text
Use the real Hilbert space with orthonormal basis \(e_0,e_1,e_2,\ldots\). Let \(C=\{\sum_{j\ge1}2\varepsilon_j3^{-j}:\varepsilon_j\in\{0,1\}\}\subset[0,1]\), and set \(C_-=\{(-3+c)e_0:c\in C\}\), \(C_+=\{(2+c)e_0:c\in C\}\). Put \(A_1=C_-\cup\{e_n:n\ge1\}\) and \(A_2=C_+\cup\{(1+1/n)e_n:n\ge1\}\). Each added sequence is uniformly separated between distinct indices, so has no norm-convergent sequence of distinct terms and is closed. The Cantor pieces are compact and closed; hence both unions are closed and bounded. The two unions are disjoint, but \(d(e_n,(1+1/n)e_n)=1/n\), so \(\delta_1=d(A_1,A_2)=0\). This pair extends to a full source-admissible binary tree: for every nonempty word \(v\in\{1,2\}^{m}\), let \(C_v=\{\sum_{j=1}^{m}2(v_j-1)3^{-j}+3^{-m}c:c\in C\}\), and set \(A_{1v}=(-3+C_v)e_0\), \(A_{2v}=(2+C_v)e_0\). These descendants are nonempty closed bounded sets, lie in their parents, have disjoint siblings and diameter \(3^{-m}\). Thus every branch diameter tends to zero, while the first lower sibling distance is zero. The dyadic image is \(C_-\cup C_+\); the extra first-level points disappear at the next level. The source does not require each parent to equal the union of its children.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2326-01
