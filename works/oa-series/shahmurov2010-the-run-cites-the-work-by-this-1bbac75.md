# Shahmurov2010 (the run cites the work by this key; the record gives no title)

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

5 documented

## OA7-C7-2192-02

**Documented** · domain norm label on a codomain vector

Condition 2(a), printed p.4, immediately after the declaration of the operator-valued kernel.

*Version*  
Shahmurov, R. (2010). On Integral Operators with Operator-Valued Kernels. Journal of Inequalities and Applications, Article 850125. https://doi.org/10.1155/2010/850125

**Reading or claim**

~~~~text
Condition 2 declares \(k:T\times S\to\mathcal B(X,Y)\), but part (a) writes \(\|k(t,s)x\|_X^{\theta}\) as its scalar measurable function. The vector \(k(t,s)x\) belongs to \(Y\), so the printed \(X\)-norm is not defined in the stated arbitrary-space setting.
~~~~

**Correction or proposal**

~~~~text
Replace the subscript in Condition 2(a) by \(Y\), obtaining product measurability of \(\|k(t,s)x\|_Y^{\theta}\). This is only a local typing correction. It neither supplies a missing theorem proof nor changes Condition 1’s explicit initial Bochner-integrability requirement, which is the only aspect used for the source-scope comparison in the reviewed unit.
~~~~

**Evidence**

~~~~text
The actual p.4 image clearly has subscript \(X\) in part (a), while part (b) uses \(L_{\theta}(T,Y)\). Let both measure spaces be singletons of mass one, \(X=\mathbb C\), \(Y=\mathbb C^2\), \(k(t,s)z=(z,0)\), \(x=1\), and \(\theta=1\). Then \(k(t,s)x=(1,0)\in Y\); its \(Y\)-norm equals one, but the stated \(X\)-norm has no such vector in its domain.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2192-02

## OA7-C7-2192-04

**Documented** · dual-domain variable and unused-quantifier slips

Condition 3(a)–(b), printed p.5, before Theorem 2.2.

*Version*  
Shahmurov, R. (2010). On Integral Operators with Operator-Valued Kernels. Journal of Inequalities and Applications, Article 850125, 12 pages. https://doi.org/10.1155/2010/850125

**Reading or claim**

~~~~text
For \(k(t,s):X\to Y\), the adjoint has domain \(Y^*\), but Condition 3(a) feeds it \(x^*\in X^*\). The surrounding condition has already fixed \(y^*\in Z\subseteq Y^*\), and the actual estimate (2.8) uses \(y^*\). Part (b) also retains an unused set label \(S_x\) and a final quantifier over \(x\in X\), although the displayed assertion depends on \(y^*\) and \(t\).
~~~~

**Correction or proposal**

~~~~text
For each fixed \(y^*\in Z\), retain the conull set \(T_{y^*}\). For every \(t\in T_{y^*}\), require the map \(s\mapsto\|k(t,s)^*y^*\|_{X^*}^{\theta}\) to be measurable and require \(\|k(t,\cdot)^*y^*\|_{L^\theta(S;X^*)}\leq C_2\|y^*\|_{Y^*}\). This is the typed hypothesis actually used in (2.10). Delete the unused \(S_x\) and \(x\)-quantifier rather than assigning them an invented role. The measure-zero qualifications remain attached to \(t\) for each fixed dual vector.
~~~~

**Evidence**

~~~~text
On singleton measure spaces, let \(X=\mathbb C\), \(Y=\mathbb C^2\), and \(kz=(z,0)\). Then \(k^*:(\mathbb C^2)^*\to\mathbb C^*\). A general element of \(X^*\) is not an argument in the stated domain of \(k^*\), so the printed expression has no meaning for the allowed pair of spaces. The actual p.5 image confirms the variable \(x^*\), its \(X^*\) quantifier, the unused \(S_x\) and the terminal \(x\in X\). This is separate from the already recorded codomain norm typo in Condition 2(a).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2192-04

## OA7-C7-2192-03

