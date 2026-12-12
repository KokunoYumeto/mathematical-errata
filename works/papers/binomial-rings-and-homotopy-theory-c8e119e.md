# Binomial rings and homotopy theory

Geoffroy Horel

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 reported

## ART-2f4628435d7

**Reported** · Failure of unrestricted realization preservation for cosimplicial rings

Section 3, Theorems 3.1 and 3.3 and external tensor/cotensor formulas; Proposition 3.6 (unrestricted strict realization assertion), Proposition 3.9 (simplicial homotopy colimits), and the distinct conditional Proposition 3.5. Author PDF pp. 5–8.

*Version*  
2024 · doi:10.1515/crelle-2024-0039; arXiv:2211.02349

**Reading or claim**

~~~~text
In the external simplicial models of cosimplicial abelian groups and cosimplicial commutative rings, with normalized quasi-isomorphisms and degreewise epimorphisms, the forgetful functor U:cRing→cAb does not preserve strict enriched geometric realizations or all simplicial homotopy colimits. Explicitly let C be constant ℤ, let A be Dold–Kan applied to ℤ in cochain degree 1, put X_s=A⊕C^s with the standard additive-bar faces and degeneracies on C^s, and let R_s=Sym(X_s). Both R and UR are Reedy cofibrant. The weight-two summand of H⁰(|UR|) is ℤ, whereas that of H⁰(U|R|) is zero, so the canonical comparison is not a quasi-isomorphism. This refutes the unrestricted assertions of Horel, Propositions 3.6 and 3.9. The conditional monadic Proposition 3.5 and the restricted binomial recognition theorem are not refuted.
~~~~

**Evidence**

~~~~text
## Diagram

Let C be the constant cosimplicial group Z, and A the Dold–Kan object whose normalized cochain complex has Z in cohomological degree 1 and zero elsewhere. Thus A^q = Z^q. Let B_s(C) = C^s be the ordinary reduced simplicial additive bar: faces omit the first or last coordinate, or add adjacent coordinates; degeneracies insert a zero coordinate. Set

X_s = A direct-sum B_s(C),     R_s = Sym(X_s).

Here Sym is the degreewise free unital commutative ring functor. In cosimplicial degree q and simplicial degree s, R_s^q is the polynomial ring Z[x_1,...,x_q,t_1,...,t_s]. All structure maps are induced by linear maps, so ordinary polynomial weight is an actual direct-sum grading of the underlying simplicial cosimplicial abelian group. Every map used below preserves that weight.

## The enriched free adjunction, without assuming Proposition 3.6

The ring-to-group forgetful functor U preserves the specified cotensors exactly. For every simplicial set K, every M in cAb and R in cRing,

Hom_cRing(Sym(M), R^K) = Hom_cAb(M, (UR)^K).

The ordinary tensor–cotensor adjunction therefore gives Sym(K tensor M) isomorphic to K tensor Sym(M). This is an ordinary Yoneda argument; no assertion that U preserves tensors or realizations is used. Because Sym also preserves ordinary colimits, it follows that

|Sym(X)|_cRing isomorphic to Sym(|X|_cAb).

The same argument supplies the simplicial enriched adjunction. Since U preserves fibrations and trivial fibrations by the stated definitions, Sym is left Quillen. Thus Sym preserves weak equivalences between cofibrant objects. These facts follow directly from the displayed definitions and do not rely on Propositions 3.6, 3.9, or 3.10.

## Cofibrancy of the diagrams in the original model

Any bounded cochain complex of free abelian groups is cofibrant: a lift against an epimorphic quasi-isomorphism reduces to acyclicity of Hom(P,K), where K is its acyclic kernel; this Hom complex is acyclic for a bounded complex P of projectives. This also applies to the zero-degree constant Z. In fact C to 0 is a cofibration: if K is a nonnegative acyclic cochain complex then its zero cycles are zero, so every map C to K is zero, giving the required lifting property.

More generally, every nonnegative cochain complex P of free abelian groups is cofibrant over Z. Its cycles Z^q(P) and boundaries B^q(P) are free. Choose splittings of the epimorphisms P^q to B^{q+1}(P). This decomposes P as the direct sum of Z^0(P) in degree zero and bounded two-term free complexes B^{q+1}(P) to Z^{q+1}(P), placed in degrees q,q+1. Direct sums of cofibrant objects are cofibrant.

