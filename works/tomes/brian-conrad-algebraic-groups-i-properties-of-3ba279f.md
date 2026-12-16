# Brian Conrad, Algebraic Groups I. Properties of orthogonal groups

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

14 documented

## T4-C20-SF-CONRAD-ISOTROPIC-ORBIT

**Documented** · orbit-space correction with complete stabilizer replacement

Corollary 2.4 proof, physical/printed pp. 5–6, quadric and orbit through e\_2

*Version*  
Undated 14-page Stanford author handout; inspected bytes have PDF metadata 2017-06-22 15:09:22 -0700; metadata is not asserted as a publication date; accessed 2026-12-12.

**Reading or claim**

~~~~text
The proof declares \(q=1\) while taking the orbit through the basis vector \(e_2\), whose quadratic value is \(0\).
~~~~

**Correction or proposal**

~~~~text
Use the punctured isotropic cone with the displayed \(W\rtimes\mathrm O(Q)\) stabilizer. The local proof supplies hyperbolic-plane transitivity, tangent surjectivity, and the induction on components before taking the Dickson kernel.
~~~~

**Evidence**

~~~~text
The punctured cone is \(H_0^\times=\{q=0\}\setminus\{0\}\). Over an algebraically closed field, in even rank \(n\ge4\), polar rank excludes a product of two linear factors; its nonzero points are smooth. For \(q(a,b,w)=ab+Q(w)\), its indicated stabilizer has maps \(g_{h,v}(a,b,w)=(a,b-aQ(v)-B_Q(v,hw),av+hw)\), law \((h,v)(h{}^{\prime},v{}^{\prime})=(hh{}^{\prime},v+hv{}^{\prime})\), and inverse \((h^{-1},-h^{-1}v)\). Quotient and row extraction recover \(h,v\) inversely.
~~~~

**Scope**

~~~~text
What still holds: The even-rank connectedness statement survives; the later odd-rank \(q=1\) orbit based at \(e_0\) on p. 8 is unchanged. Conrad’s published account, Reductive group schemes (Autour des schémas en groupes I, Panoramas et Synthèses 42–43, Société Mathématique de France, 2014; pages as in the author’s copy on his web page), Appendix C, has it right: the proof of Proposition C.3.1 (pp. 318–319) takes the orbit through e_1 + e_2, a point of {q = 1}. Read on the page images (16 December 2026), the handout’s step is an error in its proof; the conclusion holds.
~~~~

**Attribution**

~~~~text
Stabilizer and inverse maps over arbitrary commutative rings; transitivity/connectedness over algebraically closed fields, even \(n\ge4\). Numerical and scheme-smoothness dependencies are stated. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. On 16 December 2026 Anthropic Claude Opus 5.5 at effort max read the passage on images of the pages of the handout (14 pp., the file whose PDF metadata date is 22 June 2017), and compared it with Conrad’s published account.
~~~~

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · C20-SF-CONRAD-ISOTROPIC-ORBIT

## T4-C20-SF-CONRAD-EXTERIOR-SQUARE

**Documented** · integral quadratic refinement and value-line repair

Example 5.5, physical/printed p. 13, and Example 5.6, p. 14, exterior-product expression

*Version*  
Undated 14-page Stanford author handout; inspected bytes have PDF metadata 2017-06-22 15:09:22 -0700; metadata is not asserted as a publication date; accessed 2026-12-12.

**Reading or claim**

~~~~text
The bilinear exterior pairing \((\omega,\eta)\mapsto\omega\wedge\eta\) is presented as a quadratic form in the six-dimensional construction.
~~~~

**Correction or proposal**

~~~~text
Use the primitive quadratic refinement and its rank-five restriction. Supply the argument/value-line pair \((\psi,-1)\), the characteristic-\(2\) polar comparison, the induced \(\mathrm{SL}_4\) and \(\mathrm{Sp}_4\) actions, and the scalar \(\mu_2\) kernel computations over arbitrary rings. The polar-preserving transvection over \(\mathbf F_2\) changes \(Q\), exhibiting an additional point of the larger group through its explicit inclusion.
~~~~

**Evidence**

~~~~text
For bivector coordinates \((a,b,c,d,e,f)\), the primitive form \(Q=af-be+cd\) has polarization \(u\wedge v\) and diagonal pairing \(2Q\). Integrally, \(Q((\Lambda^2g)u)=\det(g)Q(u)\); this was checked in all sixteen matrix entries. On \(W=\{f=-a\}\), \(Q_W=-a^2-be+cd\), and \(\psi(a,b,c,d,e)=(a,b,e,c,-d)\) gives \(Q_W=-q_5\psi\), with the displayed inverse. The polar determinants are \(-1\) in rank six and \(-2\) in rank five.
~~~~

