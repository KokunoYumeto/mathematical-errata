# J. S. Milne, Algebraic Geometry v6.10

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

8 documented

## AIR-f031-cuts

**Documented** · missing purity hypothesis

p.116, Proposition 5.36

*Version*  
J. S. Milne, Algebraic Geometry v6.10

**Reading or claim**

~~~~text
Every component of \(V\cap W\) has dimension at least \(\dim V+\dim W-n\).
~~~~

**Correction or proposal**

~~~~text
Apply Corollary 3.45 to the product of two irreducible components as in f031:cuts. Pure-dimensional varieties satisfy the original inequality.
~~~~

**Evidence**

~~~~text
In affine three-space take a plane and an isolated point off it as V. W is a second plane through that point meeting the first in a line. The point component has dimension zero below the predicted one.
~~~~

**Attribution**  
Check recorded: Section writer and second reader checked the example against pp.102,115,116. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f031:cuts

## AIR-f031-points

**Documented** · incorrect values and indexing

p.154, Example 6.40

*Version*  
J. S. Milne, Algebraic Geometry v6.10

**Reading or claim**

~~~~text
In degree one three collinear points have Hilbert function one, and three noncollinear points have value two. The next display starts the indexing at zero.
~~~~

**Correction or proposal**

~~~~text
Use two and three, and \(P_1,P_2,P_3\) as in the definition. The assertion from degree two onwards holds. See f031:hilbert.
~~~~

**Evidence**

~~~~text
The dimension of the span of their coordinate vectors is respectively two and three.
~~~~

**Attribution**  
Check recorded: Section writer and second reader compared p.154 and the rank calculation. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f031:points

## AIR-f031-hilbert

**Documented** · arithmetic and notation slips

p.155, Example 6.43, displayed difference and Hilbert polynomial

*Version*  
J. S. Milne, Algebraic Geometry v6.10

**Reading or claim**

~~~~text
The constant term of the plane polynomial is \(-\delta(\delta-2)/2\). The ideal of the curve is described as corresponding to itself.
~~~~

**Correction or proposal**

~~~~text
Read the ideal of \(V\), and use the polynomial in f031:hilbert. Degree and leading term remain unchanged.
~~~~

**Evidence**

~~~~text
At \(\delta=1\) the displayed expression takes nonintegral values. Expanding the preceding binomial difference gives \(-\delta(\delta-3)/2\).
~~~~

**Attribution**  
Check recorded: Section writer and second reader checked p.155 image and computed the difference. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f031:hilbert

## AIR-f031-projective

**Documented** · missing purity hypothesis

p.156, Corollary 6.47

*Version*  
J. S. Milne, Algebraic Geometry v6.10

**Reading or claim**

~~~~text
Every component satisfies the corresponding codimension bound for projective closed subvarieties with dimensions summing to at least \(n\).
~~~~

**Correction or proposal**

~~~~text
Use the componentwise inequality of f031:cuts. Nonemptiness remains true since components of largest dimension suffice.
~~~~

**Evidence**

~~~~text
The two-plane example of f031:cuts works in projective three-space. The isolated point has codimension three instead of at most two.
~~~~

**Attribution**  
Check recorded: Section writer and second reader checked the example and compared p.156. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f031:projective

## AIR-f031-conecut

**Documented** · missing qualification

p.156, Theorem 6.43

*Version*  
J. S. Milne, Algebraic Geometry v6.10

**Reading or claim**

~~~~text
The cut by a nonconstant homogeneous \(f\notin\mathfrak a\) in a positive-dimensional projective variety \(V(\mathfrak a)\) has pure codimension one.
~~~~

**Correction or proposal**

~~~~text
Take the irreducible variety and its vanishing ideal, or cut properly on each component as in f031:components. The affine cone proof then uses Theorem 3.42 with its hypothesis.
~~~~

**Evidence**

~~~~text
Two distinct projective lines cut by the equation of one line retain that entire component. Even on one line given by a squared equation the linear form need not lie in the stated ideal.
~~~~

**Attribution**  
Check recorded: Section writer and second reader compared Theorems 3.42 and 6.43 and the example. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f031:conecut

## AIR-f031-chains

**Documented** · missing qualification

p.75, sentence after Definition 3.39

*Version*  
J. S. Milne, Algebraic Geometry v6.10

**Reading or claim**

~~~~text
Every maximal chain of irreducible closed subsets has length the dimension of the affine variety.
~~~~

**Correction or proposal**

~~~~text
Assume purity, then apply Corollary 3.44 p.77 inside the largest set of the chain. This corollary already assumes irreducibility. See f031:cuts.
~~~~

**Evidence**

~~~~text
For a plane and an isolated point off the plane, the chain consisting of that point has length zero but the dimension is two.
~~~~

**Attribution**  
Check recorded: Section writer and second reader checked p.75 image and Corollary 3.44. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f031:chains

## AIR-f031-normindex

**Documented** · index misprint

p.76, Theorem 3.42 proof, equality obtained by taking norms

*Version*  
J. S. Milne, Algebraic Geometry v6.10

**Reading or claim**

~~~~text
The exponent uses \(e=[k(V):k(\mathbb A^n)]\).
~~~~

**Correction or proposal**

~~~~text
Read \(d\) for \(n\). The theorem and its application in f031:components are unaffected.
~~~~

**Evidence**

~~~~text
The normalization in this proof uses dimension \(d\) and its norm from \(k(V)\) to \(k(\mathbb A^d)\).
~~~~

**Attribution**  
Check recorded: Section writer and second reader checked the p.76 image. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f031:normindex

## AIR-f031-reduced

**Documented** · qualification for reduced zero sets

pp.154–155, degree illustration and Example 6.43

*Version*  
J. S. Milne, Algebraic Geometry v6.10

**Reading or claim**

~~~~text
For a hypersurface defined by a degree-\(\delta\) equation the number of general intersection points is \(\delta\), and the plane curve ideal consists of multiples of the equation.
~~~~

**Correction or proposal**

~~~~text
Use the squarefree defining equation for reduced varieties. The principal-ideal quotient for an arbitrary equation records multiplicities instead. See f031:hilbert.
~~~~

**Evidence**

~~~~text
Using the square of a linear form still defines a line as a set, with one general intersection point. Its ideal contains the linear form.
~~~~

**Attribution**  
Check recorded: Section writer and second reader checked the reduced convention and example. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f031:reduced
