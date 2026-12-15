# Zeriahi, A. (2017, April 5–16). Introduction to pluripotential theory \[SEAMS School lecture notes\]. Hanoi Institute of Mathematics.

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## PDE10-S10_GE237_ZERIAHI_PROPER_PULLBACK_01

**Documented** · Proper-function qualification for a holomorphic pullback

Zeriahi2017 printed29, Proposition1.47, compared with Definition1.36 on printed24

*Version*  
06

**Reading or claim**

~~~~text
Under the convention \(\operatorname{PSH}(\Omega)=\{u\text{ plurisubharmonic}:u\not\equiv-\infty\}\) in Definition~1.36, Proposition~1.47 states that \(u\in\operatorname{PSH}(\Omega)\) and a holomorphic map \(f:\Omega'\to\Omega\) imply \(u\circ f\in\operatorname{PSH}(\Omega')\), without a noncollapse condition.
~~~~

**Correction or proposal**

~~~~text
Allow the identically negative-infinite pullback, or impose the missing noncollapse condition. For connected \(\Omega'\), the correct conclusion is \(u\circ f\in\operatorname{PSH}(\Omega')\cup\{-\infty\}\); membership in \(\operatorname{PSH}(\Omega')\) holds when \(f(\Omega')\not\subset\{u=-\infty\}\). For a possibly disconnected source domain, make the alternative separately on every connected component. The smooth Levi pullback calculation itself is unaffected.
~~~~

**Evidence**

~~~~text
Take \(\Omega=\Omega'=\mathbb C\), \(u(w)=\log|w|\), with \(u(0)=-\infty\), and the constant holomorphic map \(f(z)=0\). The function \(u\) is proper subharmonic, hence belongs to the source's \(\operatorname{PSH}(\mathbb C)\). But \(u\circ f\equiv-\infty\), which Definition~1.36 explicitly excludes. Thus the printed membership conclusion is false under the source's own proper-function convention, even on connected domains.
~~~~

**Scope**  
What still holds: The smooth holomorphic invariance argument and the intended plurisubharmonic pullback result remain valid after the stated bounded repairs. The source proper-function convention requires the explicit degenerate alternative. No global invalidity or priority claim is made.

**Attribution**  
The earlier p24 polar observation corroborates the existing GD236 finding and creates no new row or event. The distinct Levi counterexamples agree on a single formula repair. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_GE237\_ZERIAHI\_PROPER\_PULLBACK\_01

## PDE10-S10_GE237_ZERIAHI_LEVI_INDICES_02

**Documented** · Input dimension and indices in the Levi pullback identity

Zeriahi2017 printed29, proof of Proposition1.47, vector space in the sentence before the second display and the two indices in its left quadratic factor

*Version*  
06

**Reading or claim**

~~~~text
For \(\Omega\subset\mathbb C^n\), \(\Omega'\subset\mathbb C^m\) and \(f:\Omega'\to\Omega\), the proof says \(\xi\in\mathbb C^n\) and prints
\[
 \sum_{i,j}\xi_j\overline{\xi_j}
 \frac{\partial^2(u\circ f)}{\partial z_i\partial\bar z_j}(z_0)
 =\sum_{k,l}\eta_k\bar\eta_l
 \frac{\partial^2u}{\partial w_k\partial\bar w_l}(w_0),
 \qquad \eta_k=\sum_{i=1}^{m}\xi_i\frac{\partial f_k}{\partial z_i}(z_0).
\]
~~~~

**Correction or proposal**

~~~~text
Write \(\xi\in\mathbb C^m\), \(\eta=Df(z_0)\xi\in\mathbb C^n\), and use
\[
 \sum_{i,j=1}^{m}\xi_i\bar\xi_j
 \frac{\partial^2(u\circ f)}{\partial z_i\partial\bar z_j}(z_0)
 =\sum_{k,l=1}^{n}\eta_k\bar\eta_l
 \frac{\partial^2u}{\partial w_k\partial\bar w_l}(f(z_0)).
\]
This is the Levi pullback identity intended by the following sentence; it restores the smooth positivity argument without changing the general invariance theorem, subject to the separate proper-function qualification.
~~~~

**Evidence**

~~~~text
The derivative matrix \(Df(z_0)\) has size \(n\times m\), so its input vector must lie in \(\mathbb C^m\). Even when \(m=n=2\), the repeated \(j\) in the left quadratic factor makes the printed equality false. Set \(u(w)=|w_1|^2\), \(f(z)=(z_1+z_2,0)\), and \(\xi=(1,0)\). Then every entry of the Levi matrix of \(u\circ f=|z_1+z_2|^2\) is \(1\). The printed left sum is \(2\), while \(\eta=(1,0)\) gives right sum \(1\). The complete actual page and an enlarged PDF crop both show \(\xi_j\bar\xi_j\); this is not an extraction-only ambiguity.
~~~~

**Scope**  
What still holds: The smooth holomorphic invariance argument and the intended plurisubharmonic pullback result remain valid after the stated bounded repairs. The source proper-function convention requires the explicit degenerate alternative. No global invalidity or priority claim is made.

**Attribution**  
The earlier p24 polar observation corroborates the existing GD236 finding and creates no new row or event. The distinct Levi counterexamples agree on a single formula repair. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_GE237\_ZERIAHI\_LEVI\_INDICES\_02
