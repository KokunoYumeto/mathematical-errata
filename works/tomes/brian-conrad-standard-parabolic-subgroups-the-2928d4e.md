# Brian Conrad, Standard parabolic subgroups: theory and examples

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

5 documented

## T4-C20-SF-STDPAR-POLARIZATION

**Documented** · checked local statement or proof repair

Definition 3.1, p.6

*Version*  
Undated Stanford author handout, 19 pages; exact inspected PDF SHA256 recorded below. The current nonwriter text-reading scope is pp.1–16, not the complete handout.

**Reading or claim**

~~~~text
The parenthetical equivalence of quadratic isotropy and polar isotropy excludes only odd dimension in characteristic \(2\).
~~~~

**Correction or proposal**

~~~~text
Use quadratic restriction for isotropy. Polarization has kernel \(\{\sum a_i z_i^2\}\), with the displayed coefficient section. Where \(2\) is invertible, \(Q(v)=B_Q(v,v)/2\) gives the inverse reconstruction.
~~~~

**Evidence**

~~~~text
For \(Q(z)=\sum a_i z_i^2+\sum_{i<j}b_{ij}z_iz_j\) in characteristic \(2\), polarization retains precisely the coefficients \(b_{ij}\). In \(q=x_1y_1+x_2y_2\) over \(\mathbf F_2\), the vector \((1,1,0,0)\) spans a polar-isotropic line with quadratic value \(1\). The exact functor inclusion is the closed quadric \(\{q=0\}\hookrightarrow\mathbf P^3\), with chart quotient maps.
~~~~

**Scope**  
What still holds: The definition using quadratic restriction remains valid; the polar equivalence requires the indicated additional scope. Read on the page images (16 December 2026), the parenthetical is false in characteristic 2 in every dimension: there B\_q is alternating, so for q = x\_1x\_2 + x\_3x\_4 the line through e\_1 + e\_2 is isotropic for B\_q although q(e\_1 + e\_2) = 1. The definition itself, by q\|\_W = 0, is right.

**Attribution**  
Complete displayed local proof and exact maps, with bounded symbolic and negative controls. No human expert review recorded. Check events recorded: targeted proof check. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). On 16 December 2026 Anthropic Claude Opus 5.5 at effort max read the passage on images of the pages of the handout (19 pp., the file the run read).

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · C20-SF-STDPAR-POLARIZATION

## T4-C20-SF-STDPAR-SYMPLECTIC-RADICAL

**Documented** · checked local statement or proof repair

Example 2.2 pp.5–6; Example 1.2 pp.1–2

*Version*  
Undated Stanford author handout, 19 pages; exact inspected PDF SHA256 recorded below. The current nonwriter text-reading scope is pp.1–16, not the complete handout.

**Reading or claim**

~~~~text
The discussion claims uniqueness of the abelian maximal-parabolic radical and necessity of absence of relevant root sums.
~~~~

**Correction or proposal**

~~~~text
Retain both abelian radicals in characteristic \(2\). The map \(\mathbf Z\to\mathbf F_2\) kills the commutator coefficient \(2\) and preserves the root-character identity. In other characteristics the test pair gives central coordinate \(-2\).
~~~~

**Evidence**

~~~~text
For the displayed Klingen matrices the coordinates satisfy \((x,y,z)(x{}^{\prime},y{}^{\prime},z{}^{\prime})=(x+x{}^{\prime},y+y{}^{\prime},z+z{}^{\prime}-2xy{}^{\prime})\), inverse \((-x,-y,-z-2xy)\), and commutator \((0,0,2(x{}^{\prime} y-xy{}^{\prime}))\). Matrix-entry extraction is inverse to the coordinate map. Over \(\mathbf F_2\) the law is addition, giving \(\mathbf G_a^3\), while the root characters still multiply as specified.
~~~~

**Scope**  
What still holds: The displayed parabolic identification and the sufficiency of absence of root sums remain; the stated necessity and uniqueness require repair.

**Attribution**  
Complete displayed local proof and exact maps, with bounded symbolic and negative controls. No human expert review recorded. Check events recorded: targeted proof check. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · C20-SF-STDPAR-SYMPLECTIC-RADICAL

## T4-C20-SF-STDPAR-QUOTIENT-ACTION

**Documented** · checked local statement or proof repair

Proposition 1.3 proof, p.2

*Version*  
Undated Stanford author handout, 19 pages; exact inspected PDF SHA256 recorded below. The current nonwriter text-reading scope is pp.1–16, not the complete handout.

