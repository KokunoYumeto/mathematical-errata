# Topological transcendence degree

Michael Temkin

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

11 documented

## RES-TM3

**Documented** · missing hypothesis

Corollary~3.1.10, p.~8, last sentence, compared with Section 3.1.8, p.~7.

*Version*  
arXiv:1610.09162v2, 30 March 2018

**Reading or claim**

~~~~text
Being an \(\alpha\)-perturbation is called an equivalence relation on the set of subsets of \(L\).
~~~~

**Correction or proposal**

~~~~text
Restrict to topgebraically independent subsets, equivalently all multiradii positive, with \(0<\alpha<1\). Preservation of multiradii in the corollary gives symmetry, and the ultrametric inequality gives transitivity.
~~~~

**Evidence**

~~~~text
For \(S=\{0\}\) the sole radius is zero. Even the identity would require \(0<\alpha\cdot0\). Thus the relation on all subsets fails reflexivity.
~~~~

**Scope**  
Used in the resolution argument · prop:research-endpoint-translation

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · TM3

## RES-TM7

**Documented** · misprint

Lemma~3.1.6, p.~7, field symbols in its conclusion. Compare Theorem~3.1.9 on the same page.

*Version*  
arXiv:1610.09162v2, 30 March 2018

**Reading or claim**

~~~~text
The extension and the radius use \(K\), while the completed simple fields in the conclusion use \(k\).
~~~~

**Correction or proposal**

~~~~text
Use \(K\) throughout and understand an isomorphism over \(K\), as the proof in Theorem~3.1.9 requires. The resulting unique substitution is controlled by the one-variable case of the argument in TM2.
~~~~

**Evidence**

~~~~text
No separate \(k\) is specified. For the uniqueness assertion it matters that the isomorphism fix the base. With \(K=\mathbf F_p((u))\) and \(t=t^\prime\) a unit Gauss variable, \(r_K(t)=1\) by factorization. The nonidentity substitution \(u\mapsto u+u^2\) on \(K\) extends coefficientwise to an isometric automorphism of \(\widehat{K(t)}\) fixing \(t\). It even has relative displacement at most \(|u|\), by the binomial expansion on Laurent monomials, hence also on polynomials in \(t\), fractions and limits.
~~~~

**Scope**  
Used in the resolution argument · prop:research-endpoint-translation

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · TM7

## RES-SL9

**Documented** · missing hypothesis

Lemma~4.1.8(ii), p.~9, Theorem~4.2.5, p.~12, independence convention. Compare \\S4.1.7, p.~9.

*Version*  
arXiv:1610.09162v2, 30 March 2018

**Reading or claim**

~~~~text
The notation uses the subset \(\widehat d(S)\) of the completed differential space, including in the equivalence for residue characteristic zero.
~~~~

**Correction or proposal**

~~~~text
Read independence for the family \((\widehat d x)_{x\in S}\), retaining repeated images. Then the two equal differentials are dependent. With this convention the argument of Theorem~4.2.5 on this point works in residue characteristic zero. The positive characteristic counterexample uses only one index.
~~~~

**Evidence**

~~~~text
On the literal set reading take \(K=\mathbf Q((u))\) with the \(u\)-adic norm, \(L=\widehat{K(x)}\) at the unit Gauss norm, and \(S=\{x,x+1\}\). These elements generate the same field. Their image set consists of a single nonzero differential because the coefficientwise derivative is bounded by one for the Gauss norm and extends by the quotient rule and continuity.
~~~~

**Scope**  
Used in the resolution argument · cor:c3-d06-thin

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · SL9

## RES-SL8

**Documented** · false as stated

Lemma~4.1.8(ii), p.~9, implication and proof. See \\S\\S2.1.4--2.1.6, p.~5, and \\S4.1.5, p.~9.

*Version*  
arXiv:1610.09162v2, 30 March 2018

**Reading or claim**

~~~~text
Independence of the completed differentials is claimed to imply topgebraic independence for any extension of analytic fields.
~~~~

**Correction or proposal**

~~~~text
Use an indexed family and assume, for \(E=\widehat{K(S\setminus\{x\})}\), that each topgebraic \(E\subset\widehat{E(x)}\) in question has dense relative separable closure. Then continuity and separable differentiation put \(\widehat d x\) in the closed span of the other differentials. In residue characteristic zero the density follows by averaging the conjugates over \(\widehat{E(x)}\) of each nearby element algebraic over \(E\). These conjugates stay equally close to \(x\), their number has norm one and their mean belongs to \(\widehat{E(x)}\) and is separable algebraic over \(E\).
~~~~

