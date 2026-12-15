# Dereziński, J., &amp; Sikorski, B. (2024). Bessel potentials and Green functions on pseudo-Euclidean spaces (arXiv:2406.08327v2). https://arxiv.org/abs/2406.08327

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

13 documented

## PDE9-S9_FK217_DS_13

**Documented** · Malformed general-order connection coefficient

Physical/printed p. 11, (2.41); neighboring (2.33), (2.35), and p. 8, (2.8).

*Version*  
06

**Reading or claim**

~~~~text
The coefficient of the second \(K_\alpha(z)\) term is written \(e^{i\pi m}\) in an identity for \(I_\alpha(z)\).
~~~~

**Correction or proposal**

~~~~text
Use the paired general-order coefficient \(e^{\pm i\pi\alpha}\). Alternatively, an explicitly restricted integer-order identity would need the hypothesis \(\alpha=m\in\mathbb Z\), and would no longer state the current general-order claim.
~~~~

**Evidence**

~~~~text
Even replacing \(m\) informally by \(\alpha\) but keeping an unpaired plus sign fails in the lower-sign branch. At \(\alpha=\frac12\), \(z=1\), the correct value is \(I_{1/2}(1)=\sqrt{2/\pi}\sinh(1)\). The lower-sign expression with \(e^{i\pi\alpha}\) instead gives \(\sqrt{2/\pi}\cosh(1)\). The difference is \(\sqrt{2/\pi}e^{-1}\), which is nonzero.
~~~~

**Scope**  
What still holds: Bounded general-order connection and boundary-formula repair; the positive-mass theorem and all eight current FK publication statements and proofs remain unchanged.

**Attribution**  
No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FK217\_DS\_13

## PDE9-S9_FK217_DS_12

**Documented** · Bessel and Hankel conversion phases in three related occurrences

Physical/printed p. 13, (2.50a) and (2.50b); comparison with p. 11, (2.38).; Physical/printed p. 13, second representation in (2.51).

*Version*  
06

**Reading or claim**

~~~~text
The first formula uses \(e^{\pm i\pi\alpha}\); the second uses \(e^{\mp i\pi\alpha}\). The second representation has coefficient \(\pm i2^\alpha\sqrt\pi\), multiplying \((w\mp i0)^{-\alpha/2}H_\alpha^\pm(\sqrt{-w\pm i0})\).
~~~~

**Correction or proposal**

~~~~text
Replace these respectively by \(e^{\pm i\pi\alpha/2}\) and \(e^{\mp i\pi\alpha/2}\), preserving all other displayed factors and branch directions. Multiply that coefficient by \(e^{\pm i\pi\alpha/2}\), with the same paired sign.
~~~~

**Evidence**

~~~~text
At \(\alpha=\frac12\), \(K_{1/2}(z)=\sqrt{\pi/(2z)}e^{-z}\) and \(H_{1/2}^+(z)=-i\sqrt{2/(\pi z)}e^{iz}\). For \(w=-1\), the upper-sign printed right side of (2.50a) is \(e^{i\pi/4}\) times the true left side. For \(w=1\), the upper-sign printed right side of (2.50b) is \(e^{-i\pi/4}\) times the true left side. These are nonzero ordinary-function counterexamples away from the branch point. For \(\alpha=\frac12\) and \(w=1\), the left side and the first representation both equal \(2e^{-1}\). The upper-sign printed second representation equals \(2e^{-1}e^{-i\pi/4}\), so the missing phase is visible on the positive half-line.
~~~~

**Scope**  
What still holds: Bounded general-order connection and boundary-formula repair; the positive-mass theorem and all eight current FK publication statements and proofs remain unchanged.

**Attribution**  
No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FK217\_DS\_12

## PDE9-S9_FK217_DS_10

**Documented** · Bounded source formula or hypothesis correction

arXiv v2 p. 15, (3.17); author-hosted template p. 15, (3.17)

*Version*  
06

**Reading or claim**

~~~~text
The comparison with \(G_{\mu,\pm im}\) prints the phase \(e^{\mp i\pi\mu/2}\).
~~~~

**Correction or proposal**

