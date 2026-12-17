# Arithmetic geometry and Galois representations

For arithmetic geometers using Selmer products, real multiplication, cycle projectors or 2-adic images.

[All fields](../README.md) · [By kind of problem](types.md) · [Earlier notices](earlier.md) · [Search the archive](../CATALOGUE.md#search)

For the cases with a [prior notice search](notices.md), we found no other notice of the same issue in the sources checked. This is a limited search.

## By application

**Counting and Galois representations**

- [Does the dual Selmer product count the prescribed fields?](#art-04)
- [Can the full level-two image occur over every number field?](#note-image)
- [Must an unramified residue extension come from a global degree-p subfield?](#art-e14)

**Endomorphisms and descent of abelian varieties**

- [Can the real multiplication order be enlarged by an isogeny of prescribed coprime degree?](#note-order)
- [Does the class number bound the minimum exponent for descent up to isogeny?](#art-29)

**Projectors and Chow groups**

- [Do the standard integral elliptic projectors remain orthogonal over a base?](#note-section)
- [Does relative symmetry force a line class into weight two?](#note-base)
- [What fails when a Jacobian cycle formula is read in Chow groups?](#note-chow)
- [What is the sign in the Poincaré pushforward?](#note-fourier)

## Statements and applications to check

<a id="art-04" name="art-04"></a>

### Does the dual Selmer product count the prescribed fields?

Over ℚ(ζ₃), requiring both coordinates to vanish at the prime above 3 gives one field. The orthogonal of the zero local condition permits nine dual classes. The distinction changes the numerical partition function.

**[Park and Park, Propositions 6.3 and 6.5](https://arxiv.org/abs/2602.19621v2)**  
[Argument and source](../works/papers/arithmetic-bf-theory-and-the-cassels-tate-pai-474593f.md#art-04) · [Prior notice search](notices.md#art-04)

<a id="note-order" name="note-order"></a>

### Can the real multiplication order be enlarged by an isogeny of prescribed coprime degree?

On a product of two elliptic curves, saturation of the period lattice at 2 has index four. Every compatible isogeny to a full-order action has degree divisible by four, even with an odd-degree compatible polarization available.

**[Seveso, Lemma A.10](https://ems.press/content/serial-article-files/43806#page=21)**  
[Argument and source](../works/studies/the-arithmetic-theory-of-local-constants-for-30c1cfc.md#note-order) · [Prior notice search](notices.md#note-order)

<a id="note-section" name="note-section"></a>

### Do the standard integral elliptic projectors remain orthogonal over a base?

An inversion twist by a double cover makes the normal line of the zero section a nontrivial two-torsion bundle. Its first Chern class appears in the product of the outer correspondences. Inverting 2 removes this obstruction.

**[Kahn, Theorem 9.8](https://arxiv.org/abs/2602.11135v2)**  
[Argument and source](../works/studies/divided-powers-on-abelian-varieties-470393e.md#note-section) · [Prior notice search](notices.md#note-section)

<a id="note-base" name="note-base"></a>

### Does relative symmetry force a line class into weight two?

Pull back O(1) from the base. Inversion fixes the class, and so does multiplication by three. Weight two would multiply it by nine. Rigidifying along the zero section removes the base contribution.

**[Kahn, Theorem 1.10(b)](https://arxiv.org/abs/2602.11135v2)**  
[Argument and source](../works/studies/divided-powers-on-abelian-varieties-470393e.md#note-base) · [Prior notice search](notices.md#note-base)

## Proof steps and local repairs

<a id="note-image" name="note-image"></a>

### Can the full level-two image occur over every number field?

Over a field containing the fourth roots of unity the cyclotomic determinant is 1 modulo 4. The full congruence group contains determinant 3 modulo 4. This still permits the scalar −I needed in the application.

**[Shnidman and Sweeting, proof of Theorem B](https://arxiv.org/abs/2612.00332v1)**  
[Argument and source](../works/studies/griffiths-non-vanishing-in-families-of-triple-cc90a3f.md#note-image) · [Prior notice search](notices.md#note-image)

## Also discussed in our public work

<a id="art-29" name="art-29"></a>

### Does the class number bound the minimum exponent for descent up to isogeny?

The Weil number 12−4√−23 gives a geometrically simple threefold over 𝔽₅₁₂. Its minimum exponent is nine, whereas the class number is three. The larger sufficient bound in Proposition 2.4 is compatible with this example.

The descent example is in [our public account of the minimum field](https://hexagonmath.org/2611.01439v2). The linked record also treats the separate simplicity criterion in Proposition 1.2.

**[Thakur, Proposition 2.9](https://arxiv.org/abs/2001.00210v1)**  
[Argument and source](../works/papers/isogenies-of-certain-abelian-varieties-over-f-71908a4.md#art-29)

## Related results already in the literature

<a id="note-chow" name="note-chow"></a>

### What fails when a Jacobian cycle formula is read in Chow groups?

In genus two, the Albanese image of Θ²−2[0] is the class of K−2c. Choosing a point c with nontorsion discrepancy makes the two cycles different even rationally.

[Usha N. Bhosle, p. 644](https://insa.nic.in/writereaddata/UpLoadedFiles/IJPAM/Vol50_2019_3_ART04.pdf#page=10) already notes the general obstruction in Chow groups. The record gives a specific pointed example.

**[Kahn, Theorem 11.8](https://arxiv.org/abs/2602.11135v2)**  
[Argument and source](../works/studies/divided-powers-on-abelian-varieties-470393e.md#note-chow)

<a id="note-fourier" name="note-fourier"></a>

### What is the sign in the Poincaré pushforward?

In dimension one the square of the normalized Poincaré divisor has degree −2. The exponential therefore pushes forward to −[0]. In general the contributing index is 2g.

Deninger and Murre, Corollary 2.22, gives the rational formula with sign (−1)ᵍ.

**[Kahn, Proposition 10.15](https://arxiv.org/abs/2602.11135v2)**  
[Argument and source](../works/studies/divided-powers-on-abelian-varieties-470393e.md#note-fourier)

<a id="art-e14" name="art-e14"></a>

### Must an unramified residue extension come from a global degree-p subfield?

A cyclic quartic extension over 𝔽₂(t) can split at the first quadratic step and be unramified of degree two at the second. Its only quadratic subfield splits at the chosen place. The argument in the earlier appendix cannot recover the local extension from that subfield.

The [published Appendix A](https://doi.org/10.1007/s00209-026-04105-5) has different contents. The earlier lemma is absent. This example does not challenge the main cyclic lifting theorem.

**[Srimathy, preprint v2, Lemma A.8](https://arxiv.org/abs/2410.21612v2)**  
[Argument and source](../works/papers/artin-schreier-witt-lifts-of-purely-inseparab-2ad9242.md#art-e14)

## Further passages

[More on these topics](more-arithmetic.md) · Trace formulas, Modularity, Galois representations and local solubility, Class field theory and special values, Further passages used in the resolution proof, Abelian varieties: de Rham cycles and lifts, Generalized matrix algebras and signs of anti-involutions, The Grothendieck-Teichmüller group: the multiplication formula of the hyperadelic gamma function, Pro-p outer Galois representations of once-punctured CM elliptic curves, Tate-Shafarevich groups of abelian schemes over higher-dimensional bases, Anabelian geometry: sections of non-proper hyperbolic curves.

---

Use `python find.py --catalogue --field arithmetic` for the wider catalogue in this field. It includes readings whose mathematical effect or prior publication has yet to be established.