**Evidence**

~~~~text
Let \(K=\mathbf F_p((u))\), \(L=\mathbf F_p((z))\), \(u=z^p\), \(S=\{z\}\). The \(K\)-derivation \(z\,d/dz\) is nonexpansive on Laurent series and takes \(z\) to \(z\), so \(\widehat d z\ne0\). Its singleton is independent. Yet \(z\) is algebraic over \(K\). The implication from a nonzero differential to positive distance reverses the surviving implication of \S4.1.5.
~~~~

**Scope**  
Used in the resolution argument · cor:c3-d06-thin

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · SL8

## RES-SL12

**Documented** · misprint

Lemma~4.1.8(ii), p.~9, middle of the proof.

*Version*  
arXiv:1610.09162v2, 30 March 2018

**Reading or claim**

~~~~text
The object tested for membership in the closed span of \(\widehat d_{F/K}(T)\) is \(x\).
~~~~

**Correction or proposal**

~~~~text
Test \(\widehat d_{F/K}(x)\). Its image in \(\widehat\Omega_{L/K}\) lies outside the closed \(L\)-span of the other differentials under indexed independence.
~~~~

**Evidence**

~~~~text
The element \(x\) belongs to \(F\), whereas the span lies in \(\widehat\Omega_{F/K}\).
~~~~

**Scope**  
Used in the resolution argument · cor:c3-d06-thin

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · SL12

## RES-SL10

**Documented** · gap in a proof

Lemma~4.1.8(ii), p.~9, numerical consequence. See also \\S4.1.7 on the scalar field.

*Version*  
arXiv:1610.09162v2, 30 March 2018

**Reading or claim**

~~~~text
The text gives \(\operatorname{top.tr.deg}(K/k)\le\operatorname{top.dim}_K(\widehat\Omega_{L/K})\).
~~~~

**Correction or proposal**

~~~~text
Drop the numerical consequence at this generality. For an indexed family for which the corrected qualitative implication applies, its size is at most \(\operatorname{top.tr.deg}(L/K)\). The stronger equality in Theorem~4.2.5 is stated under the separate assumption of residue characteristic zero.
~~~~

**Evidence**

~~~~text
The extension is \(L/K\), and the differential space is over \(L\). Even substituting these fields, let \(L\) be the completed perfection of the unit Gauss field \(K(x)\) over \(K=\mathbf F_p((u))\). Then \(\widehat\Omega_{L/K}=0\), while \(x\) has transcendental residue, hence is at distance one from \(K^{\rm alg}\). Thus the left side is positive.
~~~~

**Scope**  
Used in the resolution argument · cor:c3-d06-thin

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · SL10

## RES-SL11

**Documented** · misprint

Lemma~4.1.8(iii), p.~9, numerical consequence and continuation of the proof on p.~10.

*Version*  
arXiv:1610.09162v2, 30 March 2018

**Reading or claim**

~~~~text
The cardinal inequality compares \(\operatorname{Top.tr.deg}(K/k)\) with \(\operatorname{Top.dim}_K(\widehat\Omega_{L/K})\).
~~~~

**Correction or proposal**

~~~~text
Use \(\operatorname{Top.tr.deg}(L/K)\ge\operatorname{Top.dim}_L(\widehat\Omega_{L/K})\). This follows from (iii) by taking a generating set of smallest cardinality.
~~~~

**Evidence**

~~~~text
There is no specified \(k\) in this lemma. The generating family is in \(L\) over \(K\), and spans densely over \(L\).
~~~~

**Scope**  
Used in the resolution argument · cor:c3-d06-thin

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · SL11

## RES-SL13

**Documented** · misprint

Remark~2.1.7, p.~5, first line.

*Version*  
arXiv:1610.09162v2, 30 March 2018

**Reading or claim**

~~~~text
The introductory question uses \emph{wether}.
~~~~

**Correction or proposal**

~~~~text
Read \emph{whether}.
~~~~

**Evidence**

~~~~text
The conjunction introduces an indirect question.
~~~~

**Scope**  
Used in the resolution argument · cor:c3-d06-thin

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · SL13

## RES-TM1

**Documented** · misprint

