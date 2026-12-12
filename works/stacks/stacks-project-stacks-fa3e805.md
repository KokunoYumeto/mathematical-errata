# Stacks Project · stacks

The Stacks Project Authors

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

41 editorial · 35 proposed

## MC-STK-ERR-1788

**Proposed** · source correction

stacks.tex · 639

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
\mathit{Isom}
~~~~

**Correction or proposal**

~~~~text
\mathit{Mor}
~~~~

**Evidence**

~~~~text
Definition-stack requires Mor(x,y) to be a sheaf. Fullness gives equality of the Hom sets in the fibre categories with those in the ambient stack, using the same chosen cartesian lifts; the restriction maps are then the same uniquely factored arrows. Thus the required Mor presheaf, not only its Isom subpresheaf, inherits the sheaf condition.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1788
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1788 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L6)

## MC-STK-ERR-1789

**Proposed** · source correction

stacks.tex · 675

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
\mathit{Mor}_{\mathcal{S}_1}(F(x), F(y))
~~~~

**Correction or proposal**

~~~~text
\mathit{Mor}_{\mathcal{S}_2}(F(x), F(y))
~~~~

**Evidence**

~~~~text
F maps S1 to S2, so its image objects belong to S2. At f:V->U the exact map sends phi to beta_V^{-1} F(phi) alpha_V, where alpha_V:f^*F(x)->F(f^*x) and beta_V:f^*F(y)->F(f^*y) are the unique comparison isomorphisms commuting with the cartesian projections. Its inverse sends psi to the unique phi with F(phi)=beta_V psi alpha_V^{-1}, by full faithfulness of F on the fibre. Both maps commute with restrictions by uniqueness of cartesian factorization. Thus this is an isomorphism of the displayed presheaves, with precisely the corrected target subscript.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1789
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1789 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L7)

## MC-STK-ERR-1796

**Proposed** · source correction

stacks.tex · 1037

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
Let $\mathcal{C}$ be a category.
~~~~

**Correction or proposal**

~~~~text
Let $\mathcal{C}$ be a site.
~~~~

**Evidence**

~~~~text
Restore the site hypothesis required by the defined 2-category of stacks in groupoids and both stack lemmas invoked in the proof. A topology is needed to give meaning to descent and to the stack condition.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1796
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1796 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L14)

## MC-STK-ERR-1798

**Proposed** · source correction

stacks.tex · 1284

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
under $G'$ in $\mathcal{S}_1$
~~~~

**Correction or proposal**

~~~~text
under $G'$ in $\mathcal{S}_2$
~~~~

**Evidence**

~~~~text
G prime is the projection from S2 times over S1 T1 to S2. It sends (id_x,gamma) to id_x, an arrow in (S2)_U. Restore that target category.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1798
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1798 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L16)

## MC-STK-ERR-1800

**Proposed** · source correction

stacks.tex · 1346

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
f^*y
~~~~

**Correction or proposal**

~~~~text
h^*y
~~~~

**Evidence**

~~~~text
The presheaf is evaluated at h:V->U. Its pair consists of x in S_V and an arrow f:F(x)->h^*y in T_V; f is a fibre arrow and cannot serve as a base-change arrow to U. Under a map k:W->V over U, restrict x and f and use the cartesian comparison k^*h^*y -> (h k)^*y. This gives the same isomorphism class independently of cartesian choices. The corrected formula has the exact object type used throughout both descent arguments.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1800
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1800 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L18)

## MC-STK-ERR-1802

**Proposed** · source correction

stacks.tex · 1581

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
strongly cartesian objects
~~~~

**Correction or proposal**

~~~~text
strongly cartesian morphisms
~~~~

**Evidence**

~~~~text
Cartesianness is a property of arrows. For a strongly cartesian a:y->x over u and a locally represented b:z->x over u v, each local representative b_i factors uniquely as a c_i, with c_i over the prescribed v on that cover. On pairwise overlaps the c_i agree by uniqueness of cartesian factorization. They define a locally defined morphism c:z->y, and the same uniqueness on a common refinement proves that c is unique. Thus G^2 preserves the original strongly cartesian morphisms.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1802
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1802 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L20)

## MC-STK-ERR-1804

**Proposed** · source correction

stacks.tex · 724

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
The $(2, 1)$-category of stacks
~~~~

**Correction or proposal**

~~~~text
The $2$-category of stacks
~~~~

**Evidence**

~~~~text
The preceding definition includes all natural transformations over C, not only invertible ones. To see the distinction exactly, take the one-object one-arrow site with its identity covering. For any small category A, A->C is a stack: it is fibred using identity pullbacks, every Hom presheaf is a sheaf, and descent for the sole identity covering is effective. Take A to be the terminal category and B to be the category with objects 0,1 and a single nonidentity arrow a:0->1. The two functors A->B selecting 0 and 1 preserve cartesian arrows, and a gives a noninvertible 2-morphism. Therefore the defined category of stacks is a 2-category and is not in general a (2,1)-category. Its 2-fibre-product construction and the given proof still apply in this 2-category.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1804
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1804 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L22)

## MC-STK-ERR-1805

**Proposed** · source correction

stacks.tex · 1381, 1393

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
F(\varphi_{ij}) = \beta_j|_{U_i \times_U U_j} \circ
(\beta_i|_{U_i \times_U U_j})^{-1}
[…]
\varphi_{ij} = \alpha_j|_{U_i \times_U U_j} \circ
(\alpha_i|_{U_i \times_U U_j})^{-1}
~~~~

**Correction or proposal**

~~~~text
F(\varphi_{ij}) = (\beta_j|_{U_i \times_U U_j})^{-1} \circ
\beta_i|_{U_i \times_U U_j}
[…]
\varphi_{ij} = (\alpha_j|_{U_i \times_U U_j})^{-1} \circ
\alpha_i|_{U_i \times_U U_j}
~~~~

**Evidence**

~~~~text
Definition-descent-data has phi_ij:pr_0^*x_i->pr_1^*x_j. Here beta_i:F(x_i)->y|Ui and beta_j:F(x_j)->y|Uj. On Ui times_U Uj, the descent compatibility is beta_j F(phi_ij)=beta_i, so F(phi_ij)=beta_j^{-1} beta_i. Likewise alpha_i:x_i->x|Ui and alpha_j:x_j->x|Uj give alpha_j phi_ij=alpha_i. With beta_i=beta|Ui F(alpha_i), the corrected first equation yields F(phi_ij)=F(alpha_j)^{-1} F(alpha_i)=F(alpha_j^{-1} alpha_i), and fibre faithfulness gives phi_ij=alpha_j^{-1} alpha_i. Every restriction in the edited formulas is retained. These equations show precisely that the obtained object x realizes the original descent datum.
~~~~

