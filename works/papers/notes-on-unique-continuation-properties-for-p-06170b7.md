# Notes on unique continuation properties for Partial Differential Equations – Introduction to the stability estimates for inverse problems

Vessella, Sergio

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 reported

## ART-5208ea12760

**Reported** · A nonharmonic lift on the ball detects the wrong sign in the Dirichlet forcing

Equation (4.3.11) and the definition of F after (4.3.12) · §3.11 pp. 191–193, full dual norm; §4.2 Theorem 4.2.1 pp. 222–224 and §4.3 pp. 227–230, (4.3.6), (4.3.10)–(4.3.12), and unnumbered F immediately after (4.3.12)

*Version*  
2023 · arXiv:2305.04765v1

**Reading or claim**

~~~~text
For boundary datum one on the unit ball and permitted lift $\Phi=2-|x|^2$, the incorrect sign produces $3-2|x|^2$ with $-\Delta u=4n$. The corrected weak problem gives $w=|x|^2-1$, $u=1$.
~~~~

**Evidence**

~~~~text
Take the unit ball in \(\mathbb R^n\), \(n\geq1\), \(A=I\), \(F=0\), boundary value one and the actual smooth lift
\[
 \Phi(x)=2-|x|^2,\quad \gamma\Phi=1,\quad
 \nabla\Phi=-2x,\quad -\Delta\Phi=2n.
 \tag{VE20}
\]
This is an admissible \(H^1\) lift. Its finite norm satisfies a lift bound for this datum with any constant at least \(\|\Phi\|_{H^1}/\|1\|_{H^{1/2}(\partial\Omega)}\). The denominator is nonzero. The example does not assert that the author selected this particular lift; it tests the displayed identity for a permitted nonharmonic lift.

The printed positive form equation makes \(w_+=1-|x|^2\) its unique zero-trace solution: \(\nabla w_+=\nabla\Phi\), so their form terms agree for every test. It then gives
\[
 u_+=w_++\Phi=3-2|x|^2,\qquad
 \gamma u_+=1,\qquad -\Delta u_+=4n\ne0.
 \tag{VE21}
\]
This violates the original homogeneous equation. With the corrected negative form, the actual zero-trace solution is
\[
 w_-=|x|^2-1,\qquad \nabla w_-=-\nabla\Phi,\qquad
 u_-=w_-+\Phi=1,\qquad -\Delta u_-=0.
 \tag{VE22}
\]
The test identities and weak uniqueness prove each solution assertion. Both traces and all factors \(2n,4n\) remain.

Both reconstructions have exactly the same prescribed boundary trace. Substituting each zero-trace correction checks the opposite gradients and the factors $2n,4n$ in every dimension.
~~~~

**Scope**  
Comparison with the cited version. A counterexample may concern one step or an interpretation of a statement.

[Source](../../SOURCES.md#src-1fcee0db6b9b39) · ball-counterexample-to-positive-dirichlet-lift-forcing · line 570 · [Original passage or record](https://arxiv.org/abs/2305.04765v1)
