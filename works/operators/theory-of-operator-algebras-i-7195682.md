# Theory of Operator Algebras I

Masamichi Takesaki

The corrections to the three volumes, in the order of the pages, and extensions of their results are in one document: [PDF](../../documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf) and [LaTeX](../../documents/takesaki-theory-of-operator-algebras/takesaki_notes.tex).

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

21 documented · 1 rejected · 3 reported

## OA-S21

**Reported** · Source reading

A separating family of Borel sets need not generate without countability · p. 382

*Version*  
1979

**Reading or claim**

~~~~text
A separating family of Borel sets need not generate without countability
~~~~

**Evidence**

~~~~text
Takesaki (1979), Appendix, Corollary A.12, p. 382. The corollary omits the countability assumption present in that argument.

On X=[0,1], the family of all singleton subsets is a separating family of Borel sets. The sigma-algebra it generates consists exactly of the countable and co-countable subsets: this collection is itself a sigma-algebra containing the singletons, and every countable set is a countable union of singletons. It does not contain [0,1/2], although that interval is Borel. Hence the unrestricted printed assertion is false.

The valid assertion is the one established immediately above the corollary: a countable separating family of Borel sets in a Souslin–Borel space generates its Borel structure. The audit retains this hypothesis. No accepted row at this stage cites the unqualified corollary.
~~~~

