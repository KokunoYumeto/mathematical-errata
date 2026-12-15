# Tien-Cuong Dinh; Viet-Anh Nguyen

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## TT-C7-SF-DINH-NGUYEN-HODGE-SIGN

**Documented** · An incorrect degree in the displayed sign. The local printed formula and positivity assertion are incompatible.

p.2, equation (1.2), primitive definition (1.1), Theorem 1.1

*Version*  
MPIM 2005-31 and arXiv:math/0501449v2 (14 April 2005)

**Reading or claim**

~~~~text
For a compact Kähler manifold of dimension \(n\), with \(m=p+q\le n\) and \(\Omega\) a product of \(n-m\) Kähler forms, the displayed Hermitian form is
\[
 Q([\alpha],[\beta])=
 i^{p-q}(-1)^{(n-m)(n-m-1)/2}
 \int_X\alpha\wedge\overline\beta\wedge\Omega.
\]
The next theorem asserts positive definiteness on the primitive subspace when all the Kähler forms coincide.
~~~~

**Correction or proposal**

~~~~text
For the order of factors \(\alpha\wedge\overline\beta\wedge\Omega\) used here, the classical Hodge--Riemann convention is
\[
 Q_{\mathrm{cl}}([\alpha],[\beta])=
 i^{p-q}(-1)^{m(m-1)/2}
 \int_X\alpha\wedge\overline\beta\wedge\Omega,
 \qquad m=p+q.
\]
This changes the control to \(Q_{\mathrm{cl}}(\alpha,\alpha)=2\). It restores the classical primitive sign. This local correction is not a new proof of the full mixed analytic theorem.
~~~~

**Evidence**

~~~~text
Take \(X=\mathbf P^1\times\mathbf P^1\), and let \(a,b\) be the pullbacks of the positive generators, normalized by
\[
 a^2=b^2=0,\qquad \int_Xab=1.
\]
The class \(h=a+b\) is Kähler. For \(n=2\), \(p=q=1\), the nonzero real class \(\alpha=a-b\) is primitive because
\[
 \alpha h=(a-b)(a+b)=0.
\]
Here \(\Omega=1\) and the printed scalar is \(+1\), whereas
\[
 Q(\alpha,\alpha)=\int_X(a-b)^2=-2.
\]
This is an exact counterexample to the positivity assertion with the printed convention. The formula was checked on the actual rendered p.~2 of both inspected preprints, so the defect is not an extraction artifact. Earlier notice: A bounded public search did not identify an explicit earlier correction. The author's publication list and the publisher's article page identify the journal version as \emph{Geometric and Functional Analysis} 16 (2006), 838--849, DOI 10.1007/s00039-006-0572-9. The publisher supplied only a subscription preview; the journal formula was not inspected. No priority claim or assertion about that typesetting is made.
~~~~

**Scope**

~~~~text
What still holds: The ordinary primitive weight-four middle-degree application in Proposition~\ref{prop:ch04-c7-hodge-lie-obstruction} is unaffected: there \(n=m=4\), and both sign exponents are even. That application uses only the classical theorem. The mixed theorem and its analytic proof have not been audited here, and the two preprints are one finding, not two mathematical decisions.
~~~~

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-809024026f5d50) · C7-SF-DINH-NGUYEN-HODGE-SIGN
