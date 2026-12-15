# Levenberg, N. (2011). Introduction to weighted pluripotential theory (Padova course notes).

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

10 documented

## PDE9-S9_FO221_LEV_02

**Documented** · Wrong variables in the line-domain condition

Printed p. 51, Exercise 1, parenthetical domain condition for the complex-line Hessian test.

*Version*  
06

**Reading or claim**

~~~~text
The map is \(t\mapsto u(z+ta)\), but the parenthesis asks for \(z+ts\in D\) if \(|s|\leq|t|\).
~~~~

**Correction or proposal**

~~~~text
Require \(z+sa\in D\) for all sufficiently small complex \(s\), or on a fixed parameter disk containing zero. Then differentiate the stated map at zero.
~~~~

**Evidence**

~~~~text
The symbol \(a\in\mathbb C^N\) is the fixed line direction; \(s\) is a scalar parameter. For \(N>1\), the printed scalar addition does not even specify the intended vector displacement. It also reverses the role of the variable whose small disk must lie in the domain.
~~~~

**Scope**  
What still holds: The Hessian test and its positive constant factor remain valid.

**Attribution**  
The separate evidence records distinguish independent discoveries from later corroborations and preserve rejected readings. No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FO221\_LEV\_02

## PDE9-S9_FO221_LEV_03

**Documented** · Wrong coordinate in the pluripolar potential

Printed p. 64, remark (3), the potential for the complex coordinate plane.

*Version*  
06

**Reading or claim**

~~~~text
For \(\{(z_1,0)\}\subset\mathbb C^2\), the text proposes \(u=\log|z_1|\).
~~~~

**Correction or proposal**

~~~~text
Use \(u(z_1,z_2)=\log|z_2|\).
~~~~

**Evidence**

~~~~text
At \((1,0)\) the proposed function is zero, not minus infinite. Its singular locus is instead \(\{z_1=0\}\).
~~~~

**Scope**  
What still holds: The statement that this complex line is pluripolar is correct.

**Attribution**  
The separate evidence records distinguish independent discoveries from later corroborations and preserve rejected readings. No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FO221\_LEV\_03

## PDE9-S9_FO221_LEV_04

**Documented** · Unjustified nonconstancy alternative

Printed p. 65, Proposition 8.3, with E an arbitrary subset as declared immediately above.

*Version*  
06

**Reading or claim**

~~~~text
The proposition says that \(\omega^*\) is either identically zero or a nonconstant plurisubharmonic function.
~~~~

**Correction or proposal**

~~~~text
Drop the word nonconstant for arbitrary \(E\), or impose additional hypotheses that actually exclude the constant minus-one case, such as the appropriate relatively compact setting.
~~~~

**Evidence**

~~~~text
For \(E=D\), every admissible function is at most minus one throughout \(D\), and the constant minus one is admissible. Hence \(\omega^*\equiv-1\), which is neither alternative. Even if the subset symbol is read as strict, take \(D\) to be a ball and \(E=D\setminus\{0\}\); the submean inequality forces the same bound at zero.
~~~~

**Scope**  
What still holds: The explicit concentric-ball formula and the pluripolar zero alternative remain valid.

**Attribution**  
The separate evidence records distinguish independent discoveries from later corroborations and preserve rejected readings. No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check; targeted proof recheck. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FO221\_LEV\_04

## PDE9-S9_FO221_LEV_01

**Documented** · Two-sided growth written in place of upper logarithmic growth

Printed pp. 50–51, canonical polynomial examples and the displayed definition of the class L.

*Version*  
06

**Reading or claim**

~~~~text
After giving \(d^{-1}\log|p|\) as a canonical example with an upper logarithmic bound, the class is defined by \(u(z)-\log|z|=O(1)\) as \(|z|\to\infty\).
~~~~

**Correction or proposal**

~~~~text
Use the upper-growth condition \(u(z)\leq\log|z|+O(1)\), or equivalently \(u(z)-\log|z|\leq O(1)\). Reserve lower-growth requirements for the separately stronger class.
~~~~