**Scope**

~~~~text
Single proposal with 2 linked edits. Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1805
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1805 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L23)

## MC-STK-ERR-1806

**Proposed** · source correction

stacks.tex · 1699

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
morphisms in $F(U)$
~~~~

**Correction or proposal**

~~~~text
morphisms in $F'(U)$
~~~~

**Evidence**

~~~~text
The preceding item defines Hom sets between descent-data objects in F prime(U), by common refinements; the following item defines F prime(h). The composition just constructed is composition in F prime(U), not in the original category F(U).
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1806
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1806 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L24)

## MC-STK-ERR-1808

**Proposed** · source correction

stacks.tex · 1766

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
agreeing with $G(x_i)$
~~~~

**Correction or proposal**

~~~~text
agreeing with $F(x_i)$
~~~~

**Evidence**

~~~~text
F:S->X sends x_i to y_i=F(x_i), and y is obtained by effective descent of the y_i in X. Therefore its restrictions are isomorphic to F(x_i). G(x_i) lies instead in S prime and cannot be the displayed local object in X.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1808
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1808 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L26)

## MC-STK-ERR-1814

**Proposed** · source correction

stacks.tex · 2151

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
\mathit{I}(q(x_i))
~~~~

**Correction or proposal**

~~~~text
\mathit{I}(q(y_i))
~~~~

**Evidence**

~~~~text
The base functors are p:X->C and q:Y->C, with q F=p. Since F(x_i)=y_i, p(x_i)=q(y_i). The local arrow F(psi_i) therefore defines the section of Isom_Y(F(x),y) over q(y_i), with the cartesian comparison between F(x)|q(y_i) and F(x|q(y_i)) and the covering identification of y_i with y|q(y_i). The expression q(x_i) is undefined because x_i belongs to X.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1814
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1814 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L32)

## MC-STK-ERR-1815

**Proposed** · source correction

stacks.tex · 2218

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
By our assumption that $\mathcal{Y}$ is a stack over $\mathcal{C}$
~~~~

**Correction or proposal**

~~~~text
By our assumption that $\mathcal{Y}$ is a stack over $\mathcal{X}$
~~~~

**Evidence**

~~~~text
The available hypothesis is q:Y->X a stack for the inherited topology on X. The preceding descent datum is over the covering {x|Ui->x} of X; applying this hypothesis supplies its descent object. Invoking Y/C would invoke the conclusion being proved.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1815
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1815 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L33)

## MC-STK-ERR-1817

**Proposed** · source correction

stacks.tex · 2448, 2449

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
$F'(x'_i) = x_i$
[…]
$G'(x'_i) = y'_i$
~~~~

**Correction or proposal**

~~~~text
$F'(x'_i) = y'_i$
[…]
$G'(x'_i) = x_i$
~~~~

**Evidence**

~~~~text
The tuple x prime_i=(U,y prime_i,x_i,alpha_i) is in Y prime times_Y X. By the displayed square, F prime is its Y prime projection and G prime is its X projection. The two corrected equations therefore follow directly from the specified objects and functors.
~~~~

**Scope**

~~~~text
Single proposal with 2 linked edits. Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1817
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1817 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L35)

## MC-STK-ERR-1820

**Proposed** · source correction

stacks.tex · 2739, 2740

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
(a, \beta) : (U, y) \to (U, y')
[…]
(a, \beta') : (U, y'') \to (U, y)
~~~~

**Correction or proposal**

~~~~text
(a, \beta) : (U, y) \to (U', y')
[…]
(a, \beta') : (U, y'') \to (U', y')
~~~~

**Evidence**

~~~~text
Both arrows lift the fixed a:U->U prime and both underlying arrows beta:y->y prime and beta prime:y double-prime->y prime have common target y prime. Their target objects must therefore both be (U prime,y prime). The cartesian properties then give a unique vertical isomorphism (id_U,iota) from (U,y) to (U,y double-prime) satisfying beta=beta prime iota, proving the stated comparison.
~~~~

**Scope**

~~~~text
Single proposal with 2 linked edits. Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1820
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1820 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L38)

## MC-STK-ERR-1821

**Proposed** · source correction

stacks.tex · 2774, 2775

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
(u^p\mathcal{S})_U = \mathcal{S}_U
[…]
(u^p\mathcal{S})_{U'} = \mathcal{S}_{U'}
~~~~

**Correction or proposal**

~~~~text
(u^p\mathcal{S})_U = \mathcal{S}_{u(U)}
[…]
(u^p\mathcal{S})_{U'} = \mathcal{S}_{u(U')}
~~~~

**Evidence**

~~~~text
The functor p:S->D takes values in D. The fibre of the pullback over U consists of pairs (U,y) with p(y)=u(U), and fibre arrows (id_U,beta) with p(beta)=id_u(U). The projection to y and beta has inverse y->(U,y), beta->(id_U,beta), giving the declared identification with S_u(U). The same applies over U prime. Under these identifications, a^*(U prime,y prime)=(U,u(a)^*y prime), exactly as the next displayed formula states.
~~~~

**Scope**

~~~~text
Single proposal with 2 linked edits. Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1821
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1821 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L39)

## MC-STK-ERR-1823

**Proposed** · source correction

stacks.tex · 2452

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
$F(a_i) = G(b')|_{U_i}$. Then $(b'|_{U_i}, a_i)$ is a morphism
~~~~

**Correction or proposal**

~~~~text
$F(a_i) = \alpha_2|_{U_i} \circ G(b')|_{U_i} \circ
(\alpha_1|_{U_i})^{-1}$. Then $(b'|_{U_i}, a_i)$ is a morphism
~~~~

**Evidence**

~~~~text
The original tuple comparison maps are alpha_k:G(y prime_k)->F(x_k). Given b prime:y prime_1->y prime_2, the required arrow between F(x_1) and F(x_2) is alpha_2 G(b prime) alpha_1^{-1}. Gerbe condition (2)(b) gives local lifts a_i of this exact arrow. Multiplying the corrected equation on the right by alpha_1|Ui gives F(a_i) alpha_1|Ui=alpha_2|Ui G(b prime)|Ui, which is precisely the square defining the fibre-product morphism (b prime|Ui,a_i).
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1823
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1823 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L41)

## MC-STK-ERR-1827

**Proposed** · source correction

stacks.tex · 2906

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
\phi'_1 = (\phi_1, \phi')
~~~~

**Correction or proposal**

~~~~text
\phi'_1 = (\phi_1, \phi' \circ b)
~~~~

