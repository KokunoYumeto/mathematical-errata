# Immersions associated with holomorphic germs

Andr\\'as N\\'emethi and Gerg\\Ho Pint\\'er

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## S6-IVE07

**Documented** · remark: Local corrections in the complex Smale calculation

Remark 4.2.4, p. 523, and \\S10.2, pp. 538–539

*Version*  
Commentarii Mathematici Helvetici, 90(3):513–541, 2015; doi:10.4171/CMH/363; URL https://ems.press/content/serial-article-files/43391?nt=1

**Reading or claim**

~~~~text
Remark~4.2.4 of NemethiPinter2015Root (p. 523) defines $u:S^3\to U(2)$ and the column projection $p:U(2)\to S^3$, but prints $\deg(u\circ p)=1$. The correctly typed assertion is $\deg(p\circ u)=1$. For the first column $p\circ u$ is $(z,w)\mapsto(z,w)$; for the second it is $(z,w)\mapsto(-\overline w,\overline z)$, whose real determinant is positive. Both maps have degree one. The realification calculation in Proposition~4.2.3 on the same page remains unchanged. In \S10.2, p.~538, put \(\Phi_\varepsilon(s,t)=(s(s-\varepsilon),t(t-\varepsilon),st)\), with \(\varepsilon>0\) sufficiently small. Its derivative columns have cross product \[ \partial_s\Phi_\varepsilon\times\partial_t\Phi_\varepsilon =\bigl(-t(2t-\varepsilon),-s(2s-\varepsilon), (2s-\varepsilon)(2t-\varepsilon)\bigr). \] The first entry of the printed conjugate cross product lacks its minus sign. To retain the positive push used subsequently, take the negative of the correct conjugate cross product: \[ \widetilde N= \bigl(\overline t(2\overline t-\varepsilon), \overline s(2\overline s-\varepsilon), -(2\overline s-\varepsilon)(2\overline t-\varepsilon)\bigr). \] It is a Hermitian normal field away from the three crosscaps. On the paired points \((0,t)\) and \((0,\varepsilon-t)\), its sum is exactly \(((2\overline t-\varepsilon)^2,0,0)\), the positive field used in the rest of the source calculation. Thus the membrane on p.~539 stays \[ H=\{(4\overline z+\varepsilon^2,z, i\sqrt{1-|z|^2}): |z|\le1\}. \] At an intersection with \(\Phi_\varepsilon(\mathbb C^2)\), the three printed equations would give \[ 3|z|^2=-1-z\varepsilon^2-a^2b\varepsilon -ab^2\varepsilon+ab\varepsilon^2 . \] With the source's bounds \(|a|<5\), \(|b|<2\), the error after \(-1\) has absolute value at most \(70\varepsilon+11\varepsilon^2<1\) for small \(\varepsilon\). Taking real parts excludes an intersection. The conclusion \(L=0\), and consequently the sign comparison in Theorem~9.1.6 used in statements of the paper, survive this repair. The independence of \(L\) from the nonzero normal field is explained in Remark~8.1.8, p.~532. The double-point equation on p.~538 also needs \(t+t'\) in place of its undefined \(y+y'\). Two model readers independently read the actual pp.~523 and 538--539 and checked the composition, realification, repaired normal field and membrane calculation, using GPT-6 Astra (OpenAI), ChatGPT Pro mode. One also read the nearest sign argument in \S\S8--10, pp.~531--539; the second reader's source scope is the three specified pages. No review of the entire article or human review is recorded.
~~~~

**Scope**  
Printed as remark 34.7 on p. 1934 of Paper IV (v2).

**Attribution**  
The note states its own check: Two model readers independently read the actual pp.~523 and 538--539 and checked the composition, realification, repaired normal field and membrane calculation, using GPT-6 Astra (OpenAI), ChatGPT Pro mode.

[Source](../../SOURCES.md#src-4a8b5a6a4383da) · IVE07 · [Original passage or record](https://github.com/KokunoYumeto/s6-complex-structure-workbench/blob/7b15214d0b649d1c3dea5de25d8b7196c4f86144/papers/IV/v2/S6_series_IV.pdf)
