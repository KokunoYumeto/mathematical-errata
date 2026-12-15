# The Stacks Project, Constructions

The Stacks Project Authors

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## RES-STG8

**Documented** · misprint

Lemma 27.11.8, first paragraph of the proof, Section 27.11 HTML line 373. Compare the standard-open convention at the start of Section 27.8, HTML line 166

*Version*  
Tag 0B5J, HTML accessed 12 December 2026

**Reading or claim**

~~~~text
The displayed set \(\mathfrak p=\{g\in S:g^d\in\mathfrak p^\prime\}\) is taken as the prime lifting a graded prime of the Veronese. The addition argument concludes \(g+h\in\mathfrak p^\prime\).
~~~~

**Correction or proposal**

~~~~text
Take the direct sum of the homogeneous pieces satisfying the test. For \(g,h\) of the same degree each term of \((g+h)^{2d}\) lies in \(\mathfrak p^\prime\), by factoring \(g^d\) or \(h^d\). Thus \((g+h)^d\in\mathfrak p^\prime\) and \(g+h\in\mathfrak p\). Closure under homogeneous multiplication and primality on homogeneous products follow by taking powers. The resulting graded quotient is a domain by its leading terms. Alternatively use the degree-zero localizations directly, as in this article.
~~~~

**Evidence**

~~~~text
The power test belongs on homogeneous components. The standard-open convention concerns elements defining those opens. Literally take \(S=\mathbf Q[x,y]\) with its standard grading, \(d=2\), and \(\mathfrak p^\prime=(x)\cap S^{(2)}\), a homogeneous prime avoiding \(y^2\). Both \(x\) and \(xy\) pass the test. Their sum fails because its square has the term \(2x^2y\) outside \(S^{(2)}\). Even for equal-degree homogeneous \(g=h=x\), the stated conclusion \(2x\in\mathfrak p^\prime\) fails.
~~~~

**Scope**  
Used in the resolution argument · cor:c7-lift-normal

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · STG8

## RES-STG9

**Documented** · gap in a proof

Lemma 27.11.8, proof, tensor equality and compatibility diagram, Section 27.11 HTML lines 375--387

*Version*  
Tag 0B5J, HTML accessed 12 December 2026

**Reading or claim**

~~~~text
For graded \(S\)-modules \(M,N\) and \(S^\prime=S^{(d)}\) the proof identifies \(M^{(d)}\otimes_{S^\prime}N^{(d)}\) with \((M\otimes_S N)^{(d)}\) and uses this identification in the lower right corner of the compatibility square.
~~~~

**Correction or proposal**

~~~~text
Use the canonical map from the tensor of Veroneses to the Veronese of the tensor, given on homogeneous tensors by inclusion. Compose the lower multiplication arrow with its associated sheaf map and use the latter target for the right vertical comparison. On standard opens rewrite both fractions with denominator a power of \(f^d\). Multiplication then gives the same element on both paths. The scheme and twist identifications still hold. For the twists by multiples of \(d\) the corresponding shifted free modules do give the stated tensor identification.
~~~~

**Evidence**

~~~~text
Take \(S=k[u]\), \(\deg u=2\), \(d=2\), \(M=N=S(-1)\). No generation in degree one is assumed. Both individual Veroneses vanish. The tensor product is \(S(-2)\) with Veronese \(S^\prime(-1)\), nonzero even as a sheaf on the one-point projective spectrum. Thus the alleged identification also fails after sheafification.
~~~~

**Scope**  
Used in the resolution argument · cor:c7-lift-normal

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · STG9
