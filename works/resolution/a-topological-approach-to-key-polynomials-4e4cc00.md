# A topological approach to key polynomials

Enric Nart, Josnei Novacoski and Giulio Peruginelli

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

10 documented

## RES-NNP10

**Documented** · missing hypothesis

Choice of value group on p.~1, description of inner nodes on p.~4, Theorem~2.2(d) on p.~5, Proposition~5.2 on pp.~17--18 and Corollary~5.4 on p.~18.

*Version*  
arXiv:2404.08357v2, 28 January 2026

**Reading or claim**

~~~~text
The stated ambient group is a divisible ordered abelian group \(\Lambda\) containing \(v\overline K\). The equivalence of being a leaf with having no key polynomials, the union over larger valuations, and the test for existence of such a valuation require an available strict increase.
~~~~

**Correction or proposal**

~~~~text
Specify \(\Lambda\ne\{0\}\) in the statements requiring a larger node. This only concerns the degenerate convention for ordered groups. It imposes no nontriviality on the ground valuation. If \(\Lambda=\{0\}\), the description of key polynomials by minimal degrees in open classes still follows directly, since these classes are singletons and key polynomials are monic irreducibles in \(K[x]\).
~~~~

**Evidence**

~~~~text
If the zero ordered group is allowed, take a trivially valued field \(K\) and \(\Lambda=\{0\}\). The unique node \(\mu\) is the trivial valuation on \(K(x)\), maximal yet residue-transcendental. Its graded algebra is \(K[x]\), where \(x\) generates a prime ideal with no nonzero constant. Thus \(x\in\operatorname{KP}(\mu)\), but the union over \(\eta>\mu\) is empty. Also \(x\) has a root in \(B^\circ(0,0)=\{0\}\), while no larger valuation exists.
~~~~

**Scope**  
Used in the resolution argument · lem:c7-disc-degree

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · NNP10

## RES-NNP8

**Documented** · gap in a proof

Corollary~3.10, p.~10, last displayed calculation. Compare the root set \\(Z(f)\\) in Theorem~2.6 on p.~6.

*Version*  
arXiv:2404.08357v2, 28 January 2026

**Reading or claim**

~~~~text
The calculation writes \(\mu(f)=\sum_{b\in Z(f)}\bar\mu(x-b)=\sum_{b\in Z(f)}v(a-b)=v(f(a))\) for an arbitrary polynomial with no root in \(B(a,\delta)\).
~~~~

**Correction or proposal**

~~~~text
Write \(f=c\prod_{b\in Z(f)}(x-b)^{m_b}\). Both sums need the initial term \(vc\) and weights \(m_b\). Since \(v(a-b)<\delta\) on the root set, each \(\bar\mu(x-b)=v(a-b)\), giving the stated conclusion unchanged.
~~~~

**Evidence**

~~~~text
Let \(\mu=v_{0,0}\) over \(\mathbf Q_3\), \(v(3)=1\). The root \(1/3\) lies outside the closed unit ball. For \(3(x-1/3)\), both outside values in the chain are \(0\), while the middle sums give \(-1\). For \((x-1/3)^2\), both outside values are \(-2\), while a sum over the set of distinct roots gives \(-1\).
~~~~

**Scope**  
Used in the resolution argument · lem:c7-disc-degree

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · NNP8

## RES-NNP9

**Documented** · misprint

Corollary~3.13, proof p.~11, display after the invocation of reference~\[18\], Proposition~5.6. Compare Definition~2.1, p.~5.

*Version*  
arXiv:2404.08357v2, 28 January 2026

**Reading or claim**

~~~~text
For the irreducible factor \(F\) over the henselization the first clause reads \(\operatorname{in}_{\mu^h}F\in\operatorname{KP}(\mu^h)\).
~~~~

**Correction or proposal**

