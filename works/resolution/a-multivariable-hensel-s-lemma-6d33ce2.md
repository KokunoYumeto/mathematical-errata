# A multivariable Hensel's lemma

Keith Conrad

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## RES-KHE1

**Documented** · misprint

Theorem~3.3, uniqueness, pp.~7--8, between (3.16) and (3.17); compare (3.18).

*Version*  
Author-hosted, eleven-page PDF. \\url{https://kconrad.math.uconn.edu/blurbs/gradnumthy/multivarhensel.pdf}.

**Reading or claim**

~~~~text
After \(h=J_f(a)v\), the proof replaces \(J_f(a)I\) by \(Df(\alpha)\operatorname{adj}(Df(\alpha))\), having proved equality of the absolute values of the two Jacobians.
~~~~

**Correction or proposal**

~~~~text
Multiply the right side of (3.17) by \(J_f(a)/J_f(\alpha)\). Equivalently start with \(h=J_f(\alpha)v\). The factor has norm one and (3.18) still forces \(v=0\).
~~~~

**Evidence**

~~~~text
For \(f=X^2-1\), \(a=4\), \(\alpha=1\) over \(\mathbf Q_3\), \(|f(4)|_3=1/3<|8|_3^2\), while \(J_f(a)=8\) and \(J_f(\alpha)=2\). Put \(A=Df(\alpha)\), and let \(Q\) be the vector of the negative quadratic remainders after the substitution. Equation (3.16) gives \(Av=J_f(a)Q\). Multiplying by the adjugate gives \(J_f(\alpha)v=J_f(a)\operatorname{adj}(A)Q\).
~~~~

**Scope**  
Used in the resolution argument · eq:pd-final-gauss

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode), OpenAI GPT-6.2 Astra at reasoning effort ultra, Google Gemini 4 Neon at extra high effort.

[Source](../../SOURCES.md#src-e4b6e1a477a148) · KHE1
