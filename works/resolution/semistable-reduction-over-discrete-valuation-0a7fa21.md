# Semistable reduction over discrete valuation rings and curves

Anonymous resolution author

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

5 documented

## RES-EXSS3

**Documented** · missing hypothesis

Appendix~A.2(v), p.~64, separating-basis and small-fibre-ball theorem. Compare \\S6.2, p.~21.

*Version*  
8 December 2026

**Reading or claim**

~~~~text
The bounded affine enlargement is described as standard \'etale in the separating coordinates \(q,v\).
~~~~

**Correction or proposal**

~~~~text
Use a nonzero denominator \(h_0\) divisible by the derivative of the monic equation and clearing every generator by its powers. Invert it for the \'etale assertion and use its powers for rescaling. This is the condition of \texttt{LocalCharts.lean}, lines~54--57. The body of \S6.2 makes exactly this localization, so the argument stands.
~~~~

**Evidence**

~~~~text
Let \(C\) be an algebraic closure of a discretely valued field of positive residue characteristic with uniformizer \(\pi\), and \(V=C^\circ\). Take \(V[x,y]\subset C(x)\) with \(y=\pi/x\) and the Gauss norm \(|x|=|\pi|^\lambda\) for irrational \(0<\lambda<1\). This normal affine node is the intersection of \(C[x,x^{-1}]\) with the two Gauss valuation rings at radii \(1,|\pi|\), by the Laurent coefficient tests. Use trivial presentations. Any bounded enlargement smooth at this centre would give a smooth chart over a finite discrete level containing elements \(x,y\) satisfying \(xy=\pi\). Indeed a local standard smooth presentation and witnesses for the relation use finitely many constants, and localization at the centre inverts only norm-one elements. In its local ring the level uniformizer \(t\) is prime since the special fibre is regular local. As \(xy\) is a unit times \(t^e\), successive cancellation makes \(x\) a unit times \(t^i\), forcing \(\lambda=i/e\), impossible.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-gauss-prepare

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · EXSS3

## RES-EXSS4

**Documented** · missing hypothesis

Appendix~A.2(v), p.~64, small-fibre invariance theorem. Compare \\S6.2, pp.~20--21.

*Version*  
8 December 2026

**Reading or claim**

~~~~text
Invariance of \(\eta\) under the unit polydisc of an expansion fixing \(q\) is said to persist at every sufficiently small positive translation-ball Gauss push.
~~~~

**Correction or proposal**

~~~~text
Keep the coefficient-preserving carrier whose fractions give the field and whose elements are represented over the bounded affine with unit denominators, as in \texttt{PushedValuationInvariant}. Uniform control of translation on that carrier gives convergence of the translated coefficient differences in the weighted Gauss norm as \(\mu\) decreases to zero. Section~6.2 uses this stronger setup and remains valid.
~~~~

**Evidence**

~~~~text
Take \(C=\overline{\mathbf F_p(\pi)}\) with a prolongation of the \(\pi\)-adic norm. Its completion contains bounded \(q\notin C\) by countability, since already the binary power series in \(\pi\) are uncountable. Choose \(c_n\in C\) with errors \(|q-c_n|\) strictly decreasing to zero, and \(d_n=c_{n+1}-c_n\), so \(|d_n|=|q-c_n|\). Use the unit Gauss norm on \(C(q,Y)\) in \(Y\). Fix \(q\) and map \(Y\) to \(Y+\sum_{n\ge1}((q-c_n)/d_n)X^{p^n}\). This is additive. Each moving coefficient has norm one, hence the original valuation is invariant by the Gauss rule on polynomials and normalized formal inversion on fractions. It is invariant under the unit translation in \(Y\) alone as well. At the translation-ball push in both \(q,Y\) of any radius \(0<\mu<1\), the norm of \(Y\) is still one, whereas the moving coefficients have unbounded norms \(\max(|d_n|,\mu)/|d_n|\).
~~~~

**Scope**  
Used in the resolution argument · lem:c3-gauss-prepare

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · EXSS4

## RES-EXSS2

**Documented** · missing hypothesis

Appendix~A.3(iv), p.~66. Compare \\S12.4, pp.~58--59.

*Version*  
8 December 2026

**Reading or claim**

