# The flow of weights on factors of type III

Alain Connes; Masamichi Takesaki

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## OA-S143

**Documented** · a step in a proof

Chapter II, § 5, Lemma II.5.3 and its proof, with the errata of 1978, p. 515, last display; p. 516, last two displays; errata, Tohoku Math. J. 30 (1978), p. 654, lines for p. 516

*Version*  
1977

**Reading or claim**

~~~~text
p. 516, with \((Tg)(p,q)=\mathrm e^{-p}g(p,q-p)\): \([(1-T)g_n](p,q)=f(p,q)-\mathrm e^{-(n+1)p}f(p,q+(n+1)p)\) for \(p\le0\). The errata replace \(\mathrm e^{-p}\) by \(\mathrm e^p\) in \(T\) and the definition of \(g_n\) by the single sum \(g_n(p,q)=\sum_{k=0}^n\mathrm e^{kp}f(p,q-kp)\) with \([(1-T)g_n](p,q)=f(p,q)-\mathrm e^{(n+1)p}f(p,q-(n+1)p)\).
~~~~

**Correction or proposal**

~~~~text
With \((Tg)(p,q)=\mathrm e^pg(p,q-p)\), as in the errata, keep the two cases of p. 516: \[g_n(p,q)=\begin{cases}\displaystyle\sum_{k=0}^n\mathrm e^{kp}f(p,q-kp),&p\le0,\\[2ex]\displaystyle-\sum_{k=0}^n\mathrm e^{-(k+1)p}f(p,q+(k+1)p),&p>0,\end{cases}\] \[[(1-T)g_n](p,q)=\begin{cases}f(p,q)-\mathrm e^{(n+1)p}f(p,q-(n+1)p),&p\le0,\\f(p,q)-\mathrm e^{-(n+1)p}f(p,q+(n+1)p),&p>0.\end{cases}\] In the hypothesis of the lemma (p. 515) \(H(p,s)\) and \(H(q,s)\) are to be interchanged.
~~~~

**Evidence**

~~~~text
For the \(T\) of 1977 and \(p<0\), \(g_n=-\sum_{k=1}^{n+1}T^{-k}f\) gives \((1-T)g_n=f-T^{-(n+1)}f\) with \(T^{-(n+1)}f(p,q)=\mathrm e^{(n+1)p}f(p,q+(n+1)p)\): the exponent there is \((n+1)p\), and the argument is then complete for that \(T\). For the \(T\) of the errata the forward sum converges only on \(p<0\): if \(f(p_0,q_0)\ne0\) with \(p_0>0\), the remainder has the supremum at least \(\mathrm e^{(n+1)p_0}|f(p_0,q_0)|\), so “\((1-T)g_n\to f\) in \(\mathfrak S(\mathbf R^2)\)” needs the inverse powers on \(p>0\). With the two cases the remainder and its derivatives are bounded by a power of \(n\) times \(\mathrm e^{-(n+1)\varepsilon}\) when \(\mathrm{supp}f\subset\{|p|\ge\varepsilon\}\). The hypothesis with \(H(q,s)\) on the left and \(H(p,s)\) on the right is what Lemma 5.2(b) supplies and what \(\tilde H_1\), \(\tilde H_2\) on p. 516 use.
~~~~

**Scope**  
Lemma 5.3 and Theorem 5.1 stand. The same place in Volume II is Lemma XII.1.9, p. 375.

**Attribution**  
Compared with the printed page on 23 December 2026 by a second run of Anthropic Claude Opus 5.6 at effort max, which also wrote the text of this record anew. No human has checked it.

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S143 · [Original passage or record](https://github.com/KokunoYumeto/mathematical-errata/blob/main/documents/takesaki-theory-of-operator-algebras/takesaki_notes.pdf)
