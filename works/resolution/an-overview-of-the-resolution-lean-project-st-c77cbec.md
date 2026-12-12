# An overview of the Resolution Lean project. Statements and structure of the proofs

Anonymous resolution author

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

4 documented

## RES-EX22

**Documented** · missing hypothesis

\\S10.4, p.~84, Embedded setups and regularizing blowups, lines 2230 and 2246 respectively. Compare the introductory qualification on p.~1.

*Version*  
Supplied LaTeX transcription, 6 December 2026, revised 7 December 2026. Same passages in both versions.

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

[Source](../../SOURCES.md#src-57ce984312b429) · EX22

## RES-EX23

**Documented** · missing hypothesis

\\S10.4, p.~85, Lift existence, lines 2237 and 2253 respectively. Compare Definition~6.3.2 and the subsequent separate largeness condition in \\S6.3.1.

*Version*  
Supplied LaTeX transcription, 6 December 2026, revised 7 December 2026. Same passages in both versions.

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

[Source](../../SOURCES.md#src-57ce984312b429) · EX23

## RES-EXM7

**Documented** · false as stated

\\S6.1, p.~48, opening sentence following Theorem~A, lines 1276 and 1290 respectively, compared with the hypotheses in lines 1271 and 1285.

*Version*  
Supplied LaTeX transcription, 6 December 2026, revised 7 December 2026. Same passages in both versions.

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

[Source](../../SOURCES.md#src-57ce984312b429) · EXM7

## RES-EXM6

**Documented** · missing hypothesis

\\S6.3.2, p.~53, first sentence, lines 1391 and 1405 respectively. Compare Definition~6.3.2 on p.~52, lines 1375 and 1389, and the separate size provision after that definition.

*Version*  
Supplied LaTeX transcription, 6 December 2026, revised 7 December 2026. Same passages in both versions.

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

[Source](../../SOURCES.md#src-57ce984312b429) · EXM6