**Scope**

~~~~text
What still holds: The local orthogonal representations, ordinary rank-five form, and \(\mu_2\) kernel calculations survive. The source’s global quotient-isomorphism conclusions continue to use explicitly named representability, smoothness and fiber-to-global dependencies. Conrad’s published account, Reductive group schemes (Autour des schémas en groupes I, Panoramas et Synthèses 42–43, Société Mathématique de France, 2014; pages as in the author’s copy on his web page), Appendix C, has it right: Example C.6.5 (p. 363) takes q(ω) = ½(ω ∧ ω), over bases that are Z_(2)-flat at the points of residue characteristic 2.
~~~~

**Attribution**  
Integral naturality/polarization, explicit rank-six and rank-five coordinate maps, characteristic-two value control, and both exterior-action kernels over all commutative rings. No new proof of all the global group-scheme quotient criteria is claimed. Check events recorded: targeted proof check; computation or formal certificate. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. On 16 December 2026 Anthropic Claude Opus 5.5 at effort max read the passage on images of the pages of the handout (14 pp., the file whose PDF metadata date is 22 June 2017), and compared it with Conrad’s published account.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · C20-SF-CONRAD-EXTERIOR-SQUARE

## T4-C20-SF-CONRAD-NORMAL-FORM

**Documented** · statement/proof convention qualification; fixed-value-line parity correction

Lemma 1.3, final sentence, physical/printed p. 1; proof p. 2; compare coefficient-line definition p. 1

*Version*  
Undated 14-page Stanford author handout; inspected bytes have PDF metadata 2017-06-22 15:09:22 -0700; metadata is not asserted as a publication date; accessed 2026-12-12.

**Reading or claim**

~~~~text
The final clause of Lemma 1.3 assigns the additional étale assertion to odd rank, while its proof extracts a square root of the residual odd-rank unit.
~~~~

**Correction or proposal**

~~~~text
With the value line fixed, retain the even-rank étale normal form and the odd form \(ux_0^2+\sum x_i y_i\). Adjoining \(b^2=u\) gives the displayed fppf isometry, étale where \(2\) is invertible. For varying value lines, the pair \((x_0,x_i,y_i)\mapsto(x_0,u^{-1}x_i,y_i)\), \(\ell=u^{-1}\), has the inverse obtained with \(u\). The fixed-line functor is exactly the fiber \(b=1\) of the pair functor.
~~~~

**Evidence**

~~~~text
For \(K=\mathbf F_2(t)\) and \(q_t=tx^2\), fixed-value-line isometries from \(x^2\) form \(\operatorname{Spec}K[a,a^{-1}]/(ta^2-1)\). The inverse coordinate pair \(b=a^{-1}\), \(a=b^{-1}\) identifies it with \(\operatorname{Spec}K[b]/(b^2-t)\). The valuation of \(t\) proves that this is a nontrivial purely inseparable quadratic extension, so an étale cover has no such point. Allowing a value-line map gives \(\operatorname{Spec}K[a^{\pm1},b^{\pm1}]/(b-ta^2)\), with inverse maps \(a\mapsto(a,ta^2)\) and coordinate projection; the point \((1,t)\) exists over \(K\).
~~~~

**Scope**  
What still holds: The all-rank fppf normal form, the even-rank étale form, and the odd-rank form retaining a unit agree with the source proof. The line-varying interpretation is qualified explicitly rather than refuted. Conrad’s published account, Reductive group schemes (Autour des schémas en groupes I, Panoramas et Synthèses 42–43, Société Mathématique de France, 2014; pages as in the author’s copy on his web page), Appendix C, has it right: Lemma C.2.1 (p. 309) gives the étale form when n is even or 2 is a unit. Read on the page images (16 December 2026), the handout’s clause is a slip: as printed it is false, since t·x² over F\_2(t) needs a square root of t, which no étale extension supplies.

**Attribution**  
Fixed-line counterexample, line-varying parameter schemes and inverse maps, hyperbolic splitting, and typed even-Clifford rescaling were checked. The supplied French Deligne XII §§1.1–1.5 was read; no new inspection of an original SGA scan is claimed. Check events recorded: targeted proof check; computation or formal certificate. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. On 16 December 2026 Anthropic Claude Opus 5.5 at effort max read the passage on images of the pages of the handout (14 pp., the file whose PDF metadata date is 22 June 2017), and compared it with Conrad’s published account.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · C20-SF-CONRAD-NORMAL-FORM

## T4-C20-SF-CONRAD-CONTRACTION

