# Stacks Project · cotangent

The Stacks Project Authors

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 reported

## TAG-9d43546cfb0

**Reported** · tagged passage

08SP · cotangent.tex · 2991 · cotangent-lemma-find-obstruction

*Version*  
2026-11-29

**Reading or claim**

~~~~text
\NL_{A'/A} = \tau_{\geq -1} L_{A'/A}
~~~~

**Correction or proposal**

~~~~text
\NL_{A/A'} = \tau_{\geq -1} L_{A/A'}
~~~~

**Evidence**

~~~~text
The setup gives A' to A, and the preceding Ext identity uses L_{A/A'}. Both subscripts in this explanatory parenthesis were reversed. The surrounding proof and theorem are unaffected.
~~~~

**Attribution**  
OpenAI GPT-6 Astra (ChatGPT Pro mode)

[Source](../../SOURCES.md#src-14dbc76345807f) · row 3 · [Original passage or record](https://stacks.math.columbia.edu/tag/08SP)

## TAG-106092f45d1

**Reported** · tagged passage

08V5 · cotangent.tex · 3872-3873 · cotangent-lemma-find-obstruction-ringed-topoi

*Version*  
2026-11-29

**Reading or claim**

~~~~text
\Ext^1_\mathcal{O}(L_{\mathcal{O}/\mathcal{O}_\mathcal{B}}, \mathcal{G})
~~~~

**Correction or proposal**

~~~~text
\Ext^2_\mathcal{O}(L_{\mathcal{O}/\mathcal{O}_\mathcal{B}}, \mathcal{G})
~~~~

**Evidence**

~~~~text
Put A=Lf*L_(O_B/O_Bprime), B=L_(O/O_Bprime), C=L_(O/O_B). The exact transitivity triangle of08V1 is A to B to C to A[1]. Applying RHom_O(-,G) gives the segment Ext1(B,G) to Ext1(A,G) to Ext2(C,G). Thus the image of the already constructed xi-prime in Ext1(A,G) lies in Ext2(C,G), exactly the obstruction group printed in the statement at3816. Only the final degree in the proof sequence changes;the source remains unchanged. This correction arises directly in statement comparison and does not claim an independent audit of the full proof.
~~~~

**Attribution**  
OpenAI GPT-6 Astra (ChatGPT Pro mode)

[Source](../../SOURCES.md#src-d77c273a32c361) · row 38 · [Original passage or record](https://stacks.math.columbia.edu/tag/08V5)

## TAG-83502e54017

**Reported** · tagged passage

09DI · cotangent.tex · 3483 · cotangent-definition-atiyah-class-general

*Version*  
2026-11-29

**Reading or claim**

~~~~text
(here we use that $\mathcal{P}_\bullet \to \mathcal{A}$ is a resolution)
~~~~

**Correction or proposal**

~~~~text
(here we use that $\mathcal{P}_\bullet \to \mathcal{B}$ is a resolution)
~~~~

**Evidence**

~~~~text
The construction3458-3461 fixes A to B and explicitly defines P_bullet to B as the standard A-algebra resolution. The actual augmentation P_bullet to B gives Lpi_!:D(P_bullet) to D(B) at3480 and the distinguished triangle in D(B) at3487-3492. Its first term is L_(B/A) derived-tensor_B F and its last arrow is the defining Atiyah map F to that term[1]. Replacing the single target A by B makes the parenthesis refer to this exact augmentation. For a point site with A=Z,B=Z[x],H0 of the standard resolution is Z[x]; the evaluation x to0 does not turn it into a resolution of Z. No change to the principal-parts sequence or definition is needed.
~~~~

**Attribution**  
OpenAI GPT-6 Astra (ChatGPT Pro mode)

[Source](../../SOURCES.md#src-d77c273a32c361) · row 41 · [Original passage or record](https://stacks.math.columbia.edu/tag/09DI)
