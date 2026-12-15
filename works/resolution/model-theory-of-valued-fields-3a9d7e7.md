# Model Theory of Valued Fields

David Marker

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

16 documented

## RES-MK5

**Documented** · misprint

Algebraic Extensions, p.~30, introductory sentence and Lemma~3.16, with its proof on p.~31.

*Version*  
Fall 2018, full author PDF

**Reading or claim**

~~~~text
The introduction takes \(K\subset L\) and a valuation on \(K\) restricting to \(K\). The lemma puts \(\Gamma_L\) in the divisible hull of \(\Gamma_K\) and \(k_L\) algebraic over \(k_K\).
~~~~

**Correction or proposal**

~~~~text
Take a valuation on \(L\) and restrict it to \(K\), with \(L/K\) algebraic as indicated by the heading. Two terms of least value in a polynomial relation give the assertion about the value group. Dividing coefficients by one of least valuation and reducing gives the residue assertion for integral elements. Lemma~3.16 with this reading and the finite-extension Theorem~3.18 stand.
~~~~

**Evidence**

~~~~text
The valuation on \(K\) alone does not specify either object for \(L\). Even with an extension of valuations, algebraicity of \(L/K\) is needed in this generality. For \(K=\mathbf F_p\) and \(L=K(t)\) take the \(t\)-adic valuation. The base value group is zero and the larger one is \(\mathbf Z\). The trivial valuation on the same pair instead gives the transcendental residue extension \(K(t)/K\).
~~~~

**Scope**  
Used in the resolution argument · thm:c7-frobenius-basis

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · MK5

## RES-MK9

**Documented** · misprint

Definition~1.21(i), p.~8.

*Version*  
Fall 2018, full author PDF of 26 June 2019

**Reading or claim**

~~~~text
The first condition is \(|x|=0\) if and only if \(|x|=0\).
~~~~

**Correction or proposal**

~~~~text
Require \(|x|=0\) if and only if \(x=0\). The absolute values used in the localization calculation satisfy this condition.
~~~~

**Evidence**

~~~~text
The constant function with value one on a field satisfies this tautology, multiplicativity and the triangle inequality. It assigns one to zero, so the open ball of radius \(1/2\) about zero misses zero.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-d16-level

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · MK9

## RES-MK6

**Documented** · gap in a proof

Definition~2.43 and Lemma~2.44, p.~25, final two proof lines. Compare Definition~2.38 and the last line of Exercise~2.39, p.~24.

*Version*  
Fall 2018 notes, PDF of 26 June 2019

**Reading or claim**

~~~~text
For nested open balls \(B_\beta=\{x:v(x-a_\beta)>\gamma_\beta\}\) in the Hahn field, choose \(f_\beta\) with \(\sup\operatorname{supp}(f_\beta)=\gamma_\beta\) and \(v(f_\beta-a_\beta)>\gamma_\beta\). The last line gives membership in a union. Exercise~2.39 indexes the series by \(\beta<\alpha\) but ends with \(v(f_\alpha-f)>\operatorname{supp}(f_\alpha)\).
~~~~

**Correction or proposal**

~~~~text
Take the truncation of \(a_\beta\) through \(\gamma_\beta\), allowing zero and repetitions. Nested balls give compatible truncations. Their union has well-ordered support, since below each support exponent it agrees through that exponent with one member. The resulting \(f\) belongs to the intersection. In Exercise~2.39 compare \(v(f_\beta-f)\) with every exponent of \(\operatorname{supp}(f_\beta)\) for each \(\beta<\alpha\). Lemma~2.44 stands for arbitrary ordered abelian groups.
~~~~

**Evidence**

~~~~text
Take \(\Gamma=\mathbf Z\), \(a_\beta=0\), \(\gamma_\beta=1\), even for a single ball. Any nonzero series satisfying the valuation inequality has least exponent greater than one. The empty support of zero has no supremum in \(\mathbf Z\). Membership in a union does not give the intersection in Definition~2.43. Also \(f_\alpha\) in the exercise has no specified value.
~~~~

**Scope**  
Used in the resolution argument · lem:hahn-spherical

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode), OpenAI GPT-6.2 Astra at reasoning effort ultra, OpenAI GPT-6.3 Astra at reasoning effort max.

