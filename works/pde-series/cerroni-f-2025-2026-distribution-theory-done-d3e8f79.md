# Cerroni, F. (2025/2026). Distribution theory done right, or how I lost my mind dealing with locally convex topologies \[Notes of a course given by Pietro Majer\]. Università di Pisa.

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

22 documented

## PDE10-S9_EQ197_CERR_07

**Documented** · insufficient test hypotheses for lower bound

Exercise 1.69 sharpness proof, printed/physical pp. 22--23

*Version*  
06

**Reading or claim**

~~~~text
The proof chooses a nonnegative test equal to one at zero and on \([\epsilon,1]\), then lower-bounds its principal-value pairing with \(1/x\) by the positive-side logarithm.
~~~~

**Correction or proposal**

~~~~text
Choose asymmetric tests bounded by one, vanishing on the negative half-line and near zero, and equal to one on \([\epsilon,1]\), with transition toward zero inside \((\epsilon/2,\epsilon)\). Their positive pairings grow logarithmically while their supremum norms remain bounded.
~~~~

**Evidence**

~~~~text
An even nonnegative bump equal to one on \([-1,1]\) meets all printed test conditions but pairs to zero with the odd principal-value distribution. Tests supported on the positive side, bounded by one and equal to one on \([\varepsilon,1]\), instead give a logarithmically divergent pairing. The zeroth-order obstruction is valid after this changed choice.
~~~~

**Scope**  
What still holds: The principal value has exact order one, but the stated test conditions do not establish its lower bound. The selected endpoint tests stay strictly on the positive side and do not suffer this cancellation.

**Attribution**  
Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EQ197\_CERR\_07

## PDE9-S9_EQ197_CERR_07

**Documented** · insufficient test hypotheses for lower bound

Exercise 1.69 sharpness proof, printed/physical pp. 22--23

*Version*  
06

**Reading or claim**

~~~~text
The proof chooses a nonnegative test equal to one at zero and on \([\epsilon,1]\), then lower-bounds its principal-value pairing with \(1/x\) by the positive-side logarithm.
~~~~

**Correction or proposal**

~~~~text
Choose asymmetric tests bounded by one, vanishing on the negative half-line and near zero, and equal to one on \([\epsilon,1]\), with transition toward zero inside \((\epsilon/2,\epsilon)\). Their positive pairings grow logarithmically while their supremum norms remain bounded.
~~~~

**Evidence**

~~~~text
An even nonnegative bump equal to one on \([-1,1]\) meets all printed test conditions but pairs to zero with the odd principal-value distribution. Tests supported on the positive side, bounded by one and equal to one on \([\varepsilon,1]\), instead give a logarithmically divergent pairing. The zeroth-order obstruction is valid after this changed choice.
~~~~

**Scope**  
What still holds: The principal value has exact order one, but the stated test conditions do not establish its lower bound. The selected endpoint tests stay strictly on the positive side and do not suffer this cancellation.

**Attribution**  
Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EQ197\_CERR\_07

## PDE10-S9_EQ197_CERR_08

**Documented** · extra Taylor-remainder factor

Exercise 1.70 Taylor estimate, printed/physical p. 23

*Version*  
06

**Reading or claim**

~~~~text
After dividing the second-order Taylor remainder by \(x^2\), the displayed bound still contains \(\tfrac12x^2\|\phi^{(2)}\|_\infty\).
~~~~

**Correction or proposal**

~~~~text
Use \(|\phi(x)-\phi(0)-x\phi^{\prime}(0)|/x^2\leq\tfrac12\|\phi^{(2)}\|_\infty\). Integrating this bound over \([-M,M]\) yields \(M\|\phi^{(2)}\|_\infty\), together with the printed boundary compensation \(2|\phi(0)|/M\).
~~~~

**Evidence**

