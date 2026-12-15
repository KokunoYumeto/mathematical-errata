# The co-area formula

Liviu I. Nicolaescu

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

6 documented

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
