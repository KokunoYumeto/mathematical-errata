# Set theory following Jech

J. D. Monk

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

8 documented

## OA7-C6-2014-07

**Documented** · index and reference

Lemma 11.1 p. 115, Cauchy estimate and proof of (1).

*Version*  
Set theory following Jech, 13 September 2024, indexed university PDF text · 13 September 2024

**Reading or claim**

~~~~text
Two points in the cell of length \(n\) are bounded in distance by \(1/(n+1)\). The later continuity step cites (i) for a size estimate.
~~~~

**Correction or proposal**

~~~~text
Choose \(n\ge1\) with \(1/n<\varepsilon\), and take both indices at least \(n\). In (1), condition (ii) at length \(m+1\) gives the stated bound \(1/(m+1)\).
~~~~

**Evidence**

~~~~text
A length-one interval \([-1/2,1/2]\) allows the two endpoints at distance 1, while \(1/(1+1)=1/2\). The second endpoint is also in the child centred there. The diameter bound is condition (ii).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Checked on 15 December 2026 against an image of the printed page (Anthropic Claude Opus 5.5 at effort max): p. 116: "Choose n so that 1/(n+1) &lt; ε … Then x\_k, x\_l ∈ C\_{a↾n}, so d(x\_k, x\_l) ≤ 1/(n+1) &lt; ε", while (ii) gives diam(C\_s) ≤ 1/n; the continuity step reads "d(f(a), y) ≤ 1/(m+1) &lt; 1/m by (i)".

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2014-07

## OA7-C6-2014-06

**Documented** · scope of the nested-cell repair

Lemma 11.1 p. 115, choice of letters from a dense subset.

*Version*  
Set theory following Jech, 13 September 2024, indexed university PDF text · 13 September 2024

**Reading or claim**

~~~~text
The intersection of a countable dense subset of the whole space with each current closed cell is used to choose centres.
~~~~

**Correction or proposal**

~~~~text
The interior condition in the original argument only tests interior points. For the corrected nested construction choose a separate dense sequence in each parent, or intersect with a countable small-ball cover of the whole space and omit the empty children.
~~~~

**Evidence**

~~~~text
That intersection need not be dense in the cell. For example let \(X=\{0,1/2\}\cup\{1/2+1/k:k\ge1\}\), with the real metric, and omit \(1/2\) from the dense list. In the closed ball of radius \(1/2\) about zero only zero remains on the list. Radius \(1/4\) around that centre misses the other point.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2014-06

## OA7-C6-2014-05

**Documented** · failure of nesting

Lemma 11.1 p. 115, condition (iv) and assertion after the child construction.

*Version*  
Set theory following Jech, 13 September 2024, indexed university PDF text · 13 September 2024

**Reading or claim**

~~~~text
The indexed condition uses a subset sign for a centre and claims that the centre of every descendant belongs to the ancestor ball.
~~~~

**Correction or proposal**

~~~~text
Intersect every child ball with its parent. For each nonempty parent choose a dense sequence in the parent, repeating centres if necessary. Use closed relative balls centred on that sequence, of radius \(1/(2(n+1))\) from level \(n\). The child centres are points of all ancestor cells. The children cover every point, including boundary points, so the proof of surjectivity needs no interior condition.
~~~~

**Evidence**

~~~~text
Use the real line with a dense list of rationals. Along a branch choose centres \(0,1/2,3/4\) and radii \(1/2,1/4,1/6\). Each new centre lies in the preceding closed ball. The third ball misses the first, so even their finite intersection is empty.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Checked on 15 December 2026 against an image of the printed page (Anthropic Claude Opus 5.5 at effort max): Lemma 11.1 (printed p. 116 of the notes of 13 September 2024): condition (iv) reads "If s ⊆ t then center(C\_t) ⊆ C\_s", and the construction then says that (ii) and (iv) hold.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2014-05

## OA7-C6-2014-04

**Documented** · root convention

Lemma 11.1 p. 115, initial cell and estimate (ii).

