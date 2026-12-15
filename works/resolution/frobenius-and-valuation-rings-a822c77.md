# Frobenius and valuation rings

Rankeya Datta and Karen E. Smith

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented

## RES-DS3

**Documented** · missing hypothesis

Appended erratum, Lemma 2.2(b), PDF pp.~30--31, compared with the explicit nontriviality hypothesis in Theorem 0.1, PDF p.~29.

*Version*  
arXiv:1507.06009v3, 29 December 2016, including the appended erratum, PDF pp.~29--32.

**Reading or claim**

~~~~text
For a valuation ring \((V,\mathfrak m,\kappa)\) of characteristic \(p\), if \(\mathfrak m\) is finitely generated the lemma gives \(\dim_{\kappa^p}V/\mathfrak m^{[p]}=p[\kappa:\kappa^p]\). The statement omits the nonzero condition on the maximal ideal.
~~~~

**Correction or proposal**

~~~~text
For \(\mathfrak m=0\) use \([\kappa:\kappa^p]\). For nonzero finitely generated \(\mathfrak m=(u)\), one has \(\mathfrak m^{[p]}=(u^p)\), and multiplication by \(u^i\) identifies \(\kappa\) with each quotient \((u^i)/(u^{i+1})\) for \(0\le i<p\). This proves the formula in that case. Part (a) and Theorem 0.1 are unaffected.
~~~~

**Evidence**

~~~~text
With the trivial valuation on \(V=\mathbf F_p\), the ideal \(\mathfrak m=0\) is finitely generated. Here \(\mathfrak m^{[p]}=0\) and \(\kappa^p=\kappa=V\), so the left side is \(1\) and the proposed right side is \(p\). The successive quotients \(\mathfrak m^i/\mathfrak m^{i+1}\) for \(i\ge1\) vanish.
~~~~

**Scope**  
Used in the resolution argument · cor:c6-abhyankar

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · DS3

**External comparison**  
[Further qualification](https://arxiv.org/pdf/1507.06009v3#page=30) · The local objection concerns Lemma 2.2(b) of the erratum itself when the maximal ideal is zero. It is separate from the corrections to the original paper.

## RES-DS1

**Documented** · false as stated

Theorem 4.3.1, p.~11, invoking Proposition 2.2.1, p.~5. See also Corollary 4.3.2, p.~11, Example 4.4.1, p.~12, and the correction, PDF p.~29.

*Version*  
arXiv:1507.06009v3, 29 December 2016, including the appended erratum, PDF pp.~29--32.

**Reading or claim**

~~~~text
For a valuation ring \(V\) of an \(F\)-finite field \(K\) of characteristic \(p>0\), the text asserts \(F\)-finiteness of \(V\) if and only if \(e(v/v^p)f(v/v^p)=[K:K^p]\). The implication from equality to finiteness is false.
~~~~

**Correction or proposal**

~~~~text
The authors retain finiteness implying equality, with the converse for Noetherian \(V\). In Proposition 2.2.1 the same example has a unique extension from \(K^p\) to \(K\), since \(pv(x)=v(x^p)\), with integral closure \(V\) of \(V^p\). Thus the unrestricted converse there fails as well. In Corollary 4.3.2 the ramification-index alternative fails, whereas full residue degree suffices. Indeed unit lifts of a basis over \(\kappa^p\) give an orthonormal \(K^p\)-basis by normalizing and reducing, hence generate \(V\) over \(V^p\). In the example projection to the constant monomial of the \(p\)-box is a retraction onto \(V^p\), since the box terms have distinct value classes modulo \(p\Gamma\). Thus the false finiteness inference does not preclude splitting.
~~~~

**Evidence**

~~~~text
Use Example 4.4.1 with \(K=k(x,y)\) over a perfect field of characteristic \(p\), assigning monomials values \(i+j\sqrt2\) for \(x^iy^j\). Distinct exponents have distinct values. The least term therefore defines a valuation, and cancellation of equal leading monomials in a value-zero fraction gives residue field \(k\). Its group \(\Gamma=\mathbf Z+\mathbf Z\sqrt2\) gives \(e=p^2\), and \(f=1\), so \(ef=p^2=[K:K^p]\). Arbitrarily small positive values exist by the pigeonhole principle on fractional parts of multiples of \(\sqrt2\). Thus every \(b\ne0\) in the maximal ideal \(\mathfrak m\) is divisible in \(V\) by some \(c^p\) with \(0<pv(c)<v(b)\). Hence \(\mathfrak m^{[p]}=\mathfrak m\). If \(V\) were finite over \(V^p\), it would be free of rank \(p^2\) by Theorem 4.1.1. Its reduction modulo the maximal ideal of \(V^p\) is \(V/\mathfrak m^{[p]}=k\), of dimension one over \(k^p=k\), a contradiction.
~~~~

**Scope**  
Used in the resolution argument · cor:c6-abhyankar

**Attribution**  
Datta and Smith, own erratum. Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · DS1

**External comparison**  
[Author’s errata](https://arxiv.org/pdf/1507.06009v3#page=29) · Datta and Smith retain one implication for valuation rings and restrict the converse.

## RES-DS2

**Documented** · false as stated

Theorem 5.1, p.~14, proof p.~16, corrected by Theorems 0.1 and 1.1 of the appended erratum, PDF pp.~29--31.

*Version*  
arXiv:1507.06009v3, 29 December 2016, including the appended erratum, PDF pp.~29--32.

**Reading or claim**

~~~~text
For \(K\) finitely generated over an \(F\)-finite field \(k\) of characteristic \(p>0\) and a valuation \(v\) trivial on \(k\), the text identifies the Abhyankar condition with \(F\)-finiteness of \(R_v\) and with freeness over \(R_v^p\).
~~~~

**Correction or proposal**

~~~~text
The authors prove that Abhyankar is equivalent to \([\Gamma:p\Gamma][\kappa:\kappa^p]=[K:K^p]\). Ring finiteness and freeness remain equivalent and imply this equality. For a nontrivial valuation in this function field setting the two ring conditions characterize divisorial valuations. Indeed the Abhyankar group is finitely generated of rank \(s\ge1\), so finiteness forces special-fibre dimension \(p^s[\kappa:\kappa^p]\). Lemma 2.2 of the correction forces \(s=1\), hence discreteness and divisoriality. Conversely a divisorial ring is a localization of a finite type algebra over the \(F\)-finite ground field. The trivial valuation has \(R_v=K\).
~~~~

**Evidence**

~~~~text
Take \(K=k(x,y)\) with \(k\) perfect and the values of \(x,y\) equal to \(1,\sqrt2\), respectively. The rational rank is two, the residue transcendence degree zero, and their sum is \(\operatorname{trdeg}_k K=2\). Thus \(v\) is Abhyankar. The small positive values give \(\mathfrak m^{[p]}=\mathfrak m\) as in DS1, so the special fibre has dimension one while the generic fibre has dimension \(p^2\). This rules out freeness and, by Theorem 4.1.1, finiteness.
~~~~

**Scope**  
Used in the resolution argument · cor:c6-abhyankar

**Attribution**  
Datta and Smith, own erratum. Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · DS2

**External comparison**  
[Author’s errata](https://arxiv.org/pdf/1507.06009v3#page=29) · Theorem 0.1 replaces the original characterization. Abhyankar equality alone does not give ring finiteness.
