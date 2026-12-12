# Réarrangements de fonctions et inégalités de convexité dans les algèbres de von Neumann munies d’une trace

Alexander Grothendieck

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 reported

## ART-E01

**Reported** · source qualification

p. 130

*Version*  
Exposé 113

**Reading or claim**

~~~~text
Source: Grothendieck, *Réarrangements de fonctions et inégalités de convexité dans les algèbres de von Neumann munies d'une trace*, Exposé113, printed p.130, visually collated against the primary Numdam PDF. The printed weak-star lower semicontinuity condition for W conflicts with the accompanying example W_p(f)=integral f^p when0<p<1.
~~~~

**Evidence**

~~~~text
On the unit interval let f_n be the indicator of the first half of each of the n equal cells. Then f_n converges weak-star in L-infinity to the constant1/2: first test against continuous functions by uniform continuity, then against L1 functions by approximation and the uniform bound. But integral f_n^p=1/2, whereas integral(1/2)^p=2^(-p)>1/2. Thus W_p is not weak-star lower semicontinuous in f.

The precise usable convention in section sec:symmetric-functionals is that h↦W(e^h) is symmetric, convex and weak-star lower semicontinuous on L-infinity. For positive f bounded away from zero this gives the logarithmic-coordinate representation. Symmetry, log-coordinate convexity and bounded convergence-in-measure lower semicontinuity of W are sufficient to establish this convention. No converse at the zero boundary is asserted: uniformly bounded h gives a uniform positive lower bound for e^h, whereas bounded nonnegative f may approach zero. The manuscript's measure-convergence formulation on scans012–014 is closer to the viable convention. This is a distinction between the functional and its logarithmic pullback, not a change to the finite positive-variable inequalities.
~~~~

[Source](../../SOURCES.md#src-94999b180ae371) · Finding 1 · lines 7–11

## ART-E03

**Reported** · source qualification

p. 130 · convexity after exponentiation

*Version*  
Exposé 113

**Reading or claim**

~~~~text
For alpha(r)=max(0,log r), alpha(exp h)=max(0,h) is convex, but alpha does not satisfy the geometric interpolation bound alpha(a^(1-theta)b^theta)≤alpha(a)^(1-theta)alpha(b)^theta. Set a=1,b=e^2,theta=1/2: the left side is1 and the right side is0. The correct nonnegative C2 condition for convexity after exponentiation is r²alpha''(r)+r alpha'(r)≥0. Logarithmic convexity requires convexity of log(alpha(exp h)) on its positive domain and is a stronger, separate hypothesis. This corrects an implication under consideration in the raw Weyl-functional pages; it is not presented as a new theorem.
~~~~

[Source](../../SOURCES.md#src-94999b180ae371) · Finding 3 · lines 19–19

## ART-E02

**Reported** · source qualification

p. 130 · truncated integral

*Version*  
Exposé 113

**Reading or claim**

~~~~text
The example on the same printed p.130 suggests that integral from0 to t of alpha(f-decreasing(s))ds is convex for convex alpha without requiring alpha to be increasing. For t smaller than the full mass, take two equal cells, f=(1,0), g=(0,1), and alpha(r)=(r-1)^2. The top-one-coordinate functional has value0 on f and g, but value1/4 at their midpoint(1/2,1/2). It is therefore not convex. The full integral is convex without monotonicity; the truncated formula is convex under the additional assumption that alpha is increasing and convex. Section sec:symmetric-functionals states exactly these two cases.
~~~~

[Source](../../SOURCES.md#src-94999b180ae371) · Finding 2 · lines 15–15