**Documented** · contraction-index typo with integral repair

Lemma 1.4 proof, contraction display, physical/printed p. 2

*Version*  
Undated 14-page Stanford author handout; inspected bytes have PDF metadata 2017-06-22 15:09:22 -0700; metadata is not asserted as a publication date; accessed 2026-12-12.

**Reading or claim**

~~~~text
The contraction display sums over \(i\) and deletes its \(i\)-th factor, while the coefficient contains an unbound \(w_j\).
~~~~

**Correction or proposal**

~~~~text
Replace the coefficient by \(B_q(w_i,w{}^{\prime})\). The local proof supplies the derivation, square-zero and Clifford identities, then the split representation via occupancy projectors and matrix units. Equal finite ranks give the inverse algebra identification.
~~~~

**Evidence**

~~~~text
The exterior derivation characterized by \(\iota_\lambda(w)=\lambda(w)\) is \(\iota_\lambda(w_1\wedge\cdots\wedge w_r)=\sum_i(-1)^{i-1}\lambda(w_i)w_1\wedge\cdots\wedge\widehat{w_i}\wedge\cdots\wedge w_r\). It annihilates the exterior relation from \(w\otimes w\); double deletions cancel integrally, and \(\iota_\lambda\varepsilon_w+\varepsilon_w\iota_\lambda=\lambda(w)\operatorname{id}\). A dual-basis calculation over \(\mathbf Z^2\) distinguishes this operator from the fixed-index reading.
~~~~

**Scope**  
What still holds: The split Clifford action and its even parity-block center calculation survive with the corrected contraction. Global local-form/descent dependencies remain explicit. Read on the page images (16 December 2026), this is a misprint.

**Attribution**  
All commutative rings; the full local algebra-generation argument is written, including characteristic two. No separate proof of every global Clifford-center assertion is claimed. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. On 16 December 2026 Anthropic Claude Opus 5.5 at effort max read the passage on images of the pages of the handout (14 pp., the file whose PDF metadata date is 22 June 2017).

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · C20-SF-CONRAD-CONTRACTION

## T4-C20-SF-CONRAD-AMBIENT-DIFFERENTIALS

**Documented** · ambient-cotangent-space correction

Lemma 2.1 proof, physical/printed p. 4, differential display

*Version*  
Undated 14-page Stanford author handout; inspected bytes have PDF metadata 2017-06-22 15:09:22 -0700; metadata is not asserted as a publication date; accessed 2026-12-12.

**Reading or claim**

~~~~text
The independence test puts \(df_j\) in the cotangent space of \(G{}^{\prime}\), although each defining \(f_j\) restricts to zero on \(G{}^{\prime}\).
~~~~

**Correction or proposal**

~~~~text
Put \(df_j\) in \(\Omega_{G/S}\otimes k(x)\), and retain the explicit quotient to \(\Omega_{G{}^{\prime}/S}\otimes k(x)\). The source tangent-dimension calculation supplies smooth fibers; ambient differential independence is the input to the cited Jacobian criterion.
~~~~

**Evidence**

~~~~text
The conormal sequence is \(I/I^2\to\Omega_{G/S}|_{G{}^{\prime}}\to\Omega_{G{}^{\prime}/S}\to0\), with \([f]\mapsto df\). For \(G=\mathbf A^1_k\), \(G{}^{\prime}=\{0\}\), and \(f=t\), the ambient \(dt\) is nonzero and its quotient image is zero. The first map carries the defining equations.
~~~~

**Scope**  
What still holds: Lemma 2.1’s conclusion survives under its stated hypotheses, with the ambient cotangent space repaired. Read on the page images (16 December 2026), this is a misprint.

**Attribution**  
Conormal map, elementary counterexample, and the exact location of the smoothness criterion checked; no new general proof of the referenced Jacobian theorem. Retained dependencies: BLR §2.2 Proposition 7 or the corresponding Jacobian smoothness criterion, and the source’s tangent-dimension hypotheses. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. On 16 December 2026 Anthropic Claude Opus 5.5 at effort max read the passage on images of the pages of the handout (14 pp., the file whose PDF metadata date is 22 June 2017).

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · C20-SF-CONRAD-AMBIENT-DIFFERENTIALS

## T4-C20-SF-CONRAD-COORDINATE-INDEX

**Documented** · lower-index typo; explicit preservation of correct source dimension count

Proposition 2.3 proof, physical/printed p. 5, first reindexed q sum and following linear-equation count

*Version*  
Undated 14-page Stanford author handout; inspected bytes have PDF metadata 2017-06-22 15:09:22 -0700; metadata is not asserted as a publication date; accessed 2026-12-12.

