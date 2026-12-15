# Functional Analysis 1: Advanced Spectral Theory and Functional Calculus

Jochen Glück

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

12 documented

## OA7-C7-2236-05

**Documented** · object-label mismatch in an inverse bound

Corollary1.1.12 proof, first displayed norm bound on printed p.9; full corollary and proof pp.8–9.

*Version*  
Glück, J. (2026, August23 version). Functional Analysis1: Advanced Spectral Theory and Functional Calculus. University of Wuppertal, winter2022/23 lecture notes. · 2026, version of 23 August · University of Wuppertal lecture notes, winter semester 2022/23

**Reading or claim**

~~~~text
After stating that the inverse of \(1+a^{-1}(b-a)\) is its Neumann series and has a norm bound, the display bounds \(\|1+a^{-1}(b-a)\|\), without the inverse exponent.
~~~~

**Correction or proposal**

~~~~text
Insert the inverse exponent, giving \(\|(1+a^{-1}(b-a))^{-1}\|\le(1-q)^{-1}\). The Neumann representation immediately above gives this estimate by summing \(\sum_{n\ge0}q^n\). The subsequent correct formula for \(b^{-1}\) and the difference estimate remain unchanged.
~~~~

**Evidence**

~~~~text
This is not a false inequality: if \(q=\|a^{-1}\|\|b-a\|<1\) and \(\|1\|=1\), then \(\|1+a^{-1}(b-a)\|\le1+q\le(1-q)^{-1}\). It is the wrong object for the preceding claim about the inverse. For \(a=1\), \(b=1/2\) in the scalar algebra, the printed norm is \(1/2\), while the norm of the inverse under discussion is \(2\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2236-05

## OA7-C7-2236-11

**Documented** · omitted reciprocal convention for a zero algebra

Corollary1.1.12, quantitative refinement on printed p8 and proof p9, against Definition1.1.1(d) p3.

*Version*  
Glück, J. (2026, August 23 version). Functional Analysis 1: Advanced Spectral Theory and Functional Calculus. University of Wuppertal, winter 2022/23 lecture notes. · 2026, version of 23 August · University of Wuppertal lecture notes, winter semester 2022/23

**Reading or claim**

~~~~text
The corollary permits every unital Banach algebra under Definition1.1.1(d), including the zero algebra, but its quantitative refinement uses \(\|a^{-1}\|^{-1}\) without separating that case or specifying an extended reciprocal convention.
~~~~

**Correction or proposal**

~~~~text
Separate the zero algebra before the quantitative paragraph: all qualitative assertions are immediate there. State the reciprocal formulas for \(A\ne\{0\}\), where an invertible element and its inverse are nonzero and the denominator is a positive finite real number under the displayed hypothesis. An explicitly declared extended convention can also cover the zero case, but it should be stated. This is separate from the missing inverse exponent in C7-2236-05, whose printed inequality is true.
~~~~

**Evidence**

~~~~text
In the allowed algebra \(A=\{0\}\), its identity is zero and its unique element \(a=0\) is invertible with inverse zero. Thus \(\|a^{-1}\|=0\), and the displayed neighborhood condition and denominator contain the reciprocal of zero. With ordinary real arithmetic those expressions are undefined. The invertible set is nevertheless the singleton and inversion is continuous; both inverse differences and norms are zero.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2236-11

## OA7-C7-2236-02

**Documented** · local operator-composition misprint

Corollary6.1.11(a), first proof sentence, printed p.97; the typed maps and three conclusions are on the same page.

*Version*  
Glück, J. (2026, August23 version). Functional Analysis1: Advanced Spectral Theory and Functional Calculus. University of Wuppertal, winter2022/23 lecture notes. · 2026, version of 23 August · University of Wuppertal lecture notes, winter semester 2022/23

**Reading or claim**

~~~~text
For the stated maps \(X\xrightarrow{S}Y\xrightarrow{T}Z\), the proof of(a) says that \(ST\) is upper semi-Fredholm. The statement correctly uses \(TS\).
~~~~

**Correction or proposal**

~~~~text
Replace \(ST\) by \(TS\) in that single proof sentence. To check the asserted implication directly, let \((x_j)\) be bounded with \(TSx_j\) convergent. The sequence \((Sx_j)\) is bounded; the upper semi-Fredholm sequence criterion for \(T\) supplies a subsequence on which \(Sx_j\) converges. Applying the same criterion for \(S\) supplies a further subsequence on which \(x_j\) converges. Thus the criterion applies to \(TS\), as the correct statement requires. No claim is made that the theorem or its index formula is false.
~~~~

**Evidence**

~~~~text
The composable map is \(T\circ S:X\to Z\). In contrast, \(S\circ T\) generally has no domain-codomain match: \(T\) has codomain \(Z\) while \(S\) has domain \(X\). For instance \(X=\mathbb C\), \(Y=\mathbb C^2\), \(Z=\mathbb C^3\), with their coordinate embeddings, satisfies all upper semi-Fredholm hypotheses, yet \(S\circ T\) is not a typed composition.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2236-02

## OA7-C7-2236-07

**Documented** · local ambient-space notation

Example1.1.9, beginning p6 and concluding density sentence p7, with the entire preceding Theorem1.1.8 statement p6.

*Version*  
Glück, J. (2026, August 23 version). Functional Analysis 1: Advanced Spectral Theory and Functional Calculus. University of Wuppertal, winter 2022/23 lecture notes. · 2026, version of 23 August · University of Wuppertal lecture notes, winter semester 2022/23

**Reading or claim**

~~~~text
The example defines its polynomial algebra as a subalgebra of \(C(\mathbb T)\), where \(\mathbb T\) is the complex unit circle, but its final density sentence uses \(C(K)\) without explicitly setting \(K=\mathbb T\).
~~~~

**Correction or proposal**

~~~~text
Write \(C(\mathbb T)\) in the final sentence, or explicitly instantiate the preceding theorem with \(K=\mathbb T\). Then every source condition and the conclusion use the same domain. No mathematical theorem changes.
~~~~

**Evidence**

~~~~text
Every function in the example has domain \(\mathbb T\). The generic letter \(K\) belongs to the preceding theorem, whereas the example has checked the constant, conjugation and point-separation conditions specifically on \(\mathbb T\). The intended application is clear; this observation does not dispute its density conclusion.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2236-07

## OA7-C7-2236-10

**Documented** · omitted degenerate convention and proof case

Lemma6.1.15, displayed hypothesis and proof on printed pp98–99; compare Definition1.1.1 and the standard bounded-below condition.

*Version*  
Glück, J. (2026, August 23 version). Functional Analysis 1: Advanced Spectral Theory and Functional Calculus. University of Wuppertal, winter 2022/23 lecture notes. · 2026, version of 23 August · University of Wuppertal lecture notes, winter semester 2022/23

**Reading or claim**

~~~~text
The lemma allows a zero Banach domain but defines \(\gamma\) as the infimum of \(\|Sx\|\) over its unit sphere. Its proof later multiplies \(\gamma\) by a limiting norm bound and uses \(2/\gamma\).
~~~~

**Correction or proposal**

~~~~text
Handle \(X=\{0\}\) first: \(SX=TX=\{0\}\), so \(S\) and \(T\) have the same infinite defect. Use the displayed quantitative proof only for \(X\ne\{0\}\), when the nonempty unit sphere and boundedness of \(S\) make \(0<\gamma<\infty\). This is related to, but does not repeat, C7-2236-04: that record concerns the zero complement in the different Lemma6.1.16.
~~~~

**Evidence**

~~~~text
Take \(X=\{0\}\), an infinite-dimensional Banach space \(Y\), and the unique maps \(S=T=0:X\to Y\). Both maps satisfy every positive lower-bound inequality vacuously, and \(T\) has infinite defect. The unit-sphere set is empty. Its infimum is not a finite real number; under the extended-real convention it is \(+\infty\), and the displayed proof product becomes the undefined expression \(+\infty\cdot0\). The conclusion itself is immediate and true.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2236-10

## OA7-C7-2236-03

**Documented** · local initial-index defect

Lemma6.1.15, first proof paragraph, printed p.98; complete proof continues p.99.

*Version*  
Glück, J. (2026, August23 version). Functional Analysis1: Advanced Spectral Theory and Functional Calculus. University of Wuppertal, winter2022/23 lecture notes. · 2026, version of 23 August · University of Wuppertal lecture notes, winter semester 2022/23

**Reading or claim**

~~~~text
The proof requires, for each \(n\in\mathbb N_0\), a unit vector \(y_{n+1}\) at distance at least \(1-1/n\) from the span of \(TX\cup\{y_1,\ldots,y_n\}\).
~~~~

**Correction or proposal**

~~~~text
For every \(n\ge0\), require distance at least \(1-1/(n+2)\) instead. The space \(TX\) is closed with infinite codimension, and adjoining finitely many vectors preserves closedness and leaves a proper subspace. Riesz’s lemma supplies the unit vector because \(0<1-1/(n+2)<1\). These lower bounds tend to one. If the sequence is subsequently replaced by \((y_{k_j})\), its separation from \(TX\) and all preceding retained vectors is at least \(1-1/(k_j+1)\), still tending to one. Thus the limiting lower bound one in the printed contradiction is preserved, and all later estimates are unchanged.
~~~~

**Evidence**

~~~~text
At the explicitly included index \(n=0\), the displayed number \(1-1/n\) is undefined. This is an initial-index defect in the written recursive instruction; the required asymptotic separation is valid.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2236-03

## OA7-C7-2236-04

**Documented** · omitted degenerate proof case

Lemma6.1.16, first proof paragraph defining3 epsilon, printed p.99; full proof pp.99–100.

*Version*  
Glück, J. (2026, August23 version). Functional Analysis1: Advanced Spectral Theory and Functional Calculus. University of Wuppertal, winter2022/23 lecture notes. · 2026, version of 23 August · University of Wuppertal lecture notes, winter semester 2022/23

**Reading or claim**

~~~~text
The proof sets \(3\varepsilon=\inf\{\|\widetilde T\widetilde x\|:\widetilde x\in\widetilde X,\ \|\widetilde x\|=1\}>0\) after choosing a closed complement \(\widetilde X\) to \(\ker T\), without separating \(\widetilde X=\{0\}\).
~~~~

**Correction or proposal**

~~~~text
Handle \(\widetilde X=\{0\}\) first. Then \(X=\ker T\) is finite dimensional and \(T=0\). For every bounded \(S:X\to Y\), the range is finite dimensional and closed, and \(\dim\ker S\le\dim X=\dim\ker T\). If \(Y\) is finite dimensional, rank-nullity gives \(\operatorname{ind}S=\dim X-\dim Y=\operatorname{ind}T\). If \(Y\) is infinite dimensional, quotienting it by the finite-dimensional range of \(S\) leaves infinite dimension, so both indices are \(-\infty\). Any positive finite radius works. For a nonzero complement the printed infimum is finite and positive, and the rest of the proof applies.
~~~~

**Evidence**

~~~~text
The allowed operator \(T=0:\mathbb C\to\mathbb C\) is upper semi-Fredholm and has complement \(\widetilde X=\{0\}\). The defining set is empty. Its infimum is not a finite positive real number (under the extended-real convention it is \(+\infty\)), so it does not define the finite perturbation radius used in the proof. The theorem nevertheless holds.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2236-04

## OA7-C7-2236-09

**Documented** · bounded editorial misprint group

Printed pp6–7 and p9: the subalgebra paragraphs, Proposition1.1.7(b), lead-in to Theorem1.1.8, Example1.1.9, the paragraph before Proposition1.1.11, and Definition1.2.1.

*Version*  
Glück, J. (2026, August 23 version). Functional Analysis 1: Advanced Spectral Theory and Functional Calculus. University of Wuppertal, winter 2022/23 lecture notes. · 2026, version of 23 August · University of Wuppertal lecture notes, winter semester 2022/23

**Reading or claim**

~~~~text
The adjacent exposition contains several literal spelling or article slips; the exact word replacements are listed below.
~~~~

**Correction or proposal**

~~~~text
Use arbitrarily in both occurrences, subalgebra, that contains, a single article a, useful, circle, polynomials, an integer, many elements, and an algebra, respectively. All domains, hypotheses, displayed formulas and mathematical conclusions remain unchanged. The separate count and ambient-space observations are not included again in this editorial group.
~~~~

**Evidence**

~~~~text
On p6, the two intersection sentences print arbtitrarily, and the first also prints subalgbera. Proposition1.1.7(b) has the contains in place of that contains. The following lead-in repeats the article in a a and spells useful as useufal. Example1.1.9 prints cirlce. On p7 the polynomial definition prints polyomials and a integer, and the paragraph before Proposition1.1.11 has many element. Definition1.2.1 on p9 has a algebra.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2236-09

## OA7-C7-2236-08

**Documented** · local count-word misprint

Theorem1.1.8, introduction to the numbered hypotheses, printed p6.

*Version*  
Glück, J. (2026, August 23 version). Functional Analysis 1: Advanced Spectral Theory and Functional Calculus. University of Wuppertal, winter 2022/23 lecture notes. · 2026, version of 23 August · University of Wuppertal lecture notes, winter semester 2022/23

**Reading or claim**

~~~~text
The statement introduces two properties and then lists the distinct conditions numbered \((1),(2),(3)\).
~~~~

**Correction or proposal**

~~~~text
Replace the introductory count by three. Retain all three hypotheses and the conclusion exactly as printed. This is a count-word correction, not a deletion of any hypothesis or a claim that Stone–Weierstrass is false.
~~~~

**Evidence**

~~~~text
The three displayed requirements are inclusion of the constant function, invariance under conjugation, and separation of points. All three are actually present in the theorem; the numerical word in the introduction does not match that list.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2236-08

## OA7-C7-2237-01

**Documented** · local composition-label error in a displayed equality

Theorem6.1.2, last line of the complete proof, printed p.92; correct statement onp.91.

*Version*  
Glück, J. (2026, August 23 version). Functional Analysis 1: Advanced spectral theory and functional calculus. Winter2022/23 lecture notes, University of Wuppertal. · 2026, version of 23 August · University of Wuppertal lecture notes, winter semester 2022/23

**Reading or claim**

~~~~text
For maps \(X\xrightarrow{S}Y\xrightarrow{T}Z\), the final proof line ends with \(\operatorname{nul}(S)+\operatorname{nul}(T)+\operatorname{def}(ST)\). The theorem and the preceding calculation correctly concern \(TS\).
~~~~

**Correction or proposal**

~~~~text
Replace only the final \(\operatorname{def}(ST)\) by \(\operatorname{def}(TS)\). The intermediate dimension sums then give precisely the correctly stated theorem; in the example the final right side is \(1+1+2=4\). This is distinct from the already owned p.97 composition-order misprint and does not invalidate the theorem.
~~~~

**Evidence**

~~~~text
The reversal can make the final displayed equality numerically false even when both products are defined. Take \(X=Y=Z=\mathbb C^2\), \(S=E_{11}\), \(T=E_{12}\). Then \(TS=0\) while \(ST=E_{12}\). Hence the displayed left side is \(\operatorname{nul}(TS)+\operatorname{def}(S)+\operatorname{def}(T)=2+1+1=4\), whereas the printed final right side is \(1+1+1=3\). The source has already computed \(\operatorname{def}(TS)=\dim Z_4+\dim Z_5\) immediately above.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2237-01

## OA7-C7-2236-01

**Documented** · local codomain misprint

Theorem6.1.6(b), complete proof, printed p.94.

*Version*  
Glück, J. (2026, August23 version). Functional Analysis1: Advanced Spectral Theory and Functional Calculus. University of Wuppertal, winter2022/23 lecture notes. · 2026, version of 23 August · University of Wuppertal lecture notes, winter semester 2022/23

**Reading or claim**

~~~~text
The proof gives the induced map as \(\widetilde T:X/\ker T\to X\), although its original operator is \(T:X\to Y\).
~~~~

**Correction or proposal**

~~~~text
Change the target to \(Y\): \(\widetilde T(x+\ker T)=Tx\) defines an injective bounded map \(X/\ker T\to Y\), with range \(TX\). Its domain has quotient norm \(\operatorname{dist}(x,\ker T)\). Applying part(a) now gives exactly the stated lower bound and closed-range equivalence. The theorem is unchanged.
~~~~

**Evidence**

~~~~text
The induced value of \(x+\ker T\) is \(Tx\), which belongs to \(Y\). For example take \(X=\mathbb C\), \(Y=\mathbb C^2\), and \(Tz=(z,0)\). This is an injective closed-range operator within the theorem, and the prescribed output is a pair in \(Y\), not a scalar in \(X\). The proof itself correctly says that the induced map has the same range as \(T\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2236-01

## OA7-C7-2237-02

**Documented** · local limit-variable misprint

Theorem6.1.8, proof of(v) implies(i), second paragraph on printed p.96.

*Version*  
Glück, J. (2026, August 23 version). Functional Analysis 1: Advanced spectral theory and functional calculus. Winter2022/23 lecture notes, University of Wuppertal. · 2026, version of 23 August · University of Wuppertal lecture notes, winter semester 2022/23

**Reading or claim**

~~~~text
After choosing a subsequence \((y_n)\) that converges weakly to \(y\in X_1\), the proof says that \((Ty_n)\) converges weakly to \(Tx\). The variable \(x\) is not the limit just defined in this argument.
~~~~

**Correction or proposal**

~~~~text
Replace \(Tx\) by \(Ty\) in that sentence. Since the same image sequence converges in norm to zero, its weak limit is zero. Therefore \(Ty=0\); injectivity of \(T_1\) gives \(y=0\), which is precisely the conclusion needed in the printed argument. No other hypothesis or proof step changes.
~~~~

**Evidence**

~~~~text
The image limit follows by testing every \(f\in Y^*\): \(f(Ty_n)=(T^*f)(y_n)\to(T^*f)(y)=f(Ty)\). Thus the named limit must be \(Ty\). The next printed sentence already uses exactly the correct value \(T_1y=Ty=0\). This is a label inconsistency, not a purported counterexample to the reflexive-space theorem or to the contradictory sequence assumed within its proof.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2237-02
