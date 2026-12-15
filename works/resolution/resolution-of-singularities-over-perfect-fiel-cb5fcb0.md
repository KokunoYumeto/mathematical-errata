# Resolution of singularities over perfect fields of positive characteristic. Frames, patching, and log resolution

Anonymous resolution author

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

22 documented

## RES-PVS7

**Documented** · missing hypothesis

After Definition~14.13, p.~118. Compare the interpretation after Proposition~14.14 on p.~120.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
The unqualified reading that every assigned axis radius is exact is stronger than the visible-axis conclusion.
~~~~

**Correction or proposal**

~~~~text
Use exactness of the ring and relative bounds on visible axes. For the other axes use lower bounds. The visible minimum still gives the asserted full radius formula. Distinguish this radius from preservation of the valuation.
~~~~

**Evidence**

~~~~text
Take \(k[x,y,z]\) with boundary \(x\), trivial torus and empty chain. Use the seminorm supported on \(y=0\) with the normalized \(x\)-adic valuation and \(z\) residually transcendental. Take no old variables, unit old ideals, one cell, \(D=1\), \(0<m<1\). With \(u\) of radius \(e^{-1/2}\) in an exponent-one cube use \(I=(u,y)\). The centre is \(k[u,x/u,y/u,z]\) localized at \((u,x/u,y/u)\), regular with boundary \(u(x/u)\). Assign all axes to \(u\). The \(y\)-axis is visible by the coefficient on \(y/u\). The \(x\) and \(z\) axes preserve at this scale and are nonvisible. The \(z\)-axis already preserves the ring and boundary at radius one. The point itself has \(y\)-axis fixing radius zero.
~~~~

**Scope**  
Used in the resolution argument · prop:c3-gauss-product

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · PVS7

## RES-PVS8

**Documented** · misprint

Definition~14.16, p.~121.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
The denominator is specified as \(0\ne j\in T\) when the finite list is denoted \(\mathcal F\).
~~~~

**Correction or proposal**

~~~~text
Write \(0\ne j\in\mathcal F\).
~~~~

**Evidence**

~~~~text
No \(T\) is among the data of that ratio chart. Proposition~7.3 and the construction in Proposition~14.18 choose the denominator from the list used in the ideal.
~~~~

**Scope**  
Used in the resolution argument · prop:c3-gauss-directions

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · PVS8

## RES-FRT3

**Documented** · missing hypothesis

Definition~4.5(2)--(3), pp.~20--21.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
The torus flow is given one chart, while charts of flows on \(V\) are affine opens covering \(V\).
~~~~

**Correction or proposal**

~~~~text
Read one presentation on the field, repeated on a finite torus-stable affine cover. This agrees with the separate torus entry of the presentation chain and preserves all word formulas.
~~~~

**Evidence**

~~~~text
For \(V=\mathbb P^1\) with its scaling torus, the global torus formula is single but no one affine open covers the variety. Normalized blowups of affine schemes can also be nonaffine.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-d10-localize

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · FRT3

## RES-PVJ2

**Documented** · missing hypothesis

Example~12.7, p.~101.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
The commentary treats zero new scale variables as the LM case even in this one-translation example.
~~~~

**Correction or proposal**

~~~~text
Distinguish the two uses of the letter. A zero-length index tuple requires no translations. In the example use at least one new variable.
~~~~

**Evidence**

~~~~text
The residue transcendence degree is zero but SC still asks for a function from a singleton to the set of new indices.
~~~~

**Scope**  
Used in the resolution argument · lem:theta-new-parameter-torus

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · PVJ2

## RES-PVJ3

**Documented** · missing hypothesis

Example~12.7, pp.~101--102, levels zero and one.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
The two displayed closed-centre rings are called monomial charts. Irrationality occurs in the parenthesis about the first coordinates only.
~~~~

**Correction or proposal**

~~~~text
Impose irrationality on both displayed chart assertions or use the unimodular change with a residue variable. The latter accounts for the residue of \(u^d/x^h\) when the powers have equal value.
~~~~

