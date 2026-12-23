# Philip Engel, Olivier de Gaay Fortman and Stefan Schreieder, Combinatorics and Hodge theory of degenerations of abelian varieties: A survey of the Mumford construction

Philip Engel, Olivier de Gaay Fortman, Stefan Schreieder

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## TT-C6-SF-MUMFORD-CONE-SPAN

**Documented** · cone/span indexing error

Proposition2.29, proof, printed p.19, finite-index lattice choice

*Version*  
Official arXiv2507.15695v3 PDF, revision27March2026, title30March2026; actual p.19 viewed separately by both workers on13December2026.

**Reading or claim**

~~~~text
The source asks for \(\Lambda\cap\mathbb B=\operatorname{im}\phi\), where \(\mathbb B\) is a pointed cone and \(\operatorname{im}\phi\) is a nonzero additive group.
~~~~

**Correction or proposal**

~~~~text
For a full-dimensional source cone and injective \(\phi\), use \(\Lambda\cap\operatorname{span}_{\mathbb R}\mathbb B=\operatorname{im}\phi\). The saturated span lattice is a direct summand of the ambient lattice; choose a complement and replace the span summand by \(\operatorname{im}\phi\). This gives a finite-index lattice with the required intersection. In the full-rank application take \(\Lambda=\operatorname{im}\phi\).
~~~~

**Evidence**

~~~~text
A nonzero vector \(v\) of the image group brings \(-v\) with it. Both cannot lie in a pointed cone. In the actual rank-three application the image lattice is the group of symmetric matrices with even off-diagonal entry, whereas the cone only contains the nonnegative combinations of its three basis matrices.
~~~~

**Scope**  
What still holds: The full-dimensional realization construction and Corollary2.30 are retained with the corrected lattice; the graph countermodel uses exactly that case.

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-809024026f5d50) · C6-SF-MUMFORD-CONE-SPAN

## TT-C6-SF-MUMFORD-FULL-DIMENSION

**Documented** · missing full-dimensional hypothesis

Proposition2.29, statement(1) p.18 and slicing argument p.19; Section2.4 pp.14--16 ambient-lattice conventions

*Version*  
Official arXiv2507.15695v3 PDF, revision27March2026, title30March2026; actual p.19 viewed separately by both workers on13December2026.

**Reading or claim**

~~~~text
For an arbitrary strictly convex rational polyhedral cone \(\tau\subset\mathbb R^k\), the conclusion refers to the torus-fixed point of \(Y(\tau)\), without requiring \(\dim\tau=k\).
~~~~

**Correction or proposal**

~~~~text
Add \(\dim\tau=k\) for the stated fixed-point and slicing formulation. A non-full-dimensional variant must instead retain its torus factor and a positive-dimensional closed orbit; that broader variant is not needed here.
~~~~

**Evidence**

~~~~text
Take \(k=2\), \(\tau=\{(a,0):a\geq0\}\), and \(\phi(a,b)=\operatorname{diag}(a,b)\) with \(g=2\). The image of the cone consists of semipositive matrices, so the printed hypotheses hold. Definition2.17 and equation(7) give \(Y(\tau)=\operatorname{Spec}\mathbb C[x,t,t^{-1}]=\mathbb A^1\times\mathbb G_m\), which has no point fixed by its full torus. Notation2.18 and Definition2.22 confirm the ambient-lattice convention; no implicit full-dimensional convention repairs the statement.
~~~~

**Scope**

~~~~text
What still holds: Corollary2.30 takes the full-dimensional orthant, and the graph countermodel takes \(\mathbb R_{\geq0}^3\), so both uses are unaffected.
~~~~

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-809024026f5d50) · C6-SF-MUMFORD-FULL-DIMENSION
