# On the Matlis Reflexive Modules

Behruz Sadeqi

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

4 reported

## ART-75c5f92fece

**Reported** · A complete DVR has a reflexive fraction field but an infinite direct sum of cyclic torsion modules is not minimax

Example 2.7, p. 8, corrected here.

*Version*  
2026 · arXiv:2609.06297v1

**Reading or claim**

~~~~text
For a complete DVR R with uniformizer π, field K and E=K/R, K and R⊕E are minimax and Matlis reflexive. K is neither Noetherian nor Artinian. In contrast, P=⊕ₙ≥₁R/(πⁿ) and R⊕P are not minimax. This refutes Sadeqi, Example 2.7, for R=ℤₚ.
~~~~

**Evidence**

~~~~text
E is the injective hull of the residue field. Its proper submodules are the finite stages π⁻ⁿR/R (or zero), since a class of exact order πⁿ generates that entire stage. This gives the descending chain condition. The inclusions of R into K and into R⊕E have Artinian quotient E. Thus both middle modules are minimax and Krause’s complete-local criterion gives reflexivity. The ascending lattices π⁻ⁿR and descending lattices πⁿR witness the two chain failures for K. In P or R⊕P, the projection of any finitely generated submodule to P is supported in a finite initial block. The infinite tail splits off the quotient and has a strictly decreasing sequence of tails. No such quotient is Artinian.
~~~~

**Scope**  
Comparison with the cited version. A counterexample may concern one step or an interpretation of a statement.

[Source](../../SOURCES.md#src-34af52516347a1) · run:HEXAGON\_SERIES\_W\_CAMP:CAMP\_WORK/sections/11\_finite\_length\_duality:321 · line 49 · [Original passage or record](https://arxiv.org/abs/2609.06297v1)

## ART-6152af2070d

**Reported** · A Matlis-reflexive injective module whose submodules violate the maximal condition

Proposition 2.15, final equivalence, p. 11 (refuted).

*Version*  
2026 · arXiv:2609.06297v1

**Reading or claim**

~~~~text
For a complete DVR R with field K, uniformizer π and residue field k, E=K/R is injective, pure-injective and Matlis reflexive, but contains a family of nonzero submodules with no maximal member. This contradicts the final equivalence in Sadeqi, Proposition 2.15.
~~~~

**Evidence**

~~~~text
E is the injective hull of k: it is divisible, hence injective over the PID, and every nonzero cyclic submodule contains π⁻¹R/R≅k. It is Artinian since its proper submodules are the finite stages π⁻ⁿR/R. Matlis duality over the complete ring takes E to R and R to E under the canonical evaluation, so E is reflexive. The family π⁻ⁿR/R for n=1,2,… is strictly increasing. Injectivity also implies pure-injectivity.
~~~~

**Scope**  
Comparison with the cited version. A counterexample may concern one step or an interpretation of a statement.

[Source](../../SOURCES.md#src-34af52516347a1) · run:HEXAGON\_SERIES\_W\_CAMP:F09 · line 219 · [Original passage or record](https://arxiv.org/abs/2609.06297v1)

## ART-e6ba22b22f5

**Reported** · Pure-injective indecomposable modules need not be Matlis reflexive

Proposition 2.15, first sentence and attempted converse, p. 11 (refuted).

*Version*  
2026 · arXiv:2609.06297v1

**Reading or claim**

~~~~text
Let R=k[[x,y]] for a field k and K=Frac(R). The R-module K is injective and indecomposable, and it has no infinite direct sum of nonzero modules as a direct summand. Nevertheless K is not Matlis reflexive. Hence the first proposed equivalence in Sadeqi, Proposition 2.15, also fails.
~~~~

**Evidence**

~~~~text
For any nonzero ideal J⊂R and R-linear u:J→K, choose 0≠a∈J. For b∈J, a u(b)=u(ab)=b u(a), so u extends to R by multiplication by u(a)/a. Baer’s criterion gives injectivity, and therefore pure-injectivity. An endomorphism of K similarly sends b/a to (b/a)u(1). Thus End_R K=K, which has no nontrivial idempotents, so K is indecomposable. If N⊂K is finitely generated and K/N is Artinian, localization at the nonmaximal prime q=(x) makes that quotient zero: each cyclic submodule of an Artinian module over a Noetherian local ring has finite length and is killed by a power of the maximal ideal. Therefore K=N_q would be finite over the DVR R_q. The generators would have x-adic valuations bounded below, whereas K contains x⁻ᵐ for all m. This is impossible. Thus K is not minimax, so by Krause’s Proposition 6.1 it is not Matlis reflexive.
~~~~

**Scope**  
Comparison with the cited version. A counterexample may concern one step or an interpretation of a statement.

[Source](../../SOURCES.md#src-34af52516347a1) · run:HEXAGON\_SERIES\_W\_CAMP:F10 · line 220 · [Original passage or record](https://arxiv.org/abs/2609.06297v1)

## ART-1086b801eed

**Reported** · Noetherian modules need not have finite prime support even when every subquotient excludes infinite direct sums

Theorem 2.1, (3)⇒(2), p. 7.

*Version*  
2026 · arXiv:2609.06297v1

**Reading or claim**

~~~~text
In the complete Noetherian local ring R=k[[x,y]], the R-module R has no subquotient isomorphic to an infinite direct sum of nonzero modules. Its ordinary support is infinite. This refutes the support inference in the cited proof of the minimax theorem.
~~~~

**Evidence**

~~~~text
Every subquotient of a Noetherian module is Noetherian. An infinite direct sum of nonzero modules contains a strictly increasing chain of finite partial sums. Since Ann_R(R)=0, Supp_R(R)=Spec R. The ideals (x−yⁿ), n≥1, give distinct primes: substituting x=yⁿ gives quotient k[[y]] and distinguishes the remaining generators. Krause’s finite-support condition refers to maximal-ideal completion factors, of which R has just one.
~~~~

**Scope**  
Comparison with the cited version. A counterexample may concern one step or an interpretation of a statement.

[Source](../../SOURCES.md#src-34af52516347a1) · run:HEXAGON\_SERIES\_W\_CAMP:F11 · line 221 · [Original passage or record](https://arxiv.org/abs/2609.06297v1)
