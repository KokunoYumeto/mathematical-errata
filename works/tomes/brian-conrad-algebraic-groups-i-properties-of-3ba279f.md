# Brian Conrad, Algebraic Groups I. Properties of orthogonal groups

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

4 documented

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
What still holds: The all-rank fppf normal form, the even-rank étale form, and the odd-rank form retaining a unit agree with the source proof. The line-varying interpretation is qualified explicitly rather than refuted.

**Attribution**  
Fixed-line counterexample, line-varying parameter schemes and inverse maps, hyperbolic splitting, and typed even-Clifford rescaling were checked. The supplied French Deligne XII §§1.1–1.5 was read; no new inspection of an original SGA scan is claimed. Check events recorded: targeted proof check; computation or formal certificate. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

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
What still holds: The split Clifford action and its even parity-block center calculation survive with the corrected contraction. Global local-form/descent dependencies remain explicit.

**Attribution**  
All commutative rings; the full local algebra-generation argument is written, including characteristic two. No separate proof of every global Clifford-center assertion is claimed. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · C20-SF-CONRAD-CONTRACTION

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
What still holds: The dimension and smoothness calculation survives. The inherited report’s phrase “stated count” is clarified: plus counts equations, minus counts free tangent parameters. This creates no additional source-error finding.

**Attribution**

~~~~text
Polynomial-coordinate maps and split free-module calculation over Z and every base ring; exact small \(m=1,\ldots,4\) ranks corroborate the general proof. Retained dependencies: The corrected ambient smoothness criterion from the preceding source finding. Check events recorded: targeted proof check; computation or formal certificate. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.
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
What still holds: The subsequent characteristic-two branch and the odd orthogonal-to-symplectic construction survive.

**Attribution**  
Polar matrices and the exact quotient identification over characteristic-two rings; the source’s opposite branch is not rewritten. Retained dependencies: The preceding odd-rank smoothness argument and subsequent quotient construction, at their recorded scopes. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · C20-SF-CONRAD-CHARACTERISTIC2
