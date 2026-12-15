# Gr\\"obner bases over Tate algebras

Xavier Caruso, Tristan Vaccon and Thibaut Verron

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

4 documented

## RES-CVT3

**Documented** · gap in a proof

Algorithm~1, p.~5, inner loop and lines~6--7; Proposition~3.1, pp.~4--5, recurrence for the first zero remainder.

*Version*  
arXiv:1901.09574v1, also the author-hosted ISSAC 2019 paper. \\url{https://arxiv.org/pdf/1901.09574v1}.

**Reading or claim**

~~~~text
The outer loop tests \(f\ne0\), but after a cancellation the inner loop tests divisibility by \(\operatorname{LT}(f)\) and the following two lines evaluate that leading term without testing again. The proof makes the same next-step comparison with \(\operatorname{LT}(f_{j+1})\).
~~~~

**Correction or proposal**

~~~~text
Return the current quotients and remainder immediately when a cancellation gives \(f=0\). Equivalently guard the inner test and the remainder update by \(f\ne0\). In the proof stop at \(f_j=0\), or extend the sequence constantly with the zero residual. The general convergence assertion still allows infinitely many nonzero stages.
~~~~

**Evidence**

~~~~text
For \(m=1\) and \(f=h_1=1\) the first cancellation sets \(f=0\) exactly. The next leading term is undefined. The proof of Proposition~3.3 itself takes a nonzero remainder before forming its leading term.
~~~~

**Scope**  
Used in the resolution argument · PFF-APPROX

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode), OpenAI GPT-6.2 Astra at reasoning effort ultra, Google Gemini 4 Neon at extra high effort, Anthropic Claude Opus 5.5 at effort max.

[Source](../../SOURCES.md#src-e4b6e1a477a148) · CVT3

## RES-CVT4

**Documented** · missing hypothesis

Proposition~3.1, p.~4, inputs and (2); Algorithm~1, p.~5, inner divisibility test. Compare the definition of the leading term in \\S2.

*Version*  
arXiv:1901.09574v1, also the author-hosted ISSAC 2019 paper. \\url{https://arxiv.org/pdf/1901.09574v1}.

**Reading or claim**

~~~~text
The divisors \(h_1,\ldots,h_m\) are specified as elements of the Tate algebra, yet the statement and algorithm ask for their leading terms without excluding zero polynomials from the list.
~~~~

**Correction or proposal**

~~~~text
Discard every input polynomial equal to zero and assign it quotient zero. If all divisors disappear, return the original dividend as the remainder. For a zero dividend return zero quotients and remainder immediately.
~~~~

**Evidence**

~~~~text
For \(f=1\) and the single input \(h_1=0\), the test would ask if \(\operatorname{LT}(0)\) divides \(1\). Zero has no term with nonzero coefficient from which to select a leading term. This differs from a nonzero current dividend becoming zero during reduction.
~~~~

**Scope**  
Used in the resolution argument · PFF-APPROX

**Attribution**  
Reported or compared by OpenAI GPT-6.2 Astra at reasoning effort ultra. Review attributed to OpenAI GPT-6.2 Astra at reasoning effort ultra.

[Source](../../SOURCES.md#src-e4b6e1a477a148) · CVT4

## RES-CVT2

**Documented** · misprint

Proposition~3.1, proof after (2), pp.~4--5, choice of \\(i\_j\\) and the two quotient updates.

*Version*  
arXiv:1901.09574v1, also the author-hosted ISSAC 2019 paper. \\url{https://arxiv.org/pdf/1901.09574v1}.

**Reading or claim**

~~~~text
After selecting \(i_j\) with \(\operatorname{LT}(h_{i_j})\mid\operatorname{LT}(f_j)\), the formulas use \(h_i\) and its leading term with an unspecified \(i\).
~~~~

**Correction or proposal**

~~~~text
Set \(c=\operatorname{LT}(f_j)/\operatorname{LT}(h_{i_j})\), then \(f_{j+1}=f_j-ch_{i_j}\) and \(q_{i_j,j+1}=q_{i_j,j}+c\). Keep the other quotient entries and the remainder unchanged on this branch.
~~~~

**Evidence**

~~~~text
Only the selected divisor is known to divide the current leading term. To preserve the invariant one must subtract a multiple of the same divisor whose coefficient is incremented.
~~~~

**Scope**  
Used in the resolution argument · PFF-APPROX

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode), OpenAI GPT-6.2 Astra at reasoning effort ultra, Google Gemini 4 Neon at extra high effort, Anthropic Claude Opus 5.5 at effort max.

[Source](../../SOURCES.md#src-e4b6e1a477a148) · CVT2

## RES-CVT1

**Documented** · misprint

Proposition~3.1, proof, p.~4, invariant (2).

*Version*  
arXiv:1901.09574v1, also the author-hosted ISSAC 2019 paper. \\url{https://arxiv.org/pdf/1901.09574v1}.

**Reading or claim**

~~~~text
The last divisor term in the division invariant (2) is printed \(q_{m,j}h_j\).
~~~~

**Correction or proposal**

~~~~text
Write \(f=f_j+\sum_{i=1}^{m}q_{i,j}h_i+r_j\).
~~~~

**Evidence**

~~~~text
The first index of \(q_{m,j}\) selects the divisor and \(j\) counts the steps. There is no divisor \(h_j\) when \(j>m\).
~~~~

**Scope**  
Used in the resolution argument · PFF-APPROX

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode), OpenAI GPT-6.2 Astra at reasoning effort ultra, Google Gemini 4 Neon at extra high effort, Anthropic Claude Opus 5.5 at effort max.

[Source](../../SOURCES.md#src-e4b6e1a477a148) · CVT1
