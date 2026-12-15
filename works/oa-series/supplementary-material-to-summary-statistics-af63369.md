# Supplementary material to Summary statistics and discrepancy measures for approximate Bayesian computation via surrogate posteriors

Florence Forbes, Hien Duy Nguyen, TrungTin Nguyen and Julyan Arbel

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

9 documented

## OA7-C6-2026-05

**Documented** · free parameter and reversed set

§S3.3.2, Background, definition of the lower inverse.

*Version*  
Forbes, Nguyen, Nguyen and Arbel (2022), supplementary material as rendered on the author site. These observations concern that rendering, with no inference about the cited book. · 2022, author web rendering

**Reading or claim**

~~~~text
The set builder for \(\zeta^\ell(F)\) ranges over \(z\in\mathcal Z\) with a condition involving \(y\).
~~~~

**Correction or proposal**

~~~~text
Use \(\{y\in\mathcal Y:\zeta(y)\cap F\ne\varnothing\}\). This is precisely the parameter-side event used here.
~~~~

**Evidence**

~~~~text
Take disjoint parameter and target sets and a nonempty constant correspondence hit by the whole target. The required measurable event is the full parameter set, whereas the displayed collecting variable lives in the target.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2026-05

## OA7-C6-2026-06

**Documented** · missing separability for closed tests

§S3.3.2, Background, restatement attributed to Lemma 18.7.

*Version*  
Forbes, Nguyen, Nguyen and Arbel (2022), supplementary material as rendered on the author site. These observations concern that rendering, with no inference about the cited book. · 2022, author web rendering

**Reading or claim**

~~~~text
For metrizable \(\mathcal Z\) a Carathéodory preimage correspondence of an open set is said to be measurable.
~~~~

**Correction or proposal**

~~~~text
Assume the metric space is separable. In each nonempty closed test take a countable dense set. The open condition holds at some point of the test exactly when it holds at a dense-set point. Countable union suffices. Compact metric targets meet this hypothesis.
~~~~

**Evidence**

