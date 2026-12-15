# Dyatlov, S. (2026, December 1). Lecture notes for 18.155: Distributions, elliptic regularity, and applications to PDEs. Massachusetts Institute of Technology.

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

7 documented

## PDE10-S10_GI241_DYATLOV_TOPOLOGY_PRIME_02

**Documented** · Test-space versus dual-space prime in the seminorm convergence criterion

Printed and physical p. 120, convergence sentence immediately after seminorm display (11.5), compared with Definition 11.3 on the same page.

*Version*  
07

**Reading or claim**

~~~~text
Immediately after defining the Schwartz seminorms in (11.5), the text states that \(\varphi_j\to0\) in \(\mathcal S^{\prime}(\mathbb R^n)\) if and only if all the seminorms \(\|\varphi_j\|_{N,M}\) tend to zero.
~~~~

**Correction or proposal**

~~~~text
Remove the prime in that convergence sentence: \(\varphi_j\to0\) in \(\mathcal S(\mathbb R^n)\) if and only if \(\|\varphi_j\|_{N,M}\to0\) for all \(N,M\). The seminorm definition and subsequent Fr\'echet-space assertion remain unchanged.
~~~~

**Evidence**

~~~~text
The actual page visibly has a prime on \(\mathcal S^{\prime}\), whereas Definition 11.3 on the same page defines convergence in \(\mathcal S\) by these seminorms. For a nonzero \(\psi\in C_c^\infty(\mathbb R)\), set \(\varphi_j(x)=\psi(x-j)\). For every Schwartz test function \(\chi\), the pairing \(\int\psi(t)\chi(t+j)\,dt\) tends to zero, uniformly when \(\chi\) ranges over any bounded Schwartz family, by rapid decay on the fixed compact support of \(\psi\). Thus \(\varphi_j\to0\) even in the strong tempered-distribution topology, while \(\|\varphi_j\|_{0,0}=\|\psi\|_\infty>0\).
~~~~

**Scope**  
What still holds: Definition 11.3 correctly specifies the Schwartz test-space topology, and the displayed seminorms, diagonal-family reduction and Frechet-space assertion remain correct after removing the isolated prime. The counterexample distinguishes even strong tempered-distribution convergence. No conclusion is asserted about an uninspected edition.

**Attribution**  
These are bounded mathematical checks with explicit locator-led chronology, not human-expert or formal-machine certification. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_GI241\_DYATLOV\_TOPOLOGY\_PRIME\_02

## PDE10-S9_EK191_DY_01

**Documented** · mismatched test-function variable

Printed/physical p. 52, equation (4.14) in the proof of Theorem 4.16.

*Version*  
06

**Reading or claim**

~~~~text
The left side pairs \(\chi u_k\) with \(\varphi\), but the norm on the right is written with \(\psi\).
~~~~

**Correction or proposal**

~~~~text
Replace \(\|\psi\|_{C^N(U,K')}\) by \(\|\varphi\|_{C^N(U,K')}\) in (4.14).
~~~~

**Evidence**

~~~~text
The displayed quantifier is for all \(\varphi\in C_c^\infty(U)\), and no independent \(\psi\) appears in the argument. The very next application substitutes \(\chi\varphi\), confirming that the right-hand seminorm must refer to the same test. The actual source image verifies the printed letter.
~~~~

**Scope**  
What still holds: The uniform boundedness estimate and Theorem 4.16 remain valid with the corrected variable.

**Attribution**  
No human-expert or formal-machine verification. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EK191\_DY\_01

## PDE9-S9_EK191_DY_01

**Documented** · mismatched test-function variable

Printed/physical p. 52, equation (4.14) in the proof of Theorem 4.16.

*Version*  
06

**Reading or claim**

~~~~text
The left side pairs \(\chi u_k\) with \(\varphi\), but the norm on the right is written with \(\psi\).
~~~~

**Correction or proposal**

~~~~text
Replace \(\|\psi\|_{C^N(U,K')}\) by \(\|\varphi\|_{C^N(U,K')}\) in (4.14).
~~~~

