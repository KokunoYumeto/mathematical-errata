# A Proof of L²-Boundedness for Magnetic Pseudodifferential Super Operators via Matrix Representations With Respect to Parseval Frames

Gihyun Lee and Max Lein

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

5 documented

## OA7-C6-2131-05

**Documented** · analysis range for a redundant complex frame

Corollary 3.3(1), p. 19, A446–456, M1048–1058. Compare §2.1 A170–177 and (3.2) A406.

*Version*  
G. Lee and M. Lein, arXiv:2405.19964v1, May 2024. A denotes the author preprint as rendered in arXiv HTML, M the indexed PDF in the Max Planck repository. Readings compared to the arXiv PDF. · 2024, arXiv:2405.19964v1

**Reading or claim**

~~~~text
With the ordinary coordinate inclusion, the stated range \(R\otimes R\), for \(R=\mathfrak u_2(H)\), requires conjugation in its second factor.
~~~~

**Correction or proposal**

~~~~text
Use \(R\otimes\overline R\) with coordinatewise conjugation. Rank-one maps yield tensor products of an analysis vector and a conjugated analysis vector. Their span is dense in this closed range. For an orthonormal basis both spaces are the full coordinate space.
~~~~

**Evidence**

~~~~text
In \(\ell^2\) take \(G_1=e_1/\sqrt2,\ G_2=i e_1/\sqrt2\) and \(G_{n+1}=e_n\) for \(n\ge2\). This Parseval frame meets the infinite-dimensional assumption and can be reindexed on the integers. Every vector in \(R\) has second coordinate \(-i\) times the first. The first row of the coefficient matrix of projection onto \(e_1\) starts with \((1,i)/2\), so it does not satisfy that relation.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2131-05

## OA7-C6-2131-01

**Documented** · institution spelling in both electronic readings

Title page affiliation, M11–14, arXiv PDF lines 14–17.

*Version*  
G. Lee and M. Lein, arXiv:2405.19964v1, May 2024. A denotes the author preprint as rendered in arXiv HTML, M the indexed PDF in the Max Planck repository. Readings compared to the arXiv PDF. · 2024, arXiv:2405.19964v1

**Reading or claim**

~~~~text
The second affiliation says “Postdam”.
~~~~

**Correction or proposal**

~~~~text
Read Potsdam.
~~~~

**Evidence**

~~~~text
The street address below gives Potsdam and the institutional email has the same letter order.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2131-01

## OA7-C6-2131-02

**Documented** · prose in the frame comparison

§2.1 A164, §3 A398, §3.1.1 A412 and M941–943, 988–989.

*Version*  
G. Lee and M. Lein, arXiv:2405.19964v1, May 2024. A denotes the author preprint as rendered in arXiv HTML, M the indexed PDF in the Max Planck repository. Readings compared to the arXiv PDF. · 2024, arXiv:2405.19964v1

**Reading or claim**

~~~~text
The plural comparison with bases is singular, a definite article is missing in the case at hand and the pronoun follows the adverb in the last clause introducing the short proof.
~~~~

**Correction or proposal**

~~~~text
Use “orthonormal bases”, “for the case” and “give it here”.
~~~~

**Evidence**

~~~~text
The paragraph concerns Parseval frames generally. The later phrases refer to the present case and the proof.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2131-02

## OA7-C6-2131-03

**Documented** · mode of summation for other Schatten exponents

§3.1 (3.1)–(3.2), pp. 17–18, A403–410.

*Version*  
G. Lee and M. Lein, arXiv:2405.19964v1, May 2024. A denotes the author preprint as rendered in arXiv HTML, M the indexed PDF in the Max Planck repository. Readings compared to the arXiv PDF. · 2024, arXiv:2405.19964v1

**Reading or claim**

~~~~text
The general Banach norm convergence preceding the Hilbert–Schmidt case needs an ordering, such as rectangular truncation. It need not hold as unconditional summation of individual matrix units for \(p=1\).
~~~~

**Correction or proposal**

~~~~text
Take finite rectangles first. For an orthonormal basis the sums are two-sided projection compressions and converge by finite-rank approximation. For a Parseval frame replace each projection by its positive contractive partial frame operator converging strongly to the identity. The Hilbert–Schmidt assertion uses square-summable coefficients and is unaffected.
~~~~

**Evidence**

~~~~text
Use an orthonormal basis partitioned into blocks of size \(N_m=4^m\), \(m\ge1\). In block \(m\) put the all-ones matrix scaled by \(2^{-m}/N_m\). Its trace norm is \(2^{-m}\), so the block sum is trace class. Give its entries signs from a Hadamard matrix, obtained by tensor powers of the two-by-two sign matrix with orthogonal rows. The signed block has \(N_m\) singular values \(2^{-m}/\sqrt{N_m}\), hence trace norm one. Some subset of that block has sum of trace norm at least one half, since the signed sum is the difference of two subset sums. This violates the unconditional Cauchy criterion.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2131-03

## OA7-C6-2131-04

**Documented** · complex tensor convention

§3.1.1 Proposition 3.2 proof, pp. 18–19, A435–445, M1027–1046.

*Version*  
G. Lee and M. Lein, arXiv:2405.19964v1, May 2024. A denotes the author preprint as rendered in arXiv HTML, M the indexed PDF in the Max Planck repository. Readings compared to the arXiv PDF. · 2024, arXiv:2405.19964v1

**Reading or claim**

~~~~text
An abstract isometry with the tensor square is possible, but using the same complex frame in each slot without conjugation does not by itself give the coefficients (3.2).
~~~~

**Correction or proposal**

~~~~text
Use \(H\otimes\overline H\) and the frame \(G_\alpha\otimes\overline{G_\beta}\), or use a specified conjugation and change the second frame accordingly. For a basis the matrix units give the unitary in (3).
~~~~

**Evidence**

~~~~text
With the convention linear second, \(z\mapsto x\langle y,z\rangle\) is linear in \(x\) and conjugate-linear in \(y\). Transferring the scalar \(i\) across raw tensor factors would change the sign of this operator.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2131-04
