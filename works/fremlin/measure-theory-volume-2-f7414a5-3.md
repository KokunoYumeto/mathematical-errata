# Measure Theory · Volume 2

D. H. Fremlin

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

120 reported

## O007-CORR-0257

**Reported** · mathematical-wrong-parameter-domain

O007-FREMLIN-V2-S263 · mt263.tex line 674

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$\rho$, $\theta\in\BbbR^2$
~~~~

**Correction or proposal**

~~~~text
$\rho$, $\theta\in\BbbR$
~~~~

**Evidence**

~~~~text
rho and theta are the two scalar arguments of phi and are used as real polar coordinates; neither is an R^2 vector.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0257 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L258)

## O007-CORR-0258

**Reported** · mathematical-wrong-ambient-dimension

O007-FREMLIN-V2-S263 · mt263.tex line 692

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$x=(\xi_1,\xi_2)\in\Bbb R$
~~~~

**Correction or proposal**

~~~~text
$x=(\xi_1,\xi_2)\in\Bbb R^2$
~~~~

**Evidence**

~~~~text
The point has two coordinates and is passed to g defined on R^2; the one-dimensional domain is incompatible with both facts.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0258 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L259)

## O007-CORR-0259

**Reported** · mathematical-wrong-integral-value

O007-FREMLIN-V2-S263 · mt263.tex line 707

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$\int_1^\infty e^{-t/2}dt=\Bover12e^{-1/2}$
~~~~

**Correction or proposal**

~~~~text
$\int_1^\infty e^{-t/2}dt=2e^{-1/2}$
~~~~

**Evidence**

~~~~text
An antiderivative of exp(-t/2) is -2 exp(-t/2), so evaluation from 1 to infinity gives 2 exp(-1/2), not one-half exp(-1/2).
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0259 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L260)

## O007-CORR-0260

**Reported** · mathematical-missing-normalizing-factor

O007-FREMLIN-V2-S263 · mt263.tex line 889

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$\|(\alpha T(x)+(1-\alpha)T_n)-I_r\|\le\Bover12$
~~~~

**Correction or proposal**

~~~~text
$\|T_n^{-1}(\alpha T(x)+(1-\alpha)T_n)-I_r\|\le\Bover12$
~~~~

**Evidence**

~~~~text
The preceding perturbation estimate and cited inverse criterion yield the bound only after left multiplication by T_n inverse; this also supplies the stated nonsingularity conclusion.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0260 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L261)

## O007-CORR-0264

**Reported** · mathematical-wrong-bound-index

O007-FREMLIN-V2-S264 · mt264.tex line 180

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$A\subseteq\bigcup_{n\in K}A_k$
~~~~

**Correction or proposal**

~~~~text
$A\subseteq\bigcup_{n\in K}A_n$
~~~~

**Evidence**

~~~~text
The union binds n and the covering sequence is A_n; k is unbound in this statement.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0264 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L265)

## O007-CORR-0265

**Reported** · mathematical-missing-index-case

O007-FREMLIN-V2-S264 · mt264.tex line 205-206

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$B_n=A_n\setminus A_{n-1}$ for $n>1$
~~~~

**Correction or proposal**

~~~~text
$B_n=A_n\setminus A_{n-1}$ untuk $n>0$
~~~~

**Evidence**

~~~~text
The subsequent union and series use every natural-number index; n>1 leaves B_1 undefined, while the same formula is valid and required for n=1.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0265 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L266)

## O007-CORR-0266

**Reported** · mathematical-wrong-summand-index

O007-FREMLIN-V2-S264 · mt264.tex line 225-226

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$\sum_{n=m}^{\infty}\theta_rB_m\le\epsilon$
~~~~

**Correction or proposal**

~~~~text
$\sum_{n=m}^{\infty}\theta_rB_n\le\epsilon$
~~~~

**Evidence**

~~~~text
Convergence of the series gives a small tail indexed by n; the printed B_m repeats a constant term and contradicts the next displayed line.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0266 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L267)

## O007-CORR-0267

**Reported** · mathematical-transposed-cover-index

O007-FREMLIN-V2-S264 · mt264.tex line 271-272

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$\bigcap_n\bigcup_m A_{mn}$
~~~~

**Correction or proposal**

~~~~text
$\bigcap_n\bigcup_m A_{nm}$
~~~~

**Evidence**

~~~~text
The cover chosen for each fixed n is the sequence A_nm; the closures F_nm and every following estimate retain that order.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0267 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L268)

## O007-CORR-0286

**Reported** · mathematical-measure-notation-mismatch

O007-FREMLIN-V2-S264 · mt264.tex line 348-350

*Version*  
mt2.2016

**Reading or claim**

~~~~text
writing $\mu_{Hr}$ for r-dimensional Hausdorff outer measure
~~~~

**Correction or proposal**

~~~~text
menuliskan $\mu_{Hr}^*$ untuk ukuran luar Hausdorff berdimensi $r$
~~~~

**Evidence**

~~~~text
The proposition and displayed inequality concern Hausdorff outer measure, whose notation here is mu_Hr-star; unstarred mu_Hr denotes the completed measure.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0286 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L287)

## O007-CORR-0268

**Reported** · mathematical-function-outside-domain

O007-FREMLIN-V2-S264 · mt264.tex line 375-377

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$(\diam\phi[A_n])^r$
~~~~

**Correction or proposal**

~~~~text
$(\diam\phi[A_n\cap D])^r$
~~~~

**Evidence**

~~~~text
phi is defined only on D and the preceding cover correctly uses phi[A_n intersect D]; the un-intersected image may be undefined.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0268 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L269)

## O007-CORR-0269

**Reported** · mathematical-wrong-ambient-space

O007-FREMLIN-V2-S264 · mt264.tex line 435

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$C\subseteq\Bbb R$
~~~~

**Correction or proposal**

~~~~text
$C\subseteq\Bbb R^r$
~~~~

**Evidence**

~~~~text
The set is acted on by r-coordinate reflections and measured by r-dimensional Lebesgue outer measure, so it lies in R^r.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0269 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L270)

## O007-CORR-0270

**Reported** · mathematical-missing-induction-case

O007-FREMLIN-V2-S264 · mt264.tex line 694-700

*Version*  
mt2.2016

**Reading or claim**

~~~~text
inductive step to $l>1$
~~~~

**Correction or proposal**

~~~~text
langkah induksi menuju $l>0$
~~~~

**Evidence**

~~~~text
After the base case l=0 the next case is l=1; the stated recursive split is valid for every positive l and otherwise leaves that case unproved.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0270 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L271)

## O007-CORR-0271

**Reported** · mathematical-undefined-ambient-space

O007-FREMLIN-V2-S264 · mt264.tex line 793-803

*Version*  
mt2.2016

**Reading or claim**

~~~~text
closed/open subsets of $X$
~~~~

**Correction or proposal**

~~~~text
subhimpunan tertutup/terbuka dari $\Bbb R^s$
~~~~

**Evidence**

~~~~text
Exercise 264Xc declares A as a subset of R^s and defines no space X; both covering classes must use the declared ambient Euclidean space.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0271 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L272)

## O007-CORR-0272

**Reported** · mathematical-undefined-graph-symbol

O007-FREMLIN-V2-S264 · mt264.tex line 817-820

*Version*  
mt2.2016

**Reading or claim**

~~~~text
outer measure of $\Gamma$
~~~~

**Correction or proposal**

~~~~text
ukuran luar dari $\Gamma_f$
~~~~

**Evidence**

~~~~text
The exercise defines the graph only as Gamma_f; bare Gamma is not introduced.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0272 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L273)

## O007-CORR-0263

**Reported** · mathematical-missing-summand-grouping

O007-FREMLIN-V2-S264 · mt264.tex line 85-88

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$\sum_{n=0}^{\infty}\theta_{r\delta}A_n+2^{-n}\epsilon$
~~~~

**Correction or proposal**

~~~~text
$\sum_{n=0}^{\infty}(\theta_{r\delta}A_n+2^{-n}\epsilon)$
~~~~

**Evidence**

~~~~text
Without parentheses the indexed epsilon term lies outside the sum and leaves n free; grouping it gives the printed next equality because the geometric series sums to 2.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0263 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L264)

## O007-CORR-0287

**Reported** · mathematical-missing-domain-hypothesis

O007-FREMLIN-V2-S264 · mt264.tex line 923-925

*Version*  
mt2.2016

**Reading or claim**

