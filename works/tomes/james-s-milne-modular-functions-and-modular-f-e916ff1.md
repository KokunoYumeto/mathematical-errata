# James S. Milne, Modular Functions and Modular Forms

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## T5-BV-SF-0086

**Documented** · local exponent-selection error in the integrality proof

Theorem6.1 proof, printed89, coefficient paragraph after Fourier expansion(12).

*Version*  
Version1.31,22March2017; author PDF SHA256977f06a4e838c43c77a7c9398c090789e60d67f64e013e1dcd9bcce0e0c27b8d

**Reading or claim**

~~~~text
For P=\sum c_nj^n, selecting c_m with smallest subscript among coefficients that are not algebraic integers is asserted to make the q^{-m} coefficient nonintegral.
~~~~

**Correction or proposal**

~~~~text
Select the largest exponent m with c_m nonintegral. Lower powers contribute no q^{-m}; higher powers have integral coefficients and integral Fourier series. The q^{-m} coefficient is c_m plus an algebraic integer and is nonintegral.
~~~~

**Evidence**

~~~~text
j=q^{-1}+744+O(q), P=(j^2-1488j)/5. Both c_1=-1488/5 and c_2=1/5 are nonintegral; the selected q^{-1} coefficient is (1488-1488)/5=0.
~~~~

**Scope**  
What still holds: Theorem6.1 integrality, monicity and symmetry retain their stated scope after this local repair; the modular-polynomial input used in prop:c7-conjugate-ratio is unchanged.

**Attribution**  
The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-24f6fa9c4e54bd) · BV-SF-0086
