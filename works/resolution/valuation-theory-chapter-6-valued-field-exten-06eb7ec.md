# Valuation Theory, Chapter 6. Valued field extensions

Franz-Viktor Kuhlmann

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

5 documented

## RES-FKT14

**Documented** · missing hypothesis

\\S6.5, Corollary~6.43, p.~160, and the sentence beginning its introductory paragraph. Compare the trivial case in Theorem~6.42, p.~159.

*Version*  
Author PDF of 12 July 2011, book in preparation

**Reading or claim**

~~~~text
Every ordered abelian group is said to contain a copy of \(\mathbf Z\). For every such group \(\Gamma\) and every field \(k\) of characteristic \(p>0\), the corollary gives both equal and mixed characteristic realizations of \((\Gamma,k)\).
~~~~

**Correction or proposal**

~~~~text
Require \(\Gamma\ne\{0\}\) only for the mixed characteristic option. Any positive \(\gamma\in\Gamma\) then identifies the \(p\)-adic value group of \(\mathbf Q\) with \(\mathbf Z\gamma\). Apply the ordinary realization in Theorem~6.42. The equal characteristic option always follows by starting with the trivially valued prime field.
~~~~

**Evidence**

~~~~text
Take \(\Gamma=\{0\}\) and \(k=\mathbf F_p\). The trivial group cannot contain \(\mathbf Z\). The valuation must be trivial, so \(L=Lv\) has characteristic \(p\). The section explicitly permits trivial valuations on p.~157 and treats the zero target group on p.~159.
~~~~

**Scope**  
Used in the resolution argument · thm:c7-gauss-values

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · FKT14

## RES-FKT16

**Documented** · misprint

\\S6.5, Lemma~6.40, first proof paragraph p.~158, Lemma~6.41, first two lines p.~159, and Theorem~6.42, first proof paragraph p.~159. For the last reference compare Chapter~5, Theorems~5.1 and 5.3, pp.~119--122.

*Version*  
Author PDF of 12 July 2011, book in preparation

**Reading or claim**

~~~~text
For \(a^p=c\), the identity \(pva=vc=p\alpha\) is attributed to Lemma~6.39. The uniqueness step with \(b\) in Lemma~6.41 names \(K(a)\). The construction of \(K_1=K(x_i\mid i\in I)\) in Theorem~6.42 cites an unidentified lemma.
~~~~

**Correction or proposal**

~~~~text
The first identity is multiplicativity. Lemma~6.39 applies to the later choice \(a^p-a=c\) with \(vc<0\). Read \(K(b)\) in the uniqueness step. For \(K_1\), Chapter~5, Theorem~5.3 with no residue variables, and Theorem~5.1 give \(vK_1=vK\oplus\bigoplus_i\mathbf Z\alpha_i\) and \(K_1v=Kv\). The subsequent use of Lemma~5.5 for the residue variables is valid.
~~~~

**Evidence**

~~~~text
Lemma~6.39 requires \(vc<0\) and \(v(a^p-a-c)\ge0\). If \(a^p=c\) and \(vc<0\), then \(v(a^p-a-c)=va<0\). In Lemma~6.41 the preceding basis consists of powers of \(b\). For \(K_1\) the required new values are rationally independent over \(vK\), with no new residues. The missing reference is on p.~159, separate from the earlier construction of \(L_0\) on p.~157.
~~~~

**Scope**  
Used in the resolution argument · thm:c7-gauss-values

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · FKT16

## RES-FKT15

**Documented** · missing hypothesis

\\S6.5, Lemma~6.44 and its introduction, p.~160, definition across pp.~160--161 and Corollary~6.46, p.~161. Compare the section opening, p.~157, and the separable lifting proviso in Lemma~6.41, p.~158.

*Version*  
Author PDF of 12 July 2011, book in preparation

**Reading or claim**

~~~~text
The residue field of a separable closure is asserted to be an algebraic closure of the residue field for every valued field. Every Artin--Schreier closed valued field of positive residue characteristic is asserted to have perfect residue field.
~~~~

**Correction or proposal**

~~~~text
Assume a nontrivial valuation for these two residue assertions. In Lemma~6.41 a monic irreducible residue polynomial has a separable monic lift. All the roots of the lift are integral, so the residue polynomial splits over \((K^{\mathrm{sep}})v\), which is algebraic over \(Kv\). For the corollary choose \(vd<0\). For any unit \(c\), a solution of \(b^p-b=d^pc\) satisfies \(vb=vd\) and \(\overline{b/d}^{\,p}=\bar c\). With trivial valuation the first residue field is \(K^{\mathrm{sep}}\), and both residue conclusions hold in their respective settings precisely when \(K\) is perfect. The assertions about the algebraic closure and value groups, and Corollary~6.45, are unaffected.
~~~~

