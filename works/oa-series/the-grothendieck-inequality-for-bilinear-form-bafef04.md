# The Grothendieck inequality for bilinear forms on C\*-algebras

Uffe Haagerup

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

5 documented

## OA7-C7-2156-02

**Documented** · argument order in the second marginal

Printed page 100, Lemma 3.2 proof, first paragraph, sentence asserting that two marginal values are real. PDF page 8.

*Version*  
Haagerup, U. (1985). The Grothendieck inequality for bilinear forms on C\*-algebras. Advances in Mathematics, 56, 93–116. https://doi.org/10.1016/0001-8708(85)90026-X · 1985 · Advances in Mathematics 56, 93–116 · 10.1016/0001-8708(85)90026-X

**Reading or claim**

~~~~text
The sentence says that \(V(p,1)\) and \(V(q,1)\) are real, although \(p\in A\) and \(q\in B\).
~~~~

**Correction or proposal**

~~~~text
Read \(V(1,q)=\psi(q)\), which is real because \(\psi\) is a state and \(q\) is a projection. Together with the reality of \(V(p,1)\), this yields the following imaginary-part identities. This local correction does not change Lemma 3.2; its complete proof is not imported into position 2156.
~~~~

**Evidence**

~~~~text
The stated domain of \(V\) is \(A\times B\), so the second expression is generally not defined. For example take \(A=\mathbb C^3\), \(B=M_2(\mathbb C)\), \(V(x,Y)=(x_1+x_2+x_3)\operatorname{Tr}(Y)/6\), \(p=(1,0,0)\), and \(q=\operatorname{diag}(1,0)\). This is a normalized unital bilinear form with \(\varphi(p)=1/3\) and \(\psi(q)=1/2\), satisfying the strict marginal hypotheses in that paragraph, but \(q\) is not in the first factor.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2156-02

## OA7-C7-2156-01

**Documented** · wrong marginal labels in a displayed expansion

Printed page 99, Lemma 3.1 proof, the displayed Taylor expansion: first-order second marginal and both quadratic second-marginal occurrences. PDF page 7.

*Version*  
Haagerup, U. (1985). The Grothendieck inequality for bilinear forms on C\*-algebras. Advances in Mathematics, 56, 93–116. https://doi.org/10.1016/0001-8708(85)90026-X · 1985 · Advances in Mathematics 56, 93–116 · 10.1016/0001-8708(85)90026-X

**Reading or claim**

~~~~text
The Taylor display uses \(it\varphi(b)\) and twice uses \(\varphi(b^2)\), although \(b\in B\) and the second marginal is \(\psi\).
~~~~

**Correction or proposal**

~~~~text
Replace the three second-factor marginal terms by \(it\psi(b)\) and \(\psi(b^2)\), respectively. The lemma statement and subsequent quadratic bound already use \(\psi\) correctly; the Taylor argument then proves the stated real-part estimate, including its zero cases.
~~~~

**Evidence**

