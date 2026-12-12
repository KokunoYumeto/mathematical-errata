# Stacks Project · crystalline

The Stacks Project Authors

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

13 reported

## TAG-e5281024475

**Reported** · tagged passage

07HC · crystalline.tex · 237 · lemma-describe-divided-power-envelope

*Version*  
2026-11-30

**Reading or claim**

~~~~text
\item $x_{t'}^{[m]}(x_t - f_t)$ where $m > 0$ and $t', t \in I$.
~~~~

**Correction or proposal**

~~~~text
\item $x_{t'}^{[m]}(x_t - f_t)$ where $m > 0$ and $t', t \in T$.
~~~~

**Evidence**

~~~~text
The variables and generators are indexed by T in the full statement; I is the divided-power ideal, not the indexing set. No change to the kernel theorem.
~~~~

**Attribution**  
OpenAI GPT-6 Astra (ChatGPT Pro mode)

[Source](../../SOURCES.md#src-14dbc76345807f) · row 37 · [Original passage or record](https://stacks.math.columbia.edu/tag/07HC)

## TAG-4ae226a6dc5

**Reported** · tagged passage

07KQ · crystalline.tex · 2768-2774 · crystalline-lemma-homotopy-tensor

*Version*  
Stratifications comparison

**Reading or claim**

~~~~text
If $I_* \subset A_*$ is a cosimplicial ideal, then the induced maps [between completions] are homotopic.
~~~~

**Correction or proposal**

~~~~text
If $\varphi_*$ and $\psi_*$ are homotopic, and $I_* \subset A_*$ is a cosimplicial ideal, then the induced maps [between completions] are homotopic.
~~~~

**Evidence**

~~~~text
The initial hypotheses require only two homomorphisms. Constant F_2, zero/identity maps, and I=0 refute the unconditional printed clause.
~~~~

[Source](../../SOURCES.md#src-2d2d9b1b9b11f7) · row 7 · [Original passage or record](https://stacks.math.columbia.edu/tag/07KQ)

## TAG-bef7c57895f

**Reported** · tagged passage

07KQ · crystalline.tex · 2768-2774 · crystalline-lemma-homotopy-tensor,item-completion

*Version*  
2026-11-28

**Reading or claim**

~~~~text
If $I_* \subset A_*$ is a cosimplicial ideal, then the induced
maps
$$
\varphi^\wedge_*, \psi^\wedge_* :
K_*^\wedge \longrightarrow M_*^\wedge
$$
between completions are homotopic.
~~~~

**Correction or proposal**

~~~~text
If $\varphi_*$ and $\psi_*$ are homotopic and $I_* \subset A_*$
is a cosimplicial ideal, then the induced
maps
$$
\varphi^\wedge_*, \psi^\wedge_* :
K_*^\wedge \longrightarrow M_*^\wedge
$$
between completions are homotopic.
~~~~

**Evidence**

~~~~text
Set A_*=K_*=M_*=constant F2,I_*=0,phi=0,psi=id. All completions and maps are unchanged. For an elementary homotopy, naturality at alpha=id_[1] and the two maps[0]->[1] forces h_1,id=h_0,0=h_0,1. Therefore every elementary step, and every finite zigzag, has equal endpoints. The distinct maps0 andid contradict the unconditional printed07KQ item(4). The existing proof2825-2833 already completes a given homotopy; the added premise restores its stated scope.
~~~~

**Attribution**  
OpenAI GPT-6 Astra (ChatGPT Pro mode)

[Source](../../SOURCES.md#src-d77c273a32c361) · row 1 · [Original passage or record](https://stacks.math.columbia.edu/tag/07KQ)

## TAG-2c5c5c0c317

**Reported** · tagged passage

07KQ · crystalline.tex · 2780 · crystalline-lemma-homotopy-tensor

*Version*  
Stratifications comparison

**Reading or claim**

~~~~text
h : M_* \longrightarrow \Hom(\Delta[1], N_*)
~~~~

**Correction or proposal**

~~~~text
h : K_* \longrightarrow \Hom(\Delta[1], M_*)
~~~~

**Evidence**

~~~~text
The statement has source K_* and target M_*; N_* is undefined.
~~~~

[Source](../../SOURCES.md#src-2d2d9b1b9b11f7) · row 8 · [Original passage or record](https://stacks.math.columbia.edu/tag/07KQ)

## TAG-3a4aa368627

**Reported** · tagged passage

07KQ · crystalline.tex · 2780-2793 · crystalline-lemma-homotopy-tensor,proof

*Version*  
2026-11-28

**Reading or claim**

~~~~text
Let $h : M_* \longrightarrow \Hom(\Delta[1], N_*)$ be the given
homotopy. In degree $n$ we have
$$
h_n = (h_{n, \alpha}) :
K_n \longrightarrow
\prod\nolimits_{\alpha \in \Delta[1]_n} K_n
$$
see Simplicial, Section \ref{simplicial-section-homotopy-cosimplicial}.
In order for a collection of $h_{n, \alpha}$ to form a homotopy,
it is necessary and sufficient if for every $f : [n] \to [m]$ we
have
$$
h_{m, \alpha} \circ M_*(f) = N_*(f) \circ h_{n, \alpha \circ f}
$$
~~~~

**Correction or proposal**

~~~~text
Let $h : K_* \longrightarrow \Hom(\Delta[1], M_*)$ be the given
homotopy. In degree $n$ we have
$$
h_n = (h_{n, \alpha}) :
K_n \longrightarrow
\prod\nolimits_{\alpha \in \Delta[1]_n} M_n
$$
see Simplicial, Section \ref{simplicial-section-homotopy-cosimplicial}.
In order for a collection of $h_{n, \alpha}$ to form a homotopy,
it is necessary and sufficient if for every $f : [n] \to [m]$ we
have
$$
h_{m, \alpha} \circ K_*(f) = M_*(f) \circ h_{n, \alpha \circ f}
$$
~~~~

**Evidence**

~~~~text
The lemma declares maps K_*->M_* and no N_*. Every component used in2828-2831 is K_n->M_n; these substitutions make the introductory homotopy and naturality equation have those declared types.
~~~~

**Attribution**  
OpenAI GPT-6 Astra (ChatGPT Pro mode)

[Source](../../SOURCES.md#src-d77c273a32c361) · row 2 · [Original passage or record](https://stacks.math.columbia.edu/tag/07KQ)

## TAG-9ae0fd2a903

**Reported** · tagged passage

07KQ · crystalline.tex · 2785 · crystalline-lemma-homotopy-tensor

*Version*  
Stratifications comparison

**Reading or claim**

~~~~text
\prod\nolimits_{\alpha \in \Delta[1]_n} K_n
~~~~

**Correction or proposal**

~~~~text
\prod\nolimits_{\alpha \in \Delta[1]_n} M_n
~~~~

**Evidence**

~~~~text
The components of the homotopy have target M_n.
~~~~

[Source](../../SOURCES.md#src-2d2d9b1b9b11f7) · row 9 · [Original passage or record](https://stacks.math.columbia.edu/tag/07KQ)

## TAG-b3ee4abf845

**Reported** · tagged passage

07KQ · crystalline.tex · 2792 · crystalline-lemma-homotopy-tensor

*Version*  
Stratifications comparison

**Reading or claim**

~~~~text
h_{m, \alpha} \circ M_*(f) = N_*(f) \circ h_{n, \alpha \circ f}
~~~~

**Correction or proposal**

~~~~text
h_{m, \alpha} \circ K_*(f) = M_*(f) \circ h_{n, \alpha \circ f}
~~~~

**Evidence**

~~~~text
Both sides must have source K_n and target M_m; compare the read homotopy equation Tag07KB.
~~~~

[Source](../../SOURCES.md#src-2d2d9b1b9b11f7) · row 10 · [Original passage or record](https://stacks.math.columbia.edu/tag/07KQ)

## TAG-4735f293715

**Reported** · tagged passage

07KQ · crystalline.tex · 2813 · crystalline-lemma-homotopy-tensor

*Version*  
Stratifications comparison

**Reading or claim**

~~~~text
\wedge_{A_n}(K_n)
~~~~

**Correction or proposal**

~~~~text
\wedge^i_{A_n}(K_n)
~~~~

**Evidence**

~~~~text
The map is the ith exterior power; the target already has the exponent i.
~~~~

[Source](../../SOURCES.md#src-2d2d9b1b9b11f7) · row 11 · [Original passage or record](https://stacks.math.columbia.edu/tag/07KQ)

## TAG-6d4dfb1666c

**Reported** · tagged passage

07LJ · crystalline.tex · 4148 · crystalline-example-torsion

*Version*  
2026-11-28

**Reading or claim**

~~~~text
delta_p(ax²+bxy+cy²+du+ev+fuv)=a^p u+c^p v
~~~~

**Correction or proposal**

~~~~text
For p=2 use delta_2(ax²+bxy+cy²+du+ev+fuv)=a²u+c²v+de uv; leave the displayed p>2 formula unchanged.
~~~~

**Evidence**

~~~~text
At p=2 the displayed map sends u,v,u+v to0. In the monomial quotient B, uv is a nonzero basis monomial. Condition(3) of07GS requires delta2(u+v)=delta2(u)+uv+delta2(v)=uv. For the repair write an element of K in its basis x²,xy,y²,u,v,uv. The corrected map a²u+c²v+de uv has square relation2!delta2(z)=z²=0. Its polarization is (d1 e2+d2 e1)uv=z1 z2, exactly the required addition term. For any b in B with constant coefficient lambda, multiplication gives bz=lambda z plus a multiple of uv; the correction ignores that uv coefficient, so delta2(bz)=lambda² delta2(z). Also b²=lambda²+alpha²x²+beta²y² and x²,y² annihilate the image span(u,v,uv), hence b²delta2(z)=lambda²delta2(z). These are exactly all three07GS conditions, so the repaired p=2 map extends uniquely to divided powers with the same specified values on x²,xy,y².
~~~~

**Attribution**  
OpenAI GPT-6 Astra (ChatGPT Pro mode)

[Source](../../SOURCES.md#src-d77c273a32c361) · row 8 · [Original passage or record](https://stacks.math.columbia.edu/tag/07LJ)

## TAG-5fbc71038c9

**Reported** · tagged passage

07MS · crystalline.tex · 4685 · crystalline-remark-base-change

*Version*  
2026-11-28

**Reading or claim**

~~~~text
L(S' \to S)^*R\tau_{X'/S', *}\mathcal{F}'
~~~~

**Correction or proposal**

~~~~text
L(S \to S')^*R\tau_{X'/S', *}\mathcal{F}'
~~~~

**Evidence**

~~~~text
The governing 07MJ setup at4365 is the map of divided-power schemes S->S'. The source of the displayed derived pullback is a complex on S', and its target is a complex on S. Hence its underlying morphism is S->S'. This is confirmed by the same remark's affine formula at4694, tensoring an A'-complex with A along A'->A. Reversing only the printed arrow gives that exact functor.
~~~~

**Attribution**  
OpenAI GPT-6 Astra (ChatGPT Pro mode)

[Source](../../SOURCES.md#src-d77c273a32c361) · row 5 · [Original passage or record](https://stacks.math.columbia.edu/tag/07MS)

## TAG-ee0a4079f0c

**Reported** · tagged passage

07MU · crystalline.tex · 4733 · crystalline-remark-base-change-isomorphism

*Version*  
2026-11-28

**Reading or claim**

~~~~text
a Koszul-regular sequence in $A'/I'$
~~~~

**Correction or proposal**

~~~~text
a Koszul-regular sequence in $A'/I'[x_1, \ldots, x_n]$
~~~~

**Evidence**

~~~~text
The immediately preceding presentation C'=A'/I'[x_1,...,x_n]/(bar f'_1,...,bar f'_c) places the displayed equations in the polynomial algebra, which is the ring in which the local complete-intersection equations form the sequence. Retaining the base A'/I' alone leaves the stated elements in an unspecified ring. The proposed correction uses the exact ambient ring already present in that presentation.
~~~~

**Attribution**  
OpenAI GPT-6 Astra (ChatGPT Pro mode)

[Source](../../SOURCES.md#src-d77c273a32c361) · row 7 · [Original passage or record](https://stacks.math.columbia.edu/tag/07MU)

## TAG-b58169bb7e2

**Reported** · tagged passage

07MU · crystalline.tex · 4749,4757 · crystalline-remark-base-change-isomorphism

*Version*  
2026-11-28

**Reading or claim**

~~~~text
\xi_1-f'_1,\ldots,\xi_n-f'_n and \xi_1-f_1,\ldots,\xi_n-f_n
~~~~

**Correction or proposal**

~~~~text
\xi_1-f'_1,\ldots,\xi_c-f'_c and \xi_1-f_1,\ldots,\xi_c-f_c
~~~~

**Evidence**

~~~~text
The presentation at4732 has n polynomial coordinates and c equations f'_1,...,f'_c. The actual divided-power polynomial rings at4746 and4755 introduce exactly c variables xi_1,...,xi_c and quotients by xi_i-f_i. The two later sequences therefore end at c; the symbols xi_i and f_i for i>c have not been defined. This correction matches the actual displayed ideals, without altering the geometric hypotheses.
~~~~

**Attribution**  
OpenAI GPT-6 Astra (ChatGPT Pro mode)

[Source](../../SOURCES.md#src-d77c273a32c361) · row 6 · [Original passage or record](https://stacks.math.columbia.edu/tag/07MU)

## TAG-74c9fe827aa

**Reported** · tagged passage

07N4 · crystalline.tex · 5565 · crystalline-remark-F-crystal-variants

*Version*  
2026-11-27

**Reading or claim**

~~~~text
L K\det(L)\det(M)=L K L L'\det(M)=L p^i L'\det(M)
~~~~

**Correction or proposal**

~~~~text
L K\det(L)\det(K)=L K L L'\det(K)=L p^i L'\det(K)
~~~~

**Evidence**

~~~~text
The preceding lines introduce matrices K,L and define K'=p^{ri}K, j=ri+i; M is undeclared. The given identity KL=p^i I gives det(K)det(L)=p^{ri}. Therefore LK'=LK det(L)det(K)=LKLL' det(K)=Lp^iL' det(K)=p^i det(L)det(K)I=p^j I. Replacing all three occurrences of det(M) on this line by det(K) supplies exactly that stated computation.
~~~~

**Attribution**  
OpenAI GPT-6 Astra (ChatGPT Pro mode)

[Source](../../SOURCES.md#src-d77c273a32c361) · row 4 · [Original passage or record](https://stacks.math.columbia.edu/tag/07N4)