~~~~text
if X is complete and $\mu_{Hr}E$ is defined and finite, then $\mu_{Hr}(\phi[E])$ is defined
~~~~

**Correction or proposal**

~~~~text
jika $X$ lengkap dan $E\subseteq D$ dan $\mu_{Hr}E$ terdefinisi dan berhingga, maka $\mu_{Hr}(\phi[E])$ terdefinisi
~~~~

**Evidence**

~~~~text
Because phi is defined only on D, phi[E] is not defined for arbitrary E; the conclusion requires E to be a subset of D.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0287 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L288)

## O007-CORR-0288

**Reported** · mathematical-missing-zero-normalization

O007-FREMLIN-V2-S264 · mt264.tex line 962-964

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$h:\coint{0,\infty}\to\coint{0,\infty}$ a non-decreasing function
~~~~

**Correction or proposal**

~~~~text
$h:\coint{0,\infty}\to\coint{0,\infty},\ h(0)=0$ suatu fungsi tak menurun
~~~~

**Evidence**

~~~~text
Without h(0)=0 the construction need not send the empty set to zero; for example h identically one gives theta_h(emptyset)=infinity, so it is not an outer measure.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0288 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L289)

## O007-CORR-0273

**Reported** · mathematical-omitted-first-interval

O007-FREMLIN-V2-S264 · mt264.tex line 982

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$\sum_{i=1}^n\rho(f(a_i),f(b_i))$
~~~~

**Correction or proposal**

~~~~text
$\sum_{i=0}^n\rho(f(a_i),f(b_i))$
~~~~

**Evidence**

~~~~text
The ordered family contains intervals indexed 0 through n, so absolute continuity must sum the image distances over the same complete index range.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0273 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L274)

## O007-CORR-0274

**Reported** · mathematical-missing-summand-grouping

O007-FREMLIN-V2-S264 · mt264.tex line 984

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$\sum_{i=0}^nb_i-a_i$
~~~~

**Correction or proposal**

~~~~text
$\sum_{i=0}^n(b_i-a_i)$
~~~~

**Evidence**

~~~~text
Absolute continuity bounds the sum of interval lengths; without parentheses only b_i is summed and a_i remains free.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0274 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L275)

## O007-CORR-0275

**Reported** · mathematical-missing-metric-range-condition

O007-FREMLIN-V2-S264 · mt264.tex line 992-994

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$r\in\coint{1,\infty}$ and $\rho(x,y)=\|x-y\|^{s/r}$
~~~~

**Correction or proposal**

~~~~text
$r\in\coint{s,\infty}$ and $\rho(x,y)=\|x-y\|^{s/r}$
~~~~

**Evidence**

~~~~text
The snowflake exponent s/r must be at most one for the triangle inequality; r>=s is necessary, while the printed range admits counterexamples such as s=2 and r=1.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0275 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L276)

## O007-CORR-0281

**Reported** · mathematical-missing-summand-grouping

O007-FREMLIN-V2-S265 · mt265.tex line 359

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$\sum_{n=0}^{\infty}J_n\mu_r^*D_n+\epsilon\mu_r^*D_n$
~~~~

**Correction or proposal**

~~~~text
$\sum_{n=0}^{\infty}(J_n\mu_r^*D_n+\epsilon\mu_r^*D_n)$
~~~~

**Evidence**

~~~~text
Without parentheses the epsilon term lies outside the n-sum and leaves n free; the next bound uses the sum of both n-indexed terms over the disjoint partition.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0281 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L282)

## O007-CORR-0282

**Reported** · mathematical-undefined-measure-symbol

O007-FREMLIN-V2-S265 · mt265.tex line 363

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$\int_D\sum_nJ_n\chi D_n\,d\mu$
~~~~

**Correction or proposal**

~~~~text
$\int_D\sum_nJ_n\chi D_n\,d\mu_r$
~~~~

**Evidence**

~~~~text
The section defines mu_r as Lebesgue measure and uses it throughout; no unindexed measure mu is bound in this theorem.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0282 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L283)

## O007-CORR-0283

**Reported** · mathematical-undefined-measure-symbol

O007-FREMLIN-V2-S265 · mt265.tex line 371

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$\int_DJ\,d\mu$
~~~~

**Correction or proposal**

~~~~text
$\int_DJ\,d\mu_r$
~~~~

**Evidence**

~~~~text
The theorem's integration measure is mu_r and no unindexed mu is defined; the following terms and conclusion all use mu_r.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0283 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L284)

## O007-CORR-0251

**Reported** · source-wrong-internal-subpart-reference

O007-FREMLIN-V2-S265 · mt265.tex line 499

*Version*  
mt2.2016

**Reading or claim**

~~~~text
applying (iii) to $\phi\restr H_k$
~~~~

**Correction or proposal**

~~~~text
dengan menerapkan (iv) pada $\phi\restr H_k$
~~~~

**Evidence**

~~~~text
Part (iii) only proves nullity of the rank-deficient image; membership of the image of a measurable domain in Tau_r is exactly the conclusion of part (iv).
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0251 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L252)

## O007-CORR-0252

**Reported** · source-duplicate-word

O007-FREMLIN-V2-S265 · mt265.tex line 676

*Version*  
mt2.2016

**Reading or claim**

~~~~text
is the the $(r+1)\times(r+1)$ matrix
~~~~

**Correction or proposal**

~~~~text
adalah matriks $(r+1)\times(r+1)$
~~~~

**Evidence**

~~~~text
The second 'the' is a simple duplicated article; the derivative removes it while translating the sentence.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0252 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L253)

## O007-CORR-0246

**Reported** · mathematical-wrong-coordinate-index

O007-FREMLIN-V2-S266 · mt266.tex line 180-181

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$\prod_{i=0}^r(\alpha'_i-\alpha_i)^{1/r}+\prod_{i=0}^r(\beta'_i-\beta_i)^{1/r}$
~~~~

**Correction or proposal**

~~~~text
$\prod_{i=1}^r(\alpha'_i-\alpha_i)^{1/r}+\prod_{i=1}^r(\beta'_i-\beta_i)^{1/r}$
~~~~

**Evidence**

~~~~text
The vectors are defined with coordinates 1 through r and every following product and sum uses 1 through r; index 0 is undefined and adds a spurious factor.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0246 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L247)

## O007-CORR-0247

**Reported** · mathematical-off-by-one-count

O007-FREMLIN-V2-S266 · mt266.tex line 201

*Version*  
mt2.2016

**Reading or claim**

~~~~text
union of at most $m-1$ disjoint half-open intervals
~~~~

**Correction or proposal**

~~~~text
gabungan paling banyak $m$ interval setengah terbuka yang saling lepas
~~~~

**Evidence**

~~~~text
A is presented as m+1 rectangles; when m=1 each nonempty side already contains one rectangle, so 'at most m-1' is impossible. The induction needs at most m rectangles, whose terminal index is at most m-1.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0247 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L248)

## O007-CORR-0248

**Reported** · mathematical-self-subtraction-typo

O007-FREMLIN-V2-S266 · mt266.tex line 205

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$B''=B\setminus B$
~~~~

**Correction or proposal**

~~~~text
$B''=B\setminus B'$
~~~~

**Evidence**

~~~~text
B setminus B is empty, contradicting the immediately following nonempty split and every use of B-double-prime; it is the complement of the just-defined B-prime within B.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0248 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L249)

## O007-CORR-0249

**Reported** · mathematical-off-by-one-count

O007-FREMLIN-V2-S266 · mt266.tex line 206

*Version*  
mt2.2016

**Reading or claim**

~~~~text
unions of at most $n$ half-open intervals
~~~~

**Correction or proposal**

~~~~text
gabungan paling banyak $n+1$ interval setengah terbuka
~~~~

**Evidence**

~~~~text
B is presented as n+1 rectangles and a hyperplane cut can leave a piece of every rectangle on either side; when n=0 each nonempty piece is one rectangle, not zero. The induction still decreases through the A-side count.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0249 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L250)

## O007-CORR-0250

**Reported** · mathematical-missing-outer-measure-star

O007-FREMLIN-V2-S266 · mt266.tex line 296

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$(\mu B)^{1/r}$
~~~~

**Correction or proposal**

~~~~text
$(\mu^*B)^{1/r}$
~~~~

**Evidence**

~~~~text
Part (f) treats arbitrary nonempty B, for which mu(B) need not be defined; translation invariance gives outer measure mu-star(x+B)=mu-star(B), exactly as in the theorem statement.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0250 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L251)

