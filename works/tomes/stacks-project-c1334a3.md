# Stacks Project

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented

## T1-C5-SN-STACKS-023T-COMPATIBILITY-BASE

**Documented** · bounded proof-typing correction; theorem unchanged

Proposition35.5.2, Tag023T, full-faithfulness compatibility display, retrieved line31.

*Version*  
Current official primary HTML retrieved13December2026.

**Reading or claim**

~~~~text
The compatibility of pullback homomorphisms is written on \(U_i\times_U U_j\), although the introduced covering maps have target \(S\).
~~~~

**Correction or proposal**

~~~~text
Use \(p_i^*a_i=p_j^*a_j\) on \(U_i\times_S U_j\), and apply affine faithfully flat module descent followed by the printed complete overlap argument.
~~~~

**Evidence**

~~~~text
The two pulled-back maps have common source and target only on \(U_i\times_S U_j\), with the two projections to the covering sources. The appendix proves the affected morphism descent and uniqueness. Complete preserved body: records/C5/BASIC31_CURRENT/FINDINGS_STACKS023T_CATALOGUE_01/FINDING_STACKS023T_COMPATIBILITY_BASE_CURRENT_01.tex.
~~~~

**Scope**  
What still holds: Proposition35.5.2 and arbitrary quasi-coherent fpqc descent retain all hypotheses and conclusions.

**Attribution**  
Bounded compatibility-base correction, distinct from the existing public2023 restriction-display correction. Affine module descent and ordinary sheaf gluing remain named foundations. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d1a3eb302a2295) · C5-SN-STACKS-023T-COMPATIBILITY-BASE

## T1-C5-SN-STACKS-023T-REFINEMENT-SOURCES

**Documented** · bounded proof-typing correction; theorem unchanged

Proposition35.5.2, Tag023T, overlap/common-refinement paragraph, retrieved line35.

*Version*  
Current official primary HTML retrieved13December2026.

**Reading or claim**

~~~~text
The common refinement is written using target symbols \(V_k\times_S V_{k^\prime}\), but \(k\in K_j\) indexes the introduced source opens, not the target affine cover.
~~~~

**Correction or proposal**

~~~~text
Use \(W_{a,k}\times_S W_{b,l}\to V_a\cap V_b\). Restriction, base change and composition prove it fpqc; the complete overlap, triple-overlap and final descent-datum verifications are printed.
~~~~

**Evidence**

~~~~text
The covering sources are \(W_{a,k}=U_{i_a(k),k}\). Their products over \(S\) refine both covers on \(V_a\cap V_b\); the two indexing sets need not coincide. Complete preserved body: records/C5/BASIC31_CURRENT/FINDINGS_STACKS023T_CATALOGUE_01/FINDING_STACKS023T_REFINEMENT_SOURCES_CURRENT_01.tex.
~~~~

**Scope**  
What still holds: The full-faithfulness and essential-surjectivity conclusions of Proposition35.5.2 remain valid.

**Attribution**  
No affine-overlap, separatedness or quasi-separatedness assumption is introduced. The final source verification was explicitly omitted; the present full argument is not misattributed to printed source text. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d1a3eb302a2295) · C5-SN-STACKS-023T-REFINEMENT-SOURCES

## T1-C5-SF-STACKS-03V7-AFFINE-BOUNDARY-EIGENVALUES

**Documented** · bounded incorrect attribution of boundary eigenvalues; displayed formulas and projective theorem remain valid

Section 64.23, Tag 03V7, affine-case explanatory paragraph after the Euler-factor calculation; retrieved line 53.

*Version*  
Current official primary HTML retrieved 13 December 2026.

**Reading or claim**

~~~~text
The affine-case prose calls the projective degree-one Frobenius eigenvalues \(\alpha_1,\ldots,\alpha_{2g}\) roots of unity.
~~~~

**Correction or proposal**

~~~~text
Assign roots of unity to the boundary quotient with determinant \(\prod_i(1-T^{d_i})/(1-T)\); retain the projective factor \(\prod_j(1-\alpha_jT)\).
~~~~

**Evidence**

~~~~text
The complete boundary sequence puts roots of unity in the boundary permutation quotient. For \(E/\mathbb F_3:y^2z=x^3-xz^2\), removing the rational origin gives zero boundary quotient, while the projective eigenvalues are \(\pm i\sqrt3\). Complete preserved proof: records/C5/BASIC31_CURRENT/FINDING_03V7_WRAPPER_01/APPENDIX_STACKS03V7_CURRENT_01.tex
~~~~

**Scope**  
What still holds: The projective lemma, affine displayed formulas, trace theorem and current unit 643 remain valid.

**Attribution**  
Complete current primary section and exact whole correction checked; named cohomological foundations are not recursively reproved. No normalized-eigenvalue substitution, independent discovery or new original-unit coverage. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d1a3eb302a2295) · C5-SF-STACKS-03V7-AFFINE-BOUNDARY-EIGENVALUES
