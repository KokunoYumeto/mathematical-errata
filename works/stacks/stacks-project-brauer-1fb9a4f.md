# Stacks Project · brauer

The Stacks Project Authors

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

12 proposed

## MC-STK-ERR-0016

**Proposed** · source correction

brauer.tex · MC-STK-ERR-0016

*Version*  
Pinned source SHA-256 b2504820d769ebe4e9e33b8add78753fb30aca6e8a7f75c8d54dda885edcd682

**Reading or claim**

~~~~text
spitting field
~~~~

**Correction or proposal**

~~~~text
splitting field
~~~~

[Source](../../SOURCES.md#src-edf1151985bd1e) · MC-STK-ERR-0016 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r2/source-map.jsonl#L1)

[Stacks Project source](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/brauer.tex) · No byte offsets available for comparison.

## MC-STK-ERR-0017

**Proposed** · source correction

brauer.tex · MC-STK-ERR-0017

*Version*  
Pinned source SHA-256 b2504820d769ebe4e9e33b8add78753fb30aca6e8a7f75c8d54dda885edcd682

**Reading or claim**

~~~~text
assume no element of K is separable over k
~~~~

**Correction or proposal**

~~~~text
assume no element of K outside k is separable over k
~~~~

[Source](../../SOURCES.md#src-edf1151985bd1e) · MC-STK-ERR-0017 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r2/source-map.jsonl#L2)

[Stacks Project source](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/brauer.tex) · No byte offsets available for comparison.

## MC-STK-ERR-0745

**Proposed** · matrix corner coefficient sets misidentified

brauer.tex:274-276; lemma-matrix-algebras

*Version*  
Pinned source SHA-256 b2504820d769ebe4e9e33b8add78753fb30aca6e8a7f75c8d54dda885edcd682

**Reading or claim**

~~~~text
Part (1) proves itself. If $J \subset R_n$ is a two-sided ideal, then
$J = \bigoplus e_{ii}Je_{jj}$ and all of the summands $e_{ii}Je_{jj}$ are
equal to each other and are a two-sided ideal $I$ of $R$. This proves (2).
~~~~

**Correction or proposal**

~~~~text
Part (1) proves itself. If $J \subset R_n$ is a two-sided ideal, then
$J = \bigoplus e_{ii}Je_{jj}$, and the sets of $(i,j)$-entries occurring
in $e_{ii}Je_{jj}$ are all equal to a two-sided ideal $I$ of $R$.
This proves (2).
~~~~

**Evidence**

~~~~text
Independent canon replay: confirmed_typed_matrix_corner_error. Identify the common two-sided ideal through the (i,j)-entry coefficient sets; distinct matrix corners are not equal subsets of the matrix ring and are not themselves ideals of R.
~~~~

[Source](../../SOURCES.md#src-35dc1e62898ec5) · MC-STK-ERR-0745 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r15/source-map.jsonl#L1)

[Stacks Project source](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/brauer.tex#L274) · The passage has the earlier wording.

## MC-STK-ERR-0746

**Proposed** · zero algebra inadvertently simple

brauer.tex:63-64; definition-simple

*Version*  
Pinned source SHA-256 b2504820d769ebe4e9e33b8add78753fb30aca6e8a7f75c8d54dda885edcd682

**Reading or claim**

~~~~text
We say $A$ is {\it simple} if the only two-sided ideals of $A$ are
$0$ and $A$.
~~~~

**Correction or proposal**

~~~~text
We say $A$ is {\it simple} if it is nonzero and the only two-sided
ideals of $A$ are $0$ and $A$.
~~~~

**Evidence**

~~~~text
Independent canon replay: confirmed_definition_domain_error. Require a simple algebra to be nonzero, as the following existence lemma and Wedderburn theorem do; otherwise the zero algebra satisfies the stated ideal condition.
~~~~

[Source](../../SOURCES.md#src-35dc1e62898ec5) · MC-STK-ERR-0746 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r15/source-map.jsonl#L2)

[Stacks Project source](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/brauer.tex#L63) · The passage has the earlier wording.

## MC-STK-ERR-0747

**Proposed** · zero module counterexample to double centralizer

brauer.tex:295-296; lemma-simple-module-unique

*Version*  
Pinned source SHA-256 b2504820d769ebe4e9e33b8add78753fb30aca6e8a7f75c8d54dda885edcd682

**Reading or claim**

~~~~text
For a finite $A$-module $N$
~~~~

**Correction or proposal**

~~~~text
For a nonzero finite $A$-module $N$
~~~~

**Evidence**

~~~~text
Independent canon replay: confirmed_missing_nonzero_hypothesis. Restrict item (6) to nonzero finite modules; for N=0 its endomorphism algebra is zero and End_B(N) cannot recover nonzero A.
~~~~

[Source](../../SOURCES.md#src-35dc1e62898ec5) · MC-STK-ERR-0747 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r15/source-map.jsonl#L3)

[Stacks Project source](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/brauer.tex#L295) · The passage has the earlier wording.

## MC-STK-ERR-0748

**Proposed** · automorphism scope overbroad

brauer.tex:512-514; lemma-automorphism-inner

*Version*  
Pinned source SHA-256 b2504820d769ebe4e9e33b8add78753fb30aca6e8a7f75c8d54dda885edcd682

**Reading or claim**

~~~~text
Let $A$ be a finite central simple $k$-algebra. Any automorphism of $A$ is
inner. In particular, any automorphism of $\text{Mat}(n \times n, k)$
is inner.
~~~~

**Correction or proposal**

~~~~text
Let $A$ be a finite central simple $k$-algebra. Any $k$-algebra
automorphism of $A$ is inner. In particular, any $k$-algebra automorphism
of $\text{Mat}(n \times n, k)$ is inner.
~~~~

**Evidence**

~~~~text
Independent canon replay: confirmed_automorphism_scope_error. State the Skolem-Noether consequence for k-algebra automorphisms; an ordinary field automorphism of A=k need not be inner.
~~~~

[Source](../../SOURCES.md#src-35dc1e62898ec5) · MC-STK-ERR-0748 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r15/source-map.jsonl#L4)

[Stacks Project source](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/brauer.tex#L512) · The passage has the earlier wording.

## MC-STK-ERR-0749

**Proposed** · literal equality in place of multiplication isomorphism

brauer.tex:570-579; lemma-when-tensor-is-equal

*Version*  
Pinned source SHA-256 b2504820d769ebe4e9e33b8add78753fb30aca6e8a7f75c8d54dda885edcd682

**Reading or claim**

~~~~text
then $A = B \otimes_k C$ where $C$ is the (central simple)
~~~~

**Correction or proposal**

~~~~text
then the multiplication map $B \otimes_k C \to A$ is an isomorphism,
where $C$ is the (central simple)
~~~~

**Evidence**

~~~~text
Independent canon replay: confirmed_equality_type_error. State the natural multiplication map and its isomorphism, matching the proof; the tensor product is not literally the same set as A.
~~~~

[Source](../../SOURCES.md#src-35dc1e62898ec5) · MC-STK-ERR-0749 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r15/source-map.jsonl#L5)

[Stacks Project source](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/brauer.tex#L570) · The passage has the earlier wording.

## MC-STK-ERR-0750

**Proposed** · ungrammatical causal construction

brauer.tex:561; theorem-centralizer proof

*Version*  
Pinned source SHA-256 b2504820d769ebe4e9e33b8add78753fb30aca6e8a7f75c8d54dda885edcd682

**Reading or claim**

~~~~text
Part (3) follows because of (2) applied to $C \subset A$ shows
~~~~

**Correction or proposal**

~~~~text
Part (3) follows because (2) applied to $C \subset A$ shows
~~~~

**Evidence**

~~~~text
Independent canon replay: confirmed_grammar_error. Remove the extraneous preposition so that the clause has the subject '(2) applied to C subset A'.
~~~~

[Source](../../SOURCES.md#src-35dc1e62898ec5) · MC-STK-ERR-0750 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r15/source-map.jsonl#L6)

[Stacks Project source](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/brauer.tex#L561) · The passage has the earlier wording.

## MC-STK-ERR-0751

**Proposed** · spurious comma after then

brauer.tex:728; proposition-separable-splitting-field proof

*Version*  
Pinned source SHA-256 b2504820d769ebe4e9e33b8add78753fb30aca6e8a7f75c8d54dda885edcd682

**Reading or claim**

~~~~text
If the
ground field $k$ is finite then, the result is clear as well
~~~~

**Correction or proposal**

~~~~text
If the
ground field $k$ is finite, then the result is clear as well
~~~~

**Evidence**

~~~~text
Independent canon replay: confirmed_punctuation_error. Remove the comma between 'then' and the main clause.
~~~~

[Source](../../SOURCES.md#src-35dc1e62898ec5) · MC-STK-ERR-0751 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r15/source-map.jsonl#L7)

[Stacks Project source](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/brauer.tex#L727) · The passage has the earlier wording.

## MC-STK-ERR-0752

**Proposed** · missing indefinite article

brauer.tex:771; lemma-finite-central-simple-algebra

*Version*  
Pinned source SHA-256 b2504820d769ebe4e9e33b8add78753fb30aca6e8a7f75c8d54dda885edcd682

**Reading or claim**

~~~~text
$A$ is finite central simple $k$-algebra,
~~~~

**Correction or proposal**

~~~~text
$A$ is a finite central simple $k$-algebra,
~~~~

**Evidence**

~~~~text
Independent canon replay: confirmed_grammar_error. Add the article before the singular predicate noun phrase.
~~~~

[Source](../../SOURCES.md#src-35dc1e62898ec5) · MC-STK-ERR-0752 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r15/source-map.jsonl#L8)

[Stacks Project source](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/brauer.tex#L771) · The passage has the earlier wording.

## MC-STK-ERR-2469

**Proposed** · mathematical source correction

brauer.tex · 123, 132, 133

*Version*  
Pinned source SHA-256 b2504820d769ebe4e9e33b8add78753fb30aca6e8a7f75c8d54dda885edcd682

**Reading or claim**

~~~~text
\item $A$ has a simple module,
[…]
Of course (1) follows from (2) since $A$ is a nonzero $A$-module.
[…]
For (2), any submodule of minimal (finite) dimension
~~~~

**Correction or proposal**

~~~~text
\item if $A \not = 0$, then $A$ has a simple module,
[…]
When $A \not = 0$, assertion (1) follows from (2) applied to the $A$-module $A$.
[…]
For (2), any nonzero submodule of minimal (finite) dimension
~~~~

**Evidence**

~~~~text
Restrict assertion (1) to nonzero A and select a nonzero minimal-dimensional submodule in the proof. Preserve the full generality of (2)-(4).
~~~~

**Scope**

~~~~text
Single proposal with 3 linked edits. Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r59/REVIEW.md · MC-STK-ERR-2469
~~~~

[Source](../../SOURCES.md#src-2efaa178885162) · MC-STK-ERR-2469 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r59/source-map.jsonl#L4)

[Stacks Project source](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/brauer.tex#L123) · The passage has the earlier wording.

## MC-STK-ERR-2470

**Proposed** · mathematical source correction

brauer.tex · 158, 290, 311, 411, 413, 546

*Version*  
Pinned source SHA-256 b2504820d769ebe4e9e33b8add78753fb30aca6e8a7f75c8d54dda885edcd682

**Reading or claim**

~~~~text
$A \cong \text{Mat}(n \times n, K^{op})$.
[…]
$\text{End}_A(M) = K^{op}$.
[…]
we see that $L = K^{op}$. The statement about the center of $L = K^{op}$
[…]
we have $\text{End}_A(M) = K^{op}$, see
[…]
Hence $A \cong B$ implies $K^{op} \cong (K')^{op}$ and we win.
[…]
$C = \text{End}_{B \otimes_k L^{op}}(M)$.
~~~~

**Correction or proposal**

~~~~text
$A \cong \text{Mat}(n \times n, K)$.
[…]
$\text{End}_A(M) = K$.
[…]
we see that $L = K$. The statement about the center of $L = K$
[…]
we have $\text{End}_A(M) = K$, see
[…]
Hence $A \cong B$ implies $K \cong K'$ and we win.
[…]
right multiplication identifies $C^{op}$ with
$\text{End}_{B \otimes_k L^{op}}(M)$.
~~~~

**Evidence**

~~~~text
Use K in the right-simple-module composition rings, retain Mat(n,K) for the explicitly right-acting bicommutant, and identify C opposite with the left-acting H-endomorphism ring. Preserve the correct K opposite in the centralizer matrix presentation at 553.
~~~~

**Scope**

~~~~text
Single proposal with 6 linked edits. Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r59/REVIEW.md · MC-STK-ERR-2470
~~~~

[Source](../../SOURCES.md#src-2efaa178885162) · MC-STK-ERR-2470 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r59/source-map.jsonl#L5)

[Stacks Project source](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/brauer.tex#L158) · The location needs a fresh comparison.