## O007-CORR-0245

**Reported** · mathematical-wrong-ambient-space

O007-FREMLIN-V2-S266 · mt266.tex line 69

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$C\subseteq\Bbb R$
~~~~

**Correction or proposal**

~~~~text
$C\subseteq\Bbb R^r$
~~~~

**Evidence**

~~~~text
D is a subset of R^r and the asserted Minkowski sum C+D and proof both add vectors x+y; C must lie in the same r-dimensional ambient space.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0245 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L246)

## O007-CORR-0300

**Reported** · mathematical-wrong-index-range

O007-FREMLIN-V2-S271 · mt271.tex line 271

*Version*  
mt2.2016

**Reading or claim**

~~~~text
for all $\alpha_0,\ldots,\alpha_n\in\Bbb R$
~~~~

**Correction or proposal**

~~~~text
untuk semua $\alpha_1,\ldots,\alpha_n\in\Bbb R$
~~~~

**Evidence**

~~~~text
The family consists of X_1 through X_n and the displayed linear combination has coefficients alpha_1 through alpha_n; alpha_0 is extraneous while alpha_1 is required.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0300 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L301)

## O007-CORR-0301

**Reported** · mathematical-undefined-measure-symbol

O007-FREMLIN-V2-S271 · mt271.tex line 491-492

*Version*  
mt2.2016

**Reading or claim**

~~~~text
the indefinite-integral measure over $\mu$ associated with $f$
~~~~

**Correction or proposal**

~~~~text
ukuran integral tak tentu di atas $\mu_L$ yang berkaitan dengan $f$
~~~~

**Evidence**

~~~~text
The surrounding result declares Lebesgue measure mu_L and the next displayed identity integrates f against mu_L; no measure named bare mu is bound in this argument.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0301 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L302)

## O007-CORR-0302

**Reported** · mathematical-wrong-local-function-symbol

O007-FREMLIN-V2-S271 · mt271.tex line 545-546

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$g$ is zero off $\phi[D_k]$
~~~~

**Correction or proposal**

~~~~text
$g_k$ nol di luar $\phi[D_k]$
~~~~

**Evidence**

~~~~text
The parenthetical argument is proving integrability of the fixed summand g_k, whose definition makes it zero outside phi[D_k]; the total density g generally has support on the other phi[D_j].
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0302 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L303)

## O007-CORR-0303

**Reported** · mathematical-swapped-coordinate-arguments

O007-FREMLIN-V2-S271 · mt271.tex line 760-761

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$F(\alpha_1,\alpha_2)+F(\beta_1,\beta_2)\ge F(\alpha_1,\beta_2)+F(\alpha_2,\beta_1)$
~~~~

**Correction or proposal**

~~~~text
$F(\alpha_1,\alpha_2)+F(\beta_1,\beta_2)\ge F(\alpha_1,\beta_2)+F(\beta_1,\alpha_2)$
~~~~

**Evidence**

~~~~text
The mixed lower-left corner of the rectangle is (beta_1,alpha_2), not (alpha_2,beta_1); the latter reverses the two coordinate roles.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0303 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L304)

## O007-CORR-0304

**Reported** · mathematical-swapped-coordinate-arguments

O007-FREMLIN-V2-S271 · mt271.tex line 770-771

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$\lambda\ocint{a,b}=F(\alpha_1,\alpha_2)+F(\beta_1,\beta_2)-F(\alpha_1,\beta_2)-F(\alpha_2,\beta_1)$
~~~~

**Correction or proposal**

~~~~text
$\lambda\ocint{a,b}=F(\alpha_1,\alpha_2)+F(\beta_1,\beta_2)-F(\alpha_1,\beta_2)-F(\beta_1,\alpha_2)$
~~~~

**Evidence**

~~~~text
The hint must use the same four rectangle corners as the corrected condition; its second mixed corner is (beta_1,alpha_2).
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0304 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L305)

## O007-CORR-0337

**Reported** · mathematical-wrong-function-subscript

O007-FREMLIN-V2-S272 · mt272.tex line 1092

*Version*  
mt2.2016

**Reading or claim**

~~~~text
h_i''(t)
~~~~

**Correction or proposal**

~~~~text
h''(t)
~~~~

**Evidence**

~~~~text
The Taylor argument defines the function h in the immediately preceding sentence; no h_i function is declared there.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0337 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L338)

## O007-CORR-0338

**Reported** · mathematical-missing-summand-grouping

O007-FREMLIN-V2-S272 · mt272.tex line 1104-1107

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\Expn(\exp(b\sum_{i=0}^nX_i-a_i-c))
~~~~

**Correction or proposal**

~~~~text
\Expn(\exp(b\sum_{i=0}^n(X_i-a_i-c)))
~~~~

**Evidence**

~~~~text
The subsequent factorization subtracts b a_i and b c for every i. The printed expression leaves i free outside the sum and subtracts c only once syntactically.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0338 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L339)

## O007-CORR-0339

**Reported** · mathematical-zero-index-wald-off-by-one

O007-FREMLIN-V2-S272 · mt272.tex line 1192

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\Expn(Z)=\gamma\Expn(Y)
~~~~

**Correction or proposal**

~~~~text
\Expn(Z)=\gamma(\Expn(Y)+1)
~~~~

**Evidence**

~~~~text
Here Z sums X_n inclusively from n=0 through Y, so E(Z)=gamma sum_{n>=0}P(Y>=n)=gamma(E(Y)+1). The unshifted Wald form applies to a one-indexed or exclusive convention.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0339 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L340)

## O007-CORR-0340

**Reported** · mathematical-missing-factor

O007-FREMLIN-V2-S272 · mt272.tex line 1388

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\exp(a_i+\bover18b^2)
~~~~

**Correction or proposal**

~~~~text
\exp(ba_i+\bover18b^2)
~~~~

**Evidence**

~~~~text
The endnote summarizes the Taylor estimate proved above, whose linear term is b a_i; omitting b contradicts both h'(0)=a_i and the preceding displayed bound.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0340 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L341)

## O007-CORR-0324

**Reported** · mathematical-wrong-product-index

O007-FREMLIN-V2-S272 · mt272.tex line 232

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\prod_{i=1}^n\hat\mu E_j
~~~~

**Correction or proposal**

~~~~text
\prod_{j=1}^n\hat\mu E_j
~~~~

**Evidence**

~~~~text
The preceding factors and intersection are indexed by j; the printed product binds i while leaving j free.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0324 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L325)

## O007-CORR-0325

**Reported** · mathematical-undefined-terminal-index

O007-FREMLIN-V2-S272 · mt272.tex line 234

*Version*  
mt2.2016

**Reading or claim**

~~~~text
E_1,\ldots,E_k
~~~~

**Correction or proposal**

~~~~text
E_1,\ldots,E_n
~~~~

**Evidence**

~~~~text
The proof fixed E_1 through E_n and no k is bound in this implication; the arbitrariness claim must refer to those n sets.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0325 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L326)

## O007-CORR-0326

**Reported** · mathematical-wrong-product-index

O007-FREMLIN-V2-S272 · mt272.tex line 247

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\prod_{i=1}^n\hat\mu X_{i_j}^{-1}[F_j]
~~~~

**Correction or proposal**

~~~~text
\prod_{j=1}^n\hat\mu X_{i_j}^{-1}[F_j]
~~~~

**Evidence**

~~~~text
The factor is parameterized by j through both i_j and F_j; binding i leaves j free.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0326 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L327)

## O007-CORR-0327

**Reported** · mathematical-missing-family-index

O007-FREMLIN-V2-S272 · mt272.tex line 265

*Version*  
mt2.2016

**Reading or claim**

~~~~text
h(X_i)
~~~~

**Correction or proposal**

~~~~text
h_i(X_i)
~~~~

**Evidence**

~~~~text
The proposition declares the family h_i, so the generated sigma-algebra and measurability argument must use h_i(X_i), not an unbound common h. Both occurrences carry the same repair.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0327 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L328)

## O007-CORR-0328

**Reported** · mathematical-wrong-set-index

O007-FREMLIN-V2-S272 · mt272.tex line 446

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\bigcap_{j\le n}E_{i_j}
~~~~

**Correction or proposal**

~~~~text
\bigcap_{j\le n}E_j
~~~~

**Evidence**

