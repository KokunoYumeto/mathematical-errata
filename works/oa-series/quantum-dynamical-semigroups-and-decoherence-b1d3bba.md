# Quantum Dynamical Semigroups and Decoherence

Mario Hellmich

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented

## OA7-C6-2120-21

**Documented** · adjoint inside the first argument of the state test

§3 p. 7, Proposition 3.1, condition (3.1), indexed lines 624–641.

*Version*  
Mario Hellmich, Quantum Dynamical Semigroups and Decoherence, 2011. Compared the publisher HTML with the indexed article at https://www.researchgate.net/publication/258379702\_Quantum\_Dynamical\_Semigroups\_and\_Decoherence . Formula (3.1) is absent from the extracted publisher HTML and is assessed only as rendered in the second text. · 2011

**Reading or claim**

~~~~text
The displayed sufficient condition uses \(T(x^*)T(x)\) for a family of normal contractions without assuming adjoint preservation. Even when the resulting comparison is real, it need not imply the pointwise orbit condition.
~~~~

**Correction or proposal**

~~~~text
Read \(T(x)^*T(x)\) for the square estimate, as in (1.42) of the 2009 thesis, or require adjoint preservation. Restrict that argument to the pointwise conclusion unless a separate uniform argument applies. The thesis comparison below shows why.
~~~~

**Evidence**

~~~~text
On \(\ell^\infty(\mathbb N)\) let \(T_n(a)=i a_n e_1\), \(n\ge2\), with \(e_1\) the first coordinate vector. These normal contractions satisfy \(T_n(a^*)T_n(a)=-|a_n|^2 e_1\), so the displayed inequality holds for the faithful normal state of weights \(2^{-j}\). But the predual orbit of the first evaluation consists of \(i\delta_n\). No subnet along the sequence converges weakly in \(\ell^1\), as the coordinate tests force limit zero and the constant-one test gives \(i\). Adding zero and the identity even gives a semigroup.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2120-21

## OA7-C6-2120-22

**Documented** · direction of implication under strong positivity

§3 p. 7, immediately after (3.1), indexed article lines 600–605 and 639–641, publisher lines 177 and 198.

*Version*  
Mario Hellmich, Quantum Dynamical Semigroups and Decoherence, 2011. Compared the publisher HTML with the indexed article at https://www.researchgate.net/publication/258379702\_Quantum\_Dynamical\_Semigroups\_and\_Decoherence . Formula (3.1) is absent from the extracted publisher HTML and is assessed only as rendered in the second text. · 2011

**Reading or claim**

~~~~text
The wording on rewriting (3.1) suggests equivalence to subinvariance for strongly positive contractions. Subinvariance suffices, but the converse requires more.
~~~~

**Correction or proposal**

~~~~text
Use subinvariance as a sufficient condition, by the stated Kadison inequality and contractivity. With unitality one may obtain equality of the two states by applying the square estimate to \(1+t x\) for self-adjoint \(x\) and both signs of real \(t\), then comparing the linear terms.
~~~~

**Evidence**

~~~~text
On the two-point algebra let \(\omega(a,b)=(4a+b)/5\) and \(T(a,b)=(b/2,0)\). This normal map has norm one half and satisfies \(T(x)^*T(x)=\|T(1)\|T(x^*x)\). Both readings of the left side in (3.1) give \(|b|^2/5\), at most \(\omega(x^*x)\). But \(\omega(T(0,1))=2/5>1/5\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2120-22

## OA7-C6-2120-20

**Documented** · Mackey equicontinuity is stronger than relative compactness of individual orbits

§3, Proposition 3.1 (1) to (2), HTML lines 181–193.

*Version*  
M. Hellmich, Quantum Dynamical Semigroups and Decoherence, Advances in Mathematical Physics (2011), DOI 10.1155/2011/625978, publisher HTML. · 2011

**Reading or claim**

~~~~text
The proposition gives equivalence for subsets of normal linear contractions on a von Neumann algebra.
~~~~

**Correction or proposal**

~~~~text
Remove (1) to (2) at this generality. Condition (1) still ensures that pointwise weak-star limits of the maps are normal. For each fixed predual vector, take a weak cluster of its images along the convergent net. This cluster represents its composition with the limiting map. The converse follows by compactness of the ambient operator unit ball and evaluation of its normal closure.
~~~~

**Evidence**

~~~~text
Let \(M=B(\ell^2)\) with matrix units \(e_{ij}\). Take \(T_n(A)=A_{nn}e_{n1}\), \(n\ge2\), and include the identity and zero in \(S\). These normal contractions form a semigroup because \(T_nT_m=0\). For fixed \(\varphi\in M_*\), \(\|(T_n)_*\varphi\|=|\varphi(e_{n1})|\to0\) by boundedness on the column Hilbert space. The preadjoints therefore converge pointwise in norm to zero. Even the convex hull is relatively compact in the weak operator topology. Each of its point evaluations lies in the norm-compact closed convex hull of a convergent sequence and finitely many points, and product limits are linear contractions. In contrast \(K=\{0\}\cup\{\varphi_n:n\ge2\}\), \(\varphi_n(A)=A_{n1}\), is weakly compact since \(Ae_1\in\ell^2\). Its images contain the normal states \((T_n)_*\varphi_n(A)=A_{nn}\). A weak cluster of the latter would be a normal state vanishing on every finite diagonal truncation of the identity and taking value one on the identity, which is impossible. In fact replace \(K\) by the weakly compact disk of all \(A\mapsto\langle Ae_1,y\rangle\) for \(\|y\|\le1\), containing the sequence. Equicontinuity for \(\tau(M,M_*)\) would bound the seminorm of this disk composed with every \(T\) by the seminorm of a single weakly compact disk \(D\), taking a scaled finite sum of disks if necessary. By separation every image functional would then belong to \(D\), contradicting the diagonal-state test.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2120-20
