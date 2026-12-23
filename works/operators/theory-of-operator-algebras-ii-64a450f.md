# Theory of Operator Algebras II

Masamichi Takesaki

The corrections to the three volumes, in the order of the pages, and extensions of their results are in one document: [PDF](../../documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf) and [LaTeX](../../documents/takesaki-theory-of-operator-algebras/takesaki_notes.tex).

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

16 documented · 1 editorial

## OA-S06

**Documented** · a statement that has to be changed

Appendix, A.11, II, p. 477, A.11 (Increasing Limit of Positive Self-Adjoint Operators), hypothesis, and first lines of the proof; the text is the same in III, p. 509

*Version*  
2003

**Reading or claim**

~~~~text
"Let \(\{H_n\}\) be an increasing sequence of positive self-adjoint operators on \(\mathfrak H\). If \(\bigcap_{n=1}^{\infty}\mathfrak D(H_n^{1/2})=\mathfrak D\) is dense in \(\mathfrak H\), then there exists a positive self-adjoint operator \(H\) such that \(\mathfrak D(H^{1/2})=\mathfrak D\) and \(\|H^{1/2}\xi\|^2=\lim_{n\to\infty}\|H_n^{1/2}\xi\|^2\), \(\xi\in\mathfrak D\)."
~~~~

**Correction or proposal**

~~~~text
"… If \(\mathfrak D=\bigl\{\xi\in\bigcap_{n=1}^{\infty}\mathfrak D(H_n^{1/2}):\sup_n\|H_n^{1/2}\xi\|<+\infty\bigr\}\) is dense in \(\mathfrak H\), then there exists … ". In the next sentence: "in the strong resolvent sense".
~~~~

**Evidence**

~~~~text
For \(H_n=n1\) every \(\mathfrak D(H_n^{1/2})\) is \(\mathfrak H\), and \(\lim_n\|H_n^{1/2}\xi\|^2=+\infty\) for every \(\xi\ne0\). Also, if \(H_n\) is the increasing sequence \(HE([0,n])+nE(\left]n,\infty\right[)\) of bounded operators for an unbounded \(H\ge0\) with spectral projections \(E(\cdot)\), the intersection of the domains is \(\mathfrak H\), while the limit is \(H\) with \(\mathfrak D(H^{1/2})\ne\mathfrak H\).

With \(\mathfrak D\) as suggested, \(q(\xi)=\lim_kq_k(\xi)\) is finite on \(\mathfrak D\) and the proof is the printed one. If \(\{\xi_n\}\subset\mathfrak D\) is a Cauchy sequence in the \(q\)-norm with \(\xi=\lim\xi_n\) in \(\mathfrak H\), then \(\xi\in\mathfrak D(H_k^{1/2})\) for each \(k\), and \(q_k(\xi-\xi_m)=\lim_nq_k(\xi_n-\xi_m)\le\varepsilon\) for \(m\ge n_0\) and all \(k\). Hence \(\sup_kq_k(\xi)<+\infty\), so \(\xi\in\mathfrak D\), and \(q(\xi-\xi_m)\le\varepsilon\). In the second part \(H_n\le K^{-1}-1\le H\) gives \(\mathfrak D(H^{1/2})\subset\mathfrak D((K^{-1}-1)^{1/2})\subset\mathfrak D\), hence \(K^{-1}-1=H\).
~~~~

**Scope**

~~~~text
With this domain all conclusions of A.11 stand. The application in Corollary IX.3.13 (II, p. 197) is not affected: there \(H_n\le\mathrm d\varphi/\mathrm d\psi^\prime\), so that the domain with bounded values contains the dense space \(\mathfrak D((\mathrm d\varphi/\mathrm d\psi^\prime)^{1/2})\).
~~~~

**Attribution**  
Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S06 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-S03

**Documented** · a step in a proof