**Evidence**

~~~~text
The two components into u(U1) and u(U prime) must both start at V1. The first is phi1; the second is phi prime b. They have the same composite to u(U), since u(a) phi1=phi b and u(c) phi prime=phi. Therefore the pullback universal property supplies the indicated map phi prime_1:V1->u(U prime_1).
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1827
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1827 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L45)

## MC-STK-ERR-1828

**Proposed** · source correction

stacks.tex · 2909

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
p(\gamma_1) = \phi'_1
~~~~

**Correction or proposal**

~~~~text
p(\gamma_1) = c'
~~~~

**Evidence**

~~~~text
The functor p:S->C sends gamma1:x prime_1->x1 to the projection c prime:U prime_1->U1. The map phi prime_1 instead lies in D and determines the structure map of the new triple.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1828
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1828 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L46)

## MC-STK-ERR-1829

**Proposed** · source correction

stacks.tex · 2916, 2918

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
(U_1, \phi_1 : V_1 \to u(U'_1), x'_1)
[…]
(U, \phi : V \to u(U'), x')
~~~~

**Correction or proposal**

~~~~text
(U'_1, \phi'_1 : V_1 \to u(U'_1), x'_1)
[…]
(U', \phi' : V \to u(U'), x')
~~~~

**Evidence**

~~~~text
The object x prime_1 lies over U prime_1 and its structure map is phi prime_1:V1->u(U prime_1); x prime lies over U prime and its map is phi prime:V->u(U prime). These are exactly the source and target of (a prime,b,alpha prime), where p(alpha prime)=a prime and u(a prime) phi prime_1=phi prime b.
~~~~

**Scope**

~~~~text
Single proposal with 2 linked edits. Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1829
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1829 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L47)

## MC-STK-ERR-1830

**Proposed** · source correction

stacks.tex · 2925

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
(U_1, \phi : V_1 \to u(U_1), x_1)
~~~~

**Correction or proposal**

~~~~text
(U_1, \phi_1 : V_1 \to u(U_1), x_1)
~~~~

**Evidence**

~~~~text
The target is the original object X1 with structure map phi1, as defined at 2891. The arrow (c prime,id_V1,gamma1) satisfies u(c prime) phi prime_1=phi1 and belongs to R because gamma1 is cartesian.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1830
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1830 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L48)

## MC-STK-ERR-1832

**Proposed** · source correction

stacks.tex · 2943

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
(U', \phi : V \to u(U'), x')
~~~~

**Correction or proposal**

~~~~text
(U', \phi' : V \to u(U'), x')
~~~~

**Evidence**

~~~~text
The target structure map has codomain u(U prime) and is phi prime=u(c) phi. The source phi:V->u(U) is retained, so the same symbol no longer denotes two differently typed arrows.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1832
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1832 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L50)

## MC-STK-ERR-1833

**Proposed** · source correction

stacks.tex · 2952

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
\phi_1 = u(d) \circ \phi_1
~~~~

**Correction or proposal**

~~~~text
\phi_1 = u(d) \circ \phi_2
~~~~

**Evidence**

~~~~text
Because b=b prime, u(a) phi1=phi b=phi b prime=u(a prime) phi1. The equalizer u(d):u(U2)->u(U1) therefore gives the unique phi2:V1->u(U2) with u(d) phi2=phi1, as required for the new source object.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1833
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1833 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L51)

## MC-STK-ERR-1834

**Proposed** · source correction

stacks.tex · 2953

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
p(\delta) = u(d)
~~~~

**Correction or proposal**

~~~~text
p(\delta) = d
~~~~

**Evidence**

~~~~text
The arrow delta:x2->x1 is a cartesian lift under p:S->C of d:U2->U1. Its p-image is d, while u(d) is the image of that base arrow in D. The lift gives p(x2)=U2 and p(alpha delta)=ad=a prime d=p(alpha prime delta).
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1834
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1834 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L52)

## MC-STK-ERR-1835

**Proposed** · source correction

stacks.tex · 3017

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
b_1 : U \to U_1
~~~~

**Correction or proposal**

~~~~text
b_1 : V \to V_1
~~~~

**Evidence**

~~~~text
p_p has codomain D; X lies over V, X1 over V1, and b:V1->V2. Thus p_p(f2)=b b1 has b1:V->V1. This is the base map required for the cartesian factorization X->X1.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1835
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1835 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L53)

## MC-STK-ERR-1836

**Proposed** · source correction

stacks.tex · 3026

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
p(f'_1) = b_1
~~~~

**Correction or proposal**

~~~~text
p_p(f'_1) = b_1
~~~~

**Evidence**

~~~~text
The arrow f prime_1 lies in the localized category u_p S, whose structural functor is p_p:u_p S->D, extending p_pp. Since r lies over id_V, passing between f1 and f prime_1 leaves its base arrow b1 unchanged.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1836
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1836 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L54)

## MC-STK-ERR-1837

**Proposed** · source correction

stacks.tex · 3084

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
r' \circ r \in R
~~~~

**Correction or proposal**

~~~~text
r \circ r' \in R
~~~~

**Evidence**

~~~~text
The arrows are r:X prime->X and r prime:X double-prime->X prime. Their composite with domain X double-prime is r r prime, the denominator in the refined roof at 3091.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1837
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1837 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L55)

## MC-STK-ERR-1838

**Proposed** · source correction

stacks.tex · 3088, 3096

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
(a_2, b_2, \alpha_2) \circ r'
[…]
(a_2, b_2, \alpha_2).
~~~~

**Correction or proposal**

~~~~text
(a_2, b_2, \alpha_2) \circ r \circ r'
[…]
(a_2, b_2, \alpha_2) \circ r.
~~~~

**Evidence**

~~~~text
The numerator f2=(a2,b2,alpha2) has domain X, while f1,f prime_1 have domain X prime. Comparing their roofs over a common X double-prime requires f f1 r prime=f f prime_1 r prime=f2 r r prime. After refining and renaming X double-prime to X prime, the denominator remains r:X prime->X, so the equation is f f1=f f prime_1=f2 r. Its C-base and fibre-arrow components are precisely a a1=a a prime_1=a2 c and alpha alpha1=alpha alpha prime_1=alpha2 gamma at 3102-3103.
~~~~

**Scope**

~~~~text
Single proposal with 2 linked edits. Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1838
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1838 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L56)

## MC-STK-ERR-1840

**Proposed** · source correction

stacks.tex · 3113

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
lifting $\gamma$
~~~~

**Correction or proposal**

~~~~text
lifting $c'$
~~~~

**Evidence**

