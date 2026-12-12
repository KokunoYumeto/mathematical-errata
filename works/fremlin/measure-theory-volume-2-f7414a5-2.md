# Measure Theory · Volume 2

D. H. Fremlin

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

120 reported

## O007-CORR-0134

**Reported** · mathematical-wrong-representative-variable

O007-FREMLIN-V2-S245 · mt245.tex line 264

*Version*  
mt2.2016

**Reading or claim**

~~~~text
v^{\ssbullet}=v
~~~~

**Correction or proposal**

~~~~text
g^{\ssbullet}=v
~~~~

**Evidence**

~~~~text
g is the measurable representative selected for v; applying the equivalence-class operator to v itself is ill-typed.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0134 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L135)

## O007-CORR-0135

**Reported** · mathematical-wrong-quotient-pseudometric

O007-FREMLIN-V2-S245 · mt245.tex line 304

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\rho_F(\bar h(v),\bar h(u))
~~~~

**Correction or proposal**

~~~~text
\bar\rho_F(\bar h(v),\bar h(u))
~~~~

**Evidence**

~~~~text
The arguments lie in quotient space L^0, whose pseudometric is bar-rho_F.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0135 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L136)

## O007-CORR-0136

**Reported** · mathematical-wrong-quotient-pseudometric

O007-FREMLIN-V2-S245 · mt245.tex line 304

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\rho_F(v,u)
~~~~

**Correction or proposal**

~~~~text
\bar\rho_F(v,u)
~~~~

**Evidence**

~~~~text
The variables are elements of quotient space L^0, so the bar-rho_F pseudometric is required.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0136 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L137)

## O007-CORR-0137

**Reported** · mathematical-missing-parenthesis

O007-FREMLIN-V2-S245 · mt245.tex line 321

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\min(1,|h(g_n(x))-h(f(x))|\,\mu(dx)
~~~~

**Correction or proposal**

~~~~text
\min(1,|h(g_n(x))-h(f(x))|)\,\mu(dx)
~~~~

**Evidence**

~~~~text
The min expression must close before the measure differential.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0137 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L138)

## O007-CORR-0138

**Reported** · mathematical-wrong-intersection-index

O007-FREMLIN-V2-S245 · mt245.tex line 474

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\bigcap_{k\le n}A_n(F)
~~~~

**Correction or proposal**

~~~~text
\bigcap_{k\le n}A_k(F)
~~~~

**Evidence**

~~~~text
The finite filter intersection over earlier choices is what makes consecutive selections share A_n(F) and proves the next estimate.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0138 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L139)

## O007-CORR-0139

**Reported** · mathematical-missing-absolute-value

O007-FREMLIN-V2-S245 · mt245.tex line 658

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\min(f(x),1)
~~~~

**Correction or proposal**

~~~~text
\min(|f(x)|,1)
~~~~

**Evidence**

~~~~text
The defining functional tau_F uses the modulus of f, so the equivalent formula must also use |f(x)|.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0139 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L140)

## O007-CORR-0140

**Reported** · mathematical-missing-absolute-value

O007-FREMLIN-V2-S245 · mt245.tex line 659

*Version*  
mt2.2016

**Reading or claim**

~~~~text
f(x)>\epsilon
~~~~

**Correction or proposal**

~~~~text
|f(x)|>\epsilon
~~~~

**Evidence**

~~~~text
The equivalent tail formulation of tau_{F,epsilon} is defined by the modulus of f.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0140 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L141)

## O007-CORR-0145

**Reported** · mathematical-wrong-integral-domain

O007-FREMLIN-V2-S246 · mt246.tex line 124

*Version*  
mt2.2016

**Reading or claim**

~~~~text
|a|\int_E(|u|-M\chi E)^+
~~~~

**Correction or proposal**

~~~~text
|a|\int(|u|-M\chi E)^+
~~~~

**Evidence**

~~~~text
An integral restricted to E cannot control the tail outside E; homogeneity and uniform integrability require the whole-space integral.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0145 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L146)

## O007-CORR-0146

**Reported** · mathematical-wrong-integral-domain

O007-FREMLIN-V2-S246 · mt246.tex line 125

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\int_E(|v|-|a|M\chi E)^+
~~~~

**Correction or proposal**

~~~~text
\int(|v|-|a|M\chi E)^+
~~~~

**Evidence**

~~~~text
The conclusion likewise needs the whole-space integral from Definition 246Ab.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0146 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L147)

## O007-CORR-0147

**Reported** · mathematical-wrong-tail-bound

O007-FREMLIN-V2-S246 · mt246.tex line 438

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\int_{X\setminus E}|u|\le\delta
~~~~

**Correction or proposal**

~~~~text
\int_{X\setminus E}|u|\le2\epsilon
~~~~

**Evidence**

~~~~text
Applying 246F to u chi(X minus E) and the preceding epsilon bound gives 2 epsilon; delta has no such role.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0147 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L148)

## O007-CORR-0148

**Reported** · mathematical-wrong-integral-domain

O007-FREMLIN-V2-S246 · mt246.tex line 636

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\int_E(v-M\chi E)^+
~~~~

**Correction or proposal**

~~~~text
\int(v-M\chi E)^+
~~~~

**Evidence**

~~~~text
Uniform integrability of the singleton {v} supplies a whole-space integral; restricting to E leaves the tail uncontrolled.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0148 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L149)

## O007-CORR-0149

**Reported** · mathematical-wrong-integral-domain

O007-FREMLIN-V2-S246 · mt246.tex line 643-644

*Version*  
mt2.2016

**Reading or claim**

~~~~text
concluding display uses two \int_E terms
~~~~

**Correction or proposal**

~~~~text
concluding display uses whole-space integrals
~~~~

**Evidence**

~~~~text
Both displayed integrals must be whole-space integrals to prove Definition 246Ab.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0149 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L150)

## O007-CORR-0150

**Reported** · mathematical-invalid-control-measure

O007-FREMLIN-V2-S246 · mt246.tex line 848

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\mu=\sum a_n\nu_n
~~~~

**Correction or proposal**

~~~~text
\mu=\sum a_n|\nu_n|
~~~~

**Evidence**

~~~~text
The nu_n are signed functionals. A positive common control measure must use total variations; the signed sum can cancel and need not be a measure.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0150 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L151)

## O007-CORR-0152

**Reported** · mathematical-wrong-cluster-point-characterization

O007-FREMLIN-V2-S247 · mt247.tex line 186-192

*Version*  
mt2.2016

**Reading or claim**

~~~~text
u belongs to every weakly open set containing the tail
~~~~

**Correction or proposal**

~~~~text
u is a cluster point of every tail, so each weak neighborhood meets it
~~~~

**Evidence**

~~~~text
The proof needs u to be a cluster point of each tail in order to choose a tail member in the weak neighborhood; belonging to open sets that contain the tail is unrelated.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0152 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L153)

## O007-CORR-0153

**Reported** · source-prose-duplication

O007-FREMLIN-V2-S247 · mt247.tex line 274

*Version*  
mt2.2016

**Reading or claim**

~~~~text
shows that 243Gb it is nearly valid
~~~~

**Correction or proposal**

~~~~text
menunjukkan bahwa 243Gb hampir berlaku
~~~~

**Evidence**

~~~~text
The stray 'it' makes the authority sentence ungrammatical; the Indonesian text retains the intended clause.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0153 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L154)

## O007-CORR-0151

**Reported** · mathematical-free-variable-in-integrand

O007-FREMLIN-V2-S247 · mt247.tex line 351

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\sum a_i\int_{F_i}u
~~~~

**Correction or proposal**

~~~~text
\sum a_i\int_{F_i}u_0
~~~~

**Evidence**

~~~~text
This display decomposes the integral of u_0 and must use the just-proved identity integral over F_i of u_0 = nu F_i. Bare u is the unrelated filter variable.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0151 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L152)

## O007-CORR-0157

**Reported** · mathematical-wrong-second-factor-set

O007-FREMLIN-V2-S251 · mt251.tex line 284

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\nu E_n
~~~~

**Correction or proposal**

