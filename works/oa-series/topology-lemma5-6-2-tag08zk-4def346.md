# Topology, Lemma5.6.2, Tag08ZK

The Stacks Project Authors

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## OA7-C7-2308-01

**Documented** · transposed domain and codomain in a complement-preimage proof line

Final sentence of the proof of Tag08ZK, Lemma5.6.2 online; Lemma6.2 on printed chapterPDFp6. Compare the preceding induced-topology lemma with the opposite map direction.

*Version*  
The Stacks Project Authors. (2026). Topology, Lemma5.6.2, Tag08ZK. Official live HTML and official topology chapterPDF, retrieved14December2026. https://stacks.math.columbia.edu/tag/08ZK · 2026 · The Stacks Project; accessed14December2026

**Reading or claim**

~~~~text
For the stated map \(f:X\to Y\), the final proof line uses \(f^{-1}(X\setminus E)=Y\setminus f^{-1}(E)\) with \(E\subseteq X\).
~~~~

**Correction or proposal**

~~~~text
For \(E\subseteq Y\), use \(f^{-1}(Y\setminus E)=X\setminus f^{-1}(E)\). Indeed, for \(x\in X\), membership on the left means \(f(x)\notin E\), exactly membership on the right. Then \(E\) is closed in the quotient topology iff \(Y\setminus E\) is open iff \(f^{-1}(Y\setminus E)\) is open in \(X\) iff \(f^{-1}(E)\) is closed in \(X\). This proves the claimed equivalence of(2)and(3). The quotient-topology theorem itself is unchanged.
~~~~

**Evidence**

~~~~text
The inverse image of a subset of the codomain must be a subset of the domain. The printed line instead uses a subset of \(X\) and a complement in \(Y\). For a concrete diagnosis take disjoint singleton sets \(X=\{0\}\), \(Y=\{1\}\), the bijection \(f(0)=1\), and \(E=\varnothing\). If inverse images are extended to arbitrary ambient sets, the printed left side is \(f^{-1}(X)=\varnothing\) and the right side is \(Y=\{1\}\), so the equality is false. With the strictly typed operation \(f^{-1}:\mathcal P(Y)\to\mathcal P(X)\), the printed argument is not even in its declared domain. Both official HTML and actual completePDFpage6 were personally read and the actual image viewed.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2308-01