Appendix, A.3 (Stone's Theorem), II, p. 466, proof of A.3, from "Now, suppose that \\(\\eta\\in\\mathfrak D(H^\*)\\)" to the end, and the two lines before it; the text is the same in III, p. 498

*Version*  
2003

**Reading or claim**

~~~~text
"\(T_\varepsilon^*=-T_{-\varepsilon}\)" and \(H^*\eta=\lim T_\varepsilon H^*\eta=-\lim T_{-\varepsilon}^*H^*\eta=\lim(HT_\varepsilon)^*\eta\); then \(\frac{\mathrm d}{\mathrm dt}V(t)\xi=\mathrm iH\xi=\frac{\mathrm d}{\mathrm dt}U(t)\xi\), "Hence \(V(t)\xi-U(t)\xi\) must be constant for \(\xi\in\mathfrak M\)".
~~~~

**Correction or proposal**

~~~~text
\(T_\varepsilon^*=T_{-\varepsilon}\) and
\[H^*\eta=\lim_{\varepsilon\to0}T_\varepsilon^*H^*\eta=\lim_{\varepsilon\to0}(HT_\varepsilon)^*\eta=\lim_{\varepsilon\to0}H_\varepsilon^*\eta=\lim_{\varepsilon\to0}H_{-\varepsilon}\eta.\]
At the end: \(\frac{\mathrm d}{\mathrm dt}V(t)\xi=\mathrm iHV(t)\xi\) and \(\frac{\mathrm d}{\mathrm dt}U(t)\xi=\mathrm iHU(t)\xi\) for \(\xi\in\mathfrak M\). "Hence \(\zeta(t)=V(t)\xi-U(t)\xi\) satisfies \(\frac{\mathrm d}{\mathrm dt}\|\zeta(t)\|^2=2\operatorname{Re}(\mathrm iH\zeta(t)\mid\zeta(t))=0\), so that \(\|\zeta(t)\|\) is constant, namely zero by setting \(t=0\)." In the lines before: \(H_\varepsilon\xi_n=T_\varepsilon H\xi_n\), so that \(H_\varepsilon\xi=\lim_nT_\varepsilon H\xi_n=T_\varepsilon\eta\); and "Paley–Wiener Theorem".
~~~~

**Evidence**

~~~~text
Since \(U(t)^*=U(-t)\), the substitution \(t\mapsto-t\) gives
\[T_\varepsilon^*=\frac1\varepsilon\int_0^\varepsilon U(-t)\,\mathrm dt=\frac1{-\varepsilon}\int_0^{-\varepsilon}U(t)\,\mathrm dt=T_{-\varepsilon},\]
and both sides converge strongly to \(1\) as \(\varepsilon\to0\). With \(HT_\varepsilon=H_\varepsilon\) from (9) one gets \(T_\varepsilon^*H^*\eta=(HT_\varepsilon)^*\eta=H_\varepsilon^*\eta=H_{-\varepsilon}\eta\), as wanted. (That \(H\) is symmetric follows from \(H_s^*=H_{-s}\).)

The derivative of \(V(t)\xi\) at the point \(t\) is \(\mathrm iHV(t)\xi\), and it equals \(\mathrm iH\xi\) in general only at \(t=0\): for \(H=1\) it is \(\mathrm ie^{\mathrm it}\xi\). For \(\xi\in\mathfrak M\) both \(V(t)\xi\) and \(U(t)\xi\) belong to \(\mathfrak D(H)\), the second because \(\{U(t)\}\) leaves \(\mathfrak D(H)\) invariant, and \((H\zeta(t)\mid\zeta(t))\) is real; this gives the constancy of \(\|\zeta(t)\|\).
~~~~

**Scope**

~~~~text
The theorem and all its applications stand; the operators \(T_\varepsilon\) and \(H_\varepsilon\) are used again in A.4 with their right properties.
~~~~

**Attribution**  
Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S03 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-S05

**Documented** · a statement that has to be changed

Appendix, A.6 Theorem (ii), II, p. 469, A.6 (Resolvent Convergence), Theorem (ii); the text is the same in III, p. 501; the proof treats (i), (iii) and (iv)

*Version*  
2003

**Reading or claim**

~~~~text
"If there exist two points \(\lambda_0\) and \(\mu_0\) with \(\operatorname{Im}\lambda_0>0\) and \(\operatorname{Im}\mu_0<0\) such that \(\{(H_n-\lambda_0)^{-1}\}\) and \(\{(H_n-\mu_0)^{-1}\}\) both converge strongly, then \(\{H_n\}\) converges to a self-adjoint operator \(H\) in the strong resolvent sense."
~~~~

**Correction or proposal**

~~~~text
"If there exist two points \(\lambda_0\) and \(\mu_0\) with \(\operatorname{Im}\lambda_0>0\) and \(\operatorname{Im}\mu_0<0\) such that \(\{(H_n-\lambda_0)^{-1}\}\) and \(\{(H_n-\mu_0)^{-1}\}\) both converge strongly, and if the limit of one of these sequences is non-singular, then \(\{H_n\}\) converges to a self-adjoint operator \(H\) in the strong resolvent sense."
~~~~

**Evidence**

~~~~text
Let \(H_n=n1\) on \(\mathfrak H\ne\{0\}\). Then \((H_n-\lambda)^{-1}=(n-\lambda)^{-1}1\) converges to \(0\) in norm for every non-real \(\lambda\), and \(0\) is not a resolvent. So the limit has to be assumed injective (non-singular).

With this hypothesis the statement holds. For \(|\lambda-\lambda_0|<\operatorname{Im}\lambda_0\) the series \((H_n-\lambda)^{-1}=\sum_{k\ge0}(\lambda-\lambda_0)^k(H_n-\lambda_0)^{-k-1}\) converges in norm uniformly in \(n\); hence \(\{(H_n-\lambda)^{-1}\}\) converges strongly there, and by repetition in the whole upper half plane, and likewise in the lower one starting from \(\mu_0\). The limits \(R(\lambda)\) satisfy \(R(\lambda)-R(\mu)=(\lambda-\mu)R(\lambda)R(\mu)\) and \(R(\lambda)^*=R(\overline\lambda)\). By the first relation all \(R(\lambda)\) have the same kernel and the same range. If one of them is injective, all are, and their range is dense because its orthogonal complement is the kernel of \(R(\overline\lambda)\). By the resolvent equation \(H=R(\lambda)^{-1}+\lambda\) does not depend on \(\lambda\), and \(H^*=(R(\lambda)^*)^{-1}+\overline\lambda=R(\overline\lambda)^{-1}+\overline\lambda=H\). Thus \(H\) is self-adjoint and \((H-\lambda)^{-1}=R(\lambda)\).
~~~~

**Scope**  
Parts (i), (iii) and (iv) stand. The references to A.6 in the text (II, pp. 19, 156, 184 and A.11) use (i), (iii) or the case in which the limit is known to be a resolvent, so nothing later is affected.

**Attribution**  
Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S05 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-S73

**Documented** · a formula

Appendix, A.6, proof of (i), II, p. 469, proof of A.6 (i), "Set \\(g(\\mu)=\\ldots\\)"; the text is the same in III, p. 501

*Version*  
2003

**Reading or claim**

~~~~text
With the circle \(C=\{(\lambda_0-x)^{-1}:x\in\mathbf R\}\cup\{0\}\): "Set \(g(\mu)=f(\frac1\mu+\lambda_0)\varphi(\frac1\mu+\lambda_0)\), \(\mu\in C\)", and \(g((\lambda_0-H_n)^{-1})=f(H_n)\varphi(H_n)\).
~~~~

**Correction or proposal**

~~~~text
"Set \(g(\mu)=f(\lambda_0-\frac1\mu)\varphi(\lambda_0-\frac1\mu)\) for \(\mu\in C\), \(\mu\ne0\), and \(g(0)=0\)."
~~~~

**Evidence**

~~~~text
For \(\mu=(\lambda_0-x)^{-1}\) one has \(x=\lambda_0-\frac1\mu\). The expression \(\frac1\mu+\lambda_0=2\lambda_0-x\) is not real, and \(f\) and \(\varphi\) are functions on \(\mathbf R\). It belongs to the other convention \(\mu=(x-\lambda_0)^{-1}\), which is used on p. 468, where \(g(\mu)=f(\lambda+\mu^{-1})\) goes with \((H_n-\lambda)^{-1}\). Since \(\varphi\) has compact support, \(g\) vanishes near \(\mu=0\) and is continuous on \(C\).
~~~~

**Scope**  
The proof of A.6 (i) and its use for all bounded continuous functions stand with this sign.

**Attribution**  
Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S73 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-S15

**Documented** · a statement that has to be changed

Chapter IX, § 1, Corollary 1.23, p. 160, second display of the corollary and second line of the first display of its proof; use on p. 432

*Version*  
2003

**Reading or claim**

~~~~text
If \(\|[x,\xi_\varphi]\|\le\varepsilon\varphi(x^*x+xx^*)^{1/2}\), then there is \(a>0\) with \(\|[u_{\sqrt a}(x),\xi_\varphi]\|\le2\varepsilon\,\varphi\bigl(u_{\sqrt a}(x)^*u_{\sqrt a}(x)+u_{\sqrt a}(x)u_{\sqrt a}(x)^*\bigr)^{1/2}\), \(u_a(x)\ne0\). The proof ends on p. 161 with \(2\sqrt\varepsilon\) in place of \(2\varepsilon\).
~~~~

**Correction or proposal**

~~~~text
In the corollary: \[\bigl\|[u_{\sqrt a}(x),\xi_\varphi]\bigr\|\le2\sqrt\varepsilon\,\varphi\bigl(u_{\sqrt a}(x)^*u_{\sqrt a}(x)+u_{\sqrt a}(x)u_{\sqrt a}(x)^*\bigr)^{\frac12},\qquad u_{\sqrt a}(x)\ne0.\] In the second line of the first display of the proof the factor 4 is to be restored: \(=4\|[x,\xi_\varphi]\|\bigl(\int_0^\infty\cdots\,\mathrm da\bigr)^{1/2}\). On p. 432, in the proof of Lemma XII.5.18, \(4\delta\), \(8\delta\), \(12\delta\) become \(4\sqrt\delta\), \(8\sqrt\delta\), \(12\sqrt\delta\), with \(\delta<\varepsilon^2/16\) and \(\delta<1/64\) in place of \(\delta<\varepsilon/4\) and \(\delta<1/8\).
~~~~

**Evidence**

~~~~text
The proof gives \(\|[u_{\sqrt a}(x),\xi_\varphi]\|^2\le4\varepsilon\,\varphi(\cdots)\) for some \(a\), hence \(2\sqrt\varepsilon\), and the order \(\sqrt\varepsilon\) is the right one. Let \(\mathscr M=M_{24}(\mathbf C)\) in its standard form on the Hilbert–Schmidt matrices, \(d=2+s+s^*\) with the shift \(s=\sum_{i=1}^{23}e_{i,i+1}\); \(d\) is positive and invertible, so \(\xi_\varphi=d\) for the faithful functional \(\varphi(y)=\mathrm{Tr}(d^2y)\). The diagonal of \(d^2\) is \(5,6,\dots,6,5\). Let \(x=\mathrm{diag}(i-\tfrac{25}2)_{1\le i\le24}\). Then \([x,d]\) has 46 entries of modulus 1 and no others, and \(\varphi(2x^2)=2\bigl(6\cdot1150-2(\tfrac{23}2)^2\bigr)=13271=23\cdot577\), so the hypothesis holds with \(\varepsilon^2=46/13271=2/577\). Every \(v=u_{\sqrt a}(x)\ne0\) is diagonal with entries in \(\{-1,0,1\}\), the first being \(-1\) and the last \(+1\). Hence either two neighbouring pairs of entries differ by 1 or one pair differs by 2, and \(\|[v,d]\|^2\ge4\), while \(\varphi(v^*v+vv^*)\le2\,\mathrm{Tr}(d^2)=284\). So \(\|[v,d]\|^2/\varphi(v^*v+vv^*)\ge1/71>8/577=(2\varepsilon)^2\) for every \(a\). With \(n\) in place of 24 one finds \(\varepsilon^2=2/(n^2+1)\) and the lower bound \(1/(3n-1)\), which is of the order of \(\varepsilon\).
~~~~

**Scope**

~~~~text
The proof as printed proves the statement with \(2\sqrt\varepsilon\). The corollary is used in Lemma XII.5.18, p. 432, where \(\delta\) can be taken as small as one likes, so that lemma and Theorem XII.5.12 are not affected. It is also used in Volume III, p. 363; see the entry on Lemma XVIII.4.3 there.
~~~~

**Attribution**  
Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S15 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-S23

**Documented** · a formula

Chapter IX, § 1, Lemma 1.24, proof, p. 161, displayed function in the proof of Lemma 1.24

*Version*  
2003

**Reading or claim**

~~~~text
\(f(\lambda,t)=\dfrac{\mathrm e^{\mathrm it}-1}{(1+|t|)(\mathrm e^{\frac12\lambda}-1)}\), \((\lambda,t)\in\mathbf R^2\).
~~~~

**Correction or proposal**

~~~~text
\[f(\lambda,t)=\frac{\mathrm e^{\mathrm i\lambda t}-1}{(1+|t|)\bigl(\mathrm e^{\frac12\lambda}-1\bigr)},\qquad(\lambda,t)\in\mathbf R^2,\] and one may add: \(|f|\le4\).
~~~~

**Evidence**

~~~~text
The substitution \(\lambda\mapsto\mathrm e^\lambda\) turns \(\lambda^{\mathrm it}-1\) into \(\mathrm e^{\mathrm i\lambda t}-1\); the printed function at \(t=\pi\) has numerator \(-2\) and is unbounded as \(\lambda\to0\). The bound: for \(\lambda>0\), \(|\mathrm e^{\mathrm i\lambda t}-1|\le\lambda|t|\le2|t|(\mathrm e^{\lambda/2}-1)\). For \(-2\log2\le\lambda<0\) put \(u=-\lambda/2\in(0,\log2]\); by concavity \(1-\mathrm e^{-u}\ge u/(2\log2)\ge u/2\), so \(|\mathrm e^{\mathrm i\lambda t}-1|\le2u|t|\le4|t|(1-\mathrm e^{-u})\). For \(\lambda<-2\log2\) the numerator is at most 2 and \(1-\mathrm e^{\lambda/2}\ge\frac12\).
~~~~

**Scope**

~~~~text
Lemma 1.24 stands, with \(C=4\) for example, and so does its use in Volume III, p. 383.
~~~~

**Attribution**  
Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S23 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-S13

**Documented** · a formula

Chapter IX, § 1, Proposition 1.20 and its proof, p. 156, (24), and p. 157, first display

*Version*  
2003

**Reading or claim**

~~~~text
(24) reads \(\|f(h)\xi_\varphi-\xi_\varphi g(k)\|^2=\iint_{\mathbf R\times\mathbf R}|f(x)-g(y)|\,\mathrm d\mu(x,y)\); the first display of p. 157 reads \(\|a\xi_\varphi\|^2=\int_{\mathrm{Sp}(A)}|a(\omega)|\,\mathrm d\mu(\omega)\), \(a\in A\).
~~~~

**Correction or proposal**

~~~~text
\[\bigl\|f(h)\xi_\varphi-\xi_\varphi g(k)\bigr\|^2=\iint_{\mathbf R\times\mathbf R}|f(x)-g(y)|^2\,\mathrm d\mu(x,y)\qquad(24)\] and, on p. 157, \[\|a\xi_\varphi\|^2=\int_{\mathrm{Sp}(A)}|a(\omega)|^2\,\mathrm d\mu(\omega),\qquad a\in A.\]
~~~~

**Evidence**

~~~~text
The exponent 2 is missing under both integrals. The left sides are homogeneous of degree 2 in \((f,g)\) and in \(a\), the printed right sides of degree 1: for \(f=c\), \(g=0\) the left side of (24) is \(c^2\varphi(1)\) and the right side is \(|c|\,\mu(\mathbf R^2)\), and \(c=1,2\) together give \(\varphi(1)=0\). The spectral measure of \(\xi_\varphi\) gives \(\|a\xi_\varphi\|^2=(a^*a\xi_\varphi\mid\xi_\varphi)=\int|a(\omega)|^2\,\mathrm d\mu(\omega)\), and \(a=f(\pi(h))-g(\pi'(k))\) gives (24).
~~~~

**Scope**  
The second display of p. 157 has the exponent, and the proof of Proposition 1.22 on p. 158 uses (24) with it; nothing else is affected.

**Attribution**  
Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S13 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-S61

**Documented** · a formula

Chapter VI, § 1, Lemma 1.11, proof, p. 7, last sentence of the proof of Lemma 1.11

*Version*  
2003

**Reading or claim**

~~~~text
The proof of Lemma 1.11 ends: “The means precisely the affiliation of \(a\) to \(\mathscr M^\prime\).”
~~~~

**Correction or proposal**

~~~~text
This means precisely the affiliation of \(a\) to \(\mathscr M\).
~~~~

**Evidence**

~~~~text
The proof has just shown \(x\mathfrak D(a)\subset\mathfrak D(a)\) and \(xa\xi=ax\xi\) for every \(x\in\mathscr M^\prime\), \(\xi\in\mathfrak D(a)\). In particular \(a\) commutes with every unitary of \(\mathscr M^\prime\), and this is affiliation with \((\mathscr M^\prime)^\prime=\mathscr M\), as the lemma states. The two properties are different: for \(\mathscr M=\mathscr L(\mathbf C^2)\) and \(a=\operatorname{diag}(1,2)\) the condition of the lemma holds, since \(\mathscr M^\prime=\mathbf C1\), and \(a\) belongs to \(\mathscr M\) but not to \(\mathscr M^\prime\).
~~~~

**Scope**

~~~~text
The lemma and its proof are correct, and its use at the end of the proof of Lemma 1.10, with \(A=\pi_\ell(\mathfrak A)\) and \(\mathscr M=\mathscr R_\ell(\mathfrak A)^\prime\), is the right one.
~~~~

**Attribution**  
Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S61 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-S124

**Documented** · a formula

Chapter VI, § 1, Lemma 1.20, proof, p. 14, definition of f and the estimate of its norm

*Version*  
2003

**Reading or claim**

~~~~text
For fixed \(s\in\mathbf R\) the proof sets \(f(\alpha)=\dfrac{\mathrm e^{\mathrm is\alpha}}{\mathrm e^{\pi\alpha}-\mathrm e^{-\pi\alpha}}u(\alpha)\) and estimates \(\|f(\alpha)\|\le M\mathrm e^{-sr}\left|\dfrac1{\mathrm e^{\pi\alpha}-\mathrm e^{-\pi\alpha}}\right|\|u(\mathrm ir)\|\) for \(\alpha=t+\mathrm ir\).
~~~~

**Correction or proposal**

~~~~text
\[ f(\alpha)=\frac{\mathrm e^{-\mathrm is\alpha}}{\mathrm e^{\pi\alpha}-\mathrm e^{-\pi\alpha}}u(\alpha),\qquad \|f(\alpha)\|\le M\mathrm e^{sr}\left|\frac1{\mathrm e^{\pi\alpha}-\mathrm e^{-\pi\alpha}}\right|\|u(\mathrm ir)\| . \]
~~~~

**Evidence**

~~~~text
The computation on p. 15 evaluates \(f(t\mp\frac{\mathrm i}2)\) with the numerators \(\mathrm e^{-\mathrm is(t\mp\frac{\mathrm i}2)}\), and these belong to the exponent \(-\mathrm is\alpha\). Since \(\mathrm e^{\pi(t\mp\mathrm i/2)}-\mathrm e^{-\pi(t\mp\mathrm i/2)}=\mp\mathrm i(\mathrm e^{\pi t}+\mathrm e^{-\pi t})\), one gets \(I=\mathrm i\bigl[\mathrm e^{-\frac s2}u(-\frac{\mathrm i}2)+\mathrm e^{\frac s2}u(\frac{\mathrm i}2)\bigr]\int_{-\infty}^{\infty}\frac{\mathrm e^{-\mathrm ist}}{\mathrm e^{\pi t}+\mathrm e^{-\pi t}}u(t)\,\mathrm dt\), which is (36). With \(\mathrm e^{\mathrm is\alpha}\) the same steps give (36) with \(-s\) in place of \(s\). For \(u(\alpha)=\mathrm e^{\mathrm ia\alpha}\), \(a\in\mathbf R\), both sides of (36) are \(\bigl(2\cosh\frac{a-s}2\bigr)^{-1}\), which confirms the signs in the statement.
~~~~

**Scope**

~~~~text
The statement (36), the formulas on p. 15, (37) and Lemma 1.21 are correct as printed; the residue at \(0\) is the same for both signs.
~~~~

**Attribution**  
Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S124 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-S38

**Documented** · a formula

Chapter VI, § 2, Lemma 2.3, proof of (i)\\(\\Rightarrow\\)(ii), p. 23, displayed chain of equalities before "Hence the function"

*Version*  
2003

**Reading or claim**

~~~~text
\(\bigl(\xi(\omega)\mid\eta\bigr)=\bigl(H^{\mathrm i\omega}\xi\mid\eta\bigr)=\bigl(\xi\mid H^{-\mathrm i\omega}\eta\bigr)=\overline{\bigl(\eta(-\mathrm i\omega)\mid\xi\bigr)}\) for \(\eta\in\mathfrak M\).
~~~~

**Correction or proposal**

~~~~text
\[ \bigl(\xi(\omega)\mid\eta\bigr)=\bigl(H^{\mathrm i\omega}\xi\mid\eta\bigr)=\bigl(\xi\mid H^{-\mathrm i\overline\omega}\eta\bigr)=\overline{\bigl(\eta(-\overline\omega)\mid\xi\bigr)} . \]
~~~~

**Evidence**

~~~~text
We have \((H^{\mathrm i\omega})^*=H^{\overline{\mathrm i\omega}}=H^{-\mathrm i\overline\omega}\), and \(\eta(\zeta)=H^{\mathrm i\zeta}\eta\) gives \(H^{-\mathrm i\overline\omega}\eta=\eta(-\overline\omega)\). For \(H=\mathrm e\,1\) on \(\mathbf C\), \(\xi=\eta=1\), \(\alpha=1\) and \(\omega=-\frac{\mathrm i}2\) the four printed terms are \(\mathrm e^{1/2},\ \mathrm e^{1/2},\ \mathrm e^{-1/2},\ \mathrm e^{\mathrm i/2}\), while \(\overline{(\eta(-\overline\omega)\mid\xi)}=\mathrm e^{1/2}\). Since \(\omega\mapsto(\eta(-\overline\omega)\mid\xi)\) is antiholomorphic, its complex conjugate is holomorphic, as the next sentence of the proof needs.
~~~~

**Scope**

~~~~text
The lemma and the rest of its proof are correct. The second half of the proof already has the exponent \(-\mathrm i\overline\omega\).
~~~~

**Attribution**  
Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew; it takes the place of an earlier text of ours that was not right in every point. No human has checked it.

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S38 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-S66

**Documented** · an exercise

Chapter VII, § 3, Exercise VII.3, 1) (a) to (c), p. 87, Exercise 1, parts (a), (b) and (c)

*Version*  
2003

**Reading or claim**

~~~~text
For each \(g\in G\), \(\chi(g,\,\cdot\,)\) is a Borel function with \(\mu(gE)=\int_E\chi(g,h)\,\mathrm d\mu(h)\). (a) asks for \(\chi(e,k)=1\) for every \(k\in G\). (b) asks to show that \((g,k)\mapsto\chi(gk^{-1},k)/\chi(k^{-1},k)\) is almost everywhere constant in \(k\) and takes the common value as \(f(g)\). (c) asks for \(\chi(g,h)=f(gh)/f(h)\) for every \(g\) and almost every \(h\).
~~~~

**Correction or proposal**

~~~~text
Let \(\chi\) be a Borel function on \(G\times G\) with values in \(]0,\infty[\) such that \(\mu(gE)=\int_E\chi(g,h)\,\mathrm d\mu(h)\) for every \(g\in G\) and every Borel set \(E\). (a) Show that for each pair \(g,h\in G\) we have \(\chi(gh,k)=\chi(g,hk)\chi(h,k)\) for \(\mu\)-almost every \(k\in G\), and that \(\chi(e,k)=1\) for \(\mu\)-almost every \(k\in G\). (b) Show that \(\mu(E)=0\) implies \(\mu(E^{-1})=0\) and \(\mu(Eg)=0\), \(g\in G\). Making use of (a), show that for \(\mu\)-almost every \(k\in G\) the function \(f(g)=\chi(gk^{-1},k)\) satisfies \(\chi(g,h)=f(gh)/f(h)\) for \(\mu\times\mu\)-almost every \((g,h)\). Fix such a \(k\) and \(f\). (c) Show that the equality in (b) holds for every \(g\in G\) and \(\mu\)-almost every \(h\in G\). (Hint: consider the subgroup of those \(g\in G\) which leave the measure \(\nu\) of (d) invariant.)
~~~~

**Evidence**

~~~~text
The functions \(\chi(g,\,\cdot\,)\) are determined only up to a null set that depends on \(g\), while (b) evaluates them on the set \(\{(gk^{-1},k):k\in G\}\), which meets \(\{s\}\times G\) in one point for each \(s\). On \(G=\mathbf R\) with Lebesgue measure let \(\chi(s,t)=2\) if \(s+t=2\) and \(t\in[0,1]\), and \(\chi(s,t)=1\) otherwise. This is a Borel function on \(G\times G\), each \(\chi(s,\,\cdot\,)\) differs from \(1\) in at most one point, and \(\chi(0,t)=1\) for all \(t\); so all requirements and (a) are satisfied. For \(g=2\) the quotient \(\chi(2-k,k)/\chi(-k,k)\) is \(2\) for \(k\in[0,1]\) and \(1\) for the other \(k\), and the average over \(V\) depends on \(V\).

Proof of the suggested version. A jointly Borel \(\chi\) exists: for a probability measure \(P\) equivalent to \(\mu\), the densities of \(P(g\,\cdot\,)\) with respect to \(P\) are limits of quotients along a sequence of finite Borel partitions. If \(\mu(E)=0\), then \(\{(x,y):x^{-1}y\in E\}\) has the null sections \(xE\) for fixed \(x\); its sections \(yE^{-1}\) for fixed \(y\) are then null for almost every \(y\), hence \(\mu(E^{-1})=0\), and \(Eg=(g^{-1}E^{-1})^{-1}\) is null. By Fubini's theorem, for almost every \(k\) the identity in (a) holds for almost every \((g,h)\); replacing \(h\) by \(hk^{-1}\) we get \(\chi(ghk^{-1},k)=\chi(g,h)\chi(hk^{-1},k)\), which is (b). With \(\nu(E)=\int_Ef(h)^{-1}\,\mathrm d\mu(h)\) it follows that
\[ \nu(gE)=\int_Ef(gh)^{-1}\chi(g,h)\,\mathrm d\mu(h)=\nu(E) \]
for almost every \(g\). The set \(H\) of all \(g\) that leave \(\nu\) invariant is a subgroup with \(\mu(G\setminus H)=0\). If there were \(g\in G\setminus H\), then \(gH\subset G\setminus H\) would be null, so \(\mu(H)=0\) and \(\mu=0\). Hence \(H=G\), and the uniqueness of the derivative gives (c).
~~~~

**Scope**

~~~~text
The conclusion (d), that there is an equivalent left invariant measure, is correct, and with it Exercises 2) to 6), which use only such a measure. The denominator \(\chi(k^{-1},k)\) in the printed formula is the normalization \(f(e)=1\), which has a meaning if \(\chi\) satisfies the identity in (a) for all triples.
~~~~

