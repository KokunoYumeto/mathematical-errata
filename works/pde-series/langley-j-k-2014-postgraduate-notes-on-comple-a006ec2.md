# Langley, J. K. (2014). Postgraduate notes on complex analysis (updated January 27). University of Nottingham.

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

9 documented

## PDE9-S9_FN220_LANG_01

**Documented** · Wrong boundary approach point

Printed p. 160, proof of Theorem 9.1.7, the boundary case outside the chosen neighborhood.

*Version*  
03

**Reading or claim**

~~~~text
After choosing \(x\notin N_0\), the proof approaches \(x_0\) and asserts that eventually \(z\notin N\).
~~~~

**Correction or proposal**

~~~~text
In this boundary case take \(z\to x\), with \(x\notin N_0\) and \(\overline N\subset N_0\). Then eventually \(z\notin N\), so the constructed barrier equals \(-1\).
~~~~

**Evidence**

~~~~text
The neighborhood \(N\) contains \(x_0\). Approaching \(x_0\) from the domain instead puts \(z\) in \(N\). For a unit disk, choose \(x_0=1\), a small neighborhood of that point and \(x=-1\); a radial approach to \(1\) directly contradicts the printed exclusion. Reviewer check: Here \(N\) is a neighborhood of \(x_0\). A sequence tending to \(x_0\) is eventually in \(N\), so the printed statement cannot justify the displayed bound. The corrected boundary point gives exactly the needed estimate.
~~~~

**Scope**  
What still holds: The boundary-attainment theorem and the barrier argument remain valid after this local variable repair.

**Attribution**  
Independent discoveries and later corroborations are distinguished; the rejected extra limit-point allegation is excluded. No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FN220\_LANG\_01

## PDE9-S9_FN220_LANG_09

**Documented** · Boundary approximation confused with its harmonic extension

Printed p. 163 / physical p. 171, proof of Theorem 9.2.4 after pulling the comparison back from the image domain.

*Version*  
03

**Reading or claim**

~~~~text
The proof writes \(v\le v_n\) inside the disk and \(v(z_0)\le v_n(z_0)\), although \(v_n\) was defined on the boundary circle and \(V_n\) is its Poisson extension.
~~~~

**Correction or proposal**

~~~~text
Write \(v\le V_n\) on the disk and \(v(z_0)\le V_n(z_0)=(2\pi)^{-1}\int_0^{2\pi}v_n(z_0+re^{i\theta})\,d\theta\).
~~~~

**Evidence**

~~~~text
The preceding definition is \(h_n(f(z))=V_n(z)\). Pulling back \(u\le h_n\) therefore gives \(v\le V_n\), and the mean-value equality at the center concerns \(V_n(z_0)\). The boundary integrand correctly remains \(v_n\). Reviewer check: The preceding definition is \(h_n(f(z))=V_n(z)\); therefore pulling back \(u\le h_n\) gives the capital-letter extension. The boundary functions were not defined in the disk interior.
~~~~

**Scope**  
What still holds: The holomorphic-pullback theorem remains valid; this is a repeated symbol-case slip in its local submean proof.

**Attribution**  
Independent discoveries and later corroborations are distinguished; the rejected extra limit-point allegation is excluded. No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FN220\_LANG\_09

## PDE9-S9_FN220_LANG_02

**Documented** · Unjustified zero limit of the original subharmonic function

Printed p. 165, last paragraph of the proof of Lemma 9.2.7.

*Version*  
03

**Reading or claim**

~~~~text
From \(\limsup_{z\to\zeta^*}u(z)\le0\), the proof asserts the existence of a sequence with \(u(z_n)\to0\).
~~~~

**Correction or proposal**

~~~~text
Use \(0\le v(z_n)\le\max\{u(z_n),0\}\to0\) along a domain sequence approaching the good boundary point. The preceding constant-value conclusion for \(v\) then gives \(v\equiv0\).
~~~~

**Evidence**

~~~~text
The admissible function \(u\equiv-1\) has the required boundary upper bound, but no sequence of its values tends to zero. What is needed is the limit of the pasted positive part \(v=\max\{u,0\}\). Reviewer check: The function \(u\equiv-1\) on a disk satisfies every boundary hypothesis but no sequence of its values tends to zero. Its positive part is identically zero, which is the quantity the valid argument actually needs.
~~~~

**Scope**  
What still holds: The bounded maximum principle remains correct. The present proof uses the positive part or the explicit logarithmic exhaustion, without assuming a zero limit of a negative constant.

