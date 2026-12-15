# Dyatlov, S. (2026). Lecture notes for 18.155: Distributions, elliptic regularity, and applications to PDEs (December 1, 2026). Massachusetts Institute of Technology.

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## PDE10-S10_FF212_DYA_01

**Documented** · zero-extension regularity slip

Printed 24; physical 24.

*Version*  
06

**Reading or claim**

~~~~text
In the proof of Theorem 1.18, a general \(h\in C_c^1(U)\) is said to extend by zero to \(C_c^\infty(\mathbb R^n)\).
~~~~

**Correction or proposal**

~~~~text
Replace \(C_c^\infty(\mathbb R^n)\) at that step by \(C_c^1(\mathbb R^n)\).
~~~~

**Evidence**

~~~~text
Zero extension preserves \(C_c^1\) because the support stays away from the boundary, but it does not improve regularity. For example, a smooth cutoff times \(|x|^{3/2}\) near zero is \(C^1\) and is not \(C^2\). The Fubini argument requires only \(C_c^1\). Reviewer check: For \(U=(-2,2)\), choose a smooth compact cutoff \(\chi\) equal to one near zero and put \(h(x)=\chi(x)|x|^{3/2}\). This is in \(C_c^1(U)\) and is not twice differentiable at zero. Zero extension leaves its interior behavior unchanged, so cannot make it smooth.
~~~~

**Scope**  
What still holds: Theorem 1.18 and the adjacent injectivity theorem remain valid; no change to the target reciprocal argument is needed.

**Attribution**  
The six bounded source slips do not refute the selected target results. No human-expert or formal-machine certification is recorded. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_FF212\_DYA\_01

## PDE10-S10_FF212_DYA_02

**Documented** · coordinate dimension slip

Printed 24; physical 24.

*Version*  
06

**Reading or claim**

~~~~text
The proof of Theorem 1.18 writes \(x=(x_1,x^{\prime})\) with \(x^{\prime}\in\mathbb R^n\).
~~~~

**Correction or proposal**

~~~~text
Write \(x^{\prime}\in\mathbb R^{n-1}\).
~~~~

**Evidence**

~~~~text
The vector \(x\) is in \(\mathbb R^n\), so after separating its first coordinate the remaining vector has \(n-1\) coordinates. The next displayed Fubini integral already integrates \(x^{\prime}\) over \(\mathbb R^{n-1}\). Reviewer check: The original variable \(x\) has \(n\) coordinates. Removing \(x_1\) leaves \(n-1\), and the immediately following Fubini integral correctly integrates the outer variable over \(\mathbb R^{n-1}\).
~~~~

**Scope**  
What still holds: The Fubini calculation in the displayed formula is already dimensionally correct.

**Attribution**  
The six bounded source slips do not refute the selected target results. No human-expert or formal-machine certification is recorded. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_FF212\_DYA\_02