**Attribution**  
Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew; it takes the place of an earlier text of ours that was not right in every point. No human has checked it.

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S66 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-S118

**Documented** · a formula

Chapter VII, § 3, Theorem 3.16, proof of (ii) and (iii), p. 77, first display of (ii), the sentence after it, and (37)

*Version*  
2003

**Reading or claim**

~~~~text
In (ii): \(\int_G\overline{\langle g,q\rangle}(\mu(p)f)(g)\,\mathrm dg=\int_G\overline{\langle g,p\rangle\langle g,p\rangle}f(g)\,\mathrm dg\), and “if \(\varphi\) and \(\psi\) are in \(L^2(G)\)”. In (iii): \((\widehat W_G\xi)(p,q)=\xi(p+q,q)\), \(\xi\in L^2(\widehat G\times\widehat G)\). (37)
~~~~

**Correction or proposal**

~~~~text
In (ii): \(\int_G\overline{\langle g,q\rangle\langle g,p\rangle}f(g)\,\mathrm dg\), and \(\varphi,\psi\in L^2(\widehat G)\). In (iii): \((\widehat W_G\xi)(p,q)=\xi(p-q,q)\), \(\xi\in L^2(\widehat G\times\widehat G)\).
~~~~

**Evidence**

~~~~text
The value \((\mathscr Ff)(p+q)\) belongs to the two characters \(q\) and \(p\) under the integral. For (37) let \(\xi=(\mathscr F\otimes\mathscr F)\zeta\). By (12), (30) and the substitution \(k=gh\), with \(\overline{\langle g^{-1}k,q\rangle}=\overline{\langle k,q\rangle}\langle g,q\rangle\),
\[ (\widehat W_G\xi)(p,q)=\iint_{G\times G}\overline{\langle g,p\rangle\langle h,q\rangle}\,\zeta(g,gh)\,\mathrm dg\,\mathrm dh=\iint_{G\times G}\overline{\langle g,p-q\rangle\langle k,q\rangle}\,\zeta(g,k)\,\mathrm dg\,\mathrm dk=\xi(p-q,q) . \]
Then \((\widehat W_G^*\xi)(p,q)=\xi(p+q,q)\), and for multiplication by \(m\in L^\infty(\widehat G)\) the operator \(\widehat W_G^*(m\otimes1)\widehat W_G\) is multiplication by \(m(p+q)\), which is the next display of the book.
~~~~