~~~~text
The proof declared E_j in Sigma_{i_j}; E_{i_j} is not declared and must be E_j in the diagonal-preimage identity.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0328 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L329)

## O007-CORR-0329

**Reported** · mathematical-wrong-set-index

O007-FREMLIN-V2-S272 · mt272.tex line 449-452

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\mu_{i_j}E_{i_j}
~~~~

**Correction or proposal**

~~~~text
\mu_{i_j}E_j
~~~~

**Evidence**

~~~~text
The same declared events E_j must appear in the measure-product computation; E_{i_j} is undefined in this proof.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0329 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L330)

## O007-CORR-0330

**Reported** · mathematical-wrong-underlying-space-symbol

O007-FREMLIN-V2-S272 · mt272.tex line 597

*Version*  
mt2.2016

**Reading or claim**

~~~~text
E_i=X_i
~~~~

**Correction or proposal**

~~~~text
E_i=\Omega_i
~~~~

**Evidence**

~~~~text
In the product-space cylinder argument E_i must equal the full factor space Omega_i outside finite J; X_i denotes a random variable and cannot serve as the factor set.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0330 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L331)

## O007-CORR-0331

**Reported** · mathematical-wrong-event-symbol

O007-FREMLIN-V2-S272 · mt272.tex line 620

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\Pr(X_{ij}\in E_{ij})
~~~~

**Correction or proposal**

~~~~text
\Pr(X_{ij}\in F_{ij})
~~~~

**Evidence**

~~~~text
F_{ij} are the declared Borel target sets; E_i is the product-coordinate event and E_{ij} is nowhere defined.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0331 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L332)

## O007-CORR-0332

**Reported** · mathematical-product-space-type-and-index-errors

O007-FREMLIN-V2-S272 · mt272.tex line 669-675

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\mu\phi^{-1}[\bigcap_{i\in I}H_i]
~~~~

**Correction or proposal**

~~~~text
\mu\phi^{-1}[\prod_{i\in I}H_i]
~~~~

**Evidence**

~~~~text
The H_i are coordinate subsets whose product lies in the product space; J is undefined, and membership in Sigma_i concerns each coordinate map phi_i. The printed intersection and unindexed preimage are ill-typed.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0332 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L333)

## O007-CORR-0333

**Reported** · mathematical-undefined-event-symbol

O007-FREMLIN-V2-S272 · mt272.tex line 771

*Version*  
mt2.2016

**Reading or claim**

~~~~text
E\in\Sigma_{\infty}^*
~~~~

**Correction or proposal**

~~~~text
E_a\in\Sigma_{\infty}^*
~~~~

**Evidence**

~~~~text
The proof defined the tail event E_a and immediately uses its measure; bare E is not defined in this argument.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0333 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L334)

## O007-CORR-0334

**Reported** · mathematical-wrong-terminal-index

O007-FREMLIN-V2-S272 · mt272.tex line 804

*Version*  
mt2.2016

**Reading or claim**

~~~~text
j_1,\ldots,j_r
~~~~

**Correction or proposal**

~~~~text
j_1,\ldots,j_n
~~~~

**Evidence**

~~~~text
The theorem quantifies E_r for r up to n and its displayed product also runs to n; j_r leaves the family length inconsistent.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0334 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L335)

## O007-CORR-0335

**Reported** · mathematical-wrong-terminal-index

O007-FREMLIN-V2-S272 · mt272.tex line 832

*Version*  
mt2.2016

**Reading or claim**

~~~~text
j_1,\ldots,j_r
~~~~

**Correction or proposal**

~~~~text
j_1,\ldots,j_n
~~~~

**Evidence**

~~~~text
The proof repeats the theorem's n-member family and uses r only as the running index; the terminal subscript must be n.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0335 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L336)

## O007-CORR-0336

**Reported** · mathematical-wrong-distribution-symbol

O007-FREMLIN-V2-S272 · mt272.tex line 926

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\int(x+a)^2\mu_{X_1}(dx)
~~~~

**Correction or proposal**

~~~~text
\int(x+a)^2\nu_{X_1}(dx)
~~~~

**Evidence**

~~~~text
The proof declared nu_{X_1} as the distribution of X_1; mu_{X_1} is not defined in this section.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0336 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L337)

## O007-CORR-0323

**Reported** · mathematical-wrong-product-index

O007-FREMLIN-V2-S272 · mt272.tex line 93

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\prod_{i\in J}\alpha_j
~~~~

**Correction or proposal**

~~~~text
\prod_{i\in J}\alpha_i
~~~~

**Evidence**

~~~~text
The product is indexed by i over J, so its factor must be alpha_i; alpha_j leaves j free and does not describe the stated family product.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0323 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L324)

## O007-CORR-0363

**Reported** · source-wrong-enumeration-count

O007-FREMLIN-V2-S273 · mt273.tex line 1182

*Version*  
mt2.2016

**Reading or claim**

~~~~text
Of the four
~~~~

**Correction or proposal**

~~~~text
Di antara kelimanya
~~~~

**Evidence**

~~~~text
The immediately preceding sentence lists five applications: 273G, 273J, 273Xd, 273Xg, and 273Xi.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0363 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L364)

## O007-CORR-0364

**Reported** · source-wrong-cross-reference

O007-FREMLIN-V2-S273 · mt273.tex line 1184

*Version*  
mt2.2016

**Reading or claim**

~~~~text
the essentially simpler version in 273Xi
~~~~

**Correction or proposal**

~~~~text
versi yang pada dasarnya lebih sederhana dalam 273F
~~~~

**Evidence**

~~~~text
273Xi is itself one of the listed applications and is derived using the event-frequency strong law. Section 273F is the simpler event-frequency version from which the other applications can be deduced.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0364 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L365)

## O007-CORR-0362

**Reported** · mathematical-missing-primes

O007-FREMLIN-V2-S273 · mt273.tex line 1202

*Version*  
mt2.2016

**Reading or claim**

~~~~text
(X_0+\ldots+X_n)
~~~~

**Correction or proposal**

~~~~text
(X'_0+\ldots+X'_n)
~~~~

**Evidence**

~~~~text
The note explicitly discusses the uniformly bounded variables X'_n; the displayed average accidentally drops the primes and refers to the original sequence instead.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0362 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L363)

## O007-CORR-0342

**Reported** · mathematical-missing-summand-grouping

O007-FREMLIN-V2-S273 · mt273.tex line 147

*Version*  
mt2.2016

**Reading or claim**

~~~~text
|\sum_{i=0}^{m-1}x-x_i|
~~~~

**Correction or proposal**

~~~~text
|\sum_{i=0}^{m-1}(x-x_i)|
~~~~

**Evidence**

~~~~text
The proof estimates the finite sum of deviations x-x_i. Without parentheses the summation binds only x and leaves one free x_i outside it.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0342 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L343)

## O007-CORR-0343

**Reported** · mathematical-missing-summand-grouping

O007-FREMLIN-V2-S273 · mt273.tex line 150-154

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\sum_{i=0}^nx-x_i
~~~~

**Correction or proposal**

~~~~text
\sum_{i=0}^n(x-x_i)
~~~~

**Evidence**

~~~~text
Both displayed sums are sums of deviations; the printed ungrouped forms leave the indexed x_i outside the summation operator and do not yield the stated Cesaro estimate.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0343 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L344)

## O007-CORR-0344

**Reported** · mathematical-invalid-initial-terms

O007-FREMLIN-V2-S273 · mt273.tex line 257

*Version*  
mt2.2016

**Reading or claim**

~~~~text
b_n=\sqrt{n}\ln n
~~~~

**Correction or proposal**

~~~~text
b_n=\sqrt{n}\ln n\quad(n\ge 2)
~~~~

**Evidence**

~~~~text
As written the example is undefined at n=0 and equals zero at n=1, contradicting the theorem's strictly positive sequence hypothesis. Restricting the formula to n>=2 and choosing positive initial terms preserves the intended eventual example.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0344 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L345)

## O007-CORR-0345

**Reported** · mathematical-zero-index-boundary

O007-FREMLIN-V2-S273 · mt273.tex line 344

*Version*  
mt2.2016

**Reading or claim**

~~~~text
n\in\Bbb N
~~~~

**Correction or proposal**

~~~~text
n\ge 1
~~~~

**Evidence**

~~~~text
The displayed variance estimate uses n^{1-delta}; the proof must state it for n>=1, while Y_0=0 is handled separately.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0345 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L346)

## O007-CORR-0346

