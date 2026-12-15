# Measure Theory, vol. 3, Chapter 31, Boolean algebras

D. H. Fremlin

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

6 documented · 1 editorial

## OA7-C6-2071-04

**Documented** · electronic closure symbols

313F(c) pp. 23–24, plain lines 1357–1364 and mathematical lines 1088–1094.

*Version*  
D. H. Fremlin, Measure Theory III, Essex Chapter 31, indexed text of the unanchored PDF and comparison with the 2850-line reading at anchor 29. · 2002, §312 version 29 May 2007

**Reading or claim**

~~~~text
The mathematical reading keeps the overline on the first page only, and the plain version loses the distinction between the starting algebra and its order closure throughout the proof.
~~~~

**Correction or proposal**

~~~~text
Denote the order closure by \(D\). The test in (iii) and (iv) is \(b\cup c\in D\). Fix \(c\) in the original algebra first and use order closure for \(b\), then fix \(c\in D\) and repeat with the result of (iii). No print discrepancy is inferred.
~~~~

**Evidence**

~~~~text
For the finite-cofinite algebra in the power set of the natural numbers, the increasing finite odd segments have a join outside the algebra. With \(c=\varnothing\) the family of \(b\) such that \(b\cup c\) belongs to the original algebra need not be order-closed.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2071-04

## OA7-C6-2071-01

**Documented** · general join assertion fails without a majorant hypothesis

313S(a)–(b) p. 29, plain lines 1657–1672, mathematical reading lines 1299–1315. Compare 313Y(h) p. 31.

*Version*  
D. H. Fremlin, Measure Theory III, Essex Chapter 31, indexed text of the unanchored PDF and comparison with the 2850-line reading at anchor 29. · 2002, §312 version 29 May 2007

**Reading or claim**

~~~~text
The internal infimum defining \(\operatorname{upr}\) is used as though it always dominated its input. Part (b) concludes that these upper envelopes commute with every join for which the listed bounds exist.
~~~~

**Correction or proposal**

~~~~text
Assume that each upper envelope in question dominates its input, as when the ambient algebra is complete and the subalgebra order-closed. Then the join in the subalgebra dominates every input and therefore their ambient join. Every upper bound in the subalgebra of the ambient join dominates each upper envelope and thus their join. The binary corollary itself survives without this extra hypothesis. If \(u,v\) are the two internal infima over the respective sets of majorants \(P,Q\), then \(u\cup v\) is a lower bound of every common majorant. For any other lower bound \(d\) and \(p\in P,q\in Q\), one has \(d\subseteq p\cup q\). Thus \(d\setminus p\subseteq v\) for each \(p\), hence \(d\setminus v\subseteq u\), proving the binary formula.
~~~~

**Evidence**

~~~~text
As the independent reader also noted, take the power set of Cantor space and its clopen subalgebra. For each singleton the intersection of all its clopen neighborhoods is exactly that singleton, since cylinders separate distinct points. No nonempty clopen subset is contained in a singleton, since cylinders have more than one point. Thus the internal infimum is zero. All these singletons have ambient join one, with internal upper envelope one. The join in the subalgebra of all the individual upper envelopes is zero. All the specified bounds exist.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2071-01

## OA7-C6-2071-02

**Documented** · proof repair, conclusion retained

313S(c) p. 29, plain lines 1673–1680 and mathematical lines 1317–1322.

*Version*  
D. H. Fremlin, Measure Theory III, Essex Chapter 31, indexed text of the unanchored PDF and comparison with the 2850-line reading at anchor 29. · 2002, §312 version 29 May 2007

**Reading or claim**

~~~~text
The middle equivalence in the proof again infers an inequality on the input from one on its internal envelope.
~~~~

**Correction or proposal**

~~~~text
Write \(u\) for the internal infimum of the majorants of \(a\). If \(b\) is a subalgebra majorant of \(a\cap c\), then \(b\cup(1\setminus c)\) majorizes \(a\), so \(u\cap c\subseteq b\). Conversely any internal lower bound of these \(b\) lies below \(c\) and below every subalgebra majorant of \(a\). It thus lies below \(c\cap u\). This proves the asserted infimum identity even when \(a\) is not below \(u\).
~~~~

**Evidence**

~~~~text
Set \(c=1,c^\prime=0\) and use a singleton \(a\) in the preceding clopen example. Its envelope lies below zero while \(a\) does not.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2071-02

## OA7-C6-2071-05

**Documented** · unbound ordered-set symbols

313X(g) p. 30, plain lines 1703–1706 and mathematical line 1339.

*Version*  
D. H. Fremlin, Measure Theory III, Essex Chapter 31, indexed text of the unanchored PDF and comparison with the 2850-line reading at anchor 29. · 2002, §312 version 29 May 2007

**Reading or claim**

~~~~text
The ordered sets are called \(P,Q\), but the two closure tests mention \(\mathfrak A,\mathfrak B\).
~~~~

**Correction or proposal**

~~~~text
Use sequential order closure in \(P\) for the inverse images of sequentially order-closed subsets of \(Q\).
~~~~

**Evidence**

~~~~text
The map has domain \(P\) and range in \(Q\), with no Boolean algebra structure assumed. Its inverse images are subsets of \(P\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2071-05

## OA7-C6-2066-02

**Documented** · indexed grouping convention

§312H p. 13, proof of (ii) implying (i), second line of calculation.

*Version*  
Measure Theory, vol. 3, open chapter 31, §312 version 29 May 2007, indexed PDF text only. · 2002, §312 version 29 May 2007

**Reading or claim**

~~~~text
The index places the close of the outer complement after the final intersection, leaving the scope of the difference ambiguous if the intersection is read first.
~~~~

**Correction or proposal**

~~~~text
Preserve that grouping and write \((1\setminus((1\setminus\pi a)\cap(1\setminus\pi b)))\cap(1\setminus(\pi a\cap\pi b))\). Equal precedence read from left to right also yields the intended value. This concerns the indexed display alone.
~~~~

**Evidence**

~~~~text
With \(a=b=1\), complementing the intersection of all three displayed complements gives \(1\), while the symmetric difference is \(0\). The preceding line groups the union expression separately.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2066-02

## OA7-C6-2066-01

**Documented** · indexed delimiter mismatch

§312H p. 13, proof of (iii) implying (ii), second line of calculation.

*Version*  
Measure Theory, vol. 3, open chapter 31, §312 version 29 May 2007, indexed PDF text only. · 2002, §312 version 29 May 2007

**Reading or claim**

~~~~text
The expression after the first equality on this line ends in three closing parentheses after \(\pi b\).
~~~~

**Correction or proposal**

~~~~text
Delete one closing parenthesis and apply De Morgan. This addresses the indexed representation. No inference about a particular print edition is required.
~~~~

**Evidence**

~~~~text
Only two are open, for the union and for the second complement. The initial application of \(\pi\) from the preceding line has already been removed.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2066-01

## OA7-C6-2071-03

**Editorial** · wording

313E(c), p. 23, plain line 1341 and mathematical line 1079.

*Version*  
D. H. Fremlin, Measure Theory III, Essex Chapter 31, indexed text of the unanchored PDF and comparison with the 2850-line reading at anchor 29. · 2002, §312 version 29 May 2007

**Reading or claim**

~~~~text
The indexed phrase has “is a what”.
~~~~

**Correction or proposal**

~~~~text
Delete the spare article.
~~~~

**Evidence**

~~~~text
The embedded “what” clause is already a nominal complement.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2071-03
