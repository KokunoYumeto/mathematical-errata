# Hörmander, L. (2003). The analysis of linear partial differential operators I: Distribution theory and Fourier analysis (1990 second edition reprinted). Springer.

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## PDE9-S9_FI215_HI_01

**Documented** · False separate-coordinate cancellation for a general quadratic Gaussian

English printed p. 83 / physical p. 98, proof of Theorem 3.3.4, odd-moment sentence; same passage in Russian printed p. 106.

*Version*  
06

**Reading or claim**

~~~~text
The proof says that \(\int_{\mathbb R^n}e^{-\langle Bx,x\rangle/t}x^\alpha e^{-|x|^2}\,dx=0\) whenever some \(\alpha_j\) is odd, although \(B\) is a general complex symmetric matrix with nonnegative real part and is not assumed diagonal.
~~~~

**Correction or proposal**

~~~~text
Use total-degree parity. For total degree \(2m\), differentiate the Gaussian determinant identity with respect to the full symmetric auxiliary damping matrix near \(I\), including its off-diagonal variables. Each derivative contributes a factor \(t\), giving the required \(O(t^{n/2+m})\) mixed-moment estimate. This repairs the Taylor argument without a diagonal assumption on \(B\).
~~~~

**Evidence**

~~~~text
Take \(n=2\), \(B=\begin{pmatrix}2&1\\1&2\end{pmatrix}\), \(t=\tfrac12\), and \(\alpha=(1,1)\). These satisfy the strict positive-definite special case. The integral is \(\int_{\mathbb R^2}x_1x_2e^{-5x_1^2-4x_1x_2-5x_2^2}\,dx=-\pi/(21\sqrt{21})\ne0\). Indeed the rotation \(u=(x_1+x_2)/\sqrt2\), \(v=(x_1-x_2)/\sqrt2\) diagonalizes the exponent as \(7u^2+3v^2\), and \(x_1x_2=(u^2-v^2)/2\). Only odd total degree is forced to vanish by simultaneous reflection. Reviewer check: For \(n=2\), \(B=\begin{pmatrix}1&b\\b&1\end{pmatrix}\), \(b\in\mathbb R,\ 0<|b|<1\), and \(\alpha=(1,1)\), the exact integral is \[\int_{\mathbb R^2}x_1x_2 e^{-x^TBx/t-|x|^2}\,dx=-\frac{\pi b t^2}{2((1+t)^2-b^2)^{3/2}}\ne0.\] This follows by differentiating \(\pi t((1+t)^2-b^2)^{-1/2}\) with respect to \(b\). The corrected moment bounds still prove the stated concentration theorem.
~~~~

**Scope**  
What still holds: The convergence theorems remain valid with the repaired moment argument. The selected positive-time heat-equation identity is an independent pointwise differentiation and does not use the false cancellation.

**Attribution**  
Their independent discovery and later corroboration phases are retained separately; no human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FI215\_HI\_01
