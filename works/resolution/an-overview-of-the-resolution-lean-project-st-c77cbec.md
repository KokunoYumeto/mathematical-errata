# An overview of the Resolution Lean project. Statements and structure of the proofs

Anonymous resolution author

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

10 documented

## RES-OBK1

**Documented** · false as stated

\\S10.3, p.~83. Compare the definition on p.~74.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
The coefficient-transfer step asserts that every member of a stable ideal has all its flow coefficients in that same ideal.
~~~~

**Correction or proposal**

~~~~text
First pass to the integral closure, which is strictly stable and has the same normalized blowup. Then transfer coefficients and check sections on every chart transition. This is the order in Part~1a, Definition~4.10 and Theorem~4.17(1), and in the use of the formal presentation theorem in TorusReduction, lines 220--253 and 290--299.
~~~~

**Evidence**

~~~~text
Over \(\mathbf F_3\) take \(X=\mathbf A^3_{x,y,t}\), \(T=t\), \(\mathrm{GL}_2\) acting on the column \((x,y)\), the first extra torus scaling \(t\), the other acting trivially, and no translations. Use one chart with \(h=1\). The admissible ideal \(I=(x^2,y^2,t^2)\) is torus invariant and its integral closure \((x,y,t)^2\) is preserved by the flows. Each mixed product has square in \(I^2\), and lowest degree gives the reverse inclusion. Its normalized blowup is the blowup of the origin with simple crossings boundary. The shear \(x\mapsto x+yX\) gives coefficient \(2xy\notin I\) at the origin.
~~~~

**Scope**  
Used in the resolution argument · thm:c3-block-equivariant

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · OBK1

## RES-EXJ1

**Documented** · missing hypothesis

\\S10.3, p.~84, Newton uniqueness sentence.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
The summary says that arcs lift uniquely to the fitting chart. It omits the prescribed chart, extension test and coordinate conditions from the cited assertion.
~~~~

**Correction or proposal**

~~~~text
For the admissible family and exponents, fix the equations and solving columns. Require extension over the corresponding ambient chart. The unique object is a fibre arc extending to the fitting chart together with the corrections in the chosen columns, preserving parameter, residues and the remaining coordinates. See Theorem~\ref{thm:c3-chain-tube}(iv).
~~~~

**Evidence**

~~~~text
On \(x=y\) the ambient arc \((t^M,0)\) has a correction of size at most \(|t|^M\) to each of \((0,0)\) and \((t^M,t^M)\). Both determinants are units and the fitting chart is the line itself. Solving in \(x\) or in \(y\) gives the two different corrections.
~~~~

**Scope**  
Used in the resolution argument · cor:c3-jet-invariant

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · EXJ1

## RES-OBK2

**Documented** · missing hypothesis

\\S10.3, p.~84, determination by Hahn arcs in the cited declarations.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
The summary leaves out the hypotheses needed if the arcs are the parameter-centred arcs of the cited results.
~~~~

**Correction or proposal**

~~~~text
For the cited parameter-centred test assume finite type over a field, a nonzerodivisor \(T\), and a power of \(T\) in both ideals. For containment only the target needs this power. The unrestricted bounded arc reading is valid in finite type. The two formal declarations in ArcConditions, lines 9--21, have explicit hypotheses.
~~~~

**Evidence**

~~~~text
The cited arcs satisfy \(0<|y(T)|<1\). On \(k[t]\) take \(T=t\). The distinct integrally closed ideals \((t-1)\) and \((1)\) both have norm one on every such arc. If all bounded maps are allowed, evaluation at \(t=1\) distinguishes them. Also \(T=(t,0)\) in \(k[t]\times k\) cannot distinguish the unit ideal from \(k[t]\times0\) on parameter-centred arcs, even though both contain \(T\).
~~~~

**Scope**  
Used in the resolution argument · lem:c3-chain-equal

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · OBK2

## RES-EX22

**Documented** · missing hypothesis

\\S10.4, p.~84, Embedded setups and regularizing blowups. Compare the introductory qualification on p.~1.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
The prose describes the named bounded assertion as a rule \(E\mapsto J(E)\) on flat quasi-projective setups, compatible with smooth surjective setup maps of relative dimension at most \(\epsilon\).
~~~~

**Correction or proposal**

~~~~text
Retain the common index and downstairs admissibility for each comparison. That formulation suffices for both maps of the node argument. An assignment on setups alone requires an extra choice compatible across the maps. The overview on p.~1 gives the formal statement priority. The discrepancy concerns its summary alone.
~~~~

**Evidence**

