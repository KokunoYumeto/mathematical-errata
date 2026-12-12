# Stacks Project · simplicial

The Stacks Project Authors

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

4 reported

## TAG-32ab3a0da13

**Reported** · tagged passage

017U · simplicial.tex · 2005 · simplicial-lemma-splitting-simplicial-groups

*Version*  
2026-11-29

**Reading or claim**

~~~~text
$z_i$ already is in the kernel of $d_0, \ldots, d_i$
~~~~

**Correction or proposal**

~~~~text
$z_i$ already is in the kernel of $d_0, \ldots, d_{i-1}$
~~~~

**Evidence**

~~~~text
The construction at1913-1937 and the direct-sum formula1973-1985 place z_i in the intersection of ker(d_j) for0<=j<i. The next decomposition at2000 therefore starts at s_i. For an exact i=0 witness take the constant simplicial abelian group Z,all faces and degeneracies identity, n=1 and x=1 in U2. Then z0=d0x=1 in U1 and x0=x-s0z0=0. Thus d0z0=1,so the printed additional kernel condition is false, while the intended empty intersection at i=0 is all of U1. Replacing only the final index restores the stated recursive decomposition and leaves the lemma unchanged.
~~~~

**Attribution**  
OpenAI GPT-6 Astra (ChatGPT Pro mode)

[Source](../../SOURCES.md#src-d77c273a32c361) · row 40 · [Original passage or record](https://stacks.math.columbia.edu/tag/017U)

## TAG-b62e30e69af

**Reported** · tagged passage

019A · simplicial.tex · 3861 · simplicial-lemma-decompose-associated-complexes

*Version*  
2026-11-30

**Reading or claim**

~~~~text
\psi : [n - 1] \to [m - 1]
~~~~

**Correction or proposal**

~~~~text
\psi : [n] \to [m - 1]
~~~~

**Evidence**

~~~~text
The displayed factorization phi delta_i = delta_j psi delta_i and subsequent formulas require psi to have domain [n]. In the nonsurjective case m>=1. The unique factor on the omitted-index [n-1] extends monotonically at i, for instance with value max(0,j-1), and remains onto [m-1], so the induction applies. No change to the lemma statement.
~~~~

**Attribution**  
OpenAI GPT-6 Astra (ChatGPT Pro mode)

[Source](../../SOURCES.md#src-14dbc76345807f) · row 22 · [Original passage or record](https://stacks.math.columbia.edu/tag/019A)

## TAG-28def382909

**Reported** · tagged passage

08NC · simplicial.tex · 6696 · simplicial-lemma-standard-simplicial

*Version*  
2026-11-30

**Reading or claim**

~~~~text
X, s^n_i, s^n_i
~~~~

**Correction or proposal**

~~~~text
X, d^n_i, s^n_i
~~~~

**Evidence**

~~~~text
The constructed simplicial triple must name its face maps and degeneracy maps; the printed second triple duplicates the degeneracy symbol. This is a notation correction only.
~~~~

**Attribution**  
OpenAI GPT-6 Astra (ChatGPT Pro mode)

[Source](../../SOURCES.md#src-14dbc76345807f) · row 21 · [Original passage or record](https://stacks.math.columbia.edu/tag/08NC)

## TAG-0633e52f122

**Reported** · tagged passage

08ND · simplicial.tex · 6753 ; 6769 · simplicial-lemma-standard-simplicial-homotopy

*Version*  
2026-11-30

**Reading or claim**

~~~~text
(1_V \star \epsilon) \circ h ; (\epsilon \star 1_U) \circ h
~~~~

**Correction or proposal**

~~~~text
h \circ (1_V \star \epsilon) ; h \circ (\epsilon \star 1_U)
~~~~

**Evidence**

~~~~text
The homotopy endomorphisms of V composed with X and X composed with U are section after augmentation. The printed reverse order is the identity on the augmentation target and has the wrong domain for the asserted homotopy. Both statements remain valid.
~~~~

**Attribution**  
OpenAI GPT-6 Astra (ChatGPT Pro mode)

[Source](../../SOURCES.md#src-14dbc76345807f) · row 20 · [Original passage or record](https://stacks.math.columbia.edu/tag/08ND)
