# The Stacks Project, Commutative Algebra, Tensor products

The Stacks Project Authors

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## OA7-C6-2111-01

**Documented** · reused name for the free module and target

Proof, tag 00CX lines 27–29, section lines 25–28.

*Version*  
The Stacks Project, online Lemma 10.12.2. Compared https://stacks.math.columbia.edu/tag/00CX with the chapter section at tag 00CV. · online edition consulted 2026

**Reading or claim**

~~~~text
The proof names the free module \(P\) and uses \(P\) again for the arbitrary codomain of a bilinear map.
~~~~

**Correction or proposal**

~~~~text
Denote the free module by \(P_0\), take the quotient \(T=P_0/Q\), and use \(P\) for the arbitrary target. The linear map from \(P_0\) to that target annihilates all four families of relations.
~~~~

**Evidence**

~~~~text
The universal property must cover maps into modules that need not be free. Over the integers, for instance, multiplication modulo two gives a bilinear map from two copies of the integers into \(\mathbb Z/2\mathbb Z\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2111-01

## OA7-C6-2111-02

**Documented** · order of the comparison maps

Proof, tag 00CX lines 30–31, section lines 29–30.

*Version*  
The Stacks Project, online Lemma 10.12.2. Compared https://stacks.math.columbia.edu/tag/00CX with the chapter section at tag 00CV. · online edition consulted 2026

**Reading or claim**

~~~~text
With \(j:T\to T^\prime\) and \(j^\prime:T^\prime\to T\), the last two compositions with the defining bilinear maps interchange the endomorphisms.
~~~~

**Correction or proposal**

~~~~text
Use \((j^\prime\circ j)\circ g=j^\prime\circ g^\prime=g\) and \((j\circ j^\prime)\circ g^\prime=j\circ g=g^\prime\). Uniqueness of linear factorization gives the identity map on each side. Read the plural subject with the plural verb.
~~~~

**Evidence**

~~~~text
The expression \((j\circ j^\prime)\circ g\) expects \(g\) to take values in \(T^\prime\) although its target is \(T\). The same objection holds with the roles reversed. This is a typing issue even for two disjoint labelled copies of the same vector space.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2111-02