~~~~text
Given finite normalization over \(V\), an extended ideal with radical uniformizer ideal on its normalized blowup at the discrete form gives a normalized blowup over \(V\) whose vertical points are defined over that form.
~~~~

**Correction or proposal**

~~~~text
Require the centre to be vertical on the form, as in \texttt{IsIdealForm}, or require the extended generic charts to be normal. Then reduced special fibre rules out a positive least denominator exponent on finite levels. Section~12.4 and Theorem~A retain their conclusions.
~~~~

**Evidence**

~~~~text
Let \(l\) be algebraically closed of characteristic two, \(D=l((t))\), \(V\) the valuation ring in \(\overline D\). Blow up \((x^2,u^2-t)\) on \(l[[t]][x,u]\). The charts \(x^2z=u^2-t\) and \((u^2-t)b=x^2\) and their special fibres are domains by the primitive linear equation in the ratio. The charts are normal by Serre's criterion. They are hypersurfaces, regular off the vanishing denominator, and the remaining height-one prime \((x,u^2-t)\) on each is generated locally by \(x\) since the ratio is a unit there. Choose \(a^2=t\). The first normalized chart upstairs is \(V[x,w]\) with \(w=(u-a)/x,\ w^2=z\), by finiteness, birationality and normality. At \((\mathfrak m_V,x,w)\) the contraction to \(D(x,u)\) is the discrete chart localized at \((t,x,u,z)\). Indeed faithful flatness first contracts to \(l[[a]][x,w]_{(a,x,w)}\), all of whose squares lie in the discrete localization, so use normality. Extending the contraction back, reducing modulo \(\mathfrak m_V\) and then setting \(x=0\) gives only elements in \(l(w^2)\), missing \(w\).
~~~~

**Scope**  
Used in the resolution argument · ex:c4-d14-horizontal

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · EXSS2

## RES-EXSS1

**Documented** · missing hypothesis

\\S10.1, p.~48, last paragraph, compared with (10.1).

*Version*  
8 December 2026

**Reading or claim**

~~~~text
The generators on a form chart are described as products of \(n\) generators of \(I\) and a generator of \(\mathcal K_1\). This correctly describes generation of the extension of \(T_n\) in (10.1).
~~~~

**Correction or proposal**

~~~~text
Use the products for generation upstairs and take the kernel of the finite list of localized quotient tests for membership downstairs. These kernels extend by flatness from the fixed discrete level. Equation~(10.1), comparison of integral closures and composition of normalized blowups stand.
~~~~

**Evidence**

~~~~text
Take \(A=V[x]\), \(0\ne\pi\in\mathfrak m_V\), \(I=(\pi^2,x^2)\) and \(\mathcal K_1=(1)\) generated by \(1\). The products downstairs lie in \(I^n\). For every \(n\ge1\) the element \(\pi^{2n-1}x\) belongs to \(T_n\). Dividing by \(\pi^{2n}\) or \(x^{2n}\) gives \(x/\pi\) or \((\pi/x)^{2n-1}\) on the two normalized ratio charts, where the relevant square of the basic ratio was already present before normalization. The coefficient of \(x\) in an element of \(I^n\) must be divisible by \(\pi^{2n}\), so the element is missing from \(I^n\).
~~~~

**Scope**  
Used in the resolution argument · prop:c3-d15-compose

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · EXSS1

## RES-WLT7

**Documented** · gap in a proof

p.~33, end of first paragraph of the finite-family step, read with (7.3) on p.~32 and Lemma~7.3.

*Version*  
8 December 2026

**Reading or claim**

~~~~text
The member output is said to have log coordinates everywhere.
~~~~

**Correction or proposal**

~~~~text
Assert goodness at all tested lifts and agreement on their indicated smaller sector. These are exactly the hypotheses of the next pointwise induction. The everywhere assertion for the reference wall does hold by the empty sector.
~~~~

**Evidence**

~~~~text
On the member sector the pointwise lemma requires that the transported reference bound the target and comparison ideals. The overlap argument supplies this for lifts of tested points by (7.3). The condition has no content outside the member set, for instance when the latter is empty.
~~~~

**Scope**  
Used in the resolution argument · thm:c3-d10-family

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · WLT7
