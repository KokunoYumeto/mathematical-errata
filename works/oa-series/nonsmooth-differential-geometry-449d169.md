# Nonsmooth Differential Geometry

Nicola Gigli, notes written by Enrico Pasqualetto

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

4 documented

## OA7-C6-2106-03

**Documented** · closure of the range

Lemma 5.9 p. 19, sufficiency argument, lines 1880–1882.

*Version*  
SISSA notes, 2017/18, indexed PDF and companion text. · SISSA, academic year 2017/18

**Reading or claim**

~~~~text
The argument puts \(f\) in a separable set \(V\) containing the values of the simple approximants, before specifying that this set need contain their limits.
~~~~

**Correction or proposal**

~~~~text
Take the closure of the countable union of the finite ranges. It remains separable, is Borel and includes all pointwise limits.
~~~~

**Evidence**

~~~~text
On a one-point space the simple values \(1/n\) are in \(V=\{1/n:n\ge1\}\) and converge to zero outside \(V\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2106-03

## OA7-C6-2106-01

**Documented** · Borel pasting if measurability includes the completion

Proposition 7.1 p. 24, final formula pasting by norm layers, lines 2537–2544 and page extraction 3051–3060. Compare Definition 5.8 p. 19.

*Version*  
SISSA notes, 2017/18, indexed PDF and companion text. · SISSA, academic year 2017/18

**Reading or claim**

~~~~text
If \(\mu\)-measurable is understood in the completion, the raw norm sublevels \(A_k\) need not be Borel. The last paste need not be Borel under that convention.
~~~~

**Correction or proposal**

~~~~text
Use Borel versions of the sublevels modulo null sets, subtract earlier versions and assign a default off their union. Alternatively start with a Borel input version. For a Borel map as here no such repair is required.
~~~~

**Evidence**

~~~~text
Use Lebesgue probability on the unit interval, a non-Borel subset \(N\) of the null Cantor set and a one-point second space of mass one. Take the class to be 1 on \(N\) and 2 elsewhere. For the first truncation one may take the zero Borel version, and for all later truncations the constant 2. The paste is zero precisely on \(N\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2106-01

## OA7-C6-2106-02

**Documented** · implicit summability and representative choice

Proposition 7.1 p. 24, passage from (7.1) to the product limit, lines 2531–2537.

*Version*  
SISSA notes, 2017/18, indexed PDF and companion text. · SISSA, academic year 2017/18

**Reading or claim**

~~~~text
The estimate concerns class norms on the second space. A pointwise Borel limit requires a further step.
~~~~

**Correction or proposal**

~~~~text
Outside the countable union of exceptional parameter sets, (7.1) gives summable errors for the chosen representatives against any representative of the fixed target. Sum first over the second measure space and use a Borel default off the Cauchy set. This proves the section assertion and hence product convergence.
~~~~

**Evidence**

~~~~text
Mere integral-norm convergence without a summable rate does not imply convergence almost everywhere. Listing all indicators of half-open dyadic subintervals in successive generations on \([0,1)\) gives a failure at each point.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2106-02

## OA7-C6-2106-04

**Documented** · integration of a class and differential in the indexed formulas

Proposition 7.2 p. 24, first chain in the proof, text lines 2561–2568 and PDF extraction 3083–3096.

*Version*  
SISSA notes, 2017/18, indexed PDF and companion text. · SISSA, academic year 2017/18

**Reading or claim**

~~~~text
The first integral appears to evaluate a class at \(y\). The middle integral has \(\mu(x)\) without the differential.
~~~~

**Correction or proposal**

~~~~text
First integrate \(\|[f_x]\|_1\) against \(d\mu(x)\). For almost every \(x\) the inner norm equals \(\int|\tilde f(x,y)|\,d\nu(y)\) by Proposition 7.1. Apply Tonelli to the chosen Borel version with both differentials. This note concerns only the available readings.
~~~~

**Evidence**

~~~~text
On the Lebesgue unit interval, representatives zero and the singleton indicator at \(y\) have the same class and different values at \(y\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2106-04
