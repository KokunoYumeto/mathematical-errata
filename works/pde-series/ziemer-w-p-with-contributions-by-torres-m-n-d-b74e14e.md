# Ziemer, W. P., with contributions by Torres, M. (n.d.). Modern real analysis (author manuscript).

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented

## PDE9-S9_FO221_MRA_02

**Documented** · Mismatched bound index

Printed154 / physical162, Fatou Lemma154.2 proof, partition union.

*Version*  
06

**Reading or claim**

~~~~text
The union runs over \(k\) while the displayed set remains \(A_j\).
~~~~

**Correction or proposal**

~~~~text
Write \(X=\bigcup_{j\geq1}A_j\).
~~~~

**Evidence**

~~~~text
The adjacent simple-function sum uses the partition \((A_j)_{j\geq1}\). A union over an unused index leaves the displayed set unchanged rather than recovering the partition.
~~~~

**Scope**  
What still holds: The Fatou theorem and the partition argument survive this dummy-index repair.

**Attribution**  
The separate evidence records distinguish independent discoveries from later corroborations and preserve rejected readings. No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FO221\_MRA\_02

## PDE9-S9_FO221_MRA_03

**Documented** · False zero-level exhaustion

Printed155 / physical163, the opening continuation of the Fatou proof.

*Version*  
06

**Reading or claim**

~~~~text
For \(B_{j,k}=A_j\cap\{g_k>t a_j\}\), the proof asserts \(\bigcup_kB_{j,k}=A_j\) for every coefficient, including zero.
~~~~

**Correction or proposal**

~~~~text
Discard the zero-coefficient levels, which contribute nothing to the weighted integral. For positive coefficients use exhaustion modulo the allowed null set. Alternatively assign the zero-level sets directly.
~~~~

**Evidence**

~~~~text
On a nonempty zero-level set with \(a_j=0\) and \(g_k=0\), all the sets \(B_{j,k}\) are empty. Even for positive coefficients, the allowed almost-everywhere lower bound permits a null exceptional set in the exhaustion.
~~~~

**Scope**  
What still holds: The weighted Fatou conclusion and the following monotone convergence theorem remain correct.

**Attribution**  
The separate evidence records distinguish independent discoveries from later corroborations and preserve rejected readings. No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FO221\_MRA\_03

## PDE9-S9_FO221_MRA_01

**Documented** · Infinite-endpoint proof gap

Printed62–65 / physical70–73, Definition62.0 and proof of Theorem63.2(iv).

*Version*  
06

**Reading or claim**

~~~~text
The standing nonnegative lower-semicontinuous function can take \(+\infty\), but the proof uses \(f(x)+1<\infty\) to justify the real Lipschitz infimal approximants.
~~~~

**Correction or proposal**

~~~~text
Use \(\min\{k,\inf_y(f(y)+k\rho(x,y))\}\), and treat infinite target values by the same lower-semicontinuity comparison. Equivalently truncate the target before taking its infimal envelope.
~~~~

**Evidence**

~~~~text
For \(f\equiv+\infty\), the untruncated expression \(\inf_y(f(y)+k\rho(x,y))\) is identically infinite, so it is not the asserted real Lipschitz approximation.
~~~~

**Scope**  
What still holds: The approximation theorem is true; the printed proof needs the allowed endpoint handled. This is not a false theorem allegation.

**Attribution**  
The separate evidence records distinguish independent discoveries from later corroborations and preserve rejected readings. No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FO221\_MRA\_01