~~~~text
A test equal to \(x^2\) near zero makes the divided Taylor remainder equal to one, whereas the printed right side tends to zero. Removing the extra \(x^2\) factor gives the uniform bound by half the second-derivative supremum and yields the valid integrated order-two estimate.
~~~~

**Scope**  
What still holds: The finite-part distribution still has order at most two. The following printed integrated constant does not follow from the faulty Taylor line; no independent assertion that every possible sharper total constant is false is made.

**Attribution**  
Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EQ197\_CERR\_08

## PDE9-S9_EQ197_CERR_08

**Documented** · extra Taylor-remainder factor

Exercise 1.70 Taylor estimate, printed/physical p. 23

*Version*  
06

**Reading or claim**

~~~~text
After dividing the second-order Taylor remainder by \(x^2\), the displayed bound still contains \(\tfrac12x^2\|\phi^{(2)}\|_\infty\).
~~~~

**Correction or proposal**

~~~~text
Use \(|\phi(x)-\phi(0)-x\phi^{\prime}(0)|/x^2\leq\tfrac12\|\phi^{(2)}\|_\infty\). Integrating this bound over \([-M,M]\) yields \(M\|\phi^{(2)}\|_\infty\), together with the printed boundary compensation \(2|\phi(0)|/M\).
~~~~

**Evidence**

~~~~text
A test equal to \(x^2\) near zero makes the divided Taylor remainder equal to one, whereas the printed right side tends to zero. Removing the extra \(x^2\) factor gives the uniform bound by half the second-derivative supremum and yields the valid integrated order-two estimate.
~~~~

**Scope**  
What still holds: The finite-part distribution still has order at most two. The following printed integrated constant does not follow from the faulty Taylor line; no independent assertion that every possible sharper total constant is false is made.

**Attribution**  
Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EQ197\_CERR\_08

## PDE10-S9_EQ197_CERR_11

**Documented** · local source correction

Exercise 1.70, printed/physical p.23, exact-order conclusion

*Version*  
06

**Reading or claim**

~~~~text
The exercise asks for order two, but the supplied argument concludes only order at most two and gives no lower-order obstruction.
~~~~

**Correction or proposal**

~~~~text
Add this lower-bound test family (or an equivalent one) to conclude exact order two. The zeroth and first derivative bounds follow from the fixed cutoff, the bounded numerator on its support, and \(|x|/\sqrt{x^2+\varepsilon^2}\leq1\).
~~~~

**Evidence**

~~~~text
After the Taylor estimate is repaired, order at most two follows. To prove minimal order, take an even nonnegative cutoff \(\rho\), supported in one fixed compact interval and equal to one on \([-1,1]\), and set \(\phi_\varepsilon(x)=\rho(x)(\sqrt{x^2+\varepsilon^2}-\varepsilon)\). The functions and their first derivatives are uniformly bounded. They vanish at zero, so their finite-part pairing is the ordinary integral of \(\phi_\varepsilon/x^2\). For \(2\varepsilon\leq|x|\leq1\), the numerator is at least \(|x|/2\), and that integral tends to infinity at least logarithmically. Thus no first-order bound exists.
~~~~

**Scope**  
What still holds: A missing exactness argument, separate from the erroneous Taylor quotient. The exercise conclusion is true. This additional check does not challenge the author decision to leave the unrelated printed total constant unclassified.

**Attribution**  
No author corroboration, human-expert review, or formal-machine verification is asserted. Check events recorded: targeted proof check. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EQ197\_CERR\_11

## PDE9-S9_EQ197_CERR_11

**Documented** · local source correction

Exercise 1.70, printed/physical p.23, exact-order conclusion

*Version*  
06

**Reading or claim**

~~~~text
The exercise asks for order two, but the supplied argument concludes only order at most two and gives no lower-order obstruction.
~~~~

**Correction or proposal**

~~~~text
Add this lower-bound test family (or an equivalent one) to conclude exact order two. The zeroth and first derivative bounds follow from the fixed cutoff, the bounded numerator on its support, and \(|x|/\sqrt{x^2+\varepsilon^2}\leq1\).
~~~~

