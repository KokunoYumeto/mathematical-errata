# An algorithm for invariants of elementary abelian groups

Sasha Arasha, Marcus Cassell, Mal Dolorfino, Francesca Gandini, Gordie Novak, Daniel Qin and Sumner Strom

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

13 documented

## RES-ARG6

**Documented** · misprint

Proposition~20, p.~9 and Remark~22, p.~10.

*Version*  
arXiv:2605.19158v1, 18 May 2026

**Reading or claim**

~~~~text
The independence assumption is on the columns, for an \(n\) by \(m\) matrix with \(m-n\) proposed kernel vectors.
~~~~

**Correction or proposal**

~~~~text
Read rows as in Remark~22. Write the new set of indices as \(T\cup\{i\}\), with the omitted-column minors formed inside it.
~~~~

**Evidence**

~~~~text
When \(m>n\) there cannot be \(m\) independent columns. The construction selects only \(n\) of them.
~~~~

**Scope**  
Used in the resolution argument · prop:c8-graded

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · ARG6

## RES-ARG7

**Documented** · misprint

Proposition~20, p.~9, cofactor identity in the proof of (1).

*Version*  
arXiv:2605.19158v1, 18 May 2026

**Reading or claim**

~~~~text
The displayed determinant uses the restrictions of just the \(n\) rows to \(n+1\) columns.
~~~~

**Correction or proposal**

~~~~text
Put the restriction of row \(k\) first, followed by all restricted rows in order. The new determinant vanishes by repetition. This proves (1).
~~~~

**Evidence**

~~~~text
That array is rectangular. The product with row \(k\) is the Laplace expansion in a further row.
~~~~

**Scope**  
Used in the resolution argument · prop:c8-graded

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · ARG7

## RES-ARG8

**Documented** · false as stated

Proposition~20, p.~9, conclusion after (2), with the row convention of Remark~22.

*Version*  
arXiv:2605.19158v1, 18 May 2026

**Reading or claim**

~~~~text
Independence and the rank count are used to infer an integer basis of the kernel.
~~~~

**Correction or proposal**

~~~~text
The vectors give a rational basis. Saturate their span in the ambient integer lattice, or take a unit minor, in which case the unused coordinates give an integral inverse. For a modular kernel work with a minor nonzero in the residue field.
~~~~

**Evidence**

~~~~text
For \(W=(2,1,1)\) and \(T=\{1\}\), every integral combination of the cofactor vectors has even second and third entries, missing \((0,1,-1)\).
~~~~

**Scope**  
Used in the resolution argument · prop:c8-graded

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · ARG8

## RES-ARG11

**Documented** · misprint

Proposition~25, p.~11, last descent in the proof.

*Version*  
arXiv:2605.19158v1, 18 May 2026

**Reading or claim**

~~~~text
After all coefficients are taken divisible by \(p\), one of the same coefficients is asserted nonzero modulo \(p\).
~~~~

**Correction or proposal**

~~~~text
Use \(c_\alpha/p^k\) in the last nonvanishing assertion. This gives the stated independence.
~~~~

**Evidence**

~~~~text
The minimum \(k\) runs over the valuations of the nonzero coefficients. A coefficient attaining it becomes a unit only after division.
~~~~

**Scope**  
Used in the resolution argument · prop:c8-graded

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · ARG11

## RES-ARG13

**Documented** · false as stated

Proposition~27, p.~12, inclusion and reduction of the displayed exact sequence.

*Version*  
arXiv:2605.19158v1, 18 May 2026

**Reading or claim**

~~~~text
For \(M=\ker A\subseteq R^n\) the reduction \(M/pM\) is identified by inclusion with a subspace of \(\ker\bar A\).
~~~~

**Correction or proposal**

~~~~text
Lift a basis of the abstract quotient \(M/pM\). Its dimension equals \(\dim\ker\bar A\) over \(R=\mathbf Z/p^k\), where the dimension on the right is over the residue field. Pivot on an entry of least order, normalize its unit, and clear its row and column since that entry divides all the others. Repeat. Each unit pivot contributes zero, each pivot \(p^a\) with \(0<a<k\) contributes \(p^{k-a}R\), and each free column contributes \(R\). The last two types contribute one to each dimension. This saves the generator count and the abstract lifting step.
~~~~

**Evidence**

~~~~text
Let \(R=\mathbf Z/p^2\), \(A=(p)\). Then \(M=pR\) and \(pM=0\), but the map of \(M/pM\) to \(R/pR\) is zero. No lift of a nonzero residue solves the equation.
~~~~

**Scope**  
Used in the resolution argument · prop:c8-graded

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · ARG13

## RES-ARG5

**Documented** · gap in a proof

Remark~18, p.~9.

*Version*  
arXiv:2605.19158v1, 18 May 2026

**Reading or claim**

~~~~text
The indicated change to a negative basis vector by adding \((\alpha_i+c_ip)e_i\) is said to keep a lattice basis.
~~~~

**Correction or proposal**

~~~~text
Take a strictly positive lattice vector, for instance \(p(1,\ldots,1)\), and divide by the gcd of its lattice coordinates. Extend this primitive vector to a lattice basis by elementary integer operations. Add multiples of it to each other basis vector. This proves the existence assertion.
~~~~

**Evidence**

~~~~text
For two sign variables the parity lattice has basis \((-1,1),(2,0)\). The displayed change to the first coordinate produces an even number and leaves the second odd. Even simply adding multiples of \(p\) can lose the basis property. In \(2\mathbf Z\) replacing \(-2\) by \(4\) loses index two.
~~~~

**Scope**  
Used in the resolution argument · prop:c8-graded

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · ARG5

