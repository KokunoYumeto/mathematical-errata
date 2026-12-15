# Nonarchimedean geometry of Witt vectors

Kiran S. Kedlaya

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

10 documented

## RES-KWT1

**Documented** · misprint

Corollary 5.8, p. 25, final line of proof.

*Version*  
arXiv:1004.0466v5, 15 February 2012

**Reading or claim**

~~~~text
The approximation for each \(i\in\{0,\ldots,j\}\) uses \(x_j,y_j\).
~~~~

**Correction or proposal**

~~~~text
Choose \(x_i\) with \(\lambda(\alpha)(y_i-x_i)<\epsilon\), approximating closely enough to preserve the strict digit inequality when \(y_i\ne0\), and taking zero at zero.
~~~~

**Evidence**

~~~~text
For \(j>0\) this gives no condition on lower coefficients. The sum in the statement uses each \(x_i\).
~~~~

**Scope**  
Used in the resolution argument · prop:c3-witt-norm

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · KWT1

## RES-KWT5

**Documented** · misprint

Definition 6.2, p. 28, immediately after the convex hull display.

*Version*  
arXiv:1004.0466v5, 15 February 2012

**Reading or claim**

~~~~text
The slope cutoff discards slopes less than \((\log p)^{-1}\).
~~~~

**Correction or proposal**

~~~~text
Read \(-(\log p)^{-1}\) in the cutoff.
~~~~

**Evidence**

~~~~text
This discards the very interval \([-(\log p)^{-1},0)\) used in the next sentence. For \(\alpha(a)=p^{-1}\), the segment of \([a]+p\) has slope \(-1/\log p\).
~~~~

**Scope**  
Used in the resolution argument · lem:c3-witt-normal

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · KWT5

## RES-KWT11

**Documented** · misprint

Lemma 4.1, proof p. 20, first display, line with the maximum over \\(j\\).

*Version*  
arXiv:1004.0466v5, 15 February 2012

**Reading or claim**

~~~~text
The subscript on the Witt polynomial inside the maximum is \(i\), although \(j\) is the summation index on the preceding line.
~~~~

**Correction or proposal**

~~~~text
Read \(\bar z_j\) in \(\alpha(\bar z_j^{p^i})^{p^{-i-j}}\).
~~~~

**Evidence**

~~~~text
For \(\bar x=1,\bar y=0,i=1\), the polynomial \(\bar z_1\) gives zero while the actual norm of \(p[1]\) is \(p^{-1}\).
~~~~

**Scope**  
Used in the resolution argument · prop:c3-witt-norm

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · KWT11

## RES-KW3

**Documented** · false as stated

Lemma 5.10, p. 25, final pair comparison.

*Version*  
arXiv:1004.0466v5, 15 February 2012, and author’s errata updated 5 December 2015

**Reading or claim**

~~~~text
For presentations with \(xy\ne0\) only finitely many \(t\in[0,1]\) fail to give a unique pair maximizing \((t/p)^{j+k}\lambda(\alpha)(x_jy_k)\).
~~~~

**Correction or proposal**

~~~~text
Compare distinct total degrees after taking a maximum within each degree. Finitely many degrees compete by the tail bound, and unequal powers meet at most once for \(t>0\). This does not separate the pairs. Use the first maximal coefficient for Theorem 5.11(a,b).
~~~~

**Evidence**

~~~~text
Take the trivially normed perfect ring \(R=\mathbb F_p\times\mathbb F_p\), complete with power-multiplicative norm, \(\pi=p\), and complementary coordinate idempotents \(e,f\) in \(W(R)=\mathbb Z_p\times\mathbb Z_p\). For \(x=e+\pi f,\ y=f+\pi e\) the product is \(p\ne0\). Only the pairs \((0,1),(1,0)\) have nonzero products, both of norm one and degree one. They tie for every \(0<t\le1\).
~~~~

**Scope**  
Used in the resolution argument · prop:c3-witt-norm

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · KW3

