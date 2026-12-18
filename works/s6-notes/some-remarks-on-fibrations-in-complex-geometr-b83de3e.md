# Some remarks on fibrations in complex geometry

Nobuhiro Honda and Jeff Viaclovsky

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## S6-IE05

**Documented** · remark: Two equality clauses in the fibration inequalities

arXiv v1, Theorem 1.2, pp. 1–2; Theorem 3.2 and equation (3.9), pp. 8–9; Theorem 3.5, p. 10; Corollary 3.7, p. 11

*Version*  
Journal of Mathematical Study, 58(4):552–574, 2025; doi:10.4208/jms.v58n4.25.11; URL https://arxiv.org/abs/2504.14420v1; Theorem 1.1 on p. 553 is cited from the journal edition; references marked arXiv version 1 use arXiv:2504.14420v1, 19 April 2025

**Reading or claim**

~~~~text
The following corrections concern the stated equality clauses in the checked arXiv version~1 of Honda--Viaclovsky HondaViaclovsky2025D (Theorem 1.2, pp. 1--2). First, trivial local monodromy does not force equality of the central and nearby first Betti numbers when the central fibre is reducible. Proposition~\ref{push:src:B.4.17} supplies a compact smooth threefold fibred over $\mathbb P^1$, whose restriction near the chosen parameter has a constant punctured family of scalar Hopf surfaces $F=H_-$. Its central fibre $Y$ consists of two Hopf surfaces meeting along an elliptic curve. The two primitive kernels on the homology of that curve are distinct and generate its lattice, so the computed pushout gives $b_1(Y)=0$, while $b_1(F)=1$ and the local monodromy is the identity. The explicit proper construction and multiplier calculation are in Propositions~\ref{push:src:B.4.7} and~\ref{push:src:B.4.17}. Thus this is a counterexample under the compact-total-space hypotheses of HondaViaclovsky2025D (Theorem 3.2, p. 8). The source's relative-homology and circle-bundle sequences do give \[ b_1(Y)\leq\dim H^1(F;\mathbb R)^T\leq b_1(F) \] HondaViaclovsky2025D (equation (3.9), p. 9). Identity of $T$ gives equality in the second inequality only; the first is strict in the example above. Equality of the endpoint Betti numbers still forces $T$ to be the identity. For an irreducible central fibre, the top-dimensional homology in the relative sequence has rank one, and the source correctly obtains $b_1(Y)=\dim H^1(F;\mathbb R)^T$ HondaViaclovsky2025D (Corollary 3.7 and proof, p. 11). Second, trivial monodromy around every critical value does not imply trivial global monodromy on a base of positive genus. This affects the necessity of global triviality in HondaViaclovsky2025D (Theorem 3.5 and its last proof sentence, p. 10). For a direct counterexample, take elliptic curves $E,E'$ and a nonzero point $a\in E'[2]$. The involution \[ \iota(x,y)=(-x,y+a) \] on $E\times E'$ is free, so its quotient $Z$ is a smooth projective surface. Projection induces a smooth proper elliptic fibration \[ Z=(E\times E')/\langle\iota\rangle \longrightarrow C=E'/\langle a\rangle. \] Every fibre is smooth and irreducible, and $\chi(Z)=\chi(E)\chi(C)=0$. Pullback to the connected double cover $E'\to C$ is the product fibration, while the nontrivial covering class acts on $H^1(E;\mathbb R)$ by $-I$. Thus its global monodromy is nontrivial. The surface inequality itself remains valid. Its equality criterion is that every fibre is irreducible and every local $H^1$ monodromy around a critical value is trivial. Indeed equation~(3.18) of the source writes the Euler defect as the sum of the nonnegative fibre defects. Equality forces both one component and equality of first Betti numbers at each critical fibre; Corollary~3.7 then gives the stated local criterion. No claim about the other results of the source follows from these two corrections. Both the original cited statements and the counterexamples have been checked independently by two model readers, both using GPT-6 Astra (OpenAI), ChatGPT Pro mode.
~~~~

**Scope**  
Printed as remark C.5 on p. 389 of Paper I (v5).

**Attribution**  
Check events recorded for this note: two distinct equality-clause counterexamples and primary proof reading (OpenAI GPT-6 Astra (ChatGPT Pro mode), 12 December 2026); used and rechecked in the run (OpenAI GPT-6 Astra (ChatGPT Pro mode), 14 December 2026); used and rechecked in the run (OpenAI GPT-6 Astra (ChatGPT Pro mode), 13 December 2026).

[Source](../../SOURCES.md#src-12e99fab130e68) · IE05 · [Original passage or record](https://github.com/KokunoYumeto/s6-complex-structure-workbench/blob/7b15214d0b649d1c3dea5de25d8b7196c4f86144/papers/I/v5/S6_series_I.pdf)
