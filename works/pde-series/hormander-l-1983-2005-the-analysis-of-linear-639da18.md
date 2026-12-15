# Hörmander, L. (1983/2005). The analysis of linear partial differential operators II: Differential operators with constant coefficients (2005 reprint). Springer.

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## PDE9-S9_FT226_HII_01

**Documented** · Finite-recession paragraph needs the nondegenerate alternative

English printed308 / physical321, paragraph after Lemma16.1.6; Russian printed357, corresponding paragraph; definition at English303/Russian351.

*Version*  
06

**Reading or claim**

~~~~text
After the convexity lemma, the paragraph uses \((M(t)-M(1))/(t-1)\) and concludes \(-\infty<\gamma\le C_1\) from an affine upper bound, without explicitly excluding the identically minus-infinite function allowed by the standing definition.
~~~~

**Correction or proposal**

~~~~text
Before the finite difference quotient and recession conclusion, exclude \(v\equiv-\infty\), or state that case separately with \(M\equiv-\infty\). For a nondegenerate function under the stated affine bound, the compact-comparison and slab argument yield finite convex \(M\), and the subsequent finite-slope argument applies.
~~~~

**Evidence**

~~~~text
Take \(v\equiv-\infty\) on the upper half-space. It is upper semicontinuous, satisfies every extended sphere submean inequality and every finite affine upper bound. Its envelope is \(M(t)=-\infty\), so the displayed difference quotient is undefined and its quotient by \(t>0\) has limit \(-\infty\), contradicting the stated strict lower bound for \(\gamma\). This tests only the omitted degenerate alternative; it does not refute the proper finite-envelope construction.
~~~~

**Scope**  
What still holds: The quadratic proof and finite-slope theorem for proper functions remain valid. The selected original parent already separates the degenerate case. This is a bounded scope qualification to the finite-recession paragraph, not a claim that its proper-function proof fails.

**Attribution**  
Each check retains its independent-discovery or later-corroboration phase; no human-expert or formal-machine certification. Check events recorded: targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FT226\_HII\_01
