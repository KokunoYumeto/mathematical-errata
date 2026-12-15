# Taylor, M. E. (1991/online revision). Pseudodifferential operators and nonlinear PDE \[Author-hosted revised text\]. Birkhäuser.

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

7 documented

## PDE9-S9_FJ216_TAYLOR_NLIN_05

**Documented** · Missing Fourier prefactor in the kernel integration-by-parts formula

p.10, equation(0.2.3), compared with the exact kernel normalization(0.2.2).

*Version*  
06

**Reading or claim**

~~~~text
Equation(0.2.3) omits \((2\pi)^{-n}\) from its right side.
~~~~

**Correction or proposal**

~~~~text
Retain \((2\pi)^{-n}\). With the independent sign repair the identity is \((x-y)^\alpha K=(-1)^{|\alpha|}(2\pi)^{-n}\int e^{i(x-y)\cdot\xi}D_\xi^\alpha p(x,\xi)\,d\xi\).
~~~~

**Evidence**

~~~~text
Already at \(\alpha=0\), (0.2.3) disagrees with(0.2.2). For \(p(\xi)=e^{-|\xi|^2}\), the integral is nonzero at every real displacement, so this is an actual scalar discrepancy. Reviewer check: At \(\alpha=0\), (0.2.3) contradicts the immediately preceding definition (0.2.2). For \(p(\xi)=e^{-|\xi|^2}\), both integrals are nonzero and differ by exactly \((2\pi)^n\).
~~~~

**Scope**  
What still holds: The off-diagonal smoothness theorem and annular estimates survive with the corrected exact identity.

**Attribution**  
Independent discovery, later corroboration and the corrected literal reading remain explicit. No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FJ216\_TAYLOR\_NLIN\_05

## PDE9-S9_FJ216_TAYLOR_NLIN_06

**Documented** · Missing parity sign in the kernel integration-by-parts formula

p.10, equation(0.2.3), with the differential convention on p.7.

*Version*  
06

**Reading or claim**

~~~~text
The transferred derivative in(0.2.3) lacks \((-1)^{|\alpha|}\).
~~~~

**Correction or proposal**

~~~~text
Insert \((-1)^{|\alpha|}\), independently of the Fourier prefactor.
~~~~

**Evidence**

~~~~text
For one dimension, \(p(\xi)=e^{-\xi^2}\), and displacement \(r\ne0\), \(\int e^{ir\xi}D_\xi p(\xi)\,d\xi=-r\int e^{ir\xi}p(\xi)\,d\xi\). Thus correcting the scalar prefactor alone still gives the wrong sign at first order. Reviewer check: For first order, integration by parts gives \(\int e^{it\xi}D_\xi p\,d\xi=-t\int e^{it\xi}p\,d\xi\). A Gaussian at nonzero \(t\) verifies the sign discrepancy independently of the normalization factor.
~~~~

**Scope**  
What still holds: Absolute-value estimates, including the logarithmic borderline estimate on p.11, remain valid.

**Attribution**  
Independent discovery, later corroboration and the corrected literal reading remain explicit. No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FJ216\_TAYLOR\_NLIN\_06

## PDE9-S9_FJ216_TAYLOR_NLIN_07

**Documented** · Wrong symbol derivative parameter in the formal expansion

p.12, sentence immediately after(0.3.6), compared with Proposition0.3.A.

*Version*  
06

**Reading or claim**

~~~~text
The sentence uses \(\delta=\min(\delta_1,\delta_2)\) for the symbol containing the restricted amplitude terms.
~~~~

**Correction or proposal**

~~~~text
Use the derivative parameter \(\max(\delta_1,\delta_2)\). More precisely the term with index \(\alpha\) lies in \(S^{m-(\rho-\delta_2)|\alpha|}_{\rho,\max(\delta_1,\delta_2)}\); the positive decrement is controlled by \(\delta_2<\rho\).
~~~~

**Evidence**