~~~~text
One can omit the first clause in this proof. The unit condition for \(f/F\) and Corollary~3.10 exclude any optimizing root from this quotient, directly also when it is constant. The decomposition group acts transitively on the roots of \(F\) over the henselization, as used in the conclusion. This leaves the orbit conclusion intact.
~~~~

**Evidence**

~~~~text
The initial coefficient belongs to the graded algebra. The set of key polynomials in Definition~2.1 consists of monic polynomials in the polynomial ring. The proof only uses the second clause, that the initial coefficient of \(f/F\) is a unit.
~~~~

**Scope**  
Used in the resolution argument · lem:c7-disc-degree

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · NNP9

## RES-NNP2

**Documented** · gap in a proof

Corollary~5.4, p.~18, final two proof lines. Compare the monomial valuation on p.~2, (1), and the value codomain on p.~4.

*Version*  
arXiv:2404.08357v2, 28 January 2026

**Reading or claim**

~~~~text
For a root \(c\in B^\circ(b,\delta)\), the converse constructs \(\eta\) by using \(v(c-b)\) as the monomial parameter at \(b\).
~~~~

**Correction or proposal**

~~~~text
In a nonzero ordered ambient group \(\Lambda\) take any finite \(\epsilon\in\Lambda\) with \(\epsilon>\delta\). Since \(b\in B(a,\delta)\), the two monomial valuations with parameter \(\delta\) agree. Raising that parameter at \(b\) gives a strict increase on \(x-c\) and no decrease on other factors, so the restriction increases on \(f\). The assertion follows, including \(c=b\).
~~~~

**Evidence**

~~~~text
For \(f=x\) and \(a=b=c=0,\ \delta=0\) over \(\mathbf Q_3\), one has \(c\in B^\circ(b,\delta)\) but \(v(c-b)=\infty\). This would give \(x\) infinite value. The valuations in \(\mathcal V\) are valuations on \(K(x)\) and have trivial support on \(K[x]\).
~~~~

**Scope**  
Used in the resolution argument · lem:c7-disc-degree

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · NNP2

## RES-NNP1

**Documented** · missing hypothesis

Lemma~5.3, p.~18, and Proposition~6.1, pp.~20--21. Compare trivial support on p.~4, Lemma~2.4(ii), p.~5, and Remark~6.3, p.~21.

*Version*  
arXiv:2404.08357v2, 28 January 2026

**Reading or claim**

~~~~text
For \(f\in K[x]\) the first statement equates \(\mu(f)<\eta(f)\) to existence of a root in the indicated open ball. The second equates instability in an increasing family with a root in the intersection of the closed balls.
~~~~

**Correction or proposal**

~~~~text
Require \(f\ne0\) in both equivalences and in the corresponding unstable-root description of Remark~6.3. For the first, factor over the algebraic closure. All factor values are nondecreasing and precisely the factors with roots in the open class increase. For the second, a root in every ball contributes a strictly increasing value, while a finite set of roots disjoint from the intersection misses every sufficiently late ball and all values then stabilize. The monic key-polynomial conclusions are unaffected.
~~~~

**Evidence**

~~~~text
Over \(\mathbf Q_3\), \(v(3)=1\), take \(\mu=v_{0,0}\) and \(\eta=v_{0,1}\) restricted to the ground polynomial ring. The zero polynomial vanishes at \(0\in B^\circ(0,0)\), yet \(\mu(0)=\eta(0)=\infty\). For the increasing family \(v_{0,i}\) with \(i=1,2,\ldots\), the intersection contains \(0\), and the values of the zero polynomial are constant. The proof on p.~21 uses finiteness of the zero set.
~~~~

**Scope**  
Used in the resolution argument · lem:c7-disc-degree

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · NNP1

## RES-NNP4

**Documented** · misprint

Lemma~5.7, p.~19, first proof sentence, compared with Definition~2.3 on p.~5 and Corollary~5.6, (11), p.~19.

*Version*  
arXiv:2404.08357v2, 28 January 2026