**Reported** · mathematical-zero-index-boundary

O007-FREMLIN-V2-S273 · mt273.tex line 351-353

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\sum_{n=0}^{\infty}\Bover{n^{1-\delta}}{(n+1)^2}K
~~~~

**Correction or proposal**

~~~~text
\sum_{n=1}^{\infty}\Bover{n^{1-\delta}}{(n+1)^2}K
~~~~

**Evidence**

~~~~text
The n=0 comparison is undefined or ambiguous when delta=1, whereas Y_0=0. Separating that term and starting the comparison at one makes the convergence estimate valid for the stated range.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0346 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L347)

## O007-CORR-0347

**Reported** · mathematical-missing-limit-grouping

O007-FREMLIN-V2-S273 · mt273.tex line 391

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\lim_{n\to\infty}\Expn(Y_n)-\Expn(X_n)=0
~~~~

**Correction or proposal**

~~~~text
\lim_{n\to\infty}(\Expn(Y_n)-\Expn(X_n))=0
~~~~

**Evidence**

~~~~text
The convergence statement concerns the difference of the two expectations for each n. Without parentheses only the first term is under the limit and X_n remains free.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0347 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L348)

## O007-CORR-0348

**Reported** · mathematical-missing-summand-grouping

O007-FREMLIN-V2-S273 · mt273.tex line 393-394

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\sum_{i=0}^n\Expn(Y_i)-\Expn(X_i)
~~~~

**Correction or proposal**

~~~~text
\sum_{i=0}^n(\Expn(Y_i)-\Expn(X_i))
~~~~

**Evidence**

~~~~text
The Cesaro step averages the expectation differences. The printed form leaves one X_i term outside the sum.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0348 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L349)

## O007-CORR-0349

**Reported** · mathematical-missing-summand-grouping

O007-FREMLIN-V2-S273 · mt273.tex line 398-400

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\sum_{i=0}^nX_i(\omega)-\Expn(X_i)
~~~~

**Correction or proposal**

~~~~text
\sum_{i=0}^n(X_i(\omega)-\Expn(X_i))
~~~~

**Evidence**

~~~~text
The strong-law average centers every X_i; without parentheses only the X_i values are summed and one unbound expectation is subtracted.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0349 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L350)

## O007-CORR-0350

**Reported** · mathematical-missing-summand-grouping

O007-FREMLIN-V2-S273 · mt273.tex line 404-406

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\sum_{i=0}^nX_i-\Expn(X_i)
~~~~

**Correction or proposal**

~~~~text
\sum_{i=0}^n(X_i-\Expn(X_i))
~~~~

**Evidence**

~~~~text
The final almost-everywhere statement repeats the centered sum and requires the same per-summand grouping.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0350 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L351)

## O007-CORR-0351

**Reported** · mathematical-missing-summand-grouping

O007-FREMLIN-V2-S273 · mt273.tex line 516

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\sum_{i=0}^nX_i(\omega)-Y_i(\omega)
~~~~

**Correction or proposal**

~~~~text
\sum_{i=0}^n(X_i(\omega)-Y_i(\omega))
~~~~

**Evidence**

~~~~text
The truncation argument averages each difference X_i-Y_i; the printed expression subtracts only one free Y_i after summing the X_i.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0351 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L352)

## O007-CORR-0352

**Reported** · mathematical-missing-limit-grouping

O007-FREMLIN-V2-S273 · mt273.tex line 529

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\lim_{n\to\infty}\Expn(Y_n)-\Expn(X_n)=0
~~~~

**Correction or proposal**

~~~~text
\lim_{n\to\infty}(\Expn(Y_n)-\Expn(X_n))=0
~~~~

**Evidence**

~~~~text
The repeated convergence statement concerns the difference for each n; the ungrouped source leaves X_n outside the limit.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0352 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L353)

## O007-CORR-0353

**Reported** · mathematical-missing-summand-grouping

O007-FREMLIN-V2-S273 · mt273.tex line 531

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\sum_{i=0}^n\Expn(Y_i)-\Expn(X_i)
~~~~

**Correction or proposal**

~~~~text
\sum_{i=0}^n(\Expn(Y_i)-\Expn(X_i))
~~~~

**Evidence**

~~~~text
The second strong-law proof repeats the Cesaro average of expectation differences and needs the same grouping.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0353 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L354)

## O007-CORR-0354

**Reported** · mathematical-missing-summand-grouping

O007-FREMLIN-V2-S273 · mt273.tex line 536

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\sum_{i=0}^nX_i(\omega)-\Expn(X_i)
~~~~

**Correction or proposal**

~~~~text
\sum_{i=0}^n(X_i(\omega)-\Expn(X_i))
~~~~

**Evidence**

~~~~text
The second proof's pointwise centered sum requires the expectation inside each summand.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0354 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L355)

## O007-CORR-0355

**Reported** · mathematical-missing-summand-grouping

O007-FREMLIN-V2-S273 · mt273.tex line 542

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\sum_{i=0}^nX_i-\Expn(X_i)
~~~~

**Correction or proposal**

~~~~text
\sum_{i=0}^n(X_i-\Expn(X_i))
~~~~

**Evidence**

~~~~text
The concluding almost-everywhere centered average repeats the same source grouping defect.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0355 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L356)

## O007-CORR-0356

**Reported** · mathematical-missing-summand-grouping

O007-FREMLIN-V2-S273 · mt273.tex line 584

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\sum_{i=0}^nX_i(\pmb{\omega})-\Expn(X_i)
~~~~

**Correction or proposal**

~~~~text
\sum_{i=0}^n(X_i(\pmb{\omega})-\Expn(X_i))
~~~~

**Evidence**

~~~~text
The product-space application invokes the centered strong law and must subtract each expectation inside the summation.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0356 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L357)

## O007-CORR-0341

**Reported** · mathematical-wrong-tail-start

O007-FREMLIN-V2-S273 · mt273.tex line 63

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\langle X_i\rangle_{i\ge n_k}
~~~~

**Correction or proposal**

~~~~text
\langle X_i\rangle_{i>n_k}
~~~~

**Evidence**

~~~~text
The partial-sum difference S_m-S_{n_k} is generated by increments with i strictly greater than n_k; including X_{n_k} would shift the Etemadi sequence by one term.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0341 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L342)

## O007-CORR-0357

**Reported** · mathematical-wrong-summand-index

O007-FREMLIN-V2-S273 · mt273.tex line 664

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\beta_n=\sum_{i=0}^n\mu E_n
~~~~

**Correction or proposal**

~~~~text
\beta_n=\sum_{i=0}^n\mu E_i
~~~~

**Evidence**

~~~~text
Beta_n is E(X_n), the sum of the first n+1 event probabilities. The printed E_n factor is constant across the sum and contradicts the next variance computation.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0357 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L358)

## O007-CORR-0358

**Reported** · mathematical-wrong-upper-bound-and-grouping

O007-FREMLIN-V2-S273 · mt273.tex line 717-718

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\limsup_{n\to\infty}\Bover1{n+1}\sum_{i=0}^{\infty}X_i-\Expn(X_i)
~~~~

**Correction or proposal**

~~~~text
\limsup_{n\to\infty}\Bover1{n+1}\sum_{i=0}^{n}(X_i-\Expn(X_i))
~~~~

**Evidence**

~~~~text
The example concerns the nth centered average. An infinite upper bound makes the displayed numerator independent of n and the ungrouped expectation leaves i free.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0358 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L359)

## O007-CORR-0359

**Reported** · mathematical-wrong-upper-bound-and-grouping

O007-FREMLIN-V2-S273 · mt273.tex line 720-721

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\liminf_{n\to\infty}\Bover1{n+1}\sum_{i=0}^{\infty}X_i-\Expn(X_i)
~~~~

**Correction or proposal**

~~~~text
\liminf_{n\to\infty}\Bover1{n+1}\sum_{i=0}^{n}(X_i-\Expn(X_i))
~~~~

**Evidence**

~~~~text
The companion liminf statement has the same two defects and must use the nth centered partial sum.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0359 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L360)

## O007-CORR-0360

**Reported** · mathematical-unmatched-norm-delimiter

O007-FREMLIN-V2-S273 · mt273.tex line 869

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\|X\times\chi F)\|_p
~~~~

**Correction or proposal**

~~~~text
\|X\times\chi F\|_p
~~~~

**Evidence**

