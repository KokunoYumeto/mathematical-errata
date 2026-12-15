# The co-area formula

Liviu I. Nicolaescu

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

14 documented

## PDE10-S9_EC183_NICO_05

**Documented** · missing absolute-integrability hypothesis

Corollary2.2, p6, final integrability qualification; Corollary2.3 inherits it

*Version*  
05 · 2026

**Reading or claim**

~~~~text
The signed coarea identity is asserted for an arbitrary measurable real \(\phi\) if either side is finite.
~~~~

**Correction or proposal**

~~~~text
For signed or complex functions require \(\int_X|\phi|\,dV_X<\infty\), equivalently finiteness of the coarea integral with \(|\phi|\), or another hypothesis that excludes cancellation of infinite total positive and negative masses. Nonnegative coarea remains valid with values in \([0,+\infty]\).
~~~~

**Evidence**

~~~~text
Let \(X=\mathbb R\times S^1\) with product metric, \(Y=\mathbb R\), \(F(x,\theta)=x\), and \(\phi(x,\theta)=\cos\theta\). Every fiber is compact and \(J_F=1\). Each signed fiber integral is \(\int_0^{2\pi}\cos\theta\,d\theta=0\), so the iterated signed integral is the finite number zero. But \(\int_X\phi^+=\int_{\mathbb R}2\,dx=+\infty\) and \(\int_X\phi^-=+\infty\), so the left signed integral is undefined. A Euclidean variant takes \(F(x,y)=x\) and \(\phi(x,y)=\eta(y-1)-\eta(y+1)\), with \(\eta\ge0\), smooth, compactly supported in \((-1/4,1/4)\), and integral one. Its restriction to each fiber is compactly supported, its fiber integral is zero, and both full positive and negative integrals diverge.
~~~~

**Scope**  
What still holds: Theorem2.1 for nonnegative functions stands. All EC183 applications are compactly localized with positive lower Jacobian bounds and are absolutely integrable; their conclusions stand.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names 4 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EC183\_NICO\_05

## PDE9-S9_EC183_NICO_05

**Documented** · missing absolute-integrability hypothesis

Corollary2.2, p6, final integrability qualification; Corollary2.3 inherits it

*Version*  
05 · 2026

**Reading or claim**

~~~~text
The signed coarea identity is asserted for an arbitrary measurable real \(\phi\) if either side is finite.
~~~~

**Correction or proposal**

~~~~text
For signed or complex functions require \(\int_X|\phi|\,dV_X<\infty\), equivalently finiteness of the coarea integral with \(|\phi|\), or another hypothesis that excludes cancellation of infinite total positive and negative masses. Nonnegative coarea remains valid with values in \([0,+\infty]\).
~~~~

**Evidence**

~~~~text
Let \(X=\mathbb R\times S^1\) with product metric, \(Y=\mathbb R\), \(F(x,\theta)=x\), and \(\phi(x,\theta)=\cos\theta\). Every fiber is compact and \(J_F=1\). Each signed fiber integral is \(\int_0^{2\pi}\cos\theta\,d\theta=0\), so the iterated signed integral is the finite number zero. But \(\int_X\phi^+=\int_{\mathbb R}2\,dx=+\infty\) and \(\int_X\phi^-=+\infty\), so the left signed integral is undefined. A Euclidean variant takes \(F(x,y)=x\) and \(\phi(x,y)=\eta(y-1)-\eta(y+1)\), with \(\eta\ge0\), smooth, compactly supported in \((-1/4,1/4)\), and integral one. Its restriction to each fiber is compactly supported, its fiber integral is zero, and both full positive and negative integrals diverge.
~~~~

**Scope**  
What still holds: Theorem2.1 for nonnegative functions stands. All EC183 applications are compactly localized with positive lower Jacobian bounds and are absolutely integrable; their conclusions stand.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names 4 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EC183\_NICO\_05

## PDE10-S9_EC183_NICO_07

**Documented** · missing multiplicative factor

Example2.4, p7, beta-integral display immediately before definition of B(p,q)

*Version*  
05 · 2026

**Reading or claim**

~~~~text
The equality chain ends with \(\sigma_{n-1}\int_0^1(1-s)^{n/2-1}s^{-1/2}\,ds=:B(n/2,1/2)\).
~~~~

**Correction or proposal**

~~~~text
End the chain with \(\sigma_{n-1}B(n/2,1/2)\), or divide the entire chain by \(\sigma_{n-1}\).
~~~~

**Evidence**

~~~~text
The next display defines \(B\) as the integral alone. For \(n=1\), the left side equals \(\sigma_0B(1/2,1/2)=2\pi\), while the printed final term is \(\pi\).
~~~~

**Scope**  
What still holds: The subsequent ratio formula and final sphere-area formula are correct.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EC183\_NICO\_07

## PDE9-S9_EC183_NICO_07

**Documented** · missing multiplicative factor

Example2.4, p7, beta-integral display immediately before definition of B(p,q)

*Version*  
05 · 2026

**Reading or claim**

