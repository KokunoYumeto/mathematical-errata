# Taylor, M. E. (1991/online revision). Pseudodifferential operators and nonlinear PDE. Birkhäuser.

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## PDE9-S9_FJ216_TAYLOR_NLIN_08

**Documented** · Wrong differentiation variable in the amplitude estimate

p. 12, equation (0.3.9), derivative on the partial Fourier transform.

*Version*  
06

**Reading or claim**

~~~~text
The left side uses \(D_\eta^\alpha\widehat b(x,\eta,\xi)\), while the right side awards the factor \(\langle\xi\rangle^{-\rho|\alpha|}\).
~~~~

**Correction or proposal**

~~~~text
Replace \(D_\eta^\alpha\) by \(D_\xi^\alpha\).
~~~~

**Evidence**

~~~~text
Choose \(a(x,y,\xi)=\chi(y-x)\), with a nonconstant smooth compactly supported \(\chi\), and \(m=0,\rho=1,\delta_1=\delta_2=0\). Then \(\widehat b(x,\eta,\xi)=\widehat\chi(\eta)\), independent of \(\xi\). At a fixed \(\eta\) where its first derivative is nonzero, the printed estimate with the auxiliary decay order zero would force that nonzero constant to be \(O(\langle\xi\rangle^{-1})\). Reviewer check: Choose \(a(x,y,\xi)=\chi(y-x)\) with a nonconstant compactly supported smooth \(\chi\), and parameters \(m=0\), \(\rho=1\), \(\delta_1=\delta_2=0\). Then the partial transform is \(\widehat\chi(\eta)\), independent of \(\xi\). At a fixed point where its first derivative is nonzero, the printed estimate with first-order \(\alpha\) and the auxiliary decay index zero would force that nonzero constant to be \(O(\langle\xi\rangle^{-1})\).
~~~~

**Scope**  
What still holds: The corrected estimate is the one supplied by the amplitude frequency hypotheses. The adjacent proposition remains valid.

**Attribution**  
Independent discovery, later corroboration and the corrected literal reading remain explicit. No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FJ216\_TAYLOR\_NLIN\_08
