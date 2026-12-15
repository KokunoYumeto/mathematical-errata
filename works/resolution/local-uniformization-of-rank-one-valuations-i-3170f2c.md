# Local uniformization of rank-one valuations in positive characteristic

Anonymous resolution author

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

22 documented

## RES-EXSV5

**Documented** · false as stated

After Definition~5.19, p.~27. Compare the exchange table on p.~25 and Example~5.25 on p.~29.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
The exchanged field \(l^\prime\) presents \(l(T)\) as a one-variable extension over \(l^\prime\).
~~~~

**Correction or proposal**

~~~~text
Use the common finite extension \(l(T)(c^\prime)=l^\prime(U^\prime)(\theta)\) and the equality of henselizations. The exposition itself points out the distinction in Example~5.25.
~~~~

**Evidence**

~~~~text
Use the given Example~5.25 with odd \(p\), \(l=k(x,z)\), \(T=z^{2/p}+s\) for the transcendental series \(s\) of p.~29, and \(a=z^2\). The exchanged \(w_0\) satisfies \(w_0^2=T^p\), impossible in \(k(x,T)\) by the order at \(T\), hence also impossible in its rational extension by \(z\). But \(w_0\in l^\prime\).
~~~~

**Scope**  
Used in the resolution argument · lem:c3-wild-normalized

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · EXSV5

## RES-EXSU1

**Documented** · missing hypothesis

Fact~2.3(iii), p.~4. Compare Lemma~4.9, p.~16.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
For a henselian \(E\) and separable \(a\), strict Krasner proximity of any \(b\in\Omega\) to \(a\) implies \(a\in E(b)\).
~~~~

**Correction or proposal**

~~~~text
Conclude \(a\in E(b)^h\), by isometry over that field and separability. For \(b\) algebraic over \(E\), as in both actual applications in Lemma~4.9, the generated field is already henselian.
~~~~

**Evidence**

~~~~text
Take \(E=\mathbf F_p((t))\), \(m>1\) prime to \(p\), \(a=t^{1/m}\) and \(b=a+z\) with \(z\) an independent Gauss variable of norm less than \(|a|\) in a valued algebraic closure of \(E(a,z)\). Other conjugates of \(a\) have distance \(|a|\). But \(E\) is relatively algebraically closed in the purely transcendental \(E(b)\) and \(a\notin E\) by value.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-wild-orbit

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · EXSU1

## RES-EXSU5

**Documented** · misprint

Fact~2.3(iv), p.~4, Newton iteration.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
The symbol \(J\) denotes a determinant in the bound but is inverted as a matrix in the Newton step, with \(\det(J)\) and \(\operatorname{adj}(J)\) also used.
~~~~

**Correction or proposal**

~~~~text
Write \(D\) for the Jacobian matrix and \(J=\det D\) for the scalar in the estimates. Correct by \(D^{-1}G=J^{-1}\operatorname{adj}(D)G\). The single-variable use is unchanged.
~~~~

**Evidence**

~~~~text
Over \(\mathbf F_3((t))\) take \(G=(Y_2-t,Y_1)\) and start at zero. The determinant is \(-1\). Using its scalar inverse gives first residual \((-t,-t)\), then doubles this residual at each step, with norm \(|t|\) unchanged. All the strict Newton hypotheses hold.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-wild-newton

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · EXSU5

## RES-EXA2

**Documented** · scope of the assertion

Introduction, p.~3, exchange and ramification. Compare Propositions~4.14--4.15 and the wild branch of Theorem~4.4, pp.~18--19.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
The condition \(|U|\in|l^\times|\) alone would suffice to select the exchange construction. This proposed simplification fails.
~~~~

**Correction or proposal**

~~~~text
After adjoining the power approximation \(a\), use the ramified construction if there exists \(c\in l(a)\) with \(|U-c|\notin|l(a)^\times|\); use the exchange construction when all such values lie in the group. These are the quantifiers used in the paper. The obstruction is the value of a translate, even when the value of the original element lies in the group.
~~~~

**Evidence**

