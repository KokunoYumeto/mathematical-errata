# Robert M. Gray, Entropy and Information Theory

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

10 documented

## VPG-SF-GRAY-CYLINDER-CONTINUITY

**Documented** · limiting probability omitted

Corollary2.4.1 proof, p32

*Version*  
First edition corrected3June2023; SHA5fc7ad80687862802fd354f4bba7cbb07ed7d1212d7f4b0a0e86621a72441410

**Reading or claim**

~~~~text
d(m_j,m)\to0\Longrightarrow m_j(C)\to0\quad\text{for all thin cylinders }C.
~~~~

**Correction or proposal**

~~~~text
m_j(C)-m(C)\to0.
~~~~

**Evidence**

~~~~text
m_j=m\text{ a fair-coin product law},\quad C=\{X_0=0\}:\quad m_j(C)=1/2.
~~~~

**Scope**  
What still holds: Finite-block entropy continuity and upper semicontinuity follow from the corrected convergence.

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-88dc6fa88727aa) · SF-GRAY-CYLINDER-CONTINUITY

## VPG-SF-GRAY-ALPHABET-FACTOR

**Documented** · false factor deletion

Lemma2.3.6 proof, p29

*Version*  
First edition corrected3June2023; SHA5fc7ad80687862802fd354f4bba7cbb07ed7d1212d7f4b0a0e86621a72441410

**Reading or claim**

~~~~text
(r+1)e^{-nr}\|A\|^n\le(r+1)e^{-nr}.
~~~~

**Correction or proposal**

~~~~text
\text{Retain }\|A\|^n\text{ and use non-strict inequality for null events}.
~~~~

**Evidence**

~~~~text
n=r=1,\quad m\text{ uniform on four symbols}:\quad\ln4>2/e.
~~~~

**Scope**  
What still holds: The subsequent tail bound proves the same uniform-integrability statement.

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-88dc6fa88727aa) · SF-GRAY-ALPHABET-FACTOR

## VP-SF-OA-GRAY-03

**Documented** · typographic omission

Lemma2.5.2 p37, third displayed identity

*Version*  
First edition corrected3June2023

**Reading or claim**

~~~~text
The last conditional entropy lacks its closing parenthesis.
~~~~

**Correction or proposal**

~~~~text
Read H(X|f(X)). The chain-rule identity and proof remain valid.
~~~~

**Evidence**

~~~~text
The printed expression ends H(X|f(X), whereas the preceding definition makes the intended argument unambiguous.
~~~~

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-ff5ee0242c1c82) · SF-OA-GRAY-03

## VPO-SF-OA-GRAY-03

**Documented** · typographic omission

Lemma2.5.2 p37, third displayed identity

*Version*  
First edition corrected3June2023

**Reading or claim**

~~~~text
The last conditional entropy lacks its closing parenthesis.
~~~~

**Correction or proposal**

~~~~text
Read H(X|f(X)). The chain-rule identity and proof remain valid.
~~~~

**Evidence**

~~~~text
The printed expression ends H(X|f(X), whereas the preceding definition makes the intended argument unambiguous.
~~~~

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-4f695d1d65f71c) · SF-OA-GRAY-03

## VPG-SF-GRAY-BINOMIAL-EXPONENT

**Documented** · wrong exponent variable

p29 top, final line proving (2.15)

*Version*  
First edition corrected3June2023; SHA5fc7ad80687862802fd354f4bba7cbb07ed7d1212d7f4b0a0e86621a72441410

**Reading or claim**

~~~~text
e^{-n h_2(\delta\Vert p)}\sum_{i=0}^M\binom Mi\delta^i(1-\delta)^{M-i}=e^{-M h_2(\delta\Vert p)}.
~~~~

**Correction or proposal**

~~~~text
\text{Replace exponent variable }n\text{ by }M.
~~~~

**Evidence**

~~~~text
0<\delta<p<1,\ n\ne M\quad\Longrightarrow\quad e^{-n h_2(\delta\Vert p)}\ne e^{-M h_2(\delta\Vert p)}.
~~~~

