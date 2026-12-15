# Milne, \\emph{Class Field Theory} \\cite{AnalyticMilneCFT2020}

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## T3B-sf-milne-gauss-seven

**Documented** · False statement (the displayed point-count equality, refuted at seven).

Printed p.~263, physical PDF p.~272, paragraph &#96;&#96;A theorem of Gauss''

*Version*  
Version~4.03, 6 August 2020; SHA-256 \\nolinkurl{50d79af78250a9f1117ad9d337e0b231704a533fc707966ed1bfa52e13d498f5}

**Reading or claim**

~~~~text
The source prints \(N_p=A\) for the displayed smooth projective Fermat cubic, under \(4p=A^2+27B^2\) and \(A\equiv1\pmod3\).
~~~~

**Correction or proposal**

~~~~text
The corrected assertion established by this finite argument is precisely \(\#E(\mathbb F_7)=9\). No universal replacement point-count formula is certified by this finding.
~~~~

**Evidence**

~~~~text
\begin{counterexample}[The projective Fermat cubic at seven]\label{ce:source-milne-gauss-seven} For \(E:X^3+Y^3+Z^3=0\) over \(\mathbb F_7\), one has \(\#E(\mathbb F_7)=9\), whereas the source\textquotesingle s displayed rule gives \(A=1\). \end{counterexample} \sourcecredit{The point-count display is in \citet[p.~263]{AnalyticMilneCFT2020}; the complete finite counterexample is the inherited C5 root note.} \begin{proof}\label{proof:source-milne-gauss-seven} Put $p=7$. The equation $28=A^2+27B^2$ forces $B=\pm1$ and $A=\pm1$; the congruence fixes $A=1$. The alternative $B=0$ would require $A^2=28$, and $|B|\ge2$ is impossible. Nevertheless the smooth projective curve \[ E:\quad X^3+Y^3+Z^3=0 \] has exactly nine points over $\mathbf F_7$. Indeed, the cubes in $\mathbf F_7$ are $0,1,-1$, with respectively one, three and three preimages. In the chart $Z=1$, the equation is $x^3+y^3=-1$. Only $(x^3,y^3)=(0,-1),(-1,0)$ occur, giving six affine points. At infinity $Y$ is nonzero, and setting $Y=1$ gives $X^3=-1$, hence three further points. These charts are disjoint and exhaustive. Smoothness follows because the three partial derivatives $3X^2,3Y^2,3Z^2$ cannot vanish at a projective point in characteristic seven. Thus $N_7=9$, whereas the displayed $N_p=A$ would give one. \end{proof}
~~~~

**Scope**  
What still holds: The Gauss paragraph is not an input to any of the three results in the current analytic chapter. Its class-field, character and induction interfaces remain unchanged.

**Attribution**  
Its verdict covers precisely the complete finite counterexample and withholds a universal replacement formula. The later closure comparison retained this scope. The record points to check records of the run that this catalogue does not reproduce. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-b177ec7b6f52ee) · sf:milne-gauss-seven
