# The ring of adeles, strong approximation (18.785 Lecture25, November29,2021)

Andrew V. Sutherland

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 reported

## OA-S34

**Reported** · Source reading

The all-place unit box need not meet every adelic coset · printed p. 10

*Version*  
2021

**Reading or claim**

~~~~text
The all-place unit box need not meet every adelic coset
~~~~

**Evidence**

~~~~text
Sutherland (2021b), Theorem 25.16 proof, printed p. 10. The latter constructs a unit-box representative set only for the rational base field and obtains the general case by finite-dimensional transport. The proof of25.16 nevertheless uses that particular unit box for an arbitrary global field.

For an explicit counterexample take \(K=\mathbb Q(\sqrt{17})\). Give the adele \(a\) real coordinates \(\sqrt{17}/4\) and \(-\sqrt{17}/4\), and set every finite coordinate to zero. If \(a-x\) lay in the all-place unit box for some \(x\in K\), then the finite bounds would imply \(x\in\mathcal O_K\). Here \(\mathcal O_K=\mathbb Z[(1+\sqrt{17})/2]\), as in Milne's complete Example2.41, p39. Thus the difference of the two real embeddings of \(x\) is \(b\sqrt{17}\) for an integer \(b\). The two real error bounds would imply
\[
\left|\left(\frac12-b\right)\sqrt{17}\right|\le2,
\]
whereas the left side is at least \(\sqrt{17}/2>2\). This is impossible.

For completeness, the finite-integrality assertion here can be checked without any class-number assumption. Both conjugates of \(x\), viewed in an algebraic closure of each \(\mathbb Q_p\), have absolute value at most1. Their rational trace and norm are therefore \(p\)-integral for every prime, hence integers. Consequently \(x\) satisfies a monic polynomial over \(\mathbb Z\). If \(x=(m+b\sqrt{17})/2\), the trace gives \(m\in\mathbb Z\); the norm gives \(17b^2\in\mathbb Z\), which forces rational \(b\) to be integral because17 is square-free. This also proves directly the embedding-difference restriction used above.

The strong approximation theorem is true. Choose any compact \(C\) with \(\mathbb A_K=K+C\), available from cocompactness. Compactness puts \(C\) in one finite integral stage and bounds each coordinate. Let \(M_v\ge1\) be coordinate bounds, with \(M_v=1\) outside a finite set. In the Blichfeldt step impose \(\lVert u\rVert_v\le\epsilon_v/M_v\) at the finitely many approximation places and \(\lVert u\rVert_v\le1/M_v\) at the remaining constrained places, leaving one place free to make the adelic product sufficiently large. Lemma 25.14 supplies nonzero \(u\in K\). Since \(\mathbb A_K=K+uC\), the original decomposition proof now yields all required estimates. This repairs the proof without changing its conclusion. The valid Lemma 25.14 gives a strict-threshold comparison; it does not state the exact closed discriminant threshold of the current originals.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S34