[Source](../../SOURCES.md#src-e4b6e1a477a148) · MK6

## RES-MK11

**Documented** · false as stated

Definition~3.20, p.~32.

*Version*  
Fall 2018, full author PDF of 26 June 2019

**Reading or claim**

~~~~text
For every irreducible \(f\in K[X]\) with a zero in \(L\), the condition is that \(L\) be a splitting field for \(f\).
~~~~

**Correction or proposal**

~~~~text
Require each such \(f\) to split over \(L\), equivalently require \(L\) to contain a splitting field of each such \(f\). This is the property used for conjugacy. The localization assertion does not require normality of the extension.
~~~~

**Evidence**

~~~~text
Under the usual minimality convention for a splitting field, \(f=X\) would force \(L=K\). For example \(\mathbf Q(\sqrt2)/\mathbf Q\) is normal, while the splitting field of \(X\) over \(\mathbf Q\) is \(\mathbf Q\).
~~~~

**Scope**  
Used in the resolution argument · lem:c3-d16-level

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · MK11

## RES-MK15

**Documented** · misprint

Exercise~1.16, p.~7, first two sentences.

*Version*  
Fall 2018, full author PDF of 26 June 2019

**Reading or claim**

~~~~text
The valuation is printed \(v:K^\times\Gamma\). After choosing \(x\) with \(v(x)=\gamma\), the exercise sets \(\phi(\gamma)=w(g)\).
~~~~

**Correction or proposal**

~~~~text
Write \(v:K^\times\to\Gamma\) and set \(\phi(\gamma)=w(x)\). Two choices differ by a unit, and \(v(y)\ge v(x)\) means \(y/x\) belongs to the valuation ring. This gives the asserted order isomorphism.
~~~~

**Evidence**

~~~~text
The argument \(g\) is unspecified. The canonical valuation \(w\) takes elements of \(K^\times\), whereas \(\gamma\) belongs to the value group.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-d16-level

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · MK15

## RES-MK10

**Documented** · misprint

Exercise~1.23(a), p.~8, with the preceding convention \\(\|x\|=\\alpha^{v(x)}\\), \\(0&lt;\\alpha&lt;1\\).

*Version*  
Fall 2018, full author PDF of 26 June 2019

**Reading or claim**

~~~~text
The maximal ideal of the ring defined by \(|x|\le1\) is given by \(v(x)<1\).
~~~~

**Correction or proposal**

~~~~text
Read \(|x|<1\), equivalently \(v(x)>0\) with \(v(0)=+\infty\). A nonzero element of norm one and its inverse are both in the valuation ring. This gives the asserted maximal ideal.
~~~~

**Evidence**

~~~~text
The question only gives the absolute value. In the additive convention of the same page \(v(1)=0<1\), so the displayed set would contain a unit.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-d16-level

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · MK10

## RES-MK2

**Documented** · gap in a proof

Lemma 3.22, p.~33, display after the Chinese remainder construction. See Definition 3.20, p.~32 and footnote 3, p.~33 for normal extensions.

*Version*  
Fall 2018, complete lecture notes

**Reading or claim**

~~~~text
For local normal \(A\) with field \(K\) and \(B\) its integral closure in normal \(L/K\), the lemma asserts conjugacy of maximal ideals of \(B\). The proof restricts to characteristic zero and identifies \(\prod_{\sigma\in\operatorname{Gal}(L/K)}\sigma(b)\) with the product of the distinct roots of the degree \(d\) minimal polynomial of \(b\), then with its constant term \(a_0\).
~~~~

**Correction or proposal**

~~~~text
Use the determinant norm \(\big((-1)^d a_0\big)^{[L:K(b)]}\) for finite normal \(L/K\), counting all roots with multiplicities. This belongs to \(A\) by integrality. Distinct roots are conjugates, so the prescribed reductions of \(b\) on the two orbits force this norm to be both zero and one modulo the maximal ideal of \(A\). For arbitrary normal extensions take compatible conjugacies by compactness over finite normal subextensions. Lemma 3.22 and Theorem 3.24 stand.
~~~~

**Evidence**

~~~~text
The sign and the stabilizer are missing even when \(L\) is the splitting field. For \(b=\sqrt[3]{2}\) over \(\mathbf Q\), \(X^3-2\) is Eisenstein and has one real root. Its splitting field has degree six by adjoining a primitive cube root of unity to the real cubic field. Each root occurs twice. The full product is \(4\), the root product is \(2\), and \(a_0=-2\). In characteristic \(p\), a purely inseparable extension of degree \(p\) has only the identity automorphism, whose product for \(b\notin K\) need not lie in \(K\).
~~~~

**Scope**  
Used in the resolution argument · cor:c5-ep-basis

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode), Google Gemini 4 Neon at extra high effort.

