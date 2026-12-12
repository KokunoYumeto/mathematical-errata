# Stacks Project · sites

The Stacks Project Authors

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

8 editorial · 112 proposed

## MC-STK-ERR-0148

**Proposed** · undefined category identifier

253-270

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
\Ob(C)
~~~~

**Correction or proposal**

~~~~text
\Ob(\mathcal{C})
~~~~

**Evidence**

~~~~text
The proof defines G'(U) for U in Ob(C), using plain C. The ambient category is mathcal C throughout the lemma and plain C is undefined; line 302 uses Ob(mathcal C) in the same chapter. Independent disposition: canon/control/private/R4_SITES_010_012_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0148 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L86)

## MC-STK-ERR-0149

**Proposed** · index binding type error

1248-1278

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
U_{\alpha(i)} \times_U U_{\alpha(i')}
~~~~

**Correction or proposal**

~~~~text
U_{\alpha(j)} \times_U U_{\alpha(j')}
~~~~

**Evidence**

~~~~text
The induced morphism f_{jj'} has target U_{alpha(i)} x_U U_{alpha(i')}, although i and i' are not bound in this sentence. The map alpha has domain J; f_{jj'} is induced by f_j and f_{j'}, and the next two formulas use U_{alpha(j)} x_U U_{alpha(j')}. Independent disposition: canon/control/private/R4_SITES_010_012_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0149 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L87)

## MC-STK-ERR-0150

**Proposed** · transposed index error

1692-1703

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
$s_{i, j}$ and $s_{i', j}$
~~~~

**Correction or proposal**

~~~~text
$s_{j, i}$ and $s_{j, i'}$
~~~~

**Evidence**

~~~~text
The proof defines sections s_{j,i} and s_{j,i'} but then invokes s_{i,j} and s_{i',j}. The latter index order was never defined and reverses the established covering-index/system-index convention. Independent disposition: canon/control/private/R4_SITES_029_033_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0150 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L88)

## MC-STK-ERR-0151

**Proposed** · quantifier preposition error

1966-1971

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
of $\{U_i \rightarrow U\}$
~~~~

**Correction or proposal**

~~~~text
$\{U_i \rightarrow U\}$
~~~~

**Evidence**

~~~~text
The definition says 'for all coverings of {U_i -> U}'. The displayed family itself is the covering; the extra preposition makes the quantification ungrammatical. Independent disposition: canon/control/private/R4_SITES_029_033_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0151 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L89)

## MC-STK-ERR-0152

**Proposed** · colimit map direction error

2005-2010

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
$s, s'$ map to the same element of
~~~~

**Correction or proposal**

~~~~text
$s, s'$ are the images of the same element of
~~~~

**Evidence**

~~~~text
The proof says s and s' map to the same element of H^0 of the refined covering. Here s,s' are elements of F^+(U), and the construction shows instead that they are images of the same H^0 element; no map F^+(U)->H^0 is defined. Independent disposition: canon/control/private/R4_SITES_029_033_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0152 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L90)

## MC-STK-ERR-0153

**Proposed** · domain type error

2034-2038

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
$\mathcal{F} \to H^0
~~~~

**Correction or proposal**

~~~~text
$\mathcal{F}(U) \to H^0
~~~~

**Evidence**

~~~~text
The sheaf property is stated as bijectivity of a map F -> H^0(U,F). For a covering of U the domain is the set of sections F(U), not the presheaf F. Independent disposition: canon/control/private/R4_SITES_029_033_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0153 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L91)

## MC-STK-ERR-0154

**Proposed** · functor notation error

2146-2151

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
$\mathcal{F} \to \mathcal{F}^+$
~~~~

**Correction or proposal**

~~~~text
$\mathcal{F} \mapsto \mathcal{F}^+$
~~~~

**Evidence**

~~~~text
The text calls F -> F^+ a functor commuting with finite limits. An arrow denotes one component/natural morphism, whereas the functor is the assignment F maps to F^+. Independent disposition: canon/control/private/R4_SITES_029_033_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0154 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L92)

## MC-STK-ERR-0155

**Proposed** · ambient category identifier error

2166-2201

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
of $\mathcal{D}$
~~~~

**Correction or proposal**

~~~~text
of $\mathcal{C}$
~~~~

**Evidence**

~~~~text
The covering {U_{ijk} -> U_i x_U U_j} at line 2200 is said to be of site D. The lemma defines only site C; the cited lemma states the identical covering is of C at line 2168. Independent disposition: canon/control/private/R4_SITES_010_012_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0155 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L93)

## MC-STK-ERR-0156

**Proposed** · proof circularity error

2212-2223

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
for $t_i$ and $t_j$
~~~~

**Correction or proposal**

~~~~text
for $s_i$ and $s_j$
~~~~

**Evidence**

~~~~text
The proof says the pullbacks of t_i and t_j agree because 'we have the agreement for t_i and t_j'. This is circular: agreement of the t-sections is the conclusion; the known agreement is for their images s_i and s_j, and bijectivity over U_{ijk} then lifts it uniquely. Independent disposition: canon/control/private/R4_SITES_013_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0156 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L94)

## MC-STK-ERR-0157

**Proposed** · sentence fragment

2580-2582

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
\ref{lemma-pushforward-sheaf}.
The functor
~~~~

**Correction or proposal**

~~~~text
\ref{lemma-pushforward-sheaf}, the functor
~~~~

**Evidence**

~~~~text
The lemma begins with the sentence fragment 'In the situation of Lemma ... .'. The prepositional phrase is punctuated as a complete sentence and is disconnected from 'The functor ...'. Independent disposition: canon/control/private/R4_SITES_001_004_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0157 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L95)

## MC-STK-ERR-0158

**Proposed** · sentence fragment

2595-2597

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
\ref{lemma-pushforward-sheaf}.
For any presheaf
~~~~

**Correction or proposal**

~~~~text
\ref{lemma-pushforward-sheaf}, for any presheaf
~~~~

**Evidence**

~~~~text
The lemma repeats the sentence fragment 'In the situation of Lemma ... .'. As at lines 2580-2582 the prepositional phrase is not a complete sentence. Independent disposition: canon/control/private/R4_SITES_001_004_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0158 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L96)

## MC-STK-ERR-0159

**Proposed** · typography spacing error

2832-2834

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
$\mathcal{D}$ , and
~~~~

**Correction or proposal**

~~~~text
$\mathcal{D}$, and
~~~~

**Evidence**

~~~~text
There is a space before the comma in '\\mathcal{D}$ , and'. The punctuation spacing is inconsistent with the rest of the source. Independent disposition: canon/control/private/R4_SITES_001_004_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0159 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L97)

## MC-STK-ERR-0160

**Proposed** · section typing grammar error

3354-3360

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
of $s_c$ of
~~~~

**Correction or proposal**

~~~~text
$s_c$ of
~~~~

**Evidence**

~~~~text
The sentence says that id_U 'lifts to a section of s_c of h_{U_{iota(c)}}^#'. The next sentence defines s_c as the section; 'of s_c' makes s_c an object possessing a section and is grammatically and mathematically inconsistent. Independent disposition: canon/control/private/R4_SITES_005_009_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0160 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L98)

## MC-STK-ERR-0161

**Proposed** · spelling error

3405

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
copoducts
~~~~

**Correction or proposal**

~~~~text
coproducts
~~~~

**Evidence**

~~~~text
The sentence begins 'Finite copoducts of sheaves'. The standard categorical noun is 'coproducts'. Independent disposition: canon/control/private/R4_SITES_005_009_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0161 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L99)

## MC-STK-ERR-0162

**Proposed** · typed transition argument error

3460-3474

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
\varphi_{i'i''}(s)
[…]
\varphi_{i'i''}(s)
~~~~

**Correction or proposal**

~~~~text
\varphi_{i'i''}(s')
[…]
\varphi_{i'i''}(s')
~~~~

**Evidence**

~~~~text
After introducing sections s and s' and assuming phi_{ii_a}(s)=phi_{i'i_a}(s'), the conclusion twice uses phi_{i'i''}(s). The second transition morphism has source F_{i'} and must act on s'; using s is ill-typed unless i=i', which is not assumed. Independent disposition: canon/control/private/R4_SITES_005_009_INDEPENDENT_REVIEW.md.
~~~~

**Scope**  
Single proposal with 2 linked edits.

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0162 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L100)

## MC-STK-ERR-0163

**Proposed** · duplicated auxiliary grammar error

3622-3628

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
This is done shown
~~~~

**Correction or proposal**

~~~~text
This is shown
~~~~

**Evidence**

~~~~text
The proof says 'This is done shown in the next paragraph'. The doubled auxiliary is ungrammatical. Independent disposition: canon/control/private/R4_SITES_005_009_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0163 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L101)

