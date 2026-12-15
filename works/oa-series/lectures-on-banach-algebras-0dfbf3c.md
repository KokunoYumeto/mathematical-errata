# Lectures on Banach Algebras

Michael E. Taylor

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## OA7-C7-2264-01

**Documented** · reversed modulus condition for a geometric series

AppendixB, the validity condition immediately following the geometric expansion(B.13), printed p.34.

*Version*  
Michael E. Taylor. (Undated inspected author edition). Lectures on Banach Algebras. Author lecture notes,55pages. · Undated inspected author edition · Author lecture notes,55pages · https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/banalg.pdf

**Reading or claim**

~~~~text
The source expands \((z-\zeta)^{-1}=\sum_{k\ge0}\zeta^kz^{-k-1}\), then says the expansion is valid for \(|z|<|\zeta|\). The series requires the reverse strict inequality.
~~~~

**Correction or proposal**

~~~~text
Use \(|\zeta|<|z|\). Then \(|\zeta/z|<1\) and \((z-\zeta)^{-1}=z^{-1}(1-\zeta/z)^{-1}\) is the stated convergent geometric series. The surrounding contour argument already has \(|\zeta|<S=|z|\); its uniform geometric bound justifies the following termwise integration and coefficient formula.
~~~~

**Evidence**

~~~~text
With \(z=1\) and \(\zeta=2\), the printed local condition holds and the left side is \(-1\), but the terms of the displayed series are \(2^k\) and do not tend to zero. Thus that stated validity condition fails.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2264-01

## OA7-C7-2262-01

**Documented** · closed endpoint asserted in an open Neumann radius

Section1, prose immediately after factorization(1.6), printed p.2.

*Version*  
Michael E. Taylor. (Undated inspected author edition). Lectures on Banach Algebras. Author lecture notes,55pages. · Undated inspected author edition · Author lecture notes,55pages · https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/banalg.pdf

**Reading or claim**

~~~~text
The source says that \(\zeta-x\) is invertible as long as \(|\zeta-\zeta_0|\le1/\|R_{\zeta_0}\|\). The Neumann condition used to justify it only guarantees the strict inequality.
~~~~

**Correction or proposal**

~~~~text
Replace \(\le\) by \(<\). The factorization \(\zeta-x=(\zeta_0-x)(I+(\zeta-\zeta_0)R_{\zeta_0})\) then has second factor invertible by the preceding geometric-series criterion because \(\|(\zeta-\zeta_0)R_{\zeta_0}\|<1\). This proves the claimed openness and local holomorphy.
~~~~

**Evidence**

~~~~text
Take the scalar algebra, \(x=0\), \(\zeta_0=1\), \(\zeta=0\). Then \(R_{\zeta_0}=1\) and \(|\zeta-\zeta_0|=1=1/\|R_{\zeta_0}\|\), but \(\zeta-x=0\) is not invertible.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2262-01
