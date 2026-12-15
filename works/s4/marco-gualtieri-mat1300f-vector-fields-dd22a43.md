# Marco Gualtieri, MAT1300F: Vector fields

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented

## S4-src-gualtieri2016-pairing

**Documented** · composition-order misprint

Footnote4, p.45

*Version*  
Same author2016 PDF

**Reading or claim**

~~~~text
For \(f:A\to B,g:A\to C\), the pairing means \(\Delta\circ(f\times g)\), where \(\Delta:A\to A\times A\).
~~~~

**Correction or proposal**

~~~~text
Use \((f,g)=(f\times g)\circ\Delta\).
~~~~

**Evidence**

~~~~text
The stated order has incompatible domains/codomains; \(f\times g:A\times A\to B\times C\).
~~~~

**Scope**  
What still holds: The flow identity in Lemma4.13 has the required meaning with this pairing.

**Attribution**  
The record points to check records of the run that this catalogue does not reproduce. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-24ab0b39c9048b) · src:gualtieri2016-pairing

## S4-src-gualtieri2016-leibniz

**Documented** · sign misprint

Theorem4.4 proof, p.42, display after Applying D

*Version*  
Author2016 part8 PDF SHA2569ff2fa6c1124adb2b1a3ed4f17d0be0e543efe368a5e08f75cd58e3d3bdc40f9

**Reading or claim**

~~~~text
\(Df(z)=\sum_i(Dx^i)g_i(z)-\sum_i(x^i(z)-x^i(y))Dg_i(z)\).
~~~~

**Correction or proposal**

~~~~text
Replace minus by plus, as the Leibniz rule requires.
~~~~

**Evidence**

~~~~text
For \(D=d/dx,f=x^2,y=0,g=x\), the displayed right side is zero but \(Df=2x\).
~~~~

**Scope**  
What still holds: At the subsequent evaluation at the base point the whole second sum vanishes. The conclusion of this proof step is unchanged.

**Attribution**  
The record points to check records of the run that this catalogue does not reproduce. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-24ab0b39c9048b) · src:gualtieri2016-leibniz

## S4-src-gualtieri2016-commutator

**Documented** · missing factor

§4.3 first paragraph, p.44

*Version*  
Same author2016 PDF

**Reading or claim**

~~~~text
The second derivative of \(\phi_t\psi_t\phi_t^{-1}\psi_t^{-1}\) is \([D_1,D_2]\).
~~~~

**Correction or proposal**

~~~~text
The coefficient of \(t^2\) is \([D_1,D_2]\); the second derivative is \(2[D_1,D_2]\).
~~~~

**Evidence**

~~~~text
On \(\mathbb R[x,y]\), \(\phi_t f=f(x+t,y)\), \(\psi_t f=f(x,y+tx)\); the commutator sends \(y\) to \(y+t^2\), while \([\partial_x,x\partial_y]y=1\).
~~~~

**Scope**  
What still holds: The interpretation of the Lie bracket as the leading commutator term remains valid; no global theorem is refuted.

**Attribution**  
The record points to check records of the run that this catalogue does not reproduce. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-24ab0b39c9048b) · src:gualtieri2016-commutator
