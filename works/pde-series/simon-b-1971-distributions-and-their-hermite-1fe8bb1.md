# Simon, B. (1971). Distributions and their Hermite expansions. Journal of Mathematical Physics, 12(1), 140–148. https://doi.org/10.1063/1.1665472

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## PDE10-S10_GJ242_SIMON_02

**Documented** · Missing Baire-domain assumption in uniform boundedness

Printed p. 145, Theorem 11 and proof; countably normed and directed definitions on p. 141.

*Version*  
05

**Reading or claim**

~~~~text
Theorem 11 assumes a countably normed space with a directed family of norms and a pointwise bounded family of continuous linear functionals. It concludes that all those functionals have a common bound by one defining norm. The definition on p.~141 does not require the space to be complete, but the proof invokes Baire on that space.
~~~~

**Correction or proposal**

~~~~text
Assume that the countably normed domain is complete, hence a Fr\'echet and Baire space, or impose a suitable Baire-domain hypothesis directly. The closed-set argument then produces a zero neighborhood on which the entire family is uniformly bounded; directedness of the norm family and rescaling give the asserted single-norm estimate.
~~~~

**Evidence**

~~~~text
Let \(X=c_{00}\) be the finite-support scalar sequences, and repeat the norm \(\|x\|_\infty\) as the entire countable directed norm family. For each \(n\ge1\), set \(F_n(x)=nx_n\). Each \(F_n\) is continuous. For each fixed \(x\in c_{00}\), only finitely many \(F_n(x)\) are nonzero, so \(\sup_n|F_n(x)|<\infty\). A uniform bound \(|F_n(x)|\le C\|x\|_\infty\) would, on the standard vector \(e_n\), give \(n\le C\) for every \(n\), which is impossible.
~~~~

**Scope**  
What still holds: The Schwartz spaces used in Corollary 2 are complete. The current global bilinear estimate explicitly proves or uses that completeness, so it remains correct. The counterexample concerns the broader printed Theorem 11 hypotheses, not the valid Schwartz specialization.

**Attribution**  
Pointwise boundedness holds but no common defining-norm bound exists. Both final checks preserve the valid complete Schwartz specialization and verify the explicit Baire-domain repair. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_GJ242\_SIMON\_02

## PDE10-S10_GK243_SIMON_COEFFICIENT_01

**Documented** · Missing constant and incorrect norm exponents in the Hermite coefficient bound

Printed p.143, Theorem5 proof, unnumbered coefficient bound immediately after(4.1); compare Theorem2 defining norm on printed p.141.

*Version*  
05

**Reading or claim**

~~~~text
The proof first chooses \(C,m,\beta\) with \(|B(f,g)|\le C\|f\|_m\|g\|_\beta\), but subsequently prints \[|t_{n,\alpha}|\le\|\phi_n\|_m\|\phi_\alpha\|_\beta=(n+1)^m(\alpha+1)^\beta.\] The defining Hermite norm is \(\|f\|_m=(\sum_n(n+1)^m|a_n|^2)^{1/2}\).
~~~~

**Correction or proposal**

~~~~text
Retain the chosen constant and the norm exponents: \[|t_{n,\alpha}|\le C\|\phi_n\|_m\|\phi_\alpha\|_\beta=C(n+1)^{m/2}(\alpha+1)^{\beta/2}.\] For nonnegative orders this is at most \(C(n+1)^m(\alpha+1)^\beta\). Either bound gives the polynomial growth required by the kernel argument; the theorem and subsequent existence construction are unchanged.
~~~~

**Evidence**

~~~~text
For normalized ground-state Hermite functions, take \(B(f,g)=2a_0(f)a_0(g)\). Then \(t_{0,0}=2\), whereas both ground-state norms and the printed right-hand side are one. Thus the bound loses \(C\). Also the displayed norm definition gives \(\|\phi_n\|_m=(n+1)^{m/2}\), so the stated equality uses doubled exponents; for \(n=1,m=2\) the two values are \(2\) and \(4\).
~~~~

**Scope**  
What still holds: The repaired estimate still gives polynomial coefficient growth, so the kernel existence and uniqueness argument and the present GK kernel targets remain valid. No defect is claimed for Theorem10; its closure bar was confirmed. Theorem11 is the separately admitted GJ Baire-premise finding and is not duplicated here.

**Attribution**  
After a locator-only disclosure, the reviewer re-viewed the exact displays and independently derived the correction before opening the author diagnosis. These are bounded mathematical checks with explicit locator-led chronology, not human-expert or formal-machine certification. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_GK243\_SIMON\_COEFFICIENT\_01
