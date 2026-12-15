# Ara arXiv:1206.2941v2

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

17 documented

## AIR-f312-adivorder

**Documented** · Notation and indexing

Lemma 4.12, pp. 28, 31–32

*Version*  
Ara arXiv:1206.2941v2

**Reading or claim**

~~~~text
The first domain of \(L\) includes \(G\) as an extra argument. The step 3 induction uses \(S_j(u,u')\) and \(j>i+1\) after the base.
~~~~

**Correction or proposal**

~~~~text
Read \(\operatorname{Hom}_G(u' *_i u,v' *_i v)\), \(S_j(u',u)\) and \(j>i+2\) for the recursive clause.
~~~~

**Evidence**

~~~~text
There are two endpoints. The base already treats \(j=i+2\), and the previous \(C,D\) are defined only starting at \(i+2\).
~~~~

**Attribution**  
Check recorded: Writer checked against definitions and base case. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f312:adivorder

## AIR-f312-adivt

**Documented** · Wrong face

Lemma 4.12, step 1 p. 29

*Version*  
Ara arXiv:1206.2941v2

**Reading or claim**

~~~~text
The definition of \(D_j^-\) uses the source projection of \(T_j\).
~~~~

**Correction or proposal**

~~~~text
Read target. The lower-arity proof uses this correction.
~~~~

**Evidence**

~~~~text
The outgoing correction in step 3 must start at the target \((j-1)\)-face of the old cell. The source projection yields the other face in general.
~~~~

**Attribution**  
Check recorded: Writer checked TeX against step 3. Wall writer independently checked on a strict 2-groupoid. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f312:adivt

## AIR-f312-adivend

**Documented** · Endpoint cases

Lemma 4.12, step 5 p. 32 and Corollary 4.14 p. 33

*Version*  
Ara arXiv:1206.2941v2

**Reading or claim**

~~~~text
The last reflection argument invokes indices below \(n-1\). Corollary 4.14 uses \(k_1^{n-1}\) also at \(n=1\).
~~~~

**Correction or proposal**

~~~~text
Use translation in the groupoid for the final factors, and conjugation by the joining edge in dimension one. Call \(K\) the right inverse of \(L\) from \(LK=1\).
~~~~

**Evidence**

~~~~text
The very last corrections multiply at \(n-1\). For \(n=1\) an iteration from dimension one down to zero is undefined.
~~~~

**Attribution**  
Check recorded: Writer checked both endpoints. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f312:adivend

## AIR-f312-adiv

**Documented** · Proof gap

Lemma 4.12, steps 1–2 pp. 29–30

*Version*  
Ara arXiv:1206.2941v2

**Reading or claim**

~~~~text
The pairs giving \(C_j,D_j\) on two \((n-1)\)-globes are admissible once parallel.
~~~~

**Correction or proposal**

~~~~text
Construct the correction at dimension \(h=j-1\) on \(h\)-globes, then evaluate on the appropriate faces. See f312:division and OpenAI Lemma 2.2. The theorem stands.
~~~~

**Evidence**

~~~~text
The arity has height \(n-1\) while the output has dimension \(j\). For \(n=4,i=0,j=2\) the inequality \(3\le2\) is false.
~~~~

**Attribution**  
Check recorded: Writer checked TeX 2350–2416, PDF and all face dimensions. Wall writer checked the height issue and repair. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f312:adiv

## AIR-f312-acompose

**Documented** · Index error

Lemma 4.3 p. 24

*Version*  
Ara arXiv:1206.2941v2

**Reading or claim**

~~~~text
Ends of the final homotopy use composition in dimension \(n+1\).
~~~~

**Correction or proposal**

~~~~text
Use \(*^n_{n-1}\) at both ends. The homotopy still composes in dimension \(n+1\).
~~~~

**Evidence**

~~~~text
The arguments \(u,v\) and their primed versions have dimension \(n\).
~~~~

**Attribution**  
Check recorded: Writer checked types. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f312:acompose

## AIR-f312-ainv

**Documented** · Variable and dimension errors

Proposition 4.5 p. 25, final display

*Version*  
Ara arXiv:1206.2941v2

**Reading or claim**

~~~~text
The inverse comparisons end at \(x,y\) and the second uses \(f\).
~~~~

**Correction or proposal**

~~~~text
Use \(k_{n-1}(x)\), \(k_{n-1}(y)\), and \(u\) in place of \(f\). No change to theorem.
~~~~

**Evidence**

~~~~text
The preceding equations for \(\gamma_n,\delta_n\) end at units, and the given arrow is \(u\).
~~~~

**Attribution**  
Check recorded: Writer evaluated all four faces. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f312:ainv

## AIR-f312-aassoc

**Documented** · Index error

Proposition 4.5 pp. 24–25

*Version*  
Ara arXiv:1206.2941v2

**Reading or claim**

~~~~text
The opening associativity argument takes three \((n+1)\)-cells.
~~~~

**Correction or proposal**

~~~~text
Use three \(n\)-cells. The groupoid conclusion stands.
~~~~

**Evidence**

~~~~text
The arity of \(\alpha_n\) is a triple of \(n\)-globes.
~~~~

**Attribution**  
Check recorded: Writer checked TeX and PDF. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f312:aassoc

## AIR-f312-acite

**Documented** · Self-reference

Proposition 5.5 p. 36, last line

*Version*  
Ara arXiv:1206.2941v2

**Reading or claim**

~~~~text
The lower triangle commutes by Proposition 5.5.
~~~~

**Correction or proposal**

~~~~text
Cite Proposition 4.10. This removes the circular reference.
~~~~

**Evidence**

~~~~text
The triangle for restriction of groupoids is precisely Proposition 4.10 p. 27.
~~~~

**Attribution**  
Check recorded: Writer checked the two triangles. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f312:acite

## AIR-f312-aorder

**Documented** · Summand order

Proposition 7.9 p. 52, opening clause

*Version*  
Ara arXiv:1206.2941v2

**Reading or claim**

~~~~text
The composite is written \((l,l')\nabla_1\).
~~~~

**Correction or proposal**

~~~~text
Read \((l',l)\nabla_1\) as in the next display and §7.8. The argument stands.
~~~~

**Evidence**

~~~~text
The source is in summand 2 and target in summand 1.
~~~~

**Attribution**  
Check recorded: Writer checked TeX and PDF. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f312:aorder

## AIR-f312-aid

**Documented** · Too strong

Remark 5.6 p. 36

*Version*  
Ara arXiv:1206.2941v2

**Reading or claim**

~~~~text
The identity on underlying globular sets is not a morphism of models.
~~~~

**Correction or proposal**

~~~~text
Read need not be a morphism. The strict comparison span establishes the stated independence in the topological case.
~~~~

**Evidence**

~~~~text
If \(F=F'\) this is an identity. For a terminal space the operations are forced.
~~~~

**Attribution**  
Check recorded: Writer checked both special cases. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f312:aid

## AIR-f312-choice

**Documented** · Missing data

Section 2.9 p. 10, both triangles

*Version*  
Ara arXiv:1206.2941v2

**Reading or claim**

~~~~text
Uniqueness under the starting category given that the target admits fillers.
~~~~

**Correction or proposal**

~~~~text
Prescribe a specific target lift per generator and insist the functor take that value as in Maltsiniotis 1.4 p. 4. The intended free construction and later uses survive.
~~~~

**Evidence**

~~~~text
The admissible pair of source inclusions on a \(1\)-globe has no invariant filler in the tuple theory in the printed proposition.
~~~~

**Attribution**  
Check recorded: Writer checked existence versus choice and equivariance. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f312:choice

## AIR-f312-fa

**Documented** · Type error

Thm. 4.18(2)--(4), pp. 33--34

*Version*  
Ara arXiv:1206.2941v2

**Reading or claim**

~~~~text
Target groups and hom-sets printed with \(G\).
~~~~

**Correction or proposal**

~~~~text
Read \(H\) throughout those targets. The equivalence remains valid.
~~~~

**Evidence**

~~~~text
For \(f:G\to H\), \(f(u)\) is a cell of \(H\), even if cell sets are disjoint.
~~~~

**Attribution**  
Check recorded: Writer checked TeX, PDF and the functorial types. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f312:fa

## AIR-f312-fas

**Documented** · Diagram direction

Thm. 4.18, proof of (2) to (3), p. 34

*Version*  
Ara arXiv:1206.2941v2

**Reading or claim**

~~~~text
The text invokes bottom and top horizontal bijections as hypothesis and conclusion.
~~~~

**Correction or proposal**

~~~~text
Conclude the right vertical is bijective by commutativity. Delete extra closing parenthesis at lower left.
~~~~

**Evidence**

~~~~text
The horizontals both translate by an invertible class. The hypothesis gives the left vertical.
~~~~

**Attribution**  
Check recorded: Writer checked the four maps. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f312:fas

## AIR-f312-preserve

**Documented** · Missing hypothesis

§1.10 pp. 7–8

*Version*  
Ara arXiv:1206.2941v2

**Reading or claim**

~~~~text
A functor under \(\Theta_0\) automatically preserves sums if after restriction to globes the needed sums exist.
~~~~

**Correction or proposal**

~~~~text
Require the structure functor to preserve designated sums. This repairs completion and accords with the formalization.
~~~~

**Evidence**

~~~~text
The functor \(S\mapsto S_0\times S_0\) into finite sets has nine elements on two joined edges while the pushout has seven.
~~~~

**Attribution**  
Check recorded: Wall section writer supplied the example. Section writer checked the sizes and variance. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f312:preserve

## AIR-f312-aneg

**Documented** · Endpoint index

§8.1 p. 53

*Version*  
Ara arXiv:1206.2941v2

**Reading or claim**

~~~~text
The expanded formula for \(j_{n+1}\) is given following \(n\ge0\).
~~~~

**Correction or proposal**

~~~~text
Use the defining composite with empty source at \(n=0\). Use the displayed decomposition for \(n\) positive.
~~~~

**Evidence**

~~~~text
The two-summand presentation at \(n=0\) would use \(D_{-1}\) and \(S_{-2}\).
~~~~

**Attribution**  
Check recorded: Writer checked the lowest index. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f312:aneg

## AIR-f312-aunit

**Documented** · Variance

§8.1 p. 53, just before Lemma 8.2

*Version*  
Ara arXiv:1206.2941v2

**Reading or claim**

~~~~text
The unit \(k_n\) lands in \(G_{n-1}\).
~~~~

**Correction or proposal**

~~~~text
Target \(G_{n+1}\). The proof of the lemma is unchanged.
~~~~

**Evidence**

~~~~text
Restriction along \(\kappa_n:D_{n+1}\to D_n\) raises dimension.
~~~~

**Attribution**  
Check recorded: Writer checked TeX and PDF. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f312:aunit

## AIR-f312-acof

**Documented** · Missing cofibrancy

§8.1 pp. 52–53

*Version*  
Ara arXiv:1206.2941v2

**Reading or claim**

~~~~text
The functor is called fibrant and weakly contractible.
~~~~

**Correction or proposal**

~~~~text
Use the cofibrancy of §5.8 as the subsequent explanation does. The standard disks qualify.
~~~~

**Evidence**

~~~~text
Objectwise fibrancy in spaces allows the constant point, with fold from two points in degree one, not a cofibration.
~~~~

**Attribution**  
Check recorded: Writer checked §5.8 and §8.1. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f312:acof