**Scope**  
This is the same place as the record OA7-C6-1979-01, which has the full text.

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S21 · [Original passage or record](https://doi.org/10.1007/978-1-4612-6188-9)

## OA-S20

**Documented** · a statement that has to be changed

Appendix, Lemma A.5, p. 379, Lemma A.5 and its proof, and its use in the proof of Theorem A.6, pp. 379–380 (definition of \\(N\\), and "Since \\(n\_k\\le N\_k\\), \\(\\bar n\\) is a point of \\(N\\)") and of Corollary A.11, p. 381 ("Then \\(N\_k\\ge2\\) for infinitely many \\(k\\)"); the appendices of II and III do not repeat the lemma

*Version*  
1979

**Reading or claim**

~~~~text
"For any Lusin space \(X\) (hence for any Polish space), there exists a continuous bijection \(\varphi\) from \(\prod_{k=1}^{\infty}\mathbf N_k\) onto \(X\), where \(\mathbf N_k=\mathbf N\) or \(\{1,2,\ldots,N_k\}\)."
~~~~

**Correction or proposal**

~~~~text
"For any Lusin space \(X\) (hence for any Polish space), there exist a closed subset \(N\) of \(\mathbf N^{\mathbf N}\) and a continuous bijection \(\varphi\) from \(N\) onto \(X\)." In the proof the number of sets \(F(n_1,\ldots,n_k,n)\), \(1\le n\le N(n_1,\ldots,n_k)\), is allowed to depend on \((n_1,\ldots,n_k)\), and \(N\) is the set of all sequences with \(n_{k+1}\le N(n_1,\ldots,n_k)\) for every \(k\). In the proof of Theorem A.6 one takes \(N(n_1,\ldots,n_k)=\{\bar m\in N:m_1=n_1,\ldots,m_k=n_k\}\), and \(\bar n\in N\) because \(N\) is closed. In the proof of Corollary A.11 the sentence "Then \(N_k\ge2\) for infinitely many \(k\)" becomes: "Then \(N\) contains a homeomorphic image of \(C=\{0,1\}^{\mathbf N}\)."
~~~~

**Evidence**

~~~~text
Let \(X\) be the topological sum of the Cantor set and one point \(p\). It is Polish and uncountable, and \(p\) is isolated. If only finitely many of the discrete factors \(\mathbf N_k\) have more than one point, their product \(P\) is countable and does not map onto \(X\). If infinitely many have more than one point, \(P\) has no isolated point, whereas a continuous bijection \(\varphi\) of \(P\) onto \(X\) would make \(\varphi^{-1}(\{p\})\) an open set with one point.

With the closed set \(N\) the printed proof goes through. Let \(X\) be Polish with property \((*)\) and complete metric \(d\). An open and closed set \(F\ne\varnothing\) has, for each \(\varepsilon>0\), a countable covering by open and closed subsets of diameter at most \(\varepsilon\); subtracting from each set the preceding ones and leaving out the empty ones, one gets a disjoint covering indexed by \(\mathbf N\) or by an initial segment of \(\mathbf N\). Repeating this with \(\varepsilon=2^{-k}\) at step \(k\), one gets the sets \(F(n_1,\ldots,n_k)\) and the closed set \(N\), and \(\{\varphi(\bar n)\}=\bigcap_kF(n_1,\ldots,n_k)\) defines a continuous bijection of \(N\) onto \(X\). In the proof of Theorem A.6 a point \(y\in B\) gives a sequence \(\bar n\) with \(y\in\overline{Y(n_1,\ldots,n_k)}\) for all \(k\); hence every \(N(n_1,\ldots,n_k)\) is non-empty, and \(\bar n\in N\) since \(N\) is closed. The rest is as printed.

For Corollary A.11 let \(N\subset\mathbf N^{\mathbf N}\) be closed and uncountable, and let \(N^\prime\) be the set of those \(\bar n\in N\) for which all \(N(n_1,\ldots,n_k)\) are uncountable. Then \(N\setminus N^\prime\) is a countable union of countable sets which are open in \(N\), so that \(N^\prime\) is closed and every non-empty set \(N^\prime(n_1,\ldots,n_k)\) is uncountable. Hence each of them contains two disjoint non-empty sets of the same form with longer indices, and the usual dyadic construction gives an injective continuous map of the compact space \(C\) into \(N\).
~~~~

**Scope**  
Theorem A.6, Corollary A.11 and all later results of the appendix stand; Lemma A.5 is used only in the proofs of these two. The printed form is right for spaces such as the space of irrational numbers.

**Attribution**  
Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S20 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-S128

**Documented** · a step in a proof

Appendix, Theorem A.1, p. 376, proof of Theorem A.1, the lines after "we may assume that \\(\\{U\_n\\}\\) is decreasing"; the appendices of II and III do not repeat Theorem A.1

*Version*  
1979

**Reading or claim**

~~~~text
The open subsets \(U_n\cap Y\) of \(Y\) decrease and their diameters tend to zero: "Hence \(\bigcap_{n=1}^{\infty}\{U_n\cap Y\}\) is a singleton, say \(\{y\}\)."
~~~~

**Correction or proposal**

~~~~text
"Hence the intersection of the closures of the sets \(U_n\cap Y\) in \(Y\) is a singleton, say \(\{y\}\). Since \(\{U_n\}\) can be chosen to be a fundamental system of neighborhoods of \(x\), we have \(x=y\in Y\)."
~~~~

**Evidence**

~~~~text
Completeness of \(d\) gives a common point for decreasing nonempty closed sets whose diameters tend to zero; for open sets it does not suffice, as the intervals \(\left]0,1/n\right[\) in \(\mathbf R\) show. With the closures \(F_n\) of \(U_n\cap Y\) in \(Y\) the step is complete: \(F_n\ne\varnothing\) because \(x\in\overline Y\), the diameter of \(F_n\) is that of \(U_n\cap Y\), so \(\bigcap_n F_n=\{y\}\) with \(y\in Y\). If \(\{U_n\}\) is a fundamental system of neighborhoods of \(x\) in the metrizable space \(X\), then \(\bigcap_n\overline{U_n}=\{x\}\), and \(y\in\overline{U_n}\) for every \(n\) gives \(x=y\in Y\).
~~~~

**Scope**  
Theorem A.1 and the rest of its proof stand as printed, and so does everything that uses the theorem. The same argument with closed sets is given correctly on p. 377 before Lemma A.2.

**Attribution**  
Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S128 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-S22

**Documented** · a step in a proof

Appendix, Theorem A.16, p. 384, proof of Theorem A.16, "Indeed, if \\(A\\) is a closed set in \\(\\varLambda\\) … "; II, p. 483, and III, p. 515, use the least element in the proof of A.16 without this sentence

*Version*  
1979

**Reading or claim**

~~~~text
"Indeed, if \(A\) is a closed set in \(\varLambda\), let \(n_k\) be the least number among the \(k\)th coordinates of elements of \(A\). Then \((n_1,n_2,\ldots,n_k,\ldots)\) belongs to \(A\) by the closedness of \(A\)."
~~~~

**Correction or proposal**

~~~~text
"Indeed, if \(A\) is a non-empty closed set in \(\varLambda\), let \(n_1\) be the least number among the first coordinates of elements of \(A\) and, by induction, \(n_k\) the least number among the \(k\)th coordinates of those elements of \(A\) whose first \(k-1\) coordinates are \(n_1,\ldots,n_{k-1}\). Then \((n_1,n_2,\ldots,n_k,\ldots)\) belongs to \(A\) by the closedness of \(A\)."
~~~~

**Evidence**

~~~~text
For \(A=\{(1,2,1,1,\ldots),(2,1,1,1,\ldots)\}\) the least number among the \(k\)th coordinates is \(1\) for every \(k\), and \((1,1,1,\ldots)\) is not in \(A\). With the successive choice every set \(A\cap\varLambda(n_1,\ldots,n_k)\) is non-empty, so that \((n_1,n_2,\ldots)\) is a limit of elements of \(A\) and belongs to \(A\). If \(\bar m\in A\) differs from it and \(k\) is the first index with \(m_k\ne n_k\), then \(n_k<m_k\) by the choice of \(n_k\); hence it is the least element of \(A\).
~~~~

**Scope**  
Theorem A.16 and the rest of its proof stand, and so do its applications in I (p. 282), II and III, and the proof of A.16 in II and III.

**Attribution**  
Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S22 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-S01

**Documented** · an exercise

Chapter I, Exercise 1(f) at the end of the chapter, p. 56, Exercise 1(f)

*Version*  
1979

**Reading or claim**

~~~~text
Show that the map \(x\in\mathrm{Fred}(\mathfrak H)\mapsto\dim\ker(x)\in\mathbf Z\) is continuous. Hence the index is a continuous function of \(\mathrm{Fred}(\mathfrak H)\). (Hint: Show that the polar decomposition in \(\mathrm{Fred}(\mathfrak H)\) is continuous and use (e).)
~~~~

**Correction or proposal**

~~~~text
Show that every \(a\in\mathrm{Fred}(\mathfrak H)\) has a neighborhood in which \(\dim\ker(x)\le\dim\ker(a)\) and \(\mathrm{index}(x)=\mathrm{index}(a)\). Hence the index is a continuous function on \(\mathrm{Fred}(\mathfrak H)\). (Hint: Write \(x\) as a \(2\times2\) matrix \((x_{ij})\) from \(\mathfrak H=\ker(a)^\perp\oplus\ker(a)\) to \(\mathfrak H=a\mathfrak H\oplus\ker(a^*)\); if \(\|x-a\|\) is small, then \(x_{11}\) is invertible.)
~~~~

**Evidence**

~~~~text
Let \(x_t\) be the diagonal operator with the entries \(t,1,1,\ldots\) with respect to a normalized orthogonal basis. Then \(\|x_t-x_0\|=|t|\), and \(\dim\ker(x_t)=0\) for \(t\neq0\), \(\dim\ker(x_0)=1\). The partial isometry of the polar decomposition of \(x_t\), \(t\in\mathbf R\), has the first entry \(1\), \(0\) or \(-1\) according to the sign of \(t\), so that it is not continuous at \(t=0\) either. Proof of the suggested statement: with \(x_{11}\) invertible one has \[\begin{pmatrix}x_{11}&x_{12}\\x_{21}&x_{22}\end{pmatrix}=\begin{pmatrix}1&0\\x_{21}x_{11}^{-1}&1\end{pmatrix}\begin{pmatrix}x_{11}&0\\0&d\end{pmatrix}\begin{pmatrix}1&x_{11}^{-1}x_{12}\\0&1\end{pmatrix},\qquad d=x_{22}-x_{21}x_{11}^{-1}x_{12},\] where \(d\) maps the finite dimensional space \(\ker(a)\) into the finite dimensional space \(\ker(a^*)\). Hence \(\dim\ker(x)=\dim\ker(d)\le\dim\ker(a)\), \(\dim\ker(x^*)=\dim\ker(d^*)\), and \(\dim\ker(d^*)-\dim\ker(d)=\dim\ker(a^*)-\dim\ker(a)\).
~~~~

**Scope**

~~~~text
The conclusion that the index is continuous is true, and it is all that (g) to (k) need. The map \(x\mapsto\dim\ker(x)\) is upper semicontinuous.
~~~~

**Attribution**  
Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S01 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-S51

**Documented** · a formula

Chapter I, § 1, Proposition 1.7 and Proposition 2.3 (proofs), and the expansion at infinity before Proposition 2.4, p. 5, last display of the proof of Proposition 1.7; p. 7, proof of Proposition 2.3 and the paragraph after the definition of r(x); p. 8, lines 4-5 and 8

*Version*  
1979

**Reading or claim**

~~~~text
(i) p. 5: \(x^{-1}=x_0^{-1}+\sum_{n=0}^{\infty}[x_0^{-1}(x_0-x)]^nx_0^{-1}\). (ii) p. 7: for \(|\lambda|>\|x\|\) the series \(\sum_{n=0}^\infty[(1/\lambda)x]^n\) converges to \([(1/\lambda)x-1]^{-1}\), and \((x-\lambda1)^{-1}=\frac1\lambda\bigl(\frac1\lambda-x\bigr)^{-1}\). (iii) pp. 7–8: the sum of \(\sum_{n=0}^\infty(1/\lambda^{n+1})x^n\) is the inverse \((x-\lambda)^{-1}\), and this series is the Laurent expansion of \(f(\lambda)=(x-\lambda)^{-1}\) at infinity; likewise \(\sum_{n=0}^\infty(1/\lambda^{n+1})\langle x^n,\varphi\rangle\) for \(f_\varphi\).
~~~~

**Correction or proposal**

~~~~text
(i) \(x^{-1}=x_0^{-1}+\sum_{n=1}^{\infty}[x_0^{-1}(x_0-x)]^nx_0^{-1}\). The author's correction list of December 2004 already starts the sum at \(n=1\); in the list the bracket reads \([x_0(x_0-x)]^n\), and the factor \(x_0^{-1}\) of the book is to be kept there. (ii) The series \(\sum_{n=0}^\infty[(1/\lambda)x]^n\) converges to \([1-(1/\lambda)x]^{-1}\), and \((x-\lambda1)^{-1}=-\frac1\lambda\bigl(1-\frac x\lambda\bigr)^{-1}\). The list has the second formula as \((x-\lambda1)^{-1}=\frac1\lambda\bigl(1-\frac x\lambda\bigr)^{-1}\); the minus sign is still to be added. (iii) (not in the list) The sum of the series \(\sum_{n=0}^\infty(1/\lambda^{n+1})x^n\) is \(-(x-\lambda)^{-1}=(\lambda-x)^{-1}\); the Laurent expansions of \(f\) and \(f_\varphi\) at infinity are \(-\sum_{n=0}^\infty x^n/\lambda^{n+1}\) and \(-\sum_{n=0}^\infty\langle x^n,\varphi\rangle/\lambda^{n+1}\).
~~~~

**Evidence**

~~~~text
(i) The term \(n=0\) of the series is already \(x_0^{-1}\); for \(x=x_0=1\) in \(A=\mathbf C\) the printed right side is \(2\). The factor in the bracket is \(1-x_0^{-1}x=x_0^{-1}(x_0-x)\); for \(x_0=2\), \(x=\frac74\) the formula with \(x_0^{-1}\) gives \(\frac12+\frac12\cdot\frac{1/8}{7/8}=\frac47=x^{-1}\), and the one with \(x_0\) in its place gives \(\frac12+\frac12\cdot\frac{1/2}{1/2}=1\). (ii) Proposition 1.6, applied to \(1-(1/\lambda)x\), gives \([1-(1/\lambda)x]^{-1}=\sum_{n\ge0}[(1/\lambda)x]^n\), and \(x-\lambda1=-\lambda\bigl(1-\frac x\lambda\bigr)\). For \(x=0\), \(\lambda=2\) the left side of the second formula is \(-\frac12\); the right side is \(1\) as printed in the book and \(\frac12\) in the list. (iii) \((\lambda-x)\sum_{n\ge0}x^n/\lambda^{n+1}=1\); for \(x=0\), \(\lambda=1\) the series has the sum \(1\), and \((x-\lambda)^{-1}=-1\).
~~~~

**Scope**

~~~~text
Propositions 1.7, 2.3, 2.4 and Theorem 2.5 are unaffected: only invertibility, convergence and absolute values are used. The local expansion of \(f\) at \(\lambda_0\) on p. 8 has the correct sign, and from p. 9 on the book uses \((\lambda-x)^{-1}\), for which the series without the minus sign is the right one.
~~~~

**Attribution**  
Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S51 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-S09

**Documented** · a statement that has to be changed

Chapter I, § 2, Construction of f(x) before Proposition 2.7, p. 9, second paragraph and proof of Proposition 2.7; p. 11, choice of curves in the proof of Proposition 2.8; p. 19, sentence after the display that follows Proposition 4.6

*Version*  
1979

**Reading or claim**

~~~~text
\(f\) is holomorphic in an open neighborhood \(U_f\) of \(\mathrm{Sp}_A(x)\), and \(C\) is a smooth simple closed curve in \(U_f\) enclosing \(\mathrm{Sp}_A(x)\); the element \(f(x)=\frac1{2\pi i}\int_Cf(\lambda)(\lambda-x)^{-1}\,d\lambda\) does not depend on the choice of \(C\).
~~~~

**Correction or proposal**

~~~~text
Let \(C\) be a finite system of smooth closed curves in \(U_f\setminus\mathrm{Sp}_A(x)\) whose winding number is \(1\) about every point of \(\mathrm{Sp}_A(x)\) and \(0\) about every point outside \(U_f\) (the positively oriented boundary of a suitable bounded open set between \(\mathrm{Sp}_A(x)\) and \(U_f\)). In the proof of Proposition 2.7 one first chooses \(C_2\) as such a boundary of a bounded open set \(V\) with \(\mathrm{Sp}_A(x)\subset V\subset\overline V\subset U\), and then \(C_1\) in \(U\setminus\overline V\) with winding number \(1\) about every point of \(\overline V\) and \(0\) about every point outside \(U\).
~~~~

**Evidence**

~~~~text
If \(U_f\) has a hole or is not connected, one simple closed curve is not enough. Let \(A=C(\mathbf T)\), \(x(z)=z\), \(U_f=\{\frac12<|\lambda|<2\}\) and \(f(\lambda)=1/\lambda\). Then \(\mathrm{Sp}_A(x)=\mathbf T\), the circle \(C=\{|\lambda|=R\}\), \(1<R<2\), encloses it and lies in \(U_f\), and \[\frac1{2\pi i}\int_C\frac1\lambda(\lambda-x)^{-1}\,d\lambda=\sum_{n=0}^\infty x^n\,\frac1{2\pi i}\int_C\lambda^{-n-2}\,d\lambda=0,\] whereas a homomorphism as in Proposition 2.7 has to send \(1/\lambda\) to \(x^{-1}\). With the inner circle \(|\lambda|=r\), \(\frac12<r<1\), in the negative orientation added to \(C\), the integral is \(\sum_{n\ge0}x^{-n-1}\frac1{2\pi i}\int_{|\lambda|=r}\lambda^{n-1}\,d\lambda=x^{-1}\). If \(\mathrm{Sp}_A(x)=\{0,3\}\) and \(U_f\) is the union of two disjoint disks about \(0\) and \(3\), no single closed curve in \(U_f\) encloses the spectrum.
~~~~

**Scope**  
Propositions 2.7 and 2.8 are true, and with systems of curves as above the computations on pp. 10 and 11 go through as printed, since they use only Cauchy's theorem and Cauchy's formula. The same choice of curve is described on p. 19 before Definition 4.7.

**Attribution**  
Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S09 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-S56

**Documented** · an exercise

Chapter I, § 3, Exercise 1(c) and (e), p. 16, Exercise 1, (c) and (e)

*Version*  
1979

**Reading or claim**

~~~~text
(c) For any \(\omega\in\Omega(A)\), show that \(\omega(f_1)=e^{2\pi it}\) for some \(t=t_\omega\in\Omega(A)\). (e) Show that \(\Omega(A)\) is identified with \([0,1]\) by the mapping \(\omega\to t_\omega\).
~~~~

**Correction or proposal**

~~~~text
(c) … for some \(t=t_\omega\in[0,1)\). (e) Show that \(\Omega(A)\) is identified, by the mapping \(\omega\to t_\omega\), with the space obtained from \([0,1]\) by identifying the end points \(0\) and \(1\), that is, with \(\mathbf R/\mathbf Z\).
~~~~

**Evidence**

~~~~text
Every \(f\in A\) satisfies \(f(0)=f(1)\), so that \(\omega_0=\omega_1\) in (b), and \(e^{2\pi it}\) determines \(t\in[0,1]\) only up to the exchange of \(0\) and \(1\). By (c) and (d) the map \(t\mapsto\omega_t\) of \([0,1]\) onto \(\Omega(A)\) is continuous, and \(\omega_s(f_1)=\omega_t(f_1)\) only if \(s-t\in\mathbf Z\); hence it induces a homeomorphism of the circle \(\mathbf R/\mathbf Z\) onto \(\Omega(A)\). In particular \(\Omega(A)\) is not homeomorphic to \([0,1]\).
~~~~

**Scope**

~~~~text
Parts (a), (b), (d), (f) and the theorem on \(1/f\) are unaffected.
~~~~

**Attribution**  
Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S56 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-S57

**Documented** · a step in a proof

Chapter I, § 4, Proposition 4.5 (proof), p. 18, display in the proof of Proposition 4.5 and the sentence after it

*Version*  
1979

**Reading or claim**

~~~~text
For \(\rho\in\Omega(A)\), \(A=C_\infty(\Omega)\), with the representing measure \(\mu\), \(\mu(\Omega)=1\): \(\int_\Omega|x(\omega)-\rho(x)|^2\,d\mu(\omega)=\rho((x-\rho(x))^*(x-\rho(x)))=0\). Hence every \(x\in C_\infty(\Omega)\) is \(\mu\)-almost everywhere constant, which means that \(\mu\) is concentrated at a single point.
~~~~

**Correction or proposal**

~~~~text
\(\int_\Omega|x(\omega)-\rho(x)|^2\,d\mu(\omega)=\rho(x^*x)-\overline{\rho(x)}\rho(x)-\rho(x)\rho(x^*)+|\rho(x)|^2\mu(\Omega)=0\). Hence the continuous function \(x-\rho(x)\) vanishes on the support of \(\mu\) for every \(x\in C_\infty(\Omega)\); since \(C_\infty(\Omega)\) separates the points of \(\Omega\), the support of \(\mu\) consists of a single point.
~~~~

**Evidence**

~~~~text
If \(\Omega\) is not compact and \(\rho(x)\neq0\), then \(x-\rho(x)\) does not vanish at infinity, and \(\rho\) is not defined at \((x-\rho(x))^*(x-\rho(x))\): for \(\Omega=\mathbf R\), \(x\) of compact support with \(x(0)=1\) and \(\rho=\hat0\), the function \(|x-\rho(x)|^2\) is \(1\) outside a compact set. One may read \(\rho\) as extended to the algebra \(A_{\mathrm I}\) by \(\rho(1)=1\), which is consistent with \(\mu(\Omega)=1\), or expand as suggested; each term is then defined, and the sum is \(0\) because \(\rho\) is multiplicative and \(\rho(x^*)=\overline{\rho(x)}\). The set of measure zero in "almost everywhere constant" depends on \(x\); the argument with the support removes this dependence without a countability assumption on \(\Omega\): a continuous function that is not zero at a point of the support is not zero on an open set of positive measure.
~~~~

**Scope**

~~~~text
The statement of Proposition 4.5 and the rest of the proof are unaffected; for compact \(\Omega\) the display is correct as printed.
~~~~

**Attribution**  
Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S57 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-S48

**Documented** · an exercise

Chapter II, § 1, Exercise 4(a), (c), (e), p. 66, Exercise 4, (a), (c) and (e)

*Version*  
1979

**Reading or claim**

~~~~text
(a) \(e_j\) is the spectral projection of \(h\) corresponding to \([\lambda_{j-1},\lambda_j)\), \(j=1,\ldots,n\), with \(\lambda_n=\|h\|\). (c) Set \(a_1=-(1-p)hp-ph(1-p)\) and \(k_1=h-a_1\) with \(n\) so large that \(\|a_1\|_2\le\sqrt n\,\delta_n<\varepsilon/2\). Show that \(k_1\) commutes with \(p\). (e) Apply the above procedure to \((1-q_1)\xi_1\) and \(k_1(1-q_1)\) … to obtain \(a_2\), \(k_2\) and \(q_2\) such that … \(k_2=h-a_2\) commutes with \(q_2\).
~~~~

**Correction or proposal**

~~~~text
(a) … corresponding to the interval \([\lambda_{j-1},\lambda_j)\) for \(j<n\) and \([\lambda_{n-1},\lambda_n]\) for \(j=n\). (c) Set \(a_1=(1-p)hp+ph(1-p)\) and \(k_1=h-a_1\) with \(n\) so large that \(\|a_1\|_2\le\sqrt{2n}\,\delta_n<\varepsilon/2\). (e) Apply the above procedure (a)–(d) to \((1-q_1)\xi_2\) and \(k_1(1-q_1)\) on the Hilbert space \((1-q_1)\mathfrak H\) with \(\varepsilon\) replaced by \(\varepsilon/2\) to obtain \(a_2\), \(k_2\) and \(q_2\) such that \(\|a_2\|_2\le\varepsilon/4\), \(k_2=k_1-a_2=h-a_1-a_2\) commutes with \(q_1\) and \(q_2\), and the rank of \(q_2\) is finite, where \(a_2\) and \(q_2\) are taken to be \(0\) on \(q_1\mathfrak H\).
~~~~

**Evidence**

~~~~text
(a) The projection of \(h\) belonging to the point \(\|h\|\) is not contained in \(\sum_je_j\). For \(h=1\) all \(e_j\) are \(0\), hence \(p=0\), and \(p\xi_1=\xi_1\) in (d) does not hold for \(\xi_1\neq0\). With the last interval closed, \(\sum_je_j=1\), and the estimate in (a) is the same. (c) \(p\) and \(h-(1-p)hp-ph(1-p)=php+(1-p)h(1-p)\) commute. With the printed signs \((1-p)k_1p=2(1-p)hp\), which is \(0\) only if \(h\) itself commutes with \(p\). The two summands of \(a_1\) are orthogonal in \(\mathscr{LS}(\mathfrak H)\) and have the same norm, so that (b) gives \(\|a_1\|_2=\sqrt2\,\|(1-p)hp\|_2\le\sqrt{2n}\,\delta_n\). (The bound \(\sqrt n\,\delta_n\) can be kept if the midpoint \(\mu_j\) of the interval is used in (a): \((1-p)hp_j=(1-p)(h-\mu_j)p_j\) has norm at most \(\delta_n/2\).) (e) By (d), \((1-q_1)\xi_1=0\); the vector to be treated next is \((1-q_1)\xi_2\), and \(q_2(1-q_1)\xi_2=(1-q_1)\xi_2\) gives (f)(ii) for \(n=2\). The operator \(k_2\) has to be \(h-a_1-a_2\), as in (f)(iv): the blocks \(q_1h(1-q_1)\) and \((1-q_1)hq_1\) are removed by \(a_1\) only.
~~~~

**Scope**

~~~~text
With these changes (f) and (g) follow as printed: \(\|a\|_2<\varepsilon/2+\sum_{n\ge2}\varepsilon/2^n=\varepsilon\), and \(k=\sum_nq_nhq_n\) is a direct sum of self-adjoint operators on finite dimensional spaces.
~~~~

**Attribution**  
Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S48 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-S81

**Documented** · a step in a proof

Chapter II, § 1, Proposition 1.4 (proof), p. 60, last display and last three lines, to p. 61, lines 1-3; p. 61, "Putting" before the end of the proof

*Version*  
1979

**Reading or claim**

~~~~text
For each \(n\) one chooses an orthogonal basis \(\{\xi_{n,k}:1\le k\le m_n\}\) of \(e_n\mathfrak H\) consisting of eigenvectors of \(x_n\); then the systems \(\{\xi_{n,k}\}\) and \(\{\alpha_{n,k}\}\), for all \(k\) and all \(n\), are rearranged as a normalized orthogonal system \(\{\xi_n\}\) and a sequence \(\{\alpha_n\}\) with \(x=\sum\alpha_nt_{\xi_n,\xi_n}\). For general \(x=uh\), \(h=\sum\alpha_nt_{\xi_n,\xi_n}\), \(\alpha_n\ge0\), one puts \(\eta_n=u\xi_n\), \(n=1,2,\ldots\).
~~~~

**Correction or proposal**

~~~~text
With \(e_0=0\) choose for each \(n\) a normalized orthogonal basis of \((e_n-e_{n-1})\mathfrak H\) consisting of eigenvectors of \(x\); the union of these systems over all \(n\) is a normalized orthogonal system, and with the corresponding eigenvalues it gives \(x\). In the general case keep only the terms with \(\alpha_n>0\) and put \(\eta_n=u\xi_n\) for these. If only finitely many terms remain, extend \(\{\xi_n\}\) and \(\{\eta_n\}\) to infinite normalized orthogonal systems in \(\mathfrak H\) and take the coefficients of the new terms to be \(0\).
~~~~

**Evidence**

~~~~text
The subspaces \(e_n\mathfrak H\) increase, so that an eigenvector with eigenvalue \(\lambda\) belongs to \(e_n\mathfrak H\) for every \(n\ge1/|\lambda|\), and the systems for different \(n\) are not orthogonal to each other. For a projection \(x=t_{\zeta,\zeta}\), \(\|\zeta\|=1\), all \(e_n\) are equal to \(x\), and the collection of all \(\xi_{n,1}\) consists of infinitely many multiples of \(\zeta\) with the coefficient \(1\). With the differences \(e_n-e_{n-1}\) every eigenvector is taken once, and \(\|x-xe_n\|\le1/n\) gives the convergence. In the second part \(u\xi_n=0\) whenever \(\alpha_n=0\), since \(u\) vanishes on the null space of \(h\); such an \(\eta_n\) is not normalized. If \(x\) has finite rank, the orthogonal complements of \(\{\xi_n:\alpha_n>0\}\) and of \(\{\eta_n:\alpha_n>0\}\) are infinite dimensional, and both systems can be extended.
~~~~

**Scope**

~~~~text
The proposition is true as stated for infinite dimensional \(\mathfrak H\), and its use in Theorem 1.6 is unaffected.
~~~~

**Attribution**  
Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S81 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-S50

**Documented** · an exercise

Chapter II, § 3, Exercise 3, p. 79, Exercise 3

*Version*  
1979

**Reading or claim**

~~~~text
Let \(\{\Gamma_i,\mu_i\}_{i\in I}\) be a family of probability measure spaces and suppose \(I\) is uncountable. Set \(\mathfrak H=L^2(\Gamma,\mu)\) for the product measure space. Show that the constant function \(1\) is a separating and cyclic vector for \(\mathscr M\), yet \(\mathfrak H\) is not separable.
~~~~

**Correction or proposal**

~~~~text
… and suppose that \(I\) is uncountable and that every \(\Gamma_i\) has a measurable subset \(E_i\) with \(0<\mu_i(E_i)<1\).
~~~~

**Evidence**

~~~~text
If every \(\Gamma_i\) consists of one point, \(\mathfrak H\) is one dimensional. With the added hypothesis put \(c_i=\mu_i(E_i)\) and \(f_i(\gamma)=(\chi_{E_i}(\gamma_i)-c_i)/\sqrt{c_i(1-c_i)}\) for \(\gamma=(\gamma_i)\in\Gamma\). Then \(\int f_i\,d\mu=0\), \(\|f_i\|_2=1\), and \((f_i|f_j)=\int f_i\,d\mu\int f_j\,d\mu=0\) for \(i\neq j\), so that \(\{f_i\}_{i\in I}\) is an uncountable normalized orthogonal system in \(\mathfrak H\).
~~~~

**Scope**

~~~~text
The assertion on the vector \(1\) is true without the additional hypothesis. It is enough that uncountably many of the \(\Gamma_i\) satisfy it.
~~~~

**Attribution**  
Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S50 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-S24

**Documented** · a formula

Chapter III, § 1, Construction of the integral and Theorem 1.27, p. 116, last display, and p. 117, third line of the proof of Theorem 1.27

*Version*  
1979

**Reading or claim**

~~~~text
P. 116: \(|f(\gamma)-f_n(\gamma)|\le \dfrac1{2^n}\) for \(\gamma\in\Gamma-N\). P. 117: for any \(f\in L^\infty(\Gamma,\mu)\) we have \(\|f-f_n\|\le 1/2^n\).
~~~~

**Correction or proposal**

~~~~text
P. 116: \(|f(\gamma)-f_n(\gamma)|\le \dfrac1{2^n}\|f\|\) for \(\gamma\in\Gamma-N\). P. 117: since for any real \(f\in L^\infty(\Gamma,\mu)\) we have \(\|f-f_n\|\le\|f\|/2^n\).
~~~~

**Evidence**

~~~~text
The set \(E_k^n\) consists of the points where \(\frac{k}{2^n}\|f\|\le f(\gamma)<\frac{k+1}{2^n}\|f\|\), and \(f_n=\frac{k}{2^n}\|f\|\) there, so the difference is bounded by the length \(2^{-n}\|f\|\) of the interval. For the function \(f=(4,1)\) on two points and \(n=1\) the intervals have length 2, \(f_1=(4,0)\), and \(|f-f_1|=1\) at the second point, while \(2^{-n}=\tfrac12\). The functions \(f_n\) are defined for real \(f\); for a complex \(f\) one uses the real and the imaginary part, as in the definition of \(\nu(f)\) on p. 117.
~~~~

**Scope**

~~~~text
For a fixed \(f\) the bound \(2^{-n}\|f\|\) gives the uniform convergence \(f_n\to f\) as before, so the definition of \(\nu(f)\) and Theorem 1.27 stand.
~~~~

**Attribution**  
Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S24 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-S02

**Documented** · an exercise

Chapter III, § 1, Exercise 6(a), (b), p. 120, Exercise 6, parts (a) and (b)

*Version*  
1979

**Reading or claim**

~~~~text
For a stonean space \(\Omega\), \(\mathscr A=C(\Omega)\) and \(A=l^\infty(\Omega)\), part (a) defines \(\varepsilon(f)\) for a real valued \(f\in A\) as \(\mathrm{l.u.b.}\{g\in\mathscr A_h:g\le f\}\), and part (b) asks to show that \(\varepsilon\) is a linear map of \(A_h\) onto \(\mathscr A_h\) such that \(\mathscr F\varepsilon=\varepsilon\) and \(\|\varepsilon\|=1\).
~~~~

**Correction or proposal**

~~~~text
(a) For a real valued \(f\in A\) set \(f_*=\mathrm{l.u.b.}\{g\in\mathscr A_h:g\le f\}\) and \(f^*=\mathrm{g.l.b.}\{g\in\mathscr A_h:g\ge f\}\) in \(\mathscr A_h\). Show that \(f_*\le f^*\), \(f_*=-(-f)^*\), \((f_1+f_2)^*\le f_1^*+f_2^*\), and \((\lambda f)^*=\lambda f^*\) for \(\lambda\ge0\). (b) Show that there exists a linear map \(\varepsilon\) of \(A_h\) onto \(\mathscr A_h\) such that \(f_*\le\varepsilon(f)\le f^*\) for every \(f\in A_h\), and that \(\varepsilon\circ\varepsilon=\varepsilon\) and \(\|\varepsilon\|=1\). (Hint: Follow the proof of the Hahn–Banach theorem for the identity map of \(\mathscr A_h\), with the conditionally complete lattice \(\mathscr A_h\) in place of \(\mathbf R\).)
~~~~

**Evidence**

~~~~text
The map \(f\mapsto f_*\) need not be additive. By Proposition 1.26 there is a stonean space \(\Omega\) with a dense subset \(B\) of the first category, for instance the spectrum of \(B([0,1])\). Since \(\Omega\) is a Baire space, \(\Omega\setminus B\) is dense too. If \(g\in\mathscr A_h\) and \(g\le\chi_B\), then \(g\le0\) on the dense set \(\Omega\setminus B\), hence everywhere; as \(0\le\chi_B\), we get \((\chi_B)_*=0\). In the same way \((\chi_{\Omega\setminus B})_*=0\), whereas \((\chi_B+\chi_{\Omega\setminus B})_*=1_*=1\). The suggested map exists: let \(\varepsilon\) be linear on a subspace \(V\supset\mathscr A_h\) with \(\varepsilon(v)\le v^*\) for \(v\in V\), and let \(f\in A_h\setminus V\). For \(u,v\in V\) we have \(\varepsilon(u)+\varepsilon(v)\le(u+v)^*\le(u-f)^*+(v+f)^*\), so \(c=\mathrm{l.u.b.}\{\varepsilon(u)-(u-f)^*:u\in V\}\) exists in \(\mathscr A_h\) and \(\varepsilon(v+\lambda f)=\varepsilon(v)+\lambda c\) again satisfies the inequality; then apply Zorn’s lemma. From \(\varepsilon(f)\le f^*\) for \(f\) and \(-f\) one gets \(f_*\le\varepsilon(f)\le f^*\), so \(\varepsilon\) is positive, is the identity on \(\mathscr A_h\), and has norm one. Such an \(\varepsilon\) is not unique in general.
~~~~

**Scope**

~~~~text
Parts (c) to (f) stand with this \(\varepsilon\). For (d)(ii) take \(e=\chi_E\) with \(E\) open and closed and \(0\le g\le1\): then \(0\le\varepsilon(eg)\le e\) and \(0\le\varepsilon((1-e)g)\le1-e\), so \(\varepsilon(eg)=e\varepsilon(g)\), and the linear combinations of such \(e\) are dense in \(\mathscr A\). The conclusion in (f), the extension property of \(C(\Omega)\), is unchanged. We found no later reference to this exercise.
~~~~

**Attribution**  
Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S02 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-S67

**Documented** · a formula

Chapter III, § 4, Theorem 4.2, p. 142, proof of Theorem 4.2(ii), line before the last two display lines

*Version*  
1979

**Reading or claim**

~~~~text
Hence \(s(\varphi_1)=s(\varphi_2)=s(\varphi_2)=s(\varphi_-)\), which implies that …
~~~~

**Correction or proposal**

~~~~text
Hence \(s(\varphi_1)=s(\varphi_+)\) and \(s(\varphi_2)=s(\varphi_-)\), which implies that …
~~~~

**Evidence**

~~~~text
The line before gives \(s(\varphi_1)-s(\varphi_2)=s(\varphi_+)-s(\varphi_-)\), where the two projections on each side are orthogonal. Taking positive and negative parts (or squaring, which gives \(s(\varphi_1)+s(\varphi_2)=s(\varphi_+)+s(\varphi_-)\)) yields the two equalities, and these are used in the two display lines that follow.
~~~~

**Scope**

~~~~text
The two display lines \(\varphi_1=\varphi_+\), \(\varphi_2=\varphi_-\) and the theorem stand as printed.
~~~~

**Attribution**  
Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S67 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-S86

**Documented** · a step in a proof

Chapter IV, § 7, Lemma 7.15, p. 262, Lemma 7.15, statement and proof

*Version*  
1979

**Reading or claim**

~~~~text
The function \(\varphi(\cdot)\) is assumed to satisfy “condition (i) in the previous proposition”. In the proof \(x(\cdot)\) is continuous on a compact set \(K_0\), \(E_0\) is a separable closed subspace of \(E\) containing \(x(K_0)\), \(I\) is the imbedding of \(E_0\) into \(E\), and then: “By Proposition 7.2, the \(E_0^*\)-valued function \(\gamma\in\Gamma\mapsto{}^tI\varphi(\gamma)\in E_0^*\) is \(\mu\)-measurable”.
~~~~

**Correction or proposal**

~~~~text
In the statement: “condition (i) in Lemma 7.13”. In the proof, after the choice of \(K_0\): “By Proposition 7.3 there exists a sequence \(x_n=\sum_{i=1}^{m_n}f_i^n\otimes a_i^n\) in \(C(K_0)\otimes E\) which converges to \(x\) uniformly on \(K_0\). Since each \(\varphi(\gamma)\) is a bounded linear functional, we have \[\langle x(\gamma),\varphi(\gamma)\rangle=\lim_{n\to\infty}\sum_{i=1}^{m_n}f_i^n(\gamma)\langle a_i^n,\varphi(\gamma)\rangle,\qquad\gamma\in K_0 .\] By assumption the right side is the limit of a sequence of \(\mu\)-measurable functions, so that there exists a compact subset \(K_1\) of \(K_0\) such that \(\mu(K_0-K_1)<\varepsilon\) and \(\gamma\in K_1\mapsto\langle x(\gamma),\varphi(\gamma)\rangle\) is continuous.”
~~~~

**Evidence**

~~~~text
Proposition 7.2 asks for the measurability of \(\gamma\mapsto\langle{}^tI\varphi(\gamma),x^{\ast\ast}\rangle\) for every \(x^{\ast\ast}\in E_0^{\ast\ast}\) and for an essentially separable range in \(E_0^*\); the hypothesis gives the first only for \(x^{\ast\ast}\in E_0\), and \(E_0^*\) need not be separable. Example: let \(\Gamma=[0,1]\) with the Lebesgue measure, \(E=l^1\), and \(\varphi(t)=(1-2d_n(t))_{n\ge1}\in l^\infty\), where \(d_n(t)\) is the \(n\)-th binary digit of \(t\). For \(a\in l^1\) the function \(\langle a,\varphi(t)\rangle=\sum_na_n(1-2d_n(t))\) is a uniformly convergent series of step functions, so the hypothesis holds. But \(\|\varphi(t)-\varphi(s)\|=2\) for \(t\neq s\), so \(\varphi(\cdot)\) is not norm continuous on any infinite compact set, in particular on none of positive measure. A smaller choice of \(E_0\) does not help in general: for the continuous function \(x(t)=(2^{-n}t^n)_{n\ge1}\in l^1\) and a compact set \(K_0\) of positive measure the closed linear span of \(x(K_0)\) is \(l^1\), because \((a_n)\in l^\infty\) with \(\sum_na_n(t/2)^n=0\) for all \(t\in K_0\) is zero by the identity theorem for power series.
~~~~

**Scope**  
The lemma is true as stated, and so are Proposition 7.16 and Theorem 7.17, which use only its statement. The suggested argument is the one of the proof of Lemma 7.5.

**Attribution**  
Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S86 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-S95

**Documented** · a step in a proof

Chapter IV, § 7, Proposition 7.3, p. 254, last lines, and p. 255, line 1 and first display

*Version*  
1979

**Reading or claim**

~~~~text
The functions \(h_i\in C(\Gamma)\) are chosen with \(0\le h_i\le 1\), \(h_i(\gamma)=1\) if \(\gamma\in U_i\) and \(h_i(\gamma)=0\) if \(\gamma\notin V_i\); then \(g_i=h_i/\sum_{j=1}^n h_j\), and p. 255 begins with \(\sum_{i=1}^n g_i(\gamma)=1\) and \(\operatorname{supp} g_i\subset V_i\).
~~~~

**Correction or proposal**

~~~~text
In both places on p. 255 one may write “\(g_i(\gamma)=0\) if \(\gamma\notin V_i\)” instead of “\(\operatorname{supp} g_i\subset V_i\)”. (Or the \(h_i\) may be chosen with \(h_i(\gamma)=0\) if \(\|f(\gamma)-f(\gamma_i)\|\ge \tfrac34\varepsilon\), and then the closed supports lie in \(V_i\).)
~~~~

**Evidence**

~~~~text
The choice of \(h_i\) gives only that \(\{\gamma:g_i(\gamma)\ne0\}\subset V_i\); the closure of this set may meet the boundary of \(V_i\). Example: \(\Gamma=[-1,1]\), \(E=\mathbf C\), \(f(t)=t\), \(\varepsilon=1\), with the points \(-1,-\tfrac12,0,\tfrac12,1\) and \(h_a(t)=\max(0,\min(1,2(1-|t-a|)))\). For \(a=0\) one has \(U=[-\tfrac12,\tfrac12]\), \(V=(-1,1)\), and all the printed conditions hold, while \(\operatorname{supp}g_0=[-1,1]\). The estimate on p. 255 uses only that \(\|f(\gamma)-x_i\|<\varepsilon\) whenever \(g_i(\gamma)\neq0\), and this is what the choice of \(h_i\) gives.
~~~~

**Scope**  
The estimate and the proposition stand as printed; the later uses (pp. 256, 257 and 258) are of the statement only.

**Attribution**  
Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S95 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-S53

**Documented** · a step in a proof

Chapter IV, § 7, Proposition 7.4, p. 256, proof of Proposition 7.4, from line 3 of the proof to the end of the second display

*Version*  
1979

**Reading or claim**

~~~~text
The sequence \(\{f_n\}\) in \(\mathscr K(\Gamma)\otimes E\) is chosen with \(\sum_{n=0}^\infty\|f_{n+1}-f_n\|^p<+\infty\) and \(f_0=0\). From \(\sum_{n=0}^\infty\|f_{n+1}(\gamma)-f_n(\gamma)\|^p<+\infty\) for \(\gamma\notin S\) the convergence of \(\{f_n(\gamma)\}\) is deduced, and then \(\|f(\gamma)-f_n\|_p^p=\int\|f(\gamma)-f_n(\gamma)\|^p\,d\mu(\gamma)\le\int\sum_{k=n}^\infty\|f_{k+1}(\gamma)-f_k(\gamma)\|^p\,d\mu(\gamma)\).
~~~~

**Correction or proposal**

~~~~text
Replacing \(\{f_n\}\) by a subsequence if necessary, we assume that \(\sum_{n=0}^\infty\|f_{n+1}-f_n\|_p<+\infty\) with \(f_0=0\). Put \(s(\gamma)=\sum_{n=0}^\infty\|f_{n+1}(\gamma)-f_n(\gamma)\|\). By Minkowski's inequality for the partial sums and the monotone convergence theorem, \(\|s\|_p\le\sum_{n=0}^\infty\|f_{n+1}-f_n\|_p<+\infty\), so that \(s(\gamma)<+\infty\) except on a locally \(\mu\)-null set \(S\), and \(\{f_n(\gamma)\}\) converges for every \(\gamma\notin S\). For these \(\gamma\) we have \(\|f(\gamma)-f_n(\gamma)\|\le\sum_{k=n}^\infty\|f_{k+1}(\gamma)-f_k(\gamma)\|\), and in the same way \[\|f-f_n\|_p\le\sum_{k=n}^\infty\|f_{k+1}-f_k\|_p\to0\quad\text{as }n\to\infty .\]
~~~~

**Evidence**

~~~~text
For \(p=1\) the printed argument is complete. For \(p>1\) the \(p\)-summability of the increments does not give convergence of \(\{f_n(\gamma)\}\), even when \(\{f_n\}\) converges in the \(p\)-norm. Example: let \(\Gamma=\{0,1\}^{\mathbf N}\) with the product measure of the fair coin and \(E=\mathbf C\). At stage \(m=1,2,\dots\) take the \(2^m\) cylinder sets \(C\) of length \(m\) one after the other, and for each of them let the sequence run through \(\frac{j}{2^m}\mathbf 1_C\) with \(j=0,1,\dots,2^m\) and then back to \(j=0\). These functions are continuous, and \(\|f_n\|_p\le2^{-m/p}\) at stage \(m\), so \(f_n\to0\) in the \(p\)-norm. Each step has \(\|f_{n+1}-f_n\|_p^p=2^{-mp}2^{-m}\) and stage \(m\) has \(2^m\cdot2\cdot2^m\) steps, so stage \(m\) contributes \(2\cdot2^{-m(p-1)}\), and \(\sum_n\|f_{n+1}-f_n\|_p^p<+\infty\). Nevertheless \(\{f_n(\gamma)\}\) takes the values \(0\) and \(1\) at every stage, for every \(\gamma\in\Gamma\). For the second display take a one-point space of mass \(1\) with \(f_0=0\), \(f_1=1\) and \(f_n=2\) for \(n\ge2\): at \(n=0\) the left side is \(2^p\) and the right side is \(2\).
~~~~

**Scope**

~~~~text
The proposition is true as stated, and the rest of the proof (Egoroff's theorem, the converse) is not affected. The hint to Exercise 1 of Section 8 (p. 286) refers to this argument for the completeness of a direct integral, with exponent \(2\); with the norms summable instead of their squares it applies there as well.
~~~~

**Attribution**  
Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew; it takes the place of an earlier text of ours that was not right in every point. No human has checked it.

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S53 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-S82

**Documented** · a formula

Chapter IV, § 7, Proposition 7.4, p. 257, last two lines of the long display in the proof of Proposition 7.4

*Version*  
1979

**Reading or claim**

~~~~text
\(\bigl\|f-\sum_{i=1}^n g_i\otimes x_i\bigr\|_p^p\le\varepsilon^p\mu(K)^p+\mu(U-K)M\le\varepsilon^p\mu(K)^p+\varepsilon\).
~~~~

**Correction or proposal**

~~~~text
\(\bigl\|f-\sum_{i=1}^n g_i\otimes x_i\bigr\|_p^p\le\varepsilon^p\mu(K)+\mu(U-K)M\le\varepsilon^p\mu(K)+\varepsilon\).
~~~~

**Evidence**

~~~~text
The integrand of \(\int_K\|f(\gamma)-\sum_{i=1}^n f_i(\gamma)x_i\|^p\,d\mu(\gamma)\) is at most \(\varepsilon^p\), so this integral is at most \(\varepsilon^p\mu(K)\). When \(\mu(K)<1\) and \(p>1\) the printed bound can be too small: let \(\Gamma=K=U\) be one point of mass \(\tfrac14\), \(E=\mathbf C\), \(p=2\), \(f=\tfrac34\varepsilon\), \(n=1\), \(f_1=g_1=0\), \(x_1=1\). Then the left side is \(\tfrac{9}{64}\varepsilon^2\) and \(\varepsilon^p\mu(K)^p+\mu(U-K)M=\tfrac{4}{64}\varepsilon^2\).
~~~~

**Scope**

~~~~text
The conclusion is unchanged: \(K\) is fixed, and \(\varepsilon^p\mu(K)+\varepsilon\to0\) with \(\varepsilon\).
~~~~

**Attribution**  
Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S82 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-S83

**Documented** · a step in a proof

Chapter IV, § 7, after Corollary 7.8, p. 258, display before (4)

*Version*  
1979

**Reading or claim**

~~~~text
For a bounded measurable \(\mathscr L(\mathfrak H)\)-valued function \(x(\cdot)\) and \(\xi\in L^2_{\mathfrak H}(\Gamma,\mu)\): \(\int_\Gamma\|x(\gamma)\xi(\gamma)\|^2\,d\mu(\gamma)\le\int_\Gamma\|x(\gamma)\|^2\|\xi(\gamma)\|^2\,d\mu(\gamma)\le\bigl(\sup_{\gamma\in\Gamma}\|x(\gamma)\|\bigr)^2\int_\Gamma\|\xi(\gamma)\|^2\,d\mu(\gamma)\).
~~~~

**Correction or proposal**

~~~~text
One may omit the middle integral: since \(\|x(\gamma)\xi(\gamma)\|\le\bigl(\sup_{\gamma\in\Gamma}\|x(\gamma)\|\bigr)\|\xi(\gamma)\|\) for every \(\gamma\in\Gamma\), \[\int_\Gamma\|x(\gamma)\xi(\gamma)\|^2\,d\mu(\gamma)\le\Bigl(\sup_{\gamma\in\Gamma}\|x(\gamma)\|\Bigr)^2\int_\Gamma\|\xi(\gamma)\|^2\,d\mu(\gamma).\]
~~~~

**Evidence**

~~~~text
At this place \(\mathfrak H\) need not be separable, and then \(\gamma\mapsto\|x(\gamma)\|\) need not be \(\mu\)-measurable. As in Remark 7.11, let \(\Gamma=[0,1]\) with the Lebesgue measure, \(\mathfrak H=l^2[0,1]\), and let \(e(t)\) be the projection to \(\mathbf C\varepsilon_t\); take a subset \(A\) of \([0,1]\) that is not Lebesgue measurable and put \(x(t)=\mathbf 1_A(t)e(t)=x(t)^*\). For each \(\xi\in\mathfrak H\) we have \(x(t)\xi=0\) except for countably many \(t\), so \(x(\cdot)\) is measurable in the sense of Definition 7.7. But \(\|x(t)\|=\mathbf 1_A(t)\), and for the constant function \(\xi(t)=\varepsilon_0\) the integrand of the middle integral is \(\mathbf 1_A\).
~~~~

**Scope**

~~~~text
The function \(x(\cdot)\xi(\cdot)\) is measurable by Lemma 7.5, so the operator (4), the last formula of (5) and Definition 7.9 stand. For separable \(\mathfrak H\) the middle integral is meaningful by the remark before (6) on p. 259.
~~~~

**Attribution**  
Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S83 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-S121

**Documented** · a step in a proof

Chapter IV, § 8, Lemma 8.22, p. 275, first two sentences of the proof of Lemma 8.22

*Version*  
1979

**Reading or claim**

~~~~text
“Since a standard Borel space is either countable or isomorphic to \([0,1]\), we may assume that \(\Gamma_1=\Gamma_2=[0,1]\). Replacing both \(\mu_1\) and \(\mu_2\) by equivalent probability measures, we assume \(\mu_1(\Gamma_1)=\mu_2(\Gamma_2)=1\).”
~~~~

**Correction or proposal**

~~~~text
“If one of the two measures is zero, then so is the other, and we take \(N_1=\Gamma_1\), \(N_2=\Gamma_2\). Otherwise, since a standard Borel space is isomorphic to a Borel subset of \([0,1]\), we may assume that \(\Gamma_1\) and \(\Gamma_2\) are Borel subsets of \([0,1]\), and, extending \(\mu_1\) and \(\mu_2\) by zero to \([0,1]\), that \(\Gamma_1=\Gamma_2=[0,1]\); from the resulting \(\Phi\) we return to the given spaces by restricting it to the set of those \(\gamma\in\Gamma_2-N_2\) with \(\Phi(\gamma)\in\Gamma_1\).” Then as printed.
~~~~

**Evidence**

~~~~text
A countable standard Borel space, for instance one point of mass \(1\), is not isomorphic to \([0,1]\), and the two spaces may be of different kinds (one point of mass \(1\), and \([0,1]\) with a unit point mass, have isomorphic algebras). With the embedding all cases are treated at once. The restriction at the end is harmless: the set removed from \(\Gamma_2-N_2\) is \(\Phi^{-1}([0,1]-\Gamma_1)\), which is \(\mu_2\)-null because \(\mu_1([0,1]-\Gamma_1)=0\) and \(\Phi(\mu_2)\) is equivalent to \(\mu_1\); in the same way \(\Phi([0,1]-\Gamma_2)\) is \(\mu_1\)-null, and the image of the restricted map is Borel, \(\Phi\) being an injective Borel map between standard Borel spaces.
~~~~

**Scope**  
Lemma 8.22 and its use in Theorem 8.23 and Proposition 8.27 hold as stated.

**Attribution**  
Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S121 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-S111

**Documented** · a step in a proof

Chapter IV, § 8, Theorem 8.2, p. 266, lines 3-7, continuity of L and M

*Version*  
1979

**Reading or claim**

~~~~text
In the induction for the weak\({}^*\) density of \(\{f_r^F\}\): “Since \(L\) is a convex function on \(X_n(F)^*\), it is continuous, and hence \(M\) is also continuous on \(X_n(F)^*\).”
~~~~

**Correction or proposal**

~~~~text
The function \(L\) is finite and convex on the unit ball of \(X_n(F)^*\); hence it is continuous in the interior of this ball, and so is \(M\). If \(g\in F_1\) and \(\|g\|<1\), then \(g|_{X_n(F)}\) lies in this interior for every \(n\), so that the induction applies to \(g\) in place of \(f_t^F\) and shows that \(g\) is approximated by the functionals \(f_r^F\). Since the functionals \(g\) with \(\|g\|<1\) are norm dense in \(F_1\), the family \(\{f_r^F\}\) is weakly\({}^*\) dense in \(F_1\).
~~~~

**Evidence**

~~~~text
By (1), \(L(f)>-\infty\) for all \(f\), but \(L(f)\le M(f)<+\infty\) is known only for \(\|f\|\le 1\), and a convex function on a closed ball need not be continuous at its boundary. Example: let \(K\subset\mathbf R^3\) be the convex hull of the circle \(\{(\cos\theta,\sin\theta,0)\}\) and the two segments \(\{(\pm1,0,z):|z|\le1\}\). This is a compact symmetric convex set with \(0\) in its interior, so \(\|x\|=\max_{k\in K}\langle x,k\rangle\) is a norm on \(E=\mathbf R^3\) with dual unit ball \(K\). Let \(X\) be the span of the first two basis vectors \(e_1,e_2\) and \(x=e_3\). A functional \(f=(a,b)\) on \(X\) has norm \(\le1\) if and only if \(a^2+b^2\le1\), and \([L(f),M(f)]=\{z:(a,b,z)\in K\}\). For \(f=(1,0)\) this interval is \([-1,1]\). For \(f=(\cos\theta,\sin\theta)\) with \(0<\theta<\pi/2\) the linear form \(a\cos\theta+b\sin\theta\) attains its maximum \(1\) on \(K\) only at \((\cos\theta,\sin\theta,0)\), so the interval is \(\{0\}\). Hence \(L\) jumps from \(0\) to \(-1\) and \(M\) from \(0\) to \(1\) as \(\theta\to0\). For \(\|g\|<1\) the step is as printed: if \(f_{r_1,\ldots,r_n}^F\) is close to \(g|_{X_n(F)}\), an interior point, then \(L\) and \(M\) take nearby values at the two functionals, and a rational \(r_{n+1}\) close to the parameter of \(g(x_{n+1}(F))\) gives the approximation on \(X_{n+1}(F)\).
~~~~

**Scope**  
Theorem 8.2 and everything deduced from it (Corollary 8.3, Theorem 8.4, Corollary 8.6, Theorem 8.13) hold as stated; only this sentence of the proof is concerned.

**Attribution**  
Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S111 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-S36

**Reported** · Source reading

Closure replacement breaks the selector proof's nestedness

*Version*  
1979

**Reading or claim**

~~~~text
Closure replacement breaks the selector proof's nestedness
~~~~

**Evidence**

~~~~text
Takesaki (1979), TheoremA.15, pp383–384. The open-tree proof is valid. Its parenthetical version replacing every chosen open set by its closure does not preserve the asserted nesting of the selected class pieces.

 On \([-1,1]\), use the equivalence classes \(\{x,-x\}\), the first parents \((0,1/4)\) and \((-3/8,-1/8)\), and the complete child families given in that row. For \(H=\{1/4,-1/4\}\), the first-level closure choice keeps only \(1/4\). Every child closure in the first branch misses \(H\), while the first closure in the second branch is \([-5/16,-3/16]\); the next level therefore keeps only \(-1/4\). The two selected pieces are disjoint, so the final intersection misses this class. All original interval families and arithmetic are retained in the accepted proof.

The theorem's closed-saturation alternative remains true: each metric open set is a countable union of closed sets, and saturation commutes with unions. First deduce Borel open saturations and then use the valid open-tree proof. The accepted complete-class theorem also makes explicit that completeness is needed only within each class for the specified metric.
~~~~

**Scope**  
This is the same place as the record OA7-C6-1977-02, which has the full text.

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S36 · [Original passage or record](https://doi.org/10.1007/978-1-4612-6188-9)

## OA-IMAGE

**Reported** · Source reading

Printed p. 378, second cylinder-image definition in the first display

*Version*  
1979

**Reading or claim**

~~~~text
The displayed second image uses unprimed \(f\), although the maps introduced on p.377 and the later inverse-image step use \(f,f^{\prime}\). For \(f(t)=0\) and \(f^{\prime}(t)=1\) into the discrete space \(\{0,1\}\), every nonempty cylinder has image \(\{0\}\) under the printed map and \(\{1\}\) under the required second map.
~~~~

**Scope**  
This is the same place as the record OA7-C6-1984-01, which has the full text.

[Source](../../SOURCES.md#src-7f15f4fb721bd2) · item 1 · [Original passage or record](https://doi.org/10.1007/978-1-4612-6188-9)

## OA-S37

**Rejected** · Source reading

Appendix A.16, p. 384

*Version*  
1979

> The review found grounds to keep the original reading. The proposal is included for reference.

**Reading or claim**

~~~~text
The printed theorem expressly assumes surjectivity
~~~~

**Evidence**

~~~~text
An earlier reading attributed a missing hypothesis to Takesaki I, Appendix A.16, p. 384. This was a reading error. The edition states the onto hypothesis and gives a right inverse. A map from a singleton into a two-point space shows why the hypothesis matters. S22 records an independent proof issue.
~~~~

**Attribution**  
Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also found that nothing has to be changed. No human has checked it.

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S37 · [Original passage or record](https://doi.org/10.1007/978-1-4612-6188-9)