For a simplicial object in an abelian category, each latching inclusion is a split inclusion, and its complement is a retract of that level (the normalized simplicial summand). Hence a levelwise cofibrant simplicial object in cAb is Reedy cofibrant. Each X_s is cofibrant. Consequently Sym(X) is Reedy cofibrant in cRing: Sym commutes with the latching colimits and preserves cofibrations. Also each (UR_s)^q is free abelian, and normalized cosimplicial groups are direct summands, hence free; the previous paragraph implies UR_s is cofibrant. Therefore UR is Reedy cofibrant in cAb as well.

Thus BOTH strict realizations in the comparison |UR| to U|R| compute their corresponding derived simplicial colimits. There is no universal-Reedy shortcut and no auxiliary injective-model claim here.

## Suspensions, including degree-zero truncation

For the constant group C=Z, the displayed external coend gives C tensor K = constant Z[pi_0(K)], since pi_0(K times Delta^q)=pi_0(K). In particular tensoring C by any simplex leaves C fixed. Thus realization of a simplicial diagram of constant groups is its ordinary colimit. Consequently |B(C)|=0 STRICTLY, and |X|=A STRICTLY. As a consistent model-category check, C to 0 is a cofibration, so the suspension span 0 left-arrow C right-arrow 0 is already cofibrant and its pushout is zero. For any cofibrant M, realization of the additive bar B(M), which is the reduced tensor of M with the simplicial circle, computes its suspension.

For A in degree one, use the acyclic free cochain disk D with Z in degrees zero and one and differential identity. The inclusion A to D is a cofibration: against an acyclic epimorphism, lifting extends the prescribed degree-one cycle by a degree-zero element; acyclicity of the kernel supplies the correction. The pushout D coproduct-over-A D is the complex Z^2 to Z in degrees zero and one, with differential (u,v) maps to u+v (a change of sign gives the equivalent difference convention). Its H^0 is Z and its H^1 vanishes. It computes the suspension of A. Consequently |B(A)| is weakly equivalent to the constant Z.

Only finite two-term complexes are used in these suspension computations; no convergence statement about an unbounded totalization is involved.

The strict equality |X|=A and the enriched free adjunction give |R|=Sym(A) strictly. Thus even preservation of weak equivalences by Sym is unnecessary for this target computation. Therefore U|R| equals USym(A). In particular H^0(U|R|) is Z, because A^0=0 and the only degree-zero polynomial is a constant.

## Explicit weight-two calculation on the other side

The ordinary polynomial weight-two summand splits naturally as

Sym^2(X_s) = Sym^2(A) direct-sum (A tensor C^s) direct-sum Sym^2(C^s).

The middle summand is exactly B_s(A), whose realization has H^0=Z by the preceding finite disk computation. The first is simplicially constant and realizes to Sym^2(A). Its degree-zero group is zero, so its H^0 is zero. The last is degreewise constant as a cosimplicial group. Tensoring a constant cosimplicial group by a connected simplex leaves it constant; its realization is its ordinary simplicial colimit, which is zero because its simplicial degree zero is zero. Alternatively its normalized simplicial complex is the two-term contractible complex Z in degree 2 mapping by minus the identity to Z in degree 1.

Additive realization preserves this direct-sum decomposition. Therefore the weight-two summand of H^0(|UR|) contains Z, whereas the weight-two summand of H^0(U|R|) is zero. The canonical comparison kills the displayed nonzero class. It cannot be a quasi-isomorphism.

For an independent finite normalization check, take A^1=Zx and A^2=Zx direct-sum Zy. The cofaces on x are y, x+y, x. Thus the normalized differential on Sym^2(A) sends x^2 to y^2-(x+y)^2+x^2=-2xy. Its complete normalized complex has Z in degrees 1,2, joined by multiplication by -2. In normalized bidegrees (simplicial degree s, cochain degree q), the mixed summand has just Z at (1,1). The constant-cosimplicial Sym^2-bar summand has Z at (2,0) mapping by -1 to Z at (1,0). All other normalized bidegrees vanish. This is a finite calculation: with total cohomological grading q-s it consists of Z[-2] to Z[-1] by an isomorphism, Z in degree 0, and Z in degrees 1,2 joined by -2. The nonnegative truncation retains exactly the extra degree-zero Z and the degree-two Z/2. This finite normalized check is corroborative; the argument above derives the realization from finite model-category suspensions and does not assume a general mixed-complex realization formula.
~~~~

**Scope**  
Comparison with the cited version. A counterexample may concern one step or an interpretation of a statement.

[Source](../../SOURCES.md#src-fe751470051e55) · run:HEXAGON\_SERIES\_II\_MOTIVES\_2:F133 · line 607 · [Original passage or record](https://arxiv.org/abs/2211.02349)