~~~~text
Use \(e^{\pm i\pi\mu/2}\), with signs paired to \(G_{\mu,\pm im}\).
~~~~

**Evidence**

~~~~text
Put \(a=\mu/2\) and \(B=p^2-m^2+i0\). On this upper boundary, \(\arg(-B)=\arg B-\pi\), hence \((-B)^{-a}=e^{i\pi a}B^{-a}\). At \(\mu=m=1\) and \(p=0\), the source left multiplier equals \(1\), but its upper-sign right multiplier is \((-i)(-1+i0)^{-1/2}=(-i)(-i)=-1\). The opposite phase yields \(1\).
~~~~

**Scope**  
What still holds: This is the phase comparison only; at the even positive integer orders used in FK, the two factors coincide. The valid slit-domain kernel and the selected resolvent derivatives are unchanged.

**Attribution**  
No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FK217\_DS\_10

## PDE9-S9_FK217_DS_09

**Documented** · Bounded source formula or hypothesis correction

arXiv v2 p. 6; author-hosted template p. 6; negative-index Pochhammer definition

*Version*  
06

**Reading or claim**

~~~~text
The denominator for negative integer \(n\) begins with \(a-n\).
~~~~

**Correction or proposal**

~~~~text
Replace the initial denominator factor \(a-n\) by \(a+n\), retaining the consecutive factors through \(a-1\).
~~~~

**Evidence**

~~~~text
The defining recurrence and gamma ratio give \((a)_{-1}=1/(a-1)\), and generally \((a)_n=1/((a+n)(a+n+1)\cdots(a-1))\) for negative integers \(n\). The printed starting index has the wrong sign; both exact editions show it.
~~~~

**Scope**  
What still holds: Only the negative-index definition is affected. The nonnegative-index coefficient series used by FK remains valid.

**Attribution**  
No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FK217\_DS\_09

## PDE9-S9_FK217_DS_08

**Documented** · Bounded source formula or hypothesis correction

arXiv:2406.08327v2, p. 16, equation (3.24)

*Version*  
06

**Reading or claim**

~~~~text
The prefactor \(-(-i)^d\) is printed for both boundary values \(G_{\mp im}\).
~~~~

**Correction or proposal**

~~~~text
Use the correlated prefactor \(-(\mp i)^d\), with the existing \(G_{\mp im}\) and \(x^2\pm i0\) conventions.
~~~~

**Evidence**

~~~~text
In dimension one, direct continuation of \(G_m(x)=e^{-m|x|}/(2m)\) gives \(G_{-im}(x)=i e^{im|x|}/(2m)\) and \(G_{im}(x)=-i e^{-im|x|}/(2m)\). The two boundary arguments of the printed special function correctly supply the opposite exponentials, but the common printed prefactor gives \(+i\) in both cases. This contradicts the lower-sign branch already specified in (3.22)--(3.23).
~~~~

**Scope**  
What still holds: This correction concerns the displayed Helmholtz boundary-value formula; the FK spectral parameter remains outside the nonnegative real axis.

**Attribution**  
No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FK217\_DS\_08

## PDE9-S9_FK217_DS_01

**Documented** · Bounded source formula or hypothesis correction

arXiv:2406.08327v2, p. 7, equation (2.5), with the continuation sentence at the top of p. 8

*Version*  
06

**Reading or claim**

~~~~text
The straight positive-real integral in (2.5) is asserted for \(\operatorname{Re}m>0\); the next page calls the larger closed half-plane an oscillatory-integral domain.
~~~~

**Correction or proposal**

~~~~text
For the literal integral require \(\operatorname{Re}(m^2)>0\), together with the displayed condition at the other endpoint; then continue the resulting special-function expression analytically or specify an appropriate deformed contour. Do not assert that the same straight integral converges throughout \(\operatorname{Re}m>0\).
~~~~

**Evidence**

~~~~text
Choose \(m=1+2i\), \(x=1\), and \(\alpha=0\). The integrand at infinity is \(t^{-1}\exp(3t-4it-1/(4t))\). Its exponentially increasing amplitude prevents the stated straight-path improper integral from converging; it is not an ordinary oscillatory integral with a polynomially bounded amplitude. The condition \(\operatorname{Re}m>0\) does not imply \(\operatorname{Re}(m^2)>0\).
~~~~

