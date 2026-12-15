# Lectures on Graphical Models, third edition, second printing

Steffen L. Lauritzen

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## OA7-C6-2011-01

**Documented** · implicit standing assumption in the generator test

§1.1, Lemma 1.3 p. 2, indexed lines 169–176. Compare Definition 1.1 and Theorem 1.2 on p. 1.

*Version*  
Lectures on Graphical Models, third edition, 2020 printing, indexed Copenhagen text · 2020

**Reading or claim**

~~~~text
The generator test is phrased as saying that \((P_x)\) is a Markov kernel “if only” \(x\mapsto P_x(D)\) is measurable for each member of the intersection-stable generating family. The status of the \(P_x\) is implicit there.
~~~~

**Correction or proposal**

~~~~text
Apply the test to a family of probability measures as in Definition 1.1. This makes the sufficient condition valid by the indicated Dynkin argument, and necessity follows directly. The wording “if only” can be read as “provided only that”. No claim of a printing error is needed. Lemma 1.4 assumes a Markov kernel and is unaffected.
~~~~

**Evidence**

~~~~text
The test checks parameter measurability. It cannot by itself impose probability normalization. On singleton parameter and target spaces take the sole \(P_x\) to be the zero measure. All its evaluations are constant, but it is not a probability kernel. In the preceding Theorem 1.2 normalization is explicit.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2011-01
