# Perfectoid spaces

Peter Scholze

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## RES-WIN3

**Documented** · gap in a proof

Lemma~3.4(i), proof, p.~16, induction display.

*Version*  
arXiv:1111.4914v1, 21 November 2011

**Reading or claim**

~~~~text
The indicated induction on \(i=0,\ldots,n\) writes the difference using \(p^{i-1}\) and concludes that it is well defined modulo \(\varpi^{i+1}\).
~~~~

**Correction or proposal**

~~~~text
Start with \(x_n^\prime-x_n\in(\varpi)\), then apply the display for \(i\ge1\). If the previous difference belongs to \((\varpi^i)\), the mixed binomial terms acquire a factor \(p\), hence belong to \((\varpi^{i+1})\). The last power has order at least \(ip\ge i+1\). This proves the required vanishing.
~~~~

**Evidence**

~~~~text
At zero the displayed right side would require a negative power of \(p\) as an exponent. The independence of lifts needs the difference to vanish in the quotient.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-arith-tests

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · WIN3

## RES-WIN2

**Documented** · gap in a proof

Proposition~3.8, pp.~17--18, normalization and iteration.

*Version*  
arXiv:1111.4914v1, 21 November 2011

**Reading or claim**

~~~~text
For monic irreducible \(P\) of positive degree the argument normalizes the constant coefficient to absolute value one and later divides by a power of \(c\) with \(|c|^d=|P(y^\sharp)|\).
~~~~

**Correction or proposal**

~~~~text
Dismiss degree one at the outset. In larger degree no translate by an element of the base field has zero constant. Normalize by scaling \(X\) using divisibility of the value group. Each rescaling after translation has ratio at most \(|\varpi|^{1/d}<1\). The resulting nested closed balls give a root by completeness.
~~~~

**Evidence**

~~~~text
The polynomial \(P=X\) is irreducible with zero constant. Even after initial normalization a linear polynomial can already vanish at \(y^\sharp\), for instance \(P=X-1\) with \(y=1\).
~~~~

**Scope**  
Used in the resolution argument · lem:c3-arith-tests

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · WIN2
