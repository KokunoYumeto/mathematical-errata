# Lelong, P. (1950). Propriétés métriques des variétés analytiques complexes définies par une équation. Annales scientifiques de l’École Normale Supérieure (3e série), 67, 393–419. https://doi.org/10.24033/asens.984

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

6 documented

## PDE9-S9_FS225_LL50_04

**Documented** · Opposite translation sign in the recentering identity

Printed 413–414 / physical 22–23, the recentering functions in the full proof of Theorem 6.

*Version*  
06

**Reading or claim**

~~~~text
The proof defines \(g_n^M(Q)=f_n(Q-M)\) and identifies its mean at zero with the mean of \(f_n\) at \(M\); the next page repeats \(f_n(Q-M_j)\).
~~~~

**Correction or proposal**

~~~~text
Use \(g_n^M(Q)=f_n(Q+M)\) and the corresponding \(\gamma_j(Q)=f_{n_j}(Q+M_j)\). The continuity proof then has the intended centers; no failure of Theorem 6 is asserted.
~~~~

**Evidence**

~~~~text
The full recentering argument identifies the mean at zero of \(Q\mapsto f_n(Q-M)\) with the mean of \(f_n\) at \(M\). Actual printed413 and414 both retain the minus sign. For \(f(z)=z_1-a\), \(M=(a,0,\ldots,0)\), the recentered value at zero is \(-2a\), although the intended center is a zero. Replacing both arguments by \(Q+M\) gives the intended sphere center. This is a local translation identity repair, not a failure of the continuity result at its operative higher-dimensional scope.
~~~~

**Scope**  
What still holds: True

**Attribution**  
Their individual phases preserve independent discovery, later corroboration and subsequent adjudication; no human-expert or formal-machine certification. Check events recorded: targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FS225\_LL50\_04

## PDE9-S9_FS225_LL50_05

**Documented** · Equality sign in place of the continuation of a polynomial sum

Printed 414 / physical 23, equation (37), immediately before the polynomial-at-infinity construction.

*Version*  
06

**Reading or claim**

~~~~text
The expansion is printed \(P_n=\zeta^n\psi_n+\zeta^{n-1}\psi_{n-1}=\cdots=\zeta^n\Psi\).
~~~~

**Correction or proposal**

~~~~text
Use \(P_n=\zeta^n\psi_n+\zeta^{n-1}\psi_{n-1}+\cdots+\psi_0=\zeta^n\Psi(\zeta^{\prime};\alpha)\).
~~~~

**Evidence**

~~~~text
The actual polynomial display (37) on printed414 places an equality after the first two homogeneous terms, before the ellipsis. The polynomial \(P_2=z_1^2+1\) has a nonzero lower term omitted by that literal equality. The required continuation is a plus sign, followed by the remaining homogeneous terms; the final equality to the rescaled polynomial stays valid.
~~~~

**Scope**  
What still holds: True

**Attribution**  
Their individual phases preserve independent discovery, later corroboration and subsequent adjudication; no human-expert or formal-machine certification. Check events recorded: targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FS225\_LL50\_05

## PDE9-S9_FS225_LL50_06

**Documented** · Auxiliary counting argument left unsubstituted

Printed 415 / physical 24, equation (39b), following the upper endpoint in (39a).

*Version*  
06

**Reading or claim**

~~~~text
Equation (39b) prints \(\nu(M;R)=n-n_1(t)=d\lambda/d\log R\).
~~~~

**Correction or proposal**

~~~~text
Replace \(n_1(t)\) by \(n_1(1/R)\), or explicitly declare \(t=1/R\) at that display. The degree-limit conclusion is unchanged.
~~~~

**Evidence**

~~~~text
The actual (39a) integrates \(n_1(t)/t\) to \(1/R\). Differentiating with respect to \(\log R\) therefore gives \(-n_1(1/R)\). The following (39b) has the correct minus sign but leaves its argument as \(t\). Substituting \(t=1/R\), or explicitly declaring that substitution, repairs the formula. The previously rejected plus-sign suspicion remains rejected.
~~~~

**Scope**  
What still holds: True

**Attribution**  
Their individual phases preserve independent discovery, later corroboration and subsequent adjudication; no human-expert or formal-machine certification. Check events recorded: targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FS225\_LL50\_06

## PDE9-S9_FS225_LL50_01

**Documented** · Wrong volume number in a primary-source reference

