# Une deuxième vue sur l’analyse complexe / A second glimpse at complex analysis

Raymond Mortini

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented

## OA7-C7-2253-01

**Documented** · false normalized bound under an explicitly unnormalized hypothesis

Lemma3.1(a), displayed inverse-norm bound, printedp.35.

*Version*  
Mortini, R. (2017, October19). Une deuxième vue sur l’analyse complexe / A second glimpse at complex analysis. University of Luxembourg reading course2017–18; extracts from the Mortini–Rupp book manuscript. · 19 October2017 · University of Luxembourg reading course2017–18; extracts from the Mortini–Rupp book manuscript

**Reading or claim**

~~~~text
The lemma expressly permits \(\|1\|>1\), but concludes \(\|f^{-1}\|\le(1-\|1-f\|)^{-1}\). The zeroth term of the Neumann series has norm \(\|1\|\), not necessarily one.
~~~~

**Correction or proposal**

~~~~text
With \(r=\|1-f\|<1\), replace the bound by \(\|f^{-1}\|\le\|1\|+r/(1-r)\). Indeed the zeroth series term contributes \(\|1\|\), and every positive power contributes at most \(r^n\). The convergence and both inverse equations in the printed proof remain valid. Alternatively, add the assumption \(\|1\|=1\) if the printed normalized bound is desired.
~~~~

**Evidence**

~~~~text
Take \(A=\mathbb C\) with the complete submultiplicative norm \(\|z\|=2|z|\), and take \(f=1\). Then \(\|1-f\|=0<1\), while \(\|f^{-1}\|=2\). The printed upper bound equals \(1\), so the assertion fails even in dimension one.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2253-01

## OA7-C7-2253-02

**Documented** · undefined variable replacing the quantified element

Lemma3.1(b), final proof line, printedp.35.

*Version*  
Mortini, R. (2017, October19). Une deuxième vue sur l’analyse complexe / A second glimpse at complex analysis. University of Luxembourg reading course2017–18; extracts from the Mortini–Rupp book manuscript. · 19 October2017 · University of Luxembourg reading course2017–18; extracts from the Mortini–Rupp book manuscript

**Reading or claim**

~~~~text
The lemma quantifies \(f\), but the proof of(b) ends with \(u=1+(u-1)=e^L\), without introducing a local \(u\).
~~~~

**Correction or proposal**

~~~~text
Replace both occurrences of \(u\) by \(f\): the application of Proposition3.2 gives \(f=1+(f-1)=e^L\). This is only a local variable-label correction.
~~~~

**Evidence**

~~~~text
The actual page states the condition \(\|1-f\|<1\), the conclusion \(f\in\exp A\), and the inverse argument entirely for \(f\). The final line switches to \(u\), so its displayed conclusion does not literally refer to the quantified element.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2253-02

## OA7-C7-2252-02

**Documented** · missing binomial normalization and reversed scalar difference

Lemma3.3 proof, the two displays after the definitions of the exponential partial sum and binomial power, printedp.37.

*Version*  
Mortini, R. (2017, October19). Une deuxième vue sur l’analyse complexe / A second glimpse at complex analysis. University of Luxembourg reading course2017–18; extracts from the Mortini–Rupp book manuscript. · 19 October2017 · University of Luxembourg reading course2017–18; extracts from the Mortini–Rupp book manuscript

**Reading or claim**

~~~~text
For \(S_N=\sum_{n=0}^Nf^n/n!\) and \(a_N=(1+f/N)^N\), the first display omits \(N^{-n}\) from the binomial coefficient. The following display then identifies a nonnegative norm bound with \((1+\|f\|/N)^N-\sum_{n=0}^N\|f\|^n/n!\), which has the opposite sign from the corrected difference.
~~~~

**Correction or proposal**

~~~~text
The correct coefficient is \(1/n!-\binom NnN^{-n}\), which is nonnegative for \(0\le n\le N\). Therefore \(\|S_N-a_N\|\le\sum_{n=0}^N\|f\|^n/n!-(1+\|f\|/N)^N\). The latter tends to zero: each fixed normalized binomial coefficient tends to \(1/n!\), is bounded above by it, and the remaining exponential-series tail is arbitrarily small. The zeroth coefficient difference is zero, so this repair does not assume \(\|1\|=1\). Together with \(S_N\to e^f\), it proves the stated exponential limit.
~~~~

**Evidence**

~~~~text
Use the scalar algebra with its usual norm, \(N=2\) and \(f=1\). The actual difference is \(S_2-a_2=5/2-9/4=1/4\). The printed coefficient sum is \((1-1)+(1-2)+(1/2-1)=-3/2\), so the first equality fails. The printed final scalar quantity is \(9/4-5/2=-1/4\); it cannot bound the nonnegative norm \(1/4\). The actual page image, not just extraction, contains these expressions.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2252-02
