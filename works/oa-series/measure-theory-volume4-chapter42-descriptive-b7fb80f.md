# Measure Theory, Volume4, Chapter42: Descriptive set theory

D. H. Fremlin

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

12 documented

## OA7-C6-2027-02

**Documented** · no topology on this parameter

423N(a), p. 25, line 1927.

*Version*  
D. H. Fremlin, Measure Theory IV, indexed Chapter 42, §423 version 28 November 2016. Abridged chapter also checked for the statement of 423N. · Chapter version30September2008

**Reading or claim**

~~~~text
The proof introduces the family of closed subsets of \(Y\).
~~~~

**Correction or proposal**

~~~~text
Delete the unused family. The closed horizontal sections are subsets of the Baire space \(X\). The subsequent cylinder argument does not use closed subsets of \(Y\).
~~~~

**Evidence**

~~~~text
The hypotheses give a set \(Y\), with no topology. A two-point set with its discrete or indiscrete topology would give different families.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2027-02

## OA7-C6-2027-04

**Documented** · implicit cylinder reduction

423N(a), p. 25, line 1934 citing 421G, compared with 421D–G pp. 4–5.

*Version*  
D. H. Fremlin, Measure Theory IV, indexed Chapter 42, §423 version 28 November 2016. Abridged chapter also checked for the statement of 423N. · Chapter version30September2008

**Reading or claim**

~~~~text
Proposition 421G works with nonempty-word cylinders as the first rectangle factors. Here the first factors may be arbitrary closed subsets of Baire space.
~~~~

**Correction or proposal**

~~~~text
For a nonempty closed \(F\), write \(F\times C\) as the intersection over positive levels of the union of \(I_\tau\times C\) over all cylinders at that level meeting \(F\). Closedness gives the reverse inclusion. Empty rectangles are available with the empty label. Apply 421E, idempotence 421D and 421G after the empty-set repair.
~~~~

**Evidence**

~~~~text
A two-point closed set of paths, for instance, need not be a cylinder. A direct identification of the two generator families would fail.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2027-04

## OA7-C6-2027-05

**Documented** · parent-conditioned selection versus unrestricted hit

423N(a), p. 25, line 1955. Rechecked from the earlier observation at OA 0100 and C5 author1969/source\_notation\_observations.json.

*Version*  
D. H. Fremlin, Measure Theory IV, indexed Chapter 42, §423 version 28 November 2016. Abridged chapter also checked for the statement of 423N. · Chapter version30September2008

**Reading or claim**

~~~~text
The final closed-section step writes \(Y_{f(y)|n}=W[I_{f(y)|n}]\).
~~~~

**Correction or proposal**

~~~~text
Use the inclusion \(Y_\sigma\subseteq W[I_\sigma]\) already proved recursively. This gives the witnesses for every chosen prefix and suffices by closedness.
~~~~

**Evidence**

~~~~text
Take two parameters \(a,b\), the constant paths zero and one, and allow zero only at \(a\) and one at both \(a,b\). Use the power set as the parameter family. For \(y=b\), the selected first digit is one. Its selected cell is \(\{b\}\) but both parameters admit that prefix.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2027-05

## OA7-C6-2027-03

**Documented** · unrestricted equality too strong

423N(a), p. 25, lines 1931–1933, after idempotence.

*Version*  
D. H. Fremlin, Measure Theory IV, indexed Chapter 42, §423 version 28 November 2016. Abridged chapter also checked for the statement of 423N. · Chapter version30September2008

**Reading or claim**

~~~~text
The class of \(V\) with \(V\cap(I_\sigma\times Y)\in\mathcal V\) is said to equal \(\mathcal V\) because it is Souslin-closed and contains the generators.
~~~~

**Correction or proposal**

~~~~text
The class contains \(\mathcal V\), which suffices for \(W\). Alternatively restrict its comprehension to \(V\in\mathcal V\).
~~~~

**Evidence**

~~~~text
Take \(Y=\{0,1\}\), \(\mathcal C=\{\varnothing,Y\}\) and a nonempty proper cylinder. Each kernel in \(\mathcal V\) has sections at each path either empty or all of \(Y\). A singleton pair outside the cylinder meets the condition but does not have that section property.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2027-03