## RES-ARG4

**Documented** · missing hypothesis

Theorem~1, p.~2, with \\S\\S3.1, 3.3 and 4.1, pp.~7--12.

*Version*  
arXiv:2605.19158v1, 18 May 2026

**Reading or claim**

~~~~text
The seed count \(n-k\) for the kernel construction uses the number of displayed cyclic factors without a faithfulness assumption.
~~~~

**Correction or proposal**

~~~~text
Replace \(k\) by the row rank over \(\mathbf F_p\), equivalently work with the effective group as suggested in \S4.1. Lift a basis of the modular kernel, enumerate residues and adjoin pure powers. Every minimal exponent is among these by subtracting \(pe_i\) when possible. Discard zero and every decomposable exponent.
~~~~

**Evidence**

~~~~text
For the trivial action on two variables of \(C_p\), a single residue vector and the pure powers span at most one residue direction. Both standard vectors are required, also to recover the minimal generators.
~~~~

**Scope**  
Used in the resolution argument · prop:c8-graded

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · ARG4

## RES-ARG3

**Documented** · false as stated

Theorem~7, p.~6. Compare the introduction on p.~1.

*Version*  
arXiv:2605.19158v1, 18 May 2026

**Reading or claim**

~~~~text
The bound is written as \(\lvert\mathcal M\rvert\le |G|\) for a minimal generating set.
~~~~

**Correction or proposal**

~~~~text
Bound the degrees of the generators as on p.~1. In the diagonal abelian case a minimal invariant monomial has a minimal zero-sum list of characters, of length at most the group order by distinct partial sums.
~~~~

**Evidence**

~~~~text
Simultaneous sign change on two variables over the complex numbers has invariant quadrics \(x^2,xy,y^2\) and no invariant linear forms. Thus the augmentation ideal modulo its square has dimension at least three. The images of any generating family after subtraction of constants span that space, yet the group has order two.
~~~~

**Scope**  
Used in the resolution argument · prop:c8-graded

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · ARG3

## RES-ARG2

**Documented** · misprint

\\S2.3, p.~5, after the display defining the weight column.

*Version*  
arXiv:2605.19158v1, 18 May 2026

**Reading or claim**

~~~~text
The next sentence is joined to the variable \(x_j\).
~~~~

**Correction or proposal**

~~~~text
Insert a space after the full stop.
~~~~

**Evidence**

~~~~text
The following adverb introduces the analogous row definition.
~~~~

**Scope**  
Used in the resolution argument · prop:c8-graded

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · ARG2

## RES-ARG1

**Documented** · missing hypothesis

\\S2.3, p.~5, and \\S3.1, p.~7.

*Version*  
arXiv:2605.19158v1, 18 May 2026

**Reading or claim**

~~~~text
The weights are expressed using a chosen \(d_i\)-th root of unity, with existence of the weights for all the diagonal characters.
~~~~

**Correction or proposal**

~~~~text
Choose primitive roots. Then all characters of each cyclic factor are represented and their exponent vectors are well defined modulo its order. The powers called pure on p.~7 are specifically the \(p\)-th powers.
~~~~

**Evidence**

~~~~text
For the sign representation of \(C_2\) the choice \(1\) cannot express the sign, and the congruence on exponents would be lost.
~~~~

**Scope**  
Used in the resolution argument · prop:c8-graded

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · ARG1

## RES-ARG9

**Documented** · misprint

\\S3.3, p.~10, Lemma~23 and Proposition~24, pp.~10--11.

*Version*  
arXiv:2605.19158v1, 18 May 2026

**Reading or claim**

~~~~text
The weight matrix acting on the \(n\)-component column of exponents is called \(n\) by \(k\).
~~~~

**Correction or proposal**

~~~~text
Read \(k\) by \(n\), reducing exponents modulo \(p\). In the proof of Proposition~24 sum over the dimension of the kernel, equal to \(n-k\) for full row rank.
~~~~

**Evidence**

~~~~text
There is one test row per cyclic factor and one column per variable. With two variables and a single factor the printed dimensions do not allow the product.
~~~~

**Scope**  
Used in the resolution argument · prop:c8-graded

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · ARG9

## RES-ARG10

**Documented** · false as stated

\\S3.3, p.~10, before Lemma~23.

*Version*  
arXiv:2605.19158v1, 18 May 2026

**Reading or claim**

~~~~text
Independent seed residues and the pure powers are claimed to be minimal monomial generators.
~~~~

**Correction or proposal**

~~~~text
Take indecomposable nonzero invariant exponents as in ARG4. The generation of the integer lattice in Proposition~24 does not require monoid minimality.
~~~~

**Evidence**

~~~~text
For the \(C_3\) weights \(1,2\) the nonzero kernel vector \((2,2)\) is a basis of the kernel but gives the square of an invariant. A fixed variable is itself invariant and its cube is redundant.
~~~~

**Scope**  
Used in the resolution argument · prop:c8-graded

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · ARG10

## RES-ARG12

**Documented** · misprint

\\S4.1, p.~12, first paragraph.

*Version*  
arXiv:2605.19158v1, 18 May 2026

**Reading or claim**

~~~~text
The representation for the row-deletion reduction is written with a cyclic source.
~~~~

**Correction or proposal**

~~~~text
Use \((\mathbf Z/p)^k\). The weight kernel on exponents depends only on the row span. Equivalently the represented group has the same image after factoring by its kernel.
~~~~

**Evidence**

~~~~text
For two independent \(p\)-torsion rows the effective source has exponent \(p\) and rank two. A cyclic source cannot give that image.
~~~~

**Scope**  
Used in the resolution argument · prop:c8-graded

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · ARG12