## MC-STK-ERR-0164

**Proposed** · preposition typo

3738-3744

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
cardinality if
~~~~

**Correction or proposal**

~~~~text
cardinality of
~~~~

**Evidence**

~~~~text
The proof says 'Since the cardinality if I x I'. The preposition is a typographical error. Independent disposition: canon/control/private/R4_SITES_005_009_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0164 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L102)

## MC-STK-ERR-0165

**Proposed** · duplicated article error

3883-3886

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
pick a $a : j \to i$
~~~~

**Correction or proposal**

~~~~text
pick $a : j \to i$
~~~~

**Evidence**

~~~~text
The proof says 'we can pick a a : j -> i'. The indefinite article is duplicated. Independent disposition: canon/control/private/R4_SITES_014_024_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0165 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L103)

## MC-STK-ERR-0166

**Proposed** · object domain type error

3883-3889

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
\Ob(\mathcal{C})
~~~~

**Correction or proposal**

~~~~text
\Ob(\mathcal{C}_j)
~~~~

**Evidence**

~~~~text
The representative V_j is declared to lie in Ob(mathcal C). The notation V_j and the equation V=u_j(V_j), with u_j:mathcal C_j->mathcal C, require V_j to be an object of mathcal C_j. Independent disposition: canon/control/private/R4_SITES_014_024_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0166 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L104)

## MC-STK-ERR-0167

**Proposed** · bound index variance error

3888-3896

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
of $b : j \to i$
[…]
choose $b : j \to i$
[…]
along the morphisms $u_b(\alpha_j) : u_b(V_j) \to u_b(V'_j)$. A check
~~~~

**Correction or proposal**

~~~~text
of $a : j \to i$
[…]
choose $a : j \to i$
[…]
along the morphisms $u_b(\alpha_j) : u_b(V_j) \to u_b(V'_j)$ for
$b : k \to j$. A check
~~~~

**Evidence**

~~~~text
The independence sentence refers to the choice of b:j->i although the representative was chosen with a:j->i; the next sentence again chooses b:j->i and then applies u_b to a morphism in C_j. In the displayed colimit b has type k->j, so u_b acts on C_j; an arrow b:j->i instead gives u_b:C_i->C_j and cannot act on alpha_j in C_j. Independent disposition: canon/control/private/R4_SITES_014_024_INDEPENDENT_REVIEW.md.
~~~~

**Scope**  
Single proposal with 3 linked edits.

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0167 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L105)

## MC-STK-ERR-0168

**Proposed** · ill typed composition error

3898-3907

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
f_{b \circ a}^{-1}
[…]
f_{b \circ a}^{-1}
~~~~

**Correction or proposal**

~~~~text
f_{a \circ b}^{-1}
[…]
f_{a \circ b}^{-1}
~~~~

**Evidence**

~~~~text
Both colimit terms use f_{b o a}^{-1} for a:j->i and b:k->j. The composition b o a is ill-typed; the Situation fixes c=a o b, and the defining formula at line 3888 correctly uses f_{a o b}^{-1}. Independent disposition: canon/control/private/R4_SITES_014_024_INDEPENDENT_REVIEW.md.
~~~~

**Scope**  
Single proposal with 2 linked edits.

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0168 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L106)

## MC-STK-ERR-0169

**Proposed** · identity notation error

3933-3947

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
\varphi_{id}
[…]
\varphi_{id}
~~~~

**Correction or proposal**

~~~~text
\varphi_{\text{id}}
[…]
\varphi_{\text{id}}
~~~~

**Evidence**

~~~~text
The identity-indexed map is written varphi_id twice after being defined as varphi_{text{id},text{id},V_i}. Plain id is typeset as a product of variables and does not match the established identity index text{id} in the same paragraph. Independent disposition: canon/control/private/R4_SITES_014_024_INDEPENDENT_REVIEW.md.
~~~~

**Scope**  
Single proposal with 2 linked edits.

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0169 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L107)

## MC-STK-ERR-0170

**Proposed** · subject verb agreement error

3954-3961

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
functors $f_a^{-1}$ commutes
~~~~

**Correction or proposal**

~~~~text
functors $f_a^{-1}$ commute
~~~~

**Evidence**

~~~~text
The sentence has plural subject 'the functors f_a^{-1}' with singular verb 'commutes'. Standard subject-verb agreement requires 'commute'. Independent disposition: canon/control/private/R4_SITES_014_024_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0170 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L108)

## MC-STK-ERR-0171

**Proposed** · sheaf domain error

3967-3994

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
\mathcal{F}_i(u_a(X_i))
~~~~

**Correction or proposal**

~~~~text
\mathcal{F}_j(u_a(X_i))
~~~~

**Evidence**

~~~~text
The formal colimit at line 3987 evaluates F_i on u_a(X_i). For a:j->i, u_a(X_i) lies in C_j, so F_i on C_i cannot be evaluated there; the lemma statement at line 3980 correctly uses F_j(u_a(X_i)). Independent disposition: canon/control/private/R4_SITES_014_024_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0171 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L109)

## MC-STK-ERR-0172

**Proposed** · composition domain error

4011-4025

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
$b : k \to i$
~~~~

**Correction or proposal**

~~~~text
$b : k \to j$
~~~~

**Evidence**

~~~~text
The cocycle check takes a:j->i and b:k->i while declaring c=a o b. The composition a o b is defined only when b:k->j, as in the preceding colimit lemma and the governing Situation. Independent disposition: canon/control/private/R4_SITES_014_024_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0172 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L110)

## MC-STK-ERR-0173

**Proposed** · undefined index category error

3967-4045

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
\colim_{i \in I}
[…]
\colim_{i \in I}
[…]
\colim_{i \in I}
~~~~

**Correction or proposal**

~~~~text
\colim_{i \in \Ob(\mathcal{I})}
[…]
\colim_{i \in \Ob(\mathcal{I})}
[…]
\colim_{i \in \Ob(\mathcal{I})}
~~~~

**Evidence**

~~~~text
Three colimits at lines 4028, 4035 and 4040 are indexed by i in I, but the only index category defined in the Situation is mathcal I and no I is introduced here. Earlier quantified indices use i in Ob(mathcal I); plain I is undefined in this construction. Independent disposition: canon/control/private/R4_SITES_014_024_INDEPENDENT_REVIEW.md.
~~~~

**Scope**  
Single proposal with 3 linked edits.

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0173 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L111)

## MC-STK-ERR-0174

**Proposed** · omitted functor and undefined sheaf error

3997-4045

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
f_i^{-1}\mathcal{F}_i
[…]
f_i^{-1}\mathcal{F}_i
~~~~

**Correction or proposal**

~~~~text
f_i^{-1}f_{i, *}\mathcal{F}
[…]
f_i^{-1}f_{i, *}\mathcal{F}
~~~~

**Evidence**

~~~~text
The proof twice writes colim f_i^{-1}F_i although no sheaves F_i are defined in this lemma. The lemma statement is F=colim f_i^{-1}f_{i,*}F and the next line evaluates f_{j,*}F; the dropped direct-image factor changes the object and leaves F_i undefined. Independent disposition: canon/control/private/R4_SITES_014_024_INDEPENDENT_REVIEW.md.
~~~~

**Scope**  
Single proposal with 2 linked edits.

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0174 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L112)

## MC-STK-ERR-0175

**Proposed** · sentence fragment

4383-4391

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
\ref{lemma-exact-cocontinuous}.
For any presheaf
~~~~

**Correction or proposal**

~~~~text
\ref{lemma-exact-cocontinuous}, for any presheaf
~~~~

**Evidence**

~~~~text
The lemma opens with the standalone fragment 'In the situation of Lemma ... .'. The prepositional phrase is not a complete sentence and is disconnected from the following quantifier. Independent disposition: canon/control/private/R4_SITES_014_024_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0175 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L113)

## MC-STK-ERR-0176

**Proposed** · ambient object target error

4477-4483

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
a covering of $U$ in $\mathcal{E}$
~~~~

**Correction or proposal**

~~~~text
a covering of $v(u(U))$ in $\mathcal{E}$
~~~~

