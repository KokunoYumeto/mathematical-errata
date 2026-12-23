# Theory of Operator Algebras II and III

Masamichi Takesaki

The corrections to the three volumes, in the order of the pages, and extensions of their results are in one document: [PDF](../../documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf) and [LaTeX](../../documents/takesaki-theory-of-operator-algebras/takesaki_notes.tex).

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented

## OA-S58

**Documented** · a step in a proof

Appendix, A.16, proof of (i), II, pp. 483–484, proof of A.16 (i) (Countable Selection Theorem), "it is enough to prove that \\(f^{-1}(X(n\_1,\\ldots,n\_k))\\) is a Borel subset" and the first equivalence on p. 484; the text is the same in III, pp. 515–516

*Version*  
2003

**Reading or claim**

~~~~text
\(f(F)\in X(n_1,\ldots,n_k)\Longleftrightarrow\) "The least element of \(\varphi^{-1}(F)\) belongs to \(\varLambda(n_1,\ldots,n_k)\)", where \(g(F)\) is the least element of \(\varphi^{-1}(F)\) and \(f(F)=\varphi(g(F))\).
~~~~

**Correction or proposal**

~~~~text
"Since \(\varphi\) is continuous and the sets \(\varLambda(n_1,\ldots,n_k)\) form a countable base of \(\varLambda\), it is enough to prove that \(g^{-1}(\varLambda(n_1,\ldots,n_k))\) is a Borel subset of \(\mathscr C_0(X)\) for every \((n_1,\ldots,n_k)\in\mathbf N^k\), \(k\in\mathbf N\). But now we have \(g(F)\in\varLambda(n_1,\ldots,n_k)\Longleftrightarrow\ldots\)", with the second and the third condition as printed.
~~~~

**Evidence**

~~~~text
The implication from right to left is right. For the other direction the sets \(X(n_1,\ldots,n_k)=\varphi(\varLambda(n_1,\ldots,n_k))\) of one level would have to be disjoint, but they form an open covering, in general with overlaps. If \(p\in X(1)\cap X(2)\) and \(F=\{p\}\), then \(f(F)=p\in X(2)\), while \(\varphi^{-1}(F)\) meets \(\varLambda(1)\), so that its least element is in \(\varLambda(1)\) and not in \(\varLambda(2)\).

For \(g\) in place of \(f\) the printed chain is right: \(\{\bar m<(n_1,\ldots,n_k,1,1,\ldots)\}\) is the union of the countably many \(\varLambda(m_1,\ldots,m_k)\) with \((m_1,\ldots,m_k)<(n_1,\ldots,n_k)\), and \(\varphi^{-1}(F)\cap\varLambda(m_1,\ldots,m_k)=\varnothing\) means \(F\cap X(m_1,\ldots,m_k)=\varnothing\). Hence \(g\) is a Borel map, and so is \(f=\varphi\circ g\).
~~~~

**Scope**  
A.16 (i) stands, and so does (ii).

**Attribution**  
Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S58 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-S129

**Documented** · a step in a proof

Appendix, A.19, Lemma (ii), II, p. 486, A.19 (Binary Relations on a Countable Set), proof of Lemma (ii), definition of \\(T\_R\\); the text is the same in III, p. 518

*Version*  
2003

**Reading or claim**

~~~~text
"Each \(R\subset\mathscr C_0(X\times X)\) gives rise uniquely a tree \(T_R\in\mathrm{Tree}(X)\) on \(X\) by \(T_R=\{x=x_0x_1\cdots x_{n-1}\in X^{<\mathbf N}:(x_{i-1},x_i)\in R\text{ for every }i,\ 1\le i\le n-1\}\). The order \(R\) is a well-order if and only if the tree \(T_R\) is finitely terminated." The map \(R\mapsto T_R=\bigcup_{n=0}^{\infty}R^{*n}\) is called an injective Borel map.
~~~~

**Correction or proposal**

~~~~text
"Each \(R\in\mathrm{Ord}_{\mathrm L}(X)\) gives rise to a tree \(T_R\in\mathrm{Tree}(X)\) on \(X\) by
\[T_R=\{x_0x_1\cdots x_{n-1}\in X^{<\mathbf N}:(x_i,x_{i-1})\in R\text{ and }x_i\ne x_{i-1}\text{ for every }i,\ 1\le i\le n-1\}.\]
The linear order \(R\) is a well-order if and only if the tree \(T_R\) is finitely terminated. The map \(R\in\mathrm{Ord}_{\mathrm L}(X)\mapsto T_R\) is a Borel map."
~~~~

**Evidence**

