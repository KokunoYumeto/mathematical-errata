# Lecture notes for Math 205A

Lenya Ryzhik

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

9 documented

## OA7-C7-2183-06

**Documented** · missing input in a function-norm expression

Corollary9.8, statement at the end of p.76 and proof on p.77, left side of the displayed L1 estimate.

*Version*  
Ryzhik, L. (2008, December 4). Lecture notes for Math205A. Author lecture notes. https://math.stanford.edu/~ryzhik/STANFORD/205-STANF/notes-205.pdf · 2008 · Author lecture notes,4December2008 · https://math.stanford.edu/~ryzhik/STANFORD/205-STANF/notes-205.pdf

**Reading or claim**

~~~~text
The left side is printed as \(\|A(x,\varepsilon D)\|_{L^1}\), while the following integral and final factor \(C_2(a)\|f\|_{L^1}\) bound the output on the particular input \(f\).
~~~~

**Correction or proposal**

~~~~text
Write \(\|A(x,\varepsilon D)f\|_{L^1}\) on the left. The printed integral calculation then gives \(\|A(x,\varepsilon D)f\|_{L^1}\le C_2(a)\|f\|_{L^1}\); taking the supremum over inputs of norm at most one yields the intended operator bound. This local repair leaves the stated Corollary9.8 conclusion and its interpolation step unchanged.
~~~~

**Evidence**

~~~~text
The definition on p.76 and the first proof display on p.77 are for \(A(x,\varepsilon D)f\). The succeeding integral contains \(|f(x+\varepsilon y)|\), and its bound depends on \(f\). If the left side were an operator norm independent of \(f\), choosing the zero input in the printed inequality would force that operator norm to be zero. The expression is the output function norm, with the input omitted locally.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2183-06

## OA7-C7-2183-08

**Documented** · interchanged endpoint factors in the Hölder bound

Section9.3, p.75, introductory paragraph and its unnumbered Hölder display, before the Riesz–Thorin heading.

*Version*  
Ryzhik, L. (2008, December 4). Lecture notes for Math 205A. Author lecture notes. · 2008 · Author lecture notes,4December2008 · https://math.stanford.edu/~ryzhik/STANFORD/205-STANF/notes-205.pdf

**Reading or claim**

~~~~text
After defining \(p=\alpha p_0+(1-\alpha)p_1\), the display bounds \(\int |f|^{\alpha p_0+(1-\alpha)p_1}\,d\mu\) by \((\int|f|^{p_1}\,d\mu)^\alpha(\int|f|^{p_0}\,d\mu)^{1-\alpha}\). The endpoint exponents in the right-hand factors are interchanged.
~~~~

**Correction or proposal**

~~~~text
For the finite exponents of this display, write \(\int |f|^{\alpha p_0+(1-\alpha)p_1}\,d\mu\le(\int|f|^{p_0}\,d\mu)^\alpha(\int|f|^{p_1}\,d\mu)^{1-\alpha}\). This follows by applying Hölder with exponents \(1/\alpha\) and \(1/(1-\alpha)\) to the two factors. It preserves the given definition of \(p\) and proves the intended intermediate integrability. This is a local displayed-inequality correction, not a full audit of Theorem9.5.
~~~~

**Evidence**

~~~~text
Use the actual stated type of measure space \((\mathbb R,\delta_0)\), and let \(f\equiv2\), \(p_0=1\), \(p_1=3\), \(\alpha=1/4\). The function lies in both endpoint spaces. The left side is \(2^{5/2}\), while the printed right side is \(2^{3/2}\), so the inequality fails.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2183-08

## OA7-C7-2183-01

**Documented** · missing Gaussian denominator and opening modulus delimiter

Theorem9.9 proof, p77, last displayed bound for the right vertical boundary ofG\_n.

*Version*  
Ryzhik, L. (2008, December4). Lecture notes for Math205A. Author lecture notes. · 2008 · Author lecture notes,4December2008 · https://math.stanford.edu/~ryzhik/STANFORD/205-STANF/notes-205.pdf

**Reading or claim**

~~~~text
The definition is \(G_n(z)=F_1(z)e^{(z^2-1)/n}\), but the last boundary display has \(|G_n(1+iy)|\le F_1(1+iy)|e^{-y^2}\le1\).
~~~~

**Correction or proposal**

~~~~text
Write \(|G_n(1+iy)|=|F_1(1+iy)|e^{-y^2/n}\le1\). This restores the exact equality and the desired boundary bound for every positive integern. The following p78 Gaussian-decay argument already retains the denominatorn.
~~~~

