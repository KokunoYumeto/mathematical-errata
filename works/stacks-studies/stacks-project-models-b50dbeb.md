# Stacks Project · models

The Stacks Project Authors

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 reported

## TAG-f38b643dfc0

**Reported** · tagged passage

0CEH · models.tex · 6482-6488 · models-example-extension-necessary-genus-one, affine coordinate formula

*Version*  
2026-11-28

**Reading or claim**

~~~~text
p^{-1}(U_R) = \Spec\left(
(A \otimes_R R[[\pi]])[x]/(x^n - \pi f)
\right)
~~~~

**Correction or proposal**

~~~~text
p^{-1}(U_R) = \Spec\left(
(A \otimes_k R)[x]/(x^n - \pi f)
\right)
~~~~

**Evidence**

~~~~text
The example defines R=k[[pi]] and U=Spec(A) as an affine open of Z/k. Thus U_R=Spec(A tensor_k R), with coefficient maps a to a tensor1 and r to1 tensor r. Pull back the explicitly defined global algebra Sym(L_R)/(phi-pi) to this open and send its degree-one generator s to x. The relation is x^n=pi f, so this gives the displayed proposed A tensor_k R-algebra by the identity coefficient maps and s to x. No R-algebra structure on A was specified, and adjoining a second formal power-series ring does not describe this base-change chart. The correction is forced by the already printed global construction and does not alter its ramification assertion.
~~~~

**Attribution**  
OpenAI GPT-6 Astra (ChatGPT Pro mode)

[Source](../../SOURCES.md#src-d77c273a32c361) · row 3 · [Original passage or record](https://stacks.math.columbia.edu/tag/0CEH)
