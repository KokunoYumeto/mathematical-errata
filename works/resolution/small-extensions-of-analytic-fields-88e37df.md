# Small extensions of analytic fields

Michael Temkin

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented

## RES-TM4

**Documented** · misprint

Lemma~3.2.4(ii), p.~10, statement and dominant-term inequality in the proof.

*Version*  
arXiv:2503.17749v1, 22 March 2025

**Reading or claim**

~~~~text
With \(x_a=x-a\), \(r_a=|x_a|\) and \(s_i=|c_{a,i}|\) the printed inequality is \(s_j>\binom ij s_i r_a^{i-j}\) when \(s_j>0\), for \(j<i\) and \(r_a\) close enough to \(r\).
~~~~

**Correction or proposal**

~~~~text
Use \(\left|\binom ij\right|\) in \(k\). This is the coefficient norm of the translated divided derivative, and is one at the indices used in part (iii). For the example it vanishes at \(j=1,i=p\). The dominance argument gives the corrected inequality.
~~~~

**Evidence**

~~~~text
As a real binomial factor this fails in equal characteristic \(p>0\). In the indicated nontrivial immediate setting choose \(0<|c|<r^{p-1}\) and \(f=X^p+cX\). For every centre \(s_1=|c|\) and \(s_p=1\), so \(s_1>p r_a^{p-1}\) is impossible. Such fields exist, for instance use \(k=\widehat{\overline{\mathbf F_p((u))}}\) and a decreasing sequence of closed discs of radii decreasing strictly to \(r>0\) with empty intersection. Choose centres successively to exclude the next member of a countable dense set, possible by the infinite residue field. An intersection would contain a ball of radius \(r\). The limit of the disc Gauss norms on \(k(X)\) gives a proper immediate extension after completion, since every finite list of linear factors has roots eventually outside the discs, and then evaluation at the centre approximates their products and quotients to strictly smaller error than their norm.
~~~~

**Scope**  
Used in the resolution argument · prop:research-endpoint-translation

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · TM4

## RES-TM5

**Documented** · misprint

Lemma~3.2.4, p.~10, proof of (i), formulas defining and translating \\(\\partial^j\\) in (ii), and proof of (iii).

*Version*  
arXiv:2503.17749v1, 22 March 2025

**Reading or claim**

~~~~text
The proof refers to the valuation of \(K\), writes \(c_j\) in each summand of the divided derivative, starts the translated sum at \(i=i\), names the auxiliary Gauss radius \(r\), and ends with \(r_f(k)\). It calls the excluded indices those that are not a \(p\)-th power.
~~~~

**Correction or proposal**

~~~~text
Use the valuation on \(k(x)\) from \(L\), the formula \(\partial^j f=\sum_{i=j}^d\binom ij c_i X^{i-j}\) and its translation with \(c_{a,i}\) and \(x_a\). Use Gauss radius \(r_a\) as in the display and \(r_k(f)\) throughout. For \(i\) outside the powers of \(p\), take \(j=p^n\) from the indicated factorization. The binomial coefficient is a unit by reduction modulo \(p\). The strict dominance in (iii) follows for nonconstant \(f\).
~~~~

**Evidence**

~~~~text
The simple field in the lemma is \(L=\widehat{k(x)}\), and its disc centred at \(a\) has radius \(r_a\). For \(f=X\), the printed derivative at \(j=0\) using \(c_0\) instead of \(c_i\) would be zero. The factorization \(i=p^n m\), \(m>1\), \(p\nmid m\), excludes powers of \(p\), including \(1\), rather than perfect \(p\)-th powers. For example \(i=p\) is itself a power of \(p\).
~~~~

**Scope**  
Used in the resolution argument · prop:research-endpoint-translation

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · TM5

## RES-TM6

**Documented** · missing hypothesis

Section 3.2.3 and Lemma~3.2.4(iii)--(iv), pp.~10--11.

*Version*  
arXiv:2503.17749v1, 22 March 2025

**Reading or claim**

~~~~text
The setup takes any \(f\in k[x]\) of degree \(d\). The degree formula \([L:\widehat{k(f)}]=p^N\) uses the largest positive maximizing index \(p^N\) of the distance formula.
~~~~

**Correction or proposal**

~~~~text
Take \(x\notin k\) as implicit in the unattained distance and assume \(d>0\) for the positive-index conclusions and degree formula. For constants the distance alone is zero. The degree argument on p.~11 concerns the nonconstant case.
~~~~

**Evidence**

~~~~text
Take \(f=1\) in a proper simple immediate extension of the stated kind. There is no positive index in the polynomial and \(r_k(f)=0\). Also \(\widehat{k(f)}=k\), whereas \(x\notin k\) is transcendental because \(k\) is algebraically closed.
~~~~

**Scope**  
Used in the resolution argument · prop:research-endpoint-translation

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · TM6
