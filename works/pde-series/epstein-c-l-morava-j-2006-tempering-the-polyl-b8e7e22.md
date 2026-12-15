# Epstein, C. L., &amp; Morava, J. (2006). Tempering the polylogarithm (arXiv:math/0611240v1). https://doi.org/10.48550/arXiv.math/0611240

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## PDE9-S9_FF212_EM_01

**Documented** · Missing integration-by-parts sign in a later convolution rearrangement

arXiv:math/0611240v1, native p. 6, equation (20), compared with p. 5, equation (12).

*Version*  
06

**Reading or claim**

~~~~text
Equation (12) states \(F_s(t)=(-1)^k\Gamma(s+k)^{-1}\int_0^\infty y^{s+k-1}f^{[k]}(y+t)\,dy\). Equation (20), after substituting this into its left side and changing variables, prints the right-side coefficient \(\Gamma(s+k)^{-1}\) without \((-1)^k\).
~~~~

**Correction or proposal**

~~~~text
Restore the coefficient \((-1)^k/\Gamma(s+k)\) on the right side of equation (20).
~~~~

**Evidence**

~~~~text
Equation (12) retains \((-1)^k\), and substitution into (20), followed by \(x=y+t\), preserves that coefficient. For a nonnegative nonzero \(f\in C_c^\infty((-3,-2))\), choose \(s=1/2\) and \(k=1\), strictly inside the printed strip. The initial normalized positive-power formula gives \(F_{1/2}(t)=\Gamma(1/2)^{-1}\int_t^\infty (u-t)^{-1/2}f(u)\,du\ge0\), with a nonzero positive part entirely where \(t<-2\). Thus its pairing against \(K(t)=(1-\chi(t))/(e^{-t}-1)\) is strictly positive. On the test support put \(I(x)=\int_{-\infty}^{x}K(t)(x-t)^{1/2}\,dt\). Differentiation gives \(I'(x)=\tfrac12\int_{-\infty}^{x}K(t)(x-t)^{-1/2}\,dt>0\), where the endpoint singularity is integrable. The printed right side is therefore \(\Gamma(3/2)^{-1}\int I(x)f'(x)\,dx=-\Gamma(3/2)^{-1}\int I'(x)f(x)\,dx<0\). Exponential decay of the kernel at negative infinity and compact support of the test justify all rearrangements absolutely. Restoring the missing sign makes the equality consistent.
~~~~

**Scope**  
What still holds: The used normalized-power construction (11)--(15) is unaffected. The local correction does not refute the polylogarithm continuation theorem.

**Attribution**  
Recovery is not a second discovery. No human-expert or formal-machine certification is recorded. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FF212\_EM\_01
