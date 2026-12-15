# Elementary Properties of Power Series Fields over Finite Fields

Franz-Viktor Kuhlmann

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## RES-KUP1

**Documented** · false as stated

Definitions of \\(\\mathrm{pd}\\) and \\(\\mathrm{PD}\\), p.~6 in both versions. In 2001 see \\(v(0)\\) on p.~2, Lemma 4 on p.~6 and Lemma 16 on pp.~11--12. In 1998 see pp.~1 and 6 and Lemma 15 on p.~12.

*Version*  
Author text of 28 March 2001 and arXiv:math/9807186v1, 1 July 1998. Journal wording unchecked.

**Reading or claim**

~~~~text
For \(K^p\)-valuation independent \(c_0=1,c_1,\ldots,c_m\) in a valued field of characteristic \(p>0\), the lemma asserts \(\mathrm{PD}(\wp(X),c_1X^p,\ldots,c_mX^p)\), where \(\wp(X)=X^p-X\). For every tuple, writing \(s=\sum f_i(x_i)\), a replacement \(s^{\prime}=\sum f_i(y_i)\) must satisfy \(v(s-s^{\prime})>v(s)\) and \(v(s^{\prime})=\min_i v(f_i(y_i))\).
~~~~

**Correction or proposal**

~~~~text
Impose strict improvement only for \(s\ne0\) and represent zero by all zeros. For nonzero \(s\) already of minimum component valuation retain its tuple. Otherwise write \(s=A-x_0\) with \(A=\sum c_i x_i^p\). Valuation independence gives \(v(A)=\min v(c_i x_i^p)\). If \(v(x_0)>v(A)\), then \(s\) already has the minimum component valuation. Thus \(v(x_0)\le v(A)\le p v(x_0)\), so each term has nonnegative valuation and \(v(s)>0\). Take \(y_0=-s\) and other entries zero. The error has valuation \(p v(s)>v(s)\), with a single active term. This proves the intended model case, including the special case of Lemma 4. No further downstream result is needed here.
~~~~

**Evidence**

~~~~text
At \(x_i=0\) for all \(i\), additivity gives \(s=0\), so the strict inequality requires \(v(-s^{\prime})>\infty\). Even \(s^{\prime}=0\) fails. More generally the obstruction applies to every zero sum, including exact cancellation of nonzero terms.
~~~~

**Scope**  
Used in the resolution argument · prop:c6-flat-rank

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · KUP1
