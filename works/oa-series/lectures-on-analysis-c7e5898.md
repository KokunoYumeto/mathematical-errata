# Lectures on Analysis

John Roe

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

7 documented

## OA7-C6-2115-01

**Documented** · ambient product in the nonvanishing test

Before Lemma 14.2 and part (a), p. 74, plain lines 3536–3540 and mathematical lines 2608–2612.

*Version*  
John Roe, Lectures on Analysis (2005–2009), Lecture 14 in the Penn State copy. Compared the mathematical and plain online readings of the PDF. Symbol discrepancies here describe those readings only. · 2005–2009

**Reading or claim**

~~~~text
The plain text twice gives \(E\times F\), while the other reading gives the algebraic tensor product.
~~~~

**Correction or proposal**

~~~~text
Use \(E\otimes F\) in the local algebraic notation of Lemma 14.2.
~~~~

**Evidence**

~~~~text
The variable is a sum of elementary tensors. If both factors have dimension three the Cartesian product has dimension six and the tensor product dimension nine.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2115-01

## OA7-C6-2115-05

**Documented** · continuity in seminorm domination

Definition 14.6, Proposition 14.7(b), proof pp. 76–77, plain lines 3635–3646 and 3679–3696, mathematical lines 2684–2691 and 2739–2750.

*Version*  
John Roe, Lectures on Analysis (2005–2009), Lecture 14 in the Penn State copy. Compared the mathematical and plain online readings of the PDF. Symbol discrepancies here describe those readings only. · 2005–2009

**Reading or claim**

~~~~text
The proof chooses continuous norming functionals dominated by the seminorms, which uses continuity of those seminorms as in Definition 14.6.
~~~~

**Correction or proposal**

~~~~text
Keep the continuity qualification when using the topological assertion. For the algebraic formula with arbitrary seminorms use the dominated extension form of Hahn–Banach, with no continuity claim relative to the original topology.
~~~~

**Evidence**

