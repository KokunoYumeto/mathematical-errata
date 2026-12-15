# Minimal Polynomials of Algebraic Cosine Values at Rational Multiples of $$

Tangsupphathawat, Pinthira, Laohakosol, Vichian

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## T4-IV99-SF-TL2016-COEFFICIENT-RANGE

**Documented** · omitted index-range justification in a true coefficient identity

Lemma 4 statement, printed page 3; complete proof, printed page 4, especially equations (4) and (5)

*Version*  
Original primary source at the exact bound SHA-256

**Reading or claim**

~~~~text
Lemma 4 states the coefficient expression for \(X_s=x^s+x^{-s}\) as a polynomial in \(X=x+x^{-1}\), for every positive \(s\). The proof starts with \(p=2s+1\) prime, puts \(s=2t\) to obtain equation (4), then replaces \(t\) by \(t-1\) in equation (5).
~~~~

**Correction or proposal**

~~~~text
Prove \(S_s(U)=\sum_{j=0}^{\lfloor s/2\rfloor}(-1)^j\binom{s-j}{j}U^{s-2j}\) for every \(s\geq0\) by Pascal’s identity and the recurrence. Then \(L_1=U\) and \(L_s=S_s-S_{s-2}\) for \(s\geq2\) give the exact Lemma 4 sum at every positive index. The coefficient-fixing maps \(X\mapsto U\) and \(U\mapsto X\) are inverse.
~~~~

**Evidence**

~~~~text
Equation (4) has been derived under \(4t+1\) prime. At \(t=3\), that prime is \(13\), while the replacement uses \(4(t-1)+1=9\), which is composite. No full-range justification appears before that replacement.
~~~~

**Scope**  
What still holds: Lemma 4’s coefficient identity remains true at every stated index, and all later coefficient substitutions remain valid. The finding concerns the printed proof’s range justification; it supplies no counterexample to that formula.

**Attribution**  
The complete V5 text was read again in this stage. No human review, whole-manuscript read, or global entry admission is claimed. Check events recorded: targeted proof check. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV99-SF-TL2016-COEFFICIENT-RANGE
