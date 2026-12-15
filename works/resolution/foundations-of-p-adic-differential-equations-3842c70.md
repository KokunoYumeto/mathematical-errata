# Foundations of \\(p\\)-adic differential equations

Kiran S. Kedlaya

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## RES-KDM1

**Documented** · missing hypothesis

Definition~3.1.2 and Proposition~3.1.3(b), pp.~29--30, also the first proof line for (a).

*Version*  
MIT 18.787, compiledv1, PDF dated 12 November 2007

**Reading or claim**

~~~~text
For a multiplicative nonarchimedean seminorm, the width is the difference of the last and first indices maximizing \(|P_i|\rho^i\). The proposition makes widths additive for all polynomials \(P,Q\).
~~~~

**Correction or proposal**

~~~~text
Use the finite width formula and its extremal-index proof on polynomials of positive Gauss seminorm. Multiplicativity in (a) holds without the restriction, by submultiplicativity when one factor has zero seminorm. One can instead assign width \(+\infty\) when the seminorm vanishes.
~~~~

**Evidence**

~~~~text
At \(P=0\) every index maximizes. With zero coefficients omitted there are no eligible indices. Even a nonzero polynomial may have seminorm zero, for example \(P=u\) over \(\mathbf F_p[u]\) with the seminorm induced by evaluation at zero and the trivial absolute value. Assigning a finite width to zero cannot give additivity, since \(0\cdot(1+T)=0\) and the width of \(1+T\) at \(\rho=1\) is one.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-flow-residue-series

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · KDM1