**Documented** · false separability-to-Radon–Nikodym assertion

Printed p.3, final introductory paragraph immediately before Section 2; actual full page image personally read.

*Version*  
Shahmurov, R. (2010). On Integral Operators with Operator-Valued Kernels. Journal of Inequalities and Applications, Article 850125, 12 pages. https://doi.org/10.1155/2010/850125

**Reading or claim**

~~~~text
The source asserts that a reflexive or separable Banach space has the Radon–Nikodym property. The separable alternative alone is false. This finding isolates that assertion and does not endorse or refute the adjacent general duality formula.
~~~~

**Correction or proposal**

~~~~text
Remove separability as a sufficient condition and require the Radon–Nikodym property explicitly where needed. The reflexive alternative is valid. Any subsequent Bochner-duality identification requires its own correct hypotheses; no blanket replacement duality theorem is asserted by this correction.
~~~~

**Evidence**

~~~~text
Take the separable Banach space \(X=L^1([0,1],\lambda)\) and the vector measure \(m(A)=\mathbf1_A\in X\) on Lebesgue measurable sets. Countable additivity holds in \(X\) because the norm of the indicator of a disjoint tail is its scalar measure. For each measurable \(A\), the total variation is \(|m|(A)=\lambda(A)\): every finite measurable partition of \(A\) has sum of vector norms equal to \(\lambda(A)\). Thus \(m\) has bounded variation and is absolutely continuous with respect to \(\lambda\).

Suppose \(m(A)=\int_A g(t)\,dt\) for a Bochner integrable \(g:[0,1]\to X\). Partition the interval into \(n\) disjoint measurable subintervals \(I_{n,j}\) of lengths \(1/n\), with endpoints assigned consistently, and define the bounded linear functional
\[
 B_n(g)=\sum_{j=1}^n\int_{I_{n,j}}
                 \left(\int_{I_{n,j}}g(t)(s)\,ds\right)dt .
\]
Its norm on \(L^1([0,1];X)\) is at most one. Pairing \(m(I_{n,j})=\mathbf1_{I_{n,j}}\) with the bounded scalar functional \(h\mapsto\int_{I_{n,j}}h(s)\,ds\) gives \(B_n(g)=\sum_j\lambda(I_{n,j})=1\).

For a finite Bochner simple function \(g_0(t)=\sum_{\ell=1}^r\mathbf1_{A_\ell}(t)f_\ell\), however,
\[
 |B_n(g_0)|
 \leq\sum_{\ell=1}^r\lambda(A_\ell)
            \max_j\int_{I_{n,j}}|f_\ell(s)|\,ds
 \longrightarrow0
\]
by absolute continuity of the scalar integrals of the finitely many \(L^1\) functions. Approximate \(g\) in the Bochner \(L^1\) norm by such a \(g_0\). Since \(\|B_n\|\leq1\), this implies \(B_n(g)\to0\), contradicting \(B_n(g)=1\). Hence \(X\) is separable but lacks the Radon–Nikodym property. This is the standard indicator-vector-measure obstruction, expanded here for the exact source claim.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2192-03

## OA7-C7-2192-05

**Documented** · conull-family set-algebra and zero-measure qualifications

Theorem 2.2 proof, final lines of printed p.5 and first lines of p.6; compare definition (1.10), p.3.

*Version*  
Shahmurov, R. (2010). On Integral Operators with Operator-Valued Kernels. Journal of Inequalities and Applications, Article 850125, 12 pages. https://doi.org/10.1155/2010/850125

**Reading or claim**

~~~~text
The proof calls the family of measurable conull sets a sigma-algebra, then says that the countable intersection is nonempty. The family is closed under countable intersections, which is the property needed, but is generally not a sigma-algebra. Nonemptiness of a conull set is not valid when the whole measure space has measure zero.
~~~~

**Correction or proposal**