~~~~text
In LogResolutionTower/RegularizingBlowups.lean, lines 23--29, for each \(\epsilon\) the data are a type \(K\), a predicate \(\operatorname{Adm}(\kappa,E)\) and \(J(\kappa,E)\). For each flat quasi-projective setup some \(\kappa\) is admissible. For a smooth surjection \(f:E^\prime\to E\) of flat setups as specified, with \(E^\prime\) quasi-projective, \(\operatorname{Adm}(\kappa,E)\) gives \(J(\kappa,E^\prime)=f^*J(\kappa,E)\). This does not identify the result with \(J(\kappa^\prime,E^\prime)\) at a separately selected admissible index. BoundedRegularizingBlowups.lean, lines 16--29, actually takes the index to be the tower constants.
~~~~

**Scope**  
Used in the resolution argument · thm:c5-jet-bounded

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · EX22

## RES-EX23

**Documented** · missing hypothesis

\\S10.4, p.~85, Lift existence. Compare Definition~6.3.2 and the subsequent separate largeness condition in \\S6.3.1.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
In describing the point lift statement, the overview specifies a perfect complete valuation ring \(O\) in characteristic \(p\) with roots of monic polynomials.
~~~~

**Correction or proposal**

~~~~text
Include seminorm realization when citing the formal assertion, with the given towers and compatible pointed data. This example refutes only the implication between conditions. Corollary~\ref{cor:c7-witt-descent} proves the lift over a smaller ring by a separate descent argument. The formal proof remains unaffected.
~~~~

**Evidence**

~~~~text
PointLiftUniqueness/Defs.lean, lines 97--128, imposes both the root and seminorm hypotheses at line 109. UntiltBalls/SeminormPointProperties.lean, lines 10--15, asks for realization in \(O\) of every bounded multiplicative ultrametric seminorm on each polynomial ring over \(\mathbb F_p\) in finitely many variables. The valuation ring of \(\overline{\mathbb F}_p((t^{\mathbb R}))\), with \(|t|=e^{-1}\), meets the root and valuation conditions by Poonen, Maximally complete fields, Corollary~4, p.~10. For every \(x\in O\) the residue lies in some \(\mathbb F_{p^d}\), so \(|x^{p^d}-x|<1\). The Gauss norm on \(\mathbb F_p[X]\) gives \(X^{p^d}-X\) norm one for every \(d>0\).
~~~~

**Scope**  
Used in the resolution argument · cor:c7-witt-descent

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · EX23

## RES-EXM7

**Documented** · false as stated

\\S6.1, p.~48, compare the hypotheses of Theorem~A with the sentence immediately following it.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
After Theorem~A the base \(A\) is said to be allowed characteristic zero or \(p^n\). Only the former can occur together with the hypotheses on \(X\).
~~~~

**Correction or proposal**

~~~~text
Before specifying \(X\) a local base of residue characteristic \(p\) can have characteristic zero or a power of \(p\). The latter case is vacuous for Theorem~A under its stated hypotheses, as the next sentence on the function field also implies. This concerns only the explanatory comment. The theorem and the reduction through a Cohen ring stand.
~~~~

**Evidence**

~~~~text
If \(\operatorname{char} A=p^n\) with \(n\ge1\), the unital structure map \(A\to\Gamma(X,\mathcal O_X)\) gives \(p^n=0\) there. Integrality of \(X\) implies reducedness of the global ring, whence \(p=0\) in it, contradicting Theorem~A. Indeed the global ring embeds in the function field. Compare LogResolutionOverDedekind/ComponentLogResolutionDefs.lean, lines 29--40, especially lines 32--33.
~~~~

**Scope**  
Used in the resolution argument · thm:c5-hf-global

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · EXM7

## RES-EXM6

**Documented** · missing hypothesis

\\S6.3.2, p.~53, first sentence. Compare Definition~6.3.2 on p.~52, and the separate size provision after that definition.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
Every untilt point of a chart agrees modulo \(\xi\) with the Teichm\"uller lift of a tilt point to which it corresponds. The valuation conditions of Definition~6.3.2 alone do not suffice.
~~~~

**Correction or proposal**

~~~~text
Require splitting of monic polynomials in \(O^\flat\), which gives sharp representatives for the coordinate values. In TeichmullerCorrespondenceSupplement.lean, lines 14--15 and 35--42, the lift prescribes Teichm\"uller values on the coordinates and the comparison takes the root and representative hypotheses. The corresponding strict version has these hypotheses in CohenRings/TiltCorrespondence/TeichmullerCorrespondence.lean, lines 60--67. The formal comparison and the application with a large algebraically closed field stand. Compare EXM1 for the strict chart in Part~2c.
~~~~