~~~~text
The printed right parenthesis has no matching left parenthesis and interrupts the sum of the two Lp norms; removing it restores the norm expression used throughout the proof.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0360 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L361)

## O007-CORR-0361

**Reported** · mathematical-wrong-average-decomposition

O007-FREMLIN-V2-S273 · mt273.tex line 974-976

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\tilde Y_n+Y''_n+\alpha_n
~~~~

**Correction or proposal**

~~~~text
\tilde Y_n+Y''_n+\Bover1{n+1}\sum_{i=0}^n\alpha_i
~~~~

**Evidence**

~~~~text
Since Y_n is the average of X_0 through X_n and X_i=tilde X_i+X''_i+alpha_i, its scalar component is the average of all alpha_i, not the final alpha_n. The following bound must use the same average.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0361 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L362)

## O007-CORR-0306

**Reported** · mathematical-spurious-scale-denominator

O007-FREMLIN-V2-S274 · mt274.tex line 128-129

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\Bover1{2\pi\sigma_1\sigma_2}e^{-(\zeta_1^2+\zeta_2^2)/2}
~~~~

**Correction or proposal**

~~~~text
\Bover1{2\pi}e^{-(\zeta_1^2+\zeta_2^2)/2}
~~~~

**Evidence**

~~~~text
Z_1 and Z_2 were just standardized, so their joint density is the product of two standard-normal densities and contains no sigma_1 sigma_2 scale factor.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0306 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L307)

## O007-CORR-0307

**Reported** · mathematical-wrong-summand-indices

O007-FREMLIN-V2-S274 · mt274.tex line 184

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$W_j=\sum_{i=0}^{j-1}U_j+\sum_{i=j+1}^nV_j$
~~~~

**Correction or proposal**

~~~~text
$W_j=\sum_{i=0}^{j-1}U_i+\sum_{i=j+1}^nV_i$
~~~~

**Evidence**

~~~~text
W_j must contain all the other indexed summands so that Z_j=W_j+V_j and Z_{j+1}=W_j+U_j; repeating U_j and V_j does not yield either identity.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0307 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L308)

## O007-CORR-0308

**Reported** · mathematical-wrong-function-argument

O007-FREMLIN-V2-S274 · mt274.tex line 195-197

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$(w,u)\mapsto h(w,u)$
~~~~

**Correction or proposal**

~~~~text
$(w,u)\mapsto h(w+u)$
~~~~

**Evidence**

~~~~text
The lemma declares h as a unary real function, and both the preceding addition map and the following three-variable integrand require composition h(w+u), not an undefined binary h(w,u).
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0308 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L309)

## O007-CORR-0309

**Reported** · mathematical-missing-domain-extension

O007-FREMLIN-V2-S274 · mt274.tex line 309-311

*Version*  
mt2.2016

**Reading or claim**

~~~~text
for $|x|\le\epsilon$.
~~~~

**Correction or proposal**

~~~~text
$h(x)=1\text{ jika }x\le-\epsilon,\quad\text{dan}\quad h(x)=0\text{ jika }x\ge\epsilon$
~~~~

**Evidence**

~~~~text
The lemma requires a function on all of R with the stated constant tails, but the proof only defined it on the closed transition interval; the constant extensions complete the construction and match the endpoint derivatives.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0309 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L310)

## O007-CORR-0310

**Reported** · mathematical-missing-translated-function-subscript

O007-FREMLIN-V2-S274 · mt274.tex line 445-447

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$\sup_{x\in\Bbb R}|h'''(x)|=M_3$
~~~~

**Correction or proposal**

~~~~text
$\sup_{x\in\Bbb R}|h_t'''(x)|=M_3$
~~~~

**Evidence**

~~~~text
This paragraph states derivative bounds for the translate h_t; the second bound must name h_t just as the preceding h_t double-prime bound does.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0310 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L311)

## O007-CORR-0311

**Reported** · mathematical-wrong-indicator-endpoint

O007-FREMLIN-V2-S274 · mt274.tex line 470-472

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$\chi\ocint{-\infty,a-2\epsilon}\le h_{a-\epsilon}\le\chi\ocint{\infty,a}\le h_{a+\epsilon}\le\chi\ocint{-\infty,a+\epsilon}$
~~~~

**Correction or proposal**

~~~~text
$\chi\ocint{-\infty,a-2\epsilon}\le h_{a-\epsilon}\le\chi\ocint{-\infty,a}\le h_{a+\epsilon}\le\chi\ocint{-\infty,a+\epsilon}$
~~~~

**Evidence**

~~~~text
The middle indicator is the same left-tail distribution event as the two surrounding indicators; an interval beginning at positive infinity is empty and breaks the sandwich.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0311 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L312)

## O007-CORR-0312

**Reported** · mathematical-wrong-normalization-index

O007-FREMLIN-V2-S274 · mt274.tex line 646-647

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\int_{\{x:|x|>\epsilon\sigma\sqrt{n}\}}x^2\nu(dx)
~~~~

**Correction or proposal**

~~~~text
\int_{\{x:|x|>\epsilon\sigma\sqrt{n+1}\}}x^2\nu(dx)
~~~~

**Evidence**

~~~~text
The proof defines s_n=sigma sqrt(n+1) immediately above, so expanding psi_{epsilon s_n} requires the same n+1 threshold.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0312 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L313)

## O007-CORR-0305

**Reported** · mathematical-wrong-integral-bound

O007-FREMLIN-V2-S274 · mt274.tex line 79-82

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\int_{\infty}^ce^{-(x-a)^2/2\sigma^2}dx
~~~~

**Correction or proposal**

~~~~text
\int_{-\infty}^ce^{-(x-a)^2/2\sigma^2}dx
~~~~

**Evidence**

~~~~text
The change of variables covers the normal left tail up to c and the next integral explicitly starts at negative infinity; a positive-infinity lower bound would reverse or empty the intended integral.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0305 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L306)

## O007-CORR-0313

**Reported** · mathematical-missing-centering

O007-FREMLIN-V2-S274 · mt274.tex line 880-885

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$S_n=\Bover1{\sqrt{n+1}}(X_0+\ldots+X_n)$
~~~~

**Correction or proposal**

~~~~text
$S_n=c+\Bover1{\sqrt{n+1}}\sum_{i=0}^n(X_i-c)$
~~~~

**Evidence**

~~~~text
For common expectation c, the uncentered normalized sum has expectation c sqrt(n+1) and cannot converge to N(c,sigma^2). Centering each summand and adding c yields exactly the asserted limiting mean and variance.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0313 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L314)

## O007-CORR-0314

**Reported** · mathematical-stray-delimiter

O007-FREMLIN-V2-S274 · mt274.tex line 932-935

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$\lim_{m\to\infty}\Pr(|\sum_{i=n}^mt_iX_i|\ge 1)\ge\bover12)$
~~~~

**Correction or proposal**

~~~~text
$\lim_{m\to\infty}\Pr(|\sum_{i=n}^mt_iX_i|\ge 1)\ge\bover12$
~~~~

**Evidence**

~~~~text
The final closing parenthesis has no opening mate and lies outside the probability expression; removing it restores the intended one-half lower bound.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0314 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L315)

## O007-CORR-0315

**Reported** · mathematical-impossible-indicator-sandwich

O007-FREMLIN-V2-S274 · mt274.tex line 963-965

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$\chi\ocint{-\infty,-\epsilon}\le h\le\chi\coint{\epsilon,\infty}$
~~~~

**Correction or proposal**

~~~~text
$\chi\ocint{-\infty,-\epsilon}\le h\le\chi\ocint{-\infty,\epsilon}$
~~~~

**Evidence**

~~~~text
At x below -epsilon the lower indicator is one while the printed upper right-tail indicator is zero, making the inequalities impossible. The upper indicator must be the left tail through epsilon, as in Lemma 274E.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0315 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L316)

## O007-CORR-0321

**Reported** · mathematical-wrong-dyadic-index-bound

O007-FREMLIN-V2-S275 · mt275.tex line 1024-1027

*Version*  
mt2.2016

**Reading or claim**

~~~~text
intervals of the type $[0,2^{-n}r]$ for $r\le 2^{-n}$
~~~~

**Correction or proposal**

~~~~text
interval jenis $[0,2^{-n}r]$ untuk $r\le 2^n$
~~~~

**Evidence**

~~~~text
The dyadic endpoints on [0,1] are 2^{-n}r with integer indices up to 2^n. The printed r<=2^{-n} permits no positive integer index for n>0 and cannot generate the stated partition intervals I_n(t).
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0321 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L322)

