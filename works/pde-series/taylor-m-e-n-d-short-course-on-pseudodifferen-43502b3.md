# Taylor, M. E. (n.d.). Short course on pseudodifferential operators \[Author-hosted notes based on the2008 MSRI course\].

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## PDE9-S9_FJ216_TAYLOR_SHORT_01

**Documented** · Missing minus sign in the inverse-Laplacian heat integral

p.6, equation(1.14), compared with(1.12) and the heat multiplier on p.5.

*Version*  
06

**Reading or claim**

~~~~text
The source writes \(\Delta^{-1}f=\int_0^\infty e^{t\Delta}f\,dt\).
~~~~

**Correction or proposal**

~~~~text
Write \(\Delta^{-1}f=-\int_0^\infty e^{t\Delta}f\,dt\) on that legitimate class, with the usual additional domain qualifications for a general datum.
~~~~

**Evidence**

~~~~text
Choose a nonzero Schwartz function whose Fourier transform is supported in an annulus. The integral converges and has multiplier \(|\xi|^{-2}\), whereas(1.12) and \(\Delta=\sum_j\partial_j^2\) give the multiplier \(-|\xi|^{-2}\). No low-frequency ambiguity is involved. Reviewer check: Take a nonzero Schwartz datum whose Fourier transform is supported in an annulus. The time integral converges in every Schwartz seminorm and has multiplier \(|\xi|^{-2}\). The ordinary Laplacian in the source has multiplier \(-|\xi|^2\), and its preceding equation (1.12) correctly gives \(-|\xi|^{-2}\). Thus the displayed heat-integral equality has the opposite sign, independently of any low-frequency prescription.
~~~~

**Scope**  
What still holds: The displayed heat kernel and the Fourier inverse(1.12) are correct; only this equality has the wrong sign.

**Attribution**  
Independent discovery, later corroboration and the corrected literal reading remain explicit. No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FJ216\_TAYLOR\_SHORT\_01

## PDE9-S9_FJ216_TAYLOR_SHORT_02

**Documented** · Missing parity sign in the differentiated kernel identity

p.7, equation(1.21), compared with definitions(1.9) and(1.22).

*Version*  
06

**Reading or claim**

~~~~text
The right side of(1.21) has no factor \((-1)^{|\alpha|}\), although \(D=(1/i)\partial\).
~~~~

**Correction or proposal**

~~~~text
Insert \((-1)^{|\alpha|}\) into(1.21); its subsequent derivatives and estimates then have the stated meaning.
~~~~

**Evidence**

~~~~text
Set \(\beta=\gamma=0\), take \(\alpha\) to be one coordinate derivative and \(p(\xi)=e^{-|\xi|^2}\). Integration by parts gives \(z^\alpha K=(-1)^{|\alpha|}(2\pi)^{-n}\int D_\xi^\alpha p(\xi)e^{iz\cdot\xi}\,d\xi\), with a nonzero Gaussian value off the corresponding coordinate hyperplane. Reviewer check: For \(\beta=\gamma=0\), one coordinate derivative \(\alpha\), and the Gaussian symbol \(p(\xi)=e^{-|\xi|^2}\), integration by parts gives \[z^\alpha K(x,z)=(-1)^{|\alpha|}(2\pi)^{-n}\int D_\xi^\alpha p(\xi)e^{iz\cdot\xi}\,d\xi.\] The right integral is nonzero when the corresponding coordinate of \(z\) is nonzero. The source convention \(D=(1/i)\partial\) makes the first-order sign negative.
~~~~

**Scope**  
What still holds: The smoothness and size estimates after the formula are unaffected.

**Attribution**  
Independent discovery, later corroboration and the corrected literal reading remain explicit. No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FJ216\_TAYLOR\_SHORT\_02