**Evidence**

~~~~text
Take \(c=|x|^{h/d}\) in either open gap with \(h,d>0\) integers. The Gauss residue of \(u^d/x^h\) is transcendental over \(k\), whereas the displayed residue fields are \(k\). Compare Part 1b Definition 2.6(C3) and the Lean residue integrality clause.
~~~~

**Scope**  
Used in the resolution argument · lem:theta-new-parameter-torus

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · PVJ3

## RES-PVS6

**Documented** · misprint

Lemma~14.11, proof, p.~117.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
The instruction to raise to the exponent \(L/n\) is attached to the range including zero.
~~~~

**Correction or proposal**

~~~~text
Use the indicated raising only for \(1\le n\le\nu\). Handle zero by the unit pair already specified in the statement.
~~~~

**Evidence**

~~~~text
At \(n=0\) this exponent is undefined. The original degree-zero test is automatic, as is \(r^L\le1\) on the indicated interval.
~~~~

**Scope**  
Used in the resolution argument · prop:c3-gauss-fixed

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · PVS6

## RES-PVS2

**Documented** · gap in a proof

Lemma~7.10, p.~49. See the conventions on p.~42.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
The proof evaluates every \(g\in K_B\) as a quotient of maxima, with no regularity condition at the support.
~~~~

**Correction or proposal**

~~~~text
The support is fixed throughout the positive box, with prime extended from the base in the Laurent ring. Use only affine opens containing that support. Each regular function there admits a denominator of nonzero value throughout the box. The statement of continuity and finiteness survives.
~~~~

**Evidence**

~~~~text
Use the affine plane with coordinates \(x,y\), boundary \(x\), the \(x\)-adic seminorm on \(y=0\) and an exponent-one cube. The rational function \(1/y\) is outside every lifted support ring. An affine missing this support cannot be tested by such numerical inequalities.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-gauss-pieces

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · PVS2

## RES-WLT4

**Documented** · gap in a proof

Proposition~10.5(2), p.~76, and its proof, p.~77, paragraph headed extension.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
The proof uses \(|\sigma_2^\prime|=|\rho|^{d_2}|\sigma_2|\) for the extension described by equality of centres.
~~~~

**Correction or proposal**

~~~~text
The norm identity applies to the specially constructed twist. In general use that a bound is equivalent to domination by a log refinement. This depends only on the centre rings. The equivalence conclusion stands.
~~~~

**Evidence**

~~~~text
Take the affine line with boundary \(x=0\) over a perfect field of characteristic \(p>0\), trivial grading and chain. Use the full good open, all five ideals unit, \(e=0,M=1\). Definition~10.1(c) gives \(\Lambda=1\). The round ideal \(\rho\) is unit and the wall is the chart where \(T\) is invertible. Take \(\sigma_2=(1)\) and \(\sigma_2^\prime=(x)\). Both have identity blowup on the wall. At a normalized \(x\)-adic point with \(T=1\) the left side is \(e^{-1}\) and the right side is \(1\) for every twist.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-d10-return

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · WLT4

## RES-WLT5

**Documented** · gap in a proof

Proposition~10.8, Step 5, p.~79.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
The two lifts coincide because \(\Gamma_l(w)=\Gamma_0(w)\).
~~~~

**Correction or proposal**

~~~~text
Choose the same lift, for instance the Gauss lift, or retain the arbitrary member lift in the reference calculation. No uniqueness is needed.
~~~~

**Evidence**

~~~~text
Equality of radii gives the same set of possible lifts. On the cube with \(T\) of radius one, a Gauss lift has \(|T-1|=1\) and the lift specializing \(T\) to one has \(|T-1|=0\). Both can be used when the targets and comparison data are units.
~~~~

**Scope**  
Used in the resolution argument · thm:c3-d10-family

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · WLT5

## RES-PVJ4

**Documented** · missing hypothesis

Proposition~12.5, p.~99, proof opening, compared with Definition~12.4(4).

*Version*  
7 December 2026