**Evidence**

~~~~text
For \(N\geq2\), the canonical polynomial \(p(z)=z_1\) has \(\log|p|=-\infty\) at points \((0,R,0,\ldots)\) with arbitrarily large modulus. It satisfies the preceding upper bound but not a two-sided bounded difference. Even the constant subharmonic function zero has logarithmic upper growth but an unbounded negative difference.
~~~~

**Scope**  
What still holds: The intended logarithmic-growth class and its polynomial examples are restored; the explicit family on p. 65 is unaffected.

**Attribution**  
The separate evidence records distinguish independent discoveries from later corroborations and preserve rejected readings. No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FO221\_LEV\_01

## PDE9-S9_FO221_LEV_09

**Documented** · Missing wedge-square factor

Printed/physical53, both the determinant formula for the square and the following explicit quadratic example.

*Version*  
06

**Reading or claim**

~~~~text
The coefficient of the determinant against the displayed positive two-dimensional volume is sixteen; the following quadratic example repeats sixteen.
~~~~

**Correction or proposal**

~~~~text
Replace sixteen by thirty-two in both two-variable square displays. In general the corresponding coefficient is \(4^N N!\) against standard positive volume.
~~~~

**Evidence**

~~~~text
For \(u=|z|^2+|w|^2\), the stated convention gives \(dd^cu=4(dx\wedge dy+ds\wedge dt)\). Its wedge square is \(32\,dx\wedge dy\wedge ds\wedge dt\), since the two degree-two cross terms add. The page explicitly defines the power by the unnormalized wedge product, so there is no implicit division by \(2!\).
~~~~

**Scope**  
What still holds: The qualitative positivity statement is unchanged; this repairs the normalization of the measure.

**Attribution**  
The separate evidence records distinguish independent discoveries from later corroborations and preserve rejected readings. No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FO221\_LEV\_09

## PDE9-S9_FO221_LEV_08

**Documented** · Mixed wedge-order sign

Printed/physical53, the expanded formula for the two-variable form, last mixed term.

*Version*  
06

**Reading or claim**

~~~~text
The last mixed term has the correct derivative coefficient \(u_{\bar z w}\), but a plus sign multiplying the reversed wedge \(d\bar z\wedge dw\).
~~~~

**Correction or proposal**

~~~~text
Keep the already correct derivative and replace the last summand by \(u_{w\bar z}\,dw\wedge d\bar z\); equivalently retain the printed wedge order and insert a minus sign.
~~~~

**Evidence**

~~~~text
The actual enlarged formula prints the derivative in the order \(\partial\bar z\,\partial w\); this already equals \(u_{w\bar z}\) for the stated smooth function. The general formula on52 therefore requires \(2i u_{w\bar z}\,dw\wedge d\bar z\). Reversing the two one-forms contributes a minus sign. For \(u=|z+w|^2\), the mixed coefficient is one and the printed plus sign gives the opposite cross term.
~~~~

**Scope**  
What still holds: The general complex-Hessian identity remains valid; the expanded local formula is repaired.

**Attribution**  
The separate evidence records distinguish independent discoveries from later corroborations and preserve rejected readings. No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FO221\_LEV\_08

## PDE9-S9_FO221_LEV_07

**Documented** · Volume-form orientation sign

Printed/physical53, the first displayed definition of the complex volume form.

*Version*  
06

**Reading or claim**

~~~~text
The volume form is displayed as \((1/(2i))^N dz_1\wedge d\bar z_1\wedge\cdots\wedge dz_N\wedge d\bar z_N\).
~~~~

**Correction or proposal**

~~~~text
Use \((i/2)^N dz_1\wedge d\bar z_1\wedge\cdots\wedge dz_N\wedge d\bar z_N\), or reverse each paired wedge while keeping \(1/(2i)\).
~~~~

**Evidence**

~~~~text
In one dimension, \(dz\wedge d\bar z=-2i\,dx\wedge dy\), so the printed factor gives \(-dx\wedge dy\). For odd dimension the product has the wrong sign for standard positive Lebesgue volume. The later two-dimensional displays use the positive factors \(i/2\).
~~~~

