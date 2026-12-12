# On the algebraicity of generalized power series

Kiran S. Kedlaya

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented

## RES-KD3

**Documented** · false as stated

Corollary 10.3, p.~16, and the coefficient step in Theorem 10.4 on the same page.

*Version*  
arXiv:1508.01836v3, 24 November 2016

**Reading or claim**

~~~~text
For \(F\subseteq F^{\prime}\subseteq F^{\prime\prime}\) and \(x,y\in F^{\prime\prime}\) integral over \(F\) with \(x\in F^{\prime}(y)\), the coefficients \(a_i\in F^{\prime}\) of \(x=\sum_{i=0}^{m-1}a_i y^i\), \(m=[F^{\prime}(y):F^{\prime}]\), are asserted integral over \(F\).
~~~~

**Correction or proposal**

~~~~text
Assume \([F:F^p]\le p\), as for \(F=K(t)\) with \(K\) perfect in Theorem 10.4. The relative algebraic closure \(F_0\) of \(F\) in \(F^{\prime}\) still has this bound by finite degree cancellation and passage to finite lists. Apply the repaired Lemma 10.2 over \(F_0\) to \(F_0(y)\). Then \(x\in F_0(y)\), and the degree stays \(m\) upon extending scalars to \(F^{\prime}\), so uniqueness gives every \(a_i\in F_0\). The coefficient step of Theorem 10.4 stands.
~~~~

**Evidence**

~~~~text
Take independent \(a,b,u\) over \(\mathbf F_p\), \(F=\mathbf F_p(a,b)\), \(A^p=a,\ B^p=b,\ v=A+uB,\ F^{\prime}=F(u,v)\). If \(z\in F^{\prime}\) is algebraic over \(F\), then \(z^p\in F^p(u^p,a+u^p b)\subset F(u^p)\), so \(z^p\in F\). The derivation \(\partial_b-u^p\partial_a\) kills the smaller field. Transcendence of \(u\) forces both partials of \(z^p\) to vanish, so \(z^p\in F^p\) and \(z\in F\). Thus \(B\notin F^{\prime}\) and \([F^{\prime}(B):F^{\prime}]=p\). In \(F^{\prime\prime}=F^{\prime}(B)\), take \(x=A,\ y=B\). Both satisfy monic equations over \(F\). The degree is \(m=p\), so \(A=v-uB\) is the unique expansion and \(a_1=-u\) is transcendental.
~~~~

**Scope**  
Used in the resolution argument · prop:c3-ked-coefficients

**Attribution**

~~~~text
The two-root example is F.-V. Kuhlmann, arXiv:1812.01836v1, Example 2.2, pp.~4--5, crediting Fran\c{c}oise Delon on p.~2. Its application here is by Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).
~~~~

[Source](../../SOURCES.md#src-57ce984312b429) · KD3

## RES-KD1

**Documented** · gap in a proof

Lemma 10.1, p.~15, last sentence of the proof, and the use in Theorem 10.4, p.~16.

*Version*  
arXiv:1508.01836v3, 24 November 2016

**Reading or claim**

~~~~text
For \(H=K((t))\) and \(x\in K((t^{\mathbf Q}))\) separable algebraic over \(H\), the proof invokes Krasner to assert \(H(y(r))=H(x)\) for every sufficiently large \(r\), where \(y(r)=\sum_{i<r}x_it^i\). The lemma itself asks only for containment of \(x\).
~~~~

**Correction or proposal**

~~~~text
Krasner gives \(H(x)\subseteq H(y(r))\) in the separable case. This suffices in Theorem 10.4. First take a sufficiently high Frobenius power separable over \(K(t)\), hence over \(H\), then apply the corrected coefficient argument below and undo Frobenius by Remark 6.6(d), p.~11. The example refutes neither the containment nor the main theorem.
~~~~

**Evidence**

~~~~text
Over algebraically closed \(K\) of characteristic \(p>0\), put \(b=\sum_{j\ge1}t^{-1/p^j}\) and \(x=b/(1-t)\). Then \(b^p-b=t^{-1}\), so \(H(x)=H(b)\) is separable. The support is the disjoint union of the blocks \(n-1/p^j\) for integers \(n\ge0\). For each positive integer \(N\) and \(N-1/p<r<N-1/p^2\), one has \(y(r)=(1+\cdots+t^{N-1})b+t^{N-1/p}\). Equality would put \(t^{-1/p}\) in \(H(b)\), impossible because it is purely inseparable and its valuation excludes it from \(H\).
~~~~

**Scope**  
Used in the resolution argument · prop:c3-pf-critical

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · KD1

## RES-KD2

**Documented** · false as stated

Lemma 10.2(a),(b), pp.~15--16, especially the paragraph taking \\(E\_1=E(x)\\) on p.~16.

*Version*  
arXiv:1508.01836v3, 24 November 2016

**Reading or claim**

~~~~text
If \(F\) is integrally closed in \(F^{\prime}\) and \(E/F\) is finite, then (a) \(E^{\prime}=E\otimes_F F^{\prime}\) is a field and (b) \(E\) is integrally closed in \(E^{\prime}\).
~~~~

**Correction or proposal**

~~~~text
Part (a) holds for simple extensions by descent of the coefficients of monic factors. Both parts hold when \([F:F^p]\le p\). Indeed the separable closure \(S\) is disjoint from \(F^{\prime}\) by the simple case. If \(F\) is imperfect, choose \(c\in F\setminus F^p\). Its root is absent from \(F^{\prime}\) by relative closure and from \(F^{\prime}S\) by separability. Frobenius preserves finite degrees, so every finite separable \(J/F\) has \([J:J^p]=p\) and \(J=J^p(c)\). Hence \(S=S^p(c)\) and the towers adjoining \(c^{1/p^n}\) keep their full degrees over \(F^{\prime}S\). This gives disjointness from \(\overline F\), also immediate for perfect \(F\), and then \(EF^{\prime}\cap\overline F=E\) by extending a basis.
~~~~

**Evidence**

~~~~text
Take independent \(a,b,u\) over \(\mathbf F_p\), \(F=\mathbf F_p(a,b)\), \(A^p=a,\ B^p=b,\ v=A+uB,\ F^{\prime}=F(u,v)\). If \(z\in F^{\prime}\) is algebraic over \(F\), then \(z^p\in F^p(u^p,a+u^p b)\subset F(u^p)\), so \(z^p\in F\). The derivation \(\partial_b-u^p\partial_a\) kills the smaller field. Transcendence of \(u\) forces both partials of \(z^p\) to vanish, so \(z^p\in F^p\) and \(z\in F\). Thus \(B\notin F^{\prime}\) and \([F^{\prime}(B):F^{\prime}]=p\). For (a), \(E=F(A,B)\) has degree \(p^2\), but its tensor maps onto \(F^{\prime}(B)\) since \(A=v-uB\). The kernel is nonzero by dimension. For (b), use \(E=F(B)\). The tensor now is that field, yet contains the integral element \(A\notin E\). The proof requires (a) for \(E_1=E(x)\). Simplicity over \(E\) does not give simplicity over \(F\), as \(x=A\) shows.
~~~~

**Scope**  
Used in the resolution argument · ex:c3-ked-fields

**Attribution**

~~~~text
The two-root example is F.-V. Kuhlmann, arXiv:1812.01836v1, Example 2.2, pp.~4--5, crediting Fran\c{c}oise Delon on p.~2. Its application here is by Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).
~~~~

[Source](../../SOURCES.md#src-57ce984312b429) · KD2
