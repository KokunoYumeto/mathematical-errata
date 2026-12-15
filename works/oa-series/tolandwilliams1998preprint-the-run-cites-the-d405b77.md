# TolandWilliams1998preprint (the run cites the work by this key; the record gives no title)

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

6 documented

## OA7-C7-2191-01

**Documented** · arbitrary-output raw-integral scope failure

Original two-measure setup p2; Proposition1.2pp3–5; Proposition1.4p6, unqualified raw-integral boundedness conclusion.

*Version*  
Toland, J. F., &amp; Williams, D. (1998). On the Schur Test for L2-Boundedness of Positive Integral Operators and a Wiener-Hopf Example. University of Bath preprint maths9810. Findings are specific to this author preprint, not assumed to persist in the published edition.

**Reading or claim**

~~~~text
The printed raw-integral conclusions are stated for arbitrary two measure spaces. The proof on p.5 interchanges integrals globally and concludes a global output \(L^2\) norm bound.
~~~~

**Correction or proposal**

~~~~text
Do not infer the raw global assertion for arbitrary output measures. In the unweighted row/column setting used here, use the complete canonical-pairing/finite-piece-quotient result of2191, and assert global raw equality under semifinite output measure. The sigma-finite classical Schur estimate is unaffected by this counterexample. No blanket repair or full audit of all weighted propositions in the preprint is claimed.
~~~~

**Evidence**

~~~~text
Use input \(\Omega=[0,1]\) with Lebesgue measure and output \(\Gamma=[0,1]\) with Borel measure zero on relatively meager sets and \(\infty\) otherwise. Take a Borel meager conull \(N\subset\mathbb R\), and \(K(x,y)=\mathbf1_N(x+y)\). Every row has input integral one and every column has output integral zero. For \(h=1\), \(\mathcal Kh=1\) is finite everywhere and \(\mathcal K^\dagger\mathcal Kh=0\), so \(h\) belongs to the source domain \(D(\mathcal K^\dagger\circ\mathcal K)\) and satisfies its Proposition1.4 inequality with positive \(\Lambda=1\). Nevertheless \(\mathcal K1=1\) has infinite output \(L^2\) norm. For Proposition1.2, \(X=L^\infty(\Omega)\) has the stated properties (a)–(c), and \(\mathcal K^\dagger\mathcal K=0\) on \(X\), but \(\mathcal K\) does not map \(L^2(\Omega)\) into output \(L^2\). The full null/meager construction and original measure verification are written in draft2191; this is a raw/global defect, not failure of the canonical pairing operator.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2191-01

## OA7-C7-2191-03

**Documented** · repeated inequality direction

Proposition1.2 proof, p.4, symmetry sentence following the first displayed operator-norm inequality.

*Version*  
Toland, J. F., &amp; Williams, D. (1998). On the Schur Test for L2-Boundedness of Positive Integral Operators and a Wiener-Hopf Example. University of Bath preprint maths9810. Findings are specific to this author preprint, not assumed to persist in the published edition.

**Reading or claim**

~~~~text
The sentence invoking symmetry repeats \(\|\mathcal K^\dagger\|_2\le\|\mathcal K\|_2\) instead of the reverse inequality needed for equality.
~~~~

**Correction or proposal**

~~~~text
Reverse the second inequality, or swap its two sides, under the argument’s applicable integral/adjoint hypotheses. This repairs the local symmetry step only and does not repair the arbitrary-output issue inC7-2191-01.
~~~~

**Evidence**