Printed393 / physical2, footnote2 bibliographic reference to the 1945 paper.

*Version*  
06

**Reading or claim**

~~~~text
The citation of \emph{Les fonctions plurisousharmoniques} prints volume69 for1945.
~~~~

**Correction or proposal**

~~~~text
Use Annales scientifiques de l’École Normale Supérieure, 3e série, volume62 (1945), with the existing page324/theorem4 locator.
~~~~

**Evidence**

~~~~text
The full source page and enlarged footnote both print69. The actually read Numdam cover of the cited1945 article identifies series3, volume62, pp301–338; the article footer on printed325 also prints LXII. The page324/theorem4 part of the reference is correct.
~~~~

**Scope**  
What still holds: The complete divisor-measure, density and pullback constructions used by the selected entries remain valid. This bounded local source correction does not imply an error in a selected original.

**Attribution**  
Their individual phases preserve independent discovery, later corroboration and subsequent adjudication; no human-expert or formal-machine certification. Check events recorded: targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FS225\_LL50\_01

## PDE9-S9_FS225_LL50_02

**Documented** · Divergent zero lower limits in the order term

Printed403 / physical12, equation(15) and the first integral in equation(18b).

*Version*  
06

**Reading or claim**

~~~~text
Equation(15) replaces \(\nu\log R\) by \(\nu\int_0^R dt/t\); equation(18b) likewise integrates the tangent-cone contribution from zero.
~~~~

**Correction or proposal**

~~~~text
Keep \(\nu\log R\) explicitly as in the first equality of(15), or integrate the order term from a fixed positive reference radius and adjust the constant. A convergent normalized form is \(\lambda(R)=\gamma_M+\nu\log R+(2\pi\tau_{2p-2})^{-1}\int_0^R s(t)t^{-2p}\,dt\), with the convergent excess term defined by(14).
~~~~

**Evidence**

~~~~text
Take \(p=2\), \(f(z_1,z_2)=z_1\), and center0. Then \(\nu=1\), the spherical mean is \(\lambda(R)=\log R+\gamma_M\) with finite \(\gamma_M\), and the noncentral intersection term is zero. Both printed improper integrals diverge at zero: in(18b), \(\sigma_1(t)=\tau_2t^2\), so its first integrand is \(\tau_2/t\). This is independent of the separate missing normalization factor in(18b). No finite-part convention is stated for these ordinary integrals.
~~~~

**Scope**  
What still holds: The complete divisor-measure, density and pullback constructions used by the selected entries remain valid. This bounded local source correction does not imply an error in a selected original.

**Attribution**  
Their individual phases preserve independent discovery, later corroboration and subsequent adjudication; no human-expert or formal-machine certification. Check events recorded: targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FS225\_LL50\_02

## PDE9-S9_FS225_LL50_03

**Documented** · Missing reciprocal unit-ball-volume factor

Printed403 / physical12, equation(18b), compared with(18a) and the unit-ball-volume definition on399.

*Version*  
06

**Reading or claim**

~~~~text
Equation(18b) places coefficients1 and \(1/(2\pi)\) before its two integrals, omitting the reciprocal factor \(\tau_{2p-2}^{-1}\).
~~~~

**Correction or proposal**

~~~~text
Multiply both integral terms in(18b) by \(\tau_{2p-2}^{-1}\), and separately repair the order term as in the preceding finding. Equivalently use the convergent formula stated there.
~~~~

**Evidence**

~~~~text
Equation(18a) gives \(\sigma(R)=\tau_{2p-2}R^{2p-2}d\lambda/d\log R=\sigma_1(R)+s(R)/(2\pi R)\). Therefore \(\lambda^{\prime}(R)=\sigma_1(R)/(\tau_{2p-2}R^{2p-1})+s(R)/(2\pi\tau_{2p-2}R^{2p})\). Even after repairing the separate lower-limit defect, the printed coefficients fail for \(p=2\), \(f(z)=z_1\): \(\tau_2=\pi\), \(\sigma_1(R)=\pi R^2\), and \(s=0\), so the printed derivative is \(\pi/R\) instead of \(1/R\).
~~~~

**Scope**  
What still holds: The complete divisor-measure, density and pullback constructions used by the selected entries remain valid. This bounded local source correction does not imply an error in a selected original.

**Attribution**  
Their individual phases preserve independent discovery, later corroboration and subsequent adjudication; no human-expert or formal-machine certification. Check events recorded: targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FS225\_LL50\_03