~~~~text
Use \(\mathbb R\) with Borel sets as base, and the same underlying set with discrete metric as target. For a non-Borel set \(E\) let \(f(y,z)=1\) if \(y=z\in E\) and zero otherwise. Sections in \(y\) are singleton or empty indicators and those in \(z\) are continuous. The lower inverse of the whole target for \(f>1/2\) is \(E\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2026-06

## OA7-C6-2026-07

**Documented** · no separation condition at zero

§S3.3.2, Background, statement attributed to Corollary 18.8.

*Version*  
Forbes, Nguyen, Nguyen and Arbel (2022), supplementary material as rendered on the author site. These observations concern that rendering, with no inference about the cited book. · 2022, author web rendering

**Reading or claim**

~~~~text
The zero test is formulated for an arbitrary topological codomain \(\mathcal X\).
~~~~

**Correction or proposal**

~~~~text
Use a real or metric codomain with a distinguished zero. Apply the compact minimum test to the distance from that zero. This proves the real version needed here.
~~~~

**Evidence**

~~~~text
Even after distinguishing a point called zero, take the indiscrete two-point codomain. With a one-point compact metric test space the characteristic function of any non-Borel subset of the real line is Carathéodory into this codomain, but its zero event is not Borel.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2026-07

## OA7-C6-2026-08

**Documented** · intersection need not commute with maximization

§S3.3.2, Lemma 2, definitions of the maximizing sets and the following equality.

*Version*  
Forbes, Nguyen, Nguyen and Arbel (2022), supplementary material as rendered on the author site. These observations concern that rendering, with no inference about the cited book. · 2022, author web rendering

**Reading or claim**

~~~~text
The intersection of the maximizer sets for all positive rational tolerances is equated with the maximizer set at zero tolerance.
~~~~

**Correction or proposal**

~~~~text
Define the zero-tolerance maximizers directly over the zero-tolerance feasible set. The cited measurable maximum theorem then concerns that set. A limit argument about varying positive tolerances would require its own justification.
~~~~

**Evidence**

~~~~text
Test the compact two-point space \(\{a,b\}\) at \(y=a\) with discrepancies zero at \(a\) and one at \(b\) for both criteria. These can be realized with the same two distinct probability laws at the two points and a normalized metric separating them by one. Below one the only feasible point is \(a\). From one upward the sole maximizer is \(b\). Their intersection is empty, but the unique zero-tolerance maximizer is \(a\). This tests the compact optimization step, without a claim about the statistical theorem.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2026-08

## OA7-C6-2026-10

**Documented** · compact domain needed in the argument

§S3.3.2, Proof of Lemma 2, justification of compact values.

*Version*  
Forbes, Nguyen, Nguyen and Arbel (2022), supplementary material as rendered on the author site. These observations concern that rendering, with no inference about the cited book. · 2022, author web rendering

**Reading or claim**

~~~~text
The inverse image of a compact set by a continuous function is called compact.
~~~~

**Correction or proposal**

~~~~text
The scalar zero set is closed and the domain under discussion is compact. Hence that set is compact, as required for the selection step.
~~~~

**Evidence**

~~~~text
The constant zero function on the real line pulls back the compact singleton zero to the whole line.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2026-10

## OA7-C6-2026-11

**Documented** · duplicated word

§S3.3.2, Proof of Lemma 2, last sentence on the maximizing correspondence.

*Version*  
Forbes, Nguyen, Nguyen and Arbel (2022), supplementary material as rendered on the author site. These observations concern that rendering, with no inference about the cited book. · 2022, author web rendering

**Reading or claim**

~~~~text
The definite article is repeated before argmax.
~~~~

**Correction or proposal**

~~~~text
Remove one article. The distinction between maximization at zero and intersection over positive tolerances remains necessary.
~~~~

**Evidence**

~~~~text
Two consecutive articles modify the same noun phrase.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2026-11

## OA7-C6-2026-09

**Documented** · function-valued difference

§S3.3.2, Proof of Lemma 2, map immediately preceding the application of Corollary 18.8.

*Version*  
Forbes, Nguyen, Nguyen and Arbel (2022), supplementary material as rendered on the author site. These observations concern that rendering, with no inference about the cited book. · 2022, author web rendering

**Reading or claim**

~~~~text
A difference of conditional densities \(p^{K,N}(\cdot\mid y)-p^{K,N}(\cdot\mid z)\) is declared to be a real number.
~~~~

**Correction or proposal**

~~~~text
If the original discrepancy separates the two laws and is Carathéodory in the parameters, use this nonnegative discrepancy directly. Alternatively use a compatible distance on the function space under that continuity and measurability hypothesis. This gives a scalar zero test.
~~~~

**Evidence**

~~~~text
For two different probability vectors on two outcomes the difference has two entries and is not a scalar. The argument requires a common test for equality.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2026-09

## OA7-C6-2026-13

**Documented** · indefinite article

§S3.3.2, Proof of Lemma 2, sentence introducing the final displayed argmax formula (indexed line 313).

*Version*  
Supplement as rendered on the author site, HTML. · 2022, author web rendering

**Reading or claim**

~~~~text
The formula is introduced with the phrase “a argmax correspondence”.
~~~~

**Correction or proposal**

~~~~text
Use “an argmax correspondence”.
~~~~

**Evidence**

~~~~text
Argmax starts with a vowel sound. This precedes the distinct repetition of the definite article in the last sentence.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2026-13

## OA7-C6-2026-04

**Documented** · value type

§S3.3.2, opening of Background, immediately before the lower inverse.

*Version*  
Forbes, Nguyen, Nguyen and Arbel (2022), supplementary material as rendered on the author site. These observations concern that rendering, with no inference about the cited book. · 2022, author web rendering

**Reading or claim**

~~~~text
The value of a correspondence is a subset but is written \(\zeta(y)\in\mathcal Z\).
~~~~

**Correction or proposal**

~~~~text
Use \(\zeta(y)\subseteq\mathcal Z\), allowing the empty set when considering inverse correspondences.
~~~~

**Evidence**

~~~~text
If \(\mathcal Z=\{1,2\}\), the full two-element value is a subset and need not itself be a point.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2026-04
