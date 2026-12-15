# On Feller Continuity and Full Abstraction

Gilles Barthe, Raphaëlle Crubillé, Ugo Dal Lago and Francesco Gavazzo

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

6 documented

## OA7-C6-2006-04

**Documented** · implicit integrand measurability

p. 120:5, §2.2, Measurable Spaces, integral notation.

*Version*  
On Feller Continuity and Full Abstraction (2022), Padua indexed text, PACMPL 6 article 120. Proposition 2.5 checked also against the indexed July long version, Proposition 2.10 p. 9. · 2022

**Reading or claim**

~~~~text
The integral notation is introduced for a function \(f:X\to[0,\infty]\) with no stated measurability restriction.
~~~~

**Correction or proposal**

~~~~text
Require a nonnegative measurable integrand, or one measurable for the completion. The measurable evaluation tests and all bounded continuous tests with a fixed compatible Polish topology meet the required condition.
~~~~

**Evidence**

~~~~text
Give \(X=\{0,1\}\) the trivial sigma-algebra and its unique probability measure. No nonempty set is null. The indicator of \(\{0\}\) is not measurable even in the completion. Its lower and upper simple-function integrals are respectively zero and one.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2006-04

## OA7-C6-2006-05

**Documented** · implicit reduction to the probability case

p. 120:5, §2.2, Probability Measures, last sentence citing Kechris 17.23 and 17.24.

*Version*  
On Feller Continuity and Full Abstraction (2022), Padua indexed text, PACMPL 6 article 120. Proposition 2.5 checked also against the indexed July long version, Proposition 2.10 p. 9. · 2022

**Reading or claim**

~~~~text
The standard Borel and weak-topology assertions are given for the subprobability space \(\Delta(X)\) with a reference to the two probability theorems.
~~~~

**Correction or proposal**

~~~~text
Fix a compatible Polish topology and add an isolated point \(*\). Associate to \(\mu\) the probability \(\mu+(1-\mu(X))\delta_*\) on the enlarged space. Restriction to \(X\) is its inverse. Both directions preserve measurability for evaluation tests. They also preserve the weak topologies, by extending continuous bounded tests by zero and accounting for the missing mass with the continuous constant-one test. The assertions follow with this reduction.
~~~~

**Evidence**

~~~~text
For \(X\) a singleton the probabilities form one point, while subprobabilities have masses in \([0,1]\). Thus the cited assertions on probabilities cannot be read literally on the same space. Weak convergence uses a chosen compatible Polish topology. On a countable convergent sequence with its limit, convergence of point masses to the limit can be destroyed by replacing the topology with the discrete one without changing any Borel sets.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2006-05

## OA7-C6-2006-09

**Documented** · indicator type and argument order

p. 120:7, Proposition 2.5 proof, final equality. Compare long version p. 9, Proposition 2.10, last display.

*Version*  
On Feller Continuity and Full Abstraction (2022), Padua indexed text, PACMPL 6 article 120. Proposition 2.5 checked also against the indexed July long version, Proposition 2.10 p. 9. · 2022

**Reading or claim**

~~~~text
The indexed display tests \(f(r,r^{\prime})\in O\) for every real \(r^{\prime}\).
~~~~

**Correction or proposal**

~~~~text
Use \(\forall r^{\prime}\in\mathbb R,\ f_{\widetilde O}(r^{\prime},r)=1\), equivalently \((r^{\prime},r)\in\widetilde O\) for every such input, with the enlarged Borel set in the preceding correction. Under the characterization of contextual equivalence used there this restores the claimed section.
~~~~

**Evidence**

~~~~text
The defined function returns zero or one and \(O\) consists of pairs. The argument \(x\) supplied to the program occupies the first input of \(f_O(x,r)\), with fixed parameter \(r\) second.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2006-09

## OA7-C6-2006-06

**Documented** · order of factors in the universal test

p. 120:7, Proposition 2.5 proof, first display describing the coanalytic set. Compare long version p. 9, Proposition 2.10.

*Version*  
On Feller Continuity and Full Abstraction (2022), Padua indexed text, PACMPL 6 article 120. Proposition 2.5 checked also against the indexed July long version, Proposition 2.10 p. 9. · 2022

**Reading or claim**

~~~~text
The open set \(O\) lies in \(\mathbb R\times\mathcal N\) while \(X\subseteq\mathbb R\) is given by the test \(\forall x\,(x,y)\in O\) quantifying over Baire space \(\mathcal N\).
~~~~

**Correction or proposal**

~~~~text
Use \(O\subseteq\mathcal N\times\mathbb R\), by transposing the open set. The complement of the projection of the closed complement of \(O\) onto the second coordinate gives the required universal test.
~~~~

**Evidence**

~~~~text
The program takes the varying input in the first coordinate and the fixed real parameter in the second. The displayed product puts the Baire argument second.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2006-06

## OA7-C6-2006-07

**Documented** · omitted product factor

p. 120:7, Proposition 2.5 proof, parenthetical description of the embedding. Compare long version p. 9, Proposition 2.10.

*Version*  
On Feller Continuity and Full Abstraction (2022), Padua indexed text, PACMPL 6 article 120. Proposition 2.5 checked also against the indexed July long version, Proposition 2.10 p. 9. · 2022

**Reading or claim**

~~~~text
The embedding via the irrationals is described as removing a set of rational numbers from an open set in the real plane.
~~~~

**Correction or proposal**

~~~~text
The embedded relatively open set has the form \(V\cap(I\times\mathbb R)\), where \(V\) is open in the plane. It is Borel because \(\mathbb Q\times\mathbb R\) is a countable union of closed lines.
~~~~

**Evidence**

~~~~text
Writing \(I=\mathbb R\setminus\mathbb Q\), the image of the entire \(\mathcal N\times\mathbb R\) is \(I\times\mathbb R\). The deleted part of the ambient plane contains a whole line for each rational number. Every nonempty open rectangle contains uncountably many points of such lines.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2006-07

## OA7-C6-2006-08

**Documented** · universal quantifier extended beyond its domain

p. 120:7, Proposition 2.5 proof, passage from the Baire test to the all-real test. Compare long version p. 9, Proposition 2.10.

*Version*  
On Feller Continuity and Full Abstraction (2022), Padua indexed text, PACMPL 6 article 120. Proposition 2.5 checked also against the indexed July long version, Proposition 2.10 p. 9. · 2022

**Reading or claim**

~~~~text
After embedding \(O\) via the irrationals, its indicator is used with the input variable ranging over all reals.
~~~~

**Correction or proposal**

~~~~text
Enlarge the embedded Borel set by \(\mathbb Q\times\mathbb R\) and take the indicator of this enlarged set. All rational inputs now pass, and the irrational inputs test exactly the original Baire codes. This preserves the intended non-Borel section argument.
~~~~

**Evidence**

~~~~text
Even after transposing the factors, every section of the embedded set omits every rational first coordinate. At input zero the program returns one for every parameter. Hence no parameter passes the all-real test, although a non-Borel set cannot be empty.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2006-08
