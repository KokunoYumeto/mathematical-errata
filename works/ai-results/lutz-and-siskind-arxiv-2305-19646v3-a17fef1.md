# Lutz and Siskind, arXiv:2305.19646v3

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## AIR-f241-target

**Documented** · Relation type and codomain

Opening of §4.4 and Definition 4.16 p. 28, main.tex lines 1291 and 1304–1307

*Version*  
Lutz and Siskind, arXiv:2305.19646v3

**Reading or claim**

~~~~text
The opening uses the term equivalence relation for reducibility, and the target relation of a reduction is subscripted \(X\).
~~~~

**Correction or proposal**

~~~~text
Use quasi-order and compare images by \(\le_Y\). The extra-point obstruction in Theorem 4.18 p. 29 is unaffected, using a prefixed nonzero representative to make the restricted comparison total.
~~~~

**Evidence**

~~~~text
The computable degree is below a noncomputable one with no reverse reduction. For disjoint underlying spaces the displayed right side tests the images in the wrong space.
~~~~

**Attribution**  
Check recorded: Compared both formulas to Definition 4.15 and Theorem 4.18 on the source pages. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f241:target

## AIR-f241-freeze

**Documented** · Endpoints and runtime bound

Theorem 4.3 proof, pp. 21–22, main.tex lines 986–994 and 1047–1060

*Version*  
Lutz and Siskind, arXiv:2305.19646v3

**Reading or claim**

~~~~text
The test changes from inputs below \(l_0\) to \(m\le l_0\). The second agreement refers to \(n\). The first disagreement positions are used as prefix lengths.
~~~~

**Correction or proposal**

~~~~text
Test \(m<l_0\), commit each disagreement using length \(l_i+1\), require the second agreement to last at least through the time requirement, and always extend previous prefixes. This keeps the finite search correct in both alternating stages.
~~~~

**Evidence**

~~~~text
If two paths first disagree at \(l_i\), both still extend their common prefix of length \(l_i\). Even a path with a single one there can later be replaced by all zeros. Testing \(l_0\) can require time beyond the chosen budget.
~~~~

**Attribution**  
Check recorded: Compared the decoder and coder in the TeX and PDF. Checked disagreement on an explicit pair of binary paths. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f241:freeze
