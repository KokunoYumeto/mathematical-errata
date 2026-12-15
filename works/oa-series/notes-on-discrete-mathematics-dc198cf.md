# Notes on Discrete Mathematics

James Aspnes

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

7 documented

## OA7-C6-2000-07

**Documented** · implicit arbitrary-chain scope

p. 146, note 5, chain notation in the application of the maximal principle.

*Version*  
Notes on Discrete Mathematics, 1 November 2025, indexed text · 1 November 2025

**Reading or claim**

~~~~text
The chain in the inclusion order is displayed as \(R_1\subseteq R_2\subseteq\cdots\).
~~~~

**Correction or proposal**

~~~~text
Take an arbitrary nonempty chain. For any two of its pairs one chain member contains both, so transitivity and antisymmetry hold in the union. Reflexivity and extension of the original order are immediate. The empty chain has the original order as an upper bound.
~~~~

**Evidence**

~~~~text
The maximal principle tests all chains. For example, order extensions of equality on an uncountable ordinal can successively order every initial segment while leaving other points isolated. The resulting chain can be uncountable.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2000-07

## OA7-C6-2000-08

**Documented** · missing transitive pairs in local extension rule

p. 146, note 5, display defining the extension \\(T\\) after choosing two incomparable elements.

*Version*  
Notes on Discrete Mathematics, 1 November 2025, indexed text · 1 November 2025

**Reading or claim**

~~~~text
The proposed extension adds \((x,y)\), the pairs \((x,z)\) with \(y\le z\), and the pairs \((w,y)\) with \(w\le x\). This construction is called transitive.
~~~~

**Correction or proposal**

~~~~text
Adjoin all \((u,v)\) with \(u\le x\) and \(y\le v\). The new pairs absorb composition with old pairs on either side by transitivity. Two new pairs cannot compose, and no new pair can be reversed by an old pair, since either situation would imply \(y\le x\). This proves the required proper partial-order extension.
~~~~

**Evidence**

~~~~text
Test this local rule before applying it in the maximality contradiction. Take the disjoint two-point chains \(w<x\) and \(y<z\). The rule adds \(w\le y\) but omits \(w\le z\) although \(y\le z\). This tests the rule, without assuming a non-total maximal extension exists.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2000-08

## OA7-C6-2000-04

**Documented** · zero divisor-target case

§9.5, p. 139, example of divisibility, with the convention in the opening paragraph of Chapter 8 on p. 114.

*Version*  
Notes on Discrete Mathematics, 1 November 2025, indexed text · 1 November 2025

**Reading or claim**

~~~~text
The proof of antisymmetry uses \(a\mid b\) implying \(a\le b\) for natural numbers.
~~~~

**Correction or proposal**

~~~~text
Use the estimate for positive \(b\). When \(b=0\), the reverse divisibility \(0\mid a\) implies \(a=0\). The partial-order assertion stands.
~~~~

**Evidence**

~~~~text
The stated convention includes zero. The relation \(1\mid0\) holds by taking multiplier zero, whereas \(1\le0\) fails.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2000-04

## OA7-C6-2000-06

**Documented** · verb form in indexed text

§9.5.2, p. 140, explanation of the path between divisors.

*Version*  
Notes on Discrete Mathematics, 1 November 2025, indexed text · 1 November 2025

**Reading or claim**

~~~~text
The indexed text has “the only paths between them requiring”.
~~~~

**Correction or proposal**

~~~~text
Read “the only paths between them require”. The incomparability example stands. No assertion about a printed glyph is made.
~~~~

**Evidence**

~~~~text
The reason clause refers to the two vertices \(3\) and \(4\) in the divisor diagram and needs a finite verb.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2000-06

## OA7-C6-2000-10

**Documented** · direction in indexed induction step

§9.5.6, p. 147, paragraph about induction following the chain criterion.

*Version*  
Notes on Discrete Mathematics, 1 November 2025, indexed text · 1 November 2025

**Reading or claim**

~~~~text
The indexed text assumes \(P(x^\prime)\) for all \(x<x^\prime\) to deduce \(P(x)\).
~~~~

**Correction or proposal**

~~~~text
Assume \(P(x^\prime)\) for every \(x^\prime<x\) in the ordered set. A least counterexample then contradicts the step. Both indexed Yale versions inspected show the same direction. This concerns the retrieved text.
~~~~

**Evidence**

~~~~text
On the naturals starting at zero let \(P(x)\) mean \(x=0\). The base is true. For every \(x\), the larger value \(x+1\) makes the displayed antecedent false, so all those implications hold while the conclusion fails.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2000-10

## OA7-C6-2000-09

**Documented** · nonemptiness inherited from definition

§9.5.6, pp. 146–147, converse direction in the first two proof paragraphs on p. 147.

*Version*  
Notes on Discrete Mathematics, 1 November 2025, indexed text · 1 November 2025

**Reading or claim**

~~~~text
The converse begins by taking a set \(S\) without a least element and choosing \(x_1\in S\).
~~~~

**Correction or proposal**

~~~~text
Take a nonempty subset witnessing failure of the least-element condition. The proof then gives the criterion. For a countable field one can make each choice by its first label.
~~~~

**Evidence**

~~~~text
The empty set has no least element and supplies no first choice. The definition on p. 146 explicitly tests nonempty subsets.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2000-09

## OA7-C6-2000-05

**Documented** · scope of cover graph test

§§9.5.1–2, p. 140, definition of the Hasse diagram and its path criterion.

*Version*  
Notes on Discrete Mathematics, 1 November 2025, indexed text · 1 November 2025

**Reading or claim**

~~~~text
Comparable points are asserted to be connected by an upward path of cover edges.
~~~~

**Correction or proposal**

~~~~text
For a finite order, or one with finite intervals, take a maximal chain in the interval. Consecutive points must be covers. This includes the finite divisor example. For general orders the path criterion needs an extra hypothesis.
~~~~

**Evidence**

~~~~text
In the usual rational order any two distinct points are comparable. There are no cover edges since the midpoint lies strictly between the two points.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2000-05