**Evidence**

~~~~text
Take \(K=\mathbf F_p(t)^{\mathrm{sep}}\) with the trivial valuation. It is separably closed, so every \(X^p-X-c\) splits. Yet \(Kv=K=(K^{\mathrm{sep}})v\) has no \(p\)-th root of \(t\). Indeed the \(t\)-order of \(t\) is one on \(\mathbf F_p(t)\), and the resulting proper purely inseparable extension cannot lie in the separable closure. The section explicitly includes trivial valuations and imposes nontriviality locally for separable lifting.
~~~~

**Scope**  
Used in the resolution argument · thm:c7-gauss-values

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · FKT15

## RES-FKT13

**Documented** · false as stated

\\S6.5, Theorem~6.42, p.~159, final assertion, and proof, p.~160, final paragraph. Compare Lemmas~6.40--6.41, pp.~157--159.

*Version*  
Author PDF of 12 July 2011, book in preparation

**Reading or claim**

~~~~text
The theorem allows arbitrary \((K,v)\). With \(p\) the characteristic exponent of the residue field \(Kv\), it asserts a purely inseparable realization \(L/K\) of \(vL=\Gamma,\ Lv=k\) if \(\Gamma/vK\) is a \(p\)-group and \(k/Kv\) is purely inseparable.
~~~~

**Correction or proposal**

~~~~text
Require \(\operatorname{char}K=p>0\) for this option, or unchanged invariants in characteristic zero. In the perfect closure choose a maximal intermediate field with compatible group and residue embeddings into the targets. Chains have unions. If its value group is short, a missing value \(\alpha\) has \(p\alpha\) present after taking a suitable multiple, by the \(p\)-group hypothesis. Adjoin a \(p\)-th root of an element of value \(p\alpha\). The value index is \(p\), so the residue field stays fixed by the fundamental inequality. If a residue is missing, take a missing \(\zeta\) with \(\zeta^p\) present and adjoin a \(p\)-th root of a lift of \(\zeta^p\). Residue degree \(p\) forces the value group to stay fixed. Either step contradicts maximality. The ordinary realization and its separable option do not need the added characteristic hypothesis.
~~~~

**Evidence**

~~~~text
Take \(K=\mathbf Q_p\), \(v(p)=1\), \(\Gamma=p^{-1}\mathbf Z\) and \(k=\mathbf F_p\). The quotient has order \(p\) and the residue extension is trivial. In characteristic zero every purely inseparable algebraic extension is trivial, so \(vL=\mathbf Z\) for every such \(L\). The printed characteristic exponent is that of \(\overline K\), the residue field.
~~~~

**Scope**  
Used in the resolution argument · thm:c7-gauss-values

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · FKT13

## RES-FKT30

**Documented** · missing hypothesis

\\S6.5, p.~157, two paragraphs immediately before Lemma~6.39. Compare the polynomial quantifier in the definition of Artin--Schreier closed on pp.~160--161.

*Version*  
Author PDF of 12 July 2011, book in preparation

**Reading or claim**

~~~~text
After broadening the convention to residue characteristic \(p\), the text asserts separability of every Artin--Schreier polynomial \(X^p-X-c\) on the basis of the derivative. The preceding irreducibility proviso expressly describes extensions. The issue concerns only the unrestricted polynomial reading.
~~~~

**Correction or proposal**

~~~~text
In characteristic \(p\) the derivative is the unit \(-1\). In mixed characteristic restrict this assertion to the irreducible polynomials defining extensions, for which separability follows from characteristic zero, or require coprimality with the derivative for an arbitrary polynomial. Lemma~6.39 uses the valuation equation alone. The degree-\(p\) extension constructions are unaffected.
~~~~

**Evidence**

~~~~text
Over \(\mathbf Q_2\) the residue characteristic is \(2\). With \(c=-1/4\), one gets \(X^2-X+1/4=(X-1/2)^2\). Its derivative \(2X-1\) is a nonzero polynomial but vanishes at the repeated root. The example is reducible, so it does not challenge the assertion for the defining irreducible polynomials of the preceding paragraph.
~~~~

**Scope**  
Used in the resolution argument · thm:c7-gauss-values

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · FKT30
