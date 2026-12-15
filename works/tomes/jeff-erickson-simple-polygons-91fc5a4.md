# Jeff Erickson, Simple Polygons

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## T4-sf-erickson-component-cross-reference

**Documented** · bounded published-source algorithm or cross-reference correction

Paragraph immediately after Lemma&gt;=2, before the Jordan-polygon deduction

*Version*  
Live author-hosted Spring2023 HTML actually read15December2026; no static version hash claimed

**Reading or claim**

~~~~text
The reference names Lemma<=2 when describing extension to polygons with holes.
~~~~

**Correction or proposal**

~~~~text
The local reference after the lower-bound proof should be Lemma>=2.
~~~~

**Evidence**

~~~~text
Closed outer square with two disjoint open rectangular holes has three complementary components; the boundary-union interpretation has four.
~~~~

**Scope**  
What still holds: The single-polygon proof remains outside this local defect; the broad arbitrary-surface clause is neither certified nor refuted here.

**Attribution**  
Actual primary author HTML; bounded complete branch/paragraph inspection and analytic counterexamples. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · sf:erickson-component-cross-reference

## T4-sf-erickson-boundary-classifier

**Documented** · bounded published-source algorithm or cross-reference correction

Point-in-Polygon Test, output specification and complete displayed classifier

*Version*  
Live author-hosted Spring2023 HTML actually read15December2026; no static version hash claimed

**Reading or claim**

~~~~text
The displayed classifier promises zero on boundary points, but tests determinant zero only inside half-open abscissa branches.
~~~~

**Correction or proposal**

~~~~text
Check collinearity and inclusive coordinate bounds for closed-segment membership before the half-open crossing branches; all boundary points are then detected, with no change off the boundary.
~~~~

**Evidence**

~~~~text
Triangle(0,0),(2,1),(1,3), query(2,1): no edge branch is eligible, output-1. Unit-square left and right vertical midpoints return+1 and-1.
~~~~

**Scope**  
What still holds: Jordan separation, the parity argument away from the boundary, and the diagonal/triangulation statements are not refuted by these local counterexamples.

**Attribution**  
Actual primary author HTML; bounded complete branch/paragraph inspection and analytic counterexamples. Check events recorded: targeted proof check; computation or formal certificate. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · sf:erickson-boundary-classifier
