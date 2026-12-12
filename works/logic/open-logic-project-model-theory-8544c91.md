# Open Logic Project · Model theory

Open Logic Project contributors

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

102 reported

## OLP-a33cedbd7e4

**Reported** · notation

content/model-theory/basics/nonstandard-arithmetic.tex · line 119

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
either $x^* \prec y$ or $x^* = y$. The latter is impossible because it implies $x \approx y$, so $x \prec y$.
~~~~

**Correction or proposal**

~~~~text
Change 'so $x \prec y$' to 'so $x^* \prec y$' on L120-121.
~~~~

**Evidence**

~~~~text
After ruling out the second disjunct $x^* = y$ from $x^* \prec y \lor x^* = y$, L120-121 concludes $x \prec y$ (the hypothesis already assumed) instead of $x^* \prec y$. (Disjunctive syllogism on ($x^* \prec y$ or $x^* = y$) with $\lnot(x^* = y)$ yields $x^* \prec y$, which is what is needed on L122-123 to deduce $w \prec v$ for all $w \approx x, v \approx y$.)
~~~~

**Scope**  
Review-time pull request reference other lines (#477)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 582 · BN-SRC-509, ES-FORM-10-21 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/basics/nonstandard-arithmetic.tex#L119)

## OLP-5edb8d78001

**Reported** · mathematics

content/model-theory/basics/nonstandard-arithmetic.tex · line 120

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Accordingly, each block $[x]$ forms a doubly infinite chain \[ \cdots \prec {^{**}x} \prec {^*}x \prec x \prec x^* \prec x^{**} \prec \cdots \] which is referred to as a $Z$-chain
~~~~

**Correction or proposal**

~~~~text
Restrict L124 to 'each non-standard block $[x]$ forms a doubly infinite chain'.
~~~~

**Evidence**

~~~~text
Claims every block $[x]$ forms a doubly infinite $Z$-chain, which is false for the standard block $[\mathbf{z}]$. (By items 3 and 7 (L88, L106), $\mathbf{z}$ is the $\prec$-least element and has no predecessor, so the standard block $[\mathbf{z}]$ has order type $\omega$, not $\mathbb{Z}$.)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L124)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 583 · BN-SRC-510 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/basics/nonstandard-arithmetic.tex#L120)

## OLP-256a3265a34

**Reported** · mathematics

content/model-theory/basics/nonstandard-arithmetic.tex · line 123

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Accordingly, each block $[x]$ forms a doubly infinite chain
~~~~

**Correction or proposal**

~~~~text
Change `each block $[x]$` to `each non-standard block $[x]$`.
~~~~

**Evidence**

~~~~text
Spanish restricted this to `each non-standard block $[x]$`. (The standard block `[\mathbf{z}]` has least element `$\mathbf{z}$` and no predecessors below it, so it is not doubly infinite.)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L124)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 584 · ES-FORM-10-22 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/basics/nonstandard-arithmetic.tex#L123)

## OLP-59e8be2f9c6

**Reported** · mathematics

content/model-theory/basics/nonstandard-arithmetic.tex · line 131

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item The $\prec$ ordering can be lifted up to the blocks: if $x \prec y$ then the block of $x$ is less than the block of $y$.
~~~~

**Correction or proposal**

~~~~text
Require distinct blocks: 'if $x \prec y$ and $x \not\approx y$ (i.e., $x$ and $y$ are in different blocks), then the block of $x$ is less than the block of $y$'.
~~~~

**Evidence**

~~~~text
Defines strict block order solely from $x \prec y$ without requiring $x \not\approx y$ (distinct blocks). (Taking $y = x^*$ gives $x \prec y$ with $[x] = [y]$, so the unconditioned statement falsely implies $[x]$ is strictly less than itself.)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L131)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 585 · BN-SRC-511, EFR-195, ES-FORM-10-23 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/basics/nonstandard-arithmetic.tex#L131)

## OLP-821b2739cdd

**Reported** · mathematics

