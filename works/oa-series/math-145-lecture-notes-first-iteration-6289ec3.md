# MATH 145 lecture notes, first iteration

University of Waterloo, course notes hosted by Jason P. Bell

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

6 documented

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

## OA7-C6-2021-01

**Documented** · duplicated fragment in electronic text

§14 p. 36, induction at \\(s=k\\), 4714-line rendering lines 2200–2202 and 2455-line rendering line 1073.

*Version*  
MATH 145 lecture notes, first iteration, undated online copy, indexed PDF text · undated online copy

**Reading or claim**

~~~~text
The sentence introducing the leading digit contains “there is a unique It then follows”.
~~~~

**Correction or proposal**

~~~~text
Keep only the clause introducing the unique leading digit.
~~~~

**Evidence**

~~~~text
Two consecutive introductions lead to the same digit, and the first is unfinished.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2021-01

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

## OA7-C6-2021-05

**Documented** · divisor differs between digital versions

§14 p. 37, general denominator step. Plain URL, 4714-line rendering at 2254–2261, compared with the 2455-line mathematical rendering indexed at page 37, line 1107.

*Version*  
MATH 145 lecture notes, first iteration, undated online copy, indexed PDF text · undated online copy

**Reading or claim**

~~~~text
After equality of two remainders modulo \(B\), one extraction says that \(b^j-b^i\) is a multiple of \(A\). The other gives \(B\).
~~~~

**Correction or proposal**

~~~~text
The divisor is \(B\), as required by the next equation \(b^j-b^i=BC\). The shorter rendering has this reading. No conclusion about printed typography is drawn.
~~~~

**Evidence**

~~~~text
Take \(b=2,\ A=5,\ B=7,\ i=0,\ j=3\). The powers agree modulo seven. Their difference is seven, which is not divisible by five.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2021-05

## OA7-C6-2021-06

**Documented** · electronic radix mark

§14 p. 37, shift by \\(i\\) digits. Compare plain URL line 2279 with mathematical rendering line 1117.

*Version*  
MATH 145 lecture notes, first iteration, undated online copy, indexed PDF text · undated online copy

**Reading or claim**

~~~~text
The shorter rendering omits the radix point in the shifted block, whereas the longer rendering places it before the initial zeros.
~~~~

**Correction or proposal**

~~~~text
Put the radix point before the initial zeros. Both versions describe the correct shift in words.
~~~~

**Evidence**

~~~~text
The block represents \(b^{-i}r/(b^{j-i}-1)\), which is between zero and one. A string of integral digits without a radix point does not express that shift.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2021-06
