# Marco Gualtieri, MAT1300F: Vector fields

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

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
Check recorded: CHECK\_EVENTS.tsv src:gualtieri2016-pairing. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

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
Check recorded: CHECK\_EVENTS.tsv src:gualtieri2016-leibniz. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-24ab0b39c9048b) · src:gualtieri2016-leibniz