~~~~text
Take \(\rho=1,\delta_1=1/2,\delta_2=0\), and an amplitude independent of \(y\): \(a(x,y,\xi)=\sum_{j\ge1}e^{i\lambda_j^{1/2}x_1}\phi(\xi/\lambda_j)\), where \(\lambda_j=4^j\) and \(\phi\) has small support near the first coordinate unit vector, equals one there, and the annuli are disjoint. This is an order-zero amplitude with those parameters. Its zeroth expansion term has first \(x_1\) derivative of size \(\lambda_j^{1/2}\) at \(\xi=\lambda_j e_1,x=0\), and is not in \(S^0_{1,0}\). Reviewer check: Already at \(\alpha=0\), let \(n=1\), \(m=0\), \(\delta_1=1/4\), \(\delta_2=0\), \(\rho=3/4\), and \(a(x,y,\xi)=\chi(x)e^{ix\langle\xi\rangle^{1/4}}\), where \(\chi\) is compactly supported and equals one near zero. This is an amplitude in the displayed class. Its diagonal restriction has first base derivative of size \(\langle\xi\rangle^{1/4}\) at zero, so it is not in \(S^0_{3/4,0}\). The proposition itself correctly prints the maximum.
~~~~

**Scope**  
What still holds: The following Proposition0.3.A already has the correct maximum parameter. This is adjacent source context, not part of the selected translation-invariant kernel proof.

**Attribution**  
Independent discovery, later corroboration and the corrected literal reading remain explicit. No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FJ216\_TAYLOR\_NLIN\_07

## PDE9-S9_FJ216_TAYLOR_NLIN_01

**Documented** · Incorrect sign in the Fourier multiplication identity

p.8, the multiplication identity in the paragraph immediately before(0.1.7), with the convention on p.7.

*Version*  
06

**Reading or claim**

~~~~text
The printed identity is \(x^\alpha e^{ix\cdot\xi}=(-D_\xi)^\alpha e^{ix\cdot\xi}\), while \(D_j=(1/i)\partial_j\).
~~~~

**Correction or proposal**

~~~~text
Use \(x^\alpha e^{ix\cdot\xi}=D_\xi^\alpha e^{ix\cdot\xi}\). After integration by parts the derivative transferred to the amplitude carries \((-1)^{|\alpha|}\).
~~~~

**Evidence**

~~~~text
For one coordinate and \(\alpha=1\), \(D_\xi e^{ix\xi}=x e^{ix\xi}\), so the printed right side is \(-x e^{ix\xi}\). At \(x=1,\xi=0\), the two sides are \(1\) and \(-1\). Reviewer check: In one dimension, \(D_\xi e^{ix\xi}=x e^{ix\xi}\); the printed right side for first order is its negative. This does not change the rapid-decay estimate obtained after absolute values.
~~~~

**Scope**  
What still holds: The Schwartz mapping conclusion is unchanged; its absolute-value estimates do not depend on this sign.

**Attribution**  
Independent discovery, later corroboration and the corrected literal reading remain explicit. No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FJ216\_TAYLOR\_NLIN\_01

## PDE9-S9_FJ216_TAYLOR_NLIN_03

**Documented** · Missing parity sign in the transpose-amplitude differentiation

p.9, integration-by-parts display immediately after the auxiliary amplitude definition.

*Version*  
06

**Reading or claim**

~~~~text
The source identifies \(\xi^\alpha p_v(\xi)\) with \((2\pi)^{-n}\int D_x^\alpha(vp)e^{ix\cdot\xi}\,dx\) without a parity sign.
~~~~

**Correction or proposal**

~~~~text
Insert \((-1)^{|\alpha|}\) in the transferred-derivative formula.
~~~~

**Evidence**

~~~~text
For \(n=1\), \(p=1\), \(v=e^{-x^2}\), and \(\xi=1\), integration by parts gives \(\int D_xv\,e^{ix}\,dx=-\int v\,e^{ix}\,dx\), and this Gaussian transform is nonzero. This persists independently of the separate scalar-normalization correction. Reviewer check: For a Schwartz function \(f\), \(\int D_x f(x)e^{ix\xi}\,dx=-\xi\int f(x)e^{ix\xi}\,dx\). A Gaussian and any nonzero frequency show the first-order printed equality has the opposite sign.
~~~~

