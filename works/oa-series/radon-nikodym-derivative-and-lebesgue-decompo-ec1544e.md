# Radon-Nikodym derivative and Lebesgue decomposition for kernels

Rémy Degenne and the Mathlib contributors

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented

## OA7-C6-2043-33

**Documented** · ambient space of a slice

Comment at mutuallySingularSetSlice, lines 185–191.

*Version*  
Generated documentation in part 9. Source links identify Mathlib4 commit 22722ddbd2e0e2cc549ea65e6de6007ccc22644d. Statements and comments, no Lean recheck. · 2026 documentation snapshot, commit 22722ddbd2e0e2cc549ea65e6de6007ccc22644d · Mathlib4 documentation · Mathlib.Probability.Kernel.RadonNikodym

**Reading or claim**

~~~~text
The slice is described as a set in \(\alpha\times\gamma\).
~~~~

**Correction or proposal**

~~~~text
The full exceptional set lies in the product. Its section at \(a\) is \(\{x\in\gamma:(a,x)\text{ lies in the exceptional set}\}\).
~~~~

**Evidence**

~~~~text
The actual return type is a set in \(\gamma\), and the two tests following the definition evaluate measures on that space.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2043-33

## OA7-C6-2043-31

**Documented** · missing sum in the informal description of the application

Module overview, construction paragraph before the final displayed quotient, compared with definitions at source lines 84–93 and 225–229.

*Version*  
Generated documentation in part 9. Source links identify Mathlib4 commit 22722ddbd2e0e2cc549ea65e6de6007ccc22644d. Statements and comments, no Lean recheck. · 2026 documentation snapshot, commit 22722ddbd2e0e2cc549ea65e6de6007ccc22644d · Mathlib4 documentation · Mathlib.Probability.Kernel.RadonNikodym

**Reading or claim**

~~~~text
The overview takes the auxiliary denominator \(\eta^\prime=\kappa+\eta\) and then describes the result as rnDerivAux applied to \(\kappa,\eta\).
~~~~

**Correction or proposal**

~~~~text
Use rnDerivAux applied to \(\kappa,\kappa+\eta\), as in the actual derivative definition.
~~~~

**Evidence**

~~~~text
For masses \(1,1\) on a singleton the auxiliary ratio against the sum is \(1/2\), while that against the second kernel alone is \(1\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2043-31

## OA7-C6-2043-32

**Documented** · free letter in two comments

Module overview, paragraph about elementwise derivatives, and comment at rnDerivAux, source lines 84–93.

*Version*  
Generated documentation in part 9. Source links identify Mathlib4 commit 22722ddbd2e0e2cc549ea65e6de6007ccc22644d. Statements and comments, no Lean recheck. · 2026 documentation snapshot, commit 22722ddbd2e0e2cc549ea65e6de6007ccc22644d · Mathlib4 documentation · Mathlib.Probability.Kernel.RadonNikodym

**Reading or claim**

~~~~text
The measure derivative and the absolute-continuity qualification use \(\nu\) where the two kernels have been named \(\kappa,\eta\).
~~~~

**Correction or proposal**

~~~~text
Read \(\eta\) in those two occurrences, keeping \(\kappa+\eta\) for the bounded auxiliary construction.
~~~~

**Evidence**

~~~~text
No independent denominator \(\nu\) is an argument of either definition. A comparison with a different measure would give a different derivative.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2043-32