**Reading or claim**

~~~~text
The reindexed quadratic sum begins at \(i=0\) although the coordinates are numbered \(1,\ldots,2m\). The later count \(m(2m+1)\) counts linear equations.
~~~~

**Correction or proposal**

~~~~text
Change the lower index to \(1\). Keep both the source constraint count \(m(2m+1)\) and tangent dimension \(m(2m-1)\). The local proof gives a split-surjective constraint map, a right inverse, and inverse coordinates on its kernel. The historical phrase about the stated count is clarified; no second source error is asserted.
~~~~

**Evidence**

~~~~text
The permutation \(z_{2i-1}\mapsto x_i\), \(z_{2i}\mapsto y_i\), with its inverse, gives \(\sum_{i=1}^m x_i y_i\). Adding a coordinate \(x_0\) introduces \(x_0x_m\); projection \(x_0=0\) and evaluation at \(m=1\) distinguish the expressions. The tangent kernel has \(D=-A^{\mathsf t}\) and alternating \(B,C\), hence rank \(m^2+2m(m-1)/2=m(2m-1)\). The independent constraints have rank \(m(2m+1)\).
~~~~

**Scope**  
What still holds: The dimension and smoothness calculation survives. The inherited report’s phrase “stated count” is clarified: plus counts equations, minus counts free tangent parameters. This creates no additional source-error finding. Read on the page images (16 December 2026), this is a misprint.

**Attribution**

~~~~text
Polynomial-coordinate maps and split free-module calculation over Z and every base ring; exact small \(m=1,\ldots,4\) ranks corroborate the general proof. Retained dependencies: The corrected ambient smoothness criterion from the preceding source finding. Check events recorded: targeted proof check; computation or formal certificate. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. On 16 December 2026 Anthropic Claude Opus 5.5 at effort max read the passage on images of the pages of the handout (14 pp., the file whose PDF metadata date is 22 June 2017).
~~~~

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · C20-SF-CONRAD-COORDINATE-INDEX

## T4-C20-SF-CONRAD-CHARACTERISTIC2

**Documented** · characteristic-sign typo

Proposition 3.4 proof, first line on physical/printed p. 9

*Version*  
Undated 14-page Stanford author handout; inspected bytes have PDF metadata 2017-06-22 15:09:22 -0700; metadata is not asserted as a publication date; accessed 2026-12-12.

**Reading or claim**

~~~~text
The second branch says characteristic different from \(2\) while constructing the characteristic-\(2\) polar radical.
~~~~

**Correction or proposal**

~~~~text
Replace \(\ne2\) by \(=2\) in this branch, retaining the explicit quotient maps and the quadratic restriction on the radical.
~~~~

**Evidence**

~~~~text
The polar matrix of \(x_0^2+\sum x_i y_i\) is \(\operatorname{diag}(2,H,\ldots,H)\), with determinant \(2(-1)^m\). Its radical is zero where \(2\) is invertible and is \(Re_0\) in characteristic \(2\). The quotient map \((x_0,x,y)\mapsto(x,y)\) and inverse on classes \((x,y)\mapsto[(0,x,y)]\) identify the induced perfect alternating form.
~~~~

**Scope**  
What still holds: The subsequent characteristic-two branch and the odd orthogonal-to-symplectic construction survive. Read on the page images (16 December 2026), this is a misprint.

**Attribution**  
Polar matrices and the exact quotient identification over characteristic-two rings; the source’s opposite branch is not rewritten. Retained dependencies: The preceding odd-rank smoothness argument and subsequent quotient construction, at their recorded scopes. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. On 16 December 2026 Anthropic Claude Opus 5.5 at effort max read the passage on images of the pages of the handout (14 pp., the file whose PDF metadata date is 22 June 2017).

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · C20-SF-CONRAD-CHARACTERISTIC2

## T4-C20-SF-CONRAD-QUADRATIC-EXPANSION

**Documented** · typed quadratic-expansion and coordinate-name repair

Proposition 3.4 proof, physical/printed p. 9, q(T) display and following lift calculation

*Version*  
Undated 14-page Stanford author handout; inspected bytes have PDF metadata 2017-06-22 15:09:22 -0700; metadata is not asserted as a publication date; accessed 2026-12-12.

**Reading or claim**

~~~~text
The display applies the induced alternating form on the rank-\(2m\) quotient to rank-\(m\) blocks, and mixes \(y\) with the previously specified primed coordinates.
~~~~

**Correction or proposal**