~~~~text
In A.19 an order relation \(R\) contains the diagonal of its domain \(D(R)=\{x:(x,x)\in R\}\). For \(R=\{(x_0,x_0)\}\), a well-order on one point, all words \(x_0x_0\cdots x_0\) belong to the printed \(T_R\), which therefore has an infinite branch. Leaving out equal neighbours is not enough: for the usual order of \(\mathbf N\) the words \(1\,2\cdots n\) form an infinite branch, since the condition \((x_{i-1},x_i)\in R\) describes ascending chains.

An infinite branch of the suggested tree is an infinite sequence in \(D(R)\) which is strictly descending with respect to \(R\). If \(R\) is a well-order, there is none. If the linear order \(R\) is not a well-order, a non-empty set \(E\subset D(R)\) without least element contains such a sequence. For a fixed word \(s=x_0\cdots x_{n-1}\) with \(x_i\ne x_{i-1}\) the set \(\{R:s\in T_R\}\) is given by the finitely many conditions \(\chi_R(x_i,x_{i-1})=1\), so that \(R\mapsto T_R\) is a Borel map; the injectivity is not used. In the formula \(T_R=\bigcup_nR^{*n}\) one has to replace \(R\) by \(\{(x,y):(y,x)\in R,\ x\ne y\}\) and to add the empty word.
~~~~

**Scope**

~~~~text
With this tree the last sentence of the proof holds: \(\mathrm{Ord}_{\mathrm W}(X)\) is the inverse image of \(\mathrm{Tree}_{\mathrm F}(X)\) under a Borel map, hence a co-Souslin subset of \(\mathrm{Ord}_{\mathrm L}(X)\). The lemma, A.22, and the second separation theorem A.17 stand.
~~~~

**Attribution**  
Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S129 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

[Further observation](../../SOURCES.md#src-e1e14a1c1032dd) · A.18

## OA-S45

**Documented** · a formula

Appendix, A.22, proof of the Theorem, II, p. 487, proof of A.22 (The Universality of \\(\\mathrm{Ord}\_{\\mathrm L}\\) and \\(\\mathrm{Ord}\_{\\mathrm W}\\)), definition of \\(C\\) and the last display; the text is the same in III, p. 519

*Version*  
2003

**Reading or claim**

~~~~text
With \(\complement A=g(D)\): "Setting \(C=\{(x,g(x)):x\in\mathbf N^{\mathbf N}\}\), we obtain a closed set \(C\) in \(\mathbf N^{\mathbf N}\times\mathbf N^{\mathbf N}\) such that \(\complement A=\pi_\ell(C)\)." At the end of the page: \(R_T=(R_0\cap(\complement x(T)\times\complement x(T)))\cup(x(T)\times\complement x(T))\cup((x\times x)(R_{\mathrm{KB}}\cap(T\times T)))\).
~~~~

**Correction or proposal**

~~~~text
"Setting \(C=\{(g(z),z):z\in D\}\), we obtain a closed set \(C\) … such that \(\complement A=\pi_\ell(C)\)." And
\[R_T=\bigl(R_0\cap(\complement x^{-1}(T)\times\complement x^{-1}(T))\bigr)\cup\bigl(x^{-1}(T)\times\complement x^{-1}(T)\bigr)\cup(x\times x)^{-1}\bigl(R_{\mathrm{KB}}\cap(T\times T)\bigr).\]
~~~~

**Evidence**

~~~~text
Here \(\pi_\ell\) is the projection to the first component (A.19 and A.21). The printed set \(C\) is the graph of \(g\) over all of \(\mathbf N^{\mathbf N}\), and its first projection is \(\mathbf N^{\mathbf N}\); the set \(D\) does not enter. The set \(\{(g(z),z):z\in D\}\) is closed because \(D\) is closed and \(g\) is continuous, and its first projection is \(g(D)=\complement A\), as A.21 requires.

In the second formula \(x\) is the bijection \(n\in\mathbf N\mapsto x(n)\in\mathbf N^{<\mathbf N}\), and \(T\subset\mathbf N^{<\mathbf N}\). So \(T\) has an inverse image, as in the definition of \(R_T\) by cases, which has \(m\in x^{-1}(T)\) and \(m\notin x^{-1}(T)\).
~~~~

**Scope**

~~~~text
With these two formulas the proof of A.22 stands as printed; the definition of \(R_T\) by cases and the formula for \(\chi_{R_T}\) on p. 488 are right. The second separation theorem A.17 and Theorem A.24, which rest on A.22, are not affected.
~~~~

**Attribution**  
Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S45 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)