**Scope**  
What still holds: The preceding bound and the stated binomial-tail inequality remain valid.

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-88dc6fa88727aa) · SF-GRAY-BINOMIAL-EXPONENT

## VPG-SF-GRAY-VARIATIONAL-MEASURE

**Documented** · wrong measure letter

p31 first display completing Theorem2.3.2

*Version*  
First edition corrected3June2023; SHA5fc7ad80687862802fd354f4bba7cbb07ed7d1212d7f4b0a0e86621a72441410

**Reading or claim**

~~~~text
D(P\Vert Q)-(E_P\Phi-\ln E_Me^\Phi)=D(P\Vert M^\Phi).
~~~~

**Correction or proposal**

~~~~text
\text{Replace }Q\text{ by }M.
~~~~

**Evidence**

~~~~text
P=M=(1/2,1/2),\ \Phi=0,\ Q=(3/4,1/4):\quad\tfrac12\ln(4/3)>0.
~~~~

**Scope**  
What still holds: The expanded algebra proves the original variational statement.

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-88dc6fa88727aa) · SF-GRAY-VARIATIONAL-MEASURE

## VP-SF-OA-GRAY-01

**Documented** · wrong subscript; false printed implication

p38, paragraph preceding(2.23)

*Version*  
First edition corrected3June2023

**Reading or claim**

~~~~text
The printed marginal consequence is M_X≫P_Y from M_XY≫P_XY.
~~~~

**Correction or proposal**

~~~~text
Use M_X≫P_X and M_Y≫P_Y. Conditional-divergence results used here remain valid.
~~~~

**Evidence**

~~~~text
Take M=P concentrated on(X,Y)=(0,1); the joint laws agree but δ_0 does not dominate δ_1.
~~~~

**Attribution**  
Check recorded: prop:gray-conditional-repair. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-ff5ee0242c1c82) · SF-OA-GRAY-01

## VPO-SF-OA-GRAY-01

**Documented** · wrong subscript; false printed implication

p38, paragraph preceding(2.23)

*Version*  
First edition corrected3June2023

**Reading or claim**

~~~~text
The printed marginal consequence is M_X≫P_Y from M_XY≫P_XY.
~~~~

**Correction or proposal**

~~~~text
Use M_X≫P_X and M_Y≫P_Y. Conditional-divergence results used here remain valid.
~~~~

**Evidence**

~~~~text
Take M=P concentrated on(X,Y)=(0,1); the joint laws agree but δ_0 does not dominate δ_1.
~~~~

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-4f695d1d65f71c) · SF-OA-GRAY-01

## VP-SF-OA-GRAY-02

**Documented** · incorrect averaging formula

p38, second equality of(2.23)

*Version*  
First edition corrected3June2023

**Reading or claim**

~~~~text
The conditional divergence is written as sum_x p_X(x) p_X|Y(x|y) log(p_X|Y/m_X|Y), leaving y free.
~~~~

**Correction or proposal**

~~~~text
Use sum_y p_Y(y) sum_x p_X|Y(x|y) log(p_X|Y/m_X|Y), already printed correctly in the next display.
~~~~

**Evidence**

~~~~text
Y=0, p_X=(3/4,1/4), m_X=(1/2,1/2): correct-minus-printed=(3/16)ln(3/4), nonzero.
~~~~

**Attribution**  
Check recorded: prop:gray-conditional-repair. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-ff5ee0242c1c82) · SF-OA-GRAY-02

## VPO-SF-OA-GRAY-02

**Documented** · incorrect averaging formula

p38, second equality of(2.23)

*Version*  
First edition corrected3June2023

**Reading or claim**

~~~~text
The conditional divergence is written as sum_x p_X(x) p_X|Y(x|y) log(p_X|Y/m_X|Y), leaving y free.
~~~~

**Correction or proposal**

~~~~text
Use sum_y p_Y(y) sum_x p_X|Y(x|y) log(p_X|Y/m_X|Y), already printed correctly in the next display.
~~~~

**Evidence**

~~~~text
Y=0, p_X=(3/4,1/4), m_X=(1/2,1/2): correct-minus-printed=(3/16)ln(3/4), nonzero.
~~~~

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-4f695d1d65f71c) · SF-OA-GRAY-02
