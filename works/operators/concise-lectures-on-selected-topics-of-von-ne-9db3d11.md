# Concise lectures on selected topics of von Neumann algebras

Fumio Hiai

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 reported

## OA-S19

**Reported** · Source reading

A spectral-strip endpoint and its dominating function · pp. 147–149

*Version*  
2020 · arXiv:2004.02383v1

**Reading or claim**

~~~~text
A spectral-strip endpoint and its dominating function
~~~~

**Evidence**

~~~~text
Hiai (2020), Appendix A, Theorem A.7, pp. 147–149. Two printed formulas need correction; the spectral-strip characterization remains valid with those corrections.

For a positive injective self-adjoint operator A, the orbit is t↦A^{it}ξ. At the lower endpoint −iα its extension therefore has value A^αξ. The printed endpoint formula instead gives Aξ=f(−iα). On the one-dimensional space, A=2I, α=2 and ξ=1 give f(−2i)=4 but Aξ=2. The correct formula is A^αξ=f(−iα).

In the forward proof for α=1, the printed estimate |λ^{iz}|²≤λ² on −1≤Imz≤0 fails for 0<λ<1. For example, λ=1/2 and z=0 would give 1≤1/4. The valid estimate is
\[
|\lambda^{iz}|^2=\lambda^{-2\operatorname{Im}z}\leq1+\lambda^2.
\]
For general α>0, replace the right side by 1+λ^{2α}. This is integrable against the vector's spectral measure precisely under the asserted domain hypothesis, since ξ itself is in the Hilbert space. In the continuity argument, the squared difference is bounded by 4(1+λ²), so dominated convergence applies to that corrected function.

The related argument proof treats either sign of the strip height with the corresponding bound 1+λ^{-2a}. Its converse first restricts to the spectral bands [1/n,n], applies scalar boundary uniqueness there, and then passes to the limit in the spectral norms. Consequently it needs neither an assumed global strip bound nor either erroneous printed formula.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S19 · [Original passage or record](https://arxiv.org/abs/2004.02383v1)

## OA-S30

**Reported** · Source reading

Two local qualifications in Hiai's exponential-orbit argument · printed p. 76

*Version*  
2020 · arXiv:2004.02383v1

**Reading or claim**

~~~~text
Two local qualifications in Hiai's exponential-orbit argument
~~~~

**Evidence**

~~~~text
Hiai (2020), version1, the proof of Lemma 8.13 on printed p. 76 and Lemma 8.14 with footnote3 on p. 77.

First, the final shifted-kernel norm estimate on p. 76 omits absolute values around the scalar kernel. The triangle inequality gives the valid estimate
\[
\|f(z)\|\leq\|x\|\int_{\mathbb R}|q_R(s-z)|\,ds
\leq\|x\|e^{R|\operatorname{Im}z|}.
\]
The second inequality is precisely the earlier absolute-value estimate (3) on the same page. This typographical omission does not affect the exponential-orbit conclusion when that estimate is applied correctly.

Second, footnote3 states a Carlson-type uniqueness assertion with radial exponential bounds and zeros at the nonnegative imaginary integers, but without an exponential-type threshold. As printed it is false. The entire function
\[
f(z)=\sinh(\pi z)
\]
is nonzero, vanishes at every \(in\) for integer \(n\geq0\), and satisfies both \(|f(z)|\leq e^{\pi|z|}\) and \(|f(t)|\leq e^{\pi|t|}\) for real \(t\). These estimates follow directly from the two exponentials defining the hyperbolic sine, so they meet the footnote's printed hypotheses.

Lemma 8.14 itself uses the stronger bound in the imaginary direction, uniform in the real coordinate. If \(|h(t+iy)|\leq Ke^{cy}\) for \(y\geq0\), then \(e^{icz}h(z)\) is bounded on the upper half-plane. Its zeros at all positive imaginary integers force it to vanish by the bounded half-plane zero theorem, as proved in the accepted finite-Blaschke argument. The one-strip comparison uses this damping argument and never invokes the false radial-growth version.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S30 · [Original passage or record](https://arxiv.org/abs/2004.02383v1)
