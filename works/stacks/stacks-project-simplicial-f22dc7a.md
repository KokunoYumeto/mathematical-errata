# Stacks Project · simplicial

The Stacks Project Authors

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

11 proposed

## MC-STK-ERR-0904

**Proposed** · wrong simplicial map source target

simplicial.tex:277

*Version*  
Pinned source SHA-256 187b4cd4f20696bf35eed843528462780ca04abbbc597ae1045f8404372fdc56

**Reading or claim**

~~~~text
U_3 \to U_2
~~~~

**Correction or proposal**

~~~~text
U_2 \to U_1
~~~~

**Evidence**

~~~~text
Independent canon replay: confirmed_wrong_simplicial_map_source_target. The displayed d_j^2 maps are face maps U_2 to U_1 by the definition at lines 324-325 and the adjacent diagram; U_3 to U_2 is ill-typed.
~~~~

[Source](../../SOURCES.md#src-f730cffe36d96a) · MC-STK-ERR-0904 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r21/source-map.jsonl#L1)

[Stacks Project source](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/simplicial.tex#L277) · The passage has the earlier wording.

## MC-STK-ERR-0905

**Proposed** · undefined category symbol

simplicial.tex:510

*Version*  
Pinned source SHA-256 187b4cd4f20696bf35eed843528462780ca04abbbc597ae1045f8404372fdc56

**Reading or claim**

~~~~text
$C$
~~~~

**Correction or proposal**

~~~~text
$\mathcal{C}$
~~~~

**Evidence**

~~~~text
Independent canon replay: confirmed_undefined_category_symbol. The standing category is mathcal C throughout the example; plain C is undefined.
~~~~

[Source](../../SOURCES.md#src-f730cffe36d96a) · MC-STK-ERR-0905 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r21/source-map.jsonl#L2)

[Stacks Project source](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/simplicial.tex#L510) · The passage has the earlier wording.

## MC-STK-ERR-0906

**Proposed** · missing preposition

simplicial.tex:527

*Version*  
Pinned source SHA-256 187b4cd4f20696bf35eed843528462780ca04abbbc597ae1045f8404372fdc56

**Reading or claim**

~~~~text
we denote $C[n]$ the cosimplicial set
~~~~

**Correction or proposal**

~~~~text
we denote by $C[n]$ the cosimplicial set
~~~~

**Evidence**

~~~~text
Independent canon replay: confirmed_missing_preposition. The English construction is denote by C[n] the cosimplicial set.
~~~~

[Source](../../SOURCES.md#src-f730cffe36d96a) · MC-STK-ERR-0906 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r21/source-map.jsonl#L3)

[Stacks Project source](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/simplicial.tex#L527) · The passage has the earlier wording.

## MC-STK-ERR-0907

**Proposed** · ill typed identity object

simplicial.tex:545

*Version*  
Pinned source SHA-256 187b4cd4f20696bf35eed843528462780ca04abbbc597ae1045f8404372fdc56

**Reading or claim**

~~~~text
\text{id}_{U_n}
~~~~

**Correction or proposal**

~~~~text
\text{id}_{U_{n - 1}}
~~~~

**Evidence**

~~~~text
Independent canon replay: confirmed_ill_typed_identity_object. The composite sigma_i^{n-1} after delta_i^n is an endomorphism of U_{n-1}; its identity cannot be the identity of U_n.
~~~~

[Source](../../SOURCES.md#src-f730cffe36d96a) · MC-STK-ERR-0907 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r21/source-map.jsonl#L4)

[Stacks Project source](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/simplicial.tex#L545) · The passage has the earlier wording.

## MC-STK-ERR-0908

**Proposed** · wrong index and missing terminal case

simplicial.tex:546

*Version*  
Pinned source SHA-256 187b4cd4f20696bf35eed843528462780ca04abbbc597ae1045f8404372fdc56

**Reading or claim**

~~~~text
for $j < n$.
~~~~

**Correction or proposal**

~~~~text
for $i < n$; for $i = n$ use $\sigma_{n - 1}^{n - 1} \circ \delta^n_n = \text{id}_{U_{n - 1}}$.
~~~~

**Evidence**

~~~~text
Independent canon replay: confirmed_wrong_index_and_missing_terminal_case. The displayed morphism is indexed by i, not j. For i<n the printed retraction applies; the terminal case i=n uses sigma_{n-1}^{n-1} after delta_n^n.
~~~~

[Source](../../SOURCES.md#src-f730cffe36d96a) · MC-STK-ERR-0908 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r21/source-map.jsonl#L5)

[Stacks Project source](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/simplicial.tex#L546) · The passage has the earlier wording.

## MC-STK-ERR-0909

**Proposed** · missing preposition

simplicial.tex:1338

*Version*  
Pinned source SHA-256 187b4cd4f20696bf35eed843528462780ca04abbbc597ae1045f8404372fdc56

**Reading or claim**

~~~~text
simplicial objects $\mathcal{C}$
~~~~

**Correction or proposal**

~~~~text
simplicial objects of $\mathcal{C}$
~~~~

**Evidence**

~~~~text
Independent canon replay: confirmed_missing_preposition. The noun phrase requires of before the category.
~~~~

[Source](../../SOURCES.md#src-f730cffe36d96a) · MC-STK-ERR-0909 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r21/source-map.jsonl#L6)

[Stacks Project source](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/simplicial.tex#L1338) · The passage has the earlier wording.

## MC-STK-ERR-0910

**Proposed** · wrong cosimplicial map source target

simplicial.tex:477

*Version*  
Pinned source SHA-256 187b4cd4f20696bf35eed843528462780ca04abbbc597ae1045f8404372fdc56

**Reading or claim**

~~~~text
U_2 \to U_3
~~~~

**Correction or proposal**

~~~~text
U_1 \to U_2
~~~~

**Evidence**

~~~~text
Independent canon replay: confirmed_wrong_cosimplicial_map_source_target. The displayed delta_j^2 maps are coface maps U_1 to U_2 by line 428 and the adjacent diagram; U_2 to U_3 is ill-typed.
~~~~

[Source](../../SOURCES.md#src-f730cffe36d96a) · MC-STK-ERR-0910 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r21/source-map.jsonl#L7)

[Stacks Project source](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/simplicial.tex#L477) · The passage has the earlier wording.

## MC-STK-ERR-0911

**Proposed** · unmatched closing parenthesis

simplicial.tex:1726

*Version*  
Pinned source SHA-256 187b4cd4f20696bf35eed843528462780ca04abbbc597ae1045f8404372fdc56

**Reading or claim**

~~~~text
\Mor(X \times \Delta[n] \times (V \amalg_U W), T))
~~~~

**Correction or proposal**

~~~~text
\Mor(X \times \Delta[n] \times (V \amalg_U W), T)
~~~~

**Evidence**

~~~~text
Independent canon replay: confirmed_unmatched_closing_parenthesis. The final Mor term in the aligned equality has one unmatched extra closing parenthesis.
~~~~

[Source](../../SOURCES.md#src-f730cffe36d96a) · MC-STK-ERR-0911 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r21/source-map.jsonl#L8)

[Stacks Project source](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/simplicial.tex#L1726) · The passage has the earlier wording.

## MC-STK-ERR-0912

**Proposed** · wrong pullback operator for pushout

simplicial.tex:1731

*Version*  
Pinned source SHA-256 187b4cd4f20696bf35eed843528462780ca04abbbc597ae1045f8404372fdc56

**Reading or claim**

~~~~text
\times_{X \times \Delta[n] \times U}
~~~~

**Correction or proposal**

~~~~text
\amalg_{X \times \Delta[n] \times U}
~~~~

**Evidence**

~~~~text
Independent canon replay: confirmed_wrong_pullback_operator_for_pushout. Both maps leave the common U term for the V and W terms, and the next line identifies the construction with V amalg_U W; the operator must be a pushout amalgamation, not a fibre product.
~~~~

[Source](../../SOURCES.md#src-f730cffe36d96a) · MC-STK-ERR-0912 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r21/source-map.jsonl#L9)

[Stacks Project source](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/simplicial.tex#L1731) · The passage has the earlier wording.

## MC-STK-ERR-0913

**Proposed** · wrong indefinite article

simplicial.tex:2301

*Version*  
Pinned source SHA-256 187b4cd4f20696bf35eed843528462780ca04abbbc597ae1045f8404372fdc56

**Reading or claim**

~~~~text
has an final object
~~~~

**Correction or proposal**

~~~~text
has a final object
~~~~

**Evidence**

~~~~text
Independent canon replay: confirmed_wrong_indefinite_article. Final begins with a consonant sound, so the required article is a.
~~~~

[Source](../../SOURCES.md#src-f730cffe36d96a) · MC-STK-ERR-0913 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r21/source-map.jsonl#L10)

[Stacks Project source](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/simplicial.tex#L2301) · The passage has the earlier wording.

## MC-STK-ERR-0914

**Proposed** · undefined simplicial set symbol

simplicial.tex:2762

*Version*  
Pinned source SHA-256 187b4cd4f20696bf35eed843528462780ca04abbbc597ae1045f8404372fdc56

**Reading or claim**

~~~~text
$i = 1$ and $u \in X_1$
~~~~

**Correction or proposal**

~~~~text
$i = 1$ and $u \in U_1$
~~~~

**Evidence**

~~~~text
Independent canon replay: confirmed_undefined_simplicial_set_symbol. The proof fixes the simplicial set U and quantifies u in U_i; X is undefined in the lemma, so the degree-one edge lies in U_1.
~~~~

[Source](../../SOURCES.md#src-f730cffe36d96a) · MC-STK-ERR-0914 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r21/source-map.jsonl#L11)

[Stacks Project source](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/simplicial.tex#L2762) · The passage has the earlier wording.