**Evidence**

~~~~text
The family {E_i -> v(u(U))} is called a covering of U in E. U is an object of C, while the displayed family has target v(u(U)), which is the object of E covered by the family. Independent disposition: canon/control/private/R4_SITES_025_028_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0176 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L114)

## MC-STK-ERR-0177

**Proposed** · duplicate subject error

4797-4804

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
it come
~~~~

**Correction or proposal**

~~~~text
come
~~~~

**Evidence**

~~~~text
The question reads 'shouldn't any covering of U cap Z it come'. The pronoun 'it' is an extraneous duplicate subject. Independent disposition: canon/control/private/R4_SITES_025_028_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0177 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L115)

## MC-STK-ERR-0178

**Proposed** · unbound index error

4933-4937

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
_{i \in I}
~~~~

**Correction or proposal**

~~~~text
_{j \in J}
~~~~

**Evidence**

~~~~text
The image covering {v(V_j) -> v(u(U))} is indexed by i in I. The source covering on the preceding line is indexed by j in J; i and I are unbound in this proof. Independent disposition: canon/control/private/R4_SITES_025_028_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0178 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L116)

## MC-STK-ERR-0179

**Proposed** · terminology spelling error

4953-4957

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
cocontinous
~~~~

**Correction or proposal**

~~~~text
cocontinuous
~~~~

**Evidence**

~~~~text
The adjective is spelled 'cocontinous'. The defined term throughout the chapter is 'cocontinuous'. Independent disposition: canon/control/private/R4_SITES_025_028_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0179 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L117)

## MC-STK-ERR-0180

**Proposed** · missing copula error

5358-5363

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
$j_{U!}^{PSh}\mathcal{G}$ the presheaf
~~~~

**Correction or proposal**

~~~~text
$j_{U!}^{PSh}\mathcal{G}$ is the presheaf
~~~~

**Evidence**

~~~~text
The sentence reads 'where j_{U!}^{PSh} G the presheaf defined by the formula'. The copula is missing, leaving an ungrammatical and incomplete definition. Independent disposition: canon/control/private/R4_SITES_034_039_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0180 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L118)

## MC-STK-ERR-0181

**Proposed** · duplicated copula error

5383-5387

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
$j_{U!}^{PSh}\mathcal{F}_\varphi$ is
~~~~

**Correction or proposal**

~~~~text
$j_{U!}^{PSh}\mathcal{F}_\varphi$
~~~~

**Evidence**

~~~~text
The sentence reads 'The value of the presheaf ... is on X is'. The first 'is' is misplaced/duplicated. Independent disposition: canon/control/private/R4_SITES_034_039_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0181 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L119)

## MC-STK-ERR-0182

**Proposed** · reversed localization indices error

5468-5472;5553-5557

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
j_{U/V}^{-1}
~~~~

**Correction or proposal**

~~~~text
j_{V/U}^{-1}
~~~~

**Evidence**

~~~~text
The relocalization functor is defined as j_{V/U}: C/V -> C/U, but the later inverse-image description writes j^{-1}=j_{U/V}^{-1}. The latter reverses the established source/target indices and names a different, undefined relocalization in this context. Independent disposition: canon/control/private/R4_SITES_034_039_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0182 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L120)

## MC-STK-ERR-0183

**Proposed** · paired adjunction grammar error

5597-5602

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
which are right, left adjoint
~~~~

**Correction or proposal**

~~~~text
which are respectively right and left adjoint
~~~~

**Evidence**

~~~~text
The sentence says two functors 'which are right, left adjoint' to j_U^{-1}. The paired order needs an explicit distributive marker; as written it is ungrammatical. Independent disposition: canon/control/private/R4_SITES_034_039_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0183 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L121)

## MC-STK-ERR-0184

**Proposed** · missing copula error

5979-5984

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
along $f : V \to U$ given by
~~~~

**Correction or proposal**

~~~~text
along $f : V \to U$ is given by
~~~~

**Evidence**

~~~~text
The construction says 'where restriction along f ... given by'. The copula is missing from the definition. Independent disposition: canon/control/private/R4_SITES_043_047_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0184 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L122)

## MC-STK-ERR-0185

**Proposed** · comma splice error

6069-6074

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
\prod_i \mathcal{H}(V_i)$,
~~~~

**Correction or proposal**

~~~~text
\prod_i \mathcal{H}(V_i)$.
~~~~

**Evidence**

~~~~text
The declaration 'Let (s_i,varphi_i)...' ends with a comma before a new sentence beginning 'This means'. The comma creates a sentence-boundary punctuation error. Independent disposition: canon/control/private/R4_SITES_043_047_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0185 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L123)

## MC-STK-ERR-0186

**Proposed** · composition order type error

6072-6083

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
\text{pr}_1 \circ \varphi_i
[…]
\text{pr}_2 \circ \varphi_j
[…]
\text{pr}_1 \circ \varphi_i
[…]
\text{pr}_2 \circ \varphi_j
~~~~

**Correction or proposal**

~~~~text
\varphi_i \circ \text{pr}_1
[…]
\varphi_j \circ \text{pr}_2
[…]
\varphi_i \circ \text{pr}_1
[…]
\varphi_j \circ \text{pr}_2
~~~~

**Evidence**

~~~~text
The restrictions to V_i times_V V_j use pr_1 composed with varphi_i and pr_2 composed with varphi_j, and the compatibility equality repeats those orders. Here pr_1 has codomain V_i and varphi_i has domain V_i, so only varphi_i composed with pr_1 is typed; similarly for j. The displayed source compositions are undefined under the stated convention. Independent disposition: canon/control/private/R4_SITES_040_INDEPENDENT_REVIEW.md.
~~~~

**Scope**  
Single proposal with 4 linked edits.

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0186 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L124)

## MC-STK-ERR-0187

**Proposed** · malformed nominalization error

6168-6174

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
the fully faithfulness
~~~~

**Correction or proposal**

~~~~text
the full faithfulness
~~~~

**Evidence**

~~~~text
The proof uses the phrase 'equivalent to the fully faithfulness'. The standard noun phrase is 'full faithfulness'. Independent disposition: canon/control/private/R4_SITES_043_047_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0187 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L125)

## MC-STK-ERR-0188

**Proposed** · undefined object name error

6536-6545

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
$U'/U \mapsto V'/V$
~~~~

**Correction or proposal**

~~~~text
$U'/U \mapsto u(U')/V$
~~~~

**Evidence**

~~~~text
The functor u':C/U -> D/V sends U'/U to V'/V, but V' is not defined. The commutative square requires the underlying object to be u(U'), and the proof at lines 6562-6575 constructs exactly u(U')/V. Independent disposition: canon/control/private/R4_SITES_043_047_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0188 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L126)

## MC-STK-ERR-0189

**Proposed** · wrong base object error

6562-6571

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
over $U'$
~~~~

**Correction or proposal**

~~~~text
over $u(U')$
~~~~

**Evidence**

~~~~text
The morphisms phi_i:u(U_i')->V_{alpha(i)} are called morphisms over U'. Both objects lie in D and their displayed structure maps target u(U'); U' lies in C and cannot be their base in D. Independent disposition: canon/control/private/R4_SITES_043_047_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0189 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L127)

## MC-STK-ERR-0190

**Proposed** · citation expose error

6768-6772

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
Expos\'e III
~~~~

**Correction or proposal**

~~~~text
Expos\'e IV
~~~~

**Evidence**

~~~~text
The citation attributes SGA 4 Proposition 4.9.4 to Expose III. The native French SGA 4 Expose IV facsimile places Proposition 4.9.4 in Expose IV (Topos), page 356. Independent disposition: canon/control/private/R4_SITES_057_064_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0190 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L128)

## MC-STK-ERR-0191

**Proposed** · distinguished component index error

6818-6867

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
$s_{(U, \psi)} = s$
~~~~

**Correction or proposal**

~~~~text
$s_{(U, \text{id})} = s$
~~~~

**Evidence**

~~~~text
The constructed limit element is said to satisfy s_{(U,psi)}=s. The category's final object and the prescribed distinguished component are explicitly (U,id) at lines 6821-6825; psi is not the distinguished arrow here. Independent disposition: canon/control/private/R4_SITES_057_064_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0191 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L129)

## MC-STK-ERR-0192

**Proposed** · ill typed composition error

6953-6968

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
u(f_{ik})
~~~~

**Correction or proposal**

~~~~text
u(f_i \circ f_{ik})
~~~~

**Evidence**

~~~~text
The final equality says u(c_{ik})=c composed with u(f_{ik}). Here f_{ik}:U''_{ik}->U''_i while c has domain u(U''); these maps are not composable. Since c_{ik}=c_i composed with f_{ik} and u(c_i)=c composed with u(f_i), the covering composite f_i composed with f_{ik} is required. Independent disposition: canon/control/private/R4_SITES_057_064_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0192 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L130)

