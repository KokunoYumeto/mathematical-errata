# Mathlib.Probability.Kernel.Disintegration.Density

Mathlib contributors

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## OA7-C6-2043-34

**Documented** · case and source-type typo in the nonexecuted example

Construction of the density, illustrative density-prime definition, indexed line 142.

*Version*  
Online Mathlib.Probability.Kernel.Disintegration.Density documentation as inspected in this run. · online documentation inspected December 2026

**Reading or claim**

~~~~text
The second kernel argument in the illustration has type “kernel a γ”.
~~~~

**Correction or proposal**

~~~~text
Use the Lean type Kernel with source \(\alpha\) and target \(\gamma\). The formal densityProcess declaration uses the correct types.
~~~~

**Evidence**

~~~~text
The parameter \(a\) is introduced only after this binder. The first kernel already specifies the source type \(\alpha\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2043-34
