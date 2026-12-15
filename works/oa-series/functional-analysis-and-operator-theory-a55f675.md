# Functional Analysis and Operator Theory

Melchior Wirth

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## OA7-C7-2141-01

**Documented** · input subspace in finite-rank expansion

Lemma 2.1.4, finite-rank expansion, p. 32.

*Version*  
Functional Analysis and Operator Theory, 20 August 2025, author PDF. · 2025, notes of 20 August · Universitaet Leipzig, author lecture notes

**Reading or claim**

~~~~text
The input vectors \((\eta_k)\) are chosen as an orthonormal basis of \(\ker(x^*)^\perp\), and the proof asserts \(x\zeta=\sum_k\langle\eta_k,\zeta\rangle x\eta_k\).
~~~~

**Correction or proposal**

~~~~text
Choose the input basis in \(\ker(x)^\perp=\operatorname{ran}(x^*)\). The component of \(\zeta\) in \(\ker(x)\) is killed, which justifies the first expansion; the remaining steps and the lemma stand. Example 2.1.8 on projection rank is unaffected.
~~~~

**Evidence**

~~~~text
For \(x=E_{12}\) on \(\mathbb C^2\), the specified subspace is \(\mathbb C e_1\). Then \(x\eta_1=0\), so the displayed right side is zero for \(\zeta=e_2\), whereas \(xe_2=e_1\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2141-01

## OA7-C6-2095-04

**Documented** · variable in the union of a chain

Theorem A.0.4, p. 31, chain upper bound. Indexed line 2102 and alternate line 1319.

*Version*  
M. Wirth, Functional Analysis and Operator Theory (9 April 2025). Compared the unanchored indexed notes with https://www.math.uni-leipzig.de/~wirth/notes\_25\_04\_09.pdf#page=32. These are electronic-text observations. · 9 April 2025

**Reading or claim**

~~~~text
The displayed rule assigns \(\widehat g(\xi)=g(\xi)\) on a member of the chain selected by \(x\in G\), with x unbound.
~~~~

**Correction or proposal**

~~~~text
Select any member with \(\xi\in G\). Two eligible members agree at that argument by comparability. This is separate from the original admissibility and empty-chain observations at OA 000Y.
~~~~

**Evidence**

~~~~text
A member whose domain contains another vector need not contain the argument. The two nested domains \(\{0\}\) and \(\mathbb R\) both contain zero but only the latter contains one.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Checked on 15 December 2026 against an image of the printed page (Anthropic Claude Opus 5.5 at effort max): p. 31, proof of Theorem A.0.4: "ĝ(ξ) = g(ξ) if x ∈ G and (G, g) ∈ 𝒞".

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2095-04
