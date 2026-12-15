# Ribes, \\emph{Introduction to Profinite Groups}, Lecture~1 \\cite{ResidualRibes2012}

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## T3B-sf-ribes-dominating-kernel

**Documented** · Misprint (equality in place of the required kernel containment).

Lemma~1.3.3, p.~8

*Version*  
Luxembourg Winter School notes, 2012; author PDF SHA-256 \\nolinkurl{07966b7a585e0292ac2d4335189cb7e0b4475c5752aba25fcdca46da7ed1673d}

**Reading or claim**

~~~~text
For a dominating index \(i_0\succeq i_1,\ldots,i_t\), the proof prints equality between \(\ker\varphi_{i_0}\) and \(\bigcap_j\ker\varphi_{i_j}\).
~~~~

**Correction or proposal**

~~~~text
Use \[\ker\varphi_{i_0}\subseteq\bigcap_{j=1}^t\ker\varphi_{i_j}.\] This containment suffices to refine every prescribed finite intersection and prove the neighborhood-basis conclusion.
~~~~

**Evidence**

~~~~text
\begin{counterexample}[A dominating kernel can be strictly smaller]\label{ce:source-ribes-dominating-kernel} In the inverse system \(C_4\to C_2\), choose the one selected index at \(C_2\) and the dominating index at \(C_4\). On the inverse limit \(C_4\), the two kernels are \(\{0\}\) and \(\{0,2\}\), respectively. \end{counterexample} \sourcecredit{The equality being tested is in \citet[Lemma~1.3.3, p.~8]{ResidualRibes2012}; the finite control is the existing C4 source finding.}
~~~~

**Scope**  
What still holds: The current residual and compactness arguments retain characteristic residual kernels, finite-quotient extension closure, and common-refinement compatibility; none requires equality with a prescribed coarse kernel.

**Attribution**  
The disposition is a source-aware link, not a new independent proof; a separate effort setting is not recorded. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-b177ec7b6f52ee) · sf:ribes-dominating-kernel
