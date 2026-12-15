# The Index of a Pair of Projections

Joseph E. Avron, Ruedi Seiler and Barry Simon

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

17 documented

## OA7-C6-2134-10

**Documented** · domain and orthogonal complement

Appendix A.1 p. 232, part (3) and both implications concerning (1).

*Version*  
Avron, Seiler and Simon, JFA 120 (1994), supplied journal scan. · J. Funct. Anal. 120 (1994), 220–237 · Journal of Functional Analysis120,220–237 · DOI:10.1006/jfan.1994.1031

**Reading or claim**

~~~~text
The lower bound and inverse are written on the whole kernel complement for a closed operator. The proof of (3) to (1) prints a star on the kernel.
~~~~

**Correction or proposal**

~~~~text
For a densely defined closed operator restrict the lower bound and bijection to \(\operatorname{Dom}T\cap(\ker T)^\perp\). Equip this domain with the graph norm or apply the closed graph theorem to the inverse into the ambient Hilbert space. Choose preimages in the kernel complement.
~~~~

**Evidence**

~~~~text
For the diagonal operator with entries \(n\) on its maximal domain in \(\ell^2\), the kernel is zero and \((1/n)\) is outside the domain. The dual of the kernel is not the subspace used to choose preimages.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2134-10

## OA7-C6-2134-11

**Documented** · interval notation

Appendix A.2, pp. 232–233, first line p. 233.

*Version*  
Avron, Seiler and Simon, JFA 120 (1994), supplied journal scan. · J. Funct. Anal. 120 (1994), 220–237 · Journal of Functional Analysis120,220–237 · DOI:10.1006/jfan.1994.1031

**Reading or claim**

~~~~text
The right endpoint of the spectral interval reads \(1/n-1\).
~~~~

**Correction or proposal**

~~~~text
Use \((1/n,1/(n-1)]\), \(n\ge2\). Select unit vectors for the nonzero spectral pieces in increasing index order. For infinite kernel take an orthonormal sequence there.
~~~~

**Evidence**

