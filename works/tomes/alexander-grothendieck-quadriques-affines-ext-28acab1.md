# Alexander Grothendieck, Quadriques affines, extensions quadratiques, cote 77

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented · 2 unresolved

## T4-C19-SF-C77-POWER-TWO-SCALING

**Documented** · incorrect exponent and resulting volume scale

Cote 77, physical p. 101 / printed folio 100

*Version*  
Montpellier archival PDF, exact content SHA-256 below; individual leaf dates unassigned

**Reading or claim**

~~~~text
Following the target \(\lambda^{-3}\mu^{-2}=-1/4\), the leaf writes \(-2^{-(3\alpha+2\beta)}=-2^2\), then \(3\alpha+2\beta=-2\), with \(\mu=1/2\).
~~~~

**Correction or proposal**

~~~~text
The integer solutions are \((\alpha,\beta)=(2t,1-3t)\), \(t\in\mathbb Z\); the chosen \(\lambda=-1\) gives \(\mu=2\). The chapter proves the exact bracket, determinant-line and dual-to-primal transports and their inverses.
~~~~

**Evidence**

~~~~text
For \(\lambda=-2^\alpha\), \(\mu=2^\beta\), the bracket coefficient is \(2^{2-3\alpha-2\beta}\). Its value \(1\) requires \(3\alpha+2\beta=2\). The former choice \((\lambda,\mu)=(-1,1/2)\) gives coefficient \(16\); the displayed split pair has residual \(-15/4\).
~~~~

**Scope**

~~~~text
What still holds: The original normalization target \(\lambda^{-3}\mu^{-2}=-1/4\) and preceding bracket identity remain valid with the corrected exponent.
~~~~

**Attribution**  
No human expert review recorded. Check events recorded: targeted proof check; computation or formal certificate; independent re-proof; used and rechecked in this run. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · C19-SF-C77-POWER-TWO-SCALING

## T4-C19-SF-C77-CENTRAL-DETERMINANT

**Documented** · incorrect squared-trace sign

Cote 77, physical p. 117 / printed folio 116, equation (3)

*Version*  
Montpellier archival PDF, exact content SHA-256 below; individual leaf dates unassigned

**Reading or claim**

~~~~text
For \(u=\alpha+sI\) with \(\operatorname{tr}(\alpha)=0\), the display has \(\det(\alpha)=s^2+\det(u)\).
~~~~

**Correction or proposal**

~~~~text
Use \(\det(\alpha)=\det(u)-s^2\). The scalar shift \(u\mapsto u-sI\) has inverse \(\alpha\mapsto\alpha+sI\).
~~~~

**Evidence**

~~~~text
The determinant expansion gives \(\det(u-sI)=\det(u)-s\operatorname{tr}(u)+s^2=\det(u)-s^2\). At \(u=I,\alpha=0,s=1\), the two printed sides are \(0\) and \(2\).
~~~~

**Scope**  
What still holds: The central-shift construction and the trace-zero commutator calculation continue with the displayed corrected determinant.

**Attribution**  
No human expert review recorded. Check events recorded: targeted proof check; computation or formal certificate; independent re-proof; used and rechecked in this run. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · C19-SF-C77-CENTRAL-DETERMINANT

## T4-C19-SF-C77-DISCRIMINANT-RESIDUE

**Documented** · incorrect residue condition

Cote 77, physical p. 74 / printed folio 73; compare physical p. 59 / printed folio 58, part c)

*Version*  
Montpellier archival PDF, exact content SHA-256 below; individual leaf dates unassigned

**Reading or claim**

~~~~text
The later leaf writes the zero condition \(\gamma_R(b_0)=0\) for a prescribed discriminant \(\Delta=b^2-4c\).
~~~~

**Correction or proposal**

~~~~text
The exact existence criterion is \(\gamma_R(b_0)=q_4(\Delta)\). The chapter gives the complete solution map \((r,z)\mapsto(b+2r,c+br+r^2+z)\) and its quotient inverse with \(z\in\operatorname{Ann}_R(4)\).
~~~~