~~~~text
\nu F_n
~~~~

**Evidence**

~~~~text
The two rectangle factors are E_n and F_n; nu is the measure on the second factor and every adjacent formula correctly uses nu F_n.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0157 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L158)

## O007-CORR-0154

**Reported** · mathematical-wrong-projection

O007-FREMLIN-V2-S251 · mt251.tex line 762

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\pi_1^{-1}[E]\cap\pi_1^{-1}[F]
~~~~

**Correction or proposal**

~~~~text
\pi_1^{-1}[E]\cap\pi_2^{-1}[F]
~~~~

**Evidence**

~~~~text
The preceding lines define the second projection onto R^s and establish measurability of its inverse image of F; applying pi_1 to F is generally ill-typed.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0154 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L155)

## O007-CORR-0155

**Reported** · mathematical-undefined-cover-index

O007-FREMLIN-V2-S251 · mt251.tex line 843

*Version*  
mt2.2016

**Reading or claim**

~~~~text
F\subseteq\bigcup_{n\in\Bbb N}F_n
~~~~

**Correction or proposal**

~~~~text
F\subseteq\bigcup_{n\in\Bbb N}J_n
~~~~

**Evidence**

~~~~text
The proof declares I_n and J_n and uses J_n in every following bound and rectangle; F_n is undeclared in this context.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0155 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L156)

## O007-CORR-0158

**Reported** · mathematical-wrong-proof-part-reference

O007-FREMLIN-V2-S251 · mt251.tex line 904

*Version*  
mt2.2016

**Reading or claim**

~~~~text
Putting (c) and (d) together
~~~~

**Correction or proposal**

~~~~text
Dengan menggabungkan (b) dan (d)
~~~~

**Evidence**

~~~~text
Part (b) proves theta is at most the outer measure and part (d) proves the reverse inequality; part (c) concerns rectangles and does not supply the stated equality.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0158 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L159)

## O007-CORR-0156

**Reported** · mathematical-wrong-factor-measure

O007-FREMLIN-V2-S251 · mt251.tex line 941

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\mu F=\sum_{j\in J}\mu(F\cap Y_j)
~~~~

**Correction or proposal**

~~~~text
\nu F=\sum_{j\in J}\nu(F\cap Y_j)
~~~~

**Evidence**

~~~~text
F and Y_j are subsets of the second factor Y governed by nu; the following estimate already uses nu F and nu(F intersect Y_j).
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0156 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L157)

## O007-CORR-0159

**Reported** · mathematical-wrong-factor-measure-symbol

O007-FREMLIN-V2-S252 · mt252.tex line 1015

*Version*  
mt2.2016

**Reading or claim**

~~~~text
writing \mu for Lebesgue measure
~~~~

**Correction or proposal**

~~~~text
dengan menuliskan \nu untuk ukuran Lebesgue
~~~~

**Evidence**

~~~~text
Section 252N puts Lebesgue measure on the second factor R and every adjacent iterated integral denotes that measure by nu; mu remains the measure on X.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0159 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L160)

## O007-CORR-0160

**Reported** · mathematical-wrong-section-measure

O007-FREMLIN-V2-S252 · mt252.tex line 1123

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\mu W[\{x\}]=\sup_n\nu(Y_n\cap W[\{x\}])
~~~~

**Correction or proposal**

~~~~text
\nu W[\{x\}]=\sup_n\nu(Y_n\cap W[\{x\}])
~~~~

**Evidence**

~~~~text
Each ordinate W[{x}] is a subset of Y and its measure is the second-factor measure nu; the defining supremum on the same line already uses nu.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0160 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L161)

## O007-CORR-0168

**Reported** · mathematical-malformed-display-delimiter

O007-FREMLIN-V2-S252 · mt252.tex line 1137-1138

*Version*  
mt2.2016

**Reading or claim**

~~~~text
premature $$ before =\sum_{k=1}^{4^n}
~~~~

**Correction or proposal**

~~~~text
single coherent display h_n(x)=\int...=\sum_{k=1}^{4^n}...
~~~~

**Evidence**

~~~~text
The extra display terminator splits one defining equality inside Centerline. The derivative restores one typed formula; raw source atom 839 (SHA-256 0642bff22846e70862a8522b9d879e79327d148b0b5cf9b8a42200286f687853) is absorbed and explicitly ledgered as a source-math deletion in unit QA.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0168 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L169)

## O007-CORR-0164

**Reported** · mathematical-extra-opening-parenthesis

O007-FREMLIN-V2-S252 · mt252.tex line 1380

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\Bover12((g(x^-)+g(x^+))
~~~~

**Correction or proposal**

~~~~text
\Bover12(g(x^-)+g(x^+))
~~~~

**Evidence**

~~~~text
The parallel Stieltjes term has one unmatched extra opening parenthesis; removing it restores the same averaged-endpoint form as the preceding f term.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0164 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L165)

## O007-CORR-0161

**Reported** · mathematical-wrong-third-space-label

O007-FREMLIN-V2-S252 · mt252.tex line 1400

*Version*  
mt2.2016

**Reading or claim**

~~~~text
(X_2,\Sigma_3,\mu_3)
~~~~

**Correction or proposal**

~~~~text
(X_3,\Sigma_3,\mu_3)
~~~~

**Evidence**

~~~~text
The exercise declares three spaces and immediately uses X_1 times X_2 times X_3; the third triple must begin with X_3.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0161 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L162)

## O007-CORR-0169

**Reported** · mathematical-wrong-coordinate-domain

O007-FREMLIN-V2-S252 · mt252.tex line 1417-1418

*Version*  
mt2.2016

**Reading or claim**

~~~~text
for other x, y\in\BbbR^2
~~~~

**Correction or proposal**

~~~~text
di titik (x,y)\in\BbbR^2 lainnya
~~~~

**Evidence**

~~~~text
The domain is the plane: x and y are real coordinates while the ordered pair (x,y) lies in R^2. The derivative restores the correctly typed product point; raw source atom 1045 for the detached x (SHA-256 2d711642b726b04401627ca9fbac32f5c8530fb1903cc4db02258717921a4881) is absorbed and explicitly ledgered as a source-math deletion in unit QA.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0169 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L170)

## O007-CORR-0162

**Reported** · mathematical-missing-function-subscript

O007-FREMLIN-V2-S252 · mt252.tex line 1714

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\Omega^*\symmdiff\Omega^*_g
~~~~

**Correction or proposal**

~~~~text
\Omega^*_f\symmdiff\Omega^*_g
~~~~

**Evidence**

~~~~text
The preceding definitions introduce Omega_f^* and Omega_g^* and the claimed symmetric-difference identity must compare those two sets.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0162 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L163)

## O007-CORR-0163

**Reported** · mathematical-malformed-integral-formula

O007-FREMLIN-V2-S252 · mt252.tex line 1717-1719

*Version*  
mt2.2016

**Reading or claim**

~~~~text
premature math delimiter after \dom g and \mu(\{...\}da
~~~~

**Correction or proposal**

~~~~text
single coherent display \mu(\{...\})\,da
~~~~

**Evidence**

~~~~text
The source closes math mode inside the set builder and omits the closing measure parenthesis before da. The derivative restores one typed integral; raw source atom 1350 (SHA-256 9f35ebee719b66aac436d5e685cc90901e7f56f09c007d3b971c3435571e32ea) is absorbed and explicitly ledgered as a source-math deletion in unit QA.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0163 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L164)

## O007-CORR-0165

**Reported** · mathematical-wrong-product-point-variable

O007-FREMLIN-V2-S252 · mt252.tex line 558

*Version*  
mt2.2016

**Reading or claim**

~~~~text
x\in X\times Y
~~~~

**Correction or proposal**

~~~~text
(x,y)\in X\times Y
~~~~

**Evidence**

~~~~text
The piecewise definition is on X times Y and the preceding branch uses both coordinates; the zero branch must quantify the other product points (x,y), not a single x alleged to lie in the product.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0165 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L166)

## O007-CORR-0167

**Reported** · mathematical-malformed-equality-prose