## RES-KWT2

**Documented** · misprint

Lemma 5.13, p. 27, proof, paragraph treating the strict inequality.

*Version*  
arXiv:1004.0466v5, 15 February 2012

**Reading or claim**

~~~~text
The quantity \(H(\alpha,u,1)(p-[u^\prime])\) is identified with \(t/p\) for \(t\) near one.
~~~~

**Correction or proposal**

~~~~text
Replace the last argument \(1\) on that line by \(t\). The preceding strict estimate leaves \(p-[u]\) dominant for \(t\) close enough to one.
~~~~

**Evidence**

~~~~text
The left hand side is independent of \(t\). For \(u=u^\prime=0\) it is \(1/p\).
~~~~

**Scope**  
Used in the resolution argument · prop:c3-witt-norm

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · KWT2

## RES-KW1

**Documented** · gap in a proof

Lemma 5.5, p. 24, last sentence of proof. Errata, p. 2, additional corrections.

*Version*  
arXiv:1004.0466v5, 15 February 2012, and author’s errata updated 5 December 2015

**Reading or claim**

~~~~text
For \(N=\infty\) the sum of \(p^{-1}w(x_i-[x_{i0}])\) converges in the \((p,[\bar\pi])\)-adic topology.
~~~~

**Correction or proposal**

~~~~text
Use componentwise convergence as in the errata. Each fixed initial segment tends to zero and sums converge by completeness and the nonarchimedean digit bounds. Continuity gives \(x=\pi z\), so Lemma 5.5 still gives a stable representative.
~~~~

**Evidence**

~~~~text
The induction bounds every digit of this quotient in \(\alpha\) by \(\alpha(\bar\pi)^i\), since the shift removes the constant digit and \(w\) has integral digits. That estimate alone gives no divisibility by \(\bar\pi\) even in degree zero. In the completion of the perfection of \(\mathbb F_p[u,v]\) for the total degree norm with \(\alpha(u)=\alpha(v)=1/p\), take \(\bar\pi=u\). The elements \(v^i\) satisfy that estimate and survive modulo \(u\), as specialization shows. This tests the inference from the estimate.
~~~~

**Scope**  
Used in the resolution argument · prop:c3-witt-norm

**Attribution**  
Author’s errata, with no separate reporter named for this item Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · KW1

