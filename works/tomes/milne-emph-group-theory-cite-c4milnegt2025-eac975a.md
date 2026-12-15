# Milne, \\emph{Group Theory} \\cite{C4MilneGT2025}

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## T3B-sf-milne-normal-core-expansion

**Documented** · Misprint (the subgroup in the intended direct normal-core expansion).

Chapter~4, Proposition~4.9 and Lemma~4.10, p.~61; first displayed normality calculation in the latter proof

*Version*  
Version~4.01 (2025); author PDF SHA-256 \\nolinkurl{826a86c9faebaa3a8f398655da515a0ee8cd922a05787fdc3a1f21a16db73633}

**Reading or claim**

~~~~text
After defining \(N_0=\bigcap_{g\in G}gHg^{-1}\), the displayed direct expansion reads \(g_1N_0g_1^{-1}=\bigcap_{g\in G}(g_1g)N_0(g_1g)^{-1}=N_0\).
~~~~

**Correction or proposal**

~~~~text
Use the direct reindexing calculation \[g_1N_0g_1^{-1}=\bigcap_{g\in G}(g_1g)H(g_1g)^{-1}=N_0.\] The current finite-kernel application, Lemma~\ref{lem:c4-finite-kernel-normal-restriction}, p.~\pageref{lem:c4-finite-kernel-normal-restriction}, directly forms the core of the section image.
~~~~

**Evidence**

~~~~text
Expanding the preceding definition places \(H\), rather than \(N_0\), inside the intersection. The displayed equality involving \(N_0\) is true once normality, equivalently idempotence of the core, is known; it is not itself a false identity.
~~~~

**Scope**  
What still holds: The normal-core lemma and its coset-action method remain valid. The profinite application still supplies its separate compactness, finite-index, and openness arguments.

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-b177ec7b6f52ee) · sf:milne-normal-core-expansion