**Scope**

~~~~text
The display after (37), the formula for \(\pi_*(\varphi\otimes\psi)\) and the theorem are correct as printed; they correspond to the minus sign in (37).
~~~~

**Attribution**  
Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S118 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-S25

**Documented** · a formula

Chapter XI, § 1, Lemma 1.19, proof, p. 326, last display of the proof of Lemma 1.19

*Version*  
2003

**Reading or claim**

~~~~text
For \(\lambda<0\): \(R_\lambda=\int_0^\infty\mathrm e^{\lambda t}\alpha_{-t}\,\mathrm dt\), and \(\delta R_\lambda(x)=\lambda R_\lambda(x)-x\).
~~~~

**Correction or proposal**

~~~~text
\[R_\lambda=-\int_0^\infty\mathrm e^{\lambda t}\alpha_{-t}\,\mathrm dt,\qquad\lambda<0.\]
~~~~

**Evidence**

~~~~text
Put \(S=\int_0^\infty\mathrm e^{\lambda t}\alpha_{-t}\,\mathrm dt\). Then \(\alpha_sS(x)=\mathrm e^{\lambda s}\int_{-s}^\infty\mathrm e^{\lambda t}\alpha_{-t}(x)\,\mathrm dt\), so \(\delta S(x)=\lambda S(x)+x\), that is \((\lambda-\delta)S(x)=-x\); the formula \(\delta R_\lambda(x)=\lambda R_\lambda(x)-x\) and \(R_\lambda=(\lambda-\delta)^{-1}\) hold for \(R_\lambda=-S\). For \(\alpha_t=\mathrm{id}\), \(\delta=0\) and \(\lambda=-1\) the integral is 1, while \((\lambda-\delta)^{-1}=-1\).
~~~~