**External comparison**  
[Author’s errata](https://kskedlaya.org/papers/witt-errata.pdf#page=2) · Kedlaya gives componentwise convergence in Lemma 5.5. Compared with the archived 5 December 2015 copy. The live endpoint returned HTTP 406.

## RES-KWT9

**Documented** · misprint

Lemma 6.6(a), p. 29, proof, sentence defining the valuation ring of the completed residue field.

*Version*  
arXiv:1004.0466v5, 15 February 2012

**Reading or claim**

~~~~text
The element \(u\) is called the image of \([\bar T]\) in \(\mathfrak o_0\).
~~~~

**Correction or proposal**

~~~~text
Take \(u\) to be the image of \(\bar T\), or explicitly reduce the Witt vector first. The Teichm\"{u}ller lift \([u]\) is then taken in \(W(\mathfrak o_0)\).
~~~~

**Evidence**

~~~~text
The map defining \(\mathcal H(\alpha_0)\) is on the characteristic \(p\) polynomial perfection. The bracketed lift belongs to the Witt ring.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-witt-normal

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · KWT9

## RES-KW5

**Documented** · misprint

Lemma~3.4, p.~17, labels of the last two items and their references in the final paragraph of the proof.

*Version*  
arXiv:1004.0466v5, 15 February 2012

**Reading or claim**

~~~~text
The statement labels the Teichm\"uller lift, its multiplicativity and the unique digit expansion (a), (c), (d), respectively. The proof calls its last two steps (b) and (c).
~~~~

**Correction or proposal**

~~~~text
Keep the statement labels and replace (b), (c) in the last proof paragraph by (c), (d). For the expansion, repeatedly take the residue, subtract its Teichm\"uller lift and divide by \(p\). Regularity of \(p\) makes each quotient unique, and \(p\)-adic completeness and separation give existence and uniqueness of the sum. The lemma stands.
~~~~

**Evidence**

~~~~text
There is no item (b). The first of those steps proves multiplicativity by uniqueness of the lift admitting all \(p\)-power roots, which is (c) in the statement. The second gives the expansion, which is (d).
~~~~

**Scope**  
Used in the resolution argument · thm:c3-disc-unique

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · KW5

## RES-KW4

**Documented** · false as stated

Theorem 5.11, p. 26, display (5.11.1). Errata, p. 1, passage from the monomial case to the general case.

*Version*  
arXiv:1004.0466v5, 15 February 2012, and author’s errata updated 5 December 2015

**Reading or claim**

~~~~text
For stable presentations, \(H(\alpha,\pi,t)(xy)\ge\max_{j,k}(t/p)^{j+k}\lambda(\alpha)(x_jy_k)\). The errata apply the stable monomial calculation to the maximizing product.
~~~~

**Correction or proposal**

~~~~text
For powers, let \(j\) be the first maximal index. In degree \(nj\) all terms other than \(x_j^n\) have a factor of index below \(j\), hence smaller weighted norm. The same holds in lower degrees. Powers of a stable coefficient are stable by power-multiplicativity. For a multiplicative ground norm the argument works also with two different factors. This gives Theorem 5.11(a,b) without the false estimate.
~~~~

**Evidence**

~~~~text
In the ring of KW3 take the single coefficients \(x_0=e+pf,\ y_0=f\). They are stable since the leading terms have norm one and later weighted terms are smaller. The unique nonzero product \(pf\) has norm \(1/p\) and zero constant digit. The presentation \(Tf\) with \(T=\pi\) costs \(t/p<1/p\) for \(0\le t<1\). The maximizing product need not be stable.
~~~~

**Scope**  
Used in the resolution argument · prop:c3-witt-norm

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · KW4

**External comparison**  
[Further qualification](https://kskedlaya.org/papers/witt-errata.pdf#page=1) · The local calculation concerns the passage from one monomial to the general case in the proposed repair. Compared with the archived 5 December 2015 copy. The live endpoint returned HTTP 406.

## RES-KW2

**Documented** · gap in a proof

Theorem 5.11, p. 26, first paragraph of proof, inequality following (5.11.2). Errata, pp. 1–2.

*Version*  
arXiv:1004.0466v5, 15 February 2012, and author’s errata updated 5 December 2015

**Reading or claim**

~~~~text
The strict comparison in (5.11.2) persists after measuring the products with the powers of \(\pi\) by \(\lambda(\alpha^s)\).
~~~~

**Correction or proposal**

~~~~text
As in the errata for a stable monomial, carry by division up to the first maximal degree. An earlier term gains at most the factor \(t\le1\) in weighted norm. A smaller perturbation of the stable coefficient cannot belong to \((\pi)\). For the general case use the power argument in KW4. Parts (a) and (b) hold.
~~~~

**Evidence**

~~~~text
The rescaling would use \(\lambda(\alpha^s)(\pi)=1/p\). In the completed perfection of \(\mathbb F_p[[u]]\) with \(\alpha(u)=1/p\), take \(\pi=[u]+p\). For \(0<s<1\) the constant digit has norm \(p^{-s}>p^{-1}\). Different degrees pick up different factors, so the step does not follow.
~~~~

**Scope**  
Used in the resolution argument · prop:c3-witt-norm

**Attribution**  
Lizao Ye, as credited by Kedlaya Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · KW2

**External comparison**  
[Author’s errata](https://kskedlaya.org/papers/witt-errata.pdf#page=1) · The proof of Theorem 5.11 uses an unjustified rescaling. Kedlaya credits Lizao Ye. Compared with the archived 5 December 2015 copy. The live endpoint returned HTTP 406.
