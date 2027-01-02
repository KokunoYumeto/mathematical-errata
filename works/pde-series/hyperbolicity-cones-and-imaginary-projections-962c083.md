# Hyperbolicity cones and imaginary projections

Thorsten Jörgens and Thorsten Theobald

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## PDE2-JOERGENS_THEOBALD_2018_01

**Documented** · counterexample

Theorem 4.2, p. 9 of the arXiv version, with Lemma 4.3 (1) and (3), pp. 9 and 10, and the first of the remarks after the theorem

*Version*  
Proc. Amer. Math. Soc. 146 (2018), 4105–4116; read in the version arXiv:1703.04988v5

**Reading or claim**

~~~~text
For every polynomial \(f\in\mathbb C[z]\) there is a bijection between the unbounded components of \(\mathcal I(f)^c\) with full-dimensional recession cone and the hyperbolicity cones of \(\mathrm{in}(f)\). Here \(\mathcal I(f)\) is the set of the imaginary parts of the zeros of \(f\), and \(\mathrm{in}(f)\) is the part of \(f\) of highest degree.
~~~~

**Correction or proposal**

~~~~text
Let \(\mathrm{in}(f)\) be hyperbolic with respect to \(e\), and let \(f_j\) be the homogeneous parts of \(f\). If all quotients \(f_j(x+ie)/\mathrm{in}(f)(x+ie)\) are bounded for \(x\in\mathbb R^n\), then the bijection holds. Otherwise \(\mathcal I(f)^c\) has no component with full-dimensional recession cone. The quotients are bounded, for example, if \(\mathrm{in}(f)\) is strictly hyperbolic.
~~~~

**Evidence**

~~~~text
For \(f=z_1^2+z_2\) we have \(\mathcal I(f)=\{y_1\ne0\}\cup\{0\}\). So the complement has no component with full-dimensional recession cone, but \(\mathrm{in}(f)=z_1^2\) has two hyperbolicity cones. The false step is Lemma 4.3 (1): the real part of a zero can grow faster than its imaginary part, as for the zeros \((ir,r^2)\), and then the limit direction of the imaginary part is not determined by \(\mathrm{in}(f)\). The exact condition follows from Gårding (Acta Math. 85 (1951)) and Svensson (Ark. Mat. 8 (1970)), see Hörmander, The Analysis of Linear Partial Differential Operators II, Theorem 12.4.6.
~~~~

**Scope**  
Lemma 4.3 (2) and the results on homogeneous polynomials (Theorems 1.1 and 1.2) are not affected, and Theorem 1.3 does not use Theorem 4.2. Gardoll, Sayyary Namin and Theobald (arXiv:2107.08841, Section 4.1, case (1a.2)) compute the same set for a polynomial of this form.

**Attribution**  
Found by the run that read hexagon:2612.11086 before it was posted (Anthropic Claude Opus 5.6 at effort max, 29 December 2026). Another run of the same model and effort calculated it again on 2 January 2027, by hand and at 20,000 rational points. T. Theobald was written to on the same day. Not yet reviewed by a human reader.

[Source](../../SOURCES.md#src-82175f020f6c69) · PDE2:JOERGENS\_THEOBALD\_2018\_01 · [Original passage or record](https://hexagonmath.org/2612.11086)