**Reading or claim**

~~~~text
The test for membership in \(\mathbf t(\mu,\eta)\) is written with \(\mu(f)<\nu(f)\).
~~~~

**Correction or proposal**

~~~~text
Read \(\mu(f)<\eta(f)\), retaining the monic and least-degree requirements in Definition~2.3. Lemma~5.3 for this fixed \(\eta\) then identifies the class exactly as stated.
~~~~

**Evidence**

~~~~text
The pair supplied by the lemma is \(\mu,\eta\). There is no \(\nu\) in its hypotheses. Different larger valuations can test different classes. For instance with \(\mu=v_{0,0}\) over \(\mathbf Q_3\), the polynomial \(x\) increases for \(v_{0,1}\) but not for \(v_{1,1}\).
~~~~

**Scope**  
Used in the resolution argument · lem:c7-disc-degree

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · NNP4

## RES-NNP6

**Documented** · gap in a proof

Lemma~5.8, proof p.~19, first paragraph and last line on that page. Compare (1) p.~2, \\S2.3 p.~7 and Corollary~3.13 p.~11.

*Version*  
arXiv:2404.08357v2, 28 January 2026

**Reading or claim**

~~~~text
The forward implication sets \(\epsilon=v(c-\sigma(d))\) for equal open classes. The converse takes a valuation-transcendental \(\eta\) above \(\mu\) in the common direction and invokes Theorem~3.1 for an extension \(v_{b,\epsilon}\) with \(\epsilon\in\Gamma\).
~~~~

**Correction or proposal**

~~~~text
For the first implication use any finite \(\epsilon>\delta\) in nonzero \(\Lambda\). Both roots lie in the fixed open class, as required by Lemma~5.7. In the converse use \(\epsilon\in\Lambda\) with \(\epsilon>\delta\). Theorem~3.1 gives a compatible extension, and the root selection on p.~20 uses that the optimizing roots of a key polynomial form one decomposition-group orbit by Corollary~3.13. This leaves the criterion in Lemma~5.8 unchanged.
~~~~

**Evidence**

~~~~text
Work over \(\mathbf Q_3\) with \(\Gamma=\mathbf Q\), \(\Lambda=\mathbf R\) and \(\mu=v_{0,0}\). Take \(c=d=0\), \(f=g=x\), \(\sigma=1\). These satisfy the hypotheses, but the first prescription gives infinity. Conversely \(\eta=v_{0,\sqrt2}\) is value-transcendental in the indicated direction with \(x\) of least possible degree. For \(\epsilon\in\Gamma\) and \(b\in\overline K\) the value \(\min\{\epsilon,vb\}\) of \(x\) would be rational.
~~~~

**Scope**  
Used in the resolution argument · lem:c7-disc-degree

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · NNP6

## RES-NNP7

**Documented** · missing hypothesis

Proposition~3.8 and Corollary~3.10, p.~10. Compare the initial coefficient convention on p.~5, \\S2.2 and Theorem~2.6, p.~6.

*Version*  
arXiv:2404.08357v2, 28 January 2026

**Reading or claim**

~~~~text
Proposition~3.8 includes \(\epsilon_\mu(f)\) under the quantifier over every \(f\in K[x]\). Corollary~3.10 tests the initial coefficient for the same unrestricted range and its proof first writes \(\epsilon_\mu(g)\).
~~~~

**Correction or proposal**

~~~~text
Use nonconstant \(f\) in Proposition~3.8 and in the proof of Corollary~3.10 via that proposition. Read \(\epsilon_\mu(f)\) there. The corollary applies to \(f\ne0\), since a nonzero constant has an invertible initial coefficient, no roots and the asserted evaluation value. In applications to a constant quotient one may simply use the absence of roots. Neither change affects positive-degree key polynomials.
~~~~

**Evidence**

