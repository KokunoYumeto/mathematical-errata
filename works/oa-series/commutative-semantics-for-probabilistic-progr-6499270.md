# Commutative semantics for probabilistic programming

Sam Staton

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

6 documented · 1 editorial

## OA7-C6-2046-01

**Documented** · internal reference

Proof of Proposition 5 p. 16, annotations on the first, fourth and sixth equalities.

*Version*  
Oxford ESOP 2017 paper, author PDF in part 13 · 2017, ESOP, LNCS 10201, 855–879, author copy · ESOP 2017, LNCS 10201, 855–879 · 10.1007/978-3-662-54434-1\_32

**Reading or claim**

~~~~text
The identity for integrating against a sum of measures is attributed to Proposition 2.
~~~~

**Correction or proposal**

~~~~text
Use Proposition 1 on kernels from a singleton. In the fourth transition first interchange the two nonnegative sums, then integrate against the sum of the second measures. Equation (8) separately concerns sums of functions.
~~~~

**Evidence**

~~~~text
The displayed integral identity for summed kernels straddles pp. 7–8 under Proposition 1. Item 2 is the definition of finite and s-finite kernels.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2046-01

## OA7-C6-2046-02

**Documented** · scope specified by notation, no error

Proposition 1 p. 8, opening proof display.

*Version*  
Oxford ESOP 2017 paper, author PDF in part 13 · 2017, ESOP, LNCS 10201, 855–879, author copy · ESOP 2017, LNCS 10201, 855–879 · 10.1007/978-3-662-54434-1\_32

**Reading or claim**

~~~~text
The symbol for disjoint union in the additivity check already specifies the pairwise disjointness of the sets.
~~~~

**Correction or proposal**

~~~~text
Take a disjoint sequence when testing countable additivity. For a general sequence the same argument gives subadditivity after replacing the first equality by an inequality.
~~~~

**Evidence**

~~~~text
Let one kernel be a point mass and all others zero. If two sets are the whole target and all others empty, the union has mass one but the series of masses equals two.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2046-02

## OA7-C6-2045-10

**Documented** · missing summand index

§3.2, Lemma 3, PDF p. 11. Equality preceding the two inequalities for the bound.

*Version*  
Commutative semantics for probabilistic programming (2017), supplied PDF · 2017, ESOP, LNCS 10201, 855–879, author copy · ESOP 2017, LNCS 10201, 855–879 · 10.1007/978-3-662-54434-1\_32

**Reading or claim**

~~~~text
The first integrand in the bound is \(k(x,y,Z)\), the full sum, although the left side is \((k_i\star l_j)(x,Z)\).
~~~~

**Correction or proposal**

~~~~text
Use \(k_i(x,y,Z)\). Then the bound is \((k_i\star l_j)(x,Z)\le r\,l_j(x,Y)<rs\), including the zero case in the separate comparison finding.
~~~~

**Evidence**

~~~~text
Take singleton spaces, \(l_j\) of mass one, \(k_1\) zero, \(k_2\) of mass two and all other summands zero. With \(i=1\), the left side is zero whereas integrating the full \(k\) gives two.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2045-10

## OA7-C6-2045-03

**Documented** · zero outer measure case

§3.2, Lemma 3, bound for the composed finite kernels, PDF p. 11.

*Version*  
Commutative semantics for probabilistic programming, 2017, supplied author copy · 2017, ESOP, LNCS 10201, 855–879, author copy · ESOP 2017, LNCS 10201, 855–879 · 10.1007/978-3-662-54434-1\_32

**Reading or claim**

~~~~text
The first comparison of the integral of \(k(x,y,Z)\), intended as \(k_i(x,y,Z)\), with the integral of its bound \(r\) is strict.
~~~~

**Correction or proposal**

~~~~text
Use \((k_i\star l_j)(x,Z)\leq r l_j(x,Y)<rs\). The second inequality remains strict since \(r>0\) and \(l_j(x,Y)<s\).
~~~~

**Evidence**

~~~~text
Take the zero kernel \(l_j\). Both integrals then vanish, including on one-point spaces, so the first strict inequality fails.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2045-03

## OA7-C6-2045-02

**Documented** · standing convention from the integration paragraph needed

§3.2, Lemma 3, first integral identity after the definition, PDF p. 11.

*Version*  
Commutative semantics for probabilistic programming, 2017, supplied author copy · 2017, ESOP, LNCS 10201, 855–879, author copy · ESOP 2017, LNCS 10201, 855–879 · 10.1007/978-3-662-54434-1\_32

**Reading or claim**

~~~~text
The equality involving the test function \(f\) has no explicit quantifier or class of test functions in the lemma.
~~~~

**Correction or proposal**

~~~~text
Use nonnegative extended measurable \(f\) on the output space as in §2.1. This is also the class proved by increasing simple approximation on PDF p. 12.
~~~~

**Evidence**

~~~~text
On counting measure on the integers, a test function with alternating signs and absolute value one has two infinite parts. Counting measure is an allowed sum of point masses.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2045-02

## OA7-C6-2046-06

**Documented** · article typo

§5.2 p. 18, last sentence before §5.3.

*Version*  
Oxford ESOP 2017 author PDF in part 13 · 2017, ESOP, LNCS 10201, 855–879, author copy · ESOP 2017, LNCS 10201, 855–879 · 10.1007/978-3-662-54434-1\_32

**Reading or claim**

~~~~text
The conclusion contains the phrase ‘such as language extension’.
~~~~

**Correction or proposal**

~~~~text
Read ‘such a language extension’. The two different integral values in the example are unchanged.
~~~~

**Evidence**

~~~~text
The sentence refers to a single proposed extension of the term language, with a counting measure constructor.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2046-06

## OA7-C6-2046-03

**Editorial** · delimiter

§5.2 p. 18, first sentence.

*Version*  
Oxford ESOP 2017 paper, author PDF in part 13 · 2017, ESOP, LNCS 10201, 855–879, author copy · ESOP 2017, LNCS 10201, 855–879 · 10.1007/978-3-662-54434-1\_32

**Reading or claim**

~~~~text
The reference to Chapter 4 Exercise 12 opens a parenthesis without a matching close.
~~~~

**Correction or proposal**

~~~~text
Close the parenthesis after the chapter and exercise locator.
~~~~

**Evidence**

~~~~text
The square bracket closes only the citation and the sentence continues with the application.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2046-03
