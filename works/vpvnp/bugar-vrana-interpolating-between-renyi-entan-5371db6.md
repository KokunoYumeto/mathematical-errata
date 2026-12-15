# Bugár--Vrana, Interpolating between Rényi entanglement entropies for arbitrary bipartitions via operator geometric means

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

8 documented

## VP-SF-BV-ASYMPTOTIC-POWER

**Documented** · omitted power; literal lower-functional assertion false

Example3.2, upper.tex line448

*Version*  
arXiv:2208.14438v2; upper.tex SHA256 c289b63893d3ea6513608283b34c6af2ef1c22a67b6465f899456b9312e52b80

**Reading or claim**

~~~~text
\(\widetilde Q(x)=\lim_{n\to\infty}\sqrt[n]{Q(x)},\qquad \widetilde R(x)=\lim_{n\to\infty}\sqrt[n]{R(x)}.\)
~~~~

**Correction or proposal**

~~~~text
\(\widetilde Q(x)=\lim_n Q(x^n)^{1/n},\quad \widetilde R(x)=\lim_n R(x^n)^{1/n}.\) The minimal-functional proof uses ordinary subrank, not the erroneous root expression.
~~~~

**Evidence**

~~~~text
\(S=\mathbb N,\quad Q(x)=x:\quad \widetilde Q(2)=1<2=\widetilde Q(1)+\widetilde Q(1).\)
~~~~

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-ff5ee0242c1c82) · SF-BV-ASYMPTOTIC-POWER

## VP-SF-BV-SCALAR-IDENTITY

**Documented** · semiring element printed in place of real functional value

Example3.20, upper.tex line789

*Version*  
arXiv:2208.14438v2; upper.tex SHA256 c289b63893d3ea6513608283b34c6af2ef1c22a67b6465f899456b9312e52b80

**Reading or claim**

~~~~text
\(g(nx)=nx\qquad(n\in\mathbb N,\ x\in S).\)
~~~~

**Correction or proposal**

~~~~text
\(g(nx)=n g(x).\) For n below x in the preorder, monotonicity gives n g(y)=g(ny)≤g(xy); supremum over n gives the required ordinary-subrank supermultiplicativity.
~~~~

**Evidence**

~~~~text
\(g(nx)\in\mathbb R_{\ge0},\qquad nx\in S;\text{ no identification is supplied for general }S.\)
~~~~

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-ff5ee0242c1c82) · SF-BV-SCALAR-IDENTITY

## VP-SF-BV-SUBRANK-ORDER

**Documented** · reversed order in proof

Proof following Proposition at upper.tex lines578--586, specifically585

*Version*  
arXiv:2208.14438v2; upper.tex SHA256 c289b63893d3ea6513608283b34c6af2ef1c22a67b6465f899456b9312e52b80

**Reading or claim**

~~~~text
\(z\succeq x\Longrightarrow g(z)\le g(x).\)
~~~~

**Correction or proposal**

~~~~text
\(z\preceq x\Longrightarrow g(z)\le g(x).\) This is the relation defining the subrank supremum, and taking that supremum proves the proposition.
~~~~

**Evidence**

~~~~text
\(S=\mathbb N,\quad g=\mathrm{id},\quad z=2,\quad x=1:\quad 2\nleq1.\)
~~~~

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-ff5ee0242c1c82) · SF-BV-SUBRANK-ORDER

## VP-SF-BV-ZERO-CONTEXT

**Documented** · undefined zero denominator

Proposition3.15 equation at line639 and646; Proposition3.21 lines827--828

*Version*  
arXiv:2208.14438v2; upper.tex SHA256 c289b63893d3ea6513608283b34c6af2ef1c22a67b6465f899456b9312e52b80

**Reading or claim**

~~~~text
\(\widetilde g(x)=\lim_{n\to\infty}\sqrt[n]{\inf_{t\in S_0}\frac{g(tx^n)}{g(t)}}.\)
~~~~

**Correction or proposal**

~~~~text
\(\inf_{t\in S_0\setminus\{0\}}\frac{g(tx^n)}{g(t)}.\) Lines655 and702 already use the correct domain. Strassen cofinality makes every retained denominator positive; the regularization argument remains valid.
~~~~

**Evidence**

~~~~text
\(t=0\quad\Longrightarrow\quad g(tx^n)/g(t)=0/0.\)
~~~~

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-ff5ee0242c1c82) · SF-BV-ZERO-CONTEXT

