# Kollar, Maps between local Picard groups (2016)

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

4 documented

## TT-C6-SF-KOLLAR33-ZERO

**Documented** · strict positivity is not implied by the listed conditions

Definition 3.3, printed p.468, first paragraph and conditions (1.a--c)

*Version*  
Original journal PDF, Algebraic Geometry 3(4), 461--495; official https://content.algebraicgeometry.nl/2016-4/2016-4-022.pdf; accessed 13 December 2026; 507240 bytes; SHA-256 4305f6b37b8a8a82036f6b44d4c693ad0fcc7171e9f1f4a7a5d2ddfefde0d35d.

**Reading or claim**

~~~~text
The paragraph first writes \(0<\dim_k H_x^2(X,\mathcal O_X)<\infty\), then says that this holds under (1.a--c): finite residue-field extension, \(S_2\), and pure dimension at least three.
~~~~

**Correction or proposal**

~~~~text
Under (1.a--c), assert \(0\leq\dim_k H_x^2(X,\mathcal O_X)<\infty\). Strict positivity is the separately specified interesting case, not a consequence of those three conditions.
~~~~

**Evidence**

~~~~text
Take \(X=\operatorname{Spec}k[t_1,t_2,t_3]_{(t_1,t_2,t_3)}\) with its closed point. Its residue field is \(k\); it is regular, hence \(S_2\), and pure of dimension three. The regular sequence \(t_1,t_2,t_3\) gives depth three and \(H_x^2(X,\mathcal O_X)=0\). Thus the displayed strict lower bound fails. The immediately following sentence in the source itself gives this vanishing for depth at least three.
~~~~

**Scope**  
What still holds: The finite-dimensional representability criterion and the intended finiteness assertion remain valid, with zero permitted. The current tome uses this inclusive condition and independently proves the relevant finiteness using SGA2 VIII.2.3; no theorem conclusion in this tome changes.

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-809024026f5d50) · C6-SF-KOLLAR33-ZERO

## TT-C6-SF-KOLLAR41-ZERO

**Documented** · omitted common zero in the Serre-vanishing formula

Example4.1, sentence between equations(4.1.2) and(4.1.3)

*Version*  
Same original journal PDF and SHA256 as the preceding finding; printed page469 actually viewed.

**Reading or claim**

~~~~text
The displayed consequence of ampleness is only \(H^1(E,L^n)=H^2(E,L^n)\) for \(n\gg0\), followed by an isomorphism assertion for successive Picard groups.
~~~~

**Correction or proposal**

~~~~text
Write \(H^1(E,L^n)=H^2(E,L^n)=0\) for \(n\gg0\).
~~~~

**Evidence**

~~~~text
Equality of the two cohomology groups alone does not give the asserted Picard isomorphism. Serre vanishing gives the stronger fact that both groups vanish, and the long exact sequence of(4.1.2) then gives that isomorphism.
~~~~

**Scope**  
What still holds: The intended formal Picard stabilization remains valid. The printed equality is not asserted to be false; it is missing the vanishing needed by the next step.

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-809024026f5d50) · C6-SF-KOLLAR41-ZERO

## TT-C6-SF-KOLLAR41-AMBIENT

**Documented** · wrong ambient scheme in the line bundle and infinitesimal thickening

Example4.1, the two sentences preceding equation(4.1.2)

*Version*  
Original journal PDF, https://content.algebraicgeometry.nl/2016-4/2016-4-022.pdf; SHA2564305f6b37b8a8a82036f6b44d4c693ad0fcc7171e9f1f4a7a5d2ddfefde0d35d; printed page469 actually viewed.

**Reading or claim**

~~~~text
After specifying the exceptional Cartier divisor \(E\) on the resolution \(Y\), the text writes \(\mathcal O_X(-E)|_E\), and places \(nE\) on \(X\) with ideal \(\mathcal O_X(-nE)\).
~~~~

**Correction or proposal**

~~~~text
Use \(L=\mathcal O_Y(-E)|_E\), and let \(nE\subset Y\) be defined by \(\mathcal O_Y(-nE)\).
~~~~

**Evidence**

~~~~text
The exceptional divisor lies on \(Y\), and the immediately preceding ampleness assumption concerns \(\mathcal O_Y(-E)\). The divisor and its powers are therefore sheaves on \(Y\), not on the contracted base \(X\). The unit exact sequence(4.1.2) is the sequence of successive thickenings on \(Y\).
~~~~

**Scope**  
What still holds: The exceptional-divisor localization and formal Picard computations retain their intended meaning.

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-809024026f5d50) · C6-SF-KOLLAR41-AMBIENT

## TT-C6-SF-KOLLAR14-DIRECTION

**Documented** · source and target interchanged in the inverse-image display

Theorem 1.4, printed p.462, final display

*Version*  
Original journal PDF, Algebraic Geometry 3(4), 461--495; official https://content.algebraicgeometry.nl/2016-4/2016-4-022.pdf; accessed 13 December 2026; 507240 bytes; SHA-256 4305f6b37b8a8a82036f6b44d4c693ad0fcc7171e9f1f4a7a5d2ddfefde0d35d.

**Reading or claim**

~~~~text
The displayed map is \(r_Y^X:\mathbf{Pic}^{\mathrm{loc}}(x,X)\to\mathbf{Pic}^{\mathrm{loc}}(y,Y)\), but the conclusion is printed as \((r_Y^X)^{-1}\mathbf{Pic}^{\mathrm{loc}-\tau}(x,X)=\mathbf{Pic}^{\mathrm{loc}-\tau}(y,Y)\).
~~~~

**Correction or proposal**

~~~~text
The correctly typed display is \((r_Y^X)^{-1}\mathbf{Pic}^{\mathrm{loc}-\tau}(y,Y)=\mathbf{Pic}^{\mathrm{loc}-\tau}(x,X)\).
~~~~

**Evidence**

~~~~text
The inverse image must take a subgroup of the declared target and be a subgroup of the declared source. The printed operands have the opposite types. The following paragraph identifies the intended assertion with torsion of the kernel on local Neron--Severi groups.
~~~~

**Scope**  
What still holds: This is a typographical direction correction, not a counterexample to the intended theorem. No use or re-proof of the whole theorem is claimed by this reading; the local component-finiteness input in Definition3.4 is separate.

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-809024026f5d50) · C6-SF-KOLLAR14-DIRECTION
