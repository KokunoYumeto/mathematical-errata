# John Harding, Gejza Jenca and Bert Lindenhovius, From orthoposets to orthomodular posets

John Harding, Gejza Jenča, Bert Lindenhovius

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## T5-BV-SF-0043

**Documented** · failure of the specified morphism and object assignment

Definition 5.1 and Lemma 5.2, p.6; Theorems 5.4--5.5

*Version*  
arXiv:2607.01259v1

**Reading or claim**

~~~~text
The prescribed same-set assignment \(G\) sends the stated morphism to an SOP morphism and gives the asserted functor and factorization with identity counit.
~~~~

**Correction or proposal**

~~~~text
The exact Boolean inclusion, all its operation maps and the forced set-map factorization are printed. The proposed assigned object lies outside the specified SOP/OMP target in this example.
~~~~

**Evidence**

~~~~text
For the displayed Boolean subalgebra \(B_0\subset L\), the inclusion \(j:B_0\to L\) preserves bounds, complements, meets and joins. The same set map into \(G(L)\) sends the orthogonal atoms \(a,b\), whose join in \(B_0\) is \(ab\), to a pair with no join. The equation \(\varepsilon_Lj'=j\), with the prescribed identity counit, forces \(j'=j\).
~~~~

**Scope**  
What still holds: The result concerns this assignment and this counit. The chapter makes no claim about every other assignment or adjunction.

**Attribution**  
The statement-only independence covers the concrete eighteen-element construction. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-24f6fa9c4e54bd) · BV-SF-0043

## T5-BV-SF-0042

**Documented** · orthogonal pair has no supremum in the specified construction

Definitions 2.4 and 3.1, pp.2--3; Theorem 3.2 Claim 4, Corollary 3.3 and Proposition 4.1

*Version*  
arXiv:2607.01259v1, eight pages

**Reading or claim**

~~~~text
The Boolean-subalgebra order \(X\sqsubseteq Y\) is asserted to be orthomodular with the stated preservation of Boolean joins.
~~~~

**Correction or proposal**

~~~~text
The chapter retains the complete four proof routes and their graph/Boolean-coordinate transports. The fixed-point assertion for an already proved orthomodular lattice follows from the explicitly displayed Boolean comparisons.
~~~~

**Evidence**

~~~~text
The six-vertex graph with edges \(ab,ac,ae,af,bc,be,bf,de,df,ef\) has an eighteen-element closed-set ortholattice. In its Boolean-subalgebra order, the orthogonal atoms \(a,b\) have exactly four upper bounds \(ab,abde,abdf,\Omega\), the first three pairwise incomparable.
~~~~

**Scope**  
What still holds: Proposition 4.2's exact fixed-point comparison, the direct six-element calculation and the separate split/deletion isomorphisms retain their proofs. No alternate universal object construction is asserted.

**Attribution**  
The statement-only independence covers the concrete eighteen-element construction. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. On 17 December 2026 Anthropic Claude Opus 5.5 at effort max read the LaTeX source of arXiv:2607.01259v1: the definitions, Lemma 2.5, Theorem 3.2 with Claims 1–4, Corollary 3.3 and Proposition 4.1. The proof of Claim 4 shows x ∨ y ≤ z for every ⊑-upper bound z, where a least upper bound needs x ∨ y ⊑ z. An exhaustive computation over the 18 closed sets confirmed the counterexample: ⊑ computed by Lemma 2.5(3) agrees with the generated-subalgebra test on all pairs; {a} and {b} are orthogonal in G(L), and of their ⊑-upper bounds {a, b}, {a, b, d, e}, {a, b, d, f} and Ω the first three are minimal, so they have no least upper bound; and the Boolean subalgebra {0, {a}, {b}, {a, b}, {a}′, {b}′, {a, b}′, Ω} of L is not one of G(L).

[Source](../../SOURCES.md#src-24f6fa9c4e54bd) · BV-SF-0042
