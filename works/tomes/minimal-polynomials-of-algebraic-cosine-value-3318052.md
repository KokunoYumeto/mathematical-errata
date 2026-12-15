# Minimal polynomials of algebraic cosine values, II

Tangsupphathawat, Pinthira, Komatsu, Takao, Laohakosol, Vichian

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## T4-IV99-SF-TKL2018-COMPOSITION-ENDPOINT

**Documented** · false included-endpoint composition identity

Lemma 5 statement and proof, printed page 4; equation (1) domain, printed page 2; explicit endpoint polynomial, printed page 10

*Version*  
Original primary source at the exact bound SHA-256

**Reading or claim**

~~~~text
For a prime \(p\), \(a\geq1\), \(q>1\) and \(p\nmid q\), Lemma 5 gives the unsquared composition quotient as \(\psi_{p^a q}\). Its proof invokes equation (1) at \(q\), although equation (1) has domain \(q>2\).
~~~~

**Correction or proposal**

~~~~text
The unsquared quotient holds for \(q\geq3\). At the allowed endpoint \(q=2\), with odd \(p\), the quotient is \(\psi_{2p^a}^2\). The endpoint-inclusive polynomial identity is rf:prop-trace-composition-endpoints, with the exact variable-renaming map and inverse.
~~~~

**Evidence**

~~~~text
At \(p=3,a=1,q=2\), \(\psi_2(x)=x+2\) and \(\psi_6(x)=x-1\), while \((x^3-3x+2)/(x+2)=(x-1)^2\). At \(x=0\), the nonzero denominator is \(2\), the quotient is \(1\), and the claimed target is \(-1\).
~~~~

**Scope**  
What still holds: Lemma 4, the valid branch of Lemma 5, Proposition 1 and the stated evenness conclusion of Theorem 3 survive. The Theorem 3 proof has its own separately located excluded-index step.

**Attribution**  
See a record of the run and a record of the run. The complete V5 text was read again in this stage. Check events recorded: targeted proof check. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV99-SF-TKL2018-COMPOSITION-ENDPOINT

## T4-IV99-SF-TKL2018-EVENNESS-PROOF

**Documented** · excluded-index proof gap in a surviving evenness theorem

Theorem 3 proof begins on printed page 4; equation (2) and continuation on printed page 5; Proposition 1 on pages 2–3

*Version*  
Original primary source at the exact bound SHA-256

**Reading or claim**

~~~~text
The proof writes \(n=2^a q\), \(a\geq2\), with \(q\) an odd positive integer, and invokes Lemma 5 without separating \(q=1\). Lemma 5 assumes \(q>1\). Equation (2) continues the unsquared identity; the printed proof gives no Proposition 1 split.
~~~~

**Correction or proposal**

~~~~text
For odd \(q\geq3\), use the valid composition identity and parity of the two even-indexed \(L\)-polynomials. For \(q=1\), use the authors’ Proposition 1, \(\Psi_{2^a}=L_{2^{a-2}}\); its index is even for \(a\geq3\). The map \(U\mapsto2x\) has the explicit inverse on its integral image.
~~~~

**Evidence**

~~~~text
With the exact extension \(\Psi_1(U)=U-2\), take \(n=8\). Then \(L_8-2=(L_4-2)(U^2-2)^2\), while \(\Psi_8=U^2-2\). At \(U=1\), the denominator is \(-3\), quotient \(1\), target \(-1\), and cross-product defect \(-6\). The map \(U\mapsto2x\) transports this to \(x=1/2\).
~~~~

**Scope**

~~~~text
What still holds: Theorem 3 remains true for \(4\mid n\), \(n>4\). The result is already Gürtaş2016 Theorem 3.8, credited by the 2018 authors. The original proof there and 2018 Proposition 1 remain valid.
~~~~

**Attribution**  
See a record of the run and a record of the run. The complete V5 text was read again in this stage. Check events recorded: targeted proof check. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV99-SF-TKL2018-EVENNESS-PROOF