~~~~text
For \(n\ge2\) this gives empty intervals when the left endpoint is \(1/n\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2134-11

## OA7-C6-2134-24

**Documented** · domain qualification

Appendix Theorem A.7 and Lemma A.8 pp. 235–236, product expansion, compared to the definition on p. 233.

*Version*  
Avron, Seiler and Simon, JFA 120 (1994), supplied journal image. · J. Funct. Anal. 120 (1994), 220–237 · Journal of Functional Analysis120,220–237 · DOI:10.1006/jfan.1994.1031

**Reading or claim**

~~~~text
The appendix defines Fredholmness for closed operators. If the product argument is read in that generality, expanding the finite-rank corrections requires an extra domain check.
~~~~

**Correction or proposal**

~~~~text
The proof works for bounded maps, which suffice in the projection application. For densely defined closed Fredholm operators put \(R=\operatorname{Ran}B\). The closed graph of \(A\) intersected with \(R\oplus Z\) projects onto a closed subspace of \(Z\) because \(A\) has closed range and the domain restriction has finite codimension in the graph norm. Indeed, adding the finite-dimensional kernel keeps the restricted domain closed in that norm and \(A\) induces a homeomorphism on the quotient by its kernel. This is the range of \(AB\). Its graph is closed since it is the projection onto \(X\oplus Z\) of the closed composable triples and the missing middle variable is controlled modulo the finite-dimensional kernel of \(A\). More explicitly, split the middle variable as the bounded inverse on the range of \(A\) into the kernel complement applied to the last variable, plus a vector of \(\ker A\). The condition of lying in the graph of \(B\) is closed after adding the finite-dimensional space \(0\oplus\ker A\). Density follows by approximating in \(R\) by \(\operatorname{Dom}A\cap R\) and lifting with the bounded inverse on the kernel complement of \(B\). This intersection is dense in \(R\) by correcting the finitely many quotient coordinates with fixed domain vectors. The kernel dimension is \(\dim\ker B+\dim(R\cap\ker A)\), and the range codimension is \(\operatorname{codim}\operatorname{Ran} A+\operatorname{codim} R-\dim\ker A+\dim(R\cap\ker A)\), by passing to the finite-dimensional quotient by \(R\). Thus the index formula persists.
~~~~

**Evidence**

~~~~text
Take \(A=\operatorname{diag}(j)\) on its maximal domain in \(\ell^2(\mathbb N_{\ge1})\) and \(B=I-P_v\), with \(v\) a unit multiple of \((1/j)_j\). Both are Fredholm of index zero. The construction of Lemma A.8 allows \(U_1=A\), \(U_2=I\), \(F_2=-P_v\). Then \(U_1 F_2\) is undefined on \(v\), although \(ABv=0\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2134-24

## OA7-C6-2134-12

**Documented** · spectral argument

Corollary A.5 proof p. 234, first and second paragraphs.

*Version*  
Avron, Seiler and Simon, JFA 120 (1994), supplied journal scan. · J. Funct. Anal. 120 (1994), 220–237 · Journal of Functional Analysis120,220–237 · DOI:10.1006/jfan.1994.1031

**Reading or claim**

~~~~text
After establishing Fredholmness, the proof places zero in the resolvent or discrete spectrum of \(T(\lambda)\) itself. Its choice of the gap also uses a nonempty positive spectrum.
~~~~

**Correction or proposal**

~~~~text
Handle finite-dimensional spaces directly. In the remaining case use the positive gap at zero for \(T^*T\) and \(TT^*\). Locally in the path parameter take the same small spectral cut for both varying positive products. Their low spectral projections have locally constant finite ranks by continuity, and their nonzero multiplicities agree by A.3. Rank subtraction therefore gives a locally constant index.
~~~~

**Evidence**

~~~~text
The source and target may differ. Even on a single space, the unilateral shift is Fredholm with zero nonisolated in its spectrum. The zero operator on finite-dimensional spaces has no positive singular value.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2134-12

## OA7-C6-2134-08

**Documented** · missing dimension hypothesis

Example at the top of p. 227.

*Version*  
Avron, Seiler and Simon, JFA 120 (1994), supplied journal scan. · J. Funct. Anal. 120 (1994), 220–237 · Journal of Functional Analysis120,220–237 · DOI:10.1006/jfan.1994.1031

**Reading or claim**

~~~~text
The failure of the Fredholm property of \((P,R)\) is asserted for a separable starting space.
~~~~

**Correction or proposal**

~~~~text
Choose an infinite-dimensional separable starting space. Then the two adjacent compressions are isomorphisms and the end compression has infinite-dimensional kernel.
~~~~

**Evidence**

~~~~text
All maps between finite-dimensional spaces are Fredholm. Here the cross-compression is zero.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2134-08

## OA7-C6-2134-23

**Documented** · direction convention

Introduction p. 221, last paragraph.

*Version*  
Avron, Seiler and Simon, JFA 120 (1994), supplied journal image. · J. Funct. Anal. 120 (1994), 220–237 · Journal of Functional Analysis120,220–237 · DOI:10.1006/jfan.1994.1031

**Reading or claim**

~~~~text
The example calls the implementer \(U\) a left shift.
~~~~

**Correction or proposal**

~~~~text
Specify \(Ue_n=e_{n+1}\), equivalently \((Uu)_n=u_{n-1}\). This acts by left translation by the group generator, and gives the asserted trace one.
~~~~

**Evidence**

~~~~text
The two ranges start at indices zero and one. With the coordinate convention \((Lu)_n=u_{n+1}\), conjugation of the first projection by \(L\) gives the range starting at minus one.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2134-23

## OA7-C6-2134-06

**Documented** · one-sided Fredholm check

Proposition 3.1 converse p. 225, invocation of A.4 p. 233.

*Version*  
Avron, Seiler and Simon, JFA 120 (1994), supplied journal scan. · J. Funct. Anal. 120 (1994), 220–237 · Journal of Functional Analysis120,220–237 · DOI:10.1006/jfan.1994.1031

**Reading or claim**

~~~~text
The proof verifies exclusion of zero from the essential spectrum of \(C^*C\) alone before invoking A.4.
~~~~

**Correction or proposal**

~~~~text
Apply the same estimate after exchanging \(P,Q\), or observe that closed range follows from the first product and finite codimension from (3.2b) and (2) of the proposition. The remark on isolation still requires both multiplicity bounds.
~~~~

**Evidence**

~~~~text
That alone is insufficient. For \(P\) the projection onto the even coordinates and \(Q=I\) on \(\ell^2\), this product is the identity on the initial space but \(C\) has infinite codimension. The example violates the second endpoint requirement of the proposition.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2134-06

## OA7-C6-2134-05

**Documented** · missing equality

Proposition 3.1 proof p. 225, explanation of (3.2a).

*Version*  
Avron, Seiler and Simon, JFA 120 (1994), supplied journal scan. · J. Funct. Anal. 120 (1994), 220–237 · Journal of Functional Analysis120,220–237 · DOI:10.1006/jfan.1994.1031

**Reading or claim**

~~~~text
The left side of the condition on \((1-A)\varphi\) lacks a predicate.
~~~~

**Correction or proposal**

~~~~text
Insert \(=0\). The corresponding implication for \(1+A\) follows by exchange.
~~~~

**Evidence**

~~~~text
The two nonnegative summands have zero quadratic values exactly when their sum kills the vector.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2134-05

## OA7-C6-2134-04

**Documented** · absent spectral points

Proposition 3.1(1) p. 224, used also in Proposition 3.2 p. 225 and Theorem A.4 p. 233.

*Version*  
Avron, Seiler and Simon, JFA 120 (1994), supplied journal scan. · J. Funct. Anal. 120 (1994), 220–237 · Journal of Functional Analysis120,220–237 · DOI:10.1006/jfan.1994.1031

**Reading or claim**

~~~~text
The Fredholm criterion asks that \(1,-1\) be isolated points of the spectrum.
~~~~

**Correction or proposal**

~~~~text
Use absence or isolation at each endpoint, together with finite multiplicity. For A.4 use a gap in the punctured spectrum of each positive product, as in A.1(2).
~~~~

**Evidence**

~~~~text
For \(P=Q=I\) the compression is the identity, whereas neither endpoint belongs to the spectrum. Likewise the unilateral shift has \(T^*T=I\), and \(TT^*\) has an isolated zero. The claim in A.4 about isolation on both sides requires a convention about absent points.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2134-04

## OA7-C6-2134-09

**Documented** · missing compactness hypothesis

Proposition 5.1(a),(c) p. 229, proof by Theorem 3.4(c).

*Version*  
Avron, Seiler and Simon, JFA 120 (1994), supplied journal scan. · J. Funct. Anal. 120 (1994), 220–237 · Journal of Functional Analysis120,220–237 · DOI:10.1006/jfan.1994.1031

**Reading or claim**

~~~~text
Fredholmness of two successive pairs is used to infer the result for the product of the unitaries, and then for powers.
~~~~

**Correction or proposal**

~~~~text
For (a) require that at least one of the two successive projection differences be compact, as in 3.4(c). For (c) require \(P-UPU^{-1}\) compact. All successive differences are then compact by conjugation, and inverse powers use the reversed pair. No change is necessary in (b).
~~~~

**Evidence**

~~~~text
On two copies of \(\ell^2\), project onto the first copy and take both unitaries to be the same rotation by \(\pi/4\) on the two coordinates. Each succeeding compression is \(1/\sqrt{2}\) times a unitary. The doubled rotation sends the first copy to its orthogonal complement. The compression for the product, also for the square, is zero with infinite-dimensional kernel and cokernel.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2134-09

## OA7-C6-2134-07

**Documented** · grouping and order of compressions

Theorem 3.4(c) proof p. 226, final display.

*Version*  
Avron, Seiler and Simon, JFA 120 (1994), supplied journal scan. · J. Funct. Anal. 120 (1994), 220–237 · Journal of Functional Analysis120,220–237 · DOI:10.1006/jfan.1994.1031

**Reading or claim**

~~~~text
The middle expression groups the index around \(PQ\) only, followed by \(QR\). The compressed products in this line run in reverse pair order.
~~~~

**Correction or proposal**

~~~~text
Group the middle term as the index of \((PQ)(QR)\) on the indicated range spaces. Use part (a) to reverse all three pairs and cancel the signs. For compact \(Q-R\), exchange the outside projections first.
~~~~

**Evidence**

~~~~text
The desired quantity is an integer, whereas multiplication of the index by \(QR\) generally gives an operator. The pair convention takes \(QP\) from the range of \(P\) to the range of \(Q\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2134-07

## OA7-C6-2134-01

**Documented** · incorrect scalar

Theorem 4.2 proof, last two sentences p. 227.

*Version*  
Avron, Seiler and Simon, JFA 120 (1994), supplied journal scan. · J. Funct. Anal. 120 (1994), 220–237 · Journal of Functional Analysis120,220–237 · DOI:10.1006/jfan.1994.1031

**Reading or claim**

~~~~text
The scalar of \(B^2=I-A^2\) on the positive eigenspace is printed as \((1-\lambda)^2\).
~~~~

**Correction or proposal**

~~~~text
Use \(1-\lambda^2\) on both eigenspaces. The restriction in the reverse direction divided by this scalar inverts the forward map. Dividing both by its square root makes the restrictions mutually inverse isometries. Write the abbreviated positive eigenspace subscript as \(+\lambda\).
~~~~

**Evidence**

~~~~text
For two rank-one projections onto lines making angle \(\pi/6\) in the plane, \(A\) has trace zero and determinant \(-1/4\). At \(\lambda=1/2\), the scalar is \(3/4\), while the printed factor is \(1/4\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2134-01

## OA7-C6-2134-13

**Documented** · eigenvalue of the product versus its defect

Theorem A.6 pp. 234–235, example and construction of the special inverse.

*Version*  
Avron, Seiler and Simon, JFA 120 (1994), supplied journal scan. · J. Funct. Anal. 120 (1994), 220–237 · Journal of Functional Analysis120,220–237 · DOI:10.1006/jfan.1994.1031

**Reading or claim**

~~~~text
The example and the special-inverse calculation assign the finite algebraic multiplicities to eigenvalue one of \(ST,TS\).
~~~~

**Correction or proposal**

~~~~text
Use zero for the products or one for \(I-ST,I-TS\), including the special inverse. This agrees with (A.1).
~~~~

**Evidence**

~~~~text
In the example both products act as the identity from the third coordinate on. On the first two coordinates \(ST=\operatorname{diag}(0,1)\) and \(TS\) sends \(e_1\) to \(e_2\) and \(e_2\) to zero. Thus the algebraic dimensions one and two are at zero.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2134-13

## OA7-C6-2134-14

**Documented** · converse and perturbation detail

Theorem A.6 proof p. 235, first two paragraphs.

*Version*  
Avron, Seiler and Simon, JFA 120 (1994), supplied journal scan. · J. Funct. Anal. 120 (1994), 220–237 · Journal of Functional Analysis120,220–237 · DOI:10.1006/jfan.1994.1031

**Reading or claim**

~~~~text
The proof starts with a closed range and finite defects. The converse from a bounded inverse modulo compacts is implicit. The deformation step does not specify which sums of multiplicities are invariant.
~~~~

**Correction or proposal**

~~~~text
If \(I-ST\) is compact, an orthonormal sequence with \(T\varphi_n\to0\) would contradict compactness. Apply A.2 also to the adjoint using \(I-TS\). For the deformation compare the two compact defects inside a small circle about one excluding zero, with boundaries in both resolvent sets. Locally the two Riesz ranks are separately constant, and A.3(iv) cancels the other enclosed multiplicities. Their difference is therefore constant along the segment.
~~~~

**Evidence**

~~~~text
The inverse on the range alone does not prove closedness. For general perturbations individual multiplicities at a fixed point need not be constant.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2134-14

## OA7-C6-2134-15

**Documented** · domain reversal

Theorem A.7 pp. 235–236, enlarged spaces in the proof.

*Version*  
Avron, Seiler and Simon, JFA 120 (1994), supplied journal scan. · J. Funct. Anal. 120 (1994), 220–237 · Journal of Functional Analysis120,220–237 · DOI:10.1006/jfan.1994.1031

**Reading or claim**

~~~~text
The auxiliary maps are declared in the order \(\widetilde A:\widetilde X\to\widetilde Y,\ \widetilde B:\widetilde Y\to\widetilde Z\).
~~~~

**Correction or proposal**

~~~~text
Read \(\widetilde B:\widetilde X\to\widetilde Y\) and \(\widetilde A:\widetilde Y\to\widetilde Z\). Use \(y\) as first input for the latter. The displayed sum of indices then applies.
~~~~

**Evidence**

~~~~text
The compositions and the theorem use \(B:X\to Y\) followed by \(A:Y\to Z\). Their declared order need not type check when \(X,Y,Z\) differ.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2134-15

## OA7-C6-2134-02

**Documented** · homogeneity and spelling

§2 p. 223, between (2.5) and (2.6).

*Version*  
Avron, Seiler and Simon, JFA 120 (1994), supplied journal scan. · J. Funct. Anal. 120 (1994), 220–237 · Journal of Functional Analysis120,220–237 · DOI:10.1006/jfan.1994.1031

**Reading or claim**

~~~~text
The lower bound for \(\|Bu\|^2\) ends in \((1-\|A\|^2)\|u\|\). The sentence starts Sinced.
~~~~

**Correction or proposal**

~~~~text
Read Since and square the final norm. The self-adjoint lower-bounded operator \(B\) has closed dense range.
~~~~

**Evidence**

~~~~text
With \(P=Q=0\) and \(\|u\|=1/2\), the left side is \(1/4\), smaller than \(1/2\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2134-02

## OA7-C6-2134-03

**Documented** · reflection convention

§2 p. 224, Remark (3) following Theorem 2.3.

*Version*  
Avron, Seiler and Simon, JFA 120 (1994), supplied journal scan. · J. Funct. Anal. 120 (1994), 220–237 · Journal of Functional Analysis120,220–237 · DOI:10.1006/jfan.1994.1031

**Reading or claim**

~~~~text
The reflecting line for \(V=\operatorname{sgn}(I-P-Q)\) is described as the bisector at half the acute angle.
~~~~

**Correction or proposal**

~~~~text
The internal bisector is negated. In real coordinates adapted to these vectors, \(V\) fixes the external bisector. The reflection fixing the internal bisector is \(-V\), which gives the same conjugation.
~~~~

**Evidence**

~~~~text
For lines spanned by unit vectors \(u,v\) with inner product \(\cos\theta>0\), \(B(u+v)=-\cos\theta(u+v)\) while \(B(u-v)=\cos\theta(u-v)\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2134-03
