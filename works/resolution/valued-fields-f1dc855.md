# Valued fields

Michael Temkin

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

7 documented

## RES-TVJ2

**Documented** · misprint

Corollary~1.7.9, p.~16.

*Version*  
Lecture notes, retrieved 12 December 2026

**Reading or claim**

~~~~text
The field with trivial valuation is denoted by \(K\) in an extension \(l/k\).
~~~~

**Correction or proposal**

~~~~text
Read \(k\). An element with nonzero valuation would give a unique smallest term in its minimal polynomial.
~~~~

**Evidence**

~~~~text
Only the base field \(k\) enters the polynomial test on a nonzero algebraic element.
~~~~

**Scope**  
Used in the resolution argument · lem:c5-thick

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · TVJ2

## RES-TVJ1

**Documented** · gap in a proof

Theorem~1.7.4, p.~15, last paragraph of proof.

*Version*  
Lecture notes, retrieved 12 December 2026

**Reading or claim**

~~~~text
After the first coefficient is made one the error is bounded by \(s\) without the scale of the first vector and the tail constant.
~~~~

**Correction or proposal**

~~~~text
The maximum of the normalized terms is at most \(\|v\|/r\), since otherwise the tail dominates and the sum has norm at least \(r\) times the maximum. The bound \(s\|v\|/r\) suffices. Use \(s\|v\|\) as the initial tolerance in the reverse step.
~~~~

**Evidence**

~~~~text
For the supremum norm over \(\mathbb C((t))\) take \(v=(t^{-3},1)\), \(w=(t^{-3},0)\), \(r=1\), \(s=|t|\). Then \(\|v-w\|=1<s\max(\|v\|,\|w\|)\), while the distance to the tail is one.
~~~~

**Scope**  
Used in the resolution argument · lem:c5-thick-place

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · TVJ1

## RES-TVJ7

**Documented** · misprint

\\S1.2.1 p.~1, \\S1.2.2 and proof of Theorem~1.2.3 p.~2, \\S1.2.12 p.~3.

*Version*  
Lecture notes, retrieved 12 December 2026

**Reading or claim**

~~~~text
The adjective non-archimedean carries an extra article. Multiplicative is misspelled. The theorem is referenced above, a single implication is plural, and the adjective for Gauss is uninflected.
~~~~

**Correction or proposal**

~~~~text
Read non-archimedean, power multiplicative, following theorem, implication and generalized Gauss valuation.
~~~~

**Evidence**

~~~~text
The dichotomy follows in 1.2.3. Only the implication from (2) to (3) is in that sentence.
~~~~

**Scope**  
Used in the resolution argument · lem:theta-image-gauss

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · TVJ7

## RES-TVJ4

**Documented** · missing hypothesis

\\S1.2.10, p.~3, construction of the \\(p\\)-adic norm.

*Version*  
Lecture notes, retrieved 12 December 2026

**Reading or claim**

~~~~text
A maximal dividing power is chosen for every integer.
~~~~

**Correction or proposal**

~~~~text
Choose the exponent only when \(n\ne0\), and set \(|0|=0\).
~~~~

**Evidence**

~~~~text
Every power divides zero.
~~~~

**Scope**  
Used in the resolution argument · lem:theta-image-gauss

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · TVJ4

## RES-TVJ3

**Documented** · misprint

\\S1.2.10, p.~3, first example after the archimedean norms.

*Version*  
Lecture notes, retrieved 12 December 2026

**Reading or claim**

~~~~text
The pullback of the trivial valuation of \(\mathbf F_p\) is called a valuation on \(\mathbf Z\).
~~~~

**Correction or proposal**

~~~~text
Read semivaluation.
~~~~

**Evidence**

~~~~text
The kernel is \(p\mathbf Z\), excluded for valuations by \S1.2.1.
~~~~

**Scope**  
Used in the resolution argument · lem:theta-image-gauss

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · TVJ3

## RES-TVJ5

**Documented** · false as stated

\\S1.2.10, p.~3, last two formulas.

*Version*  
Lecture notes, retrieved 12 December 2026

**Reading or claim**

~~~~text
For \(0<s<1\) the norms assigned to \(t^n f/g\) and \(\pi^l a/b\) use negative exponents.
~~~~

**Correction or proposal**

~~~~text
Read \(s^n\) and \(s^l\) on nonzero elements and assign norm zero to zero. Orders add on products and can only increase over the smaller order on sums.
~~~~

**Evidence**

~~~~text
The two norm-one elements \(1,t-1\) have sum of assigned norm \(s^{-1}>1\), contrary to the strong triangle inequality. Likewise for \(\pi\).
~~~~

**Scope**  
Used in the resolution argument · lem:theta-image-gauss

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · TVJ5

## RES-TVJ6

**Documented** · missing hypothesis

\\S1.2.12 and Exercise~1.2.13, p.~3.

*Version*  
Lecture notes, retrieved 12 December 2026

**Reading or claim**

~~~~text
The initial range \(r\ge0\) is followed by the valuation test and field continuation. The final naming sentence does specify \(r>0\).
~~~~

**Correction or proposal**

~~~~text
Use \(r>0\) throughout for valuations extending to \(k(t)\), or call the zero case a semivaluation without field extension.
~~~~

**Evidence**

~~~~text
Radius zero gives constant-term evaluation followed by the norm and kills \(t\).
~~~~

**Scope**  
Used in the resolution argument · lem:theta-image-gauss

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · TVJ6