~~~~text
Use that typed cross-term and one coordinate convention. The finite free lift algebra has rank \(2^{2m+1}\), or \(2^{2m}\) for \(\zeta=1\), and the proof establishes radiciality and faithful flatness. A shear over \(\mathbf F_2(t)\) requires a square root of \(t\) and has its stated lift over \(\mathbf F_2(s)\), \(s^2=t\).
~~~~

**Evidence**

~~~~text
For \(T=\left(\begin{smallmatrix}\zeta&\alpha&\beta\\0&A&B\\0&C&D\end{smallmatrix}\right)\) in characteristic \(2\), the expansion is \(q(T(x_0,x,y))=x_0^2+(\alpha x)^2+(\beta y)^2+(Cx+Dy)^{\mathsf t}(Ax+By)\). The embeddings \(\iota_X(u)=(u,0)\), \(\iota_Y(v)=(0,v)\) satisfy \(B{}^{\prime}(\iota_Xu,\iota_Yv)=v^{\mathsf t}u\). The coordinate renaming \(y\leftrightarrow x{}^{\prime}\) is its own inverse. The residual equations are \(\alpha_j^2=(C^{\mathsf t}A)_{jj}\), \(\beta_j^2=(D^{\mathsf t}B)_{jj}\), \(\zeta^2=1\).
~~~~

**Scope**  
What still holds: The scheme-theoretic finite flat orthogonal-to-symplectic map survives; its stated all-base scope does not imply surjectivity on arbitrary field-valued points. Read on the page images (16 December 2026), this is a misprint of notation: B\_q stands for the dot product, and y for x′.

**Attribution**

~~~~text
All commutative \(\mathbf F_2\)-algebras in split coordinates; exact coordinate embeddings, coefficient equations and field-point obstruction. The general integral Pfaffian determinant identity is proved in the draft. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. On 16 December 2026 Anthropic Claude Opus 5.5 at effort max read the passage on images of the pages of the handout (14 pp., the file whose PDF metadata date is 22 June 2017).
~~~~

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · C20-SF-CONRAD-QUADRATIC-EXPANSION

## T4-C20-SF-CONRAD-PAIR-SWAP

**Documented** · crossed-pair conjugation equation correction

Proposition 4.1 proof, physical/printed p. 11 final paragraph through p. 12 opening

*Version*  
Undated 14-page Stanford author handout; inspected bytes have PDF metadata 2017-06-22 15:09:22 -0700; metadata is not asserted as a publication date; accessed 2026-12-12.

**Reading or claim**

~~~~text
The crossed exchange of \((e_i,f_i)\) with \((f_1,e_1)\) is used to infer \(t_i=t_1\).
~~~~

**Correction or proposal**

~~~~text
Use ordinary pair swaps for the immediate equality, or keep the crossed swaps and then apply the double flip. The proof gives the relation, inverse involutions, and Dickson-kernel membership through parity blocks of the exterior Clifford representation.
~~~~

**Evidence**

~~~~text
The written involution sends \(e_i\mapsto f_1\), \(f_i\mapsto e_1\), \(f_1\mapsto e_i\), \(e_1\mapsto f_i\). It transforms \((t_1,t_i)\) to \((t_i^{-1},t_1^{-1})\), so its centralizer equation is \(t_i=t_1^{-1}\). The commuting rational values \(t_1=2,t_i=1/2\) differ. With \(P_i\) the ordinary pair exchange and \(F_{1i}\) the double flip, \(R_i=F_{1i}P_i=P_iF_{1i}\).
~~~~

**Scope**

~~~~text
What still holds: The even-rank scalar-center conclusion for \(n\ge4\) survives with the corrected intermediate equation; the rank-two exception is handled separately. Conrad’s published account, Reductive group schemes (Autour des schémas en groupes I, Panoramas et Synthèses 42–43, Société Mathématique de France, 2014; pages as in the author’s copy on his web page), Appendix C, has the same slip: the proof of Proposition C.3.8 (p. 324) swaps the ordered pairs (e_i, e′_i) and (e′_1, e_1) and concludes t_1 = t_i. As printed, the pair (e′_1, e_1) gives t_1 t_i = 1; with (e_1, e′_1) it gives t_1 = t_i as written. The proposition and the conclusion of the proof stand (entry T4-IN16-CONRAD2014-PROP-C.3.8-PAIR-ORDER).
~~~~

**Attribution**  
Universal Laurent parameters and all commutative coefficient rings; full specified maps, inverse involutions, Clifford parity action and centralizer equations. Retained dependencies: The split Clifford representation proved earlier; ordinary local-form conjugation and faithful-flat descent for general forms. Check events recorded: targeted proof check; computation or formal certificate. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. On 16 December 2026 Anthropic Claude Opus 5.5 at effort max read the passage on images of the pages of the handout (14 pp., the file whose PDF metadata date is 22 June 2017), and compared it with Conrad’s published account.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · C20-SF-CONRAD-PAIR-SWAP

