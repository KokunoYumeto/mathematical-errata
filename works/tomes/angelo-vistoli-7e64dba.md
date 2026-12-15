# Angelo Vistoli

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## TT-C7-SF-VISTOLI-V2-CECH-SIGN

**Documented** · A local sign error from reversed arguments, after the convention has already been fixed.

arXiv:alg-geom/9703008v2, proof Theorem2.5(b), last sentence p7 before Lemma2.10

*Version*  
Fourth draft, arXiv:alg-geom/9703008v2, 12 April 1999

**Reading or claim**

~~~~text
After choosing the modified local lifts with the prescribed differences, the last sentence writes \(\widetilde\nu_{\alpha\beta}=\nu(\widetilde X'_\beta,\widetilde X'_\alpha)\), reversing the preceding order.
~~~~

**Correction or proposal**

~~~~text
In the final sentence use
\[
 \widetilde\nu_{\alpha\beta}
 =\nu(\widetilde X'_\alpha,\widetilde X'_\beta).
\]
Keep the earlier definition of \(\nu\), the chosen \(\nu_\alpha\),
and the displayed coboundary formula. Proposition~2.8(d) then realizes
every desired cohomologous cocycle exactly.
~~~~

**Evidence**

~~~~text
The source defines
\[
 \nu(X'_1,X'_2)(f)=[f'_1-f'_2],\quad
 \nu_{\alpha\beta}=\nu(X'_\alpha,X'_\beta),\quad
 \nu_\alpha=\nu(\widetilde X'_\alpha,X'_\alpha).
\]
Proposition~2.8(b)--(c) therefore gives the exact identity
\[
 \begin{aligned}
 \nu(\widetilde X'_\alpha,\widetilde X'_\beta)
 &=\nu(\widetilde X'_\alpha,X'_\alpha)
   +\nu(X'_\alpha,X'_\beta)
   +\nu(X'_\beta,\widetilde X'_\beta)\\
 &=\nu_{\alpha\beta}+\nu_\alpha-\nu_\beta.
 \end{aligned}
\]
The source displays this formula correctly before its last sentence.

For a minimal check take \(k=\mathbf F_3\),
\(A'=k[\varepsilon]/(\varepsilon^2)\), \(M'=\operatorname{Spec}A'[x]\),
and \(X=V(x)\) over \(k\). Use two indexed copies of the same affine
open, with both original lifts \(V(x)\), and choose
\[
 \widetilde X'_\alpha=V(x+\varepsilon),\qquad
 \widetilde X'_\beta=V(x).
\]
These are flat lifts. On the conormal generator \(x\),
\[
 \nu_{\alpha\beta}=0,\quad \nu_\alpha=\varepsilon,\quad\nu_\beta=0,
 \quad
 \nu(\widetilde X'_\alpha,\widetilde X'_\beta)=\varepsilon.
\]
The printed reversed pair gives \(-\varepsilon\ne\varepsilon\). Earlier notice: The exact version and its surrounding proof were inspected. No exhaustive earlier-notice search or claim about a later correction was made, and no priority is claimed.
~~~~

**Scope**  
What still holds: Lemma~2.10 and the embedded-obstruction existence criterion follow with the corrected order. The example has global lifts and supplies no counterexample to Theorem~2.5. Reversing the global sign convention is unnecessary and would alter definitions that are already consistent.

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-809024026f5d50) · C7-SF-VISTOLI-V2-CECH-SIGN
