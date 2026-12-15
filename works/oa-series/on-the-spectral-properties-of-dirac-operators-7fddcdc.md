# On the spectral properties of Dirac operators with electrostatic δ-shell interactions

Jussi Behrndt, Pavel Exner, Markus Holzmann and Vladimir Lotoreichik

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## OA7-C7-2192-07

**Documented** · omitted outer annulus in an asserted integral identity

Appendix A, Lemma A.2(ii), printed p.28, annular decomposition and the ensuing integral and geometric-series displays.

*Version*  
Behrndt, J., Exner, P., Holzmann, M., &amp; Lotoreichik, V. (2016). On the spectral properties of Dirac operators with electrostatic delta-shell interactions. Author preprint, mp\_arc 16-74. · 2016 · Author preprint, mp\_arc 16-74 · https://web.ma.utexas.edu/mp\_arc/c/16/16-74.pdf

**Reading or claim**

~~~~text
The annuli \(A_n=\{y\in\Sigma:2^{-n}\leq|x-y|/R_1<2^{-n+1}\}\) are defined for \(n=0,1,\ldots\), but the subsequent identity for the full surface integral and its estimates start their sums at \(n=1\). The annulus \(A_0\) can have positive surface measure under the stated assumptions.
~~~~

**Correction or proposal**

~~~~text
Include \(n=0\) in every annular sum. The same area bound yields \(4kR_1^{2-s}\sum_{n=0}^{\infty}2^{(s-2)n}<\infty\) for \(0<s<2\), so the asserted existence of a uniform bound is unchanged. Equivalently, bound the outer term separately by \(R_1^{-s}\sigma(\Sigma)\). When \(x\in\Sigma\), the annular union is \(\Sigma\setminus\{x\}\); the omitted singleton has surface measure zero, so the integral decomposition is an almost-everywhere one. This additional wording qualification also leaves the conclusion intact.
~~~~

**Evidence**

~~~~text
Take \(\Sigma\) to be the unit sphere in \(\mathbb R^3\), \(R_1=3\), \(x=(3,0,0)\), and \(s=1\). This satisfies the smooth compact boundary hypothesis, \(\Sigma\subset B(0,R_1-1)\) and \(|x|\leq R_1\). Writing \(u=y_1\) on the unit sphere gives \(|x-y|^2=10-6u\) and \(d\sigma=2\pi\,du\) for these rotationally invariant integrands. The outer annulus is \(A_0=\{u\leq1/6\}\), while \(A_1=\{u>1/6\}\) and all \(A_n\) with \(n\geq2\) are empty. Therefore
\[
 \int_\Sigma |x-y|^{-1}\,d\sigma(y)
 =2\pi\int_{-1}^{1}(10-6u)^{-1/2}\,du
 =\frac{4\pi}{3},
\]
but the printed sum starting at one equals
\[
 \int_{A_1}|x-y|^{-1}\,d\sigma(y)
 =2\pi\int_{1/6}^{1}(10-6u)^{-1/2}\,du
 =\frac{2\pi}{3}.
\]
Thus the displayed integral identity is false in an admissible smooth example. The full actual p.28 image was read; this is not an OCR inference.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2192-07