O007-FREMLIN-V2-S252 · mt252.tex line 565-566

*Version*  
mt2.2016

**Reading or claim**

~~~~text
integral exists $=\int\tilde f_nd\lambda$
~~~~

**Correction or proposal**

~~~~text
integral terdefinisi dan sama dengan $\int\tilde f_nd\lambda$
~~~~

**Evidence**

~~~~text
The authority places a bare equality sign after the prose predicate 'exists', yielding no left-hand operand in its second math atom. The derivative states the intended existence-and-equality claim without the orphaned sign.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0167 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L168)

## O007-CORR-0166

**Reported** · mathematical-malformed-display-delimiter

O007-FREMLIN-V2-S252 · mt252.tex line 720-722

*Version*  
mt2.2016

**Reading or claim**

~~~~text
premature $$ before +\epsilon\sum_{i=0}^na_i
~~~~

**Correction or proposal**

~~~~text
single coherent display through +\epsilon\sum_{i=0}^na_i
~~~~

**Evidence**

~~~~text
The extra display terminator splits one inequality inside Centerline and leaves the epsilon term in mismatched math mode. The derivative restores one typed formula; raw source atom 585 (SHA-256 d755633e0e290a0c333af5abdc1b68c8b416c8093ac024f0acae09added8712e) is absorbed and explicitly ledgered as a source-math deletion in unit QA.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0166 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L167)

## O007-CORR-0175

**Reported** · mathematical-codomain-type-error

O007-FREMLIN-V2-S253 · mt253.tex line 1130-1133

*Version*  
mt2.2016

**Reading or claim**

~~~~text
the Bochner integral is \int f d\lambda_0
~~~~

**Correction or proposal**

~~~~text
integral Bochner-nya adalah g^bullet dengan g(y)=\int f(x,y)\mu(dx); khususnya \int g d\nu=\int f d\lambda_0
~~~~

**Evidence**

~~~~text
The Bochner integral of the map into L^1(nu) must itself be an L^1(nu) class, whereas the printed integral is scalar. The derivative identifies the class g^bullet and retains the intended scalar Fubini consequence. Target-only atoms 1074 and 1075 and the aligned scalar identity at 1074 are hash-bound in the unit QA.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0175 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L176)

## O007-CORR-0176

**Reported** · source-dependency-metadata-error

O007-FREMLIN-V2-S253 · mt253.tex line 1151

*Version*  
mt2.2016

**Reading or claim**

~~~~text
%253Yg, 253Yi, 253+
~~~~

**Correction or proposal**

~~~~text
%253Yg, 253Yh, 253+
~~~~

**Evidence**

~~~~text
The dependency comment on 253Yi self-references Yi. Section 253Yg supplies the forward section map and 253Yh supplies the jointly measurable representative required for the reverse direction.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0176 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L177)

## O007-CORR-0177

**Reported** · mathematical-missing-positivity-hypothesis

O007-FREMLIN-V2-S253 · mt253.tex line 1175-1178

*Version*  
mt2.2016

**Reading or claim**

~~~~text
Tu\ge0 whenever u\in L^1(\lambda)
~~~~

**Correction or proposal**

~~~~text
Tu\ge0 kapan pun u\in L^1(\lambda) dan u\ge0
~~~~

**Evidence**

~~~~text
Without positivity of u the condition would force the linear operator T to vanish and is not equivalent to positivity of the multilinear map. The added hypothesis matches 253G(c); target insertion ordinal 1136 is hash-bound in unit QA.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0177 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L178)

## O007-CORR-0170

**Reported** · mathematical-wrong-product-operator

O007-FREMLIN-V2-S253 · mt253.tex line 180

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\sequencen{f_n\times g_n}
~~~~

**Correction or proposal**

~~~~text
\sequencen{f_n\otimes g_n}
~~~~

**Evidence**

~~~~text
The functions live on different factor spaces and 253B defines their tensor product; ordinary pointwise multiplication is undefined here. The following convergence and integral identities also use the tensor product.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0170 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L171)

## O007-CORR-0171

**Reported** · mathematical-undefined-set-symbol

O007-FREMLIN-V2-S253 · mt253.tex line 353

*Version*  
mt2.2016

**Reading or claim**

~~~~text
G_j\times F_j
~~~~

**Correction or proposal**

~~~~text
G_j\times F'_j
~~~~

**Evidence**

~~~~text
The construction defines F'_j immediately above; bare F_j is not the constructed family and conflicts with both the decomposition and the right-hand side of this equality.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0171 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L172)

## O007-CORR-0172

**Reported** · mathematical-missing-index

O007-FREMLIN-V2-S253 · mt253.tex line 524-525

*Version*  
mt2.2016

**Reading or claim**

~~~~text
H\symmdiff\bigcup_{j\le m_i}G_{ij}\times F_{ij}
~~~~

**Correction or proposal**

~~~~text
H_i\symmdiff\bigcup_{j\le m_i}G_{ij}\times F_{ij}
~~~~

**Evidence**

~~~~text
The simple-function level sets in this indexed sum are H_i; no unindexed H belongs to the estimate.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0172 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L173)

## O007-CORR-0173

**Reported** · mathematical-wrong-factor-set-symbol

O007-FREMLIN-V2-S253 · mt253.tex line 755-756

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\nu F
~~~~

**Correction or proposal**

~~~~text
\nu H
~~~~

**Evidence**

~~~~text
The selected rectangle is E times H with H in the second-factor sigma-algebra; F is undefined in this argument.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0173 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L174)

## O007-CORR-0174

**Reported** · mathematical-missing-codomain-norm

O007-FREMLIN-V2-S253 · mt253.tex line 966-967

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\sup\{\phi(u_1,\ldots,u_n):\|u_i\|_1\le1\Forall i\le n\}
~~~~

**Correction or proposal**

~~~~text
\sup\{\|\phi(u_1,\ldots,u_n)\|:\|u_i\|_1\le1\Forall i\le n\}
~~~~

**Evidence**

~~~~text
The multilinear operator is W-valued and a general Banach space has no scalar supremum of its vectors. Taking the W norm is the multilinear analogue of the bounded bilinear norm defined in 253Ab.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0174 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L175)

## O007-CORR-0189

**Reported** · mathematical-missing-measure-index

O007-FREMLIN-V2-S254 · mt254.tex line 1016

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\lambda C_j
~~~~

**Correction or proposal**

~~~~text
\lambda_jC_j
~~~~

**Evidence**

~~~~text
C_j is a subset of Z_j and is measured by the declared product measure lambda_j; line 1044 confirms the expression.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0189 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L190)

## O007-CORR-0190

**Reported** · mathematical-type-error

O007-FREMLIN-V2-S254 · mt254.tex line 1058

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\{i:D_i\ne\Sigma_i\}
~~~~

**Correction or proposal**

~~~~text
\{i:D_i\ne X_i\}
~~~~

**Evidence**

~~~~text
D_i is a subset of X_i and cannot be compared with the collection Sigma_i; line 1062 uses X_i.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0190 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L191)

## O007-CORR-0191

**Reported** · mathematical-missing-measure-index

O007-FREMLIN-V2-S254 · mt254.tex line 1067

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\prod_{i\in K_j}\mu D_i
~~~~

**Correction or proposal**

~~~~text
\prod_{i\in K_j}\mu_iD_i
~~~~

**Evidence**

~~~~text
Every D_i is measured by its coordinate measure mu_i in the product identity.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0191 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L192)

## O007-CORR-0192

**Reported** · mathematical-wrong-map-symbol

O007-FREMLIN-V2-S254 · mt254.tex line 1127

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\lambda(\pi^{-1}[E])
~~~~

**Correction or proposal**

~~~~text
\lambda(\pi_J^{-1}[E])
~~~~

**Evidence**

~~~~text
Only pi_J from X to X_J is defined, and E is a subset of X_J.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0192 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L193)

## O007-CORR-0193

**Reported** · mathematical-type-error

O007-FREMLIN-V2-S254 · mt254.tex line 1155

*Version*  
mt2.2016

**Reading or claim**