**Scope**  
What still holds: Theorem 1 and its proof at positive real mass are unaffected. The FK kernels use that valid proof and a separate holomorphic continuation.

**Attribution**  
No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FK217\_DS\_01

## PDE9-S9_FK217_DS_02

**Documented** · Bounded source formula or hypothesis correction

arXiv:2406.08327v2, p. 8, equation (2.6), exponential factor

*Version*  
06

**Reading or claim**

~~~~text
The second exponent contribution is printed as \(\mp x^2/(4t)\), without the imaginary unit that appears in the first contribution.
~~~~

**Correction or proposal**

~~~~text
Insert the missing \(i\), so the exponent is \(\mp itm^2\mp ix^2/(4t)\).
~~~~

**Evidence**

~~~~text
The stated substitutions \(x^2\mapsto e^{\pm i\pi/2}x^2\) and \(m^2\mapsto e^{\pm i\pi/2}m^2\) send the exponent to \(\mp i(tm^2+x^2/(4t))\). The printed lower-sign expression instead grows like \(\exp(x^2/(4t))\) at zero for real nonzero \(x\).
~~~~

**Scope**  
What still holds: This is a local rotated-integral display correction. It is not used in the Euclidean positive-mass proof.

**Attribution**  
No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FK217\_DS\_02

## PDE9-S9_FK217_DS_03

**Documented** · Bounded source formula or hypothesis correction

arXiv:2406.08327v2, p. 8, equation (2.6), phase prefactor

*Version*  
06

**Reading or claim**

~~~~text
The prefactor is printed as \(e^{i\pi\alpha/2}\) for both correlated signs.
~~~~

**Correction or proposal**

~~~~text
Use the correlated factor \(e^{\pm i\pi\alpha/2}\), while retaining the corresponding \(e^{\pm i\pi}\) argument of the special function.
~~~~

**Evidence**

~~~~text
Under the two rotations in the preceding sentence, the factor \((m^2)^\alpha\) becomes \(e^{\pm i\pi\alpha/2}m^{2\alpha}\). For the lower rotation the phase must therefore be \(e^{-i\pi\alpha/2}\), rather than the displayed upper phase. For example, at \(\alpha=1\) the two phases have opposite signs.
~~~~

**Scope**  
What still holds: The phase defect is separate from the missing imaginary unit in the exponent. Neither display is needed for the selected Euclidean kernel proofs.

**Attribution**  
No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FK217\_DS\_03

## PDE9-S9_FK217_DS_07

**Documented** · Bounded source formula or hypothesis correction

arXiv:2406.08327v2, p. 9, Tricomi definition immediately after (2.24)

*Version*  
06

**Reading or claim**

~~~~text
The displayed definition of \(U(a;c;w)\) begins with the factor \(z^{-a}\), although the argument and hypergeometric expansion use \(w\).
~~~~

**Correction or proposal**

~~~~text
Replace the prefactor by \(w^{-a}\).
~~~~

**Evidence**

~~~~text
The symbol \(z\) is not an argument of this definition. The stated inverse-argument series is in \(w^{-1}\); its leading factor must consequently be \(w^{-a}\), which is also the large-argument power of the defined solution.
~~~~

**Scope**  
What still holds: This is an isolated variable-name slip and is not used to derive the FK kernel identities.

**Attribution**  
No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FK217\_DS\_07

## PDE9-S9_FK217_DS_04

**Documented** · Bounded source formula or hypothesis correction

arXiv:2406.08327v2, p. 9, equation (2.20)

*Version*  
06

**Reading or claim**

~~~~text
The ordinary, unregularized function is written as \(F_{-1/2-k}(z)=z^{k+1/2}\partial_z^k[z^{-1/2}\cosh(2\sqrt z)]\).
~~~~

**Correction or proposal**

~~~~text
Multiply the printed right-hand side by \((-1)^k/(1/2)_k\).
~~~~

**Evidence**

~~~~text
The ordinary hypergeometric function has value one at zero. For \(k=1\), the printed right-hand side has constant term \(-1/2\). In general its constant term is \((-1)^k(1/2)_k\), obtained by differentiating the leading term \(z^{-1/2}\). The actual image distinguishes the unbold ordinary notation from the regularized notation used elsewhere.
~~~~

