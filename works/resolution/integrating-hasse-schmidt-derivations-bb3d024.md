# Integrating Hasse--Schmidt derivations

Daniel Hoffmann and Piotr Kowalski

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

6 documented

## RES-HK2

**Documented** · missing hypothesis

Corollary 3.17, p.~13, compared with Definition 2.8, pp.~4--5, and Lemma 3.13.

*Version*  
arXiv:1212.5788v3, 30 April 2014

**Reading or claim**

~~~~text
For an \(f\)-iterative truncated derivation on \(R\), if \(\partial_{p^k}(r)=0\) for every \(0\le k<m\), the conclusion is written for any \(n<q=p^m\). Under the indexing of Definition 2.8 this includes zero.
~~~~

**Correction or proposal**

~~~~text
Restrict the conclusion to \(0<n<q\). If \(n\) is a power of \(p\), use the hypothesis. Otherwise select a nonzero digit position \(k\) and write \(n=p^k+\ell\) with \(\ell>0\). Lemma 3.13 expresses \(\partial_{\ell}\partial_{p^k}\) as \(\binom{n}{p^k}\partial_n\) plus a linear combination of positive lower orders. On \(r\) the left side vanishes and those lower orders vanish by induction. The indicated digit makes the binomial invertible. This is the positive-order assertion used in the article.
~~~~

**Evidence**

~~~~text
Use \(R=k=\mathbf F_p\) and the trivial truncated additive action, with \(\partial_0=\mathrm{id}\) and \(\partial_i=0\) for \(0<i<q\). The hypotheses hold for \(r=1\), while \(\partial_0(1)=1\).
~~~~

**Scope**  
Used in the resolution argument · thm:c3-formal-curve

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · HK2

## RES-HKJ1

**Documented** · misprint

Page~4 just before Lemma~2.6.

*Version*  
arXiv:1212.5788v3, 30 April 2014, doi:10.1016/j.jpaa.2014.05.024

**Reading or claim**

~~~~text
The parenthetical explanation of the direction of morphisms ends in an unresolved section reference.
~~~~

**Correction or proposal**

~~~~text
Delete that pointer and specify the complete coordinate Hopf algebras \(k[[X]]\), with continuous morphisms. Pullback substitutes the series for the coordinate.
~~~~

**Evidence**

~~~~text
The section pointer in the preprint has two question marks in place of its number. The substitution of variables in the lemma determines the direction of the morphism.
~~~~

**Scope**  
Used in the resolution argument · thm:c806-theta-metric

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · HKJ1

## RES-HKJ2

**Documented** · misprint

Page~5, first paragraph following the display defining the truncated substitution, compared with Definitions~2.1 and~2.8.

*Version*  
arXiv:1212.5788v3, 30 April 2014, doi:10.1016/j.jpaa.2014.05.024

**Reading or claim**

~~~~text
The second equivalence calls the finite input an HS-derivation over \(k\).
~~~~

**Correction or proposal**

~~~~text
Read an \(m\)-truncated HS-derivation over \(k\). The product identities are exactly the coefficients below \(p^m\).
~~~~

**Evidence**

~~~~text
The maps are indexed by \(0\le n<p^m\) only. Definition~2.1 uses every nonnegative index and Definition~2.8 is the finite version.
~~~~

**Scope**  
Used in the resolution argument · thm:c806-theta-metric

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · HKJ2

## RES-HK1

**Documented** · misprint

Proposition 4.5, pp.~16--17, proof on p.~17, just after \\((\*\*)\\).

*Version*  
arXiv:1212.5788v3, 30 April 2014

**Reading or claim**

~~~~text
For a truncated additive derivation on the field \(K\) with \(\partial_1\ne0\), the induction from \(m\) to \(m+1\) takes \(z=y-x\) and claims \(\partial_1(z)=1\).
~~~~

**Correction or proposal**

~~~~text
Take \(z=x-y\). The first derivative is now \(1\), orders \(2\) through \(p^m-1\) vanish as before, and the matching derivatives at \(p^m\) cancel. For \(1\le j<p\), \(0\le i<p^m\), \(\partial_i\partial_{p^m}^{\,\circ j}\) is \(j!\partial_{jp^m+i}\) by addition without carries. Since \(j!\) is a unit, all higher orders below \(p^{m+1}\) vanish on \(z\). Proposition 4.5 stands.
~~~~

**Evidence**

~~~~text
By \((*)\), \(\partial_1(x)=1\). The element \(y\) lies in the constant field \(C^{\prime}\) of the truncation below \(p^m\), so \(\partial_1(y)=0\). Thus \(\partial_1(y-x)=-1\), different from \(1\) for odd \(p\).
~~~~

**Scope**  
Used in the resolution argument · lem:c3-formal-kernel

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · HK1

## RES-HK4

**Documented** · false as stated

Remark 2.10(1), p.~5, first equivalence, with the truncated rings defined on p.~4

*Version*  
arXiv:1212.5788v3, 30 April 2014

**Reading or claim**

~~~~text
In \(k[v,w]=k[X,Y]/(X^{p^m},Y^{p^m})\) the two unit equations \(f(v,0)=v=f(0,v)\) are said to be equivalent to membership in \((v,w)\).
~~~~

**Correction or proposal**

~~~~text
The unit equations imply membership in \((v,w)\), which is equivalent to \(f^{p^m}=0\) by Frobenius and the absence of nilpotents in the coefficient field. This suffices to define the evaluation map. The equations themselves amount to \(f-v-w\in(vw)\). For the additive law used here they hold directly.
~~~~

**Evidence**

~~~~text
Take \(m=1\) and \(f(v,w)=v\). It lies in \((v,w)\), satisfies \(f^p=0\) and is even associative, but \(f(0,v)=0\ne v\). If symmetry is desired, \(f=0\) also violates the equivalence.
~~~~

**Scope**  
Used in the resolution argument · thm:c3-formal-curve

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · HK4

## RES-HK3

**Documented** · misprint

Remark~3.14(2), p.~12, first display and the induction range in the next sentence, compared with Lemma~3.13 and the proof of Lemma~3.16 on p.~13.

*Version*  
arXiv:1212.5788v3, 30 April 2014

**Reading or claim**

~~~~text
The remark writes \(\partial_1\circ\partial_1=\partial_2+\alpha\partial_1\) for a truncated iterative derivation, for some \(\alpha\in k\). The following induction is stated for \(0<n<p-1\) before drawing a conclusion about the kernels through \(p-1\).
~~~~

**Correction or proposal**

~~~~text
For \(q=p^m>2\) use \(\partial_1\circ\partial_1=2\partial_2+\alpha\partial_1\), by the coefficient of \(XY\) in the iterative identity as in Lemma~3.13. If \(q=2\) the term of index two is absent and the kernel conclusion is immediate. For \(2\le n\le p-1\), Lemma~3.13 with indices \(1,n-1\) has leading coefficient \(n\), which is invertible. This proves the claimed kernel equality including the last index. Lemmas~3.13 and 3.16 stand.
~~~~

**Evidence**

~~~~text
Use \(R=\mathbf F_3[t]\) with the additive translation \(t\mapsto t+X\) truncated modulo \(X^3\). This is iterative by additivity in both variables and \((X+Y)^3=X^3+Y^3\). Applying the formula to \(t\) forces \(\alpha=0\). On \(t^2\) the two sides are then \(2\) and \(1\). Thus the missing factor cannot be absorbed into \(\alpha\).
~~~~

**Scope**  
Used in the resolution argument · lem:outer-toric-coefficients

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · HK3