~~~~text
The equality chain ends with \(\sigma_{n-1}\int_0^1(1-s)^{n/2-1}s^{-1/2}\,ds=:B(n/2,1/2)\).
~~~~

**Correction or proposal**

~~~~text
End the chain with \(\sigma_{n-1}B(n/2,1/2)\), or divide the entire chain by \(\sigma_{n-1}\).
~~~~

**Evidence**

~~~~text
The next display defines \(B\) as the integral alone. For \(n=1\), the left side equals \(\sigma_0B(1/2,1/2)=2\pi\), while the printed final term is \(\pi\).
~~~~

**Scope**  
What still holds: The subsequent ratio formula and final sphere-area formula are correct.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EC183\_NICO\_07

## PDE10-S9_EC183_NICO_06

**Documented** · ambient-dimension misprint

Example2.4, p7, first display defining the sphere

*Version*  
05 · 2026

**Reading or claim**

~~~~text
The tuple \((x_0,\ldots,x_n)\) is placed in \(\mathbb R^n\).
~~~~

**Correction or proposal**

~~~~text
Use \(S^n\subset\mathbb R^{n+1}\).
~~~~

**Evidence**

~~~~text
The tuple has \(n+1\) coordinates and the later level spheres have dimension \(n-1\).
~~~~

**Scope**  
What still holds: The subsequent sphere-area computation uses this intended ambient space.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EC183\_NICO\_06

## PDE9-S9_EC183_NICO_06

**Documented** · ambient-dimension misprint

Example2.4, p7, first display defining the sphere

*Version*  
05 · 2026

**Reading or claim**

~~~~text
The tuple \((x_0,\ldots,x_n)\) is placed in \(\mathbb R^n\).
~~~~

**Correction or proposal**

~~~~text
Use \(S^n\subset\mathbb R^{n+1}\).
~~~~

**Evidence**

~~~~text
The tuple has \(n+1\) coordinates and the later level spheres have dimension \(n-1\).
~~~~

**Scope**  
What still holds: The subsequent sphere-area computation uses this intended ambient space.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EC183\_NICO\_06

## PDE10-S9_EC183_NICO_01

**Documented** · proof gap / missing surjectivity in this proof step

Lemma1.1 proof, p3, definition of A\_0 and inverse square root

*Version*  
05 · 2026

**Reading or claim**

~~~~text
The proof treats \(A_0:(\ker A)^\perp\to V\) as an isomorphism for an arbitrary \(A:U\to V\), and defines \((A_0A_0^*)^{-1/2}\).
~~~~

**Correction or proposal**

~~~~text
Run the proof with codomain \(\operatorname{im}A\), where the restricted map is onto, then extend the orthonormal codomain basis and add zero singular values. Equivalently handle rank-deficient maps separately.
~~~~

**Evidence**

~~~~text
For \(A=0:\mathbb R\to\mathbb R\), the space \((\ker A)^\perp\) is zero, the map to \(V=\mathbb R\) is not onto, and \(A_0A_0^*=0\) has no inverse square root.
~~~~

**Scope**  
What still holds: The SVD statement remains true. Its full-rank use in coarea and Lemma1.3 remains valid.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EC183\_NICO\_01

## PDE9-S9_EC183_NICO_01

**Documented** · proof gap / missing surjectivity in this proof step

Lemma1.1 proof, p3, definition of A\_0 and inverse square root

*Version*  
05 · 2026

**Reading or claim**

~~~~text
The proof treats \(A_0:(\ker A)^\perp\to V\) as an isomorphism for an arbitrary \(A:U\to V\), and defines \((A_0A_0^*)^{-1/2}\).
~~~~

**Correction or proposal**

~~~~text
Run the proof with codomain \(\operatorname{im}A\), where the restricted map is onto, then extend the orthonormal codomain basis and add zero singular values. Equivalently handle rank-deficient maps separately.
~~~~

**Evidence**

~~~~text
For \(A=0:\mathbb R\to\mathbb R\), the space \((\ker A)^\perp\) is zero, the map to \(V=\mathbb R\) is not onto, and \(A_0A_0^*=0\) has no inverse square root.
~~~~

**Scope**  
What still holds: The SVD statement remains true. Its full-rank use in coarea and Lemma1.3 remains valid.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EC183\_NICO\_01

## PDE10-S9_EC183_NICO_02

**Documented** · missing normalization factor

Proposition1.2 proof, p4, last sentence

*Version*  
05 · 2026

**Reading or claim**

~~~~text
The displayed ellipsoid volume is asserted to be \(\operatorname{Vol}_n(E)=\mu_1\cdots\mu_n\).
~~~~

**Correction or proposal**

~~~~text
Use \(\operatorname{Vol}_n(E)=\mu_1\cdots\mu_n\operatorname{Vol}_n(B_1^n)\). Division by the unit-ball volume then proves the stated proposition.
~~~~

**Evidence**

~~~~text
Take \(A=I\) on \(\mathbb R^2\). Then \(E\) is the Euclidean unit disk and has area \(\pi\), while the printed right side is one.
~~~~

