# Modular Functions and Modular Forms (Elliptic Modular Curves)

J. S. Milne

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## T5-IN17-MILNE-MF-V1.31-P89-SMALLEST-SUBSCRIPT

**Documented** · error

§6 (The modular equation for Γ0(N)), proof of Theorem 6.1, p. 89: the integrality argument for polynomials in j

*Version*  
Course notes, version 1.31 (22 March 2017), 134 pp., on the author’s web page; the version there on 17 December 2026

**Reading or claim**

~~~~text
To show that a polynomial P = Σ c_n j^n whose coefficients are not all algebraic integers is not a symmetric polynomial in the j(Nγ_i z), the proof takes the coefficient c_m with the smallest subscript among those that are not algebraic integers, and says that the coefficient of q^{−m} in the q-expansion of P is then not an algebraic integer. The terms c_n j^n with n > m also contribute to q^{−m}, and their coefficients need not be integral, so the coefficient of q^{−m} can be integral.
~~~~

**Correction or proposal**

~~~~text
Take the largest subscript m with c_m not an algebraic integer. Terms of lower degree contribute nothing to q^{−m}; terms of higher degree have algebraic-integer coefficients, and j has integral Fourier coefficients. So the coefficient of q^{−m} is c_m plus an algebraic integer, and is not an algebraic integer.
~~~~

**Evidence**

~~~~text
With j = q^{−1} + 744 + O(q), take P = (j² − 1488 j)/5. Its coefficients 1/5 and −1488/5, at subscripts 2 and 1, are not algebraic integers. For the smallest subscript, 1, the coefficient of q^{−1} in P is (2·744 − 1488)/5 = 0. For the largest, 2, the coefficient of q^{−2} is 1/5.
~~~~

**Scope**  
What still holds: Theorem 6.1 and the integrality of the coefficients of the modular polynomial; with the largest subscript the argument goes through as written.

**Attribution**  
Found by OpenAI GPT-6 Astra (ChatGPT Pro mode) in the series run for Book V (December 2026), with the example and the corrected choice in that text. On 17 December 2026 one session of Anthropic Claude Opus 5.5 at effort max checked the example from the expansion of j, and another, at the same effort, read p. 89 of version 1.31 on the author’s web page. No human expert has checked it.

[Source](../../SOURCES.md#src-18d3ddbdb566ca) · corr:milne-highest-nonintegral-coefficient · [Original passage or record](https://www.jmilne.org/math/CourseNotes/MF.pdf)