~~~~text
Choose a countable dense family of dual tests in the separable norming subspace and intersect their measurable conull sets with the conull set belonging to the fixed simple input. The complement of that intersection is a countable union of null measurable sets, hence null. All dual estimates then hold simultaneously there, and density gives the required norm estimate. No sigma-algebra claim about the conull family is needed. If the total measure is zero, the target almost-everywhere space is zero and the estimate is immediate; no nonempty intersection need be chosen. This is a local repair of the simultaneous-test argument, not a refutation of its norm bound.
~~~~

**Evidence**

~~~~text
On a singleton probability space the conull family contains the whole singleton but not the empty set, so it is not a sigma-algebra and is not closed under complements. On a singleton with zero measure, the empty set is conull and a countable intersection of conull sets may be empty. Both spaces satisfy the stated sigma-finiteness assumption. The printed definition and proof wording were read in the actual page images.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2192-05

## OA7-C7-2192-06

**Documented** · local proof-scope gap in an invocation with a missing separability premise

Theorem 2.4 and its entire one-sentence proof, printed p.7, compared with Theorem 2.2 on pp.5–6 and Condition 1 on p.4.

*Version*  
Shahmurov, R. (2010). On Integral Operators with Operator-Valued Kernels. Journal of Inequalities and Applications, Article 850125, 12 pages. https://doi.org/10.1155/2010/850125

**Reading or claim**

~~~~text
Theorem 2.4 assumes a norming subspace \(Z\subseteq Y^*\), without a separability hypothesis, but its printed proof simply invokes Theorem 2.2, whose statement requires \(Z\) to be separable. The cited theorem therefore does not apply literally at the stated wider scope. This finding does not allege that Theorem 2.4 is false.
~~~~

**Correction or proposal**

~~~~text
For a fixed \(f\in\varepsilon(S,X)\), extend the strongly measurable output \(Kf\) by zero on its exceptional null set. Outside a measurable null set its values lie in a separable closed subspace \(Y_f\subseteq Y\): take the closed span of the countable union of values of its approximating simple functions. Put
\[
 q(y)=\sup_{z\in B_Z}|z(y)| .
\]
Both \(q\) and the supremum over any subfamily of \(B_Z\) are \(1\)-Lipschitz. Choose a dense sequence \(y_j\) in \(Y_f\), and, for every \(j,\ell\), choose \(z_{j,\ell}\in B_Z\) with
\[
 |z_{j,\ell}(y_j)|>q(y_j)-1/\ell .
\]
The countable family \(D=\{z_{j,\ell}\}\) therefore satisfies \(q(y)=\sup_{z\in D}|z(y)|\) on \(Y_f\), first on the dense sequence and then by continuity. Since \(Z\) is \(\tau\)-norming, \(\|y\|\leq\tau\sup_{z\in D}|z(y)|\) on this range.

Intersect the conull output-range set with the countably many conull sets from the typed Condition 3 for \(z\in D\). On that intersection the Bochner pairing and Hölder calculation (2.10) gives
\[
 |z(Kf(t))|\leq C_2\|f\|_{L^{\theta'}(S;X)}\qquad(z\in D).
\]
Taking the countable supremum proves
\[
 \|Kf\|_{L^\infty(T;Y)}
 \leq\tau C_2\|f\|_{L^{\theta'}(S;X)} .
\]
This is the endpoint estimate on the simple-function domain that Lemma 2.3 actually needs. Together with the other endpoint estimate it supplies the missing separability-free step in the printed appeal for Theorem 2.4. No extension from simple functions to the entire endpoint \(L^\infty\) space is required for this repair. Thus the original final statement can be retained without adding global separability, subject to the other hypotheses of the invoked interpolation lemma.
~~~~

**Evidence**

~~~~text
The actual p.5 statement explicitly requires a separable norming subspace. The actual p.7 statement omits that premise and its complete proof contains only the appeal to Theorems 2.1, 2.2 and Lemma 2.3. Condition 1 separately supplies a strongly measurable \(Y\)-valued output for each fixed finite simple input, which permits the following additional argument on its essentially separable range.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2192-06