## MC-STK-ERR-0193

**Proposed** · extraneous verb grammar error

7011-7016

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
may look be a bit confusing
~~~~

**Correction or proposal**

~~~~text
may look a bit confusing
~~~~

**Evidence**

~~~~text
The warning says statements 'may look be a bit confusing'. The verb 'be' is extraneous after 'look'. Independent disposition: canon/control/private/R4_SITES_065_072_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0193 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L131)

## MC-STK-ERR-0194

**Proposed** · inductive sequence index error

7115-7126

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
\mathcal{C}_2 \subset \mathcal{C}_2
~~~~

**Correction or proposal**

~~~~text
\mathcal{C}_2 \subset \mathcal{C}_3
~~~~

**Evidence**

~~~~text
The displayed increasing sequence repeats C_2: C_1 subset C_2 subset C_2 subset ... The inductive definition immediately below defines C_{n+1}; the third term of the illustrative sequence is C_3. Independent disposition: canon/control/private/R4_SITES_057_064_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0194 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L132)

## MC-STK-ERR-0195

**Proposed** · sheaf category operator notation error

7209-7221

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
\Mor_{Sh
[…]
\Mor_{Sh
[…]
\Mor_{Sh
[…]
\Mor_{Sh
~~~~

**Correction or proposal**

~~~~text
\Mor_{\Sh
[…]
\Mor_{\Sh
[…]
\Mor_{\Sh
[…]
\Mor_{\Sh
~~~~

**Evidence**

~~~~text
Four Hom subscripts use Sh(...) without the established control sequence. The sheaf-category notation throughout is the macro Sh, and the unescaped letters render as a product of variables rather than the category symbol. Independent disposition: canon/control/private/R4_SITES_065_072_INDEPENDENT_REVIEW.md.
~~~~

**Scope**  
Single proposal with 4 linked edits.

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0195 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L133)

## MC-STK-ERR-0196

**Proposed** · number agreement error

7240-7247

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
Lemmas
~~~~

**Correction or proposal**

~~~~text
Lemma
~~~~

**Evidence**

~~~~text
The prose says 'Lemmas' but cites a single lemma-topos-good-site reference. Only one lemma is invoked at this step. Independent disposition: canon/control/private/R4_SITES_065_072_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0196 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L134)

## MC-STK-ERR-0197

**Proposed** · missing relative marker error

7376-7381

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
is the one associates to
~~~~

**Correction or proposal**

~~~~text
is the one that associates to
~~~~

**Evidence**

~~~~text
The sentence says the functor 'is the one associates to' an arrow a sheaf. The relative clause lacks 'that'. Independent disposition: canon/control/private/R4_SITES_065_072_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0197 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L135)

## MC-STK-ERR-0198

**Proposed** · unbound localization object error

7652-7673

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
Lemma \ref{lemma-pullback-representable-sheaf}.
By
~~~~

**Correction or proposal**

~~~~text
Lemma \ref{lemma-pullback-representable-sheaf}.
Set $U = u(V)$.
By
~~~~

**Evidence**

~~~~text
After defining F=h_{u(V)}, the localization diagram suddenly uses C/U and j_U although U is not defined in the lemma. The intended localization object is u(V); the subsequent comparison also identifies j_F with the representable localization at that object. Independent disposition: canon/control/private/R4_SITES_057_064_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0198 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L136)

## MC-STK-ERR-0199

**Proposed** · number agreement error

7693-7702

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
morphisms of sites given to us
~~~~

**Correction or proposal**

~~~~text
morphism of sites given to us
~~~~

**Evidence**

~~~~text
The proof contrasts a singular choice of morphism of sites with 'the morphisms of sites given to us in the lemma'. The lemma supplies one morphism, and the next sentence compares two choices using 'both cases'. Independent disposition: canon/control/private/R4_SITES_073_075_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0199 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L137)

## MC-STK-ERR-0200

**Proposed** · slice codomain type error

7706-7727

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
\Sh(\mathcal{D})/\mathcal{F}
~~~~

**Correction or proposal**

~~~~text
\Sh(\mathcal{D})/\mathcal{G}
~~~~

**Evidence**

~~~~text
The localized morphism f' is typed with codomain Sh(D)/F. F is a sheaf on C, not D; the preceding square and lemma-localize-morphism-topoi give codomain Sh(D)/G. Independent disposition: canon/control/private/R4_SITES_057_064_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0200 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L138)

## MC-STK-ERR-0201

**Proposed** · false representable equality error

7788-7795

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
= f^{-1}h_V^\#
~~~~

**Evidence**

~~~~text
For an arbitrary morphism c:U->u(V), the source states h_U^#=f^{-1}h_V^#. In general f^{-1}h_V^#=h_{u(V)}^#, while h_U^# maps to it via c and need not equal it; the next line correctly defines that induced map. Independent disposition: canon/control/private/R4_SITES_057_064_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0201 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L139)

## MC-STK-ERR-0202

**Proposed** · colimit element noun error

7926-7936

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
determine the same object
~~~~

**Correction or proposal**

~~~~text
determine the same element
~~~~

**Evidence**

~~~~text
Two representatives of an element of (h_U)_p are said to determine the same object. The proof is comparing elements of the colimit, as stated at lines 7927 and 7935. Independent disposition: canon/control/private/R4_SITES_065_072_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0202 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L140)

## MC-STK-ERR-0203

**Proposed** · equivalence relation terminology error

7926-7936

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
chains of identities like this
~~~~

**Correction or proposal**

~~~~text
chains of identifications like this
~~~~

**Evidence**

~~~~text
The equivalence relation is said to require 'chains of identities like this'. The preceding relation is induced by morphisms and identifications, not by identity maps. Independent disposition: canon/control/private/R4_SITES_065_072_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0203 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L141)

## MC-STK-ERR-0204

**Proposed** · sentence fragment

7957-7962

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
\textit{Sets}$.
The functor
~~~~

**Correction or proposal**

~~~~text
\textit{Sets}$, the functor
~~~~

**Evidence**

~~~~text
The lemma statement ends 'For any functor ... Sets.' and starts a new fragment 'The functor...'. The introductory phrase must be joined to its predicate. Independent disposition: canon/control/private/R4_SITES_065_072_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0204 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L142)

## MC-STK-ERR-0205

**Proposed** · missing predicative link error

8022-8028

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
$p_*E = u^sE$ the sheaf
~~~~

**Correction or proposal**

~~~~text
$p_*E = u^sE$ to be the sheaf
~~~~

**Evidence**

~~~~text
The definition reads 'we define p_*E=u^sE the sheaf described'. The predicative construction lacks 'to be'. Independent disposition: canon/control/private/R4_SITES_065_072_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0205 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L143)

## MC-STK-ERR-0206

**Proposed** · subject verb agreement error

8042-8048

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
above define a morphism
~~~~

**Correction or proposal**

~~~~text
above defines a morphism
~~~~

**Evidence**

~~~~text
The singular subject 'the pair of functors' takes the plural verb 'define'. The grammatical subject is 'pair'. Independent disposition: canon/control/private/R4_SITES_073_075_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0206 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L144)

## MC-STK-ERR-0207

**Proposed** · false coequalizer preservation claim

8198-8223

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
it commutes with coequalizers, 
[…]
transforms
surjections into surjections and coequalizers into coequalizers.
~~~~

**Correction or proposal**

~~~~text
[…]
transforms
surjections into surjections.
~~~~

**Evidence**

~~~~text
The lemma claims p_* commutes with arbitrary coequalizers and says this follows from p_*E(U)=Map(u(U),E). For a fixed set S, Map(S,-) is a right adjoint and need not preserve coequalizers. With a coarsest-topology category having Hom(0,1) of size two, evaluation at 0 is a valid point and p_* at 1 is (-)^2; the coequalizer of the two maps {*}=>{0,1} becomes a singleton before squaring but has three classes after applying (-)^2. Independent disposition: canon/control/private/R4_SITES_073_075_INDEPENDENT_REVIEW.md.
~~~~

