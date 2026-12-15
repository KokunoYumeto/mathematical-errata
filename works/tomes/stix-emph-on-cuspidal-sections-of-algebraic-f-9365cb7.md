# Stix, \\emph{On cuspidal sections of algebraic fundamental groups} \\cite{StixCuspidal2008}

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## T3B-sf-stix-twisted-action

**Documented** · Misprint (omitted original action in the twist).

Appendix~A, p.~21, paragraph immediately after Proposition~42; definitions A.1--A.2

*Version*  
arXiv:0809.0017v1, 2008

**Reading or claim**

~~~~text
The formula is \(\sigma\mathbin{\cdot_a}n=a_\sigma n\), although \(N\) carries the nontrivial original action specified in A.1--A.2 and \(a_\sigma\) is an element-valued cocycle.
~~~~

**Correction or proposal**

~~~~text
Replace the formula by \(\sigma\mathbin{\cdot_a}n=a_\sigma\sigma(n)\). This restores the original action in the usual cocycle twist.
~~~~

**Evidence**

~~~~text
\begin{counterexample}[A printed twist which is not an action]\label{ce:source-stix-twisted-action} Let \(\Gamma=C_2=\langle\sigma\rangle\) act on the additive group \(N=C_3\) by inversion, and put \(a_\sigma=1\). The cocycle equation is \(1+(-1)=0\). The printed rule is translation \(n\mapsto1+n\), which has order three, so it cannot give the action of \(\sigma\). The corrected rule \(n\mapsto1-n\) squares to the identity. \end{counterexample} \sourcecredit{The formula being tested is in \citet[Appendix~A, p.~21]{StixCuspidal2008}; the finite control is the inherited C4 source correction.}
~~~~

**Scope**

~~~~text
What still holds: The correct cocycle/section theorem, the printed proof of Proposition~\ref{prop:sec-cocycles}, p.~\pageref{prop:sec-cocycles}, and its dependent Kummer uses do not use the defective formula.
~~~~

**Attribution**  
These were source-aware local checks and a finite counterexample, not independent reproofs of the theorem. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-b177ec7b6f52ee) · sf:stix-twisted-action