~~~~text
Let \(l=\mathbf F_p(x)\), with additive valuation \(v(x)=1\), and take \(h\in x^2\mathbf F_p[[x]]\) transcendental over \(l\); such series exist by countability. In \(\mathbf F_p((x^{1/p}))\) put \(U=x+x^{1+1/p}+h\). The extension \(l(U)/l\) has the same rational rank and residue field, and \(v(U)=1\) belongs to \(v(l^\times)=\mathbf Z\), while \(v(U-x)=1+1/p\) does not. This fractional value is the best possible order of approximation to \(U\) by \(l\), since \(v(c-x)\) is integral or infinite for \(c\in l\). For \(a=x^p+x^{p+1}\) one has \(l(a)=l\) and \(U^p-a=h^p\), of order strictly greater than \(p+1\). Thus the first improving power has exponent \(p\), and the missing value occurs in a wild state. The polynomial \(Y^p-a\) has its root \(x+x^{1+1/p}\) strictly closer to \(U\) than any ground element.
~~~~

**Scope**  
Used in the resolution argument · thm:c3-wild-state

**Attribution**  
The anonymous 7 December revision already uses the translated test. Reported or compared by OpenAI GPT-6.2 Astra at reasoning effort ultra. Review attributed to OpenAI GPT-6.2 Astra at reasoning effort ultra.