~~~~text
The new arrow gamma prime:x double-prime->x prime is the cartesian lift of the equalizer inclusion c prime:U double-prime->U prime under p:S->C. The old gamma:x prime->x is already a morphism of S, so is not a base arrow that p can lift. With the corrected lift, the precomposed fibre arrows have equal p-images; cartesianness of alpha then gives their equality.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1840
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1840 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L58)

## MC-STK-ERR-1841

**Proposed** · source correction

stacks.tex · 2912

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
$\alpha' : x'_1 \to x'$ with $p(\alpha') = a'$.
~~~~

**Correction or proposal**

~~~~text
$\alpha' : x'_1 \to x'$ with $p(\alpha') = a'$ and
$\gamma \circ \alpha' = \alpha \circ \gamma_1$.
~~~~

**Evidence**

~~~~text
The cartesian property of gamma lifts the particular arrow alpha gamma1 over ac prime=ca prime. It supplies the unique alpha prime over a prime whose composite with gamma is alpha gamma1; its base alone does not specify it uniquely. This exact equation also proves the square required by RMS2.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1841
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1841 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L59)

## MC-STK-ERR-1843

**Proposed** · source correction

stacks.tex · 3205

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
H((\alpha, a) : x/U \to x'/U') = G'(a, u(a), \alpha)
~~~~

**Correction or proposal**

~~~~text
H(\alpha/a : x/U \to x'/U') = (a, G'(a, u(a), \alpha))
~~~~

**Evidence**

~~~~text
The defined source-arrow notation is alpha/a. A target arrow in u^p T consists of its C-base a and its T-arrow beta. Here beta=G prime(a,u(a),alpha) has q-image u(a), because G is over D. Hence the complete ordered pair is exactly (a,G prime(a,u(a),alpha)); it maps the object H(x/U) to H(x prime/U prime) with the types declared at 3201. Composition is componentwise: the C-components compose to a prime a and the T-components compose by functoriality of G prime; identities likewise have both required components.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1843
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1843 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L61)

## MC-STK-ERR-1847

**Proposed** · source correction

stacks.tex · 625

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
$x$ is an object of $\mathcal{S}'$, then $y$ is isomorphic to an
object of $\mathcal{S}'$,
~~~~

**Correction or proposal**

~~~~text
$x$ is an object of $\mathcal{S}'$, then $y$ is isomorphic in
$\mathcal{S}_{p(y)}$ to an object of $\mathcal{S}'$,
~~~~

**Evidence**

~~~~text
The literal unqualified condition permits changing the base object. Take the two-object groupoid with objects A,B and one arrow between each pair, all singleton-isomorphism covers, S=C with p=id, and S prime the full subcategory on A. S is a stack with terminal fibres. Every object of S is isomorphic to A, so all three original conditions hold, but S prime has no object over B and cannot lift B->A. With the corrected condition, an ambient cartesian lift c:y->x over f:V->U can be composed with a vertical isomorphism e:y prime->y from an S prime object; c e is an S prime cartesian lift by fullness. The inclusion preserves cartesian arrows by comparison with these lifts. Moreover any total isomorphism z->t with t in S prime, over h:U->W, becomes vertical by composing with the inverse of a cartesian S prime lift t_U->t of h. Thus the original condition (3) gives the fibre isomorphism needed for descent. The complete proof, including the exact natural Mor comparison and all descent comparison maps, is in SUBSTACK_VERTICAL_DERIVATION_20260923.md, Sections 3-7.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1847
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1847 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L65)

## MC-STK-ERR-1849

**Proposed** · source correction

stacks.tex · 3279

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
r : X' \to Y
~~~~

**Correction or proposal**

~~~~text
r : X' \to X
~~~~

**Evidence**

~~~~text
A roof representing f:X->Y has numerator X prime->Y and denominator r:X prime->X; in the localization it is Q(numerator) Q(r)^{-1}. Restore the denominator target X.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1849
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1849 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L67)

## MC-STK-ERR-1855

**Proposed** · source correction

stacks.tex · 3464

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
\Mor_{(u_p\mathcal{S})_U}
~~~~

**Correction or proposal**

~~~~text
\Mor_{(u_p\mathcal{S})_{u(U)}}
~~~~

**Evidence**

~~~~text
The category u_p S is over D. The canonical functor c prime sends x over U to (U,id_u(U),x), whose D-base is u(U). Therefore its Hom set between c prime(x) and c prime(y) is taken in the fibre over u(U).
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1855
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1855 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L73)

## MC-STK-ERR-1856

**Proposed** · source correction

stacks.tex · 3482

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
$c \circ c' = \text{id}_{U'}$
~~~~

**Correction or proposal**

~~~~text
$c \circ c' = \text{id}_U$
~~~~

**Evidence**

~~~~text
Here c:U prime->U and c prime:U->U prime. The denominator square gives u(c) phi=id_u(U). Writing phi=u(c prime), faithfulness of u yields c c prime=id_U, whose domain and codomain are U. The cartesian property of gamma then lifts c prime against id_x to the specified gamma prime with gamma gamma prime=id_x.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1856
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1856 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L74)

## MC-STK-ERR-1858

**Proposed** · source correction

stacks.tex · 3009, 3124

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
of $u_{pp}\mathcal{S}$ has image $f = ((a, b, \alpha), 1)$
strongly cartesian in $u_p\mathcal{S}$ if and only if $\alpha$
is a strongly cartesian morphism of $\mathcal{S}$.
[…]
We omit the proof of the fact that for any strongly cartesian morphism
of $u_p\mathcal{S}$ of the form $((a, b, \alpha), 1)$ the morphism
$\alpha$ is strongly cartesian in $\mathcal{S}$.
(We do not need the characterization of strongly cartesian morphisms
in the rest of the proof, although we do use it later in this section.)
~~~~

**Correction or proposal**