**Attribution**  
Independent discoveries and later corroborations are distinguished; the rejected extra limit-point allegation is excluded. No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FN220\_LANG\_02

## PDE9-S9_FN220_LANG_08

**Documented** · False inverse implication for angular projection

Printed p. 168, Example 10.1.5, proof of outer regularity, after defining the projected open set.

*Version*  
03

**Reading or claim**

~~~~text
For \(V=\{e^{it}:t\in U\}\), the proof claims that \(\chi_V(e^{it})=1\) implies \(t\in U\).
~~~~

**Correction or proposal**

~~~~text
Use the union of translates \(\bigcup_{k\in\mathbb Z}(U-2\pi k)\) on the fundamental angular interval. Its portion projecting from \(U\setminus B\) has measure at most \(\lambda(U\setminus B)\) by countable subadditivity. This gives the required exceptional-set bound without the false inverse implication.
~~~~

**Evidence**

~~~~text
Angular projection is periodic. Take \(A=\varnothing\), \(B=\varnothing\), and \(U=(2\pi+a,2\pi+a+\delta/2)\) with \(0<a<a+\delta/2<2\pi\). For \(a<t<a+\delta/2\), the projected point belongs to \(V\) but \(t\notin U\), even though all preceding small-measure conditions hold. Reviewer check: Angular projection is not injective. With an empty original boundary set and \(U\) a short interval strictly above \(2\pi\), its projection contains points whose representatives in \((0,2\pi)\) are not in \(U\). Splitting \(U\setminus B\) into fundamental-interval slices and translating each slice preserves length; subadditivity bounds the projected exceptional set by \(\lambda(U\setminus B)\). Thus the needed outer-regularity estimate remains true, while the printed inverse implication is false.
~~~~

**Scope**  
What still holds: The Poisson-integral outer-regularity estimate and the resulting harmonic-measure construction are valid after this measure-theoretic repair.

**Attribution**  
Independent discoveries and later corroborations are distinguished; the rejected extra limit-point allegation is excluded. No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FN220\_LANG\_08

## PDE9-S9_FN220_LANG_03

**Documented** · Boundary set substituted for the domain argument

Printed p. 170, last monotonicity sentence before Lemma 10.1.8; repeated for open sets on p. 171.

*Version*  
03

**Reading or claim**

~~~~text
The monotonicity conclusions are written with third argument \(X\), namely \(\omega(z,B,X)\ge\omega(z,A,X)\), although \(X=\partial_\infty D\).
~~~~

**Correction or proposal**

~~~~text
Use \(\omega(z,B,D)\ge\omega(z,A,D)\) in both the closed-set and open-set monotonicity sentences.
~~~~

**Evidence**

~~~~text
The harmonic measure was defined with an open domain as its third argument. For \(D\) the unit disk, \(X\) is a circle and is not such a domain; the displayed functions are therefore not the functions just defined. Reviewer check: The preceding definition is \(\omega(z,E,D)\). For the unit disk, \(X\) is a circle, not the open domain required by the definition. Inclusion of the admissible continuous boundary functions proves the intended inequalities without any further change.
~~~~

**Scope**  
What still holds: The monotonicity argument by inclusion of the admissible continuous boundary functions is unaffected.

**Attribution**  
Independent discoveries and later corroborations are distinguished; the rejected extra limit-point allegation is excluded. No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FN220\_LANG\_03

## PDE9-S9_FN220_LANG_04

**Documented** · Mixed free boundary variables

Printed p. 171, first displayed boundary comparison in the proof of 10.1.9(c).

*Version*  
03

**Reading or claim**

~~~~text
After quantifying \(\zeta\in X\), the display compares limits at \(\zeta\) with the mismatched values \(f(x)\) and \(g(x)\). The limit on the right already correctly approaches \(\zeta\).
~~~~

**Correction or proposal**

~~~~text
Replace only \(f(x)\) and \(g(x)\) in that displayed comparison by \(f(\zeta)\) and \(g(\zeta)\). Keep both printed limit points \(\zeta\) unchanged. Then \(\limsup_{z\to\zeta}y(z)\le f(\zeta)\le g(\zeta)=\lim_{z\to\zeta}v_g(z)\).
~~~~

**Evidence**

