# The Stacks Project, de Rham Cohomology

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented

## TT-C7-SF-STACKS-LOG-DIMENSION

**Documented** · reversed dimension inequality

Proof of Lemma50.15.7, first sentence introducing the smooth local coordinate diagram

*Version*  
Official live HTML, Tag0FMU, inspected14December2026

**Reading or claim**

~~~~text
The affine-coordinate dimension is introduced as an integer \(0\ge m\), with the diagram \(\mathbb A_T^m\subset\mathbb A_T^{m+1}\).
~~~~

**Correction or proposal**

~~~~text
Read \(m\ge0\). The rest of the coordinate calculation and its free summands then have their intended dimensions.
~~~~

**Evidence**

~~~~text
For the smooth pair \(\mathbb A_k^1\subset\mathbb A_k^2\), the displayed local normal form requires \(m=1\). A negative-dimensional affine space is not the intended object.
~~~~

**Scope**  
What still holds: The smooth-pair logarithmic de Rham existence lemma is unchanged.

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-809024026f5d50) · C7-SF-STACKS-LOG-DIMENSION

## TT-C7-SF-STACKS-GYSIN-CUP-DEGREE

**Documented** · cohomological degree typo before passage to supports

Proof of Lemma50.23.5, display assigning the ordinary sheaf cup product its cohomology group

*Version*  
Official live HTML, Tag0G82, inspected14December2026

**Reading or claim**

~~~~text
The cup product of \(i^{-1}\alpha\in H^q\) and \(\gamma^0(1)\in H^0\) is placed in \(H^{q+c}\) of the tensor product of the displayed sheaves.
~~~~

**Correction or proposal**

~~~~text
Replace \(H^{q+c}\) by \(H^q\) at that displayed sheaf-cup-product line. The later support-to-global passage in Remark50.23.7 gives degree \(q+c\).
~~~~

**Evidence**

~~~~text
Ordinary sheaf cup degrees add to \(q\). For \(X=\mathbb A^1_k\), \(Z=\{0\}\), \(p=q=0,c=1\), the section \([dt/t]\) is nonzero in \(H^0(Z,\mathcal H_Z^1\Omega_X^1)\), while positive sheaf cohomology of the one-point space is zero.
~~~~

**Scope**  
What still holds: The statement of Lemma50.23.5 already has the correct degree; its local Gysin, projection formula and later global construction remain unchanged.

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-809024026f5d50) · C7-SF-STACKS-GYSIN-CUP-DEGREE

## TT-C7-SF-STACKS-DUALITY-SHIFT

**Documented** · dimension-symbol typo in a complex shift

Proof of Proposition50.24.5, sentence after the two induction triangles

*Version*  
Official live HTML, Tag0G8F, inspected14December2026

**Reading or claim**

~~~~text
The second connecting-map source is written \(\Omega^{n-p-1}[-d+p+1]\), although the relative dimension throughout the proposition is \(n\).
~~~~

**Correction or proposal**

~~~~text
Replace \(d\) by \(n\) in this one shift. The adjacent displayed triangles already use that value.
~~~~

**Evidence**

~~~~text
The immediately preceding triangle has source \(\Omega^{n-p-1}[-n+p+1]\). The symbol \(d\) is not introduced as a dimension in the proposition, and the differential connects form degrees \(n-p-1\) and \(n-p\).
~~~~

**Scope**  
What still holds: The relative de Rham duality statement and its induction are unchanged.

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-809024026f5d50) · C7-SF-STACKS-DUALITY-SHIFT
