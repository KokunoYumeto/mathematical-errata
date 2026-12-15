# Goldman, W. M. (2021, December 11). Geometric structures on manifolds \[Author draft\]. University of Maryland.

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

4 documented

## PDE10-S10_FO221_GOLDMAN_04

**Documented** · bounded source hypothesis, formula or proof-comparison correction

AppendixD, ExerciseD.2.5 final displayedformula, printed349 / physical359

*Version*  
06

**Reading or claim**

~~~~text
For \(f=1_{\{0\}}\) on \(\mathbb R\), \(h_n(x)=\max(1-nx,0)\), with support \([-1/n,1/n]\).
~~~~

**Correction or proposal**

~~~~text
Insert the absolute value: \(h_n(x)=\max(1-n|x|,0)\) for \(n>0\).
~~~~

**Evidence**

~~~~text
The supremum in the actual definition is \(\max(1-n|x|,0)\). At \(x=-2/n\), the printed expression equals \(3\), whereas the defining supremum is \(0\); it also contradicts the stated support.
~~~~

**Scope**  
What still holds: The bounded-above approximation theorem remains valid; the individual claim is restricted or its displayed formula repaired exactly as stated.

**Attribution**  
Exact final claim, evidence and repair are independently checked and hash-bound. Locator-only disclosures and precise-definition revisions are retained in the evidence chronology. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_FO221\_GOLDMAN\_04

## PDE10-S10_FO221_GOLDMAN_02

**Documented** · bounded source hypothesis, formula or proof-comparison correction

AppendixD, LemmaD.2.2 proof, printed348 / physical358

*Version*  
06

**Reading or claim**

~~~~text
\(m<n\) implies \(f(p)-m d(p,x)\le f(p)-n d(p,x)\).
~~~~

**Correction or proposal**

~~~~text
Replace the printed \(\le\) by \(\ge\). Taking suprema then proves the correctly stated \(h_m\ge h_n\).
~~~~

**Evidence**

~~~~text
For \(d(p,x)>0\), the difference of the left and right sides is \((n-m)d(p,x)>0\).
~~~~

**Scope**  
What still holds: The bounded-above approximation theorem remains valid; the individual claim is restricted or its displayed formula repaired exactly as stated.

**Attribution**  
Exact final claim, evidence and repair are independently checked and hash-bound. Locator-only disclosures and precise-definition revisions are retained in the evidence chronology. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_FO221\_GOLDMAN\_02

## PDE10-S10_FO221_GOLDMAN_03

**Documented** · bounded source hypothesis, formula or proof-comparison correction

AppendixD, PropositionD.2.4 proof after(111), printed349 / physical359

*Version*  
06

**Reading or claim**

~~~~text
If \(d(x,y)<\delta\), then \(f(y)-n d(y,x)<f(y)<f(x)+\varepsilon\).
~~~~

**Correction or proposal**

~~~~text
Use \(f(y)-n d(y,x)\le f(y)<f(x)+\varepsilon\). The final strict estimate and theorem remain valid.
~~~~

**Evidence**

~~~~text
At \(y=x\), the first two expressions are equal, so the first strict inequality fails.
~~~~

**Scope**  
What still holds: The bounded-above approximation theorem remains valid; the individual claim is restricted or its displayed formula repaired exactly as stated.

**Attribution**  
Exact final claim, evidence and repair are independently checked and hash-bound. Locator-only disclosures and precise-definition revisions are retained in the evidence chronology. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_FO221\_GOLDMAN\_03

## PDE10-S10_FO221_GOLDMAN_01

**Documented** · bounded source hypothesis, formula or proof-comparison correction

AppendixD, printed347–348, physical357–358; assumptions immediately before PropositionD.2.1 and the proposition

*Version*  
06

**Reading or claim**

~~~~text
For an arbitrary real function \(f:X\to\mathbb R\), the supremum \(h_n(x)=\sup_{p\in X}(f(p)-n d(p,x))\) defines a real-valued \(n\)-Lipschitz function.
~~~~

**Correction or proposal**

~~~~text
Assume \(f\) bounded above, as in the later PropositionD.2.4, or explicitly assume finiteness of \(h_n\) at one point; the triangle-inequality proof then gives finiteness everywhere and the stated Lipschitz bound.
~~~~

**Evidence**

~~~~text
Take \(X=\mathbb R\), \(f(p)=p^2\). For every finite \(n\ge0\), \(h_n(x)=+\infty\) at every \(x\), since the quadratic term dominates the linear penalty. The displayed real target and subtraction of supremum values are not valid.
~~~~

**Scope**  
What still holds: The bounded-above approximation theorem remains valid; the individual claim is restricted or its displayed formula repaired exactly as stated.

**Attribution**  
Exact final claim, evidence and repair are independently checked and hash-bound. Locator-only disclosures and precise-definition revisions are retained in the evidence chronology. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_FO221\_GOLDMAN\_01
