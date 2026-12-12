# Stacks Project · equiv

The Stacks Project Authors

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 proposed

## MC-STK-ERR-2568

**Proposed** · mathematical source correction

equiv.tex:1836

*Version*  
Pinned source SHA-256 b087ae5e9f7197a3cbb023d0f48867221cf0da48e1c4cf5aa25a8f8fb7cb988e

**Reading or claim**

~~~~text
Since $K$ is perfect, there exist $a \leq b$ such that
$H^i(X, K)$ is nonzero only for $i \in [a, b]$. Since $X$ is proper,
each $H^i(X, K)$ is finite dimensional. We conclude that

[…]
for any $a \leq b$ such that $H^i(X, \mathcal{F})$ is nonzero only
for $i \in [a, b]$. Thus we can take $a = 0$ and $b = \dim(X)$.
~~~~

**Correction or proposal**

~~~~text
Since $K \otimes_{\mathcal{O}_X}^\mathbf{L} \mathcal{E}$ is perfect,
there exist $a \leq b$ such that its cohomology
$H^i(X, K \otimes_{\mathcal{O}_X}^\mathbf{L} \mathcal{E})$ is nonzero
only for $i \in [a, b]$. Since $X$ is proper, each of these groups
is finite dimensional. We conclude that

[…]
for any $a \leq b$ such that
$H^i(X, \mathcal{F} \otimes_{\mathcal{O}_X} \mathcal{E})$
is nonzero only for $i \in [a, b]$, where $\mathcal{E}$ is the
finite locally free module chosen in the preceding proof.
Thus we can take $a = 0$ and $b = \dim(X)$.
~~~~

**Evidence**

~~~~text
Use H^i(X,K tensor^L E) and H^i(X,F tensor E), keeping the fixed finite locally free E and the original final dimension bound.
~~~~

**Scope**

~~~~text
Single proposal with 2 linked edits. Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r61/REVIEW.md · MC-STK-ERR-2568
~~~~

[Source](../../SOURCES.md#src-be0d646bed422c) · MC-STK-ERR-2568 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r61/source-map.jsonl#L63)

[Stacks Project source](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/equiv.tex#L1836) · The passage has the earlier wording.
