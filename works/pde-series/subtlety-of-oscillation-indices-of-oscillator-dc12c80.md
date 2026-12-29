# Subtlety of oscillation indices of oscillatory integrals of real analytic functions

In-Kyun Kim and Morihiko Saito

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## DIST-KIM_SAITO_2025_01

**Documented** · counterexample

Theorem 3(i), p. 2, inequality (6); in the proof (3.1) and (3.5), p. 4

*Version*  
arXiv:2511.16257v3 (2 June 2026)

**Reading or claim**

~~~~text
For a convenient homogeneous polynomial \(f\) of degree \(d\) in \(n\) variables that is nondegenerate for its Newton polyhedron over \(\mathbb R\), Theorem 3(i) states \(\beta(f)<-n/d\) for even \(n\), also if \(d>n\) or \(f^{-1}(0)=\{0\}\). This is false. For \(f=x_1^d+\dots+x_n^d\) and a product cutoff \(\varphi=\varphi_1(x_1)\cdots\varphi_n(x_n)\) the integral is a product of integrals in one variable, each \(c_d\,\varphi_j(0)\,\tau^{-1/d}(1+o(1))\) with \(c_d=\int_{\mathbb R}e^{it^d}\,dt\neq0\); so \(\beta(f)=-n/d\) for every \(n\). For \(f=x_1^2+x_2^2\) this is stationary phase: \(I(\tau,\varphi)=\pi i\,\varphi(0)/\tau+O(\tau^{-2})\). The error is in (3.1) and (3.5): on the chart \(V_i\) of the blow-up Lebesgue measure pulls back to \(|y_i|^{n-1}\,dy\), not to \(y_i^{n-1}\,dy\); for even \(n\) the blow-up is not orientable.
~~~~

**Correction or proposal**

~~~~text
With \(|y_i|^{n-1}\) the integrand in (3.5) is even in \(y_i\) and the integral does not vanish. Under the hypotheses of Theorem 3, \(\beta(f)=-n/d\) for all \(n\), if \(d>n\) or \(f^{-1}(0)=\{0\}\). This is the homogeneous case of Theorem 2.7 of Cho, Kamimoto and Nose, arXiv:1203.0808 (J. Math. Soc. Japan 65 (2013), 521-562). In polar coordinates the coefficient of \(\tau^{-n/d}\) is \(\varphi(0)\,\frac1d\,\Gamma(n/d)\,(e^{\pi in/(2d)}A_++e^{-\pi in/(2d)}A_-)\), where \(A_\pm\) are the integrals of \(|f|^{-n/d}\) over the parts of the unit sphere with \(f>0\) and \(f<0\); it is not zero in both cases.
~~~~

**Scope**

~~~~text
Theorem 3(ii) (odd \(n\)) is not affected. The authors say in the abstract that there must be an error somewhere. The lower bound \(\beta(f)\ge-n/2\) of the book Distributions, Proposition 9.2.4, would contradict Theorem 3(i) with \(d=2\).
~~~~

**Attribution**  
Found by a run that read the book \*Distributions\* and worked out by a second run, which read the whole paper (both Anthropic Claude Opus 5.6 at effort max); judged by a third (Claude Opus 5.5 at effort max). The coefficients were compared by hand (d = 2, 4) and numerically (d = 3: 2.392237). The authors were written to on 28 December 2026. No human has checked it.

[Source](../../SOURCES.md#src-6c62c97a745c51) · DIST:KIM\_SAITO\_2025\_01 · [Original passage or record](https://kokunoyumeto.github.io/microlocal-analysis-reference/)
