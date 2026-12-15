# Sur quelques points de la théorie des probabilités dénombrables

Paul Lévy

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

6 documented

## OA7-C6-2075-07

**Documented** · omitted empty occurrence set

p. 175, final paragraph of the divergent case of Borel’s lemma.

*Version*  
Paul Lévy, Annales de l’I.H.P. 6 (1936), 153–184. Supplied Numdam page images. · 1936 · Annales de l’Institut Henri Poincaré 6(2), 153–184 · Numdam AIHP\_1936\_\_6\_2\_153\_0

**Reading or claim**

~~~~text
Having no last occurrence is identified with infinitely many occurrences.
~~~~

**Correction or proposal**

~~~~text
Also exclude no occurrences. Its probability is the full product of the failure probabilities, zero by divergence. Equivalently, each tail has zero probability of no occurrences and there are countably many tails.
~~~~

**Evidence**

~~~~text
An infinite sequence of independent fair trials admits the all-failure point. No success occurs there and there is no last success.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2075-07

## OA7-C6-2075-06

**Documented** · strict partial sum at finite support

p. 175, finite partial count in the second argument for the convergent case of Borel’s lemma.

*Version*  
Paul Lévy, Annales de l’I.H.P. 6 (1936), 153–184. Supplied Numdam page images. · 1936 · Annales de l’Institut Henri Poincaré 6(2), 153–184 · Numdam AIHP\_1936\_\_6\_2\_153\_0

**Reading or claim**

~~~~text
The expectation of the partial count is written strictly below the full sum \(S\).
~~~~

**Correction or proposal**

~~~~text
Use \(\mathbb E N\le S\). For \(S>0\) Markov’s bound gives at most \(\varepsilon\) at threshold \(S/\varepsilon\), which suffices, and \(S=0\) gives a zero count almost surely.
~~~~

**Evidence**

~~~~text
Take a first event of probability one and all subsequent events empty. Every nonempty partial sum equals the total.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2075-06

## OA7-C6-2075-09

**Documented** · condition on the first coordinate

p. 176, mixture with probabilities determined by the first coordinate.

*Version*  
Paul Lévy, Annales de l’I.H.P. 6 (1936), 153–184. Supplied Numdam page images. · 1936 · Annales de l’Institut Henri Poincaré 6(2), 153–184 · Numdam AIHP\_1936\_\_6\_2\_153\_0

**Reading or claim**

~~~~text
The later events are called independent of each other while an arbitrary probability of infinitely many occurrences is sought by varying the first coordinate.
~~~~

**Correction or proposal**

~~~~text
Specify independence conditional on the first coordinate. Use fresh independent uniforms at later stages and compare each with its prescribed first-coordinate threshold. For the finite sum with infinite mean \(1/x_1\) specify an arbitrary finite value at zero if zero is allowed. For instance use increments of \(\min(j,1/x_1)\) over successive integer steps \(j\ge1\), starting at zero.
~~~~

**Evidence**

~~~~text
Unconditional independence of the later events would force probability zero or one by the lemma on the preceding page. Set all subsequent events equal to a single nontrivial first-coordinate event. Given the first coordinate they are deterministic and hence conditionally independent. The probability of infinitely many occurrences is precisely the probability of that event.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2075-09

## OA7-C6-2075-08

**Documented** · direction of implication

p. 176, paragraph starting the dependent-event example, compared with the preceding formula for the last occurrence on p. 175.

*Version*  
Paul Lévy, Annales de l’I.H.P. 6 (1936), 153–184. Supplied Numdam page images. · 1936 · Annales de l’Institut Henri Poincaré 6(2), 153–184 · Numdam AIHP\_1936\_\_6\_2\_153\_0

**Reading or claim**

~~~~text
The displayed last-occurrence probability is said to imply independence.
~~~~

**Correction or proposal**

~~~~text
Independence suffices for the product calculation. The displayed values do not characterize independence.
~~~~

**Evidence**

~~~~text
Let every event equal the same fair coin event. Every probability of a last occurrence is zero and each product formula gives zero as well, although the events are dependent.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2075-08

## OA7-C6-2075-11

**Documented** · missing disagreement set in the pointwise comparison

§10 p. 178, conclusion just after the first crossing estimate.

*Version*  
Paul Lévy, Annales de l’I.H.P. 6 (1936), 153–184. Supplied Numdam page images. · 1936 · Annales de l’Institut Henri Poincaré 6(2), 153–184 · Numdam AIHP\_1936\_\_6\_2\_153\_0

**Reading or claim**

~~~~text
The bound outside the crossing union \(G\) controls membership in the approximation \(E^\prime\), but the final comparison is stated for membership in \(E\) outside \(G\) alone.
~~~~

**Correction or proposal**

~~~~text
Exclude \(F=E\triangle E^\prime\) as well as \(G\). Their total measure is below \((1+\varepsilon)\varepsilon^\prime\), so one still obtains convergence almost everywhere. OA 018W does so explicitly.
~~~~

**Evidence**

~~~~text
Take \(E\) a singleton in the infinite product of unit intervals and \(E^\prime=\varnothing\). Conditional tail probabilities of this singleton can be identically zero at every finite stage, so \(G=\varnothing\). The lower bound on \(E\) outside \(G\) fails at that one point.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2075-11

## OA7-C6-2075-10

**Documented** · strictness on null sets

§10 p. 178, density of the discrepancy on first crossing sets.

*Version*  
Paul Lévy, Annales de l’I.H.P. 6 (1936), 153–184. Supplied Numdam page images. · 1936 · Annales de l’Institut Henri Poincaré 6(2), 153–184 · Numdam AIHP\_1936\_\_6\_2\_153\_0

**Reading or claim**

~~~~text
The strict estimate for the measure of \(F\) in terms of \(\varepsilon\) times the mass of the crossing union does not cover a null union.
~~~~

**Correction or proposal**

~~~~text
Integrate on each crossing set and sum to get \(\mu(F)\ge\varepsilon\mu(G)\). The chosen strict upper bound on \(\mu(F)\) still gives the desired strict upper bound on \(\mu(G)\).
~~~~

**Evidence**

~~~~text
An exact finite-coordinate approximation has \(F=\varnothing\) and allows no crossing. Both sides are then zero. A conditional density on an individual null crossing set is likewise unnecessary.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2075-10
