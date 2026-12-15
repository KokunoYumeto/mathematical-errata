# MATH 145 lecture notes, first iteration

University of Waterloo, course notes hosted by Jason P. Bell

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented

## OA7-C6-2021-03

**Documented** · scope and uniqueness step

§14 p. 36, Exercise 64 and the paragraph preceding it.

*Version*  
MATH 145 lecture notes, first iteration, undated online copy, indexed PDF text · undated online copy

**Reading or claim**

~~~~text
The exercise asks for uniqueness of a number’s base expansion. The preceding induction constructs a representation after identifying the top digit.
~~~~

**Correction or proposal**

~~~~text
Use the integer convention of the preceding paragraph. After fixing the leading digit, the residual integer is fixed. Its representation is unique by induction after removal of the forced leading zeros. Zero remainder forces every lower digit to vanish.
~~~~

**Evidence**

~~~~text
Uniqueness concerns positive integers without leading zeros. For arbitrary radix expansions, \(1.000\ldots\) and \(0.(b-1)(b-1)\ldots\) agree, as the next page points out. For a nonzero remainder the lower digits must be fixed as well.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2021-03

## OA7-C6-2021-02

**Documented** · wrong base in the degree test

§14 p. 36, induction on the leading place, lines 2212–2217 or 1077.

*Version*  
MATH 145 lecture notes, first iteration, undated online copy, indexed PDF text · undated online copy

**Reading or claim**

~~~~text
The residual integer \(n^\prime\) is put between \(n^t\) and \(n^{t+1}\) in order to invoke the induction hypothesis in base \(b\).
~~~~

**Correction or proposal**

~~~~text
Use \(b^t\le n^\prime<b^{t+1}\). The positive remainder is less than \(b^s\), so \(t<s\) as required.
~~~~

**Evidence**

~~~~text
For \(b=3\), \(n=17\) one has \(s=2\), leading digit one and remainder eight. The comparison with powers of seventeen gives \(t=0\), but eight cannot be represented by a single ternary digit.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2021-02

## OA7-C6-2021-04

**Documented** · implicit zero padding

§14 p. 37, case \\(B=b^m-1\\) before Theorem 14.1.

*Version*  
MATH 145 lecture notes, first iteration, undated online copy, indexed PDF text · undated online copy

**Reading or claim**

~~~~text
The numerator \(A<b^m\) is displayed as a block of exactly \(m\) digits although the preceding integer convention forbids a leading zero.
~~~~

**Correction or proposal**

~~~~text
Allow exactly \(m\) places by padding on the left, using the all-zero block for zero. The geometric sum then gives \(A/(b^m-1)\).
~~~~

**Evidence**

~~~~text
For \(b=3\), \(m=2\) and \(A=1\), repeating the one-digit expansion gives \(1/2\), whereas repeating the two-digit block \(01\) gives \(1/8\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2021-04