**Evidence**

~~~~text
The displayed quantifier is for all \(\varphi\in C_c^\infty(U)\), and no independent \(\psi\) appears in the argument. The very next application substitutes \(\chi\varphi\), confirming that the right-hand seminorm must refer to the same test. The actual source image verifies the printed letter.
~~~~

**Scope**  
What still holds: The uniform boundedness estimate and Theorem 4.16 remain valid with the corrected variable.

**Attribution**  
No human-expert or formal-machine verification. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EK191\_DY\_01

## PDE10-S9_EK191_DY_02

**Documented** · mismatched angular-function variable

Printed/physical p. 59, step 2 of the proof of Theorem 5.6, last paragraph.

*Version*  
06

**Reading or claim**

~~~~text
The radial formula names \(g(\theta)\), but the following integrability clause names \(w\in L^1(\mathbb S^{n-1})\).
~~~~

**Correction or proposal**

~~~~text
Use \(g\in L^1(\mathbb S^{n-1})\) in that clause, consistently with the displayed radial factor.
~~~~

**Evidence**

~~~~text
The same sentence writes \(v(r\theta)=r^a g(\theta)\) and then introduces \(w\) for the angular integrability. No different angular object is needed or defined. The complete native page and actual image show the mismatch.
~~~~

**Scope**  
What still holds: The motivation and the complete distributional proof of Theorem 5.6 are unchanged.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EK191\_DY\_02

## PDE9-S9_EK191_DY_02

**Documented** · mismatched angular-function variable

Printed/physical p. 59, step 2 of the proof of Theorem 5.6, last paragraph.

*Version*  
06

**Reading or claim**

~~~~text
The radial formula names \(g(\theta)\), but the following integrability clause names \(w\in L^1(\mathbb S^{n-1})\).
~~~~

**Correction or proposal**

~~~~text
Use \(g\in L^1(\mathbb S^{n-1})\) in that clause, consistently with the displayed radial factor.
~~~~

**Evidence**

~~~~text
The same sentence writes \(v(r\theta)=r^a g(\theta)\) and then introduces \(w\) for the angular integrability. No different angular object is needed or defined. The complete native page and actual image show the mismatch.
~~~~

**Scope**  
What still holds: The motivation and the complete distributional proof of Theorem 5.6 are unchanged.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EK191\_DY\_02

## PDE10-S9_EK191_DY_03

**Documented** · mismatched distribution symbol

Printed/physical p. 61, prose immediately following equation (5.12).

*Version*  
06

**Reading or claim**

~~~~text
The prose refers to putting the pairing with \(u\) inside the integral, whereas equation (5.12) pairs with \(v\).
~~~~

**Correction or proposal**

~~~~text
Replace the distribution name \(u\) in that sentence by \(v\).
~~~~

**Evidence**

~~~~text
Both sides of (5.12) are explicitly pairings with \(v\), and the preceding paragraph invokes the continuity of \(v\) on the punctured-space test functions. The actual page image confirms the isolated use of \(u\) in the explanatory sentence.
~~~~

**Scope**  
What still holds: The integral identity, homogeneous extension, and theorem remain valid.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EK191\_DY\_03

## PDE9-S9_EK191_DY_03

**Documented** · mismatched distribution symbol

Printed/physical p. 61, prose immediately following equation (5.12).

*Version*  
06

**Reading or claim**

~~~~text
The prose refers to putting the pairing with \(u\) inside the integral, whereas equation (5.12) pairs with \(v\).
~~~~

**Correction or proposal**

~~~~text
Replace the distribution name \(u\) in that sentence by \(v\).
~~~~

**Evidence**

~~~~text
Both sides of (5.12) are explicitly pairings with \(v\), and the preceding paragraph invokes the continuity of \(v\) on the punctured-space test functions. The actual page image confirms the isolated use of \(u\) in the explanatory sentence.
~~~~

**Scope**  
What still holds: The integral identity, homogeneous extension, and theorem remain valid.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EK191\_DY\_03