## O007-CORR-0322

**Reported** · mathematical-wrong-filtration-surface

O007-FREMLIN-V2-S275 · mt275.tex line 1051-1054

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$\sequencen{X_n}$ be a uniformly integrable martingale adapted to $\Sigma_n$
~~~~

**Correction or proposal**

~~~~text
$\sequencen{X_n}$ adalah martingal terintegralkan secara seragam yang teradaptasi terhadap $\sequencen{\Sigma_n}$
~~~~

**Evidence**

~~~~text
A martingale is adapted to the non-decreasing filtration sequencen{Sigma_n} declared immediately before, not to the single varying symbol Sigma_n without its sequence binder; the stopping time two lines later uses the full filtration correctly.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0322 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L323)

## O007-CORR-0317

**Reported** · mathematical-wrong-underlying-set-symbol

O007-FREMLIN-V2-S275 · mt275.tex line 781-785

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$X\setminus E\in\tilde\Sigma_{\tau}$
~~~~

**Correction or proposal**

~~~~text
$\Omega\setminus E\in\tilde\Sigma_{\tau}$
~~~~

**Evidence**

~~~~text
The displayed complement immediately above is Omega minus E and the proof is verifying closure of a sigma-subalgebra of Sigma on Omega; X is not an underlying set here.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0317 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L318)

## O007-CORR-0318

**Reported** · mathematical-wrong-underlying-set-symbol

O007-FREMLIN-V2-S275 · mt275.tex line 841-844

*Version*  
mt2.2016

**Reading or claim**

~~~~text
partitions of conegligible subsets of $X$
~~~~

**Correction or proposal**

~~~~text
partisi dari himpunan bagian koterabaikan dari $\Omega$
~~~~

**Evidence**

~~~~text
The H_k and H'_k are level sets of stopping times on Omega and form partitions of conegligible subsets of that probability-space domain; no set X is bound.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0318 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L319)

## O007-CORR-0316

**Reported** · mathematical-wrong-underlying-set-symbol

O007-FREMLIN-V2-S275 · mt275.tex line 86-90

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$\mu$-negligible subsets of $X$ belong to $\Sigma_0$
~~~~

**Correction or proposal**

~~~~text
himpunan yang terabaikan terhadap $\mu$ di dalam $\Omega$ termasuk dalam $\Sigma_0$
~~~~

**Evidence**

~~~~text
The surrounding martingale examples are defined on the probability space Omega, while X denotes a random variable rather than an underlying set whose negligible subsets could be measured.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0316 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L317)

## O007-CORR-0319

**Reported** · mathematical-misplaced-event-parenthesis

O007-FREMLIN-V2-S275 · mt275.tex line 969-971

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$\Pr(\sup_{n\in\Bbb N}|X_n|)\ge\epsilon)\le\bover1\epsilon\sup_{n\in\Bbb N}\Expn(|X_n|)$
~~~~

**Correction or proposal**

~~~~text
$\Pr(\sup_{n\in\Bbb N}|X_n|\ge\epsilon)\le\bover1\epsilon\sup_{n\in\Bbb N}\Expn(|X_n|)$
~~~~

**Evidence**

~~~~text
The maximal inequality bounds the probability of the event that the supremum is at least epsilon; the printed parenthesis closes Pr before the event comparison and leaves an unmatched final parenthesis.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0319 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L320)

## O007-CORR-0320

**Reported** · mathematical-missing-math-delimiter-and-clause-punctuation

O007-FREMLIN-V2-S275 · mt275.tex line 999-1002

*Version*  
mt2.2016

**Reading or claim**

~~~~text
for each $n\in\Bbb N\,\,X_n$ is a conditional expectation
~~~~

**Correction or proposal**

~~~~text
untuk setiap $n\in\Bbb N,\ X_n$ adalah suatu ekspektasi bersyarat
~~~~

**Evidence**

~~~~text
The printed atom absorbs X_n into the membership formula and lacks the punctuation separating the quantified index from the subject; a comma inside the preserved atom restores the intended clause without changing its variables.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0320 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L321)

## O007-CORR-0289

**Reported** · mathematical-missing-square-grouping

O007-FREMLIN-V2-S276 · mt276.tex line 291-295

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$\Expn(Y_n+X'_n)^2$
~~~~

**Correction or proposal**

~~~~text
$\Expn((Y_n+X'_n)^2)$
~~~~

**Evidence**

~~~~text
The next equality expands the expectation of the square of Y_n+X'_n; squaring its expectation would not yield the displayed second-moment identity.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0289 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L290)

## O007-CORR-0290

**Reported** · mathematical-undefined-underlying-set

O007-FREMLIN-V2-S276 · mt276.tex line 377-378

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$|\int_{X\setminus E}W_k|\le\lim_{n\to\Cal F}\int_{X\setminus E}|F_k(X_n)-F_{k-1}(X_n)|$
~~~~

**Correction or proposal**

~~~~text
$|\int_{\Omega\setminus E}W_k|\le\lim_{n\to\Cal F}\int_{\Omega\setminus E}|F_k(X_n)-F_{k-1}(X_n)|$
~~~~

**Evidence**

~~~~text
The lemma fixes Omega as the probability-space domain and defines E as a subset of Omega; no underlying set X is bound here.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0290 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L291)

## O007-CORR-0291

**Reported** · mathematical-undefined-underlying-set

O007-FREMLIN-V2-S276 · mt276.tex line 382-384

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$\Expn(|W_k|)=\int_EW_k-\int_{X\setminus E}W_k\le\cdots$
~~~~

**Correction or proposal**

~~~~text
$\Expn(|W_k|)=\int_EW_k-\int_{\Omega\setminus E}W_k\le\cdots$
~~~~

**Evidence**

~~~~text
This is the same positive/negative-part decomposition as the preceding bound and its complementary domain must again be Omega minus E.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0291 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L292)

## O007-CORR-0292

**Reported** · mathematical-wrong-underlying-set-symbol

O007-FREMLIN-V2-S276 · mt276.tex line 426

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$\mu X=1$
~~~~

**Correction or proposal**

~~~~text
$\mu\Omega=1$
~~~~

**Evidence**

~~~~text
The theorem and this proof use the measure space (Omega,Sigma,mu); the probability-space reduction requires mu(Omega)=1 and no set X is bound.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0292 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L293)

## O007-CORR-0293

**Reported** · mathematical-wrong-bound-variable

O007-FREMLIN-V2-S276 · mt276.tex line 512-515

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$\Expn_m(X)(\omega)=\cdots$ if $x\in A\in\Cal A_m$
~~~~

**Correction or proposal**

~~~~text
$\Expn_m(X)(\omega)=\cdots$ jika $\omega\in A\in\Cal A_m$
~~~~

**Evidence**

~~~~text
The conditional expectation is being evaluated at omega and the atom containing that same point must be selected; x is unbound in the definition.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0293 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L294)

## O007-CORR-0294

**Reported** · mathematical-missing-summand-grouping

O007-FREMLIN-V2-S276 · mt276.tex line 567

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$\Bover1{n+1}\sum_{i=0}^nX_{r(i)}-F_i(X_{r(i)})\to0$
~~~~

**Correction or proposal**

~~~~text
$\Bover1{n+1}\sum_{i=0}^n(X_{r(i)}-F_i(X_{r(i)}))\to0$
~~~~

**Evidence**

~~~~text
The argument averages the first component of the four-term decomposition for every i; without parentheses only X is summed and the index i remains free in F_i.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0294 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L295)

## O007-CORR-0295

**Reported** · mathematical-missing-summand-grouping

O007-FREMLIN-V2-S276 · mt276.tex line 577

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$\Bover1{n+1}\sum_{i=0}^nF_i(X_{r(i)})-Y_i-Z_{i,r(i)}\to0$
~~~~

**Correction or proposal**

~~~~text
$\Bover1{n+1}\sum_{i=0}^n(F_i(X_{r(i)})-Y_i-Z_{i,r(i)})\to0$
~~~~

**Evidence**

~~~~text
The second component is the average of the complete approximation error for each i; ungrouped Y_i and Z_i would lie outside the sum with free i.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0295 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L296)

## O007-CORR-0296

**Reported** · mathematical-misapplied-truncation

O007-FREMLIN-V2-S276 · mt276.tex line 606-614

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$\int F_n(X_{r(n)}-Y_n)^2$
~~~~

