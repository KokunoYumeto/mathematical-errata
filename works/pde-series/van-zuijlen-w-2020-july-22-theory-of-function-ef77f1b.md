# van Zuijlen, W. (2020, July 22). Theory of function spaces. Lecture notes. https://www.wias-berlin.de/people/vanzuijlen/docs/LN\_theory\_of\_function\_spaces.pdf

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## PDE10-S10_GL244_VANZUIJLEN_CONSTANT_01

**Documented** · Numerical constant in a Fourier difference-quotient estimate

Printed p. 61, Section 12.4, penultimate displayed derivative estimate after the one-variable remainder bounds.

*Version*  
07

**Reading or claim**

~~~~text
For \(k\in\mathbb N_0\), \(0<|h|\le1\), and \(|\alpha|\le k\), the displayed estimate is
\[
 \left|\partial^\alpha\left(\frac{e^{2\pi ih\xi_j}-1}{h}-2\pi i\xi_j\right)\right|
 \le (2\pi)^k|h|(1+|\xi|)^2.
\]
~~~~

**Correction or proposal**

~~~~text
Replace the constant by a sufficiently large \(C_k\). The choice
\(C_k=(2\pi)^{\max\{k,2\}}\) works for the displayed derivative estimate. Indeed, for \(g_h(t)=(e^{iht}-1)/h-it\),
\[
 |g_h(t)|\le\tfrac12|h||t|^2,\qquad
 |g_h'(t)|\le |h||t|,\qquad
 |g_h^{(m)}(t)|\le |h|^{m-1}\quad(m\ge2).
\]
Substitute \(t=2\pi\xi_j\) and include each chain-rule factor.
The source's Definition 10.1 on p.~45 uses the sum seminorm
\[
 \|\psi\|_{k,\mathcal S}
 =\sum_{|\alpha|\le k}\sup_\xi(1+|\xi|)^k|\partial^\alpha\psi(\xi)|.
\]
For \(E_h(\xi)=(e^{2\pi ih\xi_j}-1)/h-2\pi i\xi_j\), the finite Leibniz sum therefore gives the safe bound
\[
 \|E_h\psi\|_{k,\mathcal S}
 \le\binom{d+k}{k}2^k(2\pi)^{\max\{k,2\}}
 |h|\,\|\psi\|_{k+2,\mathcal S}.
\]
There are \(\binom{d+k}{k}\) outer multiindices, and the sum of the product-rule coefficients for each is at most \(2^k\). No sharpness is claimed. This bound supplies the required convergence; no counterexample to the final seminorm inequality is claimed here.
~~~~

**Evidence**

~~~~text
In dimension one take \(k=0\), \(\alpha=0\), \(h=1\), and \(\xi=1\). Since \(e^{2\pi i}=1\), the left side equals \(2\pi\), while the right side equals \(4\). Thus the printed numerical inequality fails.
~~~~

**Scope**  
What still holds: Schwartz convergence of the difference quotient and the smoothness argument for tempered convolution remain valid after the numerical constant is enlarged. The expanded current translation estimate is proved directly by the integral Taylor formula and does not use this false constant.

**Attribution**  
These are bounded mathematical checks, not human-expert or formal-machine certification. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_GL244\_VANZUIJLEN\_CONSTANT\_01
