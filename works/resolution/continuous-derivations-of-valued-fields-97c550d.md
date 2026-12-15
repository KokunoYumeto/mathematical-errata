# Continuous derivations of valued fields

Marius van der Put

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented

## RES-SL17

**Documented** · missing hypothesis

Definitions preceding Proposition~7.3, p.~107, with the convention on p.~73.

*Version*  
Bull.\\ Soc.\\ Math.\\ France 101 (1973), 71--112, Numdam

**Reading or claim**

~~~~text
The set of monomials \(M\) allows \(i_1,\ldots,i_n\in I\), with each exponent less than \(p\), without stating the convention on repetitions.
~~~~

**Correction or proposal**

~~~~text
Use the family indexed by finitely supported exponent vectors with a single digit in \(\{0,\ldots,p-1\}\) per coordinate, including the zero vector, and require nonzero coordinates. This resolves the convention. The separate issue with constants in Proposition~7.3 remains.
~~~~

**Evidence**

~~~~text
On a literal reading, for \(K=\mathbf F_p\), \(L=\mathbf F_p((x))\) and \(A=\{x\}\), repetition puts \(x^p\) and \(1\) in \(M\), dependent over \(L^p\). Conversely if one forgets indices and retains only the image set, \(A=\{1\}\) yields \(M=\{1\}\) despite the vanishing logarithmic differential.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-d05-pbasis

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · SL17

## RES-VP1

**Documented** · false as stated

Proposition 7.3(1),(2), p.~107, with norm conventions on pp.~73 and 107.

*Version*  
Bull.\\ Soc.\\ Math.\\ France 101 (1973), 71--112, doi:10.24033/bsmf.1752

**Reading or claim**

~~~~text
For complete valued fields \(L/K\) of characteristic \(p>0\) and \(0<\alpha\le1\), the \(\alpha\)-orthonormality of \(d^b_{L/K}x_i/x_i\) is asserted equivalent to \(\alpha\)-\(p\)-freeness of \((x_i)\), also for bases. The reverse direction requires \(\left|\sum a_J x^J\right|\ge\alpha\max|a_J x^J|\) over \(K^+=\overline{KL^p}\) for finite sums with \(0\le J_i<p\).
~~~~

**Correction or proposal**

~~~~text
The forward implications stand. In reverse on \(n\) variables the sharp monomial constant is \(\alpha^{n(p-1)}\). Write \(dz=\sum D_i(z)d\log x_i\) on their field over \(K^+\). The lower differential bound gives well-defined derivations of norm at most \(\alpha^{-1}\) with \(D_i(x^J)=J_i x^J\). The projector \(\prod_i\prod_{b\in\mathbf F_p\setminus\{J_i\}}(D_i-b)/(J_i-b)\) has norm at most \(\alpha^{-n(p-1)}\). This recovers each term. Density for a differential basis follows on the monomial side by Theorem 7.2 applied over the closed generated field. At \(\alpha=1\) the bound is uniform. This finding concerns only (1),(2).
~~~~

**Evidence**

~~~~text
Complete \(\mathbf F_p(u_i:i\in I)\) for the Gauss norm with all \(|u_i|=r\in(0,1)\). Take this as \(L\), put \(K=L^p\), and set \(x_i=1+u_i\), of norm one. The Euler derivations \(u_i\partial_{u_i}\) are contractive on polynomials, hence by the quotient rule and continuity on \(L\), and vanish on \(K\). Applied to \(\sum b_j\,d\log x_j\) they give \(b_i u_i/x_i\). Since \(\|du_i\|\le r\), the differential norm is exactly \(r\max|b_i|\). These differentials have dense span by differentiation of rational functions. Yet \(\prod_{i=1}^n(x_i-1)^{p-1}\) has maximum term norm one and norm \(r^{n(p-1)}\). This violates the converse at \(\alpha=r\) when \(n(p-1)>1\), even for bases. With infinitely many variables every uniform positive lower bound fails.
~~~~

**Scope**  
Used in the resolution argument · prop:c3-pbase-constant

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · VP1

## RES-VP2

**Documented** · misprint

Theorem 2.2, pp.~79--80. Compare the definition of \\(da\\), the construction of \\(\\beta\\) at the foot of p.~79 and the inverse identity atop p.~80.

*Version*  
Bull.\\ Soc.\\ Math.\\ France 101 (1973), 71--112, doi:10.24033/bsmf.1752

**Reading or claim**

~~~~text
For the convention \(da=a\otimes1-1\otimes a\) modulo the closed square of the multiplication kernel, the proof uses \(h(a\otimes b)=aD(b)\) to construct the inverse to evaluation on \(da\).
~~~~

**Correction or proposal**

~~~~text
Use \(h(a\otimes b)=bD(a)\). If \(m\) denotes multiplication, Leibniz gives \(h(uv)=m(u)h(v)+m(v)h(u)\), so \(h\) kills the square of \(\ker m\). Its norm is at most \(\|D\|\), so it kills the closed square as well. Now \(h(da)=D(a)\), and the spanning property of the differentials gives the desired inverse by continuity. The theorem stands.
~~~~

**Evidence**

~~~~text
One obtains \(h(da)=aD(1)-D(a)=-D(a)\). For example \(D=t\partial_t\) on \(\mathbf F_3((t))\) is bounded and \(D(t)=t\ne-t\), so the claimed inverse identity can fail.
~~~~

**Scope**  
Used in the resolution argument · prop:c3-pbase-constant

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · VP2
