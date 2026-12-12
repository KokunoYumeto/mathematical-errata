# \\(p\\)-bases and differential operators on varieties defined over a non-perfect field

Carlos Abad

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented

## RES-AB1

**Documented** · false as stated

Corollary 6.5(ii), p.~15, and the justification of pointwise finiteness in (iii).

*Version*  
arXiv:1801.08458v1, 25 January 2018. This finding concerns that preprint alone. The J. Algebra 523 (2019), 217--240 version was not checked.

**Reading or claim**

~~~~text
For a reduced ring \(A\) containing \(\mathbf F_p\) with absolute \(p\)-basis \(B\), each \(f\in A\) has only finitely many \(\beta\in\mathbf N^{\oplus B}\) with \(D_A^{[B;\beta]}(f)\ne0\).
~~~~

**Correction or proposal**

~~~~text
Fix the order \(n\) and require \(|\beta|\le n\). A single \(q>n\) suffices. Iteration of the basis expansion using injectivity of Frobenius writes \(f\) as a finite sum of \(q\)-box monomials over \(A^q\), even when \(B\) is infinite. Only the variables in those monomials contribute through order \(n\). This proves the finiteness needed for (iii). Its decomposition holds with the binomial coefficients of (iii), as explained in AB2. Proposition 6.3 and the composition rule in (i) stand.
~~~~

**Evidence**

~~~~text
Take \(A=\mathbf F_p[t,t^{-1}]\), \(B=\{t\}\). Grouping Laurent exponents modulo \(p\) proves the basis property. For every \(i\ge0\) choose \(q=p^e>i\). Then \(t^{-1}=(t^{-1})^q t^{q-1}\), and the operator of Proposition 6.3 has value \(\binom{q-1}{i}t^{-1-i}=(-1)^i t^{-1-i}\ne0\) on \(t^{-1}\). The coefficient identity follows by dividing \(1+H^q\) by \(1+H\).
~~~~

**Scope**  
Used in the resolution argument · prop:c7-absolute-saturation

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · AB1

## RES-AB2

**Documented** · gap in a proof

Proposition 7.2, p.~16, last display in the proof of the converse, compared with Corollary 6.5(iii), p.~15.

*Version*  
arXiv:1801.08458v1, 25 January 2018. This finding concerns that preprint alone. The J. Algebra 523 (2019), 217--240 version was not checked.

**Reading or claim**

~~~~text
For \(\nu_{\mathfrak q}(f)=n<N\) and a differential operator \(\Delta^*\) of order at most \(n\) in the completion taking \(f\) to a unit, the display uses \(\Delta(B^{\beta_i})\) as coefficients of \(D_A^{[B;\beta_i]}(f)\) in \((\Delta^*\circ\iota)(f)\). No auxiliary transform \(\Delta\) is defined there. The formula fails for the restricted operator \(\Delta=\Delta^*\circ\iota\).
~~~~

**Correction or proposal**

~~~~text
Use \(c_\beta=\sum_{\gamma\le\beta}(-1)^{|\gamma|}\binom{\beta}{\gamma}B^\gamma\Delta(B^{\beta-\gamma})\). These are the iterated commutators with multiplication by basis entries evaluated at \(1\). They vanish above order \(n\). Binomial inversion gives \(\Delta(f)=\sum_{|\beta|\le n}c_\beta D_A^{[B;\beta]}(f)\) on basis monomials and hence on \(A\), since the \(q\)-fold commutator is commutation with a \(q\)-th power for \(q=p^e>n\). AB1 ensures pointwise finiteness. For a regular Noetherian ring the completion preserves order and a Hasse derivative detects a nonzero initial coefficient. Thus some indicated derivative survives modulo \(\mathfrak q\), proving the converse. Proposition 7.2 stands.
~~~~

**Evidence**

~~~~text
For odd \(p\), let \(A=\mathbf F_p[t]\), \(B=\{t\}\), \(u=t-1\), \(\mathfrak q=(u)\), \(f=u^2\), \(N=3\). In \(\mathbf F_p[[u]]\) take the second Hasse derivative in the parameter \(z=u+u^2/2\). Since \(u=z-z^2/2+O(z^3)\), the residues of \(\Delta(1),\Delta(t),\Delta(t^2)\) are \(0,-1/2,0\). The residues of the derivatives of \(f\) in \(t\) of orders \(0,1,2\) are \(0,0,1\). The displayed sum has residue zero, whereas \(\Delta(f)\) has residue one.
~~~~

**Scope**  
Used in the resolution argument · prop:c7-absolute-saturation

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · AB2

## RES-AB3

**Documented** · false as stated

Proposition 7.4(i)--(ii), p.~17, restriction to the affine charts in the proof on p.~18, and Theorem 7.5.

*Version*  
arXiv:1801.08458v1, 25 January 2018. This finding concerns that preprint alone. The J. Algebra 523 (2019), 217--240 version was not checked.

**Reading or claim**

~~~~text
On every open \(W\) of a regular variety \(Z\), every \(\Delta\in\mathrm{Diff}^n(\Gamma(W,\mathcal O_Z))\) is asserted to send \(\Gamma(W,\mathcal I)\) into the sections of the saturation whose stalks are \(\mathrm{Diff}^n(\mathcal O_{Z,\xi})(\mathcal I_\xi)\). The proof restricts a section-ring operator to each affine chart.
~~~~

**Correction or proposal**

~~~~text
Use sheaf differential operators on arbitrary opens or section-ring operators on affine opens. On an affine the principal parts localize since the two copies of each denominator differ by a nilpotent in truncated principal parts. The affine absolute-basis cover of Theorem 4.11 and Lemma 7.3 then give coherent ideals agreeing on stalks. Part (ii) uniquely specifies this sheaf. Proposition 7.2 implies Theorem 7.5 for it. Order zero also works on arbitrary opens, since the operators are multiplications.
~~~~

**Evidence**

~~~~text
Fix \(n\ge1\), \(m=n+1\), \(k=\mathbf F_p\). Glue \(U=\mathrm{Spec}\,k[x,x^{-1},y]\) to \(V=\mathrm{Spec}\,k[y,z]\) on \(D_U(y)=D_V(yz)\) by \(x=y^m z\). The surface \(Z\) is smooth and separated, since \(y^{-1}=x^{-1}y^{m-1}z\) and \(z^{-1}=x^{-1}y^m\) show the chart rings generate the overlap ring. For \(W=Z\) the section ring is \(k[x,y]\). In the intersection of chart rings every negative power of \(x\) would give a distinct negative power of \(z\). Deleting \((1,0)\) from \(U\) gives a proper open with the same sections by intersecting the localizations at \(x-1\) and \(y\). For \(\mathcal I=x\mathcal O_Z\), at \((y)\) on \(V\) the generator has order \(m\). Every operator of order at most \(n\) there sends the ideal into \((y)\) by the commutator rule. Yet \(\partial_x(x)=1\) on the section ring.
~~~~

**Scope**  
Used in the resolution argument · prop:c7-absolute-saturation

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · AB3
