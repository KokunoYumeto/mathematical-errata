# Non-Archimedean Analysis

Siegfried Bosch, Ulrich G\\"untzer and Reinhold Remmert

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## RES-BGR2

**Documented** · misprint

Corollary~10, p.~200, first formula in the statement, PDF p.~206. Compare the first line of its proof.

*Version*  
Springer, 1984, Arizona scan

**Reading or claim**

~~~~text
The printed series \(f=\sum_{\nu\ge0}a_\nu X\in T_1\) defines a bi-affinoid automorphism of the unit disc precisely if \(|a_0|\le1,\ |a_1|=1,\ |a_\nu|<1\) for \(\nu>1\).
~~~~

**Correction or proposal**

~~~~text
Read \(f=\sum_{\nu\ge0}a_\nu X^\nu\), as in the reduction formula in the proof. Then the conditions say that the reduction is affine of degree one and the source proof applies. The reduction and division theorems stand.
~~~~

**Evidence**

~~~~text
Take \(a_0=-1,\ a_1=1\) with all later coefficients zero. The displayed tests hold but the series as printed gives \(-X+X=0\), a constant map.
~~~~

**Scope**  
Used in the resolution argument · lem:c2-residue-root-count

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · BGR2

## RES-BGR1

**Documented** · gap in a proof

\\S5.2.1, Theorem~2, p.~201, proof of existence of the division, definition of \\(\\varepsilon\\) and the reduction map \\(\\tau\_\\varepsilon\\).

*Version*  
Springer, 1984

**Reading or claim**

~~~~text
For \(\varepsilon=\max_{\nu>s}|g_\nu|\) the reduction of restricted series with integral coefficients modulo coefficients of norm at most \(\varepsilon\) gives a polynomial.
~~~~

**Correction or proposal**

~~~~text
Take \(\varepsilon=\max(1/2,\max_{\nu>s}|g_\nu|)\). This kills the tail and makes the reduction polynomial while preserving strict contraction. Theorems on division and preparation stand.
~~~~

**Evidence**

~~~~text
With one variable and \(g=X\) this gives \(\varepsilon=0\). For any \(\pi\) with \(0<|\pi|<1\), the restricted series \(\sum_{n\ge0}\pi^n X^n\) then remains an infinite series under coefficient reduction.
~~~~

**Scope**  
Used in the resolution argument · prop:exists-weierstrass-fact

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · BGR1
