# Existentially closed fields with \\(G\\)-derivations

Daniel Hoffmann and Piotr Kowalski

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

6 documented

## RES-HKM2

**Documented** · false as stated

Example~3.12(2), p.~8, three rows after the full summation for \\(p=2\\).

*Version*  
arXiv:1404.7475v3, 25 November 2015

**Reading or claim**

~~~~text
The three rows are said to determine the entire iterativity rule.
~~~~

**Correction or proposal**

~~~~text
Retain the full double-index rule above the three rows. In particular the higher pure powers on the second axis cannot be discarded.
~~~~

**Evidence**

~~~~text
Take \(m=3\) and the substitution \(x\mapsto x+Y^6\) on \(\mathbf F_2[x]\) with variables \(X,Y\) truncated at exponent eight. All operators with positive first index or odd second index vanish. Hence the three rows hold, including the last since \(i+1\) vanishes when \(i\) is odd. Yet the second coordinate is additive, so the full law on \(x\) requires \((Y+V)^6=Y^6+V^6\). The coefficient of \(Y^2V^4\) is one.
~~~~

**Scope**  
Used in the resolution argument · prop:c6-iterative-radius

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · HKM2

## RES-HKM3

**Documented** · missing hypothesis

Example~3.12(3), p.~8, display comparing the first two coordinate operators.

*Version*  
arXiv:1404.7475v3, 25 November 2015

**Reading or claim**

~~~~text
The noncommutative group is used to assert inequality of the two compositions for any such derivation.
~~~~

**Correction or proposal**

~~~~text
The displayed difference is \(D_{(1,0)}\). State the inequality only when this operator is nonzero.
~~~~

**Evidence**

~~~~text
The trivial group action has all positive operators zero, so the two composites agree.
~~~~

**Scope**  
Used in the resolution argument · prop:c6-iterative-radius

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · HKM3

## RES-HKM4

**Documented** · missing hypothesis

Lemma~3.16, p.~9, proof after Remark~3.15.

*Version*  
arXiv:1404.7475v3, 25 November 2015

**Reading or claim**

~~~~text
The first-order generation assertion uses every nonzero index without restricting to the first truncation.
~~~~

**Correction or proposal**

~~~~text
Restrict to nonzero tuples in \(\{0,\ldots,p-1\}^e\), as needed for the absolute constants of the first truncation. Then split off a unit vector in a positive coordinate and apply the triangular formula inductively.
~~~~

**Evidence**

~~~~text
For \(x\mapsto x+T^p\) on \(\mathbf F_p[x]\) and the additive law at height two the first derivation vanishes while \(D_p(x)=1\).
~~~~

**Scope**  
Used in the resolution argument · prop:c6-iterative-radius

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · HKM4

## RES-HKM6

**Documented** · misprint

Proposition~3.20, p.~10, proof below the display marked \\((\*)\\).

*Version*  
arXiv:1404.7475v3, 25 November 2015

**Reading or claim**

~~~~text
The normalization uses \(c_{r+1}\) in place of \(\lambda_{r+1}\), then cites \((*)\) at one index for a sum over indices.
~~~~

**Correction or proposal**

~~~~text
Divide by \(\lambda_{r+1}\), differentiate the relation at index \(\mathbf i\), and apply \((*)\) for every resulting index \(\mathbf k\). Independence kills the derivatives of the normalized coefficients. Repeat in each direction.
~~~~

**Evidence**

~~~~text
After taking the first \(r\) columns independent, the final coefficient \(\lambda_{r+1}\) in their one additional column relation is nonzero. The earlier \(c\) belongs to the opposite implication. The expanded operator identity has one inner sum for each structural coefficient.
~~~~

**Scope**  
Used in the resolution argument · prop:c6-iterative-radius

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · HKM6

## RES-HKM5

**Documented** · false as stated

Proposition~3.20, p.~10, statement, and conclusion on p.~11.

*Version*  
arXiv:1404.7475v3, 25 November 2015

**Reading or claim**

~~~~text
The deficient-rank condition is paired with linear independence.
~~~~

**Correction or proposal**

~~~~text
Read linear dependence, as at the end of the proof and in Hoffmann, Lemma~2.18, Nagoya Math. J. 233 (2019), p.~8.
~~~~

**Evidence**

~~~~text
For the one-element list \(x_1=1\) there is independence over the constants and the column has rank one from the constant operator.
~~~~

**Scope**  
Used in the resolution argument · prop:c6-iterative-radius

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · HKM5

## RES-HKM1

**Documented** · false as stated

Proposition~3.3, p.~6, below the diagram for prolonging a truncated derivation.

*Version*  
arXiv:1404.7475v3, 25 November 2015

**Reading or claim**

~~~~text
The kernel of the quotient \(\pi\) from truncation order \(\ell+1\) to order \(\ell\) is said to vanish to power \(e+1\).
~~~~

**Correction or proposal**

~~~~text
Use exponent \(e(p-1)+1\), sufficient by counting factors. Nilpotence, which is what the lifting step uses, follows.
~~~~

**Evidence**

~~~~text
For one variable, \(p=3\), over a nonzero algebra, \(X^{2\cdot3^\ell}\) is a nonzero element of the square. More generally, the product of the \(p-1\) powers of all the generators \(X_i^{p^\ell}\) survives.
~~~~

**Scope**  
Used in the resolution argument · prop:c6-iterative-radius

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · HKM1
