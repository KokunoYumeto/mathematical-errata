# Open Logic Project · Intuitionistic logic

Open Logic Project contributors

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

49 reported

## OLP-81fa745bb19

**Reported** · notation

content/intuitionistic-logic/introduction/bhk-interpretation.tex · line 101

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The output of $h_g(M)$ should be a function~$k_M$ from constructions~$N$ of~$!B$ to constructions of~$!C$. Let $k_{g,M}(N) = g(\tuple{M, N})$.
~~~~

**Correction or proposal**

~~~~text
Replace 'function~$k_M$' with 'function~$k_{g,M}$'.
~~~~

**Evidence**

~~~~text
Spanish changed $k_M$ to $k_{g,M}$ because the text introduces the output function as $k_M$ and then calls it $k_{g,M}$ in the next sentence and throughout the example. (Lines 103-107 define and reuse the name $k_{g,M}$, so $k_M$ on line 102 drops the subscript $g$.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L102)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 411 · ES-FORM-08-03 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/intuitionistic-logic/introduction/bhk-interpretation.tex#L101)

## OLP-baee9138b18

**Reported** · notation

content/intuitionistic-logic/introduction/natural-deduction.tex · line 179

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\UnaryInfC{$!A \lif (!A \lif \lfalse) \lif \lfalse$}
~~~~

**Correction or proposal**

~~~~text
Change \UnaryInfC{$!A \lif (!A \lif \lfalse) \lif \lfalse$} on L179 to \UnaryInfC{$!A \lif ((!A \lif \lfalse) \lif \lfalse)$}.
~~~~

**Evidence**

~~~~text
Omits parentheses around the consequent $(!A \lif \lfalse) \lif \lfalse$ in the conclusion of the first example proof tree, leaving an ambiguous unparenthesized ternary conditional that mismatches the stated target formula on L169-170. (L169-170 announce the target formula as $!A \lif ((!A \lif \lfalse) \lif \lfalse)$ and L177 has premise $(!A \lif \lfalse) \lif \lfalse$, so applying \Intro\lif with discharged $!A$ produces $!A \lif ((!A \lif \lfalse) \lif \lfalse)$, consistent with the explicit parenthesization in examples 2-4 (L196, 211, 232).)
~~~~

**Scope**  
Review-time pull request reference other lines (#481)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 413 · BN-SRC-396 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/intuitionistic-logic/introduction/natural-deduction.tex#L179)

## OLP-3ab274cf974

**Reported** · notation

content/intuitionistic-logic/introduction/natural-deduction.tex · line 58

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
A construction of $!A_1 \land !A_1$ on the BHK interpretation is a pair $\tuple{N_1, N_2}$. So assume we have such a pair. Then we also have a construction of each conjunct: $N_1$ is a construction of~$!A_1$ and $N_2$ is a construction of $!A_2$.
~~~~

**Correction or proposal**

~~~~text
Change $!A_1 \land !A_1$ on L59 to $!A_1 \land !A_2$.
~~~~

**Evidence**

~~~~text
Writes $!A_1 \land !A_1$ with a duplicated first conjunct instead of $!A_1 \land !A_2$, contradicting the next sentence which assigns $N_2$ to $!A_2$. (L59 writes $!A_1 \land !A_1$, whereas L61-62 immediately state that $N_1$ is a construction of $!A_1$ and $N_2$ is a construction of $!A_2$ (matching L56 $!A_1 \land !A_2$).)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L59)

**Attribution**  
bn, es, ta, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 412 · BN-SRC-395, EFR-141, FR-B-080, F9-EN-INT-CONJUNCTION-SECOND-OPERAND · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/intuitionistic-logic/introduction/natural-deduction.tex#L58)

## OLP-2bd0ff7028b

**Reported** · mathematics

content/intuitionistic-logic/semantics/introduction.tex · line 33

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If we define ``$!A$ is known'' as in epistemic logic as ``true in all epistemic alternatives,'' then $!A \land !B$ is known at~$w$ if in all epistemic alternatives, both $!A$ and~$!B$ are known. But since knowledge is monotonic and $R$ is reflexive, that means that $!A \land !B$ is known at $w$ iff $!A$ and $!B$ are known at~$w$. For the same reason, $!A \lor !B$ is known at $w$ iff at least one of them is known.
~~~~

**Correction or proposal**

~~~~text
State the intuitionistic clauses for $\land$ and $\lor$ directly at $w$ (noting that for $\land$ monotonicity and reflexivity make this equivalent to holding in all accessible worlds, whereas for $\lor$ the constructive clause does not follow from truth in all epistemic alternatives).
~~~~

**Evidence**

~~~~text
Spanish rewrote this paragraph because deriving the disjunction clause from epistemic-logic 'true in all epistemic alternatives' is invalid and the conjunction clause circularly uses 'known' on both sides. (In epistemic logic with reflexive transitive $R$, truth of $!A \lor !B$ in all worlds accessible from $w$ does not imply that $!A$ is true in all of them or $!B$ is true in all of them.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L36)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 414 · ES-FORM-08-04, TR-CARRIED-ES-FORM-08-04 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/intuitionistic-logic/semantics/introduction.tex#L33)

## OLP-69452fb2206

**Reported** · notation

content/intuitionistic-logic/semantics/propositions.tex · line 19

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
We extend the function $V$ to a function $\Prop{M}{!A} \colon \Frm \to \Pow{W}$ inductively as follows:
~~~~

**Correction or proposal**

~~~~text
Change $\Prop{M}{!A} \colon \Frm \to \Pow{W}$ on L19-20 to $\Prop{M}{\cdot} \colon \Frm \to \Pow{W}$ (or 'a function mapping each $!A \in \Frm$ to $\Prop{M}{!A} \in \Pow{W}$').
~~~~

**Evidence**

~~~~text
Writes the value $\Prop{M}{!A}$ (which is a subset of $W$ for an unbound formula $!A$) as the name of the function $\Frm \to \Pow{W}$ instead of using an argument placeholder $\Prop{M}{\cdot}$. (L15-16 define $\Prop{M}{!A}$ as the set of worlds where $!A$ is true (an element of $\Pow{W}$), so $\Prop{M}{!A} \colon \Frm \to \Pow{W}$ is a type mismatch with an unbound formula metavariable $!A$.)
~~~~

**Scope**  
No pull request matched in the review.

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 415 · BN-SRC-505, ES-FORM-08-05, TR-CARRIED-BN-SRC-505 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/intuitionistic-logic/semantics/propositions.tex#L19)

## OLP-eaed32d2d6a

**Reported** · mathematics

content/intuitionistic-logic/semantics/semantic-notions.tex · line 30

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{proof} \begin{enumerate} \item Suppose $\mSat{M}{\Gamma}$. Since $\Gamma \Entails !A$, we know that if $\mSat{M}{\Gamma}[w]$, then $\mSat{M}{!A}[w]$. Since $\mSat{M}{\Gamma}[u]$ for all every $u \in W$, $\mSat{M}{\Gamma}[w]$. Hence $\mSat{M}{!A}[w]$. \item Follows immediately from \olref{prop:sat-entails1}. \end{enumerate} \end{proof}
~~~~

**Correction or proposal**

~~~~text
Prove item 1 directly from the definition of $\Gamma \Entails !A$, and prove item 2 by applying \olref{prop:sat-entails1} to every $w \in W$ to conclude $\mSat{M}{!A}$.
~~~~

**Evidence**

~~~~text
Spanish replaced the proof of \olref{prop:sat-entails} because item 1 assumes global $\mSat{M}{\Gamma}$ (with typo 'for all every') instead of pointwise $\mSat{M}{\Gamma}[w]$, while item 2 omits quantifying over all $w \in W$ to conclude $\mSat{M}{!A}$. (Item 1 only assumes $\mSat{M}{\Gamma}[w]$ (not $\mSat{M}{\Gamma}$), whereas item 2 must generalize over all $w \in W$ to get $\mSat{M}{!A}$.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L32)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 416 · ES-FORM-08-06 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/intuitionistic-logic/semantics/semantic-notions.tex#L30)

## OLP-491f6b2901e

**Reported** · mathematics

