# Markov kernels in Mathlib’s probability library

Rémy Degenne

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented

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
