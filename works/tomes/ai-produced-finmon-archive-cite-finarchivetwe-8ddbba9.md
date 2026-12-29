# AI-produced FINMON archive, \\cite{FinArchiveTwenty}.

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## T6-C6-FINMON-EMPTY-BISET-BOUNDARY

**Documented** · Omitted empty-biset boundary justification in two otherwise valid proofs; the full conclusions are unchanged.

\\path{C\_two\_column\_graph\_localization.tex}, lines161--187, \\texttt{C:six-source-right-zero-all-states}; and \\path{C\_small\_opposite\_graph\_comparison.tex}, lines255--274, \\texttt{C:small-opposite-six-source-regular}.

*Version*  
Supplied FINMON checkpoint20 source, dated17 November2026; exact local source files compared in this run on13 December2026.

**Reading or claim**

~~~~text
For every finite biset in the stated small-source ranges, bounded rational homology of the collage implies vanishing of all rational degree-two products. No nonempty-biset hypothesis is stated.
~~~~

**Correction or proposal**

~~~~text
For the empty biset the classifying space is \(BM\sqcup BN\). Every monoid \(N\) of order at most four has a projective trivial rational module on at least one side, so its positive rational homology vanishes. For \(|M|\le6\), either a trivial module is projective, or its minimal ideal is a two-by-two band. The projective row case has \(H_4(BM;\mathbb Q)=0\). The only nonprojective case has dual-number contracted algebra and residue row and column modules; its periodic resolution and band Tor give nonzero homology in every degree at least two, contrary to boundedness. Thus the empty collage has zero fourth rational cohomology.
~~~~

**Evidence**

~~~~text
The first proof identifies the collage with a graph cofiber and invokes the graph theorem, whose graph is assumed nonempty. The second invokes the small-corner comparison, whose biset is assumed nonempty. For an empty biset these invocations do not supply the missing boundary case.
~~~~

**Scope**  
What still holds: Both corollaries retain their complete statements, including empty bisets. The star corollary already assumes nonempty arms and is unaffected. The printed proofs give the missing boundary argument before applying the nonempty graph comparisons.

**Attribution**  
No human expert review. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-a1281ed5952076) · C6-FINMON-EMPTY-BISET-BOUNDARY