## T4-C20-SF-CONRAD-ODD-CENTER

**Documented** · missing final odd-rank centralizing equation

Proposition 4.1 proof, physical/printed p. 12, odd-rank conclusion after square-one common parameter

*Version*  
Undated 14-page Stanford author handout; inspected bytes have PDF metadata 2017-06-22 15:09:22 -0700; metadata is not asserted as a publication date; accessed 2026-12-12.

**Reading or claim**

~~~~text
The residual square-one parameter is treated as a scalar although the extra coordinate \(e_0\) is fixed.
~~~~

**Correction or proposal**

~~~~text
Insert the root-subgroup commutation and exact factorization \(\alpha=\beta\gamma\) before concluding that the center is trivial. The argument applies in odd ranks at least three, including rank three and nonreduced base rings. For \(t=1+\eta\) over \(\mathbf F_2[\eta]/(\eta^2)\), the commutator \(U_i(\eta)\) differs from the identity.
~~~~

**Evidence**

~~~~text
The exact maps are \(\alpha(t)=\operatorname{diag}(1,t,\ldots,t)\), \(\beta(t)=tI\), \(\gamma(t)=\operatorname{diag}(t,1,\ldots,1)\), with \(\alpha=\beta\gamma\) and \(\det\alpha=1\). The polynomial isometry \(U_i(s):(x_0,x_i,y_i)\mapsto(x_0+sy_i,x_i-2sx_0-s^2y_i,y_i)\) has additive law and inverse \(U_i(-s)\). Conjugation gives \(TU_i(s)T^{-1}=U_i(t_i s)\); the indicated matrix entry at \(s=1\) forces \(t_i=1\).
~~~~

**Scope**  
What still holds: The source’s odd-center conclusion survives with this added equation and its specified group maps. Conrad’s published account, Reductive group schemes (Autour des schémas en groupes I, Panoramas et Synthèses 42–43, Société Mathématique de France, 2014; pages as in the author’s copy on his web page), Appendix C, has the missing equation: the proof of Proposition C.3.8 (p. 324) places the center in the μ\_2 embedded by ζ ↦ (1, ζ, …, ζ) and uses an automorphism coming from SO(x\_0² + x\_1x\_2) to force ζ = 1. Read on the page images (16 December 2026), the handout’s step is an error in its proof; the conclusion holds.

**Attribution**  
Integral polynomial and Laurent identities; characteristic-two dual-number control; full split all-ring center proof and exact local conjugation transport. Retained dependencies: Normal-form availability and equality descent for general forms; no accidental-isomorphism proof is needed for the rank-three calculation. Check events recorded: targeted proof check; computation or formal certificate. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. On 16 December 2026 Anthropic Claude Opus 5.5 at effort max read the passage on images of the pages of the handout (14 pp., the file whose PDF metadata date is 22 June 2017), and compared it with Conrad’s published account.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · C20-SF-CONRAD-ODD-CENTER

## T4-C20-SF-CONRAD-KERNEL-ORDER

**Documented** · embedded semidirect-kernel order correction

Remark 3.7, physical/printed p. 10; compare the kernel matrix on p. 9

*Version*  
Undated 14-page Stanford author handout; inspected bytes have PDF metadata 2017-06-22 15:09:22 -0700; metadata is not asserted as a publication date; accessed 2026-12-12.

**Reading or claim**

~~~~text
The printed semidirect-product order reverses the normal additive factor and the specified diagonal \(\mu_2\) section.
~~~~

**Correction or proposal**

~~~~text
Write \(\alpha_2^{2m}\rtimes\mu_2\) with the displayed scaling action and inverse coordinate maps. The determinant-one intersection is \(\alpha_2^{2m}\), retaining the special-orthogonal kernel and rank. This assertion concerns the specified embedded factors and stated product convention.
~~~~

**Evidence**

~~~~text
For \(K=\{\left(\begin{smallmatrix}\zeta&r\\0&I\end{smallmatrix}\right):\zeta^2=1,\ r_i^2=0\}\), the law is \((\zeta,r)(\eta,s)=(\zeta\eta,r+\zeta s)\), with inverse \((\zeta^{-1},-\zeta^{-1}r)\). Thus \(N=\alpha_2^{2m}\) is normal and the displayed \(\mu_2\) acts by scaling. Over \(\mathbf F_2[u,v]/(u^2,v^2)\), the parameter \(\zeta=1+u\) sends \(r=v\) to \(v+uv\); conjugation by \(N\) also creates a nonzero \(uv\) row on that specified section. The central scalar \(c_\zeta=\zeta I\) instead has quotient image \(\zeta I_{2m}\) in \(\mathrm{Sp}\).
~~~~