*Version*  
Set theory following Jech, 13 September 2024, indexed university PDF text · 13 September 2024

**Reading or claim**

~~~~text
The root is declared to be the whole space and is included in closed balls with diameter bound \(1/n\) at depth \(n\).
~~~~

**Correction or proposal**

~~~~text
Set the root equal to the whole space and impose the ball construction and diameter estimate only at positive levels.
~~~~

**Evidence**

~~~~text
The root has depth zero, and the unbounded real line with its usual metric is not a finite-radius closed ball.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2014-04

## OA7-C6-2014-03

**Documented** · empty-domain convention

Lemma 11.1 p. 115. Compare the definition before Proposition 11.25 and Theorem 11.26 pp. 125–126.

*Version*  
Set theory following Jech, 13 September 2024, indexed university PDF text · 13 September 2024

**Reading or claim**

~~~~text
The whole Baire space is to map continuously onto any Polish space, and analyticity is defined by this parametrization even as all closed sets are called analytic.
~~~~

**Correction or proposal**

~~~~text
Assume the target nonempty for the surjection. Include the empty set separately among analytic sets. At 11.26 use the empty closed code, reserving the graph of a map on the whole Baire space for a nonempty image.
~~~~

**Evidence**

~~~~text
No function on the nonempty Baire space has empty range. In a singleton Polish space the empty set is closed and has an empty closed projection code.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2014-03

## OA7-C6-2014-15

**Documented** · neighbourhood not open

Theorem 11.26 p. 126, proof of (3), choice of W.

*Version*  
Set theory following Jech, 13 September 2024, indexed university PDF text · 13 September 2024

**Reading or claim**

~~~~text
The proposed neighbourhood in the countable union argument fixes the whole path \(h(0)=d(0)\).
~~~~

**Correction or proposal**

~~~~text
Use the given open condition \(h(0)\in V\) together with the clopen digit test \(h(1)(0)=d(1)(0)\). These two conditions give an open neighbourhood and keep the complement test valid.
~~~~

**Evidence**

~~~~text
The product has Baire space as its first factor. Every basic neighbourhood restricts only finitely many digits of the first path, leaving an unrestricted digit that can be changed.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2014-15

## OA7-C6-2014-16

**Documented** · wrong closed set tested

Theorem 11.26 p. 126, proof of (3), inference that the neighbourhood misses Y.

*Version*  
Set theory following Jech, 13 September 2024, indexed university PDF text · 13 September 2024

**Reading or claim**

~~~~text
The condition \(h(0)=d(0)\) leaves the selected index \(h(1)(0)\) unrestricted.
~~~~

**Correction or proposal**

~~~~text
Fix the index digit and restrict the witness row to the original open set \(V\). Alternatively split off the very first digit as the index, and restrict the tail to \(V\).
~~~~

**Evidence**

~~~~text
On a singleton base let \(F_0\) be empty and \(F_1\) the whole product. Take \(d(1)(0)=0\) and keep the first path fixed while changing this digit to 1. The new pair is in \(Y\), despite satisfying the proposed neighbourhood condition.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2014-16

## OA7-C6-2014-17

**Documented** · implicit proof steps

Theorem 11.26 pp. 125–126, transition from (2) to (4) and through (6).

*Version*  
Set theory following Jech, 13 September 2024, indexed university PDF text · 13 September 2024

**Reading or claim**

~~~~text
Closure under countable unions and intersections is followed by the Borel and continuous-image conclusions without an explicit passage through complements.
~~~~

**Correction or proposal**

~~~~text
Use Proposition 11.2 for the open sets. Sets for which both they and their complements have codes now form a sigma-algebra. A nonempty closed code is Polish, hence parametrized by Lemma 11.1 with the nesting repair. Compose this map with projection and then with the required continuous function. Treat empty images separately.
~~~~

**Evidence**

~~~~text
It is not a general formal rule that closure under these two operations implies complement closure. For instance, the subsets of a two-point space containing a fixed point are closed under both nonempty countable operations and omit their complements.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2014-17
