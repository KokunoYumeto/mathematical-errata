# Not stated in the record

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## VPA-The-asserted-vertex-bound-kn-omits-possible-input-only-variables.

**Documented** · Not stated in the record

Section 3, printed page 337, paragraph defining the variable-dependency graph

**Reading or claim**

~~~~text
The asserted vertex bound \(kn\) omits possible input-only variables.
~~~~

**Correction or proposal**

~~~~text
Renaming the \(n\) assigned outputs gives exactly \(n\) assigned names and at most \(kn\) input-only names, hence \(n\le|V|\le(k+1)n\), \(|E|\le kn\). For \(n\ge2\), \(C_k|V|/\log|V|\le C_k(k+1)n/\log n\); finite smaller cases are absorbed. The stated asymptotic auxiliary-space result is unchanged.
~~~~

**Evidence**

~~~~text
One assignment \(x=f(y_1,\ldots,y_k)\) with all \(k+1\) symbols distinct has \(k+1\) graph vertices and \(k\) edges. The page image confirms the printed bound. Its edge orientation is correct; the contrary OCR ordering is not a source error.
~~~~

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-787ec4489ea377) · The asserted vertex bound \\(kn\\) omits possible input-only variables.