~~~~text
The line before and the line after the symmetry phrase both display \(\|\mathcal K^\dagger\|_2\le\|\mathcal K\|_2\) in the actual page image. Interchanging \(\mathcal K\) and \(\mathcal K^\dagger\) yields \(\|\mathcal K\|_2\le\|\mathcal K^\dagger\|_2\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2191-03

## OA7-C7-2191-02

**Documented** · extra square on a composed operator norm

Proposition1.2proof, p4, displayed product-norm equality just before the only-if conclusion.

*Version*  
Toland, J. F., &amp; Williams, D. (1998). On the Schur Test for L2-Boundedness of Positive Integral Operators and a Wiener-Hopf Example. University of Bath preprint maths9810. Findings are specific to this author preprint, not assumed to persist in the published edition.

**Reading or claim**

~~~~text
The display has \(\|\mathcal K^\dagger\circ\mathcal K\|_{\mathcal B(L^2)}^2=\|\mathcal K\|_2\|\mathcal K^\dagger\|_2\).
~~~~

**Correction or proposal**

~~~~text
Remove the square on the left: \(\|\mathcal K^\dagger\mathcal K\|=\|\mathcal K\|\|\mathcal K^\dagger\|=\|\mathcal K\|^2\) for a bounded Hilbert-space operator with its true adjoint. The last equality follows from the adjoint norm identity; the first follows by testing \(\langle\mathcal K^\dagger\mathcal Ku,u\rangle=\|\mathcal Ku\|^2\) and combining with submultiplicativity.
~~~~

**Evidence**

~~~~text
On a one-point counting-measure space let \(\mathcal K\) be multiplication by \(2\). The printed left side is \(16\) and the right side is \(4\). The proposition statement on p.3 has the correctly scaled relation.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2191-02

## OA7-C7-2191-04

**Documented** · missing nonnegative parameter restriction

Proposition1.4p6, first paragraph and its norm conclusion.

*Version*  
Toland, J. F., &amp; Williams, D. (1998). On the Schur Test for L2-Boundedness of Positive Integral Operators and a Wiener-Hopf Example. University of Bath preprint maths9810. Findings are specific to this author preprint, not assumed to persist in the published edition.

**Reading or claim**

~~~~text
The parameter \(\Lambda\) is allowed to be real, while the hypothesis uses \(\Lambda^2\) and the conclusion is \(\|\mathcal K\|_2\le\Lambda\).
~~~~

**Correction or proposal**

~~~~text
Require \(\Lambda\ge0\) in this first assertion, or state the norm bound as \(|\Lambda|\). The separate symmetric hypothesis \(\mathcal Kh\le\Lambda h\) has its own sign information. This local parameter repair does not remove the arbitrary-output defect.
~~~~

**Evidence**

~~~~text
On one point take \(\mathcal K=0\), \(h=1\), and \(\Lambda=-1\). All first-paragraph hypotheses hold, including \(0\le\Lambda^2h=1\), but the stated conclusion \(0\le-1\) is false. The example is \(\sigma\)-finite, independent of C7-2191-01.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2191-04

## OA7-C7-2191-05

**Documented** · missing coupling condition in equality case

Remark immediately following Proposition1.4, p.6, claimed exclusion of the endpoint eigenvalue for a Schur test function outside the Hilbert space.

*Version*  
Toland, J. F., &amp; Williams, D. (1998). On the Schur Test for L2-Boundedness of Positive Integral Operators and a Wiener-Hopf Example. University of Bath preprint maths9810. Findings are specific to this author preprint, not assumed to persist in the published edition.

**Reading or claim**

~~~~text
The remark claims that a positive Schur test function \(h\notin L^2\) prevents \(\Lambda\) from being an \(L^2\) eigenvalue, arguing that equality in rowwise Cauchy–Schwarz forces a global scalar multiple of \(h\).
~~~~

**Correction or proposal**

~~~~text
Delete the unqualified eigenvalue-exclusion remark. The valid local equality statement makes \(u/h\) constant on each nonzero row support with its weight \(K(x,y)h(y)\,d\mu(y)\); that does not make the constants identical on different uncoupled supports. A stronger global conclusion requires an additional verified connectivity or positivity hypothesis; none is silently added here.
~~~~

**Evidence**

~~~~text
Take both spaces to be \(\mathbb N\) with counting measure, \(K(i,j)=\delta_{ij}\), \(h(j)=1\), and \(\Lambda=1\). This is a \(\sigma\)-finite nonnegative symmetric kernel; \(h\notin\ell^2\), \(\mathcal Kh=h\), \(\mathcal K^\dagger\mathcal Kh=h\), and \(h\) is in all required raw domains. The bounded operator is the identity on \(\ell^2\), so each coordinate vector is a nonzero eigenvector for \(\Lambda=1\). Rowwise equality only compares one point in this example.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2191-05

## OA7-C7-2191-06

**Documented** · composition label duplicated in the symmetry discussion

p3, sentence immediately before the operator-norm notation preceding Proposition1.2.

*Version*  
Toland, J. F., &amp; Williams, D. (1998). On the Schur Test for L2-Boundedness of Positive Integral Operators and a Wiener-Hopf Example. University of Bath preprint maths9810. Findings are specific to this author preprint, not assumed to persist in the published edition.

**Reading or claim**

~~~~text
The two supposedly interchanged compositions in the sentence are both written \(\mathcal K^\dagger\circ\mathcal K\).
~~~~

**Correction or proposal**

~~~~text
Change the second composition to \(\mathcal K\circ\mathcal K^\dagger\). The statement then names the two operators on the two different \(L^2\) spaces; no theorem strength changes.
~~~~

**Evidence**

~~~~text
The actual p.3 image repeats the same order twice, while the previous paragraph defines \(D(\mathcal K^\dagger\circ\mathcal K)\) and the analogous \(D(\mathcal K\circ\mathcal K^\dagger)\), and the proposition’s final equality uses both.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2191-06
