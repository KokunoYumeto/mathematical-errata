# Theory of Operator Algebras I

Masamichi Takesaki

The corrections to the three volumes, in the order of the pages, and extensions of their results are in one document: [PDF](../../documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf) and [LaTeX](../../documents/takesaki-theory-of-operator-algebras/takesaki_notes.tex).

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

98 documented · 22 editorial

## OA7-C6-2016-06

**Documented** · scope of the coordinate minimum

A.16 p. 384, least element paragraph. Scope confirmation of the previously recorded successive-prefix repair, also cited at OA 069W.

*Version*  
Theory of Operator Algebras I, 1979, supplied book · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
Taking the minimum among the \(k\)-th coordinates needs the previously selected prefix to be fixed. The set whose least element is sought must be nonempty.
~~~~

**Correction or proposal**

~~~~text
In each nonempty fibre, minimize over the points still extending the chosen prefix. Each new prefix has an extension in the fibre, so closedness gives a point and first disagreement proves minimality. Surjectivity supplies nonempty fibres here.
~~~~

**Evidence**

~~~~text
The two paths beginning with \(0,1\) and \(1,0\) and continuing with zeros form a closed set omitting the common coordinatewise minimum. The empty closed set has no least element.
~~~~

**Scope**  
This is the same place as the record OA-S22, which has the full text.

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2016-06

## OA7-C6-2053-11

**Documented** · intermediate integrand need not be measurable

After Corollary 7.8 p. 258, middle integral before formula (4). Compare the separability qualification for (6) on p. 259.

*Version*  
Theory of Operator Algebras I (1979), supplied commercial book, IV §7 · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The estimate integrates the square of the pointwise operator norm times the squared section norm before separability of the fibre is assumed.
~~~~

**Correction or proposal**

~~~~text
Use the global bound \(M=\sup_t\|x(t)\|\) directly. By Lemma 7.5, \(\|x(t)\xi(t)\|^2\) is measurable and bounded above by the measurable \(M^2\|\xi(t)\|^2\). Integrate only these endpoints, or interpret the middle term as an upper integral. The bounded operator conclusion stands. For a separable fibre the pointwise norm is measurable as stated on p. 259.
~~~~

**Evidence**

~~~~text
Let \(A\subset[0,1]\) be non-Lebesgue-measurable, and take Lebesgue measure on the compact interval. In \(\ell^2([0,1])\) let \(x(t)=\mathbf1_A(t)P_t\), with \(P_t\) projection onto the unit vector indexed by \(t\). Every fixed vector has countable support. Its orbit vanishes off a countable set, so both the field and its adjoint meet Definition 7.7. For the constant unit section \(e_0\) the middle integrand is \(\mathbf1_A\), not locally measurable. The coordinate support argument also occurs in Blasco and van Neerven, arXiv:0811.2284v2, Example 2.9.
~~~~

**Scope**  
This is the same place as the record OA-S83, which has the full text.

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2053-11

## OA7-C6-2030-15

**Documented** · obstruction from isolated points

Appendix p. 379 Lemma A.5 and proof of A.6 pp. 379–380.

*Version*  
Theory of Operator Algebras I (1979), supplied page image. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The parameter is a fixed product of discrete initial segments or natural number sets, mapping continuously and bijectively onto every Polish space.
~~~~

**Correction or proposal**

~~~~text
Use a closed tree of allowable paths with prefix-dependent successors. In a zero-dimensional Polish parameter partition every nonempty cell into a countable disjoint family of nonempty clopen cells of diameter bounded by the next positive mesh tending to zero. Obtain the cells by successively subtracting earlier members of a countable small clopen cover. The tree is pruned. Each branch determines one point by completeness and conversely. In A.6 use the image sets of those cylinders, giving missing children empty separators. Nested separators force a coherent admissible path. Continuity and shrinking neighbourhoods identify the image point. For the empty space use the empty tree. The Borel range assertion follows independently from Fremlin 423I.
~~~~

**Evidence**

~~~~text
An infinite product with infinitely many nontrivial factors has no isolated point. Under a continuous bijection a target isolated point would pull back to an open singleton. If only finitely many factors are nontrivial the product is countable. The topological sum of one point and a Cantor space is uncountable Polish with an isolated point.
~~~~

**Scope**  
This is the same place as the record OA-S20, which has the full text.

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2030-15

## OA7-C6-1979-01

**Documented** · a statement that has to be changed

Appendix, Corollary A.12, p. 382, Corollary A.12 and the sentence before it ("any separating family of Borel sets generates the \\(\\sigma\\)-field of Borel sets"); the appendices of II and III do not repeat it

*Version*  
Theory of Operator Algebras I, 1979 · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
"Every separating family of Borel sets in a Souslin–Borel space is also generating."
~~~~

**Correction or proposal**

~~~~text
"Every countable separating family of Borel sets in a Souslin–Borel space is also generating." The same word may be added in the sentence before the corollary.
~~~~

**Evidence**

~~~~text
On \([0,1]\) the family of all one-point sets is separating in the sense of p. 375. The \(\sigma\)-field it generates consists of the countable sets and their complements, because these sets form a \(\sigma\)-field and each of them is obtained from one-point sets. It does not contain \([0,1/2]\). The argument on pp. 381–382 uses a countable family \(\{B_n\}\), since it maps \(X\) into \(\{0,1\}^{\mathbf N}\) by \(\varphi(x)=\{\chi_n(x)\}\), and it proves the assertion for such families.
~~~~

**Scope**

~~~~text
The argument preceding the corollary and its two applications stand, since both families there are countable: \(\{\varLambda(n_1,\ldots,n_k)\}\) in the proof of Theorem A.16 and \(\{\varphi(\mathscr U(U_n))\}\) in the proof of Theorem A.17.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1979-01 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA7-C6-2030-16

**Documented** · a step in a proof

Appendix, Lemma A.9, pp. 380–381, Lemma A.9, "For any open sets \\(U\\subset X\\) and \\(V\\subset Y\\), we have \\(\\varphi^{-1}(U\\times V)=\\{U\\cap f^{-1}(V)\\}\\times Y\\). Hence \\(\\varphi\\) is a Borel map"

*Version*  
Theory of Operator Algebras I (1979), supplied page image. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
For arbitrary metrizable spaces \(X\) and \(Y\) the map \(\varphi(x,y)=(x,f(x))\) is concluded to be a Borel map of \(X\times Y\) into itself from the inverse images of the open rectangles \(U\times V\).
~~~~

**Correction or proposal**

~~~~text
"Let \(X\) and \(Y\) be metrizable topological spaces and let \(Y\) be separable. Then the graph of a Borel map of \(X\) into \(Y\) is a Borel subset of \(X\times Y\)."
~~~~

**Evidence**

~~~~text
If \(\{V_n\}\) is a countable base of \(Y\), every open set \(W\subset X\times Y\) is a countable union \(\bigcup_nU_n\times V_n\), with \(U_n\) the union of all open \(U\subset X\) with \(U\times V_n\subset W\), and the calculation with rectangles suffices. The proof is then even shorter: \((x,y)\mapsto(f(x),y)\in Y\times Y\) is a Borel map, because its inverse image of \(V_m\times V_n\) is \(f^{-1}(V_m)\times V_n\), and the graph is the inverse image of the closed diagonal of \(Y\times Y\).

Without a countable base the inference from rectangles to all open sets is not available. Let \(Z\) be a discrete space with more than \(2^{\aleph_0}\) points. The diagonal of \(Z\times Z\) is open. A member of the \(\sigma\)-field generated by the rectangles belongs to the \(\sigma\)-field generated by countably many of them, \(A_n\times B_n\). Since \(Z\) has more than \(2^{\aleph_0}\) points, there are \(z\ne z^\prime\) which belong to the same sets \(A_n\); then \((z,z)\) and \((z^\prime,z)\) lie in the same members of it, and the diagonal is not one of them.
~~~~

**Scope**

~~~~text
Corollary A.10 (where \(Y\) is separable) and the proof of Theorem A.16 use the lemma only for separable spaces, so nothing later changes. The example concerns the step of the proof; it does not decide the lemma for non-separable \(Y\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2030-16 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA7-C6-2030-14

**Documented** · a formula

Appendix, Paragraph before Lemma A.5, p. 379, "the map \\(f\\) of \\(P\\) into \\(X\\) such that \\(f(x)=f\_n(x)\\) if \\(x\\in P\_n\\) is a continuous bijection of \\(P\\) onto \\(\\bigcap\_{n=1}^{\\infty}f\_n(P\_n)\\)"

*Version*  
Theory of Operator Algebras I (1979), supplied page image. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
For the disjoint sum \(P=\bigcup_{n=1}^{\infty}P_n\) the map \(f\) is called "a continuous bijection of \(P\) onto \(\bigcap_{n=1}^{\infty}f_n(P_n)\)".
~~~~

**Correction or proposal**

~~~~text
"… is a continuous bijection of \(P\) onto \(\bigcup_{n=1}^{\infty}f_n(P_n)\)."
~~~~

**Evidence**

~~~~text
The sentence proves that a countable disjoint union of Lusin sets is a Lusin set. The sets \(f_n(P_n)\) are mutually disjoint, so their intersection is empty as soon as there are two of them, and the range of \(f\) is their union.
~~~~

**Scope**

~~~~text
The assertion that a countable disjoint union of Lusin sets in a metrizable space is a Lusin set stands, and so does its use for \([0,1]\) and in Theorem A.6. The intersection sign a few lines above, for countable intersections, is right.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2030-14 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA7-C6-1977-02

**Documented** · a step in a proof

Appendix, Theorem A.15, pp. 383–384, the alternatives in parentheses ("resp. \\(\\overline{X(n)}-\\bigcup\_{j&lt;n}R(\\overline{X(j)})\\)", "resp. closed") in the proof of Theorem A.15; the theorem is quoted for A.25 in II, p. 490, and III, p. 522, but not repeated

*Version*  
Theory of Operator Algebras I, 1979 · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
When the saturations of the closed sets are Borel sets, the proof replaces every \(X(n_1,\ldots,n_k)\) by its closure and states \((H\cap S_{k+1})^{-}\subset H\cap S_k\) for each equivalence class \(H\).
~~~~

**Correction or proposal**

~~~~text
"If the saturation of each closed set is a Borel set, then so is the saturation of each open set \(U\): we have \(U=\bigcup_{n=1}^{\infty}F_n\) with closed sets \(F_n\), and \(R(U)=\bigcup_{n=1}^{\infty}R(F_n)\). Hence it suffices to consider the case of open sets", and the alternatives with closures may be left out.
~~~~

**Evidence**

~~~~text
For the open sets the inclusion holds because \(X(n_1,\ldots,n_k)=\bigcup_jX(n_1,\ldots,n_k,j)\). The closures of the sets \(X(n_1,\ldots,n_k,j)\) are contained in \(X(n_1,\ldots,n_k)\), so a class may meet \(\overline{X(n_1,\ldots,n_k)}\) and none of the \(\overline{X(n_1,\ldots,n_k,j)}\). Take \(X=[-1,1]\) with the classes \(\{x,-x\}\); the saturation \(A\cup(-A)\) of an open or closed set \(A\) is a Borel set. Let the covering begin with \(X(1)=\left]0,1/4\right[\), \(X(2)=\left]-3/8,-1/8\right[\), and let \(X(2,1)=\left]-5/16,-3/16\right[\). For \(H=\{1/4,-1/4\}\) one has \(H\cap\overline{X(1)}=\{1/4\}\), hence \(H\cap S_1=\{1/4\}\). All sets \(\overline{X(1,j)}\) are contained in \(X(1)\) and do not meet \(H\), while \(H\cap\overline{X(2,1)}=\{-1/4\}\). Hence \(H\cap S_2=\{-1/4\}\) and \(H\cap S=\varnothing\).
~~~~

**Scope**  
Theorem A.15 stands under both hypotheses, and the proof with open sets stands as printed. The application on p. 360 is to saturations of open sets.

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1977-02 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA7-C6-2016-01

**Documented** · a formula

Appendix, Theorem A.16, p. 384, proof of Theorem A.16, the display that describes \\(\\varLambda(n\_1,\\ldots,n\_k)\\) as an interval of the lexicographic ordering; the corresponding places II, p. 484, and III, p. 516, have the sequence \\((n\_1,\\ldots,n\_k,1,1,\\ldots)\\)

*Version*  
Theory of Operator Algebras I, 1979 · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
\(\varLambda(n_1,\ldots,n_k)=\{\bar m=\{m_i\}\in\varLambda:(n_1,\ldots,n_k,0,0,\ldots)\ge\bar m<(n_1,\ldots,n_{k-1},n_k+1,0,\ldots,0)\}\).
~~~~

**Correction or proposal**

~~~~text
\(\varLambda(n_1,\ldots,n_k)=\{\bar m\in\varLambda:(n_1,\ldots,n_k,1,1,\ldots)\le\bar m<(n_1,\ldots,n_{k-1},n_k+1,1,1,\ldots)\}\).
~~~~

**Evidence**

~~~~text
The elements of \(\varLambda(n_1,\ldots,n_k)\) lie above the sequence \(\bar a=(n_1,\ldots,n_k,1,1,\ldots)\) with the least possible tail, so the first sign is \(\le\). Since \(\mathbf N\) denotes the positive integers (p. 376), the end points belong to \(\varLambda\) only with \(1\) in place of \(0\), and the next display, "for any \(\bar n\in\varLambda\)", is applied to them. With \(\bar b=(n_1,\ldots,n_{k-1},n_k+1,1,1,\ldots)\) the formula is an equality: if \(\bar a\le\bar m<\bar b\), then \(m_i=n_i\) for \(i<k\) and \(n_k\le m_k\le n_k+1\), and \(m_k=n_k+1\) is excluded because no tail is less than \((1,1,\ldots)\). Hence \(\psi^{-1}(\varLambda(n_1,\ldots,n_k))\) is the set \(h(\{\bar m:\bar m<\bar b\})\) without \(h(\{\bar m:\bar m<\bar a\})\).
~~~~

**Scope**  
With this formula the end of the proof stands as printed; Theorem A.16 is unchanged.

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew; it takes the place of an earlier text of ours that was not right in every point. No human has checked it.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2016-01 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA7-C6-2102-08

**Documented** · a formula

Appendix, Theorem A.17, p. 386, proof of Theorem A.17, the paragraph "We now prove that \\(\\varphi(\\mathscr U(U))\\) is a Borel set", second and third sentences, and the line after the second display

*Version*  
Theory of Operator Algebras I, supplied Springer volume (1979), visually inspected. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
"the family of open sets in \(X\) is \(\{U\cap X:\mathscr U\text{ runs all open sets in }\overline X\}\)"; "\(\{K\in\mathscr C_0(X):(K\cap X)^-=K,\ K\cap X\cap U\ne\varnothing\}\)"; and in the line after "upper semicontinuous" the index \((K\cap G)_n)^-\).
~~~~

**Correction or proposal**

~~~~text
\(\{U\cap X:U\text{ runs all open sets in }\overline X\}\); \(\{K\in\mathscr C_0(\overline X):(K\cap X)^-=K,\ K\cap X\cap U\ne\varnothing\}\); and the index \((K\cap G_n)^-\).
~~~~

**Evidence**

~~~~text
The bound variable of the family \(\{U\cap X\}\) is the open set \(U\) of \(\overline X\), whereas \(\mathscr U(U)\) denotes the set of all \(A\in\mathscr C_0(X)\) that meet \(U\). The set \(\varphi(\mathscr U(U))\) lies in \(\mathscr C_0(\overline X)\), because \(\varphi(A)=\overline A\) is the closure in \(\overline X\); a set \(K\) that is closed in \(X\) satisfies \((K\cap X)^-=K\) only if it is already closed in \(\overline X\).
~~~~

**Scope**  
The proof of Theorem A.17 stands with these three symbols, and so does Corollary A.18.

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2102-08 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA7-C6-1984-01

**Documented** · a formula

Appendix, Theorem A.3, p. 378, proof of Theorem A.3, second line of the display that defines \\(Y(n\_1,\\ldots,n\_k)\\) and \\(Y^\\prime(m\_1,\\ldots,m\_k)\\)

*Version*  
Theory of Operator Algebras I, 1979 · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
\(Y^\prime(m_1,\ldots,m_k)=f(\varLambda(m_1,\ldots,m_k))\).
~~~~

**Correction or proposal**

~~~~text
\(Y^\prime(m_1,\ldots,m_k)=f^\prime(\varLambda(m_1,\ldots,m_k))\).
~~~~

**Evidence**

~~~~text
On p. 377 the maps \(f\) and \(f^\prime\) of \(\varLambda\) onto \(Y\) and \(Y^\prime\) are introduced, and the proof needs \(\bigcup_{m_1}Y^\prime(m_1)=Y^\prime\) and \(Y^\prime(m_1,\ldots,m_k)=\bigcup_m Y^\prime(m_1,\ldots,m_k,m)\subset Y^\prime\). Further down the page \(y^\prime=f^\prime(\bar m)\) and \(f^{\prime-1}(W)\) are used. With \(f\) in the second line the sets would be subsets of \(Y\).
~~~~

**Scope**  
Theorem A.3 and its proof stand with this prime; nothing later is affected.

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1984-01 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA7-C7-2140-01

**Documented** · a formula

Chapter I, § 2, Construction of f(x) before Proposition 2.7, p. 9, display of the approximating sums after "On the other hand"

*Version*  
Theory of Operator Algebras I, 1979, supplied commercial edition. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The limit \(y\) of the sums \(\sum_{i=0}^nf(\lambda_i)(\lambda_i-x)^{-1}(\lambda_i-\lambda_{i+1})\) satisfies \(\langle y,\varphi\rangle=\langle F,\varphi\rangle\), \(\varphi\in A^*\), where \(\langle F,\varphi\rangle=\frac1{2\pi i}\int_Cf(\lambda)\langle(\lambda-x)^{-1},\varphi\rangle\,d\lambda\).
~~~~

**Correction or proposal**

~~~~text
The limit \(y\) of \(\frac1{2\pi i}\sum_{i=0}^nf(\lambda_i)(\lambda_i-x)^{-1}(\lambda_{i+1}-\lambda_i)\) as \(\lim\max|\lambda_{i+1}-\lambda_i|=0\).
~~~~

**Evidence**

~~~~text
The printed sums converge to \(-\int_Cf(\lambda)(\lambda-x)^{-1}\,d\lambda=-2\pi i\,F\). For \(A=\mathbf C\), \(x=0\), \(f=1\) and the points \(\lambda_j=e^{2\pi ij/N}\) of the unit circle the printed sum is \(\sum_{j=0}^{N-1}\lambda_j^{-1}(\lambda_j-\lambda_{j+1})=N(1-e^{2\pi i/N})\to-2\pi i\), and \(F=1\).
~~~~

**Scope**

~~~~text
The conclusion that \(F\) lies in \(A\), and everything after it, is unaffected.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2140-01 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA7-C7-2236-06

**Documented** · a step in a proof

Chapter I, § 2, Proposition 2.8 (proof of the composition formula), p. 11, last paragraph of the proof, "Now choose smooth simple closed curves"

*Version*  
Takesaki, M. (1979). Theory of Operator Algebras I. Springer. https://doi.org/10.1007/978-1-4612-6188-9 · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
\(C_1\) encloses \(f(\mathrm{Sp}_A(x))\) and is contained in the domain of \(g\), and \(C_2\) encloses the inverse image of \(C_1\) under \(f\) and is contained in the domain of \(f\). In the computation that follows, \(\lambda\) runs over \(C_1\) and \(\mu\) over \(C_2\).
~~~~

**Correction or proposal**

~~~~text
Now choose the curve \(C_2\) in the domain of \(g\) enclosing \(f(\mathrm{Sp}_A(x))\), and then the curve \(C_1\) in the domain of \(f\) enclosing \(\mathrm{Sp}_A(x)\) in such a way that \(f\) maps \(C_1\) and its interior into the interior of \(C_2\).
~~~~

**Evidence**

~~~~text
In the displayed integrals \(f\) and \((\lambda-x)^{-1}\) are taken on \(C_1\), and \(g\) on \(C_2\), so the two names are to be exchanged in the choice of the curves. The position of the curves changes as well. The first step uses \(g(f(\lambda))=\frac1{2\pi i}\int_{C_2}g(\mu)(\mu-f(\lambda))^{-1}\,d\mu\) for \(\lambda\in C_1\), so \(f(\lambda)\) must lie inside \(C_2\); the third step uses \((\mu-f(x))^{-1}=\frac1{2\pi i}\int_{C_1}(\mu-f(\lambda))^{-1}(\lambda-x)^{-1}\,d\lambda\) for \(\mu\in C_2\), so \(f(\lambda)\neq\mu\) must hold on and inside \(C_1\). If instead the \(\lambda\)-curve encloses the inverse image of the \(\mu\)-curve, then already for \(A=\mathbf C\), \(x=0\), \(f(\lambda)=\lambda\), \(g=1\), with the \(\lambda\)-curve \(|\lambda|=2\) and the \(\mu\)-curve \(|\mu|=1\), the inner integral \(\int(\mu-\lambda)^{-1}\,d\mu\) is \(0\), and \((g\circ f)(\lambda)=1\). A curve \(C_1\) as suggested exists: the inverse image under \(f\) of the interior of \(C_2\) is an open neighborhood of \(\mathrm{Sp}_A(x)\).
~~~~

**Scope**

~~~~text
The statement of Proposition 2.8 and the four displayed lines remain as printed. For general domains \(C_1\) and \(C_2\) are finite systems of curves, as in the construction of \(f(x)\) on p. 9.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew; it takes the place of an earlier text of ours that was not right in every point. No human has checked it.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2236-06 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-TAK1-P012-1

**Documented** · a formula

Chapter I, § 2, Proposition 2.9 (proof), p. 12, line 2 of the proof

*Version*  
Springer, 1979; the pages are the same in the reprint of 2002, Encyclopaedia of Mathematical Sciences 124

**Reading or claim**

~~~~text
For any \(x_0\in E_U\), \(\sup_{\lambda\in U}\|(x_0-\lambda)^{-1}\|<+\infty\).
~~~~

**Correction or proposal**

~~~~text
For any \(x_0\in E_U\), \(\sup_{\lambda\in U^c}\|(x_0-\lambda)^{-1}\|<+\infty\).
~~~~

**Evidence**

~~~~text
The set \(U\) contains \(\mathrm{Sp}_A(x_0)\), where \((x_0-\lambda)^{-1}\) does not exist, and its norm is unbounded near the spectrum. The lines before and after concern \(\lambda\in U^c\), and it is the bound on \(U^c\) that gives \(\delta>0\).
~~~~

**Scope**  
The proof is complete with this index.

**Attribution**  
Found by a run of Anthropic Claude Opus 5.6 at effort max that read the volumes for the reference. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also agreed with the text. No human has checked it.

