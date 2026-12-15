# Real Analysis

Armin Rainer

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## OA7-C7-2172-01

**Documented** · missing zero-boundary qualification in a negative-power normalization

Section7.3, Lemma7.7 and its complete proof, printed p.73 (PDF77), first normalization and final limit display.

*Version*  
Rainer, A. (n.d.). Real Analysis. Author-hosted lecture notes; the preface identifies Vienna courses in spring2014 and2016. · n.d.; lecture notes for Vienna courses in spring 2014 and 2016

**Reading or claim**

~~~~text
The statement permits zero boundary bounds, but the proof defines \(f_\varepsilon(z)=f(z)M_0^{z-1}M_1^{-z}e^{\varepsilon z(z-1)}\) without first assuming \(M_0,M_1>0\) or supplying a positive-constant limit.
~~~~

**Correction or proposal**

~~~~text
First prove the displayed argument for positive constants. For general \(M_0,M_1\ge0\), apply it with \(M_0+\delta\) and \(M_1+\delta\), \(\delta>0\), then let \(\delta\downarrow0\). At \(0<t<1\), both powers in \((M_0+\delta)^{1-t}(M_1+\delta)^t\) are positive, so the limit gives the claimed zero value if either bound vanishes. This is a boundary-case completion of a valid theorem. Rudin explicitly assigns the zero case as an exercise and is not alleged to have this same omission.
~~~~

**Evidence**

~~~~text
The admissible choice \(f\equiv0\), \(M_0=0\), \(M_1=1\) makes \(M_0^{z-1}\) undefined, for example at \(z=1/2\). The source image confirms both the unrestricted statement and the negative powers. This does not refute the three-lines conclusion.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2172-01
