# Frieze patterns and Farey complexes

Ian Short, Matty Van Son, Andrei Zabolotskii

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## TT-IN23-SHORT-VAN-SON-ZABOLOTSKII-5.1

**Documented** · missing condition in a theorem (counterexample)

Theorem 5.1, p. 21 of the arXiv version, and the sentence before its proof, p. 22

*Version*  
Advances in Mathematics 472 (2025), 110269; read in arXiv:2312.12953v3 only

**Reading or claim**

~~~~text
The Farey complex F_{R,U} of a finite ring R with a group of units U that contains −1 is a surface complex if and only if R = Z/NZ.
~~~~

**Correction or proposal**

~~~~text
F_{R,U} is a surface complex if and only if R = Z/NZ with N ≥ 2 and u² = 1 or u² = −1 for every u in U.
~~~~

**Evidence**

~~~~text
A unit u acts on the vertices of F_N, but it multiplies the determinant of a pair by u². So it takes edges to edges only if u² = ±1. By the definition in the paper an edge of F_{R,U} lies on as many faces as there are elements of the form ±u² with u in U. For N = 7 and all six units the complex has 8 vertices, all 28 edges and all 56 triangles, so every edge lies on 6 faces.
~~~~

**Scope**  
The statement is right for U = {1, −1}, the case that the paper uses for its results on friezes, and for Z/5Z with all units (the projective icosahedron). It is also right that only the rings Z/NZ can occur, but the proof on p. 22 needs the condition on the units.

**Attribution**  
Found by OpenAI GPT-6.3 Astra at reasoning effort max in the writing of Tome IV of the Grothendieck archive series (hexagon:2612.03003, Theorem 11.51). Two runs of Anthropic Claude Opus 5.6 at effort high read theorem and proof on 23 December 2026, one of them before it saw the text of the tome, and counted the faces with programs of their own for all N up to 26. The authors were told on 23 December 2026. No human has checked it.

[Source](../../SOURCES.md#src-c704f5c1c68752) · TT-IN23-SHORT-VAN-SON-ZABOLOTSKII-5.1 · [Original passage or record](https://arxiv.org/abs/2312.12953)
