# Introduction to Mathematical Reasoning

Chris Woodward

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

19 documented

## OA7-C6-2021-07

**Documented** · remainder and congruent representative

§16.2 p. 53, Example 16.17 after Theorem 16.16.

*Version*  
Introduction to Mathematical Reasoning, 2009, Rutgers University notes, indexed PDF text · 2009, Rutgers University notes

**Reading or claim**

~~~~text
The indexed example assigns 111 remainders 1 and 11 modulo 10.
~~~~

**Correction or proposal**

~~~~text
Use remainder one modulo ten and, if a second remainder is wanted, eleven modulo one hundred.
~~~~

**Evidence**

~~~~text
Eleven is congruent to 111 modulo ten but exceeds the maximum allowed remainder nine. This conflicts with the uniqueness and range in 16.16.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2021-07

## OA7-C6-2021-12

**Documented** · orientation of the leading digit

§16.2 p. 53, Theorem 16.19, displayed sequence order.

*Version*  
Introduction to Mathematical Reasoning, 2009, Rutgers University notes, indexed PDF text · 2009, Rutgers University notes

**Reading or claim**

~~~~text
For the sequence \(n_0,\ldots,n_k\) evaluated as \(\sum_{j=0}^k b^jn_j\), the first element is required to be nonzero.
~~~~

**Correction or proposal**

~~~~text
Require \(n_k\ne0\), or write the most significant digit first. With this order the theorem is valid.
~~~~

**Evidence**

~~~~text
The lists \((1)\) and \((1,0)\) both obey that condition and both have value one. No multiple of the base can satisfy it.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2021-12

## OA7-C6-2021-13

**Documented** · induction range and subscript

§16.2 p. 53, Theorem 16.19, induction and final identities.

*Version*  
Introduction to Mathematical Reasoning, 2009, Rutgers University notes, indexed PDF text · 2009, Rutgers University notes

**Reading or claim**

~~~~text
The proof invokes the positive-integer bijection to write every \(r<b^k\) with exactly \(k\) digits and calls the map \(\rho_k\). It starts from the number one.
~~~~

**Correction or proposal**

~~~~text
For \(k=0\) the empty block represents zero uniquely. Inductively represent every \(0\le r<b^k\) by its unique padded block of length \(k\), then prefix the quotient digit. Remove leading zeros for positive integers and use \(\rho_b\) for evaluation.
~~~~

**Evidence**

~~~~text
The remainder may be zero or need fewer digits, as for \(b^k\) and \(b^k+1\) with \(k\ge2\). The subscript of the displayed map denotes the base, not the number of places. For larger bases the one-digit case has more positive values than one.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2021-13

## OA7-C6-2021-08

**Documented** · inherited positivity

§16.2 p. 53, beginning of the proof of Theorem 16.16.

*Version*  
Introduction to Mathematical Reasoning, 2009, Rutgers University notes, indexed PDF text · 2009, Rutgers University notes

**Reading or claim**

~~~~text
The proof changes the positive modulus \(b\) to \(k\in\mathbb N\).
~~~~

**Correction or proposal**

~~~~text
Set \(k=b>0\) as in the theorem. The proof then establishes the stated uniqueness and existence.
~~~~

**Evidence**