**Evidence**

~~~~text
Take \(p=2\), \(k=L(s)^{\rm perf}\) for an algebraically closed field \(L\) of characteristic two and an indeterminate \(s\), and \(O^\flat\) the valuation ring of \(k((t^{\mathbb R}))\) with \(|t|=\exp(-1)\). It is perfect and complete, has all required radii and infinite residue field. Even the separate seminorm size condition over \(\mathbf F_2\) can be retained by taking \(L\) sufficiently large and using the subfield \(L((t^{\mathbb R}))\). The chart \(S=\mathbf Z[x,y]\) with equation \(2-x\) uses the identity polynomial presentation. Set \(j(x)=[t]\), \(j(y)=1+4[s]\), \(\xi=2-[t]\). These give a distinguished chart lift. In its untilt a square root \(1+z\) of \(j(y)\) would satisfy \(z^2+2z=4[s]\). Unequal norms of \(z\) and \(2\) force one term to dominate with the wrong norm. Thus \(|z|=|2|\), so the residue of \(z/2\) solves \(Y^2+Y=s\) in \(k\). A separable root already lies in \(L(s)\) by pure inseparability. There the simple pole at infinity makes this impossible. Every sharp image is a square by perfection, excluding a Teichm\"uller representative of the coordinate \(y\).
~~~~

**Scope**  
Used in the resolution argument · thm:c3-mix-product-balls

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · EXM6

## RES-OVJ1

**Documented** · gap in a proof

\\S7.2.2, p.~57.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
The equalities of rational ranks and residue transcendence degrees in the terminal test are explained as an immediate transcendental extension \(l(T)/l\), with nested discs having no common point in \(l\).
~~~~

**Correction or proposal**

~~~~text
Retain exactly the rank equalities over \(l\). After adjoining its algebraic closure \(D\), divisibility and algebraic closedness of residues force \(D(T)/D\) immediate. Match leading value and residue to improve every approximation. The resulting nested balls over \(D\) have no common point in \(D\) and may have limiting radius zero.
~~~~

**Evidence**

~~~~text
Let \(C=\overline{\mathbb F_p(t)}\), valued over \(t\), take a Gauss variable \(y\) of new rational rank over \(\widehat C\) and a transcendental \(u\in\widehat C\) over \(C\) with \(0<|u|<|y|<1\). Take \(l=C(y^2)\), \(T=y+u\), \(K=l(T)\). The transcendence degrees are one and two, and the henselizations agree in the test. Both have relative rational rank one and residue transcendence degree zero, yet the value index is two and zero is a best approximation. Unit Gauss instead gives a residue extension of degree two.
~~~~

**Scope**  
Used in the resolution argument · thm:c3-d06-terminal

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · OVJ1

## RES-OVJ3

**Documented** · missing hypothesis

\\S7.4.2(2), pp.~60--61.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
The closed tilted subfield is described by integral elements satisfying approximation at every level.
~~~~

**Correction or proposal**

~~~~text
Specify the integral part of the subfield by that characterization. Recover the full field by inverting the sequence above \(p\), as in the article. See also \path{GoodSubfields/TiltingDatum.lean}, lines 21--35, in the \href{https://www.math.ias.edu/~bhatt/resolutions/index.html}{Lean development}.
~~~~

**Evidence**

~~~~text
A compatible sequence above \(p\) belongs by taking its roots in the algebraically closed ground. Its inverse has norm \(1/|p|>1\), so the given set cannot itself be the field.
~~~~

**Scope**  
Used in the resolution argument · thm:c3-d08-hausdorff

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · OVJ3

## RES-OVJ4

**Documented** · scope of the assertion

\\S7.4.3, last sentence, p.~61.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
The package is compared in substance to formal smoothness for valuation rings. This is informal language, with no explicit assertion of the ordinary lifting property.
~~~~

**Correction or proposal**

~~~~text
Keep the analogy and the three stated conclusions. For actual algebraic formal smoothness in finite transcendence degree \(n\) require \([\widetilde K:\widetilde K^p]=p^n\).
~~~~

**Evidence**

~~~~text
For the literal algebraic strengthening take \(C=\overline{\mathbb Q}\) with a \(p\)-adic norm and \(K=C(z)\) with the Gauss norm of \(z\) outside \(p^{\mathbb Q}\). The residue is unchanged while \(\Omega^1_{K/C}\) has dimension one. The integral differential module reduces to zero and has rank one, so cannot be projective over the local ring.
~~~~

**Scope**  
Used in the resolution argument · thm:c3-d09-package

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · OVJ4
