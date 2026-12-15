# Oded Goldreich, On the Cook-Mertz Tree Evaluation procedure, ECCC TR24-109 revision 2

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented

## AIR-f137-unity

**Documented** · Implicit distinctness and normalization

Equation (3) p. 3, first paragraph p. 6

*Version*  
Oded Goldreich, On the Cook-Mertz Tree Evaluation procedure, ECCC TR24-109 revision 2

**Reading or claim**

~~~~text
Use of an \(m\)-th root in averaging, referred to as all coefficients one.
~~~~

**Correction or proposal**

~~~~text
Require order \(m\), implicit for \(m\) distinct points. The geometric sum then kills positive exponents up to \(2\ell<m\). For the interpolated value divide by \(m\), as Algorithm 1 does.
~~~~

**Evidence**

~~~~text
For \(\ell=1,m=4,\omega=1\) in \(\mathbb F_5\), take \(p(z_1,z_2)=z_1,r=(1,0),s=(0,0)\). The sum is \(4\), the right side zero.
~~~~

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f137:unity

## AIR-f137-letters

**Documented** · Rounding qualification

Paragraph before Theorem 3 and footnote 6, p. 6

*Version*  
Oded Goldreich, On the Cook-Mertz Tree Evaluation procedure, ECCC TR24-109 revision 2

**Reading or claim**

~~~~text
The relation \(k^k=2^\ell\), or an alphabet of size \(2^{\ell/k}\), is treated as exact.
~~~~

**Correction or proposal**

~~~~text
Use \(b=\max(1,\lfloor\log_2\ell\rfloor)\), \(u=\lceil\ell/b\rceil\) symbols of \(b\) bits each and zero padding. The degree \(2u(2^b-1)\) remains polynomial.
~~~~

**Evidence**

~~~~text
One would need \(k=2^j\) and \(\ell=j2^j\), impossible for odd positive \(\ell\). An arbitrary \(k\) also need not divide \(\ell\).
~~~~

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f137:letters

## AIR-f137-spell

**Documented** · Typographical

p. 3 above (3), p. 4 recursive algorithm and p. 6 interpolation paragraph

*Version*  
Oded Goldreich, On the Cook-Mertz Tree Evaluation procedure, ECCC TR24-109 revision 2

**Reading or claim**

~~~~text
Three words read “chance”, “abount” and “captuted”.
~~~~

**Correction or proposal**

~~~~text
Read “change”, “amount” and “captured”. No mathematical effect.
~~~~

**Evidence**

~~~~text
The context concerns changing coefficients, an amount of memory and a fact captured by (2).
~~~~

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f137:spell