**Reading or claim**

~~~~text
The quotient-flag action of an \(\mathrm{SL}(V)\) stabilizer is given target \(\mathrm{SL}(V/F^1)\).
~~~~

**Correction or proposal**

~~~~text
Use the full general linear stabilizer of the quotient flag, with the displayed determinant-compensating section. The kernel is \(\operatorname{Hom}(V/F^1,F^1)\) by the given mutually inverse block maps.
~~~~

**Evidence**

~~~~text
The block equation is \(\det A\det D=1\). Every quotient-flag automorphism \(D\) lifts by \(\operatorname{diag}(\operatorname{diag}(\det D^{-1},1,\ldots,1),D)\). The restriction-and-quotient kernel consists of \(\left(\begin{smallmatrix}I&B\\0&I\end{smallmatrix}\right)\), with additive coordinate \(B\). The matrix \(\operatorname{diag}(2,1/2)\) has quotient determinant \(1/2\).
~~~~

**Scope**  
What still holds: The flag-recovery step and stabilizer description survive through the corrected quotient image.

**Attribution**  
Complete displayed local proof and exact maps, with bounded symbolic and negative controls. No human expert review recorded. Check events recorded: targeted proof check. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · C20-SF-STDPAR-QUOTIENT-ACTION

## T4-C20-SF-STDPAR-FLAG-INDEXING

**Documented** · checked local statement or proof repair

Proposition 2.1 proof p.4; Example 2.2 pp.5–6

*Version*  
Undated Stanford author handout, 19 pages; exact inspected PDF SHA256 recorded below. The current nonwriter text-reading scope is pp.1–16, not the complete handout.

**Reading or claim**

~~~~text
The displayed descending-tail spans and subsequent dimension-indexed cocharacter condition use opposite index conventions.
~~~~

**Correction or proposal**

~~~~text
Transport kept and omitted index sets by \(j\mapsto n-j+1\). The dimension-indexed cocharacter condition uses \(W_j\), while the Siegel space is \(U_1=W_n\) and the rank-four Klingen line is \(U_2=W_1\).
~~~~

**Evidence**

~~~~text
For \(U_j=\langle e_n,\ldots,e_j\rangle\), put \(W_r=U_{n-r+1}\). Then \(\dim W_r=r\), and \(j\mapsto n-j+1\) is its own inverse. The identity on the ambient space gives inverse identity maps on stabilizer functors of corresponding subflags.
~~~~

**Scope**  
What still holds: The subspaces, parabolics and corresponding stabilizer functors are preserved by the exact index involution.

**Attribution**  
Complete displayed local proof and exact maps, with bounded symbolic and negative controls. No human expert review recorded. Check events recorded: targeted proof check. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · C20-SF-STDPAR-FLAG-INDEXING

## T4-C20-SF-STDPAR-WEIGHT-DUALITY

**Documented** · checked local statement or proof repair

Proposition 3.3 proof, p.7

*Version*  
Undated Stanford author handout, 19 pages; exact inspected PDF SHA256 recorded below. The current nonwriter text-reading scope is pp.1–16, not the complete handout.

**Reading or claim**

~~~~text
The weight-space argument needs nontrivial weights and a perfect pairing with the opposite weight space; pairing with the orthogonal complement gives the zero map.
~~~~

**Correction or proposal**

~~~~text
Use the opposite-weight pairing or its exact quotient target and choose \(B_q(v,w)=1\). Then \(q(av+bw)=ab\). The trivial-weight vector in \(x_0^2+xy\) has quadratic value \(1\), fixing the scope.
~~~~

**Evidence**

~~~~text
Laurent coefficient comparison gives \(q|_{V_\chi}=0\) for \(\chi\ne1\) and \(B_q(V_\chi,V_\psi)=0\) for \(\chi\psi\ne1\). The polar radical in ordinary odd characteristic-\(2\) rank has trivial weight. The induced perfect pairing is \(V_{\chi^{-1}}\simeq V/V_\chi^\perp\simeq V_\chi^*\); paired dual bases give its inverse.
~~~~

**Scope**  
What still holds: The construction of hyperbolic planes and the split-torus argument remain valid with the corrected pairing and weight scope.

**Attribution**  
Complete displayed local proof and exact maps, with bounded symbolic and negative controls. No human expert review recorded. Check events recorded: targeted proof check. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · C20-SF-STDPAR-WEIGHT-DUALITY