~~~~text
The boundary majorization is pointwise at one boundary point. Choosing \(\zeta\) on the closed set and \(x\) outside it can give different characteristic values, so the mixed-point comparison is not justified. Reviewer check: The boundary comparison must hold at one fixed boundary point. Values of a characteristic function at distinct boundary points can differ. My actual full image confirms the bounded value-variable typo, and rejects the extra author-v1 allegation that the right-hand limit approaches \(x\).
~~~~

**Scope**  
What still holds: The identification of harmonic measure with the Perron function on regular domains remains valid.

**Attribution**  
Independent discoveries and later corroborations are distinguished; the rejected extra limit-point allegation is excluded. No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FN220\_LANG\_04

## PDE9-S9_FN220_LANG_05

**Documented** · Ambient disk used in a relative-boundary containment

Printed p. 174, proof of Theorem 10.1.18, the uniform-radius assertion and the final set description.

*Version*  
03

**Reading or claim**

~~~~text
The proof asserts \(D(x,\rho)\subset V_k\) and describes \(H_j\) by that containment, while each \(V_j\) is only a relatively open subset of \(X\).
~~~~

**Correction or proposal**

~~~~text
Use \(X\cap D(x,\rho)\subset V_k\) and \(H_j=\{x\in X:X\cap D(x,\rho)\subset V_j\}\), with the corresponding distance formulation.
~~~~

**Evidence**

~~~~text
For a unit-disk domain, \(X\) is its boundary circle. No nonempty spherical disk centered on \(X\) is contained in \(V_j\subset X\). The intervening local-cover line correctly includes \(X\cap D(x,2\rho(x))\), revealing the intended relative interpretation. Reviewer check: For a disk domain, its boundary is a circle and contains no ambient disk of positive radius. The preceding local-cover line already includes the intersection with \(X\), and the distance to \(X\setminus V_j\) is precisely the corrected relative-ball condition. The compactness and Lebesgue-number proof therefore survive unchanged.
~~~~

**Scope**  
What still holds: The Lebesgue-number argument and the subadditivity theorem remain valid with relative balls.

**Attribution**  
Independent discoveries and later corroborations are distinguished; the rejected extra limit-point allegation is excluded. No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FN220\_LANG\_05

## PDE9-S9_FN220_LANG_07

**Documented** · Infimum in place of inner-regular supremum

Printed p. 175, proof of Theorem 10.1.18, immediately after the first displayed estimate.

*Version*  
03

**Reading or claim**

~~~~text
The proof says to take the infimum over closed \(H\subset W\) to obtain the measure of \(W\).
~~~~

**Correction or proposal**

~~~~text
Take the supremum over closed \(H\subset W\).
~~~~

**Evidence**

~~~~text
The definition and Theorem 10.1.4(iii) give \(\mu(W)=\sup_{H\subset W,\ H\text{ closed}}\mu(H)\). The infimum is zero because the empty set is allowed, even for \(W=X\) with \(\mu(W)=1\). Reviewer check: The preceding inner-regularity result gives \(\mu(W)=\sup_{H\subset W}\mu(H)\). The infimum is zero because the empty set is admitted, even for \(W=X\) of measure one. The supremum applies the proved pointwise bound to the desired measure; the later finite-cover reduction then gives countable subadditivity.
~~~~

**Scope**  
What still holds: This corrects the final quantifier in the finite-subadditivity argument; the subsequent compactness reduction then yields the countable case.

**Attribution**  
Independent discoveries and later corroborations are distinguished; the rejected extra limit-point allegation is excluded. No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FN220\_LANG\_07

## PDE9-S9_FN220_LANG_06

**Documented** · Undefined set label

Printed p. 175, proof of Theorem 10.1.18, sentence preceding the first harmonic-measure estimate.

*Version*  
03

**Reading or claim**

~~~~text
The sentence invokes openness of \(P_j\), although the sets defined in the proof are \(V_j\).
~~~~

**Correction or proposal**

~~~~text
Replace \(P_j\) by \(V_j\).
~~~~

**Evidence**

~~~~text
No \(P_j\) is introduced. The displayed bound uses \(\omega(z_0,V_j,D)\), and the test functions satisfy \(g_j\le\chi_{V_j}\). Reviewer check: The sets, characteristic-function constraints and harmonic-measure expressions in the surrounding complete proof all use \(V_j\). The estimate follows for those existing open sets; this is an undefined-label slip, not a new theorem defect.
~~~~

**Scope**  
What still holds: The displayed estimate follows from the definitions for the open sets already present.

**Attribution**  
Independent discoveries and later corroborations are distinguished; the rejected extra limit-point allegation is excluded. No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FN220\_LANG\_06