**Evidence**

~~~~text
After the Taylor estimate is repaired, order at most two follows. To prove minimal order, take an even nonnegative cutoff \(\rho\), supported in one fixed compact interval and equal to one on \([-1,1]\), and set \(\phi_\varepsilon(x)=\rho(x)(\sqrt{x^2+\varepsilon^2}-\varepsilon)\). The functions and their first derivatives are uniformly bounded. They vanish at zero, so their finite-part pairing is the ordinary integral of \(\phi_\varepsilon/x^2\). For \(2\varepsilon\leq|x|\leq1\), the numerator is at least \(|x|/2\), and that integral tends to infinity at least logarithmically. Thus no first-order bound exists.
~~~~

**Scope**  
What still holds: A missing exactness argument, separate from the erroneous Taylor quotient. The exercise conclusion is true. This additional check does not challenge the author decision to leave the unrelated printed total constant unclassified.

**Attribution**  
No author corroboration, human-expert review, or formal-machine verification is asserted. Check events recorded: targeted proof check. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EQ197\_CERR\_11

## PDE10-S9_EQ197_CERR_09

**Documented** · support equality overstatement

Exercise 1.71 final support claim, printed/physical p. 23

*Version*  
06

**Reading or claim**

~~~~text
The difference of two extensions is said to have support equal to \(\{0\}\).
~~~~

**Correction or proposal**

~~~~text
Write \(\operatorname{supp}(T_1-T_2)\subset\{0\}\). The finite Dirac-jet conclusion is unchanged.
~~~~

**Evidence**

~~~~text
Taking the same extension twice produces zero difference and empty support. Containment in \(\{0\}\), rather than equality, covers this case and gives the same finite-jet conclusion.
~~~~

**Scope**  
What still holds: A minor but literal support assertion correction in the narrower discovery exercise, not a change to the selected weighted formula.

**Attribution**  
Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EQ197\_CERR\_09

## PDE9-S9_EQ197_CERR_09

**Documented** · support equality overstatement

Exercise 1.71 final support claim, printed/physical p. 23

*Version*  
06

**Reading or claim**

~~~~text
The difference of two extensions is said to have support equal to \(\{0\}\).
~~~~

**Correction or proposal**

~~~~text
Write \(\operatorname{supp}(T_1-T_2)\subset\{0\}\). The finite Dirac-jet conclusion is unchanged.
~~~~

**Evidence**

~~~~text
Taking the same extension twice produces zero difference and empty support. Containment in \(\{0\}\), rather than equality, covers this case and gives the same finite-jet conclusion.
~~~~

**Scope**  
What still holds: A minor but literal support assertion correction in the narrower discovery exercise, not a change to the selected weighted formula.

**Attribution**  
Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EQ197\_CERR\_09

## PDE10-S9_EQ197_CERR_10

**Documented** · lower bound reported as equality

Exercise 1.72 normalization step, printed/physical p. 24

*Version*  
06

**Reading or claim**

~~~~text
The scale is chosen from a lower bound involving the infimum of the positive function; the next line concludes the exact equality \(\langle T,\eta_k\rangle=1\).
~~~~

**Correction or proposal**

~~~~text
Conclude \(\langle T,\eta_k\rangle\geq1\). This is already sufficient to contradict convergence of the tests to zero. Alternatively normalize by the actual integral if exact equality is wanted.
~~~~

**Evidence**

~~~~text
The scale is the reciprocal of a lower estimate, not the exact integral. For the positive radial exponential, values in the annulus strictly exceed the boundary infimum on a set of positive measure, so the normalized pairing is strictly greater than one. The lower bound one already contradicts convergence to zero.
~~~~

**Scope**  
What still holds: The nonextension theorem remains valid; the normalization equality is too strong. No candidate uses this normalization.

**Attribution**  
Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EQ197\_CERR\_10

