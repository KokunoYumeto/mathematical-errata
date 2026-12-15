# D’Ambrosio, L., &amp; Mitidieri, E. (2025). Characterization of positive superharmonic functions in a half-space (arXiv:2506.02305v1; submitted June 2, 2025; inspected PDF title dated August 15, 2025). arXiv. https://arxiv.org/abs/2506.02305

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## PDE10-S10_FX230_DAMBROSIO_GRADIENT_LOWER_BOUND_01

**Documented** · False universal gradient lower bound caused by a lost cancellation

Appendix A, Proposition A.1(4), equation (89), printed/physical p. 36; correct derivative (81) and norm (83), p. 35; claimed proof pp. 37–38; downstream displayed use p. 33. Actual constants p. 6.

*Version*  
06

**Reading or claim**

~~~~text
For \(N\geq2\), \(0\leq\varepsilon<1\) and distinct \(x,y\in\mathbb R^N_+\), Proposition A.1(4), equation (89), states
\[
 |\nabla_yG_\varepsilon^x(y)|^2\geq
 \left(\frac{C_N^{\prime}}2\right)^2
 \frac{x_N^2}{(\varepsilon^2+|x-y|^2)^N}.
\]
Here \(G_\varepsilon^x\) is the source's regularized positive half-space Green kernel. In its notation, \(a_1=\varepsilon^2+|\widehat x-y|^2\), \(a_2=\varepsilon^2+|x-y|^2\), and \(\widehat x=(x^{\prime},-x_N)\).
~~~~

**Correction or proposal**

~~~~text
Withdraw the global lower estimate (89) as stated. Retain the correct identity
\[
 \frac{|\nabla_yG_\varepsilon^x(y)|^2}{(C_N^{\prime}/2)^2}
 =(A-B)^2|x^{\prime}-y^{\prime}|^2
 +\bigl(x_N(A+B)-y_N(A-B)\bigr)^2,
 \qquad A=a_2^{-N/2},\quad B=a_1^{-N/2}.
\]
Use the triangle inequality, rather than the printed equalities with a plus sign, to justify the upper estimates (87), (88), and (90). In particular, \(A\geq B\) and
\[
 A-B\leq\frac{2Nx_Ny_N}{a_1a_2^{N/2}}
\]
follow from the mean-value bound for the positive power function; these give the same displayed upper bounds after taking absolute values. Any later use of the false global lower estimate, including the two-sided estimate on p. 33, requires a separately proved estimate on its actual region of use. No error is asserted in the tangential derivative on p. 35, which has been checked and is correct.
~~~~

**Evidence**

~~~~text
First take \(N=2\), \(\varepsilon=0\), \(x=(0,1)\), and \(y=(0,2)\). The source definitions give \(C_2=C_2^{\prime}/2=1/(2\pi)\),
\[
 G_0^x((0,t))=C_2\log\frac{t+1}{t-1}\qquad(t>1),
\]
and zero horizontal derivative on this axis. Consequently
\[
 |\nabla_yG_0^x(0,2)|^2=\frac49C_2^2<C_2^2,
\]
whereas the right side of (89) is \(C_2^2\).

There is also a smooth regularized critical-point counterexample: choose \(N=2\), \(x=(0,1/2)\), \(y=(0,1)\), and \(\varepsilon=\sqrt3/2<1\). Then \(a_2=1\), \(a_1=3\), all horizontal derivatives vanish, and the correct derivative (81) gives
\[
 \partial_{y_2}G_\varepsilon^x(y)
 =\frac{C_2^{\prime}}2\left(\frac{3/2}{3}-\frac{1/2}{1}\right)=0.
\]
The claimed right side is instead \((C_2^{\prime}/2)^2/4>0\).

With \(A=a_2^{-N/2}\) and \(B=a_1^{-N/2}\), the true vertical term from (81) is \(x_N(A+B)-y_N(A-B)\). The proof on pp. 37--38 replaces the minus by a plus inside an asserted equality. That replacement can provide an upper bound after the triangle inequality, but cannot prove the claimed lower bound.
~~~~

**Scope**  
What still holds: The positive-kernel and far-source claims 1–3 used in FX remain valid. The gradient upper estimates admit the stated triangle-inequality repair. The global positive lower bound is false. This is not a counterexample to the paper’s main representation theorem; uses of the lower estimate require their own region-specific audit. No unseen journal edition is assessed.

**Attribution**  
The unrelated reviewer tangential-display suspicion was explicitly withdrawn after independent negative checking, and generates no source finding or event. No human expert or formal-machine certification is claimed. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_FX230\_DAMBROSIO\_GRADIENT\_LOWER\_BOUND\_01
