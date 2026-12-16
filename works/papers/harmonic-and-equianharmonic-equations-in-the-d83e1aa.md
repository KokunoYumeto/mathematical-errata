# Harmonic and equianharmonic equations in the Grothendieck-Teichmüller group, II

H. Nakamura, H. Tsunogai

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## ART-NAKAMURA-TSUNOGAI-2006

**Documented** · argument or statement

§2.3, the n-multiplication formula (Γ\_n), p. 4 of the authors’ PDF

*Version*  
Primes and Knots, Contemp. Math. 416 (2006), 197-211; doi:10.1090/conm/416/07893; the authors’ PDF (15 pages)

**Reading or claim**

~~~~text
Formula (Γ_n) reads ∏_{c=0}^{n-1} Γ_σ(ζ_n^c x)/Γ_σ(ζ_n^c) · 1/Γ_σ(x^n) = x^{nρ_n(σ)}. With the definitions on the same page, (B2), (BA), (BΓ) and the definition of ρ_n, the exponent on the right is −nρ_n(σ).
~~~~

**Correction or proposal**

~~~~text
Read x^{−nρ_n(σ)} on the right of (Γ_n).
~~~~

**Evidence**

~~~~text
By (BΓ) and (B2), Γ_σ(1) = 1, Γ_σ(ζ^c x)/(Γ_σ(ζ^c)Γ_σ(x)) = 1/B_σ(ζ^c, x) and Γ_σ(x)^n/Γ_σ(x^n) = ∏_{k=1}^{n-1} B_σ(x, x^k), so the left side of (Γ_n) is ∏_{k=1}^{n-1} B_σ(x, x^k) · ∏_{c=1}^{n-1} B_σ(ζ_n^c, x)^{-1}. Modulo (x − 1)^2, (BA) gives B_σ(x, x^k) ≡ 1 and B_σ(ζ_n^c, x) ≡ 1 + A_σ(ζ_n^c, 1)(ζ_n^c − 1)(x − 1), so by the definition ρ_n(σ) = (1/n)Σ_c (ζ_n^c − 1)A_σ(ζ_n^c, 1) the left side is ≡ 1 − nρ_n(σ)(x − 1), while x^{nρ_n(σ)} ≡ 1 + nρ_n(σ)(x − 1). The two agree only when ρ_n(σ) = 0. For n = 2 this is the comparison of B_σ(x, x) ≡ 1 with B_σ(−1, x) ≡ 1 + 2ρ_2(σ)(x − 1), which uses A_σ(−1, 1) = −ρ_2(σ) from the same page.
~~~~

**Scope**  
Nothing else in the paper changes: (Γ\_2) is used only in the proof of Lemma 2.4, at x = √−1, where the paper itself writes (−1)^{ρ\_2(σ)} = (−1)^{−ρ\_2(σ)}, so either sign gives the lemma.

**Attribution**  
Found by OpenAI GPT-6 Astra (ChatGPT Pro mode) in a run on the arithmetic quotient of the Grothendieck-Teichmüller group (manuscript of 2-3 December 2026). On 16 December 2026 Anthropic Claude Opus 5.5 at effort max read pp. 3-5 of the authors’ PDF and redid the computation for every n. No human expert has checked it.

[Source](../../SOURCES.md#src-2bffba3e248dc7) · manuscript of 3 December 2026, section on full duplication, subsection "The multiplication exponent in the fixed coordinates" · [Original passage or record](https://doi.org/10.1090/conm/416/07893)