~~~~text
E\in\Sigma_J
~~~~

**Correction or proposal**

~~~~text
E\in\Sigma_i
~~~~

**Evidence**

~~~~text
Here i is in J and E is a subset of X_i; Sigma_J is not defined.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0193 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L194)

## O007-CORR-0194

**Reported** · mathematical-type-error

O007-FREMLIN-V2-S254 · mt254.tex line 1159

*Version*  
mt2.2016

**Reading or claim**

~~~~text
E\in\Sigma_J
~~~~

**Correction or proposal**

~~~~text
E\in\Sigma_i
~~~~

**Evidence**

~~~~text
The second occurrence has the same coordinate typing, confirmed by line 1165.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0194 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L195)

## O007-CORR-0195

**Reported** · mathematical-wrong-index-set

O007-FREMLIN-V2-S254 · mt254.tex line 1294

*Version*  
mt2.2016

**Reading or claim**

~~~~text
J\subseteq X
~~~~

**Correction or proposal**

~~~~text
J\subseteq I
~~~~

**Evidence**

~~~~text
J is a set of coordinate indices; line 1356 explicitly gives J as a subset of I.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0195 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L196)

## O007-CORR-0196

**Reported** · mathematical-misplaced-index-star

O007-FREMLIN-V2-S254 · mt254.tex line 1399

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\Lambda_J^*
~~~~

**Correction or proposal**

~~~~text
\Lambda_{J^*}
~~~~

**Evidence**

~~~~text
J-star is the minimal coordinate set, so the star belongs inside the subscript rather than on the sigma-algebra expression.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0196 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L197)

## O007-CORR-0197

**Reported** · mathematical-wrong-coordinate-space

O007-FREMLIN-V2-S254 · mt254.tex line 1434

*Version*  
mt2.2016

**Reading or claim**

~~~~text
X_I\times X_{I\setminus J}
~~~~

**Correction or proposal**

~~~~text
X_J\times X_{I\setminus J}
~~~~

**Evidence**

~~~~text
The decomposition uses the J-coordinate factor first.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0197 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L198)

## O007-CORR-0198

**Reported** · mathematical-wrong-measure-symbol

O007-FREMLIN-V2-S254 · mt254.tex line 1553

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\mu\restr\Lambda_J
~~~~

**Correction or proposal**

~~~~text
\lambda\restr\Lambda_J
~~~~

**Evidence**

~~~~text
The theorem declares lambda as the product measure; no mu is available in this context.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0198 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L199)

## O007-CORR-0199

**Reported** · mathematical-wrong-coordinate-space

O007-FREMLIN-V2-S254 · mt254.tex line 1639

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\tilde V\subseteq X_I\times X_{I\setminus J}
~~~~

**Correction or proposal**

~~~~text
\tilde V\subseteq X_J\times X_{I\setminus J}
~~~~

**Evidence**

~~~~text
The identified first factor is the J-coordinate product X_J.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0199 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L200)

## O007-CORR-0213

**Reported** · source-hidden-section-boundary

O007-FREMLIN-V2-S254 · mt254.tex line 1667-1673

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\cmmnt{... \header{254Ta}}{\bf (a)}
~~~~

**Correction or proposal**

~~~~text
\cmmnt{...}\header{254Ta}{\bf (a)}
~~~~

**Evidence**

~~~~text
The legacy grouping leaves the 254Ta header token inside the preceding commentary argument and its title outside. The derivative closes the commentary before an explicit header, preserving words, ID, order, and balanced TeX while exposing a deterministic semantic anchor.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0213 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L214)

## O007-CORR-0200

**Reported** · mathematical-wrong-power-set

O007-FREMLIN-V2-S254 · mt254.tex line 1689

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\Cal F=\Cal PX
~~~~

**Correction or proposal**

~~~~text
\Cal F=\Cal PI
~~~~

**Evidence**

~~~~text
Cal F is a filter on the coordinate set I and therefore consists of subsets of I.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0200 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L201)

## O007-CORR-0201

**Reported** · source-malformed-math-delimiter

O007-FREMLIN-V2-S254 · mt254.tex line 1696

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$n\in\Bbb N\,\,W$ is determined
~~~~

**Correction or proposal**

~~~~text
untuk setiap $n\in\Bbb N$, $W$ ditentukan
~~~~

**Evidence**

~~~~text
The source accidentally absorbs W into the n-in-N math atom. The target closes the first atom and opens a separate W atom; target-only math insertion 1651 has SHA-256 fcb5f40df9be6bae66c1d77a6c15968866a9e6cbd7314ca432b019d17392f6f4.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0201 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L202)

## O007-CORR-0202

**Reported** · mathematical-wrong-measure-symbol

O007-FREMLIN-V2-S254 · mt254.tex line 1770

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\nu(E_{\gamma}\setminus H_{\gamma})=0
~~~~

**Correction or proposal**

~~~~text
\mu(E_{\gamma}\setminus H_{\gamma})=0
~~~~

**Evidence**

~~~~text
Both sets lie in X and are measured by mu; nu measures subsets of Y.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0202 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L203)

## O007-CORR-0203

**Reported** · mathematical-wrong-measure-symbol

O007-FREMLIN-V2-S254 · mt254.tex line 1777

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\mu(E_{\gamma}\cap H_{\gamma}\cap E)=\nu(E_{\gamma}\cap E)
~~~~

**Correction or proposal**

~~~~text
\mu(E_{\gamma}\cap H_{\gamma}\cap E)=\mu(E_{\gamma}\cap E)
~~~~

**Evidence**

~~~~text
E_gamma and E are subsets of X; the equality uses the mu-negligibility proved immediately above.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0203 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L204)

## O007-CORR-0204

**Reported** · mathematical-wrong-index-set

O007-FREMLIN-V2-S254 · mt254.tex line 1812

*Version*  
mt2.2016

**Reading or claim**

~~~~text
distinct elements of X
~~~~

**Correction or proposal**

~~~~text
unsur-unsur I yang berbeda
~~~~

**Evidence**

~~~~text
The symbols i and j are coordinate indices and exponentiate X^{i,j}; they are elements of I.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0204 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L205)

## O007-CORR-0205

**Reported** · mathematical-wrong-domain

O007-FREMLIN-V2-S254 · mt254.tex line 1815

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\{x:x\in X, x(i)=x(j)\}
~~~~

**Correction or proposal**

~~~~text
\{x:x\in X^I, x(i)=x(j)\}
~~~~

**Evidence**

~~~~text
The product probability measure lambda is defined on the function space X^I.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0205 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L206)

## O007-CORR-0206

**Reported** · mathematical-wrong-domain

O007-FREMLIN-V2-S254 · mt254.tex line 1817

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\{x:x\in X, x(i)=x(j) for some distinct i,j\in I\}
~~~~

**Correction or proposal**

~~~~text
\{x:x\in X^I, x(i)=x(j) untuk unsur-unsur berbeda i,j\in I\}
~~~~

**Evidence**

~~~~text
The union of collision events is likewise a subset of X^I, not X.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0206 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L207)

## O007-CORR-0207

**Reported** · mathematical-wrong-measure-symbol

O007-FREMLIN-V2-S254 · mt254.tex line 1826

*Version*  
mt2.2016

**Reading or claim**

~~~~text
product (X,\Lambda,\mu)
~~~~

**Correction or proposal**

~~~~text
produk (X,\Lambda,\lambda)
~~~~

**Evidence**

~~~~text
The exercise declares and subsequently uses lambda as the product measure; unindexed mu is unavailable.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0207 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L208)

## O007-CORR-0208

**Reported** · mathematical-tautological-hint

O007-FREMLIN-V2-S254 · mt254.tex line 1844

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\int_Wf\le\int_Wf
~~~~

**Correction or proposal**

~~~~text
\int_Wf\le\int_Wg
~~~~

**Evidence**

~~~~text
The intended extension of the cylinder hypothesis compares f with g; the printed self-inequality is tautological.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0208 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L209)

## O007-CORR-0209

**Reported** · mathematical-type-error

O007-FREMLIN-V2-S254 · mt254.tex line 1913

