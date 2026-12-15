# Brion, Some structure theorems for algebraic groups (2017)

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## TT-C6-SF-BRION551-SURJECTION

**Documented** · the local justification names the descended map instead of the quotient map

Proposition5.5.1 proof, author-version p.53, first paragraph after defining f

*Version*  
Author version https://www-fourier.univ-grenoble-alpes.fr/~mbrion/course\_fin.pdf; accessed December13,2026; 623293 bytes; SHA256 fd044b68f134cdac571e4c53f9aedb866625ec7aadbebc1680178e4ec10487cc.

**Reading or claim**

~~~~text
After defining \(f:G/U=A\to G\) by descended multiplication, the proof invokes surjectivity of \(f\) to infer \(qf=[p^n]_A\) from the commuting square.
~~~~

**Correction or proposal**

~~~~text
Replace the appeal to surjectivity of \(f\) by surjectivity, or fppf epimorphism, of \(q\), and use the displayed cancellation. No surjectivity of \(f\) is needed at that step.
~~~~

**Evidence**

~~~~text
The already known surjection is \(q:G\to A\). One has \((qf)q=q[p^n]_G=[p^n]_Aq\); cancelling the faithfully flat epimorphism \(q\) proves \(qf=[p^n]_A\). Surjectivity of \(f\) has not yet been established at this point of the argument. For a general extension with a unipotent kernel, it would not follow from the preceding data: on \(G=\mathbb G_a\times A\), the descended map has zero additive coordinate. The subsequent anti-affineness argument is what removes the kernel in the proposition\'s actual scope.
~~~~

**Scope**  
What still holds: Proposition5.5.1 and the finite-exponent input Lemma5.6.2 are unchanged. The C6 abelian-lifting proof already uses descent and cancellation of q and therefore needs no mathematical correction.

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-809024026f5d50) · C6-SF-BRION551-SURJECTION
