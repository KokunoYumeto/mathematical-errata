# The probability that a complete intersection is smooth

A. Bucur, K. S. Kedlaya

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented

## TT-IN16-BUCUR-KEDLAYA2012-LEMMA-2.5

**Documented** · error

Lemma 2.5, p. 548: the local estimate in its proof and the medium-degree bound 2^{m+1} deg(X̄) k q^{−r(2k−1)}

*Version*  
J. Théor. Nombres Bordeaux 24 (2012), no. 3, 541–556; doi:10.5802/jtnb.810; arXiv:1003.5222v3

**Reading or claim**

~~~~text
The proof bounds Σ_{j=0}^{k−1} q^{−m+j} by k q^{−m−k+1}, but the largest term is q^{−m+k−1}, so the sum is at most k q^{−m+k−1}. With L(q, m, k) = ∏_{j=0}^{k−1} (1 − q^{j−m}), L(2, 2, 2) = 3/8, below the lower bound 1 − k q^{−m−k+1} = 3/4. The stated medium-degree bound fails for k ≥ 2.
~~~~

**Correction or proposal**

~~~~text
1 − L(q, m, k) ≤ k q^{−m+k−1}. Each point of degree e then contributes at most k q^{−e(m+1)}, and the medium-degree bound becomes 2^{m+1} deg(X̄) k q^{−r}.
~~~~

**Evidence**

~~~~text
Take X = U = A^3 in P^3 over F_2, k = 3, d_1 = d_2 = d_3 = 24 and r = 6. The closed point of degree 6 with ideal (x^6 + x + 1, y, z) lies in the medium range, and by Corollary 2.3 the probability that H_f ∩ U is not smooth of dimension 0 there is at least Q^{−4} = 2^{−24}, Q = 2^6, against the printed bound 2^4 · 3 · 2^{−30} = 48 Q^{−5}. Likewise for X = U = A^7 over F_2 in P^7, k = 5, five degrees 88 and r = 11: at least Q^{−8} against 1280 Q^{−9}, Q = 2^{11}.
~~~~

**Scope**  
What still holds: with the corrected estimate the medium-degree tail is still summable. As far as the record sees, the proof of Theorem 1.2 then gives the error term O((d\_1 − z + 1)^{−1/m}) for k ≥ 2 in place of O((d\_1 − z + 1)^{−(2k−1)/m}), and the same for Corollary 1.3; whether the stronger exponent holds is not decided here.

**Attribution**  
Found by OpenAI GPT-6 Astra (ChatGPT Pro mode) in the series run for Book II, Tome B (December 2026), with the proof in that text. On 16 December 2026 Anthropic Claude Opus 5.5 at effort max read Section 2 and the proof of Theorem 1.2 in the final arXiv version, which is the journal version, and checked the inequality and the examples by hand and the numbers by exact computation. No later correction was found. No human expert has checked it.

[Source](../../SOURCES.md#src-f16b5b429cd5ca) · cor:ch04-bertini-finite-jet-normalization; ex:ch04-bertini-medium-rate · [Original passage or record](https://doi.org/10.5802/jtnb.810)

## TT-IN16-BUCUR-KEDLAYA2012-LEMMA-2.6

**Documented** · error

Lemma 2.6, p. 549: the high-degree bound (m+1) deg(X̄) ((n−m) deg(X̄) + d − 1)^m q^{−min{e, d/p}} at d = 1, n = m

*Version*  
J. Théor. Nombres Bordeaux 24 (2012), no. 3, 541–556; doi:10.5802/jtnb.810; arXiv:1003.5222v3

**Reading or claim**

~~~~text
The lemma states the bound for any positive integers d, e. For U = X = A^1 over F_q in P^1 (n = m = 1) and d = e = 1 the probability in the lemma is q^{−2}, while the displayed bound is 0, its factor ((n − m) deg(X̄) + d − 1)^m being 0.
~~~~

**Correction or proposal**

~~~~text
The proof gives the bound with ((n − m) deg(X̄) + d − 1)^m replaced by max{1, (n − m) deg(X̄) + d − 1}^m. The printed bound holds except when n = m and d = 1.
~~~~

**Evidence**

~~~~text
After dehomogenization the random section is a + bt with (a, b) uniform in F_q^2. A nonzero such polynomial cuts out one rational point or nothing; the zero polynomial, of probability q^{−2}, cuts out the whole line, which is not smooth of dimension 0 at any point. In the proof the term for i = 0 is at most deg(X̄) B^0 q^{−d/p}, with B = (n − m) deg(X̄) + d − 1; the last step bounds every B^i, 0 ≤ i ≤ m, by B^m, which fails when B = 0.
~~~~

**Scope**  
What still holds: Corollary 2.7 and the rest of the paper, which apply the lemma with the factor (n deg(X̄) + Σ\_j (d\_j − 1))^{m−i+1}, whose base is at least 1.

**Attribution**  
Found by OpenAI GPT-6 Astra (ChatGPT Pro mode) in the series run for Book II, Tome B (December 2026), with the proof in that text. On 16 December 2026 Anthropic Claude Opus 5.5 at effort max followed the example, and then read Lemma 2.6 and its proof in the final arXiv source, which is the journal version, and located the step. No human expert has checked it.

[Source](../../SOURCES.md#src-f16b5b429cd5ca) · ex:ch04-bertini-degree-one-bound · [Original passage or record](https://doi.org/10.5802/jtnb.810)

## TT-IN16-BUCUR-KEDLAYA2012-JET-DENOMINATOR

**Documented** · error

Theorem 1.2, p. 543, and Corollary 2.2, p. 547: the main term for prescribed restrictions of k sections to a finite subscheme

*Version*  
J. Théor. Nombres Bordeaux 24 (2012), no. 3, 541–556; doi:10.5802/jtnb.810; arXiv:1003.5222v3

**Reading or claim**

~~~~text
For k sections restricted to a finite subscheme Z of length z, with T the allowed set of restrictions, the main term is written #T/q^z. For k ≥ 2 the space H^0(Z, O_Z(d)) is the sum of the H^0(Z, O_Z(d_i)) and has q^{kz} elements.
~~~~

**Correction or proposal**

~~~~text
The main term is #T/q^{kz}.
~~~~

**Evidence**

~~~~text
One F_2-rational point and two sections with all four value pairs allowed: the probability is 1, while #T/q^z = 2.
~~~~

**Scope**  
What still holds: Corollary 1.3, which writes out the local factors, is not affected.

**Attribution**  
Found by OpenAI GPT-6 Astra (ChatGPT Pro mode) in the series run for Book II, Tome B (December 2026), with the proof in that text. On 16 December 2026 Anthropic Claude Opus 5.5 at effort max read Section 2 and the proof of Theorem 1.2 in the final arXiv version, which is the journal version, and checked the count and the example by hand. No later correction was found. No human expert has checked it.

[Source](../../SOURCES.md#src-f16b5b429cd5ca) · cor:ch04-bertini-finite-jet-normalization · [Original passage or record](https://doi.org/10.5802/jtnb.810)
