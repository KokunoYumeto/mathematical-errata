# Lelong, P. (1950). Propriétés métriques des variétés analytiques complexes définies par une équation. Annales scientifiques de l’École Normale Supérieure, 3e série, 67, 393–419. https://doi.org/10.24033/asens.984

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## PDE10-S10_GF238_LELONG_01

**Documented** · Incorrect variable of convexity

Section III.5, printed 402, italic sentence after the tangent-order expansion; preceding 401 and following 403–404

*Version*  
06

**Reading or claim**

~~~~text
Lelong's expansion on printed p.~402 is
\[
 \lambda[\log|f|;M;R]=\nu\log R+\gamma_M+\varepsilon(R),
 \qquad \lim_{R\downarrow0}\varepsilon(R)=0.
\]
The following italic sentence describes \(\varepsilon(R)\) as convex and nondecreasing as a function of \(R\). Here \(\lambda\) is the normalized spherical mean and \(\nu\) is the multiplicity at the center.
~~~~

**Correction or proposal**

~~~~text
Replace convexity in \(R\) by convexity in \(\log R\): the function
\[
 t\longmapsto\varepsilon(e^t)
\]
is convex and nondecreasing. The function \(R\mapsto\varepsilon(R)\) remains nondecreasing and has limit zero at the origin; it need not be convex in \(R\).
~~~~

**Evidence**

~~~~text
In one complex variable take the entire polynomial \(f(z)=z(z-1)\) at the center \(0\). Its order is \(\nu=1\), and the tangent constant is \(\gamma_0=0\). The circle mean is
\[
 \lambda[\log|f|;0;R]=\log R+\max\{0,\log R\},
 \qquad \varepsilon(R)=\max\{0,\log R\}.
\]
For \(R>1\), factor \(Re^{i\theta}-1=Re^{i\theta}(1-R^{-1}e^{-i\theta})\). The convergent logarithm series for the last factor has zero real circle mean, giving the second \(\log R\) term. For \(R<1\), the logarithm series of \(1-Re^{i\theta}\) similarly has zero mean. In particular \(\varepsilon''(R)=-R^{-2}<0\) for \(R>1\), and
\[
 \varepsilon(3)=\log3>\tfrac12(\log2+\log4)
              =\tfrac12\bigl(\varepsilon(2)+\varepsilon(4)\bigr).
\]
Thus the asserted convexity in the radius is false, while the logarithmic-radius convexity is consistent with the immediately preceding source paragraph.
~~~~

**Scope**  
What still holds: The logarithmic-radius convexity, zero-radius remainder limit and multiplicity interpretation remain valid. The local Taylor application uses the finite asymptotic expansion; it does not require convexity of the remainder in the radius.

**Attribution**

~~~~text
The source radius-convexity claim fails on \(R>1\), while convexity in \(\log R\), monotonicity and the zero-radius limit remain valid. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.
~~~~

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_GF238\_LELONG\_01

## PDE10-S10_GF238_LELONG_02

**Documented** · Divergent lower limit in the tangent logarithm

Section III.5, printed 403 formulas (15), (16), (18b), compared with the finite expansion 401–402

*Version*  
06

**Reading or claim**

~~~~text
On printed p.~403, formula (15) rewrites the finite tangent contribution \(\nu\log R\) using
\[
 \nu\int_0^R\frac{dt}{t}.
\]
The first integral in (18b) likewise begins at zero and contributes
\[
 \frac1{\tau_{2p-2}}\int_0^R
                  \frac{\sigma_1(t)}{t^{2p-1}}\,dt,
 \qquad \sigma_1(t)=\nu\tau_{2p-2}t^{2p-2},
\]
with the tangent-cone mass given in (16). Here \(\tau_{2p-2}\) is the ordinary unit-ball volume in real dimension \(2p-2\). No finite-part interpretation is specified in these inspected passages.
~~~~

**Correction or proposal**

~~~~text
Keep the tangent logarithm separate, as in the first form of (15):
\[
 \lambda[\log|f|;M;R]
   =\nu\log R+\gamma_M+\int_0^R\frac{n(t)}t\,dt.
\]
Alternatively, use a positive reference radius \(R_0\) for the tangent integral and adjust its additive constant, since
\[
 \nu\int_{R_0}^R\frac{dt}{t}=\nu\log(R/R_0).
\]
The first normalized integral in (18b) requires the same positive-reference normalization or replacement by the finite tangent logarithm. This correction concerns the leading tangent contribution only.
~~~~

**Evidence**

~~~~text
Take \(f(z)=z^\nu\) in one complex variable, with \(\nu\ge1\). Its finite circle mean at radius \(R>0\) is \(\nu\log R\), its tangent constant is zero, and there are no additional noncentral zeros. In contrast,
\[
 \lim_{\eta\downarrow0}\nu\int_\eta^R\frac{dt}{t}
 =\lim_{\eta\downarrow0}\nu(\log R-\log\eta)=+\infty.
\]
For (18b), substitution of the displayed tangent-cone mass makes the first normalized integrand exactly \(\nu/t\), so the same divergence occurs in every complex dimension. The finite first form of (15), with \(\nu\log R\) kept separately, does not have this defect.
~~~~

**Scope**  
What still holds: The finite tangent-plus-remainder expansion and its differentiated mass identities retain their meaning after the tangent term is normalized at a positive radius. The local multiplicity limit does not use a divergent ordinary integral from zero.

**Attribution**  
The tangent mass in formula (16) gives the same divergent leading term in (18b). Each final checker verified the exact positive-reference or separate-logarithm repair against the full source context and viewed the complete final raw page. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_GF238\_LELONG\_02