**Scope**  
Lemma 1.19 and the rest of its proof stand; the integral is not used again.

**Attribution**  
Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S25 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-S49

**Documented** · a step in a proof

Chapter XI, § 1, Lemma 1.3, proof of (iii), (iv), (v), and formula (4), p. 314, lines 5 to 7, the sentence after the definition of J, the first sentences of (v), and (4)

*Version*  
2003

**Reading or claim**

~~~~text
(iii): “\(I_0(K)\) is smallest among the ideals whose zero point set is \(K\)”. (iv): “\(J=\{f\in A(\widehat G)\cap\mathscr K(\widehat G):\mathrm{supp}f\subset V\}\). Then \(J\) is a closed ideal of \(A(\widehat G)\) with zero point set \(\complement V\)”. (v): “If \(0\ne x\in X_0^\alpha(U)\), then \(\mathrm{Sp}_\alpha(x)\subset U\)”. (4): \(X^\alpha(E)=\cap\{X_0^\alpha(U):E\subset U\}\), without a condition on \(E\).
~~~~

**Correction or proposal**

~~~~text
(iii): “\(I_0(K)\) is contained in every closed ideal whose zero point set is \(K\); the same holds for closed \(K\), with \(I_0(K)\) defined in the same way”. (iv): “Then \(J\) is an ideal of \(A(\widehat G)\) with zero point set \(\complement V\)”. (v): “Choose an open neighborhood \(U_1\) of \(p\) with \(\overline{U_1}\subset U\). If \(0\ne x\in X_0^\alpha(U_1)\), then \(\varnothing\ne\mathrm{Sp}_\alpha(x)\subset\overline{U_1}\subset U\) by (iv), so that \(U\cap\mathrm{hull}(I(\alpha))\ne\varnothing\)”. (4): add “for every closed subset \(E\) of \(\widehat G\)”.
~~~~