*Version*  
mt2.2016

**Reading or claim**

~~~~text
F\in\Tensorhat_{i\in J}X_j
~~~~

**Correction or proposal**

~~~~text
F\in\Tensorhat_{i\in J}\Sigma_i
~~~~

**Evidence**

~~~~text
F must belong to the measurable subproduct sigma-algebra; X_j is the wrong object type and j is unbound.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0209 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L210)

## O007-CORR-0210

**Reported** · mathematical-wrong-measure-symbol

O007-FREMLIN-V2-S254 · mt254.tex line 1969

*Version*  
mt2.2016

**Reading or claim**

~~~~text
L^p(\mu)
~~~~

**Correction or proposal**

~~~~text
L^p(\lambda)
~~~~

**Evidence**

~~~~text
The exercise declares lambda as the product measure; mu is not defined here.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0210 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L211)

## O007-CORR-0211

**Reported** · source-theorem-kind-mislabel

O007-FREMLIN-V2-S254 · mt254.tex line 2149-2154

*Version*  
mt2.2016

**Reading or claim**

~~~~text
Lemma 254G ... It is therefore a universal mapping theorem
~~~~

**Correction or proposal**

~~~~text
Teorema 254G ... teorema ini merupakan suatu teorema pemetaan universal
~~~~

**Evidence**

~~~~text
Section 254G is explicitly headed Theorem, so calling it a lemma misstates its source structure.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0211 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L212)

## O007-CORR-0212

**Reported** · source-broken-cross-reference-unresolved

O007-FREMLIN-V2-S254 · mt254.tex line 2251

*Version*  
mt2.2016

**Reading or claim**

~~~~text
see part (b) of the proof of 254R, and 254Xq(iii)
~~~~

**Correction or proposal**

~~~~text
lihat bagian (b) dari bukti 254R; sumber juga mengacu ke 254Xq(iii), tetapi bagian tersebut tidak ada dalam seksi yang dirujuk
~~~~

**Evidence**

~~~~text
254Xq contains only parts (i) and (ii). Part (ii) is an L1 intersection result while this note states an L0 intersection, so the intended replacement is uncertain; the reader preserves and explicitly flags the source citation rather than silently inventing a target.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0212 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L213)

## O007-CORR-0178

**Reported** · mathematical-missing-measure-index

O007-FREMLIN-V2-S254 · mt254.tex line 271-272

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\prod_{i\ne j}\mu C_i; \prod_{i\in I}\mu C_i
~~~~

**Correction or proposal**

~~~~text
\prod_{i\ne j}\mu_iC_i; \prod_{i\in I}\mu_iC_i
~~~~

**Evidence**

~~~~text
Each C_i is a subset of factor X_i and must be measured by the declared factor measure mu_i; 254Ab gives this product explicitly.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0178 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L179)

## O007-CORR-0179

**Reported** · mathematical-missing-measure-index

O007-FREMLIN-V2-S254 · mt254.tex line 331

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\prod_{i\in J}\mu C_i
~~~~

**Correction or proposal**

~~~~text
\prod_{i\in J}\mu_iC_i
~~~~

**Evidence**

~~~~text
Line 305 states the intended factor-measure product, and every C_i belongs to X_i.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0179 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L180)

## O007-CORR-0180

**Reported** · mathematical-wrong-measure-symbol

O007-FREMLIN-V2-S254 · mt254.tex line 485

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\nu\phi^{-1}[W]=\nu W
~~~~

**Correction or proposal**

~~~~text
\nu\phi^{-1}[W]=\lambda W
~~~~

**Evidence**

~~~~text
The inverse image lies in Y and is measured by nu, while W is a subset of X and is measured by lambda; line 484 already proves the equality.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0180 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L181)

## O007-CORR-0181

**Reported** · mathematical-wrong-map-symbol

O007-FREMLIN-V2-S254 · mt254.tex line 725

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\bigcup_{n\in\Bbb N}\phi^{-1}[I_n]
~~~~

**Correction or proposal**

~~~~text
\bigcup_{n\in\Bbb N}\tilde\phi^{-1}[I_n]
~~~~

**Evidence**

~~~~text
The surrounding interval argument and following estimate use tilde-phi; the inclusion can fail at modified points if bare phi is used.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0181 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L182)

## O007-CORR-0182

**Reported** · mathematical-unbound-set-symbol

O007-FREMLIN-V2-S254 · mt254.tex line 791

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\phi[F]\symmdiff\tilde\phi[W]\subseteq N
~~~~

**Correction or proposal**

~~~~text
\phi[W]\symmdiff\tilde\phi[W]\subseteq N
~~~~

**Evidence**

~~~~text
This clause binds W in Lambda; F is unbound, and the same expression already uses tilde-phi of W.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0182 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L183)

## O007-CORR-0183

**Reported** · mathematical-wrong-measure-symbol

O007-FREMLIN-V2-S254 · mt254.tex line 830

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\prod_{i\in I}\mu_iC_i=\mu C
~~~~

**Correction or proposal**

~~~~text
\prod_{i\in I}\mu_iC_i=\lambda C
~~~~

**Evidence**

~~~~text
Lambda is the declared product measure on X; no unindexed mu is declared in this result.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0183 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L184)

## O007-CORR-0184

**Reported** · mathematical-missing-measure-index

O007-FREMLIN-V2-S254 · mt254.tex line 847

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\mu C_i=\tilde\mu_iD_i
~~~~

**Correction or proposal**

~~~~text
\mu_iC_i=\tilde\mu_iD_i
~~~~

**Evidence**

~~~~text
C_i is a subset of X_i and is measured by the ith factor measure.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0184 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L185)

## O007-CORR-0185

**Reported** · mathematical-missing-measure-index

O007-FREMLIN-V2-S254 · mt254.tex line 891

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\mu^*A_i
~~~~

**Correction or proposal**

~~~~text
\mu_i^*A_i
~~~~

**Evidence**

~~~~text
A_i is a subset of X_i; 254L(b) uses its ith factor outer measure.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0185 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L186)

## O007-CORR-0186

**Reported** · mathematical-missing-measure-index

O007-FREMLIN-V2-S254 · mt254.tex line 893

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\mu^*A_i
~~~~

**Correction or proposal**

~~~~text
\mu_i^*A_i
~~~~

**Evidence**

~~~~text
The defining set J again tests the ith factor outer measure of A_i.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0186 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L187)

## O007-CORR-0187

**Reported** · mathematical-wrong-coordinate-space

O007-FREMLIN-V2-S254 · mt254.tex line 917

*Version*  
mt2.2016

**Reading or claim**

~~~~text
X\to X_I\times X_{I\setminus J}
~~~~

**Correction or proposal**

~~~~text
X\to X_J\times X_{I\setminus J}
~~~~

**Evidence**

~~~~text
The first restriction x|J lies in X_J; line 922 confirms the product decomposition.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0187 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L188)

## O007-CORR-0188

**Reported** · mathematical-unbound-sequence-member

O007-FREMLIN-V2-S254 · mt254.tex line 968

*Version*  
mt2.2016

**Reading or claim**

~~~~text
W\in\Cal W_{J_n}
~~~~

**Correction or proposal**

~~~~text
W_n\in\Cal W_{J_n}
~~~~

**Evidence**

~~~~text
The proof starts with the sequence W_n; bare W is unbound in this sentence.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0188 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L189)

## O007-CORR-0227

**Reported** · mathematical-wrong-normalization

O007-FREMLIN-V2-S255 · mt255.tex line 1003

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\Bover1a\int_x^{\infty}f(y)e^{-a(y-x)}dy
~~~~

**Correction or proposal**

~~~~text
a\int_x^{\infty}f(y)e^{-a(y-x)}dy
~~~~

**Evidence**

~~~~text
The kernel a exp(-a t) on t>=0 has unit mass; the printed factor 1/a gives mass 1/a^2 and cannot converge to f(x).
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0227 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L228)

## O007-CORR-0228

**Reported** · source-wrong-cross-reference-range

O007-FREMLIN-V2-S255 · mt255.tex line 1170

