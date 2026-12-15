# Fibrés vectoriels sur un polydisque ultramétrique

Laurent Gruson

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## RES-LG1

**Documented** · false as stated

Proposition 3, Lemma 2, p. 65, limiting formula.

*Version*  
Annales scientifiques de l’École Normale Supérieure (4) 1 (1968), 45–89

**Reading or claim**

~~~~text
For the integral algebra filtration by pole order, \(\dim_K A_r/r^n\) tends to the extension degree \(m\).
~~~~

**Correction or proposal**

~~~~text
The limit is \(m/n!\). Use the integral basis over the fraction field for a shifted lower bound and the trace calculation in the chapter for the upper bound. Bosch, Güntzer and Remmert, Non-Archimedean Analysis, Section 5.3.3, Lemma 4, pp. 216--218, already give the factorial. The stability comparison cancels this common factor.
~~~~

**Evidence**

~~~~text
For \(A=K[X_1,\ldots,X_n]\), \(m=1\), the dimension is \(\binom{\lfloor r\rfloor+n}{n}\). In two variables the limit is \(1/2\).
~~~~

**Scope**  
Used in the resolution argument · PFF-IMMEDIATE

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · LG1

## RES-LG2

**Documented** · gap in a proof

Proposition 3, Lemma 2, p. 65, proof by the filtration of the extension field.

*Version*  
Annales scientifiques de l’École Normale Supérieure (4) 1 (1968), 45–89

**Reading or claim**

~~~~text
The argument uses the quotient \(L_r/L_0\) of the entire field filtration for the finite dimension estimate.
~~~~

**Correction or proposal**

~~~~text
Restrict the count to \(A_r\) for the integral algebra. The coefficients in a fixed basis have bounded denominators and bounded degree up to a fixed shift by the trace estimate. This gives LG1 and preserves the application to stability.
~~~~

**Evidence**

~~~~text
For \(L=K(X_1,X_2)\) every \(X_1(X_2/X_1)^j\), \(j\ge0\), has pole order one. A nonzero linear combination is \(X_1\) times a nonzero polynomial in the degree-zero transcendental ratio, hence still has order one. Thus \(L_1/L_0\) contains an infinite independent set.
~~~~

**Scope**  
Used in the resolution argument · PFF-IMMEDIATE

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · LG2
