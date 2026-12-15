# Introduction to Mathematical Reasoning

Chris Woodward

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

4 documented

## OA7-C6-2021-18

**Documented** · convention for a function limit

§17.4 p. 56, Definition 17.14.

*Version*  
Introduction to Mathematical Reasoning, 2009, Rutgers University notes, indexed PDF text · 2009, Rutgers University notes

**Reading or claim**

~~~~text
The condition for a function limit at \(a\) tests all \(|x-a|<\delta\), including \(x=a\).
~~~~

**Correction or proposal**

~~~~text
Use \(0<|x-a|<\delta\) for the punctured limit. The stated convention instead tests continuity with the specified value at the point. No such convention is needed for sequence limits.
~~~~

**Evidence**

~~~~text
The function equal to one at zero and zero elsewhere has punctured limit zero there. The displayed definition disallows it because testing the central point would force the value to be one.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2021-18

## OA7-C6-2021-17

**Documented** · geometric sum and initial index

§17.4 p. 56, proof of Theorem 17.13.

*Version*  
Introduction to Mathematical Reasoning, 2009, Rutgers University notes, indexed PDF text · 2009, Rutgers University notes

**Reading or claim**

~~~~text
The displayed argument uses \(\sum_{i=1}^{n}f(n)\) before inserting \((1-x^{n+1})/(1-x)\).
~~~~

**Correction or proposal**

~~~~text
Begin with \(\sum_{i=0}^{n} x^i\), then apply the finite geometric identity and take the limit. The theorem stands.
~~~~

**Evidence**

~~~~text
Even replacing \(f(n)\) by \(x^i\) leaves a missing term one. At \(x=1/2\) the infinite sum from one is one and the asserted sum from zero is two.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2021-17

## OA7-C6-2021-20

**Documented** · digit convention

§17.5 p. 56, Definition 17.16, representation by digits.

*Version*  
Introduction to Mathematical Reasoning, 2009, Rutgers University notes, indexed PDF text · 2009, Rutgers University notes

**Reading or claim**

~~~~text
The displayed series gives no explicit digit bounds or sign convention for a rational \(q\).
~~~~

**Correction or proposal**

~~~~text
Carry a sign separately and use the ordinary digits \(0,\ldots,b-1\) of §16.2 for the absolute value. In this entry all numbers are positive and the constructed digits are either zero or one.
~~~~

**Evidence**

~~~~text
Unrestricted integer coefficients can destroy uniqueness even for zero. For \(a_0=0\) and \(a_j\) the powers-of-two indicator for \(j\ge1\), put \(n_{-j}=a_j-ba_{j-1}\). The first \(m\) places sum to \(a_mb^{-m}\), tending to zero, yet the digit pattern has unbounded zero runs and infinitely many nonzeros.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2021-20

## OA7-C6-2021-25

**Documented** · positive denominator convention

§17.5 p. 57, Theorem 17.21.

*Version*  
Introduction to Mathematical Reasoning, 2009, Rutgers University notes, indexed PDF text · 2009, Rutgers University notes

**Reading or claim**

~~~~text
The period of a rational \(p/q\) is bounded by \(q\).
~~~~

**Correction or proposal**

~~~~text
Take \(q>0\) as in the remainder theorem, or use \(|q|\). There are then at most \(|q|\) possible remainders, including zero for a terminating expansion.
~~~~

**Evidence**

~~~~text
The number \(1/3=(-1)/(-3)\) has decimal period one. No positive period can be at most \(-3\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2021-25