*Version*  
mt2.2016

**Reading or claim**

~~~~text
255Ac-255Ad
~~~~

**Correction or proposal**

~~~~text
255Ad-255Ae
~~~~

**Evidence**

~~~~text
Parts 255A(a)-(c) are one-dimensional, while the two-dimensional assertions are exactly 255A(d)-(e). Protected-reference ordinals 146-147 are ledgered by the unit validator.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0228 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L229)

## O007-CORR-0215

**Reported** · mathematical-wrong-measure-symbol

O007-FREMLIN-V2-S255 · mt255.tex line 147-148

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\mu(\phi[H_2]\setminus\phi[H_1])=\mu\phi[H_2\setminus H_1]=\mu(H_2\setminus H_1)=0
~~~~

**Correction or proposal**

~~~~text
\mu_2(\phi[H_2]\setminus\phi[H_1])=\mu_2\phi[H_2\setminus H_1]=\mu_2(H_2\setminus H_1)=0
~~~~

**Evidence**

~~~~text
H1 and H2 are subsets of R^2 and the surrounding paragraph explicitly declares two-dimensional Lebesgue measure mu_2.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0215 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L216)

## O007-CORR-0216

**Reported** · source-wrong-cross-reference

O007-FREMLIN-V2-S255 · mt255.tex line 246

*Version*  
mt2.2016

**Reading or claim**

~~~~text
255B(d-e)
~~~~

**Correction or proposal**

~~~~text
255A(d-e)
~~~~

**Evidence**

~~~~text
The shear map and its inverse are established in 255A(d)-(e); 255B has only parts (a)-(b). Protected-reference ordinal 17 is ledgered by the unit validator.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0216 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L217)

## O007-CORR-0217

**Reported** · mathematical-wrong-representative

O007-FREMLIN-V2-S255 · mt255.tex line 319

*Version*  
mt2.2016

**Reading or claim**

~~~~text
g^{\ssbullet}=u
~~~~

**Correction or proposal**

~~~~text
g^{\ssbullet}=v
~~~~

**Evidence**

~~~~text
The function theta(u,v) is defined from representatives f of u and g of v; assigning both representatives to u drops the second argument.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0217 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L218)

## O007-CORR-0218

**Reported** · source-malformed-norm-delimiter

O007-FREMLIN-V2-S255 · mt255.tex line 574

*Version*  
mt2.2016

**Reading or claim**

~~~~text
+|h_x-h_{x'}\|_p
~~~~

**Correction or proposal**

~~~~text
+\|h_x-h_{x'}\|_p
~~~~

**Evidence**

~~~~text
The middle summand is an Lp norm and lacks its opening double bar in the authority.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0218 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L219)

## O007-CORR-0219

**Reported** · source-malformed-norm-delimiter

O007-FREMLIN-V2-S255 · mt255.tex line 582

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\|f_x-f_{x'}|_p\|g\|_q
~~~~

**Correction or proposal**

~~~~text
\|f_x-f_{x'}\|_p\|g\|_q
~~~~

**Evidence**

~~~~text
Holder's inequality requires the Lp norm of f_x-f_x'; the authority has a single closing bar.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0219 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L220)

## O007-CORR-0220

**Reported** · mathematical-missing-coordinate-declaration

O007-FREMLIN-V2-S255 · mt255.tex line 603-608

*Version*  
mt2.2016

**Reading or claim**

~~~~text
if I_n=coint{a_n,b_n} ... writing a_n=(alpha_n1,...,alpha_nr)
~~~~

**Correction or proposal**

~~~~text
if I_n=coint{a_n,b_n} ... writing a_n=(alpha_n1,...,alpha_nr), b_n=(beta_n1,...,beta_nr)
~~~~

**Evidence**

~~~~text
The displayed product uses beta_ni, so the r-dimensional interval endpoint b_n must receive the coordinate declaration parallel to a_n.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0220 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L221)

## O007-CORR-0221

**Reported** · source-malformed-parenthesis

O007-FREMLIN-V2-S255 · mt255.tex line 751

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\mu(-(E\cap\ooint{-\pi,\pi})
~~~~

**Correction or proposal**

~~~~text
\mu(-(E\cap\ooint{-\pi,\pi}))
~~~~

**Evidence**

~~~~text
The reflected set begins with -(...), but the authority closes only the interval and measure parentheses; the set parenthesis is missing.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0221 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L222)

## O007-CORR-0222

**Reported** · mathematical-wrong-representative

O007-FREMLIN-V2-S255 · mt255.tex line 931

*Version*  
mt2.2016

**Reading or claim**

~~~~text
g^{\ssbullet}=w
~~~~

**Correction or proposal**

~~~~text
g^{\ssbullet}=v
~~~~

**Evidence**

~~~~text
The definition of u*v=w requires g to represent the second input v; w is the output equivalence class.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0222 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L223)

## O007-CORR-0223

**Reported** · mathematical-wrong-space-notation

O007-FREMLIN-V2-S255 · mt255.tex line 933

*Version*  
mt2.2016

**Reading or claim**

~~~~text
L^0(\Bbb C)
~~~~

**Correction or proposal**

~~~~text
L^0_{\Bbb C}
~~~~

**Evidence**

~~~~text
The declared complex-valued quotient space is L^0_C throughout the definition; L^0(C) would denote an L0 space over a measure object C.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0223 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L224)

## O007-CORR-0224

**Reported** · source-duplicate-word

O007-FREMLIN-V2-S255 · mt255.tex line 937

*Version*  
mt2.2016

**Reading or claim**

~~~~text
defined, then then u*(v*w)
~~~~

**Correction or proposal**

~~~~text
terdefinisi, maka u*(v*w)
~~~~

**Evidence**

~~~~text
The active authority prose repeats 'then' consecutively; the derivative removes the duplicate while translating the sentence.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0224 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L225)

## O007-CORR-0225

**Reported** · mathematical-wrong-monotonicity-direction

O007-FREMLIN-V2-S255 · mt255.tex line 987-988

*Version*  
mt2.2016

**Reading or claim**

~~~~text
non-decreasing on \coint{0,\infty}
~~~~

**Correction or proposal**

~~~~text
tak menaik pada \coint{0,\infty}
~~~~

**Evidence**

~~~~text
A nonnegative integrable approximate-identity kernel that rises toward zero on the negative half-line must fall away from zero on the positive half-line; the repeated non-decreasing condition is inconsistent with the intended unimodal hypothesis.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0225 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L226)

## O007-CORR-0214

**Reported** · mathematical-reversed-inequality

O007-FREMLIN-V2-S255 · mt255.tex line 99

*Version*  
mt2.2016

**Reading or claim**

~~~~text
\mu^*A\le\mu^*(-(-A))=\mu^*A
~~~~

**Correction or proposal**

~~~~text
\mu^*A=\mu^*(-(-A))\le\mu^*(-A)
~~~~

**Evidence**

~~~~text
The preceding argument proves mu-star(-A) <= mu-star(A); applying it to -A supplies the reverse inequality. The printed self-inequality is tautological.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0214 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L215)

## O007-CORR-0226

**Reported** · mathematical-wrong-monotonicity-direction

O007-FREMLIN-V2-S255 · mt255.tex line 992-993

*Version*  
mt2.2016

**Reading or claim**

~~~~text
non-decreasing on \coint{0,\infty}
~~~~

**Correction or proposal**

~~~~text
tak menaik pada \coint{0,\infty}
~~~~

**Evidence**

~~~~text
This is the second occurrence of the same approximate-identity hypothesis in part (ii); it requires the same decreasing right-hand tail.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0226 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L227)

## O007-CORR-0230

**Reported** · mathematical-stale-symbol

O007-FREMLIN-V2-S256 · mt256.tex line 163

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$\nu_0E_1=\nu E$
~~~~

**Correction or proposal**

~~~~text
$\nu_0H=\nu E$
~~~~

**Evidence**

~~~~text
Part 256C(a)(iii) defines the Borel set H and proves H subset E with negligible difference; E_1 belongs to the preceding subpart and is unavailable here.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0230 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L231)

