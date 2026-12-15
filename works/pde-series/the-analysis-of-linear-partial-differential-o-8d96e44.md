# The analysis of linear partial differential operators II: Differential operators with constant coefficients

Hörmander, L.

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

4 documented

## PDE10-S10_FU227_HII_01

**Documented** · Bounded missing nondegeneracy qualification for a finite slope

English printed308 / physical321, finite-slope paragraph immediately following Lemma16.1.6; compare the subharmonic definition on printed303 / physical316. Corresponding Russian claim on printed357.

*Version*  
06 · 1983

**Reading or claim**

~~~~text
The post-lemma paragraph concludes \(\gamma=\lim_{t\to\infty}M(t)/t\) exists and \(-\infty<\gamma\le C_1\), under the preceding subharmonic affine-ceiling hypotheses.
~~~~

**Correction or proposal**

~~~~text
Treat \(v\equiv-\infty\) separately. State the finite-slope conclusion for finite real \(M\), or require \(v\not\equiv-\infty\) and first use the slab comparison to show every horizontal supremum is finite. The quantitative upper bound and the convex secant argument then apply as written.
~~~~

**Evidence**

~~~~text
The explicit subharmonic definition on printed303 permits the identically negative-infinite function. For \(v\equiv-\infty\), the affine ceiling \(v\le C_0+C_1t\) holds, but \(M(t)\equiv-\infty\), so \(\gamma=-\infty\). Moreover the displayed secant \((M(t)-M(1))/(t-1)\) is undefined in that case. The finite-slope paragraph therefore requires the proper finite-envelope case, while the preceding pointwise slab comparison remains valid for the degenerate function.
~~~~

**Scope**  
What still holds: The preceding pointwise slab comparison and its extended convexity remain valid. The finite-slope secant argument is valid after separating the collapsed function and proving finite horizontal envelopes in the noncollapsed case. The next Theorem16.1.7 already excludes the collapsed case.

**Attribution**  
Both also personally viewed the corresponding Russian1986printed357 page. Scope is the held English2005 reprint of1983 and the specified Russian page, not unseen editions or the whole book. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_FU227\_HII\_01

## PDE10-S10_FV228_HII_01

**Documented** · Missing sphere-area denominator in an intermediate Poisson identity

English2005reprint printed311 / physical324, proof of Theorem16.1.7, display following the difference of Poisson kernels; corresponding Russian1986printed361.

*Version*  
06 · 1983

**Reading or claim**

~~~~text
The display immediately after the Poisson-kernel difference states \[h(x)=2nx_n\bigl(1+O(1/R)\bigr)\int_{|y|=1,\,y_n>0}h(Ry)y_nR^{-1}\,dy.\] The preceding display has the coefficient \(2nx_ny_n/(Rc_n)\), with \(c_n=|S^{n-1}|\) and ordinary surface measure.
~~~~

**Correction or proposal**

~~~~text
Retain the missing sphere-area factor: \[h(x)=\frac{2nx_n}{c_n}\bigl(1+O(1/R)\bigr)\int_{|y|=1,\,y_n>0}h(Ry)y_nR^{-1}\,dS(y).\] The conclusion that \(h\) is linear in \(x_n\), and the subsequent zero-slope conclusion, are unchanged.
~~~~

**Evidence**

~~~~text
Substitution of the preceding Poisson-kernel expansion into its ordinary-surface-measure integral retains the factor \(c_n^{-1}\). For the auxiliary odd harmonic function \(h(x)=-x_n\), which is nonpositive on the upper half-space, \[\int_{|y|=1,\,y_n>0}h(Ry)y_nR^{-1}\,dS(y)=-\frac{c_n}{2n}.\] The printed formula would give \(h(x)=-c_nx_n(1+O(1/R))\), whereas \(h(x)=-x_n\). In dimension two, \(c_2=2\pi\), so the constant discrepancy cannot be absorbed into \(1+O(1/R)\). This checks the auxiliary Poisson identity before the later zero-slope argument; it is not a counterexample to the final representation theorem.
~~~~

