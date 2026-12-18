# Corrigendum: Simply connected asymmetric manifolds

Matthias Kreck

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## S6-IVE01

**Documented** · remark: Kreck's correction and rank-one spin bordism

pp. 254–255

*Version*  
Journal of Topology, 4(1):254–255, 2011; doi:10.1112/jtopol/jtq040

**Reading or claim**

~~~~text
Kreck's corrigendum (Kreck2011Corr, pp. 254--255) retracts Theorem~3 of Kreck2009: the spin-bordism transfer used there is nonzero, and the chosen trivialization does not commute with that transfer. The corrected conclusion concerns nonsmoothable topological examples. The uses of Kreck2009 here concern the twisted index and rank-one spin bordism, credited by Jin (Jin2026, p. 10); they do not invoke the retracted involution theorem. Jin's proof of Proposition~3.1 on p.~11 nevertheless expressly uses the argument of Kreck's \S8, so it is not an independent replacement for that argument. For clarity, the rank-one input admits the following direct verification. For a closed smooth spin six-manifold $N$ and an integral class $x\in H^2(N;\mathbb Z)$, set \[ k(N,x)=\langle x^3,[N]\rangle,\qquad A(N,x)=\frac{\langle4x^3-p_1(TN)x,[N]\rangle}{24}. \] Then \[ (A,k):\Omega^{\mathrm{Spin}}_6(\mathbb CP^\infty) \longrightarrow\mathbb Z^2 \] is an isomorphism. The twisted spin Dirac index theorem AtiyahSinger1968IIIE (Theorem (2.12), pp. 556--557, Proposition (2.17), p. 559, and \S5, especially Remark 2, p. 571) makes $A$ integral: the degree-six term of $e^x\widehat A(TN)$ is $(4x^3-p_1x)/24$. Reversing the spinor grading changes the sign of the index and does not change this integrality. Use the low-dimensional coefficient groups in MilnorSpin1963 (p. 201). In total degree six the spin Atiyah--Hirzebruch spectral sequence has exactly \[ E^2_{6,0}=\mathbb Z,\qquad E^2_{4,2}=\mathbb Z/2, \qquad E^2_{2,4}=\mathbb Z. \] The unnumbered lemma of Teichner (Teichner1993, p. 751) gives the two relevant $d_2$ maps as duals of $Sq^2$, with reduction modulo two on the integral row. They vanish because $Sq^2(u^2)=0$ for the degree-two generator $u$ of $H^*(\mathbb CP^\infty;\mathbb Z/2)$. Every other possible differential involving these entries is zero: its source or target has odd homological degree or a zero coefficient group, except possibly a map from a group of exponent two to $E_{2,4}=\mathbb Z$, which is also zero. The edge map is the pushed-forward fundamental class Teichner1993 (Proposition 2 and proof, pp. 751--752). Writing $F_4=\ker k$, the resulting filtration is \[ 0\longrightarrow\mathbb Z\langle g\rangle \longrightarrow F_4\longrightarrow\mathbb Z/2\longrightarrow0, \qquad 0\longrightarrow F_4\longrightarrow \Omega^{\mathrm{Spin}}_6(\mathbb CP^\infty) \xrightarrow{k}\mathbb Z\longrightarrow0. \] Here $g$ is represented by $S^2\times K$, with the marked class pulled back from $S^2$, where the orientation of the spin degree-four generator $K$ is chosen so that $\langle p_1(K),[K]\rangle=-48$; thus $A(g)=2$. For $h=c_1(\mathcal O(1))$ on $\mathbb CP^3$, the Euler sequence gives $c_1=4h$, $c_2=6h^2$, hence $w_2=0$ and $p_1=4h^2$. Consequently \[ a=[\mathbb CP^3,h],\qquad b=[\mathbb CP^3,2h]-8[\mathbb CP^3,h] \] have $(A,k)$-values $(0,1)$ and $(1,0)$. The odd value $A(b)=1$ shows that $b$ represents the nonzero class of $F_4/\mathbb Z\langle g\rangle$. An element of $\ker(A|_{F_4})$ therefore lies in $\mathbb Z\langle g\rangle$, on which $A$ is multiplication by two and is injective. Since $A(b)=1$, the map $A|_{F_4}$ is also surjective. The class $a$ splits the second sequence, proving the asserted isomorphism and the rank-one normalization used here. The rank-one verification above does not reconstruct the higher-rank bordism comparisons or the complete arguments of Kreck (Kreck2009, \S\S2 and 8). Milnor (MilnorSpin1963, p. 202) expressly omits the detailed homotopy computation of the coefficient groups. Those published groups are an input to this verification, rather than a coefficient theorem reproved here. There is a separate local correction to the unnumbered general twist-action formula at the bottom of Jin's p.~19 (Jin2026, Lemmas 4.5--4.6, pp. 17--19, and the explicit cases on p. 20). For a fixed index \(k\), write \([S]=\sum_i d_i[S_i]\) and \(\beta=n\alpha\), where \(\langle p_1(\xi_\alpha),[S^4]\rangle=4\). The action is \[ [T_k]\longmapsto[T_k]+n d_k \left(\sum_i d_i^2[S_i\circ\eta] +\sum_{i<j}d_i d_j[S_i,S_j]\right). \] The printed factor \(n/4\) and the repeated summation index in that line do not give this formula. Lemma~4.5 contributes the intersection number \(d_k\) times \(\langle p_1(\xi_\beta),[S^4]\rangle/4=n\), and Lemma~4.6 gives exactly the expression in parentheses. For rank one this is the cubic coefficient \(nd^3\), while Lemma~4.4 gives the Pontryagin pairing \(4nd\). At \(n=1\), \(d=1,2\), the resulting pairs are \((1,4)\) and \((8,8)\), agreeing with Jin's explicit cases and the rank-one normalization used here. This correction leaves that application and the separate seam-orientation comparison unchanged.
~~~~

**Scope**  
Printed as remark 34.1 on p. 1930 of Paper IV (v2).

**Attribution**  
The note does not state its own check level; the paper's PROVENANCE.md says who checked the paper.

[Source](../../SOURCES.md#src-4a8b5a6a4383da) · IVE01 · [Original passage or record](https://github.com/KokunoYumeto/s6-complex-structure-workbench/blob/7b15214d0b649d1c3dea5de25d8b7196c4f86144/papers/IV/v2/S6_series_IV.pdf)
