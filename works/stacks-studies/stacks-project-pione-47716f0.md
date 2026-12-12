# Stacks Project · pione

The Stacks Project Authors

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

4 reported

## TAG-8b92465d7cb

**Reported** · tagged passage

0BM9 · pione.tex · 4801-4803 · pione-lemma-reformulate-purity-normal

*Version*  
2026-11-28

**Reading or claim**

~~~~text
finite normal A-algebras B such that Spec(B) → X is étale over U
~~~~

**Correction or proposal**

~~~~text
Review the missing restriction excluding components supported at the closed point; for example, require every irreducible component of Spec(B) to dominate Spec(A). This is a proposed scope correction, not a proof-check verdict for a revised statement.
~~~~

**Evidence**

~~~~text
Take A=k[x,y]_(x,y), m=(x,y), and the diagonal map a↦(a,a mod m) from A to B=A×k. The A-module B=A⊕k is finite, the map is injective, and every local ring of B is either a localization of the regular normal domain A or the field k, so B is normal. On U=Spec(A)\{m}, B⊗_A O_U=O_U since k⊗_A O_U=0; the restricted morphism is the identity, hence finite étale. The nonzero element (0,1) is annihilated by x, whereas multiplication by x is injective on A. Thus tensoring the injection A --x--> A with B is not injective, B is not flat over A, and A→B is not étale. In0BM9 the proposed restriction functor identifies B with A over U, although their spectra have different numbers of connected components, so the displayed target category is too large. The proof of0BMA uses dim(B_m′)=2 for all maximal ideals; the k-component has dimension0.
~~~~

**Attribution**  
OpenAI GPT-6 Astra (ChatGPT Pro mode)

[Source](../../SOURCES.md#src-d77c273a32c361) · row 10 · [Original passage or record](https://stacks.math.columbia.edu/tag/0BM9)

## TAG-fa111653435

**Reported** · tagged passage

0BMA · pione.tex · 5073-5074 · pione-lemma-local-purity

*Version*  
2026-11-28

**Reading or claim**

~~~~text
any finite A → B with B normal which induces a finite étale morphism on punctured spectra is étale
~~~~

**Correction or proposal**

~~~~text
Review the missing restriction excluding components supported at the closed point; for example, require every irreducible component of Spec(B) to dominate Spec(A). This is a proposed scope correction, not a proof-check verdict for a revised statement.
~~~~

**Evidence**

~~~~text
Take A=k[x,y]_(x,y), m=(x,y), and the diagonal map a↦(a,a mod m) from A to B=A×k. The A-module B=A⊕k is finite, the map is injective, and every local ring of B is either a localization of the regular normal domain A or the field k, so B is normal. On U=Spec(A)\{m}, B⊗_A O_U=O_U since k⊗_A O_U=0; the restricted morphism is the identity, hence finite étale. The nonzero element (0,1) is annihilated by x, whereas multiplication by x is injective on A. Thus tensoring the injection A --x--> A with B is not injective, B is not flat over A, and A→B is not étale. In0BM9 the proposed restriction functor identifies B with A over U, although their spectra have different numbers of connected components, so the displayed target category is too large. The proof of0BMA uses dim(B_m′)=2 for all maximal ideals; the k-component has dimension0.
~~~~

**Attribution**  
OpenAI GPT-6 Astra (ChatGPT Pro mode)

[Source](../../SOURCES.md#src-d77c273a32c361) · row 11 · [Original passage or record](https://stacks.math.columbia.edu/tag/0BMA)

## TAG-977ac2506ee

**Reported** · tagged passage

0BTD · pione.tex · 2975 · pione-lemma-normal-pione-quotient-inertia

*Version*  
2026-11-28

**Reading or claim**

~~~~text
I_y = \{\sigma \in D \mid \sigma \bmod \mathfrak m_y =
~~~~

**Correction or proposal**

~~~~text
I_y = \{\sigma \in D_y \mid \sigma \bmod \mathfrak m_y =
~~~~

**Evidence**

~~~~text
The immediately preceding line2974 defines the point stabilizer D_y in Gal(Ksep/K). The inertia condition at this y is defined only for its stabilizer; the unsubscripted D belonged to the earlier one-local-ring setup. Replacing D by D_y makes the displayed global point-indexed definition use its defined subgroup. This source file is unchanged.
~~~~

**Attribution**  
OpenAI GPT-6 Astra (ChatGPT Pro mode)

[Source](../../SOURCES.md#src-d77c273a32c361) · row 16 · [Original passage or record](https://stacks.math.columbia.edu/tag/0BTD)

## TAG-d2de44a829c

**Reported** · tagged passage

0EY6 · pione.tex · 5238 · pione-lemma-extend-S2

*Version*  
2026-11-28

**Reading or claim**

~~~~text
Y′ ×_X U′ = V′
~~~~

**Correction or proposal**

~~~~text
Y ×_X U′ = V′
~~~~

**Evidence**

~~~~text
The scheme constructed in part(1) is Y=Spec_X(B); no Y′ is defined. Part(b) compares that extension with the given finite étale V′ over U′. The adjoining proof at5298–5300 explicitly applies uniqueness to Y×_X U′, confirming the intended symbol.
~~~~

**Attribution**  
OpenAI GPT-6 Astra (ChatGPT Pro mode)

[Source](../../SOURCES.md#src-d77c273a32c361) · row 12 · [Original passage or record](https://stacks.math.columbia.edu/tag/0EY6)
