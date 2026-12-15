# Introduction to Functional Analysis

Michael Müger

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

6 documented

## OA7-C7-2309-01

**Documented** · missing algebra restriction in a local proof choice

CorollaryA.39 proof, choice of a function separating two points, p.174.

*Version*  
Müger, M. (2023). Introduction to Functional Analysis. Author lecture-note version11 September2023, Radboud University. · 2023 · Radboud University lecture notes · https://www.math.ru.nl/~mueger/functionalanalysis\_short.pdf

**Reading or claim**

~~~~text
The proof chooses a separating function only in \(C(X,\mathbb C)\), then asserts that its real part and the real part of its imaginary multiple lie in \(B=A\cap C(X,\mathbb R)\). That membership requires the chosen function to belong to \(A\).
~~~~

**Correction or proposal**

~~~~text
Choose \(f\in A\) with \(f(x)\ne f(y)\), using the actual point-separation hypothesis. Self-adjointness gives \(\operatorname{Re}f=(f+\overline f)/2\in B\) and \(\operatorname{Im}f=(f-\overline f)/(2i)\in B\). At least one of these separates the two points. The real Stone–Weierstrass theorem then applies to \(B\), and \(A=B+iB\) gives the complex result.
~~~~

**Evidence**

~~~~text
Let \(X=[0,1]\) and let \(A\) be the restrictions of complex polynomials. This is a unital self-adjoint algebra separating points. The permitted larger-space choice \(f(x)=e^x\) separates \(0\) and \(1\), but \(\operatorname{Re}f=e^x\notin A\): a polynomial has some identically zero derivative, whereas every derivative of \(e^x\) is nonzero. Thus choosing in the whole continuous-function space alone does not justify the asserted membership in \(B\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2309-01

## OA7-C7-2309-02

**Documented** · confusion between the full unital function space and its zero-evaluation ideal

CorollaryA.41 proof, final unital-closure and restriction argument, p.174.

*Version*  
Müger, M. (2023). Introduction to Functional Analysis. Author lecture-note version11 September2023, Radboud University. · 2023 · Radboud University lecture notes · https://www.math.ru.nl/~mueger/functionalanalysis\_short.pdf

**Reading or claim**

~~~~text
After adjoining constants to the zero extensions of \(A\), the proof concludes that restricting the resulting full continuous-function space to \(X\) yields \(C_0(X,\mathbb R)\). The displayed extension and closure formulas also lose the \(\infty\) domain subscript locally. Even after those domain labels are restored, the full-space restriction equality is false for noncompact \(X\).
~~~~

**Correction or proposal**

~~~~text
Keep the functions on \(X_\infty\) and conclude \(\overline B=C(X_\infty,\mathbb R)\) from real Stone–Weierstrass. For \(g\in C_0(X,\mathbb R)\), its zero extension lies in \(I_\infty=\ker\operatorname{ev}_\infty\). Given \(\varepsilon>0\), choose \(f\in A\), \(c\in\mathbb R\) with \(\|\widetilde g-(\widetilde f+c1)\|_\infty<\varepsilon/2\). Evaluation at infinity gives \(|c|<\varepsilon/2\), so \(\|g-f\|_\infty<\varepsilon\). Thus \(\overline A=C_0(X,\mathbb R)\), using the zero-evaluation ideal rather than restricting the entire unital function space.
~~~~

**Evidence**

~~~~text
Take \(X=\mathbb R\) and \(A=C_0(\mathbb R,\mathbb R)\). This algebra separates points and vanishes at no point; for example shifted Gaussian functions give both properties. Its unital extension \(B=\widetilde A+\mathbb R1\) contains the constant function \(1\). Restricting that function to \(\mathbb R\) gives the constant \(1\), whose level set at \(1/2\) is the noncompact whole real line. Hence that restriction is not in \(C_0(\mathbb R,\mathbb R)\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2309-02

## OA7-C7-2313-01

**Documented** · extra complement in the singleton-complement identity

Immediately after DefinitionA.27, the proof that Hausdorff implies T1, p.170.

*Version*  
Müger, M. (2023, September11). Introduction to Functional Analysis \[Author lecture notes\]. Radboud University. · 2023 · Radboud University lecture notes · https://www.math.ru.nl/~mueger/functionalanalysis\_short.pdf

**Reading or claim**

~~~~text
After choosing open \(U_y\) with \(y\in U_y\) and \(x\notin U_y\) for each \(y\ne x\), the source identifies \(X\setminus\{x\}\) with \(X\setminus\bigcup_{y\ne x}U_y\). The union itself equals the singleton complement; its complement is \(\{x\}\).
~~~~

**Correction or proposal**

~~~~text
Write \(X\setminus\{x\}=\bigcup_{y\ne x}U_y\). Every point different from \(x\) lies in its chosen open set, and no chosen set contains \(x\). The union is open, proving that \(\{x\}\) is closed. For a singleton space the empty union gives the same correct identity.
~~~~

**Evidence**

~~~~text
Use the discrete two-point Hausdorff space \(X=\{x,y\}\) and choose \(U_y=\{y\}\). Then \(X\setminus\{x\}=\{y\}\), whereas \(X\setminus\bigcup_{y\ne x}U_y=\{x\}\). Thus the displayed equality fails under all stated hypotheses.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2313-01

## OA7-C7-2313-02

**Documented** · false converse in an auxiliary countability equivalence

RemarkA.49(1), the asserted equivalence between hemicompactness and second countability for locally compact Hausdorff spaces, p.177.

*Version*  
Müger, M. (2023, September11). Introduction to Functional Analysis \[Author lecture notes\]. Radboud University. · 2023 · Radboud University lecture notes · https://www.math.ru.nl/~mueger/functionalanalysis\_short.pdf

**Reading or claim**

~~~~text
The source asserts that hemicompactness is equivalent to second countability for a locally compact Hausdorff space. Under the displayed definition of hemicompactness, every compact space is hemicompact, while compact Hausdorff spaces need not be second countable.
~~~~

**Correction or proposal**

~~~~text
Retain only the direction needed there: a second-countable locally compact Hausdorff space is hemicompact. Choose a countable subcover \((V_n)\) of relatively compact open neighborhoods, using the countable base, and put \(K_n=\bigcup_{j\le n}\overline{V_j}\). These sets are compact; every compact subset has a finite subcover by the \(V_n\), hence lies in some \(K_n\). In the surrounding argument, the corresponding neighborhoods of the added point together with a countable base for \(X\) give second countability of its added-point extension. The converse between second countability of that extension and of \(X\) follows by restriction, without asserting a hemicompactness converse.
~~~~

**Evidence**

~~~~text
Let \(D\) be an uncountable discrete set and let \(X=D\cup\{\infty\}\), where points of \(D\) are isolated and the neighborhoods of \(\infty\) have finite complements. Any open cover has a member containing \(\infty\), leaving only finitely many isolated points to cover; hence \(X\) is compact. It is Hausdorff: isolate two points in \(D\), and separate \(d\) from \(\infty\) by \(\{d\}\) and \(X\setminus\{d\}\). It is therefore locally compact Hausdorff. The sequence \(K_n=X\) witnesses hemicompactness. However, every base must contain each singleton \(\{d\}\), so no countable base exists.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2313-02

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