**Scope**  
What still holds: The split scheme-theoretic kernel description and the odd orthogonal isogeny remain. The source \[CP,A.3\] reference is unchanged; root separately verified Conrad’s appendix in that primary paper. Read on the page images (16 December 2026), this is a misprint of notation: the order of the factors of the semidirect product.

**Attribution**

~~~~text
All commutative characteristic-two rings for the split formula; square-zero nilpotent control; exact comparison with the scalar \(\mu_2\). No assertion excluding every possible abstract decomposition is made. Check events recorded: targeted proof check; computation or formal certificate. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. On 16 December 2026 Anthropic Claude Opus 5.5 at effort max read the passage on images of the pages of the handout (14 pp., the file whose PDF metadata date is 22 June 2017).
~~~~

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · C20-SF-CONRAD-KERNEL-ORDER

## T4-C20-SF-CONRAD-RANK2-COMMUTATIVITY

**Documented** · rank-two group law and commutativity correction

Section 4 opening, physical/printed p. 11; linked product notation in the rank-two discussion p. 3

*Version*  
Undated 14-page Stanford author handout; inspected bytes have PDF metadata 2017-06-22 15:09:22 -0700; metadata is not asserted as a publication date; accessed 2026-12-12.

**Reading or claim**

~~~~text
The opening of Section 4 asserts commutativity of \(\mathrm O(q)\) for \(n\le2\), and the earlier rank-two description uses a direct-product glyph.
~~~~

**Correction or proposal**

~~~~text
Use the semidirect law with inversion on \(\mathbf G_m\), keeping the exact product parametrization of the underlying scheme. The commutative small groups are \(\mathrm{SO}_1=1\), \(\mathrm{SO}_2=\mathbf G_m\), and \(\mathrm O_1=\mu_2\). The full rank-two group has the explicit nonidentity commutator above.
~~~~

**Evidence**

~~~~text
Under the explicit scheme parametrization \((u,\epsilon)\mapsto D(u)J^\epsilon\), multiplication is \((u,\epsilon)(v,\delta)=(uv^{(-1)^\epsilon},\epsilon+\delta)\). The relation \(JD(v)J=D(v^{-1})\) gives \([D(2),J]=D(4)\) over \(\mathbf Q\). Universal Laurent comparison followed by commutation with \(J\) gives \(Z(\mathrm O_2)=\mu_2\) through the scalar embedding.
~~~~

**Scope**

~~~~text
What still holds: The explicit rank-two torus description of \(\mathrm{SO}(q)\), its source-defined Dickson kernel, and the subsequent \(n\ge3\) discussion survive. Conrad’s published account, Reductive group schemes (Autour des schémas en groupes I, Panoramas et Synthèses 42–43, Société Mathématique de France, 2014; pages as in the author’s copy on his web page), Appendix C, does not repeat it: Section C.3 (p. 323) determines the center only for n ≥ 3 and leaves the case n ≤ 2 to direct analysis. Read on the page images (16 December 2026), the handout’s sentence is a slip.
~~~~

**Attribution**  
Functorial split group law and center over every commutative ring; explicit rational noncommuting points; the precise map between the product scheme and the semidirect group is recorded. Retained dependencies: Normal-form descent for general forms; no claim that product schemes lack group structures or that unrelated abstract identifications are impossible. Check events recorded: targeted proof check; computation or formal certificate. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. On 16 December 2026 Anthropic Claude Opus 5.5 at effort max read the passage on images of the pages of the handout (14 pp., the file whose PDF metadata date is 22 June 2017), and compared it with Conrad’s published account.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · C20-SF-CONRAD-RANK2-COMMUTATIVITY

## T4-C20-SF-CONRAD-FINITE-GROUP

**Documented** · finite-group identification correction with exact subgroup map

Section 5 opening finite-group list, physical/printed p. 12

*Version*  
Undated 14-page Stanford author handout; inspected bytes have PDF metadata 2017-06-22 15:09:22 -0700; metadata is not asserted as a publication date; accessed 2026-12-12.

**Reading or claim**

~~~~text
The first entry identifies \(\mathbf Z/3\mathbf Z\) with \(\mathrm{PGL}_2(\mathbf F_2)\).
~~~~

**Correction or proposal**

~~~~text
The full group is \(\mathfrak S_3\). Retain the genuine cyclic subgroup through the displayed injection and its split extension by \(\mathbf Z/2\mathbf Z\).
~~~~

