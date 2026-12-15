# Fremlin, D. H. (2013 section version). Measure theory (Vol. 2, Chapter 26, section 265). Author manuscript. https://www1.essex.ac.uk/maths/people/fremlin/chap26.pdf

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## PDE10-S10_FW229_FREMLIN_IMAGE_MEASURABILITY_REFERENCE_01

**Documented** · Internal theorem clause reference

Printed/physical p. 50, proof of Theorem 265E(f)(alpha), parenthetical after the definition of H\_k; numbered clauses on p. 48.

*Version*  
06

**Reading or claim**

~~~~text
In the proof of Theorem 265E(f)(\(\alpha\)), the source defines \(H_k=\{x\in D:\|x\|\leq k,\ J(x)\leq k\}\) and cites clause (iii) to conclude that \(\phi[H_k]\in\mathcal T_r\).
~~~~

**Correction or proposal**

~~~~text
Replace the parenthetical citation to (iii) by (iv). For complete explicitness, write that (iv) yields \(\phi[H_k]\in\mathcal T_r\), and (ii) yields \(\nu_r(\phi[H_k])\leq\int_{H_k}J\,d\mu_r\leq k\mu_r(H_k)<\infty\). No change to the theorem statement or the remainder of its proof is required.
~~~~

**Evidence**

~~~~text
Clause (iii), printed on page 48, states \(\nu_r^*(\phi[D\setminus D^{\prime}])=0\), where \(D^{\prime}=\{J>0\}\). It concerns the image of the critical set. It does not state image measurability for an arbitrary measurable restricted domain \(H_k\). The latter is exactly clause (iv), which applies because \(H_k\) is measurable and the restricted map is differentiable relative to its domain. Moreover, clause (ii) applied to that restriction gives \(\nu_r(\phi[H_k])\leq\int_{H_k}J\,d\mu_r\leq k\mu_r(H_k)<\infty\), since \(H_k\) is bounded. Under the injectivity already assumed in part (f), clause (v) also gives the first comparison as an equality. Thus the intended measurability and finite-measure exhaustion have a correct preceding justification; only the printed internal reference is wrong.
~~~~

**Scope**  
What still holds: The area theorem, measurable-image assertion, finite-measure exhaustion and subsequent integral transformation remain valid. No FW unit theorem or normalization constant changes.

**Attribution**  
The author compiled the exact source fields twice and personally viewed the complete final page. No human expert or formal-machine certification is claimed. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_FW229\_FREMLIN\_IMAGE\_MEASURABILITY\_REFERENCE\_01
