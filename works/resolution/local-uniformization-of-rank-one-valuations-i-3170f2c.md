# Local uniformization of rank-one valuations in positive characteristic

Anonymous resolution author

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

9 documented

## RES-EX27

**Documented** · missing hypothesis

\\S2.2, p.~5, definitions before Fact~2.4 and Fact~2.4(i), (ii), (iv) with proof, lines 151--164.

*Version*  
Supplied LaTeX transcription, Part 1b, 7 December 2026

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

[Source](../../SOURCES.md#src-57ce984312b429) · EX27

## RES-EX24

**Documented** · misprint

\\S5.2, p.~21, Lemma~5.4(d), last sentence of the proof, line 681.

*Version*  
Supplied LaTeX transcription, Part 1b, 7 December 2026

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

[Source](../../SOURCES.md#src-57ce984312b429) · EX24

## RES-EX25

**Documented** · false as stated

\\S5.2, p.~21, Lemma~5.5, norm-one clause, line 687. Compare the normalization on line 684 and Proposition~5.7, p.~22, line 727.

*Version*  
Supplied LaTeX transcription, Part 1b, 7 December 2026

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

[Source](../../SOURCES.md#src-57ce984312b429) · EX25

## RES-EX16

**Documented** · gap in a proof

\\S5.2, p.~21, lines 686--694, sentence after Lemma 5.5

*Version*  
Supplied LaTeX transcription, Part 1b, 7 December 2026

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

[Source](../../SOURCES.md#src-57ce984312b429) · EX16

## RES-EX26

**Documented** · false as stated

\\S5.3, p.~23, sentence after the proof of Lemma~5.12. Lines 800 and 796 respectively. Compare Lemma~5.12(5), proof and Proposition~5.13 p.~24.

*Version*  
Supplied LaTeX transcription, Part 1b, 6 and 7 December 2026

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

[Source](../../SOURCES.md#src-57ce984312b429) · EX26

## RES-EX4

**Documented** · gap in a proof

\\S7.3, Proposition 7.4, Step 2(c), p.~34, lines 1191 and 1187

*Version*  
Supplied LaTeX transcription, Part 1b, 6 and 7 December 2026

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

[Source](../../SOURCES.md#src-57ce984312b429) · EX4

## RES-EX5

**Documented** · gap in a proof

\\S7.4, proof of Lemma 7.6, p.~35, lines 1227--1233 and 1223--1229

*Version*  
Supplied LaTeX transcription, Part 1b, 6 and 7 December 2026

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

[Source](../../SOURCES.md#src-57ce984312b429) · EX5

## RES-EX12

**Documented** · missing hypothesis

\\S8.7, Input 8.9, p.~43, lines 1489--1491 and 1485--1487

*Version*  
Supplied LaTeX transcription, Part 1b, 6 and 7 December 2026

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

[Source](../../SOURCES.md#src-57ce984312b429) · EX12

## RES-EX13

**Documented** · gap in a proof

\\S8.7, sketch after Input 8.9, p.~43, lines 1495 and 1491

*Version*  
Supplied LaTeX transcription, Part 1b, 6 and 7 December 2026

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

[Source](../../SOURCES.md#src-57ce984312b429) · EX13
