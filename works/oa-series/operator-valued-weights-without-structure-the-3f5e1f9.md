# Operator valued weights without structure theory

Tony Falcone, Masamichi Takesaki

The corrections to the three volumes, in the order of the pages, and extensions of their results are in one document: [PDF](../../documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf) and [LaTeX](../../documents/takesaki-theory-of-operator-algebras/takesaki_notes.tex).

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## OA-REF-FALCONE-TAKESAKI-1999-2-3

**Documented** · a statement that has to be changed

Lemma 2.3, p. 332, and its use in the proof of Theorem 2.1 on the same page

*Version*  
Trans. Amer. Math. Soc. 351 (1999), 323–341

**Reading or claim**

~~~~text
“Let \(\varphi\in\mathcal W(\mathcal M)\), and let \(\{a_n\}\) be a sequence in \(\mathcal M_{s(\varphi)}\). Then the following two conditions are equivalent: (i) \(\varphi(x)=\sum_{n=1}^\infty\varphi(a_nxa_n^*)\), \(x\in\mathcal M_+\); (ii) \(\{a_n\}\subset\mathcal D(\sigma_{-\mathrm i/2}^\varphi)\) and \(\sum_{n=1}^\infty\sigma_{-\mathrm i/2}^\varphi(a_n)^*\sigma_{-\mathrm i/2}^\varphi(a_n)=s(\varphi)\).” The lemma is given without proof, and (ii) \(\Rightarrow\) (i) is used for \(\tilde\psi(x)=\sum_n\tilde\psi_n(x)\), \(x\in\mathcal M_+\).
~~~~

**Correction or proposal**

~~~~text
In (i) write “for all \(x\in\mathcal M_+\) with \(\varphi(x)<+\infty\)”. In the proof of Theorem 2.1 the identity \(\tilde\psi(x)=\sum_n\tilde\psi_n(x)\) then follows for \(\tilde\psi(x)<+\infty\), and an argument for the other \(x\in\mathcal M_+\) is to be added; one is given in the note on Lemma IX.4.20 of Volume II.
~~~~

**Evidence**

~~~~text
Let \(A\) be the operator \(f\mapsto f'+f\) on \(L^2(0,2\pi)\) with \(f\in H^1\), \(f(0)=f(2\pi)=0\), and \(B\) the same expression with \(f(0)=f(2\pi)\). Both are closed, densely defined and injective, and \(A\subset B\). On \(\mathcal M=M_2(\mathcal L(L^2(0,2\pi)))\) let \(\varphi(x)=\mathrm{Tr}(Ax_{11}A^*)+\mathrm{Tr}(Bx_{22}B^*)\), a faithful semi-finite normal weight with density \(A^*A\oplus B^*B\), and \(a_1=e_{21}\), \(a_2=e_{22}\). Then \(\varphi(a_1xa_1^*)+\varphi(a_2xa_2^*)=\mathrm{Tr}(Bx_{11}B^*)+\mathrm{Tr}(Bx_{22}B^*)\le\varphi(x)\), with equality if \(\varphi(x)<+\infty\), because then \(x_{11}^{1/2}\) maps into \(\mathfrak D(A)\), where \(A\) and \(B\) agree. So (ii) holds: \(\sigma_{-\mathrm i/2}^\varphi(a_1)=|B||A|^{-1}\otimes e_{21}\) is isometric on the first summand, and \(\sigma_{-\mathrm i/2}^\varphi(a_2)=a_2\). For the projection \(x\) onto the line of \((\eta,0)\) with \(\eta=(2\pi)^{-1/2}\) constant, the sum is \(\|B\eta\|^2=1\), while \(\varphi(x)=+\infty\), since \(\eta\notin\mathfrak D(A)\).
~~~~

**Scope**

~~~~text
(i) \(\Rightarrow\) (ii) and Theorem 2.1 stand; the theorem is Haagerup's (Operator valued weights in von Neumann algebras II, Theorem 5.1). The same lemma is Lemma IX.4.20 of Volume II.
~~~~

**Attribution**  
Found by Anthropic Claude Opus 5.6 at effort max on 23 December 2026, while writing a paper on two questions of Haagerup; the same point in Takesaki’s book had been noted before in the free reference Operator algebras (December 2026), written by OpenAI GPT-6 Astra (ChatGPT Pro mode). Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also agreed with the text. No human has checked it.

[Source](../../SOURCES.md#src-870328b2a9cb66) · OA-REF-FALCONE-TAKESAKI-1999-2-3 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)
