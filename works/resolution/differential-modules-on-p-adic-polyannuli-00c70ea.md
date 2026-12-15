# Differential modules on \\(p\\)-adic polyannuli

Kiran S. Kedlaya and Liang Xiao

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented

## RES-KX2

**Documented** · false as stated

Definition~1.2.6, p.~6, last display with the matrices \\(D\_n\\).

*Version*  
arXiv:0804.1495v4, 16 December 2008

**Reading or claim**

~~~~text
The formula uses an ordinary limit of the \(n\)-th roots of the matrix norms on a fixed basis.
~~~~

**Correction or proposal**

~~~~text
Use \(\limsup\) in the matrix term only. It is bounded by the operator spectral norm, which dominates the base spectral norm by iterating the commutator on scalar multiplications. The converse bound follows by expanding \(\partial^n(av)\) on basis vectors and bounding the resulting convolution by geometric majorants of any rate above both quantities.
~~~~

**Evidence**

~~~~text
Complete \(\mathbb Q_p(X)\) for the unit Gauss norm, with \(\partial=d/dX\). The Taylor coefficients have operator norm one by the polynomial estimate and formal inversion, testing on \(X^n\). In the natural rank-one module choose the basis \(f=\sum_{j\ge1}p^j X^{m_j}\) with \(m_1=p\), \(m_{j+1}=p^{m_j^2}\). Then \(|D_n||f|=|n!|\max_{m_j\ge n}|p|^j|\binom{m_j}n|\). At \(n=m_j\) the \(n\)-th roots of \(|D_n|\) tend to \(p^{-1/(p-1)}\). At \(n=m_j+1\), each surviving binomial has valuation at least \(m_j^2\), by extracting \(m_\ell/n\) for \(\ell>j\). These roots tend to zero.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-gauss-radius

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · KX2

## RES-KX3

**Documented** · missing hypothesis

Definition~1.2.8, p.~7, intrinsic radius after Hypothesis~1.2.5, p.~6.

*Version*  
arXiv:0804.1495v4, 16 December 2008

**Reading or claim**

~~~~text
The ratio of the base and module spectral norms is asserted to lie in \((0,1]\) for a bounded derivation.
~~~~

**Correction or proposal**

~~~~text
Assume a positive base spectral norm, ensured for a nonzero bounded base derivation by the estimate of Corollary~1.2.13 in the nonzero case. The chapter works directly with coefficient inequalities.
~~~~

**Evidence**

~~~~text
The zero derivation on \(\mathbb Q_p\) is bounded. The identity operator on a rank-one module satisfies the Leibniz rule and gives ratio zero. The zero operator gives \(0/0\).
~~~~

**Scope**  
Used in the resolution argument · lem:c3-gauss-radius

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · KX3

## RES-KX1

**Documented** · missing hypothesis

Lemma~1.2.4, p.~6. See Definitions~1.2.1 and 1.2.2.

*Version*  
arXiv:0804.1495v4, 16 December 2008

**Reading or claim**

~~~~text
The cyclic vector assertion imposes characteristic zero only on the differential field.
~~~~

**Correction or proposal**

~~~~text
Impose a nonzero derivation on the ground differential field in the characteristic-zero cyclic vector theorem.
~~~~

**Evidence**

~~~~text
Give \(\mathbb Q_p\) the zero derivation and take its trivial rank-two module with zero connection operator. For every \(v\), the span of \(v,\partial v\) has dimension at most one.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-gauss-radius

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · KX1
