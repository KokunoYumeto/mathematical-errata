# Foster Tom, UBC NSERC report 2015

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented

## AIR-f084-tomzero

**Documented** · Implicit convention

Lemma 0.2 p. 2

*Version*  
Foster Tom, UBC NSERC report 2015

**Reading or claim**

~~~~text
The definition of \(P\) quantifies over \(t\) without restating the exclusion of zero.
~~~~

**Correction or proposal**

~~~~text
Carry the opening nonzero convention throughout. The open-cover argument applies.
~~~~

**Evidence**

~~~~text
If zero is allowed then every point of \(E\) is in \(P\).
~~~~

**Attribution**  
Check recorded: Writer compared p. 1 and p. 2. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f084:tomzero

## AIR-f084-threshold

**Documented** · False as stated

Lemma 0.4 p. 2

*Version*  
Foster Tom, UBC NSERC report 2015

**Reading or claim**

~~~~text
For \(N_n=O(\log(n\log n))\) almost every point has \(a_n>N_n\) infinitely often.
~~~~

**Correction or proposal**

~~~~text
Use divergence of \(\sum_n2^{-\lfloor N_n\rfloor}\), necessary and sufficient by independent cylinder lengths and Borel–Cantelli. See f084:digits. Lemma 0.2 is independent of this threshold.
~~~~

**Evidence**

~~~~text
For \(N_n=2\log_2 n\) the exceedance probabilities are at most \(2/n^2\), so almost every point has finitely many exceedances.
~~~~

**Attribution**  
Check recorded: Writer checked the PDF, cylinder probabilities and both regimes. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f084:threshold

## AIR-f084-tomwidth

**Documented** · Wrong sign

Theorem 2 proof p. 1

*Version*  
Foster Tom, UBC NSERC report 2015

**Reading or claim**

~~~~text
The cell width is below \(\alpha\min_{i<k}(a_{i+1}-a_i)\).
~~~~

**Correction or proposal**

~~~~text
Reverse the difference. There is no separation constraint for one point. Theorem 2 stands.
~~~~

**Evidence**

~~~~text
For decreasing positive terms and \(\alpha>0\) the right side is negative.
~~~~

**Attribution**  
Check recorded: Writer checked the displayed PDF and sign. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f084:tomwidth
