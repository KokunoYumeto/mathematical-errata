# Key polynomials and minimal pairs

Josnei Novacoski

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## RES-NOV1

**Documented** · missing hypothesis

Theorem~1.1, pp.~2--3, second equivalence. Compare (1) on p.~2 and the paragraph beginning the second part of the proof, p.~9.

*Version*  
arXiv:1711.04296v2, 14 June 2018

**Reading or claim**

~~~~text
For \(Q\) monic irreducible and \(a\) an optimizing root, the second equivalence identifies \((a,\delta(Q))\) being a minimal pair of definition with \(\nu=\nu_Q\). It needs the minimal-pair or key-polynomial condition of the first equivalence retained in this second part.
~~~~

**Correction or proposal**

~~~~text
Assume \(Q\) is a key polynomial in the terminology of that paper, equivalently that the pair is minimal. For finite \(\delta=\delta(Q)\) let \(w=v_{a,\delta}\) be the monomial valuation. Factoring shows \(w=\mu\) on \(Q\) and on nonzero polynomials of smaller degree over the ground field. On the latter only the constant term about \(a\) minimizes. For the expansion in powers of \(Q\), the greatest minimizing indices of the summands are distinct multiples of the positive index for \(Q\). Hence \(w|_{K[x]}=\nu_Q\). This equals \(\nu\) precisely if \(\mu(x-b)\le\delta\) for all algebraic \(b\), by factoring and testing the minimal polynomial of a violating \(b\). At infinite value use evaluation at \(a\). See also Nart, Novacoski and Peruginelli, arXiv:2404.08357v2, Lemma~2.8 and Theorem~2.10, pp.~6--7, which retain minimality.
~~~~

**Evidence**

~~~~text
Take the ordinary Gauss valuation \(\nu\) over \(\mathbf Q_3\) and its Gauss extension \(\mu\) to the algebraic closure. For \(Q=x^2+1\), irreducible by reduction modulo \(3\), either root \(a\) gives \(\mu(x-a)=\delta(Q)=0\). The closed ball contains \(0\) of degree one, whereas \(a\) has degree two. Yet \(\nu=\nu_Q\). For any nonzero expansion \(\sum_i f_i Q^i\) with \(\deg f_i<2\), scale so the minimum coefficient valuation of the \(f_i\) is zero. The last term surviving reduction, of index \(i\), has degree at least \(2i\) and every earlier term has degree below \(2i\). Thus reduction is nonzero, giving equality after undoing the scaling. The proof on p.~9 addresses maximality of the value, which does not establish minimal degree.
~~~~

**Scope**  
Used in the resolution argument · lem:c7-disc-degree

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · NOV1
