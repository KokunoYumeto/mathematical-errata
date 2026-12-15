# Resolution of singularities over \\(F\\)-finite fields

Anonymous resolution author

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

9 documented

## RES-EX6

**Documented** · gap in a proof

Definition 8.1(5), p.~44 and Theorem 1.6, Step 5, p.~51.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
Clearing the \(k\)-algebra generators of \(A\) by the adapted monomial \(b_p\) allows monomial denominators over \(S_p[v]\) instead of \(A[v]\).
~~~~

**Correction or proposal**

~~~~text
Use \(S[k]\) at the denominator step, retaining \(S\) for representation. The coefficient condition \(\tau(c)-c\in tS[[X]]\) yields integral expansions \(F=\tau(f)\) for \(f\in S[k][v]\) in the chart series ring. Write \(DF=N\) using images of \(S[v]\) by the fraction field condition. Apply Artin--Rees to division by \(D\), polynomial truncation and Krull intersection as in Steps 2 and 3 and Proposition 8.7(g). This preserves the field theorem.
~~~~

**Evidence**

~~~~text
Let \(k=\mathbf F_p(z)\), \(A=k[x,y]\), \(K=k(x,y)\), \(S=\mathbf F_p[x,y,(x+y)z]\) of fraction field \(K\). Take independent positive Gauss weights on the boundary coordinates \(x,y\) at the origin and the identity flow. The monomial \(1\) clears both generators. But \(d,zd\in S\) forces \(x+y\) to divide \(d\) in \(S\), since it is prime there and independent of the third generator. Thus no monomial clears \(z\).
~~~~

**Scope**  
Used in the resolution argument · thm:c5-hf-field

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · EX6

## RES-FFB1

**Documented** · missing hypothesis

Lemma~14.15, p.~96, final passage from boundary-adic to maximal-ideal-adic convergence. See Definition~14.1(c),(d), p.~84.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
For a boundary product \(z=x_1\cdots x_r\), the standalone lemma concludes \(z^{pK}S\subset S^p[\tau]\) from density and monomial-fraction approximation, without requiring the boundary tuple to be nonempty.
~~~~

**Correction or proposal**

~~~~text
Assume \(r\ge1\), as already required in chart Definition~14.1(d). Then \(z\in\mathfrak m_S\) and \(z^jS\subset\mathfrak m_S^j\). The closed \(z^p\)-saturation in the proof contains the approximating fractions, their limits and the dense ring, giving the asserted inclusion.
~~~~

**Evidence**

~~~~text
Let \(R=S=\mathbf F_p[[y]]\), \(A_0=\mathbf F_p\), \(b_0=1\), and take empty tuples for the boundary and \(\tau\). Then \(S\) is finite over \(S^p=\mathbf F_p[[y^p]]\). Every element is congruent to \(0/1\) modulo every power of \(z=1\), so the approximation assumption is vacuous. The conclusion would give \(y\in S^p\).
~~~~

**Scope**  
Used in the resolution argument · thm:c5-hf-field

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode), OpenAI GPT-6.2 Astra at reasoning effort ultra, Google Gemini 4 Neon at extra high effort.

