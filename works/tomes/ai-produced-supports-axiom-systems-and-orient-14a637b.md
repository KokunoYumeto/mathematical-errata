# AI-produced Supports, axiom systems, and oriented maquettes; original credit retained

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## T5-BV-SF-0067

**Documented** · Literal exact dimension assertion false; corrected full theorem proved

AI C11 maquettes459--467 statement/468--489 proof; primary156-9 physical5--7, marginal connectedness/at-least-two hypothesis.

*Version*  
Exact supplied AI source and bounded native primary version; conventions and glyph ambiguity explicit

**Reading or claim**

~~~~text
For any poset L, the point/interval incidence maquette is the one-dimensional comparability-graph simplicial complex.
~~~~

**Correction or proposal**

~~~~text
Replace one-dimensional by dimension at most one, or use the exact -1/0/1 trichotomy. Retain all arbitrary-poset hypotheses for the complete two-construction and figure classification.
~~~~

**Evidence**

~~~~text
Empty L has dimension-1; a singleton or any nonempty antichain has dimension0; a strict comparable pair gives dimension1. The primary marginal connectedness and at-least-two assumptions ensure a pair, so this does not refute the primary at its own scope.
~~~~

**Scope**  
What still holds: Ordinary finite nonempty flags give the order-complex face poset; point/interval incidence is its1-skeleton; all positional/refinement maps, compatibility and endpoint-closed figure characterizations survive.

**Attribution**  
Source-reading scope is bounded. No human expert review, new program execution or proof-assistant verification. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-24f6fa9c4e54bd) · BV-SF-0067

## T5-BV-SF-0066

**Documented** · Unstated graph convention; original verdict remains pending

Original C03 maquettes106--118 statement and119--132 proof; original helper19--29 and caller blocks168--190/360--385; OPEN\_DECISIONS.md convention record.

*Version*  
Exact supplied AI source and bounded native primary version; conventions and glyph ambiguity explicit

**Reading or claim**

~~~~text
Nonempty Alexandrov/realization connectivity is equivalent to comparability-graph connectivity, with graph nonemptiness not explicit.
~~~~

**Correction or proposal**

~~~~text
State graph nonemptiness in the theorem, or explicitly adopt the nonempty graph convention. Do not silently import Serre universal connectivity. Current theorem gives all nonempty equivalences and components.
~~~~

**Evidence**

~~~~text
For P={x}, B_x is empty. Under universal-path connectivity the empty graph is connected but both nonempty conditions fail. The authenticated original source helper explicitly returns false for the empty graph, giving positive source evidence for the alternative nonempty convention; its finite-example callers do not explicitly define the printed theorem.
~~~~

**Scope**  
What still holds: The corrected nonempty theorem, finite-ideal Hasse replacement and dimension0/1 exceptions survive. Original BV-E-003948 remains pending, not categorically false.

**Attribution**  
Source-reading scope is bounded. No human expert review, new program execution or proof-assistant verification. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-24f6fa9c4e54bd) · BV-SF-0066