**Scope**  
What still holds: This concerns the normalization of the half-integer ordinary hypergeometric formula; the complete kernel of Theorem 1 is not refuted.

**Attribution**  
No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FK217\_DS\_04

## PDE9-S9_FK217_DS_05

**Documented** · Bounded source formula or hypothesis correction

arXiv:2406.08327v2, p. 9, equation (2.21)

*Version*  
06

**Reading or claim**

~~~~text
The ordinary function is written as \(F_{1/2+k}(z)=\partial_z^k[\sinh(2\sqrt z)/(2\sqrt z)]\).
~~~~

**Correction or proposal**

~~~~text
Multiply the printed derivative by \((3/2)_k\).
~~~~

**Evidence**

~~~~text
The series inside the derivative has coefficient \(1/((3/2)_j j!)\) at degree \(j\). The printed right-hand side therefore has value \(1/(3/2)_k\) at zero, whereas the ordinary left-hand side has value one. At \(k=1\), the mismatch is \(2/3\) versus one.
~~~~

**Scope**  
What still holds: The missing normalization is distinct from the negative half-integer formula in (2.20).

**Attribution**  
No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FK217\_DS\_05

## PDE9-S9_FK217_DS_06

**Documented** · Bounded source formula or hypothesis correction

arXiv:2406.08327v2, p. 9, equation (2.24)

*Version*  
06

**Reading or claim**

~~~~text
The confluent equation is printed as \((w\partial_w^2+(c-w)\partial_w-c)f=0\) while its following solutions use the parameter \(a\).
~~~~

**Correction or proposal**

~~~~text
Replace the final \(-c\) by \(-a\).
~~~~

**Evidence**

~~~~text
Take the subsequently defined Kummer function with \(a=0\) and \(c=1\). It is the constant function one. The printed differential operator gives \(-1\), while replacing its final coefficient by \(-a\) gives zero and agrees with the coefficient recurrence of the displayed hypergeometric series.
~~~~

**Scope**  
What still holds: This is the ordinary confluent-equation parameter typo in a related preliminary section, with no change to the selected Euclidean resolvent formula.

**Attribution**  
No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FK217\_DS\_06

## PDE9-S9_FK217_DS_11

**Documented** · Bounded source formula or hypothesis correction

arXiv:2406.08327v2, printed/physical page 10, equation (2.28)

*Version*  
06

**Reading or claim**

~~~~text
\(U_\alpha(z)=2^{-(2\alpha+1)}e^{-2\sqrt z}U(\alpha+\tfrac12;2\alpha+1;4\sqrt z)\).
~~~~

**Correction or proposal**

~~~~text
The prefactor in equation (2.28) is inverted. With the principal square root and powers on \(z\in\mathbb C\setminus(-\infty,0]\), the consistent identity is \[U_\alpha(z)=2^{2\alpha+1}e^{-2\sqrt z}\,U\!\left(\alpha+\tfrac12;\,2\alpha+1;\,4\sqrt z\right).\] The printed coefficient is \(2^{-(2\alpha+1)}\). This check concerns only the constant normalization in that displayed relation.
~~~~

**Evidence**

~~~~text
Take \(\alpha=\tfrac12\) and positive \(z\). Equation (2.19) gives \(U_{1/2}(z)=e^{-2\sqrt z}/\sqrt z\). The terminating Tricomi specialization is \(U(1;2;w)=w^{-1}\). Consequently the printed right-hand side of (2.28) equals \[2^{-2}e^{-2\sqrt z}\frac1{4\sqrt z}=\frac{e^{-2\sqrt z}}{16\sqrt z},\] exactly one sixteenth of the stated left-hand side. The corrected factor \(2^2\) gives equality. This explicit specialization avoids relying on convergence of a general divergent \({}_2F_0\) series.
~~~~

**Scope**  
What still holds: A bounded scalar-normalization error in the relation to the standard Tricomi function. The selected original mathematical results and all current publication fields remain unchanged.

**Attribution**  
No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FK217\_DS\_11
