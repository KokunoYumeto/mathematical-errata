# GOALS W\*-minicourse notes, Chapter 3, The Predual

Rolando de Santiago and Brent Nelson

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented · 1 rejected

## OA7-C6-2102-01

**Documented** · implicit extension for subalgebras

After Definition 3.2.11 p. 38, indexed line 1997, compared with 1958–1966 and 2157.

*Version*  
GOALS W\*-minicourse, author-hosted indexed text. No assertion as to typography in print. · author-hosted undated notes, course also listed for July 2024

**Reading or claim**

~~~~text
A normal functional on \(M\) is assigned the equivalent conditions of Theorem 3.2.9, stated for a functional on all \(B(\mathcal H)\).
~~~~

**Correction or proposal**

~~~~text
First extend continuously for the sigma-weak topology as in Lemma 3.3.2, by locally convex Hahn–Banach or finite factorization through the defining tests. Apply Theorem 3.2.9 to that extension and restrict back to \(M\).
~~~~

**Evidence**

~~~~text
The domains agree only for \(M=B(\mathcal H)\). A functional on a proper subalgebra does not yet have a value on every operator.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2102-01

## OA7-C6-2102-04

**Documented** · direction of the restriction argument

Theorem 3.3.5, last paragraph p. 41, indexed lines 2156–2158.

*Version*  
GOALS W\*-minicourse, author-hosted indexed text. No assertion as to typography in print. · author-hosted undated notes, course also listed for July 2024

**Reading or claim**

~~~~text
The proof extends individual normal functionals to the ambient operator space and then infers convergence against every ambient test.
~~~~

**Correction or proposal**

~~~~text
Fix any ambient trace-class functional. Its restriction belongs to \(M_*\), so convergence on that restriction gives convergence on the original ambient test. For the full operator algebra the distinction disappears.
~~~~

**Evidence**

~~~~text
Choosing one extension of each restriction does not list every trace-class functional if \(M_\perp\ne0\). The missing observation is that different extensions agree on the whole net and its candidate limit.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2102-04

## OA7-C6-2102-03

**Documented** · zero denominator and zero space

Theorem 3.3.5, proof on p. 41, mathematical lines 2141–2145.

*Version*  
GOALS W\*-minicourse, author-hosted indexed text. No assertion as to typography in print. · author-hosted undated notes, course also listed for July 2024

**Reading or claim**

~~~~text
The near-norming argument chooses a trace-class operator of norm one and divides by its restricted functional norm.
~~~~

**Correction or proposal**

~~~~text
Choose \(\|a\|_1\le1\) and use \(\|\hat x\|\ge|\hat x(\psi_a|_M)|\) directly. No division is needed.
~~~~

**Evidence**

~~~~text
The sphere is empty for \(\mathcal H=0\). For \(M=\mathbb C I\) on \(\mathbb C^2\) and \(x=0\), the trace-class matrix \(\operatorname{diag}(1,-1)/2\) qualifies but restricts to zero on \(M\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2102-03

## OA7-C6-2102-02

**Rejected** · predual subscript

Transition from Theorem 3.3.4 to Theorem 3.3.5 p. 41, indexed line 2127 compared with 2106, 2146.

*Version*  
GOALS W\*-minicourse, author-hosted indexed text. No assertion as to typography in print. · author-hosted undated notes, course also listed for July 2024

> The review found grounds to keep the original reading. The proposal is included for reference.

**Reading or claim**

~~~~text
The transition identifies \(M\) itself with the quotient of the trace class by \(M_\perp\).
~~~~

**Correction or proposal**

~~~~text
Use \(M_*\) for the quotient and \(M\) for its dual.
~~~~

**Evidence**

~~~~text
Not an error: the page image shows that the transition identifies the predual \(M_*\), with its subscript, with \(L^1(B(\mathcal H))/M_\perp\), and \(M\) with the dual of that quotient. The subscript was lost in the electronic reading.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Checked on 15 December 2026 against an image of the printed page (Anthropic Claude Opus 5.5 at effort max): the page shows p. 43: "We will use the previous theorem to identify M\_\* with L¹(B(ℋ))/M\_⊥ and establish (L¹(B(ℋ))/M\_⊥)^\* ≅ M." The predual M\_\*, not M, is identified with the quotient; the electronic reading had dropped the subscript.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2102-02