**Evidence**

~~~~text
The six invertible two-by-two matrices over \(\mathbf F_2\) act faithfully on the three projective lines, giving \(\mathrm{PGL}_2(\mathbf F_2)\to\mathfrak S_3\). The permutation determines both nonzero column vectors and hence gives the inverse. The cyclic subgroup is the injection \(j\mapsto\left(\begin{smallmatrix}0&1\\1&1\end{smallmatrix}\right)^j\); the basis swap acts on it by inversion.
~~~~

**Scope**

~~~~text
What still holds: The neighboring \(\mathfrak S_4\) and \(\mathfrak S_5\) examples retain the separate C4 exact-action proofs and their historical scopes. The current targeted recheck does not claim to re-prove those two neighboring identifications. Conrad’s published account, Reductive group schemes (Autour des schémas en groupes I, Panoramas et Synthèses 42–43, Société Mathématique de France, 2014; pages as in the author’s copy on his web page), Appendix C, has it right: the list of Section C.6 (p. 356) begins with S_3 ≃ SL_2(F_2). Read on the page images (16 December 2026), the handout’s entry is a slip.
~~~~

**Attribution**  
Exhaustive exact enumeration of all six matrices and their projective-line action; explicit maps and inverse, with subgroup inclusion. No whole-handout proof verdict or human expert review is recorded. Check events recorded: targeted proof check; computation or formal certificate. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). On 16 December 2026 Anthropic Claude Opus 5.5 at effort max read the passage on images of the pages of the handout (14 pp., the file whose PDF metadata date is 22 June 2017), and compared it with Conrad’s published account.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · C20-SF-CONRAD-FINITE-GROUP

## T4-C20-SF-CONRAD-RANK2-CENTER

**Documented** · missing rank-two exception

Theorem 1.7 center sentence, physical/printed p. 3; standing \\(n\\ge1\\); compare Proposition 4.1 \\(n\\ge3\\) and Example 5.1

*Version*  
Undated 14-page Stanford author handout; inspected bytes have PDF metadata 2017-06-22 15:09:22 -0700; metadata is not asserted as a publication date; accessed 2026-12-12.

**Reading or claim**

~~~~text
Theorem 1.7 states that the even-rank center is scalar \(\mu_2\), without excluding rank two.
~~~~

**Correction or proposal**

~~~~text
The scalar \(\mu_2\) formula has even-rank scope at least four. In rank two, \(\mathrm{SO}(q)\) is a rank-one torus and equals its center. The scalar inclusion is \(\mu_2\to\mathbf G_m\), \(t\mapsto t\), followed by \(D\). The stated conjugation maps and faithful-flat descent transport the split result.
~~~~

**Evidence**

~~~~text
For \(q=xy\), the preservation equations are \(ac=bd=0\), \(ad+bc=1\). Inverse coordinates are \(u=a+b\), \(u^{-1}=c+d\), \(\epsilon=bc\); the matrix is \(\left(\begin{smallmatrix}(1-\epsilon)u&\epsilon u\\\epsilon u^{-1}&(1-\epsilon)u^{-1}\end{smallmatrix}\right)\). The even-Clifford idempotents give Dickson invariant \(\epsilon\). Its kernel is \(D(\mathbf G_m)\), whose multiplication is commutative and whose center is the whole torus. The point \(D(2)\) over \(\mathbf Q\) does not lie in scalar \(\mu_2\).
~~~~

**Scope**

~~~~text
What still holds: The theorem’s smoothness, connectedness and quotient assertions are unchanged. The later \(n\ge3\) proposition already excludes rank two. Conrad’s published account, Reductive group schemes (Autour des schémas en groupes I, Panoramas et Synthèses 42–43, Société Mathématique de France, 2014; pages as in the author’s copy on his web page), Appendix C, has it right: Theorem C.2.11 (p. 318) gives the central μ_2 for even n > 2, and Section C.3 (p. 323) leaves the case n ≤ 2 to direct analysis. Read on the page images (16 December 2026), the missing exception is a slip.
~~~~

**Attribution**  
Arbitrary commutative rings for the split maps, Clifford action and center; ordinary rank-two forms by the specified local transport and descent. Retained dependencies: Étale normal form in rank two and descent of equality of the commutator with the constant unit morphism. Check events recorded: targeted proof check; computation or formal certificate. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. On 16 December 2026 Anthropic Claude Opus 5.5 at effort max read the passage on images of the pages of the handout (14 pp., the file whose PDF metadata date is 22 June 2017), and compared it with Conrad’s published account.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · C20-SF-CONRAD-RANK2-CENTER