**Correction or proposal**

~~~~text
$\int(F_n(X_{r(n)})-Y_n)^2$
~~~~

**Evidence**

~~~~text
Membership in J_n supplies the squared L2 error between the truncated variable F_n(X_r(n)) and Y_n; applying F_n to their difference is a different unsupported quantity.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0296 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L297)

## O007-CORR-0297

**Reported** · mathematical-wrong-limit

O007-FREMLIN-V2-S276 · mt276.tex line 627

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$\Bover1{n+1}\sum_{i=0}^nX_{r(i)}\to0$
~~~~

**Correction or proposal**

~~~~text
$\Bover1{n+1}\sum_{i=0}^nX_{r(i)}\to Y$
~~~~

**Evidence**

~~~~text
Components (i), (ii), and (iv) tend to zero while component (iii) tends to Y; the assertion at the start of part (d) and its later use both require the total to tend to Y.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0297 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L298)

## O007-CORR-0298

**Reported** · mathematical-missing-absolute-value

O007-FREMLIN-V2-S276 · mt276.tex line 661

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$\sup_{n\in\Bbb N}\int\Bover1f\times X_nd\nu<\infty$
~~~~

**Correction or proposal**

~~~~text
$\sup_{n\in\Bbb N}\int|\Bover1f\times X_n|d\nu<\infty$
~~~~

**Evidence**

~~~~text
The probability-space case requires a uniform L1 bound. Under dnu=f dmu this equals the stated hypothesis only with the absolute value around f^{-1}X_n.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0298 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L299)

## O007-CORR-0299

**Reported** · mathematical-wrong-summation-limit

O007-FREMLIN-V2-S276 · mt276.tex line 745

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$\sequencen{\Bover1{n+1}\sum_{i=0}^{\infty}X_i}$
~~~~

**Correction or proposal**

~~~~text
$\sequencen{\Bover1{n+1}\sum_{i=0}^{n}X_i}$
~~~~

**Evidence**

~~~~text
The exercise asks for convergence of the sequence of finite Cesaro means; an infinite numerator is independent of n and need not even be defined under the stated finite-expectation hypothesis.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0299 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L300)

## O007-CORR-0392

**Reported** · mathematical-bound-variable

O007-FREMLIN-V2-S282 · mt282.tex line 1271

*Version*  
mt2.2016

**Reading or claim**

~~~~text
f_1(x)=f(x) with x in the domain test
~~~~

**Correction or proposal**

~~~~text
f_1(t)=f(t) with t in the domain test
~~~~

**Evidence**

~~~~text
The function definition and its domain predicate must use the local variable t.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0392 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L393)

## O007-CORR-0393

**Reported** · mathematical-double-ended-index

O007-FREMLIN-V2-S282 · mt282.tex line 1301-1302

*Version*  
mt2.2016

**Reading or claim**

~~~~text
Fourier coefficient sequences indexed by N
~~~~

**Correction or proposal**

~~~~text
Fourier coefficient sequences indexed by Z
~~~~

**Evidence**

~~~~text
Both coefficient sequences are double-ended.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0393 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L394)

## O007-CORR-0394

**Reported** · mathematical-normalization

O007-FREMLIN-V2-S282 · mt282.tex line 1344-1346

*Version*  
mt2.2016

**Reading or claim**

~~~~text
mixed normalized and unnormalized integration-by-parts terms
~~~~

**Correction or proposal**

~~~~text
consistently normalized identity
~~~~

**Evidence**

~~~~text
The boundary and coefficient terms now share the 1/(2 pi) normalization.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0394 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L395)

## O007-CORR-0407

**Reported** · source-terminology-repair

O007-FREMLIN-V2-S282 · mt282.tex line 1373

*Version*  
mt2.2016

**Reading or claim**

~~~~text
literally translated 'benar-benar dapat dijumlahkan'
~~~~

**Correction or proposal**

~~~~text
terjumlah mutlak
~~~~

**Evidence**

~~~~text
Use the established Indonesian term for absolute summability.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0407 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L408)

## O007-CORR-0395

**Reported** · mathematical-double-ended-index

O007-FREMLIN-V2-S282 · mt282.tex line 1387-1388

*Version*  
mt2.2016

**Reading or claim**

~~~~text
double-ended exercise sequence indexed by N
~~~~

**Correction or proposal**

~~~~text
double-ended exercise sequence indexed by Z
~~~~

**Evidence**

~~~~text
The exercise quantifies over all integer Fourier indices.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0395 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L396)

## O007-CORR-0396

**Reported** · mathematical-trigonometric-argument

O007-FREMLIN-V2-S282 · mt282.tex line 1439-1440

*Version*  
mt2.2016

**Reading or claim**

~~~~text
Taylor series for arctan(pi/4)
~~~~

**Correction or proposal**

~~~~text
Taylor series for arctan 1 = pi/4
~~~~

**Evidence**

~~~~text
The displayed Gregory series evaluates arctan(1), not arctan(pi/4).
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0396 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L397)

## O007-CORR-0397

**Reported** · mathematical-summation-scope

O007-FREMLIN-V2-S282 · mt282.tex line 1522-1523

*Version*  
mt2.2016

**Reading or claim**

~~~~text
sum |c_k|^2 + |d_k|^2 with d_k outside scope
~~~~

**Correction or proposal**

~~~~text
sum (|c_k|^2+|d_k|^2)
~~~~

**Evidence**

~~~~text
Both coefficient terms belong inside the same summation.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0397 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L398)

## O007-CORR-0408

**Reported** · source-language-repair

O007-FREMLIN-V2-S282 · mt282.tex line 1522-1526

*Version*  
mt2.2016

**Reading or claim**

~~~~text
malformed either/or exercise sentence
~~~~

**Correction or proposal**

~~~~text
natural Indonesian either/or sentence retaining both conditions
~~~~

**Evidence**

~~~~text
Rewrite the prose while preserving both hypotheses, italic command atoms, formulae, and exercise identity.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0408 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L409)

## O007-CORR-0398

**Reported** · mathematical-double-ended-index

O007-FREMLIN-V2-S282 · mt282.tex line 1532-1534

*Version*  
mt2.2016

**Reading or claim**

~~~~text
double-ended exercise sequence indexed by N
~~~~

**Correction or proposal**

~~~~text
double-ended exercise sequence indexed by Z
~~~~

**Evidence**

~~~~text
The exercise sequence ranges over all integer indices.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0398 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L399)

## O007-CORR-0399

**Reported** · mathematical-parseval-limits

O007-FREMLIN-V2-S282 · mt282.tex line 1784-1786

*Version*  
mt2.2016

**Reading or claim**

~~~~text
Parseval integral from pi to pi
~~~~

**Correction or proposal**

~~~~text
Parseval integral from -pi to pi
~~~~

**Evidence**

~~~~text
The zero-length authority integral is corrected to the Parseval interval.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0399 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L400)

## O007-CORR-0390

**Reported** · mathematical-double-ended-index

O007-FREMLIN-V2-S282 · mt282.tex line 879

*Version*  
mt2.2016

**Reading or claim**

~~~~text
for every $k\in\Bbb N$
~~~~

**Correction or proposal**

~~~~text
untuk setiap $k\in\Bbb Z$
~~~~

**Evidence**

~~~~text
The Fourier coefficient map is double-ended, so its index is over Z.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0390 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L391)

## O007-CORR-0391

**Reported** · mathematical-truncation-index

O007-FREMLIN-V2-S282 · mt282.tex line 942

*Version*  
mt2.2016

**Reading or claim**

~~~~text
c^{(n)}_k with k\in\Bbb N
~~~~

**Correction or proposal**

~~~~text
c^{(n)}_k with k\in\Bbb Z
~~~~

**Evidence**

~~~~text
The truncation condition |k|<=n binds a double-ended sequence.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0391 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L392)

## O007-CORR-0404

**Reported** · source-cross-reference-adjudication

O007-FREMLIN-V2-S283 · mt283.tex line 1073-1077

*Version*  
mt2.2016

**Reading or claim**

~~~~text
stale trailing %283Wi comment and old (e) wording
~~~~

**Correction or proposal**

~~~~text
stable 283Wj header with visible reference to the preceding Gaussian item
~~~~

**Evidence**

~~~~text
283Wj is a distinct current source ID; the trailing percent comment is metadata. The visible reference is clarified without creating an ID collision.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0404 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L405)
