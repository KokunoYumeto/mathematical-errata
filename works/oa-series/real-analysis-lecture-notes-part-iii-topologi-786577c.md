# Real Analysis lecture notes, Part III: Topological Spaces

Bruce K. Driver

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## OA7-C7-2310-01

**Documented** · real interval used for a complex-valued range

Proposition12.24, part4 converse, final continuity-at-infinity argument, p.172.

*Version*  
Driver, B. K. (2004). Real Analysis, Part III: Topological Spaces \[Math240A–C lecture notes, winter2004\]. University of California, San Diego. · 2004 · University of California, San Diego

**Reading or claim**

~~~~text
For complex-valued \(g\in C_0(X)\), the proof defines \(K=\{x:|g(x)|\ge\varepsilon\}\) and concludes \(g(X^*\setminus K)\subset(-\varepsilon,\varepsilon)\). The modulus condition only yields containment in the complex open disc.
~~~~

**Correction or proposal**

~~~~text
Replace the real interval by \(\{z\in\mathbb C:|z|<\varepsilon\}\). The defining level-set inequality gives precisely this inclusion, and these discs form the required neighborhood base at \(g(\infty)=0\). The original interval remains correct when the function is explicitly real-valued.
~~~~

**Evidence**

~~~~text
Take \(X=\mathbb R\) and \(g(t)=i\max(1-|t|,0)\), extended by \(g(\infty)=0\). This is continuous, has compact support and belongs to \(C_0(\mathbb R)\). For \(\varepsilon=1/2\), the displayed level set is \(K=[-1/2,1/2]\). Yet \(3/4\notin K\) and \(g(3/4)=i/4\notin(-1/2,1/2)\), although \(|g(3/4)|<1/2\). All source noncompact locally compact Hausdorff hypotheses hold.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2310-01
