# Schmidt, T. (2026, January 15). Partial differential equations I \[Lecture notes, winter terms 2018/19 and 2025/26\]. University of Hamburg. https://www.math.uni-hamburg.de(a file of the run)

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## PDE10-S10_FL218_SCHMIDT_SHIFTED_SPHERE_01

**Documented** · Shifted-sphere denominator incorrectly replaced in a literal equality

Printed page35 / physical page37, final displayed line in the proof of the polynomial-growth Liouville assertion(II), immediately before the compactness and convergence theorem.

*Version*  
03

**Reading or claim**

~~~~text
The display replaces \(r^{-(m+1)}\sup_{x\in S_r(a)}|h(x)|\) by \(\sup_{x\in S_r(a)}|h(x)|/|x|^{m+1}\) as an equality, for all \(a\in\mathbb R^n\).
~~~~

**Correction or proposal**

~~~~text
For fixed \(a\) and \(r>|a|\), use
\[
 r^{-(m+1)}\sup_{x\in S_r(a)}|h(x)|
 \leq (1+|a|/r)^{m+1}
       \sup_{x\in S_r(a)}\frac{|h(x)|}{|x|^{m+1}}.
\]
Indeed \(|x|\leq r+|a|\) on this sphere. The prefactor tends to one, and every such \(x\) satisfies \(|x|\geq r-|a|\to\infty\), so the little-o growth condition gives the required zero limit. Equivalently, put \(|x-a|^{m+1}\) in the exact equality, then compare that denominator with \(|x|^{m+1}\) through these triangle inequalities.
~~~~

**Evidence**

~~~~text
For an entire harmonic function \(h\equiv1\), let \(m=0\) and choose \(0<|a|<r\). Then \(r^{-1}\sup_{x\in S_r(a)}|h(x)|=1/r\), whereas \(\sup_{x\in S_r(a)}|h(x)|/|x|=1/(r-|a|)\), since the minimum distance of the shifted sphere from the origin is \(r-|a|\). The two quantities differ. This example satisfies the little-o growth hypothesis \(h(x)=o(|x|)\), so it lies within the theorem's stated setting. A generic constant in the derivative estimate permits a new inequality after enlarging that constant, but it does not turn the two geometric quantities into a literal equality.
~~~~

**Scope**  
What still holds: The Liouville theorem, the derivative estimate and the subsequent Weierstrass and Harnack convergence results remain valid after this bounded repair. The selected FL218 proofs use the correct subsequent convergence theorem and do not rely on the faulty equality.

**Attribution**  
No human-expert or formal-machine certification is claimed. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_FL218\_SCHMIDT\_SHIFTED\_SPHERE\_01

## PDE10-S10_FK217_SCHMIDT_01

**Documented** · Missing finite-center qualification for averaged absolute differences of extended-valued functions

Section 2.7, Remarks on general sub/superharmonic functions, item (3), printed page 39 / physical page 41, and its immediately following proof.

*Version*  
03

**Reading or claim**

~~~~text
The source asserts \(\lim_{r\downarrow0}|B_r(a)|^{-1}\int_{B_r(a)}|u(x)-u(a)|\,dx=0\) at every center of every generalized subharmonic or superharmonic function, although the preceding definition allows infinite values.
~~~~

**Correction or proposal**

~~~~text
Restrict the averaged absolute-difference assertion and its subtraction-based proof to centers satisfying \(u(a)\in\mathbb R\). At an infinite-valued center, retain only the meaningful extended-value limit of the averages of \(u\) itself, without subtracting \(u(a)\).
~~~~

**Evidence**

~~~~text
In dimension two take \(u(x)=\log|x|\), with \(u(0)=-\infty\). Its smooth regularizations \(u_\varepsilon(x)=\tfrac12\log(|x|^2+\varepsilon^2)\) have \(\Delta u_\varepsilon=2\varepsilon^2/(|x|^2+\varepsilon^2)^2\geq0\). Their ball submean inequalities pass to the decreasing limit by monotone convergence after subtracting a local upper bound, so \(u\) is generalized subharmonic. The logarithm is locally integrable in two dimensions. At the center zero, however, \(|u(x)-u(0)|=+\infty\) for almost every point of each centered ball, so its average is infinite, not zero. The value assigned to this expression at the singleton zero has no effect on that counterexample. At a finite-valued center the printed proof is valid: the mean of \(u-u(a)\) tends to zero, upper semicontinuity makes the mean of its positive part tend to zero, and \(|f|=2f_+-f\) gives the absolute-mean limit. Negation gives the superharmonic case.
~~~~

**Scope**  
What still holds: The following full sphere-mean and comparison characterization remains valid. Its proof does not use this false infinite-center version of Remark (3). The current FK217 comparison proofs use finite lower shifts and finite negative minima, so no current candidate field requires a mathematical change.

**Attribution**  
These are bounded source findings, not source-wide audits, human-expert reviews or formal-machine certificates. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_FK217\_SCHMIDT\_01
