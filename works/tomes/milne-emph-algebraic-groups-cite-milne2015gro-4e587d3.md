# Milne, \\emph{Algebraic Groups} \\cite{Milne2015Groups}

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## T3B-sf-milne-affine-density

**Documented** · Missing hypothesis (affineness in the density assertion).

Aside~1.35, p.~25; conventions, p.~14; Section~3(g), paragraphs~3.26 and~3.33, p.~61

*Version*  
Version~2.00, 20 December 2015; SHA-256 \\nolinkurl{385dd0d5a65db056b5b1e5b15ec799245991b934ed308035dbe95375de8a0069}

**Reading or claim**

~~~~text
Aside~1.35 asserts rational-point density for every connected group variety over an infinite perfect field. The convention imposing affineness starts only after p.~161, so it does not restrict this aside.
~~~~

**Correction or proposal**

~~~~text
Add the hypothesis that the connected group variety is affine. This is the hypothesis of the cited paragraph~3.26. For the following bijection in the aside, requiring the ambient algebraic group to be affine is the simple correction. Alternatively, restrict the abstract subgroups to those closed in the topology on \(G(k)\) induced by the Zariski topology and having connected affine Zariski closure. The affine density theorem itself is imported from the cited human theorem, not reproved here.
~~~~

**Evidence**

~~~~text
\begin{counterexample}[An infinite perfect field with eight elliptic points]\label{ce:source-milne-affine-density} A connected group variety over an infinite perfect field can have only eight rational points and hence fail to have Zariski-dense rational points. \end{counterexample} \sourcecredit{The unrestricted assertion is \citet[Aside~1.35, p.~25]{Milne2015Groups}. The following complete C5 root counterexample uses properness, Frobenius factorization and Riemann--Hurwitz from the Stacks Project Authors, Tags~0BXZ (Lemma~53.2.2), 0CD2 (Proposition~53.13.7), and 0C1B (Section~53.12), at the exact inherited reading scopes; see also \citet[Section~53.12]{StacksRH}.} \begin{proof}\label{proof:source-milne-affine-density} Let \(t\) be transcendental over \(\mathbf F_5\), and set \[ k=\bigcup_{n\geq0}\mathbf F_5(t^{1/5^n}),\qquad E_0:\ y^2=x^3-x,\qquad E=E_0\times_{\mathbf F_5}k, \] where \(E_0\) denotes the smooth projective completion with its point at infinity. Its discriminant is \(64\), nonzero in \(\mathbf F_5\), so \(E_0\) is an elliptic curve. The field \(k\) is infinite. It is perfect: if an element is a rational function in \(t^{1/5^n}\), replacing that variable by \(t^{1/5^{n+1}}\) gives a fifth root, since the coefficients belong to \(\mathbf F_5\). We claim that \[ E(k)=E_0(\mathbf F_5),\qquad \#E(k)=8. \] Every point of \(E(k)\) is defined over some finite stage \(\mathbf F_5(u)\), where \(u=t^{1/5^n}\). Such a point gives a rational map \(\mathbf P^1_{\mathbf F_5}\dashrightarrow E_0\). Properness of \(E_0\), and regularity of the source curve at its missing points, extend this to a morphism. If it were nonconstant, remove its finite purely inseparable degree by factoring source Frobenius. The remaining nonconstant map has source a Frobenius twist of \(\mathbf P^1\), again \(\mathbf P^1\) over \(\mathbf F_5\), and is separable. The Riemann--Hurwitz formula, including the effective different divisor, would then give \[ -2=\deg(f)(2\cdot1-2)+\deg(\operatorname{Diff}(f))\geq0, \] a contradiction. These are the standard properness and curve-genus interfaces; no assertion about rational-point ranks is used. The morphism is therefore constant. The algebraic closure of \(\mathbf F_5\) inside \(\mathbf F_5(u)\) is \(\mathbf F_5\), so its constant value is an \(\mathbf F_5\)-point. This proves the claimed equality. The affine point counts for \(x=0,1,2,3,4\) are respectively \(1,1,2,2,1\); adding the point at infinity gives \(8\). The existing exact finite-field record checks these five counts and the nonzero discriminant. It does not purport to execute the preceding function-field proof. The finite set \(E(k)\) is closed and is a proper subset of the one-dimensional integral variety \(E\). Thus it is not Zariski dense, although \(k\) is infinite and perfect and \(E\) is a connected group variety. This refutes the unrestricted aside at its exact quantifiers. \end{proof}
~~~~

**Scope**

~~~~text
What still holds: None of the current effective-point proofs uses Aside~1.35. Lemma~\ref{lem:alp-no-cosets}, p.~\pageref{lem:alp-no-cosets}, uses the separate closure arguments of Lemma~1.26 and Proposition~1.31 over an algebraically closed field and the genus-one fact for a one-dimensional abelian variety. No current bound or mathematical status changes.
~~~~

**Attribution**  
The historical finite control checks only the discriminant and five finite-field counts; it does not execute the function-field proof. No later-edition, whole-book, or new independent-proof claim is made. The record points to check records of the run that this catalogue does not reproduce. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-b177ec7b6f52ee) · sf:milne-affine-density
