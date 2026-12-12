# Realisations of elliptic operators on compact manifolds with boundary

Bandara, Lashi; Goffeng, Magnus; Saratchandran, Hemanth

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 reported

## ART-b4efd37dc87

**Reported** · The Laplace half-line separates ordinary-jet and D-jet projection conventions

Remark 3.9, equation (6), pp. 24–25 · §§2.4, 3.1–3.2, Proposition 2.15 pp. 14–15, Theorem 3.8 and Remark 3.9, equations (6)–(8) pp. 24–25, normal-derivative trace, Green pairing and residue symbols

*Version*  
2021 · arXiv:2104.01919v2

**Reading or claim**

~~~~text
For the Laplacian at tangential size $\rho>0$, the ordinary/D projectors are respectively $\tfrac12[(1,-1/\rho);(-\rho,1)]$ and $\tfrac12[(1,1/(i\rho));(i\rho,1)]$. The second fails to fix the first convention's actual stable jet $(1,-\rho)$.
~~~~

**Evidence**

~~~~text
Keep the frozen polynomial of the original Laplacian,
\[
 p(\zeta)=\zeta^2+\rho^2,\qquad \rho>0.
 \tag{BC10}
\]

Its positive and negative solutions are \(e^{-\rho t}\) and \(e^{\rho t}\). Their ordinary jet lines are \(\mathbb C(1,-\rho)\) and \(\mathbb C(1,\rho)\); their \(D_t\)-jet lines are \(\mathbb C(1,i\rho)\) and \(\mathbb C(1,-i\rho)\). Solving each two-by-two decomposition gives
\[
 q_\partial=\frac12\begin{pmatrix}1&-1/\rho\\-\rho&1\end{pmatrix},
 \qquad
 q_D=\frac12\begin{pmatrix}1&1/(i\rho)\\i\rho&1\end{pmatrix},
 \qquad C=\begin{pmatrix}1&0\\0&-i\end{pmatrix}.
 \tag{BC11}
\]
For example \(a(1,-\rho)+b(1,\rho)=(h_0,h_1)\) gives
\(a=(h_0-h_1/\rho)/2\), proving the first matrix. The second follows in the same way, or by the full conjugation \(q_D=Cq_\partial C^{-1}\). Thus both matrices are projections, but on the indicated different trace vectors.

The full real-line inverse kernel is
\[
 G(t)=\frac{e^{-\rho|t|}}{2\rho},\qquad
 (-\partial_t^2+\rho^2)G=\delta,\qquad
 G(0+)=\frac1{2\rho},\
 G'(0+)=-\frac12,\
 G''(0+)=\frac{\rho}{2}.
 \tag{BC12}
\]
Away from zero the differential equation follows by differentiation. The first derivative has jump \(-1\), so the distribution \(-G''\) contributes precisely \(+\delta\); this proves the middle identity including its sign. Convolution against \(\delta'\) gives \(G'\). Using these three values in the source's printed formula yields the matrix \(q_D\) in (BC11), although its declared input is the ordinary trace. The mismatch is visible on the actual positive ordinary jet:
\[
 q_D\binom{1}{-\rho}
   =\frac12\binom{1+i}{\rho(i-1)}
   \ne\binom{1}{-\rho}.
 \tag{BC13}
\]
By contrast (BC9) gives \(q_\partial\), which fixes that vector and annihilates \((1,\rho)\). The course uses \(D_t\)-jets consistently in (CD2), (CD14), (CD22) and (AP13); none of its working matrices is replaced by an ordinary-trace matrix.

The negative jump in the slope of $e^{-\rho|t|}/(2\rho)$ yields a positive delta for $-\partial_t^2$. Projection along the growing jet recovers both matrices and gives the spurious image $((1+i)/2,\rho(i-1)/2)$ under the wrong convention.
~~~~

**Scope**  
Comparison with the cited version. A counterexample may concern one step or an interpretation of a statement.

[Source](../../SOURCES.md#src-1fcee0db6b9b39) · laplace-half-line-test-for-the-two-normal-jet-calderon-phase-conventions · line 561 · [Original passage or record](https://arxiv.org/abs/2104.01919v2)

## ART-89131a5e3b7

**Reported** · The signed resolvent difference in a graded projector comparison preserves the order estimate

§4.1 Lemma 4.1 and Remark 4.2 pp. 33–34; §9 Proposition 9.9 pp. 66–67, split-grade compactness condition and common-grade comparison

*Version*  
2021 · arXiv:2104.01919v2

**Reading or claim**

~~~~text
For $\lambda$ in both resolvent sets, $R_A-R_B=R_A(A-B)R_B$. Correcting the sign in the printed projector comparison preserves its graded order $-m$ conclusion.
~~~~

**Evidence**

~~~~text
In the proof of source Section 4.1, Lemma with label approximcladldlad, the resolvent difference is printed with \(P_{\mathcal C}-P_m\) between the two resolvents. Its exact identity has the opposite difference. Retain any two bounded operators \(A,B\) on the same Banach space and any \(\lambda\) for which both inverses exist. Direct ordered multiplication gives
\[
 \begin{split}
 (\lambda-A)^{-1}-(\lambda-B)^{-1}
 &=(\lambda-A)^{-1}\big((\lambda-B)-(\lambda-A)\big)(\lambda-B)^{-1}\\
 &=(\lambda-A)^{-1}(A-B)(\lambda-B)^{-1}.
 \end{split}
 \tag{BC29}
\]
For the first equality, expand its right side into two terms. In the first, \((\lambda-B)(\lambda-B)^{-1}=I\) leaves \((\lambda-A)^{-1}\); in the second, \((\lambda-A)^{-1}(\lambda-A)=I\) leaves \((\lambda-B)^{-1}\). No factors are reordered. Setting \(A=P_m\), \(B=P_{\mathcal C}\) proves the correction at the original operators.

The scalar values \(A=2\), \(B=1\), \(\lambda=3\) already distinguish the two signs: the left side is \(1-1/2=1/2\), the corrected right side is \(1\cdot1\cdot(1/2)=1/2\), and the printed right side is \(-1/2\). This checks the algebraic formula; it asserts no identification of those scalars with a particular global Calderón construction.

The operator-order conclusion in that source step survives the sign correction. Whenever its two resolvents have order zero and its difference \(A-B\) has graded order \(-m\), (BC29), with the actual full composition calculus, has graded order \(-m\), since \(0+(-m)+0=-m\). Thus the mistake changes the displayed identity, but does not reverse the claimed order bound. The course's full smooth-kernel defect proof uses (CD30) directly and does not use that printed resolvent identity.

Multiply the identity on the left and right by the two invertible pencils. At $A=2$, $B=1$, $\lambda=3$ the difference is $1/2$. The opposite sign printed at the end of Lemma 4.1 p. 34 yields $-1/2$.
~~~~

**Scope**  
Comparison with the cited version. A counterexample may concern one step or an interpretation of a statement.

[Source](../../SOURCES.md#src-1fcee0db6b9b39) · signed-resolvent-difference-for-the-graded-calderon-projector-comparison · line 565 · [Original passage or record](https://arxiv.org/abs/2104.01919v2)
