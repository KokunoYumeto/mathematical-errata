# Dario Spirito, Localizations of integer-valued polynomials and of their Picard group

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## T1-C6-SF-SPIRITO-PICARD-TYPES

**Documented** · Notation or typed-map discrepancy in the exact inspected witness

Proof preceding Lemma 6.3, printed p. 17: opening equality, projection target, and final surjectivity paragraph

*Version*  
arXiv:2205.11312v1; PDF SHA256 e640954598db7d948c668fea7674dfc96d7382d77f18eb7b69eafe851de944b7

**Reading or claim**

~~~~text
The opening equality identifies \(\operatorname{Int}(D)T\) with \(\operatorname{Pic}(\operatorname{Int}(T))\); later targets omit \(\operatorname{Pic}\), and one class is placed in \(\operatorname{Int}(\operatorname{Pic}(D))\).
~~~~

**Correction or proposal**

~~~~text
The opening equality is \(\operatorname{Int}(D)T=\operatorname{Int}(T)\). The projection has target \(\operatorname{Pic}(\operatorname{Int}(D)T_\infty)\); the ideal class belongs to \(\operatorname{Pic}(\operatorname{Int}(D))\). Insert the same Picard functor in the final surjectivity maps.
~~~~

**Evidence**

~~~~text
Proposition 3.6(a) gives an equality of polynomial rings; the displayed product defining the projection consists of Picard groups. The targets must therefore be Picard groups, not the underlying rings.
~~~~

**Scope**  
What still holds: The localization input Proposition 3.6(d) used in this tome is unaffected. This finding corrects the types on p. 17; it is not a full verification of the surrounding Picard-group theorem.

**Attribution**  
Only one reader has checked this finding. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d1a3eb302a2295) · C6-SF-SPIRITO-PICARD-TYPES
