# Hörmander, L. (2007). The analysis of linear partial differential operators III (1994 edition reprinted). Springer; Russian translation (1987), Mir.

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## PDE9-S9_FJ216_HIII_01

**Documented** · Wrong sign in the zero-index radial product formula

English printed p. 32 / physical p. 47, zero-index product formula after (17.4.5); Russian printed p. 51.

*Version*  
06

**Reading or claim**

~~~~text
For \(F_0(x)=f(|x|_g^2)\), the printed correction is \(-2(hu_0-2\langle x,\partial u_0\rangle)f^\prime\).
~~~~

**Correction or proposal**

~~~~text
The correction is \(+2(hu_0-2\langle x,\partial u_0\rangle)f^\prime\).
~~~~

**Evidence**

~~~~text
Take \(n=1\), constant metric one, \(P=-\partial_x^2+\partial_x\), \(z=-1\), and \(u_0=1\). Then \(F_0=e^{-|x|}/2=f(x^2)\). On \(x>0\), \((P+1)F_0=-e^{-x}/2\) and \(h=x\). The printed correction \(-2xf^\prime(x^2)\) is \(+e^{-x}/2\), the opposite sign. Direct product differentiation gives the actual value. Reviewer check: Take dimension one, constant metric one, \(P=-\partial_x^2+\partial_x\), \(z=-1\), \(u_0=1\), and \(F_0=e^{-|x|}/2=f(x^2)\). On the positive half-line, \((P+1)F_0=-e^{-x}/2\). Here \(h=x\), so the printed correction \(-2xf^\prime(x^2)\) equals \(+e^{-x}/2\), while the repaired correction equals the actual value.
~~~~

**Scope**  
What still holds: The constant-coefficient family and its recurrences are unaffected. Setting the transport coefficient to zero gives the same equation, so this bounded sign error does not refute the subsequent parametrix construction.

**Attribution**  
No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 4 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FJ216\_HIII\_01
