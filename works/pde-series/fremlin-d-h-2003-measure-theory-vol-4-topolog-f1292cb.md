# Fremlin, D. H. (2003). Measure theory (Vol. 4, Topological measure spaces). Torres Fremlin. (Maintained Chapter43 PDF, header August21,2015.)

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## PDE10-S10_GC235_FREMLIN_SELECTOR_COMPOSITION_01

**Documented** · Left-inverse identity printed for a measurable section

PDF12,433F statement; PDF13,433G final proof sentence. The433G statement itself is correct.

*Version*  
06

**Reading or claim**

~~~~text
For a surjection \(f:X\to Y\), the 433F statement and 433G final proof sentence assert a measurable map \(g:Y\to X\) with \(g\circ f=\operatorname{id}_X\). The 433F proof and 433G statement instead give the intended right-inverse identity.
~~~~

**Correction or proposal**

~~~~text
In the two specified locations replace \(g\circ f=\operatorname{id}_X\) by \(f\circ g=\operatorname{id}_Y\). Preserve the already correct type \(g:Y\to X\), the 433G statement, and the measurable-selection conclusions. The adjacent Radon-measure arguments used in the current units are unaffected.
~~~~

**Evidence**

~~~~text
Let \(X=\{0,1\}\) and \(Y=\{\ast\}\), both with their discrete topologies, let \(f\) be the constant surjection, and give \(Y\) counting measure. These are analytic Hausdorff spaces, and the measure is complete and locally determined. All measurability and countable separation assumptions are satisfied. Every map \(g:Y\to X\) selects one point, so \(g\circ f\) is constant and cannot equal \(\operatorname{id}_X\). In contrast, \(f\circ g=\operatorname{id}_Y\) always holds. This is precisely the section identity established in the printed 433F proof and correctly stated in 433G.
~~~~

**Scope**  
What still holds: The intended source theorem and the current mathematical units remain valid after this bounded repair. No global invalidity or priority claim is made.

**Attribution**  
Two Demailly p37 observations corroborate existing FT226 rows and create no new finding or event. No human expert or formal-machine certification is claimed. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_GC235\_FREMLIN\_SELECTOR\_COMPOSITION\_01
