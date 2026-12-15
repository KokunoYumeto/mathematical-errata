# Derived algebra and crystalline cohomology

For researchers computing derived functors, using prismatic comparisons or descending through perfection.

[All fields](../README.md) · [By kind of problem](types.md) · [Earlier notices](earlier.md) · [Search the archive](../CATALOGUE.md#search)

For the cases with a [prior notice search](notices.md), we found no other notice of the same issue in the sources checked. This is a limited search.

## By application

**Differential operators and filtered cohomology**

- [Are derived differential operators on a module bounded?](#note-dg)
- [Does Hodge completion give the differential t d?](#note-dr)
- [Do graded cocycles lift to cohomology?](#note-graded)

**Frobenius and descent**

- [When do the étale and locally nilpotent parts intersect?](#note-fitting)
- [Can one use perfection as a covering object?](#note-fppf)
- [Is agreement in the first Witt coordinate sufficient for a modulo-p homotopy?](#note-lifts)

**Divided powers and enlargements**

- [Does degreewise freeness suffice to lift a map of complexes through a surjection of divided power ideals?](#art-55625b1c06e)
- [Does a small divided power control the whole divided-power filtration?](#art-0bc0de9a1b5)
- [Which special fibre does an enlargement remember?](#note-level)

## Statements and applications to check

<a id="note-dg" name="note-dg"></a>

### Are derived differential operators on a module bounded?

For the identity map of the dual numbers and the residue field as module, the cohomology is one-dimensional in every nonnegative degree. The perfectness condition in §6 excludes this example. Check it before invoking boundedness from the introduction.

**[Jeffries, Mallory, Miller, Pollitz and Quinlan-Gallego, Theorem A](https://arxiv.org/abs/2610.23778v2)**  
[Argument and source](../works/studies/dg-models-for-derived-differential-operators-7663eac.md#note-dg) · [Prior notice search](notices.md#note-dg)

<a id="art-55625b1c06e" name="art-55625b1c06e"></a>

### Does degreewise freeness suffice to lift a map of complexes through a surjection of divided power ideals?

Take a square-zero ideal with a generator u in degree −2 and du=v in degree −1. Kill v in the quotient. The image of u becomes closed, but it has no closed lift. Even the identity of this termwise free quotient cannot lift as a chain map. This tests Proposition 3.10 alone.

The argument uses the definition of a free complex on p. 6 of the fourth preprint. The distinct comparison theorem, Theorem 3.15, requires its own argument. We have not compared the [journal version](https://doi.org/10.1016/j.jalgebra.2026.06.042).

**[Caradot and Lin, Proposition 3.10, pp. 19–20](https://arxiv.org/abs/2511.22614v4)**  
[Argument and source](../works/papers/differential-graded-algebras-with-divided-pow-16f8090.md#art-55625b1c06e) · [Prior notice search](notices.md#art-55625b1c06e)

<a id="note-dr" name="note-dr"></a>

### Does Hodge completion give the differential t d?

On the affine line over ℚ the ordinary completed complex has zero H¹. Scaling the differential by t leaves all of ℚ[x] dx in H¹. A comparison that conflates the complexes changes the answer even after forgetting filtrations.

**[Antieau, Theorem 10.3](https://arxiv.org/abs/2511.14731v1)**  
[Argument and source](../works/studies/filtrations-and-cohomology-ii-the-gauss-manin-5f628dd.md#note-dr) · [Prior notice search](notices.md#note-dr)

<a id="note-fitting" name="note-fitting"></a>

### When do the étale and locally nilpotent parts intersect?

On the Artinian module ℚₚ/ℤₚ, multiplication by p is surjective and locally nilpotent. Both parts are the entire module. Finite length is enough for the decomposition.

**[Fontaine, III.1.7, Lemma 1.4 and Proposition 1.3](https://www.numdam.org/item/AST_1977__47-48__1_0.pdf)**  
[Argument and source](../works/studies/groupes-p-divisibles-sur-les-corps-locaux-2aad209.md#note-fitting) · [Prior notice search](notices.md#note-fitting)

<a id="note-graded" name="note-graded"></a>

### Do graded cocycles lift to cohomology?

For μ of order p² the graded coordinate algebra has a primitive class of degree p, while the actual algebra has no nonzero primitive. The difference matters when reading a graded cochain calculation as a cohomology computation.

**[Fontaine, I.10.5](https://www.numdam.org/item/AST_1977__47-48__1_0.pdf)**  
[Argument and source](../works/studies/groupes-p-divisibles-sur-les-corps-locaux-2aad209.md#note-graded) · [Prior notice search](notices.md#note-graded)

## Proof steps and local repairs

<a id="note-fppf" name="note-fppf"></a>

### Can one use perfection as a covering object?

An fppf neighbourhood of the origin of the affine line cannot contain compatible roots of the coordinate of every p-power order. A related infinitesimal-site argument can also fail the nilpotent-kernel test at Witt length one.

**[Grammatica, Theorem 3.2.3 and Lemma 3.3.5](https://arxiv.org/abs/2507.08568v2)**  
[Passage 1](../works/studies/some-applications-of-the-nygaard-filtration-a-0d0d686.md#note-fppf) · [Passage 2](../works/studies/some-applications-of-the-nygaard-filtration-a-0d0d686.md#note-witt) · [Prior notice search](notices.md#note-fppf)

<a id="art-0bc0de9a1b5" name="art-0bc0de9a1b5"></a>

### Does a small divided power control the whole divided-power filtration?

Even for a principal square-zero ideal, vanishing of the second divided power need not give a single integer annihilating the tail. The example varies the odd prime to rule out every proposed integer.

**[Masullo, Remark 2.2.4 and §1.2](https://arxiv.org/abs/2011.11182v1)**  
[Passage 1](../works/papers/crystalline-cohomology-over-general-bases-ef82b52.md#art-0bc0de9a1b5) · [Passage 2](../works/papers/crystalline-cohomology-over-general-bases-ef82b52.md#art-d8f3785d749) · [Prior notice search](notices.md#art-0bc0de9a1b5)

## Further readings without a prior-notice search

<a id="note-level" name="note-level"></a>

### Which special fibre does an enlargement remember?

Adjoining x raised to pᵐ divided by p introduces a coordinate that persists in the level reduction. In the weak formal example, the inverse image of the origin and the special fibre agree on points but differ by nilpotents. Check whether the argument needs an equality of schemes or just a map.

These are distinct constructions with a related distinction between a map and an identification.

**[D’Addezio, p. 14, and Zhang, Definitions 3.1 and 4.13](https://arxiv.org/abs/2606.10573v1)**  
[Passage 1](../works/studies/the-convergent-stack-5514ac1.md#note-level) · [Passage 2](../works/studies/the-monskywashnitzer-topos-fd74bfe.md#note-enlarge)

<a id="note-lifts" name="note-lifts"></a>

### Is agreement in the first Witt coordinate sufficient for a modulo-p homotopy?

The second coordinate of a multiple of p is a p-th power. For the two Frobenius lifts in this example the difference has second coordinate x in 𝔽ₚ[x]. This concerns the method of comparison.

A question about the proof, with no counterexample to the comparison theorem.

**[Ertl and Sprang, Theorem 6](https://doi.org/10.1090/bproc/38)**  
[Argument and source](../works/studies/integral-comparison-of-monskywashnitzer-and-o-792d71f.md#note-lifts)

## Further passages

[More on these topics](more-derived.md) · Actions and filtrations on divided powers, Homotopy limits and differential operators, Further passages used in the resolution proof, Cotangent complexes of quotients.

---

Use `python find.py --catalogue --field derived` for the wider catalogue in this field. It includes readings whose mathematical effect or prior publication has yet to be established.