## PDE9-S9_EQ197_CERR_10

**Documented** · lower bound reported as equality

Exercise 1.72 normalization step, printed/physical p. 24

*Version*  
06

**Reading or claim**

~~~~text
The scale is chosen from a lower bound involving the infimum of the positive function; the next line concludes the exact equality \(\langle T,\eta_k\rangle=1\).
~~~~

**Correction or proposal**

~~~~text
Conclude \(\langle T,\eta_k\rangle\geq1\). This is already sufficient to contradict convergence of the tests to zero. Alternatively normalize by the actual integral if exact equality is wanted.
~~~~

**Evidence**

~~~~text
The scale is the reciprocal of a lower estimate, not the exact integral. For the positive radial exponential, values in the annulus strictly exceed the boundary infimum on a set of positive measure, so the normalized pairing is strictly greater than one. The lower bound one already contradicts convergence to zero.
~~~~

**Scope**  
What still holds: The nonextension theorem remains valid; the normalization equality is too strong. No candidate uses this normalization.

**Attribution**  
Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EQ197\_CERR\_10

## PDE10-S9_EQ197_CERR_06

**Documented** · false translated-orthant localization

Heaviside convolution continuity proof, printed/physical p. 22

*Version*  
06

**Reading or claim**

~~~~text
The difference of translated orthant indicators is asserted to vanish whenever \(\|x-y\|>\|z\|\).
~~~~

**Correction or proposal**

~~~~text
On the fixed compact integration set use dominated convergence away from the orthant boundary hyperplanes, or estimate the volume of the finitely many thin coordinate slabs. Either proves the required continuity.
~~~~

**Evidence**

~~~~text
With \(x=0\), \(z=(\varepsilon,0)\), and \(y=(\varepsilon/2,1)\), the two orthant indicators differ although \(\|y\|>\|z\|\). Inside a fixed box, their difference is confined to coordinate slabs whose total volume tends to zero; this proves continuity without the false ball-support claim.
~~~~

**Scope**  
What still holds: The continuity conclusion is valid. The displayed support-of-difference estimate is not; no selected proof uses it.

**Attribution**  
Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EQ197\_CERR\_06

## PDE9-S9_EQ197_CERR_06

**Documented** · false translated-orthant localization

Heaviside convolution continuity proof, printed/physical p. 22

*Version*  
06

**Reading or claim**

~~~~text
The difference of translated orthant indicators is asserted to vanish whenever \(\|x-y\|>\|z\|\).
~~~~

**Correction or proposal**

~~~~text
On the fixed compact integration set use dominated convergence away from the orthant boundary hyperplanes, or estimate the volume of the finitely many thin coordinate slabs. Either proves the required continuity.
~~~~

**Evidence**

~~~~text
With \(x=0\), \(z=(\varepsilon,0)\), and \(y=(\varepsilon/2,1)\), the two orthant indicators differ although \(\|y\|>\|z\|\). Inside a fixed box, their difference is confined to coordinate slabs whose total volume tends to zero; this proves continuity without the false ball-support claim.
~~~~

**Scope**  
What still holds: The continuity conclusion is valid. The displayed support-of-difference estimate is not; no selected proof uses it.

**Attribution**  
Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EQ197\_CERR\_06

## PDE10-S9_EQ197_CERR_01

**Documented** · false directional inradius estimate

Lemma 1.55, printed/physical p. 17

*Version*  
06

**Reading or claim**

~~~~text
An individual mixed derivative is asserted to control the supremum norm with factor \(R_\infty(K)^{|\alpha|}/\alpha!\), where \(R_\infty\) is the largest inscribed sup-norm radius.
~~~~

**Correction or proposal**

~~~~text
Use a containing coordinate box and its side lengths for the successive one-variable integrations. The resulting constant depends on those directional widths. The subsequent equivalence of seminorm families still follows.
~~~~

**Evidence**

