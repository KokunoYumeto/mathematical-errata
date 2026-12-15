# Marker, Descriptive Set Theory, Fall 2002

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

4 documented

## AIR-f241-dense

**Documented** · Variables in definitions

Definition 2.46, p. 26

*Version*  
Marker, Descriptive Set Theory, Fall 2002

**Reading or claim**

~~~~text
Tests \(A\cap U\) after choosing a smaller open \(V\), and says \(X\) is a union of nowhere dense sets in the definition for \(B\).
~~~~

**Correction or proposal**

~~~~text
Test \(A\cap V=\varnothing\) with \(V\) nonempty open in \(U\). Cover \(B\) by countably many nowhere dense sets.
~~~~

**Evidence**

~~~~text
For \(A=\{0\}\) and \(U=(-1,1)\) the printed test fails despite the availability of \(V=(0,1)\). The printed test for \(B\) does not depend on \(B\).
~~~~

**Attribution**  
Check recorded: Read p. 26 and checked on a singleton. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f241:dense

## AIR-f241-range

**Documented** · Wrong target set in formula

Lemma 4.2(ii) p. 34, Lemma 4.11 and Corollary 4.12 pp. 36–37

*Version*  
Marker, Descriptive Set Theory, Fall 2002

**Reading or claim**

~~~~text
A continuous map from Baire space has prescribed range \(X\) in the stated characterization of \(A\).
~~~~

**Correction or proposal**

~~~~text
Require range \(A\). The proof projects its graph. Keep the universal parameter in Cantor space, so the universal set lies in \(\mathcal C\times X\) and its diagonal uses \(a\in\mathcal C\).
~~~~

**Evidence**

~~~~text
The identity witnesses this condition for every subset of Baire space, even the complement of an analytic noncoanalytic set as in Corollary 4.12 pp. 36–37.
~~~~

**Attribution**  
Check recorded: Checked both directions in the proof and the nonanalytic counterexample against Corollary 4.12. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f241:range

## AIR-f241-nesting

**Documented** · Boundary convention and inclusion

Theorem 2.52 and proof, p. 26

*Version*  
Marker, Descriptive Set Theory, Fall 2002

**Reading or claim**

~~~~text
Claims nonmeagreness of a Polish space, with an increasing chain of shrinking open sets in the proof.
~~~~

**Correction or proposal**

~~~~text
Assume nonempty and take \(\overline{U_{n+1}}\subseteq U_n\). The nested ball proof in the paper uses this orientation.
~~~~

**Evidence**

~~~~text
The empty Polish space is meagre if admitted. The displayed closure containment forces the chain in the other direction.
~~~~

**Attribution**  
Check recorded: Compared statement and construction with p. 26 and repeated the completeness argument. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f241:nesting

## AIR-f241-graphs

**Documented** · Restriction and variable names

Theorem 7.26 and proof, pp. 69–70

*Version*  
Marker, Descriptive Set Theory, Fall 2002

**Reading or claim**

~~~~text
The final disjoint union still refers to \(g_n\), although the preceding restriction has just defined \(f_n\).
~~~~

**Correction or proposal**

~~~~text
Use \(A\) in the defining condition for \(A_x\), and use the graphs of the partial Borel functions \(f_n=g_n|_{C_n}\). The fibres then enumerate without extraneous values or repetitions.
~~~~

**Evidence**

~~~~text
A single ordered pair needs a singleton domain. Even when a section has only one member, the unrestricted sequence on the projection still has infinitely many entries there.
~~~~

**Attribution**

~~~~text
Check recorded: Compared the displayed definition of \(C_n\) with both possible union formulas and the singleton example. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.
~~~~

[Source](../../SOURCES.md#src-2746780359373b) · f241:graphs
