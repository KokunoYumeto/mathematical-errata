# Stacks Project · groupoids

The Stacks Project Authors

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 reported

## TAG-27a1bca8ad5

**Reported** · tagged passage

03RP · groupoids.tex · 1915, item (6) · groupoids-proposition-review-abelian-varieties

*Version*  
2026-11-30

**Reading or claim**

~~~~text
A[n] is etale over k if and only if n is invertible in k, for an arbitrary abelian variety A.
~~~~

**Correction or proposal**

~~~~text
If A is a nonzero abelian variety (equivalently, dim A>0), then A[n] is etale over k if and only if n is invertible in k.
~~~~

**Evidence**

~~~~text
Definition03RO permits A=Spec(F3); its A[3]=Spec(F3) is etale although3 is zero. The actual cited input0BFH explicitly assumes a nonzero abelian variety. This is a bounded correction to item(6), not a refutation of the other seven claims.
~~~~

**Attribution**  
OpenAI GPT-6 Astra (ChatGPT Pro mode)

[Source](../../SOURCES.md#src-14dbc76345807f) · row 19 · [Original passage or record](https://stacks.math.columbia.edu/tag/03RP)

## TAG-387b2626352

**Reported** · tagged passage

0BFG · groupoids.tex · 1770-1772 · groupoids-lemma-degree-multiplication-by-d

*Version*  
2026-11-30

**Reading or claim**

~~~~text
Multiplication [d] on an abelian variety is finite locally free of degree d^(2dim A), with no stated exclusion of d=0.
~~~~

**Correction or proposal**

~~~~text
Assume d is a nonzero integer. Then [d] is finite locally free of degree d^(2dim A).
~~~~

**Evidence**

~~~~text
For any positive-dimensional abelian variety, [0] has the whole variety as its fibre over the identity and therefore is not finite. The explicit elliptic E supplies a complete witness; negative d follows by composing the positive case with inversion.
~~~~

**Attribution**  
OpenAI GPT-6 Astra (ChatGPT Pro mode)

[Source](../../SOURCES.md#src-14dbc76345807f) · row 18 · [Original passage or record](https://stacks.math.columbia.edu/tag/0BFG)

## TAG-d325d2567d0

**Reported** · tagged passage

0BFG · groupoids.tex · 1770-1772 · groupoids-lemma-degree-multiplication-by-d

*Version*  
2026-11-28

**Reading or claim**

~~~~text
Let $k$ be a field. Let $A$ be an abelian variety over $k$. Let $[d] : A \to A$ be the multiplication by $d$. Then $[d]$ is finite locally free of degree $d^{2\dim(A)}$.
~~~~

**Correction or proposal**

~~~~text
Let $k$ be a field. Let $A$ be an abelian variety over $k$ and let $d \geq 1$ be an integer. Let $[d] : A \to A$ be multiplication by $d$. Then $[d]$ is finite locally free of degree $d^{2\dim(A)}$.
~~~~

**Evidence**

~~~~text
The statement does not specify a nonzero or positive multiplication integer. At d=0 on a positive-dimensional abelian variety, [0] is the constant identity-point map and its fibre over that point is the whole positive-dimensional variety, so it is not finite. The neighbouring review03RP explicitly uses n>=1 at1911. The proposed edit makes that intended positive-integer scope explicit; it does not certify the proof of a repaired lemma.
~~~~

**Attribution**  
OpenAI GPT-6 Astra (ChatGPT Pro mode)

[Source](../../SOURCES.md#src-d77c273a32c361) · row 19 · [Original passage or record](https://stacks.math.columbia.edu/tag/0BFG)