**Evidence**

~~~~text
The real part of \(((1+iy)^2-1)/n\) is \(-y^2/n\). With the admissible normalized function \(F_1\equiv1\), \(n=2\) and \(y=1\), the actual left side is \(e^{-1/2}\), larger than the printed intermediate \(e^{-1}\). The source image also lacks the opening modulus bar beforeF_1.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2183-01

## OA7-C7-2183-02

**Documented** · normalized function label

Theorem9.9 proof, p77, sentence after the definition and two boundary bounds forF\_1.

*Version*  
Ryzhik, L. (2008, December4). Lecture notes for Math205A. Author lecture notes. · 2008 · Author lecture notes,4December2008 · https://math.stanford.edu/~ryzhik/STANFORD/205-STANF/notes-205.pdf

**Reading or claim**

~~~~text
The sentence says it suffices to show \(|F(x+iy)|\le1\), although the preceding normalized function isF_1.
~~~~

**Correction or proposal**

~~~~text
ReplaceF byF_1 in this normalization sentence. The resulting target is exactly equivalent to the claimed three-lines estimate after multiplication by \(m_0^{1-x}m_1^x\).
~~~~

**Evidence**

~~~~text
For \(F\equiv2\) and \(m_0=m_1=2\), all stated hypotheses hold and \(F_1\equiv1\), but the printed intermediate target \(|F|\le1\) is false. The remaining proof consistently works withF_1 and ends with its bound onp78.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2183-02

## OA7-C7-2183-09

**Documented** · wrong measure-space label in the common input domain

p.75, operator-compatibility sentence preceding equation(9.14), compared with the stated operator domains and Theorem9.5 itself.

*Version*  
Ryzhik, L. (2008, December 4). Lecture notes for Math 205A. Author lecture notes. · 2008 · Author lecture notes,4December2008 · https://math.stanford.edu/~ryzhik/STANFORD/205-STANF/notes-205.pdf

**Reading or claim**

~~~~text
The setup gives \(A_0:L^{p_0}(M)\to L^{q_0}(N)\) and \(A_1:L^{p_1}(M)\to L^{q_1}(N)\), but then requires agreement on \(L^{p_0}(M)\cap L^{p_1}(N)\). The second factor in the intended common input domain should also be a space over \(M\).
~~~~

**Correction or proposal**

~~~~text
Replace \(L^{p_1}(N)\) by \(L^{p_1}(M)\) in this compatibility sentence. Agreement on that true overlap makes the usual sum-domain definition \(A(f_0+f_1)=A_0f_0+A_1f_1\) independent of decomposition: two decompositions differ by an element of the overlap, on which the two endpoint maps agree. This is a local domain-label repair; it does not refute the theorem, whose statement already uses the correct domain.
~~~~

**Evidence**

