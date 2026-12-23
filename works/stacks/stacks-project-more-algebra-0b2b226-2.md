# Stacks Project · more-algebra

The Stacks Project Authors

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 editorial

## MC-STK-ERR-0982

**Editorial** · stray editorial fragment

more-algebra.tex:29101

*Version*  
Pinned source SHA-256 0106554339e8966fe04411b2ae9f9cd856b165849feef0c7bc37634819064708

**Reading or claim**

~~~~text
by [art part (6)
~~~~

**Correction or proposal**

~~~~text
by part (6)
~~~~

[Source](../../SOURCES.md#src-3bf2ce58a57262) · MC-STK-ERR-0982 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r22/source-map.jsonl#L68)

[Stacks Project source](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/more-algebra.tex#L29107) · The passage has the earlier wording.

## MC-STK-ERR-2503

**Editorial** · editorial proof completion

more-algebra.tex:15797

*Version*  
Pinned source SHA-256 0106554339e8966fe04411b2ae9f9cd856b165849feef0c7bc37634819064708

**Reading or claim**

~~~~text
Lemma \ref{lemma-kunneth-converges}.
~~~~

**Correction or proposal**

~~~~text
Lemma \ref{lemma-kunneth-converges}.

\medskip\noindent
\textbf{Editorial proof completion.}
Under the four additional assumptions, the representative can be chosen
so that the filtration itself is finite. This verifies boundedness also
for the spectral sequence starting with its $E_0$ page. Choose integers
$a_P < b_P$ and $a_Q < b_Q$ such that $F^iP^\bullet \to P^\bullet$
is a quasi-isomorphism for $i \leq a_P$ and $F^iP^\bullet$ is acyclic
for $i \geq b_P$, and similarly for $Q^\bullet$. These conditions follow
from the corresponding conditions for $K^\bullet$ and $L^\bullet$
because the resolution maps are quasi-isomorphisms on every filtration step.
Set
$$
P'^\bullet = F^{a_P}P^\bullet/F^{b_P}P^\bullet,
\qquad
Q'^\bullet = F^{a_Q}Q^\bullet/F^{b_Q}Q^\bullet.
$$
Give $P'^\bullet$ the filtration equal to all of $P'^\bullet$ for
$i \leq a_P$, to $F^iP^\bullet/F^{b_P}P^\bullet$ for
$a_P < i < b_P$, and to zero for $i \geq b_P$; similarly for $Q'^\bullet$.
The inclusion and quotient maps give filtered quasi-isomorphisms
$$
P^\bullet \longleftarrow F^{a_P}P^\bullet \longrightarrow P'^\bullet,
\qquad
Q^\bullet \longleftarrow F^{a_Q}Q^\bullet \longrightarrow Q'^\bullet.
$$
For the inclusions this follows from the lower-tail quasi-isomorphisms;
for the quotients it follows from acyclicity of the upper filtration steps.
The same maps induce quasi-isomorphisms on associated graded complexes
by the long exact sequences of successive filtration quotients.

\medskip\noindent
The terms of every filtration step of $P'^\bullet$ and $Q'^\bullet$
are free: their finite filtrations have free graded terms, and extensions
by free modules split. The steps are K-flat as well. For example,
for $a_P \leq i < b_P$ use the termwise split short exact sequence
$$
0 \to F^{b_P}P^\bullet \to F^iP^\bullet \to F^iP'^\bullet \to 0
$$
and the K-flatness of its first two terms. Tensoring with an acyclic
complex preserves this short exact sequence and proves acyclicity of
the third tensor complex. The graded complexes retain the K-flatness
of the original graded complexes or are zero.

\medskip\noindent
Now use $T'^\bullet = \text{Tot}(P'^\bullet \otimes_R Q'^\bullet)$
with its convolution filtration as the representative $T^\bullet$.
The displayed quasi-isomorphisms and K-flatness identify it with
$K^\bullet \otimes_R^{\mathbf L} L^\bullet$ in $D(R)$.
Its filtration is all of $T'^\bullet$ for $p \leq a_P+a_Q$ and zero
for $p \geq b_P+b_Q-1$. The canonical graded tensor comparison gives
the same $E_1$ formula: the graded complexes outside the two finite
filtration intervals were acyclic, and those inside are unchanged.
Thus Homology, Lemma \ref{homology-lemma-biregular-ss-converges}
proves boundedness from $E_0$, the finite cohomology filtration,
and convergence for this choice.
~~~~

**Evidence**

~~~~text
Preserve the existential proposition's stronger statement by choosing finite filtered quotients and proving the exact derived comparisons.
~~~~

[Source](../../SOURCES.md#src-45b28bf6d71f59) · MC-STK-ERR-2503 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r60/source-map.jsonl#L33)

[Stacks Project source](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/more-algebra.tex#L15803) · The passage has the earlier wording.

## MC-STK-ERR-2561

**Editorial** · clarification

more-algebra.tex:22722

*Version*  
Pinned source SHA-256 0106554339e8966fe04411b2ae9f9cd856b165849feef0c7bc37634819064708

**Reading or claim**

~~~~text
$\tau_{\leq -2}K_2 = 0$
~~~~

**Correction or proposal**

~~~~text
$\tau_{\leq -2}K_3 = 0$
~~~~

**Evidence**

~~~~text
Name K_3 as the actual receiving truncation. Both truncations vanish, so the theorem is not refuted.
~~~~

[Source](../../SOURCES.md#src-be0d646bed422c) · MC-STK-ERR-2561 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r61/source-map.jsonl#L56)

[Stacks Project source](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/more-algebra.tex#L22728) · The passage has the earlier wording.
