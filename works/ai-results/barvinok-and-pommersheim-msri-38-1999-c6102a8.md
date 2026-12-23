# Barvinok and Pommersheim MSRI 38, 1999

Alexander Barvinok, James E. Pommersheim

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented

## AIR-f279-bpsign

**Documented** · formula error

Algorithm 5.2 (5.2.1) p. 112 and Definition 5.1 p. 111

*Version*  
Barvinok and Pommersheim MSRI 38, 1999

**Reading or claim**

~~~~text
The numerator powers are \(\eta_i^k\).
~~~~

**Correction or proposal**

~~~~text
Use \((-\eta_i)^k\) by constant-term substitution. The algorithm is polynomial.
~~~~

**Evidence**

~~~~text
On \([0,1]\) the fractions \(1/(1-X)+X/(1-X^{-1})\) give zero by the displayed rule.
~~~~

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f279:bpsign

## AIR-f279-bpceil

**Documented** · formula error

Theorem 4.4 (4.4.2) p. 109 and Lemma 4.1 p. 106

*Version*  
Barvinok and Pommersheim MSRI 38, 1999

**Reading or claim**

~~~~text
Exponents in the denominator basis are floors of linear forms.
~~~~

**Correction or proposal**

~~~~text
Use ceilings by the negative dual basis, fixing active sets. (4.4.1) stands.
~~~~

**Evidence**

~~~~text
For \([0,\beta]\), clearing \(1-X\) forces the pair \(b=c=-1\) at large integer \(\beta=N\). It contributes a spurious term at degree \(N+2\) when \(\beta=N+1/2\).
~~~~

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f279:bpceil

## AIR-f279-bpzero

**Documented** · formula error

Theorem 5.3 (5.3.1) p. 112

*Version*  
Barvinok and Pommersheim MSRI 38, 1999

**Reading or claim**

~~~~text
The sum starts at \(k=1\).
~~~~

**Correction or proposal**

~~~~text
Include \(k=0\) and use the sign correction from (5.2.1).
~~~~

**Evidence**

~~~~text
At parameter zero the interval \([0,0]\) has one point, while all positive powers vanish.
~~~~

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f279:bpzero
