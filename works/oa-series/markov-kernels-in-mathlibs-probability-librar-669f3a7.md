# Markov kernels in Mathlib’s probability library

Rémy Degenne

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

12 documented

## OA7-C6-2043-24

**Documented** · test-set quantifier for the assertion about evaluations

Theorem 3.4 p. 13, lines 425–436, compared with the density declarations.

*Version*  
Markov kernels in Mathlib’s probability library, arXiv:2510.04070v2, 23 April 2026, indexed text. · arXiv:2510.04070v2, 23 April 2026

**Reading or claim**

~~~~text
The map takes a subset argument in the power set of \(Z\) and is described as jointly measurable on \(X\times Y\).
~~~~

**Correction or proposal**

~~~~text
For each fixed measurable \(C\subseteq Z\), the evaluation is jointly measurable in the pair. Arbitrary subset arguments can be assigned zero outside the measurable tests if desired.
~~~~

**Evidence**

~~~~text
For arbitrary nonmeasurable \(C\), the value of a kernel on \(B\times C\) need not even have a measure-space meaning. The set integral declaration requires measurable \(C\), as does measurable_density.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2043-24

## OA7-C6-2043-19

**Documented** · omitted copula in the electronic text

§3 p. 10, line 317, immediately after the definition of disintegration.

*Version*  
Markov kernels in Mathlib’s probability library, arXiv:2510.04070v2, 23 April 2026, indexed text. · arXiv:2510.04070v2, 23 April 2026

**Reading or claim**

~~~~text
The clause reads “where X the unit space”.
~~~~

**Correction or proposal**

~~~~text
Read “where \(X\) is the unit space”.
~~~~

**Evidence**

~~~~text
The author is identifying the source of a constant measure kernel with the one-point space.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2043-19

## OA7-C6-2043-20

**Documented** · spelling in the electronic text

§3 p. 11, line 345, before Theorem 3.2.

*Version*  
Markov kernels in Mathlib’s probability library, arXiv:2510.04070v2, 23 April 2026, indexed text. · arXiv:2510.04070v2, 23 April 2026

**Reading or claim**

~~~~text
The transition is spelled “Futhermore”.
~~~~

**Correction or proposal**

~~~~text
Use “Furthermore”.
~~~~

**Evidence**

~~~~text
The adverb introduces the assertion about equivalent versions.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2043-20

## OA7-C6-2043-21

**Documented** · scope of almost everywhere uniqueness

§3 p. 11, lines 344–351, uniqueness sentence preceding Theorem 3.2.

*Version*  
Markov kernels in Mathlib’s probability library, arXiv:2510.04070v2, 23 April 2026, indexed text. · arXiv:2510.04070v2, 23 April 2026

**Reading or claim**

~~~~text
The informal uniqueness assertion does not explicitly restrict the target or distinguish almost everywhere equality on each individual test from equality of measure-valued functions outside one null set.
~~~~

**Correction or proposal**

~~~~text
For equality of the measure-valued kernels on a conull set use a countably generated target, as supplied by Theorem 3.2. Compare on a countable generating algebra and remove the union of its exceptional sets for each fixed parameter.
~~~~

**Evidence**

