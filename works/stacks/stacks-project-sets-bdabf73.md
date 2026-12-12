# Stacks Project · sets

The Stacks Project Authors

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 editorial · 5 proposed

## MC-STK-ERR-0029

**Proposed** · source correction

sets.tex · MC-STK-ERR-0029

*Version*  
Pinned source SHA-256 9bcc55e7f11cf36b0665ae549d5ba76be6a0edd00f7fca36a567e367099603f9

**Reading or claim**

~~~~text
bare S_tau
~~~~

**Correction or proposal**

~~~~text
calligraphic S_tau
~~~~

[Source](../../SOURCES.md#src-65f1ce7cd5c39d) · MC-STK-ERR-0029 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r3/source-map.jsonl#L1)

[Stacks Project source](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/sets.tex) · No byte offsets available for comparison.

## MC-STK-ERR-0030

**Proposed** · source correction

sets.tex · MC-STK-ERR-0030

*Version*  
Pinned source SHA-256 9bcc55e7f11cf36b0665ae549d5ba76be6a0edd00f7fca36a567e367099603f9

**Reading or claim**

~~~~text
recursive clause (3) takes Cov_{kappa,alpha}; application uses free f(beta + 1)
~~~~

**Correction or proposal**

~~~~text
recursive clause (3) takes Cov_{kappa,f(alpha)}; application uses f(beta(U) + 1)
~~~~

[Source](../../SOURCES.md#src-65f1ce7cd5c39d) · MC-STK-ERR-0030 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r3/source-map.jsonl#L2)

[Stacks Project source](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/sets.tex) · No byte offsets available for comparison.

## MC-STK-ERR-0031

**Proposed** · source correction

sets.tex · MC-STK-ERR-0031

*Version*  
Pinned source SHA-256 9bcc55e7f11cf36b0665ae549d5ba76be6a0edd00f7fca36a567e367099603f9

**Reading or claim**

~~~~text
two Cov_{kappa,f(alpha)} inputs, beta < beta_1, and no common-stage bound for outer U
~~~~

**Correction or proposal**

~~~~text
two Cov_{kappa,alpha} inputs, beta < beta_2, and beta increased to bound outer U at Cov_{kappa,f(beta)}
~~~~

[Source](../../SOURCES.md#src-65f1ce7cd5c39d) · MC-STK-ERR-0031 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r3/source-map.jsonl#L3)

[Stacks Project source](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/sets.tex) · No byte offsets available for comparison.

## MC-STK-ERR-0032

**Proposed** · source correction

sets.tex · MC-STK-ERR-0032

*Version*  
Pinned source SHA-256 9bcc55e7f11cf36b0665ae549d5ba76be6a0edd00f7fca36a567e367099603f9

**Reading or claim**

~~~~text
W_{i,a}
~~~~

**Correction or proposal**

~~~~text
W_{a,i}
~~~~

[Source](../../SOURCES.md#src-65f1ce7cd5c39d) · MC-STK-ERR-0032 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r3/source-map.jsonl#L4)

[Stacks Project source](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/sets.tex) · No byte offsets available for comparison.

## MC-STK-ERR-1576

**Proposed** · mathematical source correction

sets.tex · 1049

*Version*  
Pinned source SHA-256 9bcc55e7f11cf36b0665ae549d5ba76be6a0edd00f7fca36a567e367099603f9

**Reading or claim**

~~~~text
$\text{Cov}_0 \subset V_{\beta_0}$,
~~~~

**Correction or proposal**

~~~~text
$\text{Cov}_0 \subset V_{\beta_1}$,
~~~~

**Evidence**

~~~~text
beta_0 is already determined at 989–993 by representative covers of each support; it was not chosen to bound the ranks of all prescribed members of Cov_0. Choosing beta_1 at 1047 cannot change the already-fixed beta_0 in the printed condition. Since Cov_0 is a set, one can choose beta_1 large enough to bound both it and the arrow set, and also beta_1 >= beta_0. This is exactly what 1051–1053 use to propagate the conditions to f(beta_1) and later stages, yielding the first property of the lemma.
~~~~

[Source](../../SOURCES.md#src-85f764b0e202da) · MC-STK-ERR-1576 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r51/source-map.jsonl#L1)

[Stacks Project source](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/sets.tex#L1049) · The passage has the earlier wording.

## MC-STK-ERR-1577

**Editorial** · copyedit

sets.tex · 203

*Version*  
Pinned source SHA-256 9bcc55e7f11cf36b0665ae549d5ba76be6a0edd00f7fca36a567e367099603f9

**Reading or claim**

~~~~text
pick a $\alpha_s < \beta$
~~~~

**Correction or proposal**

~~~~text
pick an $\alpha_s < \beta$
~~~~

**Evidence**

~~~~text
The indefinite article precedes alpha, which begins with a vowel sound. Changing a to an leaves every quantifier, symbol and inference unchanged.
~~~~

[Source](../../SOURCES.md#src-85f764b0e202da) · MC-STK-ERR-1577 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r51/source-map.jsonl#L2)

[Stacks Project source](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/sets.tex#L203) · The passage has the earlier wording.