[Source](../../SOURCES.md#src-e4b6e1a477a148) · MK2

## RES-MK3

**Documented** · misprint

Lemma 3.23, statement on p.~33 and first paragraph of the continuation on p.~34.

*Version*  
Fall 2018, complete lecture notes

**Reading or claim**

~~~~text
For a valuation ring \(A\) of \(K\), \(L/K\) algebraic and \(B\) the integral closure, the statement places \(O\) in \(K\) while asserting \(O=B_{\mathfrak n}\) for some maximal ideal of \(B\). In proving \(y,z\in B\), the text names \(x,y\) as the pair to test in all extending valuation rings.
~~~~

**Correction or proposal**

~~~~text
Take \(O\) to be a valuation ring of \(L\) extending \(A\). Test \(y,z\) in every such \(V\). If \(x\in V\), then \(y\in V\) by its polynomial expression and \(z=-xy\in V\). Otherwise \(x^{-1}\in V\), so \(z\in V\) by its expression in nonpositive powers and \(y=-z/x\in V\). Since \(y\) is a unit of \(O\), \(x=-z/y\in B_{\mathfrak n}\), with zero handled separately. This gives the intended localization and supports Theorem 3.24.
~~~~

**Evidence**

~~~~text
For \(A=K=\mathbf Q\) and \(L=\mathbf Q(\sqrt2)\), \(O=K\) satisfies the maximal ideal inclusion, yet the sole localization is \(L\). In the proof, \(x\) lies in the one chosen ring \(O\) and need not lie in every extension. The branch \(x\notin V\) on p.~34 proves membership of \(z\) and \(y\) there.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-gauss-ambient

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode), Google Gemini 4 Neon at extra high effort.

