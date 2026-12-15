# Brudnyi, A. (1999). Local inequalities for plurisubharmonic functions. Annals of Mathematics, 149, 511–533.

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented

## PDE9-S9_FP222_BRU_01

**Documented** · Infimum in place of the required supremum

Printed p. 517 / physical p. 7, final line of Lemma 2.3.

*Version*  
06

**Reading or claim**

~~~~text
From \(|m_i|\leq C\prime\prime\prime(r)\), the last line asserts \(\lim_i t(f_i)\geq-\inf_i|m_i|\).
~~~~

**Correction or proposal**

~~~~text
Use \(\lim_i t(f_i)\geq-\sup_i|m_i|\geq-C\prime\prime\prime(r)\).
~~~~

**Evidence**

~~~~text
The construction has \(t(f_i)=m_i=-|m_i|\). A uniform lower bound follows from \(-\sup_i|m_i|\), not from the negative infimum. To refute the printed intermediate claim, prepend the admissible constant function minus one half to any minimizing sequence for \(C(r)\). The sequence has the same limit, which is at most minus one because the constant minus one is also admissible, while \(-\inf_i|m_i|\) is at least minus one half.
~~~~

**Scope**  
What still holds: The finite uniform lower bound and the lemma remain valid.

**Attribution**  
No human-expert or formal-machine certification. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FP222\_BRU\_01

## PDE9-S9_FP222_BRU_02

**Documented** · Normalization factor replaced by its reciprocal

Printed p. 517 / physical p. 7, final normalization in the proof of Proposition 2.2; statement on printed p. 515.

*Version*  
06

**Reading or claim**

~~~~text
The proof shows \((\log(4r(f)/(3+r))/(2C(r)))h_f\in\mathcal L\) and defines this prefactor to be \(c_f\), although the proposition requires \(h_f/c_f\in\mathcal L\).
~~~~

**Correction or proposal**

~~~~text
Set \(c_f=A\). Its uniform upper bound follows from \(r(f)\leq(1+r)/2\), namely \(c_f\leq2C(r)/\log(2(1+r)/(3+r))<\infty\).
~~~~

**Evidence**

~~~~text
Put \(A=2C(r)/\log(4r(f)/(3+r))>0\). Outside the unit disk, \(h_f\) has logarithmic growth coefficient \(A\). Thus \(h_f/A\) has coefficient one, but the printed \(c_f=1/A\) makes \(h_f/c_f\) have coefficient \(A^2\). For \(r=1/2\), the admissible constant minus one gives \(C(r)\leq-1\), and \(5/8\leq r(f)\leq3/4\); hence \(A>1\), so the printed quotient violates the class’s upper logarithmic growth bound.
~~~~

**Scope**  
What still holds: The extension proposition remains true with the correct positive uniformly bounded normalization.

**Attribution**  
No human-expert or formal-machine certification. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FP222\_BRU\_02

## PDE9-S9_FP222_BRU_03

**Documented** · Missing subtraction of the outer supremum

Printed p. 521 / physical p. 11, proof of Proposition 2.5, the asserted membership of the smoothed function in the normalized class.

*Version*  
06

**Reading or claim**

~~~~text
The proof infers \(f_{1/k}\in\mathcal F_{r-1/k}\) from nonpositivity and its lower bound on the unit-ball supremum, although Definition 1.1 requires its outer supremum to equal zero.
~~~~

**Correction or proposal**

~~~~text
Subtract \(\sup_{B_c(0,r-1/k)}f_{1/k}\). This constant is nonpositive, the new unit-ball supremum is still at least minus one, and all differences of suprema in the final doubling estimate are unchanged.
~~~~

**Evidence**

~~~~text
For \(f(z)=(|z|^2-r^2)/(r^2-1)\), the original normalization gives outer supremum zero and unit-ball supremum minus one. Convolution with a normalized radial kernel of radius \(1/k\) adds a term of order \(k^{-2}\), while restricting the outer radius to \(r-1/k\) lowers its supremum by a term of order \(k^{-1}\). For large \(k\), that outer supremum is strictly negative, so the printed class membership fails.
~~~~

**Scope**  
What still holds: The normalized approximation step is restored; no counterexample to the doubling theorem is asserted.

**Attribution**  
No human-expert or formal-machine certification. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FP222\_BRU\_03
