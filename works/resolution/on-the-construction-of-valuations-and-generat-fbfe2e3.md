# On the construction of valuations and generating sequences on hypersurface singularities

Steven Dale Cutkosky, Hussein Mourtada and Bernard Teissier

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

7 documented

## RES-CMT1

**Documented** · false as stated

Example~8.3, p.~736, first paragraph, after the choices of \\(s\\) and \\(f\\). Compare F.-V. Kuhlmann, The defect, arXiv:1004.2135v1, Example~3.1, pp.~8--9.

*Version*  
Algebraic Geometry 8 (6) (2021), 705--748, doi:10.14231/AG-2021-022

**Reading or claim**

~~~~text
The prescribed field embedding \(K=k(x,y)\to k[[t]]\) sends \(x\) to \(t\) and \(y\) to \(s^p\), where \(s\in k[[t]]\) is transcendental over \(k(t)\). The residue equality used for immediacy repeats \(R_\omega/\mathfrak m_\omega\) on both sides.
~~~~

**Correction or proposal**

~~~~text
Embed \(A=k[x,y]_{(x,y)}\) in \(k[[t]]\) and \(K\) in \(k((t))\). Transcendence gives injectivity and the denominators for \(A\) have nonzero constant term. Adjoining \(s\) stays in \(k((t))\), so the value groups are both \(\mathbf Z\) and \(R_\nu/\mathfrak m_\nu=R_\omega/\mathfrak m_\omega=k\). The degree is \(p\) by independence of \(s,t\) and uniqueness of prolongation follows by pure inseparability. The defect example stands.
~~~~

**Evidence**

~~~~text
The image of \(x^{-1}\) must invert \(t\), a nonunit in the indicated target. The repeated residue field gives no comparison with \(\nu\).
~~~~

**Scope**  
Used in the resolution argument · prop:c6-unfolded-obstruction

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · CMT1

## RES-CMT2

**Documented** · false as stated

Example~8.3, p.~736, last paragraph. Compare the required values in \\S4, Theorem~4.1, (14)--(15), p.~716.

*Version*  
Algebraic Geometry 8 (6) (2021), 705--748, doi:10.14231/AG-2021-022

**Reading or claim**

~~~~text
For the increasing support indices \(\sigma(i)\) of \(s=\sum a_jt^j\), the proposed recursion starts at \(\phi_1=z\) and uses \(\phi_{i+1}=\phi_i-a_{\sigma(i+1)}x^{\sigma(i+1)}\), assigning value \(\sigma(i+1)\).
~~~~

**Correction or proposal**

~~~~text
Subtract \(a_{\sigma(i)}x^{\sigma(i)}\) at step \(i\). Then \(\phi_i=z-b_i\), where \(b_i\) is the sum of the first \(i-1\) terms in \(x\). Its assigned value is \(W(\phi_i)=\sigma(i)\). The weighted Gauss valuation at \(b_i\) of weight \(\sigma(i)\) gives the successive linear augmentations. For any polynomial its constant term there tends to its evaluation at \(s\), while all higher terms have values tending uniformly to infinity because the coefficients stay bounded and \(\sigma(i)\to\infty\). Thus the claimed limit remains \(W\).
~~~~

**Evidence**

~~~~text
Under \(x=t,\ z=s\), the leading term \(a_{\sigma(1)}t^{\sigma(1)}\) survives already in \(\phi_2\), so \(W(\phi_2)=\sigma(1)<\sigma(2)\), contrary to (14). In fact the leading term survives all the printed subtractions.
~~~~

**Scope**  
Used in the resolution argument · prop:c6-unfolded-obstruction

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · CMT2

## RES-CMT6

**Documented** · misprint

\\S2 p.~711, definition of a pseudovaluation in the last paragraph, after the display defining \\(I(V)\_\\infty\\).

*Version*  
Algebraic Geometry 8 (6) (2021), 705--748, doi:10.14231/AG-2021-022

**Reading or claim**

~~~~text
The support \(\{g\in A:V(g)=\infty\}\) is described as an ideal of \(A_1\), though the domain is \(A\).
~~~~

**Correction or proposal**

~~~~text
Read prime ideal of \(A\), as required by the subsequent quotient \(A/I(V)_\infty\). The support in the polynomial examples is unchanged.
~~~~

**Evidence**

~~~~text
For example let \(A=k[x,y]_{(x,y)}\), \(A_1=k[x,t]_{(x,t)}\) with \(y=xt\), and take the trivial valuation on the residue field of \(A\) giving the value \(\infty\) on \((x,y)A\). This is surjective onto \(\{0,\infty\}\), and \(A_1\) is a birational extension. Yet \(y\) is in the support and \(ty=y^2/x\notin A\), since \(y^2\notin xA\).
~~~~

**Scope**  
Used in the resolution argument · prop:c6-unfolded-obstruction

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · CMT6

## RES-CMT7

**Documented** · missing hypothesis

\\S3 p.~711, definition of equivalence irreducibility and the following graded criterion, just before \\S3.1.

*Version*  
Algebraic Geometry 8 (6) (2021), 705--748, doi:10.14231/AG-2021-022

**Reading or claim**

