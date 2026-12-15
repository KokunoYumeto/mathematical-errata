# Steven L. Kleiman, The Picard scheme

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## TT-C7-SF-KLEIMAN-V1-PROPER-IMAGE-COMPLEMENT

**Documented** · The complement of a proper image is omitted from the neighborhood definition.

Example 4.14, printed p. 33, proper-image neighborhood paragraph; complete example and notation on printed pp. 31--33

*Version*  
arXiv:math/0504020v1, 1 April 2005; inspected version only

**Reading or claim**

~~~~text
For the proper structural morphism \(h:X'_T\to T\), the definition takes \(W'\) to be \(h(X'_T\setminus V')\). The next argument requires this set to be an open neighborhood of the selected \(t\), with \(h^{-1}(W')\subset V'\). Here \(V'\) contains the whole fiber over \(t\) and is a locus where the evaluation map is an isomorphism.
~~~~

**Correction or proposal**

~~~~text
Define
\[
 W'=T\setminus h(X'_T\setminus V').
\]
Then \(W'\) is open, \(t\in W'\), and \(h^{-1}(W')\subset V'\): a point outside \(V'\) maps into the excluded image. Hence the evaluation map \(u:h^*\mathcal N\to\mathcal M\) is an isomorphism over \(W'\). The source's section \(g_T\) has \(g_T^*\mathcal M\simeq\mathcal O_T\), so pulling back \(u\) gives
\[
 \mathcal N|_{W'}\simeq\mathcal O_{W'},\qquad
 \mathcal M|_{h^{-1}(W')}\simeq\mathcal O_{h^{-1}(W')}.
\]
For a point of \(W'\) over the special point of \(S'\), this forces the two degrees of \(\mathcal L\) to equal the prescribed \(a,b\); other points belong to \(T_\sigma\). Therefore
\[
 W'\subset T'_{a,b}\cup T_\sigma.
\]
Repeating at every point of \(T'_{a,b}\), and using the preceding generic-fiber argument, shows that \(T_{a,b}=T'_{a,b}\cup T_\sigma\) is open and that \(u\) is an isomorphism over it. The same section pullback yields
\[
 \mathcal N|_{T_{a,b}}\simeq\mathcal O_{T_{a,b}},\qquad
 \mathcal L|_{X'_{T_{a,b}}}
 \simeq
 (1\times\tau)^*\mathcal P'_{a,b}|_{X'_{T_{a,b}}}.
\]
These are precisely the neighborhood and bundle identifications needed to construct and glue the maps \(q_{a,b}\). They also supply explicitly the stronger restriction to \(T_{a,b}\) used after the source repeats the weaker restriction to \(T_\sigma\). No separate finding is counted for that repetition.
~~~~

**Evidence**

~~~~text
Set \(C=X'_T\setminus V'\). Properness makes \(h(C)\) closed. Because \(h^{-1}(t)\subset V'\), one has
\[
 t\notin h(C).
\]
Thus the printed image cannot be the required neighborhood, even when it happens to be open. A minimal control is
\[
 T=\operatorname{Spec}k[z],\quad h=1_T,\quad
 V'=D(z),\quad t=(z-1).
\]
The identity morphism is proper; take the evaluation map to be \(1:\mathcal O_T\to\mathcal O_T\). The printed image is \(V(z)\), which is not open, does not contain \(t\), and has inverse image disjoint from \(V'\). This tests the local inference; it is not a counterexample to the conic construction of Example~4.14. Earlier notice: No external earlier correction is asserted or ruled out by the bounded source check. No priority claim or claim about an uninspected edition is made.
~~~~

**Scope**  
What still holds: The local representability argument after complex base change and the surrounding nonrepresentability example over the real base are retained. The correction is the complement in the neighborhood definition, not a change to the example's conclusion.

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-809024026f5d50) · C7-SF-KLEIMAN-V1-PROPER-IMAGE-COMPLEMENT

## TT-C7-SF-KLEIMAN-V1-NORMALIZATION-INVERSE

**Documented** · An omitted inverse in two occurrences of the same rigidification operation.

Remarks 5.24--5.25, printed p. 51; internal correct formula in Lemma 2.9, printed p. 19; universal-sheaf ambiguity in Exercise 4.3, p. 27

*Version*  
arXiv:math/0504020v1, 1 April 2005; inspected version only

**Reading or claim**

~~~~text
Remark~5.24 normalizes the universal sheaf by tensoring with the pullback of its restriction to the identity section, without taking the inverse. Remark~5.25 similarly tensors \(\mathcal L\) with \((\beta^*\mathcal L)_X\) before constructing a pointed morphism. The subscript denotes pullback to the product.
~~~~

**Correction or proposal**

~~~~text
For either passage use
\[
 \mathcal L^{\mathrm{rig}}
 =\mathcal L\otimes p^*(e^*\mathcal L)^{-1},
 \qquad
 e^*\mathcal L^{\mathrm{rig}}\simeq\mathcal O_T.
\]
This is already the correct formula in Lemma~2.9, p.~19. It removes the choice of representative: for any invertible \(\mathcal M\) on \(T\),
\[
 \begin{aligned}
 (\mathcal L\otimes p^*\mathcal M)^{\mathrm{rig}}
 &\simeq
 \mathcal L\otimes p^*\mathcal M
 \otimes p^*((e^*\mathcal L)^{-1}\otimes\mathcal M^{-1})\\
 &\simeq\mathcal L^{\mathrm{rig}}.
 \end{aligned}
\]
The evaluation and cancellation isomorphisms commute with base change.

In Remark~5.24 apply the formula on \(X\times_S X^*\). The identity slice of the first factor becomes trivial. The slice \(X\times_S\{0\}\) also becomes trivial: its universal Picard class is zero, so its representative is pulled back from \(S\), and the identity-section rigidification cancels that pullback. Transposing the family now gives the pointed map used by the stated duality argument.

In Remark~5.25 the factor is \(p_2^*(\beta^*\mathcal L)^{-1}\). It makes the \(\beta\)-slice trivial and preserves triviality of the \(\xi\)-slice, since its restriction there is a constant line. The transposed family therefore sends \(x\) to zero; connectedness of \(X\) puts its image in
\[
 \operatorname{Pic}^0_{B^*/k}=B^{**}\simeq B.
\]
Conversely, pull back the normalized Poincaré family by \(b\times1_{B^*}\). The result is trivial on both distinguished slices and defines a morphism \(a:B^*\to\operatorname{Pic}_{X/k}\) sending zero to zero. Connectedness and reducedness of \(B^*\) give the factorization through \(P=(\operatorname{Pic}^0_{X/k})_{\mathrm{red}}\). The cancellation formula and the universal property of the normalized family show that these operations are inverse on the represented Picard classes. In the control above, the corrected operation recovers \(\mathcal P_0\).
~~~~

**Evidence**

~~~~text
Let \(p:Y\to T\) have section \(e:T\to Y\), and put \(\mathcal N=e^*\mathcal L\). The operation printed in both passages gives
\[
 e^*(\mathcal L\otimes p^*\mathcal N)
 \simeq \mathcal N\otimes\mathcal N,
\]
which need not be trivial. Exercise~4.3 permits an arbitrary parameter-line-bundle twist of a universal sheaf, so the initial sheaf is not implicitly rigidified.

For a control within the hypotheses, take an elliptic curve \(E\) over an algebraically closed field, its dual \(E^*\), a Poincaré sheaf \(\mathcal P_0\) normalized on the identity slices, and a degree-one line bundle \(\mathcal N\) on \(E^*\). Set
\[
 \mathcal L=\mathcal P_0\otimes p_2^*\mathcal N.
\]
This still classifies the identity morphism \(E^*\to\operatorname{Pic}^0_{E/k}\). For the slices \(\beta:E^*\to E\times E^*\) at \(0\in E\) and \(\xi:E\to E\times E^*\) at \(0\in E^*\),
\[
 \beta^*\mathcal L\simeq\mathcal N,\qquad
 \xi^*\mathcal L\simeq\mathcal O_E.
\]
The second isomorphism holds because the fiber \(\mathcal N|_0\) is a one-dimensional vector space. Thus the representative satisfies the conditions preceding the instruction in Remark~5.25. The printed operation produces
\[
 \mathcal L^+=\mathcal P_0\otimes p_2^*\mathcal N^{\otimes2},
 \qquad \beta^*\mathcal L^+\simeq\mathcal N^{\otimes2}.
\]
The latter has degree \(2\), and every restriction of \(\mathcal L^+\) to \(\{y\}\times E^*\) has degree \(2\). Indeed, the corresponding restrictions of \(\mathcal P_0\) have degree zero, since they vary in a connected family containing the trivial bundle. The transposed family therefore fails to land in \(\operatorname{Pic}^0_{E^*/k}\), and its value at the distinguished point is not zero. This integer-degree calculation remains valid in characteristic \(2\). For Remark~5.24 one may extend \(\mathcal N\) to the whole Picard scheme by taking the trivial bundle on the other open and closed degree components. Earlier notice: Lemma~2.9 of the same source already contains the correct inverse formula. No external earlier correction is asserted or ruled out by the bounded search, and no priority claim or claim about uninspected published typesetting is made.
~~~~

**Scope**  
What still holds: The abelian duality and pointed Picard--Albanese correspondence invoked in Remarks~5.24--5.25 are retained, with the displayed normalization corrected. Their Picard existence and duality foundations remain the named human inputs; this check is not a new proof or a counterexample to those theorems. The two literal occurrences form one source finding.

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-809024026f5d50) · C7-SF-KLEIMAN-V1-NORMALIZATION-INVERSE
