# Gérard, P. (2017, December 7). Distributions and partial differential equations (Fall 2016, version2.06) \[Lecture notes\]. Université Paris-Sud.

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## PDE10-S10_GB234_GERARD_TAYLOR_REMAINDER_04

**Documented** · Incorrect Taylor-remainder orders and associated estimate

Proposition2.3.19 proof, printed p.61 / physical p.62, first-order Taylor remainder and following bound; parameter dimension in the proposition on printed p.60

*Version*  
03

**Reading or claim**

~~~~text
The first-order Taylor remainder is printed as \[r(x,z_0,h)=2\sum_{|\alpha|\le2}\frac{h^\alpha}{\alpha!}\int_0^1(1-t)\partial_z^\alpha\varphi(x,z_0+th)\,dt,\] and the following displayed bound uses this signed expression to claim an \(O(|h|^2)\) estimate with a supremum over \(K\times\overline B(0,1)\).
~~~~

**Correction or proposal**

~~~~text
Choose \(\delta>0\) with \(\overline B(z_0,\delta)\subset Z\) and \(|h|<\delta\). Use \[r(x,z_0,h)=2\sum_{|\alpha|=2}\frac{h^\alpha}{\alpha!}\int_0^1(1-t)\partial_z^\alpha\varphi(x,z_0+th)\,dt.\] For every \(\beta\), the triangle inequality gives \[\sup_x|\partial_x^\beta r|\le C_p|h|^2\sum_{|\alpha|=2}\sup_{K\times\overline B(z_0,\delta)}|\partial_x^\beta\partial_z^\alpha\varphi|.\] The finite-order continuity estimate for \(T\) then gives the claimed quadratic paired remainder. The parameter dimension is \(p\) throughout, as in the proposition, so the two occurrences of \(q\) in the proof are replaced by \(p\). Proposition2.3.19 and its differentiation conclusion are unchanged.
~~~~

**Evidence**

~~~~text
Choose \(\varphi(x,z)=a(x)b(z)\) with \(a\in C_c^\infty(\Omega)\), \(a\ne0\), and \(b\in C_c^\infty(Z)\) equal to \(1\) near \(z_0\). For small \(h\) the true first-order remainder is zero, whereas the printed \(\alpha=0\) term gives \(r=a\); in particular it need not vanish at \(h=0\). The terms of orders zero and one therefore cannot be included in a quadratic remainder. Even after removing them, an absolute value cannot be bounded by a signed sum without absolute values. For arbitrary \(z_0\in Z\), the evaluation segment also lies near \(z_0\), not necessarily in \(B(0,1)\).
~~~~

**Scope**  
What still holds: Proposition2.3.19 and differentiation under the distribution pairing remain valid. One corrected quadratic-remainder calculation repairs this bounded proof paragraph.

**Attribution**  
No human expert or formal-machine certification is claimed. Both independently tested the printed remainder on a compactly supported product whose parameter factor is locally constant. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_GB234\_GERARD\_TAYLOR\_REMAINDER\_04