[Source](../../SOURCES.md#src-e4b6e1a477a148) · EXA2

## RES-EXSU4

**Documented** · gap in a proof

Lemma~4.12, p.~18, proof in the norm-one case. Compare Lemma~4.7(i), p.~15.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
The proof applies the root bound for a nonzero polynomial to the remainder \(r_h\) and factors it without treating the zero remainder.
~~~~

**Correction or proposal**

~~~~text
If \(r_h=0\) the coefficient bound is automatic. Otherwise apply Lemma~4.7(i) as printed. The residue field argument in the referenced proof already includes zero.
~~~~

**Evidence**

~~~~text
Take \(l=\mathbf F_p(x,y)\), \(x\) residually transcendental, \(y,z\) small of independent values, \(U=x^{1/p}+z\), \(a=x\), \(q=p,\ \rho=1,\ \psi=1\). The residue degree of \(U\) is \(p\). In \(l(U)=\mathbf F_p(U,y,z^p)\) the chart with parameters \(y,z^p\) and residue coordinate \(U\) gives the required small monomial \(z^p\). Finite affine and adaptation data are included by toric refinement. For \(h=Y^p-x\) the remainder is zero.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-wild-small

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · EXSU4

## RES-EXSV4

**Documented** · gap in a proof

Lemma~5.18, p.~26, finite-field proof, first injection and Case~1.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
For \(|P_j|>1\), all nonzero \(s\) satisfy \(|f(P_j)s(P_j)|>1\) and the image of \(s\mapsto f(X_j)s(X_j)\) meets \(V_P\) only in zero.
~~~~

**Correction or proposal**

~~~~text
Use \(X_j f(X_j)s(X_j)\) for large points. It belongs to the ideal and has positive degree. On p.~26 the three displayed cases carry the same label \((\alpha)\). The subsequent references distinguish \((\alpha),(\beta),(\gamma)\) in their order of appearance.
~~~~

**Evidence**

~~~~text
Take \(k=\mathbf F_p\), \(Q=(z,0)\) with \(\bar z\) transcendental, \(P=(x^{-1},0)\) with \(0<|x|<1\), and \(\rho=1\). These data fit Case~1, which prescribes \(G=V,\ f=1\). Then \(s=1\) gives a nonzero constant in \(V_P\).
~~~~

**Scope**  
Used in the resolution argument · lem:c3-wild-exchange

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · EXSV4

## RES-EXSV6

**Documented** · missing hypothesis

Lemma~5.20(c), p.~27. Compare Definition~2.6 on p.~6 and Example~5.25 on p.~29.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
The estimates on \(\Theta(g)\) are stated for every monomial although the declared domain is \(R_S\).
~~~~

**Correction or proposal**

~~~~text
Restrict to monomials in \(R_S\) or extend to their multiplicative localization with target \(l^\prime[[X]]\). Every multiplicative coordinate has a nonzero constant and the moving one is \(w_0(1+X)\), so all integer powers satisfy the bound.
~~~~

**Evidence**

~~~~text
The monomial convention permits negative exponents. For \(R_S=k[x,z]_{(x)}\) in Example~5.25, \(g=x^{-1}\) is a monomial of norm greater than one, outside the domain.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-wild-taylor

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · EXSV6

## RES-EXSV1

**Documented** · false as stated

Lemma~5.6(c), p.~21, proof.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
Every element of value one in the localized ring \(R^\prime\) is congruent modulo \((x)\) to a polynomial in \(y,W,\theta_1\).
~~~~

**Correction or proposal**

~~~~text
Keep the localization defining \(S_0\). Reduce numerator and denominator separately and invert the latter, which still has value one.
~~~~

**Evidence**

~~~~text
Use \(l=k(x,W)\) with the \(x\)-adic valuation, \(G=Z\), \(\theta=\theta_1=0\), and \(R^\prime=k[x,W]_{(x)}\). The residue of \(1/W\) in \(k(W)\) does not belong to \(k[W]\).
~~~~

**Scope**  
Used in the resolution argument · lem:c3-wild-expand

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · EXSV1

## RES-EXSV2

**Documented** · gap in a proof

Paragraph after Lemma~5.6, p.~21.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
On the literal reading as a splitting with target \(S_0\), the map \(S_0\to R_S^h\) is a section of reduction.
~~~~

**Correction or proposal**

~~~~text
The section is \(S_0\to R^\prime\) for the reduction \(R^\prime\to R^\prime/(x)\simeq S_0\). Compose the section with the map into the henselization, or henselize the target of reduction too.
~~~~

**Evidence**

~~~~text
Take countable perfect \(k\) of characteristic \(p\), \(y\in xk[[x]]\) transcendental over \(k(x)\), \(R_S=k[x,y]_{(x,y)}\) with the induced \(x\)-adic valuation, and \(G=Z\). Then \(S_0=k[y]_{(y)}\). For \(m>1\) prime to \(p\), Hensel lifting in \(R_S^h\) gives a root of \(Z^m-(1+y)\) near one. A retraction to \(S_0\) would give such a root in \(k(y)\), impossible by order at \(1+y\).
~~~~

**Scope**  
Used in the resolution argument · lem:c3-wild-expand

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · EXSV2

## RES-EXSV3

**Documented** · missing hypothesis

Proof of Proposition~4.15 from Proposition~5.13, p.~24. Compare Example~5.25, p.~29.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
Include \(b/c\) among the requested elements also in the case \(c=0\).
~~~~

**Correction or proposal**

~~~~text
Include \(c\), a denominator of \(c\), and \(b/c\) only for nonzero \(c\). Use \(b\) itself for the divisor in the zero case.
~~~~

**Evidence**

~~~~text
In Example~5.25 one has \(\delta=|U|=1\) and the zero centre is admissible. The scaling element \(b\) has norm one, so the quotient is undefined.
~~~~

**Scope**  
Used in the resolution argument · thm:c3-wild-in

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · EXSV3

## RES-EXSU2

**Documented** · gap in a proof

Proposition~2.12(c), p.~9, and Proposition~2.14(c), Case~2, p.~12.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
After localization every class modulo the new small coordinates and the old ordinary parameters is represented by a polynomial in \(\zeta\) over \(R_C\).
~~~~

**Correction or proposal**

~~~~text
Compute the centre on the generated ring before localization. Test the numerator using the residual minimal polynomial or transcendence, respectively. Value-one denominators become units in the localization.
~~~~

**Evidence**

~~~~text
Let \(k=\mathbf F_p,\ R_C=k[x]_{(x)}\). Choose \(w\in xk[[x]]\) transcendental over \(k(x)\) and take \(U=x(1+w)\). The ranks are unchanged. In the order \((U,x)\) take \(b_1=(0,1)\), \(\nu=(1,-1)\), so \(x^\prime=x,\ \zeta=U/x\). Modulo \(x\) the local ring is \(k[\zeta]_{(\zeta-1)}\), containing \(1/\zeta\). In the Gauss case use a norm-one variable of transcendental residue to obtain \(k(\zeta)\), with the same obstruction.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-wild-torus

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · EXSU2

## RES-EXSU3

**Documented** · misprint

Proposition~2.13(b), p.~10, first sentence of proof.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
The ring \(R_C[\theta]\) is placed inside the affine model \(B[\theta]\).
~~~~

**Correction or proposal**

~~~~text
Use \(B[\theta]\subseteq R_C[\theta]\). Both have the same local ring at the chosen centre because the denominators used to obtain \(R_C\) retain value one.
~~~~

**Evidence**

~~~~text
For \(B=k[x]\), \(R_C=B_{(x)}\), \(\theta=0\) a Hensel root of \(Z\), the inverse of \(1-x\) is in the former ring but absent from the latter.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-wild-newton

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · EXSU3

## RES-EX27

**Documented** · missing hypothesis

\\S2.2, p.~5, definitions before Fact~2.4 and Fact~2.4(i), (ii), (iv) with proof.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
For series converging at \(r>0\) the largest and smallest indices attaining the Gauss norm define \(\mathrm d_r\) and \(\mathrm d_r^-\), and both indices are additive under multiplication.
~~~~

**Correction or proposal**

~~~~text
Require both factors nonzero for the two degree identities in (i), and require the indexed series \(F\ne0\) in (ii) and (iv). Norm multiplicativity alone includes zero factors. The nonzero polynomial restriction in (iii) is explicit and Lemma~2.5 is unchanged.
~~~~

**Evidence**

~~~~text
The zero series converges at every radius. Every index attains its norm, so the largest index does not exist. With the given smallest-index definition \(\mathrm d_r^-(0)=0\), hence \(F=0,\ G=X\) give \(\mathrm d_r^-(FG)=0\) but \(\mathrm d_r^-(F)+\mathrm d_r^-(G)=1\). Division by a scalar of norm \(\|F\|_r\) in the proof would divide by zero.
~~~~

**Scope**  
Used in the resolution argument · lem:c2-residue-root-count

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · EX27

## RES-EX24

**Documented** · misprint

\\S5.2, p.~21, Lemma~5.4(d), last sentence of the proof.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
With \(u=U-c\), translation by \(c\) maps \(B_l(U)=D^-(U,\delta)\) onto \(D^-(u,|u|)\).
~~~~

**Correction or proposal**

~~~~text
The map from the old disc to the translated disc is \(z\mapsto z-c\). Its inverse adds \(c\), so the pullback polynomial \(\varphi(Y)=\psi(Y+c)\) and the root count in Lemma~5.4(d) are correct.
~~~~

**Evidence**

~~~~text
As a map of points in the stated direction \(z\mapsto z+c\) sends \(U\) to distance \(|2c|\) from \(u\). This exceeds \(|u|\) in odd characteristic when \(0<|u|<|c|\). For example in an algebraically closed complete extension of \(\mathbf F_p((t^{1/p}))\), take \(l=\mathbf F_p(t)\), \(c=t\), \(u=t^{1+1/p}(1+tf)\), \(U=c+u\), with \(p\) odd and \(f\in\mathbf F_p[[t]]\) transcendental over \(l\). Then \(U\) is transcendental, the rational rank and residue transcendence degree are unchanged, and \(v(u)=1+1/p\) lies outside \(v(l^\times)=\mathbf Z\), so \(c\) is a best centre. The minimal approximation has \(q=p\), \(a=t^p+t^{p+1}\).
~~~~

**Scope**  
Used in the resolution argument · lem:c2-positive-lattice-basis

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · EX24

## RES-EX25

**Documented** · false as stated

\\S5.2, p.~21, norm-one clause in Lemma~5.5. Compare the normalization immediately before it and Proposition~5.7 on p.~22.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
For every \(x^\alpha u^n=x^{\prime\alpha^\prime}\zeta^\beta\) of norm one the statement gives \(\alpha^\prime=0\) and \(n-j_0=e\beta\).
~~~~

**Correction or proposal**

~~~~text
For an arbitrary norm-one monomial use \(n=e\beta\), since its exponent vector is \(\beta(-\nu,e)\). For the normalized dominant terms \(v_nx^{\alpha_n}u^{n-j_0}\) the correct equality is precisely \(n-j_0=e\beta_n\), as used in Proposition~5.7. The kernel construction and the subsequent estimate stand.
~~~~

**Evidence**

~~~~text
The constant monomial \(1\) has \(n=\beta=0\). One can take \(c=0\), \(\psi(Y)=Y\) and \(|U|\notin |l^\times|\), giving \(j_0=1\), hence the asserted equality would read \(-1=0\). For instance take \(l=\mathbf F_p(t)\), \(U=t^{1/p}(1+tf)\) with \(f\in\mathbf F_p[[t]]\) transcendental over \(l\). The value lies outside the old group, \(q=p,\ a=t\) give a minimal approximation, and the chart \(\mathbf F_p[t]_{(t)}\) with boundary \(t\) adapts the coefficients. As \(U\) is transcendental in \(\mathbf F_p((t^{1/p}))\), the rational rank and residue transcendence degree remain one and zero respectively.
~~~~

**Scope**  
Used in the resolution argument · lem:c2-positive-lattice-basis

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · EX25

## RES-EX16

**Documented** · gap in a proof

\\S5.2, p.~21, sentence after Lemma 5.5.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
The kernel generator \((-\nu,e)\) implies that \(|u|\) has order \(e\) modulo \(|l^\times|\).
~~~~

**Correction or proposal**

~~~~text
Use \(e\) for the order modulo the coordinate lattice. The full-group order divides \(e\). The relation from the adapted coefficient gives \(e\mid q\), and the omitted value excludes \(e=1\). These suffice for the wild step.
~~~~

**Evidence**

~~~~text
The kernel only tests the subgroup generated by the chosen coordinate values. In additive notation \(1/2\) has order four modulo \(2\mathbb Z\) and order two modulo \(\mathbb Z\). A kernel computation alone does not identify these orders.
~~~~

**Scope**  
Used in the resolution argument · thm:c3-wild-out

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · EX16

## RES-EX26

**Documented** · false as stated

\\S5.3, p.~23, sentence following the proof of Lemma~5.12. Compare the proof of part~(5) and Proposition~5.13 on p.~24.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
The roots counted in (5) lie in the open disc \(D^-(U,\sigma_0^{1/q})\) in the original coordinate.
~~~~

**Correction or proposal**

~~~~text
Use the closed disc \(D(U,\sigma_0^{1/q})\), still contained in \(D^-(U,\delta)\). This preserves (5), its proof and the hypothesis of Proposition~5.13.
~~~~

**Evidence**

~~~~text
For the polynomial \(\psi(Y)=Y^q-a\), its root \(a^{1/q}\) lies at distance exactly \(\sigma_0^{1/q}\) from \(U\). Its transformed root \(\tau\) satisfies \(|T-\tau|^q=\sigma_0/|b|^q=\sigma\) and is counted.
~~~~

**Scope**  
Used in the resolution argument · lem:c2-exchange-scale

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · EX26

## RES-OVJ2

**Documented** · missing hypothesis

\\S7.1, p.~32, Berkovich reading after Definition~7.1.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
Condition (F3) is interpreted as moving the Gauss point on the convergence ring at every larger radius.
~~~~

**Correction or proposal**

~~~~text
Require a convergent witness. For the stronger polynomial family, the finite model supplies such a witness at every radius between \(\Lambda\) and \(\Lambda^\prime\), including the upper end. Use sharpness at an intermediate radius for a strict increase.
~~~~

**Evidence**

~~~~text
In a Hahn field over \(\overline{\mathbb F_p}\), take \(x=t\), \(L=\mathbb F_p(x,t^{\sqrt2})\). Choose \(y\) with partial sums in \(L\) approximating to infimum one and distance greater than one from each algebraic element over \(L\), as in the text. Fix \(L\), send \(y\) to \(y+h+\sum_{n\ge1}(xh)^{p^{n!}}\). This is iterative and restricted at one, with (F1) by factoring over the algebraic closure of \(L\), and (F3) by the partial sums. At \(|x|^{-1}\) only \(L\) converges, since reduction of any other relation would make the gap series algebraic.
~~~~

**Scope**  
Used in the resolution argument · thm:c3-d04-model

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · OVJ2

## RES-EX4

**Documented** · gap in a proof

\\S7.3, Proposition 7.4, Step 2(c), p.~34.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
Finite generation of the field \(K\) gives countable \(k\)-dimension and hence countably many values.
~~~~

**Correction or proposal**

~~~~text
Polynomial spans of bounded total degree in finite field generators have finite dimension and hence only finitely many values by independence of distinct norms. Take the countable union and then quotients. Excluding positive integral roots of values removes only countably many radii. Proposition 7.4 survives.
~~~~

**Evidence**

~~~~text
For an uncountable perfect trivially valued field \(k\) in characteristic \(p\), take \(K=k(x)\) with the \(x\)-adic norm. The family \(1/(x-a)\), \(a\in k\), is linearly independent by clearing denominators and evaluating at each pole.
~~~~

**Scope**  
Used in the resolution argument · prop:c3-d05-radius

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · EX4

## RES-EX5

**Documented** · gap in a proof

\\S7.4, proof of Lemma 7.6, p.~35.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
For least positive dominant index \(q=\mathrm d W\) and \(\alpha=(\theta_qW)^{-1}\), the dominant coefficient of \(\theta(W)\theta(\alpha)\) equals \(1\).
~~~~

**Correction or proposal**

~~~~text
In \(\theta(W)-t^q\theta(\theta_qW)\) the leading monomials cancel. Divide by the unit series to obtain the strict estimate required in Lemma 7.6. In the proof of Lemma 7.5 use integers with nonzero images in the field.
~~~~

**Evidence**

~~~~text
Over \(\mathbf F_3(x)\) with the \(x\)-adic norm, take \(|x|<\rho<1\) with no positive power in the value group. Translate \(x\mapsto x+t\) on the polynomial algebra localized at denominators of dominant index zero. Their expansions invert by geometric series, preserving convergence and the exact additive group law. For \(W=x+x^2\) one has \(q=1\), \(\theta_1W=1+2x\). The linear coefficient of the quotient is \(1-2W/(1+2x)^2\ne1\).
~~~~

**Scope**  
Used in the resolution argument · lem:c3-d05-divide

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · EX5

## RES-EX12

**Documented** · missing hypothesis

\\S8.7, Input 8.9, p.~43.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
For wound \(J\) over \(\kappa\), extension of the basis image to an orthonormal \(p\)-basis of \(E\) bounds entries of a unitriangular transporter between two embedded spans by \(1\).
~~~~

**Correction or proposal**

~~~~text
Use trivially normed coefficient embeddings, a finite basis and a finite orthonormal extension under the first embedding. The second provides an integral monic triangular basis in the proof of the frame matrix stability theorem, equation (13). This supplies the restricted bound needed here.
~~~~

**Evidence**

~~~~text
Take \(E=\kappa=\mathbf F_p(t)^{\mathrm{perf}}\) valued at infinity, \(|t|>1\), with identity and Frobenius. The bases are empty. The line generated by \(X_2-tX_1\) is wound since \(X_2\mapsto X_2+aX_1\) preserves it only for \(a=0\), even over polynomial rings over a separable closure. Transport to the second line requires \(a=t-t^p\), of norm \(|t|^p>1\).
~~~~

**Scope**  
Used in the resolution argument · thm:c3-not-wound-end

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · EX12

## RES-EX13

**Documented** · gap in a proof

\\S8.7, sketch after Input 8.9, p.~43.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
The orbit sketch chooses a complete algebraically closed valued field \(M\) with prescribed residue field \(\kappa\).
~~~~

**Correction or proposal**

~~~~text
The exposition disclaims a full proof of this section. For terminal non-woundness use attainment with the residue and immediate extension inputs followed by the strict Taylor estimates and restricted transporter bound. This bypasses the auxiliary field. No general orbit assertion is inferred from the sketch.
~~~~

**Evidence**

~~~~text
The residue field of any algebraically closed valued field is algebraically closed. Lift a monic polynomial to the valuation ring and split it. Every root is integral, since a root of norm greater than one would have strictly dominant highest term. Reduction gives a splitting, impossible for instance for \(X^p-t\) over \(\mathbf F_p(t)\).
~~~~

**Scope**  
Used in the resolution argument · thm:c3-not-wound-end

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · EX13
