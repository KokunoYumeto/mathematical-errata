# Introduction to Descriptive Set Theory

Anush Tserunyan

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

6 documented

## OA7-C6-1983-02

**Documented** · missing hypotheses

Proposition 12.13 p. 47

*Version*  
Introduction to Descriptive Set Theory, 25 October 2026 · 2026

**Reading or claim**

~~~~text
For topological spaces a closed graph makes the topology obtained on the domain by adjoining inverse images of open sets Polish.
~~~~

**Correction or proposal**

~~~~text
Assume both spaces Polish. The graph is then a closed Polish subspace of their product and the induced graph topology is precisely the new domain topology. Corollary 12.6 does not use Proposition 12.13.
~~~~

**Evidence**

~~~~text
Let \(X\) be uncountable discrete, \(Y\) a singleton, and \(f\) constant. Its graph is the entire product, and the new topology is still uncountable discrete, so is not separable.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1983-02

## OA7-C6-1983-05

**Documented** · transposed projection

Proposition 13.2 p. 48, alternative proof from (6) to (5), final line

*Version*  
Introduction to Descriptive Set Theory, 25 October 2026 · 2026

**Reading or claim**

~~~~text
For \(f:Y\to X\) and \(B\subseteq Y\), the first projection of the graph restricted to \(B\) equals \(f(B)\).
~~~~

**Correction or proposal**

~~~~text
Project to the second coordinate, or interchange the factors first as in (3) to (4). The direct proof from (6) to (2) via Polish refinement is unaffected.
~~~~

**Evidence**

~~~~text
Under the convention of (3) to (4), the graph consists of \((y,f(y))\), so its first projection is \(B\). With \(X=Y=\{0,1\}\), \(B=\{0\}\) and \(f\equiv1\), the asserted image is \(\{1\}\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1983-05

## OA7-C6-2014-01

**Documented** · lost closure distinction in digital text

Proposition 2.12(d) p. 11 and condition (ii) in Theorem 5.7 p. 19.

*Version*  
Introduction to Descriptive Set Theory, 25 October 2026, indexed author PDF text · 2026

**Reading or claim**

~~~~text
In the indexed version the extra hypothesis looks like ordinary child containment and the argument appears to equate an intersection with itself.
~~~~

**Correction or proposal**

~~~~text
Use containment of the closure of each child in its parent. The intersection of all the closures along a branch then equals the intersection of the cells. Nonempty shrinking closed cells have a common point by completeness. This is an interpretation of the indexed text without a claim about printed bars.
~~~~

**Evidence**

~~~~text
Take one live branch with cells \((0,2^{-n})\) in the complete line and all other children empty. This satisfies ordinary nesting and vanishing diameter. The live branch has no empty cell and no common point.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2014-01

## OA7-C6-1983-04

**Documented** · unresolved cross-reference

Theorem 14.3 p. 53, Proof 1 and Example 14.12(b) p. 55

*Version*  
Introduction to Descriptive Set Theory, 25 October 2026 · 2026

**Reading or claim**

~~~~text
Both pointers for relative standardness implying ambient Borelness are printed as question marks.
~~~~

**Correction or proposal**

~~~~text
Use independent Proof 2 of Theorem 14.3 with Polish factors. The implication for a relatively standard subspace then follows by applying that theorem to the inclusion after choosing a Polish model. Neither passage is needed for the image criterion.
~~~~

**Evidence**

~~~~text
In the original PDF both instances print a double question mark. The route through the example alone would not supply the missing implication.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1983-04

## OA7-C6-1983-03

**Documented** · omitted reduction

Theorem 14.3 p. 53, Proof 1, first sentence

*Version*  
Introduction to Descriptive Set Theory, 25 October 2026 · 2026

**Reading or claim**

~~~~text
For all Borel \(B\subseteq X\), \(f(B)\) and \(f(X\setminus B)\) are disjoint under injectivity on \(A\).
~~~~

**Correction or proposal**

~~~~text
As at the beginning of Proof 2, make \(A\) clopen by Polish refinement, then restrict to it before separating images. Theorem 14.3 remains valid.
~~~~

**Evidence**

~~~~text
With \(X=\{0,1\}\), \(Y=\{0\}\), \(A=B=\{0\}\) and \(f\) constant, the restriction to \(A\) is injective but both images equal \(Y\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1983-03

## OA7-C6-2014-02

**Documented** · partition indices in digital text

Theorem 5.7 p. 20, final parenthesis of the proof.

*Version*  
Introduction to Descriptive Set Theory, 25 October 2026, indexed author PDF text · 2026

**Reading or claim**

~~~~text
The indexed refinement uses \(C_{i+i}\setminus C_i\) for an increasing sequence of closed sets covering \(F\).
~~~~

**Correction or proposal**

~~~~text
Start with \(C_0=\varnothing\) and use \(C_{i+1}\setminus C_i\) for all \(i\ge0\). Intersect these differences with the partition pieces. Each resulting piece is \(F_\sigma\), and its closure lies in \(C_{i+1}\subseteq F\). The original typography of the subscript was not available.
~~~~

**Evidence**

~~~~text
With \(C_i=\{1,\ldots,i\}\) in a discrete space, \(C_4\setminus C_2\) and \(C_6\setminus C_3\) both contain 4. Even successive differences miss a nonempty initial term if it is omitted.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2014-02
