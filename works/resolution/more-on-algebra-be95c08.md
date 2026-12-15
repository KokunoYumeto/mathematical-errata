# More on Algebra

The Stacks Project Authors

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## RES-ST1

**Documented** · misprint

Lemma 15.47.2, Tag 07P2, pp. 117–118, proof at the foot of p. 117.

*Version*  
PDF version ed88ff78, also online 12 December 2026

**Reading or claim**

~~~~text
For \(x\in K\setminus L\) with \(x^p\in L\), the proof writes \(L(x)\cong L[z]/(z^p-x)\).
~~~~

**Correction or proposal**

~~~~text
Use \(z^p-x^p\). Any proper nonconstant monic factor is \((z-x)^j\) over an algebraic closure with \(0<j<p\). Its next coefficient \(-jx\) cannot lie in \(L\). Thus the degree is \(p\), proving the enlargement step and retaining the basis criterion.
~~~~

**Evidence**

~~~~text
The coefficient \(x\) is outside \(L\). The expression does not define a polynomial over the specified field. Substituting \(x\) gives \(x^p-x\ne0\), since all roots of \(T^p-T\) belong to the prime field.
~~~~

**Scope**  
Used in the resolution argument · PFF-SIMPLE-RADICIAL-FIBRATION

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode), Google Gemini 4 Neon at extra high effort.

[Source](../../SOURCES.md#src-e4b6e1a477a148) · ST1