content/intuitionistic-logic/semantics/semantic-notions.tex · line 33

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item Suppose $\mSat{M}{\Gamma}$. Since $\Gamma \Entails !A$, we know that if $\mSat{M}{\Gamma}[w]$, then $\mSat{M}{!A}[w]$. Since $\mSat{M}{\Gamma}[u]$ for all every $u \in W$, $\mSat{M}{\Gamma}[w]$. Hence $\mSat{M}{!A}[w]$. \item Follows immediately from \olref{prop:sat-entails1}.
~~~~

**Correction or proposal**

~~~~text
In (1), assume $\mSat{M}{\Gamma}[w]$ and deduce $\mSat{M}{!A}[w]$ directly from $\Gamma \Entails !A$; in (2), assume $\mSat{M}{\Gamma}$, note $\mSat{M}{\Gamma}[u]$ for every $u \in W$, apply (1) to get $\mSat{M}{!A}[u]$ for every $u \in W$, and conclude $\mSat{M}{!A}$.
~~~~

**Evidence**

~~~~text
The proof of item 1 assumes the stronger global premise $\mSat{M}{\Gamma}$ (from item 2) instead of the local premise $\mSat{M}{\Gamma}[w]$ stated in prop:sat-entails1 (and also contains the typo 'for all every $u \in W$'), leaving item 1 unproved for local satisfaction. (prop:sat-entails1 (L24-25) requires deriving $\mSat{M}{!A}[w]$ from $\mSat{M}{\Gamma}[w]$ alone; in a two-world model where $\Gamma$ holds at $w$ but fails at another world $u$, the assumption $\mSat{M}{\Gamma}$ on L33 fails, so L33-36 does not prove item 1.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L32)

**Attribution**  
bn, ta, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 417 · BN-SRC-397, F9-EN-INT-LOCAL-PREMISE · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/intuitionistic-logic/semantics/semantic-notions.tex#L33)

## OLP-5fe3cb564c4

**Reported** · mathematics

content/intuitionistic-logic/semantics/topological-semantics.tex · line 33

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
We may write $X$ for a topology if the collection of open sets can be inferred from the context; note that, still, only after $X$ is endowed with open sets can it be called a topology.
~~~~

**Correction or proposal**

~~~~text
Replace both occurrences of 'topology' in lines 33-35 with 'topological space'.
~~~~

**Evidence**

~~~~text
Calls the set $X$ (endowed with open sets) a 'topology' instead of a 'topological space', contradicting the preceding definition. (Lines 17-21 define $\Top{O} \subseteq \Pow{X}$ as a 'topology on $X$' and '$X$ together with $\Top{O}$' as a 'topological space'; writing $X$ for a 'topology' conflates the space with its family of open sets.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L33)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 418 · BN-SRC-398, TR-CARRIED-BN-SRC-398 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/intuitionistic-logic/semantics/topological-semantics.tex#L33)

## OLP-fa3191abf9b

**Reported** · notation

content/intuitionistic-logic/semantics/topological-semantics.tex · line 69

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
$!A \Entails !B$ iff $!B$ is true at every point at which~$!A$ is true, i.e., $\Prop{X}{!A} \subseteq \Prop{X}{!B}$, for all~$X$.
~~~~

**Correction or proposal**

~~~~text
Replace 'for all~$X$' with 'for all topological models~$\mModel{X}$'.
~~~~

**Evidence**

~~~~text
Spanish changed 'for all~$X$' to 'para todo modelo topológico~$\mModel{X}$' because $\Prop{X}{!A}$ depends on the topological model $\mModel{X}$ (including topology and valuation), not just the set $X$. ($\Prop{X}{!A}$ is defined for a topological model $\mModel{X} = \tuple{X, \Top{O}, V}$, whereas $X$ denotes only the underlying set or space.)
~~~~

