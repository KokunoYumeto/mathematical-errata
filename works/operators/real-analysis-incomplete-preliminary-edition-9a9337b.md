# Real Analysis, Incomplete Preliminary Edition, 23 October 2026

Bruce Blackadar

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 reported

## OA-S07

**Reported** · Source reading

Three local defects in the approximation chapter · p. 2389

*Version*  
2026

**Reading or claim**

~~~~text
Three local defects in the approximation chapter
~~~~

**Evidence**

~~~~text
Blackadar, *Real Analysis* (2026), XX.10.1.5, p. 2389; XX.10.2.10 and XX.10.2.14, p. 2392. The valid unital Stone–Weierstrass applications in the rows do not depend on these defective edge cases.

In the Korovkin proof, with \(g_t(x)=(x-t)^2\), the expansion at \(x=t\) requires
\[
(L_ng_t)(t)=t^2((L_np_0)(t)-1)-2t((L_np_1)(t)-t)+((L_np_2)(t)-t^2).
\]
The middle sign is printed as plus. The subsequent claim \(\|L_ng_t\|<\eta\), uniformly for all \(t\), is also too strong. Take \(L_n\) to be the identity on \(C([0,1])\): its three test functions converge exactly, whereas \(\|L_ng_0\|=1\). The required and valid conclusion is \(\sup_t(L_ng_t)(t)\to0\). Indeed the absolute value of the corrected expansion is bounded by the displayed three uniform approximation errors, multiplied by bounded powers of \(t\). This diagonal bound is exactly what the remainder of the proof on pp. 2389–2390 uses, so it repairs the proof of the stated theorem.

Lemma XX.10.2.10 omits \(x\ne y\) from two-point interpolation. If \(x=y\), prescribing different values \(a\ne b\) is impossible even for the full algebra of continuous functions. Add distinctness, or require equal prescribed values at coincident points. 

Theorem XX.10.2.14 defines strong separation only for distinct points. On a singleton, the zero lattice then satisfies that condition vacuously but is not dense in the one-dimensional space of continuous functions. Add pointwise nonvanishing in the singleton case, or assume constants belong to the lattice, or treat singleton spaces separately. For a space with at least two points, its stated strong separation already gives arbitrary values at each individual point. The unital tensor-density application and the common-zero theorem handle the singleton directly.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S07

## OA-S11

**Reported** · Source reading

Two approximation exercises overstate their conclusions · p. 2395

*Version*  
2026

**Reading or claim**

~~~~text
Two approximation exercises overstate their conclusions
~~~~

**Evidence**

~~~~text
Blackadar, *Real Analysis* (2026), XX.10.3.8(e), p. 2395, and XX.10.3.10(e), p. 2396.

In XX.10.3.8(e), the interval must be \([0,1]\), under the hypotheses as written. For the printed interval \([-1,1]\), take the integer-coefficient polynomial \(p(t)=t(1-t)\) and \(\lambda=1/4\). It satisfies \(p(0)=p(1)=0\), but \(\lambda p(-1)=-1/2\). Every integer-coefficient polynomial takes an integer value at \(-1\), and a convergent sequence of integers cannot tend to \(-1/2\). Hence even pointwise approximation at that endpoint is impossible. The following exercise adds the necessary extra endpoint and parity conditions for the larger interval; the manuscript keeps those scopes separate.

In XX.10.3.10(e), disc-algebra functions need not have uniformly convergent Taylor partial sums on the boundary. The closure identification asserted at the end is valid, with dilated Taylor polynomials supplying the approximation. The related argument proves the failure using uniformly bounded analytic polynomials
\[
Q_n(z)=\sum_{k=1}^n\frac{z^{n+k}-z^{n-k}}{k}.
\]
Its complete head–tail and summation-by-parts estimate gives \(\|Q_n\|_{C(\mathbb T)}\leq2(1+\pi)\). The functional taking the Taylor sum through degree \(n\) at1 sends \(Q_n\) to \(-\sum_{k=1}^n1/k\), so these functionals have unbounded norms on the Banach closure of analytic polynomials. Uniform boundedness produces one fixed boundary function whose Taylor sums at1 are unbounded. The complete disc-algebra identification gives its continuous holomorphic extension. Compare the stronger result of Herzog and Kunstmann (2015).

For the valid approximation, a function \(G\) in the disc algebra is uniformly approximated by \(G_r(z)=G(rz)\) as \(r\uparrow1\), by uniform continuity. For fixed \(0<r<1\), this function is holomorphic on the larger disc of radius \(1/r\), so its Taylor series converges uniformly on the closed unit disc. Choosing \(r\) and then a Taylor degree proves polynomial density without claiming boundary convergence of the original undilated series.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S11

## OA-S39

**Reported** · Source reading

Two local display slips in the countable-product metric proof · printed p. 1540

*Version*  
2026

**Reading or claim**

~~~~text
Two local display slips in the countable-product metric proof
~~~~

**Evidence**

~~~~text
Blackadar (2026), *Real Analysis*, XIII.10.1.8, printed p. 1540.

In the converse topology inclusion, the first comparison in the displayed chain must be weak:
\[
\rho_k(x_k,y_k)\leq2^k\rho(x,y)<2^k\varepsilon\leq\varepsilon_k.
\]
Take the first factor to be the two-point discrete metric space of diameter1 and every other factor a singleton. For points differing in that first coordinate, \(\rho_1(x_1,y_1)=1=2\rho(x,y)\), so the printed strict first comparison fails. The weak comparison gives exactly the intended neighborhood inclusion. In the same paragraph, the displayed rectangle restricts its first \(m\) coordinates, so its unrestricted product tail must begin at \(m+1\), rather than the printed \(n+1\).

 The countable-product metrization theorem remains valid.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S39
