# Demailly, J.-P. (2012). Complex analytic and differential geometry (June 21 version). Institut Fourier, Université de Grenoble I. https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## PDE10-S10_FT226_DEMAILLY_GREEN_LIMIT_01

**Documented** · Limit operator attached to the wrong integral

Printed/physical p. 37, proof of Proposition (4.22), first limiting display after replacing u by its mollification.

*Version*  
06

**Reading or claim**

~~~~text
The proof prints \(\int_{B(0,r)}(\mu\star\rho_\varepsilon)(y)G_r(x,y)\,d\lambda(y)=\lim_{\varepsilon\to0}\int_{B(0,r)}\mu(y)G_r(x,y)\,d\lambda(y)\). The left side still depends on \(\varepsilon\), whereas the integral under the printed right-hand limit does not.
~~~~

**Correction or proposal**

~~~~text
Place the limit on the smoothed integral:\[\lim_{\varepsilon\downarrow0}\int_{B(0,r)}(\mu\star\rho_\varepsilon)(y)G_r(x,y)\,d\lambda(y)=\int_{B(0,r)}G_r(x,y)\,d\mu(y).\]The source’s subsequent zero-extension, convolution and monotone-convergence argument proves this corrected limiting assertion. The measure notation on the right makes clear that no density is assumed.
~~~~

**Evidence**

~~~~text
In real dimension two take \(\Omega=\mathbb R^2\), \(r=1\), \(x=0\) and \(u(y)=(2\pi)^{-1}\log|y|\), with \(u(0)=-\infty\). This proper locally integrable subharmonic function has \(\mu=\Delta u=\delta_0\), and \(G_1(0,y)=(2\pi)^{-1}\log|y|\). For each fixed sufficiently small \(\varepsilon>0\), the left side is \(\int_{B(0,1)}\rho_\varepsilon(y)G_1(0,y)\,dy\), a finite real number because \(\rho_\varepsilon\) is bounded and the logarithmic pole is locally integrable. The right integral against \(\delta_0\) is \(G_1(0,0)=-\infty\). Thus the displayed equality cannot hold for fixed \(\varepsilon\). The limit of the left integral is the intended extended value.
~~~~

**Scope**  
What still holds: Proposition (4.22), its extended Green–Riesz representation and the subsequent Harnack bounds remain valid. The defect is the placement of the limit operator; no selected FT target uses this display.

**Attribution**  
No human-expert or formal-machine certification is claimed. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_FT226\_DEMAILLY\_GREEN\_LIMIT\_01

## PDE10-S10_FT226_DEMAILLY_GREEN_EXTENSION_02

**Documented** · Fixed parameter used instead of the extension variable

Printed/physical p. 37, proof of Proposition (4.22), the two cases in the definition of the zero extension of G\_r(x,y).

*Version*  
06

**Reading or claim**

~~~~text
For fixed \(x\in B(0,r)\), the source defines \(\widetilde G_x(y)=G_r(x,y)\) if \(x\in B(0,r)\), and \(\widetilde G_x(y)=0\) if \(x\notin B(0,r)\). Both printed conditions test \(x\), not the varying point \(y\).
~~~~

**Correction or proposal**

~~~~text
Use the integration variable in the cases:\[\widetilde G_x(y)=\begin{cases}G_r(x,y),&y\in B(0,r),\\0,&y\notin B(0,r).\end{cases}\]The Green kernel has zero boundary trace. The corrected function is continuous away from its pole, agrees with the Green kernel near that pole, and has the support required by the following convolution calculation.
~~~~

**Evidence**

~~~~text
The proof has already fixed \(x\in B(0,r)\). Consequently its first condition holds for every \(y\in\mathbb R^m\), while the zero branch is never selected. This fails to define the claimed extension by zero outside the ball. In the planar center case, the expression \(G_1(0,y)=(2\pi)^{-1}\log|y|\), if continued to \(|y|>1\), is nonzero there, so retaining that expression cannot yield the zero extension needed in the immediately following whole-space convolution identity.
~~~~

**Scope**  
What still holds: The intended zero extension and the Green–Riesz proof remain valid after this variable correction. No new regularity assumption or change to the theorem is required.

**Attribution**  
No human-expert or formal-machine certification is claimed. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_FT226\_DEMAILLY\_GREEN\_EXTENSION\_02
