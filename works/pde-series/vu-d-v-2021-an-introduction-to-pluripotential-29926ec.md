# Vu, D.-V. (2021). An introduction to pluripotential theory (June 24 notes). University of Cologne.

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## PDE9-S9_FM219_VU_18

**Documented** · sampling-vector index range

Printed p. 11, proof of Lemma 1.4.1, definition of the vectors \\(b\_s\\).

*Version*  
03

**Reading or claim**

~~~~text
The vectors are defined only for \(1\le s\le m\), although the sample count is \(k\).
~~~~

**Correction or proposal**

~~~~text
Use \(1\le s\le k\).
~~~~

**Evidence**

~~~~text
The following Jensen expression uses \(b_1,\ldots,b_k\). For \(k>m\), some of these vectors are not defined by the printed range. Reviewer check: The dimension of each vector is \(m\); its sample index runs through the \(k\) circle nodes. Taking \(k>m\) makes the printed definition insufficient for the displayed sum.
~~~~

**Scope**  
What still holds: The finite Jensen construction remains valid.

**Attribution**  
Independent observations, explicitly later corroboration and the two separately qualified nonactive readings are distinguished. No human expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FM219\_VU\_18

## PDE9-S9_FM219_VU_02

**Documented** · undefined Poisson-extension label

Printed p. 4, proof of Theorem 1.1.3, sentence after the real-part Poisson-kernel formula.

*Version*  
03

**Reading or claim**

~~~~text
The proof calls the harmonic extension \(\widetilde u\), although the theorem defines it as \(P(f)\).
~~~~

**Correction or proposal**

~~~~text
Use \(P(f)\) consistently in that sentence.
~~~~

**Evidence**

~~~~text
The displayed kernel is integrated against \(f\), and no \(\widetilde u\) is defined in this proof; the immediately following sentence correctly returns to \(P(f)\). Reviewer check: The proof of Theorem 1.1.3 calls its harmonic extension \(\widetilde u\) even though the preceding theorem defines \(P(f)\) and no tilded function is introduced. The next sentence returns to \(P(f)\). Replace the local label consistently. This is a notation slip, with no failure of the Poisson kernel or boundary-continuity exercise.
~~~~

**Scope**  
What still holds: This is a local label slip; the kernel computation is correct. Boundary continuity is expressly left as an exercise and is not claimed here as a printed complete proof.

**Attribution**  
Independent observations, explicitly later corroboration and the two separately qualified nonactive readings are distinguished. No human expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FM219\_VU\_02