**Reading or claim**

~~~~text
On a universal reading, the function fields used here fail Kaplansky's hypothesis A. The parenthetical examples also permit a weaker motivational reading.
~~~~

**Correction or proposal**

~~~~text
Read that hypothesis A may fail, as with the \(t\)-adic group \(\mathbf Z\). The proof passing through algebraic closures still applies.
~~~~

**Evidence**

~~~~text
The proposition covers all finite transcendence degrees. The generating sequence of Cutkosky and Piltant as given in Cutkosky, Mourtada and Teissier, \href{https://doi.org/10.14231/AG-2021-022}{\emph{On the construction of valuations and generating sequences on hypersurface singularities}}, \S9, p.~736, gives a nontrivial full valuation on \(k(x,y)\), group \(\mathbf Z[1/p]\) and residue \(k\) algebraically closed. This satisfies (K1)--(K3) of Blaszczok and Kuhlmann, \href{https://fvkuhlmann.de/MAXIEXT\%20final.pdf}{\emph{On maximal immediate extensions of valued fields}}, pp.~1--2.
~~~~

**Scope**  
Used in the resolution argument · lem:theta-gauss-pair-transport

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · PVJ4

## RES-FRT2

**Documented** · false as stated

Proposition~5.18(d), pp.~34--35. Compare Definition~4.10(2), p.~22.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
In the presence of a unit radius, \(J\mathcal O_z\) is asserted monomial for every stable \(J\).
~~~~

**Correction or proposal**

~~~~text
The last line of the proof gives monomiality of \(\overline{J\mathcal O_z}\), or of \(J\mathcal O_z\) itself with strict stability. Codimension zero and the normalized-blowup applications remain valid.
~~~~

**Evidence**

~~~~text
On \(k[x,y]\) with trivial torus and boundary \(xy=0\) take one family \(x\mapsto x(1+U),y\mapsto y(1+V)\) of radius one. Inverting both multipliers gives the common carrier with two open immersions, and the log differential is invertible. The ideal \(J=(x^3,y^3,x^2y+xy^2)\) contains a power of \(xy\) and has closure \((x,y)^3\) by cubing the missing mixed terms and using the degree valuation. Thus \(J\) is stable. Its cubic part at the origin contains the sum of the mixed terms and neither separately.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-d10-localize

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · FRT2

## RES-PVS3

**Documented** · missing hypothesis

Proposition~7.11(b), proof, p.~49.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
The phrase about all exponents becoming nonnegative needs a restriction to the chosen homogeneous generating lists.
~~~~

**Correction or proposal**

~~~~text
Shift the finitely many generators of the closure on finitely many cube affines. These are the only exponents needed. The chapter does so explicitly.
~~~~

**Evidence**

~~~~text
On \(k[x,\mu,\nu]/(\mu\nu-x)\), take the unit ideal. For each fixed \(n\), \(\mu^n\nu^{n+1}=x^{n+1}\mu^{-1}\) belongs to the shifted ideal and has weight \(-1\).
~~~~

**Scope**  
Used in the resolution argument · lem:c3-gauss-pieces

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · PVS3

## RES-PVJ5

**Documented** · false as stated

Proposition~7.15(h), proof p.~53.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
Coefficients of \(\psi(f)/f-1\) belong to \(\lambda_0(h/f)A\).
~~~~

**Correction or proposal**

~~~~text
Use \(\lambda_0(h/f)S\), since degree \(d>0\) gains the factor \(\lambda_0^d\).
~~~~

**Evidence**

~~~~text
For additive \(x\), \(A=k[x],\theta=0,g=Z,h=f=x(x+1)\), take \(S=A[\lambda_0]\), \(\lambda_0=v/h^N\), \(R^{\prime}=S_{(\lambda_0)}\). In degree two \(v^2/h\) divided by \(\lambda_0\) still depends on \(v\).
~~~~

**Scope**  
Used in the resolution argument · lem:c3-gauss-prepare

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · PVJ5

## RES-PVS10

**Documented** · misprint

Proposition~7.16(c), p.~54, proof. Compare the hypotheses on pp.~53--54.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
For a multiplicative coordinate the indicated multiplier \(1+uX_i\) alone does not give the commutator identity with \(E_i=\alpha(x_i)/x_i-1\).
~~~~

**Correction or proposal**

~~~~text
The full multiplier is \((1+uX_i)/(1+E_i)\), still a formal unit. This is the correction used in the chapter, with unchanged congruence.
~~~~

**Evidence**

~~~~text
Use \(K=k(x,u,v)\), \(R_s=k[x,x^{-1}]\), \(h=1\), \(z=k[x,x^{-1},u,v]_{(u,v)}\), \(q(x)=x(1+X)\), \(\alpha_0(x)=x+Y\), fixing \(u,v\), with \(u^\prime=v\). Then \(E=vY/x\). The identity requires \(g=X/(1+E)\), whereas the single multiplier gives \(X-XE\) and misses the quadratic term.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-gauss-visible

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · PVS10

## RES-PVS1

**Documented** · missing hypothesis

Proposition~7.7(e), p.~46. Compare the positive radii in the opening of \\S7.3.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
Torus invariance and the specified support localization force a Gauss extension in the stated positive-radius convention.
~~~~

**Correction or proposal**

~~~~text
Require each \(v_a\) to be a unit at the support, as it is on the torus. Alternatively admit zero radii in the polynomial maximum rule, specializing the zero variables before evaluation. The fixed positive-radius cube applications are unchanged.
~~~~

**Evidence**

~~~~text
Take any valued \(K\), \(\eta\) its valuation and \(K(v)\) with support ring \(K[v]_{(v)}\), evaluation at zero followed by that valuation. This is a seminorm point with the required support localization. Under \(v\mapsto v(1+X)\) the constant coefficient has the old value and all positive coefficients vanish on the support, also after inversion. Yet \(|v|=0\).
~~~~

**Scope**  
Used in the resolution argument · lem:c3-gauss-inputs

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · PVS1

## RES-PVJ1

**Documented** · missing hypothesis

Remark~12.6(2), p.~100.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
The whole of SC(iii)(a) is replaced by \(c\le\gamma r\).
~~~~

**Correction or proposal**

~~~~text
Retain \(c\le\operatorname{cap}\) and replace only the tests at the bad radii by \(c\le\gamma r\). The latter follows by taking the infimum of those radii, and strict inequality against every bad radius follows since the good endpoint is closed.
~~~~

**Evidence**

~~~~text
The logarithmic translation of \(x=t\) on \(k(x)\) has radius one. Take \(0<\operatorname{cap}<c<1\) and \(\gamma>1\).
~~~~

**Scope**  
Used in the resolution argument · lem:theta-new-parameter-torus

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · PVJ1

## RES-PVJ6

**Documented** · missing hypothesis

Theorem~13.5, Step~4, p.~109.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
The displayed inclusion clearing all affine denominators requires the elementwise exponent convention of Step~3.
~~~~

**Correction or proposal**

~~~~text
Choose \(b\) once, then \(t=t(f)\) for each \(f\), uniformly only over a finite list.
~~~~

**Evidence**

~~~~text
For \(A^{\prime}=k[x,y]\), \(A_m=k[x,y/x]\) with \(x,y/x\) of independent positive values, every element has monomial denominator but no one nonzero polynomial clears all powers of \(y/x\).
~~~~

**Scope**  
Used in the resolution argument · lem:c3-gauss-prepare

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · PVJ6

## RES-PVJ7

**Documented** · missing hypothesis

Theorem~13.5, Step~5, p.~109. See Definition~7.1(8).

*Version*  
7 December 2026

**Reading or claim**

~~~~text
The positive minimum over all listed flows is used without the empty case.
~~~~

**Correction or proposal**

~~~~text
Include one in the set whose minimum is taken.
~~~~

**Evidence**

~~~~text
Take the \(x\)-adic valuation of \(K=K_0=k(x)\), \(A=k[x]\) at \((x)\), no torus variables and no flows. No real minimum exists.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-gauss-prepare

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · PVJ7

## RES-PVS4

**Documented** · gap in a proof

Theorem~7.12, Step~4, p.~50.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
The explanation by split-torus gradings on the residue field alone does not justify homogeneous bases there.
~~~~

**Correction or proposal**

~~~~text
Use the homogeneous prime in the affine algebra. Its homogeneous elements span the localized cotangent space, while differentials of the nonzero homogeneous affine generators span the differentials of the residue field. Extract bases over the residue field. No splitting of that field is needed.
~~~~

**Evidence**

~~~~text
For the cube \(\mu\nu=x\) take \(|\mu|=|x|^{1/2}\) over an \(x\)-adic point, and blow up \((\mu,\nu)\). The reduction parameter \(t=\mu/\nu\) is transcendental of weight two at the Gauss centre. The residue field \(k(t)\) does not split as a direct sum of weights. Its homogeneous rational functions are scalar monomials, yet \(1/(1-t)\) is not Laurent. Adding an ordinary coordinate supported at zero gives a moving axis if required.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-gauss-cells

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · PVS4

## RES-PVS5

**Documented** · gap in a proof

\\S7 conventions, p.~42. Also Lemma~14.7, proof, p.~116.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
The proof by strict shrinkage of the radius in every variable includes zero radii.
~~~~

**Correction or proposal**

~~~~text
Set the zero-radius variables equal to zero after checking membership of every coefficient in the support ring. If all radii vanish the norm is evaluation at the constant term. Shrink the remaining positive radii only.
~~~~

**Evidence**

~~~~text
At \(r=0\) there is no nonnegative radius \(r^\prime<r\), and this also prevents simultaneous strict shrinkage with any zero entry.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-gauss-inputs

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · PVS5

## RES-WLT3

**Documented** · misprint

p.~36, paragraph after Definition~6.1.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
The chart is described as a pullback along \(g^N\colon X_B\to X\).
~~~~

**Correction or proposal**

~~~~text
Use \(\operatorname{Spec}\mathcal O_R\to\mathbb A^1\) given by \(g^N\). Start a new sentence for the projection \(X_B\to X\), with the normalization prescribed in the definition.
~~~~

**Evidence**

~~~~text
The target of multiplication of two coordinates is the affine line. The local function \(g^N\) defines a map from \(\operatorname{Spec}\mathcal O_R\) to that line. The projection of the resulting family is a different map.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-d10-wall

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · WLT3

## RES-WLT6

**Documented** · false as stated

p.~80, after Definition~10.10, read with Lemma~5.4(e) on p.~30.

*Version*  
7 December 2026

**Reading or claim**

~~~~text
The radius \(\rho_{t,W}(w)\) is the largest radius such that the Shilov point \(\eta_r(w)\) is centred at \(x\) and leaves norms of boundary sections unchanged.
~~~~

**Correction or proposal**

~~~~text
Replace largest by supremum. At \(r<r^\prime<\rho\) bound all functions on the normalized pivot chart at \(r^\prime\) by their integral equations, so positive terms at \(r\) are strictly small. The detailed proof precedes the interpolation theorem. The numerical definition and Proposition~10.11 stand.
~~~~

**Evidence**

~~~~text
Use the affine plane with coordinates \(u,y\), boundary \(u=0\), trivial chain and grading, \(t=(1), W=(u,y)\). At \(y=0\) over the \(u\)-adic valuation, the normalized blowup has centre \(x\) at \(u=y/u=0\). For every point centred there the profile is \(\max(|u|,r)\), so the monomial-root test holds with \(m_1=u,m_2=1,N=1\). At the endpoint \(|u|\), the value of \(y/u\) on the Gauss point is one, so the centre is no longer \(x\). It is \(x\) at all smaller radii.
~~~~

**Scope**  
Used in the resolution argument · thm:c3-d10-radius-cube

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · WLT6