## OA7-C6-2027-06

**Documented** · ambient set versus domain

423N(c) p. 25, line 2004. Rechecked from C5 author1969/source\_notation\_observations.json.

*Version*  
D. H. Fremlin, Measure Theory IV, indexed Chapter 42, §423 version 28 November 2016. Abridged chapter also checked for the statement of 423N. · Chapter version30September2008

**Reading or claim**

~~~~text
The text infers that \(Y\) is empty when \(X\) is empty.
~~~~

**Correction or proposal**

~~~~text
The actual projection \(W[X]\) is empty and the selector is the empty map.
~~~~

**Evidence**

~~~~text
Let \(X=\varnothing\) and \(Y\) be a singleton with its power set as parameter family. Every permitted relation is empty but \(Y\) is not.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2027-06

## OA7-C6-2027-09

**Documented** · implicit auxiliary topology

423N(c) p. 25, lines 2007–2009.

*Version*  
D. H. Fremlin, Measure Theory IV, indexed Chapter 42, §423 version 28 November 2016. Abridged chapter also checked for the statement of 423N. · Chapter version30September2008

**Reading or claim**

~~~~text
The product map \(\tilde h\) is called a continuous surjection even though \(Y\) is just a set.
~~~~

**Correction or proposal**

~~~~text
Supply the same arbitrary topology on both copies, or use only the explicit pullbacks of rectangles. The latter requires continuity of \(h\) alone.
~~~~

**Evidence**

~~~~text
Continuity on products requires topologies on both copies of \(Y\). They are not part of the data.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2027-09

## OA7-C6-2027-07

**Documented** · wrong space for the closed factor

423N(c) p. 25, lines 2008–2014. Rechecked from C5 author1969/source\_notation\_observations.json.

*Version*  
D. H. Fremlin, Measure Theory IV, indexed Chapter 42, §423 version 28 November 2016. Abridged chapter also checked for the statement of 423N. · Chapter version30September2008

**Reading or claim**

~~~~text
The preimage formula for the generators under \(\tilde h(\phi,y)=(h(\phi),y)\) takes \(F\) closed in Baire space on both sides.
~~~~

**Correction or proposal**

~~~~text
In both descriptions take \(F\) closed in \(X\). Then \(h^{-1}[F]\) is closed in Baire space by continuity.
~~~~

**Evidence**

