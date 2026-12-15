# Terence Tao, 245B Notes 12

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## VP-SF-TAO-JORDAN-SIGN

**Documented** · incorrect positivity in a proof sentence

Lemma29 proof immediately after definition of I^+; extracted line172

*Version*  
Author-posted 2 March 2009; HTML snapshot SHA 8ec5ee0660dc486e09e6dd54c70d7a29e34145978b03f86681be40c0e01be95c

**Reading or claim**

~~~~text
\(0\le I(f)\le I^+(f)\qquad(f\in C_c(X,\mathbb R^+)).\)
~~~~

**Correction or proposal**

~~~~text
\(0\le I^+(f)\quad\text{and}\quad I(f)\le I^+(f).\) The positive-functional decomposition and signed Riesz representation used on the compact sphere remain valid.
~~~~

**Evidence**

~~~~text
\(X=\{*\},\quad I(f)=-f(*),\quad f(*)=1:\quad I(f)=-1,\ I^+(f)=0.\)
~~~~

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-ff5ee0242c1c82) · SF-TAO-JORDAN-SIGN

## VP-SF-TAO-RIESZ-PARTITION

**Documented** · extra factor in a displayed estimate

Theorem24 compact-case proof, middle partition-of-unity display; extracted lines134--140

*Version*  
Author-posted 2 March 2009; HTML snapshot SHA 8ec5ee0660dc486e09e6dd54c70d7a29e34145978b03f86681be40c0e01be95c

**Reading or claim**

~~~~text
\(\begin{aligned}g(x)&\le\sum_{j:x\in U_{x_j}}g(x_j)\psi_j(x)+O(\varepsilon)\\&\le\sum_{j:x\in U_{x_j}}g(x_j)\psi_j(x)\sum_{n=1}^{N_{x_j}}f_n(x_j)\psi_j(x)+O(\varepsilon).\end{aligned}\)
~~~~

**Correction or proposal**

~~~~text
\(g(x)\le\sum_j\sum_{n\le N_{x_j}}f_n(x_j)\psi_j(x)+O(\varepsilon);\quad\sum_{j:N_{x_j}\ge n}\psi_j(x)\le1.\) The corrected bound proves the same countable-subadditivity step and compact-space Riesz theorem.
~~~~

**Evidence**

~~~~text
\(X=\{*\},\quad g=f=f_1=1/2,\quad f_n=0\ (n>1),\quad\psi_1=1,\quad N_{x_1}=1:\quad 1/2\not\le1/4+O(\varepsilon).\)
~~~~

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-ff5ee0242c1c82) · SF-TAO-RIESZ-PARTITION