~~~~text
Let \(M=\{m\}\) and \(N=\{n\}\) be disjoint singleton probability spaces. With functions tagged by their domains, \(L^1(M)\) and \(L^2(N)\) have empty intersection, so the printed comparison gives no common input. The bounded maps \((A_0f)(n)=f(m)\) and \((A_1f)(n)=2f(m)\) would pass that vacuous comparison while disagreeing on the actual common input \(f(m)=1\) in \(L^1(M)\cap L^2(M)\). Theorem9.5 later prints the correct common domain over \(M\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2183-09

## OA7-C7-2183-07

**Documented** · complex pairing codomain and norm-supremum notation

p.78, the dual-norm paragraph in the Riesz–Thorin proof: codomain of L\_f and the final displayed supremum.

*Version*  
Ryzhik, L. (2008, December 4). Lecture notes for Math205A. Author lecture notes. https://math.stanford.edu/~ryzhik/STANFORD/205-STANF/notes-205.pdf · 2008 · Author lecture notes,4December2008 · https://math.stanford.edu/~ryzhik/STANFORD/205-STANF/notes-205.pdf

**Reading or claim**

~~~~text
The text writes \(L_f:L^{p\prime}(M)\to\mathbb R\) with \(L_f(g)=\int_M fg\,d\mu\), then explicitly uses complex phase-valued functions and prints the supremum of \(\int_M fg\,d\mu\) without an absolute value or real part.
~~~~

**Correction or proposal**

~~~~text
With the displayed complex-linear pairing, use codomain \(\mathbb C\) and, under the measure-space and exponent hypotheses needed for the dual norm formula, write \(\sup_{\|g\|_{L^{p\prime}}\le1}|\int_M fg\,d\mu|\) in that formula. The closed unit ball includes the zero vector and avoids any nonzero-space convention. A real-dual convention would instead use \(\operatorname{Re}\int_M fg\,d\mu\) and say real-linear. The phase-aligned test-function argument is compatible with either explicit convention. This is a local notation correction, not an independent verification of every measure-space, endpoint or density hypothesis in the full Riesz–Thorin proof.
~~~~

**Evidence**

~~~~text
On the one-point probability space, take \(f=1\) and \(g=i\). Both functions belong to every relevant scalar Lp space and \(L_f(g)=i\), so the printed pairing is not real-valued. As norm-one complex test functions vary, the displayed integrals need not be real numbers; their plain supremum is therefore not the real norm-supremum expression. The issue is independent of the later operator-interpolation calculation.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2183-07

## OA7-C7-2183-03

**Documented** · theorem-name cross-reference

p77, introductory sentence underThe three lines theorem, immediately beforeTheorem9.9.

*Version*  
Ryzhik, L. (2008, December4). Lecture notes for Math205A. Author lecture notes. · 2008 · Author lecture notes,4December2008 · https://math.stanford.edu/~ryzhik/STANFORD/205-STANF/notes-205.pdf

**Reading or claim**

~~~~text
The introduction calls three-lines a key ingredient in the proof of the Riesz representation theorem.
~~~~

**Correction or proposal**

~~~~text
ReadRiesz–Thorin interpolation theorem in the introductory sentence. This is a local editorial cross-reference; it has no effect onTheorem9.9 or its proof.
~~~~

**Evidence**

~~~~text
The preceding paragraph applies the Riesz–Thorin interpolation theorem, and the next proof heading onp78 isThe proof of the Riesz–Thorin interpolation theorem. The intervening Theorem9.9 is the stated ingredient for that interpolation argument.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2183-03

## OA7-C7-2183-04

**Documented** · overlapping cutoff pieces

p78, opening decomposition inThe proof of the Riesz–Thorin interpolation theorem.

*Version*  
Ryzhik, L. (2008, December4). Lecture notes for Math205A. Author lecture notes. · 2008 · Author lecture notes,4December2008 · https://math.stanford.edu/~ryzhik/STANFORD/205-STANF/notes-205.pdf

**Reading or claim**

~~~~text
The displayed identity \(f=f_1+f_2\) defines \(f_1=f\mathbf1_{\{|f|\le1\}}\) and \(f_2=f\mathbf1_{\{|f|\ge1\}}\).
~~~~

**Correction or proposal**

~~~~text
Keep \(f_1=f\mathbf1_{\{|f|\le1\}}\) and replace the second set by \(\{|f|>1\}\), including in its following integrals. These two measurable sets partition the domain. The elementary endpoint integrability estimates survive. This corrects the local decomposition only; no full verification of the following Riesz–Thorin proof is asserted.
~~~~

**Evidence**

~~~~text
On the one-point probability space, take \(f=1\). Both pieces equal1, so their sum is2 and the asserted decomposition fails. This witness belongs to every relevantL^p.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2183-04

## OA7-C7-2183-05

**Documented** · wrong exponent in the equality for the cutoff piece

p78, second integrability chain, first equality afterthe textas p\_0&lt;=p\_t.

*Version*  
Ryzhik, L. (2008, December4). Lecture notes for Math205A. Author lecture notes. · 2008 · Author lecture notes,4December2008 · https://math.stanford.edu/~ryzhik/STANFORD/205-STANF/notes-205.pdf

**Reading or claim**

~~~~text
The first equality identifies \(\int|f_2|^{p_0}\,d\mu\) with \(\int|f|^{p_t}\mathbf1_{\{|f|\ge1\}}\,d\mu\).
~~~~

**Correction or proposal**

~~~~text
The first integrand must have exponentp_0: \(\int|f_2|^{p_0}=\int|f|^{p_0}\mathbf1_E\le\int|f|^{p_t}\mathbf1_E\le\int|f|^{p_t}\), withE the second cutoff set. UseE={|f|>1} together withC7-2183-04. The inequality follows fromp_0<=p_t and|f|>1, and proves the intended endpoint membership. This is a local equality correction, not an audit of the entire interpolation proof.
~~~~

**Evidence**

~~~~text
On a one-point probability space take \(f=2\), \(p_0=1\), \(p_t=2\), \(p_1=4\). The first quantity is2 and the printed second quantity is4, so the equality fails. These exponents obey the stated ordering and arise from the interpolation parameter2/3.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2183-05
