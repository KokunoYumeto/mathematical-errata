# Theory of Operator Algebras III

Masamichi Takesaki

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

8 reported

## OA-S42

**Reported** · Source reading

A subgroup section must intertwine left translations · p. 63

*Version*  
2003

**Reading or claim**

~~~~text
A subgroup section must intertwine left translations
~~~~

**Evidence**

~~~~text
Takesaki III, XIII.§4, Example 4.4(iii), p. 63. Let H be a closed subgroup and let τ select a representative of each right coset Hs. Write φ(s)=sτ(Hs)⁻¹. For h∈H, the cosets Hhs and Hs coincide, so φ(hs)=hφ(s). The displayed identity that omits h on the right fails already for G=H a nontrivial two-element group, s=e and τ(H)=e. Then φ(h)=h while φ(e)=e. The corrected formula gives the translation equivariance needed in the next line of the proof. The subgroup theorem is retained. The section argument printed there is given for the separable case; the separate general argument in the reference uses a continuous cutoff.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S42 · [Original passage or record](https://doi.org/10.1007/978-3-662-10453-8)

## OA-S97

**Reported** · Source reading

Fourier coefficients of a positive rotation · printed page 7

*Version*  
2003

**Reading or claim**

~~~~text
Fourier coefficients of a positive rotation
~~~~

**Evidence**

~~~~text
Takesaki III, edition, XIII.§1, printed page 7, Example of (ii) immediately after Theorem 1.7. The displayed map rotates the circle positively by angle 2πθ and the nth coefficient of f pairs with ω⁻ⁿ. Normalized Haar invariance and ζ=e^{2πiθ}ω give
(f∘T)ₙ=∫(e^{−2πiθ}ζ)⁻ⁿf(ζ)dμ(ζ)=e^{2πinθ}fₙ.
The text gives the reciprocal factor. For n=1 and f(ω)=ω the actual coefficient is e^{2πiθ}, distinct from e^{−2πiθ} since θ is irrational. Vanishing of the nonconstant coefficients for invariant f and the stated ergodicity are unaffected.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S97 · [Original passage or record](https://doi.org/10.1007/978-3-662-10453-8)

## OA-S10

**Reported** · Source reading

Ordered partial tensors need not have absolutely summable overlap defects · p. 85

*Version*  
2003

**Reading or claim**

~~~~text
Ordered partial tensors need not have absolutely summable overlap defects
~~~~

**Evidence**

~~~~text
Takesaki (2003), III, XIV.1, the pointed inductive-limit construction on p. 85 and Lemma 1.7 with its complete proof on pp. 86–87. No positivity or phase-normalization hypothesis on the vectors is present.

The lemma's absolute-overlap condition is sufficient, but it is not necessary for convergence of the ordered partial tensors. To see the distinction with the least additional structure, take every factor to be the one-dimensional space, every reference vector to be1, and
\[
\eta_n=\exp(i(-1)^n/n).
\]
The product of the vector norms is identically1. The partial tensor at stage \(N\) is the scalar \(\exp(i\sum_{n=1}^N(-1)^n/n)\) times the reference vector. The alternating series converges, so these ordered tensors converge in norm. On the other hand,
\[
|1-\eta_n|=2\sin(1/(2n))\geq 2/(\pi n),
\]
and the absolute-overlap series diverges. Conjugating the overlaps according to the inner-product convention does not change this calculation. The invalid step on p. 86 infers absolute convergence from a nonzero ordered scalar-product limit. An unordered finite-subset product would impose a different condition; it is not the sequence defined in this lemma.

There is an exact replacement using the Cauchy identity printed on p. 87. Put \(p_n=\prod_{k=1}^n\|\eta_k\|\), and retain the assumption \(p_n\to p\in(0,\infty)\). For \(m>n\), that identity is
\[
\|\bar\eta_m-\bar\eta_n\|^2
=p_n^2\left[(p_m/p_n)^2+1-2\operatorname{Re}
\prod_{k=n+1}^m\langle\eta_k,\xi_k\rangle\right].
\]
Thus ordered convergence is equivalent to the real part of every sufficiently late overlap tail tending uniformly to1 as \(m>n\to\infty\). Indeed, \(p_n\) is bounded away from zero eventually and \(p_m/p_n\to1\) uniformly on such tails; the displayed equality then makes this condition equivalent to the norm-Cauchy condition. Completeness gives convergence. Absolute summability implies this uniform tail condition by the elementary product estimate, so the valid sufficient direction is retained. The corrected criterion and the conditional-phase example are treated explicitly in the manuscript's infinite-tensor rows; the false necessity direction is not used.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S10 · [Original passage or record](https://doi.org/10.1007/978-3-662-10453-8)

## OA-S27

**Reported** · Source reading

The Reiter and Følner proofs require precise simultaneous and intermediate scopes · pp. 65–66

*Version*  
2003

**Reading or claim**

~~~~text
The Reiter and Følner proofs require precise simultaneous and intermediate scopes
~~~~

**Evidence**

~~~~text
Takesaki (2003), Volume III, XIII.§4, Proposition 4.5, pp. 65–66, and Theorem 4.7, pp. 68–70. Three distinct issues should not be conflated.

First, Proposition 4.5 calls its list four conditions but enumerates five. The five implications are retained. In its compact-uniform smoothing step, the chosen index must make both the finitely many translated-kernel errors and the additional error \(\|h*g_i-g_i\|_1\) smaller than the prescribed third of the tolerance. The premise permits that simultaneous choice. The accepted proof explicitly includes \(h\) in the finite family.

Second, the weighted-level argument on p. 69 first obtains a large set \(K_\delta\) of good translations. The displayed intermediate condition (FC*) then incorrectly writes its translation inequality for all \(s\in K\). At that intermediate stage it should say \(s\in K_\delta\). Page 70 uses precisely this smaller good set and a positive-overlap argument to obtain all required translations. The accepted proof retains that complete upgrade.

Third, (FC*) is literally impossible for a Haar-null compact \(K\), because it also requires
\[
|K_\delta|>(1-\delta)|K|,\qquad K_\delta\subseteq K.
\]
If \(|K|=0\), its left side is zero and the strict inequality fails, even for the empty compact set. Thus the unqualified displayed assertion is not valid for every compact \(K\). The repair is to enlarge the original compact translation set to a compact set of positive finite Haar measure before applying this intermediate argument. Page 70 explicitly starts with a positive-measure compact set; the accepted target already makes the enlargement \(C\subseteq D\), \(0<\mu(D)<\infty\).

The Fourier-algebra norm identity at the top of p. 68 has its square in the printed text. No missing-square error is asserted there.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S27 · [Original passage or record](https://doi.org/10.1007/978-3-662-10453-8)

## OA-S43

**Reported** · Source reading

The compact set acts on the point in the separation argument · printed p. 12

*Version*  
2003

**Reading or claim**

~~~~text
The compact set acts on the point in the separation argument
~~~~

**Evidence**

~~~~text
Takesaki III, XIII.§1, Exercise 5(b), printed p. 12, following the hypotheses on p. 11 and Definition 1.3 on p. 4. Let K be a compact subset of the acting group avoiding its identity, and choose a point ω with trivial stabilizer. The disjoint open neighbourhoods in the transformation space separate ω from Kω. Thus the neighbourhood V contains Kω. Writing K⊂V mixes subsets of two different spaces. For each g in K, choose a group neighbourhood V_g and a point neighbourhood U_g with V_g U_g⊂V. From finitely many V_g covering K, take the intersection of the corresponding U_g and the neighbourhood U of ω disjoint from V. This yields U₀∩KU₀=∅. The left-translation action of ℝ on a separately labelled copy of ℝ makes the distinction between an element of K and a point of Kω explicit.

The exercise assumes a finite quasi-invariant Borel measure on p. 11. A more general project statement concerning an action on L∞ must supply nonsingularity to preserve null-set equivalence classes. The wider statement and the printed hypothesis have been distinguished; the book did not omit that hypothesis.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S43 · [Original passage or record](https://doi.org/10.1007/978-3-662-10453-8)

## OA-S26

**Reported** · Source reading

The subgroup cross-section map is equivariant, not invariant · p. 63

*Version*  
2003

**Reading or claim**

~~~~text
The subgroup cross-section map is equivariant, not invariant
~~~~

**Evidence**

~~~~text
Takesaki (2003), Volume III, XIII.§4, Example4.4(iii), p. 63. For the quotient \(\pi:G\to H\backslash G\) and its Borel section \(\tau\), the map is
\[
\phi(s)=s\tau(\pi(s))^{-1}.
\]
The printed identity omits the factor \(h\) on its right. Since \(\pi(hs)=\pi(s)\), direct substitution instead gives
\[
\phi(hs)=h\phi(s).
\]
For a concrete counterexample to the printed invariant identity, take the two-element discrete group \(G=H=\{e,a\}\), with \(\tau(H)=e\). Then \(\phi(s)=s\), so \(\phi(ae)=a\ne e=\phi(e)\). All measurability and topological hypotheses of that example hold.

The corrected equivariance is precisely what yields the following intertwining identity for pullback and left translations. This local correction does not refute closed-subgroup amenability. The accepted Reiter and Følner proofs do not use the erroneous invariant identity.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S26 · [Original passage or record](https://doi.org/10.1007/978-3-662-10453-8)

## OA-S14

**Reported** · Source reading

Two products in the innerness criterion · pp. 89–90

*Version*  
2003

**Reading or claim**

~~~~text
Two products in the innerness criterion
~~~~

**Evidence**

~~~~text
Takesaki (2003), Vol.III, XIV.§1, Theorem 1.13, pp. 89–90.

The criterion itself is valid: for state-preserving factor automorphisms implemented by local unitaries, the tensor-product automorphism is inner exactly when the local automorphisms are inner and \(\sum_n(1-|\omega_n(u_n)|)<\infty\). Two formulas on p. 90 must be corrected when following its proof.

In the necessity argument, after choosing a local tensor \(a=a_1\otimes\cdots\otimes a_m\) with \(\omega(ua)\ne0\), the second factor in the displayed formula for \(\omega(ua)\) is
\[
\prod_{k=m+1}^{n}\omega_k(u_k),
\]
not the printed product from \(n+1\) to \(m\). The ensuing upper bound and convergence argument use precisely this tail product.

In the sufficiency argument, normalize \(\omega_j(u_j)\geq0\). The norm calculation for \(v_n=u_1\cdots u_n\), a local vector \(x\xi_\omega\), and sufficiently large \(m<n\), gives the bound
\[
\|(v_n-v_m)x\xi_\omega\|^2
\leq 2\|x\xi_\omega\|^2
\left(1-\prod_{j=m+1}^{n}\omega_j(u_j)\right).
\]
The printed last expression has a sum in place of this product. Taking every \(u_j=1\) and a tail containing at least two indices would make that printed upper bound negative. The product version follows from the immediately preceding squared norm and tends uniformly to zero on tails by summability of the nonnegative overlap defects. Applying the same argument to the adjoints gives a unitary strong limit implementing the automorphism. The diagonal examples use the valid criterion and their own complete scalar estimates.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S14 · [Original passage or record](https://doi.org/10.1007/978-3-662-10453-8)

## OA-S79

**Reported** · Source reading

XIII §1, example (iv) preceding Lemma 1.8

*Version*  
2003

**Reading or claim**

~~~~text
Sigma-finiteness of the comparison invariant measure
~~~~

**Evidence**

~~~~text
The proportionality of equivalent invariant measures needs the competing measure to be σ-finite, as in the measured-space and Radon–Nikodym setting of this section. Given an equivalent σ-finite ν and a subgroup H preserving μ and fixing only constants, the strictly positive finite derivative q=dν/dμ is H-invariant as a class. Apply ergodicity to q/(1+q) to get q=c with 0<c<∞.

Under an unrestricted reading, on any nonzero σ-finite base declare a set to have mass zero if μ-null and infinity otherwise. This is countably additive, equivalent, and invariant under every nonsingular transformation, even if some group element fails to preserve μ. Its finite sets are all μ-null, so it is not σ-finite and is never a finite scalar multiple of μ. Its integration weight is infinite on every nonzero positive class by taking a positive level set, so it cannot supply a semifinite trace. Thus the example concerns the quantifier in the standalone lemma and leaves the intended weight argument under its measured hypotheses intact. Compared the standing σ-finite standard action pp. 1–2, invariant-set and fixed-class terminology p. 4, type criteria p. 7, and affine example immediately preceding Lemma 1.8.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S79 · [Original passage or record](https://doi.org/10.1007/978-3-662-10453-8)
