# The Stacks Project

The Stacks Project Authors

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented

## T3B-E10-sf-stacks-finite-presentation-composition

**Documented** · Single reversed composition in the displayed factorization goal.

Goal(b) in proof of Tag01ZC; official Limits PDF printedp15.

*Version*  
Current Tag01ZC HTML read2026-12-14; official Limits PDFed88ff78 compiled2026-07-14, SHA256a575d9eddea143ae00b39df8e0d98a66c6c9b2adcdace9d004c0ed5bc47f9d1e.

**Reading or claim**

~~~~text
For f_i:T→T_i and g_i:T_i→X, the displayed goal writes g=f_i∘g_i.
~~~~

**Correction or proposal**

~~~~text
The factorization is g=g_i∘f_i. The natural map sends [g_i] to g_i∘f_i and is compatible with transition maps by (g_i∘p_ji)∘f_j=g_i∘f_i.
~~~~

**Evidence**

~~~~text
The stated arrows make f_i∘g_i ill-typed; current HTML and actual printed PDF image independently inspected by root and state_review. No broader index audit asserted.
~~~~

**Scope**  
Recorded in checkpoint 10 of the run; not in its later checkpoint (records), and the records do not say why

**Attribution**  
The record points to check records of the run that this catalogue does not reproduce. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d82047445c3827) · sf:stacks-finite-presentation-composition

## T3B-E10-sf-stacks-finite-presentation-indices

**Documented** · Two local base-index misprints; the first occurs for a pair of morphisms.

Lemma32.10.1,Tag01ZM, proof(3) inverse images and proof(1) finite-stage transition formula.

*Version*  
Current official HTML inspected2026-12-14; official Limits PDFed88ff78 compiled2026-07-14, printedpp25–26, SHA256a575d9eddea143ae00b39df8e0d98a66c6c9b2adcdace9d004c0ed5bc47f9d1e.

**Reading or claim**

~~~~text
Part(3) writes \(U_{j,i\prime}=\varphi_i^{-1}(V_{j,i\prime})\) and the analogous \(\psi_i\) formula although the open lies in \(Y_{i\prime}\). Part(1) uses \(\operatorname{id}_S\) for base change to finite stage \(S_i\).
~~~~

**Correction or proposal**

~~~~text
Use \(\varphi_{i\prime}^{-1}(V_{j,i\prime})\) and \(\psi_{i\prime}^{-1}(V_{j,i\prime})\). Use \(\operatorname{id}_{S_i}\times_{S_{i_4}}\varphi_{j_1,j_2,i_4}\). Inverse-image base change and associativity of fibre products give exactly the required limit opens, finite-stage overlap map and later-stage compatibility.
~~~~

**Evidence**

~~~~text
Both official web formulas and actual printed page images separately read by root and cup_reproof; the stated domains/codomains and finite-stage targets identify the inconsistent indices.
~~~~

**Scope**  
Recorded in checkpoint 10 of the run; not in its later checkpoint (records), and the records do not say why

**Attribution**  
The record points to check records of the run that this catalogue does not reproduce. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d82047445c3827) · sf:stacks-finite-presentation-indices

## T3B-E10-sf-stacks-dvr-field-boundary

**Documented** · Missing field case and overstrong unconditional fraction-field equality.

Tag0CM2/Lemma32.15.1; chapterLemma15.1,p39; compare00IE/00PH/00PD.

*Version*  
Current HTML read2026-12-14; official Limits of Schemes PDF versioned88ff78, compiled2026-07-14, SHA256a575d9eddea143ae00b39df8e0d98a66c6c9b2adcdace9d004c0ed5bc47f9d1e.

**Reading or claim**

~~~~text
For any point in closure of a finite-type image, a genuine DVR can be chosen with fraction field equal to the residue field of a generic point of the source.
~~~~

**Correction or proposal**

~~~~text
Keep a true DVR and allow fraction field L(T) when the image domain is a field, or allow A itself to be a field and keep K=L. For the chosen generic point mapping to y, a genuine DVR with K=L exists exactly when L/kappa(y) has positive transcendence degree. Outside the image the original assertion remains valid.
~~~~

**Evidence**

~~~~text
For id Spec Q the square and equality force Q subset A subset Q, hence A=Q, excluded by the DVR definition. The invoked00PH explicitly assumes a nonfield local domain.
~~~~

**Scope**  
Recorded in checkpoint 10 of the run; not in its later checkpoint (records), and the records do not say why

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d82047445c3827) · sf:stacks-dvr-field-boundary