Section 3.1.3, p.~6, definitions of quasi-perturbation and perturbation. See also Theorem~3.1.9, p.~7.

*Version*  
arXiv:1610.09162v2, 30 March 2018

**Reading or claim**

~~~~text
The strict bounds \(|\phi(x)-\psi(x)|<|x|\) and \(|\phi(x)-\psi(x)|<\alpha|x|\) are imposed for every \(x\in K\).
~~~~

**Correction or proposal**

~~~~text
Read \(x\in K^\times\) in both inequalities and take \(0<\alpha<1\) for a uniform bound. The end of the proof of Theorem~3.1.9 on p.~8 already treats nonzero elements.
~~~~

**Evidence**

~~~~text
At \(x=0\) both inequalities read \(0<0\), including for identical embeddings.
~~~~

**Scope**  
Used in the resolution argument · prop:research-endpoint-translation

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · TM1

## RES-TM2

**Documented** · gap in a proof

Theorem~3.1.9, p.~7, first step of the proof after the definition of the set of subsets, with (3.1.1) and (3.1.7) for the radii.

*Version*  
arXiv:1610.09162v2, 30 March 2018

**Reading or claim**

~~~~text
For \(x\notin T\subset S\), the proof asserts \(\phi_{T\cup\{x\}}=\phi_T\circ\phi_{\{x\}}\), where \(\phi_T\) moves the elements of \(T\) to their prescribed images and fixes the others.
~~~~

**Correction or proposal**

~~~~text
The theorem stands for \(K\)-isomorphisms with strict bounds on nonzero elements. Write \(r_i=r_{K,S}(s_i)\). In each variable \(s_i\) factor a polynomial \(f\) in a finite subtuple over the algebraic closure of the completed field generated by the others. Each root is at distance at least \(r_i\). Expanding factors gives \(|D_{i,j}f|r_i^j\le |f|\) for each divided Taylor coefficient. Apply this in succession to obtain \(|D_I f|\prod_i r_i^{I_i}\le |f|\). Substitution of the prescribed displacements makes every nonconstant term strictly smaller than \(\alpha |f|\) for \(f\ne0\). This proves isometry and strict displacement on polynomials, then on fractions by subtraction, then on the completion by approximation with error below \(\alpha |f|\). Density gives uniqueness and surjectivity onto the target completion.
~~~~

**Evidence**

~~~~text
Let \(K=\mathbf F_p((u))\), \(0<|u|<\alpha<1\), and \(L\) the completion of \(K(x,y)\) for the unit Gauss norm. Both multiradii are one. For example \(|P(x)|\) is the largest coefficient norm for every polynomial over the completed \(K(y)\), so \(x\) cannot be within one strictly of any element algebraic over that field, by factoring its minimal polynomial. Take \(S=\{x,y\}\), \(\phi(x)=x+uy\), \(\phi(y)=y+u\), \(T=\{y\}\). The two partial substitutions are isometric automorphisms, each changing polynomials by at most \(|u|\) times their norm by expansion, hence also fractions and limits. Their proposed composite sends \(x\) to \(x+uy+u^2\).
~~~~

**Scope**  
Used in the resolution argument · prop:research-endpoint-translation

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · TM2

## RES-SL7

**Documented** · false as stated

\\S4.1.5, p.~9, summary of Kedlaya--Temkin, Lemma~2.4.

*Version*  
arXiv:1610.09162v2, 30 March 2018

**Reading or claim**

~~~~text
For \(L=\widehat{K(t)}\), vanishing of \(\widehat\Omega_{L/K}\) is claimed equivalent to density of \(K^s\cap L\) in \(L\).
~~~~

**Correction or proposal**

~~~~text
In characteristic \(p\), use \(L=\overline{K L^p}\) for the equivalence as proved above. Vanishing still implies type one, the direction used to exclude positive distance. The opposite implication can fail even in finite degree.
~~~~

**Evidence**

~~~~text
For \(K=\mathbf F_p((u))\), \(L=\widehat{K^{\rm perf}}\), the generator \(\sum_{i\ge1}u^{i+1/p^i}\) recovers \(u^{1/p^h}\) successively by raising to \(p^m\), subtracting all terms before \(m+h\) and dividing by \(u^{(m+h)p^m}\). The perfect \(L\) has zero differential. The conjugate distance test gives \(K^s\cap L=K\ne L\).
~~~~

**Scope**  
Used in the resolution argument · cor:c3-d06-thin

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · SL7