~~~~text
For arbitrary seminorms this choice can fail. Take a discontinuous linear functional \(h\) on an infinite-dimensional normed space and \(p=|h|\). A continuous functional dominated by \(p\) vanishes on the dense kernel of \(h\) and hence is zero. It cannot norm a vector with \(h(x)=1\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2115-05

## OA7-C6-2115-02

**Documented** · lower bounds in elimination of a dependent term

Lemma 14.2, proof of (a) implies (c), p. 74, plain lines 3551–3567 and mathematical lines 2624–2638.

*Version*  
John Roe, Lectures on Analysis (2005–2009), Lecture 14 in the Penn State copy. Compared the mathematical and plain online readings of the PDF. Symbol discrepancies here describe those readings only. · 2005–2009

**Reading or claim**

~~~~text
In the plain reading both sums in the elimination start at one. The mathematical reading starts the dependence at two and the proposed shorter sum at one.
~~~~

**Correction or proposal**

~~~~text
After relabeling use \(x_1=\sum_{i=2}^n\lambda_i x_i\), then \(u=\sum_{i=2}^n x_i\otimes(y_i+\lambda_i y_1)\). The length drops by one.
~~~~

**Evidence**

~~~~text
The dependence must omit the term being eliminated. In the case \(x_1=x_2=x\ne0\) with both second coordinates equal to the same nonzero \(y\), keeping index one with a zero coefficient in the dependence would give \(3x\otimes y\) instead of \(2x\otimes y\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2115-02

## OA7-C6-2115-03

**Documented** · length convention

Lemma 14.2, statements (a) through (c) p. 74 and proof of (c) implies (b).

*Version*  
John Roe, Lectures on Analysis (2005–2009), Lecture 14 in the Penn State copy. Compared the mathematical and plain online readings of the PDF. Symbol discrepancies here describe those readings only. · 2005–2009

**Reading or claim**

~~~~text
The independent presentation in (c) must have positive length under a convention admitting empty sums.
~~~~

**Correction or proposal**

~~~~text
Read \(n\ge1\) in the nonzero criterion. Allow the empty presentation when formulating existence for every tensor.
~~~~

**Evidence**

~~~~text
The empty families are both independent but their tensor sum is zero. In (b) the nonzero second vector already forces positive length.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2115-03

## OA7-C6-2115-04

**Documented** · target of the second canonical map

Paragraph before Proposition 14.4 p. 75, plain lines 3580–3594, mathematical lines 2655–2663.

*Version*  
John Roe, Lectures on Analysis (2005–2009), Lecture 14 in the Penn State copy. Compared the mathematical and plain online readings of the PDF. Symbol discrepancies here describe those readings only. · 2005–2009

**Reading or claim**

~~~~text
Both readings give \(E^*\otimes F^*\to B(E,F)^*\), with \(B(E,F)\) the space of scalar bilinear forms.
~~~~

**Correction or proposal**

~~~~text
Use \(E^*\otimes F^*\to B(E,F)\), sending \(\phi\otimes\psi\) to \((x,y)\mapsto\phi(x)\psi(y)\). For a target \(B(E,F)^*\), start with \(E\otimes F\) instead. Both identifications are isomorphisms in finite dimension.
~~~~

**Evidence**

~~~~text
A pair of covectors evaluates two vectors to produce a scalar bilinear form. It cannot intrinsically evaluate another bilinear form. Already scaling one factor by two acts by pullback on covectors by two and on the dual of the bilinear forms by the inverse scalar under the corresponding change of basis.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2115-04

## OA7-C6-2115-07

**Documented** · algebraic product at the finite-expansion step

Proposition 14.7(a), final proof paragraph p. 77, plain lines 3700–3716 and mathematical lines 2752–2764.

*Version*  
John Roe, Lectures on Analysis (2005–2009), Lecture 14 in the Penn State copy. Compared the mathematical and plain online readings of the PDF. Symbol discrepancies here describe those readings only. · 2005–2009

**Reading or claim**

~~~~text
The mathematical rendering uses the unadorned tensor symbol despite the change on p. 75 assigning it to completions. The plain rendering omits the intervening symbols and an equality in the expansion.
~~~~

**Correction or proposal**

~~~~text
Use \(u\in E\odot F\) in the finite expansion. The resulting separation gives Hausdorffness before completion. The completion is Hausdorff by its construction.
~~~~

**Evidence**

~~~~text
The proof invokes a finite presentation from Lemma 14.2. The preceding diagonal series in the completed projective tensor square of \(\ell^2\) has no finite presentation.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2115-07

## OA7-C6-2115-06

**Documented** · extension into the target of the bilinear map

Proposition 14.7(d) and proof p. 76, plain lines 3652–3678, mathematical lines 2696–2736.

*Version*  
John Roe, Lectures on Analysis (2005–2009), Lecture 14 in the Penn State copy. Compared the mathematical and plain online readings of the PDF. Symbol discrepancies here describe those readings only. · 2005–2009

**Reading or claim**

~~~~text
The assertion names the completed product and another locally convex space. Its proof, switching between \(\beta\) and \(b\), constructs the linear map only on the algebraic product. Extension needs assumptions on the target.
~~~~

**Correction or proposal**

~~~~text
Use the algebraic product as the domain for arbitrary \(G\), or assume \(G\) complete Hausdorff for the completion statement. The estimate makes the linear map uniformly continuous, yielding a unique extension in the latter case. Keep one letter for that map.
~~~~

**Evidence**

~~~~text
Even with complete factors \(E=F=\ell^2\), take \(G\) to be their algebraic product in its projective norm, and use the canonical elementary map. An extension would extend the identity into \(G\) and, on composing with the completion embedding, equal the identity by density. Yet \(\sum_{n\ge1}2^{-n}e_n\otimes e_n\) converges in the completion and has infinitely many independent slices \(2^{-n}e_n\) by the continuous coordinate tests. No finite tensor has these slices.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2115-06
