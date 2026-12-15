# Existence of unimodular triangulations --- positive results

Christian Haase, Andreas Paffenholz, Lindsay C. Piechnik and Francisco Santos

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

6 documented

## RES-HP3

**Documented** · missing hypothesis

Corollary 4.18, p.~77, pairwise condition and first sentence of the proof.

*Version*  
arXiv:1405.1687v3, 11 December 2017

**Reading or claim**

~~~~text
For the marked faces \(F_1,\ldots,F_N\) with nondegenerate box points, require \(\operatorname{conv}(F_i\cup F_j)\notin T\) for every pair \(i,j\in[N]\).
~~~~

**Correction or proposal**

~~~~text
Require \(i\ne j\). A simplex contains both faces precisely when their joint vertex set spans a face, so the open stars are disjoint for distinct marks. The individual refinements agree on common boundaries by the canonical boundary condition in Lemma 4.16.
~~~~

**Evidence**

~~~~text
Including \(i=j\) forces \(F_i\notin T\), impossible even for the single face in the first step of the proof of Theorem 4.19. The literal universal condition would make the nonempty cases vacuous.
~~~~

**Scope**  
Used in the resolution argument · thm:c3-d10-all

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · HP3

## RES-HP1

**Documented** · misprint

Definition 4.9, p.~69, and first display of the proof of Lemma 4.10 on p.~70.

*Version*  
arXiv:1405.1687v3, 11 December 2017

**Reading or claim**

~~~~text
For \(a_j=\sum_{i=1}^{j+1}e_i\) and barycentric coordinates \((x_0,\ldots,x_d)\), the first sum expressing the point \(x\) starts at \(j=1\).
~~~~

**Correction or proposal**

~~~~text
Use \(x=\sum_{j=0}^{d}x_ja_j=\sum_{i=1}^{d+1}e_i\sum_{j=i-1}^{d}x_j\), as required by the tail sum in the same display.
~~~~

**Evidence**

~~~~text
At the first vertex \(a_0=e_1\) only \(x_0\) is nonzero. The printed sum gives zero.
~~~~

**Scope**  
Used in the resolution argument · prop:c6-height-multiples

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · HP1

## RES-HP2

**Documented** · misprint

Proof of Lemma 4.10, second display on p.~70.

*Version*  
arXiv:1405.1687v3, 11 December 2017

**Reading or claim**

~~~~text
The pairing with \(e_j-e_i\) for \(1\le i<j\le d+1\) is identified with \(\sum_{k=i-1}^{j-2}x_k\).
~~~~

**Correction or proposal**

~~~~text
Subtracting the two tail sums gives \(\langle x,e_i-e_j\rangle=\sum_{k=i-1}^{j-2}x_k\). Negating a normal preserves the family of cutting hyperplanes at all integral levels. The canonical triangulation is unchanged.
~~~~

**Evidence**

~~~~text
At \(a_0=e_1\), for \(i=1,j=2\), the pairing is \(-1\) and the sum is \(1\).
~~~~

**Scope**  
Used in the resolution argument · prop:c6-height-multiples

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · HP2

## RES-HP5

**Documented** · gap in a proof

Proof of Theorem 4.11(3), pp.~70--71, interval weights. Compare the distinction for marked point configurations on p.~15.

*Version*  
arXiv:1405.1687v3, 11 December 2017

**Reading or claim**

~~~~text
The proof uses the squares of the interval functions on \(cP\cap\mathbf Z^d\) for the canonical refinement. It matters which points of a cell are marked for the weight calculation.
~~~~

**Correction or proposal**

~~~~text
Mark only the canonical vertices, the points with nonnegative integer barycentric numerators of sum \(c\). They agree on common faces. Equivalently lift every unused point strictly above the old lower hull. On marked points each interval function has values \(r/c\) for integral \(r\). The linear interpolation of the squared values has a strict slope change at each interior grid level. The sum of these convex interpolants on each parent gives the canonical cuts, since each canonical simplex has marked vertices and each interior wall changes at least one slope. A sufficiently small perturbation of the old regular lifting gives regularity. On unimodular parents all lattice points are already of this form.
~~~~

**Evidence**

~~~~text
If every ambient lattice point is marked, take \(c=1\) and the ordered segment \([0,2]\) in \(\mathbf Z\), triangulated by itself. For the interval consisting of its first vertex the squared values at \(0,1,2\) are \(0,1/4,1\). The midpoint lies strictly below the lifted chord. The resulting subdivision splits the segment, although its canonical refinement at \(c=1\) is trivial.
~~~~

**Scope**  
Used in the resolution argument · prop:c6-height-multiples

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · HP5

## RES-HP4

**Documented** · false as stated

Theorem 4.19, p.~77, and proof on p.~78.

*Version*  
arXiv:1405.1687v3, 11 December 2017

**Reading or claim**

~~~~text
The stated regular refinement of \(c^N T\) has maximum normalized volume strictly below the previous maximum \(V\), with no exclusion of \(V=1\).
~~~~

**Correction or proposal**

~~~~text
Apply the strict decrease only for \(V>1\), when a maximal simplex admits a nonzero box class. Stop the induction at \(V=1\), where the triangulation is already unimodular. The marked-parent argument of the article requires no strict decrease there.
~~~~

**Evidence**

~~~~text
For the triangulation of the unit lattice segment by itself, \(N=V=1\). For any allowed positive dilation, every nondegenerate lattice subsegment has integral length at least one. Moreover a unimodular simplex has no nonzero box class to start the proof.
~~~~

**Scope**  
Used in the resolution argument · thm:c3-d10-all

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · HP4

## RES-FO23

**Documented** · misprint

Theorem~4.19, p.~77, statement and first line of proof.

*Version*  
arXiv:1405.1687v3, 11 December 2017

**Reading or claim**

~~~~text
The list of maximal-volume simplices takes the verb \emph{is}, followed in the proof by \emph{apply apply}.
~~~~

**Correction or proposal**

~~~~text
Use \emph{are} and one occurrence of \emph{apply}.
~~~~

**Evidence**

~~~~text
The subject is plural and a single infinitive suffices. The mathematical scope issues are recorded in HP3 and HP4.
~~~~

**Scope**  
Used in the resolution argument · prop:c3-d10-closure

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · FO23