**Scope**  
Review-time pull request reference other lines (#481)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 419 · ES-FORM-08-07, TR-CARRIED-ES-FORM-08-07 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/intuitionistic-logic/semantics/topological-semantics.tex#L69)

## OLP-5ddd2e3bfa0

**Reported** · mathematics

content/intuitionistic-logic/semantics/topological-semantics.tex · line 75

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
for the intuitionistically valid laws to hold, i.e., so that $!A \Proves !B$ iff $\Prop{X}{!A} \subset \Prop{X}{!B}$?
~~~~

**Correction or proposal**

~~~~text
Add 'for all topological models $\mModel{X}$' (and use $\subseteq$): '$!A \Proves !B$ iff $\Prop{X}{!A} \subseteq \Prop{X}{!B}$ for all topological models $\mModel{X}$'.
~~~~

**Evidence**

~~~~text
Omits universal quantification over all topological models $\mModel{X}$ (spaces and valuations) in the derivability-inclusion equivalence. (In a fixed one-point model $X = \{0\}$ with $V(p) = V(q) = X$, $\Prop{X}{p} \subseteq \Prop{X}{q}$ holds even though $p \Proves/ q$; quantifying over all topological models and valuations is required.)
~~~~

**Scope**  
Review-time pull request reference other lines (#481)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 420 · BN-SRC-756, ES-FORM-08-08, TR-CARRIED-BN-SRC-756 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/intuitionistic-logic/semantics/topological-semantics.tex#L75)

## OLP-31a18d74e61

**Reported** · mathematics

content/intuitionistic-logic/semantics/topological-semantics.tex · line 91

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
So $\Prop{X}{!A \lif !B}$ should be the greatest open set such that $\Prop{X}{!A \lif !B} \cap \Prop{X}{!A} \subset \Prop{X}{!B}$, leading to our definition.
~~~~

**Correction or proposal**

~~~~text
Replace $\subset$ with $\subseteq$ at lines 77 and 93 to match lines 71 and 79-86.
~~~~

**Evidence**

~~~~text
Uses strict subset $\subset$ instead of non-strict $\subseteq$ in the entailment condition (line 77) and the conditional characterization (line 93). (For $!A = !B$, $!A \Proves !A$ holds and $\Prop{X}{!A \lif !A} \cap \Prop{X}{!A} = X \cap \Prop{X}{!A} = \Prop{X}{!A}$, so equality must be allowed ($\subseteq$); every other inclusion in the file (lines 18, 53, 57, 71, 79-86) uses $\subseteq$.)
~~~~

**Scope**  
Review-time pull request reference other lines (#481)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 421 · BN-SRC-399, ES-FORM-08-09, TR-CARRIED-BN-SRC-399 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/intuitionistic-logic/semantics/topological-semantics.tex#L91)

## OLP-1b000fc9108

**Reported** · mathematics

content/intuitionistic-logic/soundness-completeness/canonical-model.tex · line 19

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Let $\tuple{!B_1, !C_1}$, $\tuple{!B_2, !C_2}$, \dots, be an enumeration of all pairs of !!{formula}s. Given a set of !!{formula}s~$\Delta$, define $\Delta(\sigma)$ by induction as follows: \begin{enumerate} \item $\Delta(\emptyseq) = \Delta$ \item $\Delta(\sigma.n) = {}$ \[ \begin{cases} (\Delta(\sigma) \cup \{!B_n\})^* & \text{if $\Delta(\sigma) \cup \{!B_n\} \Proves/ !C_n$} \\ \Delta(\sigma) & \text{otherwise} \end{cases} \] \end{enumerate}
~~~~

**Correction or proposal**

~~~~text
Start the enumeration at index 0: $\tuple{!B_0, !C_0}$, $\tuple{!B_1, !C_1}$, \dots (or restrict sequences to $(\PosInt)^*$).
~~~~

**Evidence**

~~~~text
Starts the enumeration of formula pairs at index 1 while $\sigma.n \in \Nat^*$ allows $n = 0 \in \Nat$, leaving $!B_0, !C_0$ and hence $\Delta(\sigma.0)$ undefined. (OpenLogic defines $\Nat = \{0, 1, 2, \dots\}$ (sets/important-sets.tex), so $\emptyseq.0 \in \Nat^*$, yet line 24 indexes pairs from 1, making $\Delta(\sigma.0)$ reference undefined $!B_0, !C_0$.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L24)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 422 · BN-SRC-759 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/intuitionistic-logic/soundness-completeness/canonical-model.tex#L19)

## OLP-1493eb4a8bb

**Reported** · mathematics

content/intuitionistic-logic/soundness-completeness/canonical-model.tex · line 24

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Let $\tuple{!B_1, !C_1}$, $\tuple{!B_2, !C_2}$, \dots, be an enumeration of all pairs of !!{formula}s.
~~~~

**Correction or proposal**

~~~~text
Start the enumeration at index $0$: '$\tuple{!B_0, !C_0}$, $\tuple{!B_1, !C_1}$, \dots' (or use $\PosInt$ for sequence entries).
~~~~

**Evidence**

~~~~text
Spanish re-indexed the enumeration from $\tuple{!B_0, !C_0}$, $\tuple{!B_1, !C_1}$ because $\Delta(\sigma.n)$ indexes pairs by all $n \in \Nat$ and $0 \in \Nat$ in OLP. ($\Delta(\sigma.n)$ is defined for every $n \in \Nat$ (which includes $0$), leaving $!B_0, !C_0$ undefined if the enumeration begins at $1$.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L24)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 423 · ES-FORM-08-10 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/intuitionistic-logic/soundness-completeness/canonical-model.tex#L24)

## OLP-6cfd4f21e41

**Reported** · mathematics

content/intuitionistic-logic/soundness-completeness/canonical-model.tex · line 59

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Since $\Delta(\sigma) \subseteq \Delta(\sigma.n)$ we get $\Delta(\sigma) \subseteq \Delta(\sigma')$ whenever $R\sigma\sigma'$ by induction on~$\sigma$.
~~~~

**Correction or proposal**

~~~~text
Replace 'by induction on~$\sigma$' with 'by induction on~$\sigma''$' (or 'by induction on the length of~$\sigma''$', where $\sigma' = \sigma \concat \sigma''$).
~~~~

**Evidence**

~~~~text
States monotonicity $\Delta(\sigma) \subseteq \Delta(\sigma')$ follows 'by induction on $\sigma$' instead of induction on the extending suffix $\sigma''$ (or its length), where $\sigma' = \sigma \concat \sigma''$. (In the base case of induction on $\sigma$ ($\sigma = \emptyseq$), proving $\Delta(\emptyseq) \subseteq \Delta(\sigma'')$ for arbitrary $\sigma'' \in \Nat^*$ still requires induction on $\sigma''$ using the one-step rule $\Delta(\tau) \subseteq \Delta(\tau.n)$.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L63)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 424 · BN-SRC-760, ES-FORM-08-11 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/intuitionistic-logic/soundness-completeness/canonical-model.tex#L59)

## OLP-95be3ab14f7

**Reported** · mathematics

content/intuitionistic-logic/soundness-completeness/decidability.tex · line 17

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Define $\mModel{M'}=\tuple{W', R', V'}$ by letting $W' = \Setabs{[w]}{w \in W}$ where $[w] = \Setabs{p \in P}{w \in V(p)}$, $R'$ be the subset relation, and $V'(p)=\Setabs{[w]}{p \in [w]}$. It should be clear that $W'$ is a finite set and that $\mModel{M'}$ is !!a{relational model}. It can be shown, by induction on~$!A$, that \[ \mSat{M}{!A}[w] \text{ iff } \mSat{M'}{!A}[{[w]}] \] for all !!{formula}s $!A$ with only !!{propositional variable}s from~$P$.
~~~~

**Correction or proposal**

~~~~text
Filtrate by the finite set $\Sigma$ of subformulas of $!A$: set $T(w) = \Setabs{!B \in \Sigma}{\mSat{M}{!B}[w]}$, $W' = \Setabs{T(w)}{w \in W}$, $R' = {\subseteq}$, and prove $\mSat{M}{!B}[w] \iff \mSat{M'}{!B}[T(w)]$ for all $!B \in \Sigma$.
~~~~

**Evidence**

~~~~text
Attempts to build a finite countermodel by quotienting worlds by atomic valuations on $P$ and claims truth preservation for all formulas over $P$, which fails even for $\lnot p$. (Take $P=\{p\}$, $W=\{w_0,w_1,w_2\}$ with $w_0 R w_1$, $w_0 R w_2$, $V(p)=\{w_1\}$; then $[w_0]=[w_2]=\emptyset$ yet $\mSat{M}{\lnot p}[w_2]$ and $\mSat/{M}{\lnot p}[w_0]$, refuting $\mSat{M}{!B}[w] \iff \mSat{M'}{!B}[[w]]$.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L24)

**Attribution**  
bn, es, ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 425 · BN-SRC-406, EFR-144, FR-B-082, F9-EN-INT-FILTRATION-ATOMIC-PROFILES, TR-CARRIED-BN-SRC-406 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/intuitionistic-logic/soundness-completeness/decidability.tex#L17)

## OLP-7028dde1a1a

**Reported** · mathematics

content/intuitionistic-logic/soundness-completeness/decidability.tex · line 40

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Finish the proof of \olref[int][sc][dec]{thm:decidability} by showing that $\mSat{M,w}{!A}$ iff $\mSat{M',[w]}{!A}$ for all !!{formula}s~$!A$ with only propositional variables from~$P$.
~~~~

**Correction or proposal**

~~~~text
Restrict the exercise to subformulas $!B \in \Sigma$ with $T(w)$ and fix the macro calls to $\mSat{M}{!B}[w]$ and $\mSat{M'}{!B}[T(w)]$.
~~~~

**Evidence**

~~~~text
Asks to prove the false claim for all formulas over $P$ using the broken atomic quotient, and misuses \mSat by putting the world inside the first mandatory model argument. (In open-logic-config.sty, \mSat{M}{!A}[w] wraps its first argument in \mModel{#1}, so \mSat{M,w}{!A} renders $\mathfrak{M,w} \Vdash !A$; mathematically, the equivalence fails for $!A = \lnot p$ on the 3-world counterexample.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L41)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 426 · BN-SRC-407, ES-FORM-08-13, TR-CARRIED-BN-SRC-407 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/intuitionistic-logic/soundness-completeness/decidability.tex#L40)

## OLP-c9f60ef80df

**Reported** · mathematics

content/intuitionistic-logic/soundness-completeness/lindenbaum.tex · line 109

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
!B \lor !C$, $\Gamma_n \Proves !B \lor !C$ for some~$n$. $!B \lor   !C$ appears on the enumeration of all disjunctions, say, as $!B_j   \lor !C_j$. $!B_j \lor !C_j$ satisfies the properties in the   definition of $i(n)$, namely we have $\Gamma_n \Proves !B_j   \lor !C_j$, while $!B_j \notin \Gamma_n$ and $!C_j \notin \Gamma_n$. At   each stage, at least one fewer disjunction $!B_i \lor !C_i$   satisfies the conditions (since at each stage we add either $!B_i$   or $!C_i$), so at some stage~$m$ we will have $j = i(m)$. But   then either $!B \in \Gamma_{m+1}$ or $!C \in \Gamma_{m+1}$, contrary   to the assumption that $!B \notin \Gamma^*$ and $!C \notin   \Gamma^*$.
~~~~

**Correction or proposal**

~~~~text
Keep \(j\) eligible until selected; each smaller selected index becomes permanently ineligible after a disjunct is added. The finite set of smaller indices is exhausted.
~~~~

**Evidence**

~~~~text
The proof counts all eligible disjunctions as decreasing, although extending the assumptions can make further disjunctions derivable. For a fixed index \(j\), the argument should count its finitely many possible earlier competitors.
~~~~

**Scope**  
Review-time pull request reference yes (#481 L123)

**Attribution**  
ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 431 · F8-EN-RP-030 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/intuitionistic-logic/soundness-completeness/lindenbaum.tex#L109)

## OLP-71f72c0e427

**Reported** · mathematics

content/intuitionistic-logic/soundness-completeness/lindenbaum.tex · line 121

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
At each stage, at least one fewer disjunction $!B_i \lor !C_i$ satisfies the conditions (since at each stage we add either $!B_i$ or $!C_i$), so at some stage~$m$ we will have $j = i(m)$.
~~~~

**Correction or proposal**

~~~~text
Argue on the finitely many indices $i < j$: each $i < j$ can be selected at most once (once $!B_i$ or $!C_i$ is added, condition 2 fails forever), while $j$ stays eligible at all stages $\ge n$, so $i(m) = j$ for some $m \le n + j - 1$.
~~~~

**Evidence**

~~~~text
Claims that 'at least one fewer disjunction satisfies the conditions' at each stage, which fails both because infinitely many disjunctions satisfy them and because adding formulas can make new disjunctions derivable. (If $\Gamma_n \Proves !B_j \lor !C_j$, then infinitely many disjunctions $(!B_j \lor !C_j) \lor !D$ satisfy (1)-(2) simultaneously, and enlarging $\Gamma_n$ can make new disjunctions derivable; only the finite set $\{i < j\}$ decreases.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L123)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 432 · BN-SRC-405, ES-FORM-08-17 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/intuitionistic-logic/soundness-completeness/lindenbaum.tex#L121)

## OLP-8b3836a730e

**Reported** · wording

content/intuitionistic-logic/soundness-completeness/lindenbaum.tex · line 49

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Let $!B_1 \lor !C_1$, $!B_2 \lor !C_2$, \dots, be an enumeration of   all !!{formula}s of the form~$!B \lor !C$.  We'll define an   increasing sequence of sets of !!{formula}s~$\Gamma_n$, where each   $\Gamma_{n+1}$ is defined as $\Gamma_n$ together with one new   !!{formula}. $\Gamma^*$ will be the union of all~$\Gamma_n$. The new   !!{formula}s are selected so as to ensure that $\Gamma^*$ is prime   and still $\Gamma^* \Proves/ !A$. This means that at each step we   should find the first disjunction~$!B_i \lor !C_i$ such that:
~~~~

**Correction or proposal**

~~~~text
Say at most one new formula.
~~~~

**Evidence**

~~~~text
The setup says every successor stage adds one new formula, while the later undefined-index clause explicitly leaves a stage unchanged.
~~~~

**Scope**  
Review-time pull request reference yes (#481 L54)

**Attribution**  
ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 427 · F8-EN-RP-028 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/intuitionistic-logic/soundness-completeness/lindenbaum.tex#L49)

## OLP-d6430d2bab5

**Reported** · mathematics

content/intuitionistic-logic/soundness-completeness/lindenbaum.tex · line 77

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
First we show that for all $n$, $\Gamma_n \Proves/ !A$. We proceed   by induction on~$n$. For $n = 0$ the claim holds by the hypothesis   of the theorem, i.e., $\Gamma \Proves/ !A$. If $n>0$, we have to   show that if $\Gamma_n \Proves/ !A$ then $\Gamma_{n+1} \Proves/ !A$. If   $i(n)$ is undefined, $\Gamma_{n+1} = \Gamma_n$ and there is nothing   to prove. So suppose $i(n)$ is defined. For simplicity, let $i =   i(n)$.
~~~~

**Correction or proposal**

~~~~text
Use \(n\ge0\) for the successor step.
~~~~

**Evidence**

~~~~text
The induction step is stated only for \(n>0\), leaving the step from \(\Gamma_0\) to \(\Gamma_1\) outside the written step range.
~~~~

**Scope**  
Review-time pull request reference yes (#481 L82)

**Attribution**  
ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 428 · F8-EN-RP-029 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/intuitionistic-logic/soundness-completeness/lindenbaum.tex#L77)

## OLP-a8bb170b6f6

**Reported** · mathematics

content/intuitionistic-logic/soundness-completeness/lindenbaum.tex · line 81

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
For $n = 0$ the claim holds by the hypothesis of the theorem, i.e., $\Gamma \Proves/ !A$. If $n>0$, we have to show that if $\Gamma_n \Proves/ !A$ then $\Gamma_{n+1} \Proves/ !A$.
~~~~

**Correction or proposal**

~~~~text
Change 'If $n>0$' to 'For $n \ge 0$' (or 'For the inductive step, we have to show that if $\Gamma_n \Proves/ !A$ then $\Gamma_{n+1} \Proves/ !A$').
~~~~

**Evidence**

~~~~text
Unmarked Bengali edit changed '$n>0$' to '$n \geq 0$' because restricting the step '$\Gamma_n \Proves/ !A \implies \Gamma_{n+1} \Proves/ !A$' to $n > 0$ skips the transition from $\Gamma_0$ to $\Gamma_1$. (With base case $n = 0$ and step restricted to $n > 0$, the proof covers $0$ and $1 \to 2 \to \dots$ but never proves $\Gamma_1 \Proves/ !A$ from $\Gamma_0 \Proves/ !A$.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L82)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 429 · unmarked-lindenbaum-1, ES-FORM-08-15 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/intuitionistic-logic/soundness-completeness/lindenbaum.tex#L81)

## OLP-0a3e2477def

**Reported** · mathematics

content/intuitionistic-logic/soundness-completeness/lindenbaum.tex · line 99

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Each $!D \in \Gamma'$ must be in $\Gamma_i$ for some~$i$. Let $n$ be the largest of these. Since $\Gamma_i \subseteq \Gamma_n$ if $i \le n$, $\Gamma' \subseteq \Gamma_n$.
~~~~

**Correction or proposal**

~~~~text
Write 'Let $n$ be the largest of these (or $n = 0$ if $\Gamma' = \emptyset$)'.
~~~~

**Evidence**

~~~~text
Takes the largest index $n$ over elements of the finite subset $\Gamma'$ without handling the case $\Gamma' = \emptyset$, where the set of indices is empty and has no maximum. (An empty premise set $\Gamma' = \emptyset$ is a finite subset of $\Gamma^*$, so $\{i_D : !D \in \Gamma'\} = \emptyset$ has no maximum; setting $n = 0$ handles $\Gamma' = \emptyset \subseteq \Gamma_0$ cleanly.)
~~~~

**Scope**  
Review-time pull request reference other lines (#481)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 430 · BN-SRC-758, ES-FORM-08-16 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/intuitionistic-logic/soundness-completeness/lindenbaum.tex#L99)

## OLP-2701cc1951c

**Reported** · mathematics

content/intuitionistic-logic/soundness-completeness/soundness-axd.tex · line 25

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Note that if $!A_1$, \dots, $!A_n$ is   !!a{derivation}, so is $!A_1$, \dots, $!A_k$ for any $k<n$.   There are no !!{derivation}s of length~$0$, so for $n=0$ the claim   holds vacuously. So the claim holds for all !!{derivation}s of   length~$<n$.
~~~~

**Correction or proposal**

~~~~text
Clarify $0<k<n$ (since derivations are non-empty) and state 'Suppose the claim holds for all derivations of length $<n$' as the induction hypothesis.
~~~~

**Evidence**

~~~~text
In the strong-induction proof, states $k<n$ without $k>0$ and writes 'So the claim holds for all derivations of length < n' instead of stating the inductive hypothesis for $n>0$.
~~~~

**Scope**  
Review-time pull request reference yes (#481 L30)

**Attribution**  
ta

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 433 · GEMINI-TA-EF-007 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/intuitionistic-logic/soundness-completeness/soundness-axd.tex#L25)

## OLP-c66a1083396

**Reported** · notation

content/intuitionistic-logic/soundness-completeness/soundness-nd.tex · line 25

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item The !!{derivation} ends in $\Intro{\land}$:     \iftag{probAnd}{Exercise.}{The !!{derivation}s of the premises       $!B$ from !!{undischarged} assumptions~$\Gamma$ and of~$!C$ from       !!{undischarged} assumptions~$\Delta$ show that $\Gamma \Proves       !B$ and $\Delta \Proves !C$. By induction hypothesis we have       that $\Gamma \Entails !B$ and $\Delta \Entails !C$. We have to       show that $\Gamma \cup \Delta \Entails !A \land !B$, since the       !!{undischarged} assumptions of the entire !!{derivation} are       $\Gamma$ together with $\Delta$.  So suppose $\mSat{M}{\Gamma         \cup \Delta}[w]$. Then also $\mSat{M}{\Gamma}[w]$. Since $\Gamma       \Entails !B$, $\mSat{M}{!B}[w]$. Similarly, $\mSat{M}{!C}[w]$. So       $\mSat{M}{!B \land !C}[w]$.}
~~~~

**Correction or proposal**

~~~~text
Write \(\Gamma\cup\Delta\Entails !B\land !C\) at the announced target.
~~~~

**Evidence**

~~~~text
The premises and final satisfaction assertion use \(!B,!C\), but the announced conjunction target names \(!A,!B\).
~~~~

**Scope**  
Review-time pull request reference yes (#481 L39)

**Attribution**  
ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 434 · F8-EN-RP-025 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/intuitionistic-logic/soundness-completeness/soundness-nd.tex#L25)

## OLP-13f64e80e16

**Reported** · notation

content/intuitionistic-logic/soundness-completeness/soundness-nd.tex · line 37

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
By induction hypothesis we have that $\Gamma \Entails !B$ and $\Delta \Entails !C$. We have to show that $\Gamma \cup \Delta \Entails !A \land !B$, since the !!{undischarged} assumptions of the entire !!{derivation} are $\Gamma$ together with $\Delta$.
~~~~

**Correction or proposal**

~~~~text
Replace $\Gamma \cup \Delta \Entails !A \land !B$ at line 39 with $\Gamma \cup \Delta \Entails !B \land !C$.
~~~~

**Evidence**

~~~~text
Writes the goal of the $\Intro{\land}$ case as $\Gamma \cup \Delta \Entails !A \land !B$ instead of $\Gamma \cup \Delta \Entails !B \land !C$. (The premises in item 2 are $!B$ and $!C$, and lines 43-44 prove $\mSat{M}{!B}[w]$, $\mSat{M}{!C}[w]$, and $\mSat{M}{!B \land !C}[w]$; $!A$ does not appear anywhere else in item 2.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L39)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 435 · BN-SRC-401, ES-FORM-08-18 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/intuitionistic-logic/soundness-completeness/soundness-nd.tex#L37)

## OLP-9981188d4e6

**Reported** · mathematics

content/intuitionistic-logic/soundness-completeness/soundness-nd.tex · line 55

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item The !!{derivation} ends in $\Intro{\lor}$:     \iftag{probOr}{Exercise.}{Suppose the premise is $!B$, and the       !!{undischarged} assumptions of the !!{derivation} ending       in~$!B$ are $\Gamma$. Then we have $\Gamma \Proves !B$ and by       inductive hypothesis, $\Gamma \Entails !B$. We have to show that       $\Gamma \Entails !B \lor !C$. Suppose $\mSat{M}{\Gamma}[w]$. Since       $\Gamma \Entails !B$, $\mSat{M}{!B}[w]$. But then also $\mSat{M}{!B         \lor !C}[w]$. Similarly, if the premise is~$!C$, we have that       $\Gamma \Entails !C$.}
~~~~

**Correction or proposal**

~~~~text
Conclude \(\Gamma\Entails !B\lor !C\) in the right branch.
~~~~

**Evidence**

~~~~text
The right disjunction-introduction branch restates its premise consequence \(\Gamma\Entails !C\), without stating the disjunctive conclusion established for the parallel branch.
~~~~

**Scope**  
Review-time pull request reference other lines (#481)

**Attribution**  
ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 436 · F8-EN-RP-026 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/intuitionistic-logic/soundness-completeness/soundness-nd.tex#L55)

## OLP-c5b1d036f6f

**Reported** · mathematics

content/intuitionistic-logic/soundness-completeness/soundness-nd.tex · line 63

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Similarly, if the premise is~$!C$, we have that $\Gamma \Entails !C$.
~~~~

**Correction or proposal**

~~~~text
Replace $\Gamma \Entails !C$ at line 64 with $\Gamma \Entails !B \lor !C$.
~~~~

**Evidence**

~~~~text
Unmarked Bengali addition supplemented line 64 because in item 4 ($\Intro{\lor}$), when the premise is $!C$, the conclusion to prove is $\Gamma \Entails !B \lor !C$, not $\Gamma \Entails !C$. (In item 4 ($\Intro{\lor}$), $\Gamma \Entails !C$ is only the induction hypothesis for the premise $!C$, whereas the derivation concludes $!B \lor !C$ (line 64 was evidently copy-pasted from item 3 $\Elim{\land}$).)
~~~~

**Scope**  
Review-time pull request reference other lines (#481)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 437 · unmarked-soundness-nd-1, ES-FORM-08-19 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/intuitionistic-logic/soundness-completeness/soundness-nd.tex#L63)

## OLP-ff855e5e9f2

**Reported** · notation

content/intuitionistic-logic/soundness-completeness/soundness-nd.tex · line 82

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
(a)~$\mSat{M}{!B}[w]$. Then $\mSat{M}{\Delta_1 \cup \{!B\}}[w]$.     Since $\Delta_1 \cup \{!B\} \Entails !D$, we have $\mSat{M}{!D}[w]$.     (b)~$\mSat{M}{!C}[w]$. Then $\mSat{M}{\Delta_2 \cup \{!C\}}[w]$.     Since $\Delta_2 \cup !C \Entails !D$, we have $\mSat{M}{!D}[w]$. So     in either case, $\mSat{M}{!D}[w]$, as we wanted to show.}
~~~~

**Correction or proposal**

~~~~text
Restore singleton braces only in \(\Delta_2\cup\{!C\}\Entails !D\).
~~~~

**Evidence**

~~~~text
The final second-case consequence unions an assumption set with bare formula \(!C\); the immediately preceding satisfaction assertion and all earlier premises use its singleton.
~~~~

**Scope**  
Review-time pull request reference yes (#481 L85)

**Attribution**  
ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 438 · F8-EN-RP-027 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/intuitionistic-logic/soundness-completeness/soundness-nd.tex#L82)

## OLP-c2f0aae25fc

**Reported** · notation

content/intuitionistic-logic/soundness-completeness/soundness-nd.tex · line 85

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Since $\Delta_2 \cup !C \Entails !D$, we have $\mSat{M}{!D}[w]$.
~~~~

**Correction or proposal**

~~~~text
Wrap $!C$ in braces: $\Delta_2 \cup \{!C\} \Entails !D$.
~~~~

**Evidence**

~~~~text
Omits singleton braces around $!C$ in the set union $\Delta_2 \cup !C \Entails !D$ at line 85. (Set union requires a set; line 84 writes $\Delta_2 \cup \{!C\}$ and commit 9e26a91 fixed line 83 to $\Delta_1 \cup \{!B\}$, but missed line 85 which still has $\Delta_2 \cup !C$ at a699128f.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L85)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 439 · BN-SRC-404, ES-FORM-08-20 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/intuitionistic-logic/soundness-completeness/soundness-nd.tex#L85)

## OLP-8465cbdbe25

**Reported** · notation

content/intuitionistic-logic/soundness-completeness/truth-lemma.tex · line 13

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The following lemma connects satisfaction in the canonical model with which !!{formula}s are !!{element}s of the prime set $\Delta$.
~~~~

**Correction or proposal**

~~~~text
Replace 'the prime set $\Delta$' with 'the prime sets $\Delta(\sigma)$'.
~~~~

**Evidence**

~~~~text
Spanish changed '$\Delta$' to '$\Delta(\sigma)$ asociado al mundo $\sigma$' because \olref{lem:truth} connects satisfaction at $\sigma$ with $\Delta(\sigma)$, not $\Delta$ alone. (\olref{lem:truth} states $\mSat{M(\Delta)}{!A}[\sigma]$ iff $\Delta(\sigma) \Proves !A$, indexing the prime set by world $\sigma$.)
~~~~

**Scope**  
No pull request matched in the review.

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 440 · ES-FORM-08-21 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/intuitionistic-logic/soundness-completeness/truth-lemma.tex#L13)

## OLP-8281dc2da4b

**Reported** · wording

content/intuitionistic-logic/tableaux/introduction.tex · line 39

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
In addition to a sign($\True$ or $\False$), !!{formula}s in modal !!{tableau}s also have \emph{prefixes}~$\sigma$.
~~~~

**Correction or proposal**

~~~~text
Replace 'modal !!{tableau}s' with 'intuitionistic !!{tableau}s' at lines 40-41.
~~~~

**Evidence**

~~~~text
Says 'in modal tableaux' instead of 'in intuitionistic tableaux' (leftover from copying the modal tableaux section). (This file is intuitionistic-logic/tableaux/introduction.tex and line 38 begins 'For intuitionistic logic'; 'modal' is a copy-paste slip.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L40)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 441 · BN-SRC-409 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/intuitionistic-logic/tableaux/introduction.tex#L39)

## OLP-9efd0dc8c20

**Reported** · notation

content/intuitionistic-logic/tableaux/proofs.tex · line 25

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
[\pFmla{\False}{\formula{A} \land \formula{B}}{1.1.1}, just = {\TRule{\True}{\lif}[1]} [\pFmla{\False}{\formula{A}}{1.1.1}, just= {\TRule{\False}{\land}[4]}, close] [\pFmla{\False}{\formula{B}}{1.1.1}, just= {\TRule{\False}{\land}[4]}, close]]
~~~~

**Correction or proposal**

~~~~text
Change \TRule{\False}{\land}[4] to \TRule{\False}{\land}[7] at lines 32 and 34.
~~~~

**Evidence**

~~~~text
Both branches of $\TRule{\False}{\land}$ cite line 4 instead of line 7. (Line 4 of the tableau is $\False(B \lif C), 1.1$, whereas the premise $\False(A \land B), 1.1.1$ is line 7.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L32)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 442 · BN-SRC-419, TR-CARRIED-BN-SRC-419 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/intuitionistic-logic/tableaux/proofs.tex#L25)

## OLP-64cb810ea65

**Reported** · notation

content/intuitionistic-logic/tableaux/rules.tex · line 100

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The $\TRule{\lif}{\False}$ rule extends a branch containing $\sFmla{\False}{!A \lif !B}[\sigma]$
~~~~

**Correction or proposal**

~~~~text
Replace \TRule{\lif}{\False} at line 100 with \TRule{\False}{\lif}.
~~~~

**Evidence**

~~~~text
Swaps the macro argument order in \TRule{\lif}{\False} instead of \TRule{\False}{\lif}. (open-logic-config.sty defines \TRule{Sign}{Op} outputting {#2}{#1}; Table tab:rules-lif-lnot (line 132), proofs.tex, and soundness.tex all write \TRule{\False}{\lif}.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L99)

**Attribution**  
bn, es, ta, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 446 · BN-SRC-412, ES-FORM-08-23, F9-EN-T004-IL-FALSE-RULE-ARGUMENTS · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/intuitionistic-logic/tableaux/rules.tex#L100)

## OLP-4631b6ad086

**Reported** · mathematics

content/intuitionistic-logic/tableaux/rules.tex · line 17

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
e.g., if $!A \land !B$ is true at (a world named by)~$\sigma$, then $!A$ and $!B$ are true at~$\sigma$ (and not at any other world).
~~~~

**Correction or proposal**

~~~~text
Replace '(and not at any other world)' with '(rather than at some other world)' or clarify that the rule stays at $\sigma$ without denying truth at accessible worlds.
~~~~

**Evidence**

~~~~text
Parenthetical '(and not at any other world)' falsely denies intuitionistic persistence (truth at accessible worlds $\sigma.*$). (Line 61 states that in intuitionistic models formulas, once true, remain true at all accessible worlds $\sigma.*$; claiming $!A, !B$ are true at $\sigma$ 'and not at any other world' contradicts persistence.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L19)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 443 · BN-SRC-410 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/intuitionistic-logic/tableaux/rules.tex#L17)

## OLP-59276727ab6

**Reported** · mathematics

content/intuitionistic-logic/tableaux/rules.tex · line 84

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
It can only be applied for a prefix~$\sigma.{*}$ which \emph{already} occurs on the branch in which it is applied. Let's call such a prefix ``used'' (on the branch). (Since $\sigma.{*}$ includes $\sigma$ itself, the rule can always be applied by adding the prefixed signed formulas $\sFmla{\True}{!A}[\sigma]$ and $\sFmla{\False}{!B}[\sigma]$ on separate branches.) The $\TRule{\lif}{\False}$ rule extends a branch containing $\sFmla{\False}{!A \lif !B}[\sigma]$ by both $\sFmla{\True}{!A}[\sigma.n]$ and $\sFmla{\False}{!B}[\sigma.n]$ on the same branch, with $\sigma.n$ a prefix new to the branch.
~~~~

**Correction or proposal**

~~~~text
Include all non-empty initial segments of occurring prefixes among 'used' prefixes (so 'new' $\sigma.n$ has no extension on the branch either), or restrict tableaux to prefix-closed assumption sets.
~~~~

**Evidence**

~~~~text
Defining 'used'/'new' purely by direct occurrence on the branch allows a 'new' prefix $\sigma.n$ to already have an occurring descendant $\sigma.n.m$ when tableaux begin from arbitrary prefixed sets $\Gamma$ (as in soundness.tex). (For satisfiable $\Gamma = \{\sFmla{\False}{p \lif q}[1], \sFmla{\False}{p}[1.1.1]\}$ (model $w_0 R w_1, w_0 R w_2, V(p)=\{w_1\}, f(1)=w_0, f(1.1.1)=w_2$), 1.1 does not occur in $\Gamma$, so applying \TRule{\False}{\lif} with 'new' 1.1 adds $\sFmla{\True}{p}[1.1]$, closing against $\sFmla{\False}{p}[1.1.1]$ and breaking soundness.)
~~~~

**Scope**  
Review-time pull request reference other lines (#481)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 444 · BN-SRC-763 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/intuitionistic-logic/tableaux/rules.tex#L84)

## OLP-12a2e4d308a

**Reported** · mathematics

content/intuitionistic-logic/tableaux/rules.tex · line 89

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The $\TRule{\lif}{\True}$ rule extends a branch containing $\sFmla{\True}{!A \lif !B}[\sigma]$ by $\sFmla{\True}{!A}[\sigma.{*}]$ and $\sFmla{\False}{!B}[\sigma.{*}]$ on two different branches. It can only be applied for a prefix~$\sigma.{*}$ which \emph{already} occurs on the branch in which it is applied. Let's call such a prefix ``used'' (on the branch). (Since $\sigma.{*}$ includes $\sigma$ itself, the rule can always be applied by adding the prefixed signed formulas $\sFmla{\True}{!A}[\sigma]$ and $\sFmla{\False}{!B}[\sigma]$ on separate branches.)
~~~~

**Correction or proposal**

~~~~text
Use \TRule{\True}{\lif}, $\sFmla{\False}{!A}[\sigma.{*}]$, $\sFmla{\True}{!B}[\sigma.{*}]$, and $\sFmla{\False}{!A}[\sigma]$, $\sFmla{\True}{!B}[\sigma]$.
~~~~

**Evidence**

~~~~text
Reverses the truth signs on both conclusions of the true-conditional rule ($\True !A, \False !B$ instead of $\False !A, \True !B$) and swaps the arguments of \TRule{\lif}{\True}. (Table tab:rules-lif-lnot (lines 125-128) correctly has \TRule{\True}{\lif} branching to $\sFmla{\False}{!A}[\sigma.{*}] \mid \sFmla{\True}{!B}[\sigma.{*}]$, matching semantics; open-logic-config.sty specifies \TRule{Sign}{Op}.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L90)

**Attribution**  
bn, es, ta, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 445 · BN-SRC-411, ES-FORM-08-22, F9-EN-INT-TRUE-IMPLICATION-BRANCH-SIGNS, F9-EN-T004-IL-TRUE-RULE-ARGUMENTS · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/intuitionistic-logic/tableaux/rules.tex#L89)

## OLP-7787fad63c0

**Reported** · notation

content/intuitionistic-logic/tableaux/soundness.tex · line 140

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item The branch is expanded by applying $\TRule{\False}{\lor}$ to $\sFmla{\False}{!B \lor !C} \in \Gamma$: Exercise.
~~~~

**Correction or proposal**

~~~~text
Write $\sFmla{\False}{!B \lor !C}[\sigma] \in \Gamma$.
~~~~

**Evidence**

~~~~text
Omits the world prefix $[\sigma]$ on $\sFmla{\False}{!B \lor !C} \in \Gamma$ at line 141. (All formulas in $\Gamma$ are prefixed signed formulas, and every other rule case in the proof (lines 122, 130, 132, 143, 169, 180, 182) includes $[\sigma]$.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L141)

**Attribution**  
bn, es, ta, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 454 · BN-SRC-417, ES-FORM-08-27, F9-EN-T004-IL-FALSE-DISJUNCTION-PREFIX · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/intuitionistic-logic/tableaux/soundness.tex#L140)

## OLP-8dcbd46f927

**Reported** · mathematics

content/intuitionistic-logic/tableaux/soundness.tex · line 145

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
We have to show that $\Gamma \cup \{\sFmla{\False}{!B \lif !C}[\sigma.n]\}$ is satisfiable. To do this, we define an interpretation of $P(\Gamma) \cup \{\sigma.n\}$ as follows: Since $\mSat/{M}{!B \lif !C}[f(\sigma)]$, there is a $w \in W$ such that $Rf(\sigma)w$ such that $\mSat{M}{!B}[w]$ and $\mSat/{M}{!C}[w]$. Let $f'$ be like $f$, except that $f'(\sigma.n) = w$. Since $f'(\sigma) = f(\sigma)$ and $Rf(\sigma)w$, we have $Rf'(\sigma)f'(\sigma.n)$, so $f'$ is an interpretation of $P(\Gamma) \cup \{\sigma.n\}$. Obviously $\mSat{M}{!B}[f'(\sigma.n)]$ and $\mSat/{M}{!C}[f'(\sigma.n)]$. Since $f(\sigma') = f'(\sigma')$ for all prefixes $\sigma' \in P(\Gamma)$, $\mSat{M}{\Gamma}[f']$. So, $\mModel{M}, f'$ satisfies $\Gamma \cup \{\sFmla{\False}{!B \lif !C}[\sigma.n]\}$
~~~~

**Correction or proposal**

~~~~text
Replace $\Gamma \cup \{\sFmla{\False}{!B \lif !C}[\sigma.n]\}$ with $\Gamma \cup \{\sFmla{\True}{!B}[\sigma.n], \sFmla{\False}{!C}[\sigma.n]\}$ at both lines 151 and 164.
~~~~

**Evidence**

~~~~text
Writes the premise formula $\sFmla{\False}{!B \lif !C}[\sigma.n]$ instead of the two actual conclusions $\sFmla{\True}{!B}[\sigma.n], \sFmla{\False}{!C}[\sigma.n]$ of $\TRule{\False}{\lif}$ at lines 151 and 164. (Lines 144-145 state the rule adds $\sFmla{\True}{!B}[\sigma.n]$ and $\sFmla{\False}{!C}[\sigma.n]$, and line 161 verifies those two formulas at $f'(\sigma.n)$, contradicting lines 151 and 164.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L151)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 455 · BN-SRC-416 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/intuitionistic-logic/tableaux/soundness.tex#L145)

## OLP-71d52aea0fe

**Reported** · mathematics

content/intuitionistic-logic/tableaux/soundness.tex · line 150

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
We have to show that $\Gamma \cup \{\sFmla{\False}{!B \lif !C}[\sigma.n]\}$ is satisfiable.
~~~~

**Correction or proposal**

~~~~text
Replace '$\Gamma \cup \{\sFmla{\False}{!B \lif !C}[\sigma.n]\}$' with '$\Gamma \cup \{\sFmla{\True}{!B}[\sigma.n], \sFmla{\False}{!C}[\sigma.n]\}$' on lines 151 and 164.
~~~~

**Evidence**

~~~~text
Spanish replaced $\Gamma \cup \{\sFmla{\False}{!B \lif !C}[\sigma.n]\}$ (here and again on line 164) with $\Gamma \cup \{\sFmla{\True}{!B}[\sigma.n], \sFmla{\False}{!C}[\sigma.n]\}$ because rule $\TRule{\False}{\lif}$ adds the antecedent and consequent, not the conditional itself. (Lines 144-145 and 161 explicitly show that the two new signed formulas added to the branch are $\sFmla{\True}{!B}[\sigma.n]$ and $\sFmla{\False}{!C}[\sigma.n]$.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L151)

**Attribution**  
es, ta, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 456 · ES-FORM-08-28, F9-EN-INT-FALSE-IMPLICATION-EXTENDED-BRANCH · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/intuitionistic-logic/tableaux/soundness.tex#L150)

## OLP-6e7f8e82b2b

**Reported** · wording

content/intuitionistic-logic/tableaux/soundness.tex · line 166

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Now let's consider the possible inferences with two premises.
~~~~

**Correction or proposal**

~~~~text
Replace 'inferences with two premises' at line 166 with 'branching rules' (or 'inferences that split a branch in two').
~~~~

**Evidence**

~~~~text
Unmarked Bengali edit replaced 'inferences with two premises' with 'branching rules' because the second list contains branching rules (1 premise, 2 branches), not two-premise inferences. (Items 1-3 in lines 168-182 ($\TRule{\False}{\land}$, $\TRule{\True}{\lor}$, $\TRule{\True}{\lif}$) each take a single premise and split the branch into two; none of the tableau rules has two premises.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L165)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 457 · unmarked-soundness-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/intuitionistic-logic/tableaux/soundness.tex#L166)

## OLP-814050188f3

**Reported** · notation

content/intuitionistic-logic/tableaux/soundness.tex · line 196

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
We want to show that $\Gamma \Entails !A$. Suppose not, so for some $\mModel{M}$ and $w$, $\mSat{M}{!B_i}[w]$ for $i=1$, \dots,~$n$, but $\mSat/{M}{!A}[w]$. Let $f(1) = w$; then $f$ is an interpretation of~$P(\Delta)$ into~$\mModel{M}$, and $\mModel{M}$ satisfies~$\Delta$ with respect to~$f$. But by \olref{thm:tableau-soundness}, $\Delta$ is unsatisfiable since it has a closed !!{tableau}, a contradiction. So we must have $\Gamma \Proves !A$ after all.
~~~~

**Correction or proposal**

~~~~text
Replace $\Gamma \Proves !A$ with $\Gamma \Entails !A$ at line 205.
~~~~

**Evidence**

~~~~text
Concludes $\Gamma \Proves !A$ (the hypothesis) instead of $\Gamma \Entails !A$ (the claim being proved) at line 205. (cor:entailment-soundness assumes $\Gamma \Proves !A$ and proves $\Gamma \Entails !A$ by contradiction from $\Gamma \Entails/ !A$; the closing sentence must conclude $\Gamma \Entails !A$.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L205)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 458 · BN-SRC-418 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/intuitionistic-logic/tableaux/soundness.tex#L196)

## OLP-5c45bf1ea8c

**Reported** · mathematics

content/intuitionistic-logic/tableaux/soundness.tex · line 205

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
So we must have $\Gamma \Proves !A$ after all.
~~~~

**Correction or proposal**

~~~~text
Replace '$\Gamma \Proves !A$' with '$\Gamma \Entails !A$'.
~~~~

**Evidence**

~~~~text
Spanish changed '$\Gamma \Proves !A$' to '$\Gamma \Entails !A$' because the proof of \olref{cor:entailment-soundness} assumes $\Gamma \Proves !A$ and proves $\Gamma \Entails !A$. (Line 199 states 'We want to show that $\Gamma \Entails !A$. Suppose not...', so the contradiction establishes $\Gamma \Entails !A$, not $\Gamma \Proves !A$.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L205)

**Attribution**  
es, ta, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 459 · ES-FORM-08-29, F9-EN-INT-SOUNDNESS-FINAL-RELATION · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/intuitionistic-logic/tableaux/soundness.tex#L205)

## OLP-a2a0e437fd6

**Reported** · wording

content/intuitionistic-logic/tableaux/soundness.tex · line 31

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
In order to apply this strategy in the modal case, we have to extend our definition of ``satisfiable'' to relational and prefixes.
~~~~

**Correction or proposal**

~~~~text
Replace 'in the modal case' with 'in the intuitionistic case' (and 'relational and prefixes' with 'relational models and prefixes').
~~~~

**Evidence**

~~~~text
Says 'in the modal case' instead of 'in the intuitionistic case' (copy-paste from modal tableaux soundness; also 'relational and prefixes' omits 'models'). (This section is 'Soundness for Intuitionistic Tableaux' (intuitionistic-logic/tableaux/soundness.tex); 'the modal case' is a leftover copy-paste error.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L31)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 447 · BN-SRC-414 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/intuitionistic-logic/tableaux/soundness.tex#L31)

## OLP-7ca8a6f41f3

**Reported** · mathematics

content/intuitionistic-logic/tableaux/soundness.tex · line 35

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{defn} Let $P$ be some set of prefixes, i.e., $P \subseteq (\PosInt)^* \setminus \{\emptyseq\}$ and let $\mModel{M}$ be a model. A function~$f\colon P \to W$ is an \emph{interpretation of}~$P$ in~$\mModel{M}$ if, whenever $\sigma$ and $\sigma.n$ are both in~$P$, then $Rf(\sigma)f(\sigma.n)$. Relative to an interpretation of prefixes~$P$ we can define: \begin{enumerate} \item $\mModel{M}$ satisfies $\sFmla{\True}{!A}[\sigma]$ iff $\mSat{M}{!A}[f(\sigma)]$. \item $\mModel{M}$ satisfies $\sFmla{\False}{!A}[\sigma]$ iff $\mSat/{M}{!A}[f(\sigma)]$. \end{enumerate} \end{defn} Note that since $R$ is reflexive and transitive and $\sigma.{*}$ denotes, $\sigma$, $\sigma.n_1$, $\sigma.n_1.n_2$, \dots, we also have that $Rf(\sigma)f(\sigma.{*})$.
~~~~

**Correction or proposal**

~~~~text
Require $P$ and $P(\Gamma)$ to be closed under non-empty initial segments (or define an interpretation via $Rf(\sigma)f(\sigma.{*})$ whenever $\sigma, \sigma.{*} \in P$).
~~~~

**Evidence**

~~~~text
The one-step condition on an arbitrary prefix set $P$ (or $P(\Gamma)$) fails to imply $Rf(\sigma)f(\sigma.{*})$ when intermediate prefixes are absent from $P$, refuting both the proposition on line 67 and thm:tableau-soundness. (Take $\Gamma = \{\sFmla{\True}{p}[1], \sFmla{\False}{p}[1.1.1]\}$, $P(\Gamma) = \{1, 1.1.1\}$, discrete 2-world model $w_1, w_2$ with $V(p)=\{w_1\}$, $f(1)=w_1, f(1.1.1)=w_2$: the one-step condition holds vacuously ($1.1 \notin P(\Gamma)$), yet $Rf(1)f(1.1.1)$ fails and closed $\Gamma$ is satisfiable.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L40)

**Attribution**  
bn, es, ta, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 448 · BN-SRC-762, ES-FORM-08-24, F9-EN-INT-PREFIX-INTERPRETATION-GAPS · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/intuitionistic-logic/tableaux/soundness.tex#L35)

## OLP-e866128e861

**Reported** · mathematics

content/intuitionistic-logic/tableaux/soundness.tex · line 64

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{proof} Since always $\mSat/{M}{\lfalse}[f(\sigma)]$, a $\Gamma$ that contains $\sFmla{\True}{\lfalse}$ is unsatisfiable. There also cannot be a model~$\mModel{M}$ and interpretation~$f$ of $P(\Gamma)$ such that both If $\mSat{M}{!A}[f(\sigma)]$, then by \olref[sem][rel]{prop:true-monotonic}, since $Rf(\sigma)(\sigma.{*})$, $\mSat{M}{!A}[f(\sigma)]$. So we cannot have both $\mSat{M}{!A}[f(\sigma)]$ and $\mSat/{M}{!A}[f(\sigma.{*})]$. \end{proof}
~~~~

**Correction or proposal**

~~~~text
Write $\sFmla{\True}{\lfalse}[\sigma]$, remove the truncated 'There also cannot ... such that both' fragment, change $Rf(\sigma)(\sigma.{*})$ to $Rf(\sigma)f(\sigma.{*})$, and change the second $\mSat{M}{!A}[f(\sigma)]$ to $\mSat{M}{!A}[f(\sigma.{*})]$.
~~~~

**Evidence**

~~~~text
Spanish repaired four slips in this proof: missing prefix $[\sigma]$ on $\sFmla{\True}{\lfalse}$, truncated text 'such that both If', missing $f$ in $Rf(\sigma)(\sigma.{*})$, and $\mSat{M}{!A}[f(\sigma)]$ instead of $\mSat{M}{!A}[f(\sigma.{*})]$. (Monotonicity from $\mSat{M}{!A}[f(\sigma)]$ and $Rf(\sigma)f(\sigma.{*})$ yields $\mSat{M}{!A}[f(\sigma.{*})]$, contradicting $\mSat/{M}{!A}[f(\sigma.{*})]$.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L75)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 449 · ES-FORM-08-26 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/intuitionistic-logic/tableaux/soundness.tex#L64)

## OLP-a2f4f2ca291

**Reported** · mathematics

content/intuitionistic-logic/tableaux/soundness.tex · line 71

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
a $\Gamma$ that contains $\sFmla{\True}{\lfalse}$ is unsatisfiable. There also cannot be a model~$\mModel{M}$ and interpretation~$f$ of $P(\Gamma)$ such that both If $\mSat{M}{!A}[f(\sigma)]$, then by \olref[sem][rel]{prop:true-monotonic}, since $Rf(\sigma)(\sigma.{*})$, $\mSat{M}{!A}[f(\sigma)]$.
~~~~

**Correction or proposal**

~~~~text
Write $\sFmla{\True}{\lfalse}[\sigma]$, repair 'such that both If', write $Rf(\sigma)f(\sigma.{*})$, and derive $\mSat{M}{!A}[f(\sigma.{*})]$ to contradict $\mSat/{M}{!A}[f(\sigma.{*})]$.
~~~~

**Evidence**

~~~~text
Contains four errors in the closure proof: missing prefix $[\sigma]$ on $\sFmla{\True}{\lfalse}$, broken sentence 'such that both If', missing $f$ in $Rf(\sigma)(\sigma.{*})$, and wrong world $f(\sigma)$ instead of $f(\sigma.{*})$ in $\mSat{M}{!A}[f(\sigma)]$. (Lines 75-80 at a699128f literally contain $\sFmla{\True}{\lfalse}$, 'such that both If', $Rf(\sigma)(\sigma.{*})$, and $\mSat{M}{!A}[f(\sigma)]$ (repeating the premise instead of propagating truth to $f(\sigma.{*})$).)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L75)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 450 · BN-SRC-415 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/intuitionistic-logic/tableaux/soundness.tex#L71)

## OLP-ebdafea7b73

**Reported** · notation

content/intuitionistic-logic/tableaux/soundness.tex · line 75

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
$\sFmla{\True}{\lfalse}$
~~~~

**Correction or proposal**

~~~~text
$\sFmla{\True}{\lfalse}[\sigma]$
~~~~

**Evidence**

~~~~text
The proof omits the prefix of the signed falsehood formula that is explicitly present in the proposition it proves.
~~~~

**Scope**  
Review-time pull request reference yes (#481 L75)

**Attribution**  
ta, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 451 · F9-EN-T004-IL-TRUE-FALSEHOOD-PREFIX · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/intuitionistic-logic/tableaux/soundness.tex#L75)

## OLP-a756849ee37

**Reported** · mathematics

content/intuitionistic-logic/tableaux/soundness.tex · line 80

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
$Rf(\sigma)(\sigma.{*})$, $\mSat{M}{!A}[f(\sigma)]$. So we cannot
~~~~

**Correction or proposal**

~~~~text
$Rf(\sigma)f(\sigma.{*})$, $\mSat{M}{!A}[f(\sigma.{*})]$. So we cannot
~~~~

**Evidence**

~~~~text
The relation term omits the interpretation function on the successor prefix, and the conclusion repeats the original world instead of the successor world needed for the contradiction.
~~~~

**Scope**  
Review-time pull request reference yes (#481 L79)

**Attribution**  
ta, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 452 · F9-EN-INT-MONOTONICITY-TARGET-WORLD · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/intuitionistic-logic/tableaux/soundness.tex#L80)

## OLP-24511659533

**Reported** · mathematics

content/intuitionistic-logic/tableaux/soundness.tex · line 84

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{thm}[Soundness] \ollabel{thm:tableau-soundness} If $\Gamma$ has a closed !!{tableau}, $\Gamma$ is unsatisfiable. \end{thm}
~~~~

**Correction or proposal**

~~~~text
Assume $P(\Gamma)$ is closed under non-empty initial segments (e.g., all assumptions in $\Gamma$ have prefix $1$), and verify that extending $f$ at a fresh $\sigma.n$ preserves the interpretation condition.
~~~~

**Evidence**

~~~~text
Spanish restricted \olref{thm:tableau-soundness} to assumptions prefixed by $1$ (and added prefix-closure remarks in the proof) because for arbitrary $\Gamma$, a new prefix $\sigma.n \notin P(\Gamma)$ in case 5 could already have an extension $\sigma.n.m \in P(\Gamma)$. (If $\Gamma$ contains prefixes $1$ and $1.1.1$ but not $1.1$, choosing $f'(1.1) = w$ in case 5 does not ensure $Rf'(1.1)f'(1.1.1)$.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L159)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 453 · ES-FORM-08-25 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/intuitionistic-logic/tableaux/soundness.tex#L84)
