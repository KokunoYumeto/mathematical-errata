# Stacks Project · topologies

The Stacks Project Authors

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 editorial · 17 proposed

## MC-STK-ERR-1461

**Proposed** · source defect

topologies.tex:664,684

*Version*  
Pinned source SHA-256 c984c98bcd458a191880433ded32a36ac9035543bbf8c98e191ae022a260f513

**Reading or claim**

~~~~text
Given a sheaf $\mathcal{F}$ on $\Sh((\Sch/S)_{Zar})$
[…]
we may define a presheaf $\mathcal{F}$ on $\Sh((\Sch/S)_{Zar})$
~~~~

**Correction or proposal**

~~~~text
Given a sheaf $\mathcal{F}$ on $(\Sch/S)_{Zar}$
[…]
we may define a presheaf $\mathcal{F}$ on $(\Sch/S)_{Zar}$
~~~~

**Evidence**

~~~~text
The site is (\Sch/S)_{Zar}; \Sh((\Sch/S)_{Zar}) is its topos. The proof evaluates F on site objects and constructs a presheaf on those objects, so removing only \Sh is the uniform minimal repair.
~~~~

**Scope**  
Single proposal with 2 linked edits.

[Source](../../SOURCES.md#src-cdf5d7d3d4ddf5) · MC-STK-ERR-1461 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r45/source-map.jsonl#L1)

[Stacks Project source](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/topologies.tex#L664) · The passage has the earlier wording.

## MC-STK-ERR-1462

**Proposed** · source defect

topologies.tex:860,1522,1779,2055,2610

*Version*  
Pinned source SHA-256 c984c98bcd458a191880433ded32a36ac9035543bbf8c98e191ae022a260f513

**Reading or claim**

~~~~text
Moreover, $\{V_i \to T\}_{i \in I}$ is combinatorially equivalent to a
covering $\{U_j \to T\}_{j \in J}$ of $T$ in the site
$\Sch_\etale$ by
Sets, Lemma \ref{sets-lemma-what-is-in-it}.
[…]
Moreover, $\{V_i \to T\}_{i \in I}$ is combinatorially equivalent to a
covering $\{U_j \to T\}_{j \in J}$ of $T$ in the site
$\Sch_{smooth}$ by
Sets, Lemma \ref{sets-lemma-what-is-in-it}.
[…]
Moreover, $\{V_i \to T\}_{i \in I}$ is combinatorially equivalent to a
covering $\{U_j \to T\}_{j \in J}$ of $T$ in the site
$\Sch_{syntomic}$ by
Sets, Lemma \ref{sets-lemma-what-is-in-it}.
[…]
Moreover, $\{V_i \to T\}_{i \in I}$ is combinatorially equivalent to a
covering $\{U_j \to T\}_{j \in J}$ of $T$ in the site
$\Sch_{fppf}$ by
Sets, Lemma \ref{sets-lemma-what-is-in-it}.
[…]
Moreover, $\{V_i \to T\}_{i \in I}$ is combinatorially equivalent to a
covering $\{U_j \to T\}_{j \in J}$ of $T$ in the site
$\Sch_{ph}$ by
Sets, Lemma \ref{sets-lemma-what-is-in-it}.
~~~~

**Correction or proposal**

~~~~text
Moreover, $\{V_i \to T\}_{i \in I}$ is combinatorially equivalent to a
covering $\{U_j \to T\}_{j \in J}$ of $T$ in the site
$\Sch_\etale$ by
Sets, Lemma \ref{sets-lemma-coverings-site}.
[…]
Moreover, $\{V_i \to T\}_{i \in I}$ is combinatorially equivalent to a
covering $\{U_j \to T\}_{j \in J}$ of $T$ in the site
$\Sch_{smooth}$ by
Sets, Lemma \ref{sets-lemma-coverings-site}.
[…]
Moreover, $\{V_i \to T\}_{i \in I}$ is combinatorially equivalent to a
covering $\{U_j \to T\}_{j \in J}$ of $T$ in the site
$\Sch_{syntomic}$ by
Sets, Lemma \ref{sets-lemma-coverings-site}.
[…]
Moreover, $\{V_i \to T\}_{i \in I}$ is combinatorially equivalent to a
covering $\{U_j \to T\}_{j \in J}$ of $T$ in the site
$\Sch_{fppf}$ by
Sets, Lemma \ref{sets-lemma-coverings-site}.
[…]
Moreover, $\{V_i \to T\}_{i \in I}$ is combinatorially equivalent to a
covering $\{U_j \to T\}_{j \in J}$ of $T$ in the site
$\Sch_{ph}$ by
Sets, Lemma \ref{sets-lemma-coverings-site}.
~~~~

**Evidence**

~~~~text
sets-lemma-what-is-in-it supplies object-existence facts but not combinatorial equivalence of coverings. Item (3) of sets-lemma-coverings-site is exactly the required result. Only the third citation in each proof changes.
~~~~

**Scope**  
Single proposal with 5 linked edits.

[Source](../../SOURCES.md#src-cdf5d7d3d4ddf5) · MC-STK-ERR-1462 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r45/source-map.jsonl#L2)

[Stacks Project source](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/topologies.tex#L860) · The passage has the earlier wording.

## MC-STK-ERR-1464

**Proposed** · source defect

topologies.tex:1251,2839

*Version*  
Pinned source SHA-256 c984c98bcd458a191880433ded32a36ac9035543bbf8c98e191ae022a260f513

**Reading or claim**

~~~~text
Given schemes $X$, $Y$, $Y$ in $\Sch_\etale$
[…]
Given schemes $X$, $Y$, $Y$ in $(\Sch/S)_{ph}$
~~~~

**Correction or proposal**

~~~~text
Given schemes $X$, $Y$, $Z$ in $\Sch_\etale$
[…]
Given schemes $X$, $Y$, $Z$ in $(\Sch/S)_{ph}$
~~~~

**Evidence**

~~~~text
Each following line declares f : X -> Y and g : Y -> Z. The second Y in the scheme list is unambiguously Z.
~~~~

**Scope**  
Single proposal with 2 linked edits.

[Source](../../SOURCES.md#src-cdf5d7d3d4ddf5) · MC-STK-ERR-1464 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r45/source-map.jsonl#L4)

[Stacks Project source](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/topologies.tex#L1251) · The passage has the earlier wording.

## MC-STK-ERR-1465

**Proposed** · source defect

topologies.tex:1324,1348

*Version*  
Pinned source SHA-256 c984c98bcd458a191880433ded32a36ac9035543bbf8c98e191ae022a260f513

**Reading or claim**

~~~~text
Given a sheaf $\mathcal{F}$ on $\Sh((\Sch/S)_\etale)$
[…]
we may define a presheaf $\mathcal{F}$ on
$\Sh((\Sch/S)_\etale)$
~~~~

**Correction or proposal**

~~~~text
Given a sheaf $\mathcal{F}$ on $(\Sch/S)_\etale$
[…]
we may define a presheaf $\mathcal{F}$ on
$(\Sch/S)_\etale$
~~~~

**Evidence**

~~~~text
As in candidate 1, \Sh denotes the topos, not the site on which the presheaf is defined.
~~~~

**Scope**  
Single proposal with 2 linked edits.

[Source](../../SOURCES.md#src-cdf5d7d3d4ddf5) · MC-STK-ERR-1465 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r45/source-map.jsonl#L5)

[Stacks Project source](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/topologies.tex#L1324) · The passage has the earlier wording.

## MC-STK-ERR-1467

**Proposed** · source defect

topologies.tex:1955,1960

*Version*  
Pinned source SHA-256 c984c98bcd458a191880433ded32a36ac9035543bbf8c98e191ae022a260f513

**Reading or claim**

~~~~text
The second follows as the composition of flat morphisms is flat
(see Morphisms, Lemma \ref{morphisms-lemma-composition-flat})
and the composition of morphisms of finite presentation is
of finite presentation
(see Morphisms, Lemma \ref{morphisms-lemma-composition-finite-presentation}).
[…]
The third follows as the base change of a flat morphism is flat
(see Morphisms, Lemma \ref{morphisms-lemma-base-change-flat})
and the base change of a morphism of finite presentation is
of finite presentation
(see Morphisms, Lemma \ref{morphisms-lemma-base-change-finite-presentation}).
~~~~

**Correction or proposal**

~~~~text
The second follows as the composition of flat morphisms is flat
(see Morphisms, Lemma \ref{morphisms-lemma-composition-flat})
and the composition of morphisms which are locally of finite presentation is
locally of finite presentation
(see Morphisms, Lemma \ref{morphisms-lemma-composition-finite-presentation}).
[…]
The third follows as the base change of a flat morphism is flat
(see Morphisms, Lemma \ref{morphisms-lemma-base-change-flat})
and the base change of a morphism which is locally of finite presentation is
locally of finite presentation
(see Morphisms, Lemma \ref{morphisms-lemma-base-change-finite-presentation}).
~~~~

**Evidence**

~~~~text
An fppf cover assumes flat morphisms locally of finite presentation, not globally of finite presentation. The cited composition and base-change lemmas explicitly include the required local results, so their keys remain unchanged.
~~~~

**Scope**  
Single proposal with 2 linked edits.

[Source](../../SOURCES.md#src-cdf5d7d3d4ddf5) · MC-STK-ERR-1467 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r45/source-map.jsonl#L7)

[Stacks Project source](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/topologies.tex#L1955) · The passage has the earlier wording.

## MC-STK-ERR-1468

**Proposed** · source defect

topologies.tex:2353

*Version*  
Pinned source SHA-256 c984c98bcd458a191880433ded32a36ac9035543bbf8c98e191ae022a260f513

**Reading or claim**

~~~~text
Proof of (3). Choose $U \to T$ proper surjective and
~~~~

**Correction or proposal**

~~~~text
Proof of (2). Choose $U \to T$ proper surjective and
~~~~

**Evidence**

~~~~text
The lemma has only items (1) and (2); this paragraph proves the iterated-cover refinement in item (2).
~~~~

[Source](../../SOURCES.md#src-cdf5d7d3d4ddf5) · MC-STK-ERR-1468 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r45/source-map.jsonl#L8)

[Stacks Project source](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/topologies.tex#L2353) · The passage has the earlier wording.

## MC-STK-ERR-1469

**Proposed** · source defect

topologies.tex:2517

*Version*  
Pinned source SHA-256 c984c98bcd458a191880433ded32a36ac9035543bbf8c98e191ae022a260f513

**Reading or claim**

~~~~text
covering $U' = U'_1 \cup \ldots \cup U'$ such that
~~~~

**Correction or proposal**

~~~~text
covering $U' = U'_1 \cup \ldots \cup U'_m$ such that
~~~~

**Evidence**

~~~~text
The affine cover has j-indexed outer members and the next line has l=1,...,n_j inner covers. The conventional outer bound is m. The identical text in candidate 12 is a distinct, line-scoped sibling.
~~~~

[Source](../../SOURCES.md#src-cdf5d7d3d4ddf5) · MC-STK-ERR-1469 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r45/source-map.jsonl#L9)

[Stacks Project source](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/topologies.tex#L2517) · The passage has the earlier wording.

## MC-STK-ERR-1470

**Proposed** · source defect

topologies.tex:2964

*Version*  
Pinned source SHA-256 c984c98bcd458a191880433ded32a36ac9035543bbf8c98e191ae022a260f513

**Reading or claim**

~~~~text
$x_1, \ldots, x_m$. Then $p = (0, \ldots, 0, 1, 0, \ldots)$ with $1$
~~~~

**Correction or proposal**

~~~~text
$t_1, \ldots, t_m$. Then $p = (0, \ldots, 0, 1, 0, \ldots)$ with $1$
~~~~

**Evidence**

~~~~text
The ambient polynomial ring, the f_i, and the cited construction use t_i throughout. x_i is an isolated accidental rename.
~~~~

[Source](../../SOURCES.md#src-cdf5d7d3d4ddf5) · MC-STK-ERR-1470 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r45/source-map.jsonl#L10)

[Stacks Project source](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/topologies.tex#L2964) · The passage has the earlier wording.

## MC-STK-ERR-1471

**Proposed** · source defect

topologies.tex:3470

*Version*  
Pinned source SHA-256 c984c98bcd458a191880433ded32a36ac9035543bbf8c98e191ae022a260f513

**Reading or claim**

~~~~text
\Spec(K) \ar[r] & \Spec(V) \ar[r]^g & X
~~~~

**Correction or proposal**

~~~~text
\Spec(K) \ar[r] & \Spec(V) \ar[r]^g & T
~~~~

**Evidence**

~~~~text
The proof defines U -> T and g : Spec(V) -> T. X is undefined here, and properness supplies the lift over T.
~~~~

[Source](../../SOURCES.md#src-cdf5d7d3d4ddf5) · MC-STK-ERR-1471 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r45/source-map.jsonl#L11)

[Stacks Project source](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/topologies.tex#L3470) · The passage has the earlier wording.

## MC-STK-ERR-1472

**Proposed** · source defect

topologies.tex:3595

*Version*  
Pinned source SHA-256 c984c98bcd458a191880433ded32a36ac9035543bbf8c98e191ae022a260f513

**Reading or claim**

~~~~text
covering $U' = U'_1 \cup \ldots \cup U'$ such that
~~~~

**Correction or proposal**

~~~~text
covering $U' = U'_1 \cup \ldots \cup U'_m$ such that
~~~~

**Evidence**

~~~~text
As in candidate 9, the j-indexed finite outer cover requires terminal member U'_m; this replacement is restricted to the declared offset.
~~~~

[Source](../../SOURCES.md#src-cdf5d7d3d4ddf5) · MC-STK-ERR-1472 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r45/source-map.jsonl#L12)

[Stacks Project source](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/topologies.tex#L3595) · The passage has the earlier wording.

## MC-STK-ERR-1473

**Proposed** · source defect

topologies.tex:3798

*Version*  
Pinned source SHA-256 c984c98bcd458a191880433ded32a36ac9035543bbf8c98e191ae022a260f513

**Reading or claim**

~~~~text
$$
T = \Spec(V) \times_X Y = \Spec(V) \times_U (U \times_X Y)
$$
~~~~

**Correction or proposal**

~~~~text
$$
T = \Spec(V) \times_Y X = \Spec(V) \times_U (U \times_Y X)
$$
~~~~

**Evidence**

~~~~text
The available arrows are X -> Y and Spec(V) -> U -> Y. Both products over X are ill-defined. The corrected object is Spec(V) x_Y X = Spec(V) x_U (U x_Y X), agreeing with the U_j cover used below.
~~~~

[Source](../../SOURCES.md#src-cdf5d7d3d4ddf5) · MC-STK-ERR-1473 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r45/source-map.jsonl#L13)

[Stacks Project source](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/topologies.tex#L3798) · The passage has the earlier wording.

## MC-STK-ERR-1474

**Proposed** · source defect

topologies.tex:4000

*Version*  
Pinned source SHA-256 c984c98bcd458a191880433ded32a36ac9035543bbf8c98e191ae022a260f513

**Reading or claim**

~~~~text
In this case $\tau$ is stronger than $\tau'$, for example, no fppf
site can be contained in an \'etale site.
~~~~

**Correction or proposal**

~~~~text
In this case $\tau'$ is stronger than $\tau$, for example, no fppf
site can be contained in an \'etale site.
~~~~

**Evidence**

~~~~text
Containment was defined by Cov(Sch_tau) being a subset of Cov(Sch'_tau'), so tau' has at least the covering families of tau and is the stronger/finer topology. The fppf-versus-etale example remains correct after the swap.
~~~~

[Source](../../SOURCES.md#src-cdf5d7d3d4ddf5) · MC-STK-ERR-1474 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r45/source-map.jsonl#L14)

[Stacks Project source](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/topologies.tex#L4000) · The passage has the earlier wording.

## MC-STK-ERR-1475

**Proposed** · source defect

topologies.tex:4072

*Version*  
Pinned source SHA-256 c984c98bcd458a191880433ded32a36ac9035543bbf8c98e191ae022a260f513

**Reading or claim**

~~~~text
$\mathcal{F}|_{\Sch'_\tau} = \mathcal{F}'$. In fact the sheaf
~~~~

**Correction or proposal**

~~~~text
$\mathcal{F}'|_{\Sch_\tau} = \mathcal{F}$. In fact the sheaf
~~~~

**Evidence**

~~~~text
F is on the smaller site and F' is on the larger site. The preceding sentence defines restriction from larger to smaller, so F' restricted to Sch_tau equals F; F cannot be restricted to the larger domain.
~~~~

[Source](../../SOURCES.md#src-cdf5d7d3d4ddf5) · MC-STK-ERR-1475 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r45/source-map.jsonl#L15)

[Stacks Project source](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/topologies.tex#L4072) · The passage has the earlier wording.

## MC-STK-ERR-1476

**Proposed** · source defect

topologies.tex:4201

*Version*  
Pinned source SHA-256 c984c98bcd458a191880433ded32a36ac9035543bbf8c98e191ae022a260f513

**Reading or claim**

~~~~text
Hence the sheaf condition (b) for $F$ and the Zariski coverings
~~~~

**Correction or proposal**

~~~~text
Hence the sheaf condition (a) for $F$ and the Zariski coverings
~~~~

**Evidence**

~~~~text
Condition (a) is the sheaf condition and condition (b) is continuity under directed affine limits. This paragraph invokes only the sheaf condition.
~~~~

[Source](../../SOURCES.md#src-cdf5d7d3d4ddf5) · MC-STK-ERR-1476 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r45/source-map.jsonl#L16)

[Stacks Project source](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/topologies.tex#L4201) · The passage has the earlier wording.

## MC-STK-ERR-1477

**Proposed** · source defect

topologies.tex:4271,4276,4280

*Version*  
Pinned source SHA-256 c984c98bcd458a191880433ded32a36ac9035543bbf8c98e191ae022a260f513

**Reading or claim**

~~~~text
a finite affine open covering $V_i = V_{i, 1} \cup \ldots \cup V_{i, n}$
such that $V_{i, k} \to S$ factors through an affine open of $S$.
Let $V_k \subset V$ and $V_{i', k}$ for $i' \geq i$
be the inverse images of $V_{i, k}$.
[…]
$$
F'_{V_k}(V_k) = \colim_{i' \geq i} F'_{V_{i', k}}(V_{i', k})
$$
[…]
$$
F'_{V_k \cap V_l}(V_k \cap V_l) =
\colim_{i' \geq i}
F'_{V_{i', k} \cap V_{i', l}}(V_{i', k} \cap V_{i', l})
~~~~

**Correction or proposal**

~~~~text
a finite affine open covering $X_i = X_{i, 1} \cup \ldots \cup X_{i, n}$
such that $X_{i, k} \to S$ factors through an affine open of $S$.
Let $X_k \subset X$ and $X_{i', k}$ for $i' \geq i$
be the inverse images of $X_{i, k}$.
[…]
$$
F'_{X_k}(X_k) = \colim_{i' \geq i} F'_{X_{i', k}}(X_{i', k})
$$
[…]
$$
F'_{X_k \cap X_l}(X_k \cap X_l) =
\colim_{i' \geq i}
F'_{X_{i', k} \cap X_{i', l}}(X_{i', k} \cap X_{i', l})
~~~~

**Evidence**

~~~~text
The argument has X = lim X_i and has just chosen i. V, V_i, and their opens are undefined here. Uniformly restoring X_i, X_{i,k}, X_k, and X_{i',k} refers to the declared inverse system.
~~~~

**Scope**  
Single proposal with 3 linked edits.

[Source](../../SOURCES.md#src-cdf5d7d3d4ddf5) · MC-STK-ERR-1477 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r45/source-map.jsonl#L17)

[Stacks Project source](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/topologies.tex#L4271) · The passage has the earlier wording.

## MC-STK-ERR-1478

**Proposed** · source defect

topologies.tex:4312,4316

*Version*  
Pinned source SHA-256 c984c98bcd458a191880433ded32a36ac9035543bbf8c98e191ae022a260f513

**Reading or claim**

~~~~text
$i' \geq i$ and a morphism
$f_{i'} : T_{i'} \times_{T_i} \mathcal{V} \to
T_{i'} \times_{T_i} \mathcal{V}'_i$
whose base change to $T$ is $f$.
[…]
\item If
$f, g : \mathcal{V} \to \mathcal{V}'_i$
are morphisms of standard $\tau$-coverings of $T_i$ whose
base changes $f_T, g_T$ to $T$ are equal then there exists an
index $i' \geq i$ such that $f_{T_{i'}} = g_{T_{i'}}$.
~~~~

**Correction or proposal**

~~~~text
$i' \geq i$ and a morphism
$f_{i'} : T_{i'} \times_{T_i} \mathcal{V}_i \to
T_{i'} \times_{T_i} \mathcal{V}'_i$
whose base change to $T$ is $f$.
[…]
\item If
$f, g : \mathcal{V}_i \to \mathcal{V}'_i$
are morphisms of standard $\tau$-coverings of $T_i$ whose
base changes $f_T, g_T$ to $T$ are equal then there exists an
index $i' \geq i$ such that $f_{T_{i'}} = g_{T_{i'}}$.
~~~~

**Evidence**

~~~~text
Both assertions start with coverings V_i and V'_i of T_i. The unindexed V is undefined; its required domain is V_i before and after base change.
~~~~

**Scope**  
Single proposal with 2 linked edits.

[Source](../../SOURCES.md#src-cdf5d7d3d4ddf5) · MC-STK-ERR-1478 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r45/source-map.jsonl#L18)

[Stacks Project source](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/topologies.tex#L4312) · The passage has the earlier wording.

## MC-STK-ERR-1479

**Proposed** · source defect

topologies.tex:4408,4411,4419,4429

*Version*  
Pinned source SHA-256 c984c98bcd458a191880433ded32a36ac9035543bbf8c98e191ae022a260f513

**Reading or claim**

~~~~text
\colim_{k' \geq k} F(V_k) \\
[…]
\text{Equalizer}(
\xymatrix{
\prod F(V_{k', i})
\ar@<1ex>[r] \ar@<-1ex>[r] &
\prod F(V_{k', i} \times_{V_{k'}} V_{k', j})
}
[…]
\text{Equalizer}(
\xymatrix{
\colim_{k' \geq k}
\prod F(V_{k', i})
\ar@<1ex>[r] \ar@<-1ex>[r] &
\colim_{k' \geq k}
\prod F(V_{k', i} \times_{V_{k'}} V_{k', j})
}
[…]
\text{Equalizer}(
\xymatrix{
\prod F'(X_i)
\ar@<1ex>[r] \ar@<-1ex>[r] &
\prod F'(X_i \times_X X_j)
}
~~~~

**Correction or proposal**

~~~~text
\colim_{k' \geq k} F(V_{k'}) \\
[…]
\text{Equalizer}(
\xymatrix{
\prod F(V_{k', i})
\ar@<1ex>[r] \ar@<-1ex>[r] &
\prod F(V_{k', i} \times_{V_{k'}} V_{k', j})
})
[…]
\text{Equalizer}(
\xymatrix{
\colim_{k' \geq k}
\prod F(V_{k', i})
\ar@<1ex>[r] \ar@<-1ex>[r] &
\colim_{k' \geq k}
\prod F(V_{k', i} \times_{V_{k'}} V_{k', j})
})
[…]
\text{Equalizer}(
\xymatrix{
\prod F'(X_i)
\ar@<1ex>[r] \ar@<-1ex>[r] &
\prod F'(X_i \times_X X_j)
})
~~~~

**Evidence**

~~~~text
The colimit varies k', so its summand is F(V_{k'}), not constant F(V_k). Each Equalizer( must close after its xymatrix; these repairs preserve the stated equalizer/filtered-colimit argument.
~~~~

**Scope**  
Single proposal with 4 linked edits.

[Source](../../SOURCES.md#src-cdf5d7d3d4ddf5) · MC-STK-ERR-1479 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r45/source-map.jsonl#L19)

[Stacks Project source](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/topologies.tex#L4408) · The passage has the earlier wording.

## MC-STK-ERR-1463

**Editorial** · editorial or notational clarification

topologies.tex:942

*Version*  
Pinned source SHA-256 c984c98bcd458a191880433ded32a36ac9035543bbf8c98e191ae022a260f513

**Reading or claim**

~~~~text
We omit the proof that $S_{affine, \'etale}$ is a site.
~~~~

**Correction or proposal**

~~~~text
We omit the proof that $S_{affine, \etale}$ is a site.
~~~~

**Evidence**

~~~~text
The site is consistently denoted S_{affine, \etale}; this is the sole use of the text accent command inside that math identifier.
~~~~

[Source](../../SOURCES.md#src-cdf5d7d3d4ddf5) · MC-STK-ERR-1463 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r45/source-map.jsonl#L3)

[Stacks Project source](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/topologies.tex#L942) · The passage has the earlier wording.

## MC-STK-ERR-1466

**Editorial** · editorial or notational clarification

topologies.tex:1585,1842,1627,1884

*Version*  
Pinned source SHA-256 c984c98bcd458a191880433ded32a36ac9035543bbf8c98e191ae022a260f513

**Reading or claim**

~~~~text
\noindent
To be continued...

\begin{lemma}
[…]
\noindent
To be continued...

\begin{lemma}
[…]
Sites, Lemmas \ref{sites-lemma-have-functor-other-way} and
\ref{sites-lemma-have-functor-other-way-morphism} to get the
formula for $f_{big, *}$.
\end{proof}
[…]
Sites, Lemmas \ref{sites-lemma-have-functor-other-way} and
\ref{sites-lemma-have-functor-other-way-morphism} to get the
formula for $f_{big, *}$.
\end{proof}
~~~~

**Correction or proposal**

~~~~text
\begin{lemma}
[…]
\begin{lemma}
[…]
Sites, Lemmas \ref{sites-lemma-have-functor-other-way} and
\ref{sites-lemma-have-functor-other-way-morphism} to get the
formula for $f_{big, *}$.
\end{proof}

\noindent
To be continued...
[…]
Sites, Lemmas \ref{sites-lemma-have-functor-other-way} and
\ref{sites-lemma-have-functor-other-way-morphism} to get the
formula for $f_{big, *}$.
\end{proof}

\noindent
To be continued...
~~~~

**Evidence**

~~~~text
Each marker is followed immediately by a further lemma. The same-source convention places this marker after the final proof and before the next section or file end. Preserve it verbatim and relocate it after each actual final proof.
~~~~

**Scope**  
Single proposal with 4 linked edits.

[Source](../../SOURCES.md#src-cdf5d7d3d4ddf5) · MC-STK-ERR-1466 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r45/source-map.jsonl#L6)

[Stacks Project source](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/topologies.tex#L1585) · The passage has the earlier wording.