## O007-CORR-0231

**Reported** · mathematical-symbol-collision

O007-FREMLIN-V2-S256 · mt256.tex line 181;254-274

*Version*  
mt2.2016

**Reading or claim**

~~~~text
reuse of $\Sigma$ for the auxiliary family in 256C(c)-(e)
~~~~

**Correction or proposal**

~~~~text
fresh auxiliary family $\Cal C$ used through 256C(d) and early 256C(e); original domain $\Sigma$ retained at line 274
~~~~

**Evidence**

~~~~text
Sigma is already bound to the domain of nu. A distinct auxiliary family is necessary to avoid circularity while proving closure and then returning to the original measure domain. Grouped math ordinals 135, 203, 207, 208, 212, 214, 218, 219 and 220 are sealed in the unit QA.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0231 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L232)

## O007-CORR-0232

**Reported** · mathematical-wrong-ambient-space

O007-FREMLIN-V2-S256 · mt256.tex line 199;201;254

*Version*  
mt2.2016

**Reading or claim**

~~~~text
three occurrences of $\Bbb R$ inside the proof for arbitrary $\BbbR^r$
~~~~

**Correction or proposal**

~~~~text
$\Bbb R^r$ restored at all three occurrences
~~~~

**Evidence**

~~~~text
The theorem fixes arbitrary dimension r; the closed-set exhaustion and auxiliary sigma-algebra argument must remain in the ambient Euclidean space R^r. Grouped math ordinals 156, 159 and 204 are sealed in the unit QA.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0232 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L233)

## O007-CORR-0233

**Reported** · mathematical-undefined-approximant

O007-FREMLIN-V2-S256 · mt256.tex line 247

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$\nu(F\cap B(\tbf{0},k)\setminus H_k)$
~~~~

**Correction or proposal**

~~~~text
$\nu(F\cap B(\tbf{0},k)\setminus K_k)$
~~~~

**Evidence**

~~~~text
The proof defines compact approximants K_m and their union H but no indexed family H_k; the preceding estimate applies to K_k.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0233 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L234)

## O007-CORR-0234

**Reported** · source-wrong-internal-subpart-reference

O007-FREMLIN-V2-S256 · mt256.tex line 260

*Version*  
mt2.2016

**Reading or claim**

~~~~text
By (a-iii) and (a-iv)
~~~~

**Correction or proposal**

~~~~text
Berdasarkan (c-iii) dan (c-iv)
~~~~

**Evidence**

~~~~text
The union and intersection closure results invoked here are established in 256C(c)(iii)-(iv), not in part (a).
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0234 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L235)

## O007-CORR-0235

**Reported** · mathematical-wrong-inequality

O007-FREMLIN-V2-S256 · mt256.tex line 732

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$\hat f(y)\ge a$ whenever $y\in D\cap[q,q']$
~~~~

**Correction or proposal**

~~~~text
$\hat f(y)>a$ kapan pun $y\in D\cap[q,q']$
~~~~

**Evidence**

~~~~text
Membership in Phi_{aqq'} is defined by a strict inequality throughout the rational box; continuity and hat-f(x)>a justify the strict bound.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0235 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L236)

## O007-CORR-0236

**Reported** · source-duplicate-word

O007-FREMLIN-V2-S256 · mt256.tex line 789-790

*Version*  
mt2.2016

**Reading or claim**

~~~~text
a linear combination of / of Radon-Nikod\'ym derivatives
~~~~

**Correction or proposal**

~~~~text
suatu kombinasi linear dari turunan-turunan Radon-Nikod\'ym
~~~~

**Evidence**

~~~~text
The second line-opening 'of' duplicates the preposition at the end of the preceding line; the derivative removes the duplicate while translating the sentence.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0236 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L237)

## O007-CORR-0229

**Reported** · source-typographical-intrusion

O007-FREMLIN-V2-S256 · mt256.tex line 82

*Version*  
mt2.2016

**Reading or claim**

~~~~text
sets of finite measurea covering $\BbbR^r$
~~~~

**Correction or proposal**

~~~~text
himpunan dengan ukuran berhingga yang menutupi $\BbbR^r$
~~~~

**Evidence**

~~~~text
The final 'a' in 'measurea' is a stray character; removing it restores ordinary grammatical prose without changing the mathematical claim.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0229 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L230)

## O007-CORR-0237

**Reported** · mathematical-missing-outer-measure-star

O007-FREMLIN-V2-S256 · mt256.tex line 824

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$\nu A=\inf\{\nu G:G\supseteq A$ is open$\}$
~~~~

**Correction or proposal**

~~~~text
$\nu^*A=\inf\{\nu G:G\supseteq A$ terbuka$\}$
~~~~

**Evidence**

~~~~text
The exercise introduces the corresponding outer measure and quantifies over every subset A; nu(A) need not be defined for a nonmeasurable A, whereas nu-star(A) is.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0237 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L238)

## O007-CORR-0238

**Reported** · mathematical-wrong-bound-variable

O007-FREMLIN-V2-S256 · mt256.tex line 894

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$\psi(x)(i)=x(i+1)$ for $x\in\{0,1\}^{\Bbb N}$ and $j\in\Bbb N$
~~~~

**Correction or proposal**

~~~~text
$\psi(x)(i)=x(i+1)$ untuk $x\in\{0,1\}^{\Bbb N}$ dan $i\in\Bbb N$
~~~~

**Evidence**

~~~~text
The defining formula binds coordinate i; j occurs nowhere in the formula and leaves i unquantified.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0238 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L239)

## O007-CORR-0240

**Reported** · mathematical-false-probability-normalization

O007-FREMLIN-V2-S257 · mt257.tex line 117

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$\int f_1*f_2d\mu=1$
~~~~

**Correction or proposal**

~~~~text
$\int f_1*f_2d\mu=\nu_1(\BbbR^r)\nu_2(\BbbR^r)<\infty$
~~~~

**Evidence**

~~~~text
The measures are only totally finite, not probability measures; the convolution density integrates to the product of their total masses, which is finite but need not equal one.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0240 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L241)

## O007-CORR-0241

**Reported** · mathematical-undefined-measure

O007-FREMLIN-V2-S257 · mt257.tex line 131

*Version*  
mt2.2016

**Reading or claim**

~~~~text
Radon-Nikod\'ym derivative of $\nu$
~~~~

**Correction or proposal**

~~~~text
turunan Radon--Nikod\'ym dari $\nu_1*\nu_2$
~~~~

**Evidence**

~~~~text
No unindexed nu is bound in 257F; the theorem and preceding calculation concern the convolution nu_1*nu_2.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0241 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L242)

## O007-CORR-0242

**Reported** · mathematical-unbound-quantified-symbol

O007-FREMLIN-V2-S257 · mt257.tex line 141

*Version*  
mt2.2016

**Reading or claim**

~~~~text
for every totally finite Radon measure on $\BbbR^r$
~~~~

**Correction or proposal**

~~~~text
untuk setiap $\nu$ yang merupakan ukuran Radon berhingga total pada $\BbbR^r$
~~~~

**Evidence**

~~~~text
The identity uses nu but the source noun phrase omits the measure name; inserting nu binds the quantified symbol without changing the claim.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0242 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L243)

## O007-CORR-0243

**Reported** · mathematical-wrong-ambient-space

O007-FREMLIN-V2-S257 · mt257.tex line 192

*Version*  
mt2.2016

**Reading or claim**

~~~~text
Lebesgue measure on $\BbbR^r$
~~~~

**Correction or proposal**

~~~~text
ukuran Lebesgue pada $\Bbb R$
~~~~

**Evidence**

~~~~text
Exercise 257Ya defines M over Borel subsets of the real line and binds no r; its L1 subalgebra must use Lebesgue measure on the same real line.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0243 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L244)

## O007-CORR-0244

**Reported** · mathematical-undefined-measure

O007-FREMLIN-V2-S257 · mt257.tex line 199-200

*Version*  
mt2.2016

**Reading or claim**

~~~~text
domain $\Sigma$ of $\mu$
~~~~

**Correction or proposal**