**Scope**  
What still holds: The final half-space representation theorem and the volume-dilation conclusion remain valid. This proposal repairs only the specified intermediate displayed identity or estimate; it does not assert a counterexample to the final theorem.

**Attribution**  
Reviewer then personally inspected the Russian counterpart after comparison; that public supplement is explicitly postcomparison. Scope is the specified held English2005 reprint of1983 and actual RussianMir1986 pages, not unseen editions or the whole book. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_FV228\_HII\_01

## PDE10-S10_FV228_HII_02

**Documented** · Reciprocal of a negative Poisson power instead of the decaying weight

English2005reprint printed312 / physical325, first displayed inequality; corresponding Russian1986printed362.

*Version*  
06 · 1983

**Reading or claim**

~~~~text
Both inspected editions print \[\frac2{c_n}\int\frac{|v_1(y^{\prime},\varepsilon)|}{\bigl(|x^{\prime}-y^{\prime}|^2+x_n^2\bigr)^{-n/2}}\,dy^{\prime}<\frac{\delta x_n}{x_n-\varepsilon}.\] The slash and the negative denominator exponent are both visible in the actual page.
~~~~

**Correction or proposal**

~~~~text
Remove the slash, equivalently replace the exponent in the denominator by \(n/2\): \[\frac2{c_n}\int |v_1(y^{\prime},\varepsilon)|\bigl(|x^{\prime}-y^{\prime}|^2+x_n^2\bigr)^{-n/2}\,dy^{\prime}<\frac{\delta x_n}{x_n-\varepsilon}.\] This restores the decaying Poisson weight and the subsequent tail estimate. The representation theorem is unchanged.
~~~~

**Evidence**

~~~~text
Take the normalized harmonic function \(v=v_1\equiv-1\). It satisfies \(v\le0\) and horizontal slope \(\gamma=0\). For \(\delta>0\), choose \(x_n>1/\delta\) and \(0<\varepsilon<x_n\); then the preceding hypothesis \(v(x)>-\delta x_n\) holds. The printed integrand is \(\bigl(|x^{\prime}-y^{\prime}|^2+x_n^2\bigr)^{n/2}\), whose integral over \(\mathbb R^{n-1}\) is infinite, whereas the right side is finite. The same contradictory slash and negative denominator exponent are visible in both actual editions; native English extraction had omitted the slash.
~~~~

**Scope**  
What still holds: The final half-space representation theorem and the volume-dilation conclusion remain valid. This proposal repairs only the specified intermediate displayed identity or estimate; it does not assert a counterexample to the final theorem.

**Attribution**  
Its initial native-English inference was wrong and is preserved as historical evidence. The author then personally inspected the English page and issued corrected-scopev2 at07:24:35. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_FV228\_HII\_02

## PDE10-S10_FO221_HII_05

**Documented** · bounded exceptional-case convention correction

Hörmander II, §16.2, printed315 / physical328, parenthesis immediately after proof of Lemma16.2.1; actual definitions(16.2.2)–(16.2.3), printed314–315 / physical327–328.

*Version*  
06 · 1983

**Reading or claim**

~~~~text
When \(v\equiv0\), define \(H=-\infty\), the supporting function of the empty set.
~~~~

**Correction or proposal**

~~~~text
Replace \(v\equiv0\) by \(v\equiv-\infty\).
~~~~

**Evidence**

~~~~text
The actual preceding definitions are \(M(y)=\sup_x v(x+iy)\) and \(H(y)=\lim_{t\to+\infty}M(ty)/t\). For \(v\equiv0\), both \(M\) and \(H\) equal \(0\), and the support function of \(\{0\}\) is \(0\). The exceptional identically negative-infinite case is the one requiring the empty-set convention.
~~~~

**Scope**  
What still holds: Lemma16.2.1 in its stated nontrivial case and the subsequent logarithmic comparison argument are unaffected. Only the exceptional supporting-function convention needs the stated repair.

**Attribution**  
Exact final claim, evidence and repair are independently checked and hash-bound. Locator-only disclosures and precise-definition revisions are retained in the evidence chronology. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_FO221\_HII\_05
