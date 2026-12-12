# Fürnsinn and Pannier · 2510.00892v3

Fürnsinn and Pannier

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 reported

## ART-F109

**Reported** · source comparison

Auxiliary Padé identity, equations (4) and (5)

*Version*  
arXiv:2510.00892v3

**Reading or claim**

~~~~text
The source takes positive integers M,N and sigma=(2M+1)N+2M, and asserts that the sum of P_i(z)(1−z)^((i−1)A), for i=1,…,2M+1, begins with `(N!)^(2M+1) z^sigma/sigma!`. Its displayed coefficients are

`p_(i,h)=binom(N,h) / product_(j!=i) binom((j−i)A+N−h−1,N)`.

Set M=N=1, so sigma=5. The literal three polynomials are

- `P_1(z)=1/(2A²)+z/((A−1)(2A−1))`;
- `P_2(z)=−1/A²−z/((A−1)(A+1))`;
- `P_3(z)=1/(2A²)+z/((A+1)(2A+1))`.

All denominators are nonzero when A is irrational. Their constant coefficients sum to zero. The linear contribution from the three binomial powers is `sum_(i=1)^3 (i−1)A p_(i,0)=0`, whereas the sum of their three linear polynomial coefficients is

`3 / ((A²−1)(4A²−1))`.

At A=sqrt(31), this equals1/1230. The claimed right side begins with z^5/120 and therefore has zero linear coefficient. The displayed identity is false at these permitted positive integer parameters. Moreover R(w)=w²−31 is square-free over Q, has positive leading coefficient1, and splits modulo2,3,5 (roots1 modulo2; ±1 modulo3 and5), so the earlier small-prime splitting assumption for sigma5 is also satisfied. This is not a test at the much larger final parameter choices in Theorem1.2.
~~~~

[Source](../../SOURCES.md#src-e804a72b9b6095) · lines 478–503 · [Original passage or record](https://arxiv.org/abs/2510.00892v3)

## ART-F97

**Reported** · source comparison

Lemma 5.16, pp. 24–25

*Version*  
arXiv:2510.00892v3

**Reading or claim**

~~~~text
The displayed bound for delta(Delta)=product over p dividing Delta of p^(1/(p−1)) is stated for Delta in the natural numbers and uses 4(log Delta)^2/(log2)^2. At Delta=1 the product is empty and equals1, whereas that right side is0. Thus the literal endpoint fails. Likewise the prime-index estimate invoked at the first endpoint must not be applied with log1 in a denominator or zero bound. Restrict to Delta≥2 and handle Delta=1 separately, or use max(2,Delta) consistently in a suitable valid upper bound. This is an elementary endpoint correction, independent of the scalar-normalization issue, and does not refute the normalized algorithm.
~~~~

[Source](../../SOURCES.md#src-e804a72b9b6095) · lines 329–334 · [Original passage or record](https://arxiv.org/abs/2510.00892v3)
