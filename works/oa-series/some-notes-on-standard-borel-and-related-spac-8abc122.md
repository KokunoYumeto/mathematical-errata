# Some Notes on Standard Borel and Related Spaces

Chris Preston

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

12 documented · 3 editorial

## OA7-C6-2013-05

**Documented** · final subscript

Lemma 5.8 proof p. 33, anal-subsets.tex lines 320–336.

*Version*  
Some Notes on Standard Borel and Related Spaces, 2008 · 2008 · arXiv preprint · arXiv:0809.3066

**Reading or claim**

~~~~text
The chosen representative in \(g_n\) is indexed by a word ending in \(z_0\).
~~~~

**Correction or proposal**

~~~~text
Use \([z_0,\ldots,z_n]\) on \(R(z_0,\ldots,z_n)\). Then the representatives along the image agree through position \(n\), as required for convergence.
~~~~

**Evidence**

~~~~text
For the identity on binary paths and prefix \(01\), the representative of \(00\) misses the prescribed cylinder.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2013-05

## OA7-C6-2013-06

**Documented** · wording and name

Proposition 5.7 proof p. 34, anal-subsets.tex lines 378–385.

*Version*  
Some Notes on Standard Borel and Related Spaces, 2008 · 2008 · arXiv preprint · arXiv:0809.3066

**Reading or claim**

~~~~text
The wording includes “enough show” and “Cantor-Bendixon”.
~~~~

**Correction or proposal**

~~~~text
Insert “to” before “show” and spell the name Cantor–Bendixson.
~~~~

**Evidence**

~~~~text
The first phrase introduces an infinitive, and the second refers to the condensation-point theorem.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2013-06

## OA7-C6-2013-01

**Documented** · binary collisions

Theorem 6.1(1) proof p. 37, type-ba.tex lines 173–178.

*Version*  
Some Notes on Standard Borel and Related Spaces, 2008 · 2008 · arXiv preprint · arXiv:0809.3066

**Reading or claim**

~~~~text
Every prefix cylinder is asserted to be the full inverse image of a dyadic interval under binary summation \(b\). Hence the full Borel algebra is identified with the pullback.
~~~~

**Correction or proposal**

~~~~text
Use a canonical expansion on a Borel subset meeting each fibre once. For \(t<1\) take \(\lfloor2^nt\rfloor-2\lfloor2^{n-1}t\rfloor\) at position \(n\ge1\), and use all ones for \(1\). The floor tests give a Borel section.
~~~~

**Evidence**

~~~~text
The paths \(0111\ldots\) and \(1000\ldots\) have value \(1/2\) but just one belongs to the zero-first-bit cylinder. No inverse image of any set of reals can separate them.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2013-01

## OA7-C6-2013-03

**Documented** · closure and Cauchy transfer

Theorem 6.1(1) proof p. 38, type-ba.tex lines 223–232.

*Version*  
Some Notes on Standard Borel and Related Spaces, 2008 · 2008 · arXiv preprint · arXiv:0809.3066

**Reading or claim**

~~~~text
The intersection of all open \(2^{-n}\)-neighbourhoods of \(h(X)\) is identified with \(h(X)\) by transferring a Cauchy condition through a homeomorphism.
~~~~

**Correction or proposal**

~~~~text
Intersect the closure with the condition \(\inf_j y_j=0\), a countable intersection of open sets. An image sequence tending to such a vector has preimages eventually within half any given small tolerance of a common dense centre, by testing one sufficiently small coordinate. Completeness and continuity now recover an image point. Density gives the converse. The intended Borel image conclusion stands.
~~~~

**Evidence**

~~~~text
For \(X=\mathbb N_0\) with distance one between distinct points, enumerate \(q_j=j\). The cube image of \(j\) is zero at \(j\) and one elsewhere. These images converge to the all-ones vector outside the image, although the original points are not Cauchy.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2013-03

## OA7-C6-2013-02