~~~~text
On \(K_L=[-L,L]\times[-1,1]\), a product bump \(a(x/L)b(y)\) has fixed supremum but first \(x\)-derivative norm proportional to \(L^{-1}\); its sup-norm inradius is one. This disproves the directional derivative estimate. Integrating from fixed endpoints of a containing coordinate box gives valid directional constants.
~~~~

**Scope**  
What still holds: Discovery context. The candidate uses one-dimensional endpoint Taylor estimates on an actual interval and never this inradius estimate.

**Attribution**  
Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EQ197\_CERR\_01

## PDE9-S9_EQ197_CERR_01

**Documented** · false directional inradius estimate

Lemma 1.55, printed/physical p. 17

*Version*  
06

**Reading or claim**

~~~~text
An individual mixed derivative is asserted to control the supremum norm with factor \(R_\infty(K)^{|\alpha|}/\alpha!\), where \(R_\infty\) is the largest inscribed sup-norm radius.
~~~~

**Correction or proposal**

~~~~text
Use a containing coordinate box and its side lengths for the successive one-variable integrations. The resulting constant depends on those directional widths. The subsequent equivalence of seminorm families still follows.
~~~~

**Evidence**

~~~~text
On \(K_L=[-L,L]\times[-1,1]\), a product bump \(a(x/L)b(y)\) has fixed supremum but first \(x\)-derivative norm proportional to \(L^{-1}\); its sup-norm inradius is one. This disproves the directional derivative estimate. Integrating from fixed endpoints of a containing coordinate box gives valid directional constants.
~~~~

**Scope**  
What still holds: Discovery context. The candidate uses one-dimensional endpoint Taylor estimates on an actual interval and never this inradius estimate.

**Attribution**  
Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EQ197\_CERR\_01

## PDE10-S9_EQ197_CERR_02

**Documented** · false integral inradius estimate

Lemma 1.58, printed/physical p. 18

*Version*  
06

**Reading or claim**

~~~~text
The analogous integral estimate has the factor \(R_\infty(K)^{|\alpha|}/\alpha!\) in front of \(\|\partial^{\alpha+\epsilon}\phi\|_{L^1}\), where \(\epsilon=(1,\ldots,1)\).
~~~~

**Correction or proposal**

~~~~text
Replace the inradius power by a constant determined by a containing coordinate box and carry out the iterated integral remainder from coordinate values beyond the support.
~~~~

**Evidence**

~~~~text
The same product bump has integral norm of \(\partial_x^2\partial_y\) equal to \(L^{-1}\|a^{(2)}\|_1\|b^{\prime}\|_1\). Its supremum remains one. Thus the claimed inradius factor also fails for this integral derivative norm. The orientation factor in the subsequent rectangle line is correct and is not part of this finding.
~~~~

**Scope**  
What still holds: The topology generated by the derivative integral seminorms can still be established by the corrected box estimate. This passage is not used in the selected proofs.

**Attribution**  
Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EQ197\_CERR\_02

## PDE9-S9_EQ197_CERR_02

**Documented** · false integral inradius estimate

Lemma 1.58, printed/physical p. 18

*Version*  
06

**Reading or claim**

~~~~text
The analogous integral estimate has the factor \(R_\infty(K)^{|\alpha|}/\alpha!\) in front of \(\|\partial^{\alpha+\epsilon}\phi\|_{L^1}\), where \(\epsilon=(1,\ldots,1)\).
~~~~

**Correction or proposal**

~~~~text
Replace the inradius power by a constant determined by a containing coordinate box and carry out the iterated integral remainder from coordinate values beyond the support.
~~~~

**Evidence**

~~~~text
The same product bump has integral norm of \(\partial_x^2\partial_y\) equal to \(L^{-1}\|a^{(2)}\|_1\|b^{\prime}\|_1\). Its supremum remains one. Thus the claimed inradius factor also fails for this integral derivative norm. The orientation factor in the subsequent rectangle line is correct and is not part of this finding.
~~~~