**Scope**  
Single proposal with 2 linked edits.

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0207 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L145)

## MC-STK-ERR-0208

**Proposed** · duplicated article error

8276-8281

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
Then the the category
~~~~

**Correction or proposal**

~~~~text
Then the category
~~~~

**Evidence**

~~~~text
The conclusion begins 'Then the the category'. The article is accidentally duplicated. Independent disposition: canon/control/private/R4_SITES_048_056_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0208 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L146)

## MC-STK-ERR-0209

**Proposed** · number agreement error

8382-8403

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
commutes with product and fibred products
~~~~

**Correction or proposal**

~~~~text
commutes with products and fibred products
~~~~

**Evidence**

~~~~text
The functor is said to commute with 'product and fibred products'. The criterion is preservation of finite limits; in this setting the intended pair is the final object/product and fibre products, and the singular bare 'product' is incomplete English. Independent disposition: canon/control/private/R4_SITES_048_056_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0209 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L147)

## MC-STK-ERR-0210

**Proposed** · wrong condition number error

8490-8500

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
Condition (2) holds
~~~~

**Correction or proposal**

~~~~text
Condition (3) holds
~~~~

**Evidence**

~~~~text
After conditions (1) and (2) are checked, the exactness condition is again called Condition (2). Exactness of the stalk functor is condition (3) of Definition definition-point at lines 7901-7902. Independent disposition: canon/control/private/R4_SITES_048_056_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0210 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L148)

## MC-STK-ERR-0211

**Proposed** · topology name error

8490-8500

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
the topology is discrete
~~~~

**Correction or proposal**

~~~~text
the topology is chaotic
~~~~

**Evidence**

~~~~text
The example assumes the chaotic topology but the final sentence calls it discrete. Example example-indiscrete at lines 820-825 defines the same isomorphism-only coverings as the chaotic or indiscrete topology; discrete is the opposite extreme terminology used separately later. Independent disposition: canon/control/private/R4_SITES_048_056_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0211 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L149)

## MC-STK-ERR-0212

**Proposed** · missing predicate error

8580-8588

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
The first equality since
~~~~

**Correction or proposal**

~~~~text
The first equality holds since
~~~~

**Evidence**

~~~~text
The explanation begins 'The first equality since f^{-1}=u_s'. The predicate is missing. Independent disposition: canon/control/private/R4_SITES_048_056_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0212 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L150)

## MC-STK-ERR-0213

**Proposed** · unmatched delimiter error

8616-8621

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
i_*E(v(u(U)) =
~~~~

**Correction or proposal**

~~~~text
i_*E(v(u(U))) =
~~~~

**Evidence**

~~~~text
The display has i_*E(v(u(U)) with one missing closing parenthesis before the equality to Mor. The identical construction at line 8157 reads i_*E(u(U)) = Mor(u(U),E); here the argument is v(u(U)). Independent disposition: canon/control/private/R4_SITES_048_056_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0213 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L151)

## MC-STK-ERR-0214

**Proposed** · malformed formula reference prose error

8620-8625

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
which is equal to
~~~~

**Evidence**

~~~~text
The sentence reads 'this is the same as the formula for which is equal to (v composed u)^pE'. The object after 'formula for' is missing and 'which is equal to' has no antecedent; the displayed Hom formula is precisely the formula for (v composed u)^pE. Independent disposition: canon/control/private/R4_SITES_048_056_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0214 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L152)

## MC-STK-ERR-0215

**Proposed** · wrong point subscript error

8625-8634

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
\mathcal{F}_q
~~~~

**Correction or proposal**

~~~~text
\mathcal{F}_p
~~~~

**Evidence**

~~~~text
The functor right-adjoint to g_*i_* is called the stalk functor F maps to F_q. Here g and i construct the new point p of C; q is the original point of D, so F on C has stalk F_p, not F_q. The following sentence also names p^{-1}. Independent disposition: canon/control/private/R4_SITES_048_056_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0215 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L153)

## MC-STK-ERR-0216

**Proposed** · undefined localization morphism error

8795-8809

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
j^{-1}
~~~~

**Correction or proposal**

~~~~text
j_U^{-1}
~~~~

**Evidence**

~~~~text
The proof uses q^{-1} composed with j^{-1}=p^{-1}. The localization morphism throughout the lemma is j_U; no unindexed j is defined here. Independent disposition: canon/control/private/R4_SITES_048_056_INDEPENDENT_REVIEW.md.
~~~~

