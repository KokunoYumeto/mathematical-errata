# Michel Hua, Énoncés des notes de travail de Grothendieck démontrés en Lean 4, et questions ouvertes

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## T4-IV97-SF-HUA-NEGATIVE-INDEX

**Documented** · source-identification qualification requiring an exact sign conversion

Section42, printed209, negative-index convention and identification with the manuscript; Grothendieck cote78 physical110, printed109, NB margin.

*Version*  
Hexagon2611.00125v3; inherited C5 and current C6 root primary web-PDF-text reads at their exact dates. No successful current screenshot, local Hua PDF download or fresh Hua PDF byte hash.

**Reading or claim**

~~~~text
Hua identifies the displayed sequence with the manuscript while using \(H_{-n}=-H_n\); the manuscript NB instead writes \(F_{-n}=F_n\).
~~~~

**Correction or proposal**

~~~~text
Use the involutory sequence map, its diagonal row/column maps and inverse quotient maps in rf:prop-bezout-conventions. The actual row difference is \((-2,0)\) at \(n=1\), \((0,-2)\) at \(n=-1\), and \((0,0)\) elsewhere; each boundary difference annihilates its zero column entry.
~~~~

**Evidence**

~~~~text
At the negative first index over \(\mathbb Z\), \(H_{-1}=-1\) and \(F_{-1}=1\), with difference \(2\). The proved conversion is \(H_n=\varepsilon_nF_n\), \(\varepsilon_n=-1\) for \(n<0\), and \(\varepsilon_n=1\) for \(n\geq0\).
~~~~

**Scope**  
What still holds: Hua Theorem42.1 and its proof remain valid with his stated convention. Adjacent products, both Bézout choices and period ideals are related by the displayed maps, preserving the full scheme structure.

**Attribution**  
The comparison is limited to Hua v3 Section 42 introduction/conventions, complete Theorem 42.1/proof, comparison remark and Counterexample 42.2, printed pp. 208–210, and Grothendieck physical page 110. No whole-466-page reading, successful Hua screenshot, fresh local PDF hash, Lean rerun or expanded error in Hua's theorem is asserted. Check events recorded: targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV97-SF-HUA-NEGATIVE-INDEX