~~~~text
The notes include zero in the natural numbers. For \(k=0\), even the base case cannot satisfy \(0\le r\le k-1\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2021-08

## OA7-C6-2021-11

**Documented** · worked binary conversion

§16.2 p. 53, conversion of 27 before Problem 16.18.

*Version*  
Introduction to Mathematical Reasoning, 2009, Rutgers University notes, indexed PDF text · 2009, Rutgers University notes

**Reading or claim**

~~~~text
The indexed computation mentions 24, gives 9 as the remainder upon removing 16 from 27, and ends with 11001.
~~~~

**Correction or proposal**

~~~~text
Start with the largest power of two at most 27. Since \(27=16+8+2+1\), the digits are \(11011\). The displayed digits and subsequent remainders would instead work for 25.
~~~~

**Evidence**

~~~~text
The asserted representation is \(16+8+1=25\). Subtracting sixteen from twenty-seven leaves eleven.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2021-11

## OA7-C6-2021-09

**Documented** · digit list and typesetting

§16.2 p. 53, paragraph following Theorem 16.16, indexed lines 7080–7093.

*Version*  
Introduction to Mathematical Reasoning, 2009, Rutgers University notes, indexed PDF text · 2009, Rutgers University notes

**Reading or claim**

~~~~text
The digit list stops at \(d_1\), although the sum starts at \(d_0\). The example of 321 includes “sequence if digits” and “qwe”.
~~~~

**Correction or proposal**

~~~~text
List \(d_k,\ldots,d_0\), and read “sequence of digits” and “we”.
~~~~

**Evidence**

~~~~text
The units digit is necessary to distinguish 320 and 321. The numerical example itself supplies it.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2021-09

## OA7-C6-2021-10

**Documented** · lower bound on the base

§16.2 p. 53, sentence on replacing ten and Theorem 16.19. Also §17.5 Definition 17.16 p. 56.

*Version*  
Introduction to Mathematical Reasoning, 2009, Rutgers University notes, indexed PDF text · 2009, Rutgers University notes

**Reading or claim**

~~~~text
A positive integer, or any natural number, is admitted as a positional base.
~~~~

**Correction or proposal**

~~~~text
Take an integer \(b\ge2\) for positional numerals and the long-division discussion. The modulus in the separate remainder theorem may still be one.
~~~~

**Evidence**

~~~~text
With \(b=1\) the only allowed ordinary digit is zero. No finite nonzero numeral exists. At zero negative powers are undefined.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2021-10

## OA7-C6-2021-14

**Documented** · electronic wording

§17.3 p. 56, Definition 17.10(2) and proof of Theorem 17.12(1).

*Version*  
Introduction to Mathematical Reasoning, 2009, Rutgers University notes, indexed PDF text · 2009, Rutgers University notes

**Reading or claim**

~~~~text
The index shows “a a constant”, “sesquences” and “forall”.
~~~~

**Correction or proposal**

~~~~text
Read “a constant”, “sequences” and “for all”. The proof is unaffected.
~~~~

**Evidence**

~~~~text
These occur respectively in the lower bound and the introductory line of the proof of boundedness under addition.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2021-14

## OA7-C6-2021-15

**Documented** · signed coordinates and lengths

§17.3 p. 56, solution of Problem 17.11.

*Version*  
Introduction to Mathematical Reasoning, 2009, Rutgers University notes, indexed PDF text · 2009, Rutgers University notes

**Reading or claim**

~~~~text
The justification treats \(\sin n,\cos n\) as side lengths for arbitrary natural \(n\).
~~~~

**Correction or proposal**

~~~~text
Use \(\sin^2 n+\cos^2 n=1\) directly, or use absolute values of both coordinates. The asserted bound holds.
~~~~

**Evidence**

~~~~text
At \(n=2\) radians the cosine is negative. A side length cannot be negative.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2021-15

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

## OA7-C6-2021-16

**Documented** · summation variable

§17.4 p. 56, defining series display.

*Version*  
Introduction to Mathematical Reasoning, 2009, Rutgers University notes, indexed PDF text · 2009, Rutgers University notes

**Reading or claim**

~~~~text
The indexed partial sum has \(f(n)\) as summand with summation variable \(i\).
~~~~

**Correction or proposal**

~~~~text
Use \(\lim_{n\to\infty}\sum_{i=1}^{n} f(i)\).
~~~~

**Evidence**

~~~~text
With \(f(i)=2^{-i}\), the sum from one tends to one. The literal expression \(n2^{-n}\) tends to zero.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2021-16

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

## OA7-C6-2021-21

**Documented** · direction of eventual repetition

§17.5 p. 56, Definition 17.16, periodicity condition.

*Version*  
Introduction to Mathematical Reasoning, 2009, Rutgers University notes, indexed PDF text · 2009, Rutgers University notes

**Reading or claim**

~~~~text
The series uses exponents \(i\le i_0\) but the eventual repetition condition runs through \(i\ge i_1\) with comparison to \(i+p\).
~~~~

**Correction or proposal**

~~~~text
Require \(n_{i-p}=n_i\) for all sufficiently negative \(i\) and some positive \(p\), or write \(d_j=n_{-j}\) and use \(d_{j+p}=d_j\) for all sufficiently large \(j\).
~~~~

**Evidence**

~~~~text
With zeros above the initial exponent this tests the eventually zero integer side of any expansion. A fractional tail with ones exactly at powers-of-two places passes such a test without being eventually periodic.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2021-21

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

## OA7-C6-2021-19

**Documented** · wording and quantifier scope

§17.5 p. 56, introduction before Definition 17.16.

*Version*  
Introduction to Mathematical Reasoning, 2009, Rutgers University notes, indexed PDF text · 2009, Rutgers University notes

**Reading or claim**

~~~~text
The electronic text reads “expressions such decimal expressions” and states that rational representations are not finite or unique.
~~~~

**Correction or proposal**

~~~~text
Read “decimal expressions such as” and say that a representation need not terminate and can fail to be unique.
~~~~

**Evidence**

~~~~text
The fraction \(1/2\) has a finite decimal representation, while \(1/3\) has a unique infinite decimal expansion. The intended failures concern general guarantees.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2021-19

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

## OA7-C6-2021-24

**Documented** · reduction to a proper fraction

§17.5 p. 57, paragraph before Theorem 17.21.

*Version*  
Introduction to Mathematical Reasoning, 2009, Rutgers University notes, indexed PDF text · 2009, Rutgers University notes

**Reading or claim**

~~~~text
The first quotient in \(na=bq_1+r_1\) is declared to be the first base-\(n\) fractional digit of \(a/b\).
~~~~

**Correction or proposal**

~~~~text
First separate the sign and integer part, leaving \(0\le a<b\) with \(b>0\). Each quotient is then a digit and the remainder recurrence applies as stated.
~~~~

**Evidence**

~~~~text
With \(n=3\) and \(a/b=4/3\), the quotient is four, which is not a ternary digit.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2021-24

## OA7-C6-2021-22

**Documented** · opposite sign on the tail

§17.5 p. 57, proposed solution of Problem 17.20, rows 2, 3, 5 and 6.

*Version*  
Introduction to Mathematical Reasoning, 2009, Rutgers University notes, indexed PDF text · 2009, Rutgers University notes

**Reading or claim**

~~~~text
In the electronic text the error for \(1/6\) subtracts \(1/10\) but adds \(\sum_{d=2}^n6\,10^{-d}\). Row 3 then negates the sum on only one side of an equality.
~~~~

**Correction or proposal**

~~~~text
Subtract the entire partial decimal. The exact error is \((2/3)10^{-n}\), and six times the error is \(4\,10^{-n}\). Hence the stated decimal does represent \(1/6\).
~~~~

**Evidence**

~~~~text
At \(n=2\) this gives \(1/6-1/10+6/100=19/150\), whereas the actual error is \(1/150\). The former even tends to \(2/15\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2021-22

## OA7-C6-2021-23

**Documented** · electronic formula ambiguity

§17.5 p. 57, proposed solution of Problem 17.20, rows 2, 4 and 6.

*Version*  
Introduction to Mathematical Reasoning, 2009, Rutgers University notes, indexed PDF text · 2009, Rutgers University notes

**Reading or claim**

~~~~text
The electronic version loses a comparison before \(1/m\) and the exponent in row 4 is indexed as \(-n-1\).
~~~~

**Correction or proposal**

~~~~text
Read \(|1/6-S_n|<1/m\) eventually for each \(m\ge1\), and \(6(1/6-S_n)=4\,10^{-n}\) for \(S_n\) the partial decimal. This is a reading of the transcription without attributing missing symbols to the printed page.
~~~~

**Evidence**

~~~~text
At \(n=2\), six times the exact error equals \(0.04\), whereas \(4\,10^{-3}=0.004\). The limit test needs a strict upper bound with positive \(m\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2021-23