~~~~text
of $u_{pp}\mathcal{S}$ has image $f = ((a, b, \alpha), 1)$
strongly cartesian in $u_p\mathcal{S}$ if and only if there is an arrow
$r = (c,\text{id}_{V_1},\gamma) : Z \to X_1$ in $R$ such that
$\alpha \circ \gamma$ is strongly cartesian in $\mathcal{S}$.
In particular, this holds whenever $\alpha$ is strongly cartesian.
[…]
We prove the converse with the stated refinement. Write
$Q : u_{pp}\mathcal{S} \to u_p\mathcal{S}$ for the localization functor.
For $Y = (U, \phi : V \to u(U), y)$ and $b : V' \to V$, put
$$
Y_b = (U, \phi \circ b : V' \to u(U), y),\qquad
k_b = (\text{id}_U, b, \text{id}_y) : Y_b \to Y.
$$
The implication already proved shows that $Q(k_b)$ is strongly cartesian.
Consequently every morphism $h : X \to Y$ over $b$ factors uniquely as
$h = Q(k_b) \circ i_h$, with $i_h : X \to Y_b$ over $\text{id}_{V'}$.
Moreover, $h$ is strongly cartesian if and only if $i_h$ is an isomorphism.
Indeed, if $h$ is strongly cartesian, its universal property gives
$j : Y_b \to X$ over $\text{id}_{V'}$ with $h \circ j = Q(k_b)$.
Uniqueness for $Q(k_b)$ gives $i_h \circ j = \text{id}_{Y_b}$, and
uniqueness for $h$ gives $j \circ i_h = \text{id}_X$.
The reverse implication follows by composition with an isomorphism.

\medskip\noindent
We first establish the required detection of vertical isomorphisms.
Fix $\phi : V \to u(U)$ and a morphism $\delta : x \to y$ in
$\mathcal{S}_U$. Write
$$
D_\delta = (\text{id}_U, \text{id}_V, \delta) :
(U,\phi,x) \longrightarrow (U,\phi,y).
$$
We claim that $Q(D_\delta)$ is invertible if and only if there exist
$c : W \to U$ and $\psi : V \to u(W)$ with $u(c) \circ \psi = \phi$
such that the pullback of $\delta$ along $c$ is invertible.
More explicitly, choose strongly cartesian morphisms
$\gamma_x : x_W \to x$ and $\gamma_y : y_W \to y$ over $c$.
The pullback is the unique vertical morphism $\delta_W : x_W \to y_W$
such that
$$
\gamma_y \circ \delta_W = \delta \circ \gamma_x.
$$
Changing these two cartesian lifts conjugates $\delta_W$ by the unique
vertical comparison isomorphisms, so invertibility is independent of
these choices. If $\delta_W$ is invertible, the displayed equation and
the two morphisms of $R$ defined by $\gamma_x,\gamma_y$ show that
$Q(D_\delta)$ is invertible.

\medskip\noindent
Conversely, represent an inverse to $Q(D_\delta)$ by $Q(e)Q(r)^{-1}$, where
$$
r = (c,\text{id}_V,\gamma) : (T,\theta,z) \to (U,\phi,y),\qquad
e = (a,\text{id}_V,\epsilon) : (T,\theta,z) \to (U,\phi,x),
$$
and $r \in R$. Thus $a,c : T \to U$ and
$u(a)\theta = \phi = u(c)\theta$.
Let $h : T_1 \to T$ be the equalizer of $a,c$.
As $u$ preserves this equalizer, there exists
$\theta_1 : V \to u(T_1)$ with $u(h)\theta_1 = \theta$.
Choose a strongly cartesian $\zeta : z_1 \to z$ over $h$ and refine
the inverse roof by $(h,\text{id}_V,\zeta) \in R$.
Put $d = ah = ch$ and $y_1 = z_1$.
Then $\tau_y = \gamma\zeta : y_1 \to y$ is strongly cartesian over $d$.
Choose a strongly cartesian $\tau_x : x_1 \to x$ over $d$.
There are unique vertical morphisms
$\eta : y_1 \to x_1$ and $\delta_1 : x_1 \to y_1$ satisfying
$$
\tau_x\eta = \epsilon\zeta,\qquad
\tau_y\delta_1 = \delta\tau_x.
$$
For this paragraph, regard $x_1,y_1$ as the triples with base $T_1$
and structure map $\theta_1$, and write
$$
t_x = (d,\text{id}_V,\tau_x),\quad
t_y = (d,\text{id}_V,\tau_y),\quad
E_\eta = (\text{id}_{T_1},\text{id}_V,\eta),\quad
D_1 = (\text{id}_{T_1},\text{id}_V,\delta_1).
$$
The inverse is $Q(t_x)Q(E_\eta)Q(t_y)^{-1}$, whereas
$Q(D_\delta) = Q(t_y)Q(D_1)Q(t_x)^{-1}$.
The two inverse identities therefore give
$$
Q(E_\eta D_1) = \text{id}_{(T_1,\theta_1,x_1)},\qquad
Q(D_1 E_\eta) = \text{id}_{(T_1,\theta_1,y_1)}.
$$
The equality criterion for right fractions, applied to denominators
equal to identities, supplies two arrows of $R$. Write their
$\mathcal{C}$-components as $c_x : T_x \to T_1$ and
$c_y : T_y \to T_1$, their structure maps as $\theta_x,\theta_y$, and
their strongly cartesian $\mathcal{S}$-components as
$\rho_x : z_x \to x_1$ and $\rho_y : z_y \to y_1$.
Then
$$
(\eta\delta_1)\rho_x = \rho_x,\qquad
(\delta_1\eta)\rho_y = \rho_y,\qquad
u(c_x)\theta_x = \theta_1 = u(c_y)\theta_y.
$$
Form $T_2 = T_x \times_{T_1} T_y$, with projections $e_x,e_y$, and put
$k = c_xe_x = c_ye_y$. Preservation of this fibre product gives
$\theta_2 : V \to u(T_2)$ such that
$u(e_x)\theta_2 = \theta_x$ and $u(e_y)\theta_2 = \theta_y$.
In particular $u(k)\theta_2 = \theta_1$ and $u(dk)\theta_2 = \phi$.
Choose strongly cartesian arrows $\kappa_x : x_2 \to x_1$ and
$\kappa_y : y_2 \to y_1$ over $k$, and the unique vertical arrows
$\delta_2 : x_2 \to y_2$ and $\eta_2 : y_2 \to x_2$ with
$$
\kappa_y\delta_2 = \delta_1\kappa_x,\qquad
\kappa_x\eta_2 = \eta\kappa_y.
$$
Since $k = c_xe_x$, cartesianness of $\rho_x$ factors $\kappa_x$
through $\rho_x$, and hence $\eta\delta_1\kappa_x = \kappa_x$.
Similarly $\delta_1\eta\kappa_y = \kappa_y$.
It follows that
$$
\kappa_x\eta_2\delta_2
= \eta\kappa_y\delta_2
= \eta\delta_1\kappa_x
= \kappa_x,
$$
and
$$
\kappa_y\delta_2\eta_2
= \delta_1\kappa_x\eta_2
= \delta_1\eta\kappa_y
= \kappa_y.
$$
Cartesian uniqueness, with fixed identity base maps, yields
$\eta_2\delta_2 = \text{id}_{x_2}$ and
$\delta_2\eta_2 = \text{id}_{y_2}$.
The composites $\tau_x\kappa_x,\tau_y\kappa_y$ are strongly cartesian
over $dk$, and
$$
(\tau_y\kappa_y)\delta_2 = \delta(\tau_x\kappa_x).
$$
Thus $\delta_2$ is the required invertible pullback of $\delta$.
This proves the detection claim without assuming that localization
reflects isomorphisms before a refinement.

\medskip\noindent
Return to $A = (a,b,\alpha) : X_1 \to X_2$.
Choose a strongly cartesian $\tau : a^*x_2 \to x_2$ over $a$, and
write $\alpha = \tau\delta$, where $\delta : x_1 \to a^*x_2$ is vertical.
Put $X_a = (U_1,\phi_1 : V_1 \to u(U_1),a^*x_2)$.
The exact factorization is
$$
A = k_b \circ (a,\text{id}_{V_1},\tau)
\circ (\text{id}_{U_1},\text{id}_{V_1},\delta),
$$
where $k_b : (X_2)_b \to X_2$, and the middle factor belongs to $R$.
Consequently, if $Q(A)$ is strongly cartesian, its vertical factor
relative to $Q(k_b)$ is invertible, and so is $Q(D_\delta)$.
The detection claim supplies $c : W \to U_1$, $\psi : V_1 \to u(W)$
with $u(c)\psi = \phi_1$, strongly cartesian
$\gamma : z \to x_1$ and $\rho : w \to a^*x_2$ over $c$, and an
invertible $\delta_W : z \to w$ such that
$\rho\delta_W = \delta\gamma$.
Therefore
$$
\alpha\gamma = \tau\delta\gamma = \tau\rho\delta_W
$$
is strongly cartesian. The arrow
$r = (c,\text{id}_{V_1},\gamma) : (W,\psi,z) \to X_1$
belongs to $R$, as required.
Conversely, if such an $r$ exists, the implication proved earlier
shows that $Q(Ar)$ is strongly cartesian. Since $Q(r)$ is an
isomorphism, $Q(A) = Q(Ar)Q(r)^{-1}$ is strongly cartesian as well.
This proves the stated characterization.
For any chosen roof $Q(A)Q(r_0)^{-1}$ representing a strongly
cartesian morphism, the same argument gives an additional $r_1 \in R$
with cartesian numerator in the refined roof
$Q(Ar_1)Q(r_0r_1)^{-1}$. Thus the characterization applies to the
roof representation used below, without asserting that an arbitrary
original numerator is already strongly cartesian.
~~~~

**Evidence**

~~~~text
The original converse is false. Let C=[0->1], D be terminal, and S have objects z over 0 and s,t over 1, with nonidentity arrows r_s:z->s, v:s->t, r_t:z->t=v r_s. Both r_s and r_t are cartesian, whereas v is not invertible and hence not cartesian over id_1. Both cartesian arrows become invertible in the localization, so Q(v)=Q(r_t)Q(r_s)^{-1} is invertible and cartesian. The corrected criterion retains the entire original construction and states exactly that Q(a,b,alpha) is cartesian iff an allowed R-refinement makes alpha gamma cartesian. The inserted proof derives invertibility of a vertical arrow after an admissible pullback from an inverse roof: equalize its two base maps, obtain a vertical inverse candidate, refine each inverse equation using the right-fraction equality criterion, pass to a common fibre-product refinement, and use cartesian uniqueness to prove both actual inverse identities. Factoring alpha through a cartesian lift then proves the full criterion, including refinement of any chosen roof. The complete independent derivation and counterexample are retained in LOCALIZED_CARTESIAN_DERIVATION_20260924.md, Sections 1-8.
~~~~

**Scope**

~~~~text
Single proposal with 2 linked edits. Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1858
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1858 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L76)

## MC-STK-ERR-1783

**Editorial** · copyedit

stacks.tex · 231

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
Denote $x, y : \mathcal{C}/U \to \mathcal{S}$ also the corresponding
~~~~

**Correction or proposal**

~~~~text
Also denote by $x, y : \mathcal{C}/U \to \mathcal{S}$ the corresponding
~~~~

**Evidence**

~~~~text
The naming clause introduces the same object symbols for their corresponding 1-morphisms. Add the missing preposition and move also to the beginning of the naming clause.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1783
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1783 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L1)

## MC-STK-ERR-1784

**Editorial** · copyedit

stacks.tex · 370

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
Make a choice pullbacks
~~~~

**Correction or proposal**

~~~~text
Make a choice of pullbacks
~~~~

**Evidence**

~~~~text
Restore of in the instruction selecting pullback functors. The same wording occurs in the definition at source line 432.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1784
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1784 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L2)

