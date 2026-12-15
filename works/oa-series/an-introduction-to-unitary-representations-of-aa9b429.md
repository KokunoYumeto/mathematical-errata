# An Introduction to Unitary Representations of Lie Groups

Karl-Hermann Neeb

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## OA7-C7-2252-01

**Documented** · missing zeroth-power hypothesis in a local power estimate

Proposition7.1.5 proof, assumption(7.2) on p.172 and the immediately following estimate at the top of p.173.

*Version*  
Neeb, K.-H. (2010, June2). An Introduction to Unitary Representations of Lie Groups. Author lecture notes. · 2010 · Author lecture notes, 2 June 2010 · https://www.math.fau.de/wp-content/uploads/2024/01/rep.pdf

**Reading or claim**

~~~~text
The source assumes \(\|A^j\|,\|B^j\|\le C\) only for \(1\le j\le k\), then concludes \(\|A^k-B^k\|\le kC^2\|A-B\|\). The telescoping sum also contains zeroth powers, which those hypotheses do not bound.
~~~~

**Correction or proposal**

~~~~text
Require \(0\le j\le k\), or replace \(C\) in the conclusion by \(C_0=\max(C,\|1\|)\). Then every factor in \(\sum_{j=0}^{k-1}A^j(A-B)B^{k-1-j}\) has the claimed bound, so \(\|A^k-B^k\|\le kC_0^2\|A-B\|\). The later normalized applications have constants at least one, so this local repair does not refute either product formula.
~~~~

**Evidence**

~~~~text
In the scalar Banach algebra with its usual norm, take \(k=1\), \(A=1/2\), \(B=0\), \(C=1/2\). Every stated positive-power hypothesis holds, but the conclusion is \(1/2\le1/8\), which is false. Both the premise on172 and the estimate on173 were personally checked in the actual page images.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2252-01
