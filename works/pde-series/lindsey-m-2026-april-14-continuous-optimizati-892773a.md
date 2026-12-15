# Lindsey, M. (2026, April 14). Continuous optimization \[Lecture notes\]. https://quantumtative.github.io/optimization.pdf

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## PDE10-S10_FT226_LINDSEY_REFLECTED_SECANT_03

**Documented** · Both reflected secant denominators have reversed signs

Printed/physical p. 13, Lemma 2.17 proof, final reflected display immediately before the sentence multiplying both sides by minus one.

*Version*  
06

**Reading or claim**

~~~~text
After applying the first secant inequality to \(g(t)=f(-t)\) at \(u=-z<v=-y<w=-x\), the proof prints \(\frac{f(y)-f(z)}{y-z}\leq\frac{f(x)-f(z)}{x-z}\) and then instructs multiplication by \(-1\).
~~~~

**Correction or proposal**

~~~~text
Replace the final reflected display by \(\frac{f(y)-f(z)}{z-y}\leq\frac{f(x)-f(z)}{z-x}\). Multiplication by \(-1\) now gives \(\frac{f(z)-f(y)}{z-y}\geq\frac{f(z)-f(x)}{z-x}\), exactly the claimed second secant inequality.
~~~~

**Evidence**

~~~~text
For the convex function \(f(t)=t^2\) and \(x=0<y=1<z=2\), the printed final display reads \(3\leq2\), which is false. In the preceding correct reflected inequality, \(v-u=z-y>0\) and \(w-u=z-x>0\). Thus substitution gives denominators \(z-y\) and \(z-x\); the printed denominator reversals negate both sides without reversing the inequality. The lemma statement and its first-half proof remain correct.
~~~~

**Scope**  
What still holds: Lemma 2.17 remains valid. The complete first-half proof used for MA 046Q is unaffected; only the auxiliary reflected display needs repair.

**Attribution**  
The reviewer independently noticed the reflected-display sign error while reading the complete relevant lemma as a source lead, with no defect diagnosis supplied. Both exact observations agree. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_FT226\_LINDSEY\_REFLECTED\_SECANT\_03
