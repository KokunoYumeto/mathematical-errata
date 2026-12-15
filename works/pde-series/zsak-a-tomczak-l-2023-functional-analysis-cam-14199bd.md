# Zsák, A., &amp; Tomczak, L. (2023). Functional analysis \[Cambridge Part III lecture notes; taught by A. Zsák, notes by L. Tomczak\]. https://math.berkeley.edu/~ltomczak/notes/Lent2023/FuncAna\_Notes.pdf

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## PDE10-S10_FP222_HB_BINDER_01

**Documented** · Wrong existential symbol in the Hahn–Banach extension statement

Printed/physical p.4, Theorem1.4(i), the existentially introduced symbol before membership in X star. Full supporting real/complex Hahn–Banach proof: Theorems1.1–1.2 and Corollary1.3, pp.2–3.

*Version*  
06

**Reading or claim**

~~~~text
Theorem 1.4(i) says that, given a subspace \(Y\) of a normed space \(X\) and \(g\in Y^*\), there exists \(X\in X^*\) such that \(f|_Y=g\) and \(\|f\|=\|g\|\).
~~~~

**Correction or proposal**

~~~~text
Replace the existentially introduced \(X\) by \(f\), obtaining \(f\in X^*\); keep the extension property and norm equality unchanged.
~~~~

**Evidence**

~~~~text
The displayed existential binder uses the already designated space symbol \(X\), while the following two properties use an unbound functional symbol \(f\). Replacing that one binder by \(f\) makes the statement well formed. The resulting mathematical assertion follows from Theorem 1.2 applied to \(p(x)=\|g\|\|x\|\): the extension satisfies \(|f(x)|\leq p(x)\), hence \(\|f\|\leq\|g\|\), and restriction to \(Y\) gives the reverse inequality. If \(g=0\), the zero extension suffices.
~~~~

**Scope**  
What still holds: The intended extension theorem, its norm equality and the following norming-functional conclusion remain valid. The preceding complete Hahn–Banach proof supplies the intended functional; none of the FP222 mathematical conclusions changes.

**Attribution**  
The bounded finding concerns a typographical binder, not a counterexample to the intended theorem. No human-expert or formal-machine certification is claimed. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_FP222\_HB\_BINDER\_01
