# Carne, T. K. (2007). Riemann surfaces and discrete groups: Chapter 7, Constructing harmonic functions \[Lent 2007 lecture notes\]. University of Cambridge.

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

4 documented

## PDE10-S10_FM219_CARNE_02

**Documented** · bounded source statement, formula or proof-reference correction

Chapter7 p.2, proof of Proposition7.1.2, local-maximum sentence after the first Taylor display.

*Version*  
03

**Reading or claim**

~~~~text
At a local maximum of \(A+Bz+\overline B\overline z+Cz^2+\overline C\overline z^{\,2}+Dz\overline z+o(|z|^2)\), the source asserts \(B=C=0\) and \(D\leq0\).
~~~~

**Correction or proposal**

~~~~text
Replace \(B=C=0\) by \(B=0\), retaining \(D\leq0\); optionally state the sharper \(D+2|C|\leq0\).
~~~~

**Evidence**

~~~~text
The quadratic \(-2x^2-y^2\) has a strict local maximum at zero and the expansion \(-\tfrac14z^2-\tfrac14\overline z^{\,2}-\tfrac32z\overline z\), so \(C=-1/4\ne0\). The true second-order condition is \(B=0\) and \(D+2|C|\leq0\), which implies the needed \(D\leq0\).
~~~~

**Scope**  
What still holds: The Laplacian contradiction and proposition remain valid; the unnecessary asserted vanishing of the harmonic quadratic coefficient is removed.

**Attribution**  
The exact final claim, evidence and repair are unchanged from the author proposal and separately confirmed by the reviewer. Bounded source-version finding only; no source-wide audit, human-expert review or formal-machine certificate. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_FM219\_CARNE\_02

## PDE10-S10_FM219_CARNE_01

**Documented** · bounded source statement, formula or proof-reference correction

Chapter7 p.3, Exercise2, displayed mollifier definition before parts(a)–(c).

*Version*  
03

**Reading or claim**

~~~~text
\(\phi_\varepsilon(w)=\varepsilon^2\phi(w/\varepsilon)\).
~~~~

**Correction or proposal**

~~~~text
Replace the definition by \(\phi_\varepsilon(w)=\varepsilon^{-2}\phi(w/\varepsilon)\). Then its mass is one, and the intended approximation follows.
~~~~

**Evidence**

~~~~text
With the printed unit mass \(\int_{\mathbb C}\phi\,dA=1\), the substitution \(w=\varepsilon\zeta\) gives \(\int\phi_\varepsilon\,dA=\varepsilon^4\). Thus the constant subharmonic function \(u\equiv1\) has the printed \(u_\varepsilon\equiv\varepsilon^4\), contradicting the claimed convergence \(u_\varepsilon\to u\).
~~~~

**Scope**  
What still holds: The adjacent Perron theorem and its finite-envelope proof are unaffected; our regularization uses the correct normalization from Demailly.

**Attribution**  
The exact final claim, evidence and repair are unchanged from the author proposal and separately confirmed by the reviewer. Bounded source-version finding only; no source-wide audit, human-expert review or formal-machine certificate. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_FM219\_CARNE\_01

## PDE10-S10_FM219_CARNE_04

**Documented** · bounded source statement, formula or proof-reference correction

p2, paragraph after Proposition7.1.3, the claimed local subharmonicity of the globally zero-extended replacement difference

*Version*  
03

**Reading or claim**

~~~~text
The globally defined \(u-u_\Delta\), equal to zero outside \(\Delta\), is said to be locally subharmonic.
~~~~

**Correction or proposal**

~~~~text
Work only inside the comparison disk with \(u-h\), where \(h\) is the Poisson extension. It is locally subharmonic there and has zero boundary values. The maximum principle on that disk, or its elementary quadratic perturbation proof, gives \(u\leq h\). Do not assert local subharmonicity of the zero extension.
~~~~

**Evidence**

~~~~text
Take \(u(z)=|z|^2\) and the unit disk \(\Delta\). Its harmonic replacement is one inside the disk and \(|z|^2\) outside, so the difference is \(|z|^2-1\) inside and zero outside. At \(z=1\) its value is zero, while every sufficiently small centered circle has a negative average because an arc lies strictly inside the disk and all other values are nonpositive. Thus the global difference fails even the local submean inequality at the joining circle.
~~~~

**Scope**  
What still holds: The local-to-global comparison theorem remains valid by this bounded-domain argument. The later Perron theorem is unaffected; our replacement proof verifies joining-circle means directly.

**Attribution**  
The exact final claim, evidence and repair are unchanged from the author proposal and separately confirmed by the reviewer. Bounded source-version finding only; no source-wide audit, human-expert review or formal-machine certificate. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_FM219\_CARNE\_04

## PDE10-S10_FM219_CARNE_03

**Documented** · bounded source statement, formula or proof-reference correction

p3, starred distributional-definition paragraph, quantifier after the pairing display

*Version*  
03

**Reading or claim**

~~~~text
\(\langle\Delta\theta,f\rangle=\langle\theta,\Delta f\rangle\geq0\) for every smooth compactly supported test function \(f\).
~~~~

**Correction or proposal**

~~~~text
Restrict the quantifier to nonnegative real tests \(f\in C_c^\infty\), the standard meaning of a positive distribution.
~~~~

**Evidence**

~~~~text
Applying this to both \(f\) and \(-f\) forces every such pairing to be zero, hence \(\Delta\theta=0\), which characterizes harmonic rather than all subharmonic distributions. For \(\theta(z)=|z|^2\), one has \(\Delta\theta=4\), and any negative nonzero real test violates the printed unrestricted inequality.
~~~~

**Scope**  
What still holds: The intended distributional characterization is restored; the continuous Perron theorem does not use this starred aside.

**Attribution**  
The exact final claim, evidence and repair are unchanged from the author proposal and separately confirmed by the reviewer. Bounded source-version finding only; no source-wide audit, human-expert review or formal-machine certificate. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_FM219\_CARNE\_03