## MC-STK-ERR-1785

**Editorial** · copyedit

stacks.tex · 374

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
be a families
~~~~

**Correction or proposal**

~~~~text
be families
~~~~

**Evidence**

~~~~text
Two displayed families are introduced by the plural noun families; remove its conflicting singular article.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1785
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1785 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L3)

## MC-STK-ERR-1786

**Editorial** · copyedit

stacks.tex · 394

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
\item Given a second $\alpha' : I \to J$, $h' : U \to V$ and
$g'_i : U_i \to V_{\alpha'(i)}$ morphism of families
of maps with fixed target, then if $h = h'$ the two resulting functors
between descent data are canonically isomorphic.
~~~~

**Correction or proposal**

~~~~text
\item Given a second morphism of families of maps with fixed target,
$\alpha' : I \to J$, $h' : U \to V$ and
$g'_i : U_i \to V_{\alpha'(i)}$, if $h = h'$ then the two resulting functors
between descent data are canonically isomorphic.
~~~~

**Evidence**

~~~~text
Put morphism of families before the displayed data specifying that morphism, so the hypothesis has a grammatical noun phrase. Retain the equality of base maps and the original conclusion.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1786
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1786 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L4)

## MC-STK-ERR-1787

**Editorial** · copyedit

stacks.tex · 640

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
counter parts
~~~~

**Correction or proposal**

~~~~text
counterparts
~~~~

**Evidence**

~~~~text
Use the single-word noun for the corresponding morphism presheaves.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1787
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1787 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L5)

## MC-STK-ERR-1790

**Editorial** · copyedit

stacks.tex · 684, 686

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
relative the covering
[…]
relative the covering
~~~~

**Correction or proposal**

~~~~text
relative to the covering
[…]
relative to the covering
~~~~

**Evidence**

~~~~text
Restore the preposition in both parallel descent-datum sentences.
~~~~

**Scope**

~~~~text
Single proposal with 2 linked edits. Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1790
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1790 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L8)

## MC-STK-ERR-1791

