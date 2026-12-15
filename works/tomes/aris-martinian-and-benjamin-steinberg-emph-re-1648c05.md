# Aris Martinian and Benjamin Steinberg, \\emph{Realizing wedges of Moore spaces as classifying spaces of finite semigroups}; \\url{https://arxiv.org/abs/2511.12657v1}.

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## T6-C4-MS-V1-42

**Documented** · Confirmed local omission of the word abelian; editorial repair to match the already stated global scope.

Section4, Theorem4.2, printed p.~9; supplied TeX line455. Compare the introduction definition and main TheoremB.

*Version*  
Version1, 16 November2025; supplied primary TeX SHA256 c9856e52926206c04b3dec91432cf9d71b023bd00e6429dcf51e1887f986f280.

**Reading or claim**

~~~~text
The local statement quantifies over finitely generated groups and then uses the Moore-space notation \(M(A_i,i)\) for \(i\ge2\).
~~~~

**Correction or proposal**

~~~~text
Insert abelian before groups in the local Theorem4.2 statement, aligning it with the definition, main theorem and proof.
~~~~

**Evidence**

~~~~text
The introduction defines this notation for abelian groups, and main TheoremB explicitly says abelian. The local proof begins with the structure theorem for finitely generated abelian groups. An unrestricted local reading with \(A_2=S_3\) is impossible because second homology is abelian, whereas \(S_3\) is not.
~~~~

**Scope**  
What still holds: The intended abelian theorem and its proof are unchanged. This is not a counterexample to the globally stated TheoremB, and it does not affect the cyclic construction in Theorem4.1.

**Attribution**

~~~~text
Bounded primary-TeX wording and mathematical comparison. Check recorded: Exact events are recorded under this finding in \texttt{CHECK\a record of the run}. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.
~~~~

[Source](../../SOURCES.md#src-a1281ed5952076) · C4-MS-V1-42

## T6-C4-MS-V1-41-SUMMAND

**Documented** · Confirmed misidentification of a domain summand; the exact resolution remains valid.

Section4, proof of Theorem4.1, printed p.~8; supplied TeX line399, parenthetical description of the kernel of \\(\\psi\\).

*Version*  
Version1, 16 November2025; supplied primary TeX SHA256 c9856e52926206c04b3dec91432cf9d71b023bd00e6429dcf51e1887f986f280.

**Reading or claim**

~~~~text
The proof calls the top summand of \(\mathbb ZM_n(0,t)\) the summand \(\mathbb ZT_n\).
~~~~

**Correction or proposal**

~~~~text
Name the domain summand \(\mathbb Z(C_n\times\{t\})\); retain \(\mathbb ZT_n\) for the target containing its image.
~~~~

**Evidence**

~~~~text
The principal ideal has basis \(K_n\sqcup(C_n\times\{t\})\). Its top summand has rank \(n\), while \(T_n=C_n\times\{s,t\}\) has \(2n\) elements. On the actual top basis, \(\psi\) sends \((k,t)\) to \((k,t)-(k+1,s)\), an injective map into the rank-\(2n\) target.
~~~~

**Scope**  
What still holds: The kernel computation, projective resolution and Theorem4.1 conclusion remain valid. The full integral basis check and compact resolution are given in the cyclic Moore section of this book.

**Attribution**

~~~~text
Bounded primary-TeX wording and mathematical comparison. Check recorded: Exact events are recorded under this finding in \texttt{CHECK\a record of the run}. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.
~~~~

[Source](../../SOURCES.md#src-a1281ed5952076) · C4-MS-V1-41-SUMMAND
