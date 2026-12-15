# Hörmander, L. (2003). The analysis of linear partial differential operators I (2nd ed., 1990; reprint).

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## PDE10-S9_EI189_HORM_01

**Documented** · incorrect height variable in a displayed proof bound

Printed p. 65 / physical p. 80, first line of the proof of Theorem 3.1.12.

*Version*  
05

**Reading or claim**

~~~~text
The proof prints \(|G(z)|\leq C^\prime\log(C^\prime/|z|)\) for the primitive supplied by the preceding boundary-value argument.
~~~~

**Correction or proposal**

~~~~text
On each retained compact real interval, use the height bound \(|G(z)|\leq C_K(1+|\log|\operatorname{Im}z||)\). The preceding primitive argument proves this form, and its local integrability is enough for the subsequent integration by parts.
~~~~

**Evidence**

~~~~text
The complete native page and actual image both show \(|z|\), not \(|\operatorname{Im}z|\). Choose a nonzero real \(a\) in the interval and \(f(z)=1/(z-a)\) on each side of the real axis. The theorem permits \(N=1\), since \(|f(z)|\leq|\operatorname{Im}z|^{-1}\). Any holomorphic first primitive on the upper side is \(\log(z-a)\) plus a constant. Along \(z=a+it\), its modulus is unbounded as \(t\downarrow0\), whereas the printed right side stays bounded because \(|a+it|\to|a|>0\). Thus the printed bound cannot hold for this permitted example.
~~~~

**Scope**  
What still holds: Theorem 3.1.12 and the continuous-primitive boundary construction remain valid after the local height-variable correction. The EI189 transpose estimate does not depend on the misprinted modulus.

**Attribution**  
The author verified the passage after reviewer feedback; two independent discoveries are not claimed. No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names 4 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EI189\_HORM\_01

## PDE9-S9_EI189_HORM_01

**Documented** · incorrect height variable in a displayed proof bound

Printed p. 65 / physical p. 80, first line of the proof of Theorem 3.1.12.

*Version*  
05

**Reading or claim**

~~~~text
The proof prints \(|G(z)|\leq C^\prime\log(C^\prime/|z|)\) for the primitive supplied by the preceding boundary-value argument.
~~~~

**Correction or proposal**

~~~~text
On each retained compact real interval, use the height bound \(|G(z)|\leq C_K(1+|\log|\operatorname{Im}z||)\). The preceding primitive argument proves this form, and its local integrability is enough for the subsequent integration by parts.
~~~~

**Evidence**

~~~~text
The complete native page and actual image both show \(|z|\), not \(|\operatorname{Im}z|\). Choose a nonzero real \(a\) in the interval and \(f(z)=1/(z-a)\) on each side of the real axis. The theorem permits \(N=1\), since \(|f(z)|\leq|\operatorname{Im}z|^{-1}\). Any holomorphic first primitive on the upper side is \(\log(z-a)\) plus a constant. Along \(z=a+it\), its modulus is unbounded as \(t\downarrow0\), whereas the printed right side stays bounded because \(|a+it|\to|a|>0\). Thus the printed bound cannot hold for this permitted example.
~~~~

**Scope**  
What still holds: Theorem 3.1.12 and the continuous-primitive boundary construction remain valid after the local height-variable correction. The EI189 transpose estimate does not depend on the misprinted modulus.

**Attribution**  
The author verified the passage after reviewer feedback; two independent discoveries are not claimed. No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names 4 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EI189\_HORM\_01