**Editorial** · copyedit

stacks.tex · 747

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
be second
~~~~

**Correction or proposal**

~~~~text
be a second
~~~~

**Evidence**

~~~~text
Restore the article introducing the second fibre-product object.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1791
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1791 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L9)

## MC-STK-ERR-1792

**Editorial** · copyedit

stacks.tex · 752

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
With this identifications
~~~~

**Correction or proposal**

~~~~text
With these identifications
~~~~

**Evidence**

~~~~text
Agree the demonstrative with the plural noun.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1792
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1792 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L10)

## MC-STK-ERR-1793

**Editorial** · copyedit

stacks.tex · 884

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
is functor
~~~~

**Correction or proposal**

~~~~text
is a functor
~~~~

**Evidence**

~~~~text
Restore the article for the singular functor.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1793
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1793 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L11)

## MC-STK-ERR-1794

**Editorial** · copyedit

stacks.tex · 890

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
a equivalent category
~~~~

**Correction or proposal**

~~~~text
an equivalent category
~~~~

**Evidence**

~~~~text
Use the appropriate article before equivalent.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1794
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1794 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L12)

## MC-STK-ERR-1795

**Editorial** · copyedit

stacks.tex · 891

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
a fibre categories
~~~~

**Correction or proposal**

~~~~text
a fibre category
~~~~

**Evidence**

~~~~text
Agree the noun with the singular fibre and article.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1795
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1795 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L13)

## MC-STK-ERR-1797

**Editorial** · clarification

stacks.tex · 1276

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
we may therefore assume that we have
$f : F(x) \to G(y)$ for some object $x$ of $\mathcal{S}_2$ over $U$
and morphisms $f$ of $(\mathcal{S}_1)_U$. In this case we get
~~~~

**Correction or proposal**

~~~~text
we may therefore assume that there are an object $x$ of $\mathcal{S}_2$
over $U$ and an isomorphism $f : F(x) \to G(y)$ in
$(\mathcal{S}_1)_U$. In this case we get
~~~~

**Evidence**

~~~~text
The local essential-image hypothesis supplies one object x over U and one fibre isomorphism f:F(x)->G(y). State this directly so the quadruple (U,x,y,f) is a well-defined object of the 2-fibre product. Since G(gamma)=id, its endomorphism (id_x,gamma) obeys G(gamma) f = f F(id_x).
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1797
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1797 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L15)

## MC-STK-ERR-1799

**Editorial** · copyedit

stacks.tex · 1319

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
To to this
~~~~

**Correction or proposal**

~~~~text
To do this
~~~~

**Evidence**

~~~~text
Restore the verb in the purpose clause.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1799
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1799 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L17)

## MC-STK-ERR-1801

**Editorial** · copyedit

stacks.tex · 1537

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
any object $y$ of lying over $V$
~~~~

**Correction or proposal**

~~~~text
any object $y$ lying over $V$
~~~~

**Evidence**

~~~~text
Remove the preposition with no complement.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1801
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1801 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L19)

## MC-STK-ERR-1803

**Editorial** · copyedit

stacks.tex · 1596

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
descent datum relative $\mathcal{U}$
~~~~

**Correction or proposal**

~~~~text
descent datum relative to $\mathcal{U}$
~~~~

**Evidence**

~~~~text
Restore the preposition relating the descent datum to its covering.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1803
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1803 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L21)

## MC-STK-ERR-1807

**Editorial** · copyedit

stacks.tex · 1735

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
the stack and $1$-morphism constructed
~~~~

**Correction or proposal**

~~~~text
be the stack and $1$-morphism constructed
~~~~

**Evidence**

~~~~text
Supply be in the sentence introducing the already constructed stack and morphism.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1807
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1807 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L25)

## MC-STK-ERR-1809

**Editorial** · clarification

stacks.tex · 1839

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
\times_{\mathit{Mor}(j(f(x)), j(f(x'))}
~~~~

**Correction or proposal**

~~~~text
\times_{\mathit{Mor}(j(f(x)), j(f(x')))}
~~~~

**Evidence**

~~~~text
Close the second argument and then the Mor expression: the base sheaf is Mor(j(f(x)),j(f(x prime))). This matches the original base presheaf immediately above and the declared functor j:Y->Y prime.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1809
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1809 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L27)

## MC-STK-ERR-1810

**Editorial** · copyedit

stacks.tex · 1871

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
is inertia of the stackification
~~~~

**Correction or proposal**

~~~~text
is the inertia of the stackification
~~~~

**Evidence**

~~~~text
Supply the article for the specified inertia fibred category.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1810
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1810 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L28)

## MC-STK-ERR-1811

**Editorial** · copyedit

stacks.tex · 1934

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
the stack in groupoids and $1$-morphism constructed
~~~~

**Correction or proposal**

~~~~text
be the stack in groupoids and $1$-morphism constructed
~~~~

**Evidence**

~~~~text
Supply be in the sentence introducing the constructed stack in groupoids and its morphism.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1811
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1811 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L29)

## MC-STK-ERR-1812

**Editorial** · copyedit

stacks.tex · 2040

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
fibred category. We say $
~~~~

**Correction or proposal**

~~~~text
fibred category. We say that $
~~~~

**Evidence**

~~~~text
Introduce the following content clause with that.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1812
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1812 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L30)

## MC-STK-ERR-1813

**Editorial** · copyedit

stacks.tex · 2090

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
are both a strongly cartesian
~~~~

**Correction or proposal**

~~~~text
are both strongly cartesian
~~~~

**Evidence**

~~~~text
Remove the singular article before the plural predicate morphisms.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1813
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1813 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L31)

## MC-STK-ERR-1816

**Editorial** · copyedit

stacks.tex · 2426

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
fibre product may assume
~~~~

**Correction or proposal**

~~~~text
fibre product we may assume
~~~~

**Evidence**

~~~~text
Restore the subject of may assume.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1816
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1816 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L34)

## MC-STK-ERR-1818

**Editorial** · copyedit

stacks.tex · 2516

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
fibre product may assume
~~~~

**Correction or proposal**

~~~~text
fibre product we may assume
~~~~

**Evidence**

~~~~text
Restore the subject of may assume in this second proof.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1818
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1818 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L36)

## MC-STK-ERR-1819

**Editorial** · copyedit

stacks.tex · 2739

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
Then bot
~~~~

**Correction or proposal**

~~~~text
Then both
~~~~

**Evidence**

~~~~text
Restore the word both referring to the two displayed lifts.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1819
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1819 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L37)

## MC-STK-ERR-1822

**Editorial** · copyedit