~~~~text
Equivalence irreducibility is defined by the implication \(g\mid ab\Longrightarrow g\mid a\) or \(g\mid b\), with equivalence divisibility. This is identified with primality of the ideal generated by the initial form of \(g\).
~~~~

**Correction or proposal**

~~~~text
Exclude equivalence units in the graded criterion. The implication tests homogeneous factors and yields primality for a proper homogeneous ideal generated this way, by taking the least nonzero components in the quotient, graded by an ordered group. Conversely primality implies the divisibility condition since the quotient of two homogeneous factors may be taken homogeneous. Positive degree and minimality in the key-polynomial definition already exclude an equivalence divisor of \(1\).
~~~~

**Evidence**

~~~~text
For \(g=1\) the implication holds, since \(1\) equivalence divides every element. Its initial form generates the entire graded ring, which is not a prime ideal. This already occurs in a polynomial domain with the trivial valuation.
~~~~

**Scope**  
Used in the resolution argument · prop:c6-unfolded-obstruction

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · CMT7

## RES-CMT3

**Documented** · misprint

\\S9 p.~736, paragraph after the first generating sequence, and Example~11.5, pp.~745--746, first sentence of p.~746. Compare \\S2 p.~711.

*Version*  
Algebraic Geometry 8 (6) (2021), 705--748, doi:10.14231/AG-2021-022

**Reading or claim**

~~~~text
After defining \(f=x^p+ux^{p-1}-u\in K[x]\), the extension is written \(K[x]/(f(z))\). On returning to \(B=A[x]/(f(x))\) with valuation \(\omega\), the graded presentation is introduced as \(\operatorname{gr}_\nu(B)\).
~~~~

**Correction or proposal**

~~~~text
Read \(L=K[x]/(f(x))\) and \(\operatorname{gr}_\omega(B)\), as in the ensuing module comparison over \(\operatorname{gr}_\nu(A)\). Both are notation repairs and leave the recurrence unchanged.
~~~~

**Evidence**

~~~~text
The indeterminate is \(x\) throughout that construction. A distinct \(z\) does not belong to \(K[x]\). The valuation \(\nu\) has domain \(K\) while \(B\) contains the class of \(x\) in the degree-\(p\) extension.
~~~~

**Scope**  
Used in the resolution argument · prop:c6-unfolded-obstruction

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · CMT3

## RES-CMT4

**Documented** · misprint

\\S9 p.~737, line following the slope \\(1/p+1/p^5\\). Compare (61) and the display for the third slope on the same page.

*Version*  
Algebraic Geometry 8 (6) (2021), 705--748, doi:10.14231/AG-2021-022

**Reading or claim**

~~~~text
The upper bound for the second slope is printed inline as \(p^4/p^4-1\).
~~~~

**Correction or proposal**

~~~~text
The upper bound is \(p^4/(p^4-1)\) as in (61). Indeed \(1/p+1/p^5<1<p^4/(p^4-1)\). The later slope calculation is unaffected.
~~~~

**Evidence**

~~~~text
With the usual precedence this is zero, whereas the slope \(1/p+1/p^5\) is positive for every prime \(p\).
~~~~

**Scope**  
Used in the resolution argument · prop:c6-unfolded-obstruction

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · CMT4

## RES-CMT5

**Documented** · misprint

\\S9 p.~738 between (62) and (63) and last paragraph. Compare \\S7 p.~729 just before (46).

*Version*  
Algebraic Geometry 8 (6) (2021), 705--748, doi:10.14231/AG-2021-022

**Reading or claim**

~~~~text
After defining \(\Sigma(V_1)\) as polynomials \(x-g\), the estimate assumes \(g\in\Sigma(V_1)\) and treats \(g\) as a scalar. The final comparison reads \(g(\psi_\alpha)<g(\psi_\beta)\) for a polynomial \(g\). In the defining display for \(\widetilde\Sigma\) the inequality uses \(\mu_\alpha\) but quantifies \(\mu_i\).
~~~~

**Correction or proposal**

~~~~text
Quantify the same index \(\alpha\) throughout the defining display. In the bound assume \(x-g\in\Sigma(V_1)\) with \(g\in K\), hence \(\nu(g)=W(x)\) by the strict inequality. In the final comparison apply \(\nu\) to both evaluations. For the displayed \(f\) this growth follows from \(\lambda_\alpha=W(x-\psi_\alpha)\) and \(\nu(f(\psi_\alpha))=p\lambda_\alpha\), since the other term \(u(\psi_\alpha^{p-1}-x^{p-1})\) has value at least \(1+(p-2)/p+\lambda_\alpha>p\lambda_\alpha\) for \(1/p<\lambda_\alpha<p^3/(p^4-1)\). The value comparison is unchanged.
~~~~

**Evidence**

~~~~text
With \(g=x-c\in\Sigma(V_1)\) the expression \(x-g=c\) has value \(W(x)\), not larger. For example take \(c=v^p\) from p.~737. The evaluated elements \(g(\psi_\alpha)\) lie in the field \(K\) of positive characteristic, which is not an ordered field. The order is on the value group.
~~~~

**Scope**  
Used in the resolution argument · prop:c6-unfolded-obstruction

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · CMT5
