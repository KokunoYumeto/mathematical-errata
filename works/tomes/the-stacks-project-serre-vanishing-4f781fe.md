# The Stacks Project, Serre vanishing

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## TT-C6-SF-STACKS-02O1-RESTRICTION

**Documented** · restriction written on the wrong scheme

Lemma 30.16.2, proof, first paragraph reducing to affine open subsets of the base

*Version*  
Live official version accessed 13 December 2026; https://stacks.math.columbia.edu/tag/02O1

**Reading or claim**

~~~~text
For affine opens \(V_j\subset S\) and \(X_j=f^{-1}(V_j)\), the proof lists \((X_j\to V_j,\mathcal L|_{X_j},\mathcal F|_{V_j})\), although \(\mathcal F\) is an \(\mathcal O_X\)-module.
~~~~

**Correction or proposal**

~~~~text
Replace \(\mathcal F|_{V_j}\) by \(\mathcal F|_{X_j}\). The triple is \((X_j\to V_j,\mathcal L|_{X_j},\mathcal F|_{X_j})\).
~~~~

**Evidence**

~~~~text
The given sheaf \(\mathcal F\) lives on \(X\). Its restriction for the base-localized triple is therefore to \(X_j\subset X\). There is no supplied sheaf on \(S\) whose restriction to \(V_j\) is meant in that triple.
~~~~

**Scope**  
What still holds: Pure restriction typo; Serre vanishing and the rest of the proof are unaffected.

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-809024026f5d50) · C6-SF-STACKS-02O1-RESTRICTION
