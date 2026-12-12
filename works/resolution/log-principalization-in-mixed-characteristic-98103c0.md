# Log principalization in mixed characteristic over complete local rings with \\(F\\)-finite residue field

Anonymous resolution author

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

9 documented

## RES-EXM4

**Documented** · misprint

Proof of Theorem 14.7, p.~126, line 3554. Compare lines 3573--3581 and Example 14.12, p.~133, line 3724

*Version*  
Supplied LaTeX transcription, Part 2c, 8 December 2026

**Reading or claim**

~~~~text
The opening says that a window step divides the ratio of the unit-ball supremum \(s_i\) to a growth rate by \(\tau\) until the ratio reaches one.
~~~~

**Correction or proposal**

~~~~text
Bound the next ratio by the larger of one and \(\tau\) times the previous ratio. The displayed recurrence on line 3579 already has this direction. The proof and conclusion of Theorem 14.7 stand.
~~~~

**Evidence**

~~~~text
Here \(0<\tau<1\). For \(c_{i+1}=\tau\ell_i\), \(\ell_i\ge c_i\) and \(c_{i+1}>\tau^{r_0M}\), dividing the displayed upper estimate for \(s_{i+1}\) by \(c_{i+1}\) gives \(s_{i+1}/c_{i+1}\le\max\{1,\tau s_i/c_i\}\). For \(s_i/c_i>1\) this is strictly less than \(s_i/c_i\), whereas dividing by \(\tau\) increases it. In Example 14.12, for \(x^2-T^{2a}\) at \(x=T^a\) with \(p\) odd, the chart \(x=T^i x_i\) gives supremum \(\tau^{2i}\) and linear norm \(\tau^{a+i}\) for \(0\le i\le a\). The ratio \(\tau^{i-a}\) is multiplied by \(\tau\) at each step.
~~~~

**Scope**  
Used in the resolution argument · thm:c3-order-drop

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · EXM4

## RES-EX1

**Documented** · missing hypothesis

\\S10.1, Lemma 10.1(b), pp.~79--80, lines 2232--2236, 2248

*Version*  
Supplied LaTeX transcription, Part 2c, 8 December 2026

**Reading or claim**