**Scope**  
What still holds: The positivity construction is unchanged once the reference orientation is corrected.

**Attribution**  
The separate evidence records distinguish independent discoveries from later corroborations and preserve rejected readings. No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FO221\_LEV\_07

## PDE9-S9_FO221_LEV_10

**Documented** · Form and density normalization omitted

Printed/physical55, the final Bellman-operator equality immediately before the exercises.

*Version*  
06

**Reading or claim**

~~~~text
The top-degree form \((dd^cu)^N\) is equated directly to the scalar infimum \(\inf_A[\Delta_Au]^N\), with the displayed \(1/N\) normalization in \(\Delta_A\).
~~~~

**Correction or proposal**

~~~~text
For the plurisubharmonic smooth setting write \((dd^cu)^N=4^N N!\bigl(\inf_A[\Delta_Au]^N\bigr)dV\), or explicitly normalize the Monge–Ampère density by that factor.
~~~~

**Evidence**

~~~~text
For a positive complex Hessian, the stated Bellman identity yields \(\inf_A[\Delta_Au]^N=\det H(u)\). Under the source convention the top-degree measure is \(4^N N!\det H(u)\,dV\). Already for \(N=1\), \(u=|z|^2\), the printed scalar is one while \(dd^cu=4\,dx\wedge dy\).
~~~~

**Scope**  
What still holds: Bellman’s determinant identity and the qualitative relation remain valid; the displayed equality needs its measure and constant specified.

**Attribution**  
The separate evidence records distinguish independent discoveries from later corroborations and preserve rejected readings. No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FO221\_LEV\_10

## PDE9-S9_FO221_LEV_06

**Documented** · Rotated gradient called a normal vector

Printed/physical56, Exercise1(b), with the real tangent-space setup on55–56 and the convention on52.

*Version*  
06

**Reading or claim**

~~~~text
The real coefficient vector of \(d^c\rho\) is described as normal to \(\partial D\).
~~~~

**Correction or proposal**

~~~~text
Use the coefficient vector of \(d\rho\) for the real normal. The coefficient vector of \(d^c\rho\) gives the distinguished real tangent direction, equivalently the complex rotation of the normal.
~~~~

**Evidence**

~~~~text
The source convention \(d^c=i(\bar\partial-\partial)\) gives \(d^c\rho=-\rho_y\,dx+\rho_x\,dy\) in one complex dimension. For the unit disk, \(\rho=x^2+y^2-1\), and at \((1,0)\) this is \(2\,dy\). Its coefficient vector is tangent to the circle, whereas \(d\rho=2\,dx\) gives its normal. In higher dimension the same vector is the complex rotation of the real gradient.
~~~~

**Scope**  
What still holds: The real tangent-space formula in part(a) remains correct; the exercise requires this local vector identification repaired.

**Attribution**  
The separate evidence records distinguish independent discoveries from later corroborations and preserve rejected readings. No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FO221\_LEV\_06

## PDE9-S9_FO221_LEV_05

**Documented** · Harmonicity mislabeled by an inequality

Printed/physical56, opening paragraph of Section8.

*Version*  
06

**Reading or claim**

~~~~text
The parenthesis characterizes a real harmonic function by \(\Delta u\geq0\).
~~~~

**Correction or proposal**

~~~~text
Replace the parenthetical inequality by \(\Delta u=0\).
~~~~

**Evidence**

~~~~text
The displayed inequality is satisfied by \(u(z)=|z|^2\), which is strictly subharmonic and is not maximal on a unit ball: the harmonic constant one agrees on the boundary and exceeds it inside.
~~~~

**Scope**  
What still holds: The stated implication from real harmonicity and plurisubharmonicity to pluriharmonicity/maximality is correct.

**Attribution**  
The separate evidence records distinguish independent discoveries from later corroborations and preserve rejected readings. No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FO221\_LEV\_05
