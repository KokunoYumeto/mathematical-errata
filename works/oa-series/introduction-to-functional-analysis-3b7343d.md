# Introduction to Functional Analysis

Michael Müger

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## OA7-C7-2312-02

**Documented** · point-of-evaluation label

TheoremA.37 proof, final sentence before the proof square, p.173.

*Version*  
Müger, M. (2023). Introduction to Functional Analysis. Author lecture-note version11 September2023, Radboud University. · 2023 · Radboud University lecture notes · https://www.math.ru.nl/~mueger/functionalanalysis\_short.pdf

**Reading or claim**

~~~~text
The final displayed interval membership uses \(f_\varepsilon(a)\in(f(x)-\varepsilon,f(x)+\varepsilon)\) for every \(x\), although the preceding upper/lower bounds concern \(f_\varepsilon(x)\).
~~~~

**Correction or proposal**

~~~~text
Write \(f_\varepsilon(x)\in(f(x)-\varepsilon,f(x)+\varepsilon)\) for every \(x\). The already established upper estimate and the finite open cover giving the lower estimate yield this pointwise bound. Continuity and compactness make the supremum of \(|f-f_\varepsilon|\) attain its value; since every value is strictly below \(\varepsilon\), the required uniform estimate follows.
~~~~

**Evidence**

~~~~text
Even an exact approximant shows why the cross-point expression is wrong: take \(X=[0,1]\), \(f_\varepsilon=f\) with \(f(x)=x\), \(\varepsilon=1/4\), \(a=0\) and \(x=1\). Then \(f_\varepsilon(a)=0\notin(3/4,5/4)\). This tests the local evaluation formula, not a purported failure of the approximation theorem.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2312-02

## OA7-C7-2312-01

**Documented** · normalized-function label

TheoremA.37 proof, normalized two-point interpolation paragraph, p.173.

*Version*  
Müger, M. (2023). Introduction to Functional Analysis. Author lecture-note version11 September2023, Radboud University. · 2023 · Radboud University lecture notes · https://www.math.ru.nl/~mueger/functionalanalysis\_short.pdf

**Reading or claim**

~~~~text
After defining \(h_{a,b}(x)=(h(x)-h(a))/(h(b)-h(a))\), the text assigns the endpoint values \(h(a)=0\), \(h(b)=1\) to the original separating function. Those values belong to \(h_{a,b}\).
~~~~

**Correction or proposal**

~~~~text
Replace the two endpoint labels by \(h_{a,b}(a)=0\) and \(h_{a,b}(b)=1\). Then \(f_{a,b}=f(a)+(f(b)-f(a))h_{a,b}\) has the desired values \(f(a)\) and \(f(b)\). If the diagonal case is included in the subsequently indexed family, take \(f_{a,a}=f(a)1\).
~~~~

**Evidence**

~~~~text
Take \(X=[0,1]\), \(A=C(X,\mathbb R)\), \(a=0\), \(b=1\), and \(h(x)=2+x\). This satisfies the stated separating choice \(h(a)\ne h(b)\), but \(h(a)=2\) and \(h(b)=3\), whereas \(h_{a,b}(a)=0\) and \(h_{a,b}(b)=1\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2312-01
