# Unbounded Self-adjoint Operators on Hilbert Space

Konrad Schmüdgen

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

4 documented

## OA7-C7-2259-04

**Documented** · incorrect internal cross-reference

Corollary13.6, proof opening reference, printed p286; compare Proposition3.11, Corollary3.12 and Proposition3.13 on printed p44.

*Version*  
Schmüdgen, K. (2012). Unbounded Self-adjoint Operators on Hilbert Space. Springer, GTM265. · 2012 · Springer, Graduate Texts in Mathematics265 · doi:10.1007/978-94-007-4753-1

**Reading or claim**

~~~~text
The two-half-plane range criterion is attributed to “Proposition3.12,” whereas the actual item3.12 is a corollary concerning the zero-parameter surjective range.
~~~~

**Correction or proposal**

~~~~text
Change the opening reference to Proposition3.11. The two corrected surjective range conditions imply its onto/dense hypotheses. This proves self-adjointness without adding a closedness assumption to Corollary13.6; the remaining Cayley-domain and range calculation is unchanged.
~~~~

**Evidence**

~~~~text
The actual Corollary3.12 states that a symmetric operator with \(\mathcal R(T)=\mathcal H\) is self-adjoint and has a bounded self-adjoint inverse. It imposes no extra regular-point hypothesis. Proposition3.11 is the direct applicable result: if \(\mathcal R(T-\lambda I)=\mathcal H\) and \(\mathcal R(T-\bar\lambda I)\) is dense, then \(T\) is self-adjoint. Both surjective ranges in Corollary13.6 imply these conditions. Proposition3.13 has an additional closedness premise and must not be silently applied to the merely symmetric operator stated in Corollary13.6.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2259-04

## OA7-C7-2259-03

**Documented** · local operator-letter misprint

Corollary13.6, proof, first sentence on printed p286.

*Version*  
Schmüdgen, K. (2012). Unbounded Self-adjoint Operators on Hilbert Space. Springer, GTM265. · 2012 · Springer, Graduate Texts in Mathematics265 · doi:10.1007/978-94-007-4753-1

**Reading or claim**

~~~~text
The proof prints \(\mathcal R(T-\bar\lambda I)=\mathcal H\) and \(\mathcal R(I-\lambda I)=\mathcal H\), whereas both conditions must concern the symmetric operator \(T\).
~~~~

**Correction or proposal**

~~~~text
Replace the first \(I\) inside the second range by \(T\), obtaining \(\mathcal R(T-\lambda I)=\mathcal H\). The correct Cayley-domain and range calculation then proves that \(T\) is self-adjoint exactly when \(V_T\) is unitary.
~~~~

**Evidence**

~~~~text
The next line correctly identifies \(D(V_T)=\mathcal R(T-\bar\lambda I)\) and \(\mathcal R(V_T)=\mathcal R(T-\lambda I)\). The second printed range contains only a scalar multiple of the identity and therefore does not express a deficiency condition for \(T\). Proposition3.11 supplies the needed self-adjointness criterion from a surjective range and a dense conjugate range; the two surjective ranges therefore suffice.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2259-03

## OA7-C7-2259-02

**Documented** · typed scalar/subspace mismatch in two neighboring displayed definitions

§13.1, equations(13.1) and(13.2), printed p284.

*Version*  
Schmüdgen, K. (2012). Unbounded Self-adjoint Operators on Hilbert Space. Springer, GTM265. · 2012 · Springer, Graduate Texts in Mathematics265 · doi:10.1007/978-94-007-4753-1

**Reading or claim**

~~~~text
The two displayed cardinal-number definitions equate \(d^i(V)=d_\mu(V)\) and \(d^e(V)=d_\mu(V)\) directly to the subspace \(\mathcal R(V-\mu I)^\perp\).
~~~~

**Correction or proposal**

~~~~text
Insert \(\dim\) before \(\mathcal R(V-\mu I)^\perp\) in both(13.1) and(13.2). Lemma13.1 and the subsequent deficiency-index discussion then have exactly their intended scalar meanings.
~~~~

**Evidence**

~~~~text
A deficiency index is a cardinal dimension. The very next Lemma13.1 states \(d^i(V)=\dim\mathcal R(V)^\perp\) and \(d^e(V)=\dim D(V)^\perp\), and its entire proof uses dimensions. A Hilbert subspace and its dimension have different types. For a unitary \(V\), the source would literally identify the cardinal zero with the zero subspace even when all defect spaces vanish.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2259-02

## OA7-C7-2259-01

**Documented** · local operator-label misprint

§13.1, printed p284, paragraph after the elementary lower bound for an isometric operator V.

*Version*  
Schmüdgen, K. (2012). Unbounded Self-adjoint Operators on Hilbert Space. Springer, GTM265. · 2012 · Springer, Graduate Texts in Mathematics265 · doi:10.1007/978-94-007-4753-1

**Reading or claim**

~~~~text
The displayed consequence is \(\mathbb C\setminus\mathbb T\subseteq\pi(T)\), although the operator in this paragraph and in its lower-bound calculation is \(V\).
~~~~

**Correction or proposal**

~~~~text
Replace \(\pi(T)\) by \(\pi(V)\). The ensuing constancy of the defect numbers on the inside and outside of the circle is preserved.
~~~~

**Evidence**

~~~~text
For every \(x\in D(V)\), the preceding bound is \(\|(V-\mu I)x\|\ge|1-|\mu||\|x\|\). It establishes regular type for \(V\) at every \(|\mu|\ne1\). No operator \(T\) has yet been introduced in this paragraph; the densely defined symmetric \(T\) appears later on the same page.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2259-01