~~~~text
Take the parameter to be a point, \(Y=[0,1]\) with Lebesgue probability on its Borel sets and \(Z=[0,1]\) with the countable or cocountable sigma-algebra. The kernel \(y\mapsto\delta_y\) and the constant countable-or-cocountable probability agree almost everywhere on every fixed test, hence give the same joint probability by rectangle uniqueness. They differ as measures at every \(y\), as witnessed by \(\{y\}\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2043-21

## OA7-C6-2043-22

**Documented** · nonemptiness required for the strengthened claim

§3 p. 11, lines 350–359, Markov version accompanying Theorem 3.2. Compare Mathlib Disintegration.StandardBorel, Kernel.condKernel and instIsMarkovKernelCondKernel.

*Version*  
Markov kernels in Mathlib’s probability library, arXiv:2510.04070v2, 23 April 2026, indexed text. · arXiv:2510.04070v2, 23 April 2026

**Reading or claim**

~~~~text
A genuine Markov disintegration is described without an explicit nonempty target hypothesis.
~~~~

**Correction or proposal**

~~~~text
For an everywhere Markov version assume \(Z\) nonempty, as in the online formal declarations. The unqualified bare factorization can use zero in this empty case.
~~~~

**Evidence**

~~~~text
Let \(X,Y\) be singletons, \(Z=\varnothing\) with its standard Borel structure and \(\kappa=0\). A zero disintegrating kernel exists, but a probability measure on \(Z\) cannot exist.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2043-22

## OA7-C6-2043-23

**Documented** · conditional clause in the electronic wording

§3 p. 12, line 386, default value in withDensity.

*Version*  
Markov kernels in Mathlib’s probability library, arXiv:2510.04070v2, 23 April 2026, indexed text. · arXiv:2510.04070v2, 23 April 2026

**Reading or claim**

~~~~text
The indexed text reads “default value 0 is f is not jointly measurable”.
~~~~

**Correction or proposal**

~~~~text
Read “default value zero if \(f\) is not jointly measurable”.
~~~~

**Evidence**

~~~~text
The default is specified by failure of joint measurability.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2043-23

## OA7-C6-2043-26

**Documented** · agreement on indistinguishable source points is needed for arbitrary versions

§3.1 p. 14, lines 465–467, countable source.

*Version*  
Markov kernels in Mathlib’s probability library, arXiv:2510.04070v2, 23 April 2026, indexed text. · arXiv:2510.04070v2, 23 April 2026

**Reading or claim**

~~~~text
Countability of \(X\) is used to combine separately chosen conditional kernels.
~~~~

**Correction or proposal**

~~~~text
Choose versions as a function of the input measure, as the formal definition does. For countable \(X\), its measurable indistinguishability classes are measurable by countably many separating tests against outsiders. Input measures coincide on each class. Use one kernel per class and take the countable measurable union of the pieces.
~~~~

**Evidence**

~~~~text
On the two-point trivial measurable space with identical zero input measures and \(Y\) a point, two different constant probabilities on a discrete two-point \(Z\) disintegrate separately. Pasting them by the two points is not measurable.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2043-26

## OA7-C6-2043-27

**Documented** · missing fibre quantifier in the sketch

§3.1 p. 14, lines 479–485, rational right limits.

*Version*  
Markov kernels in Mathlib’s probability library, arXiv:2510.04070v2, 23 April 2026, indexed text. · arXiv:2510.04070v2, 23 April 2026

**Reading or claim**

~~~~text
The explanation uses almost all pairs and integrals on subsets of \(X\times Y\) without fixing a measure on \(X\).
~~~~

**Correction or proposal**

~~~~text
Work for each \(x\) with the measure \(\nu(x)\) on \(Y\), testing integration on measurable subsets of \(Y\). Countably many rational limits yield a jointly measurable exceptional set whose every section is null under its own measure.
~~~~

**Evidence**

~~~~text
An arbitrary probability on \(X\) need not see all its points. For a two-point discrete source a single Dirac mass misses the other parameter.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2043-27

## OA7-C6-2043-28

**Documented** · declaration name mismatch

§3.1 p. 15, line 524, compared with lines 535–541 and the held MathlibKernelRN definition.

*Version*  
Markov kernels in Mathlib’s probability library, arXiv:2510.04070v2, 23 April 2026, indexed text. · arXiv:2510.04070v2, 23 April 2026

**Reading or claim**

~~~~text
The prose calls the singular kernel Kernel.rnSingularPart.
~~~~

**Correction or proposal**

~~~~text
Use ProbabilityTheory.Kernel.singularPart.
~~~~

**Evidence**

~~~~text
The displayed definition is singularPart and the held module lists that name.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2043-28

## OA7-C6-2043-29

**Documented** · zero-cell convention in a real formula

§3.1 p. 16, lines 563–567, finite partition formula.

*Version*  
Markov kernels in Mathlib’s probability library, arXiv:2510.04070v2, 23 April 2026, indexed text. · arXiv:2510.04070v2, 23 April 2026

**Reading or claim**

~~~~text
The ratio of the numerator and denominator on the cell containing \(y\) is written without an explicit zero case in the prose.
~~~~

**Correction or proposal**

~~~~text
Use zero on those cells, as in the real conversion of the extended nonnegative ratio in the displayed code.
~~~~

**Evidence**

~~~~text
When \(\nu(x)\) vanishes on a cell, domination forces the numerator to vanish there too. The ordinary real expression \(0/0\) requires a convention.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2043-29

## OA7-C6-2043-30

**Documented** · citation and missing uniform-integrability step

§3.1 p. 16, lines 591–606, comparison with the declarations in Mathlib Probability.Martingale.Convergence.

*Version*  
Markov kernels in Mathlib’s probability library, arXiv:2510.04070v2, 23 April 2026, indexed text. · arXiv:2510.04070v2, 23 April 2026

**Reading or claim**

~~~~text
The sketch invokes Submartingale.tendsto_eLpNorm_one_limitProcess for almost everywhere convergence after noting an \(L^1\) bound, and then uses convergence in \(L^1\).
~~~~

**Correction or proposal**

~~~~text
Use Submartingale.ae_tendsto_limitProcess for the almost everywhere conclusion. Here \(\kappa_{\rm fst}\le\nu\) bounds the cell ratios by one, giving uniform integrability under each finite \(\nu(x)\). The norm convergence declaration then applies. Extend equality of integrals from the increasing algebra to all tests by finite measure uniqueness.
~~~~

**Evidence**

~~~~text
The named declaration concerns norm convergence and assumes uniform integrability. The dyadic martingale \(2^n\mathbf1_{[0,2^{-n})}\) on the unit interval has integral one but tends to zero almost everywhere, so the norm conclusion does not follow just from bounded integrals.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2043-30

## OA7-C6-2043-25

**Documented** · specialization required before checking the CDF limits

§3.1, pp. 13–14, lines 449–457 and 470–477, passage from densities to cumulative distribution functions.

*Version*  
Markov kernels in Mathlib’s probability library, arXiv:2510.04070v2, 23 April 2026, indexed text. · arXiv:2510.04070v2, 23 April 2026

**Reading or claim**

~~~~text
The normalization limit one for all pairs is discussed for the conditional CDF relative to \(\nu\). That passage needs the indicated choice \(\nu=\kappa_{\rm fst}\), beyond the general domination in Theorem 3.4.
~~~~

**Correction or proposal**

~~~~text
Use the marginal itself in this application. Increasing the cut then yields total probability one almost everywhere for each fixed source point. Patch the remaining exceptional pairs measurably.
~~~~

**Evidence**

~~~~text
For \(\kappa=0\) and \(\nu\) a point mass, the integrals at each real cut force the CDF at that point to be zero for every cut, contradicting the limit one.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2043-25
