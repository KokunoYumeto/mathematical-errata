# Hunter, J. K. (2014). Notes on partial differential equations, Chapter2: Laplace's equation \[Revision datedJune18,2014; exact institutional chapter mirror\]. University of California, Davis.

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

5 documented

## PDE9-S9_FJ216_HUNTER_01

**Documented** · Missing logarithmic exception in the homogeneity statement

Printed p.33 / physical p.16, homogeneity sentence following(2.14).

*Version*  
06

**Reading or claim**

~~~~text
The sentence calls \(\Gamma\) homogeneous of degree \(2-n\) in the preceding scope \(n\ge2\).
~~~~

**Correction or proposal**

~~~~text
Restrict the homogeneity assertion for \(\Gamma\) itself to \(n\ge3\), and state the displayed logarithmic scaling for \(n=2\).
~~~~

**Evidence**

~~~~text
For \(n=2\), the preceding definition is \(\Gamma(x)=-(2\pi)^{-1}\log|x|\), so \(\Gamma(tx)=\Gamma(x)-(2\pi)^{-1}\log t\), not \(\Gamma(x)\), for \(t>0\). The first and second derivatives do have the expected homogeneous degrees. Reviewer check: For \(n=2\), \(x=(1,0)\), and \(\lambda=2\), the potential is zero at \(x\) and equals \(-(2\pi)^{-1}\log2\) at \(2x\), so it is not homogeneous of degree zero.
~~~~

**Scope**  
What still holds: The fundamental solution and its derivative formulas remain valid. This is an endpoint qualification of a prose assertion, not a failure of the Newtonian construction.

**Attribution**  
Independent discovery, later corroboration and the corrected literal reading remain explicit. No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FJ216\_HUNTER\_01

## PDE9-S9_FJ216_HUNTER_02

**Documented** · Wrong sign in the Hessian homogeneity degree

Printed p.33 / physical p.16, last clause of the same homogeneity sentence.

*Version*  
06

**Reading or claim**

~~~~text
The Hessian is said to be homogeneous of degree \(n\).
~~~~

**Correction or proposal**

~~~~text
Replace the degree \(n\) by \(-n\).
~~~~

**Evidence**

~~~~text
The immediately preceding formula has numerator of degree two and denominator of degree \(n+2\), and its other term has degree \(-n\). For a nonzero Hessian value, dilation by \(t\) multiplies it by \(t^{-n}\), not \(t^n\). Reviewer check: The preceding displayed second derivative contains terms \(x_i^2|x|^{-n-2}\) and \(|x|^{-n}\); each scales by \(\lambda^{-n}\). A nonzero such value at a doubled point contradicts scaling by \(2^n\).
~~~~

**Scope**  
What still holds: This is distinct from the logarithmic exception for the undifferentiated two-dimensional kernel. The correct Hessian expression itself is unchanged.

**Attribution**  
Independent discovery, later corroboration and the corrected literal reading remain explicit. No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FJ216\_HUNTER\_02

## PDE9-S9_FJ216_HUNTER_03

**Documented** · Sign inconsistent with the defined electric field

Printed p.34 / physical p.17, displayed three-dimensional electric field.

*Version*  
06

**Reading or claim**

~~~~text
After defining \(E=-D\Gamma\), the source displays \(E=-x/(4\pi|x|^3)\).
~~~~

**Correction or proposal**

~~~~text
Remove the minus sign from the displayed electric field.
~~~~

**Evidence**

~~~~text
Here \(\Gamma(x)=1/(4\pi|x|)\), so \(D\Gamma=-x/(4\pi|x|^3)\) and \(E=+x/(4\pi|x|^3)\). The accompanying outward-force description and flux calculation also require the positive sign. Reviewer check: The source defines \(\Gamma=1/(4\pi|x|)\) in three dimensions, so \(D\Gamma=-x/(4\pi|x|^3)\). Taking its negative gives the outward field, in agreement with the surrounding prose.
~~~~

**Scope**  
What still holds: This physical illustration is not used in the later Hessian proof; the definition and flux normalization remain correct.

**Attribution**  
Independent discovery, later corroboration and the corrected literal reading remain explicit. No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FJ216\_HUNTER\_03

## PDE9-S9_FJ216_HUNTER_04

**Documented** · Reversed exponent in a Newtonian-kernel bound

Printed p.35 / physical p.18, estimate immediately after(2.20).

*Version*  
06

**Reading or claim**

~~~~text
The argument uses \(\Gamma(x)=O(|x|^{n-2})\) near zero for \(n\ge3\).
~~~~

**Correction or proposal**

~~~~text
Use \(\Gamma(x)=O(|x|^{2-n})\).
~~~~

**Evidence**

~~~~text
The exact formula on p.33 is a nonzero constant times \(|x|^{2-n}\). For \(n=3\), its ratio to \(|x|\) tends to infinity. The correct exponent, multiplied by the sphere area \(r^{n-1}\), gives the intended \(O(r)\) boundary estimate. Reviewer check: The explicit positive potential in (2.12) is a nonzero multiple of \(|x|^{2-n}\), whose ratio to \(|x|^{n-2}\) diverges at zero. With the corrected exponent, multiplying by the sphere area gives the stated \(O(r)\) boundary estimate.
~~~~

**Scope**  
What still holds: The boundary limit and Theorem2.25 remain valid after this local estimate is corrected.

**Attribution**  
Independent discovery, later corroboration and the corrected literal reading remain explicit. No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FJ216\_HUNTER\_04

## PDE9-S9_FJ216_HUNTER_05

**Documented** · Incorrect argument of the outward normal

Printed p.39 / physical p.22, middle line in the domain-independence display before Corollary2.27.

*Version*  
06

**Reading or claim**

~~~~text
The middle line replaces \(\nu_j(y)\) by \(\nu_j(x-y)\) in the integral over the boundary of the larger domain.
~~~~

**Correction or proposal**

~~~~text
Retain \(\nu_j(y)\) in every boundary integral.
~~~~

**Evidence**

~~~~text
The normal is a field on that domain boundary, so \(x-y\) need not even belong to its domain. For concentric balls about \(x=0\), evaluating the radially outward extension at \(-y\) reverses the sign and changes the diagonal boundary integral from \(1/n\) to \(-1/n\). The other two lines and the subsequent proof consistently use the normal at \(y\). Reviewer check: The point \(x-y\) need not lie on the domain boundary at all. Even for a centered spherical boundary and \(x=0\), a radial interpretation gives \(\nu(-y)=-\nu(y)\), reversing the integrand. The next line and the full ball computation below use the correct argument.
~~~~

**Scope**  
What still holds: The domain-independence conclusion and the exact coefficient in Corollary2.27 remain correct with the repaired argument.

**Attribution**  
Independent discovery, later corroboration and the corrected literal reading remain explicit. No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FJ216\_HUNTER\_05
