# Measure Theory, Vol. 4, Chapter 47, Geometric measure theory

D. H. Fremlin

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented

## OA7-C6-2094-02

**Documented** · boundedness hypothesis in covering theorem

§472E p. 24 proof, lines 2712–2718, with §472B p. 21 lines 2241–2245.

*Version*  
Essex §472, version 22 March 2011, indexed chapter. · author edition, §472 version 22 March 2011

**Reading or claim**

~~~~text
The covering is applied directly to the strict superlevel set.
~~~~

**Correction or proposal**

~~~~text
Cover the intersection with each ball \(B(0,n)\), using the full family of eligible balls. The same bound applies independently of \(n\), so pass to the increasing union.
~~~~

**Evidence**

~~~~text
The cited theorem requires a bounded set of centers. For instance on the real line take both measures equal to the probability with density \(e^{-|x|}/2\), the open set equal to the full line and threshold \(1/2\). The strict level set is the entire line despite finite total mass.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2094-02

## OA7-C6-2094-01

**Documented** · domain of the relative maximal function

§472E p. 24, lines 2690–2703.

*Version*  
Essex §472, version 22 March 2011, indexed chapter. · author edition, §472 version 22 March 2011

**Reading or claim**

~~~~text
The definition uses \(Z\cap G\), but the conclusion and proof use all of \(Z\).
~~~~

**Correction or proposal**

~~~~text
Restrict the superlevel sets to \(Z\cap G\) or assign value zero on \(Z\setminus G\). Relative openness of \(G\) preserves lower semicontinuity after the latter extension since the function is nonnegative.
~~~~

**Evidence**

~~~~text
With Lebesgue measure and \(G=(0,1)\) there is no admissible ball at \(x=2\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2094-01

## OA7-C6-2094-03

**Documented** · non-strict threshold in conclusion

§472E p. 24, statement and proof, lines 2697, 2712 and 2740.

*Version*  
Essex §472, version 22 March 2011, indexed chapter. · author edition, §472 version 22 March 2011

**Reading or claim**

~~~~text
The estimate is stated for \(M\ge t\) but proved explicitly only for \(M>t\).
~~~~

**Correction or proposal**

~~~~text
For \(0<s<t\), bound the non-strict set at \(t\) by the strict set at \(s\), then let \(s\) increase to \(t\) in the numerical bound. The infinite right hand side needs no argument.
~~~~

**Evidence**

~~~~text
For identical nonzero measures and \(G\) the whole space, \(M=1\) on the support. At \(t=1\) the strict set is empty and the other has full measure.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Checked on 15 December 2026 against an image of the printed page (Anthropic Claude Opus 5.5 at effort max): 472E, p. 24: the statement bounds λ{x : x ∈ Z, M(x) ≥ t}, the proof treats H\_t = {x : x ∈ Z ∩ G, M(x) &gt; t} and ends "as claimed".

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2094-03
