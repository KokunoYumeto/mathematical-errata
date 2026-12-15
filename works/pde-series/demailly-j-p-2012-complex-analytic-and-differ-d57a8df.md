# Demailly, J.-P. (2012). Complex analytic and differential geometry (June 21 version).

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

6 documented

## PDE9-S9_FQ223_DEM_01

**Documented** · Wrong theorem reference

Printed/physical p. 141, proof of Corollary 2.11.

*Version*  
06

**Reading or claim**

~~~~text
The proof invokes Theorem 2.9.
~~~~

**Correction or proposal**

~~~~text
Replace the reference by Theorem 2.10.
~~~~

**Evidence**

~~~~text
Item 2.9 on the same page is the definition of CR dimension. The first support theorem actually used is Theorem 2.10, whose statement and complete proof immediately precede the corollary.
~~~~

**Scope**  
What still holds: The support corollary and its intended argument remain valid.

**Attribution**  
Check events recorded: targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FQ223\_DEM\_01

## PDE9-S9_FQ223_DEM_02

**Documented** · Current space in place of the test-form space

Printed/physical p. 142, pairing after equation (2.12).

*Version*  
06

**Reading or claim**

~~~~text
The pairing is asserted for every \(u\in\mathcal D\prime_{p,p}(X)\).
~~~~

**Correction or proposal**

~~~~text
Use compactly supported smooth \((p,p)\)-forms, namely \(u\in\mathcal D^{p,p}(X)\), in the displayed integration-current pairing.
~~~~

**Evidence**

~~~~text
Definitions 2.3 on p. 14 and 3.20 on p. 25 reserve the primed space for currents. An integration current acts on a compactly supported smooth test form; there is no unrestricted pairing of two currents, and the integral over the regular locus is not defined for an arbitrary current.
~~~~

**Scope**  
What still holds: The integration-current theorem is unchanged; the class of its arguments is corrected.

**Attribution**  
Check events recorded: targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FQ223\_DEM\_02

## PDE9-S9_FQ223_DEM_03

**Documented** · Two missing product-rule coefficients

Printed/physical p. 146, Remark 3.5, final polarization identity.

*Version*  
06

**Reading or claim**

~~~~text
The right side subtracts only \(v_jdd^cw_j+w_jdd^cv_j\).
~~~~

**Correction or proposal**

~~~~text
Subtract \(2v_jdd^cw_j+2w_jdd^cv_j\).
~~~~

**Evidence**

~~~~text
The difference \(dd^c(v+w)^2-dd^cv^2-dd^cw^2\) equals \(2dd^c(vw)\). Its product rule contains \(2vdd^cw+2wdd^cv\). With \(v=1\) and \(w=|z|^2\), the printed left side is zero and the printed right side is \(dd^cw\neq0\).
~~~~

**Scope**  
What still holds: The mixed-form construction remains available with the correct polarization identity.

**Attribution**  
Check events recorded: targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FQ223\_DEM\_03

## PDE9-S9_FQ223_DEM_05

**Documented** · Missing argument of a maximum

Printed/physical p. 161, proof of Proposition 5.12, construction for the first inequality.

*Version*  
06

**Reading or claim**

~~~~text
Inside the closed sublevel ball the displayed formula is \(\psi_\ell=\max\{(1-\varepsilon)(\varphi_\ell-1/\ell)+r\varepsilon\}\), while outside it the function equals \(\varphi\).
~~~~

**Correction or proposal**

~~~~text
Insert \(\varphi\) as the other argument: \(\max\{\varphi,(1-\varepsilon)(\varphi_\ell-1/\ell)+r\varepsilon\}\). Choose the smoothing approximation strictly within the stated error tolerance so that this equals \(\varphi\) near the gluing surface.
~~~~

**Evidence**

~~~~text
For the smooth choice \(\varphi_\ell=\varphi=|z|^2\) and \(r=1\), the displayed interior value on the boundary is \(1-(1-\varepsilon)/\ell\), whereas the exterior value is one. Thus the intended continuous plurisubharmonic pasting fails.
~~~~

**Scope**  
What still holds: The semicontinuity theorem survives with the intended maximum construction.

**Attribution**  
Check events recorded: targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FQ223\_DEM\_05

## PDE9-S9_FQ223_DEM_07

**Documented** · Missing modulus in a logarithmic Laplacian

Printed/physical p. 165, §6.10, one-dimensional distribution identity.

*Version*  
06

**Reading or claim**

~~~~text
The one-dimensional sentence prints \((2\pi)^{-1}\Delta\log f=\sum m_j\delta_{a_j}\).
~~~~

**Correction or proposal**

~~~~text
Restore \(\log|f|\) in that sentence.
~~~~

**Evidence**

~~~~text
The preceding two formulas correctly use \(\log|f|\). For \(f(z)=z\), a global single-valued logarithm on a punctured neighborhood does not exist, whereas the locally integrable real logarithmic modulus has the required point source.
~~~~

**Scope**  
What still holds: The divisor formula and its normalization remain valid with the modulus.

**Attribution**  
Check events recorded: targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FQ223\_DEM\_07

## PDE9-S9_FQ223_DEM_06

**Documented** · An undefined extended-value rearrangement at a pole

Printed/physical p.164, the additive displays in Example6.9 and formula(6.9a); the subtracted p.165 display is separately distinguished.

*Version*  
06

**Reading or claim**

~~~~text
The Jensen expression is rearranged as a sum of \(V(a)\) and the integral from zero without a finiteness qualification on \(V(a)\).
~~~~

**Correction or proposal**

~~~~text
Restrict the p.164 additive rearrangement to \(V(a)>-\infty\), or use the valid difference formula at two positive radii. The subtracted p.165 equality may retain its extended-value interpretation; factoring a central zero is an optional way to obtain a finite Jensen formula, not a necessary repair of that extended equality.
~~~~

**Evidence**

~~~~text
For \(V(z)=\log|z-a|\), the positive-radius sphere mean is finite, whereas \(V(a)=-\infty\) and the integral of the normalized density against \(dt/t\) is positive infinity. The additive p.164 right side is therefore undefined. By contrast, the p.165 formula is written with \(\log|f(0)|\) subtracted on the left: for a zero at the center it can consistently read \(+\infty=+\infty\). The earlier implication that this subtracted formula itself requires a separate correction is withdrawn.
~~~~

**Scope**  
What still holds: The Jensen–Lelong theorem, its positive-radius difference formula and the later extended subtracted equality remain valid. The active qualification concerns only the undefined additive arrangement at an infinite negative center value.

**Attribution**  
Check events recorded: targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FQ223\_DEM\_06