[Source](../../SOURCES.md#src-e4b6e1a477a148) · MK3

## RES-MK8

**Documented** · gap in a proof

Lemma~2.40, p.~24, proof paragraphs two to four, Newton correction, successor formula and limit inequality.

*Version*  
Fall 2018 notes, PDF of 26 June 2019

**Reading or claim**

~~~~text
For \(p(X)\in\mathcal O[X]\) with \(v(p(a))>0\) and \(v(p^\prime(a))=0\), the Newton step \(b=a-p(a)/p^\prime(a)\) is followed by \(v(p^\prime(b))=1\). The successor formula uses \(a+\alpha\) and the string \(\mathrm{over}\). At limits the proof uses indices \(\beta>\alpha\) in a family indexed below \(\alpha\), and claims \(v(a_\alpha-a_\beta)>\gamma_\beta\), where \(\gamma_\beta=v(a_{\beta+1}-a_\beta)\).
~~~~

**Correction or proposal**

~~~~text
Use \(a_{\beta+1}=a_\beta-p(a_\beta)/p^\prime(a_\beta)\). The derivative stays of value zero and the error has value at least \(2\gamma_\beta\). At a limit \(\alpha\) choose \(a_\alpha\) in all the nested balls \(v(x-a_{\beta+1})>\gamma_\beta\), \(\beta<\alpha\), by compatible truncations through \(\gamma_\beta\). Then \(v(p(a_\alpha))>\gamma_\beta\) for every such \(\beta\) by integrality, and the derivative remains a unit. Unless a root is found the strictly increasing values outnumber \(\Gamma\). Lemma~2.40 and Corollary~2.41 stand.
~~~~

**Evidence**

~~~~text
Take \(p(X)=X-T\) and \(a=0\) over \(k(((\mathbf Z)))\). The corrected point \(b=T\) has derivative one and derivative valuation zero. In general the successor correction has valuation exactly \(\gamma_\beta\), so any later point agreeing with \(a_{\beta+1}\) to precision strictly greater than \(\gamma_\beta\) differs from \(a_\beta\) by valuation exactly \(\gamma_\beta\). The displayed strict limit inequality against \(a_\beta\) cannot hold.
~~~~

**Scope**  
Used in the resolution argument · lem:hahn-spherical

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · MK8

## RES-MK7

**Documented** · misprint

Lemma~2.46, p.~25, first and second proof paragraphs, initial residue and inductive step.

*Version*  
Fall 2018 notes, PDF of 26 June 2019

**Reading or claim**

~~~~text
The construction in an immediate extension of \(k(((\Gamma)))\) chooses \(a_0\) but prints \(a_\gamma\) for the initial residue and \(T_0^\gamma\) for its monomial. It writes \(f_\alpha=\sum_{\delta<\beta}a_\delta T^{\gamma_\delta}\), then \(\gamma_\alpha=v(x-f_\alpha)\), \(a_\alpha=\operatorname{res}((x-f_\alpha)/T^{\gamma_\alpha})\) and \(v(x-f_\alpha+a_\alpha T^{\gamma_\alpha})>\gamma_\alpha\).
~~~~

**Correction or proposal**

~~~~text
Start with \(f_0=0\), \(\gamma_0=v(x)\) and \(a_0=\operatorname{res}(x/T^{\gamma_0})\). For every ordinal \(\alpha\) sum over \(\delta<\alpha\). Subtract \(a_\alpha T^{\gamma_\alpha}\) from the remainder. This increases its valuation. At limits the increasing exponents give a Hahn series agreeing through every earlier cancelled exponent. For \(x\) outside the field all remainders are nonzero, contradicting the cardinal bound on strictly increasing sequences in \(\Gamma\). Lemma~2.46 and the use of maximality in Corollary~3.17(i) remain valid.
~~~~

**Evidence**

~~~~text
The initial coefficient and the partial sum need the current index. The displayed plus sign adds the leading term to itself. In residue characteristic different from two, division by \(T^{\gamma_\alpha}\) gives nonzero residue \(2a_\alpha\), hence equality of valuations. For example over \(\mathbf Q\) a remainder \(T^\gamma\) becomes \(2T^\gamma\), still of valuation \(\gamma\).
~~~~

**Scope**  
Used in the resolution argument · lem:hahn-best-approximation

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · MK7

## RES-MK16

**Documented** · misprint

Lemma~3.21, end of proof, pp.~32--33.

*Version*  
Fall 2018, full author PDF of 26 June 2019

**Reading or claim**

~~~~text
The sum of two distinct maximal ideals is justified by saying that otherwise the sum is an ideal. Then \(b_1=\prod_{j\ne1}d_j\) is placed in \(\mathfrak m_i\) for \(i\ne j\).
~~~~

**Correction or proposal**

~~~~text
A proper sum would properly contain \(\mathfrak m_1\) by distinctness and maximality of the two ideals. Read \(i\ne1\) since \(d_i\) is then among the factors. The Chinese remainder conclusion follows by summing the chosen multiples.
~~~~

**Evidence**

~~~~text
The sum is always an ideal. In the product \(j\) is a bound index and \(i=1\) must be excluded since \(b_1\) is one modulo \(\mathfrak m_1\).
~~~~

**Scope**  
Used in the resolution argument · lem:c3-d16-level

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · MK16

## RES-MK12

**Documented** · misprint

Lemma~3.22, p.~33, opening of the proof before the orbits \\(X\_i\\). Compare the distinct norm issue in MK2.

*Version*  
Fall 2018, full author PDF of 26 June 2019

**Reading or claim**

~~~~text
The ideals are \(\mathfrak m_0,\mathfrak m_1\) but the excluded equality uses \(\sigma(\mathfrak m_1)=\mathfrak m_2\).
~~~~

**Correction or proposal**

~~~~text
Exclude \(\sigma(\mathfrak m_0)=\mathfrak m_1\). If the two orbits met, composing one automorphism with the inverse of the other would contradict this exclusion. The corrected norm argument of MK2 then applies.
~~~~

**Evidence**

~~~~text
No third ideal is specified. The next step requires disjointness of the two orbits indexed by \(0,1\).
~~~~

**Scope**  
Used in the resolution argument · lem:c3-d16-level

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · MK12

## RES-MK4

**Documented** · misprint

Theorem~3.18, first proof line on p.~31 and first three displays on p.~32

*Version*  
Fall 2018, complete lecture notes

**Reading or claim**

~~~~text
In the proof of \(ef\le [L:K]\) the list \(x_1,\ldots,x_e\) ends with the value \(v(x_n)\). On p.~32 the printed \(b_{ij}\) is \((a_{ij}/a_{\hat i,\hat j})x_{\hat i}\), with \(b_{ij}x_i/x_{\hat i}\) in the first sum and \(b_{ij}x_i\) in the second. The excluded index is printed as \(i\ne\hat j\), and the final residue sum uses \(c_{ij}\).
~~~~

**Correction or proposal**

~~~~text
End at \(v(x_e)\). Divide the relation by \(a_{\hat i,\hat j}x_{\hat i}\), using \(d_{ij}=(a_{ij}/a_{\hat i,\hat j})(x_i/x_{\hat i})\) in both sums. All \(d_{ij}\) are integral by minimality and have strictly positive valuation for \(i\ne\hat i\) by distinct cosets. Hence \(\sum_j c_{\hat i,j}\overline y_j=0\) with \(c_{\hat i,j}=\overline{d_{\hat i,j}}\) in the base residue field and \(c_{\hat i,\hat j}=1\). This contradicts independence and proves the stated fundamental inequality.
~~~~

**Evidence**

~~~~text
The number of value cosets is \(e\), while \(n\) is unspecified. At a minimizing pair \((\hat i,\hat j)\) the printed coefficient in the first sum is \(x_{\hat i}\), which need not be a unit. In the second sum the off-row terms have one further factor \(x_{\hat i}\). A representative may be scaled by any base-field element without changing its coset. Thus these norm bounds and the residue comparison cannot follow with the inconsistent scaling.
~~~~

**Scope**  
Used in the resolution argument · thm:c7-frobenius-basis

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · MK4

## RES-MK13

**Documented** · false as stated

Theorem~3.24, p.~34, first assertion. See the strict inclusion convention on p.~2 and Example~1 on p.~5.

*Version*  
Fall 2018, full author PDF of 26 June 2019

**Reading or claim**

~~~~text
The target consists of valuation rings \(O\subset L\), a proper inclusion under the stated convention, with \(\mathfrak m_O\cap A=\mathfrak m_A\).
~~~~

**Correction or proposal**

~~~~text
Use \(O\subseteq L\), also in the extending-ring test on this page. The localization and corrected conjugacy conclusions then include the trivial case. For a nontrivial base valuation the issue is absent.
~~~~

**Evidence**

~~~~text
Take \(A=K=\mathbf Q\) with trivial valuation and \(L=\mathbf Q(\sqrt2)\). The notes explicitly allow this valuation ring. The integral closure is \(B=L\), with unique maximal ideal zero and \(B_{(0)}=L\), which the displayed target excludes.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-d16-level

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · MK13

## RES-MK14

**Documented** · misprint

\\S1.1, Example~4 following Definition~1.1, p.~3.

*Version*  
Fall 2018, full author PDF of 26 June 2019

**Reading or claim**

~~~~text
The first nonzero exponent \(m\) of a power series over \(F\) defines \(v:F[[T]]\to F\).
~~~~

**Correction or proposal**

~~~~text
Use \(v:F[[T]]\setminus\{0\}\to\mathbf Z\) and \(v(0)=+\infty\). Products add leading exponents in a domain, and sums cannot decrease the smaller exponent.
~~~~

**Evidence**

~~~~text
For \(F=\mathbf F_p\), its additive group cannot be ordered compatibly and the integers \(0,p\) have equal images there. The orders of \(1,T^p\) differ.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-d16-level

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · MK14

## RES-MK1

**Documented** · misprint

\\S2.2, Theorem 2.26, p.~19, Claim 1 statement, its first two proof lines and last assignment, Claim 2 first proof line and last assignment.

*Version*  
Fall 2018 lecture notes

**Reading or claim**

~~~~text
For a henselian \(K\) with residue field \(k\) of characteristic zero, the proof extends a residue section \(j:k_0\to K\) by a residue element \(x\in k\setminus k_0\). Claim 1 prints \(\widehat j:k_0(x)\to k\) and \(K_0=j(K)\). Claim 2 uses a lift \(y_0\in k\). Both proofs describe sending \(y\) to \(x\).
~~~~

**Correction or proposal**

~~~~text
Use \(K_0=j(k_0)\), \(y_0\in\mathcal O_K\) and \(\widehat j:k_0(x)\to K\) sending \(x\mapsto y\). For transcendental \(x\) any lift is transcendental over \(K_0\) by reduction of a nonzero polynomial over the section. For algebraic \(x\) the residue minimal polynomial has a simple root at \(x\) in characteristic zero, so Hensel supplies the lift for the polynomial with lifted coefficients. Theorem 2.26 stands.
~~~~

**Evidence**

~~~~text
The domain of \(j\) is \(k_0\), so \(j(K)\) is undefined in general. The residue map has domain the valuation ring of \(K\), so its chosen lift must lie there. The extended section must compose with residue to give the identity on \(k_0(x)\), making \(x\) the input and its lift \(y\) the output.
~~~~

**Scope**  
Used in the resolution argument · thm:offline-relative-residue-section

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · MK1
