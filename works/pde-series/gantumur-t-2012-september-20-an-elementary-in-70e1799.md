# Gantumur, T. (2012, September 20). An elementary introduction to distributions. McGill University.

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## PDE10-S10_GJ242_GANTUMUR_04

**Documented** · Incorrect denominator exponent in bump derivatives

Printed p. 5, formula (26), following the bump definition (25).

*Version*  
07

**Reading or claim**

~~~~text
For \(q(x)=1-|x|^2\) and \(\varphi(x)=e^{-1/q(x)}\) on \(|x|<1\), formula (26) claims \[\partial^\alpha\varphi(x)=\frac{p(x)e^{-1/q(x)}}{q(x)^{|\alpha|}}\] with a polynomial numerator \(p\).
~~~~

**Correction or proposal**

~~~~text
Use the denominator \(q^{2|\alpha|}\) with a polynomial numerator \(p_\alpha\). Starting from \(p_0=1\), if \(m=|\alpha|\), differentiation gives \[p_{\alpha+e_j}=q^2\partial_jp_\alpha-2x_jp_\alpha+4m x_jq p_\alpha.\] Thus every derivative has the repaired form. Exponential decay as \(q\downarrow0\) dominates all finite inverse powers, so the extension by zero is still smooth and all boundary derivatives vanish.
~~~~

**Evidence**

~~~~text
In one dimension and for \(\alpha=1\), direct differentiation gives \[\varphi^{\prime}(x)=\frac{-2x e^{-1/(1-x^2)}}{(1-x^2)^2}.\] The printed formula would require the polynomial \(p(x)=-2x/(1-x^2)\) on \((-1,1)\). Then the polynomial identity \((1-x^2)p(x)=-2x\) would hold identically, contradicting its evaluation at \(x=1\).
~~~~

**Scope**  
What still holds: The claimed bump is smooth and compactly supported; only the printed rational derivative representation needs correction. Lemma 10 fixed-support completeness on the following page does not depend on the incorrect exponent.

**Attribution**  
Both independent source calculations differentiate the one-dimensional bump and obtain a squared denominator, contradicting the printed polynomial-numerator form with a first power. The final checks verify the repaired polynomial recurrence and boundary flatness. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_GJ242\_GANTUMUR\_04

## PDE10-S10_GJ242_GANTUMUR_05

**Documented** · Missing compact-support cofinality in an exhaustion assertion

Printed p. 6, the assertion immediately preceding and including (30); compare the actual construction (31)–(32).

*Version*  
07

**Reading or claim**

~~~~text
For arbitrary compact sets \(K_1\subset K_2\subset\cdots\subset\Omega\) with \(\bigcup_mK_m=\Omega\), the text asserts \[\mathcal D(\Omega)=\bigcup_m\mathcal D_{K_m},\] where \(\mathcal D_K\) consists of smooth functions whose support is contained in \(K\).
~~~~

**Correction or proposal**

~~~~text
Require the sequence to be cofinal among compact subsets of \(\Omega\): every compact support must lie in some \(K_m\). For an increasing sequence, it suffices that \(\bigcup_m\operatorname{int}K_m=\Omega\), because a finite subcover of each compact support then gives containment in one \(K_m\). The standard condition \(K_m\subset\operatorname{int}K_{m+1}\), together with union \(\Omega\), also suffices. The source's actual distance-and-closed-ball construction has this cofinality property.
~~~~

**Evidence**

~~~~text
Let \(\Omega=\mathbb R\) and \[K_m=[-m,0]\cup[1/m,m],\qquad m\ge1.\] These are increasing compact subsets with union \(\mathbb R\). Choose a smooth bump supported in \([-1,1]\) and strictly positive on \((-1,1)\). For every \(m\), the point \(1/(2m)\) lies outside \(K_m\) and has nonzero bump value. Thus the bump is a test in \(\mathcal D(\mathbb R)\) and belongs to none of the \(\mathcal D_{K_m}\).
~~~~

**Scope**  
What still holds: The definition using all compact supports and the particular standard exhaustion remain valid. The actual page displays a closed ball in (31); native extraction lost that overbar, so no compactness defect is asserted for the displayed construction. The correction concerns only the overly broad arbitrary-exhaustion assertion.

**Attribution**  
The independently constructed compact exhaustions cover the domain without containing every compact support. The actual closed-ball overbar in the particular source construction was inspected, so no compactness defect in that construction is claimed. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_GJ242\_GANTUMUR\_05
