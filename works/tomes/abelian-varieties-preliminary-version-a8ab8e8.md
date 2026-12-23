# Abelian varieties (preliminary version)

Bas Edixhoven, Gerard van der Geer, Ben Moonen

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## TT-IN23-EDIXHOVEN-VAN-DER-GEER-MOONEN-8.31

**Documented** · gap in a proof

Lemma (8.31), proof, p. 124

*Version*  
Preliminary version of the book, chapter on theta groups, as on the authors’ pages on 23 December 2026

**Reading or claim**

~~~~text
For a non-degenerate theta group over a finite commutative group scheme $K$ the proof uses that the $k$-characters of $K$ form a $k$-basis of its coordinate ring $O(K)$.
~~~~

**Correction or proposal**

~~~~text
This holds only when $K$ is of multiplicative type. In place of the characters one can use the universal character of the perfect pairing of $K$ with its Cartier dual.
~~~~

**Evidence**

~~~~text
$K$ carries a perfect alternating pairing and is therefore its own Cartier dual. When the characteristic divides the order of $K$, the sentence fails; a local-local $K\neq0$, for example, has only the trivial character, while the dimension of $O(K)$ is the order of $K$. This is the case that (8.30) sets out to cover. The repair: the perfect pairing $K\simeq K^D$ gives a linear isomorphism $O(K)^*\to O(K)$, so the coefficient functions of the universal character span $O(K)$. Stability under the theta group, after every base change, then makes the subspace in the proof an ideal of $O(K)$ that is stable under translations, and such an ideal is 0 or $O(K)$: if some $a$ in it has the value 1 at the unit element, the rule for the inverse gives 1 in the ideal, and otherwise the rule for the unit gives 0.
~~~~

**Scope**  
The lemma stands.

**Attribution**  
Found by OpenAI GPT-6 Astra (ChatGPT Pro mode) in the writing of Tome II.A of the Grothendieck archive series (hexagon:2612.02921). Claude Opus 5.5 at effort max checked the chapter line by line on 21 December 2026. On 23 December 2026 Claude Opus 5.6 at effort high read the argument in the tome, Claude Fable 5.2 at effort max opened the source and compared the finding with it, and Claude Opus 5.6 at effort xhigh worked the argument out again. No earlier notice was looked for, and the authors had not been told on that day. No human has checked it.

[Source](../../SOURCES.md#src-725f1bdddb2a2b) · TT-IN23-EDIXHOVEN-VAN-DER-GEER-MOONEN-8.31 · [Original passage or record](https://van-der-geer.nl/AV.pdf)
