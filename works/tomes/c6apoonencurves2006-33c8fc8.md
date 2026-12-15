# C6APoonenCurves2006

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## T3B-E10-sf-poonen-pullback-divisor-sign

**Documented** · Misprint in the sign of the divisor inside the pullback.

Proposition6.1.1 Step1 printedp88

*Version*  
March5,2006 author notes;118pages,822468bytes,SHA256a202c5959e1cc7807e89cf290f0b00ec498d4e2a771ef5090639810cf35aaa62.

**Reading or claim**

~~~~text
The standing hypotheses
on p.~87 are that \(k\) is perfect of characteristic different from
two, \(g\geq1\), and \(f\in k[x]\) is squarefree of degree \(2g+1\).
Let \(X\) be the smooth projective model of \(y^2=f(x)\),
let \(\pi:X\to\mathbb P^1\) be the \(x\)-map, and write
\(W_i=(\alpha_i,0)\) for a finite branch point over \(\overline k\).
Step~1 first gives the divisor of \(x-\alpha_i\) on
\(\mathbb P^1_{\overline k}\) with the correct sign, but then prints
\[
 \pi^*\bigl((\infty)-(\alpha_i)\bigr)=2W_i-2\infty
\]
for its pullback. The last \(\infty\) denotes the unique point of
\(X\) above infinity.
~~~~

**Correction or proposal**

~~~~text
Keep the right side and reverse
the two terms inside the pullback:
\[
 \operatorname{div}_{X_{\overline k}}(x-\alpha_i)
  =\pi^*\bigl((\alpha_i)-(\infty)\bigr)
  =2W_i-2\infty.
\]
The following argument supplies the complete corrected
Step~1 with the source's hypotheses.
~~~~

**Evidence**

~~~~text
Pullback is additive and preserves
the coefficients of a divisor, multiplied by the positive
ramification indices. Since the ramification index at both
displayed points is two, the pullback of
\((\infty)-(\alpha_i)\) has coefficient \(-2\) at \(W_i\),
whereas the source's right side has coefficient \(2\) there.
This is a discrepancy in the group of divisors, before passage
to divisor classes. Complete numbered witness and proof in chapters/99f_poonen_findings.tex.
~~~~

**Scope**  
Recorded in checkpoint 10 of the run; not in its later checkpoint (records), and the records do not say why

**Attribution**  
The source reader rederived the displayed smooth-cubic witness and the full local-valuation repair. The coordinating reader then read this complete appendix and rederived both local-parameter calculations and the full corrected general pullback proof. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d82047445c3827) · sf:poonen-pullback-divisor-sign

## T3B-E10-sf-poonen-point-norm-leading-coefficient

**Documented** · Misprint in the pointwise norm formula: the leading coefficient is omitted. The resulting norm-square argument also needs the degree-zero condition on a divisor.

Section6.3 first paragraph printedp92; hypothesesp87, construction91–92

*Version*  
March5,2006 author notes;118pages,822468bytes,SHA256a202c5959e1cc7807e89cf290f0b00ec498d4e2a771ef5090639810cf35aaa62.

**Reading or claim**

~~~~text
For a perfect
field \(k\) of characteristic different from two and
\(g\geq1\), the chapter allows any squarefree polynomial
\(f\in k[x]\) of degree \(2g+1\); it does not require
\(f\) to be monic. Put
\[
 \begin{gathered}
 L=k[T]/(f(T)),\qquad \overline L=L\otimes_k\overline k,\\
 f(x)=a_d\prod_{i=1}^{d}(x-\alpha_i),
 \qquad d=2g+1,\quad a_d\in k^\times.
 \end{gathered}
\]
The paragraph starts from a point \(P=(a,b)\in X(\overline k)\)
and prints
\[
 N_{\overline L/\overline k}(a-T)
    =\prod_{i=1}^{d}(a-\alpha_i)=f(a)=b^2.
\]
It uses that pointwise equality to justify the norm-square
target of the \(x-T\) map on the Jacobian.
~~~~

**Correction or proposal**

~~~~text
Replace the printed pointwise
norm by
\(N_{\overline L/\overline k}(a-T)=f(a)/a_d\).
The same identity holds over \(k\) for a \(k\)-rational
point. Apply its residue-field form to a degree-zero
divisor. More precisely, for a divisor
\[
 D=\sum_Q n_Q Q
\]
on \(X\) supported away from the finite branch points and
infinity, write \(k_Q=k(Q)\), and let \(x_Q,y_Q\in k_Q\)
be the coordinates of the closed point \(Q\). Set
\[
 \begin{aligned}
 u_D&=\prod_Q
 N_{L\otimes_k k_Q\,/\,L}(x_Q-T)^{n_Q}\in L^\times,\\
 B_D&=\prod_Q N_{k_Q/k}(y_Q)^{n_Q}\in k^\times.
 \end{aligned}
\]
The repaired formula is
\[
 N_{L/k}(u_D)=a_d^{-\deg D}B_D^2,
 \qquad
 \deg D=\sum_Q n_Q[k_Q:k].
\]
In particular, its norm is a square whenever \(\deg D=0\).
~~~~

**Evidence**

~~~~text
The product over the roots
is the value of the monic polynomial \(f/a_d\).
Consequently, for a \(k\)-rational point \(P=(a,b)\) away
from the finite branch points and infinity,
\[
 N_{L/k}(a-T)=\frac{f(a)}{a_d}=\frac{b^2}{a_d}.
\]
For a nonmonic polynomial this need not equal \(b^2\), and
the norm of an individual \(k\)-rational point value need
not be a square in \(k^\times\). Complete numbered witness and proof in chapters/99f_poonen_findings.tex.
~~~~

**Scope**  
Recorded in checkpoint 10 of the run; not in its later checkpoint (records), and the records do not say why

**Attribution**  
The coordinating reader subsequently read every line of this appendix and rederived the determinant, closed-point norm transitivity, degree factor and Galois-equivariant square tuple. Both readers used GPT-6 Astra (OpenAI), ChatGPT Pro mode; no separate effort setting is recorded. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d82047445c3827) · sf:poonen-point-norm-leading-coefficient
