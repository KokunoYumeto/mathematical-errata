# van Emde Boas (1969), A combinatorial problem on finite Abelian groups II

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented

## T1-C6-SF-VEB-SUBSET-TARGET

**Documented** · Local typographical index or target error

Lemma2.6, p22, equation defining the signed subset count

*Version*  
Same CWI primary scan and SHA256 as the preceding report finding

**Reading or claim**

~~~~text
The equation in the definition of \(N(S,g)\) is printed \(e_1g_1+\cdots+e_mg_m=1\).
~~~~

**Correction or proposal**

~~~~text
Replace the right side by \(g\).
~~~~

**Evidence**

~~~~text
The coefficient of \(A^g\) in \(\prod_j(1-A^{g_j})\) counts signed subsets whose sum is \(g\). The printed right side does not depend on \(g\), and a distinguished additive \(1\) is not part of the arbitrary group data.
~~~~

**Scope**  
What still holds: Lemma2.6, the zero coefficient argument, Theorem2.1 and Proposition2.7 remain valid.

**Attribution**  
One-reader localized check; no whole-paper audit claimed. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d1a3eb302a2295) · C6-SF-VEB-SUBSET-TARGET

## T1-C6-SF-VEB-AUGMENTATION-INDEX

**Documented** · Local typographical index or target error

Proof of Lemma2.4, p21, final ideal

*Version*  
Same CWI primary scan and SHA256 as the preceding report finding

**Reading or claim**

~~~~text
In the ring \(\mathbb F_p[X_1,\ldots,X_k]\), the concluding ideal is printed \((1-X_1,\ldots,1-X_n)\).
~~~~

**Correction or proposal**

~~~~text
The ideal is \((1-X_1,\ldots,1-X_k)\), the kernel of evaluation at \((1,\ldots,1)\).
~~~~

**Evidence**

~~~~text
The ambient ring and displayed decomposition have exactly \(k\) generators; \(n\) is not their indexing bound.
~~~~

**Scope**  
What still holds: Lemma2.4 and the ensuing group-algebra proof remain valid.

**Attribution**  
One-reader localized check; no whole-paper audit claimed. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d1a3eb302a2295) · C6-SF-VEB-AUGMENTATION-INDEX

## T1-C6-SF-VEB-INDICATOR-INDEX

**Documented** · Local typographical index or target error

Proof of Theorem2.2, p19, definition of the zero indicator

*Version*  
CWI report ZW1969-007; https://ir.cwi.nl/pub/7240/7240D.pdf; SHA256 c2710d7632716bc617c2e1d4fff359129d08c3a1819b281f97a564dcf2abf330

**Reading or claim**

~~~~text
The indicator is printed \(G=\prod_{i=1}^{n}(1-f_i^{p^k-1})\), although the preceding theorem has \(m\) equations in \(n\) variables.
~~~~

**Correction or proposal**

~~~~text
Use \(G=\prod_{i=1}^{m}(1-f_i^{p^k-1})\).
~~~~

**Evidence**

~~~~text
The sum of equation degrees in the next line runs through \(d_m\). If \(m\ne n\), the printed product omits equations or refers to undefined equations.
~~~~

**Scope**  
What still holds: The Chevalley argument, Theorem2.2 and the elementary-abelian deduction remain valid.

**Attribution**  
One-reader localized check; no whole-paper audit claimed. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d1a3eb302a2295) · C6-SF-VEB-INDICATOR-INDEX
