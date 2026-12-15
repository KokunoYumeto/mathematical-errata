# Solutions: Midterm 2, Math 118B, Winter 2014

John K. Hunter

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

4 documented

## PDE10-S10_FF212_HUNTER_02

**Documented** · missing logarithmic-case qualification

Printed 33; physical 39.

*Version*  
06 · 2014, Winter course

**Reading or claim**

~~~~text
The same prose assigns \(\Gamma\) degree \(2-n\) without restricting the assertion to \(n\geq3\), although the section explicitly includes \(n=2\).
~~~~

**Correction or proposal**

~~~~text
Qualify the kernel homogeneity by \(n\geq3\); state logarithmic homogeneity when \(n=2\). The gradient and Hessian still have degrees \(1-n\) and \(-n\).
~~~~

**Evidence**

~~~~text
Equation (2.12) gives \(\Gamma(x)=-(2\pi)^{-1}\log|x|\) for \(n=2\). Therefore \(\Gamma(tx)=\Gamma(x)-(2\pi)^{-1}\log t\), which is not degree-zero homogeneity. Reviewer check: For \(n=2\), \(\Gamma(x)=-(2\pi)^{-1}\log|x|\), so \(\Gamma(\lambda x)=\Gamma(x)-(2\pi)^{-1}\log\lambda\). At \(|x|=1\) and \(\lambda=2\), the right side is nonzero whereas degree-zero homogeneity would leave the value zero.
~~~~

**Scope**  
What still holds: The two-dimensional logarithmic kernel and its derivatives as displayed remain correct.

**Attribution**  
The six bounded source slips do not refute the selected target results. No human-expert or formal-machine certification is recorded. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_FF212\_HUNTER\_02

## PDE10-S10_FF212_HUNTER_03

**Documented** · electric-field sign slip

Printed 34; physical 40.

*Version*  
06 · 2014, Winter course

**Reading or claim**

~~~~text
The three-dimensional electric-field display has \(E=-x/(4\pi|x|^3)\) although the preceding definition is \(E=-D\Gamma\).
~~~~

**Correction or proposal**

~~~~text
Use \(E=+x/(4\pi|x|^3)\) in that display.
~~~~

**Evidence**

~~~~text
For the stated \(\Gamma(x)=1/(4\pi|x|)\), \(D\Gamma=-x/(4\pi|x|^3)\), hence \(-D\Gamma=+x/(4\pi|x|^3)\). Its outward flux is \(1\), whereas the printed sign gives \(-1\). Reviewer check: Formula(2.12) gives \(\Gamma=1/(4\pi|x|)\), hence \(D\Gamma=-x/(4\pi|x|^3)\) and \(-D\Gamma=+x/(4\pi|x|^3)\). The printed negative field has inward direction and flux \(-1\), contrary to the same section's \(+1\) charge normalization.
~~~~

**Scope**

~~~~text
What still holds: The equation \(-\Delta\Gamma=\delta\), the flux formula and the following Newtonian-potential theorem remain correct.
~~~~

**Attribution**  
The six bounded source slips do not refute the selected target results. No human-expert or formal-machine certification is recorded. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_FF212\_HUNTER\_03

## PDE10-S10_FF212_HUNTER_04

**Documented** · reversed singularity exponent

Printed 35; physical 41.

*Version*  
06 · 2014, Winter course

**Reading or claim**

~~~~text
The sentence immediately after (2.20) writes \(\Gamma(x)=O(|x|^{n-2})\) near zero for \(n\geq3\).
~~~~

**Correction or proposal**

~~~~text
Use \(\Gamma(x)=O(|x|^{2-n})\) for \(n\geq3\).
~~~~

**Evidence**

~~~~text
Equation (2.12) gives a nonzero constant times \(|x|^{2-n}\). In dimension three the ratio of \(\Gamma(x)=1/(4\pi|x|)\) to \(|x|\) is \(1/(4\pi|x|^2)\), which is unbounded at zero. The correct power times the sphere area gives \(r^{2-n}r^{n-1}=r\), as the source’s next boundary estimate requires. Reviewer check: Formula(2.12) gives \(\Gamma(r\omega)=c_n r^{2-n}\) with \(c_n>0\); its ratio to \(r^{n-2}\) is \(c_n r^{4-2n}\), unbounded as \(r\downarrow0\). The intended boundary estimate is correctly \(r^{n-1}r^{2-n}=r\), while the printed potential exponent is false.
~~~~

**Scope**  
What still holds: The punctured-ball boundary term still tends to zero and Theorem 2.25 remains valid with the corrected exponent.

**Attribution**  
The six bounded source slips do not refute the selected target results. No human-expert or formal-machine certification is recorded. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_FF212\_HUNTER\_04

## PDE10-S10_FF212_HUNTER_01

**Documented** · homogeneity sign slip

Printed p. 33 / physical p. 39, unnumbered second-derivative display immediately after (2.14), and the prose after the display of the vanishing Laplacian.

*Version*  
06 · 2014, Winter course

**Reading or claim**

~~~~text
The prose after the display \(\Delta\Gamma=0\) assigns the second derivative degree \(n\).
~~~~

**Correction or proposal**

~~~~text
Replace the degree of \(D^2\Gamma\) by \(-n\).
~~~~

**Evidence**

~~~~text
The unnumbered second-derivative display immediately after the first-derivative formula (2.14) gives terms of degree \(-n\). In dimension three, \(\partial_1^2(1/(4\pi|x|))\) at \(x=te_1\), \(t>0\), is \(1/(2\pi t^3)\), which scales with degree \(-3\), not \(3\). Reviewer check: The displayed formula is \(\partial_{ii}\Gamma(x)=x_i^2/(\alpha_n|x|^{n+2})-1/(n\alpha_n|x|^n)\). Each summand scales as \(\lambda^{-n}\) under \(x\mapsto\lambda x\). At \(x=e_i\) it is nonzero for \(n\ge2\), so the printed positive degree cannot agree. In dimension three, the nonzero value at \(2e_1\) is \(2^{-3}\), not \(2^3\), times its value at \(e_1\).
~~~~

**Scope**  
What still holds: The displayed derivative formula, flux normalization, Green identity and Newtonian potential theorem remain valid.

**Attribution**  
The six bounded source slips do not refute the selected target results. No human-expert or formal-machine certification is recorded. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_FF212\_HUNTER\_01