**Scope**  
What still holds: The topology generated by the derivative integral seminorms can still be established by the corrected box estimate. This passage is not used in the selected proofs.

**Attribution**  
Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EQ197\_CERR\_02

## PDE10-S9_EQ197_CERR_12

**Documented** · local source correction

Proposition 1.60 proof, printed/physical p.19, final cofinal-index choice

*Version*  
06

**Reading or claim**

~~~~text
To control \(\partial^\beta\phi\), the proof obtains a seminorm with index \(\beta+\alpha+\epsilon\), then chooses only \(\alpha+\epsilon\in A\).
~~~~

**Correction or proposal**

~~~~text
Choose \(q\in A\) with \(q\geq\beta+\epsilon\), and set \(\alpha=q-\beta-\epsilon\). Then \(\beta+\alpha+\epsilon=q\in A\). With the corrected containing-box derivative estimate, the constant may depend on the chosen multiindex and the compact set; that suffices for continuity and the topology conclusion.
~~~~

**Evidence**

~~~~text
That choice need not put the actually used index in \(A\). For \(A=\{(n,n):n\geq0\}\), \(\beta=(1,0)\), and \(\alpha=(n-1,n-1)\), the stated choice lies in \(A\), but the required index is \((n+1,n)\), outside it. Cofinality allows the correct choice directly.
~~~~

**Scope**  
What still holds: The cofinal-family proposition remains correct. This repairs its last proof step without adopting the incorrect inradius estimate.

**Attribution**  
No author corroboration, human-expert review, or formal-machine verification is asserted. Check events recorded: targeted proof check. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EQ197\_CERR\_12

## PDE9-S9_EQ197_CERR_12

**Documented** · local source correction

Proposition 1.60 proof, printed/physical p.19, final cofinal-index choice

*Version*  
06

**Reading or claim**

~~~~text
To control \(\partial^\beta\phi\), the proof obtains a seminorm with index \(\beta+\alpha+\epsilon\), then chooses only \(\alpha+\epsilon\in A\).
~~~~

**Correction or proposal**

~~~~text
Choose \(q\in A\) with \(q\geq\beta+\epsilon\), and set \(\alpha=q-\beta-\epsilon\). Then \(\beta+\alpha+\epsilon=q\in A\). With the corrected containing-box derivative estimate, the constant may depend on the chosen multiindex and the compact set; that suffices for continuity and the topology conclusion.
~~~~

**Evidence**

~~~~text
That choice need not put the actually used index in \(A\). For \(A=\{(n,n):n\geq0\}\), \(\beta=(1,0)\), and \(\alpha=(n-1,n-1)\), the stated choice lies in \(A\), but the required index is \((n+1,n)\), outside it. Cofinality allows the correct choice directly.
~~~~

**Scope**  
What still holds: The cofinal-family proposition remains correct. This repairs its last proof step without adopting the incorrect inradius estimate.

**Attribution**  
No author corroboration, human-expert review, or formal-machine verification is asserted. Check events recorded: targeted proof check. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EQ197\_CERR\_12

## PDE10-S9_EQ197_CERR_04

**Documented** · incorrect seminorm identity

Proposition 1.62 proof, printed/physical p. 19

*Version*  
06

**Reading or claim**

~~~~text
The proof states \(p_m=\sum_{k=0}^m p_k^\circ\), although \(p_m\) was defined as the maximum of all derivative norms through order \(m\).
~~~~

**Correction or proposal**

~~~~text
Use \(p_m=\max_{0\leq k\leq m}p_k^\circ\), or the valid equivalences \(p_m\leq\sum_{k=0}^mp_k^\circ\leq(m+1)p_m\). These prove equality of the two topologies.
~~~~

**Evidence**

~~~~text
By definition the seminorm through order \(m\) is the maximum of the homogeneous-order seminorms, not their sum. Their finite sum is bounded above by \((m+1)p_m\) and below by \(p_m\), which proves the intended same-topology assertion. The immediate finer/coarser explanation is reversed.
~~~~