stacks.tex · 2786, 2787

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
descend data
[…]
descend data
~~~~

**Correction or proposal**

~~~~text
descent data
[…]
descent data
~~~~

**Evidence**

~~~~text
Restore the defined term descent data in both occurrences.
~~~~

**Scope**

~~~~text
Single proposal with 2 linked edits. Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1822
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1822 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L40)

## MC-STK-ERR-1824

**Editorial** · copyedit

stacks.tex · 2771

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
only $\beta$ is strongly cartesian
~~~~

**Correction or proposal**

~~~~text
only if $\beta$ is strongly cartesian
~~~~

**Evidence**

~~~~text
Restore if in the stated if and only if equivalence.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1824
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1824 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L42)

## MC-STK-ERR-1825

**Editorial** · copyedit

stacks.tex · 2841

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
is morphism of
~~~~

**Correction or proposal**

~~~~text
is a morphism of
~~~~

**Evidence**

~~~~text
Restore the article introducing the fibre arrow alpha.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1825
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1825 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L43)

## MC-STK-ERR-1826

**Editorial** · copyedit

stacks.tex · 2838

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
is given by a
~~~~

**Correction or proposal**

~~~~text
is given by a triple
~~~~

**Evidence**

~~~~text
Supply the noun triple before its three displayed entries.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1826
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1826 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L44)

## MC-STK-ERR-1831

**Editorial** · clarification

stacks.tex · 2927

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
is an element of $R$ which form a solution of the existence problem
posed by RMS2.
~~~~

**Correction or proposal**

~~~~text
is an element of $R$. Together these two morphisms solve the existence
problem posed by RMS2.
~~~~

**Evidence**

~~~~text
State that the two constructed arrows form the required commutative square; this also repairs the singular/plural disagreement.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1831
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1831 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L49)

## MC-STK-ERR-1839

**Editorial** · clarification

stacks.tex · 3098

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
Write $r = (c, \text{id}_V, \gamma) : (U', \phi' : V \to u(U'), x')$,
~~~~

**Correction or proposal**

~~~~text
Write $r = (c, \text{id}_V, \gamma) : (U', \phi' : V \to u(U'), x')
\to (U, \phi : V \to u(U), x)$,
~~~~

**Evidence**

~~~~text
Complete the declared arrow signature with its already fixed target X=(U,phi:V->u(U),x). This makes the ensuing equations a2 c and alpha2 gamma explicitly typed.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1839
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1839 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L57)

## MC-STK-ERR-1842

**Editorial** · copyedit

stacks.tex · 3161

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
Categories, Lemma \ref{categories-lemma-fibred-groupoids}
~~~~

**Correction or proposal**

~~~~text
Categories, Lemma \ref{categories-lemma-fibred-groupoids};
~~~~

**Evidence**

~~~~text
Separate the concluding hence clause from its cited justification.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1842
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1842 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L60)

## MC-STK-ERR-1844

**Editorial** · copyedit

stacks.tex · 3196

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
Denote $G'
~~~~

**Correction or proposal**

~~~~text
Denote by $G'
~~~~

**Evidence**

~~~~text
Restore the preposition introducing the notation for the composite functor.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1844
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1844 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L62)

## MC-STK-ERR-1845

**Editorial** · copyedit

stacks.tex · 3225

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
We denote
~~~~

**Correction or proposal**

~~~~text
We denote by
~~~~

**Evidence**

~~~~text
Restore by in the naming clause for the projection functor.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1845
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1845 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L63)

## MC-STK-ERR-1846

**Editorial** · clarification

stacks.tex · 3246

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
H(a, \alpha)
~~~~

**Correction or proposal**

~~~~text
H(\alpha/a)
~~~~

**Evidence**

~~~~text
Use the source-arrow notation alpha/a established at 3191 and used in the corrected functor definition.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1846
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1846 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L64)

## MC-STK-ERR-1848

**Editorial** · copyedit

stacks.tex · 3277

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
is a strongly cartesian.
~~~~

**Correction or proposal**

~~~~text
is strongly cartesian.
~~~~

**Evidence**

~~~~text
Remove the article before the predicate adjective.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1848
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1848 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L66)

## MC-STK-ERR-1850

**Editorial** · clarification

stacks.tex · 3281

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
G'(a, b \alpha)
~~~~

**Correction or proposal**

~~~~text
G'(a, b, \alpha)
~~~~

**Evidence**

~~~~text
Restore the separator between the second and third entries of the existing triple.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1850
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1850 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L68)

## MC-STK-ERR-1851

**Editorial** · clarification

stacks.tex · 3283

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
H(a, \alpha)
~~~~

**Correction or proposal**

~~~~text
H(\alpha/a)
~~~~

**Evidence**

~~~~text
Use the defined source-morphism notation alpha/a in this second occurrence.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1851
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1851 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L69)

## MC-STK-ERR-1852

**Editorial** · copyedit

stacks.tex · 3285

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
$\beta$ is strongly cartesian
~~~~

**Correction or proposal**

~~~~text
$\beta$ are strongly cartesian
~~~~

**Evidence**

~~~~text
Agree the verb with the plural subject all arrows except possibly beta.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1852
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1852 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L70)

## MC-STK-ERR-1853

**Editorial** · copyedit

stacks.tex · 3436, 3459

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
Fully faithfulness.
[…]
proof of fully faithfulness
~~~~

**Correction or proposal**

~~~~text
Full faithfulness.
[…]
proof of full faithfulness
~~~~

**Evidence**

~~~~text
Use the noun phrase full faithfulness in both the subsection lead-in and its later restatement.
~~~~

**Scope**

~~~~text
Single proposal with 2 linked edits. Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1853
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1853 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L71)

## MC-STK-ERR-1854

**Editorial** · copyedit

stacks.tex · 3446

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
Similar holds
~~~~

**Correction or proposal**

~~~~text
The same holds
~~~~

**Evidence**

~~~~text
Supply a grammatical subject for the pullback assertion.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1854
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1854 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L72)

## MC-STK-ERR-1857

**Editorial** · copyedit

stacks.tex · 3536

*Version*  
Pinned source SHA-256 ca374cb00b1c71acf10e30faef293108d079258211d935fe0d4add1477634ba9

**Reading or claim**

~~~~text
We denote $j
~~~~

**Correction or proposal**

~~~~text
We denote by $j
~~~~

**Evidence**

~~~~text
Restore by in the naming clause for the localization functor.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/REVIEW.md · MC-STK-ERR-1857
~~~~

[Source](../../SOURCES.md#src-1b0d73791cf2f5) · MC-STK-ERR-1857 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r56/source-map.jsonl#L75)