**Documented** · insufficient exceptional set and wrong domain

Theorem 6.1(1) proof pp. 37–38, type-ba.tex lines 179–185.

*Version*  
Some Notes on Standard Borel and Related Spaces, 2008 · 2008 · arXiv preprint · arXiv:0809.3066

**Reading or claim**

~~~~text
The exceptional set is restricted to paths beginning at zero and eventually all ones. Its complement is said to map bijectively onto the interval, with arbitrary Borel subsets of the complement pulled back under the full sum.
~~~~

**Correction or proposal**

~~~~text
Remove every eventually-one path except the constant one. A first differing digit can be cancelled only by opposite constant tails. The floor section realizes exactly the surviving paths, so has Borel image, and all pullback identities for its inverse hold on the relative domain.
~~~~

**Evidence**

~~~~text
The paths \(10111\ldots\) and \(11000\ldots\) both survive and have value \(3/4\). Even after removing the correct list the singleton of \(1000\ldots\) is not a full pullback since its other expansion also maps to \(1/2\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2013-02

## OA7-C6-2013-04

**Documented** · cross-reference

Theorem 6.6 p. 36, final parenthesis, type-ba.tex line 125.

*Version*  
Some Notes on Standard Borel and Related Spaces, 2008 · 2008 · arXiv preprint · arXiv:0809.3066

**Reading or claim**

~~~~text
The reference for the type \(\mathcal A\) conclusion is Theorem 6.3.
~~~~

**Correction or proposal**

~~~~text
After obtaining countable generation invoke Theorem 6.2, whose hypotheses are precisely these.
~~~~

**Evidence**

~~~~text
Theorem 6.3 concerns type \(\mathcal B\) spaces and exact measurability. The present assumptions involve type \(\mathcal A\) and a surjective measurable map.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2013-04

## OA7-C6-2013-07

**Documented** · repeated text

p. 35, before and after Theorem 6.1. type-ba.tex lines 10, 25.

*Version*  
Some Notes on Standard Borel and Related Spaces, 2008 · 2008 · arXiv preprint · arXiv:0809.3066

**Reading or claim**

~~~~text
The phrase “the the” occurs and the same space is named at both ends of the following definition sentence.
~~~~

**Correction or proposal**

~~~~text
Remove the repeated article and repeated final pair of symbols.
~~~~

**Evidence**

~~~~text
The phrases refer to a single new fact and one given measurable space.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2013-07

## OA7-C6-2013-08

**Documented** · missing article and preposition

p. 36, proof of Proposition 6.2, type-ba.tex lines 68–70.

*Version*  
Some Notes on Standard Borel and Related Spaces, 2008 · 2008 · arXiv preprint · arXiv:0809.3066

**Reading or claim**

~~~~text
The text reads “is special case” and “closed and countable products”.
~~~~

**Correction or proposal**

~~~~text
Read “is a special case” and “closed under countable products”.
~~~~

**Evidence**

~~~~text
The argument requires closure under countable products and countable unions.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2013-08

## OA7-C6-2007-03

**Documented** · missing space name

§3 p. 12, sentence following the prefix display. cg-meas-spaces.tex line 49.

*Version*  
Some Notes on Standard Borel and Related Spaces, 2008 · 2008 · arXiv preprint · arXiv:0809.3066

**Reading or claim**

~~~~text
The phrase reads “subsets of by”.
~~~~

**Correction or proposal**

~~~~text
Insert \(M\) after “of”. No change to the cylinder algebra.
~~~~

**Evidence**

~~~~text
The displayed prefixes are subsets of \(M\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2007-03

## OA7-C6-2016-03

**Documented** · reversed strict inequalities

§8, first lemma following Theorem 8.1, selectors.tex, concluding comparison in the proof.

*Version*  
Some Notes on Standard Borel and Related Spaces, 2008 · 2008 · arXiv preprint · arXiv:0809.3066

**Reading or claim**

~~~~text
The minimum construction concludes \(m^\prime_p<m_p\) at the first disagreement and hence that the other sequence is smaller.
~~~~

**Correction or proposal**

~~~~text
The other point extends the same shorter prefix. Its different digit is admissible and strictly larger than the minimum. Thus the constructed point precedes every other member and the lemma stands.
~~~~

**Evidence**

~~~~text
For the two constant sequences zero and one, the successive minimum is zero. At the first position the other sequence has digit one.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2016-03

## OA7-C6-2016-05

**Documented** · domain of the minimum test

§8, selectors.tex lines 55–57, first lemma after Theorem 8.1.

*Version*  
Some Notes on Standard Borel and Related Spaces, 2008, supplied arXiv source · 2008 · arXiv preprint · arXiv:0809.3066

**Reading or claim**

~~~~text
The comparison with a different sequence \(m^\prime\) does not specify that \(m^\prime\in D\).
~~~~

**Correction or proposal**

~~~~text
Quantify over the other elements of \(D\) only. Their first differing digits are admissible at the chosen prefix and hence larger than its minimum.
~~~~

**Evidence**

~~~~text
For \(D\) consisting only of the constant one sequence, the outside constant zero sequence precedes the selected point. Even the corrected strict comparison does not hold for arbitrary outside sequences.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2016-05

## OA7-C6-2016-04

**Documented** · source and target exchanged

§8, selectors.tex lines 5–10, sentence after the definition of a selector.

*Version*  
Some Notes on Standard Borel and Related Spaces, 2008, supplied arXiv source · 2008 · arXiv preprint · arXiv:0809.3066

**Reading or claim**

~~~~text
The measurability question sends \(g\) from \(X\) to \(Y\), after defining it on \(Y\) with values in \(X\).
~~~~

**Correction or proposal**

~~~~text
Ask for \(g:(Y,\mathcal F)\to(X,\mathcal E)\). The universally measurable version in Theorem 8.1 has the correct direction.
~~~~

**Evidence**

~~~~text
For a surjection of a two-point space onto a singleton, a right inverse has a singleton domain and chooses one of two points. A map with the displayed reversed type does not give this composition.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2016-04

## OA7-C6-2007-01

**Editorial** · omitted word

§3 p. 12, after Proposition 3.1. cg-meas-spaces.tex line 30.

*Version*  
Some Notes on Standard Borel and Related Spaces, 2008 · 2008 · arXiv preprint · arXiv:0809.3066

**Reading or claim**

~~~~text
The equivalence reads “if and only its topology”.
~~~~

**Correction or proposal**

~~~~text
Insert “if” after “only”. The equivalence stands.
~~~~

**Evidence**

~~~~text
The sentence gives the two directions between separability of a metric space and a countable base.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2007-01

## OA7-C6-2007-02

**Editorial** · repeated word

§3 p. 12, paragraph introducing the binary product. cg-meas-spaces.tex line 43.

*Version*  
Some Notes on Standard Borel and Related Spaces, 2008 · 2008 · arXiv preprint · arXiv:0809.3066

**Reading or claim**

~~~~text
Both sides of \((M,\mathcal B)\) have the verb “is”.
~~~~

**Correction or proposal**

~~~~text
Delete the first “is”. The generating argument stands.
~~~~

**Evidence**

~~~~text
The phrase after the space already gives the predicate.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2007-02

## OA7-C6-2013-09

**Editorial** · article

§7 p. 39, paragraph after the completion definition, uni-meas.tex line 33.

*Version*  
Some Notes on Standard Borel and Related Spaces, 2008 · 2008 · arXiv preprint · arXiv:0809.3066

**Reading or claim**

~~~~text
The phrase reads “a extension”.
~~~~

**Correction or proposal**

~~~~text
Read “an extension”.
~~~~

**Evidence**

~~~~text
The following word begins with a vowel sound.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2013-09
