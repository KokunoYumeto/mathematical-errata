# On p-adic modularity of abelian threefolds with imaginary multiplication and rational p-isogeny

Tobias Berger and Krzysztof Klosin

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 reported

## ART-1d7e63c9942

**Reported** · An alternating outer block in a self-dual algebra

Proof of Lemma 6.8, numbered case 3, final paragraph imposing involutivity to conclude Bᵗ=B; the counterexample supplies the missing block-centralizer condition

*Version*  
2026 · arXiv:2611.19007v1

**Reading or claim**

~~~~text
Let $F$ have characteristic different from two and let $\mathcal B\simeq M_2(F)\times F$ act on $F^3$ by the outer two coordinates and the middle coordinate, respectively. A transpose anti-involution of $\mathcal B$ can preserve the determinant, interchange the outer diagonal idempotents and fix the middle idempotent, yet act as minus one on both long-root spaces $F E_{13}$ and $F E_{31}$. In the third algebraic case in the proof of Berger–Klosin, Lemma 6.8, involutivity on the block algebra alone permits the alternating outer block. A symmetric polarization, or involutivity of the same transpose-conjugation on the full ambient matrix algebra, forces the positive sign there.
~~~~

**Evidence**

~~~~text
Over a field $F$ of characteristic different from two put
\[
 \mathcal B=
 \left\{\begin{pmatrix}a&0&b\\0&t&0\\ c&0&d\end{pmatrix}
           :a,b,c,d,t\in F\right\},\qquad
 C=\begin{pmatrix}0&0&1\\0&1&0\\-1&0&0\end{pmatrix},
 \qquad \tau_C(X)=CX^tC^{-1}.                                \tag{1}
\]
Then $\mathcal B\simeq M_2(F)\times F$, $\tau_C$ is an
anti-automorphism, and
\[
 \begin{gathered}
 C C^{-t}=\operatorname{diag}(-1,1,-1),\qquad
 \tau_C^2|_{\mathcal B}=1,\\
 \tau_C(E_{11})=E_{33},\qquad \tau_C(E_{22})=E_{22},\qquad
 \tau_C(E_{13})=-E_{13},\quad \tau_C(E_{31})=-E_{31}.
 \end{gathered}                                               \tag{2}
\]
The diagonal matrix in (2) lies in the centralizer of
$\mathcal B$ but is not scalar on $F^3$.  The determinant
pseudorepresentation is invariant under $\tau_C$.  Thus
determinant self-duality and outer-idempotent interchange alone
do not force the asserted positive action on the long block. In the proof of Berger–Klosin, Lemma 6.8, case 3, the matrix implementing transpose conjugation need only have $CC^{-t}$ in the centralizer of the image. The displayed centralizer allows distinct outer and middle scalars. If one assumes involutivity on all of $M_3(F)$, then $CC^{-t}$ is a scalar, so $C^t=\pm C$; an invertible skew-symmetric matrix of odd size is impossible when $2\ne0$. Thus $C$ is symmetric, and the opposite diagonal entries agree. This identifies the precise algebraic step where more information about the polarization is needed; the arithmetic deformation-rings assertion has additional hypotheses.
~~~~

**Scope**  
Comparison with the cited version. A counterexample may concern one step or an interpretation of a statement.

[Source](../../SOURCES.md#src-d02ababaae3e61) · brauer-additions-example-kt-bk2026-long-root-sign-scope · line 7 · [Original passage or record](https://arxiv.org/abs/2611.19007v1)