**Scope**  
What still holds: The proposition is correct. The defect is in the printed intermediate equality and its explanatory direction, outside the selected arguments.

**Attribution**  
Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EQ197\_CERR\_04

## PDE9-S9_EQ197_CERR_04

**Documented** · incorrect seminorm identity

Proposition 1.62 proof, printed/physical p. 19

*Version*  
06

**Reading or claim**

~~~~text
The proof states \(p_m=\sum_{k=0}^m p_k^\circ\), although \(p_m\) was defined as the maximum of all derivative norms through order \(m\).
~~~~

**Correction or proposal**

~~~~text
Use \(p_m=\max_{0\leq k\leq m}p_k^\circ\), or the valid equivalences \(p_m\leq\sum_{k=0}^mp_k^\circ\leq(m+1)p_m\). These prove equality of the two topologies.
~~~~

**Evidence**

~~~~text
By definition the seminorm through order \(m\) is the maximum of the homogeneous-order seminorms, not their sum. Their finite sum is bounded above by \((m+1)p_m\) and below by \(p_m\), which proves the intended same-topology assertion. The immediate finer/coarser explanation is reversed.
~~~~

**Scope**  
What still holds: The proposition is correct. The defect is in the printed intermediate equality and its explanatory direction, outside the selected arguments.

**Attribution**  
Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EQ197\_CERR\_04

## PDE10-S9_EQ197_CERR_05

**Documented** · missing cutoff-to-measure argument

Theorem 1.64 proof, printed/physical p. 20

*Version*  
06

**Reading or claim**

~~~~text
The jet functional is extended only from tests supported in the chosen compact set. The proof then claims that the resulting same measure formula works for every test by replacing the test with a cutoff times it.
~~~~

**Correction or proposal**

~~~~text
Define the jet map on all tests using their restricted jets on the compact set; the stated compact seminorm bound makes its functional well defined on that range, so Hahn--Banach gives the desired formula directly. Alternatively expand all cutoff derivatives by Leibniz and replace the representing measures accordingly.
~~~~

**Evidence**

~~~~text
For tests restricted to the compact set, the representing measures may charge points where the selected cutoff is not one. Replacing a general test by its cutoff product yields all Leibniz terms, not the same measure formula. Defining the jet functional on restrictions of all tests, or absorbing the cutoff derivatives into new measures, supplies the missing argument.
~~~~

**Scope**  
What still holds: The measure-representation theorem remains valid. This is a bounded proof gap in a discovery source; the candidate gives its own interval derivative-range construction.

**Attribution**  
Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EQ197\_CERR\_05

## PDE9-S9_EQ197_CERR_05

**Documented** · missing cutoff-to-measure argument

Theorem 1.64 proof, printed/physical p. 20

*Version*  
06

**Reading or claim**

~~~~text
The jet functional is extended only from tests supported in the chosen compact set. The proof then claims that the resulting same measure formula works for every test by replacing the test with a cutoff times it.
~~~~

**Correction or proposal**

~~~~text
Define the jet map on all tests using their restricted jets on the compact set; the stated compact seminorm bound makes its functional well defined on that range, so Hahn--Banach gives the desired formula directly. Alternatively expand all cutoff derivatives by Leibniz and replace the representing measures accordingly.
~~~~

**Evidence**

~~~~text
For tests restricted to the compact set, the representing measures may charge points where the selected cutoff is not one. Replacing a general test by its cutoff product yields all Leibniz terms, not the same measure formula. Defining the jet functional on restrictions of all tests, or absorbing the cutoff derivatives into new measures, supplies the missing argument.
~~~~

**Scope**  
What still holds: The measure-representation theorem remains valid. This is a bounded proof gap in a discovery source; the candidate gives its own interval derivative-range construction.

**Attribution**  
Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EQ197\_CERR\_05
