# Embedding theorem · Part I

J. Adamek, V. Koubek, J. Reiterman

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 reported

## ART-38

**Reported** · argument or statement

B,1 Embedding Theorem (p. 372), B,3 Lemma &amp; condition (4) (p. 375); also B,5 Lemma (c),(d) sign typos (p. 378)

*Version*  
Czechoslovak Math. J. 31(3) (1981), 368-389; DOI 10.21136/CMJ.1981.101753; open scan https://dml.cz/handle/10338.dmlcz/101753

**Reading or claim**

~~~~text
For each cyclic zigzag of monomorphisms the lengths of its moving walks need a common bound over all source objects. Separate bounds for each source do not suffice.
~~~~

**Correction or proposal**

~~~~text
Require one bound over the source objects for each fixed zigzag. Passing to the disjoint union of representables uses exactly this uniformity. A finite list of sources already allows taking a maximum.
~~~~

**Evidence**

~~~~text
For a fixed span X←Y→X with legs f₁,f₂, a moving edge consists of distinct arrows rᵢ=f₁pᵢ and rᵢ₊₁=f₂pᵢ from the same source. Take a category with objects X,Y,Aₙ (n≥1) and nonidentity arrows f₁,f₂:Y→X, pᵢ:Aₙ→Y for 0≤i<n and rᵢ:Aₙ→X for 0≤i≤n, with exactly those compositions. All arrows are monic. A zigzag transports by partial bijections between the hom-sets of a fixed source, deleting fixed points after composition. Any transport through Aₘ has domain of size at most one. For the other zigzags the maps and partial inverses are translations of finite intervals of indices. A nonidentity partial translation has bounded walks on any such interval. The fixed span nevertheless gives r₀,…,rₙ from each Aₙ.

If a faithful functor into a quasi-filtered mono-category existed, the image of this span would have a finite quasi-filter. In the cycle convention of §A.2 this gives q arrows αᵢ:X→Z with αᵢ f_{aᵢ}=αᵢ₊₁ f_{bᵢ} cyclically, aᵢ,bᵢ∈{1,2}, and Σ(aᵢ−bᵢ)=1, writing the same letters for images. Take n>2q+2 and start at j=q+1. A link applied to p_{j−(aᵢ−1)} gives αᵢ rⱼ=αᵢ₊₁ r_{j+bᵢ−aᵢ}. Update j by bᵢ−aᵢ each time. All indices remain in range. A full circuit gives α₀r_{q+1}=α₀r_q. Monicity and faithfulness contradict the distinct arrows.
~~~~

[Source](../../SOURCES.md#src-541305553f18f6) · ERR-38 · [Original passage or record](https://doi.org/10.21136/CMJ.1981.101753)

[Source of the argument](../../SOURCES.md#src-c860a29ebf34b3) · lines 77–235
