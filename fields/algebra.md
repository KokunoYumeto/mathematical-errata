# Commutative algebra and modules

For commutative algebraists using reflexivity criteria, graded finiteness tests or base change of principal parts.

[All fields](../README.md) · [By kind of problem](types.md) · [Earlier notices](earlier.md) · [Search the archive](../CATALOGUE.md#search)

For the cases with a [prior notice search](notices.md), we found no other notice of the same issue in the sources checked. This is a limited search.

## By application

**Matlis duality, minimax modules and support**

- [Can a direct-summand test detect Matlis reflexivity?](#art-e6ba22b22f5)
- [Which modules in the minimax example are reflexive?](#art-75c5f92fece)
- [Does the subquotient condition force finite support?](#art-1086b801eed)
- [Can any generator with smallest annihilator be used to split off a pure submodule?](#art-e19)

**Differential operators, formal groups and tensor products**

- [Does one element have only finitely many nonzero Hasse derivatives?](#res-ab1)
- [Which polynomials are killed by the derivation in characteristic two?](#art-e12)
- [Over which ring do principal parts commute with étale base change?](#tag-f4278069b8b)
- [Does nilpotence encode both unit identities for a truncated group law?](#res-hk4)
- [When is the tensor switch nondiagonalizable in characteristic two?](#res-stg16)

**Filtrations, valuations and ideals**

- [Does a principal first nonzero Fitting ideal force a global cyclic summand?](#art-e09)
- [Does a recurrence on graded pieces imply module finiteness?](#res-sw1)
- [Do rank-one Rees valuations detect the zero ideal of a field?](#res-sw9)
- [When can denominators be cleared with primitive joint content?](#note-content)
- [Is the associated graded ring local as an ordinary ring?](#res-scht1)
- [Which irreducible components are unique?](#art-e11)

## Statements and applications to check

<a id="art-e6ba22b22f5" name="art-e6ba22b22f5"></a>

### Can a direct-summand test detect Matlis reflexivity?

Over k[[x,y]], the fraction field is indecomposable and injective but fails Matlis reflexivity. In the other direction, the injective hull K/R over a complete discrete valuation ring is reflexive although its finite layers form a strictly increasing chain. Both proposed characterizations in Proposition 2.15 need revision.

**[Sadeqi, Proposition 2.15](https://arxiv.org/abs/2609.06297v1)**  
[Passage 1](../works/papers/on-the-matlis-reflexive-modules-a2e8fc9.md#art-e6ba22b22f5) · [Passage 2](../works/papers/on-the-matlis-reflexive-modules-a2e8fc9.md#art-6152af2070d) · [Prior notice search](notices.md#art-e6ba22b22f5)

<a id="art-e09" name="art-e09"></a>

### Does a principal first nonzero Fitting ideal force a global cyclic summand?

Over R=ℤ[x], put S=R/(x²+5) and let s be the image of x. The ideal (2,1+s) in S has zeroth Fitting ideal (x²+5) over R. The proposed splitting would make the ideal principal in S. Its index is two, yet a²+5b² cannot equal two for integers a,b. Local changes of basis need not give a global splitting.

For the projective quotient that can be obtained after removing torsion, compare [The Stacks Project, Tag 07Z6](https://stacks.math.columbia.edu/tag/07Z6).

**[Hadjirezaei, Theorem 2.2](https://doi.org/10.48308/cgasa.25.1.25)**  
[Argument and source](../works/papers/a-note-on-the-first-nonzero-fitting-ideal-of-7b3f92c.md#art-e09) · [Prior notice search](notices.md#art-e09)

<a id="res-ab1" name="res-ab1"></a>

### Does one element have only finitely many nonzero Hasse derivatives?

In the Laurent ring 𝔽ₚ[t,t⁻¹], the derivative of order i of t⁻¹ is (−1)ⁱt⁻¹⁻ⁱ for every i. Bound the total order first. Finiteness at a fixed order is enough for the differential-operator test in Proposition 7.2.

This concerns the [first preprint](https://arxiv.org/pdf/1801.08458v1#page=15). We have not checked the journal version.

**Abad, Corollary 6.5(ii) and Proposition 7.2**  
[Passage 1](../works/resolution/p-bases-and-differential-operators-on-varieti-d7b46bf.md#res-ab1) · [Passage 2](../works/resolution/p-bases-and-differential-operators-on-varieti-d7b46bf.md#res-ab2) · [Prior notice search](notices.md#res-ab1)

<a id="art-e12" name="art-e12"></a>

### Which polynomials are killed by the derivation in characteristic two?

The displayed derivation sends x to y⁴ and y to x². Hence it kills x³+y⁵, which is outside the proposed ring of squares. An argument using the full kernel needs another description. This concerns the example in the remark.

[Bulletin de la Société mathématique de France 96 (1968), p. 50](https://www.numdam.org/article/BSMF_1968__96__41_0.pdf#page=11).

**Yuan, Remark 2.11**  
[Argument and source](../works/papers/on-logarithmic-derivatives-0dbe750.md#art-e12) · [Prior notice search](notices.md#art-e12)

<a id="res-sw1" name="res-sw1"></a>

### Does a recurrence on graded pieces imply module finiteness?

For R=F[x] and L=F(x), the ring R+tL[t] satisfies the recurrence over R[xt]. Its degree-one part is L, which is not finite over R. Require finite generation in the initial degrees. This holds in the application inside R[t].

The [authors’ list](https://www.math.purdue.edu/~iswanso/book/errata.pdf#page=6) corrects a ring symbol at this location. This observation concerns finite generation.

**Swanson and Huneke, Proposition 5.2.5**  
[Argument and source](../works/resolution/integral-closure-of-ideals-rings-and-modules-e09fad0.md#res-sw1) · [Prior notice search](notices.md#res-sw1)

<a id="tag-f4278069b8b" name="tag-f4278069b8b"></a>

### Over which ring do principal parts commute with étale base change?

Extend M from S to S′ by tensoring over S. Already at order zero, with S′=S=k[x] over k and M=S, tensoring over k gives infinite rank over S where rank one is required. The same choice of ring affects the target of an extended differential operator.

[The tag](https://stacks.math.columbia.edu/tag/0H94) had no comments at the check. The [pinned statement](https://github.com/stacks/stacks-project/blob/895c80a8361c2e8d7cb4a3a4499cb7a8404edee0/algebra.tex#L41339) still used the base ring.

**Stacks Project, Tag 0H94**  
[Passage 1](../works/stacks-studies/stacks-project-algebra-1a012f8.md#tag-f4278069b8b) · [Passage 2](../works/stacks-studies/stacks-project-algebra-1a012f8.md#tag-07c4fbb1002) · [Passage 3](../works/stacks-studies/stacks-project-algebra-1a012f8.md#tag-e1ef87dd14c) · [Prior notice search](notices.md#tag-f4278069b8b)

<a id="res-sw9" name="res-sw9"></a>

### Do rank-one Rees valuations detect the zero ideal of a field?

There is no rank-one discrete valuation ring between a field and itself. With no tests, the intersection is the whole field, whereas the integral closure of zero is zero. Handle field components separately or admit a trivial test there.

The [authors’ list](https://www.math.purdue.edu/~iswanso/book/errata.pdf#page=8) discusses a different step of the proof. See the [online book](https://www.math.purdue.edu/~iswanso/book/SwansonHuneke.pdf#page=214).

**Swanson and Huneke, Definition 10.1.1 and Theorem 10.2.2(1)**  
[Passage 1](../works/resolution/integral-closure-of-ideals-rings-and-modules-e09fad0.md#res-sw9) · [Passage 2](../works/resolution/integral-closure-of-ideals-rings-and-modules-e09fad0.md#res-sw8) · [Prior notice search](notices.md#res-sw9)

<a id="art-75c5f92fece" name="art-75c5f92fece"></a>

### Which modules in the minimax example are reflexive?

Over a complete discrete valuation ring the fraction field and R ⊕ K/R are minimax. The direct sum of R/(πⁿ) for n≥1 is not. The distinction changes the list of examples used to recognize these modules.

**[Sadeqi, Example 2.7](https://arxiv.org/abs/2609.06297v1)**  
[Argument and source](../works/papers/on-the-matlis-reflexive-modules-a2e8fc9.md#art-75c5f92fece) · [Prior notice search](notices.md#art-75c5f92fece)

## Proof steps and local repairs

<a id="note-content" name="note-content"></a>

### When can denominators be cleared with primitive joint content?

Over a Dedekind domain a nonprincipal ideal can obstruct a global primitive presentation. The example uses ℤ[√−5]. In the earlier counting argument the kth product needs k+1 residue classes.

**[Bhargava, Theorem 12 and Lemma 3](https://doi.org/10.1515/crll.1997.490.101)**  
[Passage 1](../works/studies/p-orderings-and-polynomial-functions-on-arbit-0ed8e0c.md#note-content) · [Passage 2](../works/studies/p-orderings-and-polynomial-functions-on-arbit-0ed8e0c.md#note-count) · [Prior notice search](notices.md#note-content)

<a id="art-1086b801eed" name="art-1086b801eed"></a>

### Does the subquotient condition force finite support?

Every subquotient of k[[x,y]] is Noetherian as a module over that ring, yet the ring has infinite support. This tests the inference in the proof of the minimax criterion.

**[Sadeqi, Theorem 2.1](https://arxiv.org/abs/2609.06297v1)**  
[Argument and source](../works/papers/on-the-matlis-reflexive-modules-a2e8fc9.md#art-1086b801eed) · [Prior notice search](notices.md#art-1086b801eed)

<a id="art-e19" name="art-e19"></a>

### Can any generator with smallest annihilator be used to split off a pure submodule?

In a cyclic module over a valuation ring, two generators in a generating list can have the same annihilator even though one generates a proper nonpure submodule. The choice needs a test modulo the maximal ideal. The cyclic decomposition theorem is unaffected.

**Kaplansky, Theorem 14, pp. 339–340**  
[Argument and source](../works/papers/modules-over-dedekind-rings-and-valuation-rin-4d79ea0.md#art-e19) · [Prior notice search](notices.md#art-e19)

## Further readings without a prior-notice search

<a id="res-hk4" name="res-hk4"></a>

### Does nilpotence encode both unit identities for a truncated group law?

In the truncated polynomial ring, f(v,w)=v is nilpotent and associative but f(0,w)=0. Membership in the augmentation ideal suffices for evaluation. Both unit identities have to be imposed separately.

**Hoffmann and Kowalski, Remark 2.10(1)**  
[Argument and source](../works/resolution/integrating-hasse-schmidt-derivations-bb3d024.md#res-hk4)

<a id="res-scht1" name="res-scht1"></a>

### Is the associated graded ring local as an ordinary ring?

For a discrete valuation ring, the associated graded ring is a polynomial ring over the residue field. It has many maximal ideals and a unique homogeneous maximal ideal. Use graded locality here.

**Schoutens, §§1–2**  
[Argument and source](../works/resolution/dimension-and-singularity-theory-for-local-ri-c77ebcb.md#res-scht1)

<a id="res-stg16" name="res-stg16"></a>

### When is the tensor switch nondiagonalizable in characteristic two?

In dimension one the switch is the identity. From dimension two on it moves an elementary tensor while the square of its difference from the identity is zero.

**The Stacks Project, Remark 10.75.6, Tag 00M3**  
[Argument and source](../works/resolution/the-stacks-project-commutative-algebra-5556b10.md#res-stg16)

## The same issue documented elsewhere

<a id="art-e11" name="art-e11"></a>

### Which irreducible components are unique?

The square of (x,y) has two different irredundant irreducible decompositions if nonmonomial components are allowed. The uniqueness statement is safe within the monomial class.

[Google’s note and Böhm’s example](../comparisons/formal-papers.md) concern this exact restriction.

**[Miller, §2.1](https://arxiv.org/abs/2609.25409v1)**  
[Argument and source](../works/papers/primary-decompositions-via-exponent-matrices-cc2e846.md#art-e11)

## Further passages

[More on these topics](more-algebra.md) · Integral closure and valuation tests, Modules, completions and graded rings, Field extensions, forms and group schemes, Localizations, monoids and topological modules, Further passages used in the resolution proof, Matlis reflexive modules.

---

Use `python find.py --catalogue --field algebra` for the wider catalogue in this field. It includes readings whose mathematical effect or prior publication has yet to be established.
