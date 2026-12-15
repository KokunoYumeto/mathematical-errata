# Connections, foliations and monodromy

For researchers applying p-curvature criteria, nonabelian Hodge theory or extension theorems.

[All fields](../README.md) · [By kind of problem](types.md) · [Earlier notices](earlier.md) · [Search the archive](../CATALOGUE.md#search)

For the cases with a [prior notice search](notices.md), we found no other notice of the same issue in the sources checked. This is a limited search.

## By application

**Foliations and differential equations**

- [Does rank loss in the saturation imply a rational first integral?](#note-sat)
- [Which equation is being tested at the finite list of primes?](#note-scalar)
- [When does trivial analytic monodromy imply algebraic triviality?](#note-regular)

**Higgs bundles and filtrations**

- [Which Chern classes can vanish in a limiting Higgs bundle?](#note-chern)
- [Is the parameter space of saturated flags projective?](#note-flags)
- [Which automorphism group occurs at zero Hodge parameter?](#note-band)

**Local systems, extensions and lifts**

- [Are extensions unique after a finite étale base change?](#note-iso)
- [Which deformations become invisible after forgetting the framing?](#note-gauge)
- [Does finite determinant give a special-linear lift?](#note-centre)

## Statements and applications to check

<a id="note-sat" name="note-sat"></a>

### Does rank loss in the saturation imply a rational first integral?

The vector field x∂ₓ+√2 y∂ᵧ has rank-one saturation under the stated test, since split primes alone force proportionality. Its monomial weights are all distinct, so every rational first integral is constant. The stronger reduction hypothesis in Theorem 4.1 fails at inert primes.

**[Grabowski, Corollary 4.7](https://arxiv.org/abs/2609.00974v1)**  
[Argument and source](../works/studies/on-algebraic-integrability-of-vector-fields-w-6fd2e44.md#note-sat) · [Prior notice search](notices.md#note-sat)

<a id="note-chern" name="note-chern"></a>

### Which Chern classes can vanish in a limiting Higgs bundle?

On the product of two projective lines a polystable sum of two opposite line bundles has trivial determinant and second Chern number two. Scaling the zero Higgs field cannot erase it. Check the vanishing assumption used later in §5.1.1.

**[Lam and Litt, Theorem 2.4.1](https://arxiv.org/abs/2601.07933v1)**  
[Argument and source](../works/studies/p-curvature-and-non-abelian-cohomology-dff23c9.md#note-chern) · [Prior notice search](notices.md#note-chern)

<a id="note-flags" name="note-flags"></a>

### Is the parameter space of saturated flags projective?

An inclusion of a line bundle on a curve can specialize to one with torsion in the quotient. Compactify using quotients allowing torsion, and track what saturation does to the degree.

**[Esnault and Kerz, Appendix A](https://arxiv.org/abs/2408.13910v5)**  
[Argument and source](../works/studies/a-non-abelian-version-of-deligne-s-fixed-part-8cabf6d.md#note-flags) · [Prior notice search](notices.md#note-flags)

<a id="note-iso" name="note-iso"></a>

### Are extensions unique after a finite étale base change?

A character sending a generator of ℤ to 2 restricts trivially to the projective-line fibre and remains nontrivial on every finite cover of the base. This rules out uniqueness among arbitrary extensions.

The [theorem they invoke](https://arxiv.org/abs/2408.13910v5) already imposes algebraic isomonodromy. The observation here concerns the scope of the restatement.

**[Esnault and Groechenig, Theorem 7.1(2)](https://arxiv.org/abs/2606.16873v1)**  
[Argument and source](../works/studies/the-grothendieck-katz-conjecture-for-privileg-f871e44.md#note-iso) · [Prior notice search](notices.md#note-iso)

## Proof steps and local repairs

<a id="note-scalar" name="note-scalar"></a>

### Which equation is being tested at the finite list of primes?

A nonzero scalar divisible by every tested prime can make all tested reductions trivial while the characteristic-zero residues remain irrational. Apply the test to the normalized equation as in Algorithm 3.

**[Fürnsinn and Pannier, Theorem 1.3](https://arxiv.org/abs/2510.00892v3)**  
[Argument and source](../works/studies/an-effective-version-of-kronecker-s-theorem-o-c17a0d7.md#note-scalar) · [Prior notice search](notices.md#note-scalar)

<a id="note-gauge" name="note-gauge"></a>

### Which deformations become invisible after forgetting the framing?

An infinitesimal diagonal gauge transformation absorbs a nonzero radial variation of an extension. This affects the tangent injection in the alternative proof. The first proof takes a different route.

**[Lam and Litt, §6.1.2](https://arxiv.org/abs/2601.07933v1)**  
[Argument and source](../works/studies/p-curvature-and-non-abelian-cohomology-dff23c9.md#note-gauge) · [Prior notice search](notices.md#note-gauge)

<a id="note-centre" name="note-centre"></a>

### Does finite determinant give a special-linear lift?

For the dihedral representation a reflection of order two has determinant −1. Multiplying it by a scalar while preserving the order relation cannot change that determinant. Allow the appropriate finite determinant subgroup.

**[Esnault and Kerz, Appendix B](https://arxiv.org/abs/2408.13910v5)**  
[Argument and source](../works/studies/a-non-abelian-version-of-deligne-s-fixed-part-8cabf6d.md#note-centre) · [Prior notice search](notices.md#note-centre)

<a id="note-band" name="note-band"></a>

### Which automorphism group occurs at zero Hodge parameter?

The completed divided-power group has a single point over a field. Substituting the ordinary additive group changes the stabilizer and hence the gerbe.

**[Barz, Remark 2.31 and Propositions 3.12 and 4.10](https://arxiv.org/abs/2604.20054v1)**  
[Argument and source](../works/studies/non-abelian-p-curvature-and-a-non-abelian-kat-68adca2.md#note-band) · [Prior notice search](notices.md#note-band)

## Further readings without a prior-notice search

<a id="note-regular" name="note-regular"></a>

### When does trivial analytic monodromy imply algebraic triviality?

The rank-one connection d−dx on the affine line has an entire horizontal solution exp(x). Its pole behaviour at infinity excludes an algebraic horizontal solution. Check projectivity or the relevant regularity at the boundary.

The distinction is classical for irregular connections.

**[Xu, Proposition 5](https://arxiv.org/abs/2507.22056v1)**  
[Argument and source](../works/studies/p-integrability-81a8a95.md#note-regular)

## Further passages

[More on these topics](more-connections.md) · Curvature, brackets and changes of trivialization, Monodromy and differential equations, Further passages used in the resolution proof.

---

Use `python find.py --catalogue --field connections` for the wider catalogue in this field. It includes readings whose mathematical effect or prior publication has yet to be established.