**Evidence**

~~~~text
(iii) Let \(G=\mathbf T\), \(\widehat G=\mathbf Z\), \(K=\{0\}\). The finitely supported functions vanishing at 0 form an ideal with zero point set \(K\), which does not contain the function \(f(n)=2^{-n}\) for \(n\ge1\), \(f(n)=0\) for \(n\le0\), of \(I_0(K)\). For a closed ideal \(I\) with zero point set \(K\) the inclusion holds: every \(g\in A(\widehat G)\) with compact support disjoint from \(K\) belongs to \(I\), and if \(h\) vanishes near \(K\) and \(\{e_i\}\) is a bounded approximate unit of \(A(\widehat G)\) of functions with compact support, then \(e_ih\in I\) and \(e_ih\to h\). The ideals \(I(x)\) are closed. (iv) For \(V=\{1,2,\dots\}\subset\mathbf Z\) the truncations of the same \(f\) lie in \(J\) and converge to \(f\notin J\). The proof needs only the zero point set of \(J\), since \(I_0(E)+J\) is then dense and \(f\mapsto\langle\alpha_f(x),\varphi\rangle\) is continuous. (v) and (4) Let \(X=\ell^\infty=(\ell^1)^*\), \(G=\mathbf R\), \((\alpha_t(x))_n=\mathrm e^{\mathrm it/n}x_n\), \(n\ge1\). Then \((\alpha_f(x))_n=f(1/n)x_n\). For every open \(U\supset E=\{1/n:n\ge1\}\) the unit vectors, hence also their weak\(^*\) limit \(x=(1,1,\dots)\), belong to \(X_0^\alpha(U)\); but \(\mathrm{Sp}_\alpha(x)=\overline E=E\cup\{0\}\), which is not contained in \(U=\,]0,2[\) nor in \(E\). That \(\mathrm{Sp}_\alpha(x)\ne\varnothing\) for \(x\ne0\) follows from (i), since a closed ideal without zeros is \(A(\widehat G)\).
~~~~

