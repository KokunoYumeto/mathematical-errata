# Gr\\"{o}bner bases over Tate algebras

Xavier Caruso and Tristan Vaccon and Thibaut Verron

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

4 documented

## RES-CVJ1

**Documented** · misprint

Definition~2.1, p.~2, text after the formula.

*Version*  
arXiv:1901.09574v1, 28 January 2019

**Reading or claim**

~~~~text
The stated radii are \(|\pi|^{r_i}\) for convergence governed by \(v(a_I)-r\cdot I\).
~~~~

**Correction or proposal**

~~~~text
Read \(|\pi|^{-r_i}\) so the weighted coefficient norms decay exactly as in the definition.
~~~~

**Evidence**

~~~~text
At \(r=-1\), Example~2.2 includes the geometric series, divergent at 1 inside the claimed disc.
~~~~

**Scope**  
Used in the resolution argument · thm:c806-gauss-fibre

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · CVJ1

## RES-CVJ4

**Documented** · false as stated

Lemma~3.6, p.~5, conclusion compared to the term monoid on p.~2.

*Version*  
arXiv:1901.09574v1, 28 January 2019

**Reading or claim**

~~~~text
The new multipliers must all be terms and therefore nonzero.
~~~~

**Correction or proposal**

~~~~text
Allow zero multipliers, with valuation \(+\infty\). In the telescoping proof these correspond to vanishing partial sums. Include exact cancellation by omitting the leading term of the zero sum.
~~~~

**Evidence**

~~~~text
For \(h_1=X,h_2=X+\pi\), multipliers \(1,-1\), the sum and the paired polynomial are both \(-\pi\). The last multiplier must have positive valuation. Thus only the first product can supply the leading constant, so it is constant and cannot cancel the higher term of a nonzero last product.
~~~~

**Scope**  
Used in the resolution argument · thm:c806-gauss-fibre

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · CVJ4

## RES-CVJ5

**Documented** · gap in a proof

Proof of Theorem~3.7, p.~5, estimates after Lemma~3.6 and final display in the paragraph.

*Version*  
arXiv:1901.09574v1, 28 January 2019

**Reading or claim**

~~~~text
The proof compares with \(v(h)\) after cancellation and uses a minimum with a repeated index. The final sum runs over \(i\in i\).
~~~~

**Correction or proposal**

~~~~text
Use \(v(t)\) on the right in both inequalities and \(\max(v(h_j),v(h_k))\) on the left of the second. See the telescoping proof following the finite substitution result. Sum over \(1\le i\le m\).
~~~~

**Evidence**

~~~~text
In the preceding test the common term has value zero while \(v(h)=1\), yet the paired multiplier is a unit. The valuation of a least common multiple uses the maximum of the two values.
~~~~

**Scope**  
Used in the resolution argument · thm:c806-gauss-fibre

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · CVJ5

## RES-CVJ2

**Documented** · false as stated

Proposition~2.28, p.~4.

*Version*  
arXiv:1901.09574v1, 28 January 2019

**Reading or claim**

~~~~text
The equivalence with reduction assumes \(v_0(g_i)=1\).
~~~~

**Correction or proposal**

~~~~text
Read \(v_0(g_i)=0\) as in Proposition~2.25. Scale a nonzero integral input to valuation zero. The leading term survives reduction, and divisibility lifts by the unit leading coefficient.
~~~~

**Evidence**

~~~~text
For \(J=(X)\) the generator \(\pi X\) is a basis over the field. Its reduction is zero and it cannot divide \(X\) integrally.
~~~~

**Scope**  
Used in the resolution argument · thm:c806-gauss-fibre

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · CVJ2