[Source](../../SOURCES.md#src-e4b6e1a477a148) · FFB1

## RES-EXA1

**Documented** · scope of the assertion

\\S1.5, p.~5, and Example~2.12(E1), p.~13. Distinguish the ambient affine line from its prescribed divisor.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
On the affine line over \(k=\mathbf F_p(s)\), the closed point \(P=V(x^p-s)\) has inseparable residue field. It would be incorrect to infer that no \'etale map to a monoid algebra over \(k\) exists near it.
~~~~

**Correction or proposal**

~~~~text
The restriction concerns the prescribed divisor or relative residue coordinates. For the empty boundary use the absolute parameter \(s-x^p\) and the residual \(p\)-basis \(\bar x\), as in Example~2.12(E1). The other example on p.~13 gives a regular curve that fails to be smooth over \(k\).
~~~~

**Evidence**

~~~~text
The identity of \(\operatorname{Spec}k[x]=\operatorname{Spec}k[\mathbf N]\) is an \'etale map on the whole line. The line is smooth over \(k\) at \(P\). The residue scheme \(\operatorname{Spec}k(s^{1/p})\) is inseparable over \(k\) and is not smooth. An \'etale map identifying \(P\) with the pullback of a smooth coordinate divisor would make \(P\) smooth over \(k\) by base change and composition.
~~~~

**Scope**  
Used in the resolution argument · thm:c3-pff

**Attribution**  
The anonymous 7 December revision already makes the distinction. Reported or compared by OpenAI GPT-6.2 Astra at reasoning effort ultra. Review attributed to OpenAI GPT-6.2 Astra at reasoning effort ultra.

[Source](../../SOURCES.md#src-e4b6e1a477a148) · EXA1

## RES-EX28

**Documented** · misprint

\\S14.2, Definition~14.5, pp.~86--87. Compare \\S14.4, Proposition~14.14, (q3)--(q5), p.~95.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
The list of derived monomials on the successor chart writes \(h,h_1\) for the exchange and folded derivatives.
~~~~

**Correction or proposal**

~~~~text
Write \(\phi_0(h)\) and \(\phi_1(h_1)\) in the successor list. This specifies the transport convention without asserting the existence of a step for any particular coordinate example.
~~~~

**Evidence**

~~~~text
These are defined before the twist. For the logarithmic coordinate law, \(a'=1+w\) gives \(h=w\), while \(\phi_0(h)=w(1+\eta_0)\). The full step predicates in \nolinkurl{ChainToZeroPotential.lean}, lines 394 and 417, require \(\phi_1(h_1)\) and \(\phi_0(h)\), as do the quotient lists.
~~~~

**Scope**  
Used in the resolution argument · prop:ffa-exchange

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · EX28

## RES-EX19

**Documented** · gap in a proof

\\S14.4, Proposition 14.14, p.~96, suggestion before (A).

*Version*  
7 December 2026

**Reading or claim**

~~~~text
For a ramified successor use \(\beta_b=t=(U_{\sigma_{i+1}}-c)^q\) in (A).
~~~~

**Correction or proposal**

~~~~text
Choose \(\beta_b=tz\). The small quotient \((U_{\sigma_i}^q-a)/t\) lies in the second successor centre and thus divides by \(z\) after the enlarged ordering. Each weak Hasse test gains \(z^{j-2}\) after the required division. This proves the ramified part of (A).
~~~~

**Evidence**

~~~~text
The weak test on \(t^{j-1}f^{[j]}(a)/f^{\prime}(a)\) does not give division by \(z\). For a nonzero small \(x\) in characteristic \(p\) let \(f(X)=X^p-x^{p-1}X-x^p\). Its roots differ by multiples of \(x\) in \(\mathbf F_p\), its derivative is \(-x^{p-1}\) and the ratio for \(j=p\) has norm one when \(|t|=|x|\). This tests the scalar inference only.
~~~~

**Scope**  
Used in the resolution argument · thm:prop14-14-A

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · EX19

## RES-EX18

**Documented** · gap in a proof

\\S14.4, Proposition 14.14, pp.~94--95.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
The tests (q1) imply that the maximal ideals of all charts \(S_{\sigma_i}\) lie in \(z\widehat R\).
~~~~

**Correction or proposal**

~~~~text
Include every state parameter and every \(\beta_i\) against \(1\), even at the terminal state, in the same finite toric ordering. Then \(U_{\sigma_i}/\beta_i\) and \(\beta_i/z\) give \(U_{\sigma_i}/z\) and the centre-ideal inclusion used for completion. The forward argument stands.
~~~~

**Evidence**

~~~~text
The list runs over arrows and tests the source parameters. The terminal chart never occurs as a source. In a chain of length zero the list is empty. Small norm alone does not imply divisibility by the full product, as \(x\) versus \(xy\) in \(k[[x,y]]\) shows.
~~~~

**Scope**  
Used in the resolution argument · lem:max-ideal-div-z

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · EX18

## RES-EX20

**Documented** · false as stated

\\S14.4, Theorem 14.8(iii), p.~89.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
After \(Y=u(1+Z)\), the truncation and series have the same coefficients attaining the Gauss norm.
~~~~

**Correction or proposal**

~~~~text
Read equality of normalized reductions. The weighted tail is bounded by \(M|u|^{J+1}<M|u|^J\) for truncation degree \(J\) and maximum unweighted initial coefficient norm \(M>0\). Translation by \(1\) after scaling is isometric. Thus the reductions coincide and the root count stands.
~~~~

**Evidence**

~~~~text
For \(1+Y\) truncated at degree zero and \(0<|u|<1\), both satisfy the coefficient premise. The dominant constants become \(1+u\) and \(1\), which differ. The maximizing indices coincide.
~~~~

**Scope**  
Used in the resolution argument · prop:c2-rouche

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · EX20

## RES-EX15

**Documented** · missing hypothesis

\\S2.1, Lemma 2.2(b), pp.~8--9.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
For \(K\) of characteristic \(p\) with finite \(p\)-basis and \(S\) complete and separated for \(\mathfrak n\), every map \(K\to S/\mathfrak n\) lifts with arbitrary prescribed lifts of the basis.
~~~~

**Correction or proposal**

~~~~text
Assume \(pS=0\). Lift modulo \(\mathfrak n^b\) to modulo \(\mathfrak n^{pb}\) by powering arbitrary lifts of root coefficients in the \(p\)-basis expansion and using the prescribed basis images. Powers are independent of lifts and respect the basis relations. Iterate and pass to the limit. Uniqueness and part (a) stand.
~~~~

**Evidence**

~~~~text
Take \(K=\mathbf F_p\), \(S=\mathbb Z/p^2\mathbb Z\), \(\mathfrak n=(p)\), with the identity residue map. The ideal is nilpotent so the completeness conditions hold. No unital lift exists since \(p\cdot1_S\ne0\).
~~~~

**Scope**  
Used in the resolution argument · thm:c2-full-chart-steps

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · EX15

## RES-EXB1

**Documented** · false as stated

\\S7.3, paragraph following Definition~7.4, p.~38. Compare the definitions immediately above it and Part~1a, Definition~12.4(1), p.~98.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
In the comparison with the ordinary henselization, membership in the metric closure is said to exclude the other conjugates of a separable element.
~~~~

**Correction or proposal**

~~~~text
Delete the exclusion of other conjugates. Every separable algebraic root lying in the closure qualifies. For the local simple-root condition a prescribed residue class selects a unique root. For an arbitrary algebraic value in the completed centre the proof here separates the finite set of roots by a sufficiently high congruence.
~~~~

**Evidence**

~~~~text
Use an uncountable algebraically closed coefficient field of characteristic two, its real Hahn field, \(k=\mathbf F_2\) and \(F=k(t)\), with \(t\) the monomial of exponent one. This is a small function field over a perfect trivial ground. The polynomial \(X^2+X+t\) is irreducible over \(F\), since a pole at infinity of \(z^2+z\) has even order. It has derivative one and both roots \(\sum_{i\ge0}t^{2^i}\) and \(1+\sum_{i\ge0}t^{2^i}\) are limits of polynomials in \(t\). They are distinct conjugates inside the same metric closure.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-ordinary-contraction

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · EXB1
