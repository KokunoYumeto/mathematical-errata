# Spelier and van Gent, Mathlib d13f23b723b8

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## AIR-f279-alphabet

**Documented** · documentation qualification

Computable.lean lines 67–68

*Version*  
Spelier and van Gent, Mathlib d13f23b723b8

**Reading or claim**

~~~~text
Each internal stack is finite.
~~~~

**Correction or proposal**

~~~~text
Read input alphabet. Uniform explicitly imposes finite alphabets on all stacks, so the factoring statement stands.
~~~~

**Evidence**

~~~~text
The field constrains only the alphabet of \(k_0\). With separate internal stack \(1\), set \(\Gamma(1)=\mathbb N\), use the same Boolean stack \(0\) for input and output and a single halt label and state. A configuration still contains only finite lists.
~~~~

**Attribution**  
Check recorded: Section writer checked the claim and repair. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f279:alphabet
