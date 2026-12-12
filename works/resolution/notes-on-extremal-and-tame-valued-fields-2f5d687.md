# Notes on extremal and tame valued fields

Franz-Viktor Kuhlmann (2014), Sylvy Anscombe and Franz-Viktor Kuhlmann (2016)

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented

## RES-AK4

**Documented** · misprint

Proposition 3.2, proof, p.~7 in 2014, p.~10 in 2016, equality after applying the valuation.

*Version*  
Author text dated 15 May 2014 and arXiv:1407.3759v2, 11 July 2016

**Reading or claim**

~~~~text
Immediately after identifying \(f(B_\beta(b)^n)=g(B_\alpha(a)^n)\), the right side of the valuation identity is written \(vg(B_\alpha(a))^n\).
~~~~

**Correction or proposal**

~~~~text
Read \(vg(B_\alpha(a)^n)\). The preceding equality of images proves the corrected identity and Proposition 3.2 is unchanged.
~~~~

**Evidence**

~~~~text
The exponent now lies outside the argument of \(g\). For \(n=2\) and \(g(Y_1,Y_2)=Y_1+Y_2\), the displayed argument supplies just one ball instead of pairs.
~~~~

**Scope**  
Used in the resolution argument · prop:c6-flat-range

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · AK4

## RES-AK1

**Documented** · gap in a proof

Theorem 3.4, proof, p.~8 after (5) in 2014, p.~11 after (4) in 2016.

*Version*  
Author text dated 15 May 2014 and arXiv:1407.3759v2, 11 July 2016

**Reading or claim**

~~~~text
For an extremal field of positive characteristic and finite \(p\)-degree, choose \(g_i\) of common degree \(q=p^\nu\) with leading coefficients \(b_i\) valuation independent over \(K^q\). Put \(H=c+\sum_i g_i\). The proof infers \(vH(a)<\min_i(vb_i+q\alpha)\le vH(a^\prime)\) whenever some \(va_i<\alpha\) and all \(va_i^\prime\ge\alpha\).
~~~~

**Correction or proposal**

~~~~text
Theorem 3.4 stands. Handle a constant image or trivial valuation directly. With the stated threshold \(\alpha\) and the corrected one-variable estimates take \(\beta<\alpha\) so that \(\max_i vb_i+q\beta<L=\min_i vb_i+q\alpha\). For \(q=1\) still choose \(\alpha<0\) with \(vb_i+\alpha<vc\). Outside \(B_\beta(0)^m\) the least top valuation is below \(L\). Coordinates of valuation at least \(\alpha\) contribute at least \(L\), while at the others all lower terms have valuation strictly above their own top term. Independence gives \(vH(a)<L<vc=vH(0)\). The maximum therefore exists by extremality on \(B_\beta(0)^m\), without comparing all pairs. Equality of the full image sets passes the result to the original polynomial.
~~~~

**Evidence**

~~~~text
Take the extremal field \(K=\mathbf F_p((t))\), \(vt=1\), with \([K:K^p]=p\) by grouping exponents. Its valuation ring is compact, giving extremality. Take \(c=1\), \(g_1=X^p\), \(g_2=t^{p+1}X^p\). The leading values are distinct modulo \(p\), so the required independence holds. The threshold \(\alpha=-p-2\) satisfies all displayed restrictions. For \(a=(0,t^{\alpha-1})\) and \(a^\prime=(t^\alpha,0)\) we get \(vH(a)=p\alpha+1>p\alpha=vH(a^\prime)\). Independence alone does not bound the spread of the leading values.
~~~~

**Scope**  
Used in the resolution argument · prop:c6-flat-range

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode), OpenAI GPT-6.3 Astra at reasoning effort max.

[Source](../../SOURCES.md#src-57ce984312b429) · AK1

## RES-AK2

**Documented** · misprint

Theorem 3.4, proof, pp.~8--9 in 2014, p.~11 in 2016, from the choice of the two tuples through the conclusion.

*Version*  
Author text dated 15 May 2014 and arXiv:1407.3759v2, 11 July 2016

**Reading or claim**

~~~~text
After replacing the image of an \(n\)-variable polynomial \(h\) by \(c+\sum_{i=1}^m g_i(K)\), the proof takes \(m\)-tuples in powers with exponent \(n\) and evaluates \(h\) on those tuples.
~~~~

**Correction or proposal**

~~~~text
Use \(H(Y)=c+\sum_{i=1}^m g_i(Y_i)\) on \(K^m\) throughout the comparison. Return to \(h\) by \(H(K^m)=h(K^n)\) after taking the maximum, as in AK1. This preserves Theorem 3.4.
~~~~

**Evidence**

~~~~text
Proposition 3.3 only identifies the image sets. For example over \(\mathbf F_p((t))\), the additive polynomial \(X_1+X_2\) has the same image as \(g_1(X)=X\), with \(n=2\) and \(m=1\). A single coordinate is not an input to the original two-variable polynomial.
~~~~

**Scope**  
Used in the resolution argument · prop:c6-flat-range

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · AK2