[Source](../../SOURCES.md#src-870328b2a9cb66) · OA-TAK1-P012-1 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA7-C6-2127-31

**Documented** · an exercise

Chapter II, § 1, Exercise 4(h), p. 66, Exercise 4(h)

*Version*  
M. Takesaki, Theory of Operator Algebras I (1979), supplied volume, II §1. I compared the page image at high magnification with the adjacent formulas. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
\(\lim_{n\to0}\sqrt n\,\delta_n=0\) in (b).
~~~~

**Correction or proposal**

~~~~text
\(\lim_{n\to\infty}\sqrt n\,\delta_n=0\) in (b).
~~~~

**Evidence**

~~~~text
\(n=1,2,\ldots\) is the number of intervals, and \(\sqrt n\,\delta_n=2\|h\|/\sqrt n\to0\) as \(n\to\infty\), as in (b).
~~~~

**Scope**  
Nothing else is affected.

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2127-31 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA7-C6-2127-11

**Documented** · an exercise

Chapter II, § 1, Exercise 5(a), p. 66, Exercise 5(a)

*Version*  
M. Takesaki, Theory of Operator Algebras I (1979), Chapter II, §1, supplied page image. These observations concern the neighboring exercise on the Hilbert–Schmidt norm. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
… \(\mathfrak H\) is the direct sum of \(\mathfrak H_{a.c.}\) and \(\mathfrak H_s\) such that (i) \(\mathfrak H_{a.c.}\) (resp. \(\mathfrak H_s\)) of \(h\) to \(\mathfrak H_{a.c.}\) (resp. \(\mathfrak H_s\)) is absolutely continuous …
~~~~

**Correction or proposal**

~~~~text
… \(\mathfrak H\) is the direct sum of two subspaces \(\mathfrak H_{a.c.}\) and \(\mathfrak H_s\) reducing \(h\) such that the spectrum of the restriction \(h_{a.c.}\) (resp. \(h_s\)) of \(h\) to \(\mathfrak H_{a.c.}\) (resp. \(\mathfrak H_s\)) is absolutely continuous (resp. singular … ).
~~~~

**Evidence**

~~~~text
The words "the restriction \(h_{a.c.}\) (resp. \(h_s\))" have dropped out: the text "of \(h\) to \(\mathfrak H_{a.c.}\)" requires them, and the symbol \(h_s\) at the end of the sentence, as well as \(h_{a.c.}\) and \(k_{a.c.}\) in Exercise 6, are not introduced otherwise. The number (i) has no (ii) after it.
~~~~

**Scope**  
The mathematical content of Exercises 5 and 6 is unaffected.

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2127-11 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA7-C6-2052-04

**Documented** · a formula

Chapter II, § 1, Lemma 1.5 (proof), p. 62, lines 1–4 (with the choice of \\(\\alpha\_i\\) in the last display of p. 61)

*Version*  
Theory of Operator Algebras I (1979), supplied page images · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
With \(|(t(\omega)\xi_i|\xi_i)|=\alpha_i(t(\omega)\xi_i|\xi_i)\): \(\bigl\|\sum_{i\in J}t_{\xi_i,\alpha_i\xi_i}\bigr\|=1\) and \[\sum_{i\in J}\alpha_i(t(\omega)\xi_i|\xi_i)=\sum_{i\in J}\langle t_{\xi_i,\alpha_i\xi_i},\omega\rangle=\bigl\langle\sum_{i\in J}t_{\xi_i,\alpha_i\xi_i},\omega\bigr\rangle\le\|\omega\|.\]
~~~~

**Correction or proposal**

~~~~text
\(\bigl\|\sum_{i\in J}t_{\alpha_i\xi_i,\xi_i}\bigr\|=1\) and \[\sum_{i\in J}\alpha_i(t(\omega)\xi_i|\xi_i)=\sum_{i\in J}\langle t_{\alpha_i\xi_i,\xi_i},\omega\rangle=\bigl\langle\sum_{i\in J}t_{\alpha_i\xi_i,\xi_i},\omega\bigr\rangle\le\|\omega\|.\]
~~~~

**Evidence**

~~~~text
By (6), \(t_{\xi,\eta}\) is linear in \(\xi\) and conjugate linear in \(\eta\), so that by (8) \[\langle t_{\xi_i,\alpha_i\xi_i},\omega\rangle=\overline{\alpha_i}\,(t(\omega)\xi_i|\xi_i),\qquad\langle t_{\alpha_i\xi_i,\xi_i},\omega\rangle=\alpha_i(t(\omega)\xi_i|\xi_i).\] For \(\omega=i\,\omega_{\xi,\xi}\), \(\|\xi\|=1\), one has \((t(\omega)\xi|\xi)=i\), \(\alpha=-i\), and \(\langle t_{\xi,\alpha\xi},\omega\rangle=\overline{\alpha}\,i=-1\), while \(\alpha\,i=1\).
~~~~

**Scope**

~~~~text
The operators \(\sum_{i\in J}t_{\alpha_i\xi_i,\xi_i}\) have the same norm \(1\), so that the estimate, the lemma and its use are unaffected. Taking \(\overline{\alpha_i}\) in place of \(\alpha_i\) in the second index has the same effect.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2052-04 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA7-C6-2128-07

**Documented** · a step in a proof

Chapter II, § 1, Theorem 1.8 (proof), p. 64, (14)

*Version*  
M. Takesaki, Theory of Operator Algebras I (1979), supplied volume I, II §1. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
Since every \(\omega\in\mathscr{LC}(\mathfrak H)^*\) is of the form \(\omega=\sum_{n=1}^\infty\alpha_n\omega_{\xi_n,\eta_n}\), we can define a linear function \(f_x\) on \(\mathscr{LC}(\mathfrak H)^*\) by \(\langle\omega,f_x\rangle=\sum_{n=1}^\infty\alpha_n(x\xi_n|\eta_n)\).
~~~~

**Correction or proposal**

~~~~text
One may add after (14): The right side depends only on \(\omega\) and is linear in \(\omega\), because it is equal to \(\lim_e\langle xe,\omega\rangle\), where \(e\) runs over the increasing net of the projections of finite rank.
~~~~

**Evidence**

~~~~text
The expansion of \(\omega\) is not unique, and the expansion of \(\omega_1+\omega_2\) is not the sum of the two expansions, so that a word is needed for "define" and for "linear". For a projection \(e\) of finite rank \(xe\) is compact, and \(\langle xe,\omega\rangle=\sum_n\alpha_n(xe\xi_n|\eta_n)\). For each \(n\) one has \((xe\xi_n|\eta_n)\to(x\xi_n|\eta_n)\) as \(e\nearrow1\), and the terms with \(n>N\) contribute at most \(\|x\|\sum_{n>N}|\alpha_n|\) for every \(e\); hence \(\langle xe,\omega\rangle\to\sum_n\alpha_n(x\xi_n|\eta_n)\). The left side does not refer to an expansion and is linear in \(\omega\) for every \(e\).
~~~~

**Scope**

~~~~text
Theorem 1.8 and the estimate (15) are as printed; the remark on p. 67 that any sequences with \(\sum\|\xi_n\|^2<\infty\), \(\sum\|\eta_n\|^2<\infty\) define an element of \(\mathscr L_*(\mathfrak H)\) by (1) is covered by the same argument.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2128-07 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA7-C6-2097-01

**Documented** · an exercise

Chapter II, § 2, Exercise 1(a), (b), p. 71, Exercise 1, (a) and (b)

*Version*  
Theory of Operator Algebras I, supplied Springer book, printed page read visually including the weights in enlarged type. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
Let \(\{e_n\}\) be an orthogonal sequence of projections in \(\mathscr L(\mathfrak H)\). (a) Show that \(\{ne_n:n=1,2,\ldots\}\) has \(0\) as an accumulation point in the \(\sigma\)-strong\(^*\) topology. (b) Show that \(\{ne_n\}\) does not admit a subsequence converging to zero weakly.
~~~~

**Correction or proposal**

~~~~text
Let \(\{e_n\}\) be an orthogonal sequence of nonzero projections in \(\mathscr L(\mathfrak H)\). (a) Show that \(\{\sqrt n\,e_n:n=1,2,\ldots\}\) has \(0\) as an accumulation point in the \(\sigma\)-strong\(^*\) topology. (b) Show that \(\{\sqrt n\,e_n:n=1,2,\ldots\}\) does not admit a subsequence converging to zero weakly.
~~~~

**Evidence**

~~~~text
Let \(\xi_n\) be a unit vector in \(e_n\mathfrak H\) and \(\xi=\sum_{n=1}^\infty\frac1n\xi_n\). Then \(\|ne_n\xi\|=1\) for every \(n\), so that the strong neighborhood \(\{x:\|x\xi\|<1\}\) of \(0\) contains no \(ne_n\). With \(\sqrt n\) in place of \(n\) the hint gives (a): for positive \(\omega_1,\ldots,\omega_k\in\mathscr L_*(\mathfrak H)\) put \(\omega=\omega_1+\cdots+\omega_k\). Then \(p_{\omega_i}(\sqrt n\,e_n)^2+p_{\omega_i}((\sqrt n\,e_n)^*)^2=2n\,\omega_i(e_n)\le2n\,\omega(e_n)\). Since \(\sum_n\omega(e_n)\le\omega(1)<+\infty\) and \(\sum_n1/n=+\infty\), one has \(\liminf_n n\,\omega(e_n)=0\), so that every \(\sigma\)-strong\(^*\) neighborhood of \(0\) contains \(\sqrt n\,e_n\) for infinitely many \(n\). Any subsequence of \(\{\sqrt n\,e_n\}\) is unbounded, so that the hint in (b) applies unchanged.
~~~~

**Scope**

~~~~text
Part (c) follows from the changed (a) and (b) as intended. The sequence \(\{ne_n\}\) itself has \(0\) as an accumulation point in the \(\sigma\)-weak and the weak topologies, since \(\omega(ne_n)=n\,\omega(e_n)\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2097-01 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-TAK1-P071-1

**Documented** · a formula

Chapter II, § 2, Proposition 2.7 (proof), p. 71, display of the distance function

*Version*  
Springer, 1979; the pages are the same in the reprint of 2002, Encyclopaedia of Mathematical Sciences 124

**Reading or claim**

~~~~text
\(d(x,y)=\sum_{n,m=1}^\infty2^{-(n+m)}|((x-y)\xi_n|\xi_m|\)
~~~~

**Correction or proposal**

~~~~text
\(d(x,y)=\sum_{n,m=1}^\infty2^{-(n+m)}|((x-y)\xi_n|\xi_m)|\)
~~~~

**Evidence**

~~~~text
The parenthesis that closes the inner product is missing.
~~~~

**Scope**  
Nothing else is affected.

**Attribution**  
Found by a run of Anthropic Claude Opus 5.6 at effort max that read the volumes for the reference. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also agreed with the text. No human has checked it.

[Source](../../SOURCES.md#src-870328b2a9cb66) · OA-TAK1-P071-1 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-TAK1-P079-1

**Documented** · an exercise

Chapter II, § 3, Exercise 4 (hint), p. 79, Exercise 4, last line of the hint

*Version*  
Springer, 1979; the pages are the same in the reprint of 2002, Encyclopaedia of Mathematical Sciences 124

**Reading or claim**

~~~~text
With \(x_i=s_ia^{1/2}\), \(y_j=t_ja^{1/2}\) and \(\sum_{i\in I}s_i^*s_i=\sum_{j\in J}t_j^*t_j=p\): Set \(z_{i,j}=t_jas_i^*\).
~~~~

**Correction or proposal**

~~~~text
Set \(z_{i,j}=t_ja^{1/2}s_i^*\).
~~~~

**Evidence**

~~~~text
The family is to satisfy \(\sum_jz_{i,j}^*z_{i,j}=x_ix_i^*=s_ias_i^*\). With \(z_{i,j}=t_ja^{1/2}s_i^*\) one finds \(\sum_jz_{i,j}^*z_{i,j}=s_ia^{1/2}pa^{1/2}s_i^*=s_ias_i^*\) and \(\sum_iz_{i,j}z_{i,j}^*=t_ja^{1/2}pa^{1/2}t_j^*=t_jat_j^*=y_jy_j^*\), whereas \(z_{i,j}=t_jas_i^*\) gives \(\sum_jz_{i,j}^*z_{i,j}=s_ia^2s_i^*\). In \(\mathscr M=\mathbf C\) with one element in each family, \(x=y=2\), one has \(a=4\), \(s=t=1\), and \(z=2\) is needed, while \(tas^*=4\).
~~~~

**Scope**  
The exercise itself is correct, and the rest of the hint is as it should be.

**Attribution**  
Found by a run of Anthropic Claude Opus 5.6 at effort max that read the volumes for the reference. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also agreed with the text. No human has checked it.

[Source](../../SOURCES.md#src-870328b2a9cb66) · OA-TAK1-P079-1 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-TAK1-P079-2

**Documented** · a formula

Chapter II, § 3, Proposition 3.20 (proof), p. 79, third line of the proof

*Version*  
Springer, 1979; the pages are the same in the reprint of 2002, Encyclopaedia of Mathematical Sciences 124

**Reading or claim**

~~~~text
Since \(\varphi(x^*)=\varphi(x)\), we have \((\pi(x)\widetilde\eta|\widetilde\zeta)=(\pi(x)\widetilde\zeta|\widetilde\eta)\), \(x\in\mathscr M\).
~~~~

**Correction or proposal**

~~~~text
Since \(\varphi(x^*)=\overline{\varphi(x)}\), we have \((\pi(x)\widetilde\eta|\widetilde\zeta)=(\pi(x)\widetilde\zeta|\widetilde\eta)\), \(x\in\mathscr M\).
~~~~

**Evidence**

~~~~text
The functional \(\varphi\) is positive, hence hermitian, and \((\pi(x)\widetilde\eta|\widetilde\zeta)=\varphi(x)=\overline{\varphi(x^*)}=\overline{(\pi(x)^*\widetilde\eta|\widetilde\zeta)}=(\pi(x)\widetilde\zeta|\widetilde\eta)\). For \(x=i1\) one has \(\varphi(x^*)=-i\varphi(1)\) and \(\varphi(x)=i\varphi(1)\).
~~~~

**Scope**  
The second equality in the sentence and the rest of the proof are correct as printed.

**Attribution**  
Found by a run of Anthropic Claude Opus 5.6 at effort max that read the volumes for the reference. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also agreed with the text. No human has checked it.

[Source](../../SOURCES.md#src-870328b2a9cb66) · OA-TAK1-P079-2 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-TAK1-P099-1

**Documented** · an exercise

Chapter II, § 4, Exercise 1(d), p. 99, Exercise 1(d)

*Version*  
Springer, 1979; the pages are the same in the reprint of 2002, Encyclopaedia of Mathematical Sciences 124

**Reading or claim**

~~~~text
Show that if a positive operator \(h\) on \(\mathfrak H\) with \(0\le h\le1\) has an infinite dimensional null space, then there exist projections \(e\) and \(f\) such that \(h=efe\).
~~~~

**Correction or proposal**

~~~~text
Show that if \(\mathfrak H\) is separable and a positive operator \(h\) on \(\mathfrak H\) with \(0\le h\le1\) has an infinite dimensional null space, then there exist projections \(e\) and \(f\) such that \(h=efe\). (For an arbitrary \(\mathfrak H\) this holds if and only if \(\dim[(h-h^2)\mathfrak H]\le\dim h^{-1}(0)\).)
~~~~

**Evidence**

~~~~text
If \(h=efe\), then \(h-h^2=ef(1-e)fe=a^*a\) with \(a=(1-e)fe\), so \([(h-h^2)\mathfrak H]\) has the dimension of \([a\mathfrak H]\subset(1-e)\mathfrak H\subset h^{-1}(0)\). For an uncountable set \(\Gamma\) let \(\mathfrak H=l^2(\Gamma)\oplus l^2(\mathbf N)\) and \(h=\frac12\oplus0\): the null space \(l^2(\mathbf N)\) is infinite dimensional, but \([(h-h^2)\mathfrak H]=l^2(\Gamma)\) has a larger dimension. Conversely, let \(v\) be an isometry of \([(h-h^2)\mathfrak H]\) into \(h^{-1}(0)\), extended by \(0\), and let \(e\) be the projection onto the orthogonal complement of \(h^{-1}(0)\). Then \[f=h+(h-h^2)^{1/2}v^*+v(h-h^2)^{1/2}+v(1-h)v^*\] is a projection with \(efe=h\), since \(v^*v\) commutes with \(h\) and is the identity on the range of \(h-h^2\). If \(\mathfrak H\) is separable the dimension of the null space is \(\aleph_0\) and the condition is satisfied.
~~~~

**Scope**

~~~~text
Part (e) stands for every infinite dimensional \(\mathfrak H\): for a contraction \(h\ge0\) and a projection \(p\) of finite rank the operator \(php\) satisfies the condition, and \(php\to h\) strongly as \(p\) increases to \(1\).
~~~~

**Attribution**  
First noted by OpenAI GPT-6 Astra (ChatGPT Pro mode) on 7 December 2026, and worked out by a run of Anthropic Claude Opus 5.6 at effort max. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also agreed with the text. No human has checked it.

[Source](../../SOURCES.md#src-870328b2a9cb66) · OA-TAK1-P099-1 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-TAK1-P085-1

**Documented** · a formula

Chapter II, § 4, Theorem 4.11 and Lemma 4.12 (proofs), p. 85, lines 6 to 8 of the proof of Theorem 4.11, and last line of the proof of Lemma 4.12

*Version*  
Springer, 1979; the pages are the same in the reprint of 2002, Encyclopaedia of Mathematical Sciences 124

**Reading or claim**

~~~~text
P. 85, above: \(u=\int_0^{2\pi}e^{i\theta}\,d\theta\) and \(\int_0^{\pi-(1/n)}\exp(i\theta)\,d\theta+\int_{\pi+(1/n)}^{2\pi}\exp(i\theta)\,d\theta\). Below: the inequality \(\|e_iy_i\|\le\varepsilon^2\) implies \(\|x_ie_i\|<\varepsilon\).
~~~~

**Correction or proposal**

~~~~text
Above: \(u=\int_0^{2\pi}e^{i\theta}\,de(\theta)\) and \(\int_0^{\pi-(1/n)}\exp(i\theta)\,de(\theta)+\int_{\pi+(1/n)}^{2\pi}\exp(i\theta)\,de(\theta)\). Below: the inequality \(\|e_iy_i\|\le\varepsilon^2\) implies \(\|x_ie_i\|\le\varepsilon\).
~~~~

**Evidence**

~~~~text
The spectral measure is \(de(\theta)\), as in the third integral of the same formula. In the lemma \(\|x_ie_i\|^2=\|e_iy_ie_i\|\le\varepsilon^2\), with equality possible (\(\mathscr M=\mathbf C\), \(x_i=\varepsilon\) for one index \(i\) and \(0\) for the later ones); the statement of the lemma has \(\le\).
~~~~

**Scope**  
Theorem 4.11 and Lemma 4.12 stand as stated.

**Attribution**  
First noted by OpenAI GPT-6 Astra (ChatGPT Pro mode) on 7 December 2026, and worked out by a run of Anthropic Claude Opus 5.6 at effort max. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also agreed with the text. No human has checked it.

[Source](../../SOURCES.md#src-870328b2a9cb66) · OA-TAK1-P085-1 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-TAK1-P086-1

**Documented** · a step in a proof

Chapter II, § 4, Theorem 4.13, p. 86, proof of Theorem 4.13, the displays after "Putting \\(e\_2=e\_{i\_2}^{(1)}\\), we have", after "By induction" and after "Then we get"

*Version*  
Springer, 1979; the pages are the same in the reprint of 2002, Encyclopaedia of Mathematical Sciences 124

**Reading or claim**

~~~~text
Putting \(e_2=e_{i_2}^{(1)}\), we have \(e_1\ge e_2\), \(\|a_ie_2\|<(\frac12)^2\) for \(i\ge i_2\); by induction, \(\|a_ie_n\|<(\frac12)^n\) for \(i\ge i_n\); and then \(\|a_ie_0\|<(\frac12)^n\) for \(i\ge i_n\).
~~~~

**Correction or proposal**

~~~~text
In the three places the estimate is needed, and obtained, for the index \(i_n\) only: \(\|a_{i_2}e_2\|<(\frac12)^2\); by induction, \(\|a_{i_n}e_n\|<(\frac12)^n\); and then \(\|a_{i_n}e_0\|<(\frac12)^n\), \(n=1,2,\ldots\).
~~~~

**Evidence**

~~~~text
Lemma 4.12 gives for every index \(i\) its own projection \(e_i^{(n)}\) with \(\|a_ie_i^{(n)}\|\) small, so \(e_{n+1}=e_{i_{n+1}}^{(n)}\) is adapted to the one operator \(a_{i_{n+1}}\). An estimate for all \(i\ge i_n\) cannot be reached in general. Let \(\mathscr M=L^\infty(0,1)\) act on \(L^2(0,1)\), and let \(a_1,a_2,\ldots\) be the characteristic functions of the dyadic intervals, those of length \(2^{-1}\) first, then those of length \(2^{-2}\), and so on. Then \(a_i\to0\) strongly. If \(e=\chi_E\ne0\), then at every level \(E\) meets some dyadic interval in positive measure, so \(\|a_ie\|=1\) for infinitely many \(i\). With the index \(i_n\) the proof goes through as printed: \(e_0\le e_n\) gives \(\|a_{i_n}e_0\|\le\|a_{i_n}e_n\|\), and \(\varphi(1-e_0)=\varphi(1-e_1)+\sum_{n=1}^\infty\varphi(e_n-e_{n+1})<\varepsilon\).
~~~~

**Scope**

~~~~text
The theorem stands, with the sequence \(\{a_{i_n}\}\) that the last line of the proof names. Corollary 4.14 and Theorem 4.15 use only its statement.
~~~~

**Attribution**  
First noted by OpenAI GPT-6 Astra (ChatGPT Pro mode) on 7 December 2026, and worked out by a run of Anthropic Claude Opus 5.6 at effort max. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also agreed with the text. No human has checked it.

[Source](../../SOURCES.md#src-870328b2a9cb66) · OA-TAK1-P086-1 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-TAK1-P098-1

**Documented** · a formula

Chapter II, § 4, Theorem 4.24 (proof), p. 98, line 2 from below; p. 99, lines 3, 5 and 6; also p. 95, line before (18) in the proof of Lemma 4.21

*Version*  
Springer, 1979; the pages are the same in the reprint of 2002, Encyclopaedia of Mathematical Sciences 124

**Reading or claim**

~~~~text
P. 98: \(p_\xi\) belongs to \(((A_+\cap S)_\delta)^m\). P. 99: there exists a net \(\{y_j:j\in J_k\}\) in \(((A_+\cap S)_\delta)_m\) which increases to \(p_k\); we define \(x_\gamma=\sum_{k=1}^\infty2^{-k}p_{\gamma(k)}\); \(\{x_\gamma\}\) is an increasing net in \(((A_+\cap S)_\delta)_m\). P. 95: \(m\|(1-x_n)p\xi_k\|\).
~~~~

**Correction or proposal**

~~~~text
P. 98: \(p_\xi\) belongs to \(((A_+\cap S)_\sigma)_m\). P. 99: there exists a net \(\{y_j:j\in J_k\}\) in \(((A_+\cap S)_\sigma)_m\) which increases to \(p_k\); we define \(x_\gamma=\sum_{k=1}^\infty2^{-k}y_{\gamma(k)}\); \(\{x_\gamma\}\) is an increasing net in \(((A_+\cap S)_\sigma)_m\). P. 95: \(m\|(1-x_m)p\xi_k\|\).
~~~~

**Evidence**

~~~~text
The projections \(p_{\xi,\eta}\) lie in \((A_+\cap S)_{\sigma\delta}\subset((A_+\cap S)_\sigma)_m\), and the paragraph before shows that the infimum of a family of projections in \(((A_+\cap S)_\sigma)_m\) belongs to the same set. Then \(p=\bigvee p_\xi\) is in \((((A_+\cap S)_\sigma)_m)^m\) by the first paragraph, which means that an increasing net in \(((A_+\cap S)_\sigma)_m\) converges to \(p\), and the sums \(x_\gamma\) are formed with the members \(y_{\gamma(k)}\) of these nets. On p. 95 the operator in the line above is \(1+m(1-x_m)\), and \(\|(1-x_m)p\xi_k\|<1/m\) for \(k\le m\) gives (18).
~~~~

**Scope**  
Lemma 4.21 and Theorem 4.24 stand as stated.

**Attribution**  
First noted by OpenAI GPT-6 Astra (ChatGPT Pro mode) on 7 December 2026, and worked out by a run of Anthropic Claude Opus 5.6 at effort max. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also agreed with the text. No human has checked it.

[Source](../../SOURCES.md#src-870328b2a9cb66) · OA-TAK1-P098-1 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-TAK1-P119-1

**Documented** · an exercise

Chapter III, § 1, Exercise 3(b), p. 119, Exercise 3(b), with its use in Exercise 4(b); also Exercise 5, line 5

*Version*  
Springer, 1979; the pages are the same in the reprint of 2002, Encyclopaedia of Mathematical Sciences 124

**Reading or claim**

~~~~text
(b) Show that the spectrum \(\Omega\) of \(B(\Gamma)\) admits a basis \(\widetilde{\mathfrak G}\) for open subsets such that for any decreasing sequence \(\{\widetilde G_n\}\) in \(\widetilde{\mathfrak G}\), the intersection \(\bigcap_{n=1}^\infty\widetilde G_n\) contains a nonempty member of \(\widetilde{\mathfrak G}\).
~~~~

**Correction or proposal**

~~~~text
(b) For an open subset \(G\) of \(\Gamma\) let \(\widetilde G\) be the open and closed subset of \(\Omega\) that corresponds to \(\chi_G\), and let \(\widetilde{\mathfrak G}=\{\widetilde G:G\in\mathfrak G,\ G\ne\varnothing\}\). Show that every nonempty open subset of \(\Omega\) contains a member of \(\widetilde{\mathfrak G}\), and that for any decreasing sequence \(\{G_n\}\) of nonempty members of \(\mathfrak G\), the intersection \(\bigcap_{n=1}^\infty\widetilde G_n\) contains a member of \(\widetilde{\mathfrak G}\). (In Exercise 4(b) one may then write: contains a sequence \(\{\widetilde G_n\}\) with \(\{G_n\}\) decreasing in \(\mathfrak G\). In Exercise 5: a completely regular space.)
~~~~

**Evidence**

~~~~text
An infinite stonean space \(\Omega\) has no basis with the printed property. Let \(V_1,V_2,\ldots\) be disjoint nonempty open and closed subsets of \(\Omega\) and let \(R_n\) be the closure of \(\bigcup_{k\ge n}V_k\), which is open and closed. By compactness there is a point \(\omega\in\bigcap_nR_n\). The interior \(W\) of \(\bigcap_nR_n\) is empty: \(R_{k+1}\cap V_k=\varnothing\), so the open set \(W\) is disjoint from every \(V_k\), hence from \(R_1\supset W\). Given a basis, choose members \(B_n\) with \(\omega\in B_1\subset R_1\) and \(\omega\in B_{n+1}\subset B_n\cap R_{n+1}\); then \(\{B_n\}\) is decreasing and \(\bigcap_nB_n\) has no interior. The suggested form suffices for the sequel. By (a) a nonempty open subset of \(\Gamma\) is not of the first category, and a projection of \(B(\Gamma)\) is the class of \(\chi_U\) for an open \(U\); a nonempty \(G\in\mathfrak G\) with \(G\subset U\) gives \(\widetilde G\subset\widetilde U\). For (c) let \(F_1,F_2,\ldots\) be closed rare subsets of \(\Omega\) and \(O\) a nonempty open one. One chooses inductively \(G_1\supset G_2\supset\cdots\) in \(\mathfrak G\) with \(\widetilde G_1\subset O\setminus F_1\) and \(\widetilde G_{n+1}\subset\widetilde G_n\setminus F_{n+1}\). If \(G\subset\bigcap_nG_n\) is a nonempty member of \(\mathfrak G\), then \(\widetilde G\subset O\) and \(\widetilde G\cap\bigcup_nF_n=\varnothing\), so \(\bigcup_nF_n\) is rare.
~~~~

**Scope**

~~~~text
Exercises 3(a), 3(c), 4 and 5 stand, and with them the example of a stonean space with property (iii) of Theorem 1.17: in 4(b) one chooses \(G_1\supset G_2\supset\cdots\) with \(\mu(\widetilde G_n)<1/n\), and \(\bigcap_n\widetilde G_n\) contains a nonempty open set of measure zero.
~~~~

**Attribution**  
First noted by OpenAI GPT-6 Astra (ChatGPT Pro mode) on 7 December 2026, and worked out by a run of Anthropic Claude Opus 5.6 at effort max. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also agreed with the text. No human has checked it.

[Source](../../SOURCES.md#src-870328b2a9cb66) · OA-TAK1-P119-1 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA7-C6-2121-01

**Documented** · a formula

Chapter III, § 1, Paragraph on bounded variation before Theorem 1.27, p. 116, first display, second line, first union

*Version*  
Theory of Operator Algebras I (1979), supplied pages visually read. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
\(=\nu\Bigl(\bigcup_{\nu(S_i)<0}S_i\Bigr)-\nu\Bigl(\bigcup_{\nu(S_j)<0}S_j\Bigr)\)
~~~~

**Correction or proposal**

~~~~text
\(=\nu\Bigl(\bigcup_{\nu(S_i)>0}S_i\Bigr)-\nu\Bigl(\bigcup_{\nu(S_j)<0}S_j\Bigr)\)
~~~~

**Evidence**

~~~~text
The line above it is \(\sum_{\nu(S_i)>0}\nu(S_i)-\sum_{\nu(S_j)<0}\nu(S_j)\), and additivity on the disjoint sets with \(\nu(S_i)>0\) turns the first sum into \(\nu\bigl(\bigcup_{\nu(S_i)>0}S_i\bigr)\). As printed the two terms cancel.
~~~~

**Scope**

~~~~text
The bound \(2\sup\{|\nu(S)|:S\in\Sigma\}\) and everything after it stand.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2121-01 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA7-C6-2105-15

**Documented** · a statement that has to be changed

Chapter III, § 1, Proposition 1.19, p. 111, first line of Proposition 1.19

*Version*  
Theory of Operator Algebras I, supplied 1979 volume, direct page inspection. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
A hyperstonean space \(\Omega\) admits a unique partition \(\{\Omega_d,\Omega_c\}\) such that (i) \(\Omega_d\) contains a dense open discrete subset, (ii) \(\Omega_c\) does not contain any isolated point.
~~~~

**Correction or proposal**

~~~~text
A hyperstonean space \(\Omega\) admits a unique partition \(\{\Omega_d,\Omega_c\}\) by open and closed subsets such that (i) \(\Omega_d\) contains a dense open discrete subset, (ii) \(\Omega_c\) does not contain any isolated point.
~~~~

**Evidence**

~~~~text
Theorem 1.17 speaks of a partition by open and closed subsets, and the uniqueness in Proposition 1.19 needs the same words. Let \(\Omega=\beta\mathbf N\), the spectrum of \(\ell^\infty(\mathbf N)\), which is hyperstonean. Both \(\{\beta\mathbf N,\varnothing\}\) and \(\{\mathbf N,\beta\mathbf N\setminus\mathbf N\}\) have the properties (i) and (ii): \(\mathbf N\) is open and discrete, and \(\beta\mathbf N\setminus\mathbf N\) has no isolated point, because a nonempty open and closed subset of it has the form \(\overline A\setminus\mathbf N\) with \(A\subset\mathbf N\) infinite, and such an \(A\) splits into two infinite parts. If \(\Omega_d\) and \(\Omega_c\) are open and closed, the uniqueness follows: an isolated point of \(\Omega\) lying in \(\Omega_c\) would be isolated in \(\Omega_c\), so the set \(\Gamma\) of isolated points is contained in \(\Omega_d\); the points of a dense open discrete subset of the open set \(\Omega_d\) are isolated in \(\Omega\); hence \(\Omega_d=\overline\Gamma\).
~~~~

**Scope**  
The existence part and the partition constructed in the proof stand as printed. We found no later place of the three volumes that refers to this proposition.

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2105-15 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-TAK1-P121-1

**Documented** · a formula

Chapter III, § 2, Proposition 2.1, p. 121, last line of the proof of Proposition 2.1; also (4), and the sentence "Therefore, each ... is written in the form"

*Version*  
Springer, 1979; the pages are the same in the reprint of 2002, Encyclopaedia of Mathematical Sciences 124

**Reading or claim**

~~~~text
Putting \(\eta=\eta_1-\eta_2+i(\eta_3-\eta_4)\), we get the desired expression \(\omega=\omega(\pi;\xi,\eta)\). In (4): \(h\in A_h^*\). Before the last paragraph’ s formula: each \(\omega\in A_h^*\) is written in the form \(\omega=\omega_1-\omega_2+i(\omega_3-\omega_4)\).
~~~~

**Correction or proposal**

~~~~text
Putting \(\eta=\eta_1-\eta_2-i(\eta_3-\eta_4)\), we get the desired expression \(\omega=\omega(\pi;\xi,\eta)\). In (4): \(h\in A_h\). And: each \(\omega\in A^*\) is written in the form \(\omega=\omega_1-\omega_2+i(\omega_3-\omega_4)\).
~~~~

**Evidence**

~~~~text
From \(\omega_i(x)=(\pi(x)\xi|\eta_i)\) and the conjugate linearity of the inner product in the second variable, \(\omega(x)=(\pi(x)\xi|\eta_1-\eta_2)+i(\pi(x)\xi|\eta_3-\eta_4)=(\pi(x)\xi|\eta_1-\eta_2-i(\eta_3-\eta_4))\). For \(A=\mathbf C\) and \(\omega(x)=ix\) one has \(\omega_3(x)=x\), \(\xi=\eta_3=1\), and the printed \(\eta=i\) gives the functional \(-ix\). In (4) \(h\) is evaluated at the states of \(A\), and the last paragraph treats the second assertion of the proposition, which is about all \(\omega\in A^*\).
~~~~

**Scope**  
Proposition 2.1 stands as stated.

**Attribution**  
First noted by OpenAI GPT-6 Astra (ChatGPT Pro mode) on 7 December 2026, and worked out by a run of Anthropic Claude Opus 5.6 at effort max. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also agreed with the text. No human has checked it.

[Source](../../SOURCES.md#src-870328b2a9cb66) · OA-TAK1-P121-1 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-TAK1-P138-1

**Documented** · a step in a proof

Chapter III, § 3, Lemma 3.14, p. 138, first line and last line of the display in the proof of Lemma 3.14; p. 137, first line of the lemma

*Version*  
Springer, 1979; the pages are the same in the reprint of 2002, Encyclopaedia of Mathematical Sciences 124

**Reading or claim**

~~~~text
P. 137: It there exists a sequence \(\{\omega_n\}\) … P. 138: Let \(\{x_i\}_{i\in I}\) be a bounded net in \(A_h\) with \(x=\sup x_i\). … \(\omega(x_i)\ge\cdots\ge\omega(x)-\varepsilon\|x\|-\varepsilon-\varepsilon\|x_i\|\ge\omega(x)-(1+2\|x\|)\varepsilon\).
~~~~

**Correction or proposal**

~~~~text
P. 137: If there exists a sequence \(\{\omega_n\}\) … P. 138: Let \(\{x_i\}_{i\in I}\) be a bounded increasing net in \(A_h\) with \(x=\sup x_i\), and let \(\gamma\) be a constant with \(\|x\|\le\gamma\) and \(\|x_i\|\le\gamma\), \(i\in I\). … \(\omega(x_i)\ge\cdots\ge\omega(x)-\varepsilon\|x\|-\varepsilon-\varepsilon\|x_i\|\ge\omega(x)-(1+2\gamma)\varepsilon\).
~~~~

**Evidence**

~~~~text
The last step uses \(\|x_i\|\le\|x\|\), which holds for positive nets but not in \(A_h\): for \(A=\mathbf C\) and the increasing sequence \(-1,0,0,\ldots\) one has \(x=0\) and \(\|x_1\|=1\). A constant \(\gamma\) as above exists because the net is bounded, and it does not depend on \(\varepsilon\).
~~~~

**Scope**  
The lemma stands.

**Attribution**  
First noted by OpenAI GPT-6 Astra (ChatGPT Pro mode) on 7 December 2026, and worked out by a run of Anthropic Claude Opus 5.6 at effort max. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also agreed with the text. No human has checked it.

[Source](../../SOURCES.md#src-870328b2a9cb66) · OA-TAK1-P138-1 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-TAK1-P138-2

**Documented** · a step in a proof

Chapter III, § 3, Proposition 3.15, p. 138, first two sentences of the proof of Proposition 3.15

*Version*  
Springer, 1979; the pages are the same in the reprint of 2002, Encyclopaedia of Mathematical Sciences 124

**Reading or claim**

~~~~text
By Corollary II.4.25, it is sufficient to show that the strong limit of any bounded monotone net in \(\pi_\omega(A)\) is contained in \(\pi_\omega(A)\). Let \(\{x_i\}_{i\in I}\) be any bounded increasing net in \(A\) with \(x=\sup x_i\).
~~~~

**Correction or proposal**

~~~~text
By Corollary II.4.26, it is sufficient to show that … Let \(\{x_i\}_{i\in I}\) be any bounded increasing net in \(A_h\) with \(x=\sup x_i\). And at the end of the proof: “Applying this to nets in \(J=\pi_\omega^{-1}(0)\), we see that \(J\) is monotone closed; hence \(J\) has an identity \(p\), which is a central projection of \(A\), and \(\pi_\omega\) is an isomorphism of \(A(1-p)\) onto \(\pi_\omega(A)\). Therefore every bounded increasing net in \(\pi_\omega(A)_h\) is the image of a bounded increasing net in \(A_h\), and \(\pi_\omega(A)\) is a von Neumann algebra on \(\mathfrak H_\omega\)."
~~~~

**Evidence**

~~~~text
II.4.25 is a remark; the criterion is Corollary II.4.26, p. 99. It asks for the limit of an increasing net \(\{b_i\}\) in \(\pi_\omega(A)_h\), while the proof starts from an increasing net in \(A\), and if \(\pi_\omega\) is not faithful one has to know that \(\{b_i\}\) lifts to an increasing net. The proof on the page supplies this. If \(\{y_i\}\) is a bounded increasing net in \(J_h\) and \(y=\sup y_i\) in \(A_h\), it shows that \(\pi_\omega(y_i)\to\pi_\omega(y)\) strongly, so \(\pi_\omega(y)=0\) and \(y\in J\). By the paragraph after Definition 3.13 the monotone closed algebra \(J\) has an identity \(p\). For \(a\in A\) the elements \(ap\) and \(pa\) are in \(J\), so \(ap=pap=pa\).
~~~~

**Scope**  
The proposition stands, and also Theorem 3.16, where the representation is faithful and no lift is needed.

**Attribution**  
First noted by OpenAI GPT-6 Astra (ChatGPT Pro mode) on 7 December 2026, and worked out by a run of Anthropic Claude Opus 5.6 at effort max. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also agreed with the text. No human has checked it.

[Source](../../SOURCES.md#src-870328b2a9cb66) · OA-TAK1-P138-2 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-TAK1-P143-1

**Documented** · a formula

Chapter III, § 4, Proposition 4.6, p. 143, statement of Proposition 4.6, first line, and first display of its proof

*Version*  
Springer, 1979; the pages are the same in the reprint of 2002, Encyclopaedia of Mathematical Sciences 124

**Reading or claim**

~~~~text
In the statement: the absolute value \(\|\varphi|=\omega\) of \(\varphi\in\mathscr M_*\). In the proof: \(|\langle x,\varphi\rangle|^2\le\langle xx^*,\omega\rangle\langle u^*u,\omega\rangle=\|\omega\|\langle x^*x,\omega\rangle\).
~~~~

**Correction or proposal**

~~~~text
In the statement: the absolute value \(|\varphi|=\omega\) of \(\varphi\in\mathscr M_*\). In the proof: \(|\langle x,\varphi\rangle|^2\le\langle xx^*,\omega\rangle\langle u^*u,\omega\rangle=\|\omega\|\langle xx^*,\omega\rangle\).
~~~~

**Evidence**

~~~~text
With \(\varphi=u\omega\) we have \(\langle x,\varphi\rangle=\langle xu,\omega\rangle\), and the Cauchy–Schwarz inequality gives the factor \(\langle xx^*,\omega\rangle\), which is also the one in the statement. The order matters: for \(\mathscr M=M_2(\mathbf C)\) with matrix units \(e_{ij}\), \(\langle x,\omega\rangle=x_{11}\), \(u=e_{21}\) and \(\varphi=u\omega\), the element \(x=e_{12}\) has \(\langle x,\varphi\rangle=1\) and \(\langle xx^*,\omega\rangle=1\), but \(\langle x^*x,\omega\rangle=0\).
~~~~

**Scope**

~~~~text
The proposition stands with \(xx^*\) as in its statement, and the second half of the proof is unaffected.
~~~~

**Attribution**  
Found by a run of Anthropic Claude Opus 5.6 at effort max that read the volumes for the reference. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also agreed with the text. No human has checked it.

[Source](../../SOURCES.md#src-870328b2a9cb66) · OA-TAK1-P143-1 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA7-C6-2102-11

**Documented** · a formula

Chapter III, § 6, Paragraph before Proposition 6.27, p. 171, first paragraph, sentence beginning "Under the identifications"

*Version*  
Theory of Operator Algebras I, supplied Springer volume (1979), visually inspected. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
Under the identifications of \(B^*\) with \(A^*(1-z)\) and \(\mathscr I^*\) with \(A^*(1-z)\), \(F_{\mathscr I}\) is identified with the quasi-state space \(\mathfrak Q(B)\) of \(B\) and \(F'_{\mathscr I}\) is identified with the state space \(\mathfrak S(\mathscr I)\) of \(\mathscr I\).
~~~~

**Correction or proposal**

~~~~text
Under the identifications of \(B^*\) with \(A^*(1-z)\) and \(\mathscr I^*\) with \(A^*z\), \(F_{\mathscr I}\) is identified with the quasi-state space \(\mathfrak Q(B)\) of \(B\) and \(F'_{\mathscr I}\) is identified with the state space \(\mathfrak S(\mathscr I)\) of \(\mathscr I\).
~~~~

**Evidence**

~~~~text
At the top of the same page \(\mathscr I^*\) and \(\widetilde{\mathscr I}\) are identified with \(A^*z\) and \(\widetilde Az\), where \(z\) is the open central projection supporting \(\mathscr I\); an element of \(A^*(1-z)\) vanishes on \(\mathscr I\). Also \(F'_{\mathscr I}=\{\omega:\omega(z)=1\}\subset A^*z\), as the paragraph itself says.
~~~~

**Scope**  
Proposition 6.27 and everything after it stand as printed.

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2102-11 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-TAK1-P171-1

**Documented** · a step in a proof

Chapter III, § 6, Proposition 6.28(iii), p. 171, first sentence of the proof of Proposition 6.28, and the first display line of its second paragraph

*Version*  
Springer, 1979; the pages are the same in the reprint of 2002, Encyclopaedia of Mathematical Sciences 124

**Reading or claim**

~~~~text
Since \(\widetilde\pi\) is an open continuous map of \(\widetilde A\) onto \(\widetilde B\) in the norm topology, (iii) follows from (ii). … By the normality of \(\widetilde\pi\), we have \(\widetilde\pi((A_h)^m)\subset(B_h)^m\), so that \(\widetilde\pi([(A_h)^m]^-)=[(B_h)^m]^-\).
~~~~

**Correction or proposal**

~~~~text
In the second sentence \(\subset\) in place of the second equality sign. For (iii): “By (ii) and the continuity of \(\widetilde\pi\) the left side is contained in the right side. Conversely, let \(z\) be the central projection supporting \(\pi^{-1}(0)\), identify \(\widetilde B\) with \(\widetilde A(1-z)\), and let \(y\in[(B_{\mathrm I,h})^m]^-\) and \(\beta\ge\|y\|\). Then \(\xi_x\) is lower semicontinuous on \(\mathfrak S(A)\) for \(x=y+\beta z\), so that \(x\in[(A_{\mathrm I,h})^m]^-\) by Theorem 6.15, and \(\widetilde\pi(x)=y\)."
~~~~

**Evidence**

~~~~text
An open continuous linear map \(q\) need not satisfy \(q(\overline T)=\overline{q(T)}\) for a given set \(T\): the projection \((s,t)\mapsto t\) of \(\mathbf R^2\) maps the closed set \(\{(n,1/n):n\ge1\}\) onto a set that is not closed. Here one can argue as follows. Let \(\omega_i\to\omega\) in \(\mathfrak S(A)\). Passing to a subnet, let \((1-z)\omega_i\to\rho\) and \(z\omega_i\to\sigma\) in \(\mathfrak Q(A)\), so \(\omega=\rho+\sigma\). The norm is additive on \(A_+^*\) and lower semicontinuous, and \(\|\rho\|+\|\sigma\|=1=\|(1-z)\omega_i\|+\|z\omega_i\|\); hence \(\|(1-z)\omega_i\|\to\|\rho\|\) and \(\|z\omega_i\|\to\|\sigma\|\). The functional \(\rho\) vanishes on \(\pi^{-1}(0)\), so it belongs to \(B^*\). By Theorem 6.15 \(\xi_y\) is lower semicontinuous on \(\mathfrak S(B)\); applied to the normalized functionals this gives \(\liminf\langle y,(1-z)\omega_i\rangle\ge\langle y,\rho\rangle\), which is clear if \(\rho=0\). Since \(x\le\beta1\), \[\liminf\langle x,\omega_i\rangle\ge\langle y,\rho\rangle+\beta\|\sigma\|\ge\langle x,\rho\rangle+\langle x,\sigma\rangle=\langle x,\omega\rangle .\]
~~~~

**Scope**  
The proposition stands in all three parts; the proofs of (i) and (ii) stand with the inclusion sign.

**Attribution**  
First noted by OpenAI GPT-6 Astra (ChatGPT Pro mode) on 7 December 2026, and worked out by a run of Anthropic Claude Opus 5.6 at effort max. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also agreed with the text. No human has checked it.

[Source](../../SOURCES.md#src-870328b2a9cb66) · OA-TAK1-P171-1 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-TAK1-P178-1

**Documented** · a formula

Chapter III, § 6, Theorem 6.39, p. 178, first two lines (end of the proof of Theorem 6.39); also p. 177, last line but two of the proof of Theorem 6.37

*Version*  
Springer, 1979; the pages are the same in the reprint of 2002, Encyclopaedia of Mathematical Sciences 124

**Reading or claim**

~~~~text
Let \(q_k\) be a projection in \(M_u\) with \(q_kz=p_k\) for each \(k=1,2,\ldots\). Let \(y=\sum_{k=1}^\infty2^{-k}p_k\in M_u\). It follows that \(yz=x\). (P. 177: \(\pi_0(a)\le\|\pi_0(a)\|^1\).)
~~~~

**Correction or proposal**

~~~~text
Let \(q_k\) be a projection in \(M_u\) with \(q_kz=p_k\) for each \(k=1,2,\ldots\). Let \(y=\sum_{k=1}^\infty2^{-k}q_k\in M_u\). It follows that \(yz=x\). (P. 177: \(\pi_0(a)\le\|\pi_0(a)\|1\).)
~~~~

**Evidence**

~~~~text
The sum with \(p_k\) is \(x\) itself, and that \(x\) belongs to \(zM_u\) is what is to be shown. The partial sums with \(q_k\) belong to \(M_u\) and converge uniformly, so \(y\in M_u\) by Proposition 6.32(i), and \(yz=\sum_{k=1}^\infty2^{-k}q_kz=\sum_{k=1}^\infty2^{-k}p_k=x\).
~~~~

**Scope**  
The theorem stands as stated.

**Attribution**  
First noted by OpenAI GPT-6 Astra (ChatGPT Pro mode) on 7 December 2026, and worked out by a run of Anthropic Claude Opus 5.6 at effort max. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also agreed with the text. No human has checked it.

[Source](../../SOURCES.md#src-870328b2a9cb66) · OA-TAK1-P178-1 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-TAK1-P187-1

**Documented** · an exercise

Chapter IV, § 1, Exercise 1(j), (l), p. 187, Exercise 1, (j) and (l)

*Version*  
Springer, 1979; the pages are the same in the reprint of 2002, Encyclopaedia of Mathematical Sciences 124

**Reading or claim**

~~~~text
(j) Show that \(e\) and \(f\) are central projections in \(\pi(\mathscr M)\). (l) … is decomposed into the sum of a homomorphism and of an antihomomorphism by a central projection of \(\pi(\mathscr M)\).
~~~~

**Correction or proposal**

~~~~text
(j) Show that \(e\) and \(f\) are central projections in the von Neumann algebra \(\pi(\mathscr M)''\) generated by \(\pi(\mathscr M)\). (l) … is decomposed into the sum of a homomorphism and of an antihomomorphism by a central projection of \(\pi(\mathscr M)''\).
~~~~

**Evidence**

~~~~text
The set \(\pi(\mathscr M)\) is closed under the Jordan product but need not be an algebra, and it need not contain \(e\). Let \(\mathscr M=M_n(\mathbf C)\), \(n\ge2\), \(\mathscr N=\mathscr M\oplus\mathscr M\) and \(\pi(x)=x\oplus{}^tx\). Then \(v_{i,j}=u_{i,j}\oplus0\), \(w_{i,j}=0\oplus u_{i,j}\), so \(e=1\oplus0\) and \(f=0\oplus1\), and these are not of the form \(x\oplus{}^tx\). They belong to the algebra generated by \(\pi(\mathscr M)\), which is \(\mathscr N\).
~~~~

**Scope**

~~~~text
The other parts of the exercise stand. Exercise 2(b) on p. 188 is already formulated with a central projection of \(\widetilde B\).
~~~~

**Attribution**  
First noted by OpenAI GPT-6 Astra (ChatGPT Pro mode) on 7 December 2026, and worked out by a run of Anthropic Claude Opus 5.6 at effort max. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also agreed with the text. No human has checked it.

[Source](../../SOURCES.md#src-870328b2a9cb66) · OA-TAK1-P187-1 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-TAK1-P184-1

**Documented** · a formula

Chapter IV, § 1, Proposition 1.4, p. 184, proof of Proposition 1.4, third line

*Version*  
Springer, 1979; the pages are the same in the reprint of 2002, Encyclopaedia of Mathematical Sciences 124

**Reading or claim**

~~~~text
Then we have \(U_i^*xU_j=0\), \(i\ne j\); \(U_ixU_i^*=U_jxU_j^*\). Put \(x_1=U_ixU_i^*\). Then \(x_1\) is in \(\mathscr L(\mathfrak H_1)\).
~~~~

**Correction or proposal**

~~~~text
Then we have \(U_i^*xU_j=0\), \(i\ne j\); \(U_i^*xU_i=U_j^*xU_j\). Put \(x_1=U_i^*xU_i\). Then \(x_1\) is in \(\mathscr L(\mathfrak H_1)\).
~~~~

**Evidence**

~~~~text
By (3), \(U_i\) maps \(\mathfrak H_1\) into \(\mathfrak H=\mathfrak H_1\otimes\mathfrak H_2\), so that for \(x\in\mathscr L(\mathfrak H)\) the operator on \(\mathfrak H_1\) is \(U_i^*xU_i=x_{i,i}\). If \(x\) commutes with \(U_iU_j^*\), then multiplying \(xU_iU_j^*=U_iU_j^*x\) by \(U_i^*\) on the left and by \(U_j\) on the right gives \(U_i^*xU_i=U_j^*xU_j\), because \(U_i^*U_i=1\).
~~~~

**Scope**

~~~~text
The proposition and the rest of its proof stand; the matrix coefficients on p. 183 are already defined as \(x_{i,j}=U_i^*xU_j\).
~~~~

**Attribution**  
Found by a run of Anthropic Claude Opus 5.6 at effort max that read the volumes for the reference. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also agreed with the text. No human has checked it.

[Source](../../SOURCES.md#src-870328b2a9cb66) · OA-TAK1-P184-1 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-TAK1-P184-2

**Documented** · a formula

Chapter IV, § 1, Proposition 1.6, p. 184, proof of Proposition 1.6, first line and the line after (9)

*Version*  
Springer, 1979; the pages are the same in the reprint of 2002, Encyclopaedia of Mathematical Sciences 124

**Reading or claim**

~~~~text
Let \(u_{i,j}=(\xi|\varepsilon_j)\varepsilon_i\), \(\xi\in\mathfrak H_2\); and after (9): if the matrix coefficients of \(x\) belong to \(\mathscr M_1\), then \(x\) is in \(\mathscr M_1\mathbin{\overline\otimes}\mathscr L(\mathfrak H)\).
~~~~

**Correction or proposal**

~~~~text
Let \(u_{i,j}\xi=(\xi|\varepsilon_j)\varepsilon_i\), \(\xi\in\mathfrak H_2\); and after (9): if the matrix coefficients of \(x\) belong to \(\mathscr M_1\), then \(x\) is in \(\mathscr M_1\mathbin{\overline\otimes}\mathscr L(\mathfrak H_2)\).
~~~~

**Evidence**

~~~~text
The operators \(u_{i,j}\) act on \(\mathfrak H_2\), the terms \(x_{i,j}\otimes u_{i,j}\) of (9) lie in \(\mathscr M_1\mathbin{\overline\otimes}\mathscr L(\mathfrak H_2)\), and this is the algebra in assertion (iii).
~~~~

**Scope**  
The proposition and its proof stand.

**Attribution**  
Found by a run of Anthropic Claude Opus 5.6 at effort max that read the volumes for the reference. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also agreed with the text. No human has checked it.

[Source](../../SOURCES.md#src-870328b2a9cb66) · OA-TAK1-P184-2 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA7-C6-2110-16

**Documented** · a formula

Chapter IV, § 2, Sentence before (2), p. 188, second line of the paragraph after (1)

*Version*  
Theory of Operator Algebras I, supplied 1979 volume, visual inspection. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
… with a subspace of \(\mathscr L(E_1^*,E_2)\) or \(\mathscr L(E_2,E_1^*)\).
~~~~

**Correction or proposal**

~~~~text
… with a subspace of \(\mathscr L(E_1^*,E_2)\) or \(\mathscr L(E_2^*,E_1)\).
~~~~

**Evidence**

~~~~text
The second realization is the map \(\Phi(x)^*\) of (2*): for \(g\in E_2^*\) it gives \(\sum_{i=1}^n\langle x_{2,i},g\rangle x_{1,i}\in E_1\), so it is an operator from \(E_2^*\) into \(E_1\). The space \(\mathscr L(E_2,E_1^*)\) appears in Theorem 2.3 as the conjugate space of \(E_1\otimes_\gamma E_2\), not as a space containing \(E_1\otimes E_2\).
~~~~

**Scope**  
Formulas (2) and (2\*), Proposition 2.1 and Theorem 2.3 stand as printed.

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2110-16 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-TAK1-P196-1

**Documented** · a formula

Chapter IV, § 3, Theorem 3.6 (proof), p. 196, displays for \\((\\pi\_0(a)\\xi\|\\pi\_0(a)\\xi)\\) and \\((\\rho\_0(b)\\xi\|\\rho\_0(b)\\xi)\\)

*Version*  
Springer, 1979; the pages are the same in the reprint of 2002, Encyclopaedia of Mathematical Sciences 124

**Reading or claim**

~~~~text
\(\sum_{j=1}^m\xi_j\otimes\varepsilon_j\) (third and fourth line of the first display, and third line of the second display); \(\widetilde\varphi_n(\widetilde x^*\widetilde x)\) (fourth line).
~~~~

**Correction or proposal**

~~~~text
\(\sum_{j=1}^n\xi_j\otimes\varepsilon_j\) in the three places; \(\varphi_n(\widetilde x^*\widetilde x)\).
~~~~

**Evidence**

~~~~text
The same vector \(\sum_{i=1}^n\xi_i\otimes\varepsilon_i\) stands in both places of the inner product, and the map on \(M_n(A)\) is called \(\varphi_n\) everywhere else.
~~~~

**Scope**  
The proof stands.

**Attribution**  
Found by a run of Anthropic Claude Opus 5.6 at effort max that read the volumes for the reference. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also agreed with the text. No human has checked it.

[Source](../../SOURCES.md#src-870328b2a9cb66) · OA-TAK1-P196-1 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-TAK1-P195-1

**Documented** · a statement that has to be changed

Chapter IV, § 3, Theorem 3.6(iii), p. 195, Theorem 3.6(iii), second line

*Version*  
Springer, 1979; the pages are the same in the reprint of 2002, Encyclopaedia of Mathematical Sciences 124

**Reading or claim**

~~~~text
the triple of a representation \(\{\pi,\mathfrak K\}\) of \(A\), a normal faithful representation \(\rho\) of \(\varphi(A)'\) on \(\mathfrak K\), and a bounded operator \(V\) of \(\mathfrak H\) into \(\mathfrak K\) is unique
~~~~

**Correction or proposal**

~~~~text
the triple of a representation \(\{\pi,\mathfrak K\}\) of \(A\), a normal representation \(\rho\) of \(\varphi(A)'\) on \(\mathfrak K\), and a bounded operator \(V\) of \(\mathfrak H\) into \(\mathfrak K\) is unique
~~~~

**Evidence**

~~~~text
The representation \(\rho\) of (ii) need not be faithful: for \(\varphi=0\) one has \(\mathfrak K=\{0\}\), while \(\varphi(A)'=\mathscr L(\mathfrak H)\). In general \(\rho(x)\pi(a)V\xi=\pi(a)Vx\xi\) and \((\pi(a)Vx\xi|\pi(b)V\eta)=(x\xi|\varphi(a^*b)\eta)\), so \(\rho(x)=0\) if and only if the range of \(x\) is orthogonal to \([\varphi(A)\mathfrak H]\). Hence the kernel of \(\rho\) is \(\varphi(A)'(1-p)\), where \(p\), the projection of \(\mathfrak H\) onto \([\varphi(A)\mathfrak H]\), is a central projection of \(\varphi(A)'\), and \(\rho\) is faithful if and only if \([\varphi(A)\mathfrak H]=\mathfrak H\).
~~~~

**Scope**  
The existence in (ii), where the word does not occur, and the uniqueness in (iii) with its proof on pp. 198-199 stand.

**Attribution**  
First noted by OpenAI GPT-6 Astra (ChatGPT Pro mode) on 7 December 2026, and worked out by a run of Anthropic Claude Opus 5.6 at effort max. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also agreed with the text. No human has checked it.

[Source](../../SOURCES.md#src-870328b2a9cb66) · OA-TAK1-P195-1 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-TAK1-P204-1

**Documented** · a step in a proof

Chapter IV, § 4, Corollary 4.3, pp. 204-205, statement of Corollary 4.3 and the sentence "Define a \\(C^\*\\)-norm \\(\\beta\_0\\)" in its proof

*Version*  
Springer, 1979; the pages are the same in the reprint of 2002, Encyclopaedia of Mathematical Sciences 124

**Reading or claim**

~~~~text
Let \((A_1)_{\mathrm I}\) and \((A_2)_{\mathrm I}\) be the \(C^*\)-algebras obtained by adjunction of identities to \(A_1\) and \(A_2\). … It is clear that \(\pi_0\) extends \(\pi\). Define a \(C^*\)-norm \(\beta_0\) of \((A_1)_{\mathrm I}\otimes(A_2)_{\mathrm I}\) by \(\|x\|_{\beta_0}=\|\pi_0(x)\|\).
~~~~

**Correction or proposal**

~~~~text
In the statement one may add: where \((A_i)_{\mathrm I}=A_i\) if \(A_i\) is unital. In the proof, after “It is clear that \(\pi_0\) extends \(\pi\)": “Furthermore, \(\pi_0\) is faithful. If \(\pi_0(a)=0\), then \(\pi(a(x_1\otimes x_2))=0\) and hence \(a(x_1\otimes x_2)=0\) for every \(x_1\in A_1\) and \(x_2\in A_2\), which implies that \(a=0\)."
~~~~

**Evidence**

~~~~text
The function \(\|\pi_0(\cdot)\|\) is a norm only if \(\pi_0\) is faithful on the algebraic tensor product. For the last step write \(a=\sum_{i=1}^na_i\otimes b_i\) with \(b_1,\ldots,b_n\in(A_2)_{\mathrm I}\) linearly independent. Let \(x_1\in A_1\) and \(\varphi\in A_1^*\). From \(\sum_i\varphi(a_ix_1)b_ix_2=0\) for every \(x_2\in A_2\) we get \(\sum_i\varphi(a_ix_1)b_i=0\), because an element \(b\in(A_2)_{\mathrm I}\) with \(bA_2=\{0\}\) is \(0\) (proof of Proposition I.1.5). Hence \(\varphi(a_ix_1)=0\) for all \(\varphi\) and \(x_1\), so \(a_iA_1=\{0\}\) and \(a_i=0\) for the same reason. The convention for unital algebras is needed for this: if one adjoins a further identity to \(A_1=\mathbf C\), then \(\pi_1^0(x+\lambda1)=x+\lambda\) vanishes at \(x=-1\), \(\lambda=1\).
~~~~

**Scope**  
The corollary stands, and also the reduction to unital algebras that is drawn from it on p. 205.

**Attribution**  
First noted by OpenAI GPT-6 Astra (ChatGPT Pro mode) on 7 December 2026, and worked out by a run of Anthropic Claude Opus 5.6 at effort max. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also agreed with the text. No human has checked it.

[Source](../../SOURCES.md#src-870328b2a9cb66) · OA-TAK1-P204-1 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-TAK1-P203-1

**Documented** · a formula

Chapter IV, § 4, Formula (2) and Lemma 4.1 (proof), p. 203, second line of (2), and last display

*Version*  
Springer, 1979; the pages are the same in the reprint of 2002, Encyclopaedia of Mathematical Sciences 124

**Reading or claim**

~~~~text
\(\|x^*x\|_\beta=\|x\|^2\); and \(\varphi(a)=\sum_{k,l=1}^m\sum_{i,j=1}^{n_k}(\pi(ay_{1,i}^k\otimes y_{2,i}^k)\xi_k|\pi(y_{1,y}^l\otimes y_{2,j}^l)\xi_l)\).
~~~~

**Correction or proposal**

~~~~text
\(\|x^*x\|_\beta=\|x\|_\beta^2\); and \(\varphi(a)=\sum_{k,l=1}^m\sum_{i=1}^{n_k}\sum_{j=1}^{n_l}(\pi(ay_{1,i}^k\otimes y_{2,i}^k)\xi_k|\pi(y_{1,j}^l\otimes y_{2,j}^l)\xi_l)\).
~~~~

**Evidence**

~~~~text
The norm on the right of (2) is \(\beta\). In the second formula the index \(j\) belongs to the vector \(\sum_{l}\sum_{j}\pi(y_{1,j}^l\otimes y_{2,j}^l)\xi_l\), so it runs up to \(n_l\) (also in the first three lines on p. 204).
~~~~

**Scope**  
Lemma 4.1 and its proof stand.

**Attribution**  
Found by a run of Anthropic Claude Opus 5.6 at effort max that read the volumes for the reference. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also agreed with the text. No human has checked it.

[Source](../../SOURCES.md#src-870328b2a9cb66) · OA-TAK1-P203-1 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA7-C7-2162-01

**Documented** · a formula

Chapter IV, § 4, Lemma 4.4, p. 205, proof of Lemma 4.4(i), second display line

*Version*  
Takesaki, M. (1979). Theory of Operator Algebras I. Springer. Supplied purchased edition. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
\(x=\dfrac14\sum_{i=1}^n\{(x_{1,j}+x_{1,j}^*)\otimes(x_{2,j}+x_{2,j}^*)-i(x_{1,j}-x_{2,j}^*)\otimes i(x_{1,j}-x_{2,j}^*)\}\)
~~~~

**Correction or proposal**

~~~~text
\(x=\dfrac14\sum_{j=1}^n\{(x_{1,j}+x_{1,j}^*)\otimes(x_{2,j}+x_{2,j}^*)-i(x_{1,j}-x_{1,j}^*)\otimes i(x_{2,j}-x_{2,j}^*)\}\)
~~~~

**Evidence**

~~~~text
With \(a=x_{1,j}\) and \(b=x_{2,j}\) one has \((a+a^*)\otimes(b+b^*)+(a-a^*)\otimes(b-b^*)=2(a\otimes b+a^*\otimes b^*)\), and \(-i(a-a^*)\otimes i(b-b^*)=(a-a^*)\otimes(b-b^*)\); summation over \(j\) and division by 4 give \(\frac12(x+x^*)\). All four factors are self-adjoint, as the conclusion \(x\in A_{1,h}\otimes A_{2,h}\) requires. In the printed form the difference \(x_{1,j}-x_{2,j}^*\) mixes the two algebras.
~~~~

**Scope**  
Lemma 4.4 and its later use in Volume III (proof of Lemma 4.5 of Chapter XV) stand.

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2162-01 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA7-C7-2162-03

**Documented** · a formula

Chapter IV, § 4, Lemma 4.4, p. 205, proof of Lemma 4.4(ii), second display line

*Version*  
Takesaki, M. (1979). Theory of Operator Algebras I. Springer. Supplied purchased edition. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
\(x_1\otimes x_2\le x_1^+\otimes x_2^++x_1^-\otimes x_2^-\le 2\|x_1\|\|x_1\|1.\)
~~~~

**Correction or proposal**

~~~~text
\(x_1\otimes x_2\le x_1^+\otimes x_2^++x_1^-\otimes x_2^-\le 2\|x_1\|\|x_2\|1.\)
~~~~

**Evidence**

~~~~text
Each of the two positive terms is at most \(\|x_1\|\|x_2\|1\) by the first sentence of the proof of (ii). For \(A_1=A_2=\mathbf C\), \(x_1=1\), \(x_2=3\) the left side is 3 and the printed right side is 2.
~~~~

**Scope**

~~~~text
The next sentence, \(x\le2\sum_{i=1}^n\|x_{1,i}\|\|x_{2,i}\|1\), already has the right norms; the lemma and the estimate quoted from its proof on p. 206 stand.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2162-03 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA7-C7-2162-02

**Documented** · a formula

Chapter IV, § 4, Lemma 4.4, p. 205, proof of Lemma 4.4(ii), third line

*Version*  
Takesaki, M. (1979). Theory of Operator Algebras I. Springer. Supplied purchased edition. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
\(x_i=x_i^+-x_i^-\) with \(x_i^+,x_i^-\in A_{i,+}\) for \(i=1,2\), and \(\|x_i^+\|\le\|x_i\|\), \(\|x_i^-\|\le\|x\|\).
~~~~

**Correction or proposal**

~~~~text
\(x_i=x_i^+-x_i^-\) with \(x_i^+,x_i^-\in A_{i,+}\) for \(i=1,2\), and \(\|x_i^+\|\le\|x_i\|\), \(\|x_i^-\|\le\|x_i\|\).
~~~~

**Evidence**

~~~~text
The index \(i\) is missing in the last norm; the estimate concerns the negative part of \(x_i\in A_{i,h}\).
~~~~

**Scope**  
The proof uses the bound with the index, and it stands.

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2162-02 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-TAK1-P251-2

**Documented** · an exercise

Chapter IV, § 6, Exercise 3(b), p. 251, Exercise 3(b)

*Version*  
Springer, 1979; the pages are the same in the reprint of 2002, Encyclopaedia of Mathematical Sciences 124

**Reading or claim**

~~~~text
Show that the closure \(\overline F_\varphi\) of \(F_\varphi\) in \(\mathfrak S\) is a simplex if and only if \(\pi_\varphi(A)'\) is abelian.
~~~~

**Correction or proposal**

~~~~text
Show that the cone \(\{\lambda\psi:\psi\in F_\varphi,\ \lambda\ge0\}\) is a lattice in its own order if and only if \(\pi_\varphi(A)'\) is abelian; hence \(\pi_\varphi(A)'\) is abelian if the closure \(\overline F_\varphi\) of \(F_\varphi\) in \(\mathfrak S\) is a simplex.
~~~~

**Evidence**

~~~~text
The converse of the last assertion does not hold in general, because the closure can contain new states with several decompositions. Let \(A\) be the \(C^*\)-algebra of all convergent sequences \(x=\{x_n\}\) in \(M_2(\mathbf C)\), \(x_\infty=\lim x_n\), and let \(\zeta_1=\varepsilon_1\), \(\zeta_2=(\varepsilon_1+\varepsilon_2)/\sqrt2\), \(\zeta_3=\varepsilon_2\), \(\zeta_4=(\varepsilon_1-\varepsilon_2)/\sqrt2\). Put \(\xi_n=\zeta_j\) if \(n\equiv j\) modulo 4, \(\omega_n(x)=(x_n\xi_n|\xi_n)\) and \(\varphi=\sum_{n=1}^\infty2^{-n}\omega_n\). Then \(\pi_\varphi\) acts on \(l^2(\mathbf N;\mathbf C^2)\) by \((\pi_\varphi(x)\eta)_n=x_n\eta_n\) with the cyclic vector \(\{2^{-n/2}\xi_n\}\), and \(\pi_\varphi(A)'=l^\infty(\mathbf N)\) is abelian. Since \(\omega_n\le2^n\varphi\), every \(\omega_n\) is in \(F_\varphi\), and so \(\overline F_\varphi\) contains the four states \(\rho_j(x)=(x_\infty\zeta_j|\zeta_j)\). They are pure states of \(A\), hence extreme points of \(\overline F_\varphi\), and \(\frac12(\rho_1+\rho_3)=\frac12(\rho_2+\rho_4)\) is the state \(x\mapsto\frac12\mathrm{Tr}(x_\infty)\). This point is the barycenter of two boundary measures, so \(\overline F_\varphi\) is not a simplex (Exercise 2(a)). For the suggested form: \(\theta_\varphi\) is an order isomorphism of \(\pi_\varphi(A)'_+\) onto the cone, and if \(\overline F_\varphi\) is a simplex, then the cone of its face \(F_\varphi\) is a hereditary part of a lattice cone and so is a lattice itself.
~~~~

**Scope**

~~~~text
Part (a) stands, and so does Lemma 6.26, which gives the uniqueness of the maximal measure for the state \(\varphi\) itself. Exercise 5(c) on p. 252 is affected in the same way (see the note there).
~~~~

**Attribution**  
First noted by OpenAI GPT-6 Astra (ChatGPT Pro mode) on 7 December 2026, and worked out by a run of Anthropic Claude Opus 5.6 at effort max. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also agreed with the text. No human has checked it.

[Source](../../SOURCES.md#src-870328b2a9cb66) · OA-TAK1-P251-2 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-TAK1-P252-1

**Documented** · an exercise

Chapter IV, § 6, Exercise 5(c), p. 252, Exercise 5(c), first sentence

*Version*  
Springer, 1979; the pages are the same in the reprint of 2002, Encyclopaedia of Mathematical Sciences 124

**Reading or claim**

~~~~text
Show that the closure \(F_\varphi^G\) of the smallest face \(F_\varphi^G\) of \(\mathfrak S^G\) containing \(\varphi\) is a simplex if the conditions in (a) hold. Hence \(\varphi\) is the barycenter of a unique orthogonal boundary measure on \(\mathfrak S^G\) …
~~~~

**Correction or proposal**

~~~~text
Show that the cone \(\{\lambda\psi:\psi\in F_\varphi^G,\ \lambda\ge0\}\) generated by the smallest face \(F_\varphi^G\) of \(\mathfrak S^G\) containing \(\varphi\) is a lattice in its own order if the conditions in (a) hold. Hence \(\varphi\) is the barycenter of a unique orthogonal boundary measure on \(\mathfrak S^G\) …
~~~~

**Evidence**

~~~~text
The conditions in (a) are not inherited by the limits of states in \(F_\varphi^G\). Take \(A\), \(\xi_n\), \(\omega_n\), \(\varphi\) and \(\rho_1,\ldots,\rho_4\) as in the note on Exercise 3(b), let \(p_n\) be the projection of \(\mathbf C^2\) onto \(\mathbf C\xi_n\), and let \(G\) be the group of all sequences \(s=\{s_n\}\) of complex numbers of absolute value 1 with \(s_n=1\) except for finitely many \(n\). It acts by \(\alpha_s(x)_n=u_nx_nu_n^*\), \(u_n=p_n+s_n(1-p_n)\). Every \(\omega_n\) is invariant, \(U_\varphi(s)\) is the direct sum of the \(u_n\), and \(\mathfrak H_0\) is the closed span of the vectors \(\xi_n\) in the \(n\)-th places. So \(e_0\pi_\varphi(x)e_0\) is the direct sum of the \(\omega_n(x)p_n\), and \(e_0\pi_\varphi(A)e_0\) is commutative. But \(\omega_n\in F_\varphi^G\), and the closure of \(F_\varphi^G\) contains the pure states \(\rho_j\) with \(\frac12(\rho_1+\rho_3)=\frac12(\rho_2+\rho_4)\); it is not a simplex. In the suggested form the cone is isomorphic to the positive cone of \(\pi_\varphi(A)'\cap U_\varphi(G)'\), which is abelian by (b).
~~~~

**Scope**

~~~~text
The second sentence of (c) stands: the uniqueness of the maximal measure for \(\varphi\) follows from the lattice property of the cone, as in Lemma 6.26. Part (d) stands, because there the conditions hold for every invariant state.
~~~~

**Attribution**  
Found by a run of Anthropic Claude Opus 5.6 at effort max that read the volumes for the reference. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also agreed with the text. No human has checked it.

[Source](../../SOURCES.md#src-870328b2a9cb66) · OA-TAK1-P252-1 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-TAK1-P241-2

**Documented** · a formula

Chapter IV, § 6, Proposition 6.23 (proof), Lemma 6.33 (proof), Exercise 3(a), p. 241, proof of Proposition 6.23, from "Hence \\(\\mathscr C\_0\\) is maximal abelian" to "Therefore, we get"; p. 250, third line from the end of the proof of Lemma 6.33; p. 251, Exercise 3(a)

*Version*  
Springer, 1979; the pages are the same in the reprint of 2002, Encyclopaedia of Mathematical Sciences 124

**Reading or claim**

~~~~text
P. 241: "hence \(\mathscr C_0=\mathscr C\)"; "\((\pi_\varphi(a)\theta(f)\xi_\varphi|\xi_\varphi=(e\pi_\varphi(a)e\theta(f)\xi_\varphi|\xi_\varphi)=(\theta(a)\theta(f)\xi_\varphi|\xi_\varphi)\)"; "Therefore, we get \(\theta=\theta_\mu\)". P. 250: "\(\pi_\omega(k)=\omega(k)1\)". P. 251: "\(\pi(A)'\) is finite dimensional".
~~~~

**Correction or proposal**

~~~~text
P. 241: "hence \(\mathscr C_0=\mathscr C_e\)"; "\((\pi_\varphi(a)\overline\theta(f)\xi_\varphi|\xi_\varphi)=(e\pi_\varphi(a)e\overline\theta(f)\xi_\varphi|\xi_\varphi)=(\theta(a)\overline\theta(f)\xi_\varphi|\xi_\varphi)\)"; "Therefore, we get \(\overline\theta=\theta_\mu\)". P. 250: "\(\widetilde\pi_\omega(k)=\omega(k)1\)". P. 251: "\(\pi_\varphi(A)'\) is finite dimensional".
~~~~

**Evidence**

~~~~text
On p. 241 \(\theta\) is defined on \(A\) only; for \(f\in L^\infty(\mu)\) the map is the normal extension of \(\overline\theta\), which the text also writes \(\overline\theta\) in "\(\overline\theta(L^\infty(\mu))=\mathscr C\)", and it is this map that the display identifies with the \(\theta_\mu\) that belongs to the measure \(\mu\). The algebra \(\mathscr C_0\) acts on \(e\mathfrak H_\varphi\), so it is equal to \(\mathscr C_e\), as the next sentence says. The first inner product lacks its closing parenthesis. On p. 250 \(k\) is a central element of the second conjugate space of \(A\), and the display above has \(\widetilde\pi_\omega(k)\). On p. 251 the representation is \(\pi_\varphi\), as in the hint and in (b).
~~~~

**Scope**  
Proposition 6.23, Lemma 6.33 and Exercise 3(a) stand.

**Attribution**  
Found by a run of Anthropic Claude Opus 5.6 at effort max that read the volumes for the reference. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also agreed with the text. No human has checked it.

[Source](../../SOURCES.md#src-870328b2a9cb66) · OA-TAK1-P241-2 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-TAK1-P241-1

**Documented** · a formula

Chapter IV, § 6, Proposition 6.23, p. 241, proof of Proposition 6.23, line 7

*Version*  
Springer, 1979; the pages are the same in the reprint of 2002, Encyclopaedia of Mathematical Sciences 124

**Reading or claim**

~~~~text
Therefore, for each \(a\in A\), there exists a unique element, say \(\theta(a)\), of \(\mathscr C\) such that \(\pi_\varphi(a)\xi_\varphi=\theta(a)\xi_\varphi\).
~~~~

**Correction or proposal**

~~~~text
Therefore, for each \(a\in A\), there exists a unique element, say \(\theta(a)\), of \(\mathscr C\) such that \(e\pi_\varphi(a)\xi_\varphi=\theta(a)\xi_\varphi\).
~~~~

**Evidence**

~~~~text
The line before gives \(e\pi_\varphi(A)e\subset\mathscr C_e\), hence \(e\pi_\varphi(a)\xi_\varphi=e\pi_\varphi(a)e\xi_\varphi\in\mathscr C\xi_\varphi\). Without \(e\) the vector need not lie in \([\mathscr C\xi_\varphi]\): for the normalized trace \(\varphi\) of \(A=M_2(\mathbf C)\), acting on \(\mathfrak H_\varphi=M_2(\mathbf C)\) from the left, and for \(\mathscr C\) the diagonal matrices acting from the right, \([\mathscr C\xi_\varphi]\) consists of the diagonal matrices, while \(\pi_\varphi(e_{12})\xi_\varphi=e_{12}\); here \(\theta(e_{12})=0\).
~~~~

**Scope**

~~~~text
The rest of the proof uses the relation in this form (last line of the page: \(\theta_\mu(\widetilde a)\xi_\varphi=e\pi_\varphi(a)\xi_\varphi\)); the proposition stands.
~~~~

**Attribution**  
First noted by OpenAI GPT-6 Astra (ChatGPT Pro mode) on 7 December 2026, and worked out by a run of Anthropic Claude Opus 5.6 at effort max. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also agreed with the text. No human has checked it.

[Source](../../SOURCES.md#src-870328b2a9cb66) · OA-TAK1-P241-1 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-TAK1-P239-1

**Documented** · a formula

Chapter IV, § 6, Theorem 6.19 and Proposition 6.21, p. 239, proof of Theorem 6.19, (ii) implies (iii), first line; p. 240, proof of Proposition 6.21, first line and line 7

*Version*  
Springer, 1979; the pages are the same in the reprint of 2002, Encyclopaedia of Mathematical Sciences 124

**Reading or claim**

~~~~text
P. 239: Let \(\theta_\varphi\) be the completely positive map of \(\pi_\varphi(A)\) into \(A^*\). P. 240: By Theorem 6.18, \(\theta_\mu\) is injective; and: if \(\mu=\frac12(\mu_1+\mu_2)\) for some \(\mu_1,\mu_2\in M_\varphi^+(\mathfrak S)\), then \(0\le\mu_i\le2\varphi\).
~~~~

**Correction or proposal**

~~~~text
P. 239: Let \(\theta_\varphi\) be the completely positive map of \(\pi_\varphi(A)'\) into \(A^*\). P. 240: By Theorem 6.19, \(\theta_\mu\) is injective; and: if \(\mu=\frac12(\mu_1+\mu_2)\) for some \(\mu_1,\mu_2\in M_\varphi^+(\mathfrak S)\), then \(0\le\mu_i\le2\mu\).
~~~~

**Evidence**

~~~~text
In the proof of Proposition 6.18 the map \(\theta_\varphi\) is defined on the commutant \(\pi_\varphi(A)'\). The injectivity of \(\theta_\mu\) for an orthogonal measure is the last sentence of Theorem 6.19; 6.18 is a proposition and does not contain it. The \(\mu_i\) are measures on \(\mathfrak S\) and \(\mu_i\le\mu_1+\mu_2=2\mu\), which gives the densities \(0\le h_i\le2\) of the next line.
~~~~

**Scope**  
Both proofs stand with these three symbols.

**Attribution**  
Found by a run of Anthropic Claude Opus 5.6 at effort max that read the volumes for the reference. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also agreed with the text. No human has checked it.

[Source](../../SOURCES.md#src-870328b2a9cb66) · OA-TAK1-P239-1 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-TAK1-P251-1

**Documented** · a step in a proof

Chapter IV, § 6, Theorem 6.34, p. 251, definition of \\(\\mathfrak S(m;n;h;u\_1,\\ldots,u\_r;x)\\) and formula for \\(\\mathfrak F\\) in the proof of Theorem 6.34

*Version*  
Springer, 1979; the pages are the same in the reprint of 2002, Encyclopaedia of Mathematical Sciences 124

**Reading or claim**

~~~~text
\(\max_{1<i<r}|\Phi_{\omega,h}(u_i)|\ge\frac1m\), and \[\mathfrak F=\bigcap_{n=1}^\infty\ \bigcap_{\substack{h\in A_0\\0\le h\le1}}\ \bigcap_{x\in A_0}\ \bigcup_{m=1}^\infty\ \bigcup_{u_1,\ldots,u_r\in N_0}\mathfrak S(m;n;h;u_1,\ldots,u_r;x).\]
~~~~

**Correction or proposal**

~~~~text
\(\max_{1\le i\le r}|\Phi_{\omega,h}(u_i)|\ge\frac1m\), and \[\mathfrak F=\bigcap_{n=1}^\infty\ \bigcap_{x\in A_0}\ \bigcup_{m=1}^\infty\ \bigcup_{u_1,\ldots,u_r\in N_0}\ \bigcap_{\substack{h\in A_0\\0\le h\le1}}\mathfrak S(m;n;h;u_1,\ldots,u_r;x).\]
~~~~

**Evidence**

~~~~text
In Lemma 6.33 the number \(\delta\) and the elements \(u_1,\ldots,u_n\) depend on \(\varepsilon\) and \(x\) only and serve for every \(h\in A_0\), \(0\le h\le1\); so the intersection over \(h\) comes last. The printed set can be larger. Let \(A=\mathscr{LC}(l^2)+\mathbf C1\), let \(\chi\) be its character with kernel \(\mathscr{LC}(l^2)\), \(\xi_0\in l^2\) a unit vector, and \(\omega=\frac12(\omega_{\xi_0}+\chi)\). Then \(\pi_\omega\) is the direct sum of the identity representation and \(\chi\), and \(\pi_\omega(A)''=\mathscr L(l^2)\oplus\mathbf C\) is not a factor. But \(\omega\) belongs to the printed set. Let \(h\in A_0\), \(0\le h\le1\). If \(\Phi_{\omega,h}(u)\ne0\) for some \(u\in N_0\), then \(\omega\in\mathfrak S(m;n;h;u;x)\) for all large \(m\). If \(\Phi_{\omega,h}(N_0)=\{0\}\), then \(\Phi_{\omega,h}(N)=\{0\}\), and the elements \(xz\otimes y-x\otimes zy\) of \(N\) give \(\omega(xzhy)=\omega(xhzy)\), so that \(\pi_\omega(h)\) commutes with \(\pi_\omega(A)\); then \(h\) is a scalar and \(\omega(x^*hx)-\omega(h)\omega(x^*x)=0\). In the definition of \(\mathfrak S(m;n;h;u_1,\ldots,u_r;x)\) all of \(u_1,\ldots,u_r\) have to be tested, as in the lemma; the same range \(1<j<n\) under the maximum is printed in the proof of Lemma 6.33, p. 249.
~~~~

**Scope**

~~~~text
With the changed order the inner intersections are closed sets, the countable unions are \(F_\sigma\)-sets, and \(\mathfrak F\) is an \(F_{\sigma\delta}\)-set, so the theorem and the last sentence of the proof stand as printed. Lemma 6.33 is right as stated.
~~~~

**Attribution**  
First noted by OpenAI GPT-6 Astra (ChatGPT Pro mode) on 7 December 2026, and worked out by a run of Anthropic Claude Opus 5.6 at effort max. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also agreed with the text. No human has checked it.

[Source](../../SOURCES.md#src-870328b2a9cb66) · OA-TAK1-P251-1 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-TAK1-P258-1

**Documented** · a formula

Chapter IV, § 7, Lemma 7.5, p. 258, proof of Lemma 7.5, lines 2 to 5

*Version*  
Springer, 1979; the pages are the same in the reprint of 2002, Encyclopaedia of Mathematical Sciences 124

**Reading or claim**

~~~~text
There exists a sequence \(\xi_n=\sum_{i=1}^{m_n}f_i^n\otimes x_i^n\in C(K)\otimes\mathfrak H\), and then \(x(\gamma)\xi_n(\gamma)=\sum_{i=1}^{m_n}f_i^n(\gamma)x(\gamma)\xi_i^n\to x(\gamma)\xi(\gamma)\), \(y\in K\).
~~~~

**Correction or proposal**

~~~~text
\(\xi_n=\sum_{i=1}^{m_n}f_i^n\otimes\xi_i^n\in C(K)\otimes\mathfrak H\), and \(x(\gamma)\xi_n(\gamma)=\sum_{i=1}^{m_n}f_i^n(\gamma)x(\gamma)\xi_i^n\to x(\gamma)\xi(\gamma)\), \(\gamma\in K\).
~~~~

**Evidence**

~~~~text
The vectors of \(\mathfrak H\) called \(x_i^n\) in the choice of the sequence are called \(\xi_i^n\) in the display and in the next line; the letter \(x\) is here the operator valued function. The variable of the display is \(\gamma\).
~~~~

**Scope**  
Only the letters are concerned; the lemma and its proof are as printed.

**Attribution**  
Found by a run of Anthropic Claude Opus 5.6 at effort max that read the volumes for the reference. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also agreed with the text. No human has checked it.

[Source](../../SOURCES.md#src-870328b2a9cb66) · OA-TAK1-P258-1 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA7-C6-2053-01

**Documented** · a formula

Chapter IV, § 7, Proposition 7.3, p. 254, third line of the proof of Proposition 7.3

*Version*  
Theory of Operator Algebras I (1979), supplied commercial book, IV §7 · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
There exist \(\gamma_1,\dots,\gamma_n\in\Gamma\) such that \(\inf_{1<i<n}\|f(\gamma)-f(\gamma_i)\|<\varepsilon/2\) for every \(\gamma\in\Gamma\).
~~~~

**Correction or proposal**

~~~~text
\(\inf_{1\le i\le n}\|f(\gamma)-f(\gamma_i)\|<\varepsilon/2\) for every \(\gamma\in\Gamma\).
~~~~

**Evidence**

~~~~text
The sets \(U_i\), \(V_i\) and the functions \(h_i\), \(g_i\) that follow are formed for \(i=1,2,\dots,n\), and \(\bigcup_{i=1}^n U_i=\Gamma\) is deduced from this choice; so the infimum is meant over all \(n\) points. (For \(n=1\) or \(n=2\), for instance when \(\Gamma\) is one point, the printed range of \(i\) is empty.)
~~~~

**Scope**

~~~~text
Nothing else is affected; the rest of the proof already uses the indices \(1\) to \(n\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2053-01 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA7-C6-2053-07

**Documented** · a step in a proof

Chapter IV, § 7, Proposition 7.4, p. 257, choice of the open set U before the long display

*Version*  
Theory of Operator Algebras I (1979), supplied commercial book, IV §7 · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
“choose an open set \(U\) such that \(U\supset K\) and \(\mu(U-K)<\varepsilon/M\)”, with continuous functions \(g_i\) such that \(g_i(\gamma)=f_i(\gamma)\) for \(\gamma\in K\) and \(g_i(\gamma)=0\) for \(\gamma\notin U\); at the end \(\sum_{i=1}^n g_i\otimes x_i\in\mathscr K(\Gamma)\otimes E\).
~~~~

**Correction or proposal**

~~~~text
“choose a relatively compact open set \(U\) such that \(U\supset K\) and \(\mu(U-K)<\varepsilon/M\)”.
~~~~

**Evidence**

~~~~text
The functions \(g_i\) have to belong to \(\mathscr K(\Gamma)\), and vanishing outside an open set \(U\) of small measure does not give compact support. For example, if \(\Gamma=\mathbf R\) and \(\mu\) is a finite Radon measure with \(\mu(\mathbf R-K)<\varepsilon/M\), then \(U=\mathbf R\) is allowed, and a constant function \(f_i\) on \(K\) has a constant extension. Since \(\Gamma\) is locally compact, \(U\) may always be intersected with a relatively compact open neighborhood of \(K\); then the support of \(g_i\) lies in the compact set \(\overline U\), and such \(g_i\) exist by Tietze's theorem on \(\overline U\) and a continuous function that is \(1\) on \(K\) and vanishes outside \(U\).
~~~~

**Scope**  
The estimate and the proposition stand as printed.

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2053-07 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA7-C6-2053-14

**Documented** · a formula

Chapter IV, § 7, Theorem 7.10, p. 259, first display of the proof of Theorem 7.10

*Version*  
Theory of Operator Algebras I (1979), supplied commercial book, IV §7 · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
\((x(f\otimes\xi)|g\otimes\eta)=(\pi(fg)x(\chi_K\otimes\xi)|\chi_K\otimes\eta)\) for \(x\in\mathscr A'\), \(f,g\in\mathscr K(\Gamma)\), \(K=\operatorname{supp}f\cup\operatorname{supp}g\).
~~~~

**Correction or proposal**

~~~~text
\((x(f\otimes\xi)|g\otimes\eta)=(\pi(f\bar g)x(\chi_K\otimes\xi)|\chi_K\otimes\eta)\).
~~~~

**Evidence**

~~~~text
We have \(f\otimes\xi=\pi(f)(\chi_K\otimes\xi)\) and \(g\otimes\eta=\pi(g)(\chi_K\otimes\eta)\), and \(x\) commutes with \(\pi(f)\); so the left side is \((\pi(g)^*\pi(f)x(\chi_K\otimes\xi)|\chi_K\otimes\eta)\) with \(\pi(g)^*=\pi(\bar g)\). For a point of mass \(1\), \(x=1\), \(\|\xi\|=1\), \(\eta=\xi\), \(f=1\) and \(g=i\) the left side is \(-i\), and with \(\pi(fg)\) the right side would be \(i\).
~~~~

**Scope**

~~~~text
The next display, with \(v^*u\) and \(\|f\bar g\|_1\), and the formulas at the top of p. 260, with \(f(\gamma)\overline{g(\gamma)}\), already have the conjugate; nothing else changes.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2053-14 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA7-C6-2053-15

**Documented** · a formula

Chapter IV, § 7, Theorem 7.10, p. 259, last line of the last display

*Version*  
Theory of Operator Algebras I (1979), supplied commercial book, IV §7 · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
With the polar decompositions \(f=u|f|\) and \(g=v|g|\): \(\dots\le\|\pi(uv^*)x\|\,\||fg|^{1/2}\|_2^2\,\|\xi\|\,\|\eta\|=\|x\|\,\|f\bar g\|_1\|\xi\|\,\|\eta\|\).
~~~~

**Correction or proposal**

~~~~text
In the last line \(\le\) instead of \(=\): \(\dots\le\|x\|\,\|f\bar g\|_1\|\xi\|\,\|\eta\|\).
~~~~

**Evidence**

~~~~text
In the polar decomposition \(u\) and \(v\) vanish where \(f\) and \(g\) vanish, so \(\pi(uv^*)\) is a partial isometry and \(\|\pi(uv^*)x\|\le\|x\|\), in general without equality: on two points of mass \(1\) let \(f=g=\mathbf 1_{\{1\}}\) and \(x=\pi(\mathbf 1_{\{2\}})\); then \(\pi(uv^*)x=0\) and \(\|x\|=1\).
~~~~

**Scope**

~~~~text
The estimate of \(|(x(f\otimes\xi)|g\otimes\eta)|\), which is all that is used on p. 260, is as printed.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2053-15 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-TAK1-P264-1

**Documented** · a formula

Chapter IV, § 7, Theorem 7.17(ii), p. 264, lines 5 to 7 of the proof of (ii)

*Version*  
Springer, 1979; the pages are the same in the reprint of 2002, Encyclopaedia of Mathematical Sciences 124

**Reading or claim**

~~~~text
“If \(\varphi=\omega_{\xi,\eta}\in\mathscr M_*\), then we have, by construction, \(\Phi(\varphi)=F_{\xi,\eta}\in L^\infty(\Gamma,\mu)\)”, and \(\langle x(\gamma),\varphi\rangle=\rho(\Phi(\varphi))(\gamma)=\rho(F_{\xi,\eta})(\gamma)=(x(\gamma)\xi|\eta)\).
~~~~

**Correction or proposal**

~~~~text
\(\Phi(x)\varphi=F_{\xi,\eta}\in L^\infty(\Gamma,\mu)\), and \(\langle x(\gamma),\varphi\rangle=\rho(\Phi(x)\varphi)(\gamma)=\rho(F_{\xi,\eta})(\gamma)=(x(\gamma)\xi|\eta)\).
~~~~

**Evidence**

~~~~text
In the proof of Proposition 7.16 \(\Phi\) is the isometry of \(L^1_E(\Gamma,\mu)^*\) onto \(\mathscr L(E,L^\infty(\Gamma,\mu))\), and the function is defined by \(\langle a,\varphi(\gamma)\rangle=\rho(\Phi(\varphi)a)(\gamma)\). Here \(E=\mathscr M_*\), the functional on \(L^1_{\mathscr M_*}(\Gamma,\mu)\) is \(x\), and \(\varphi=\omega_{\xi,\eta}\) is the element \(a\) of \(E\).
~~~~

**Scope**

~~~~text
Only the notation is concerned; the identification of the two functions \(x(\cdot)\) is as printed.
~~~~

**Attribution**  
Found by a run of Anthropic Claude Opus 5.6 at effort max that read the volumes for the reference. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also agreed with the text. No human has checked it.

[Source](../../SOURCES.md#src-870328b2a9cb66) · OA-TAK1-P264-1 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA7-C6-2053-09

**Documented** · a formula

Chapter IV, § 7, formula (2), p. 257, first line of (2)

*Version*  
Theory of Operator Algebras I (1979), supplied commercial book, IV §7 · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
\((\xi|\eta)=\int_\Gamma(\xi(\gamma)|\eta(\gamma))\,d\mu(\gamma)\), \(\xi,\eta\in L^2(\Gamma,\mu)\).
~~~~

**Correction or proposal**

~~~~text
\((\xi|\eta)=\int_\Gamma(\xi(\gamma)|\eta(\gamma))\,d\mu(\gamma)\), \(\xi,\eta\in L^2_{\mathfrak H}(\Gamma,\mu)\).
~~~~

**Evidence**

~~~~text
Formula (2) describes the inner product of \(L^2(\Gamma,\mu)\otimes\mathfrak H\), identified with \(L^2_{\mathfrak H}(\Gamma,\mu)\) in the line before; its vectors are \(\mathfrak H\)-valued functions, as in (3), where \(\xi\in L^2_{\mathfrak H}(\Gamma,\mu)\) is printed.
~~~~

**Scope**

~~~~text
Only the subscript \(\mathfrak H\) is missing; (3) and all later formulas have it.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2053-09 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA7-C6-2102-10

**Documented** · a formula

Chapter IV, § 8, Corollary 8.11, p. 270, last display-like set in the statement of Corollary 8.11

*Version*  
Theory of Operator Algebras I, supplied Springer volume (1979), visually inspected. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
“\(\ldots\) a measurable field of Hilbert spaces on \(\{\mathscr Q(A),\mu\}\) by considering \(\{\varphi\in\mathfrak S(A)\mapsto\eta_\varphi(x_n)\in\mathfrak H_\varphi:n=1,2,\ldots\}\)”.
~~~~

**Correction or proposal**

~~~~text
“\(\ldots\) by considering \(\{\varphi\in\mathscr Q(A)\mapsto\eta_\varphi(x_n)\in\mathfrak H_\varphi:n=1,2,\ldots\}\)”.
~~~~

**Evidence**

~~~~text
The field and the measure live on the quasi-state space \(\mathscr Q(A)\), so the vector fields have to be defined there, not only on the state space \(\mathfrak S(A)\); for \(A=\mathbf C\) and \(\mu\) the unit mass at the functional \(\varphi(\lambda)=\lambda/2\), the set \(\mathfrak S(A)\) is \(\mu\)-null. On \(\mathscr Q(A)\) the functions \((\eta_\varphi(x_m)|\eta_\varphi(x_n))=\varphi(x_n^*x_m)\) are continuous and \(\{\eta_\varphi(x_n)\}\) is dense in \(\mathfrak H_\varphi\) for every \(\varphi\), so Lemma 8.10 applies.
~~~~

**Scope**  
The corollary is true with this reading, and its later uses (Theorem 8.31, Corollary V.6.3 on p. 360) are not affected.

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2102-10 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-TAK1-P275-1

**Documented** · a formula

Chapter IV, § 8, Lemma 8.22, p. 275, last line

*Version*  
Springer, 1979; the pages are the same in the reprint of 2002, Encyclopaedia of Mathematical Sciences 124

**Reading or claim**

~~~~text
“\(\omega_1\) is a faithful normal state on \(L(\Gamma_1,\mu_1)\)”.
~~~~

**Correction or proposal**

~~~~text
“\(\omega_1\) is a faithful normal state on \(L^\infty(\Gamma_1,\mu_1)\)”.
~~~~

**Evidence**

~~~~text
\(\omega_1={}^t\pi(\omega_2)=\omega_2\circ\pi\) is defined on the domain \(L^\infty(\Gamma_1,\mu_1)\) of \(\pi\); the exponent is missing.
~~~~

**Scope**  
Nothing else is affected.

**Attribution**  
Found by a run of Anthropic Claude Opus 5.6 at effort max that read the volumes for the reference. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also agreed with the text. No human has checked it.

[Source](../../SOURCES.md#src-870328b2a9cb66) · OA-TAK1-P275-1 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA7-C6-2013-19

**Documented** · a formula

Chapter IV, § 8, Lemma 8.22, p. 276, display after "We then have" and the line after it

*Version*  
Theory of Operator Algebras I, 1979 · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
\(\displaystyle\int_{\Gamma_2}|x(\Phi(\gamma))-\pi(x)(\gamma)|^2\,d\mu_2(\gamma)=\lim_j\int_{\Gamma_2}|x_{n_j}(\Phi(\gamma))-\pi(x_{n_j}(\gamma))|^2\,d\mu_2(\gamma)=0\), and “Therefore, we get \(x(\Phi(\gamma))=\pi(x(\gamma))\) for almost every \(\gamma\in\Gamma_2\)”.
~~~~

**Correction or proposal**

~~~~text
\(\displaystyle\int_{\Gamma_2}|x(\Phi(\gamma))-\pi(x)(\gamma)|^2\,d\mu_2(\gamma)=\lim_j\int_{\Gamma_2}|x_{n_j}(\Phi(\gamma))-\pi(x_{n_j})(\gamma)|^2\,d\mu_2(\gamma)=0\), and “Therefore, we get \(x(\Phi(\gamma))=\pi(x)(\gamma)\) for almost every \(\gamma\in\Gamma_2\)”.
~~~~

**Evidence**

~~~~text
\(\pi\) acts on the elements \(x_{n_j}\) and \(x\) of \(L^\infty(\Gamma_1,\mu_1)\), and the image is evaluated at \(\gamma\in\Gamma_2\); the numbers \(x_{n_j}(\gamma)\) are not in the domain of \(\pi\). The left side of the display and the formula \(x(\Phi(\gamma))=\pi(x)(\gamma)\) on p. 277 have the parentheses in the right place.
~~~~

**Scope**  
The argument is unchanged.

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew; it takes the place of an earlier text of ours that was not right in every point. No human has checked it.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2013-19 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA7-C6-2013-20

**Documented** · a step in a proof

Chapter IV, § 8, Lemma 8.22, p. 276, last four lines, and p. 277, first line

*Version*  
Theory of Operator Algebras I, 1979 · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
“Hence there exists a Borel null set \(N_1\subset\Gamma_1\) such that \(\Phi\circ\Psi(\gamma)=\gamma\) for every \(\gamma\in\Gamma_1-N_1\). Hence \(\Psi\) is injective on \(\Gamma_1-N_1\). Put \(N_2=\Phi^{-1}(N_1)\subset\Gamma_2\). It follows that \(N_2\) is a Borel null set in \(\Gamma_2\) and \(\Phi\) is a Borel isomorphism of \(\Gamma_2-N_2\) onto \(\Gamma_1-N_1\).”
~~~~

**Correction or proposal**

~~~~text
“In the same way \(\Psi\circ\Phi(\gamma)=\gamma\) for almost every \(\gamma\in\Gamma_2\). Hence the Borel sets \(N_1=\{\gamma\in\Gamma_1:\Phi\circ\Psi(\gamma)\ne\gamma\}\) and \(N_2=\{\gamma\in\Gamma_2:\Psi\circ\Phi(\gamma)\ne\gamma\}\) are null. If \(\gamma\in\Gamma_2-N_2\), then \(\Phi\circ\Psi(\Phi(\gamma))=\Phi(\gamma)\), so that \(\Phi(\gamma)\in\Gamma_1-N_1\); similarly \(\Psi\) maps \(\Gamma_1-N_1\) into \(\Gamma_2-N_2\). It follows that \(\Phi\) is a Borel isomorphism of \(\Gamma_2-N_2\) onto \(\Gamma_1-N_1\) with inverse \(\Psi\).”
~~~~

**Evidence**

~~~~text
With \(N_2=\Phi^{-1}(N_1)\) the map \(\Phi\) of \(\Gamma_2-N_2\) is onto \(\Gamma_1-N_1\), but it need not be injective, since \(\Phi\) is only a Borel representative of \(a_2\). Take \(\mu_1=\mu_2\) Lebesgue measure on \([0,1]\), \(\pi=\mathrm{id}\), \(\Phi(\gamma)=\gamma\) for \(\gamma<1\), \(\Phi(1)=0\), and \(\Psi(\gamma)=\gamma\). Then \(\Phi\circ\Psi(\gamma)=\gamma\) for \(\gamma\notin N_1=\{1\}\), \(N_2=\Phi^{-1}(\{1\})=\emptyset\), and \(\Phi(0)=\Phi(1)\). The two identities needed for the other choice are both on the page: put \(x(\gamma)=\gamma\) and \(y(\gamma)=\gamma\) in \(x(\Phi\circ\Psi(\gamma))=x(\gamma)\) and \(y(\Psi\circ\Phi(\gamma))=y(\gamma)\).
~~~~

**Scope**  
The lemma holds as stated, and with it Theorem 8.23 and Proposition 8.27.

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2013-20 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-TAK1-P280-1

**Documented** · a formula

Chapter IV, § 8, Proposition 8.27, p. 280, last display of Proposition 8.27

*Version*  
Springer, 1979; the pages are the same in the reprint of 2002, Encyclopaedia of Mathematical Sciences 124

**Reading or claim**

~~~~text
“\(\ldots\) the conclusions of Theorem 8.23 hold when assertion (i) is replaced by \(U(\gamma)\pi_\gamma^1(x)U(\gamma)^*=\pi_\gamma^2(x)\), \(x\in A\).”
~~~~

**Correction or proposal**

~~~~text
“\(\ldots\) the conclusions of Theorem 8.23 hold when assertion (i) is replaced by \(U(\gamma)\pi_\gamma^1(x)U(\gamma)^*=\pi_{\Phi^{-1}(\gamma)}^2(x)\), \(x\in A\), \(\gamma\in\Gamma_1-N_1\).”
~~~~

**Evidence**

~~~~text
The two fields live on different spaces \(\Gamma_1\) and \(\Gamma_2\), and in Theorem 8.23 \(U(\gamma)\) is a unitary operator of \(\mathfrak H_1(\gamma)\) onto \(\mathfrak H_2(\Phi^{-1}(\gamma))\) for \(\gamma\in\Gamma_1-N_1\). Thus the representation on the right side is the one at the point \(\Phi^{-1}(\gamma)\), as in assertion (i) there, \(U(\gamma)\mathscr M_1(\gamma)U(\gamma)^*=\mathscr M_2(\Phi^{-1}(\gamma))\). With \(\pi_\gamma^2\) the formula refers to the situation after \(\Gamma_1\) and \(\Gamma_2\) have been identified.
~~~~

**Scope**  
The proposition holds in this form, with the proof of Theorem 8.23. Nothing later is affected.

**Attribution**  
Found by a run of Anthropic Claude Opus 5.6 at effort max that read the volumes for the reference. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also agreed with the text. No human has checked it.

[Source](../../SOURCES.md#src-870328b2a9cb66) · OA-TAK1-P280-1 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA7-C6-2060-03

**Documented** · a statement that has to be changed

Chapter IV, § 8, Section 8, before Corollary 8.16, p. 273, sentence before Corollary 8.16

*Version*  
M. Takesaki, Theory of Operator Algebras I, supplied volume, IV §8. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
“It then follows that \(U\) is an isometry of \(\mathfrak H=\int_\Gamma^\oplus\mathfrak H(\gamma)\,d\mu(\gamma)\) into \(L^2_{\mathfrak H_0}(\Gamma,\mu)\) such that \(UxU^*\), \(x\in\mathscr L(\mathfrak H)\), is diagonal in \(L^2_{\mathfrak H_0}(\Gamma,\mu)\) if and only if \(x\) is also, and is decomposable if and only if \(x\) is also.”
~~~~

**Correction or proposal**

~~~~text
“It then follows that \(U\) is an isometry of \(\mathfrak H\) into \(L^2_{\mathfrak H_0}(\Gamma,\mu)\) such that \(Ua_f=a_f^0U\) for every \(f\in L^\infty(\Gamma,\mu)\), where \(a_f\) and \(a_f^0\) denote the diagonal operators given by \(f\) on \(\mathfrak H\) and on \(L^2_{\mathfrak H_0}(\Gamma,\mu)\). Hence \(UxU^*\), \(x\in\mathscr L(\mathfrak H)\), commutes with the diagonal algebra of \(L^2_{\mathfrak H_0}(\Gamma,\mu)\) if and only if \(x\) commutes with that of \(\mathfrak H\), and \(UxU^*\) is decomposable if and only if \(x\) is also.”
~~~~

**Evidence**

~~~~text
If \(U\) is not onto, then \(Ua_fU^*=a_f^0UU^*\), and this is diagonal only if \(U(\gamma)\) is onto for almost every \(\gamma\) with \(f(\gamma)\ne0\) and \(\mathfrak H(\gamma)\ne\{0\}\). For example, let \(\Gamma\) be one point of mass \(1\) and \(\mathfrak H(\gamma)=\mathbf C\): then \(x=1\) is diagonal, but \(UxU^*=UU^*\) is a projection of rank one on the infinite dimensional space \(\mathfrak H_0\). The other direction holds, since \(UxU^*=a_f^0\) gives \(x=U^*a_f^0U=a_f\). For Corollary 8.16 only commutation is needed: if \(xa_f=a_fx\), then \(UxU^*a_f^0=Uxa_fU^*=Ua_fxU^*=a_f^0UxU^*\), so that \(UxU^*\) is decomposable by Theorem 7.10, and then \(x=U^*(UxU^*)U\) has the components \(U(\gamma)^*(UxU^*)(\gamma)U(\gamma)\).
~~~~

**Scope**  
The assertion on decomposable operators and Corollary 8.16 hold as stated. The assertion on diagonal operators is not used elsewhere.

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2060-03 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA7-C6-2051-14

**Documented** · a statement that has to be changed

Chapter IV, § 8, Theorem 8.13, p. 271, statement of Theorem 8.13

*Version*  
Theory of Operator Algebras I, supplied Springer volume, chapter IV §8 · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
“A field \(\{\mathfrak H(\gamma):\gamma\in\Gamma\}\) \(\ldots\) is measurable with respect to the measurable vector fields \(\mathfrak M\) if and only if for each \(\gamma\in\Gamma\) there exists an isometry \(U(\gamma)\) of \(\mathfrak H(\gamma)\) into \(\mathfrak H_0\) such that the map: \(\gamma\in\Gamma\mapsto U(\gamma)\mathfrak H(\gamma)\in\mathfrak W(\mathfrak H_0)\) is measurable \(\ldots\) Furthermore, the family \(\mathfrak M\) of measurable vector fields is given as the family of vector fields \(\xi\) such that \(\gamma\mapsto U(\gamma)\xi(\gamma)\in\mathfrak H_0\) is measurable.”
~~~~

**Correction or proposal**

~~~~text
“\(\ldots\) if and only if for each \(\gamma\in\Gamma\) there exists an isometry \(U(\gamma)\) of \(\mathfrak H(\gamma)\) into \(\mathfrak H_0\) such that (a) the map: \(\gamma\in\Gamma\mapsto U(\gamma)\mathfrak H(\gamma)\in\mathfrak W(\mathfrak H_0)\) is measurable with respect to the Effros Borel structure in \(\mathfrak W(\mathfrak H_0)\), and (b) \(\mathfrak M\) is the family of all vector fields \(\xi\) such that \(\gamma\in\Gamma\mapsto U(\gamma)\xi(\gamma)\in\mathfrak H_0\) is measurable.”
~~~~

**Evidence**

~~~~text
The description of \(\mathfrak M\) ties the isometries to \(\mathfrak M\), and (a) alone does not give it. Let \(\Gamma=[0,1]\) with Lebesgue measure, \(\mathfrak H(\gamma)=\mathbf C\), \(\mathfrak M\) the measurable functions, \(V\) an isometry of \(\mathbf C\) into \(\mathfrak H_0\), \(S\subset[0,1]\) not measurable, and \(U(\gamma)=V\) for \(\gamma\in S\), \(U(\gamma)=-V\) for \(\gamma\notin S\). Then \(U(\gamma)\mathfrak H(\gamma)=V\mathbf C\) is constant, but for the constant field \(\xi=1\) in \(\mathfrak M\) the function \(U(\gamma)\xi(\gamma)=\pm V1\) is not measurable. The printed proof gives exactly the version with (a) and (b): if the isometries satisfy (a), the family defined by (b) satisfies (i)–(iii) of Definition 8.9; if \(\mathfrak M\) is given, the isometries constructed from Lemma 8.12 satisfy (a) and (b).
~~~~

**Scope**  
The proof and the uses of the theorem on p. 273, in Theorem 8.28 and on p. 37 of Volume II take isometries with both properties and are not affected.

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2051-14 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-TAK1-P272-1

**Documented** · a formula

Chapter IV, § 8, Theorem 8.13, p. 272, first line, end of the proof of Theorem 8.13

*Version*  
Springer, 1979; the pages are the same in the reprint of 2002, Encyclopaedia of Mathematical Sciences 124

**Reading or claim**

~~~~text
“Clearly, \(U(\gamma)\) is an isometry of \(\mathfrak H(\gamma)\) into \(\mathfrak H\)”.
~~~~

**Correction or proposal**

~~~~text
“Clearly, \(U(\gamma)\) is an isometry of \(\mathfrak H(\gamma)\) into \(\mathfrak H_0\)”.
~~~~

**Evidence**

~~~~text
\(U(\gamma)\xi=\sum_n(\xi|\xi_n(\gamma))\varepsilon_n\) with \(\{\varepsilon_n\}\) a basis of \(\mathfrak H_0\); the letter \(\mathfrak H\) is introduced only in the next paragraph, for the direct integral.
~~~~

**Scope**  
Nothing else is affected.

**Attribution**  
Found by a run of Anthropic Claude Opus 5.6 at effort max that read the volumes for the reference. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also agreed with the text. No human has checked it.

[Source](../../SOURCES.md#src-870328b2a9cb66) · OA-TAK1-P272-1 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-TAK1-P265-1

**Documented** · a formula

Chapter IV, § 8, Theorem 8.2, p. 265, last line

*Version*  
Springer, 1979; the pages are the same in the reprint of 2002, Encyclopaedia of Mathematical Sciences 124

**Reading or claim**

~~~~text
\(\{f_r^F(x_1(F)),\ldots,f_r^F(x_n(F))\}\) approximates \(\{f_t^F(x_1(F)),\ldots,f_n^F(x_n(F))\}\) arbitrarily well.
~~~~

**Correction or proposal**

~~~~text
\(\{f_r^F(x_1(F)),\ldots,f_r^F(x_n(F))\}\) approximates \(\{f_t^F(x_1(F)),\ldots,f_t^F(x_n(F))\}\) arbitrarily well.
~~~~

**Evidence**

~~~~text
The subscript of \(f^F\) is the parameter sequence \(t\); the two lines before speak of \(\{f_t^F(x_n(F))\}_{n=1}^\infty\).
~~~~

**Scope**  
Nothing else is affected.

**Attribution**  
Found by a run of Anthropic Claude Opus 5.6 at effort max that read the volumes for the reference. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also agreed with the text. No human has checked it.

[Source](../../SOURCES.md#src-870328b2a9cb66) · OA-TAK1-P265-1 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA7-C6-2102-13

**Documented** · a formula

Chapter IV, § 8, Theorem 8.2, p. 266, display before “is Borel. Since \\(\\dim X\_n(F)\\le n\\)”

*Version*  
Theory of Operator Algebras I, supplied Springer volume (1979), visually inspected. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The function \(F\in\mathfrak W(E^*)\mapsto-\|(x_n+u)|_F\|-f_t^F(u)\in\mathbf R\), for \(u\in X_n(F)\); then “Since \(\dim X_n(F)\le n\), \(L(f_{t_1,\ldots,t_n}^F)\) is the supremum of a countable number of Borel functions of \(F\)”.
~~~~

**Correction or proposal**

~~~~text
\(F\in\mathfrak W(E^*)\mapsto-\|(x_{n+1}+u)|_F\|-f_t^F(u)\in\mathbf R\), where \(u=\sum_{k=1}^na_kx_k\) with rational \(a_1,\ldots,a_n\). Since the restrictions \(u|_F\) of these countably many \(u\) are dense in \(X_n(F)\) for every \(F\), \(L(f_{t_1,\ldots,t_n}^F)\) is the supremum of this countable family of Borel functions of \(F\).
~~~~

**Evidence**

~~~~text
The two formulas just before the display have \(x_{n+1}+u\). For \(E=\mathbf R\), \(F=E^*\), \(n=1\), \(x_1=0\), \(x_2=1\) one has \(X_1(F)=\{0\}\) and \(L=-\|x_2|_F\|=-1\), whereas the index \(n\) gives \(0\). In the text \(u\) runs over \(X_n(F)\), which varies with \(F\); with \(u=\sum a_kx_k\) taken in \(E\), \(F\mapsto\|(x_{n+1}+u)|_F\|\) is Borel by Definition 8.1 and \(F\mapsto f_t^F(u)=\sum a_kf_t^F(x_k)\) is Borel by the induction hypothesis, and the same countable index set serves for all \(F\).
~~~~

**Scope**

~~~~text
The conclusion that \(F\mapsto f_t^F(x_{n+1})\) is Borel stands, and by (3) the same family serves for \(M\). Nothing later is affected.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2102-13 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA7-C6-2013-18

**Documented** · a formula

Chapter IV, § 8, Theorem 8.23, p. 277, assertion (iii)

*Version*  
Theory of Operator Algebras I, 1979 · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
\(U=\displaystyle\int_{\Gamma_1}^\oplus U(\gamma)\sqrt{\frac{d\Phi(\mu_2)}{d\mu_1}}(\gamma)\,d\mu_1(\gamma)\).
~~~~

**Correction or proposal**

~~~~text
(iii) for every \(\xi\in\mathfrak H_1\), \[(U\xi)(\Phi^{-1}(\gamma))=\sqrt{\frac{d\mu_1}{d\Phi(\mu_2)}(\gamma)}\;U(\gamma)\xi(\gamma)\quad\text{for almost every }\gamma\in\Gamma_1-N_1.\]
~~~~

**Evidence**

~~~~text
Write \((U\xi)(\Phi^{-1}(\gamma))=c(\gamma)U(\gamma)\xi(\gamma)\) with \(c\ge0\). Then \[\|U\xi\|^2=\int_{\Gamma_2}\|(U\xi)(\delta)\|^2\,d\mu_2(\delta)=\int_{\Gamma_1}c(\gamma)^2\|\xi(\gamma)\|^2\,d\Phi(\mu_2)(\gamma),\] and this equals \(\int\|\xi(\gamma)\|^2\,d\mu_1(\gamma)\) for all \(\xi\) only if \(c^2=d\mu_1/d\Phi(\mu_2)\). For two one-point spaces with masses \(\mu_1=1\), \(\mu_2=4\) and fibres \(\mathbf C\), a unitary operator multiplies by a number of modulus \(1/2\), while \(\sqrt{d\Phi(\mu_2)/d\mu_1}=2\). The printed factor belongs to the pairing: \[(U\xi|\eta)=\int_{\Gamma_1}\sqrt{\frac{d\Phi(\mu_2)}{d\mu_1}(\gamma)}\,\bigl(U(\gamma)\xi(\gamma)\,\big|\,\eta(\Phi^{-1}(\gamma))\bigr)\,d\mu_1(\gamma),\] but with the meaning of \(\int^\oplus x(\gamma)\,d\mu(\gamma)\) in Definition 8.15, as an operator acting on vector fields, the reciprocal is needed.
~~~~

**Scope**

~~~~text
Assertions (i) and (ii) and the proof, which works after \(\mu_1\) has been replaced by \(\Phi(\mu_2)\), are unchanged. Proposition 8.27 refers to the same conclusions; the use of the theorem in Section VI.3 (p. 37 of Volume II) does not involve the factor.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2013-18 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-TAK1-P280-2

**Documented** · a formula

Chapter IV, § 8, Theorem 8.28, p. 280, first display of Theorem 8.28

*Version*  
Springer, 1979; the pages are the same in the reprint of 2002, Encyclopaedia of Mathematical Sciences 124

**Reading or claim**

~~~~text
\(\{\pi^i,\mathfrak H\}=\displaystyle\int_\Gamma^\oplus\{\pi_\gamma^i,\mathfrak H_i(\gamma)\}\,d\mu(\gamma)\).
~~~~

**Correction or proposal**

~~~~text
\(\{\pi^i,\mathfrak H_i\}=\displaystyle\int_\Gamma^\oplus\{\pi_\gamma^i,\mathfrak H_i(\gamma)\}\,d\mu(\gamma)\).
~~~~

**Evidence**

~~~~text
The Hilbert space depends on \(i\), as in the next display for \(\{\mathscr M_i,\mathfrak H_i\}\) and in Proposition 8.27.
~~~~

**Scope**  
Nothing else is affected.

**Attribution**  
Found by a run of Anthropic Claude Opus 5.6 at effort max that read the volumes for the reference. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also agreed with the text. No human has checked it.

[Source](../../SOURCES.md#src-870328b2a9cb66) · OA-TAK1-P280-2 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA7-C6-2028-10

**Documented** · a step in a proof

Chapter IV, § 8, Theorem 8.28, p. 281, second paragraph of the proof of Theorem 8.28

*Version*  
Theory of Operator Algebras I (1979), supplied book · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
“Let \(\mathrm{Rep}(A;\mathfrak H_0)\) be the set of all representations of \(A\) on \(\mathfrak H_0\) equipped with the simple (pointwise) convergence topology of the strong\({}^*\) topology in \(\mathscr L(\mathfrak H_0)\). Since \(\mathrm{Rep}(A;\mathfrak H_0)\) is a closed subset of the Polish space \(\mathscr L(A,\mathscr L(\mathfrak H_0))\) of all bounded linear maps of \(A\) into \(\mathscr L(\mathfrak H_0)\), it is a Polish space.”
~~~~

**Correction or proposal**

~~~~text
“Let \(\mathrm{Rep}(A;\mathfrak H_0)\) be the set of all representations of \(A\) on \(\mathfrak H_0\), including the degenerate ones, equipped with the simple (pointwise) convergence topology of the strong\({}^*\) topology in \(\mathscr L(\mathfrak H_0)\). Since \(\mathrm{Rep}(A;\mathfrak H_0)\) is a closed subset of the space of all linear maps of \(A\) into \(\mathscr L(\mathfrak H_0)\) of norm \(\le1\), which is a Polish space in this topology, it is a Polish space.”
~~~~

**Evidence**

~~~~text
The space of all bounded linear maps is not Polish when \(\dim\mathfrak H_0=\infty\). For \(A=\mathbf C\) it is \(\mathscr L(\mathfrak H_0)\) with the strong\({}^*\) topology, the union of the strongly\({}^*\) closed balls \(\{y:\|y\|\le n\}\). None of them has an interior point: a neighborhood of \(x\) given by vectors \(\zeta_1,\ldots,\zeta_m\) contains \(x+\lambda p\) for all \(\lambda\in\mathbf C\), where \(p\) is the projection onto a line orthogonal to \(\zeta_1,\ldots,\zeta_m\). This contradicts the theorem of Baire. The maps of norm \(\le1\) do form a Polish space. Each ball \(\{y:\|y\|\le r\}\) is separable and complete in the metric \(\sum_n2^{-n}(\|(y-z)\eta_n\|+\|(y-z)^*\eta_n\|)\), with \(\{\eta_n\}\) dense in the unit ball of \(\mathfrak H_0\). Let \(A_0\) be a countable dense subset of \(A\) which is a vector space over \(\mathbf Q+i\mathbf Q\). Then \(T\mapsto(T(a))_{a\in A_0}\) is a homeomorphism onto the closed set of all \(\mathbf Q+i\mathbf Q\)-linear families in \(\prod_{a\in A_0}\{y:\|y\|\le\|a\|\}\), because \(\|(T-S)(x)\eta\|\le2\|x-a\|\,\|\eta\|+\|(T-S)(a)\eta\|\). Representations have norm \(\le1\), and they form a closed subset, since the product is jointly strongly\({}^*\) continuous on bounded sets. The words “including the degenerate ones” are there because of the convention after Definition I.9.3 (p. 36): for \(A=c_0\) and \(\mathfrak H_0=\mathbf C\) the nondegenerate representations \(x\mapsto x_n\) converge to the representation \(0\). The nondegenerate representations form a \(G_\delta\) subset, namely \(\bigcap_{j,k}\bigcup_{a\in A_0}\{\pi:\|\pi(a)\eta_j-\eta_j\|<1/k\}\), and hence also a Polish space.
~~~~

**Scope**

~~~~text
Theorem 8.28 and the rest of its proof hold as stated; only that \(\mathrm{Rep}(A;\mathfrak H_0)\) is a standard Borel space is used there.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2028-10 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA7-C6-2074-08

**Documented** · an exercise

Chapter V, § 2, Exercise 3, hint, p. 333, Exercise 3, last sentence of the hint

*Version*  
Theory of Operator Algebras I (1979), supplied page images. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
Apply Exercise 2.2 to the projections \(g(S)\) and \(g(T)\) of \(\mathfrak H\otimes\mathbf C^2\) to the graphs \(\mathfrak G(S)\) and \(\mathfrak G(T)\) of \(S\) and \(T\), and the projections \(\tilde p_n=p_n\otimes1\).
~~~~

**Correction or proposal**

~~~~text
Let \(g(S)\) and \(g(T)\) be the projections of \(\mathfrak H\otimes\mathbf C^2\) to the graphs \(\mathfrak G(S)\) and \(\mathfrak G(T)\), let \(\tilde p_n=p_n\otimes1\) and \(w_n=g(S)\wedge\tilde p_n\). Show by (iii) that \((\xi,S\xi)\mapsto(1-p_n)T\xi\) is a bounded operator on the range of \(w_n\), and by (iv) that its kernel is contained in \(\mathfrak G(T)\). Conclude that \(\tilde\tau(g(S)-g(S)\wedge g(T))\le3\tau(1-p_n)\) for every \(n\), and exchange \(S\) and \(T\).
~~~~

**Evidence**

~~~~text
Exercise 2(b) asks for \(g(S)\wedge\tilde p_n=g(T)\wedge\tilde p_n\). The range of \(g(S)\wedge\tilde p_n\) consists of the \((\xi,S\xi)\) with \(\xi\in S^{-1}(p_n\mathfrak H)\cap p_n\mathfrak H\); by (iii) such a \(\xi\) is in \(\mathscr D(T)\), but (iv) gives \(T\xi=S\xi\) only if also \(T\xi\in p_n\mathfrak H\). For a single projection the two can differ: on \(\mathbf C^2\) with basis \(\varepsilon_1,\varepsilon_2\) let \(p\) be the projection to \(\mathbf C\varepsilon_1\), \(S=0\), \(T\varepsilon_1=\varepsilon_2\), \(T\varepsilon_2=0\). Then (ii), (iii) and (iv) hold for \(p\), while \(g(S)\wedge\tilde p\) has rank one and \(g(T)\wedge\tilde p=0\). The additional step: put \(d_n=\tau(1-p_n)\), finite for large \(n\). Since \(g(S)-w_n\sim g(S)\vee\tilde p_n-\tilde p_n\le1-\tilde p_n\), we have \(\tilde\tau(g(S)-w_n)\le2d_n\). By (iii) the closed operator \((\xi,S\xi)\mapsto T\xi\) is defined on the whole range of \(w_n\), so it is bounded. Hence \((\xi,S\xi)\mapsto(1-p_n)T\xi\), extended by 0 to the orthogonal complement, is a bounded operator from \(\mathfrak H\oplus\mathfrak H\) to \(\mathfrak H\) that intertwines \(u'\oplus u'\) and \(u'\) for the unitaries \(u'\) of \(\mathscr M'\), so its matrix entries are in \(\mathscr M\). Its initial projection \(r_n\le w_n\) is equivalent to a projection majorized by \(1-p_n\), so \(\tilde\tau(r_n)\le d_n\). On the range of \(w_n-r_n\) we have \(T\xi\in p_n\mathfrak H\), hence \(T\xi=S\xi\) by (iv), and \(w_n-r_n\le g(S)\wedge g(T)\). Therefore \(\tilde\tau(g(S)-g(S)\wedge g(T))\le3d_n\to0\), so \(g(S)\le g(T)\). Exchanging \(S\) and \(T\) and using (ii) gives \(S=T\).
~~~~

**Scope**

~~~~text
The assertion of the exercise stands. In Exercise 4(a), where it is applied to \(T\) and the closure \(T_0\) of \(T|_{\mathscr D}\), the operators agree on the spaces \(e_n\mathfrak H\), so there Exercise 2(b) applies directly.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2074-08 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA7-C6-2074-07

**Documented** · an exercise

Chapter V, § 2, Exercise 3, p. 333, Exercise 3, third and fourth line

*Version*  
Theory of Operator Algebras I (1979), supplied page images. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
Show that \(S=T\) if there exists a sequence of projections \(\{e_n\}\) in \(\mathscr M\) such that (i) \(\tau(1-e_n)\to0\) as \(n\to\infty\), (ii) \(T^{-1}(p_n\mathfrak H)\cap p_n\mathfrak H\subset\mathscr D(S)\), …
~~~~

**Correction or proposal**

~~~~text
Show that \(S=T\) if there exists a sequence of projections \(\{p_n\}\) in \(\mathscr M\) such that (i) \(\tau(1-p_n)\to0\) as \(n\to\infty\), (ii) \(T^{-1}(p_n\mathfrak H)\cap p_n\mathfrak H\subset\mathscr D(S)\), …
~~~~

**Evidence**

~~~~text
The conditions (ii), (iii), (iv) and the hint speak of \(p_n\), which is not introduced; it is the sequence that is called \(e_n\) in the first line and in (i).
~~~~

**Scope**

~~~~text
The rest of the exercise stands. Exercise 4, which quotes it, uses the letter \(e_n\) consistently.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2074-07 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-TAK1-P333-1

**Documented** · an exercise

Chapter V, § 2, Exercise 5(b), p. 333, Exercise 5(b)

*Version*  
Springer, 1979; the pages are the same in the reprint of 2002, Encyclopaedia of Mathematical Sciences 124

**Reading or claim**

~~~~text
(b) The *-operation in \(\mathscr M\) is \(\sigma\)-strongly continuous.
~~~~

**Correction or proposal**

~~~~text
(b) The *-operation in \(\mathscr M\) is \(\sigma\)-strongly continuous on bounded parts of \(\mathscr M\).
~~~~

**Evidence**

~~~~text
Without the restriction (a) does not imply (b). Let \(\mathscr M=\sum_{n=1}^{\infty\oplus}M_n(\mathbf C)\), a finite von Neumann algebra, choose a unit vector \(\xi_n\in\mathbf C^n\) for each \(n\), and put \(\varphi(x)=\sum_{n=1}^\infty n^{-2}(x_n\xi_n|\xi_n)\). If the *-operation were \(\sigma\)-strongly continuous at 0, there would be a normal positive functional \(\psi(x)=\sum_n\mathrm{Tr}(k_nx_n)\), \(k_n\ge0\), \(\sum_n\mathrm{Tr}(k_n)<+\infty\), with \(\varphi(xx^*)\le\psi(x^*x)\) for every \(x\in\mathscr M\). For a unit vector \(\eta\in\mathbf C^n\) let \(x\) have the \(n\)-th component \(t_{\xi_n,\eta}\) and the other components 0. Then \(\varphi(xx^*)=n^{-2}\) and \(\psi(x^*x)=(k_n\eta|\eta)\). So \(k_n\ge n^{-2}1\) and \(\mathrm{Tr}(k_n)\ge1/n\), which contradicts \(\sum_n\mathrm{Tr}(k_n)<+\infty\). On bounded parts the equivalence holds: Lemma 2.27 gives (a) \(\Rightarrow\) (b), and Lemma 2.28 gives (b) \(\Rightarrow\) (a).
~~~~

**Scope**  
Statements (a), (c) and (d) and the hint stand; (c) already speaks of bounded parts.

**Attribution**  
First noted by OpenAI GPT-6 Astra (ChatGPT Pro mode) on 7 December 2026, and worked out by a run of Anthropic Claude Opus 5.6 at effort max. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also agreed with the text. No human has checked it.

[Source](../../SOURCES.md#src-870328b2a9cb66) · OA-TAK1-P333-1 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-TAK1-P316-1

**Documented** · a step in a proof

Chapter V, § 2, Lemma 2.13, p. 316, proof of Lemma 2.13, display and the line after it

*Version*  
Springer, 1979; the pages are the same in the reprint of 2002, Encyclopaedia of Mathematical Sciences 124

**Reading or claim**

~~~~text
\(x=\lim_ix^{1/2}e_ix^{1/2}\) and \(e_ix^{1/2}\in\mathfrak n_\tau\); so \(\tau(x^{1/2}e_ix^{1/2})<+\infty\).
~~~~

**Correction or proposal**

~~~~text
\(x=\lim_ix^{1/2}e_i^2x^{1/2}\) and \(e_ix^{1/2}\in\mathfrak n_\tau\); so \(\tau(x^{1/2}e_i^2x^{1/2})<+\infty\).
~~~~

**Evidence**

~~~~text
From \(e_ix^{1/2}\in\mathfrak n_\tau\) one obtains \(\tau((e_ix^{1/2})^*e_ix^{1/2})=\tau(x^{1/2}e_i^2x^{1/2})<+\infty\), not the finiteness of \(\tau(x^{1/2}e_ix^{1/2})\). Let \(\mathscr M=\mathscr L(l^2)\), \(\tau=\mathrm{Tr}\) and \(x=1\), and let \(e_n\) be the diagonal operator with the entries 1 for \(k\le n\) and \(n/k\) for \(k>n\). Then \(e_n\in\mathfrak n_\tau\), \(\{e_n\}\) increases to 1, and \(\tau(e_n)=+\infty\) for every \(n\). With the square the step is right: \(0\le e_i\le z\) and \(e_i\to z\) strongly, hence \(e_i^2\to z\) strongly, and \(0\le x^{1/2}e_i^2x^{1/2}\le x\).
~~~~

**Scope**  
The lemma stands, with the same proof.

**Attribution**  
First noted by OpenAI GPT-6 Astra (ChatGPT Pro mode) on 7 December 2026, and worked out by a run of Anthropic Claude Opus 5.6 at effort max. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also agreed with the text. No human has checked it.

[Source](../../SOURCES.md#src-870328b2a9cb66) · OA-TAK1-P316-1 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-TAK1-P327-1

**Documented** · a formula

Chapter V, § 2, Lemma 2.29, p. 327, proof of Lemma 2.29

*Version*  
Springer, 1979; the pages are the same in the reprint of 2002, Encyclopaedia of Mathematical Sciences 124

**Reading or claim**

~~~~text
such that \(e\le\gamma\varepsilon(b)\); then \(\{ax_i^*\}\) converges \(\sigma\)-strongly to zero by Lemma 2.26; By Lemma 2.27, \(e\) must be finite
~~~~

**Correction or proposal**

~~~~text
such that \(e\le\lambda\varepsilon(b)\); then \(\{ax_i^*\}\) converges \(\sigma\)-strongly to zero by Lemma 2.27; By Lemma 2.28, \(e\) must be finite
~~~~

**Evidence**

~~~~text
The scalar chosen in the line before is \(\lambda\), and the next display has \(\lambda x\varepsilon(b)x^*\). Lemma 2.27 is the statement on the map \(x\mapsto ax^*\), \(a\in\mathfrak n_\tau\), on bounded parts, and Lemma 2.28 the one on infinite projections; 2.26 is the proposition on the finiteness of a tensor product.
~~~~

**Scope**  
The lemma and its proof stand.

**Attribution**  
Found by a run of Anthropic Claude Opus 5.6 at effort max that read the volumes for the reference. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also agreed with the text. No human has checked it.

[Source](../../SOURCES.md#src-870328b2a9cb66) · OA-TAK1-P327-1 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-TAK1-P343-1

**Documented** · a formula

Chapter V, § 3, Theorem 3.16, proof, p. 343, second line of the first display

*Version*  
Springer, 1979; the pages are the same in the reprint of 2002, Encyclopaedia of Mathematical Sciences 124

**Reading or claim**

~~~~text
\(\{\mathscr M_1,\mathfrak H_1\}=\{\mathscr M_{e^\prime},e_1^\prime\mathfrak K\}\)
~~~~

**Correction or proposal**

~~~~text
\(\{\mathscr M_2,\mathfrak H_2\}=\{\mathscr M_{e^\prime},e^\prime\mathfrak H\}\)
~~~~

**Evidence**

~~~~text
The first line identifies \(\{\mathscr M_1,\mathfrak H_1\}\) with \(\{\mathscr M,\mathfrak H\}\), and \(\pi(x)=x_{e^\prime}\) maps \(\mathscr M_1\) onto \(\mathscr M_2\).
~~~~

**Scope**  
The proof stands.

**Attribution**  
Found by a run of Anthropic Claude Opus 5.6 at effort max that read the volumes for the reference. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also agreed with the text. No human has checked it.

[Source](../../SOURCES.md#src-870328b2a9cb66) · OA-TAK1-P343-1 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-TAK1-P348-1

**Documented** · a formula

Chapter V, § 4, Theorems 4.6 and 4.8 (proofs), Exercise 4.1(a), Proposition 2.14 (proof); Proposition II.3.10 (proof), pp. 348, 350, 351 and 316; p. 76, first display

*Version*  
Springer, 1979; the pages are the same in the reprint of 2002, Encyclopaedia of Mathematical Sciences 124

**Reading or claim**

~~~~text
P. 76: \(u_0\sum_{i=1}^nx_i\xi_i=\sum_{i=1}^nx_iu'\xi_i\). P. 316, last line: \(\sum_{j\in I}\tau((xx^*)_j)\). P. 348: \(\lim\|T_n(x)-T(x)\|+\lim\|T_n(y)-T(y)\|=0\). P. 350: \(\mathfrak n\) is the set of all those elements of \(\mathfrak n\) that vanish on \(K_{\mathfrak n}\). P. 351, Exercise 1(a): \(\|\pi_\varphi(y)\xi_0\|\); if only if \(\pi_\varphi(y_0)\xi_0=E_\varphi\pi_\varphi(x)\xi_0\).
~~~~

**Correction or proposal**

~~~~text
P. 76: \(u_0'\sum_{i=1}^nx_i\xi_i=\sum_{i=1}^nx_iu'\xi_i\). P. 316, last line: \(\sum_{j\in I}\tau((xx^*)_{j,j})\). P. 348: \(\lim\|T_{f_n}(x)-T(x)\|+\lim\|T_{f_n}(y)-T(y)\|=0\). P. 350: \(\mathfrak n\) is the set of all those elements of \(\mathscr Z\) that vanish on \(K_{\mathfrak n}\). P. 351, Exercise 1(a): \(\|\pi_\varphi(y)\xi_\varphi\|\); if and only if \(\pi_\varphi(y_0)\xi_\varphi=E_\varphi\pi_\varphi(x)\xi_\varphi\).
~~~~

**Evidence**

~~~~text
On p. 76 the operator is called \(u_0'\) in the rest of the proof. On p. 316 the diagonal entries of the matrix \(xx^*\) are meant, as in the two displays above. On p. 348 the averages belong to the functions \(f_n\in\mathscr K\) chosen just before. On p. 350 Proposition I.8.3 describes the closed ideal \(\mathfrak n\) of \(\mathscr Z\) as the set of the elements of \(\mathscr Z\) that vanish on its hull. In Exercise 1 the cyclic vector is \(\xi_\varphi\), as in (b) and (c).
~~~~

**Scope**  
All results named here stand.

**Attribution**  
First noted by OpenAI GPT-6 Astra (ChatGPT Pro mode) on 7 December 2026, and worked out by a run of Anthropic Claude Opus 5.6 at effort max. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also agreed with the text. No human has checked it.

[Source](../../SOURCES.md#src-870328b2a9cb66) · OA-TAK1-P348-1 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-TAK1-P366-1

**Documented** · a statement that has to be changed

Chapter V, § 7, Formula (3), Proposition 7.6 and Proposition 7.14, p. 366, first display and the four lines after it, and the proof of Proposition 7.6; p. 372, (17) and Proposition 7.14

*Version*  
Springer, 1979; the pages are the same in the reprint of 2002, Encyclopaedia of Mathematical Sciences 124

**Reading or claim**

~~~~text
Therefore, every \(x\in\mathscr R\) is of the form (3) with the \(\mathscr A\)-valued function given by (9), and the summation (3) converges in the strong* topology. Since this convergence does not depend on the Hilbert space \(\mathfrak H\), it converges in the \(\sigma\)-strong* topology.
~~~~

**Correction or proposal**

~~~~text
Therefore, every \(x\in\mathscr R\) is determined by the \(\mathscr A\)-valued function given by (9), and we write it in the form (3). The equality (3) means that \(P_gxP_h^*=\alpha_g(x(g^{-1}h))\) for all \(g,h\in G\); for the finite partial sums \(x_F=\sum_{h\in F}\pi(x(h))u(h)\) we have \(E((x-x_F)^*(x-x_F))\to0\) and \(E((x-x_F)(x-x_F)^*)\to0\) \(\sigma\)-strongly, but in general \(x_F\) does not converge to \(x\) in the strong topology.
~~~~

**Evidence**

~~~~text
In the first display the sum over \(g\) is taken before the sum over \(h\), and the two may not be interchanged. Let \(\mathscr A=\mathfrak H=\mathbf C\) and \(G=\mathbf Z\). Then \(\mathfrak K=l^2(\mathbf Z)\) is identified with \(L^2(0,2\pi)\) so that \(u(n)\) is the multiplication by \(\mathrm e^{in\theta}\), \(\mathscr R(G)=L^\infty(0,2\pi)\), and (3) is the Fourier series. Let \(x\) be the characteristic function of \((0,\pi)\): \(x(0)=\frac12\), \(x(n)=1/\pi in\) for odd \(n\), and \(x(n)=0\) for the other \(n\). For \(F_N=\{-N,\ldots,N^2\}\) the value of the continuous function \(x_{F_N}\) at \(\theta=0\) is \(\frac12+\frac1{\pi i}\sum_{N<n\le N^2,\,n\text{ odd}}\frac1n\), so \(\|x_{F_N}\|\ge\frac1{2\pi}\log N-1\). The sets \(F_N\) increase to \(\mathbf Z\), and by the uniform boundedness theorem \(\{x_{F_N}\}\) does not converge strongly, nor even weakly. For the symmetric sums \(\{-N,\ldots,N\}\) the same holds if \(x\) is a continuous function whose Fourier series is unbounded at a point. (R. Mercer, Convergence of Fourier series in discrete crossed products of von Neumann algebras, Proc. Amer. Math. Soc. 94 (1985), 254–258.) The convergence in the suggested form follows from (11), because \((x-x_F)(g)\) is \(x(g)\) for \(g\notin F\) and 0 for \(g\in F\).
~~~~

**Scope**

~~~~text
Formulas (10) and (11) stand: \((xy)(g)=P_ex\bigl(\sum_hP_h^*P_h\bigr)yP_g^*\) converges \(\sigma\)-strongly*. So do Proposition 7.6 with this meaning of (3), Corollaries 7.7 and 7.8, Proposition 7.9 and Theorem 7.12, where only the components \(x(g)\) are used. Proposition 7.14 stands, but the generation of \(\mathscr R'\) by \(\pi'(\mathscr A')\) and \(\widetilde v(G)\) no longer follows from (17) at once; it can be shown as follows. Let \(y\) commute with \(\pi'(\mathscr A')\) and \(\widetilde v(G)\). By (15), \(y(h)=P_eyP_h^*\) is in \(\mathscr A''=\mathscr A\) and \(P_gyP_h^*=\alpha_g(y(g^{-1}h))\). For \(x\in\mathscr R'\) the computation on p. 372 gives \(P_gxP_h^*=x(gh^{-1})v(gh^{-1})\) with \(x(\cdot)\in\mathscr A'\). Hence \(P_gxyP_k^*=\sum_sx(s)\alpha_g(y(g^{-1}sk))v(s)=\sum_s\alpha_g(y(g^{-1}sk))x(s)v(s)=P_gyxP_k^*\), so \(x\) commutes with every such \(y\) and belongs to the algebra generated by \(\pi'(\mathscr A')\) and \(\widetilde v(G)\).
~~~~

**Attribution**  
First noted by OpenAI GPT-6 Astra (ChatGPT Pro mode) on 7 December 2026, and worked out by a run of Anthropic Claude Opus 5.6 at effort max. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also agreed with the text. No human has checked it.

[Source](../../SOURCES.md#src-870328b2a9cb66) · OA-TAK1-P366-1 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-TAK1-P365-1

**Documented** · a formula

Chapter V, § 7, Formulas (8) and (13), Lemmas 7.5 and 7.11, Theorem 7.12 (proof), Exercises 1 and 2, pp. 364, 365, 366, 369, 370, 371 and 373

*Version*  
Springer, 1979; the pages are the same in the reprint of 2002, Encyclopaedia of Mathematical Sciences 124

**Reading or claim**

~~~~text
P. 364: \(\mathscr R(\mathscr A_{e'},G,\alpha^{e'})=\mathscr R(\mathscr A,G,\alpha)_{e'}\); \(\sigma(x)=x_{e'}\). P. 365, (8): \(x\in\mathscr A\); third line from below: \(P_eu(g)xu(g^{-1}h)^*u(g)^*P_e\). P. 366, line 5 of the display: \(P_g^*\alpha(x(h))P_g\). P. 369: \(\widetilde K(x)\cap\mathscr A=E(K(x)\cap\mathscr A)\); \(E_\tau(\widetilde K(x))=\widetilde K(x)\subset\mathscr A=\{E(x)\}\). P. 370: \(\mathscr A\cap\mathscr{LC}(\mathfrak H)\ne\{0\}\). P. 371, (13): \(h\in\mathscr A'\). P. 373: ergodic free convariant system; \(\xi_0\in\mathfrak H_0\); a orthogonal representation.
~~~~

**Correction or proposal**

~~~~text
P. 364: \(\mathscr R(\mathscr A_{e'},G,\alpha^{e'})=\mathscr R(\mathscr A,G,\alpha)_{\overline e'}\); \(\sigma(x)=x_{\overline e'}\). P. 365, (8): \(x\in\mathscr R\); third line from below: \(P_eu(g)xu(g^{-1}h)^*u(g)^*P_e^*\). P. 366, line 5 of the display: \(P_g^*\alpha_g(x(h))P_g\). P. 369: \(\widetilde K(x)\cap\mathscr A=E(\widetilde K(x)\cap\mathscr A)\); \(E_\tau(\widetilde K(x))=\widetilde K(x)\cap\mathscr A=\{E(x)\}\). P. 370: \(\mathscr A\cap\mathscr{LC}(\mathfrak H_0)\ne\{0\}\). P. 371, (13): \(b\in\mathscr A'\). P. 373: ergodic free covariant system; \(\xi_0\in\mathfrak H\); an orthogonal representation.
~~~~

**Evidence**

~~~~text
On p. 364 the algebra acts on \(\mathfrak K\), and the projection of its commutant is \(\overline e'=e'\otimes1\). Formula (8) is used for \(x\in\mathscr R\) in the last display of p. 365; the operator \(P_e\) maps \(\mathfrak K\) onto \(\mathfrak H\), so the last factor there is \(P_e^*\). On p. 369 \(E\) is the identity on \(\mathscr A\), which gives the first equality for \(\widetilde K(x)\); the set \(\widetilde K(x)\) itself is not contained in \(\mathscr A\) in general, while the argument above, applied to \(E_\tau\), gives \(E_\tau(\widetilde K(x))=\widetilde K(x)\cap\mathscr A\). On p. 370 the trace is that of \(\mathscr L(\mathfrak H_0)\). In (13) the operator is \(b\). In Exercise 2 the space of \(\mathscr R'\) is called \(\mathfrak H=L^2(G\times\Gamma,\delta\times\mu)\).
~~~~

**Scope**  
All results of the section named here stand.

**Attribution**  
Found by a run of Anthropic Claude Opus 5.6 at effort max that read the volumes for the reference. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also agreed with the text. No human has checked it.

[Source](../../SOURCES.md#src-870328b2a9cb66) · OA-TAK1-P365-1 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-TAK1-P363-1

**Documented** · a statement that has to be changed

Chapter V, § 7, Remark after Definition 7.3, p. 363, last sentence of the page

*Version*  
Springer, 1979; the pages are the same in the reprint of 2002, Encyclopaedia of Mathematical Sciences 124

**Reading or claim**

~~~~text
We note that if \(G\) is abelian, then the ergodicity of \(\alpha\) implies automatically the freeness of \(\alpha\).
~~~~

**Correction or proposal**

~~~~text
We note that if \(G\) is abelian and \(\alpha_g\ne\mathrm{id}\) for every \(g\ne e\), then the ergodicity of \(\alpha\) implies automatically the freeness of \(\alpha\).
~~~~

**Evidence**

~~~~text
An action is only a homomorphism of \(G\) into \(\operatorname{Aut}(\mathscr A)\), and an element of its kernel admits the absolutely invariant projection 1. For instance, let \(G=\mathbf Z\) act on \(\mathscr A=\mathbf C^2\) so that 1 interchanges the coordinates: the action is ergodic, and \(\alpha_2\) is the identity. If \(\alpha_g\ne\mathrm{id}\) for \(g\ne e\), the sentence holds: the greatest absolutely invariant projection of \(\alpha_g\) is invariant under every \(\alpha_h\), because \(\alpha_h\) commutes with \(\alpha_g\); by ergodicity it is 0 or 1, and it is not 1.
~~~~

**Scope**  
The remark is not used later in the section: Corollary 7.8 and Theorem 7.12 assume that the action is free, and freeness is seen directly for the examples on p. 371.

**Attribution**  
First noted by OpenAI GPT-6 Astra (ChatGPT Pro mode) on 7 December 2026, and worked out by a run of Anthropic Claude Opus 5.6 at effort max. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also agreed with the text. No human has checked it.

[Source](../../SOURCES.md#src-870328b2a9cb66) · OA-TAK1-P363-1 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA7-C6-2127-08

**Documented** · right endpoint of the spectral partition

Exercise 4(a), (d), p. 66.

*Version*  
M. Takesaki, Theory of Operator Algebras I (1979), Chapter II, §1, supplied page image. These observations concern the neighboring exercise on the Hilbert–Schmidt norm. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The half-open intervals omit \(\|h\|\), so the later claim \(p\xi_1=\xi_1\) need not hold.
~~~~

**Correction or proposal**

~~~~text
Close the final interval on the right. This includes the singleton at zero when all partition points coincide.
~~~~

**Evidence**

~~~~text
For \(h=I\) all the indicated projections are zero. The same issue occurs for \(h=0\).
~~~~

**Scope**  
This is the same place as the record OA-S48, which has the full text.

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2127-08

## OA7-C6-2127-09

**Documented** · sign of the first correction and its bound

Exercise 4(c), p. 66, compared with (f)(iv).

*Version*  
M. Takesaki, Theory of Operator Algebras I (1979), Chapter II, §1, supplied page image. These observations concern the neighboring exercise on the Hilbert–Schmidt norm. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
Both off-diagonal blocks enter \(a_1\) with negative signs, yet \(k_1=h-a_1\) is to commute with \(p\).
~~~~

**Correction or proposal**

~~~~text
Use \(a_1=(1-p)hp+ph(1-p)\). For the constant in (c), center each interval at its midpoint in the estimate of (a). Then \(\|(1-p)hp\|_2\le\sqrt n\,\delta_n/2\), and the two orthogonal blocks give \(\|a_1\|_2\le\sqrt n\,\delta_n/\sqrt2\).
~~~~

**Evidence**

~~~~text
Take \(h=\operatorname{diag}(-1,0)\), \(\xi_1=(1,1)/\sqrt2\) and \(n=1\). Then \((1-p)hp\ne0\). The printed subtraction doubles that block. The smallness requirement holds for sufficiently large \(\varepsilon\).
~~~~

**Scope**  
This is the same place as the record OA-S48, which has the full text.

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2127-09

## OA7-C6-2127-10

**Documented** · next dense vector and accumulated correction

Exercise 4(e)–(f), p. 66.

*Version*  
M. Takesaki, Theory of Operator Algebras I (1979), Chapter II, §1, supplied page image. These observations concern the neighboring exercise on the Hilbert–Schmidt norm. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
After fixing \(q_1\xi_1=\xi_1\), (e) uses \((1-q_1)\xi_1\), which vanishes. The formula for \(k_2\) also omits the first correction when interpreted on the original space.
~~~~

**Correction or proposal**

~~~~text
Use the second vector projected off \(q_1\), apply the procedure to the compression of \(k_1\), extend \(a_2\) by zero, and put \(k_2=k_1-a_2\) on the whole space. Continue with the successive projected vectors as in (f).
~~~~

**Evidence**

~~~~text
With \(h=I\) on \(\mathbb C^2\), choose the first two members of a dense sequence to be the two coordinate vectors. The zero input gives \(q_2=0\), contradicting (f)(ii). In general \(h\) can have a nonzero block coupling the first two chosen subspaces.
~~~~

**Scope**  
This is the same place as the record OA-S48, which has the full text.

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2127-10

## OA7-C6-2137-05

**Documented** · contour qualification

I §4, comparison after Proposition 4.6 before Definition 4.7.

*Version*  
Theory of Operator Algebras I (1979), supplied p. 19. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The holomorphic formula is described with one smooth simple closed contour surrounding the spectrum.
~~~~

**Correction or proposal**

~~~~text
Use a positively oriented boundary in the given open set, enclosing the spectrum once and points outside the open set zero times. In the example choose the two oppositely oriented boundaries of a smaller annulus. In the finite positive invertible case one contour in the right half-plane is enough. The continuous calculus remains valid.
~~~~

**Evidence**

~~~~text
Take the unitary coordinate function on the unit circle and \(f(z)=1/z\) on an annular neighborhood. A single Jordan contour enclosing the entire circle also encloses zero, where the function has a pole. For any spectral point \(w\), the integral of \(1/[z(z-w)]\) around that contour is zero since the residues cancel. This cannot give \(1/w\).
~~~~

**Scope**  
This is the same place as the record OA-S09, which has the full text.

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2137-05

## OA7-C6-2052-03

**Documented** · nested systems require taking increments

II Proposition 1.4 proof pp. 60–61, rearranging the spectral bases.

*Version*  
Theory of Operator Algebras I (1979), supplied page images · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The finite systems chosen for the increasing spectral projections are combined by rearrangement.
~~~~

**Correction or proposal**

~~~~text
Choose an orthonormal eigenbasis on each successive difference of the projection ranges, starting with the first projection. Enumerate the nonzero spectral terms once. If finitely many suffice, stop or use zero coefficients on extra orthogonal directions. In the polar decomposition only the vectors in the initial space are carried to unit vectors by the partial isometry.
~~~~

**Evidence**

~~~~text
For a rank-one projection each cutoff already includes the same eigenspace. Listing all the vectors with repetition destroys orthogonality and repeats the coefficient one infinitely often.
~~~~

**Scope**  
This is the same place as the record OA-S81, which has the full text.

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2052-03

## OA7-C6-2097-02

**Documented** · qualification on projections

II §2 Exercise 1(b) and conclusion (c), p. 71.

*Version*  
Theory of Operator Algebras I, supplied Springer book, printed page read visually including the weights in enlarged type. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
Unboundedness of every subsequence relies on the projections being nonzero eventually.
~~~~

**Correction or proposal**

~~~~text
Take nonzero projections throughout. The corrected terms have norms \(\sqrt n\). A weak operator convergent subsequence is norm bounded, by uniform boundedness first for vectors tested against all vectors and then for the operators. In each topology between weak and \(\sigma\)-strong* zero is therefore an accumulation point without a convergent sequence from this set tending to it. This proves (c).
~~~~

**Evidence**

~~~~text
If zero projections are allowed at infinitely many indices, that subsequence converges in norm to zero.
~~~~

**Scope**  
This is the same place as the record OA7-C6-2097-01, which has the full text.

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2097-02

## OA7-C6-2121-03

**Documented** · missing factor

III §1 p. 116 bottom estimate and Theorem 1.27 proof p. 117.

*Version*  
Theory of Operator Algebras I (1979), supplied pages visually read. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The mesh error is bounded by \(2^{-n}\) independently of \(\|f\|\).
~~~~

**Correction or proposal**

~~~~text
Use \(2^{-n}\|f\|_\infty\) for the real case. Convergence and the theorem stand.
~~~~

**Evidence**

~~~~text
On two atoms take \(f=(4,3)\) at \(n=1\). Rounding down in steps of two gives \((4,2)\), with error one exceeding one half.
~~~~

**Scope**  
This is the same place as the record OA-S24, which has the full text.

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2121-03

## OA7-C6-2102-05

**Documented** · empty closed set convention

IV Theorem 8.2, p. 267, description of the closed subspaces by hits. Compare Appendix Theorem A.17 and Corollary A.18, pp. 385–386.

*Version*  
Theory of Operator Algebras I, supplied Springer volume (1979), visually inspected. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The paragraph calls \(\mathcal C_0(E)\) all closed subsets while the appendix defines the space using nonempty closed sets.
~~~~

**Correction or proposal**

~~~~text
Use the nonempty closed sets as in the appendix, or intersect the conditions with the Borel event of hitting \(E\).
~~~~

**Evidence**

~~~~text
The empty set passes every displayed implication vacuously and has no finite distance at a point. It is not a linear subspace.
~~~~

**Scope**  
This is the same place as the record OA7-C6-2102-07, which has the full text.

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2102-05

## OA7-C6-2102-15

**Documented** · countable parameterization

IV §8 Theorem 8.2 p. 266, Borel step for L and M.

*Version*  
Theory of Operator Algebras I (1979), supplied Springer page images, direct inspection. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The finite dimension of \(X_n(F)\) is invoked to make the supremum a countable one as \(F\) varies. Pointwise finite dimension does not by itself supply a family of Borel functions.
~~~~

**Correction or proposal**

~~~~text
For \(a\in\mathbb Q^n\), take \(u_a=\sum_{k\le n}a_kx_k\) before passing to the quotient. The norm at \(x_{n+1}+u_a\) is Borel by definition. The other term is the linear combination of the already measurable values. The quotient images are dense in each finite span, so continuity gives the supremum over this same countable set. Apply (3) for the infimum.
~~~~

**Evidence**

~~~~text
On a two-point space with trivial measurable structure let each fibre be \(\mathbb R\) and take a constant-in-the-fibre objective whose base value is the indicator of one point. Its fibre supremum is not measurable. Here the needed extra structure comes from the fixed generating vectors.
~~~~

**Scope**  
This is the same place as the record OA7-C6-2102-13, which has the full text.

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2102-15

## OA7-C6-2108-12

**Documented** · countable and null cases

IV §8, Lemma 8.22 pp. 275–276, initial reductions.

*Version*  
M. Takesaki, Theory of Operator Algebras I, supplied book, 1979. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The reduction to the full interval and replacement by equivalent probabilities need separate readings for countable spaces and zero measure.
~~~~

**Correction or proposal**

~~~~text
For two zero measures use the empty conull sets. Otherwise use strictly positive integrable densities to normalize. Embed each standard Borel space into the interval with Borel image and extend its measure by zero. After the interval argument, intersect the source and target with the respective images and pull back the restrictions under the inverse maps. This also works when a whole interval model is unavailable.
~~~~

**Evidence**

~~~~text
The single positive atom is a standard measure space but cannot be Borel isomorphic to the whole interval. A zero measure has no equivalent probability. If either measure is zero, the isomorphism implies that both algebras vanish.
~~~~

**Scope**  
This is the same place as the record OA-S121, which has the full text.

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2108-12

## OA7-C6-2028-11

**Documented** · conditional qualification of the closed-subspace argument

IV.8, proof of Theorem 8.28 p. 281, closedness of representations, compared with I.9 p. 36 after Definition 9.3.

*Version*  
Theory of Operator Algebras I (1979), supplied book · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
Closedness of \(\mathrm{Rep}(A;\mathfrak H_0)\) needs a convention on degeneracy. The earlier default convention is nondegeneracy unless confusion threatens.
~~~~

**Correction or proposal**

~~~~text
Allow all star homomorphisms in the closed ambient set. Multiplication on fixed norm balls and adjoint are strong-star continuous. If desired impose nondegeneracy as a \(G_\delta\). For countable dense vectors \(\xi_j\), require every \(\xi_j\) to be approximated to each positive rational tolerance by a finite sum of vectors \(\pi(a)\eta\). Each tolerance test is a union of open conditions and hence open. The resulting space is still Polish. The distinction was pointed out by the independent reviewer and checked against both printed passages.
~~~~

**Evidence**

~~~~text
Under the nondegenerate convention, take \(A=c_0\) and \(\mathfrak H_0=\mathbb C\). The coordinate evaluations are nondegenerate and converge pointwise in norm to the zero homomorphism, which is degenerate. This test applies even among contractions.
~~~~

**Scope**  
This is the same place as the record OA7-C6-2028-10, which has the full text.

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2028-11

## OA7-C6-2053-02

**Documented** · additional shrinking or a weaker conclusion

Proposition 7.3 pp. 254–255, last sentence about Urysohn functions and first line of p. 255.

*Version*  
Theory of Operator Algebras I (1979), supplied commercial book, IV §7 · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The functions vanish outside \(V_i\). The next line uses containment of their closed supports in \(V_i\).
~~~~

**Correction or proposal**

~~~~text
Choose an intermediate open set with closure inside \(V_i\) and containing the compact \(U_i\), then require vanishing off it. Alternatively use only that a nonzero summand occurs in \(V_i\), which suffices for the estimate. OA 017D gives the support inclusion directly.
~~~~

**Evidence**

~~~~text
On \([0,1]\), take \(f(t)=t\), centre zero and radius one. The function \(h(t)=\min(1,2-2t)\) equals one on the half-radius closed set and vanishes at one. Its closed support still contains one. Dividing by a positive continuous sum leaves its support unchanged.
~~~~

**Scope**  
This is the same place as the record OA-S95, which has the full text.

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2053-02

## OA7-C6-2053-04

**Documented** · gap for p greater than one, even for a norm-convergent sequence

Proposition 7.4 p. 256, first implication following the sum of integrals.

*Version*  
Theory of Operator Algebras I (1979), supplied commercial book, IV §7 · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
After selecting an approximating sequence whose increments have summable pth powers of their norms, pointwise convergence off a locally null set is inferred from pointwise p-summability.
~~~~

**Correction or proposal**

~~~~text
Choose a faster subsequence with \(\sum_n\|f_{n+1}-f_n\|_p<\infty\). On each compact set, Minkowski bounds the norms of the finite sums of pointwise increment norms by this same sum. Monotone convergence of their pth powers gives an almost everywhere finite majorant on each compact. The vector series converges absolutely off the locally null divergence set, and OA 015Z gives local measurability after setting its limit to zero there.
~~~~

**Evidence**

~~~~text
Fix \(p>1\). On Cantor space with fair coin probability, at stage \(m\ge1\) visit each of the \(2^m\) clopen cylinders of length \(m\) in turn. On each, ramp its indicator from zero to full height and back to zero in \(2^m\) equal steps each way. All terms are continuous and the stage norms are at most \(2^{-m/p}\), so the concatenation tends to zero in \(L^p\). At every point the pth powers of successive increments sum to \(2\cdot 2^{-m(p-1)}\) per stage, summable over stages. Yet each point sees zero and one at every stage.
~~~~

**Scope**  
This is the same place as the record OA-S53, which has the full text.

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2053-04

## OA7-C6-2053-05

**Documented** · tail estimate for p greater than one

Proposition 7.4 p. 256, second chain of displays, first bound and left side.

*Version*  
Theory of Operator Algebras I (1979), supplied commercial book, IV §7 · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The pth power of the tail norm is bounded by the sum of the pth powers of the increments. The left side also writes \(f(\gamma)\) in a norm of functions.
~~~~

**Correction or proposal**

~~~~text
Use the same faster subsequence and \(\|f-f_n\|_p\le\sum_{k\ge n}\|f_{k+1}-f_k\|_p\), by finite Minkowski followed by monotone convergence of the pointwise scalar bounds on each compact and a supremum over compacts. The right side tends to zero.
~~~~

**Evidence**

~~~~text
On a one-point probability space take the sequence starting at zero, then one and then constantly two. At index zero the proposed bound is \(2^p\le 2\).
~~~~

**Scope**  
This is the same place as the record OA-S53, which has the full text.

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2053-05

## OA7-C6-2053-08

**Documented** · power of the mass

Proposition 7.4 p. 257, last two estimates.

*Version*  
Theory of Operator Algebras I (1979), supplied commercial book, IV §7 · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The integral over \(K\) of a pth power with pointwise error below \(\varepsilon\) contributes \(\varepsilon^p\mu(K)^p\) to the first upper bound.
~~~~

**Correction or proposal**

~~~~text
Use \(\varepsilon^p\mu(K)\) in both estimates. The corrected total still tends to zero for each fixed compact set.
~~~~

**Evidence**

~~~~text
Take the whole space a singleton of mass \(1/4\), \(p=2\), and constant approximation error \(3\varepsilon/4\), with no contribution outside. The pth power error is \(9\varepsilon^2/64\), larger than \(\varepsilon^2/16\).
~~~~

**Scope**  
This is the same place as the record OA-S82, which has the full text.

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2053-08

## OA7-C6-1978-04

**Documented** · compressed inference

p. 376, proof of Theorem A.1, necessity

*Version*  
Theory of Operator Algebras I, 1979 · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The argument infers a singleton intersection from decreasing open traces \(U_n\cap Y\) with shrinking diameters.
~~~~

**Correction or proposal**

~~~~text
Use the local base mentioned in the next sentence. Choose \(y_n\in U_n\cap Y\). It is Cauchy in the compatible complete metric of \(Y\) and tends to \(x\) in the ambient space. Uniqueness puts \(x\) in \(Y\), and shrinking diameters give the singleton. A.1 stands.
~~~~

**Evidence**

~~~~text
The nested nonempty open intervals \((0,1/n)\) have shrinking diameter in the complete real line but empty intersection. The fact that the actual \(U_n\) are neighbourhoods of a point \(x\in\overline Y\) is essential.
~~~~

**Scope**  
This is the same place as the record OA-S128, which has the full text.

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1978-04

## OA7-C6-1977-09

**Editorial** · empty-set convention

A.17 p. 386, density criterion

*Version*  
Theory of Operator Algebras I, 1979 · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The proof uses the function \(f_{\overline{K\cap G_n}}\) defined initially for nonempty compacta.
~~~~

**Correction or proposal**

~~~~text
Set distance to the empty set equal to \(+\infty\). Strict finite sublevels are open hits, and the density criterion and theorem hold.
~~~~

**Evidence**

~~~~text
With \(X=G_n=(0,1)\) in \([0,1]\), \(K=\{0\}\) has \(K\cap G_n=\varnothing\).
~~~~

**Scope**  
The text can stay as it is printed: the note spells out a detail or a convention that a reader of the book supplies.

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also found that nothing has to be changed. No human has checked it.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1977-09

## OA7-C6-2063-02

**Editorial** · zero fibre convention

After Definition 8.17 p. 273, first sentence of the dimension decomposition. Compare Definition 8.9 pp. 269–270.

*Version*  
M. Takesaki, Theory of Operator Algebras I, supplied volume, IV §8. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
The dimension levels used for the proof begin with \(1\) and end with \(+\infty\).
~~~~

**Correction or proposal**

~~~~text
If zero fibres are admitted, include the measurable zero stratum with its unique unitary to the zero space and its unique operator algebra. No change is necessary under a nonzero convention.
~~~~

**Evidence**

~~~~text
The field axioms admit the identically zero family with every generator zero. Such a base is missed if the listed strata are meant to cover the base and zero fibres are permitted. Zero fibres have no effect on the integrated Hilbert space.
~~~~

**Scope**  
The text can stay as it is printed: the note spells out a detail or a convention that a reader of the book supplies.

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also found that nothing has to be changed. No human has checked it.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2063-02

## OA7-C6-1983-01

**Editorial** · empty-space boundary

Appendix Lemma A.2 p. 377, with the sentence following the definition

*Version*  
Theory of Operator Algebras I, 1979 · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
Every Polish space is the range of a continuous map from Baire space.
~~~~

**Correction or proposal**

~~~~text
Require a nonempty target for the Baire-space surjection. Use an empty Polish domain for the empty analytic set. The nonempty construction and the intrinsic definition stand.
~~~~

**Evidence**

~~~~text
The empty space has a complete separable metric, but no function from the nonempty \(\mathbb N^{\mathbb N}\) to it exists.
~~~~

**Scope**  
The text can stay as it is printed: the note spells out a detail or a convention that a reader of the book supplies.

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also found that nothing has to be changed. No human has checked it.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1983-01

## OA-TAK1-P379-1

**Editorial** · words

Appendix, Paragraph before Lemma A.5, p. 379, "Since any open closed subset of a Lusin space is a Lusin set, any \\(G\_\\delta\\)-set in a Lusin space is again a Lusin set"

*Version*  
Springer, 1979; the pages are the same in the reprint of 2002, Encyclopaedia of Mathematical Sciences 124

**Reading or claim**

~~~~text
"Since any open closed subset of a Lusin space is a Lusin set, any \(G_\delta\)-set in a Lusin space is again a Lusin set."
~~~~

**Correction or proposal**

~~~~text
"Since any open or closed subset of a Lusin space is a Lusin set, any \(G_\delta\)-set in a Lusin space is again a Lusin set."
~~~~

**Evidence**

~~~~text
If \(f\) is a continuous bijection of a Polish space \(P\) with property \((*)\) onto \(X\), and \(S\) is open or closed in \(X\), then \(f^{-1}(S)\) is open or closed in \(P\), hence a Polish space with property \((*)\). For the conclusion one needs the open sets, whose countable intersections are the \(G_\delta\)-sets; subsets that are both open and closed would not suffice, since \([0,1]\) has only two of them.
~~~~

**Scope**

~~~~text
The conclusion, and its use for \([0,1]^{\mathbf N}\), Polish spaces and Theorem A.6, stand.
~~~~

**Attribution**  
Found by a run of Anthropic Claude Opus 5.6 at effort max that read the volumes for the reference. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also agreed with the text. No human has checked it.

[Source](../../SOURCES.md#src-870328b2a9cb66) · OA-TAK1-P379-1 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA7-C6-2016-02

**Editorial** · words

Appendix, Theorem A.16, p. 384, proof of Theorem A.16, the line after the second display

*Version*  
Theory of Operator Algebras I, 1979 · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
"\(\psi^{-1}(\{\bar m:\bar m<\bar n\})\) is a Soulsin set."
~~~~

**Correction or proposal**

~~~~text
"\(\psi^{-1}(\{\bar m:\bar m<\bar n\})\) is a Souslin set."
~~~~

**Evidence**

~~~~text
Transposed letters in the name of Souslin, which is spelled Souslin everywhere else in the appendix.
~~~~

**Scope**  
Nothing else is affected.

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2016-02 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA7-C6-1984-02

**Editorial** · words

Appendix, Theorem A.3, p. 378, proof of Theorem A.3, the line after "Since \\(y\\ne y^\\prime\\)"

*Version*  
Theory of Operator Algebras I, 1979 · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
"there exist adjoint open sets \(V\) and \(W\) such that \(y\in V\) and \(y^\prime\in W\)."
~~~~

**Correction or proposal**

~~~~text
"there exist disjoint open sets \(V\) and \(W\) such that \(y\in V\) and \(y^\prime\in W\)."
~~~~

**Evidence**

~~~~text
The proof concludes that \(Y(n_1,\ldots,n_k)\subset V\) and \(Y^\prime(m_1,\ldots,m_k)\subset W\) are separated by the Borel set \(V\), which uses \(V\cap W=\varnothing\).
~~~~

**Scope**  
Theorem A.3 and its proof are unchanged.

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1984-02 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA7-C6-2128-09

**Editorial** · words

Chapter II, § 1, Exercise 2(g)(iii), p. 65, Exercise 2(g), (iii)

*Version*  
M. Takesaki, Theory of Operator Algebras I (1979), supplied volume I, II §1. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
(iii) adding a finitely many new terms in front of a sequence in \(E(\mathscr I)\).
~~~~

**Correction or proposal**

~~~~text
(iii) adding finitely many new terms in front of a sequence in \(E(\mathscr I)\).
~~~~

**Evidence**

~~~~text
The article "a" is superfluous.
~~~~

**Scope**  
Nothing else is affected.

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2128-09 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA7-C6-2127-32

**Editorial** · words

Chapter II, § 1, Exercise 4(f)(i), p. 66, Exercise 4(f), (i)

*Version*  
M. Takesaki, Theory of Operator Algebras I (1979), supplied volume, II §1. I compared the page image at high magnification with the adjacent formulas. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
(i) \(\{q_n\}\) is orthogonal family of projections of finite rank
~~~~

**Correction or proposal**

~~~~text
(i) \(\{q_n\}\) is an orthogonal family of projections of finite rank
~~~~

**Evidence**

~~~~text
The article is missing.
~~~~

**Scope**  
Nothing else is affected.

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2127-32 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA7-C6-2052-02

**Editorial** · words

Chapter II, § 1, Proposition 1.4, p. 60, line after the second display of Proposition 1.4

*Version*  
Theory of Operator Algebras I (1979), supplied page images · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
… then \(x\) is represented in the form \(x=\sum_{n=1}^\infty\alpha_nt_{\xi_n,\xi_n}\) and \(\mathrm{Sp}(x)=\{\alpha_n\}\cup\{0\}\) be a normalized orthogonal system \(\{\xi_n\}\) …
~~~~

**Correction or proposal**

~~~~text
… by a normalized orthogonal system \(\{\xi_n\}\) and a real sequence \(\{\alpha_n\}\in(c_0)\) …
~~~~

**Evidence**

~~~~text
The word "be" stands for "by".
~~~~

**Scope**  
Nothing else is affected.

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2052-02 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-TAK1-P124-1

**Editorial** · words

Chapter III, § 2, Paragraph after Definition 2.8, p. 124, seventh line of the paragraph after Definition 2.8

*Version*  
Springer, 1979; the pages are the same in the reprint of 2002, Encyclopaedia of Mathematical Sciences 124

**Reading or claim**

~~~~text
… invariant subspaces of \(A^*\) be means of projections in the universal enveloping von Neumann algebra \(\widetilde A\) of \(A\).
~~~~

**Correction or proposal**

~~~~text
… by means of projections … (noted by T. Potter)
~~~~

**Evidence**

~~~~text
The word "be" stands for "by". The misprint is from the notes of T. Potter on Volume I.
~~~~

**Scope**  
Nothing else is affected.

**Attribution**  
Found by a run of Anthropic Claude Opus 5.6 at effort max that read the volumes for the reference. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also agreed with the text. No human has checked it.

[Source](../../SOURCES.md#src-870328b2a9cb66) · OA-TAK1-P124-1 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-TAK1-P172-1

**Editorial** · words

Chapter III, § 6, Theorem 6.30, pp. 172-173, statement of Theorem 6.30

*Version*  
Springer, 1979; the pages are the same in the reprint of 2002, Encyclopaedia of Mathematical Sciences 124

**Reading or claim**

~~~~text
The multiplier algebra \(M(A)\) of an algebra \(C^*\)-algebra \(A\) with spectrum \(\Omega\) is isomorphic to the algebra \(C_b(\Omega)\) of all bounded continuous functions \(\Omega\); …
~~~~

**Correction or proposal**

~~~~text
The multiplier algebra \(M(A)\) of an abelian \(C^*\)-algebra \(A\) with spectrum \(\Omega\) is isomorphic to the algebra \(C_b(\Omega)\) of all bounded continuous functions on \(\Omega\); …
~~~~

**Evidence**

~~~~text
The hypothesis that \(A\) is abelian is the one used in the proof (\(A=C_\infty(\Omega)\)) and in the paragraph before the theorem.
~~~~

**Scope**  
The proof stands as printed.

**Attribution**  
Found by a run of Anthropic Claude Opus 5.6 at effort max that read the volumes for the reference. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also agreed with the text. No human has checked it.

[Source](../../SOURCES.md#src-870328b2a9cb66) · OA-TAK1-P172-1 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-TAK1-P287-1

**Editorial** · words

Chapter IV, Notes, Notes to Chapter IV, p. 287, Notes, line 7 from below

*Version*  
Springer, 1979; the pages are the same in the reprint of 2002, Encyclopaedia of Mathematical Sciences 124

**Reading or claim**

~~~~text
The formulation of the central decomposition of a state was first given by S. Sakai [310]
~~~~

**Correction or proposal**

~~~~text
The formulation of the central decomposition of a state was first given by S. Sakai [311]
~~~~

**Evidence**

~~~~text
In the bibliography (p. 402) [310] is "Weakly compact operators on operator algebras", and [311] is "On the central decomposition for positive functionals on \(C^*\)-algebras".
~~~~

**Scope**  
The other references to Sakai in the Notes on pp. 180, 230 and 336 agree with the titles on p. 402.

**Attribution**  
First noted by OpenAI GPT-6 Astra (ChatGPT Pro mode) on 7 December 2026, and worked out by a run of Anthropic Claude Opus 5.6 at effort max. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also agreed with the text. No human has checked it.

[Source](../../SOURCES.md#src-870328b2a9cb66) · OA-TAK1-P287-1 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA7-C6-2110-15

**Editorial** · words

Chapter IV, § 2, Sentence before (2), p. 188, first line of the paragraph after (1)

*Version*  
Theory of Operator Algebras I, supplied 1979 volume, visual inspection. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
It is sometimes very useful to identity \(E_1\otimes E_2\) with a subspace of …
~~~~

**Correction or proposal**

~~~~text
It is sometimes very useful to identify \(E_1\otimes E_2\) with a subspace of …
~~~~

**Evidence**

~~~~text
The verb is meant.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2110-15 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA7-C6-2093-07

**Editorial** · words

Chapter IV, § 2, Theorem 2.3, p. 191, second line, end of the proof of Theorem 2.3

*Version*  
Theory of Operator Algebras I, first edition, supplied PDF. Printed page image. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
hence \(f\) is bound with respect to the \(\gamma\)-norm.
~~~~

**Correction or proposal**

~~~~text
hence \(f\) is bounded with respect to the \(\gamma\)-norm.
~~~~

**Evidence**

~~~~text
The adjective is meant.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2093-07 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA7-C6-2085-10

**Editorial** · words

Chapter IV, § 6, Theorem 6.19, p. 239, last sentence of Theorem 6.19, and the last line of (ii) implies (iii) in its proof

*Version*  
Takesaki I, supplied commercial scan, printed p. 239. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
If this the case, then \(\theta_\mu\) is an isomorphism of \(L^\infty(\mathfrak S,\mu)\) into \(\pi_\varphi(A)'\). In the proof: Hence the orthogonality of \(\theta_\mu(\chi_E)\) and \(\theta_\mu(1-\chi_E)\) imply \(\theta_\varphi^{-1}(\psi)=0\).
~~~~

**Correction or proposal**

~~~~text
If this is the case, then \(\theta_\mu\) is an isomorphism of \(L^\infty(\mathfrak S,\mu)\) into \(\pi_\varphi(A)'\). In the proof: Hence the orthogonality of \(\theta_\mu(\chi_E)\) and \(\theta_\mu(1-\chi_E)\) implies \(\theta_\varphi^{-1}(\psi)=0\).
~~~~

**Evidence**

~~~~text
The verb is missing in the first sentence; the subject of the second is singular.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2085-10 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-TAK1-P250-1

**Editorial** · words

Chapter IV, § 6, Theorem 6.34, p. 250, Theorem 6.34, first line

*Version*  
Springer, 1979; the pages are the same in the reprint of 2002, Encyclopaedia of Mathematical Sciences 124

**Reading or claim**

~~~~text
The set \(\mathfrak F\) of all factorial states on a seprable unital \(C^*\)-algebra \(A\)
~~~~

**Correction or proposal**

~~~~text
The set \(\mathfrak F\) of all factorial states on a separable unital \(C^*\)-algebra \(A\)
~~~~

**Evidence**

~~~~text
The word is "separable".
~~~~

**Scope**  
The theorem stands.

**Attribution**  
Found by a run of Anthropic Claude Opus 5.6 at effort max that read the volumes for the reference. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also agreed with the text. No human has checked it.

[Source](../../SOURCES.md#src-870328b2a9cb66) · OA-TAK1-P250-1 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA7-C6-2092-08

**Editorial** · words

Chapter IV, § 7, Proposition 7.16(ii), p. 263, proof of Proposition 7.16, line before the second display

*Version*  
M. Takesaki, Theory of Operator Algebras I (1979), supplied PDF. Checked typeset pages 259 and 263 directly. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
“Let \(\rho\) be a lifting of \(L^\infty(\Gamma,\mu)\) onto \(\mathscr L^\infty(\Gamma,\mu)\)”.
~~~~

**Correction or proposal**

~~~~text
“Let \(\rho\) be a lifting of \(L^\infty(\Gamma,\mu)\) into \(\mathscr L^\infty(\Gamma,\mu)\)”.
~~~~

**Evidence**

~~~~text
By the definition on p. 259 a lifting is an isomorphism of \(L^\infty(\Gamma,\mu)\) into the algebra \(\mathscr L^\infty(\Gamma,\mu)\) of all bounded measurable functions, and \(\rho(f)\) is a representative of \(f\). Its range contains only one function of each class: on \([0,1]\) with the Lebesgue measure the function \(\mathbf 1_{\{0\}}\) belongs to the class \(0\), and \(\rho(0)=0\).
~~~~

**Scope**

~~~~text
The proof uses only that \(\rho\) is a lifting in the sense of p. 259; pp. 259, 261 and 264 have “into”.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2092-08 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA7-C6-2093-09

**Editorial** · words

Chapter IV, § 7, Proposition 7.16(ii), p. 263, sentence after the third display of the proof

*Version*  
Theory of Operator Algebras I, first edition, supplied PDF. Printed page image. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
“Since the both sides of integral formula (7) are continuous linear functionals on \(L^1_E(\Gamma,\mu)\)”.
~~~~

**Correction or proposal**

~~~~text
“Since both sides of integral formula (7) are continuous linear functionals on \(L^1_E(\Gamma,\mu)\)”.
~~~~

**Evidence**

~~~~text
The article before “both sides” is superfluous.
~~~~

**Scope**

~~~~text
The argument is unchanged: the two functionals agree on the elements \(f\otimes a\), whose linear span is dense.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2093-09 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA7-C6-2065-13

**Editorial** · words

Chapter IV, § 7, Proposition 7.2, p. 254, lines 7 and 8 (proof of Proposition 7.2)

*Version*  
Theory of Operator Algebras I (1979), original page image supplied. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
“For each \(n\), let \(K_n\) be a compact subset of \(K'_\infty\) such that that \(\mu(K'_\infty-K_n)<\varepsilon/2^{n+1}\)”; the word “that” stands at the end of one line and again at the beginning of the next.
~~~~

**Correction or proposal**

~~~~text
“For each \(n\), let \(K_n\) be a compact subset of \(K'_\infty\) such that \(\mu(K'_\infty-K_n)<\varepsilon/2^{n+1}\)”.
~~~~

**Evidence**

~~~~text
The word is printed twice across the line break.
~~~~

**Scope**

~~~~text
The estimate \(\mu(K'_\infty-K_0)<\varepsilon/2\) is unchanged.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2065-13 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA7-C6-2102-09

**Editorial** · words

Chapter IV, § 8, Corollary 8.6, p. 269, last sentence of the proof of Corollary 8.6

*Version*  
Theory of Operator Algebras I, supplied Springer volume (1979), visually inspected. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
“The map \((\mathscr M,\mathscr N)\mapsto b_k(\mathscr M,\mathscr N)\) is Borel, so that our assertion follows from Theorem 8.2.”
~~~~

**Correction or proposal**

~~~~text
“The map \((\mathscr M,\mathscr N)\mapsto b_k(\mathscr M,\mathscr N)\) is Borel, so that our assertion follows from Corollary 8.3.”
~~~~

**Evidence**

~~~~text
Theorem 8.2 gives choice functions on \(\mathfrak W(E^*)\). Here a countable family of Borel functions with \(\{b_k(\mathscr M,\mathscr N)\}\) dense in \((\mathscr M\vee\mathscr N)_1\) is already given, and one concludes that \((\mathscr M,\mathscr N)\mapsto\mathscr M\vee\mathscr N\) is Borel; this is the “if” part of Corollary 8.3, with \(\Gamma=\mathfrak A\times\mathfrak A\), that is, \(\|\varphi|_{\mathscr M\vee\mathscr N}\|=\sup_k|\varphi(b_k(\mathscr M,\mathscr N))|\) for \(\varphi\in\mathscr L(\mathfrak H)_*\).
~~~~

**Scope**

~~~~text
The proof is unchanged. The first citation of Theorem 8.2 in the same proof, for the choice functions \(a_i\), is right.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2102-09 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA7-C6-2060-01

**Editorial** · words

Chapter IV, § 8, Section 8, after (4'), p. 272, sentence after (4')

*Version*  
M. Takesaki, Theory of Operator Algebras I, supplied volume, IV §8. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
“The usual Riesz–Fisher type of arguments shows that \(\mathfrak H\) is indeed complete”.
~~~~

**Correction or proposal**

~~~~text
“The usual Riesz–Fischer type of arguments shows that \(\mathfrak H\) is indeed complete”.
~~~~

**Evidence**

~~~~text
The theorem is named after Ernst Fischer.
~~~~

**Scope**  
Nothing else is affected; the name occurs only here in the three volumes.

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew; it takes the place of an earlier text of ours that was not right in every point. No human has checked it.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2060-01 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA7-C6-2063-01

**Editorial** · words

Chapter IV, § 8, Section 8, after Definition 8.17, p. 273, paragraph after Definition 8.17

*Version*  
M. Takesaki, Theory of Operator Algebras I, supplied volume, IV §8. · 1979 · Springer · 10.1007/978-1-4612-6188-9

**Reading or claim**

~~~~text
“Therefore, by Corollary 8.3 the map: \(\gamma\in\Gamma_n\mapsto U(\gamma)\mathscr M(\gamma)U(\gamma)^*\in\mathfrak A(\mathfrak H_n)\) is measurable”.
~~~~

**Correction or proposal**

~~~~text
“Therefore, by Remark 8.8 the map: \(\gamma\in\Gamma_n\mapsto U(\gamma)\mathscr M(\gamma)U(\gamma)^*\in\mathfrak A(\mathfrak H_n)\) is measurable”.
~~~~

**Evidence**

~~~~text
Definition 8.17 provides measurable fields \(x_n(\cdot)\) which generate \(\mathscr M(\gamma)\), whereas Corollary 8.3 asks for functions whose values are weakly\({}^*\) dense in the unit ball. The passage from generators to such functions, by polynomials with rational coefficients, is the argument of Corollary 8.6, and Remark 8.8 states the result in just the form needed. The exceptional null set in Definition 8.17 does no harm, because measurability in this section means \(\mu\)-measurability, and changing the map on a \(\mu\)-null set does not affect it.
~~~~

**Scope**  
The conclusion of the paragraph and Theorem 8.18 are unchanged.

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew; it takes the place of an earlier text of ours that was not right in every point. No human has checked it.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2063-01 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)