~~~~text
On a quasi-compact open \(U\) of \(X_s\), a normalized blowup \(U'\to U\) supported on the boundary can be realized in \(X_t\) with the models seeing each other near every valuation interior to the tube of \(U\).
~~~~

**Correction or proposal**

~~~~text
Keep realization. Forward seeing requires local factorization after log blowup. Reverse seeing requires log regularity at the lifted centre since \(s\) is principal upstairs. The mutual assertion holds for log blowups on the log regular locus.
~~~~

**Evidence**

~~~~text
The proof uses a log blowup on a log regular open. Take torus rank zero, \(X=U=X_s=\mathbb P^1_{\mathbb Z_p}\), \(s=(1)\), boundary \((p)\), and blow up \(P=(p,y)\). Evaluation at \(y=0\) on the generic fibre with \(|p|=\exp(-1)\) lies in the interior of the whole tube and centres at \(P\). The normal chart \(y=pu\) has an affine line over \(P\). All log ideals there are principal powers of \(p\). Forward seeing would principalize \(t\) locally by the log refinements of (a), all isomorphisms here. The induced lift to \(X_t\) lands locally in \(U'\) by properness of the blowup and separatedness. This gives a local section of the blowup, inverse on a dense open and hence everywhere on the restriction by separatedness, contradicting the fibre.
~~~~

**Scope**  
Used in the resolution argument · prop:c7-seeing

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · EX1

## RES-EXM3

**Documented** · misprint

\\S13.5, proof of Theorem 13.11, p.~119, line 3327. Compare \\S10, p.~78, line 2220 and \\S11.5, p.~94, line 2704

*Version*  
Supplied LaTeX transcription, Part 2c, 8 December 2026

**Reading or claim**

~~~~text
The displayed collar \(\psi=\min_j\{x_j-a'_j,b'_j-x_j\}\) is called a coordinate-generated log function.
~~~~

**Correction or proposal**

~~~~text
Use a level function in the sense of \S10, a difference of log functions. Rational constants come from the unit and boundary. Products and rational powers give sums and positive scaling. Interchange the two terms to negate. For a maximum clear denominators, take a common denominator ideal and sum the numerator ideals. Negation then gives minima. The seeing rules preserve the indices at each step, so the slicing and gluing proof of Theorem 13.11 stands.
~~~~

**Evidence**

~~~~text
A log function in \S11.5 has the form \(\log|I|/d\) for a stable admissible ideal \(I\) and \(d\ge1\). It is nonpositive at every centred valuation. In the first cube over \(\operatorname{Spec}\mathbf Z_p\), with \(\pi=(p)\) and \(|p|=e^{-1}\), the Gauss extension with \(|\mu|=e^{-1/2}\) has a centre since \(\mu,p/\mu\) are bounded. Take the box \([-3/4,-1/4]\), the entire seeing neighbourhood with unit data, face distance \(1/8\), and \(a'=-23/32,\ b'=-9/32\). These cuts meet both strict requirements. At \(x=\log|\mu|=-1/2\) the proposed \(\psi\) is \(7/32>0\).
~~~~

**Scope**  
Used in the resolution argument · thm:c3-fill

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · EXM3

## RES-EXM5

**Documented** · false as stated

\\S16 opening, p.~136, line 3813, and \\S16.5, p.~140, lines 3991 and 4003--4013. Compare Definition~16.1 and the preceding extension convention, pp.~136--137, lines 3820--3829.

*Version*  
Supplied LaTeX transcription, Part 2c, 8 December 2026

**Reading or claim**

~~~~text
The last application of \(P_m(\Lambda)\) to the tail is described as leaving \(W_b\) unchanged near the strict transform of \(D_0\). A neighbourhood isomorphism over \(X\) is too strong for the specified construction.
~~~~

**Correction or proposal**

~~~~text
Preserve the crossings on a common open after a log blowup as in Definition~16.1. Theorem~F, p.~141, lines 4021--4027, needs precisely this weaker extension and is unaffected.
~~~~

**Evidence**

~~~~text
Take \(X=W_a=\mathbf A^1_{\mathbf Z_p}\) with coordinate \(h\), boundary \((p)\), label \(h=0\), no tail or extra ideals, \(a=b=(1)\), the whole original open, \(r=1\) and levels \(0,1,2,3,4\). The identity is a Frobenius lift on the base. The crossings and first tail requirements hold on the identity model. The branch is regular with unit conductor and unit centre, giving \(L=(p)\), \(J=(p,h)\). On the chart of the lifted blowup at the strict branch, \(h=p^eu\), the ring \(\mathbf Z_p[u]\) is already normal. For sufficiently large \(\nu>e\), the numerator \(A^\prime\) extends up to an invertible factor as \((h,p^{\nu+2})=p^e(u,p^{\nu+2-e})\). At \((p,u)\) the last factor is proper with no nonunit common divisor. The normalized \(p\)-adic sphere point supported at the generic point of the branch has this centre, and its ratio of norms is at most \(\exp(-1)\). It is thus in the smaller protected region. The construction principalizes the numerator on the prescribed open and maintains this on any further log blowup. A neighbourhood isomorphism at its centre would contradict nonprincipality.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-enlarged-ratio

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · EXM5

## RES-EXM1

**Documented** · missing hypothesis

\\S4, Proposition 4.4, p.~13, lines 397 and 401, and Proposition 4.6, p.~15, lines 444 and 448. Compare pp.~11--12, lines 344--354, and \\S8, p.~41, line 1223

*Version*  
Supplied LaTeX transcription, Part 2c, 8 December 2026

**Reading or claim**

~~~~text
Every distinguished chart lift agrees modulo its equation with some Teichm\"uller lift. For each test function and precision a monic polynomial splits on evaluation at every such lift, and the roots and Teichm\"uller partners approximate one another in both directions. The standing conditions of line 344 alone are insufficient.
~~~~

**Correction or proposal**

~~~~text
Assume the fraction field of \(O^\flat\) algebraically closed for these assertions and for the sharp representatives in \S7.1. The large ring of Proposition 4.1 has this property. Theorem 5.4 and Theorem B expressly require a large ring, and \S8 fixes it for the window. The transfer and principalization arguments stand with that choice.
~~~~

**Evidence**

~~~~text
Take \(p=2,\ k=\mathbf F_2(s)^{\mathrm{perf}}\) and the valuation ring \(O^\flat\) of the Hahn field \(k((t^{\mathbf R}))\). The ring is perfect and complete, with every required radius and infinite residue field. Put \(\xi=2-[t]\), \(S=\mathbf Z_2[x,y]^{\wedge}_{(2,x)}\), \(E=2-x\). This is a strict chart with basis \(x,y\) modulo \(2\). Use \(j(x)=[t],\ j(y)=1+4[s]\). These prescriptions extend continuously since powers of \((2,[t])\) tend to zero in each Witt component. In \(O_\xi\) the element \(1+4[s]\) has no square root. A root \(1+z\) would satisfy \(z^2+2z=4[s]\), forcing \(|z|=|2|\) by strict dominance when the norms differ. Reducing \(z/2\) would solve \(Y^2+Y=s\) in \(k\). Such a separable root in a purely inseparable extension would already lie in \(\mathbf F_2(s)\), impossible by the simple pole of \(s\) at infinity. Every sharp image is a square by perfection. Thus this lift has no Teichm\"uller partner. The lift with \(j(y)=1\) has a partner, so the polynomial required in Proposition 4.6 must have positive degree. Its splitting at the first lift would force a partner there too.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-mc-roots

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · EXM1

## RES-EXM2

**Documented** · missing hypothesis

\\S8, p.~41, line 1223. Compare Definition 3.3, p.~10, line 311, the untilt-point convention and Proposition 4.2, p.~12, lines 366--369, and Definition 8.1, pp.~41--42

*Version*  
Supplied LaTeX transcription, Part 2c, 8 December 2026

**Reading or claim**

~~~~text
The text invokes Proposition 4.2 for every centred boundary seminorm with boundary norm strictly between zero and one. That proposition also requires \(|t_i|<1\) for all the base parameters.
~~~~

**Correction or proposal**

~~~~text
Require every base parameter to have norm less than one, as in Proposition 4.2. Containment of the base parameters in the boundary ideal ensures this. The term \emph{invertible boundary} in Definition 3.3 includes this containment even though invertibility of the ideal alone need not imply it. Proposition 8.3 and Theorems C and 9.1 impose it, so the applications stand.
~~~~

**Evidence**

~~~~text
Over \(\Lambda=\mathbf Z_p[[t]]\) take the rank-zero frame \(\operatorname{Spec}(\Lambda[v]/(v^9-p))\), with \(\pi=(p)\). The ring is a power series ring in \(t\) over the discrete valuation ring \(\mathbf Z_p[v]/(v^9-p)\) by Eisenstein and finiteness. Thus the frame is faithful and regular with strict normal crossings boundary. It is its own torus window in Definition 8.1, with section \(1\), \(T=(v)\), \(r_0=9\). At the closed point the local dimension is two with perfect residue field. At the generic boundary point it is one, with residue field \(\mathbf F_p((t))\) of \(p\)-degree one. Both meet the bound \(4\cdot2+1=9\). The valuation of the prime \((v)\) is a boundary seminorm with \(0<|p|<1\), \(|t|=1\). By line 366 no untilt point of this frame can induce that seminorm.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-mc-representative

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · EXM2

## RES-EX2

**Documented** · false as stated

\\S9.1, p.~63, line 1798, first two stability assertions citing Part 1a Definition 4.10

*Version*  
Supplied LaTeX transcription, Part 2c, 8 December 2026

**Reading or claim**

~~~~text
Stability requires admissibility and each presentation taking \(L_R\) into \(L_R[[X]]\), hence all coefficients in \(L_R\).
~~~~

**Correction or proposal**

~~~~text
Replace the target in both assertions by coefficients in \(\overline{L_R}\). The printed test is strict stability. See Part 1a Definition 4.10, p.~22 and Theorem 4.17(3), pp.~24--25, Part 2b Corollary 9.2(p3), p.~57 and Part 2c Lemma 9.2, p.~66, line 1899. Proposition 8.12 and minimality of the strictly stable hull stand.
~~~~

**Evidence**

~~~~text
Over a perfect field of characteristic \(p\), take \(k[x,y]\) with weights \(1,0\), \(T=x\), and translate \(y\mapsto y+xZ\) fixing \(x\). For \(L=(x^{p+1},y^{p+1})\) the coefficient \(xy^p\) of \(Z\) in the translated second generator is outside \(L\) even at the origin. Each \(x^iy^{p+1-i}\) has its \((p+1)\)-st power in \(L^{p+1}\), hence belongs to the integral closure. Multiplication preserves coefficient containment there. This local test preserves ideal norms.
~~~~

**Scope**  
Used in the resolution argument · prop:c7-two-tests

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · EX2

## RES-EX17

**Documented** · misprint

\\S9.2, p.~64, line 1823, superseded transcription recorded in correction 017

*Version*  
Supplied LaTeX transcription, Part 2c, 8 December 2026

**Reading or claim**

~~~~text
The old transcription read the boundary product as a product of logarithms.
~~~~

**Correction or proposal**

~~~~text
The log designation restricts the index set \(J\). The substitution \(x_i\mapsto x_i(1+tY_i)\) gives \(b\prod_{i\in J}(1+tY_i)^{\alpha_i}\) as in the corrected transcription. The norm argument stands.
~~~~

**Evidence**

~~~~text
At zero shift such a product for nonempty index set and positive exponents gives zero even in characteristic zero, since each \(\log(1+tY_i)\) has zero constant term. The shifted monomial must specialize to itself.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-mc-sup

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · EX17

## RES-EX21

**Documented** · missing hypothesis

p.~73, line~2078, before Proposition~9.12

*Version*  
Supplied LaTeX transcription, Part 2c, 8 December 2026

**Reading or claim**

~~~~text
In a normal local ring equality of norms of \(J\) and a nonzero \(g\) at all rank-one valuations centred at the closed point implies \(J=(g)\).
~~~~

**Correction or proposal**

~~~~text
Use the Noetherian normal local nonfield case or handle fields separately with \(J\ne0\). Compare integral closures by maximal-centred tests and use normality and reduction modulo the maximal ideal after division by \(g\). Proposition~9.12 in the stated boundary application is unaffected.
~~~~

**Evidence**

~~~~text
For a field \(R=k\), \(J=0\), \(g=1\), the indicated valuations do not exist and the conclusion fails. The preceding boundary hypotheses avoid this example.
~~~~

**Scope**  
Used in the resolution argument · thm:c3-mc-links

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · EX21
