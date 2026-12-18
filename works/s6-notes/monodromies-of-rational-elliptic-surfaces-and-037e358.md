# Monodromies of rational elliptic surfaces and extremal elliptic K3 surfaces

Mitsuaki Fukae

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## S6-IIIE08

**Documented** · subsection: Integral quotients and local formulas in Fukae's junction proof

Paper III, subsection 28.7, p. 765

*Version*  
arXiv:math/0205062v1, 7 May 2002; https://arxiv.org/abs/math/0205062v1

**Reading or claim**

~~~~text
This note concerns the original arXiv version (manFukae02), \texttt{math/0205062v1}, 7 May 2002. In the proof of Lemma~4.1, p.~22, the image of the rational orthogonal projection is identified with $L_k/V$, and the induced map from $W_2/U_1$ into a rational vector space is said to be injective. These assertions lose the possible torsion of both quotients. For a concrete example already in Table~3, no.~70, p.~36, one has $L_1=-E_8$ and $V=A_7\oplus A_1$ with the negative form. The two lattices have equal rank and $\det V=8\cdot2=16$, so $[L_1:V]=4$, whereas $V^\perp=0$. Thus the projection image is zero and $L_1/V$ has order four; the table specifies $\mathbb Z/4\mathbb Z$. The conclusion of Lemma~4.1 has an integral proof. For the $i$th local brane block, let $C_i$ be the image of its charge map \[ \mathbb Z^{m_i}\longrightarrow\mathbb Z^2, \qquad (Q_j)\longmapsto\sum_j Q_j(p_{i,j},q_{i,j}). \] Table~2, p.~18, gives $C_i=\mathbb Z(p_i,q_i)$ for $I_{n_i}$ and $C_i=\mathbb Z^2$ for every additive type: its displayed brane block contains $A,C$ or $A,B$, whose primitive charges are an integral basis. Conjugating a block preserves this surjectivity. Let $\widetilde W_i$ be the kernel supported in the $i$th block and put $\widetilde W=\bigoplus_i\widetilde W_i$. The map $w:\widetilde L_k\to W_2$ defined on p.~21 is surjective: lift each allowed integral local charge separately; the condition that their sum is zero puts the concatenated lift in $\widetilde L_k$. Its kernel is exactly $\widetilde W$. Formula~(17) and Lemma~3.1 identify $w(U_0)=U_1$, using charge coordinates for $U_1$. Consequently \[ W_2/U_1\simeq \widetilde L_k/(\widetilde W+U_0) \simeq (\widetilde L_k/U_0)/V \simeq L_k/V. \] The middle identification is the embedded-lattice identification in Theorem~3.1, p.~20. In the notation on pp.~19--20, $\widetilde V$ must denote the preimage $\widetilde W+U_0$ when $\widetilde V/U_0$ is used; the printed set $\{J+U_0:J\in\widetilde W\}$ already denotes its image in the quotient. Similarly, the local $\widetilde W_i$ in that definition must have zero coordinates outside its own block. Rational orthogonal projection then identifies the torsion-free quotient and its pairing. Taking the free and torsion parts of the integral isomorphism proves the stated Theorems~4.2--4.3 and Corollaries~4.2--4.3. In particular, the full integral section interpretation used in statements of the paper is retained. There are also local formula slips in the same version. In the displayed $I_{n_i}$ circuit matrix on p.~7, the lower-right entry must be $1-n_ip_iq_i$, as in the correct $I_1$ matrix on p.~14. This follows both from determinant one and from \[ (I-K_i)(x_i,y_i)^t =n_i(p_i y_i-q_i x_i)(p_i,q_i)^t. \] In the last matrix $Q$ in the proof of Proposition~3.2, p.~10, the undefined $\bar y_i$ must be $q_i$. Its upper-left entry is $n_{i+1}(p_{i+1}q_i-p_iq_{i+1})$, obtained by applying $I-K_{i+1}$ to the primitive charge $(p_i,q_i)^t$. At the end of the proof of Proposition~3.1, p.~9, the codomain of $\widetilde J$ is $\widetilde W_1$, not the subsequently defined $W_2$. In the first line on p.~12, the linearity expression for $\gamma=p\alpha+q\beta$ must retain the coefficients $p,q$. Finally, the proof of Lemma~3.2 on p.~13 drops the change of coordinates $B$ after its Smith calculation. Unimodularity of $B$ does not imply that $n_1x,n_2y$ are integral when $n_1x',n_2y'$ are integral. For example, take $n_1=1,n_2=2$, $B=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)$ and $(x',y')=(0,1/2)$. The correct conclusion, in the proof's initial variables, is \[ (r,s)^t=B(a/n_1,b/n_2)^t,\qquad a,b\in\mathbb Z. \] Substitution gives exactly the generators with columns $b_1/n_1,b_2/n_2$ in the correctly stated formula~(11). To justify the preceding equivalence of the matrices $M,N$, observe inductively that $N_i(r,s)^t$ integral for all $i$ is equivalent to each successive transported vector being congruent to $(r,s)^t$ modulo $\mathbb Z^2$; the same condition is expressed by the blocks of $M$. This repairs the proof without changing Lemma~3.2 or the null-sweep convention used here. Two model readers, each using GPT-6 Astra (OpenAI), ChatGPT Pro mode, independently checked the original images on pp.~7, 9--10, 12--13, 18--22 and~36, the counterexample, and all the local corrections and the integral exact sequence above. The authoring reader also read the original text on pp.~3--22 and Table~3 on p.~35 and reconstructed the example's two integral quotient Smith forms from its twelve brane charges. The independent reading is bounded to the listed images and this correction. The integral repair uses Theorem~3.1's embedded-lattice identification; the earlier cited topological elliptic-surface classification and its geometric prerequisites have not all been reconstructed. No human expert review is recorded.
~~~~

**Scope**  
Printed as subsection 28.7 on p. 765 of Paper III (v2).

**Attribution**  
The note states its own check: Two model readers, each using GPT-6 Astra (OpenAI), ChatGPT Pro mode, independently checked the original images on pp.~7, 9--10, 12--13, 18--22 and~36, the counterexample, and all the local corrections and the integral exact sequence above.

[Source](../../SOURCES.md#src-c311a6b5b61ce0) · IIIE08 · [Original passage or record](https://github.com/KokunoYumeto/s6-complex-structure-workbench/blob/7b15214d0b649d1c3dea5de25d8b7196c4f86144/papers/III/v2/S6_series_III.pdf)
