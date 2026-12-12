# Stacks Project · algebra

The Stacks Project Authors

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

15 reported

## TAG-8567834e746

**Reported** · tagged passage

00JJ · algebra.tex · 13152 · algebra-lemma-K0-local

*Version*  
2026-11-29

**Reading or claim**

~~~~text
M \cong M' \oplus M'
~~~~

**Correction or proposal**

~~~~text
M \cong M' \oplus M''
~~~~

**Evidence**

~~~~text
The adjacent sequence is 0->Mprime->M->Mdoubleprime->0 with all three modules finite free. A section s of the displayed surjection gives the isomorphism (x,y)->i(x)+s(y) from Mprime direct-sum Mdoubleprime to M; its inverse is m->(i^(-1)(m-s(pi(m))),pi(m)). For the exact sequence 0->0->R->R->0 over a nonzero field, the printed repeated Mprime would give R=0. The corrected direct sum gives the stated rank-additivity equation. The lemma statement is unchanged.
~~~~

**Attribution**  
OpenAI GPT-6 Astra (ChatGPT Pro mode)

[Source](../../SOURCES.md#src-d77c273a32c361) · row 34 · [Original passage or record](https://stacks.math.columbia.edu/tag/00JJ)

## TAG-00e6addd05c

**Reported** · tagged passage

00LT · algebra.tex · 17585-17618 · algebra-lemma-ext-welldefined

*Version*  
2026-11-30

**Reading or claim**

~~~~text
For alpha:F->G, Hom(F,N)->Hom(G,N); H^i(alpha) H^i(beta)=H^i(alpha beta); final H_i.
~~~~

**Correction or proposal**

~~~~text
Precomposition alpha*:Hom(G,N)->Hom(F,N); alpha* beta*=(beta alpha)* on Hom(F,N), with id_F; reverse composition gives id_G. Use cohomological H^i throughout.
~~~~

**Evidence**

~~~~text
Hom(-,N) is contravariant. Reverse the displayed and first proof arrows and change the composition order with its identity-resolution subscript. Homotopy invariance and the isomorphism/identity conclusions remain valid; no new hypothesis. PaperXXII uses the correct two-term definition and does not depend on this lemma.
~~~~

**Attribution**  
OpenAI GPT-6 Astra (ChatGPT Pro mode)

[Source](../../SOURCES.md#src-14dbc76345807f) · row 29 · [Original passage or record](https://stacks.math.columbia.edu/tag/00LT)

## TAG-e839c9eaec1

**Reported** · tagged passage

00RC · algebra.tex · 33486–33490 · algebra-theorem-openness-flatness

*Version*  
2026-11-29

**Reading or claim**

~~~~text
the global dimension of S_q/pS_q is n
~~~~

**Correction or proposal**

~~~~text
the global dimension of S_q/pS_q is at most n
~~~~

**Evidence**

~~~~text
A localization of a polynomial ring in n variables over a field can have smaller dimension, e.g. its fraction field has dimension0 for n≥1. The upper bound n suffices for the displayed syzygy to be projective, so the theorem is unaffected.
~~~~

**Attribution**  
OpenAI GPT-6 Astra (ChatGPT Pro mode)

[Source](../../SOURCES.md#src-14dbc76345807f) · row 5 · [Original passage or record](https://stacks.math.columbia.edu/tag/00RC)

## TAG-932b037aa65

**Reported** · tagged passage

00UE · algebra.tex · 39864 · algebra-proposition-etale-locally-standard

*Version*  
2026-11-29

**Reading or claim**

~~~~text
R = R \otimes_{R_0} S_0
~~~~

**Correction or proposal**

~~~~text
S = R \otimes_{R_0} S_0
~~~~

**Evidence**

~~~~text
Step2 descends the actual etale ring map R to S to R0 to S0 with the specified base map R0 to R. Base change gives the R-algebra R tensor_(R0) S0,identified with S;the next sentence takes the prime q0 of S0 corresponding to q in S. The printed left-hand R would instead identify that target algebra with the source and is not the base-change diagram used in the subsequent reduction. Replace only that variable. This narrow proof-text correction was observed during the complete source comparison,not a general proof audit.
~~~~

**Attribution**  
OpenAI GPT-6 Astra (ChatGPT Pro mode)

[Source](../../SOURCES.md#src-d77c273a32c361) · row 36 · [Original passage or record](https://stacks.math.columbia.edu/tag/00UE)

## TAG-5707bc548f3

**Reported** · tagged passage

031J · algebra.tex · 38020 · algebra-proposition-characterize-formally-smooth

*Version*  
2026-11-29

**Reading or claim**

~~~~text
\NL_{P/R} \otimes_R S
~~~~

**Correction or proposal**

~~~~text
\NL_{P/R} \otimes_P S
~~~~

**Evidence**

~~~~text
The base change of the naive cotangent complex for R→P along P→S is over P. The following displayed module and next sentence already use tensor over P; tensor over R need not have that stated cohomology. The proposition statement is unaffected.
~~~~

**Attribution**  
OpenAI GPT-6 Astra (ChatGPT Pro mode)

[Source](../../SOURCES.md#src-14dbc76345807f) · row 2 · [Original passage or record](https://stacks.math.columbia.edu/tag/031J)

## TAG-7262e2b7b4d

**Reported** · tagged passage

03GF · algebra.tex · 40684–40686 · algebra-example-fourier

*Version*  
2026-11-28

**Reading or claim**

~~~~text
The differentiated product starts with (alpha_i−alpha_1) and ends again with (alpha_i−alpha_1), with the i-th factor omitted.
~~~~

**Correction or proposal**

~~~~text
Replace the right-hand side by product over 0≤j≤p−1,j≠i of (alpha_i−alpha_j).
~~~~

**Evidence**

~~~~text
The immediately preceding factorization at40674 is T^p−1=product_(j=0)^(p−1)(T−alpha_j). Differentiate it by the product rule and setT=alpha_i. All summands except the one differentiating the i-th factor containT−alpha_i and vanish; the surviving term is exactly the proposed product. It includesalpha_0 and ends atalpha_(p−1), with the i-th factor omitted. This corrects the printed index endpoints and leaves the example statement unchanged.
~~~~

**Attribution**  
OpenAI GPT-6 Astra (ChatGPT Pro mode)

[Source](../../SOURCES.md#src-d77c273a32c361) · row 17 · [Original passage or record](https://stacks.math.columbia.edu/tag/03GF)

## TAG-e4c7d9427f4

**Reported** · tagged passage

051C · algebra.tex · 23688 · algebra-lemma-what-does-it-mean

*Version*  
2026-11-29

**Reading or claim**

~~~~text
N \otimes_{R/} M/IM
~~~~

**Correction or proposal**

~~~~text
N \otimes_{R/I} M/IM
~~~~

**Evidence**

~~~~text
The displayed exact sequence is over R/I throughout; the last tensor subscript has dropped I. This is a typographical error, not a failure of the flatness lemma.
~~~~

**Attribution**  
OpenAI GPT-6 Astra (ChatGPT Pro mode)

[Source](../../SOURCES.md#src-14dbc76345807f) · row 4 · [Original passage or record](https://stacks.math.columbia.edu/tag/051C)

## TAG-2d8f5126b05

**Reported** · tagged passage

05A9 · algebra.tex · 22491-22492 · algebra-theorem-ffdescent-projectivity

*Version*  
2026-11-30

**Reading or claim**

~~~~text
\Im(P \otimes_R S \to M \otimes_R S)
~~~~

**Correction or proposal**

~~~~text
\Im(P \otimes_R S \to (M/M_{\alpha}) \otimes_R S)
~~~~

**Evidence**

~~~~text
P is defined as a submodule of M/M_alpha. Flatness makes its natural tensor map into (M/M_alpha) tensor S injective; no natural map P to M has been specified. A chosen splitting would not be the displayed natural inclusion. Local typing correction only; the theorem remains valid.
~~~~

**Attribution**  
OpenAI GPT-6 Astra (ChatGPT Pro mode)

[Source](../../SOURCES.md#src-14dbc76345807f) · row 31 · [Original passage or record](https://stacks.math.columbia.edu/tag/05A9)

## TAG-b9856715f39

**Reported** · tagged passage

09CK · algebra.tex · 34711–34719 · algebra-lemma-module-principal-parts (following explanatory paragraph)

*Version*  
2026-11-29

**Reading or claim**

~~~~text
D = D_{univ} \circ alpha
~~~~

**Correction or proposal**

~~~~text
D = alpha \circ D_{univ}
~~~~

**Evidence**

~~~~text
The given maps are D_univ:M→P^k(M) and alpha:P^k(M)→N. Their displayed order is ill-typed. The corrected order is the represented universal property; the lemma and its generator proof are unchanged.
~~~~

**Attribution**  
OpenAI GPT-6 Astra (ChatGPT Pro mode)

[Source](../../SOURCES.md#src-14dbc76345807f) · row 16 · [Original passage or record](https://stacks.math.columbia.edu/tag/09CK)

## TAG-beb7c6cd658

**Reported** · tagged passage

0FJ8 · algebra.tex · 13073;13087 · algebra-example-K0-PID

*Version*  
2026-11-29

**Reading or claim**

~~~~text
M is isomorphic to Mprime direct-sum Mprime; [R/(d_i)]=[(d_i)]-[R]
~~~~

**Correction or proposal**

~~~~text
M is isomorphic to Mprime direct-sum Mdoubleprime; [R/(d_i)]=[R]-[(d_i)]
~~~~

**Evidence**

~~~~text
For the printed sequence 0->Mprime->M->Mdoubleprime->0, a splitting s gives the exact isomorphism (mprime,mdoubleprime)->i(mprime)+s(mdoubleprime). With Mprime=0 and Mdoubleprime=R nonzero, the repeated Mprime would give R=0. For 0->(d_i)->R->R/(d_i)->0 the defining Grothendieck relation is [R]=[(d_i)]+[R/(d_i)], so rearranging gives the proposed sign. Its value remains zero because the two subtracted classes agree in this displayed nonzero principal-ideal case. These are local textual corrections, not a new proof audit.
~~~~

**Attribution**  
OpenAI GPT-6 Astra (ChatGPT Pro mode)

[Source](../../SOURCES.md#src-d77c273a32c361) · row 31 · [Original passage or record](https://stacks.math.columbia.edu/tag/0FJ8)

## TAG-cb2677fe02c

**Reported** · tagged passage

0H90 · algebra.tex · 34938-34939 · algebra-lemma-principal-parts-diagonal

*Version*  
Stratifications comparison

**Reading or claim**

~~~~text
the universal differential operators of order $k$ / to the map given by
~~~~

**Correction or proposal**

~~~~text
the universal differential operator of order $k$ / corresponds to the map given by
~~~~

**Evidence**

~~~~text
One universal operator is identified by the displayed isomorphism; the printed sentence is missing its verb. The mathematical identification is valid.
~~~~

[Source](../../SOURCES.md#src-2d2d9b1b9b11f7) · row 6 · [Original passage or record](https://stacks.math.columbia.edu/tag/0H90)

## TAG-47072395458

**Reported** · tagged passage

0H93 · algebra.tex · 41294 · algebra-lemma-formally-etale-omega

*Version*  
2026-11-29

**Reading or claim**

~~~~text
S' \otimes_{R'} S'
~~~~

**Correction or proposal**

~~~~text
S' \otimes_R S'
~~~~

**Evidence**

~~~~text
No ring R-prime is introduced. Both displayed diagonal-algebra formula and full proof use R. This isolated undefined-subscript correction leaves the intended theorem unchanged.
~~~~

**Attribution**  
OpenAI GPT-6 Astra (ChatGPT Pro mode)

[Source](../../SOURCES.md#src-14dbc76345807f) · row 12 · [Original passage or record](https://stacks.math.columbia.edu/tag/0H93)

## TAG-f4278069b8b

**Reported** · tagged passage

0H94 · algebra.tex · 41323 · algebra-lemma-formally-etale-principal-parts

*Version*  
2026-11-29

**Reading or claim**

~~~~text
M' = S' \otimes_R M
~~~~

**Correction or proposal**

~~~~text
M' = S' \otimes_S M
~~~~

**Evidence**

~~~~text
The printed statement is false at order0 for R=k, S=S-prime=k[x], identity formally-etale map and M=S. The left side is S, whereas the right side is S tensor_k S, an infinite-rank free S-module. Extension of an S-module must use tensor over S; the fourth proof equality requires it.
~~~~

**Attribution**  
OpenAI GPT-6 Astra (ChatGPT Pro mode)

[Source](../../SOURCES.md#src-14dbc76345807f) · row 13 · [Original passage or record](https://stacks.math.columbia.edu/tag/0H94)

## TAG-e1ef87dd14c

**Reported** · tagged passage

0H94 · algebra.tex · 41349 · algebra-lemma-formally-etale-principal-parts

*Version*  
2026-11-29

**Reading or claim**

~~~~text
P^k_{S'/R'}(M')
~~~~

**Correction or proposal**

~~~~text
P^k_{S'/R}(M')
~~~~

**Evidence**

~~~~text
The common coefficient ring is R and no R-prime is defined. The statement and all preceding principal-parts constructions use R.
~~~~

**Attribution**  
OpenAI GPT-6 Astra (ChatGPT Pro mode)

[Source](../../SOURCES.md#src-14dbc76345807f) · row 14 · [Original passage or record](https://stacks.math.columbia.edu/tag/0H94)

## TAG-07c4fbb1002

**Reported** · tagged passage

0H94 · algebra.tex · 41356–41357 · algebra-lemma-formally-etale-principal-parts

*Version*  
2026-11-29

**Reading or claim**

~~~~text
D':M' -> S' tensor_R N; 1 tensor gamma:S' tensor_R P^k_{S/R}(M) -> S' tensor_R N
~~~~

**Correction or proposal**

~~~~text
D':M' -> S' tensor_S N; 1 tensor gamma:S' tensor_S P^k_{S/R}(M) -> S' tensor_S N
~~~~

**Evidence**

~~~~text
The final extension paragraph must extend the S-linear map gamma over S, consistently with the corrected M-prime and the statement. Tensor products over R inside the diagonal-algebra formula remain correct and are not replaced.
~~~~

**Attribution**  
OpenAI GPT-6 Astra (ChatGPT Pro mode)

[Source](../../SOURCES.md#src-14dbc76345807f) · row 15 · [Original passage or record](https://stacks.math.columbia.edu/tag/0H94)