**Evidence**

~~~~text
Over \(\mathbb Z\), \(\Delta=1\) is represented by \((b,c)=(1,0)\), while \(\gamma_{\mathbb Z}(1)=1\ne0\). For \(\Delta=2\), the square-root residue is \(b_0=0\) and \(\gamma_{\mathbb Z}(0)=0\), while a representation would require \(2=4(a^2-c)\).
~~~~

**Scope**  
What still holds: The earlier congruence on physical p. 59 agrees with the repaired criterion. The squaring-lift map and the later lift expansion remain valid.

**Attribution**  
No human expert review recorded. Check events recorded: targeted proof check; computation or formal certificate; independent re-proof; used and rechecked in this run. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · C19-SF-C77-DISCRIMINANT-RESIDUE

## T4-C19-SF-C77-BOXED-MATRIX-SIGNS

**Unresolved** · incorrect final coefficient signs with one unresolved handwritten sign

Cote 77, physical p. 117 / printed folio 116, final box

*Version*  
Montpellier archival PDF, exact content SHA-256 below; individual leaf dates unassigned

**Reading or claim**

~~~~text
The two retained readings are \(F_{--}=\det C+z^2-xyz-4ab-ay^2-bx^2\) and \(F_{+-}=\det C+z^2-xyz-4ab+ay^2-bx^2\), each set equal to zero.
~~~~

**Correction or proposal**

~~~~text
Use \(\det C+z^2-xyz-4ab+ay^2+bx^2=0\). The source-centering maps and their inverses yield this identity; the residual equations give the exact changes in the two candidate expressions.
~~~~

**Evidence**

~~~~text
The exact residuals are \(F_{--}=-2ay^2-2bx^2\), \(F_{+-}=-2bx^2\). At \(U=V=I\) they are \(-16\) and \(-8\). At \(U=I,V=\operatorname{diag}(1,-1)\), both are \(8\), covering both first-sign readings.
~~~~

**Scope**  
What still holds: The trace-zero identity and the centering method remain supported. The overwritten first handwritten sign remains unresolved; both candidate boxes have explicit counterexamples.

**Attribution**  
No human expert review recorded. Check events recorded: targeted proof check; computation or formal certificate; independent re-proof; used and rechecked in this run. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · C19-SF-C77-BOXED-MATRIX-SIGNS

## T4-C19-SF-C77-FRAME-READING

**Unresolved** · retouched-sign reading uncertainty with checked coordinate transports

Cote 77, physical pp. 96–97 / printed folios 95–96

*Version*  
Montpellier archival PDF, exact content SHA-256 below; individual leaf dates unassigned

**Reading or claim**

~~~~text
The first frame equation has a visibly retouched sign. The retained conventions are \(x\prime=ax+by\) and \(x\prime=ax-\widehat b y\).
~~~~

**Correction or proposal**

~~~~text
Both coefficient conventions and their inverse basis maps are printed. The glyph remains unresolved, with both exact mathematical readings retained.
~~~~

**Evidence**

~~~~text
The involution \((a,b,c,d)\mapsto(a,-b,c,d)\) gives \(\widehat b=-b\) and has itself as inverse. It transports \(ac+bd=0\) to \(ac-\widehat b d=0\) and \((c,d)=\lambda(-b,a)\) to \((c,d)=\lambda(\widehat b,a)\), preserving the normalized-area factor.
~~~~

**Scope**  
What still holds: The equal-norm orthogonal-frame classification, quadratic-unit action and normalized-area condition are proved through the displayed coefficient involution. No unique paleographic reading is asserted.

**Attribution**  
No human expert review recorded. Check events recorded: targeted proof check; computation or formal certificate; independent re-proof; used and rechecked in this run. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · C19-SF-C77-FRAME-READING
