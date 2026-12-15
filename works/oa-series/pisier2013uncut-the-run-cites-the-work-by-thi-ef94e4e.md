# Pisier2013UNCUT (the run cites the work by this key; the record gives no title)

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## OA7-C7-2160-01

**Documented** · wrong pair domain and missing fixed-difference index in a counting definition

Remark 9.3, printed p.31 (PDF33), the unnumbered displayed definition of the Z(2) property. The supplied 2011 arXiv TeX has the same expression in the unlabelled remark at lines1534–1541.

*Version*  
Pisier, G. (2013, August 21). Grothendieck’s theorem, past and present. Expanded UNCUT author edition.

**Reading or claim**

~~~~text
The display is \(\sup_{n\in\mathbb Z}\operatorname{card}\{(k,m)\in\mathbb Z^2:k\ne m,\ k-m\in\Lambda\}\le C\). The supremum variable does not occur inside its set, and the two elements are not required to belong to the frequency set.
~~~~

**Correction or proposal**

~~~~text
Use \(\sup_{n\in\mathbb Z}\operatorname{card}\{(k,m)\in\Lambda^2:k\ne m,\ k-m=n\}<\infty\). Equivalently, take the supremum over nonzero differences and omit the distinctness condition. This agrees with the discrete-group definition in Chuah, Liu, and Mei (2025), Remark 2.3.2 of arXiv:2503.03187v1, specialized to the additive group \(\mathbb Z\). This correction concerns the adjacent definition only; neither the fourth-moment calculation nor the clipping proof preceding Remark 9.3 uses the faulty counting formula.
~~~~

**Evidence**

~~~~text
Take \(\Lambda=\{1\}\). Every pair \((m+1,m)\), \(m\in\mathbb Z\), belongs to the printed set, so its cardinality is infinite. The usual fixed-difference count for this singleton is zero, because it contains no pair of distinct elements. More generally, any nonzero member of \(\Lambda\) creates infinitely many printed pairs. The actual p.31 image and the supplied 2011 TeX agree on both misplaced conditions.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2160-01
