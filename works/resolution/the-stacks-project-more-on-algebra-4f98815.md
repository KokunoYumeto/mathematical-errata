# The Stacks Project, More on Algebra

The Stacks Project Authors

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## RES-STG14

**Documented** · gap in a proof

Lemma~15.47.4(2), Tag~07P4, proof, final displayed direct sum in the purely inseparable case, \\S15.47 HTML lines 291--303.

*Version*  
Online \\S15.47, HTML copy read 12 December 2026

**Reading or claim**

~~~~text
When \(L=K(\theta)\), \(\theta^p=t\in K\setminus K^p\), the proof writes \(L^pK_\alpha=\bigoplus_{i=0}^{p-1}K_\alpha t^i\).
~~~~

**Correction or proposal**

~~~~text
Choose an index \(\beta\) with \(t\notin K_\beta\), which exists by the intersection assumption. Restrict to the cofinal family \(K_\alpha\subseteq K_\beta\). The direct sums now hold since \(t^p\in K^p\) and \(t\notin K_\alpha\). Uniqueness of the coordinates already over \(K_\beta\) puts every coefficient of a common element in \(\bigcap K_\alpha=K^p\). Both intersections are unchanged by cofinality. The finite extension assertion follows as claimed.
~~~~

**Evidence**

~~~~text
Let \(K=\mathbf F_p(s,t)\) for independent \(s,t\), with fields \(K^p(t)\) and \(K^p\). They are directed downwards, both contain \(K^p\), and their intersection is \(K^p\). For \(K_\alpha=K^p(t)\) all displayed summands equal that same field.
~~~~

**Scope**  
Used in the resolution argument · prop:c6-unfolded-obstruction

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · STG14

## RES-STG13

**Documented** · misprint

Lemma~15.47.5, Tag~07P5, statement and proof of finiteness and (2), \\S15.47 HTML lines 309--321.

*Version*  
Online \\S15.47, HTML copy read 12 December 2026

**Reading or claim**

~~~~text
The statement uses \(x_i\) for a coefficient \(p\)-basis and for power-series indeterminates. The proof changes the number of series variables from \(n\) to \(d\), then ends the polynomial list at \(y_d^p\) instead of \(y_m^p\).
~~~~

**Correction or proposal**

~~~~text
Write the coefficient basis as \(b_i\). The subfield \(k_J\) is \(k^p(b_i:i\notin J)\). Keep the series indices through \(n\) and the polynomial indices through \(m\). Grouping exponents modulo \(p\) and using a finite basis of \(k/k_J\) proves finiteness. The partial derivatives leave precisely the exponents divisible by \(p\), and the coefficient derivations force the remaining coefficients into \(k_J\). Thus the lemma stands.
~~~~

**Evidence**

~~~~text
The argument has independent input lengths \(n,m\) and no such \(d\). For \(n=1,m=2\), taking \(d=n\) omits \(y_2^p\), which is killed by both polynomial partials and belongs to every \(A_J\).
~~~~

**Scope**  
Used in the resolution argument · prop:c6-unfolded-obstruction

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · STG13
