# Grothendieck79 (the run cites the work by this key; the record gives no title)

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented

## T4-IV100-SF-GROTH-ORBIT-EXTENSION

**Documented** · omitted passage from the coefficient orbit to the full ambient-ring target

Full fixed-vector lemma and its preceding orbit inference, physical page \\(77\\); definitions on physical pages \\(72\\)--\\(73\\) and argument on \\(76\\).

*Version*  
Supplied unpublished Montpellier manuscript, cote \\(79\\); descriptive title; composition date unassigned.

**Reading or claim**

~~~~text
The lemma asserts the full ambient condition \(a\Lambda+b\Lambda=\Lambda\) for \(a,b\in R\); the displayed integer-matrix orbit is used to reach that target.
~~~~

**Correction or proposal**

~~~~text
Ideal extension maps \(aR+bR\) to \(a\Lambda+b\Lambda\). For the target, integer representatives have gcd \(d>0\), whose image \(\delta\) is a unit. An integer determinant-one completion gives a fixed admissible basis \((p,q)\); set \((v,w)=(\delta p,\delta^{-1}q)\). Equivariance on every admissible basis and the columns of \(L(d)\) and \(U(1)L(d)\) give \(V_0+dW_0=dp+q\) and \((d+1)V_0+dW_0=d(d+1)p+q\). Subtraction gives \(\delta V_0=\delta^2p\), hence \(V_0=v\). The full proof and explicit coordinate inverses are in [bt:lem-groth-prime-image-fixed]; [bt:prop-prime-image-orbits] proves the exact ideal and localization maps.
~~~~

**Evidence**

~~~~text
The matrix orbit has coefficient condition \(aR+bR=R\). For \(R=\mathbb Z\subset\Lambda=\mathbb Q\), the pair \((2,0)\) has ambient unit ideal and integer ideal \(2\mathbb Z\). This locates the missing inference and supplies no counterexample triangle automorphism.
~~~~

**Scope**  
What still holds: Grothendieck's full fixed-vector statement is true at its stated nonzero-ring scope. The repair reaches the entire ambient target; its human ownership is unchanged.

**Attribution**  
Actual images and actor-specific earlier times are bound in SOURCE\_READ\_CANDIDATES.tsv and SOURCE\_READING\_BINDINGS.json. This packet prepares metadata only; no new source view, proof check, computation or cold reconstruction is claimed. Check events recorded: independent re-proof; targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV100-SF-GROTH-ORBIT-EXTENSION

## T4-IV100-SF-GROTH-GENERATED-GROUP

**Documented** · incorrect generated-group identification

Physical page \\(33\\), equation \\((82)\\); group argument on physical pages \\(76\\)--\\(77\\) (printed pages \\(32,75,76\\)).

*Version*  
Supplied unpublished Montpellier manuscript, cote \\(79\\); descriptive title; composition date unassigned.

**Reading or claim**

~~~~text
The displayed three integer reflections are described as generating \(\mathrm{SL}_2(\mathbb Z)\). The overwritten group-name letter on physical page \(77\) remains a separate reading qualification.
~~~~

**Correction or proposal**

~~~~text
The exact group is \(\Gamma=\mathrm{GL}_2(\mathbb Z)\). Its reduction image is \(G_R^{\pm}=\det^{-1}\{1_R,-1_R\}\), while \(\mathrm{SL}_2(\mathbb Z)\to\mathrm{SL}_2(R)\) is onto. The inclusion, determinant quotient and section \(h\mapsto D(h)=\operatorname{diag}(1,h)\) give inverse correspondences \((B,h)\mapsto BD(h)\) and \(M\mapsto(MD(\det M),\det M)\); the sign satisfies \(h^2=1\). Proposition [bt:prop-prime-image-reflections] proves the elementary lifts and all characteristic endpoints.
~~~~

**Evidence**

~~~~text
Each displayed generator has determinant \(-1\). The exact elementary words give \(U(1)=T_1T_\infty\), \(L(k)=T_0U(k)T_0\), and \(-I=(T_0T_\infty)^2\). Integer Euclidean elimination supplies every determinant-one matrix; multiplication by \(T_\infty\) supplies the determinant-minus-one matrices. Over \(\mathbb Z/5\mathbb Z\), \(\operatorname{diag}(1,2)\) lies outside the reduction image by its determinant.
~~~~

**Scope**  
What still holds: The special-linear reduction surjectivity and the primitive coefficient orbit remain true. Grothendieck's full fixed-vector conclusion is established by \[bt:lem-groth-prime-image-fixed\].

**Attribution**  
Actual images and actor-specific earlier times are bound in SOURCE\_READ\_CANDIDATES.tsv and SOURCE\_READING\_BINDINGS.json. This packet prepares metadata only; no new source view, proof check, computation or cold reconstruction is claimed. Check events recorded: independent re-proof; targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV100-SF-GROTH-GENERATED-GROUP

## T4-IV100-SF-GROTH-DETERMINANT

**Documented** · parenthetic determinant misprint

Physical page \\(77\\), bottom parenthesis (printed page \\(76\\)); earlier matrix display on the same page.

*Version*  
Supplied unpublished Montpellier manuscript, cote \\(79\\); descriptive title; composition date unassigned.

**Reading or claim**

~~~~text
The parenthesis visibly prints \(ad-cc=1\).
~~~~

**Correction or proposal**

~~~~text
Replace the equation by \(ad-bc=1\), already used in the earlier display. The B\'ezout data and completion data are inverse: \((s,t)=(d,-c)\) and \((c,d)=(-t,s)\), with \(as+bt=1\). Row and column completions are transported by \(M\mapsto M^{\mathsf T}\), whose inverse is itself.
~~~~

**Evidence**

~~~~text
For \(\Lambda=\mathbb Z\), \(a=0,b=1\), the unit-ideal condition holds. The correct completion is \(c=-1,d=0\), while the literal printed equation requires \(-c^2=1\), impossible over \(\mathbb Z\). The complete page and enlarged bottom detail were actually viewed.
~~~~

**Scope**  
What still holds: The determinant completion equivalence and the full fixed-vector statement stand with the corrected formula.

**Attribution**  
Actual images and actor-specific earlier times are bound in SOURCE\_READ\_CANDIDATES.tsv and SOURCE\_READING\_BINDINGS.json. This packet prepares metadata only; no new source view, proof check, computation or cold reconstruction is claimed. Check events recorded: targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV100-SF-GROTH-DETERMINANT