**Scope**

~~~~text
All five statements of Lemma 1.3 stand, and so does (4) for closed \(E\), which is the only case used later in the chapter.
~~~~

**Attribution**  
Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S49 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-S144

**Documented** · a step in a proof

Chapter XII, § 1, Lemma 1.8(ii), proof, p. 373, the sentence before the display that begins with I

*Version*  
2003

**Reading or claim**

~~~~text
“The function: \(z\in\mathbf D\mapsto\mathrm e^{\mathrm izp}(Fg)(z)G(z,p)\in\mathbf C\) is holomorphic on \(\mathbf D\) and vanishes at infinity exponentially.”
~~~~

**Correction or proposal**

~~~~text
“The function … is holomorphic on \(\mathbf D\) and vanishes at infinity faster than any power of \(|z|^{-1}\).”
~~~~

**Evidence**

~~~~text
For \(g\in C_c^\infty(\mathbf R)\), \(k\) integrations by parts give \(|(Fg)(z)|\le C_k|z|^{-k}\) on the strip, and since \(\mathrm e^{\mathrm izp}G(z,p)\) is bounded there, the vertical sides of the contour contribute nothing. Exponential decay is not available: for \(a=x=1\), \(p=0\) the function is \((Fg)(z)\), and \(|(Fg)(s)|\le C\mathrm e^{-c|s|}\) with \(c>0\) would make \(g\) the restriction of a function holomorphic on \(|\mathrm{Im}\,z|<c\), so that \(g=0\).
~~~~

