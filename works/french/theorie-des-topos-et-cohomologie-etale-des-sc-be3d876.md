# Théorie des topos et cohomologie étale des schémas (SGA 4), tome 3

M. Artin, A. Grothendieck, J.-L. Verdier

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## SGA4-IX-1.2-III-V-COHERENT

**Documented** · error in the mathematics

Expose IX (M. Artin), 1.2 (iii) and (v), p. 3-4

*Version*  
Lecture Notes in Mathematics 305, Springer, 1973

**Reading or claim**

~~~~text
(iii) says that for a p-torsion sheaf F the group H^q(X,F) is a p-torsion group for every quasi-compact X and every q, and (v) says the same of R^q u_* F for a quasi-compact u. For q >= 1 this is false if X (or u) is only quasi-compact. Let k be separably closed, l a prime different from its characteristic, S = Spec k[x_1, x_2, ...], W the complement of the origin, X the etale S-scheme obtained by gluing two copies of S along W (quasi-compact, not quasi-separated), and F the direct sum over n >= 1 of the constant sheaves Z/l^n on the disjoint closed subsets x_1 = ... = x_(n-1) = 0, x_n = 1, extended by zero. On W the family is locally finite, because on x_j != 0 only the first j subsets are met; so H^0(W,F) is the product of the Z/l^n, while H^0(S,F) is their direct sum and H^1(S,F) = 0. By Mayer-Vietoris H^1(X,F) is the product modulo the direct sum, which is not a torsion group. The same computation over the etale neighbourhoods of the origin shows that the fibre of R^1 u_* F there is not torsion, for u: X -> S.
~~~~

**Correction or proposal**

~~~~text
Ask X (in (v), u) to be coherent, and T to be locally coherent (VI 5.3 and 5.1). For q = 0 quasi-compactness is enough.
~~~~

**Scope**  
The proof cites VI 5.3 (the reference is missing in the print, p. 4), which asks for a coherent object. The condition "locally of finite type (VI 1.1)" comes from an earlier version of Expose VI, whose number 1.1 now defines quasi-compact objects. The places in SGA 4 that use 1.2 (iii) and (v) were not checked one by one.

**Attribution**  
By hand, with every step of the counterexample written out; by its finder only (Anthropic Claude Opus 5.6 at effort max, 27 December 2026). No human has checked it.

[Source](../../SOURCES.md#src-bd692a2cd6ac04) · SGA4-IX-1.2-III-V-COHERENT · [Original passage or record](https://github.com/KokunoYumeto/sga-fr)