~~~~text
domain $\Sigma$ dari $\nu$
~~~~

**Evidence**

~~~~text
The circle-model definition introduces nu and never defines mu; Sigma is the domain of the measure nu whose completeness and approximation properties are being specified.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0244 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L245)

## O007-CORR-0239

**Reported** · mathematical-measure-domain-mismatch

O007-FREMLIN-V2-S257 · mt257.tex line 51-53

*Version*  
mt2.2016

**Reading or claim**

~~~~text
domain $\Lambda$ of product measure $\lambda$ used to qualify $h$ on $\BbbR^r$
~~~~

**Correction or proposal**

~~~~text
domain $\Sigma$ of convolution measure $\nu$ used for measurability and almost-everywhere qualification
~~~~

**Evidence**

~~~~text
The product measure lives on R^r x R^r while h lives on R^r; the conclusion integrates h against the convolution measure nu, so its domain and null sets are the required structures.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0239 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L240)

## O007-CORR-0253

**Reported** · source-missing-proof-part-label

O007-FREMLIN-V2-S261 · mt261.tex line 111-170

*Version*  
mt2.2016

**Reading or claim**

~~~~text
proof-part labels proceed (c), (e), (f)
~~~~

**Correction or proposal**

~~~~text
proof-part labels proceed (c), (d), (e), (f)
~~~~

**Evidence**

~~~~text
The construction has two distinct steps between (c) and (f): first proving gamma_n tends to zero, then defining enlarged balls and proving the covering claim. The printed sequence omits (d); the derivative restores the consecutive labels without adding mathematical content.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0253 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L254)

## O007-CORR-0254

**Reported** · mathematical-misplaced-delimiter

O007-FREMLIN-V2-S261 · mt261.tex line 587

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$E_k=\bigcup_{z\in Q_k}\coint{2^{-k}z,2^{-k}(z+\tbf{1}})$
~~~~

**Correction or proposal**

~~~~text
$E_k=\bigcup_{z\in Q_k}\coint{2^{-k}z,2^{-k}(z+\tbf{1})}$
~~~~

**Evidence**

~~~~text
The closing parenthesis belongs inside the second endpoint, exactly as in the parallel Q_k cube on line 584; the printed form leaves z+1 syntactically incomplete inside the interval argument.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0254 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L255)

## O007-CORR-0255

**Reported** · mathematical-missing-outer-measure-star

O007-FREMLIN-V2-S261 · mt261.tex line 626

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$\le\mu A+\epsilon$
~~~~

**Correction or proposal**

~~~~text
$\le\mu^*A+\epsilon$
~~~~

**Evidence**

~~~~text
Part (c) begins with an arbitrary set A and chooses G with mu(G)<=mu-star(A)+epsilon/2; the displayed conclusion follows with outer measure, while mu(A) need not be defined.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0255 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L256)

## O007-CORR-0280

**Reported** · mathematical-transposed-matrix-dimensions

O007-FREMLIN-V2-S262 · mt262.tex line 1181

*Version*  
mt2.2016

**Reading or claim**

~~~~text
an $r\times s$ matrix $T$
~~~~

**Correction or proposal**

~~~~text
matriks $s\times r$, yaitu $T$
~~~~

**Evidence**

~~~~text
A derivative of a map from R^r to R^s multiplies r-component displacements and returns s components, so its matrix has s rows and r columns.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0280 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L281)

## O007-CORR-0284

**Reported** · mathematical-missing-summand-grouping

O007-FREMLIN-V2-S262 · mt262.tex line 119

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$\sum_{i=1}^nb_i-a_i$
~~~~

**Correction or proposal**

~~~~text
$\sum_{i=1}^n(b_i-a_i)$
~~~~

**Evidence**

~~~~text
Absolute continuity bounds the sum of the interval lengths; without parentheses only b_i is summed and a_i remains free.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0284 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L285)

## O007-CORR-0285

**Reported** · mathematical-wrong-bump-function-sign

O007-FREMLIN-V2-S262 · mt262.tex line 1265

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$e^{1/(\delta^2-\|x\|^2)}$
~~~~

**Correction or proposal**

~~~~text
$e^{-1/(\delta^2-\|x\|^2)}$
~~~~

**Evidence**

~~~~text
The positive exponent diverges at the boundary and cannot define the stated smooth compactly supported mollifier; the standard negative exponent tends to zero there.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0285 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L286)

## O007-CORR-0276

**Reported** · mathematical-missing-displacement

O007-FREMLIN-V2-S262 · mt262.tex line 425

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$|\phi_i(y)-\phi_i(x)-T_iy|$
~~~~

**Correction or proposal**

~~~~text
$|\phi_i(y)-\phi_i(x)-T_i(y-x)|$
~~~~

**Evidence**

~~~~text
The derivative definition and the immediately following squared estimate both apply the row T_i to y-x; T_i y would not approximate the increment at a general base point x.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0276 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L277)

## O007-CORR-0277

**Reported** · mathematical-reversed-displacement

O007-FREMLIN-V2-S262 · mt262.tex line 702

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$T(x)(x-y)$
~~~~

**Correction or proposal**

~~~~text
$T(x)(y-x)$
~~~~

**Evidence**

~~~~text
The derivative condition used to choose delta and the definition of H_n both use y-x; reversing it changes the linear term's sign.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0277 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L278)

## O007-CORR-0278

**Reported** · mathematical-reversed-displacement

O007-FREMLIN-V2-S262 · mt262.tex line 707

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$S_k(x-y)$
~~~~

**Correction or proposal**

~~~~text
$S_k(y-x)$
~~~~

**Evidence**

~~~~text
The approximation set H_n and the triangle estimate use the same y-x displacement; the printed reversed sign is inconsistent with both.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0278 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L279)

## O007-CORR-0279

**Reported** · mathematical-dropped-index

O007-FREMLIN-V2-S262 · mt262.tex line 850

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$\|T(x)-T_n\|\le 2^{-k}$
~~~~

**Correction or proposal**

~~~~text
$\|T(x)-T_{kn}\|\le 2^{-k}$
~~~~

**Evidence**

~~~~text
The matrices and measurable partition are indexed by both k and n; the application of 262M supplies T_kn and no one-indexed T_n is defined in this proof.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0279 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L280)

## O007-CORR-0261

**Reported** · mathematical-wrong-function-factor

O007-FREMLIN-V2-S263 · mt263.tex line 1101

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$h(xy)f(x)f(y)$
~~~~

**Correction or proposal**

~~~~text
$h(xy)f(x)g(y)$
~~~~

**Evidence**

~~~~text
The convolution was defined from f and g, and expanding its integral gives one factor of each; repeating f would erase g from the asserted identity.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0261 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L262)

## O007-CORR-0262

**Reported** · mathematical-unmatched-delimiter

O007-FREMLIN-V2-S263 · mt263.tex line 1114

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$\mu_1E_{\theta})d\theta$
~~~~

**Correction or proposal**

~~~~text
$\mu_1E_{\theta}d\theta$
~~~~

**Evidence**

~~~~text
The closing parenthesis has no opening partner inside the integral and is a typographical delimiter error.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0262 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L263)

## O007-CORR-0256

**Reported** · mathematical-missing-denominator-grouping

O007-FREMLIN-V2-S263 · mt263.tex line 368

*Version*  
mt2.2016

**Reading or claim**

~~~~text
$\epsilon'=\epsilon/J(J+\epsilon)$
~~~~

**Correction or proposal**

~~~~text
$\epsilon'=\epsilon/(J(J+\epsilon))$
~~~~

**Evidence**

~~~~text
The later equality J epsilon'(J+epsilon)=epsilon proves that both factors belong in the denominator; the printed linear notation otherwise denotes multiplication after division by J.
~~~~

[Source](../../SOURCES.md#src-75270bded9626b) · O007-CORR-0256 · [Original passage or record](https://github.com/KokunoYumeto/fremlin-measure-theory-id/blob/c005fb14e4fab3b0d3cca6be0210e9da99d49d3d/00_control/SOURCE_CORRECTIONS.csv#L257)