## VP-SF-BV-ZEROTH-CONTEXT

**Documented** · unbound zeroth context in proof display

Proposition3.16, upper.tex lines715--720

*Version*  
arXiv:2208.14438v2; upper.tex SHA256 c289b63893d3ea6513608283b34c6af2ef1c22a67b6465f899456b9312e52b80

**Reading or claim**

~~~~text
\(\inf_{t_1\ne0}\cdots\inf_{t_n\ne0}\sum_{i=0}^n\binom ni\frac{g(t_ix^iy^{n-i})}{g(t_i)}.\)
~~~~

**Correction or proposal**

~~~~text
\(\text{Quantify }t_0,\ldots,t_n\text{ and use }\prod_{j=0}^n t_j\text{ in the preceding line}.\) The product-of-contexts inequality is proved explicitly in the erratum; the subadditivity proof is retained.
~~~~

**Evidence**

~~~~text
\(i=0\text{ uses }t_0\text{ although only }t_1,\ldots,t_n\text{ are quantified}.\)
~~~~

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-ff5ee0242c1c82) · SF-BV-ZEROTH-CONTEXT

## VP-SF-BV-CONSTANT-INVERSE

**Documented** · undefined inverse for the constant-polynomial case

Proposition3.17 proof, upper.tex lines753--760

*Version*  
arXiv:2208.14438v2; upper.tex SHA256 c289b63893d3ea6513608283b34c6af2ef1c22a67b6465f899456b9312e52b80

**Reading or claim**

~~~~text
\(q\in S_0[T],\qquad(q_g\circ q_g^{-1})p_g^{-1}\bigl(g((p\circ q)(s))\bigr).\)
~~~~

**Correction or proposal**

~~~~text
\(\widetilde g(q(x))=\widetilde g(a)=g(a)=q_g(\widetilde g(x))\quad(q=a);\text{ use the inverse proof for nonconstant }q.\) The direct constant branch and the inverse argument for nonconstant q together prove the same regularity statement.
~~~~

**Evidence**

~~~~text
\(q=a\in S_0\quad\Longrightarrow\quad q_g\text{ is constant and has no inverse}.\)
~~~~

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-ff5ee0242c1c82) · SF-BV-CONSTANT-INVERSE

## VP-SF-BV-INCREASING-NET

**Documented** · wrong class in stated closure property

Proposition3.3 item4, upper.tex line468

*Version*  
arXiv:2208.14438v2; upper.tex SHA256 c289b63893d3ea6513608283b34c6af2ef1c22a67b6465f899456b9312e52b80

**Reading or claim**

~~~~text
\((f_i)_{i\in I}\text{ increasing upper functionals, bounded above};\quad \bar f(x)=\sup_i f_i(x)\text{ is lower}.\)
~~~~

**Correction or proposal**

~~~~text
\(\text{Replace upper by lower in the increasing-net premise.}\) The decreasing-net upper-functional assertion used for minimality is correct. The corrected increasing-net assertion follows by a common directed index.
~~~~

**Evidence**

~~~~text
\(g(0)=0,\ g(n)=1\ (n\ge1)\text{ on }\mathbb N\text{ is upper};\quad g(2)=1<2=g(1)+g(1).\)
~~~~

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-ff5ee0242c1c82) · SF-BV-INCREASING-NET

## VP-SF-BV-COEFFICIENT-PRODUCT

**Documented** · wrong factor in displayed equality

Proposition3.7 proof, upper.tex line545

*Version*  
arXiv:2208.14438v2; upper.tex SHA256 c289b63893d3ea6513608283b34c6af2ef1c22a67b6465f899456b9312e52b80

**Reading or claim**

~~~~text
\(r_g(g(s))=p_g(g(s))1_g(g(s)),\qquad r=pq.\)
~~~~

**Correction or proposal**

~~~~text
\(r_g(g(s))=p_g(g(s))q_g(g(s)).\) Coefficient-map multiplicativity gives the repaired equality; Proposition3.7 remains proved.
~~~~

**Evidence**

~~~~text
\(S=S_0=\mathbb N,\ g=\mathrm{id},\ p=q=T,\ s=2:\quad r_g(g(s))=4,\ p_g(g(s))1_g(g(s))=2.\)
~~~~

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-ff5ee0242c1c82) · SF-BV-COEFFICIENT-PRODUCT