~~~~text
On p.~6 the function \(\epsilon_\mu\) is defined for nonconstant polynomials. For \(1\) all positive derivatives vanish and there is no optimizing root. For \(0\) the expression would even involve \(\infty-\infty\), and the initial coefficient is defined on p.~5 only for nonzero polynomials. There is no \(g\) in the hypotheses of Corollary~3.10.
~~~~

**Scope**  
Used in the resolution argument · lem:c7-disc-degree

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · NNP7

## RES-NNP5

**Documented** · gap in a proof

Proposition~5.2, pp.~17--18, opening proof paragraph above (9). Compare the definitions of \\(\\Gamma\\) and \\(\\Lambda\\) on p.~1.

*Version*  
arXiv:2404.08357v2, 28 January 2026

**Reading or claim**

~~~~text
For an arbitrary key polynomial \(\phi\), the proof chooses \(\gamma\in\Gamma\) with \(\gamma>\mu(\phi)\). Here \(\Gamma=v\overline K\) is embedded in a divisible ordered abelian group \(\Lambda\).
~~~~

**Correction or proposal**

~~~~text
Choose \(\gamma>\mu(\phi)\) in \(\Lambda\), possible whenever \(\Lambda\ne\{0\}\). The ordinary augmentation (9) only needs this larger ambient parameter. It increases on \(\phi\) and agrees in lower degree, so the same proof gives Proposition~5.2.
~~~~

**Evidence**

~~~~text
Use \(K=\mathbf Q_3\) with \(v(3)=1\), \(\Gamma=\mathbf Q\) embedded as the second coordinate of the lexicographically ordered \(\Lambda=\mathbf Q\oplus\mathbf Q\). For \(\mu=v_{0,(1,0)}\), \(\phi=x\) is a key polynomial. Indeed the graded algebra is the polynomial ring over \(\operatorname{gr}_vK\) in the initial form of \(x\), by the defining minimum, and its variable generates a prime ideal containing no nonzero constant. But \(\mu(x)=(1,0)\) exceeds every element of \(\Gamma\).
~~~~

**Scope**  
Used in the resolution argument · lem:c7-disc-degree

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · NNP5

## RES-NNP3

**Documented** · gap in a proof

Theorem~5.5, statement p.~18 and first proof paragraph p.~19. Compare Corollary~5.4 and Lemma~5.3, p.~18, and Definition~2.3, p.~5.

*Version*  
arXiv:2404.08357v2, 28 January 2026

**Reading or claim**

~~~~text
After fixing \(\eta>\mu\), the proof appeals to Corollary~5.4 to describe the polynomials increasing for that \(\eta\) by a root in \(B^\circ(b,\delta)\) for some \(b\in B(a,\delta)\). That corollary quantifies over the larger valuation as well.
~~~~

**Correction or proposal**

~~~~text
For each key polynomial choose its ordinary augmentation in Proposition~5.2 using a larger parameter in nonzero \(\Lambda\). Extend compatibly as in Theorem~3.1 to \(v_{b,\epsilon}\), with \(\epsilon>\delta\) and \(b\in B(a,\delta)\). For this fixed class Lemma~5.3 gives exactly the nonzero polynomials increasing in the direction. A monic polynomial of least degree among them must be the minimal polynomial of a root of least degree in that class. The converse takes a larger parameter at that root as on p.~19. Theorem~5.5 stands.
~~~~

**Evidence**

~~~~text
Over \(\mathbf Q_3\) let \(\mu=v_{0,0}\) and \(\eta=v_{0,1}\) on ground polynomials, with \(v(3)=1\). The polynomial \(x-1\) has a root in \(B^\circ(1,0)\) and \(1\in B(0,0)\), but \(\mu(x-1)=\eta(x-1)=0\). Interpreting \(b\) as fixed by \(\eta\) gives the right condition, yet requires more than the quoted corollary.
~~~~

**Scope**  
Used in the resolution argument · lem:c7-disc-degree

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · NNP3
