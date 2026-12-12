# The Stacks Project

The Stacks Project Authors

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented

## RES-STG3

**Documented** · misprint

Lemma 9.21.6, Tag 09I3, proof, final paragraph, second and third sentences.

*Version*  
HTML snapshot, 11 December 2026

**Reading or claim**

~~~~text
The degree bound for a primitive generator \(\alpha\) of \(K/K^G\) is given over \(K\), followed by a lower bound of \(\lvert G\rvert\) on the degree.
~~~~

**Correction or proposal**

~~~~text
Read the degree throughout this inference over \(K^G\). The orbit polynomial gives the upper bound and the faithful action gives \(\lvert G\rvert\) distinct images of a primitive generator, proving the lower bound. The lemma is correct.
~~~~

**Evidence**

~~~~text
The degree over \(K\) is one. For example take complex conjugation on \(K=\mathbf C\) generating a group of order two and \(\alpha=i\). The invariant polynomial of the orbit lies in \(K^G[T]\), exactly as proved in the first paragraph.
~~~~

**Scope**  
Used in the resolution argument · thm:c3-intersection-pairs

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · STG3

## RES-STG12

**Documented** · misprint

\\S15.11, Lemma~15.11.3, proof, penultimate sentence following the construction of successive lifted factorizations.

*Version*  
Tag 0CT7, checked 12 December 2026

**Reading or claim**

~~~~text
The lifted polynomials \(g_m,h_m\) are required to generate the unit ideal in \(A_n[T]\).
~~~~

**Correction or proposal**

~~~~text
Use \(A_m[T]\). A lifted B\'ezout relation has right side one modulo a locally nilpotent ideal, hence a unit.
~~~~

**Evidence**

~~~~text
The lifts are in \(A_m[T]\) and reduce to \(g_n,h_n\) at the earlier level. It is at level \(m\) that comaximality is needed for the next lift.
~~~~

**Scope**  
Used in the resolution argument · thm:c7-fraction-pair

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · STG12

## RES-STG11

**Documented** · gap in a proof

\\S9.17, Lemma~9.17.1, proof between the finiteness assertion and the use of \\(e\_1\\).

*Version*  
Tag 09HX, checked 12 December 2026

**Reading or claim**

~~~~text
The proof counts the \(e_1\)-torsion using a first nontrivial invariant factor and concludes \(r=1\).
~~~~

**Correction or proposal**

~~~~text
First dispose of the trivial group, which is cyclic of order one. Otherwise \(e_1\mid n\), and \(e_1^r\le e_1\) with \(r\ge1\) and \(e_1>1\) forces \(r=1\).
~~~~

**Evidence**

~~~~text
The trivial group satisfies both hypotheses for every \(n\ge1\), but then \(r=0\) and no \(e_1>1\) exists.
~~~~

**Scope**  
Used in the resolution argument · lem:root-of-unity-avg

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · STG11
