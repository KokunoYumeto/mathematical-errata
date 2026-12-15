# Minimal Polynomials of Algebraic Cosine Values at Rational Multiples of $$

Tangsupphathawat, Pinthira, Laohakosol, Vichian

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented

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
See a record of the run and a record of the run. The complete V5 text was read again in this stage. Check events recorded: targeted proof check. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV99-SF-TL2016-COEFFICIENT-RANGE

## T4-IV99-SF-TL2016-COMPOSITION-ENDPOINT

**Documented** · earlier false included-endpoint composition identity

Theorem 5 II statement and complete proof, printed page 5; endpoint definition in part III on that page

*Version*  
Original primary source at the exact bound SHA-256

**Reading or claim**

~~~~text
For odd prime \(p\), positive \(e,m\) with \(m\geq2\), \(p\nmid m\), part II gives an unsquared quotient for \(\psi_{mp^e}\). Its inner binomial polynomials are \(L_{p^e}\) and \(L_{p^{e-1}}\) under the proved coefficient-renaming maps. Part III gives \(\psi_2(x)=x+2\).
~~~~

**Correction or proposal**

~~~~text
Part II’s quotient equals \(\psi_{mp^e}\) for \(m\geq3\), and \(\psi_{2p^e}^2\) for \(m=2\). The coefficient identification holds at every positive index by rf:eq-first-kind-coefficients.
~~~~

**Evidence**

~~~~text
At \(p=3,e=1,m=2\), the source quotient is \((x^3-3x+2)/(x+2)=(x-1)^2\), but \(\psi_6(x)=x-1\). The value \(x=0\) has denominator \(2\), quotient \(1\), and target \(-1\).
~~~~

**Scope**  
What still holds: Theorem 5 I and III stand. Part II has the corrected endpoint factor. The coefficient formula of Lemma 4 stands by the supplied full-range proof; part IV has the separately documented authors’ 2018 repair.

**Attribution**  
See a record of the run and a record of the run. The complete V5 text was read again in this stage. Check events recorded: targeted proof check. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV99-SF-TL2016-COMPOSITION-ENDPOINT

## T4-IV99-SF-TL2016-POWER-TWO

**Documented** · wrong power-of-two formula already repaired by the authors

Theorem 5 IV statement, printed page 5, and proof on page 6; explicitly repaired in Tangsupphathawat2018 Section 2 and Proposition 1, pages 2–3

*Version*  
Original primary source at the exact bound SHA-256

**Reading or claim**

~~~~text
For \(e\geq2\), part IV gives the binomial expression \(L_{2^{e-1}}(x)+2\) as \(\psi_{2^e}(x)\), after the exact coefficient map from Lemma 4.
~~~~

**Correction or proposal**

~~~~text
The authors’ 2018 Proposition 1 gives \(\psi_{2^e}=L_{2^{e-2}}\) for \(e\geq2\). It follows from \(\Phi_{2^e}(X)=X^{2^{e-1}}+1\) and the injective Laurent map.
~~~~

**Evidence**

~~~~text
At \(e=2\), the printed expression is \(x^2\), while \(\psi_4(x)=x\). At \(x=2\), the values are \(4\) and \(2\). In general \(L_{2s}=L_s^2-2\), so the printed expression equals \(\psi_{2^e}^2\).
~~~~

**Scope**  
What still holds: The authors’ 2018 repair stands and supplies the evenness proof’s missing pure power-of-two case. The distinct included-index-2 issue in part II is recorded separately.

**Attribution**  
See a record of the run and a record of the run. The complete V5 text was read again in this stage. Check events recorded: targeted proof check. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV99-SF-TL2016-POWER-TWO