**Scope**  
The shift of the contour and Lemma 1.8 stand. The same wording is in Connes and Takesaki, The flow of weights on factors of type III, p. 515.

**Attribution**  
Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S144 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-S142

**Documented** · a step in a proof

Chapter XII, § 1, Lemma 1.9, proof, p. 375, from “Put” to “Thus \\(\\operatorname{supp}H\\) is contained in \\(\\{0\\}\\times\\mathbf R\\)”

*Version*  
2003

**Reading or claim**

~~~~text
For \(f\in C_c^\infty(\mathbf R^2)\) with \(\mathrm{supp}f\cap(\{0\}\times\mathbf R)=\varnothing\): \(g_n(p,q)=\sum_{k=0}^n\mathrm e^{kp}f(p,q-kp)\), \([(1-T)g_n](p,q)=f(p,q)-\mathrm e^{(n+1)p}f(p,q-(n+1)p)\), and “we can choose \(n\) so large that \((1-T)g_n=f\)”.
~~~~

**Correction or proposal**

~~~~text
Put \[g_n(p,q)=\begin{cases}\displaystyle\sum_{k=0}^n\mathrm e^{kp}f(p,q-kp),&p<0,\\[2ex]\displaystyle-\sum_{k=1}^{n+1}\mathrm e^{-kp}f(p,q+kp),&p>0,\end{cases}\qquad g_n(0,q)=0.\] Then \(g_n\in C_c^\infty(\mathbf R^2)\) and \[[(1-T)g_n](p,q)=\begin{cases}f(p,q)-\mathrm e^{(n+1)p}f(p,q-(n+1)p),&p<0,\\f(p,q)-\mathrm e^{-(n+1)p}f(p,q+(n+1)p),&p>0.\end{cases}\] “Hence \((1-T)g_n\to f\) in \(\mathscr S(\mathbf R^2)\), and \(\langle f,\tilde H\rangle=\lim\langle(1-T)g_n,\tilde H\rangle=0\).”
~~~~

**Evidence**

~~~~text
With the printed \(g_n\) one has \(f-(1-T)g_n=T^{n+1}f\), and \(T\) is injective, so the difference is never 0 for \(f\ne0\); for each point \((p,q)\) it vanishes for large \(n\), but not uniformly in \((p,q)\), since \(T^{n+1}\) moves the support. If \(f(p_0,q_0)\ne0\) with \(p_0>0\), then \(\|T^{n+1}f\|_\infty\ge\mathrm e^{(n+1)p_0}|f(p_0,q_0)|\), so there is no convergence for the part of \(f\) on \(p>0\) either. For the suggested \(g_n\) use \(T^{-1}f(p,q)=\mathrm e^{-p}f(p,q+p)\). If \(\mathrm{supp}f\subset\{\varepsilon\le|p|\le R,\ |q|\le R\}\), the remainder has support in \(|q|\le(n+2)R\), and each of its derivatives, multiplied by a polynomial in \(p\) and \(q\), is bounded by a power of \(n\) times \(\mathrm e^{-(n+1)\varepsilon}\). As \(\tilde H\) is tempered, the conclusion follows.
~~~~

**Scope**

~~~~text
Lemma 1.9 and Theorem 1.7 stand; the end of the proof (support on \(\{0\}\times\mathbf R\), hence a polynomial in \(s\), hence constant) is not affected. The article of Connes and Takesaki (1977), p. 516, has the two cases; see the note there.
~~~~

**Attribution**  
Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S142 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)

## OA-S123

**Editorial** · Source reading

VIII §3, p. 106, displays (1) and (3)

*Version*  
2003

**Reading or claim**

~~~~text
The integral domain in the Radon–Nikodym example of Takesaki II, p. 106
~~~~

**Evidence**

~~~~text
Display (1) specifies the positive cone for the integral weight. Display (3) prints all bounded measurable functions as the domain of the analogous integral identity. With counting measure for both measures on ℤ, the bounded function f(n)=(−1)ⁿ has both positive and negative integrals infinite. Its integral is undefined. The weight identity holds for bounded nonnegative functions with extended nonnegative values, and for bounded complex functions absolutely integrable against the target. Monotone convergence also gives the extended identity for arbitrary nonnegative measurable f.

The target was initially introduced as another measure, with absolute continuity as the descent condition for the weight on the source L∞ quotient. If the derivative is meant to be finite almost everywhere, the target needs a corresponding finiteness assumption, for instance σ-finiteness. On a one-point probability space, a target that gives its single point infinite mass is absolutely continuous and can be represented only by the extended derivative +∞. For two σ-finite equivalent measures the derivative is finite and positive almost everywhere. The later faithful semifinite weight discussion has the additional hypotheses it needs.
~~~~

**Scope**  
The text can stay as it is printed: the note spells out a detail or a convention that a reader of the book supplies.

**Attribution**  
Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also found that nothing has to be changed. No human has checked it.

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S123 · [Original passage or record](https://doi.org/10.1007/978-3-662-10451-4)