~~~~text
The codomain of \(h\) is \(X\). If \(X\) is a disjoint singleton, the preimages of subsets of Baire space cannot give the full nonempty inverse image obtained from \(F=X\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2027-07

## OA7-C6-2027-08

**Documented** · overwide quantifiers

423N(c) p. 25, lines 2016–2019. Rechecked from C5 author1969/source\_notation\_observations.json.

*Version*  
D. H. Fremlin, Measure Theory IV, indexed Chapter 42, §423 version 28 November 2016. Abridged chapter also checked for the statement of 423N. · Chapter version30September2008

**Reading or claim**

~~~~text
The last two selector assertions quantify over all \(y\in Y\).
~~~~

**Correction or proposal**

~~~~text
Restrict both quantifiers to \(W[X]\), the declared domain. The preliminary product map is still defined on the entire product.
~~~~

**Evidence**

~~~~text
A relation on \(X=\{x\},Y=\{a,b\}\) containing just \((x,a)\) has no possible selection at \(b\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2027-08

## OA7-C6-2027-01

**Documented** · missing empty-set hypothesis for the range assertion

423N, pp. 24–25 (indexed lines 1918–1922), abridged 423N p. 6, with 421B pp. 1–2 and 421G p. 5.

*Version*  
D. H. Fremlin, Measure Theory IV, indexed Chapter 42, §423 version 28 November 2016. Abridged chapter also checked for the statement of 423N. · Chapter version30September2008

**Reading or claim**

~~~~text
For any family \(\mathcal C\subseteq\mathcal P(Y)\) and \(W\in S(\{F\times C:F\subseteq X\text{ closed},C\in\mathcal C\})\), the theorem asserts \(W[X]\in S(\mathcal C)\).
~~~~

**Correction or proposal**

~~~~text
Assume \(\varnothing\in\mathcal C\), or change the conclusion to \(W[X]\in S(\mathcal C)\cup\{\varnothing\}\). To see the latter, adjoin the empty set. A scheme over this enlarged family either has no infinite path avoiding empty labels, or one can keep only prefixes of those avoiding paths. At each retained node enumerate the nonempty successor set onto, repeating children if necessary. Pulling the labels back to the full tree along these successive enumerations gives a scheme in \(\mathcal C\) with the same kernel. Indeed every new path maps to an avoiding path, and every avoiding path lifts successively. Thus adjoining the empty set adds at most the empty kernel, leaving the generated sigma-algebra unchanged. The selection assertion and applications to sigma-algebras stand.
~~~~

**Evidence**

~~~~text
Let \(X\) be Baire space, \(Y=\{0\}\), and \(\mathcal C=\{Y\}\). Then \(S(\mathcal C)=\{Y\}\) by 421B. Use the same rectangle \(\varnothing\times Y\) at every node. Its kernel and projection are empty. Proposition 421G used at the projection step explicitly requires the empty set to belong to the input family.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2027-01

## OA7-C6-2027-10

**Documented** · delimiter in the indexed formula

423O p. 26, first proof line 2028.

*Version*  
D. H. Fremlin, Measure Theory IV, indexed Chapter 42, §423 version 28 November 2016. Abridged chapter also checked for the statement of 423N. · Chapter version30September2008

**Reading or claim**

~~~~text
The indexed definition of \(\mathcal V\) opens \(S(\{\cdots\}\) with no closing parenthesis.
~~~~

**Correction or proposal**

~~~~text
Close \(S(\{\cdots\})\) before defining the other family. The corollary is unchanged.
~~~~

**Evidence**

~~~~text
The next family begins immediately after the closing brace. The complete formula occurs in the introduction to 423O.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2027-10

## OA7-C6-2027-11

**Documented** · self-reference

423P(a) p. 26, lines 2055–2059. Rechecked from C5 author1969/source\_notation\_observations.json.

*Version*  
D. H. Fremlin, Measure Theory IV, indexed Chapter 42, §423 version 28 November 2016. Abridged chapter also checked for the statement of 423N. · Chapter version30September2008

**Reading or claim**

~~~~text
The union defining \(H_\sigma\) tests \(I_\sigma\times H_\sigma\subseteq V\) rather than the varying open set \(H\).
~~~~

**Correction or proposal**

~~~~text
Use \(I_\sigma\times H\subseteq V\) in the comprehension. This gives exactly the open companion and the union in the next line.
~~~~

**Evidence**

~~~~text
Take the open set \(V=I_\sigma\times\{a\}\) and a two-point discrete target. The printed condition is independent of \(H\), so the union could only be all or empty. Neither choice satisfies the proposed equality.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2027-11

## OA7-C6-2027-12

**Documented** · index range in the indexed text

423S(a) p. 27, lines 2132–2137.

*Version*  
D. H. Fremlin, Measure Theory IV, indexed Chapter 42, §423 version 28 November 2016. Abridged chapter also checked for the statement of 423N. · Chapter version30September2008

**Reading or claim**

~~~~text
The function \(f:\omega_1\to\omega_1\) is required to give mutual containment at every \(\xi<\omega\), followed by a common club comparison of the full families.
~~~~

**Correction or proposal**

~~~~text
Choose \(f\) to give both containments at every \(\xi<\omega_1\), possible by taking the larger of the two witnesses. The club comparison follows.
~~~~

**Evidence**

~~~~text
Finite indices alone do not ensure the comparison on a club defined from \(f\). On a singleton take two increasing families initially empty, one becoming the whole singleton at \(\omega\), the other at \(\omega+1\). The zero function passes all finite tests and \(\omega+1\) belongs to its specified closure set. The two unions over earlier indices then differ.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2027-12
