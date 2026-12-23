# Theory of Operator Algebras III

Masamichi Takesaki

The corrections to the three volumes, in the order of the pages, and extensions of their results are in one document: [PDF](../../documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf) and [LaTeX](../../documents/takesaki-theory-of-operator-algebras/takesaki_notes.tex).

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

6 documented · 1 editorial · 1 reported

## OA-S42

**Reported** · Source reading

A subgroup section must intertwine left translations · p. 63

*Version*  
2003

**Reading or claim**

~~~~text
A subgroup section must intertwine left translations
~~~~

**Evidence**

~~~~text
Takesaki III, XIII.§4, Example 4.4(iii), p. 63. Let H be a closed subgroup and let τ select a representative of each right coset Hs. Write φ(s)=sτ(Hs)⁻¹. For h∈H, the cosets Hhs and Hs coincide, so φ(hs)=hφ(s). The displayed identity that omits h on the right fails already for G=H a nontrivial two-element group, s=e and τ(H)=e. Then φ(h)=h while φ(e)=e. The corrected formula gives the translation equivariance needed in the next line of the proof. The subgroup theorem is retained. The section argument printed there is given for the separable case; the separate general argument in the reference uses a continuous cutoff.
~~~~

**Scope**  
This is the same place as the record OA-S26, which has the full text.

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S42 · [Original passage or record](https://doi.org/10.1007/978-3-662-10453-8)

## OA-S97

**Documented** · a formula

Chapter XIII, § 1, Example of (ii), after Theorem 1.7, p. 7, Example of (ii), fourth line after the definition of T

*Version*  
2003

**Reading or claim**

~~~~text
\((f\circ T)_n=e^{-2\pi i n\theta}f_n\), where \(T\omega=e^{2\pi i\theta}\omega\) and \(f_n=\int_\Omega\omega^{-n}f(\omega)\,d\mu(\omega)\).
~~~~

**Correction or proposal**

~~~~text
\((f\circ T)_n=e^{2\pi i n\theta}f_n\).
~~~~

**Evidence**

~~~~text
Put \(\zeta=e^{2\pi i\theta}\omega\) and use the invariance of \(\mu\): \[(f\circ T)_n=\int\omega^{-n}f(e^{2\pi i\theta}\omega)\,d\mu(\omega)=\int(e^{-2\pi i\theta}\zeta)^{-n}f(\zeta)\,d\mu(\zeta)=e^{2\pi i n\theta}f_n.\] For \(f(\omega)=\omega\) one has \(f\circ T=e^{2\pi i\theta}f\).
~~~~

**Scope**

~~~~text
The equivalence of \(f\circ T=f\) with \(f_n=0\) for all \(n\neq0\), and the ergodicity of \(T\), hold with either sign. No later place is affected.
~~~~

**Attribution**  
Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S97 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-S43

**Documented** · an exercise

Chapter XIII, § 1, Exercise 5(b), p. 12, Exercise 5(b), the hint

*Version*  
2003

**Reading or claim**

~~~~text
\(\omega_0\notin K\omega_0\), so that there exist an open set \(V\) and a neighborhood \(U\) of \(\omega_0\) with \(V\cap U=\emptyset\) and \(K\subset V\). At the end: set \(U_0=\bigcap_{g\in F}U_g\).
~~~~

**Correction or proposal**

~~~~text
\(V\cap U=\emptyset\) and \(K\omega_0\subset V\). At the end: set \(U_0=U\cap\bigcap_{g\in F}U_g\).
~~~~

**Evidence**

~~~~text
\(K\) lies in \(G\) and \(V\) in \(\Omega\). The point \(\omega_0\) and the compact set \(K\omega_0\) have disjoint open neighborhoods \(U\) and \(V\). For \(g\in K\) the continuity of the action at \((g,\omega_0)\) gives \(V_gU_g\subset V\), and with \(K\subset\bigcup_{g\in F}V_g\) one gets \(KU_0\subset V\). Then \(U_0\cap KU_0\subset U\cap V=\emptyset\) as soon as \(U_0\subset U\).
~~~~

**Scope**  
The assertion of the exercise and the other parts are right as printed.

**Attribution**  
Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S43 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-S26

**Documented** · a formula

Chapter XIII, § 4, Example 4.4(iii), p. 63, Example 4.4 (iii), display after the definition of \\(\\varphi\\)

*Version*  
2003

**Reading or claim**

~~~~text
\(\varphi(s)=s\tau(\dot s)^{-1}\) is a Borel map of \(G\) onto \(H\) such that \(\varphi(hs)=\varphi(s)\), \(s\in G\), \(h\in H\).
~~~~

**Correction or proposal**

~~~~text
\(\varphi(hs)=h\varphi(s)\), \(s\in G\), \(h\in H\).
~~~~

**Evidence**

~~~~text
As \(Hhs=Hs\), one has \(\varphi(hs)=hs\,\tau(\dot s)^{-1}=h\varphi(s)\). This is what the next line uses: \((\varphi^*(\lambda_hf))(s)=f(h^{-1}\varphi(s))=f(\varphi(h^{-1}s))=(\lambda_h\varphi^*(f))(s)\). For \(G=H=\{e,a\}\) with \(\tau(\dot e)=e\) one has \(\varphi(s)=s\), so that \(\varphi(ae)=a\) and \(\varphi(e)=e\).
~~~~

**Scope**  
The amenability of closed subgroups and the rest of the argument on pp. 63–64 are right as printed.

**Attribution**  
Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S26 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-S27

**Documented** · a step in a proof

Chapter XIII, § 4, Theorem 4.7, proof, (FC\*), p. 69, display (FC\*)

*Version*  
2003

**Reading or claim**

~~~~text
For any \(\delta>0\) and a compact subset \(K\subset G\) there exist compact sets \(L\subset G\) and \(K_\delta\subset K\) such that \(|K_\delta|>(1-\delta)|K|\); \(|L\,\triangle\,sL|<\delta|L|\), \(s\in K\), \(0<|L|<+\infty\).
~~~~

**Correction or proposal**

~~~~text
For any \(\delta>0\) and a compact subset \(K\subset G\) with \(|K|>0\) there exist compact sets \(L\subset G\) and \(K_\delta\subset K\) such that \(|K_\delta|>(1-\delta)|K|\); \(|L\,\triangle\,sL|<\delta|L|\), \(s\in K_\delta\), \(0<|L|<+\infty\).
~~~~

**Evidence**

~~~~text
The preceding lines give \(|L_a\,\triangle\,sL_a|<\delta^{1/2}|L_a|\) only for \(s\in K(a)=K\setminus A_a\), with \(|K(a)|>(1-\delta^{1/4})|K|\), and a compact subset of \(K(a)\) serves as \(K_\delta\). With \(s\in K\) the display would already be (FC), and the argument on p. 70, which uses the inequality for \(s\in K'_\delta\) and concludes by \(K\subset K'_\delta(K'_\delta)^{-1}\), would not be needed. If \(|K|=0\), the strict inequality \(|K_\delta|>(1-\delta)|K|\) has no solution.
~~~~

**Scope**

~~~~text
The proof of (FC) from the corrected (FC*) on p. 70 is complete; it assumes \(|K|>0\) there, which is no restriction in (FC), since \(K\) may be replaced by its union with a compact neighborhood of \(e\).
~~~~

**Attribution**  
Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S27 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-S10

**Documented** · a statement that has to be changed

Chapter XIV, § 1, Lemma 1.7, p. 86, Lemma 1.7, and the sentence "This means that ..." in its proof

*Version*  
2003

**Reading or claim**

~~~~text
The vectors \(\overline\eta_n=\eta_1\otimes\cdots\otimes\eta_n\otimes\prod_{k>n}^{\otimes}\xi_k\) converge to a vector \(\eta\in\mathfrak H\) if and only if \(\sum_{n=1}^\infty|1-(\xi_n\mid\eta_n)|<+\infty\) (9).
~~~~

**Correction or proposal**

~~~~text
If (9) holds, then the vectors \(\overline\eta_n\) converge to a vector \(\eta\in\mathfrak H\). They converge if and only if \(\prod_{k=n+1}^m(\eta_k\mid\xi_k)\to1\) as \(m>n\to\infty\). If all \(\eta_n\) are unit vectors with \((\eta_n\mid\xi_n)\ge0\), this is equivalent to (9).
~~~~

**Evidence**

~~~~text
Let \(\mathfrak H_n=\mathbf C\), \(\xi_n=1\) and \(\eta_n=\exp(i(-1)^n/n)\). Then \(\|\eta_n\|=1\), and \(\overline\eta_n=\exp\bigl(i\sum_{k=1}^n(-1)^k/k\bigr)\) converges, whereas \(|1-(\xi_n\mid\eta_n)|=2\sin\frac1{2n}\ge\frac2{\pi n}\) has a divergent sum. In the proof the limit of \(\prod_{k=n(\varepsilon)+1}^m(\eta_k\mid\xi_k)\) exists and is not zero, but this product need not converge absolutely. The general criterion follows from the identity on p. 87, \[\|\overline\eta_m-\overline\eta_n\|^2=\prod_{j=1}^n\|\eta_j\|^2\Bigl(\prod_{k=n+1}^m\|\eta_k\|^2+1-2\operatorname{Re}\prod_{k=n+1}^m(\eta_k\mid\xi_k)\Bigr),\] because \(\prod_{k=n+1}^m\|\eta_k\|\to1\) and \(\bigl|\prod_{k=n+1}^m(\eta_k\mid\xi_k)\bigr|\le\prod_{k=n+1}^m\|\eta_k\|\). For numbers \(0\le(\eta_k\mid\xi_k)\le1\) the convergence of the tail products to 1 is the same as (9).
~~~~

**Scope**

~~~~text
The sufficiency of (9) and its proof on pp. 86–87 are right as printed. Theorem 1.13, where the numbers \(\omega_n(u_n)\) lie in \([0,1]\), is not affected, and we found no later use of the necessity of (9).
~~~~

**Attribution**  
Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S10 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-S14

**Documented** · a formula

Chapter XIV, § 1, Theorem 1.13, proof, p. 90, second display of (i) to (ii), and last line of the display in (ii) to (i)

*Version*  
2003

**Reading or claim**

~~~~text
In (i) \(\Rightarrow\) (ii): \(0\neq\omega(ua)=\omega(v_na)\omega(w_n)=\prod_{k=1}^m\omega_k(u_ka_k)\prod_{k=n+1}^m\omega_k(u_k)\,\omega(w_n)\le\prod_{k=m+1}^n\omega_k(u_k)\). In (ii) \(\Rightarrow\) (i): \(\cdots\le2\|x\xi_\omega\|^2\Bigl(1-\sum_{j=m+1}^n\omega_j(u_j)\Bigr)\).
~~~~

**Correction or proposal**

~~~~text
\(\omega(ua)=\prod_{k=1}^m\omega_k(u_ka_k)\prod_{k=m+1}^n\omega_k(u_k)\,\omega(w_n)\), hence \(0<|\omega(ua)|\le\prod_{k=m+1}^n\omega_k(u_k)\). In the second display: \(\cdots=2\|x\xi_\omega\|^2\Bigl(1-\prod_{j=m+1}^n\omega_j(u_j)\Bigr)\).
~~~~

**Evidence**

~~~~text
For \(a=a_1\otimes\cdots\otimes a_m\otimes1\) and \(m<n\) one has \(v_na=(u_1a_1)\cdots(u_ma_m)u_{m+1}\cdots u_n\), and \(\omega\) is a product state. For \(w=u_{m+1}\cdots u_n\) one has \(\|(w-1)\xi_\omega\|^2=2-2\operatorname{Re}\omega(w)=2\bigl(1-\prod_{j=m+1}^n\omega_j(u_j)\bigr)\), the numbers \(\omega_j(u_j)\) being chosen \(\ge0\). If all \(u_j=1\) and \(n\ge m+2\), then \(1-\sum_{j=m+1}^n\omega_j(u_j)=1-(n-m)<0\).
~~~~

**Scope**

~~~~text
The theorem is right, and both conclusions follow from the products: by (13) the tail products \(\prod_{j=m+1}^n\omega_j(u_j)\) converge to 1. Theorem 1.14 and the later uses in § 2 (pp. 104, 105, 107) are not affected.
~~~~

**Attribution**  
Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S14 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-S79

**Editorial** · Source reading

XIII §1, example (iv) preceding Lemma 1.8

*Version*  
2003

**Reading or claim**

~~~~text
Sigma-finiteness of the comparison invariant measure
~~~~

**Evidence**

~~~~text
The proportionality of equivalent invariant measures needs the competing measure to be σ-finite, as in the measured-space and Radon–Nikodym setting of this section. Given an equivalent σ-finite ν and a subgroup H preserving μ and fixing only constants, the strictly positive finite derivative q=dν/dμ is H-invariant as a class. Apply ergodicity to q/(1+q) to get q=c with 0<c<∞.

Under an unrestricted reading, on any nonzero σ-finite base declare a set to have mass zero if μ-null and infinity otherwise. This is countably additive, equivalent, and invariant under every nonsingular transformation, even if some group element fails to preserve μ. Its finite sets are all μ-null, so it is not σ-finite and is never a finite scalar multiple of μ. Its integration weight is infinite on every nonzero positive class by taking a positive level set, so it cannot supply a semifinite trace. Thus the example concerns the quantifier in the standalone lemma and leaves the intended weight argument under its measured hypotheses intact. Compared the standing σ-finite standard action pp. 1–2, invariant-set and fixed-class terminology p. 4, type criteria p. 7, and affine example immediately preceding Lemma 1.8.
~~~~

**Scope**  
The text can stay as it is printed: the note spells out a detail or a convention that a reader of the book supplies.

**Attribution**  
Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also found that nothing has to be changed. No human has checked it.

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S79 · [Original passage or record](https://doi.org/10.1007/978-3-662-10453-8)