[Source](../../SOURCES.md#src-059ef47079b1e7) · MC-STK-ERR-0216 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r4/source-map.jsonl#L154)

## MC-STK-ERR-0217

**Proposed** · malformed fibre-product base subscript

sites.tex:6513

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
\times_{h_{u(V'), c'}^\#}
~~~~

**Correction or proposal**

~~~~text
\times_{h_{u(V')}^\#, c'}
~~~~

**Evidence**

~~~~text
Line 6515 identifies h_{u(V')}^# as the fibre-product base and c' as its structure map.
~~~~

[Source](../../SOURCES.md#src-da0cce36ba49b1) · MC-STK-ERR-0217 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r5/source-map.jsonl#L1)

## MC-STK-ERR-0218

**Proposed** · false final-object assertion

sites.tex:6821-6822

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
has a final
~~~~

**Correction or proposal**

~~~~text
has an
~~~~

**Evidence**

~~~~text
The indexing objects allow arbitrary psi:u(U')->u(U), which need not be u(alpha); the proof uses only the indexed object (U,id).
~~~~

[Source](../../SOURCES.md#src-da0cce36ba49b1) · MC-STK-ERR-0218 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r5/source-map.jsonl#L2)

## MC-STK-ERR-0219

**Proposed** · missing preposition

sites.tex:7054

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
Denote $g
~~~~

**Correction or proposal**

~~~~text
Denote by $g
~~~~

**Evidence**

~~~~text
English names a morphism with the construction 'denote by'.
~~~~

[Source](../../SOURCES.md#src-da0cce36ba49b1) · MC-STK-ERR-0219 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r5/source-map.jsonl#L3)

## MC-STK-ERR-0220

**Proposed** · sentence-initial capitalization

sites.tex:9140

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
let $\{(p_i, u_i)\}
~~~~

**Correction or proposal**

~~~~text
Let $\{(p_i, u_i)\}
~~~~

**Evidence**

~~~~text
The lemma sentence begins at this token.
~~~~

[Source](../../SOURCES.md#src-da0cce36ba49b1) · MC-STK-ERR-0220 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r5/source-map.jsonl#L4)

## MC-STK-ERR-0221

**Proposed** · missing predicate

sites.tex:9224

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
The first equality since
~~~~

**Correction or proposal**

~~~~text
The first equality holds since
~~~~

**Evidence**

~~~~text
The explanatory clause requires 'holds' before 'since'.
~~~~

[Source](../../SOURCES.md#src-da0cce36ba49b1) · MC-STK-ERR-0221 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r5/source-map.jsonl#L5)

## MC-STK-ERR-0222

**Proposed** · plural agreement

sites.tex:9316,9324,9418

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
distinct image
[…]
distinct image
[…]
distinct image
~~~~

**Correction or proposal**

~~~~text
distinct images
[…]
distinct images
[…]
distinct images
~~~~

**Evidence**

~~~~text
Each locus compares two distinct sections/elements and therefore has plural images.
~~~~

**Scope**  
Single proposal with 3 linked edits.

[Source](../../SOURCES.md#src-da0cce36ba49b1) · MC-STK-ERR-0222 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r5/source-map.jsonl#L6)

## MC-STK-ERR-0223

**Proposed** · wrong transition-map symbol

sites.tex:9349

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
g_{ii'}
~~~~

**Correction or proposal**

~~~~text
f_{ii'}
~~~~

**Evidence**

~~~~text
The refinement is introduced and used with transition maps f_{ii'}.
~~~~

[Source](../../SOURCES.md#src-da0cce36ba49b1) · MC-STK-ERR-0223 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r5/source-map.jsonl#L7)

## MC-STK-ERR-0224

**Proposed** · missing sheafification

sites.tex:9443

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
\coprod h_{U_i}
~~~~

**Correction or proposal**

~~~~text
\coprod h_{U_i}^\#
~~~~

**Evidence**

~~~~text
The coproduct is asserted in Sh(C); the exact sheafified analogue occurs at line 9170.
~~~~

[Source](../../SOURCES.md#src-da0cce36ba49b1) · MC-STK-ERR-0224 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r5/source-map.jsonl#L8)

## MC-STK-ERR-0225

**Proposed** · dropped mathematical qualifier

sites.tex:9533

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
enough contractible objects
~~~~

**Correction or proposal**

~~~~text
enough weakly contractible objects
~~~~

**Evidence**

~~~~text
Only weakly contractible objects are defined and used in this section.
~~~~

[Source](../../SOURCES.md#src-da0cce36ba49b1) · MC-STK-ERR-0225 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r5/source-map.jsonl#L9)

## MC-STK-ERR-0226

**Proposed** · singular predicate complement

sites.tex:9841

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
be maps of sheaves
~~~~

**Correction or proposal**

~~~~text
be a map of sheaves
~~~~

**Evidence**

~~~~text
The subject alpha is one morphism.
~~~~

[Source](../../SOURCES.md#src-da0cce36ba49b1) · MC-STK-ERR-0226 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r5/source-map.jsonl#L10)

## MC-STK-ERR-0227

**Proposed** · malformed site description

sites.tex:9864-9866

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
and coverings countable families
~~~~

**Correction or proposal**

~~~~text
, with coverings the countable families
~~~~

**Evidence**

~~~~text
The sentence defines the sites and then their covering families; 'with coverings the...' supplies the missing relation.
~~~~

[Source](../../SOURCES.md#src-da0cce36ba49b1) · MC-STK-ERR-0227 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r5/source-map.jsonl#L11)

## MC-STK-ERR-0228

**Proposed** · missing preposition

sites.tex:9949

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
applied the empty covering
~~~~

**Correction or proposal**

~~~~text
applied to the empty covering
~~~~

**Evidence**

~~~~text
The lemma is applied to an argument.
~~~~

[Source](../../SOURCES.md#src-da0cce36ba49b1) · MC-STK-ERR-0228 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r5/source-map.jsonl#L12)

## MC-STK-ERR-0229

**Proposed** · missing covered object

sites.tex:10015

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
is still a covering of
~~~~

**Correction or proposal**

~~~~text
is still a covering of $u(U)$
~~~~

**Evidence**

~~~~text
Every displayed arrow in the reduced family targets u(U).
~~~~

[Source](../../SOURCES.md#src-da0cce36ba49b1) · MC-STK-ERR-0229 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r5/source-map.jsonl#L13)

## MC-STK-ERR-0230

**Proposed** · malformed Let declaration

sites.tex:10042

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
by a diagram
~~~~

**Correction or proposal**

~~~~text
be a diagram
~~~~

**Evidence**

~~~~text
After 'Let', the indexed assignment must be declared to be a diagram.
~~~~

[Source](../../SOURCES.md#src-da0cce36ba49b1) · MC-STK-ERR-0230 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r5/source-map.jsonl#L14)

## MC-STK-ERR-0231

**Proposed** · case-inconsistent operator notation

sites.tex:10057

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
\colim^{PSh}
~~~~

**Correction or proposal**

~~~~text
\colim^{Psh}
~~~~

**Evidence**

~~~~text
Line 10046 defines the presheaf colimit notation as Psh and adjacent uses retain that spelling.
~~~~

[Source](../../SOURCES.md#src-da0cce36ba49b1) · MC-STK-ERR-0231 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r5/source-map.jsonl#L15)

## MC-STK-ERR-0232

**Proposed** · number agreement

sites.tex:10285

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
two morphism of
~~~~

**Correction or proposal**

~~~~text
two morphisms of
~~~~

**Evidence**

~~~~text
The source explicitly introduces two parallel morphisms a and b.
~~~~

[Source](../../SOURCES.md#src-da0cce36ba49b1) · MC-STK-ERR-0232 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r5/source-map.jsonl#L16)

## MC-STK-ERR-0233

**Proposed** · subject-verb agreement

sites.tex:10326

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
which agrees
~~~~

**Correction or proposal**

~~~~text
which agree
~~~~

**Evidence**

~~~~text
The antecedent is the plural pair of pushforward and pullback functors.
~~~~

[Source](../../SOURCES.md#src-da0cce36ba49b1) · MC-STK-ERR-0233 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r5/source-map.jsonl#L17)

## MC-STK-ERR-0234

**Proposed** · comma separating subject and predicate

sites.tex:10329

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
of a space, works
~~~~

**Correction or proposal**

~~~~text
of a space works
~~~~

**Evidence**

~~~~text
The full gerund phrase is the subject of 'works'.
~~~~

[Source](../../SOURCES.md#src-da0cce36ba49b1) · MC-STK-ERR-0234 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r5/source-map.jsonl#L18)

## MC-STK-ERR-0235

**Proposed** · lexical typo

sites.tex:10384

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
trying the define
~~~~

**Correction or proposal**

~~~~text
trying to define
~~~~

**Evidence**

~~~~text
The infinitive construction is 'trying to define'.
~~~~

[Source](../../SOURCES.md#src-da0cce36ba49b1) · MC-STK-ERR-0235 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r5/source-map.jsonl#L19)

## MC-STK-ERR-0236

**Proposed** · corrupted French quotation

sites.tex:10462

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
the structure
~~~~

**Correction or proposal**

~~~~text
de structure
~~~~

**Evidence**

~~~~text
The quoted construction is 'espece de structure algebrique'.
~~~~

[Source](../../SOURCES.md#src-da0cce36ba49b1) · MC-STK-ERR-0236 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r5/source-map.jsonl#L20)

## MC-STK-ERR-0237

**Proposed** · French adjective agreement

sites.tex:10463

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
projectives finie
~~~~

**Correction or proposal**

~~~~text
projectives finies
~~~~

**Evidence**

~~~~text
The adjective agrees with plural 'limites'.
~~~~

[Source](../../SOURCES.md#src-da0cce36ba49b1) · MC-STK-ERR-0237 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r5/source-map.jsonl#L21)

## MC-STK-ERR-0238

**Proposed** · duplicated direction syntax

sites.tex:10478-10479

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
from $\Sh(\mathcal{D}) \to \Sh(\mathcal{C})$
~~~~

**Correction or proposal**

~~~~text
$\Sh(\mathcal{D}) \to \Sh(\mathcal{C})$
~~~~

**Evidence**

~~~~text
The displayed arrow already expresses the morphism's source and target.
~~~~

[Source](../../SOURCES.md#src-da0cce36ba49b1) · MC-STK-ERR-0238 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r5/source-map.jsonl#L22)

## MC-STK-ERR-0239

**Proposed** · incomplete monoid-object datum and axioms

sites.tex:10545-10546

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
a pair $(\mathcal{F}, \cdot)$
[…]
with suitable axiom.
~~~~

**Correction or proposal**

~~~~text
a triple $(\mathcal{F}, \cdot, 1)$
[…]
with suitable axioms.
~~~~

**Evidence**

~~~~text
A monoid object requires multiplication, a unit, associativity, and unit axioms; the adjacent group and unital-ring data confirm this convention.
~~~~

**Scope**  
Single proposal with 2 linked edits.

[Source](../../SOURCES.md#src-da0cce36ba49b1) · MC-STK-ERR-0239 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r5/source-map.jsonl#L23)

## MC-STK-ERR-0240

**Proposed** · article agreement

sites.tex:10549

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
An sheaf
~~~~

**Correction or proposal**

~~~~text
A sheaf
~~~~

**Evidence**

~~~~text
The following noun begins with a consonant sound.
~~~~

[Source](../../SOURCES.md#src-da0cce36ba49b1) · MC-STK-ERR-0240 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r5/source-map.jsonl#L24)

## MC-STK-ERR-0241

**Proposed** · subject-verb agreement

sites.tex:10605-10606

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
is the set
~~~~

**Correction or proposal**

~~~~text
are the set
~~~~

**Evidence**

~~~~text
The grammatical subject is plural 'global sections'.
~~~~

[Source](../../SOURCES.md#src-da0cce36ba49b1) · MC-STK-ERR-0241 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r5/source-map.jsonl#L25)

## MC-STK-ERR-0242

**Proposed** · object-morphism type error

sites.tex:10622

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
be objects of
~~~~

**Correction or proposal**

~~~~text
be morphisms of
~~~~

**Evidence**

~~~~text
The declarations a,b:V->U and the coequalizer diagram require parallel morphisms.
~~~~

[Source](../../SOURCES.md#src-da0cce36ba49b1) · MC-STK-ERR-0242 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r5/source-map.jsonl#L26)

## MC-STK-ERR-0243

**Proposed** · wrong ringed-topos qualifier

sites.tex:10761

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
of ringed topoi
~~~~

**Correction or proposal**

~~~~text
of topoi
~~~~

**Evidence**

~~~~text
The diagram uses only ordinary topoi and f_*,g^{-1}; the parallel composition remark at line 10735 says topoi.
~~~~

[Source](../../SOURCES.md#src-da0cce36ba49b1) · MC-STK-ERR-0243 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r5/source-map.jsonl#L27)

## MC-STK-ERR-0244

**Proposed** · malformed and shadowed sieve definition

sites.tex:11272-11274

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
such that $S$ the image of $h_{U_i} \to h_U$
~~~~

**Correction or proposal**

~~~~text
such that the sieve generated by the $f_i$
~~~~

**Evidence**

~~~~text
The preceding definition identifies the sieve generated by a covering family, which is exactly what must be contained in S.
~~~~

[Source](../../SOURCES.md#src-da0cce36ba49b1) · MC-STK-ERR-0244 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r5/source-map.jsonl#L28)

## MC-STK-ERR-0245

**Proposed** · morphism-subobject type error

sites.tex:11276,11278

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
$h_{U_{ij}} \to h_{U_i}$
[…]
$h_{U_{ij}} \to h_U$
~~~~

**Correction or proposal**

~~~~text
the image of $h_{U_{ij}} \to h_{U_i}$
[…]
the image of $h_{U_{ij}} \to h_U$
~~~~

**Evidence**

~~~~text
A morphism of representables contributes its image subpresheaf to a sieve.
~~~~

**Scope**  
Single proposal with 2 linked edits.

[Source](../../SOURCES.md#src-da0cce36ba49b1) · MC-STK-ERR-0245 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r5/source-map.jsonl#L29)

## MC-STK-ERR-0246

**Proposed** · spelling error

sites.tex:11293

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
In stead
~~~~

**Correction or proposal**

~~~~text
Instead
~~~~

**Evidence**

~~~~text
The adverb is one word.
~~~~

[Source](../../SOURCES.md#src-da0cce36ba49b1) · MC-STK-ERR-0246 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r5/source-map.jsonl#L30)

## MC-STK-ERR-0247

**Proposed** · undefined ambient category

sites.tex:11299

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
$T \in \mathcal{U}$
~~~~

**Correction or proposal**

~~~~text
$T \in \mathcal{C}$
~~~~

**Evidence**

~~~~text
T is an object of the ambient site C on which the sieve S is evaluated.
~~~~

[Source](../../SOURCES.md#src-da0cce36ba49b1) · MC-STK-ERR-0247 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r5/source-map.jsonl#L31)

## MC-STK-ERR-0248

**Proposed** · wrong factorization index

sites.tex:11303-11304

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
= f_i \circ \alpha_{i'}'
~~~~

**Correction or proposal**

~~~~text
= f_{i'} \circ \alpha_{i'}'
~~~~

**Evidence**

~~~~text
The second chosen factorization is indexed by i' and must use f_{i'}.
~~~~

[Source](../../SOURCES.md#src-da0cce36ba49b1) · MC-STK-ERR-0248 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r5/source-map.jsonl#L32)

## MC-STK-ERR-0249

**Proposed** · coverage-versus-covering type error

sites.tex:11343-11351

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
be two coverings defining
~~~~

**Correction or proposal**

~~~~text
be two sets of coverings defining
~~~~

**Evidence**

~~~~text
Each Cov_k(C) is a set or system of covering families, as the surrounding definition and discussion state.
~~~~

[Source](../../SOURCES.md#src-da0cce36ba49b1) · MC-STK-ERR-0249 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r5/source-map.jsonl#L33)

## MC-STK-ERR-0250

**Proposed** · wrong object of enlargement

sites.tex:11363

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
add to $\mathcal{C}$ any set of families
~~~~

**Correction or proposal**

~~~~text
add to $\text{Cov}(\mathcal{C})$ any set of families
~~~~

**Evidence**

~~~~text
Adding covering families enlarges Cov(C), not the objects and morphisms of C.
~~~~

[Source](../../SOURCES.md#src-da0cce36ba49b1) · MC-STK-ERR-0250 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r5/source-map.jsonl#L34)

## MC-STK-ERR-0251

**Proposed** · missing cross-reference command

sites.tex:11503

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
{categories-lemma-functorial-colimit}
~~~~

**Correction or proposal**

~~~~text
\ref{categories-lemma-functorial-colimit}
~~~~

**Evidence**

~~~~text
The exact label exists in categories.tex and line 524 uses the correct ref command for it.
~~~~

[Source](../../SOURCES.md#src-da0cce36ba49b1) · MC-STK-ERR-0251 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r5/source-map.jsonl#L35)

## MC-STK-ERR-0252

**Proposed** · wrong representative codomain

sites.tex:11598

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
\Mor_{\textit{PSh}(\mathcal{C})}(S'', L\mathcal{F})
~~~~

**Correction or proposal**

~~~~text
\Mor_{\textit{PSh}(\mathcal{C})}(S'', \mathcal{F})
~~~~

**Evidence**

~~~~text
The representatives are maps into F, and equality after refinement must be established before applying L.
~~~~

[Source](../../SOURCES.md#src-da0cce36ba49b1) · MC-STK-ERR-0252 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r5/source-map.jsonl#L36)

## MC-STK-ERR-0253

**Proposed** · wrong Hom category

sites.tex:11606

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
\Mor_\mathcal{C}(S, L\mathcal{F})
~~~~

**Correction or proposal**

~~~~text
\Mor_{\textit{PSh}(\mathcal{C})}(S, L\mathcal{F})
~~~~

**Evidence**

~~~~text
Both S and LF are presheaves on C.
~~~~

[Source](../../SOURCES.md#src-da0cce36ba49b1) · MC-STK-ERR-0253 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r5/source-map.jsonl#L37)

## MC-STK-ERR-0254

**Proposed** · missing text-math boundary space

sites.tex:11626

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
choice$ V'
~~~~

**Correction or proposal**

~~~~text
choice $V'
~~~~

**Evidence**

~~~~text
The prose word and following inline-math variable require a separating space.
~~~~

[Source](../../SOURCES.md#src-da0cce36ba49b1) · MC-STK-ERR-0254 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r5/source-map.jsonl#L38)

## MC-STK-ERR-1759

**Proposed** · source correction

sites.tex · 1635, 2658, 2670

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
cohomology group
[…]
cohomology group
[…]
groups.
~~~~

**Correction or proposal**

~~~~text
cohomology set
[…]
cohomology set
[…]
sets.
~~~~

**Evidence**

~~~~text
The definition makes H^0 an equalizer of sets for a set-valued presheaf and supplies no group operations. This cannot uniformly be a group: on the category with one object and its identity, use only the identity covering and let F take the empty set. Its restriction is the identity of the empty set; the sheaf condition for the identity covering holds, and H^0 of that covering is empty. A group must contain an identity element, so this H^0 is not a group. The identity functor of the same site gives the same counterexample at the quasi-continuous loci. Replace group/groups by set/sets in all three reported phrases.
~~~~

**Scope**

~~~~text
Single proposal with 3 linked edits. Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r55/REVIEW.md · MC-STK-ERR-1759
~~~~

[Source](../../SOURCES.md#src-9ea26d3e1778e9) · MC-STK-ERR-1759 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r55/source-map.jsonl#L6)

## MC-STK-ERR-1760

**Proposed** · source correction

sites.tex · 3342

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
h_{U_{\alpha(c)}}
~~~~

**Correction or proposal**

~~~~text
h_{U_{\alpha(c)}}^\#
~~~~

**Evidence**

~~~~text
Write v:V_c to U_alpha(c) for the refinement map. Applying sheafification to the induced map of representable presheaves gives h_Vc-sharp to h_Ualpha(c)-sharp. Since F_iota(alpha(c)) is a sheaf, the section s_alpha(c) corresponds by Yoneda and the sheafification adjunction to a unique map from h_Ualpha(c)-sharp to that sheaf. Composing these two maps and the given map to h_U-sharp corresponds to the restriction of the image of s_alpha(c), which is id_U restricted to V_c. By the same adjunction/Yoneda bijection this is exactly the map h_Vc-sharp to h_U-sharp induced by V_c to U. The added marker makes the displayed chain this actual chain of sheaf morphisms.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r55/REVIEW.md · MC-STK-ERR-1760
~~~~

[Source](../../SOURCES.md#src-9ea26d3e1778e9) · MC-STK-ERR-1760 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r55/source-map.jsonl#L7)

## MC-STK-ERR-1762

**Proposed** · source correction

sites.tex · 5362

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
\to j_{U!}*
~~~~

**Correction or proposal**

~~~~text
\to j_{U!}^{PSh}*
~~~~

**Evidence**

~~~~text
At X the presheaf extension of G is the disjoint union of G(X,a) over a:X to U. Applying that functor to G to the terminal presheaf sends (a,s) to (a,*), and its target is the disjoint union of singleton sets indexed by a, canonically h_U(X). This map is natural because restriction sends (a,s) to (a composed with b, G(b)(s)); on the target it sends a to a composed with b. Thus the named gamma factors through j_{U!}^{PSh}*, exactly as the following identification requires. Adding the PSh superscript supplies the actual intermediate object.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r55/REVIEW.md · MC-STK-ERR-1762
~~~~

[Source](../../SOURCES.md#src-9ea26d3e1778e9) · MC-STK-ERR-1762 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r55/source-map.jsonl#L9)

## MC-STK-ERR-1772

**Proposed** · source correction

sites.tex · 9303

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
f_{j j_0}
~~~~

**Correction or proposal**

~~~~text
g_{j j_0}
~~~~

**Evidence**

~~~~text
The supplied J-system has transition maps g_{j j_0}:V_j to V_{j_0}. With f prime:V_{j_0} to W, its pullback of W_k to V_j therefore uses f prime composed with g_{j j_0}. For j prime at least j, the transition g_{j prime j} induces the map between these pullbacks because g_{j j_0} composed with g_{j prime j}=g_{j prime j_0}; identities and compositions follow uniquely from the pullback property. This is the exact system used to take the subsequent colimits and construct the refinement.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r55/REVIEW.md · MC-STK-ERR-1772
~~~~

[Source](../../SOURCES.md#src-9ea26d3e1778e9) · MC-STK-ERR-1772 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r55/source-map.jsonl#L19)

## MC-STK-ERR-1779

**Proposed** · source correction

sites.tex · 11484, 11574

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
\ref{lemma-sieves-set}
[…]
\ref{lemma-sieves-set}
~~~~

**Correction or proposal**

~~~~text
\ref{lemma-topology-basic}
[…]
\ref{lemma-topology-basic}
~~~~

**Evidence**

~~~~text
Lemma sieves-set proves that an intersection is a sieve, without asserting that it is covering. Lemma topology-basic (1) proves finite intersections of covering sieves are covering: if alpha:V to U is in S(V), pulling back S intersect S prime along alpha gives the pullback of S prime, which covers V; transitivity then makes S intersect S prime cover U. This is exactly the fact needed both for the directed colimit at 11484 and the common representative sieve at 11574. Replace the two wrong references by this proved lemma; the latter matching occurrence was found directly during the source review.
~~~~

**Scope**

~~~~text
Single proposal with 2 linked edits. Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r55/REVIEW.md · MC-STK-ERR-1779
~~~~

[Source](../../SOURCES.md#src-9ea26d3e1778e9) · MC-STK-ERR-1779 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r55/source-map.jsonl#L26)

## MC-STK-ERR-1754

**Editorial** · copyedit

sites.tex · 583

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
verify they are each others inverse.
~~~~

**Correction or proposal**

~~~~text
verify that they are each other's inverses.
~~~~

**Evidence**

~~~~text
Insert the missing possessive apostrophe and state that the two constructed maps are inverses. The map constructions and the adjunction statement remain unchanged.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r55/REVIEW.md · MC-STK-ERR-1754
~~~~

[Source](../../SOURCES.md#src-9ea26d3e1778e9) · MC-STK-ERR-1754 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r55/source-map.jsonl#L1)

## MC-STK-ERR-1755

**Editorial** · copyedit

sites.tex · 781

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
a presheaves and sheaves
~~~~

**Correction or proposal**

~~~~text
presheaves and sheaves
~~~~

**Evidence**

~~~~text
Remove the singular article before the coordinated plural nouns presheaves and sheaves. Preserve the existing comparison and its reference.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r55/REVIEW.md · MC-STK-ERR-1755
~~~~

[Source](../../SOURCES.md#src-9ea26d3e1778e9) · MC-STK-ERR-1755 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r55/source-map.jsonl#L2)

## MC-STK-ERR-1756

**Editorial** · copyedit

sites.tex · 801

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
We first replace by
~~~~

**Correction or proposal**

~~~~text
We first replace
~~~~

**Evidence**

~~~~text
Delete the first by in replace by G-Sets by a full subcategory, leaving the intended category replacement and both set-theoretic references intact.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r55/REVIEW.md · MC-STK-ERR-1756
~~~~

[Source](../../SOURCES.md#src-9ea26d3e1778e9) · MC-STK-ERR-1756 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r55/source-map.jsonl#L3)

## MC-STK-ERR-1757

**Editorial** · copyedit

sites.tex · 1310

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
the category of sheaves are equal.
~~~~

**Correction or proposal**

~~~~text
the categories of sheaves are equal.
~~~~

**Evidence**

~~~~text
Use the plural categories as the subject of are equal, referring to the two sheaf categories in the preceding inclusions.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r55/REVIEW.md · MC-STK-ERR-1757
~~~~

[Source](../../SOURCES.md#src-9ea26d3e1778e9) · MC-STK-ERR-1757 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r55/source-map.jsonl#L4)

## MC-STK-ERR-1758

**Editorial** · copyedit

sites.tex · 1333

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
and refinement given
~~~~

**Correction or proposal**

~~~~text
, with the refinement given
~~~~

**Evidence**

~~~~text
Attach the refinement data to the chosen family with with the refinement given by, preserving alpha and every component f_j.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r55/REVIEW.md · MC-STK-ERR-1758
~~~~

[Source](../../SOURCES.md#src-9ea26d3e1778e9) · MC-STK-ERR-1758 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r55/source-map.jsonl#L5)

## MC-STK-ERR-1761

**Editorial** · copyedit

sites.tex · 3939

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
implies that
~~~~

**Correction or proposal**

~~~~text
imply that
~~~~

**Evidence**

~~~~text
The plural subject compatibilities takes imply, preserving the exact adjunction assertion and all of its indices.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r55/REVIEW.md · MC-STK-ERR-1761
~~~~

[Source](../../SOURCES.md#src-9ea26d3e1778e9) · MC-STK-ERR-1761 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r55/source-map.jsonl#L8)

## MC-STK-ERR-1763

**Editorial** · copyedit

sites.tex · 5844, 5942, 5980

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
glueing data
[…]
glueing data
[…]
glueing data
~~~~

**Correction or proposal**

~~~~text
glueing datum
[…]
glueing datum
[…]
glueing datum
~~~~

**Evidence**

~~~~text
Each singular article introduces one structured collection. Use datum for that single structure, retaining data for collections or the category of such structures. The nearby defining occurrence at 5942 has the same singular article an across the line break and is repaired in the same unit.
~~~~

**Scope**

~~~~text
Single proposal with 3 linked edits. Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r55/REVIEW.md · MC-STK-ERR-1763
~~~~

[Source](../../SOURCES.md#src-9ea26d3e1778e9) · MC-STK-ERR-1763 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r55/source-map.jsonl#L10)

## MC-STK-ERR-1764

**Editorial** · copyedit

sites.tex · 6047

*Version*  
Pinned source SHA-256 07ae4690c2d8eb6873837d3d14a37f07408bb14f9e0be6077ed570c220b1845d

**Reading or claim**

~~~~text
on the site on or the object
~~~~

**Correction or proposal**

~~~~text
on the site or on the object
~~~~

**Evidence**

~~~~text
The coordinated objects of the hypotheses are the site and the object of localization. Moving the misplaced on yields on the site or on the object.
~~~~

**Scope**

~~~~text
Evidence in https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r55/REVIEW.md · MC-STK-ERR-1764
~~~~

[Source](../../SOURCES.md#src-9ea26d3e1778e9) · MC-STK-ERR-1764 · [Original passage or record](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts/blob/4802f38a6f35b7928c6f3bde7a46d8a1989b5466/ai-integrated/candidates/commons/stacks/errata/r55/source-map.jsonl#L11)
