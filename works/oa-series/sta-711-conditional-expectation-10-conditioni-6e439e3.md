# STA 711, Conditional Expectation, 10 Conditioning

Robert L. Wolpert

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

4 documented

## OA7-C6-2044-01

**Documented** · sign qualification supplied in the proof

Immediately before §10.2 p. 3, line 100, compared with Theorem 2, lines 110–144.

*Version*  
STA 711, Conditional Expectation, Duke Fall 2016 copy dated 7 February 2017, indexed notes · Duke University, Fall 2016 course, version dated 7 February 2017

**Reading or claim**

~~~~text
The introduction presents \(X\,d\mathbb P\) for an integrable \(X\) as a sigma-finite measure.
~~~~

**Correction or proposal**

~~~~text
Take a nonnegative variable for that sentence. For signed integrable variables apply the construction to the positive and negative parts separately, exactly as in the proof. The theorem holds.
~~~~

**Evidence**

~~~~text
For \(X=-1\) it is a signed measure with total mass \(-1\), outside the positive-measure argument.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2044-01

## OA7-C6-2044-04

**Documented** · indicator subscript in electronic rendition

§10.2.1 p. 4, Fall 2015 indexed line 100 versus the 2016 course copy, lines 175–177.

*Version*  
STA 711, Conditional Expectation, Duke Fall 2015 indexed version, compared with 2016 course copy dated 7 February 2017 · Duke University, Fall 2016 course, version dated 7 February 2017

**Reading or claim**

~~~~text
The earlier transcription places the argument inside the subscript of the indicator and renders \(X\mathbf 1_{\{\Lambda_n\}}\) in the numerator.
~~~~

**Correction or proposal**

~~~~text
Use \(\mathbf 1_{\Lambda_n}(\omega)\) and \(\mathbb E[X\mathbf 1_{\Lambda_n}]\) as in the second indexed version. No print defect is inferred.
~~~~

**Evidence**

~~~~text
The singleton containing an event need not even be an event in the sample space. Take the partition by the two faces on a two-point coin space.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2044-04

## OA7-C6-2044-02

**Documented** · indices and zero endpoint

§10.2.1 p. 4, dyadic display, lines 183–193.

*Version*  
STA 711, Conditional Expectation, Duke Fall 2016 copy dated 7 February 2017, indexed notes · Duke University, Fall 2016 course, version dated 7 February 2017

**Reading or claim**

~~~~text
The dyadic intervals displayed are \((i2^{-n},j2^{-n}]\) with bounds on \(i,j\). The unit interval and index conventions are implicit.
~~~~

**Correction or proposal**

~~~~text
Take integer indices and either \((0,1]\) or an extra null singleton at zero on \([0,1]\). The representative may be given any value on that singleton. In the four-cell example join zero instead to the first block at every level. This changes the finite sigma-algebras at a null point but leaves the averages unchanged as classes.
~~~~

**Evidence**

~~~~text
If the indices range over reals, each level already generates all Borel sets and the dyadic averaging formula fails, for example on \(X(t)=t\). For integer indices the intervals leave \(0\) out of the displayed formula if the space is \([0,1]\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2044-02

## OA7-C6-2044-03

**Documented** · Borel convention needed for equality of sigma-algebras

§10.2.1 p. 4, line 187 between the two dyadic displays.

*Version*  
STA 711, Conditional Expectation, Duke Fall 2016 copy dated 7 February 2017, indexed notes · Duke University, Fall 2016 course, version dated 7 February 2017

**Reading or claim**

~~~~text
The join of the dyadic sigma-algebras is identified with \(\mathcal F\) on the unit interval with Lebesgue measure.
~~~~

**Correction or proposal**

~~~~text
Take Borel sets with Lebesgue measure restricted to them, or complete the join before equating it to the completed algebra. Neither choice changes the integral on the positive dyadic cells.
~~~~

**Evidence**

~~~~text
The join consists of Borel sets and contains the dyadic rays, hence is exactly the Borel algebra. If \(\mathcal F\) is the Lebesgue completion, all subsets of the null Cantor set are measurable. There are strictly more of them than Borel sets.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2044-03
