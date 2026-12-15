# Valued Fields

Antonio Jos\\'e Engler and Alexander Prestel

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented

## RES-EPR1

**Documented** · misprint

Chapter~3, Theorem~3.3.5, p.~76, proof (a), p.~77, both ranges for the filtration quotients.

*Version*  
Springer Monographs in Mathematics, 2005. \\url{https://doi.org/10.1007/3-540-30035-X}.

**Reading or claim**

~~~~text
The stated index ranges \(1\le j\le e_i-1\) and \(1\le j\le e_i\) omit the residue quotient in the filtration of \(\mathcal O_i/\pi\mathcal O_i\).
~~~~

**Correction or proposal**

~~~~text
Use \(0\le j<e_i\) for both ranges. Multiplication by a local uniformizer to the power \(j\) identifies each quotient with the residue field of degree \(f_i\), giving dimension \(e_if_i\).
~~~~

**Evidence**

~~~~text
If \(e_i=1\), the full quotient is the residue field and the first range is empty. Generally \(\mathfrak m_i^{e_i}=\pi\mathcal O_i\). The successive quotients \(\mathfrak m_i^j/\mathfrak m_i^{j+1}\) contributing before this last ideal are indexed from zero.
~~~~

**Scope**  
Used in the resolution argument · cor:c5-ep-basis

**Attribution**  
Reported or compared by Google Gemini 4 Neon at extra high effort. Review attributed to OpenAI GPT-6.2 Astra at reasoning effort ultra, Google Gemini 4 Neon at extra high effort.

[Source](../../SOURCES.md#src-e4b6e1a477a148) · EPR1

## RES-EPR2

**Documented** · gap in a proof

Theorem~3.3.5, proof (b), p.~77, citation of Theorem~3.2.7(3), p.~64.

*Version*  
Springer Monographs in Mathematics, 2005. \\url{https://doi.org/10.1007/3-540-30035-X}.

**Reading or claim**

~~~~text
The cited simultaneous approximation modulo the maximal ideals is used to get surjectivity modulo \(\pi\mathcal O_i\) at all prolongations.
~~~~

**Correction or proposal**

~~~~text
Put \(R=\bigcap_i\mathcal O_i\) and \(P_i=R\cap\mathfrak m_i\). The distinct \(P_i\) are maximal and \(R_{P_i}=\mathcal O_i\), by the localization results at pp.~64, 67--68. Since \(R/P_i^{e_i}\) is local, localization identifies it with \(\mathcal O_i/\mathfrak m_i^{e_i}\). The ideals \(P_i^{e_i}\) are pairwise comaximal. The Chinese remainder theorem now gives the required surjection.
~~~~

**Evidence**

~~~~text
Theorem~3.2.7(3) prescribes residues modulo \(\mathfrak m_i\); for \(e_i>1\) the needed congruence is modulo the smaller ideal \(\mathfrak m_i^{e_i}=\pi\mathcal O_i\).
~~~~

**Scope**  
Used in the resolution argument · cor:c5-ep-basis

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode), OpenAI GPT-6.2 Astra at reasoning effort ultra, Google Gemini 4 Neon at extra high effort, Anthropic Claude Opus 5.5 at effort max.

[Source](../../SOURCES.md#src-e4b6e1a477a148) · EPR2

## RES-EPR3

**Documented** · misprint

Theorem~3.3.5, proof (c), pp.~77--78, definition of \\(\\eta\\) in the final denominator argument.

*Version*  
Springer Monographs in Mathematics, 2005. \\url{https://doi.org/10.1007/3-540-30035-X}.

**Reading or claim**

~~~~text
If no coefficient exponent is negative, the printed choice is \(\eta=1\); the proof then asserts \(y\pi^{-\eta}\in R\).
~~~~

**Correction or proposal**

~~~~text
Take \(\eta=\min(\{0\}\cup\{v(a_j):a_j\ne0\})\), with \(v(\pi)=1\). Then \(v(a_j)-j\eta\ge0\), giving a monic integral equation for \(y\pi^{-\eta}\). Zero coefficients impose no bound.
~~~~

**Evidence**

~~~~text
For \(y=1\), the polynomial \(X-1\) has unit constant term, while \(1/\pi\) is outside the valuation ring. For a nonzero coefficient \(a_j\) of \(X^{r-j}\), the corresponding coefficient after scaling is \(a_j\pi^{-j\eta}\).
~~~~

**Scope**  
Used in the resolution argument · cor:c5-ep-basis

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode), OpenAI GPT-6.2 Astra at reasoning effort ultra, Google Gemini 4 Neon at extra high effort, Anthropic Claude Opus 5.5 at effort max.

[Source](../../SOURCES.md#src-e4b6e1a477a148) · EPR3