**Scope**  
What still holds: Proposition1.2 itself, its normalized ratio, and the later Gram identity remain true.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names 4 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EC183\_NICO\_02

## PDE9-S9_EC183_NICO_02

**Documented** · missing normalization factor

Proposition1.2 proof, p4, last sentence

*Version*  
05 · 2026

**Reading or claim**

~~~~text
The displayed ellipsoid volume is asserted to be \(\operatorname{Vol}_n(E)=\mu_1\cdots\mu_n\).
~~~~

**Correction or proposal**

~~~~text
Use \(\operatorname{Vol}_n(E)=\mu_1\cdots\mu_n\operatorname{Vol}_n(B_1^n)\). Division by the unit-ball volume then proves the stated proposition.
~~~~

**Evidence**

~~~~text
Take \(A=I\) on \(\mathbb R^2\). Then \(E\) is the Euclidean unit disk and has area \(\pi\), while the printed right side is one.
~~~~

**Scope**  
What still holds: Proposition1.2 itself, its normalized ratio, and the later Gram identity remain true.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names 4 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EC183\_NICO\_02

## PDE10-S9_EC183_NICO_04

**Documented** · fiber-index misprint

Theorem2.1 proof, p6, definition of rho\_F in the second display

*Version*  
05 · 2026

**Reading or claim**

~~~~text
The fiber Gram list begins at \(\partial_{x_{k+1}}\) and ends at \(\partial_{x_{n+k}}\), whereas the fiber density uses \(dx^{n+1}\cdots dx^{n+k}\).
~~~~

**Correction or proposal**

~~~~text
Use \(\rho_F=\sqrt{G_X(\partial_{x_{n+1}},\ldots,\partial_{x_{n+k}})}\).
~~~~

**Evidence**

~~~~text
The local map is \((x^1,\ldots,x^{n+k})\mapsto(x^1,\ldots,x^n)\), so the kernel has basis \(\partial_{x_{n+1}},\ldots,\partial_{x_{n+k}}\). For \(n=1,k=2\), the printed Gram list has only \(\partial_{x_3}\), omitting \(\partial_{x_2}\).
~~~~

**Scope**

~~~~text
What still holds: The identity \(J_F=\rho_Y\rho_F/\rho_X\), and Theorem2.1, follow from Lemma1.3 with the corrected fiber basis.
~~~~

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names 4 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EC183\_NICO\_04

## PDE9-S9_EC183_NICO_04

**Documented** · fiber-index misprint

Theorem2.1 proof, p6, definition of rho\_F in the second display

*Version*  
05 · 2026

**Reading or claim**

~~~~text
The fiber Gram list begins at \(\partial_{x_{k+1}}\) and ends at \(\partial_{x_{n+k}}\), whereas the fiber density uses \(dx^{n+1}\cdots dx^{n+k}\).
~~~~

**Correction or proposal**

~~~~text
Use \(\rho_F=\sqrt{G_X(\partial_{x_{n+1}},\ldots,\partial_{x_{n+k}})}\).
~~~~

**Evidence**

~~~~text
The local map is \((x^1,\ldots,x^{n+k})\mapsto(x^1,\ldots,x^n)\), so the kernel has basis \(\partial_{x_{n+1}},\ldots,\partial_{x_{n+k}}\). For \(n=1,k=2\), the printed Gram list has only \(\partial_{x_3}\), omitting \(\partial_{x_2}\).
~~~~

**Scope**

~~~~text
What still holds: The identity \(J_F=\rho_Y\rho_F/\rho_X\), and Theorem2.1, follow from Lemma1.3 with the corrected fiber basis.
~~~~

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names 4 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EC183\_NICO\_04

## PDE10-S9_EC183_NICO_03

**Documented** · domain-symbol misprint

Theorem2.1 statement, p5, rank hypothesis

*Version*  
05 · 2026

**Reading or claim**

~~~~text
The rank condition quantifies over \(p\in M\), although the map is \(F:X\to Y\) and no \(M\) is defined.
~~~~

**Correction or proposal**

~~~~text
Replace \(p\in M\) by \(p\in X\).
~~~~

**Evidence**

~~~~text
The differential in the same sentence has domain \(T_pX\); the surrounding setup names \(X,Y\).
~~~~

**Scope**  
What still holds: The coarea theorem is unchanged after this symbol repair.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EC183\_NICO\_03

## PDE9-S9_EC183_NICO_03

**Documented** · domain-symbol misprint

Theorem2.1 statement, p5, rank hypothesis

*Version*  
05 · 2026

**Reading or claim**

~~~~text
The rank condition quantifies over \(p\in M\), although the map is \(F:X\to Y\) and no \(M\) is defined.
~~~~

**Correction or proposal**

~~~~text
Replace \(p\in M\) by \(p\in X\).
~~~~

**Evidence**

~~~~text
The differential in the same sentence has domain \(T_pX\); the surrounding setup names \(X,Y\).
~~~~

**Scope**  
What still holds: The coarea theorem is unchanged after this symbol repair.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EC183\_NICO\_03