content/model-theory/basics/nonstandard-arithmetic.tex · line 139

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
$\Sat{N}{\lforall[y][\lforall[x][(y = x + x \lor y = x + x + \Obj{0}')]]}$.
~~~~

**Correction or proposal**

~~~~text
Change $\lforall[x]$ to $\lexists[x]$ on L139.
~~~~

**Evidence**

~~~~text
Quantifies the quotient variable $x$ universally ($\lforall[x]$) instead of existentially ($\lexists[x]$) in the division-by-2 sentence. (With $y = 0$ and $x = 1$ in $\Struct{N}$, neither $0 = 1+1$ nor $0 = 1+1+1$ holds, so the universally quantified sentence is false in $\Struct{N}$; L140-141 immediately uses 'for every $y$ there is $x$'.)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L139)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 586 · BN-SRC-512, ES-FORM-10-24 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/basics/nonstandard-arithmetic.tex#L139)

## OLP-572b08d47d0

**Reported** · wording

content/model-theory/basics/nonstandard-arithmetic.tex · line 157

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The element $u$ is the average of $x$ and $y$, and so is between them.
~~~~

**Correction or proposal**

~~~~text
Clarify that `$u$` is the average of `$x$` and `$y$` rounded down when there is a remainder.
~~~~

**Evidence**

~~~~text
Spanish added `rounded down if there is a remainder` because `$x \oplus y$` may be odd. (When `$x \oplus y = u \oplus u \oplus \mathbf{z}^*$`, `$u$` is the floor of the average rather than the exact average.)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L158)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 587 · ES-FORM-10-25 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/basics/nonstandard-arithmetic.tex#L157)

## OLP-07eb83111e8

**Reported** · mathematics

content/model-theory/basics/nonstandard-arithmetic.tex · line 168

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The non-standard blocks are therefore ordered like the rationals: they form !!a{enumerable} linear ordering without endpoints.
~~~~

**Correction or proposal**

~~~~text
Insert `dense` (`!!a{enumerable} dense linear ordering without endpoints`).
~~~~

**Evidence**

~~~~text
Spanish inserted `dense` before `enumerable linear ordering without endpoints`. (Cantor's isomorphism theorem requires density; the integers also form an enumerable linear ordering without endpoints.)
~~~~

**Scope**  
Review-time pull request reference other lines (#477)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 588 · ES-FORM-10-26 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/basics/nonstandard-arithmetic.tex#L168)

## OLP-3b0a34d9a51

**Reported** · mathematics

content/model-theory/basics/nonstandard-arithmetic.tex · line 179

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
and then taking the image of the successor of $x$ in $\Struct{M_1}$ to be the successor of the image of $x$ in $\Struct{M_2}$.
~~~~

**Correction or proposal**

~~~~text
Add `and similarly for predecessors`.
~~~~

**Evidence**

~~~~text
Spanish added `and similarly for predecessors` when extending the isomorphism within each non-standard block. (Each non-standard block is a doubly infinite `$Z$`-chain, so iterating only successors from a chosen element leaves all its predecessors unmapped.)
~~~~

**Scope**  
Review-time pull request reference other lines (#477)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 589 · ES-FORM-10-27 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/basics/nonstandard-arithmetic.tex#L179)

## OLP-d9f1a737e1a

**Reported** · notation

content/model-theory/basics/nonstandard-arithmetic.tex · line 220

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Then there is an automorphism $h$ of $\Domain{M}$ such that $h(b)=c$ (why?).
~~~~

**Correction or proposal**

~~~~text
Replace `of $\Domain{M}$` with `of $\Struct{M}$`.
~~~~

**Evidence**

~~~~text
Spanish replaced `$\Domain{M}$` with `$\Struct{M}$` for the automorphism. (To preserve satisfaction of `$!A$` in the next sentence, `$h$` must be an automorphism of the structure `$\Struct{M}$`, not merely a bijection of its domain `$\Domain{M}$`.)
~~~~

**Scope**  
Review-time pull request reference other lines (#477)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 590 · ES-FORM-10-28 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/basics/nonstandard-arithmetic.tex#L220)

## OLP-52e4110b526

**Reported** · mathematics

content/model-theory/basics/nonstandard-arithmetic.tex · line 45

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The theory is finitely satisfiable, so by compactness it has a model $\Struct{M}$, which can be taken to be !!{enumerable} by the Downward L\"owenheim--Skolem theorem.
~~~~

**Correction or proposal**

~~~~text
Name the expanded model `$\Struct{M'}$`, take its `$\Lang{L_N}$`-reduct `$\Struct{M}$`, and reference `$\Assign{c}{M'}$` and `$\Sat{M'}{\num{n} < c}$`.
~~~~

**Evidence**

~~~~text
Spanish introduced `$\Struct{M'}$` for the expanded model and took its reduct `$\Struct{M}$` to `$\Lang{L_N}$` before comparing with `$\Struct{N}$`. (`$\Struct{N}$` is an `$\Lang{L_N}$`-structure while the compactness model interprets `$\Lang{L_N} \cup \{c\}$`, so isomorphism with `$\Struct{N}$` requires taking the `$\Lang{L_N}$`-reduct.)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L56)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 579 · ES-FORM-10-18 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/basics/nonstandard-arithmetic.tex#L45)

## OLP-7b6f90c5b61

**Reported** · notation

content/model-theory/basics/nonstandard-arithmetic.tex · line 47

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
let $\Struct{M}$ interpret the non-logical constants of $\Lang{L}$ as $\mathbf{z} = \Assign{\Obj{0}}{M} \in \Domain{M}$, ${\prec} = \Assign{<}{M} \subseteq M^2$, $* = \Assign{\prime}{M} \colon \Domain{M} \to \Domain{M}$,
~~~~

**Correction or proposal**

~~~~text
Replace $\Lang{L}$ with $\Lang{L_N}$ and $M^2$ with $\Domain{M}^2$ on L49-50.
~~~~

**Evidence**

~~~~text
Uses undeclared generic $\Lang{L}$ instead of the declared arithmetic language $\Lang{L_N}$, and writes bare $M^2$ instead of $\Domain{M}^2$ for the domain of $\prec$. (The section defines $\Lang{L_N}$ on L13, L26, L31, L40 (never $\Lang{L}$ before L195) and writes $\Domain{M}$ for the domain everywhere else in the same sentence ($\in \Domain{M}$, $\Domain{M} \to \Domain{M}$, $\Domain{M}^2 \to \Domain{M}$).)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L49)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 580 · BN-SRC-507, ES-FORM-10-19 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/basics/nonstandard-arithmetic.tex#L47)

## OLP-3ddf46df49c

**Reported** · notation

content/model-theory/basics/nonstandard-arithmetic.tex · line 70

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
show that there are non-well-founded models of $ZF$, i.e., models $\mathfrak{M}$ such that $\dots x_2 \in x_1 \in x_0$.
~~~~

**Correction or proposal**

~~~~text
Bind `$x_0, x_1, \dots \in \Domain{M}$` and clarify that `$\in$` denotes the membership relation interpreted in `$\mathfrak{M}$`.
~~~~

**Evidence**

~~~~text
Spanish expanded this to state that `$\mathfrak{M}$`'s domain contains elements `$x_0, x_1, \ldots$` with `$\dots x_2 \in x_1 \in x_0$` where `$\in$` is interpreted in `$\mathfrak{M}$`. (In `models $\mathfrak{M}$ such that $\dots x_2 \in x_1 \in x_0$`, the elements `$x_i$` are unquantified and `$\in$` is not distinguished from metatheoretic membership.)
~~~~

**Scope**  
Review-time pull request reference other lines (#477)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 581 · ES-FORM-10-20 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/basics/nonstandard-arithmetic.tex#L70)

## OLP-6532054bf5b

**Reported** · mathematics

content/model-theory/basics/partial-iso.tex · line 114

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{prop}\ollabel{prop:qr-finite} Let $\Lang{L}$ be a finite purely relational !!{language}, i.e., a !!{language} containing finitely many !!{predicate}s and !!{constant}s, and no !!{function}s. Then for each $n \in \Nat$ there are only finitely many first-order !!{sentence}s in the !!{language} $\Lang{L}$ that have quantifier rank no greater than $n$, up to logical equivalence. \end{prop} \begin{proof} By induction on $n$. \end{proof}
~~~~

**Correction or proposal**

~~~~text
Omit 'purely relational' (when constants are allowed) and state the induction over formulas whose free variables lie in a fixed finite set of variables (which thm:b-n-f L181-183 also uses).
~~~~

**Evidence**

~~~~text
prop:qr-finite contradicts L87-88 by calling a language with constants 'purely relational', and the proof 'By induction on $n$' cannot induct on sentences alone without generalizing to formulas with free variables in a fixed finite set. (L87-88 explicitly defines 'purely relational' as having 'no functions or constants', contradicting L123-124; moreover, peeling a quantifier from a sentence yields a formula with a free variable, so induction on rank $n$ fails for sentences alone.)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L123)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 596 · EFR-164, FR-B-091, TR-CARRIED-EFR-164 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/basics/partial-iso.tex#L114)

## OLP-3ad01e84e44

**Reported** · mathematics

content/model-theory/basics/partial-iso.tex · line 123

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Let $\Lang{L}$ be a finite purely relational !!{language}, i.e., a   !!{language} containing finitely many !!{predicate}s and !!{constant}s,   and no !!{function}s. Then for each $n \in \Nat$ there are
~~~~

**Correction or proposal**

~~~~text
Use one explicit vocabulary convention; for this proposition say finite language with predicates and constants but no positive-arity function symbols, or revise the earlier definition consistently.
~~~~

**Evidence**

~~~~text
This definition of purely relational permits constants, while lines 87–88 in the same file explicitly exclude them. The two literal vocabulary descriptions differ in exactly the constant-symbol clause.
~~~~

**Scope**  
Review-time pull request reference yes (#477 L123)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 597 · F8-EN-MR-RECOVERY-0189-04, TR-CARRIED-F8-EN-MR-RECOVERY-0189-04 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/basics/partial-iso.tex#L123)

## OLP-5d4ae59fd29

**Reported** · mathematics

content/model-theory/basics/partial-iso.tex · line 131

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{proof}   By induction on $n$. \end{proof}
~~~~

**Correction or proposal**

~~~~text
Give the induction for formulas over each fixed finite variable tuple, with an additional variable available at a quantifier step, then specialize to sentences.
~~~~

**Evidence**

~~~~text
The one-line induction on rank omits the fixed finite free-variable set needed for the inductive formula classes. With unbounded variables, even the rank-zero formulas x_i=x_j supply an unbounded collection of distinct variable dependencies.
~~~~

**Scope**  
Review-time pull request reference yes (#477 L132)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 598 · F8-EN-MR-RECOVERY-0189-05, TR-CARRIED-F8-EN-MR-RECOVERY-0189-05 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/basics/partial-iso.tex#L131)

## OLP-cee58e390f7

**Reported** · notation

content/model-theory/basics/partial-iso.tex · line 144

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item $I_0(\mathbf{a},\mathbf{b})$ if and only if $\mathbf{a}$ and      $\mathbf{b}$ satisfy the same atomic !!{formula}s in  $\Struct{M}$      and  $\Struct{N}$; i.e., if $s_1(x_i) = a_i$ and $s_2(x_i) =      b_i$ and $!A$ is atomic with all !!{variable}s among      $x_1$, \dots,~$x_n$, then $\Sat{M}{!A}[s_1]$ if and      only if~$\Sat{N}{!A}[s_2]$.
~~~~

**Correction or proposal**

~~~~text
Name the common tuple length k and use x_1,...,x_k in this atomic clause, independently of the recursion index.
~~~~

**Evidence**

~~~~text
The atomic I_0 clause bounds variables by x_1,...,x_n, but n is the recursion index and is not declared to be the common tuple length. At I_0 this does not name the entries of an arbitrary nonempty tuple.
~~~~

**Scope**  
Review-time pull request reference yes (#477 L152)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 599 · F8-EN-MR-RECOVERY-0189-06, TR-CARRIED-F8-EN-MR-RECOVERY-0189-06 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/basics/partial-iso.tex#L144)

## OLP-ff8fcffb68d

**Reported** · notation

content/model-theory/basics/partial-iso.tex · line 149

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
if $s_1(x_i) = a_i$ and $s_2(x_i) = b_i$ and $!A$ is atomic with all !!{variable}s among $x_1$, \dots,~$x_n$, then $\Sat{M}{!A}[s_1]$ if and only if~$\Sat{N}{!A}[s_2]$.
~~~~

**Correction or proposal**

~~~~text
Use a distinct letter $k$ for the common length of $\mathbf{a}$ and $\mathbf{b}$: '$x_1, \dots, x_k$, where $k$ is the length of $\mathbf{a}$ and $\mathbf{b}$'.
~~~~

**Evidence**

~~~~text
In the base case $I_0(\mathbf{a}, \mathbf{b})$ of the recursion on $n$, L152 writes $x_1, \dots, x_n$, reusing the recursion index $n$ for the sequence length. (In item 1 of the definition of $I_n$ by recursion on $n$, the index is $0$ (not $n$), while $\mathbf{a}, \mathbf{b}$ can have any length $k \in \Nat$, so $x_1, \dots, x_n$ is a bound-variable collision.)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L152)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 600 · EFR-165, FR-B-092, TR-CARRIED-EFR-165 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/basics/partial-iso.tex#L149)

## OLP-0c32ad491ce

**Reported** · mathematics

content/model-theory/basics/partial-iso.tex · line 164

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Then $I_n (\mathbf{a},\mathbf{b})$ implies that for every $!A$ such that $\QuantRank{!A} \le n$, we have $\Sat{M}{!A}[\mathbf{a}]$ if and only if $\Sat{N}{!A}[\mathbf{b}]$ (where again $\mathbf{a}$ satisfies $!A$ if any $s$ such that $s(x_i) = a_i$ satisfies $!A$).
~~~~

**Correction or proposal**

~~~~text
Restrict $!A$ to formulas whose free variables are among $x_1, \dots, x_k$ where $k$ is the length of $\mathbf{a}$ and $\mathbf{b}$.
~~~~

**Evidence**

~~~~text
Unmarked Bengali edit restricted $!A$ to formulas whose free variables lie among the sequence-position variables, because L169-173 omits that restriction. (For $n = 0$ and empty sequences $\mathbf{a} = \mathbf{b} = \emptyseq$, $I_0(\emptyseq, \emptyseq)$ holds for any two structures in $\{P\}$, yet $!A = P(x_1)$ has $\QuantRank{!A} = 0$ and 'any $s$ satisfies $P(x_1)$' means $\forall x_1 P(x_1)$, which need not agree.)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L170)

**Attribution**  
bn, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 601 · unmarked-partial-iso-2, F8-EN-MR-RECOVERY-0189-07, TR-CARRIED-unmarked-partial-iso-2 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/basics/partial-iso.tex#L164)

## OLP-e12b0a2e7a8

**Reported** · mathematics

content/model-theory/basics/partial-iso.tex · line 167

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Then $I_n (\mathbf{a},\mathbf{b})$ implies that for every $!A$ such that $\QuantRank{!A} \le n$, we have $\Sat{M}{!A}[\mathbf{a}]$ if and only if $\Sat{N}{!A}[\mathbf{b}]$
~~~~

**Correction or proposal**

~~~~text
Restrict `$!A$` to formulas with free variables among `$x_1, \dots, x_k$` (where `$k$` is the length of `$\mathbf{a}, \mathbf{b}$`), and similarly fix a finite set of free variables when applying `prop:qr-finite`.
~~~~

**Evidence**

~~~~text
Spanish added that the free variables of `$!A$` lie among `$x_1, \dots, x_k$` (where `$k$` is the tuple length), and similarly restricted free variables in the proof's appeal to `prop:qr-finite`. (Without restricting the free variables of `$!A$` to `$x_1, \dots, x_k$`, satisfaction by `$\mathbf{a}$` is unconstrained on other free variables and there are infinitely many inequivalent formulas of rank `$\le n$`.)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L170)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 602 · ES-FORM-10-29, TR-CARRIED-ES-FORM-10-29 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/basics/partial-iso.tex#L167)

## OLP-7eb1088eb04

**Reported** · mathematics

content/model-theory/basics/partial-iso.tex · line 198

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
let $!T^a_n$ be set of !!{formula}s $!B(x,\mathbf{y})$ of rank no greater than $n$ satisfied by $\mathbf{a}a$ in $\Struct{M}$; $!T^a_n$ is finite, so we can assume it is a single first-order !!{formula}.
~~~~

**Correction or proposal**

~~~~text
State that $!T^a_n$ is finite up to logical equivalence and take the finite conjunction of one representative from each equivalence class.
~~~~

**Evidence**

~~~~text
Claims the syntactic set $!T^a_n$ of formulas of rank $\le n$ satisfied by $\mathbf{a}a$ is literally finite, whereas it is only finite up to logical equivalence. (If $!B \in !T^a_n$, then $!B \land !B$, $!B \land !B \land !B$, etc. all have the same quantifier rank $\le n$ and belong to $!T^a_n$, so $!T^a_n$ is syntactically infinite; prop:qr-finite only gives finitely many equivalence classes.)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L201)

**Attribution**  
bn, es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 603 · BN-SRC-116, FR-B-093, F8-EN-MR-RECOVERY-0189-08, TR-CARRIED-BN-SRC-116 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/basics/partial-iso.tex#L198)

## OLP-932ddc57227

**Reported** · mathematics

content/model-theory/basics/partial-iso.tex · line 201

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
$!T^a_n$ is finite, so we can assume it is a single first-order !!{formula}.
~~~~

**Correction or proposal**

~~~~text
Replace '$!T^a_n$ is finite' with '$!T^a_n$ is finite up to logical equivalence, so we can form a finite conjunction of one representative per equivalence class'.
~~~~

**Evidence**

~~~~text
Treats $!T^a_n$ as syntactically finite instead of taking a finite set of equivalence-class representatives and forming their conjunction. (Arbitrarily iterated conjunctions or double negations keep quantifier rank $\le n$, making $!T^a_n$ infinite syntactically; only the quotient by logical equivalence is finite.)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L201)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 604 · EFR-166, TR-CARRIED-EFR-166 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/basics/partial-iso.tex#L201)

## OLP-939e9d74c14

**Reported** · mathematics

content/model-theory/basics/partial-iso.tex · line 26

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item for every $n$-place !!{function} $f$: if $a_1$, \dots, $a_n$ are in the domain of $p$, then $p(\Assign f M (a_1, \dots,a_n)) = \Assign f N (p(a_1), \dots, p(a_n))$.
~~~~

**Correction or proposal**

~~~~text
Require 'if $a_1, \dots, a_n$ and $\Assign f M (a_1, \dots, a_n)$ are in the domain of $p$' (matching item 2's 'if $p(\Assign{c}{M})$ is defined').
~~~~

**Evidence**

~~~~text
Item 4 of the partial isomorphism definition asserts $p(\Assign f M (a_1, \dots, a_n)) = \Assign f N (p(a_1), \dots, p(a_n))$ without requiring $\Assign f M (a_1, \dots, a_n)$ to be in $\dom(p)$. (In $(\Nat, S)$ with successor $S$, if $a \in \dom(p)$ forced $S(a) \in \dom(p)$ for $p(S(a))$ to be defined, then every nonempty partial isomorphism would have infinite domain, contradicting finiteness (L15, L30).)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L27)

**Attribution**  
bn, es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 591 · EFR-167, FR-B-094, F8-EN-MR-RECOVERY-0189-01, TR-CARRIED-EFR-167 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/basics/partial-iso.tex#L26)

## OLP-86efa4cf159

**Reported** · mathematics

content/model-theory/basics/partial-iso.tex · line 61

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item if $n+1$ is odd, say $n = 2r$, then using the Forth property     find a $p_{n+1} \in I$ such that $p_n \subseteq p_{n+1}$     and $a_r$ is in the domain of $p_{n+1}$;   \item if $n+1$ is even, say $n+1 =2r$, then using the Back property     find a $p_{n+1} \in I$ such that $p_n \subseteq p_{n+1}$     and $b_r$ is in the range of $p_{n+1}$.
~~~~

**Correction or proposal**

~~~~text
At the even stage require b_{r-1} in the range; stages 2,4,6 then cover b_0,b_1,b_2.
~~~~

**Evidence**

~~~~text
The even stage n+1=2r starts with r=1, so the listed targets are b_1,b_2,... and b_0 has no required range stage. The arbitrary p_0 need not contain b_0.
~~~~

**Scope**  
Review-time pull request reference yes (#477 L70)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 592 · F8-EN-MR-RECOVERY-0189-02, TR-CARRIED-F8-EN-MR-RECOVERY-0189-02 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/basics/partial-iso.tex#L61)

## OLP-f3e288ce05d

**Reported** · mathematics

content/model-theory/basics/partial-iso.tex · line 68

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item if $n+1$ is even, say $n+1 =2r$, then using the Back property find a $p_{n+1} \in I$ such that $p_n \subseteq p_{n+1}$ and $b_r$ is in the range of $p_{n+1}$.
~~~~

**Correction or proposal**

~~~~text
Write $n = 2r+1$ (so $n+1 = 2r+2$ adds $b_r$ starting at $r=0$), or put $b_{r-1}$ when $n+1 = 2r$.
~~~~

**Evidence**

~~~~text
Because $n \ge 0$, the first even $n+1$ is $n+1 = 2$, giving $r = 1$, so $b_0$ is never guaranteed to enter the range of $p = \bigcup p_n$. (For $n = 0, 1, 2, 3, \dots$, even $n+1 \in \{2, 4, 6, \dots\}$ gives $r = (n+1)/2 \in \{1, 2, 3, \dots\}$, missing $b_0$ in $\Domain{N} = \{b_0, b_1, \dots\}$ (L60).)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L70)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 593 · BN-SRC-115, EFR-168, FR-B-095, TR-CARRIED-BN-SRC-115 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/basics/partial-iso.tex#L68)

## OLP-7b1c005ccfe

**Reported** · mathematics

content/model-theory/basics/partial-iso.tex · line 90

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
By induction on !!{formula}s, one shows that if $a_1$, \dots, $a_n$ and   $b_1$, \dots, $b_n$ are such that there is a partial isomorphism $p$   mapping each $a_i$ to $b_i$ and $s_1(x_i) =a_i$ and $s_2(x_i) =b_i$   (for $i =1$, \dots,~$n$), then $\Sat{M}{!A}[s_1]$ if   and only if $\Sat{N}{!A}[s_2]$. The case for $n=0$   gives $\Struct{M} \elemequiv \Struct{N}$.
~~~~

**Correction or proposal**

~~~~text
Bind p to the specified back-and-forth family I and restrict the formula free variables to the named tuple. Quantifier steps then use the stated extension property.
~~~~

**Evidence**

~~~~text
The induction premise states an arbitrary partial isomorphism, without membership in the back-and-forth family or a free-variable bound. The empty partial map between one-point relational structures with respectively true and false P already fails to preserve the sentence \lexists[x][P(x)].
~~~~

**Scope**  
Review-time pull request reference yes (#477 L95)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 594 · F8-EN-MR-RECOVERY-0189-03, TR-CARRIED-F8-EN-MR-RECOVERY-0189-03 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/basics/partial-iso.tex#L90)

## OLP-74a0340f441

**Reported** · mathematics

content/model-theory/basics/partial-iso.tex · line 94

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
one shows that if $a_1$, \dots, $a_n$ and $b_1$, \dots, $b_n$ are such that there is a partial isomorphism $p$ mapping each $a_i$ to $b_i$
~~~~

**Correction or proposal**

~~~~text
Require $p \in I$ where $I$ is a set of partial isomorphisms satisfying the back-and-forth property (defn:partialisom).
~~~~

**Evidence**

~~~~text
The induction hypothesis in the proof of thm:p-isom2 quantifies over any partial isomorphism $p$ rather than $p \in I$ for a back-and-forth system $I$. (Let $\Struct{M} = \Struct{N}$ be the disjoint union of linear orders $\{a_1 < a_2\}$ and $\{c_1 < c_2 < c_3\}$. Then $\Struct{M} \iso[p] \Struct{N}$, yet the finite partial isomorphism $p = \{(a_1,c_1),(a_2,c_2)\} \notin I$ fails to preserve $\exists y(x_2 < y)$.)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L95)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 595 · EFR-169, unmarked-partial-iso-1, FR-B-096, TR-CARRIED-EFR-169 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/basics/partial-iso.tex#L94)

## OLP-f622fe3c7a4

**Reported** · mathematics

content/model-theory/basics/substructures.tex · line 41

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If the language contains no constant or !!{function}s, then any $N \subseteq \Domain{M}$ determines a sub!!{structure}~$\Struct{N}$ of $\Struct M$ with !!{domain}~$\Domain{N} = N$
~~~~

**Correction or proposal**

~~~~text
Change 'any $N \subseteq \Domain{M}$' to 'any non-empty $N \subseteq \Domain{M}$' on L41-42.
~~~~

**Evidence**

~~~~text
Allows any $N \subseteq \Domain{M}$, including $N = \emptyset$, to determine a substructure $\Struct{N}$, even though domains of structures in OLP must be non-empty. (In OLP standard FOL semantics, every structure's domain is defined to be non-empty, so $N = \emptyset$ does not determine a structure.)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L41)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 605 · BN-SRC-112, EFR-170, FR-B-097 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/basics/substructures.tex#L41)

## OLP-9268243447e

**Reported** · wording

content/model-theory/interpolation/definability.tex · line 67

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
implicitly defines $P$ if and only $\Sigma(P)$ explicitly defines $P$.
~~~~

**Correction or proposal**

~~~~text
Change 'if and only $\Sigma(P)$' to 'if and only if $\Sigma(P)$' on L67.
~~~~

**Evidence**

~~~~text
Missing second 'if' in 'if and only $\Sigma(P)$' on L67. (Checked upstream definability.tex at a699128f (L67): the second 'if' is still absent in 'if and only $\Sigma(P)$'.)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L67)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 606 · BN-SRC-138, EFR-171, FR-B-098, TR-CARRIED-BN-SRC-138 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/interpolation/definability.tex#L67)

## OLP-4e5101ca369

**Reported** · notation

content/model-theory/interpolation/definability.tex · line 74

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\Sigma(P) & \Entails & \lforall[x_1][\dots \lforall[x_n] [(\Atom{P}{x_1,\dots, x_n} \liff !C(x_1,\dots,x_n))]]\\
~~~~

**Correction or proposal**

~~~~text
Remove the second & after \Entails on both lines of the align* block.
~~~~

**Evidence**

~~~~text
Extra & alignment tab after \Entails in align* creates a wide empty gap between \Entails and \lforall. (Checked upstream a699128f L74-77: uses & \Entails & inside align* (eqnarray syntax).)
~~~~

**Scope**  
Review-time pull request reference other lines (#477)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 607 · VIS-EN-003, TR-CARRIED-VIS-EN-003 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/interpolation/definability.tex#L74)

## OLP-e44439da54c

**Reported** · mathematics

content/model-theory/interpolation/definability.tex · line 80

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
First, we add !!{constant}s $c_1$, \dots,~$c_n$ to
~~~~

**Correction or proposal**

~~~~text
Specify new distinct constants c_1, ..., c_n.
~~~~

**Evidence**

~~~~text
Does not state explicitly that c_1, ..., c_n are new distinct constants not already in L. (Constants must be fresh so they do not occur in \Sigma(P) or \Sigma(P').)
~~~~

**Scope**  
Review-time pull request reference other lines (#477)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 608 · ES-RES-025, TR-CARRIED-ES-RES-025 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/interpolation/definability.tex#L80)

## OLP-c4bdc05cca4

**Reported** · notation

content/model-theory/interpolation/definability.tex · line 95

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Then $!D(P) \land !D(P') \Entails \Atom{P}{c_1, \dots, c_n} \to P'c_1\dots c_n$.
~~~~

**Correction or proposal**

~~~~text
Replace $P'c_1\dots c_n$ with $\Atom{P'}{c_1, \dots, c_n}$ on L96.
~~~~

**Evidence**

~~~~text
Writes raw unpunctuated $P'c_1\dots c_n$ right next to $\Atom{P}{c_1, \dots, c_n}$ in the same formula instead of using OLP's configurable $\Atom{P'}{c_1, \dots, c_n}$ macro. (Lines 84, 90, 101, 107 all use $\Atom{P'}{c_1, \dots, c_n}$; under OLP's default parenthesized atom style, L96 renders inconsistently as $P(c_1,\dots,c_n) \to P'c_1\dots c_n$.)
~~~~

**Scope**  
Review-time pull request reference other lines (#477)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 609 · BN-SRC-137, TR-CARRIED-BN-SRC-137 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/interpolation/definability.tex#L95)

## OLP-6a33d95a59e

**Reported** · mathematics

content/model-theory/interpolation/interpolation-proof.tex · line 138

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Since $\Gamma^*$ is maximally consistent, it has a model $\Struct{M}'_1$ whose !!{domain} $\Domain{M'_1}$ comprises all and only the elements $\Assign{c}{M'_1}$ interpreting the !!{constant}s---just like in the proof of the completeness theorem (\olref[fol][com][cth]{thm:completeness}). Similarly, $\Delta^*$ has a model $\Struct{M}'_2$ whose !!{domain} $\Domain{M'_2}$ is given by the interpretations $\Assign{c}{M'_2}$ of the !!{constant}s. Let $\Struct{M_1}$ be obtained from $\Struct{M'_1}$ by dropping interpretations for !!{constant}s, !!{function}s, and !!{predicate}s in $\Lang{L'_1} \setminus \Lang{L'_0}$, and similarly for $\Struct{M_2}$. Then the map $h \colon M_1 \to M_2$ defined by $h(\Assign{c}{M'_1}) = \Assign{c}{M'_2}$ is an isomorphism in $\Lang{L}'_0$, because $\Gamma^* \cap \Delta^*$ is maximally consistent in $\Lang{L}'_0$, as shown.
~~~~

**Correction or proposal**

~~~~text
Specify that every element of $\Domain{M'_1}$ and $\Domain{M'_2}$ is named by one of the added common constants $\Obj c_k \in \Lang{L}'_0$ (via witnessing $\lexists[x][\eq[x][t]]$) and restrict $c$ in $h(\Assign{c}{M'_1}) = \Assign{c}{M'_2}$ to those shared constants.
~~~~

**Evidence**

~~~~text
Unmarked Bengali edit explained witness closure ($\lexists[x][\eq[x][t]]$) and restricted $c$ in $h(\Assign{c}{M'_1}) = \Assign{c}{M'_2}$ to the added common constants, because L145-156 leaves $c$ unrestricted over all constants. (If $\Lang{L}_1 \setminus \Lang{L}_2$ contains a constant $d$, then $\Assign{d}{M'_2}$ is not defined at all, so $h(\Assign{c}{M'_1}) = \Assign{c}{M'_2}$ is ill-defined unless $c$ is restricted to $\Lang{L}'_0$ (specifically the added constants $\Obj c_k$).)
~~~~

**Scope**  
Review-time pull request reference other lines (#477)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 614 · unmarked-interpolation-proof-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/interpolation/interpolation-proof.tex#L138)

## OLP-ddab7013d99

**Reported** · mathematics

content/model-theory/interpolation/interpolation-proof.tex · line 14

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If $\Entails !A \lif !B$, then there is !!a{sentence} $!C$ such that $\Entails !A \lif !C$ and $\Entails !C \lif !B$, and every !!{constant}, !!{function}, and !!{predicate} (other than $\eq$) in $!C$ occurs both in $!A$ and~$!B$.
~~~~

**Correction or proposal**

~~~~text
State explicitly: 'If $!A$ and $!B$ are !!{sentence}s and $\Entails !A \lif !B$, then ...'.
~~~~

**Evidence**

~~~~text
Spanish inserted that $!A$ and $!B$ are sentences, because the theorem statement omits this hypothesis while claiming the interpolant $!C$ is a sentence. (If $!A$ and $!B$ have free variables (e.g., $\Atom{P}{x} \lif \Atom{P}{x}$), no sentence $!C$ satisfies $\Entails !A \lif !C$ and $\Entails !C \lif !B$.)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L15)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 610 · ES-FORM-11-01 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/interpolation/interpolation-proof.tex#L14)

## OLP-1f199e3b185

**Reported** · notation

content/model-theory/interpolation/interpolation-proof.tex · line 153

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Then the map $h \colon M_1 \to M_2$ defined by $h(\Assign{c}{M'_1}) = \Assign{c}{M'_2}$ is an isomorphism in $\Lang{L}'_0$, because $\Gamma^* \cap \Delta^*$ is maximally consistent in $\Lang{L}'_0$, as shown.
~~~~

**Correction or proposal**

~~~~text
Write $h \colon \Domain{M_1} \to \Domain{M_2}$ and specify that $c$ ranges over the shared new constants $c_n$ of $\Lang{L}'_0$ (which already cover both domains via existential witnesses).
~~~~

**Evidence**

~~~~text
Spanish changed $h \colon M_1 \to M_2$ to $h \colon \Domain{M_1} \to \Domain{M_2}$, restricted the domain constants to the shared new constants $c_n$ via $\lexists[x][\eq[x][t]]$, and added well-definedness/bijectivity details. (Constants in $\Lang{L}_1 \setminus \Lang{L}_2$ are not interpreted in $\Struct{M'_2}$, so $h(\Assign{c}{M'_1}) = \Assign{c}{M'_2}$ is only defined for constants $c$ of $\Lang{L}'_0$, and the domain/codomain notation should be $\Domain{M_1} \to \Domain{M_2}$.)
~~~~

**Scope**  
Review-time pull request reference other lines (#477)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 615 · ES-FORM-11-04 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/interpolation/interpolation-proof.tex#L153)

## OLP-786a308ca33

**Reported** · mathematics

content/model-theory/interpolation/interpolation-proof.tex · line 162

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Let us now define a model $\Struct{M}$ for the !!{language} $\Lang{L_1} \cup \Lang{L_2}$ as follows: \begin{enumerate} \item The !!{domain} $\Domain{M}$ is just $\Domain{M_2}$, i.e., the set of all elements $\Assign{c}{M'_2}$; \item If !!a{predicate}~$P$ is in $\Lang{L_2} \setminus \Lang{L_1}$ then $\Assign{P}{M} = \Assign{P}{M'_2}$; \item If a predicate $P$ is in $\Lang{L}_1\setminus \Lang{L}_2$ then $\Assign{P}{M} = h(\Assign{P}{M'_2})$, i.e., $\tuple{\Assign{c_1}{M'_2}, \dots, \Assign{c_n}{M'_2}} \in \Assign{P}{M}$ if and only if $\tuple{\Assign{c_1}{M'_1}, \dots, \Assign{c_n}{M'_1}} \in \Assign{P}{M'_1}$. \item If !!a{predicate} $P$ is in $\Lang{L}_0$ then $\Assign{P}{M} = \Assign{P}{M'_2} = h(\Assign{P}{M'_1})$. \item !!^{function}s of $\Lang{L}_1 \cup \Lang{L}_2$, including !!{constant}s, are handled similarly. \end{enumerate}
~~~~

**Correction or proposal**

~~~~text
Define $\Struct{M}$ for the expanded language $\Lang{L}'_1 \cup \Lang{L}'_2$ (and use $\Lang{L}'_0$ in item 4 and $\Lang{L}'_1 \cup \Lang{L}'_2$ in item 5).
~~~~

**Evidence**

~~~~text
Unmarked Bengali edit changed $\Lang{L}_1, \Lang{L}_2, \Lang{L}_0$ on L166-180 to primed $\Lang{L}'_1, \Lang{L}'_2, \Lang{L}'_0$, because L184-186 requires $\Struct{M}$ to interpret $\Lang{L}'_1$ and $\Lang{L}'_2$ (including the added constants $\Obj c_k$). (L184-186 immediately evaluates $\Struct{M}$ on all formulas of $\Lang{L'_1}$ and $\Lang{L'_2}$ and asserts $\Struct{M} \Entails \Gamma^* \cup \Delta^*$; without interpreting the added constants $\Obj c_k$, $\Struct{M}$ is not even a structure for $\Lang{L'_1} \cup \Lang{L'_2}$.)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L166)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 616 · unmarked-interpolation-proof-2 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/interpolation/interpolation-proof.tex#L162)

## OLP-1b7d4dcd569

**Reported** · notation

content/model-theory/interpolation/interpolation-proof.tex · line 165

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Let us now define a model $\Struct{M}$ for the !!{language} $\Lang{L_1} \cup \Lang{L_2}$ as follows:
~~~~

**Correction or proposal**

~~~~text
Define $\Struct{M}$ for $\Lang{L'_1} \cup \Lang{L'_2}$ (including the added constants $c_n$ in item 5), matching the final paragraph.
~~~~

**Evidence**

~~~~text
Spanish changed $\Lang{L_1} \cup \Lang{L_2}$ (and item 5's $\Lang{L}_1 \cup \Lang{L}_2$) to $\Lang{L'_1} \cup \Lang{L'_2}$ (and noted transporting assignments via $h$ in the final induction). (The final paragraph evaluates all formulas of $\Lang{L'_1}$ and $\Lang{L'_2}$ in $\Struct{M}$ and asserts $\Struct{M} \Entails \Gamma^* \cup \Delta^*$, which requires $\Struct{M}$ to interpret the expanded language $\Lang{L'_1} \cup \Lang{L'_2}$.)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L166)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 617 · ES-FORM-11-05 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/interpolation/interpolation-proof.tex#L165)

## OLP-c1e43056bc4

**Reported** · notation

content/model-theory/interpolation/interpolation-proof.tex · line 172

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item If a predicate $P$ is in $\Lang{L}_1\setminus \Lang{L}_2$ then $\Assign{P}{M} = h(\Assign{P}{M'_2})$, i.e., $\tuple{\Assign{c_1}{M'_2}, \dots, \Assign{c_n}{M'_2}} \in \Assign{P}{M}$ if and only if $\tuple{\Assign{c_1}{M'_1}, \dots, \Assign{c_n}{M'_1}} \in \Assign{P}{M'_1}$.
~~~~

**Correction or proposal**

~~~~text
Replace $h(\Assign{P}{M'_2})$ with $h(\Assign{P}{M'_1})$ on L173.
~~~~

**Evidence**

~~~~text
Writes $h(\Assign{P}{M'_2})$ instead of $h(\Assign{P}{M'_1})$ when transporting predicates $P \in \Lang{L}_1 \setminus \Lang{L}_2$. (Since $P \in \Lang{L}_1 \setminus \Lang{L}_2$, $P$ is not in the language of $\Struct{M}'_2$ so $\Assign{P}{M'_2}$ is undefined, $h \colon M_1 \to M_2$ takes inputs from $M'_1$, and the immediately following 'i.e.' clause explicitly uses $\Assign{P}{M'_1}$.)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L173)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 618 · BN-SRC-136, EFR-172, FR-B-099 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/interpolation/interpolation-proof.tex#L172)

## OLP-c48fa98d1c9

**Reported** · mathematics

content/model-theory/interpolation/interpolation-proof.tex · line 39

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Let $!A_0$, $!A_1$, $!A_2$, \dots enumerate the !!{sentence}s of $\Lang{L}_1$, and $!B_0$, $!B_1$, $!B_2$, \dots enumerate the !!{sentence}s of~$\Lang{L}_2$.
~~~~

**Correction or proposal**

~~~~text
Replace $\Lang{L}_1$ and $\Lang{L}_2$ with $\Lang{L}'_1$ and $\Lang{L}'_2$ on L41-43.
~~~~

**Evidence**

~~~~text
Enumerates sentences of the unexpanded languages $\Lang{L}_1$ and $\Lang{L}_2$ instead of the constant-expanded languages $\Lang{L}'_1$ and $\Lang{L}'_2$. (L107-110 proves $\Gamma^*$ is maximally consistent in $\Lang{L}'_1$ by taking any $!A_n$ from this enumeration; if $!A_n$ only enumerated $\Lang{L}_1$, sentences using the added constants $\Obj c_k$ would never be decided or witnessed.)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L41)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 611 · EFR-174, FR-B-100 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/interpolation/interpolation-proof.tex#L39)

## OLP-44127689062

**Reported** · wording

content/model-theory/interpolation/interpolation-proof.tex · line 45

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Assuming $(\Gamma_n, \Delta_n)$ are already defined, define $\Gamma_{n+1}$ and $\Delta_{n+1}$ by:
~~~~

**Correction or proposal**

~~~~text
Specify that $\Gamma_{n+1}$ extends $\Gamma_n$ (staying $\Gamma_n$ in the separable case), and similarly for $\Delta_{n+1}$ and $\Delta_n$.
~~~~

**Evidence**

~~~~text
Spanish explicitly initialized $\Gamma_{n+1} = \Gamma_n$ and $\Delta_{n+1} = \Delta_n$ before items 1-2, because the inductive definition omits stating that $\Gamma_n \subseteq \Gamma_{n+1}$ and what happens in the separable else-branch. (Clauses 1 and 2 only state 'put $!A_n$ in $\Gamma_{n+1}$' when inseparable without explicitly defining $\Gamma_{n+1} = \Gamma_n$ in the separable case or including $\Gamma_n$.)
~~~~

**Scope**  
Review-time pull request reference other lines (#477)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 612 · ES-FORM-11-02 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/interpolation/interpolation-proof.tex#L45)

## OLP-75472f868ca

**Reported** · notation

content/model-theory/interpolation/interpolation-proof.tex · line 86

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
For \olref{part-a}, if $\Delta_{n+1} = \Delta_n \cup \{ !B_n \}$ then $\Gamma_{n+1}$ and $\Delta_{n+1}$ are inseparable by construction (even when $!B_n$ is existential, by \olref[sep]{lem:sep2});
~~~~

**Correction or proposal**

~~~~text
Replace '$\Delta_{n+1} = \Delta_n \cup \{!B_n\}$' with '$!B_n \in \Delta_{n+1}$' (or include the witness $\Subst{!S}{c}{x}$ in the existential case), and similarly for $\Gamma_{n+2}$.
~~~~

**Evidence**

~~~~text
Spanish replaced the equality $\Delta_{n+1} = \Delta_n \cup \{!B_n\}$ (and similarly $\Gamma_{n+2} = \Gamma_{n+1} \cup \{!A_{n+1}\}$) with prose ('if $!B_n$ was added'), because when $!B_n$ or $!A_{n+1}$ is existential, the new set also includes a witness sentence. (When $!B_n$ is existential, construction clause 2 puts both $!B_n$ and $\Subst{!S}{c}{x}$ into $\Delta_{n+1}$, so $\Delta_{n+1} \neq \Delta_n \cup \{!B_n\}$.)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L88)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 613 · ES-FORM-11-03 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/interpolation/interpolation-proof.tex#L86)

## OLP-72e10c15cb4

**Reported** · mathematics

content/model-theory/interpolation/introduction.tex · line 13

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The interpolation theorem is the following result: Suppose $\Entails !A \lif !B$. Then there is !!a{sentence} $!C$ such that
~~~~

**Correction or proposal**

~~~~text
State explicitly: 'Suppose $!A$ and $!B$ are !!{sentence}s and $\Entails !A \lif !B$.'
~~~~

**Evidence**

~~~~text
Spanish inserted that $!A$ and $!B$ are sentences, because the introductory statement omits this hypothesis while requiring $!C$ to be a sentence. (Without assuming $!A$ and $!B$ are sentences, an interpolant $!C$ need not be a sentence (e.g., when $!A$ and $!B$ share a free variable).)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L13)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 619 · ES-FORM-11-06, TR-CARRIED-ES-FORM-11-06 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/interpolation/introduction.tex#L13)

## OLP-f8be8b74801

**Reported** · notation

content/model-theory/interpolation/separation.tex · line 104

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item $c$ does occur in $!C$ so that $!C$ has the form $\Subst{!C}{c}{x}$. Then we have that \[ \Gamma \cup \{ \lexists[x][!S], \Subst{!S}{c}{x}\} \Entails \Subst{!C}{c}{x}, \]
~~~~

**Correction or proposal**

~~~~text
Use a fresh metavariable $!D$ (not containing $c$, with at most $x$ free) so $!C = \Subst{!D}{c}{x}$ throughout item 2.
~~~~

**Evidence**

~~~~text
Spanish introduced a distinct metavariable $!D$ ($!C = \Subst{!D}{c}{x}$) throughout item 2 because the English reuses $!C$ for both the separating sentence and the $c$-free formula. (Writing that $!C$ has the form $\Subst{!C}{c}{x}$ conflates the sentence $!C$ (containing $c$) with the open formula in which $c$ is substituted for $x$.)
~~~~

**Scope**  
Review-time pull request reference other lines (#477)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 624 · ES-FORM-11-10 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/interpolation/separation.tex#L104)

## OLP-d1e141723b0

**Reported** · mathematics

content/model-theory/interpolation/separation.tex · line 22

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{defn} A sentence $!C$ \emph{separates} sets of sentences $\Gamma$ and $\Delta$ if and only if $\Gamma \Entails !C$ and $\Delta \Entails \lnot !C$.
~~~~

**Correction or proposal**

~~~~text
Specify 'A sentence $!C$ of a language $\Lang{L}$ separates $\Gamma$ and $\Delta$ in $\Lang{L}$' (matching the later phrase 'inseparable in $\Lang{L}_0$').
~~~~

**Evidence**

~~~~text
Spanish added prose specifying that separation is relative to a fixed language (the common language of $!A$ and $!B$), because the definition omits the language parameter. (Without restricting $!C$ to a specified language, any $\Gamma$ and $\Delta$ with a finite entailed consequence $!A$ of $\Gamma$ inconsistent with $\Delta$ are trivially separated by $!A$.)
~~~~

**Scope**  
Review-time pull request reference other lines (#477)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 620 · ES-FORM-11-07 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/interpolation/separation.tex#L22)

## OLP-8a33d98bc0d

**Reported** · wording

content/model-theory/interpolation/separation.tex · line 52

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
and let $\Lang{L}'_0$ be obtained by the addition of infinitely many new !!{constant}s $\Obj c_n$ for $n \ge 0$.
~~~~

**Correction or proposal**

~~~~text
Clarify that the new constants $\Obj c_n$ do not occur in $\Gamma$ or $\Delta$.
~~~~

**Evidence**

~~~~text
Spanish added that the new constants $\Obj c_n$ do not occur in $\Gamma$ or $\Delta$. (If some $\Obj c_n$ were merely outside $\Lang{L}_0$ (the common language) yet occurred in $\Gamma$ or $\Delta$, Generalization on $c$ in the proof would fail.)
~~~~

**Scope**  
Review-time pull request reference other lines (#477)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 621 · ES-FORM-11-08 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/interpolation/separation.tex#L52)

## OLP-be10729ce6d

**Reported** · notation

content/model-theory/interpolation/separation.tex · line 61

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
for some $!C \in \Lang{L}_0$ (where $c$ is a new !!{constant}---the case where $!C$ contains more than one such new !!{constant} is similar).
~~~~

**Correction or proposal**

~~~~text
Replace 'where $!C$ contains more than one such new !!{constant}' with 'where the separating sentence contains more than one such new !!{constant}' on L62-63.
~~~~

**Evidence**

~~~~text
Unmarked Bengali edit replaced '$!C$' with 'the separating sentence', because $!C \in \Lang{L}_0$ cannot contain any new constant from $\Lang{L}'_0 \setminus \Lang{L}_0$. (By L61-62, $!C \in \Lang{L}_0$ has no new constants; it is the separating sentence $\Subst{!C}{c}{x} \in \Lang{L}'_0$ that contains the new constant $c$ (or multiple new constants).)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L62)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 622 · unmarked-separation-1, ES-FORM-11-09 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/interpolation/separation.tex#L61)

## OLP-da10c7f0d2b

**Reported** · notation

content/model-theory/interpolation/separation.tex · line 74

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
$\Subst{!C}{c}{x} \Entails \lnot !H$, whence also $\lforall[x][!C] \Entails \lnot \delta$. Contraposition again gives $!H \Entails \lnot \lforall[x][!C]$.
~~~~

**Correction or proposal**

~~~~text
Replace $\lnot \delta$ with $\lnot !H$ on L75.
~~~~

**Evidence**

~~~~text
Writes undefined symbol $\lnot \delta$ instead of $\lnot !H$ as the consequent of $\lforall[x][!C]$. ($\delta$ is never defined in separation.tex; L67 defines $!H$, L74 has $\Subst{!C}{c}{x} \Entails \lnot !H$, and L75 immediately contraposes to $!H \Entails \lnot \lforall[x][!C]$.)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L75)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 623 · BN-SRC-134, EFR-176, FR-B-101 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/interpolation/separation.tex#L74)

## OLP-a0e0de7f333

**Reported** · mathematics

content/model-theory/lindstrom/abstract-logics.tex · line 124

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
the relativization of !!a{sentence} $!E$ to $\Atom{R}{x, c_1, \dots, c_n}$ is obtained by replacing each !!{subformula} $\lforall[x][!F]$ by $\lforall[x][(\Atom{R}{x, c_1, \dots, c_n} \lif \ !F)]$.
~~~~

**Correction or proposal**

~~~~text
Add that each existential subformula $\lexists[x][!F]$ is replaced by $\lexists[x][(\Atom{R}{x, c_1, \dots, c_n} \land !F)]$ (and similarly for bound variables other than $x$).
~~~~

**Evidence**

~~~~text
Unmarked Bengali edit added the clause replacing $\lexists[x][!F]$ by $\lexists[x][(\Atom{R}{x, c_1, \dots, c_n} \land !F)]$, because L127-128 only relativizes $\lforall$ and omits $\lexists$. (In OLP's first-order syntax, $\lexists$ is a primitive quantifier alongside $\lforall$; replacing only $\lforall$ leaves $\lexists[x][!F]$ quantifying over all of $\Domain{M}$ rather than $\Domain{N}$.)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L127)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 630 · unmarked-abstract-logics-3, ES-FORM-11-13 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/lindstrom/abstract-logics.tex#L124)

## OLP-3a484cebd0b

**Reported** · mathematics

content/model-theory/lindstrom/abstract-logics.tex · line 54

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item (\emph{Expansion Property}) For each $!E \in L(\Lang{L})$ there is a \emph{finite} subset $\Lang{L'}$ of $\Lang{L}$ such that the relation $\Struct{M} \models_L !E$ depends only on the reduct of $\Struct{M}$ to $\Lang{L'}$;
~~~~

**Correction or proposal**

~~~~text
Add '$!E \in L(\Lang{L'})$ and' before 'the relation $\Struct{M} \models_L !E$' on L57.
~~~~

**Evidence**

~~~~text
The Expansion Property omits requiring $!E \in L(\Lang{L'})$ (the occurrence property), which ls-property.tex later assumes when reducing to a finite language. (ls-property.tex L53-54 writes 'by the Expansion Property we can assume that $!E \in L(\Lang{L})$ for a finite language $\Lang{L}$', which does not follow from L55-60 unless $!E \in L(\Lang{L'})$ is included.)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L57)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 625 · EFR-179, FR-B-102 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/lindstrom/abstract-logics.tex#L54)

## OLP-a6c794487f6

**Reported** · notation

content/model-theory/lindstrom/abstract-logics.tex · line 70

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
where $\Struct{M}'$ is the $\Lang{L}'$-!!{structure} corresponding to $\Lang{L}$ and $!E' \in L(\Lang{L}')$.
~~~~

**Correction or proposal**

~~~~text
Replace 'corresponding to $\Lang{L}$' with 'corresponding to $\Struct{M}$' on L70-71.
~~~~

**Evidence**

~~~~text
Unmarked Bengali edit dropped 'to $\Lang{L}$' on L70-71 because 'the $\Lang{L}'$-structure corresponding to $\Lang{L}$' is a typo for 'corresponding to $\Struct{M}$'. (In the Renaming Property (L68-71), $\Struct{M}'$ is the renamed $\Lang{L}'$-structure corresponding to the given $\Lang{L}$-structure $\Struct{M}$, not to the language $\Lang{L}$.)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L71)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 626 · unmarked-abstract-logics-1, ES-FORM-11-11 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/lindstrom/abstract-logics.tex#L70)

## OLP-21d68afe614

**Reported** · mathematics

content/model-theory/lindstrom/abstract-logics.tex · line 80

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item (\emph{Quantifier Property}) For each constant $c$ in $\Lang{L}$ and $!E \in L(\Lang{L})$ there is a $!F \in L(\Lang{L})$ such that \[ \Mod[L'](L){!F} = \Setabs{\Struct{M}}{\Expan{M}{a} \in \Mod[L](L){!E} \text{ for some } a \in \Domain{M}}, \] where $\Lang{L'} = \Lang{L} \setminus \{c\}$ and $\Expan{M}{a}$ is the expansion of $\Struct{M}$ to $\Lang{L}$ assigning $a$ to~$c$. \item (\emph{Relativization Property}) Given !!a{sentence} $!E \in L(\Lang{L})$ and symbols $R$, $c_1$, \dots, $c_n$ not in $\Lang{L}$, there is !!a{sentence} $!F \in L(\Lang{L} \cup \{R,c_1,\ldots,c_n\})$ called the \emph{relativization} of $!E$ to $\Atom{R}{x, c_1, \dots c_n}$, such that for each !!{structure}~$\Struct{M}$: \[ \Expan{M}{X, b_1, \ldots, b_n} \models_L !F \text{ if and only if } \Struct{N} \models_L !E, \] where $\Struct{N}$ is the substructure of $\Struct{M}$ with !!{domain} $\Domain{N} = \Setabs{a\in \Domain{M}}{\Assign{R}{M}(a, b_1, \dots, b_n)}$ (see \olref[bas][sub]{rem:substructure}), and $\Expan{M}{X, b_1, \ldots, b_n}$ is the expansion of $\Struct{M}$ interpreting $R$, $c_1$, \dots, $c_n$ by $X$, $b_1,$ \dots, $b_n$, respectively (with $X \subseteq M^{n+1}$).
~~~~

**Correction or proposal**

~~~~text
Change $!F \in L(\Lang{L})$ to $!F \in L(\Lang{L'})$ on L81, and change $\Assign{R}{M}(a, b_1, \dots, b_n)$ to $\tuple{a, b_1, \dots, b_n} \in X$ on L100.
~~~~

**Evidence**

~~~~text
Item 6 writes $!F \in L(\Lang{L})$ instead of $!F \in L(\Lang{L'})$ even though $\Mod[L'](L){!F}$ takes $\Lang{L'}$-structures, and item 7 writes $\Assign{R}{M}(a, b_1, \dots, b_n)$ even though $R \notin \Lang{L}$. (In item 6, $\Lang{L'} = \Lang{L} \setminus \{c\}$ is the language of $\Mod[L'](L){!F}$, requiring $!F \in L(\Lang{L'})$. In item 7, L91 explicitly specifies $R \notin \Lang{L}$, so $\Struct{M}$ has no interpretation $\Assign{R}{M}$; the expansion interprets $R$ as $X$.)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L81)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 627 · EFR-180, FR-B-103 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/lindstrom/abstract-logics.tex#L80)

## OLP-187d876c1be

**Reported** · mathematics

content/model-theory/lindstrom/abstract-logics.tex · line 85

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
such that for each !!{structure}~$\Struct{M}$: \[ \Expan{M}{X, b_1, \ldots, b_n} \models_L !F \text{ if and only if } \Struct{N} \models_L !E, \] where $\Struct{N}$ is the substructure of $\Struct{M}$ with !!{domain} $\Domain{N} = \Setabs{a\in \Domain{M}}{\Assign{R}{M}(a, b_1, \dots, b_n)}$ (see \olref[bas][sub]{rem:substructure}), and $\Expan{M}{X, b_1, \ldots, b_n}$ is the expansion of $\Struct{M}$ interpreting $R$, $c_1$, \dots, $c_n$ by $X$, $b_1,$ \dots, $b_n$, respectively (with $X \subseteq M^{n+1}$).
~~~~

**Correction or proposal**

~~~~text
Require $\Domain{N}$ to be non-empty and closed under constants/functions of $\Lang{L}$ so $\Struct{N}$ is a substructure, and write $X \subseteq \Domain{M}^{n+1}$.
~~~~

**Evidence**

~~~~text
Spanish added that $\Domain{N}$ must be non-empty and contain all constant interpretations of $\Lang{L}$, and changed $X \subseteq M^{n+1}$ to $X \subseteq \Domain{M}^{n+1}$. (For an arbitrary $X \subseteq \Domain{M}^{n+1}$, $\Domain{N}$ can be empty or miss constants of $\Lang{L}$, failing to determine a substructure $\Struct{N}$; also $M^{n+1}$ omits the domain delimiter.)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L99)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 628 · ES-FORM-11-12 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/lindstrom/abstract-logics.tex#L85)

## OLP-7f254bbf4f7

**Reported** · mathematics

content/model-theory/lindstrom/abstract-logics.tex · line 99

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
where $\Struct{N}$ is the substructure of $\Struct{M}$ with !!{domain} $\Domain{N} = \Setabs{a\in \Domain{M}}{\Assign{R}{M}(a, b_1, \dots, b_n)}$ (see \olref[bas][sub]{rem:substructure}),
~~~~

**Correction or proposal**

~~~~text
Assume $\Domain{N}$ is non-empty and closed under any constants (and functions) of $\Lang{L}$ so that $\Struct{N}$ is a well-defined substructure of $\Struct{M}$.
~~~~

**Evidence**

~~~~text
Unmarked Bengali edit added that $\Domain{N}$ is assumed non-empty and contains all constant interpretations of $\Lang{L}$, because L99-101 asserts $\Struct{N}$ is a substructure without those hypotheses. (If $X = \emptyset$, then $\Domain{N} = \emptyset$ is not a valid structure domain; and if $\Lang{L}$ has a constant $c$ with $\Assign{c}{M} \notin \Domain{N}$, no substructure of $\Struct{M}$ has domain $\Domain{N}$ (rem:substructure only covers languages without constants or functions).)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L99)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 629 · unmarked-abstract-logics-2 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/lindstrom/abstract-logics.tex#L99)

## OLP-73a218b4076

**Reported** · notation

content/model-theory/lindstrom/lindstrom-proof.tex · line 101

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
saying that $\le$ is a discrete linear ordering with first but no last element and such that $\Struct{M}_n \models !E$, $\Struct{N}_n \not\models !E$,
~~~~

**Correction or proposal**

~~~~text
Replace $\Struct{M}_n \models !E$, $\Struct{N}_n \not\models !E$ with $\Struct{M}_n \models_L !E$, $\Struct{N}_n \not\models_L !E$ on L102-103.
~~~~

**Evidence**

~~~~text
Unmarked Bengali edit changed $\models$ to $\models_L$ on L102-103, because $!E \in L(\Lang{L})$ is an abstract-logic sentence, not a first-order sentence. (Compare L68-69 ($\Struct{M}_n \models_L !E$ whereas $\Struct{N}_n \not\models_L !E$) and L110-111 ($\Struct{M_{n^*}} \models_L !E$ and $\Struct{N_{n^*}} \not\models_L !E$); $\models$ without subscript denotes first-order satisfaction.)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L102)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 637 · unmarked-lindstrom-proof-3, TR-CARRIED-unmarked-lindstrom-proof-3 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/lindstrom/lindstrom-proof.tex#L101)

## OLP-25651641a75

**Reported** · mathematics

content/model-theory/lindstrom/lindstrom-proof.tex · line 107

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
But now we can define a set $\mathcal{I}$ of pairs of $k$-tuples from $\Domain{M_{n^*}}$ and $\Domain{N_{n^*}}$ by putting $\tuple{\mathbf{a}, \mathbf{b}} \in \mathcal{I}$ if and only if $J(n^*-k, \mathbf{a}, \mathbf{b})$, where $k$ is the length of $\mathbf{a}$ and $\mathbf{b}$.
~~~~

**Correction or proposal**

~~~~text
Use a 4-ary relation $J(m, n, \mathbf{a}, \mathbf{b})$ indexing both the pair $(\Struct{M}_m, \Struct{N}_m)$ and the back-and-forth rank $n$, and define $\mathcal{I}$ using $J(n^*, n^*-k, \mathbf{a}, \mathbf{b})$.
~~~~

**Evidence**

~~~~text
Uses a ternary relation $J(n, \mathbf{a}, \mathbf{b})$ (instantiated as $J(n^*-k, \mathbf{a}, \mathbf{b})$), which conflates the fixed component index $m = n^*$ with the decreasing back-and-forth rank $n = n^*-k$. (With only one index in $J$, $J(n^*-k, \mathbf{a}, \mathbf{b})$ shifts to the structures $\Struct{M}_{n^*-k}, \Struct{N}_{n^*-k}$ instead of staying in $\Struct{M}_{n^*}, \Struct{N}_{n^*}$.)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L115)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 638 · FR-B-106, TR-CARRIED-FR-B-106 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/lindstrom/lindstrom-proof.tex#L107)

## OLP-d6cfc4011b1

**Reported** · notation

content/model-theory/lindstrom/lindstrom-proof.tex · line 17

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Now let $\Struct{M}$ be the !!{structure} whose !!{domain} comprises the !!{domain}s of $\Struct{M}^*$ and $\Struct{N}^*$ as well as the natural numbers~$\Nat$ along with their natural ordering~$\le$, in the !!{language} with extra predicates representing the !!{domain}s $\Domain{M}$, $\Domain{N}$, $\Domain{M}^{<\omega}$ and $\Domain{N}^{<\omega}$ as well as predicates coding the domains of $\Struct{M}_n$ and $\Struct{N}_n$ in the sense that: \begin{align*} \Domain{M_n} & = \Setabs{a \in \Domain{M}}{R(a, n)}; & \Domain{N_n} & = \Setabs{a \in \Domain{N}}{S(a,n)}; \\ \Domain{M}^{<\omega}_n & = \Setabs{a \in \Domain{M}^{<\omega}}{R(a,n)}; & \Domain{N}^{<\omega}_n & = \Setabs{a \in \Domain{N}^{<\omega}}{S(a,n)}. \end{align*} The !!{structure}~$\Struct{M}$ also has a ternary relation $J$ such that $J(n, \mathbf{a}, \mathbf{b})$ holds if and only if $I_n(\mathbf{a}, \mathbf{b})$. Now there is !!a{sentence}~$!D$ in the !!{language}~$\Lang{L}$ augmented by $R$, $S$, $J$, etc., saying that $\le$ is a discrete linear ordering with first but no last element and such that $\Struct{M}_n \models !E$, $\Struct{N}_n \not\models !E$, and for each $n$ in the ordering, $J(n, \mathbf{a}, \mathbf{b})$ holds if and only if $I_n(\mathbf{a}, \mathbf{b})$. Using the Compactness Property, we can find a model $\Struct{M}^*$ of $!D$ in which the ordering contains a non-standard element~$n^*$. In particular then $\Struct{M^*}$ will contain sub!!{structure}s $\Struct{M_{n^*}}$ and $\Struct{N_{n^*}}$ such that $\Struct{M_{n^*}} \models_L !E$ and $\Struct{N_{n^*}} \not\models_L !E$.
~~~~

**Correction or proposal**

~~~~text
Use a fresh name (e.g. $\Struct{A}$) for the combined structure on L83 and L96, and $\Struct{A}^*$ for the nonstandard model of $!D$ on L107 and L109.
~~~~

**Evidence**

~~~~text
Unmarked Bengali edit renamed the combined structure (L83, L96) to $\Struct{A}$ and the nonstandard model of $!D$ (L107, L109) to $\Struct{A}^*$/$\Struct{A^*}$ to eliminate severe symbol collisions with $\Struct{M}$ (L74) and $\Struct{M}^*$ (L77). (L74 defines $\Struct{M}$ as the union of $\Struct{M}_n$'s and L77 defines $\Struct{M}^*$ as its sequence-extension, yet L83 defines $\Struct{M}$ as a strictly larger structure containing $\Struct{M}^*$, and L107/L109 reuse $\Struct{M}^*$/$\Struct{M^*}$ for a nonstandard model of $!D$.)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L83)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 631 · unmarked-lindstrom-proof-2, TR-CARRIED-unmarked-lindstrom-proof-2 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/lindstrom/lindstrom-proof.tex#L17)

## OLP-f55dae290bf

**Reported** · mathematics

content/model-theory/lindstrom/lindstrom-proof.tex · line 30

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
let $!D_{\Struct{M}}$ be the conjunction of all first-order !!{sentence}s~$!E$ true in~$\Struct{M}$ with $\QuantRank{!E} \le n$ (this conjunction is finite),
~~~~

**Correction or proposal**

~~~~text
Form $!D_{\Struct{M}}$ as the finite conjunction of one representative from each logical-equivalence class of first-order sentences of rank $\le n$ true in $\Struct{M}$ (and avoid reusing $!E$).
~~~~

**Evidence**

~~~~text
Claims the conjunction of all first-order sentences true in $\Struct{M}$ of quantifier rank $\le n$ is finite, whereas only the set of logical-equivalence classes is finite. (Syntactically there are infinitely many sentences of rank $\le n$ true in $\Struct{M}$ (e.g. $!A, !A \land !A, \dots$); prop:qr-finite (recalled on L27-29) only ensures finiteness up to logical equivalence.)
~~~~

**Scope**  
Review-time pull request reference other lines (#477)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 632 · EFR-181, FR-B-104, TR-CARRIED-EFR-181 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/lindstrom/lindstrom-proof.tex#L30)

## OLP-0a113b9cc93

**Reported** · mathematics

content/model-theory/lindstrom/lindstrom-proof.tex · line 47

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{thm}[Lindstr\"om's Theorem] \ollabel{thm:lindstrom} Suppose $\tuple{L, \models_L}$ has the Compactness and the L\"owenheim--Skolem Properties. Then $\tuple{L, \models_L} \le \tuple{F, \models}$ (so $\tuple{L, \models_L}$ is equivalent to first-order logic).
~~~~

**Correction or proposal**

~~~~text
Assume that $\tuple{L, \models_L}$ is a normal abstract logic in lem:lindstrom and thm:lindstrom.
~~~~

**Evidence**

~~~~text
Both lem:lindstrom (L15) and thm:lindstrom (L48) omit the hypothesis that $\tuple{L, \models_L}$ is a normal abstract logic. (The proof explicitly invokes the Isomorphism Property (L69), Relativization/Expansion, thm:abstract-p-isom (which assumes normality), and $\tuple{F, \models} \le \tuple{L, \models_L}$ (for the parenthetical equivalence on L50-51); an abnormal logic without isomorphism invariance can satisfy Compactness and LS while failing $\le \tuple{F, \models}$.)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L48)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 633 · BN-SRC-914, EFR-182, FR-B-105, TR-CARRIED-BN-SRC-914 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/lindstrom/lindstrom-proof.tex#L47)

## OLP-c06527d9bc9

**Reported** · mathematics

content/model-theory/lindstrom/lindstrom-proof.tex · line 67

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
By the Isomorphism Property we can assume that all the $\Struct{M}_n$'s interpret the constants of the language by the same objects; furthermore, since there are only finitely many atomic !!{sentence}s in the language, we may also assume that they satisfy the same atomic !!{sentence}s (we can take a subsequence of the $\Struct{M}_n$'s otherwise). Let $\Struct{M}$ be the union of all the $\Struct{M}_n$'s, i.e., the unique minimal !!{structure} having each $\Struct{M}_n$ as a substructure.
~~~~

**Correction or proposal**

~~~~text
First pass to a subsequence agreeing on atomic sentences, then use the Isomorphism Property so the structures agree on constants and are otherwise pairwise disjoint, ensuring their union $\Struct{M}$ has each $\Struct{M}_n$ as a substructure (also note L61 says 'purely relational' while L70 uses constants).
~~~~

**Evidence**

~~~~text
Unmarked Bengali edit reordered the atomic-sentence subsequence before constant alignment and added pairwise disjointness of domains outside the shared constants, because without disjointness the union structure $\Struct{M}$ need not exist. (If $\Struct{M}_1$ and $\Struct{M}_2$ share a non-constant element $a$ with $a \in \Assign{P}{M_1}$ and $a \notin \Assign{P}{M_2}$, no structure $\Struct{M}$ has both $\Struct{M}_1$ and $\Struct{M}_2$ as substructures; also if $c_1 = c_2$ holds in $\Struct{M}_1$ but fails in $\Struct{M}_2$, constants cannot be aligned before taking a subsequence.)
~~~~

**Scope**  
Review-time pull request reference other lines (#477)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 634 · unmarked-lindstrom-proof-1, TR-CARRIED-unmarked-lindstrom-proof-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/lindstrom/lindstrom-proof.tex#L67)

## OLP-29d10c72fb7

**Reported** · notation

content/model-theory/lindstrom/lindstrom-proof.tex · line 81

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Now let $\Struct{M}$ be the !!{structure} whose !!{domain} comprises the !!{domain}s of $\Struct{M}^*$ and $\Struct{N}^*$ as well as the natural numbers~$\Nat$ along with their natural ordering~$\le$,
~~~~

**Correction or proposal**

~~~~text
Use distinct names (e.g., $\Struct{H}$ and $\Struct{H}^*$) for the combined structure and its non-standard model, and rename the vocabularies of $\Struct{M}^*$ and $\Struct{N}^*$ disjointly.
~~~~

**Evidence**

~~~~text
Spanish introduced fresh structure names $\Struct{H}$ and $\Struct{H}^*$ (and disjoint renamed vocabularies), because the English reuses $\Struct{M}$ for the combined structure and $\Struct{M}^*$ for the non-standard model of $!D$. (Both $\Struct{M}$ and $\Struct{M}^*$ were already defined in the preceding paragraph for the union of $\Struct{M}_n$'s and its sequence extension, so reusing them causes a symbol clash.)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L82)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 635 · ES-FORM-11-14, TR-CARRIED-ES-FORM-11-14 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/lindstrom/lindstrom-proof.tex#L81)

## OLP-f962cf197d0

**Reported** · mathematics

content/model-theory/lindstrom/lindstrom-proof.tex · line 96

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The !!{structure}~$\Struct{M}$ also has a ternary relation $J$ such that $J(n, \mathbf{a}, \mathbf{b})$ holds if and only if $I_n(\mathbf{a}, \mathbf{b})$. Now there is !!a{sentence}~$!D$ in the !!{language}~$\Lang{L}$ augmented by $R$, $S$, $J$, etc., saying that $\le$ is a discrete linear ordering with first but no last element and such that $\Struct{M}_n \models !E$, $\Struct{N}_n \not\models !E$, and for each $n$ in the ordering, $J(n, \mathbf{a}, \mathbf{b})$ holds if and only if $I_n(\mathbf{a}, \mathbf{b})$. Using the Compactness Property, we can find a model $\Struct{M}^*$ of $!D$ in which the ordering contains a non-standard element~$n^*$. In particular then $\Struct{M^*}$ will contain sub!!{structure}s $\Struct{M_{n^*}}$ and $\Struct{N_{n^*}}$ such that $\Struct{M_{n^*}} \models_L !E$ and $\Struct{N_{n^*}} \not\models_L !E$. But now we can define a set $\mathcal{I}$ of pairs of $k$-tuples from $\Domain{M_{n^*}}$ and $\Domain{N_{n^*}}$ by putting $\tuple{\mathbf{a}, \mathbf{b}} \in \mathcal{I}$ if and only if $J(n^*-k, \mathbf{a}, \mathbf{b})$, where $k$ is the length of $\mathbf{a}$ and $\mathbf{b}$.
~~~~

**Correction or proposal**

~~~~text
Use a 4-place relation $J(m, n, \mathbf{a}, \mathbf{b})$ stating that $\mathbf{a} \in \Domain{M_m}^{<\omega}, \mathbf{b} \in \Domain{N_m}^{<\omega}$ satisfy $I_n(\mathbf{a}, \mathbf{b})$ for $(\Struct{M}_m, \Struct{N}_m)$, and define $\tuple{\mathbf{a}, \mathbf{b}} \in \mathcal{I} \iff J(n^*, n^*-k, \mathbf{a}, \mathbf{b})$.
~~~~

**Evidence**

~~~~text
Uses a 3-place relation $J(n, \mathbf{a}, \mathbf{b})$ conflating the structure-pair index with the back-and-forth rank, so $J(n^*-k, \mathbf{a}, \mathbf{b})$ on L115 shifts to different structures $(\Struct{M}_{n^*-k}, \Struct{N}_{n^*-k})$ instead of keeping $(\Struct{M}_{n^*}, \Struct{N}_{n^*})$ fixed. (Since $I_n$ depends on which pair $(\Struct{M}_m, \Struct{N}_m)$ is compared, a single numeric slot $n$ cannot fix $m = n^*$ while decrementing the rank $n^* - k$ as tuple length $k$ grows.)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L96)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 636 · EFR-183, ES-FORM-11-15, TR-CARRIED-EFR-183 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/lindstrom/lindstrom-proof.tex#L96)

## OLP-05e17ad63aa

**Reported** · notation

content/model-theory/lindstrom/ls-property.tex · line 100

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The crucial observation is that in the !!{language} of the !!{structure}~$\Struct{M}$ there is a \emph{first-order} !!{sentence} $!D_1$ true in $\Struct{M}$ saying that $\Struct{M} \models_L !E$ and $\Struct{N} \not\models_L !E$ (this requires the Relativization Property), as well as a \emph{first-order} !!{sentence} $!D_2$ true in $\Struct{M}$ saying that $\Struct{M} \simeq_p \Struct{N}$ via the partial isomorphism~$I$. By the L\"owenheim--Skolem Property, $!D_1$ and $!D_2$ are jointly true in !!a{enumerable} model $\Struct{M}_0$ containing partially isomorphic substructures $\Struct{M}_0$ and $\Struct{N}_0$ such that $\Struct{M}_0 \models_L !E$ and $\Struct{N}_0 \not\models_L !E$.
~~~~

**Correction or proposal**

~~~~text
Use distinct symbols (e.g. $\Struct{A}$ and $\Struct{A}_0$) for the combined structure (L80, L96, L105, L110, L111, L114) and its countable model (L116).
~~~~

**Evidence**

~~~~text
Unmarked Bengali edit renamed the outer combined structure (L80, L96, L105, L110-114) to $\Struct{A}$ and the outer enumerable model (L116) to $\Struct{A}_0$, because upstream reuses $\Struct{M}$ and $\Struct{M}_0$ for both the outer structure and its inner substructure. (L96-97 labels both the outer box and inner circle $\Struct{M}$, L111 writes 'true in $\Struct{M}$ saying that $\Struct{M} \models_L !E$', and L116-117 writes 'model $\Struct{M}_0$ containing ... substructures $\Struct{M}_0$ and $\Struct{N}_0$' — direct name collisions.)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L105)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 643 · unmarked-ls-property-2 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/lindstrom/ls-property.tex#L100)

## OLP-ddc98c25d7e

**Reported** · mathematics

content/model-theory/lindstrom/ls-property.tex · line 109

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
there is a \emph{first-order} !!{sentence} $!D_1$ true in $\Struct{M}$ saying that $\Struct{M} \models_L !E$ and $\Struct{N} \not\models_L !E$ (this requires the Relativization Property),
~~~~

**Correction or proposal**

~~~~text
Replace '\emph{first-order} !!{sentence} $!D_1$' with '$L$-!!{sentence} $!D_1$' (a sentence of the normal logic $\tuple{L, \models_L}$) on L110.
~~~~

**Evidence**

~~~~text
Claims the relativized sentence $!D_1$ expressing $\Struct{M} \models_L !E$ and $\Struct{N} \not\models_L !E$ is a first-order sentence, whereas $!E$ is an arbitrary sentence of the abstract logic $L$. (By the Relativization Property of a normal logic, relativizing $!E \in L(\Lang{L})$ yields a sentence in $L$, not necessarily in first-order logic $F$ (indeed if $!D_1$ were first-order, $!E$ would already be first-order); being in $L$ suffices to apply the LS property of $L$ to $\{!D_1, !D_2\}$.)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L110)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 644 · BN-SRC-915, EFR-185, FR-B-107 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/lindstrom/ls-property.tex#L109)

## OLP-0f55efd425f

**Reported** · mathematics

content/model-theory/lindstrom/ls-property.tex · line 113

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
as well as a \emph{first-order} !!{sentence} $!D_2$ true in $\Struct{M}$ saying that $\Struct{M} \simeq_p \Struct{N}$ via the partial isomorphism~$I$.
~~~~

**Correction or proposal**

~~~~text
Refer to $I$ as coding a back-and-forth family of partial isomorphisms and include the element-pairing coding needed to express the partial-isomorphism conditions in first-order $!D_2$.
~~~~

**Evidence**

~~~~text
Spanish replaced this with an explicit coding predicate $G$ and back-and-forth family $\mathcal{I}$, because $I$ is a relation coding a family of partial isomorphisms rather than a single partial isomorphism, and the original signature lacks a predicate extracting paired elements from sequences. (In \olref[bas][pis]{defn:partialisom}, partial isomorphism $\simeq_p$ is witnessed by a family of partial isomorphisms, and first-order $!D_2$ cannot check atomic preservation on arbitrary finite tuples with only concatenation predicates $P, Q$.)
~~~~

**Scope**  
Review-time pull request reference other lines (#477)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 645 · ES-FORM-11-18 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/lindstrom/ls-property.tex#L113)

## OLP-13af2d9277e

**Reported** · mathematics

content/model-theory/lindstrom/ls-property.tex · line 24

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
$\tuple{L, \models_L}$ has the \emph{Downward L\"owenheim--Skolem property} if any satisfiable $\Gamma$ has !!a{enumerable} model.
~~~~

**Correction or proposal**

~~~~text
Restrict to any satisfiable set $\Gamma$ of sentences in an enumerable/countable language (or single/countable satisfiable sentence sets).
~~~~

**Evidence**

~~~~text
States the Downward LS property for any satisfiable $\Gamma$ without restricting to countable languages (or countable/finite $\Gamma$). (In an uncountable language with constants $\{c_\alpha : \alpha < \omega_1\}$, $\Gamma = \{c_\alpha \neq c_\beta : \alpha < \beta < \omega_1\}$ is satisfiable in first-order logic but has no countable model, so even first-order logic fails the unrestricted definition on L24-25.)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L25)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 639 · EFR-186, FR-B-108 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/lindstrom/ls-property.tex#L24)

## OLP-3cf5244f093

**Reported** · notation

content/model-theory/lindstrom/ls-property.tex · line 64

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
and let $T$ be the ternary relation such that $T(\mathbf{a}, b, \mathbf{c})$ holds for $b \in M$ and $\mathbf{a}, \mathbf{c} \in \Domain{M}^{<\omega}$
~~~~

**Correction or proposal**

~~~~text
Replace $b \in M$ with $b \in \Domain{M}$.
~~~~

**Evidence**

~~~~text
Spanish changed $b \in M$ to $b \in \Domain{M}$. (Throughout the section the domain of $\Struct{M}$ is written $\Domain{M}$, not bare $M$.)
~~~~

**Scope**  
Review-time pull request reference other lines (#477)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 640 · ES-FORM-11-16 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/lindstrom/ls-property.tex#L64)

## OLP-4af9a8e186f

**Reported** · mathematics

content/model-theory/lindstrom/ls-property.tex · line 77

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Now, let $\Struct{M}$ be the !!{structure} whose !!{domain} is the union of the !!{domain}s of $\Struct{M}^*$ and $\Struct{N}^*$, having $\Struct{M}^*$ and $\Struct{N}^*$ as sub!!{structure}s, in the !!{language} with one extra binary !!{predicate}~$R$ interpreted by the relation~$I$ and !!{predicate}s denoting the !!{domain}s $\Domain{M}^*$ and~$\Domain{N}*$.
~~~~

**Correction or proposal**

~~~~text
Use the Renaming Property to give $\Struct{M}^*$ and $\Struct{N}^*$ disjoint renamed copies of the vocabulary (at least for constants) so they appear as reducts/substructures in their respective languages.
~~~~

**Evidence**

~~~~text
Assumes $\Domain{M}$ and $\Domain{N}$ are disjoint while embedding both $\Struct{M}^*$ and $\Struct{N}^*$ as substructures of a single structure in the same language, which is impossible if $\Lang{L}$ contains constants. (By defn:substructure item 2, any substructure of a single $\Lang{L}$-structure must interpret each constant $c \in \Lang{L}$ by the same element, forcing $\Assign{c}{M} = \Assign{c}{N} \in \Domain{M} \cap \Domain{N}$, contradicting disjointness.)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L78)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 641 · BN-SRC-916, ES-FORM-11-17 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/lindstrom/ls-property.tex#L77)

## OLP-2fb94827429

**Reported** · notation

content/model-theory/lindstrom/ls-property.tex · line 84

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
and !!{predicate}s denoting the !!{domain}s $\Domain{M}^*$ and~$\Domain{N}*$.
~~~~

**Correction or proposal**

~~~~text
Change $\Domain{N}*$ to $\Domain{N}^*$ on L86.
~~~~

**Evidence**

~~~~text
Unmarked Bengali edit changed $\Domain{N}*$ to $\Domain{N}^*$, because L86 omits the superscript caret before '*'. (Compare $\Domain{M}^*$ immediately before it on L85; $\Domain{N}*$ renders as $|N|*$ instead of $|N|^*$.)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L83)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 642 · unmarked-ls-property-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/lindstrom/ls-property.tex#L84)

## OLP-cab1a761b12

**Reported** · mathematics

content/model-theory/models-of-arithmetic/computable-models.tex · line 119

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{thm}[Tennenbaum's Theorem] $\Struct{N}$ is the only computable model of~$\Th{PA}$. \end{thm}
~~~~

**Correction or proposal**

~~~~text
Add 'up to isomorphism' to the statement of Tennenbaum's Theorem.
~~~~

**Evidence**

~~~~text
Spanish inserted 'up to isomorphism', because Tennenbaum's Theorem states uniqueness of $\Struct{N}$ only up to isomorphism. (Transporting $\Struct{N}$ along any non-identity computable bijection $\Nat \to \Nat$ yields another computable model of $\Th{PA}$ distinct from $\Struct{N}$.)
~~~~

**Scope**  
Review-time pull request reference other lines (#477)

**Attribution**  
es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 649 · ES-FORM-11-19, F8-EN-MR-RECOVERY-0197-04, TR-CARRIED-ES-FORM-11-19 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/models-of-arithmetic/computable-models.tex#L119)

## OLP-a6ab8e4997d

**Reported** · mathematics

content/model-theory/models-of-arithmetic/computable-models.tex · line 27

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
However, any countable !!{structure} can be built on any !!{denumerable} set, including~$\Nat$.
~~~~

**Correction or proposal**

~~~~text
Change 'countable !!{structure}' to '!!{denumerable} !!{structure}' (or 'countably infinite !!{structure}') on L28.
~~~~

**Evidence**

~~~~text
Claims any 'countable' structure can be built on any denumerable set $\Nat$, whereas in OLP 'countable' includes finite structures which cannot be placed in bijection with $\Nat$. (A structure with a 2-element domain is countable in OLP terminology, yet has no bijection with the denumerable set $\Nat$.)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L28)

**Attribution**  
bn, es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 646 · EFR-188, FR-B-109, F8-EN-MR-RECOVERY-0197-01, TR-CARRIED-EFR-188 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/models-of-arithmetic/computable-models.tex#L27)

## OLP-c28c4635f60

**Reported** · notation

content/model-theory/models-of-arithmetic/computable-models.tex · line 64

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\Assign{<}{K} & = \Setabs{\tuple{x,y}}{x, y \in \Nat \text{ and } x<y} \cup \Setabs{\tuple{x,a}}{n \in \Domain{K}}
~~~~

**Correction or proposal**

~~~~text
Replace $n \in \Domain{K}$ with $x \in \Domain{K}$ on L66.
~~~~

**Evidence**

~~~~text
The second set-builder on L66 writes $\tuple{x,a}$ on the left but $n \in \Domain{K}$ on the right, leaving $x$ unbound and $n$ undefined. (Compare models-of-q.tex L50, which defines the same structure $\Struct{K}$ with $\Setabs{\tuple{x,a}}{x \in \Domain{K}}$; on L66 here, $n$ does not match the tuple variable $x$.)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L66)

**Attribution**  
bn, es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 647 · BN-SRC-132, FR-B-110, F8-EN-MR-RECOVERY-0197-02, TR-CARRIED-BN-SRC-132 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/models-of-arithmetic/computable-models.tex#L64)

## OLP-9376deca50f

**Reported** · mathematics

content/model-theory/models-of-arithmetic/computable-models.tex · line 69

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
For instance, $g\colon \Nat \to \Domain{K}$ with $g(0) = a$ and $g(n) = n+1$ for $n>0$ is !!a{bijection}.
~~~~

**Correction or proposal**

~~~~text
Change $g(n) = n+1$ to $g(n) = n-1$ on L70 (and $n \in \Domain{K}$ to $x \in \Domain{K}$ on L66).
~~~~

**Evidence**

~~~~text
Defines $g(n) = n+1$ for $n > 0$ (which misses $0, 1 \in \Domain{K}$ and is not surjective) instead of $g(n) = n-1$, alongside the $n \in \Domain{K}$ variable mismatch on L66. (With $g(0) = a$ and $g(n) = n+1$ ($n > 0$), $\operatorname{ran}(g) = \{a, 2, 3, \dots\} \neq \Nat \cup \{a\}$; moreover L78-79 sets $\Assign{\Obj{0}}{K'} = 1$, matching $g(1) = 0$, i.e., $g(n) = n - 1$.)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L70)

**Attribution**  
bn, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 648 · EFR-189, F8-EN-MR-RECOVERY-0197-03, TR-CARRIED-EFR-189 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/models-of-arithmetic/computable-models.tex#L69)

## OLP-a771d11fa00

**Reported** · mathematics

content/model-theory/models-of-arithmetic/introduction.tex · line 15

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Of course, there are structures for $\Lang{L_A}$ that have domains other than~$\Nat$. For instance, we can take $\Struct{M}$ with domain $\Domain{M} = \{a\}^*$ (the finite sequences of the single symbol~$a$, i.e., $\emptyset$, $a$, $aa$, $aaa$, \dots), and interpretations \begin{align*} \Assign{\Obj{0}}{M} & = \emptyset\\ \Assign{\prime}{M}(s) & = s \concat a\\ \Assign{+}{M}(n, m) & = a^{n + m}\\ \Assign{\times}{M}(n, m) & = a^{nm} \end{align*}
~~~~

**Correction or proposal**

~~~~text
Add $\Assign{<}{M} = \Setabs{\tuple{a^n, a^m}}{n < m}$ to the display on L29-34 (and similarly $\Assign{<}{N}$ to L18-23).
~~~~

**Evidence**

~~~~text
Omits the interpretation $\Assign{<}{M}$ of the relation symbol $<$ of $\Lang{L_A}$ when specifying $\Struct{M}$ (and claiming $\Struct{M} \iso \Struct{N}$). (L14 explicitly includes $<$ among the symbols of $\Lang{L_A}$, so an $\Lang{L_A}$-structure $\Struct{M}$ is incomplete without defining $\Assign{<}{M}$.)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L34)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 650 · BN-SRC-119, TR-CARRIED-BN-SRC-119 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/models-of-arithmetic/introduction.tex#L15)

## OLP-53810d720b9

**Reported** · notation

content/model-theory/models-of-arithmetic/introduction.tex · line 21

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\Assign{+}{N}(n, m) & = n + m\\ \Assign{\times}{N}(n, m) & = nm \end{align*}
~~~~

**Correction or proposal**

~~~~text
Add $\Assign{<}{N}$ and $\Assign{<}{M}$ to the two displayed lists of interpretations.
~~~~

**Evidence**

~~~~text
Spanish appended the interpretation of $<$ in both displayed interpretation lists for $\Struct{N}$ and $\Struct{M}$, because line 14 includes $<$ in $\Lang{L_A}$. (Line 14 introduces $<$ as one of the five non-logical symbols of $\Lang{L_A}$, but both align blocks omit it.)
~~~~

**Scope**  
Review-time pull request reference other lines (#477)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 651 · ES-FORM-11-20, TR-CARRIED-ES-FORM-11-20 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/models-of-arithmetic/introduction.tex#L21)

## OLP-c7bbe31d9fe

**Reported** · mathematics

content/model-theory/models-of-arithmetic/introduction.tex · line 25

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{align*}   \Assign{\Obj{0}}{M} & = \emptyset\\   \Assign{\prime}{M}(s) & = s \concat a\\   \Assign{+}{M}(n, m) & = a^{n + m}\\   \Assign{\times}{M}(n, m) & = a^{nm} \end{align*}
~~~~

**Correction or proposal**

~~~~text
Write the two input tuples as (a^n,a^m), retaining outputs a^{n+m} and a^{nm}; this is the explicit transport along the numeral-to-word bijection.
~~~~

**Evidence**

~~~~text
The domain is the word set {a}^*, but the addition and multiplication input slots use natural numbers n,m. The displayed output words identify the intended transport along n↦a^n.
~~~~

**Scope**  
Review-time pull request reference yes (#477 L32)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 652 · F8-EN-MR-RECOVERY-0192-01, TR-CARRIED-F8-EN-MR-RECOVERY-0192-01 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/models-of-arithmetic/introduction.tex#L25)

## OLP-2880da870a0

**Reported** · mathematics

content/model-theory/models-of-arithmetic/introduction.tex · line 32

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\Assign{+}{M}(n, m) & = a^{n + m}\\ \Assign{\times}{M}(n, m) & = a^{nm}
~~~~

**Correction or proposal**

~~~~text
Write $\Assign{+}{M}(a^n, a^m) = a^{n+m}$ and $\Assign{\times}{M}(a^n, a^m) = a^{nm}$ on L32-33.
~~~~

**Evidence**

~~~~text
Passes natural numbers $n, m$ as arguments to $\Assign{+}{M}$ and $\Assign{\times}{M}$ even though $\Domain{M} = \{a\}^*$ consists of finite strings $a^n, a^m$. (By L26, $\Domain{M} = \{a\}^*$, so $n, m \notin \Domain{M}$; compare L31 which correctly takes a string argument $s$ in $\Assign{\prime}{M}(s) = s \concat a$.)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L32)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 653 · BN-SRC-118, EFR-190, TR-CARRIED-BN-SRC-118 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/models-of-arithmetic/introduction.tex#L32)

## OLP-3ed18cc6374

**Reported** · mathematics

content/model-theory/models-of-arithmetic/introduction.tex · line 32

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\Assign{+}{M}(n, m) & = a^{n + m}\\ \Assign{\times}{M}(n, m) & = a^{nm}
~~~~

**Correction or proposal**

~~~~text
Replace $(n, m)$ with $(a^n, a^m)$ in both lines.
~~~~

**Evidence**

~~~~text
Passes natural numbers $(n, m)$ instead of domain elements $(a^n, a^m) \in \{a\}^*$ as arguments to $\Assign{+}{M}$ and $\Assign{\times}{M}$. (The domain of $\Struct{M}$ is $\{a\}^*$, whose elements are strings $a^n$, not natural numbers $n$.)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L32)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 654 · FR-B-111 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/models-of-arithmetic/introduction.tex#L32)

## OLP-7fcaa34a994

**Reported** · mathematics

content/model-theory/models-of-arithmetic/introduction.tex · line 51

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
that isn't the case in non-standard models: if $\Struct{M}$ is non-standard, then there is at least one $x \in \Domain{M}$ such that $x \neq \Value{\num{n}}{M}$ for all~$n$.
~~~~

**Correction or proposal**

~~~~text
Restrict to non-standard models of $\Th{Q}$ (or $\Th{PA}$ / $\Th{TA}$): 'if $\Struct{M}$ is a non-standard model of $\Th{Q}$'.
~~~~

**Evidence**

~~~~text
Claims every non-standard model (defined on L41-43 as any model of a theory true in $\Struct{N}$ not isomorphic to $\Struct{N}$) contains an element not equal to any $\Value{\num{n}}{M}$, which fails without assuming $\Struct{M}$ models $\Th{Q}$ (or similar). (The empty theory (or $\{\forall x\forall y(x+y=y+x)\}$) is true in $\Struct{N}$ and has the 1-element non-standard model $\Domain{M}=\{0\}$ with $0'=0, 0+0=0, 0\times 0=0, <=\emptyset$, in which every $x \in \Domain{M}$ equals $\Value{\num{0}}{M}$.)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L51)

**Attribution**  
bn, es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 655 · EFR-191, FR-B-112, F8-EN-MR-RECOVERY-0192-02, TR-CARRIED-EFR-191 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/models-of-arithmetic/introduction.tex#L51)

## OLP-d07dcb11365

**Reported** · notation

content/model-theory/models-of-arithmetic/introduction.tex · line 66

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
some !!{element} that serves as the witness that makes $\lexists[x][\OPrf[\Th{PA}](\gn{\lfalse})]$ true,
~~~~

**Correction or proposal**

~~~~text
Change $\lexists[x][\OPrf[\Th{PA}](\gn{\lfalse})]$ to $\lexists[x][\OPrf[\Th{PA}](x, \gn{\lfalse})]$ on L67.
~~~~

**Evidence**

~~~~text
Omits the bound variable argument $x$ inside $\OPrf[\Th{PA}](\gn{\lfalse})$ on L67. (\OPrf[\Th{PA}] is a 2-place predicate taking (proof code, formula code), as written just above on L59 ($\OPrf[\Th{PA}](x, \gn{\lfalse})$) and below on L70 ($\OPrf[\Th{PA}](\num{n}, \gn{\lfalse})$).)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L67)

**Attribution**  
bn, es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 656 · BN-SRC-120, EFR-193, FR-B-113, F8-EN-MR-RECOVERY-0192-03, TR-CARRIED-BN-SRC-120 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/models-of-arithmetic/introduction.tex#L66)

## OLP-23ead71439e

**Reported** · mathematics

content/model-theory/models-of-arithmetic/models-of-pa.tex · line 108

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Clearly, such a set~$[x]$ always exists since every !!{element}~$y$ of $\Domain{M}$ has a unique successor~$y^\nssucc$ and unique predecessor~$^\nssucc y$. For successive !!{element}s $y$, $y^\nssucc$ we have $y \nsless y^\nssucc$ and $y^\nssucc$ is the $\nsless$-least !!{element} of~$\Domain{M}$ such that $y$ is $\nsless$-less than it. Since always $^\nssucc y \nsless y$ and $y \nsless y^\nssucc$, $[x]$ has no least or greatest !!{element}. If $y \in [x]$ then $x \in [y]$,
~~~~

**Correction or proposal**

~~~~text
Use nonstandard y in the predecessor/successor claim and explain that these neighbors remain nonstandard; then the two-sided block construction has its required scope.
~~~~

**Evidence**

~~~~text
The block proof claims a predecessor for every element of the model, including zero. The proposition concerns the block of a nonstandard element.
~~~~

**Scope**  
Review-time pull request reference yes (#477 L111)

**Attribution**  
ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 659 · F8-EN-MR-RECOVERY-0196-02 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/models-of-arithmetic/models-of-pa.tex#L108)

## OLP-6030ae03900

**Reported** · mathematics

content/model-theory/models-of-arithmetic/models-of-pa.tex · line 111

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Clearly, such a set~$[x]$ always exists since every !!{element}~$y$ of $\Domain{M}$ has a unique successor~$y^\nssucc$ and unique predecessor~$^\nssucc y$.
~~~~

**Correction or proposal**

~~~~text
Change to 'every non-standard element $y$ of $\Domain{M}$ has a unique successor $y^\nssucc$ and unique predecessor $^\nssucc y$, both of which are also non-standard'.
~~~~

**Evidence**

~~~~text
Claims every element $y \in \Domain{M}$ has a unique predecessor (false for $y = \nszero$) and omits that the successor and predecessor of any non-standard element are again non-standard. ($\nszero \in \Domain{M}$ has no predecessor, and forming the doubly infinite chain $[x]$ without hitting $\nszero$ requires closure of the non-standard elements under both $^\nssucc(\cdot)$ and $(\cdot)^\nssucc$.)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L111)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 660 · EFR-194, FR-B-114 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/models-of-arithmetic/models-of-pa.tex#L111)

## OLP-8bc5f22b31c

**Reported** · mathematics

content/model-theory/models-of-arithmetic/models-of-pa.tex · line 161

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
This means that the blocks themselves can be ordered in a way that respects $\nsless$: $[x] \nsless [y]$ iff $x \nsless y$, or, equivalently, if $u \nsless v$ for any $u \in [x]$ and $v \in [y]$. Clearly, the standard block $[0]$ is the least block. It intersects with no non-standard block, and no two non-standard blocks intersect either. Specifically, you cannot ``reach'' a different block by taking repeated successors or predecessors.
~~~~

**Correction or proposal**

~~~~text
Add [x]≠[y] to the representative order clause; the preceding distinct-block proposition supplies independence of representatives.
~~~~

**Evidence**

~~~~text
The purported strict order on blocks uses only x<y. Taking y to be the successor of x gives the same block on both sides, so this rule asserts [x]<[x].
~~~~

**Scope**  
Review-time pull request reference yes (#477 L165)

**Attribution**  
ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 661 · F8-EN-MR-RECOVERY-0196-03 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/models-of-arithmetic/models-of-pa.tex#L161)

## OLP-d211a623767

**Reported** · mathematics

content/model-theory/models-of-arithmetic/models-of-pa.tex · line 165

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
$[x] \nsless [y]$ iff $x \nsless y$, or, equivalently, if $u \nsless v$ for any $u \in [x]$ and $v \in [y]$.
~~~~

**Correction or proposal**

~~~~text
Change to '$[x] \nsless [y]$ iff $[x] \neq [y]$ and $x \nsless y$' on L165.
~~~~

**Evidence**

~~~~text
Defines strict block order $[x] \nsless [y]$ iff $x \nsless y$ without requiring $[x] \neq [y]$. (For $y = x^\nssucc$, $x \nsless y$ holds while $[x] = [y]$, which would give $[x] \nsless [x]$ and contradict the 'equivalently' clause since $u = x^\nssucc \in [x], v = x \in [y]$ fail $u \nsless v$.)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L165)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 662 · EFR-195, FR-B-115 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/models-of-arithmetic/models-of-pa.tex#L165)

## OLP-e9b379d5864

**Reported** · mathematics

content/model-theory/models-of-arithmetic/models-of-pa.tex · line 199

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{prop} There is no largest block. \end{prop} \begin{proof} Exercise. \end{proof}
~~~~

**Correction or proposal**

~~~~text
Add that M is nonstandard to this proposition, consistently with the following exercise.
~~~~

**Evidence**

~~~~text
The standing model M is arbitrary among PA models. In the standard model all elements belong to its single standard block, which is a largest block. The following exercise supplies the missing nonstandard scope.
~~~~

**Scope**  
Review-time pull request reference yes (#477 L203)

**Attribution**  
ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 663 · F8-EN-MR-RECOVERY-0196-04 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/models-of-arithmetic/models-of-pa.tex#L199)

## OLP-71ea4a5839a

**Reported** · mathematics

content/model-theory/models-of-arithmetic/models-of-pa.tex · line 202

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{prop} There is no largest block. \end{prop}
~~~~

**Correction or proposal**

~~~~text
State 'If $\Struct{M}$ is non-standard, there is no largest block' on L203 (matching Problem L211).
~~~~

**Evidence**

~~~~text
States 'There is no largest block' without assuming $\Struct{M}$ is non-standard, whereas the standing assumption (L29) is only that $\Struct{M}$ is a model of $\Th{PA}$. (The standard model $\Struct{N}$ is a model of $\Th{PA}$ with only one block $[0]$, which is therefore the largest block; L211 itself explicitly restricts to 'a non-standard model of $\Th{PA}$'.)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L203)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 664 · EFR-196, FR-B-116 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/models-of-arithmetic/models-of-pa.tex#L202)

## OLP-080cb2249b4

**Reported** · mathematics

content/model-theory/models-of-arithmetic/models-of-pa.tex · line 222

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{proof} Suppose $x \nsless y$. As before, $x \nsplus y$ is divisible by two
~~~~

**Correction or proposal**

~~~~text
Write 'Suppose $x \nsless y$ and $[x] \neq [y]$.'
~~~~

**Evidence**

~~~~text
Spanish added 'and $[x] \neq [y]$' to the opening hypothesis of the proof of \olref{prop:blocks-dense}. (If $[x] = [y]$ with $y = x^\nssucc$, then $z = x$ and $x \nsless z$ fails; the proposition statement on line 218 already assumes $[x] \neq [y]$.)
~~~~

**Scope**  
Review-time pull request reference other lines (#477)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 666 · ES-FORM-11-21 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/models-of-arithmetic/models-of-pa.tex#L222)

## OLP-cfdd39d319b

**Reported** · notation

content/model-theory/models-of-arithmetic/models-of-pa.tex · line 222

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
As before, $x \nsplus y$ is divisible by two (possibly with remainder): there is a $z \in \Domain{M}$ such that either $x \oplus y = z \oplus z$ or $x \oplus y = (z \oplus z)^\nssucc$.
~~~~

**Correction or proposal**

~~~~text
Replace the four occurrences of $\oplus$ with $\nsplus$ on L225-226.
~~~~

**Evidence**

~~~~text
Uses hardcoded $\oplus$ four times on L225-226 instead of the section's configurable $\nsplus$ macro used just two lines earlier on L223. (L31 establishes $\nsplus$ for $\Assign{+}{M}$ and L223 writes $x \nsplus y$; hardcoding $\oplus$ breaks notation consistency whenever $\nsplus$ is customized.)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L225)

**Attribution**  
bn, es, ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 665 · BN-SRC-130, FR-B-117, F8-EN-MR-RECOVERY-0196-05 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/models-of-arithmetic/models-of-pa.tex#L222)

## OLP-b0ebc9f75f1

**Reported** · notation

content/model-theory/models-of-arithmetic/models-of-pa.tex · line 225

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
either $x \oplus y = z \oplus z$ or $x \oplus y = (z \oplus z)^\nssucc$.
~~~~

**Correction or proposal**

~~~~text
Replace all four $\oplus$ symbols with $\nsplus$ on L225-226.
~~~~

**Evidence**

~~~~text
Switches from the defined macro $\nsplus$ (L31, L223) to raw $\oplus$ in all four additions on L225-226. (Every other addition in $\Struct{M}$ throughout models-of-pa.tex uses $\nsplus$; L225-226 hardcodes $\oplus$, bypassing the OLP macro.)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L225)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 667 · EFR-197 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/models-of-arithmetic/models-of-pa.tex#L225)

## OLP-d9ab7f62239

**Reported** · mathematics

content/model-theory/models-of-arithmetic/models-of-pa.tex · line 239

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The non-standard blocks are therefore ordered like the rationals: they form !!a{denumerable} dense linear ordering without endpoints.
~~~~

**Correction or proposal**

~~~~text
Restrict L239-240 to countable (enumerable) non-standard models of $\Th{PA}$.
~~~~

**Evidence**

~~~~text
Asserts the non-standard blocks form a denumerable ordering (like $\Rat$) without assuming the non-standard model $\Struct{M}$ is countable/enumerable. (By Upward Löwenheim-Skolem, $\Th{PA}$ has uncountable models of size $\aleph_1$; since each block has countable size $|\mathbb{Z}| = \aleph_0$, an uncountable model has uncountably many blocks, not a denumerable set.)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L239)

**Attribution**  
bn, es, ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 668 · BN-SRC-131, EFR-198, FR-B-118, F8-EN-MR-RECOVERY-0196-06 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/models-of-arithmetic/models-of-pa.tex#L239)

## OLP-e5d2938eb51

**Reported** · mathematics

content/model-theory/models-of-arithmetic/models-of-pa.tex · line 57

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\ollabel{prop:M-discrete} $\nszero$ is the least !!{element} of~$\Domain{M}$ in the $\nsless$-ordering. For any $x$, $x \nsless x^\nssucc$, and $x^\nssucc$ is the $\nsless$-least !!{element} with that property.  For any $x$, there is a unique $y$ such that $y^\nssucc = x$. (We call $y$ the ``predecessor'' of~$x$ in~$\Struct{M}$, and denote it by~$^\nssucc x$.)
~~~~

**Correction or proposal**

~~~~text
Restrict the predecessor assertion to nonzero x; retain the successor and least-element assertions.
~~~~

**Evidence**

~~~~text
The predecessor claim includes zero, contradicting the arithmetic axiom that zero is not a successor. Zero is already named as the least element in this same statement.
~~~~

**Scope**  
Review-time pull request reference yes (#477 L64)

**Attribution**  
ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 657 · F8-EN-MR-RECOVERY-0196-01 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/models-of-arithmetic/models-of-pa.tex#L57)

## OLP-16f992ade27

**Reported** · mathematics

content/model-theory/models-of-arithmetic/models-of-pa.tex · line 64

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
For any $x$, there is a unique $y$ such that $y^\nssucc = x$.
~~~~

**Correction or proposal**

~~~~text
Restrict L64 to 'For any $x \neq \nszero$, there is a unique $y$ such that $y^\nssucc = x$'.
~~~~

**Evidence**

~~~~text
Claims every $x \in \Domain{M}$ has a predecessor $y$ with $y^\nssucc = x$, which is false for $x = \nszero$. (In $\Th{PA}$, axiom $Q_2$ ($\lforall[y][\eq/[\Obj{0}][y']]$) proves $\nszero$ has no predecessor (and L61 states $\nszero$ is $\nsless$-least while $y \nsless y^\nssucc$).)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L64)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 658 · BN-SRC-129, EFR-200, FR-B-120 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/models-of-arithmetic/models-of-pa.tex#L64)

## OLP-6ea1d0f6335

**Reported** · notation

content/model-theory/models-of-arithmetic/models-of-q.tex · line 104

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Here we also have to distinguish cases according to whether $y = n$ is standard or $y = b$:
~~~~

**Correction or proposal**

~~~~text
Change $y = b$ to $y = a$ on L105.
~~~~

**Evidence**

~~~~text
Writes $y = b$ for the non-standard case in $\Struct{K}$, even though $\Domain{K} = \Nat \cup \{a\}$ has no element $b$. (By L28-29, $\Domain{K} = \Nat \cup \{a\}$ ($b$ is not introduced until $\Struct{L}$ on L135), and L107 immediately verifies the case $(a \nsplus a^\nssucc)$ for $y = a$.)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L105)

**Attribution**  
bn, es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 670 · BN-SRC-125, EFR-201, FR-B-121, F8-EN-MR-RECOVERY-0195-01, TR-CARRIED-BN-SRC-125 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/models-of-arithmetic/models-of-q.tex#L104)

## OLP-a21b470eeae

**Reported** · notation

content/model-theory/models-of-arithmetic/models-of-q.tex · line 134

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Consider the !!{structure}~$\Struct{L}$ with domain $\Domain{L} = \Nat \cup \{a, b\}$ and interpretations $\Assign{\prime}{L} = \nssucc$, $\Assign{+}{L} = \nsplus$ given by
~~~~

**Correction or proposal**

~~~~text
Explicitly state $\Assign{\Obj{0}}{L} = 0$ alongside $\Assign{\prime}{L}$ and $\Assign{+}{L}$.
~~~~

**Evidence**

~~~~text
Spanish inserted $\Assign{\Obj{0}}{L} = 0$ into the definition of $\Struct{L}$. (The subsequent verification of $!Q_2$, $!Q_3$, and $!Q_4$ relies on $\Assign{\Obj{0}}{L} = 0$, which was not specified in the definition.)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L136)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 671 · ES-FORM-11-23, TR-CARRIED-ES-FORM-11-23 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/models-of-arithmetic/models-of-q.tex#L134)

## OLP-813920af814

**Reported** · notation

content/model-theory/models-of-arithmetic/models-of-q.tex · line 163

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
&  a \nsplus a^\nssucc  = b = b^\nssucc = (a \nsplus a)^\nssucc\\ &  b \nsplus b^\nssucc  = a = a^\nssucc = (b \nsplus b)^\nssucc\\ &  b \nsplus a^\nssucc  = b = b^\nssucc = (b \nsplus y)^\nssucc\\ &  a \nsplus b^\nssucc  = a = a^\nssucc = (a \nsplus b)^\nssucc\\
~~~~

**Correction or proposal**

~~~~text
Use (b \nsplus a)^\nssucc in the final expression of that case; leave the other three cases unchanged.
~~~~

**Evidence**

~~~~text
The third displayed case specializes the second argument to a but its final expression retains an unassigned y.
~~~~

**Scope**  
Review-time pull request reference yes (#477 L166)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 672 · F8-EN-MR-RECOVERY-0195-02, TR-CARRIED-F8-EN-MR-RECOVERY-0195-02 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/models-of-arithmetic/models-of-q.tex#L163)

## OLP-acc3129a7df

**Reported** · notation

content/model-theory/models-of-arithmetic/models-of-q.tex · line 166

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
& b \nsplus a^\nssucc = b = b^\nssucc = (b \nsplus y)^\nssucc\\
~~~~

**Correction or proposal**

~~~~text
Change $(b \nsplus y)^\nssucc$ to $(b \nsplus a)^\nssucc$ on L166.
~~~~

**Evidence**

~~~~text
Writes $(b \nsplus y)^\nssucc$ with unbound variable $y$ on the right-hand side of the $x = b, y = a$ verification row. (The left side of L166 evaluates $b \nsplus a^\nssucc$ (so $y = a$), and from the table on L151 $(b \nsplus a)^\nssucc = b^\nssucc = b$, whereas for $y = b$, $(b \nsplus b)^\nssucc = a \neq b$.)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L166)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 673 · BN-SRC-126, EFR-202, FR-B-122, TR-CARRIED-BN-SRC-126 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/models-of-arithmetic/models-of-q.tex#L166)

## OLP-4ab2abecc69

**Reported** · notation

content/model-theory/models-of-arithmetic/models-of-q.tex · line 193

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
A non-standard !!{element}~$x$ cannot be ${} \nsless 0$, since $\Th{Q} \Proves \lforall[x][\lnot x<0]$ (see \olref[inc][req][min]{lem:less-zero}). Also, for every $n$, $\Th{Q} \Proves \lforall[x][(x < \num{n}' \lif (\eq[x][\num{0}] \lor \eq[x][\num{1}] \lor \dots \lor \eq[x][\num{n}]))]$ (\olref[inc][req][min]{lem:less-nsucc}), so we can't have $a \nsless n$ for any~$n>0$.
~~~~

**Correction or proposal**

~~~~text
Change $a \nsless n$ to $x \nsless n$ on L202.
~~~~

**Evidence**

~~~~text
Starts the general argument with an arbitrary non-standard element $x$ (L197) but switches to example-specific $a \nsless n$ in the conclusion (L202). (The final explain paragraph applies to any model of $\Th{Q}$ and introduces an arbitrary non-standard element $x$ on L197; $a$ is not introduced in this paragraph.)
~~~~

**Scope**  
Review-time pull request reference other lines (#477)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 674 · BN-SRC-127, TR-CARRIED-BN-SRC-127 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/models-of-arithmetic/models-of-q.tex#L193)

## OLP-946dd473c0b

**Reported** · notation

content/model-theory/models-of-arithmetic/models-of-q.tex · line 78

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
x \nstimes y & 0 & m & a \\ \hline 0 & 0 & 0 & 0 \\ n & 0 & nm & a \\ a & 0 & a & a \\
~~~~

**Correction or proposal**

~~~~text
Note explicitly that $n, m$ denote nonzero (positive) natural numbers in the tables.
~~~~

**Evidence**

~~~~text
Spanish added a sentence clarifying that $n$ and $m$ denote positive natural numbers in the multiplication table. (Because $0$ has its own row and column, the entries $n \nstimes a = a$ and $a \nstimes m = a$ fail if $n = 0$ or $m = 0$.)
~~~~

**Scope**  
Review-time pull request reference other lines (#477)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 669 · ES-FORM-11-22, TR-CARRIED-ES-FORM-11-22 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/models-of-arithmetic/models-of-q.tex#L78)

## OLP-b1484c16e2e

**Reported** · mathematics

content/model-theory/models-of-arithmetic/non-standard-models.tex · line 103

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
$\Gamma_0$ includes some !!{sentence}s of~$\Th{TA}$ and some of the form~$\eq/[c][\num{n}]$, but only finitely many. Suppose $k$ is the largest number so that $\eq/[c][\num{k}] \in \Gamma_0$.
~~~~

**Correction or proposal**

~~~~text
Handle the empty case explicitly or add '(or $k = 0$ if $\Gamma_0$ contains no sentence of this form)'.
~~~~

**Evidence**

~~~~text
Assumes every finite subset $\Gamma_0 \subseteq \Gamma$ contains at least one sentence of the form $\eq/[c][\num{n}]$ and takes the largest such $k$, which does not exist when $\Gamma_0$ contains no such sentences (e.g. $\Gamma_0 = \emptyset$ or $\Gamma_0 \subseteq \Th{TA}$). (For $\Gamma_0 = \emptyset$ or $\Gamma_0 = \{\lforall[x][\eq[x][x]]\} \subseteq \Th{TA}$, the set $\{n \in \Nat : \eq/[c][\num{n}] \in \Gamma_0\}$ is empty and has no maximum; setting $k=0$ (or interpreting $c$ arbitrarily) fixes the missing edge case.)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L105)

**Attribution**  
bn, es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 678 · BN-SRC-122, ES-FORM-11-24, F8-EN-MR-RECOVERY-0194-03, TR-CARRIED-BN-SRC-122 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/models-of-arithmetic/non-standard-models.tex#L103)

## OLP-4bed4d884dd

**Reported** · mathematics

content/model-theory/models-of-arithmetic/non-standard-models.tex · line 109

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
And $\Sat{N_k}{\eq/[c][\num{n}]}$, since $n \le k$, and $\Value{c}{N_k} = k+1$. Thus, every finite subset of~$\Gamma$ is satisfiable. \end{proof}
~~~~

**Correction or proposal**

~~~~text
Invoke the downward Lowenheim-Skolem theorem (or note that the completeness proof yields an enumerable model in the countable language $\Lang{L_A} \cup \{c\}$) at the end of the proof.
~~~~

**Evidence**

~~~~text
The proposition asserts an enumerable non-standard model of $\Th{TA}$, but the proof stops after applying compactness to obtain a model without establishing enumerability (also logged in ERRATA_APPLIED as EFR-206, action 'already so'). (In OLP's `compactness.tex`, `thm:compactness` states only that $\Gamma$ is satisfiable iff finitely satisfiable, with no cardinality bound; proving enumerability therefore requires invoking downward Lowenheim-Skolem (or the countable-model completeness theorem).)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L98)

**Attribution**  
bn, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 679 · BN-SRC-123, F8-EN-MR-RECOVERY-0194-04, TR-CARRIED-BN-SRC-123 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/models-of-arithmetic/non-standard-models.tex#L109)

## OLP-7cc6bc9f853

**Reported** · mathematics

content/model-theory/models-of-arithmetic/non-standard-models.tex · line 26

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
By \olref[stm]{prop:standard-domain}, any standard !!{structure} for~$\Lang{L_A}$ contains only standard !!{element}s. Consequently, a non-standard !!{structure} must contain at least one non-standard element.
~~~~

**Correction or proposal**

~~~~text
Restrict the converse claim to non-standard models of $\Th{Q}$ (citing `prop:thq-standard`), rather than arbitrary non-standard $\Lang{L_A}$-structures.
~~~~

**Evidence**

~~~~text
Falsely infers the converse of `prop:standard-domain`: an arbitrary non-standard $\Lang{L_A}$-structure need not contain any non-standard element; that holds only for models of $\Th{Q}$ by `prop:thq-standard`. (Take $\Domain{M}=\{0\}$ with $\Assign{\Obj{0}}{M}=0$ and $\Assign{\prime}{M}(0)=0$; every element is $\Value{\num{0}}{M}=0$ (standard), yet $\Struct{M} \not\cong \Struct{N}$ (indeed Problem 1 of `standard-models.tex` asks to refute this exact converse).)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L28)

**Attribution**  
bn, es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 675 · EFR-205, FR-B-123, F8-EN-MR-RECOVERY-0194-01, TR-CARRIED-EFR-205 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/models-of-arithmetic/non-standard-models.tex#L26)

## OLP-b67cd9b3b75

**Reported** · notation

content/model-theory/models-of-arithmetic/non-standard-models.tex · line 90

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Any model~$\Struct{M^c}$ of~$\Gamma$ would contain !!a{element}~$x = \Assign{c}{M}$ which is non-standard, since $x \neq \Value{\num{n}}{M}$ for all $n \in \Nat$.
~~~~

**Correction or proposal**

~~~~text
Replace $x = \Assign{c}{M}$ and $x \neq \Value{\num{n}}{M}$ with $x = \Assign{c}{M^c}$ and $x \neq \Value{\num{n}}{M^c}$.
~~~~

**Evidence**

~~~~text
Writes $\Assign{c}{M}$ and $\Value{\num{n}}{M}$ before the reduct $\Struct{M}$ is introduced, and $\Struct{M}$ is an $\Lang{L_A}$-structure that does not interpret $c$; it should use $\Struct{M^c}$. ($\Struct{M}$ is only defined two sentences later by forgetting $c$, so $\Assign{c}{M}$ is undefined; in the expanded model $\Struct{M^c}$ of $\Gamma$, the element is $\Assign{c}{M^c} \neq \Value{\num{n}}{M^c}$.)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L91)

**Attribution**  
bn, es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 676 · EFR-207, FR-B-125, F8-EN-MR-RECOVERY-0194-02, TR-CARRIED-EFR-207 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/models-of-arithmetic/non-standard-models.tex#L90)

## OLP-6cfc4642eb2

**Reported** · mathematics

content/model-theory/models-of-arithmetic/non-standard-models.tex · line 97

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
So, it suffices to show that $\Gamma$ has a model.
~~~~

**Correction or proposal**

~~~~text
Note that since the expanded language is countable, by downward L\"owenheim--Skolem (or completeness), if $\Gamma$ has a model it also has a countable model.
~~~~

**Evidence**

~~~~text
Claims it suffices to show $\Gamma$ has a model without justifying why $\Gamma$ has a countable (!!{enumerable}) model as stated in the proposition. (Compactness alone yields a model of $\Gamma$, not necessarily a countable one, whereas line 80 claims $\Th{TA}$ has !!a{enumerable} non-standard model.)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L98)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 677 · FR-B-124, TR-CARRIED-FR-B-124 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/models-of-arithmetic/non-standard-models.tex#L97)

## OLP-17fa97ae96b

**Reported** · mathematics

content/model-theory/models-of-arithmetic/standard-models.tex · line 166

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
It has to be !!{surjective} because otherwise there would be some $x \in M \setminus \{z\}$ not in the domain of~$s$, i.e., the !!{sentence} $\lforall[x][(\eq[x][\Obj 0] \lor \lexists[y][\eq[y'][x]])]$ would be false in~$\Struct{M}$---but it is true in~$\Struct{N}$.
~~~~

**Correction or proposal**

~~~~text
Replace 'not in the domain of~$s$' with 'not in the range of~$s$'.
~~~~

**Evidence**

~~~~text
Says an element $x \in M \setminus \{z\}$ is not in the 'domain' of $s$ when $s$ fails to be surjective; it should say 'range' of $s$ (also logged in ERRATA_APPLIED as EFR-209, action 'already so'). (Since $s\colon M \to M \setminus \{z\}$ has domain $M$, every $x \in M \setminus \{z\}$ is automatically in the domain of $s$; non-surjectivity means $x$ is not in the range of $s$.)
~~~~

**Scope**  
Review-time pull request reference yes (#477 L167)

**Attribution**  
bn, es, ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 680 · BN-SRC-121, FR-B-126, F8-EN-MR-RECOVERY-0193-01 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/model-theory/models-of-arithmetic/standard-models.tex#L166)