~~~~text
The actual page image and enlarged source crop show all three \(\varphi\) glyphs. In general \(\varphi\) is defined on \(A\), so these terms are not typed on \(B\). Even with \(A=B=\mathbb C^2\), take \(V(x,y)=x_1y_2\), \(a=0\), and \(b=(0,1)\). Then \(\|V\|=V(1,1)=1\), \(\varphi(b)=\varphi(b^2)=0\), while \(\psi(b)=\psi(b^2)=1\). The true real part is \(\cos t=1-t^2/2+O(t^4)\), whereas the printed quadratic marginal would give \(1+O(|t|^3)\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2156-01

## OA7-C7-2209-01

**Documented** · wrong marginal in one local fourth-moment bound

Section 3, Lemma 3.3 proof, printed p. 103, displayed estimate(iv); full operative proof, pp. 101–104.

*Version*  
Haagerup, U. (1985). The Grothendieck inequality for bilinear forms on C\*-algebras. Advances in Mathematics, 56(2), 93–116. https://doi.org/10.1016/0001-8708(85)90026-X · 1985 · Advances in Mathematics 56, 93–116 · 10.1016/0001-8708(85)90026-X

**Reading or claim**

~~~~text
The right side of estimate(iv) is printed as \(\sqrt2\,\varphi(b^4)^{1/4}\), while its left side is built from the spectral projections of \(b\in B\) and the second marginal \(\psi\).
~~~~

**Correction or proposal**

~~~~text
Replace the one \(\varphi\) in(iv) by \(\psi\). The identical distribution-function proof used for(iii), applied to the second marginal, gives \(\sqrt2\,\psi(b^4)^{1/4}\). This does not change Lemma 3.3 or its later use. The earlier Haagerup p.99 marginal slips are already C7-2156-01; this is a distinct occurrence on p.103.
~~~~

**Evidence**

~~~~text
For distinct algebras the printed \(\varphi(b^4)\) has the wrong domain. There is also a numerical test with \(A=B=\mathbb C^2\). Put \(\varphi(a)=a_1\), \(\psi(b)=(b_1+b_2)/2\), and \(V(a,b)=\varphi(a)\psi(b)\). This is a norm-one complex bilinear form with \(V(1,1)=1\), exactly as assumed. Take \(b=(0,1)\). Its spectral projection \(f_\mu\) has \(\psi(f_\mu)=1/2\) for \(0\le\mu<1\), and zero or one outside that interval. Hence the left side of(iv) is \(1/2\), whereas the printed right side is zero because \(\varphi(b^4)=0\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2209-01

## OA7-C7-2209-02

**Documented** · wrong integration range in a local integration-by-parts identity

Section 3, Lemma 3.3 proof, printed p. 104, first display following the positive-half integration-by-parts calculation; full proof, pp. 101–104.

*Version*  
Haagerup, U. (1985). The Grothendieck inequality for bilinear forms on C\*-algebras. Advances in Mathematics, 56(2), 93–116. https://doi.org/10.1016/0001-8708(85)90026-X · 1985 · Advances in Mathematics 56, 93–116 · 10.1016/0001-8708(85)90026-X

**Reading or claim**

~~~~text
The negative-half calculation prints \(\int_{-\infty}^0(-\lambda)^3F(\lambda)\,d\lambda=\tfrac14\int_0^\infty\lambda^4\,dF(\lambda)\).
~~~~

**Correction or proposal**

~~~~text
The right side must be \(\tfrac14\int_{-\infty}^0\lambda^4\,dF(\lambda)\). Integration by parts on the negative half-line gives this range; the atom at zero contributes zero. Combining the corrected identity with the preceding positive-half formula gives the full fourth moment in the next displayed line, so the lemma and its bound remain unchanged.
~~~~

**Evidence**

~~~~text
Take the scalar algebra, its unique state and \(a=-1\). Then \(F(\lambda)=\mathbf1_{[-1,\infty)}(\lambda)\). The left side is \(\int_{-1}^0(-\lambda)^3\,d\lambda=1/4\), while the printed right side is zero because the Stieltjes point mass is at \(-1\). All fourth moments are finite.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2209-02

## OA7-C7-2209-03

**Documented** · wrong polynomial argument and placement of the modulus

Section 4, Lemma 4.3 proof, printed p. 113, the odd-polynomial approximation line; entire lemma and proof on p. 113.

*Version*  
Haagerup, U. (1985). The Grothendieck inequality for bilinear forms on C\*-algebras. Advances in Mathematics, 56(2), 93–116. https://doi.org/10.1016/0001-8708(85)90026-X · 1985 · Advances in Mathematics 56, 93–116 · 10.1016/0001-8708(85)90026-X

**Reading or claim**

~~~~text
After approximating \(t^\alpha\) on \([0,\|x\|]\) by polynomials \(P_n\) containing only odd powers, the proof prints \(u|P_n(x)|\in A\) and uses these as the approximants to \(u|x|^\alpha\).
~~~~

**Correction or proposal**

~~~~text
Use \(uP_n(|x|)\). An odd polynomial has the form \(P_n(t)=tR_n(t^2)\), hence \(uP_n(|x|)=xR_n(x^*x)\in A\), also when \(A\) is nonunital. Uniform scalar approximation yields \(uP_n(|x|)\to u|x|^\alpha\) in norm. The subsequent spectral-cutoff proof of holomorphy is unaffected.
~~~~

**Evidence**

~~~~text
Already in the scalar algebra take \(x=e^{-\pi/2}>0\), so \(u=1\), and \(\alpha=1+i\). The chosen approximants satisfy \(P_n(x)\to x^{1+i}=-ix\). Therefore the printed \(|P_n(x)|\) tends to \(x\), not \(-ix\). This tests the convergence inference; it does not assert that the scalar approximants fail membership in the algebra.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2209-03