**Scope**  
What still holds: The subsequent absolute-value symbol estimates remain valid.

**Attribution**  
Independent discovery, later corroboration and the corrected literal reading remain explicit. No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FJ216\_TAYLOR\_NLIN\_03

## PDE9-S9_FJ216_TAYLOR_NLIN_04

**Documented** · Extra factor in the operator-synthesis identity

p.9, last line of equation(0.1.11), compared with its penultimate line and(0.1.12).

*Version*  
06

**Reading or claim**

~~~~text
The last line retains \((2\pi)^{-n}\int a(x,\xi)e^{ix\cdot\xi}\widehat u(\xi)\,d\xi\).
~~~~

**Correction or proposal**

~~~~text
The last line is \(\int a(x,\xi)e^{ix\cdot\xi}\widehat u(\xi)\,d\xi\), with no additional prefactor.
~~~~

**Evidence**

~~~~text
The preceding inner integral is \(\int e^{-ip\cdot\xi}u(x+p)\,dp=e^{ix\cdot\xi}(2\pi)^n\widehat u(\xi)\). It cancels the prefactor exactly. A Gaussian symbol and Gaussian test give a nonzero result, so the extra factor cannot be dropped as a zero-term convention. Reviewer check: In the preceding line, substitution \(y=x+p\) gives \(\int e^{-i\xi\cdot p}u(x+p)\,dp=(2\pi)^n e^{ix\cdot\xi}\widehat u(\xi)\). It cancels the prefactor. The next identity (0.1.12) uses this corrected normalization.
~~~~

**Scope**  
What still holds: The synthesis conclusion(0.1.12) agrees with the repaired last line.

**Attribution**  
Independent discovery, later corroboration and the corrected literal reading remain explicit. No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FJ216\_TAYLOR\_NLIN\_04

## PDE9-S9_FJ216_TAYLOR_NLIN_02

**Documented** · Inconsistent Fourier normalization in the transpose pairing

pp.8--9, equation(0.1.9) and the first definition of the auxiliary amplitude on p.9.

*Version*  
06

**Reading or claim**

~~~~text
With the stated transform \(\widehat u=(2\pi)^{-n}\int e^{-ix\cdot\xi}u(x)\,dx\), the source writes \(\langle v,p(x,D)u\rangle=\langle p_v,\widehat u\rangle\), but defines \(p_v=(2\pi)^{-n}\int v(x)p(x,\xi)e^{ix\cdot\xi}\,dx\).
~~~~

**Correction or proposal**

~~~~text
Remove \((2\pi)^{-n}\) from the definition of \(p_v\), or retain that definition and multiply the right side of(0.1.9) by \((2\pi)^n\).
~~~~

**Evidence**

~~~~text
Under the integral pairing explicitly used in the ensuing kernel formula, take \(n=1\), \(p=1\), and \(u=v=e^{-x^2}\). The left side is \(\sqrt{\pi/2}\), and the printed right side is \((2\pi)^{-1}\sqrt{\pi/2}\). Fubini already gives the unnormalized inner integral as the correct transpose amplitude. Reviewer check: Take \(n=1\), \(p=1\), and nonzero real Gaussian tests \(u=v=e^{-x^2}\). Fourier inversion as printed on page 7 gives \(\langle v,u\rangle=\int\widehat u(\xi)\int v(x)e^{ix\xi}\,dx\,d\xi\). The displayed definition makes the asserted right side equal \((2\pi)^{-1}\langle v,u\rangle\).
~~~~

**Scope**  
What still holds: Only one scalar normalization of the auxiliary pairing is at issue; rapid decrease and the distributional extension remain valid.

**Attribution**  
Independent discovery, later corroboration and the corrected literal reading remain explicit. No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FJ216\_TAYLOR\_NLIN\_02
