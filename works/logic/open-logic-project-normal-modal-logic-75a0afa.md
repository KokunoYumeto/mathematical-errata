# Open Logic Project · Normal modal logic

Open Logic Project contributors

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

120 reported

## OLP-f37c362e303

**Reported** · mathematics

content/normal-modal-logic/axioms-systems/consistency.tex · line 15

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If a set is inconsistent, its !!{formula}s cannot all be true in a model at a world. For the completeness theorem we prove the converse: every consistent set is true at a world in a model, namely in the ``canonical model.''
~~~~

**Correction or proposal**

~~~~text
Qualify 'in a model' to 'in a model of $\Sigma$' (or specify that this holds for $\Log{K}$-inconsistency / models validating $\Sigma$).
~~~~

**Evidence**

~~~~text
States unconditionally that formulas of an inconsistent set cannot all be true at a world in a model, omitting that consistency is relative to a system $\Sigma$ and the impossibility only holds for models of $\Sigma$. (Line 30 of this very file notes that $\{\Diamond p, \Box\Diamond p \lif q, \lnot q\}$ is $\Log{K5}$-inconsistent, yet all three formulas are true at $w_0$ in the non-Euclidean model $W=\{w_0,w_1\}, R=\{(w_0,w_1)\}, V(p)=\{w_1\}, V(q)=\emptyset$.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L16)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 681 · BN-SRC-700, TR-CARRIED-BN-SRC-700 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/axioms-systems/consistency.tex#L15)

## OLP-20368cb9e17

**Reported** · notation

content/normal-modal-logic/axioms-systems/consistency.tex · line 51

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Proceed contrapositively and suppose neither $\Gamma \cup \{ !A \}$ nor $\Gamma \cup \{ \lnot!A \}$ is $\Sigma$-consistent. Then by \olref{prop:consistencyfacts-b}, both $\Gamma, !A \Proves[\Sigma] \lfalse$ and $\Gamma, \lnot !A \Proves[\Sigma] \lfalse$.
~~~~

**Correction or proposal**

~~~~text
Replace 'by \olref{prop:consistencyfacts-b}' with 'by definition of $\Sigma$-consistency'.
~~~~

**Evidence**

~~~~text
Cites `prop:consistencyfacts-b` (item 2) to deduce $\Gamma, !A \Proves[\Sigma] \lfalse$ and $\Gamma, \lnot !A \Proves[\Sigma] \lfalse$ from the $\Sigma$-inconsistency of those two sets, whereas this follows directly from the definition of $\Sigma$-consistency. (Item 2 (`prop:consistencyfacts-b`) states $\Gamma \Proves[\Sigma] !A \iff \Gamma \cup \{\lnot !A\}$ is $\Sigma$-inconsistent; it yields $\Gamma \Proves[\Sigma] !A$ from the second assumption, not $\Gamma, !A \Proves[\Sigma] \lfalse$ and $\Gamma, \lnot !A \Proves[\Sigma] \lfalse$ (which come directly from the definition $\Delta \Proves/[\Sigma] \lfalse$).)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L54)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 682 · BN-SRC-701, TR-CARRIED-BN-SRC-701 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/axioms-systems/consistency.tex#L51)

## OLP-a18c15ae19d

**Reported** · notation

content/normal-modal-logic/axioms-systems/derived-rules.tex · line 89

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
In what follows, we will mark applications of \olref{prop:rewriting} by ``$!A$ for $!B$'' whenever we re-write !!a{formula}~$!C(!B)$ for~$!C(!A)$. In other words, ``$!A$ for $!B$'' abbreviates:
~~~~

**Correction or proposal**

~~~~text
Replace both occurrences of '``$!A$ for $!B$''' with '``$!B$ for $!A$'''.
~~~~

**Evidence**

~~~~text
Spanish swapped '``$!A$ for $!B$''' to '«$!B$ en lugar de $!A$»' because the English reverses $!A$ and $!B$ relative to the immediately following derivation (from $!C(!A)$ to $!C(!B)$) and all later examples. (The displayed derivation below line 93 passes from $\Proves !C(!A)$ to $\Proves !C(!B)$, and lines 111, 124, 139 write 'new for old' ('$p$ for $\lnot\lnot p$', '$\Box\lnot$ for $\lnot\Diamond$').)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L91)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 683 · ES-FORM-11-25, TR-CARRIED-ES-FORM-11-25 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/axioms-systems/derived-rules.tex#L89)

## OLP-da3b74c1578

**Reported** · notation

content/normal-modal-logic/axioms-systems/derived-rules.tex · line 91

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
by ``$!A$ for $!B$'' whenever we re-write
~~~~

**Correction or proposal**

~~~~text
Use ``$!B$ for $!A$'' in both generic declarations of the displayed transformation from $!C(!A)$ to $!C(!B)$.
~~~~

**Evidence**

~~~~text
The generic replacement label orders its operands oppositely to the two subsequent worked labels for the displayed source-to-result transformation.
~~~~

**Scope**  
Review-time pull request reference yes (#480 L91)

**Attribution**  
ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 684 · F9-EN-T002-MOD-REPLACEMENT-LABEL, TR-CARRIED-F9-EN-T002-MOD-REPLACEMENT-LABEL · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/axioms-systems/derived-rules.tex#L91)

## OLP-6cd8d7d46c7

**Reported** · mathematics

content/normal-modal-logic/axioms-systems/introduction.tex · line 84

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
With this definition, it will turn out that the set of !!{derivable} formulas forms a normal modal logic, and that any !!{derivable} !!{formula} is true in every model in which every axiom is true.
~~~~

**Correction or proposal**

~~~~text
Require all substitution instances of every axiom to be true in the model, and require $\Ax{K}$ (and $\Ax{Dual}$ if primitive) to be included in $\Sigma$ (or in the definition of derivation) for normality.
~~~~

**Evidence**

~~~~text
Two errors: (1) requires only that every axiom (not every substitution instance of every axiom) be true in a model, even though clause 2 allows arbitrary substitution instances of axioms; (2) claims the derivable set forms a normal modal logic even though the definition of derivation from $\Sigma$ omits $\Ax{K}$ (and $\Ax{Dual}$ when primitive) unless they are in $\Sigma$. (Take $\Sigma=\{p\}$ and a 1-world model with $V(p)=W, V(q)=\emptyset$: every axiom in $\Sigma$ is true in the model, yet $\Sigma \Proves q$ by clause 2 (substitution instance) while $q$ is false. For $\Sigma=\emptyset$, tautologies + MP + Nec do not derive $\Ax{K}$ (falsified on a non-normal neighborhood model with $N(w_1)=\{W,\{w_1\},\{w_2\}\}, N(w_2)=\{W\}$).)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L84)

**Attribution**  
bn, es, ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 685 · BN-SRC-694, ES-FORM-11-26, F9-EN-M22-002, TR-CARRIED-BN-SRC-694 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/axioms-systems/introduction.tex#L84)

## OLP-be0fffc4016

**Reported** · notation

content/normal-modal-logic/axioms-systems/logics-proofs.tex · line 87

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item We have $\Log{K}!A_1\dots!A_n \Proves \Ax{K}$, so $K \in \Sigma$.
~~~~

**Correction or proposal**

~~~~text
Replace `$K \in \Sigma$` with `$\Ax{K} \in \Sigma$`.
~~~~

**Evidence**

~~~~text
Writes plain variable `$K \in \Sigma$` instead of the axiom macro `$\Ax{K} \in \Sigma$`. (The premise in the same sentence writes `\Proves \Ax{K}` (and the next item writes `\Dual \in \Sigma`); the required condition for normality is that the axiom formula $\Ax{K}$ belongs to $\Sigma$, not an italic letter $K$.)
~~~~

**Scope**  
No pull request matched in the review.

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 686 · BN-SRC-349, TR-CARRIED-BN-SRC-349 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/axioms-systems/logics-proofs.tex#L87)

## OLP-749c875c88d

**Reported** · mathematics

content/normal-modal-logic/axioms-systems/more-proofs-in-K.tex · line 85

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
7. & $\Log{K} \Proves \Diamond(!A\lor!B) \lif (\Diamond!B \lor \Diamond!A)$ & \PL, 6. \\
~~~~

**Correction or proposal**

~~~~text
Either derive $\Diamond(!A \lor !B) \lif (\Diamond!A \lor \Diamond!B)$ directly on line 7 by `\PL, 6` or add line 8 commuting the disjunction by `\PL, 7`.
~~~~

**Evidence**

~~~~text
The final line of the proof derives $\Diamond(!A \lor !B) \lif (\Diamond!B \lor \Diamond!A)$ with reversed disjuncts rather than the proposition's formula $\Diamond(!A \lor !B) \lif (\Diamond!A \lor \Diamond!B)$. (A derivation of $!C$ must conclude with the exact formula $!C$, not the distinct formula with swapped disjuncts; from line 6 ($\Diamond(!A\lor!B) \lif (\lnot\Diamond!B \lif \Diamond!A)$), `\PL` immediately yields $\Diamond(!A\lor!B) \lif (\Diamond!A \lor \Diamond!B)$.)
~~~~

**Scope**  
No pull request matched in the review.

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 687 · BN-SRC-696 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/axioms-systems/more-proofs-in-K.tex#L85)

## OLP-ccf99e9ba06

**Reported** · mathematics

content/normal-modal-logic/axioms-systems/normal-logics.tex · line 101

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{prop} Let $!A_1$, \dots, $!A_n$ be !!{formula}s. Then there is a smallest modal logic $\Sigma$ containing all instances of $!A_1$, \dots, $!A_n$. \end{prop} \begin{proof} Given $!A_1$, \dots, $!A_n$, define $\Sigma$ as the intersection of all normal modal logics containing all instances of $!A_1$, \dots, $!A_n$.
~~~~

**Correction or proposal**

~~~~text
Change 'smallest modal logic' to 'smallest normal modal logic' in the proposition (matching the proof and following definition), and note that the intersection is itself a normal modal logic.
~~~~

**Evidence**

~~~~text
Spanish added existence of a smallest normal modal logic to the proposition and verified closure under the defining rules, because the English states 'smallest modal logic' while proving the intersection of all 'normal modal logics'. (The proposition omits 'normal', whereas the proof intersects all *normal* modal logics and the next definition immediately defines the smallest normal modal logic.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L103)

**Attribution**  
es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 689 · ES-FORM-11-27, F8-EN-FIDELITY-CM2-010, TR-CARRIED-ES-FORM-11-27 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/axioms-systems/normal-logics.tex#L101)

## OLP-e4203029276

**Reported** · mathematics

content/normal-modal-logic/axioms-systems/normal-logics.tex · line 108

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Given $!A_1$, \dots, $!A_n$, define $\Sigma$ as the   intersection of all normal modal logics containing all instances of   $!A_1$, \dots, $!A_n$. The intersection is non-empty as   $\Frm[L]$, the set of all !!{formula}s, is such a modal   logic.
~~~~

**Correction or proposal**

~~~~text
Identify the nonempty family, then show its intersection contains the required formulas, preserves the closure conditions, and is contained in every member.
~~~~

**Evidence**

~~~~text
The proof infers that the intersection is nonempty from one member of the family and omits explicit preservation of the closure conditions and minimality.
~~~~

**Scope**  
Review-time pull request reference yes (#480 L110)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 690 · F8-EN-FIDELITY-CM2-011, TR-CARRIED-F8-EN-FIDELITY-CM2-011 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/axioms-systems/normal-logics.tex#L108)

## OLP-124b48a1506

**Reported** · mathematics

content/normal-modal-logic/axioms-systems/normal-logics.tex · line 94

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{prop} Let $!A_1$, \dots, $!A_n$ be !!{formula}s. Then there is a smallest modal logic $\Sigma$ containing all instances of $!A_1$, \dots, $!A_n$. \end{prop} \begin{proof} Given $!A_1$, \dots, $!A_n$, define $\Sigma$ as the intersection of all normal modal logics containing all instances of $!A_1$, \dots, $!A_n$. The intersection is non-empty as $\Frm[L]$, the set of all !!{formula}s, is such a modal logic. \end{proof}
~~~~

**Correction or proposal**

~~~~text
Insert 'normal' in the proposition ('smallest normal modal logic'), state that the *family* of such normal modal logics is non-empty since $\Frm[L]$ belongs to it (and note that the intersection is itself a normal modal logic containing the instances).
~~~~

**Evidence**

~~~~text
Two errors: (1) the proposition omits 'normal' ('smallest modal logic') while the proof intersects all normal modal logics; (2) the proof claims 'The intersection is non-empty' because $\Frm[L]$ is in the family, confusing non-emptiness of the family being intersected with non-emptiness of the intersection itself (and omits checking closure of the intersection). (For a family $\mathcal{F} = \{\emptyset, \{1,2\}\}$, $\{1,2\} \in \mathcal{F}$ ensures $\mathcal{F} \neq \emptyset$ (so $\bigcap \mathcal{F}$ is defined), NOT $\bigcap \mathcal{F} \neq \emptyset$; and the proposition omits 'normal' despite proving the claim for normal modal logics.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L103)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 688 · BN-SRC-693, TR-CARRIED-BN-SRC-693 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/axioms-systems/normal-logics.tex#L94)

## OLP-2650a15c4fb

**Reported** · mathematics

content/normal-modal-logic/axioms-systems/provability-from-set.tex · line 18

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
if and only if there are $!B_1$, \dots, $!B_n \in \Gamma$ such that $\Sigma \Proves !B_1 \lif (!B_2 \lif \cdots (!B_n \lif !A) \cdots)$.
~~~~

**Correction or proposal**

~~~~text
Specify that $n \ge 0$ (where $n = 0$ means $\Sigma \Proves !A$).
~~~~

**Evidence**

~~~~text
Spanish added that $n = 0$ is permitted (meaning $\Sigma \Proves !A$). (Without allowing $n = 0$, the definition does not cover $\emptyset \Proves[\Sigma] !A$ when $\Gamma$ is empty.)
~~~~

**Scope**  
No pull request matched in the review.

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 692 · ES-FORM-11-28 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/axioms-systems/provability-from-set.tex#L18)

## OLP-db2557322cf

**Reported** · mathematics

content/normal-modal-logic/axioms-systems/provability-from-set.tex · line 4

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
In \olref[prf][prf]{sec} we defined a notion of provability of !!a{formula} in a system~$\Sigma$. We now extend this notion to provability in $\Sigma$ from !!{formula}s in a set~$\Gamma$. \begin{defn}\ollabel{defn:Gammaproves} !!^a{formula}~$!A$ is !!{derivable} in a system~$\Sigma$ from a set of !!{formula}s $\Gamma$, written $\Gamma \Proves[\Sigma] !A$ if and only if there are $!B_1$, \dots, $!B_n \in \Gamma$ such that $\Sigma \Proves !B_1 \lif (!B_2 \lif \cdots (!B_n \lif !A) \cdots)$. \end{defn}
~~~~

**Correction or proposal**

~~~~text
Specify in `defn:Gammaproves` that $n \ge 0$ is allowed, with the $n = 0$ case meaning $\Sigma \Proves !A$.
~~~~

**Evidence**

~~~~text
Claims (a) `defn:Gammaproves` omits the $n=0$ empty-premise convention needed for $\emptyset \Proves[\Sigma] !A \iff \Sigma \Proves !A$, and (b) the intro cross-reference pointed to the wrong section. (At `a699128f`, `\olref[prf][prf]{sec}` already correctly points to `nml:prf:prf` (`logics-proofs.tex`), but `defn:Gammaproves` still leaves $n=0$ unstated so $\emptyset \Proves[\Sigma] !A$ (used in Deduction Theorem and `cor:provability-characterization`) is undefined unless $n=0$ is specified.)
~~~~

**Scope**  
No pull request matched in the review.

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 691 · BN-SRC-699 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/axioms-systems/provability-from-set.tex#L4)

## OLP-4dea27decef

**Reported** · mathematics

content/normal-modal-logic/axioms-systems/soundness.tex · line 16

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
we want every !!{derivable} formula to be true in any model in which $!A_1$, \dots, $!A_n$ are true.
~~~~

**Correction or proposal**

~~~~text
Replace 'in which $!A_1$, \dots, $!A_n$ are true' with 'in which all instances of $!A_1$, \dots, $!A_n$ are true'.
~~~~

**Evidence**

~~~~text
States soundness in terms of models where the representative axioms $!A_1, \dots, !A_n$ themselves are true, instead of models where all substitution instances of $!A_1, \dots, !A_n$ are true. (If $!A_1 = p$ and $\mModel{M}$ has $V(p)=W, V(q)=\emptyset$, then $!A_1$ is true in $\mModel{M}$, yet $\Log{K}p \Proves q$ (a substitution instance of $p$) while $q$ is false in $\mModel{M}$; `thm:soundness` right below correctly requires 'every instance of $!A_1, \dots, !A_n$'.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L17)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 693 · BN-SRC-697, TR-CARRIED-BN-SRC-697 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/axioms-systems/soundness.tex#L16)

## OLP-04ac4f945ac

**Reported** · mathematics

content/normal-modal-logic/axioms-systems/soundness.tex · line 44

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Inductive step: Suppose $!B$ has a proof of length $k>1$. If $!B$ is a tautological instance or an instance of one of $!A_1$, \dots, $!A_n$, we proceed as in the previous step.
~~~~

**Correction or proposal**

~~~~text
Include 'an instance of `\Ax{K}`,\iftag{prvDiamond}{ or of `\Dual`,}{}' in the inductive step just as in the induction basis.
~~~~

**Evidence**

~~~~text
In the inductive step ($k > 1$), omits the cases where the last line $!B$ is an instance of `\Ax{K}` (or `\Dual` when `prvDiamond` is active), which were included in the base case. (A valid proof of length $k=2$ can have line 1 be $p \lif p$ and line 2 be $\Ax{K}$; line 2 is neither a tautological instance, an instance of $!A_i$, nor obtained by MP or Nec, so the `\Ax{K}`/`\Dual` cases are genuinely missing from the inductive step.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L45)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 694 · BN-SRC-698, TR-CARRIED-BN-SRC-698 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/axioms-systems/soundness.tex#L44)

## OLP-7e74d5edccf

**Reported** · mathematics

content/normal-modal-logic/axioms-systems/soundness.tex · line 52

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
By inductive hypothesis, $!C$ is valid in $\mClass{C}$, and by \olref[syn][val]{prop:Nec-rule} so is~$!B$.
~~~~

**Correction or proposal**

~~~~text
Generalize `prop:Nec-rule` in `modal-validity.tex` to validity in an arbitrary class of models $\mClass{C}$, or write out the two-line argument for $\mClass{C}$ here.
~~~~

**Evidence**

~~~~text
Cites `prop:Nec-rule` to infer that $\Box !C$ is valid in an arbitrary class of models $\mClass{C}$ from $!C$ being valid in $\mClass{C}$, whereas `prop:Nec-rule` in `modal-validity.tex` is only stated for validity in the class of all models ($\Entails !A \Rightarrow \Entails \Box !A$). (In `modal-validity.tex` lines 49-51, `prop:Nec-rule` states only 'If $!A$ is valid, then so is $\Box !A$' (meaning $\Entails !A \Rightarrow \Entails \Box !A$ across all models); for $\mClass{C}$ = reflexive models, $\Box p \lif p$ is valid in $\mClass{C}$ but not valid in all models, so `prop:Nec-rule` as stated does not apply.)
~~~~

**Scope**  
Review-time pull request reference other lines (#480)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 695 · unmarked-soundness.tex-1, TR-CARRIED-unmarked-soundness.tex-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/axioms-systems/soundness.tex#L52)

## OLP-9b9773a6771

**Reported** · notation

content/normal-modal-logic/axioms-systems/systems-distinct.tex · line 26

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
which follows from $\Log{KT} \Proves \Log{D}$, as shown in \olref[prs]{prop:S5facts}\olref[prs]{prop:S5facts-KT-D}.
~~~~

**Correction or proposal**

~~~~text
Replace `$\Log{KT} \Proves \Log{D}$` with `$\Log{KT} \Proves \Ax{D}$`.
~~~~

**Evidence**

~~~~text
Uses the modal system macro `\Log{D}` instead of the axiom macro `\Ax{D}` on the right-hand side of `\Proves`. (In OLP macros, `\Log{...}` denotes a modal system and `\Ax{...}` denotes an axiom schema (cf. `\Ax{T}` on line 31 and `\Ax{D}` on line 111 of the same file); derivability in `\Log{KT}` applies to the axiom `\Ax{D}`.)
~~~~

**Scope**  
No pull request matched in the review.

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 696 · BN-SRC-352, ES-FORM-11-29, TR-CARRIED-BN-SRC-352 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/axioms-systems/systems-distinct.tex#L26)

## OLP-90650eafc0c

**Reported** · notation

content/normal-modal-logic/axioms-systems/systems-distinct.tex · line 66

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
$\Log{KTB} \Proves/ \Log{4}$ and $\Log{KTB} \Proves/ \Log{5}$.
~~~~

**Correction or proposal**

~~~~text
Replace `$\Log{KTB} \Proves/ \Log{4}$ and $\Log{KTB} \Proves/ \Log{5}$` with `$\Log{KTB} \Proves/ \Ax{4}$ and $\Log{KTB} \Proves/ \Ax{5}$`.
~~~~

**Evidence**

~~~~text
Uses modal system macros `\Log{4}` and `\Log{5}` instead of axiom macros `\Ax{4}` and `\Ax{5}` in the non-derivability claims. (Compare line 150 of the same file (`$\Log{KT4} \Proves/ \Ax{B}$ and $\Log{KT4} \Proves/ \Ax{5}$`) and lines 73-79 of the proof, which explicitly refute instances of `\Ax{4}` and `\Ax{5}`.)
~~~~

**Scope**  
No pull request matched in the review.

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 697 · BN-SRC-353, ES-FORM-11-30, TR-CARRIED-BN-SRC-353 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/axioms-systems/systems-distinct.tex#L66)

## OLP-a929da4c3f4

**Reported** · mathematics

content/normal-modal-logic/completeness/canonical-models.tex · line 17

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{defn} Let $\Sigma$ be a normal modal logic. The \emph{canonical model} for $\Sigma$ is $\mModel{M}^\Sigma = \tuple{W^\Sigma, R^\Sigma, V^\Sigma}$, where: \begin{enumerate} \item $W^\Sigma = \Setabs{ \Delta }{\Delta \text{ is complete $\Sigma$-consistent} }$.
~~~~

**Correction or proposal**

~~~~text
Change 'Let $\Sigma$ be a normal modal logic' to 'Let $\Sigma$ be a consistent normal modal logic' (noting $W^\Sigma \neq \emptyset$ by Lindenbaum's Lemma).
~~~~

**Evidence**

~~~~text
Defines the canonical model for any normal modal logic $\Sigma$ without requiring $\Sigma$ to be consistent; if $\Sigma$ is inconsistent, $W^\Sigma = \emptyset$, which violates OLP's definition of a modal model. (In `normal-logics.tex` line 111, $\Frm[L]$ is explicitly cited as a normal modal logic, yet it is inconsistent so $W^{\Frm[L]} = \emptyset$, violating `relational-models.tex` line 23 ('$W$ is a nonempty set of worlds').)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L21)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 698 · BN-SRC-708, TR-CARRIED-BN-SRC-708 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/completeness/canonical-models.tex#L17)

## OLP-9e55cb24a22

**Reported** · mathematics

content/normal-modal-logic/completeness/canonical-models.tex · line 21

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Let $\Sigma$ be a normal modal logic. The \emph{canonical model} for $\Sigma$ is $\mModel{M}^\Sigma = \tuple{W^\Sigma, R^\Sigma, V^\Sigma}$, where:
~~~~

**Correction or proposal**

~~~~text
Assume $\Sigma$ is a consistent normal modal logic so that $W^\Sigma$ is non-empty.
~~~~

**Evidence**

~~~~text
Spanish added the hypothesis that $\Sigma$ is consistent (and a note invoking Lindenbaum's Lemma that $W^\Sigma$ is non-empty). (If $\Sigma$ is inconsistent, $W^\Sigma = \emptyset$, violating the non-emptiness requirement for the set of worlds of a modal model.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L21)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 699 · ES-FORM-11-31, TR-CARRIED-ES-FORM-11-31 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/completeness/canonical-models.tex#L21)

## OLP-fc21c1f8c05

**Reported** · notation

content/normal-modal-logic/completeness/canonical-models.tex · line 30

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item $V^\Sigma(p) = \Setabs{\Delta}{p \in \Delta}$.
~~~~

**Correction or proposal**

~~~~text
Write $V^\Sigma(p) = \Setabs{\Delta \in W^\Sigma}{p \in \Delta}$.
~~~~

**Evidence**

~~~~text
Spanish changed $\Setabs{\Delta}{p \in \Delta}$ to $\Setabs{\Delta \in W^\Sigma}{p \in \Delta}$. (Without restricting $\Delta \in W^\Sigma$, the comprehension ranges over arbitrary sets containing $p$ rather than worlds of the canonical model.)
~~~~

**Scope**  
Review-time pull request reference other lines (#480)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 700 · ES-FORM-11-32, TR-CARRIED-ES-FORM-11-32 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/completeness/canonical-models.tex#L30)

## OLP-5789d984135

**Reported** · notation

content/normal-modal-logic/completeness/complete-consistent-sets.tex · line 122

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Conversely, suppose $!A \lif !B \notin \Gamma$. Since $\Gamma$ is complete $\Sigma$-consistent, $\lnot (!A \liff !B) \in \Gamma$.
~~~~

**Correction or proposal**

~~~~text
Replace `$!A \lif !B \notin \Gamma$` with `$!A \liff !B \notin \Gamma$`.
~~~~

**Evidence**

~~~~text
Writes conditional `\lif` (`$!A \lif !B \notin \Gamma$`) instead of biconditional `\liff` (`$!A \liff !B \notin \Gamma$`) in the converse proof of the biconditional property. (This item proves `prop:ccs-liff` (`$!A \liff !B \in \Gamma$ iff ...`) and the very next sentence immediately deduces `$\lnot (!A \liff !B) \in \Gamma$`, confirming `\lif` is a typo for `\liff`.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L122)

**Attribution**  
bn, es, ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 702 · BN-SRC-355, ES-FORM-11-34, F9-EN-M22-003, TR-CARRIED-BN-SRC-355 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/completeness/complete-consistent-sets.tex#L122)

## OLP-420297ec7e3

**Reported** · mathematics

content/normal-modal-logic/completeness/complete-consistent-sets.tex · line 125

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
if $!A \in \Gamma$ then $\lnot !B \in \Gamma$, and since $\Gamma$ is $\Sigma$-consistent, $!B \notin \Gamma$. Similarly, if $!B \in \Gamma$ then $!A \notin \Gamma$. So neither $!A \in \Gamma$ and $!B \in \Gamma$, nor $!A \notin \Gamma$ and $!B \notin \Gamma$.
~~~~

**Correction or proposal**

~~~~text
Add the step ruling out $!A \notin \Gamma$ and $!B \notin \Gamma$, e.g. using the tautological instance $\lnot(!A \liff !B) \lif (\lnot !A \lif !B)$ (or $\lnot(!A \liff !B) \lif (!A \lor !B)$) and deductive closure.
~~~~

**Evidence**

~~~~text
The converse proof of `prop:ccs-liff` only establishes ($!A \in \Gamma \Rightarrow !B \notin \Gamma$) and its contrapositive ($!B \in \Gamma \Rightarrow !A \notin \Gamma$), which fails to rule out the case where both $!A \notin \Gamma$ and $!B \notin \Gamma$. (Both proved implications ($!A \in \Gamma \Rightarrow !B \notin \Gamma$ and $!B \in \Gamma \Rightarrow !A \notin \Gamma$) are vacuously satisfied when $!A \notin \Gamma$ and $!B \notin \Gamma$, so 'nor $!A \notin \Gamma$ and $!B \notin \Gamma$' does not follow without a second tautology.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L127)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 703 · BN-SRC-704, ES-FORM-11-35, TR-CARRIED-BN-SRC-704, GEMINI-TR-EF-009 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/completeness/complete-consistent-sets.tex#L125)

## OLP-b25e7bac20d

**Reported** · mathematics

content/normal-modal-logic/completeness/complete-consistent-sets.tex · line 93

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Suppose $!A \lor !B \in \Gamma$, and $!A \notin \Gamma$ and $!B \notin \Gamma$. Since $\Gamma$ is complete $\Sigma$-consistent, $\lnot!A \in \Gamma$ and $\lnot !B \in \Gamma$. Then $\lnot(!A \lor !B) \in \Gamma$ since $\lnot !A \lif (\lnot !B \lif \lnot (!A \lor !B))$ is a tautological instance. This would mean that $\Gamma$ is $\Sigma$-inconsistent, a contradiction.
~~~~

**Correction or proposal**

~~~~text
Add the converse direction: if $!A \in \Gamma$ (resp. $!B \in \Gamma$), then $!A \lor !B \in \Gamma$ by deductive closure and the tautological instance $!A \lif (!A \lor !B)$ (resp. $!B \lif (!A \lor !B)$).
~~~~

**Evidence**

~~~~text
Proves only the forward direction of `prop:ccs-lor` ($!A \lor !B \in \Gamma \Rightarrow !A \in \Gamma$ or $!B \in \Gamma$) and completely omits the converse direction ($!A \in \Gamma$ or $!B \in \Gamma \Rightarrow !A \lor !B \in \Gamma$). (`prop:ccs-lor` (line 55) is an 'iff' claim, and `prvAnd`/`prvIf`/`prvIff` all prove both directions, whereas lines 96-102 only prove left-to-right and stop.)
~~~~

**Scope**  
Review-time pull request reference other lines (#480)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 701 · BN-SRC-703, ES-FORM-11-33, TR-CARRIED-BN-SRC-703 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/completeness/complete-consistent-sets.tex#L93)

## OLP-581162a97a0

**Reported** · mathematics

content/normal-modal-logic/completeness/completeness-K.tex · line 25

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{thm}[Determination]\ollabel{thm:determination} $\mSat{M^\Sigma}{!A}$ if and only if $\Sigma \Proves !A$. \end{thm}
~~~~

**Correction or proposal**

~~~~text
Add the hypothesis 'For any consistent normal modal logic $\Sigma$' to `thm:determination`.
~~~~

**Evidence**

~~~~text
States the Determination Theorem for $\mModel{M}^\Sigma$ without requiring $\Sigma$ to be a consistent normal modal logic, whereas for inconsistent $\Sigma$ the canonical world set $W^\Sigma$ is empty and $\mModel{M}^\Sigma$ is not a model. (For $\Sigma = \Frm[L]$ (an inconsistent normal modal logic), $W^\Sigma = \emptyset$, so $\mModel{M}^\Sigma$ fails the nonempty-world requirement of `relational-models.tex` line 23 (and $\Sigma$ is not even introduced in the theorem statement).)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L25)

**Attribution**  
bn, ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 704 · BN-SRC-710, F9-EN-MODAL-CANONICAL-NONEMPTY-SCOPE, TR-CARRIED-BN-SRC-710 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/completeness/completeness-K.tex#L25)

## OLP-baac167203f

**Reported** · mathematics

content/normal-modal-logic/completeness/frame-completeness.tex · line 13

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{thm}\ollabel{thm:completeframeprops} If a normal modal logic $\Sigma$ contains one of the !!{formula}s on the left-hand side of \olref{tab:correspondencetable}, then the canonical model for~$\Sigma$ has the corresponding property on the right-hand side. \end{thm}
~~~~

**Correction or proposal**

~~~~text
Require $\Sigma$ to be a consistent normal modal logic in both `thm:completeframeprops` and the subsequent proposition.
~~~~

**Evidence**

~~~~text
States `thm:completeframeprops` and the following proposition for any normal modal logic $\Sigma$ without requiring $\Sigma$ to be consistent, even though for inconsistent $\Sigma$ the canonical model has $W^\Sigma = \emptyset$ and is not a model under OLP's definition. (The inconsistent normal modal logic $\Sigma = \Frm[L]$ contains every schema in the table and proposition, yet $W^{\Frm[L]} = \emptyset$, violating `relational-models.tex` line 23.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L18)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 705 · BN-SRC-712, ES-FORM-11-37, TR-CARRIED-BN-SRC-712 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/completeness/frame-completeness.tex#L13)

## OLP-c1d8109950d

**Reported** · mathematics

content/normal-modal-logic/completeness/frame-completeness.tex · line 179

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Then there are !!{formula}s $\Box!A_1$, \dots, $\Box!A_n \in \Delta_1$ and $!B_1$, \dots,~$!B_m \in \Delta_2$ such that \[!A_1, \dots, !A_n, \Diamond!B_1, \dots, \Diamond!B_m \Proves[\Sigma] \lfalse.\] Since $\Diamond (!B_1 \land \dots \land !B_m) \to (\Diamond!B_1 \land \dots \land \Diamond!B_m)$ is !!{derivable}
~~~~

**Correction or proposal**

~~~~text
Note that we may assume $n, m \ge 1$ (e.g., by adding $\Box\ltrue \in \Delta_1$ or $\ltrue \in \Delta_2$ if needed) so the conjunction $!B_1 \land \dots \land !B_m$ is non-empty.
~~~~

**Evidence**

~~~~text
Spanish added two sentences ensuring both lists $!A_1, \dots, !A_n$ and $!B_1, \dots, !B_m$ are non-empty (by padding with a tautology if needed). (If $m = 0$, the conjunction $!B_1 \land \dots \land !B_m$ used in the subsequent derivation is empty.)
~~~~

**Scope**  
Review-time pull request reference other lines (#480)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 706 · ES-FORM-11-36, TR-CARRIED-ES-FORM-11-36 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/completeness/frame-completeness.tex#L179)

## OLP-25c86752071

**Reported** · mathematics

content/normal-modal-logic/completeness/introduction.tex · line 54

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
to contain multiple worlds and an accessibility relation. The complete $\Sigma$-consistent set containing~$!A$ will also contain other !!{formula}s of the form $\Box !B$ and~$\Diamond !C$. In all accessible worlds, $!B$ has to be true; in at least one, $!C$ has to be true. In order to accomplish this, we'll simply take \emph{all}
~~~~

**Correction or proposal**

~~~~text
Describe the accessibility requirement for each modal formula belonging to the complete consistent set, without asserting a positive diamond formula always belongs to it.
~~~~

**Evidence**

~~~~text
The introductory paragraph asserts the presence of positive diamond formulas without a premise establishing them.
~~~~

**Scope**  
Review-time pull request reference yes (#480 L55)

**Attribution**  
ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 707 · F9-EN-M22-004, TR-CARRIED-F9-EN-M22-004 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/completeness/introduction.tex#L54)

## OLP-5135093fdb1

**Reported** · mathematics

content/normal-modal-logic/completeness/lindenbaums-lemma.tex · line 27

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
For instance, start by listing $\Obj p_0$, and at each stage $n \ge 1$ list the finitely many formulas of length~$n$ using only variables among $\Obj p_0$, \dots,~$\Obj p_n$.
~~~~

**Correction or proposal**

~~~~text
Change 'of length~$n$' to 'of length at most~$n$'.
~~~~

**Evidence**

~~~~text
Listing only formulas of exact length $n$ at stage $n$ omits every formula whose length is strictly less than its highest propositional variable index (e.g. $\Obj p_2, \Obj p_3, \dots$ of length 1 are never listed). (The variable $\Obj p_2$ has length 1: at stage 0 only $\Obj p_0$ is listed; at stage 1 only variables $\Obj p_0, \Obj p_1$ are allowed; at stages $n \ge 2$ only formulas of length $n \ge 2$ are listed. Thus $\Obj p_2$ never appears in the enumeration.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L30)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 708 · BN-SRC-705, ES-FORM-12-01, TR-CARRIED-BN-SRC-705 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/completeness/lindenbaums-lemma.tex#L27)

## OLP-3fc44b3e5c6

**Reported** · mathematics

content/normal-modal-logic/completeness/lindenbaums-lemma.tex · line 69

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
each $!A_i \in \Delta_{n_i}$ for some~$n_i$. Let $n$ be the largest of these.
~~~~

**Correction or proposal**

~~~~text
Add ', or $n = 0$ if $k = 0$' after 'Let $n$ be the largest of these'.
~~~~

**Evidence**

~~~~text
Spanish added 'or $n=0$ if $k=0$' because when $k=0$ (i.e., $\Sigma \Proves \lfalse$) the set of indices $\{n_1, \dots, n_k\}$ is empty and has no largest element. (The definition of $\Delta \Proves[\Sigma] \lfalse$ permits $k = 0$, and part (a) has not yet used consistency of $\Gamma$, leaving the maximum over an empty set undefined.)
~~~~

**Scope**  
Review-time pull request reference other lines (#480)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 709 · ES-FORM-12-02, TR-CARRIED-ES-FORM-12-02 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/completeness/lindenbaums-lemma.tex#L69)

## OLP-56c098277a5

**Reported** · notation

content/normal-modal-logic/completeness/modalities-ccs.tex · line 107

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Suppose $\Box^{-1}\Gamma \Proves[\Sigma] !A$; then by \olref{lem:box1}, $\Box\Box^{-1}\Gamma \Proves \Box!A$. But since $\Box\Box^{-1}\Gamma \subseteq \Gamma$, also $\Gamma \Proves[\Sigma] \Box!A$ by monotonicity.
~~~~

**Correction or proposal**

~~~~text
Replace `\Box\Box^{-1}\Gamma \Proves \Box!A` with `\Box\Box^{-1}\Gamma \Proves[\Sigma] \Box!A`.
~~~~

**Evidence**

~~~~text
Omits the modal logic parameter `[\Sigma]` on the middle turnstile `$\Box\Box^{-1}\Gamma \Proves \Box!A$` in the proof of `lem:box2`. (Upstream modalities-ccs.tex at a699128f (L109) writes `\Proves` without `[\Sigma]`, whereas `lem:box1` (L88) concludes `\Proves[\Sigma]` and both adjacent claims (L108, L110) carry `[\Sigma]`.)
~~~~

**Scope**  
Review-time pull request reference other lines (#480)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 712 · BN-SRC-358, ES-FORM-12-04, TR-CARRIED-BN-SRC-358 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/completeness/modalities-ccs.tex#L107)

## OLP-c9dbe4f7ad8

**Reported** · mathematics

content/normal-modal-logic/completeness/modalities-ccs.tex · line 49

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If we stipulate that $R^\Sigma\Delta\Delta'$ holds whenever $\Diamond!A \in \Delta$ for all $!A \in \Delta'$, then this holds. We can write the condition on the right of the ``iff'' more compactly as: $\Setabs{\Diamond!A}{!A \in \Delta'} \subseteq \Delta$.
~~~~

**Correction or proposal**

~~~~text
Replace `holds whenever` with `iff` (matching the parallel `prvBox` branch on L43-46 and the subsequent reference to `the ``iff''`).
~~~~

**Evidence**

~~~~text
In the Diamond-only primitive branch, writes `holds whenever` (sufficient `if` direction only) instead of `iff`, yet (a) the required right-to-left truth condition needs the `only if` direction ($R^\Sigma\Delta\Delta' \implies \forall !A \in \Delta',\, \Diamond!A \in \Delta$) to exclude extra pairs, and (b) the immediately following sentence refers to `the condition on the right of the ``iff''`. (Saying $R^\Sigma\Delta\Delta'$ holds whenever $\Diamond\Delta' \subseteq \Delta$ allows adding extra accessible pairs with $\Diamond\Delta' \nsubseteq \Delta$, violating `$!A \in \Delta' \implies \Diamond!A \in \Delta$`; moreover L52 explicitly refers back to `the ``iff''`.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L50)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 710 · BN-SRC-706, TR-CARRIED-BN-SRC-706 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/completeness/modalities-ccs.tex#L49)

## OLP-b32bd05acfd

**Reported** · notation

content/normal-modal-logic/completeness/modalities-ccs.tex · line 89

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
then there are $!B_1$, \dots, $!B_k \in \Gamma$ such that $\Sigma \Proves !B_1 \lif (!B_2 \lif \cdots (!B_n \lif !A)\cdots)$. Since $\Sigma$ is normal, by rule \RK{}, $\Sigma \Proves \Box!B_1 \lif (\Box!B_2 \lif \cdots (\Box!B_n \lif \Box!A)\cdots)$, where obviously $\Box!B_1$, \dots, $\Box!B_k \in \Box\Gamma$.
~~~~

**Correction or proposal**

~~~~text
Change both occurrences of $!B_n$ in the proof of `lem:box1` (L95, L96) to $!B_k$.
~~~~

**Evidence**

~~~~text
Declares the finite list as $!B_1, \dots, !B_k$ and $\Box!B_1, \dots, \Box!B_k$, but both curried conditionals terminate at an unbound index $!B_n$ instead of $!B_k$. (Upstream modalities-ccs.tex at a699128f (L93-98) introduces index $k$ on L93 and L97 while writing `!B_n` on L95 and `\Box!B_n` on L96 with $n$ undefined.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L95)

**Attribution**  
bn, es, ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 711 · BN-SRC-357, ES-FORM-12-03, F9-EN-M22-006, TR-CARRIED-BN-SRC-357 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/completeness/modalities-ccs.tex#L89)

## OLP-87889e8dd40

**Reported** · mathematics

content/normal-modal-logic/completeness/truth-lemma.tex · line 130

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
By definition of $R^\Sigma$, $R^\Sigma \Delta\Delta'$, so there is a $\Delta' \in W^\Sigma$ such that $R^\Sigma \Delta\Delta'$ and $!B \in \Delta'$. By \olref[syn][trw]{defn:mmodels}, $\mSat{M^\Sigma}{\Diamond !B}[\Delta]$.
~~~~

**Correction or proposal**

~~~~text
Invoke the inductive hypothesis to obtain `$\mSat{M^\Sigma}{!B}[\Delta']$` before applying `\olref[syn][trw]{defn:mmodels}` (as done in the `prvBox` case on L106-112).
~~~~

**Evidence**

~~~~text
In the reverse direction of the `prvDiamond` induction step, jumps directly from `$!B \in \Delta'$` to `$\mSat{M^\Sigma}{\Diamond !B}[\Delta]$` by `defn:mmodels`, omitting the inductive hypothesis step `$\mSat{M^\Sigma}{!B}[\Delta']$` (which Bengali had silently inserted). (At a699128f (L135-139), `defn:mmodels` requires `$\mSat{M^\Sigma}{!B}[\Delta']$` rather than syntactic membership `$!B \in \Delta'$`, so the inductive hypothesis is required to justify `$\mSat{M^\Sigma}{\Diamond !B}[\Delta]$`.)
~~~~

**Scope**  
No pull request matched in the review.

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 713 · unmarked-truth-lemma-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/completeness/truth-lemma.tex#L130)

## OLP-12f63a656d1

**Reported** · mathematics

content/normal-modal-logic/completeness/truth-lemma.tex · line 135

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
so there is a $\Delta' \in W^\Sigma$ such that $R^\Sigma \Delta\Delta'$ and $!B \in \Delta'$. By \olref[syn][trw]{defn:mmodels}, $\mSat{M^\Sigma}{\Diamond !B}[\Delta]$.
~~~~

**Correction or proposal**

~~~~text
Insert 'By inductive hypothesis, $\mSat{M^\Sigma}{!B}[\Delta']$.' before 'By \olref[syn][trw]{defn:mmodels}, $\mSat{M^\Sigma}{\Diamond !B}[\Delta]$.'
~~~~

**Evidence**

~~~~text
Spanish inserted the missing inductive-hypothesis step concluding $\mSat{M^\Sigma}{!B}[\Delta']$ from $!B \in \Delta'$ before applying \olref[syn][trw]{defn:mmodels}. (The semantic clause \olref[syn][trw]{defn:mmodels} for $\Diamond !B$ requires $\mSat{M^\Sigma}{!B}[\Delta']$, not membership $!B \in \Delta'$.)
~~~~

**Scope**  
No pull request matched in the review.

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 714 · ES-FORM-12-05 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/completeness/truth-lemma.tex#L135)

## OLP-d015f05603c

**Reported** · mathematics

content/normal-modal-logic/filtrations/S5-decidable.tex · line 24

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
value to $p_1$, \dots, $p_k$, we can enumerate, \emph{in parallel}, all   the theorems of \Log{S5} by generating proofs in some systematic   way; and all the models containing $1$, $2$, \dots worlds and checking   whether $!A$ fails at a world in some such model. Eventually
~~~~

**Correction or proposal**

~~~~text
Enumerate finite universal models, with their finite valuation choices, for the $\Log{S5}$ countermodel search.
~~~~

**Evidence**

~~~~text
The proposed non-theorem search includes finite models outside the required modal class.
~~~~

**Scope**  
Review-time pull request reference yes (#480 L27)

**Attribution**  
ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 715 · F9-EN-M22-007, TR-CARRIED-F9-EN-M22-007 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/filtrations/S5-decidable.tex#L24)

## OLP-301302db425

**Reported** · mathematics

content/normal-modal-logic/filtrations/S5-decidable.tex · line 27

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
and all the models containing $1$, $2$, \dots worlds and checking whether $!A$ fails at a world in some such model.
~~~~

**Correction or proposal**

~~~~text
Restrict the countermodel enumeration to finite *universal* models (`all the universal models containing $1$, $2$, \dots worlds`).
~~~~

**Evidence**

~~~~text
In the parallel refutation enumeration for `\Log{S5}`, enumerates all finite models rather than all finite *universal* models, causing valid `\Log{S5}` theorems to be falsely refuted. (Take the `\Log{S5}` theorem $\Box p \lif p$: it fails in the 1-world irreflexive model ($W=\{w\}, R=\emptyset, V(p)=\emptyset$), so enumerating unrestricted finite models would falsely output `not derivable` for an `\Log{S5}` theorem; L31 itself relies on finite universal models.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L27)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 716 · BN-SRC-365, TR-CARRIED-BN-SRC-365 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/filtrations/S5-decidable.tex#L27)

## OLP-e2b3cc6eae6

**Reported** · notation

content/normal-modal-logic/filtrations/S5-fmp.tex · line 25

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
By \olref[fil]{thm:filtrations}, if $\mSat{M}{!A}[w]$, then $\mSat{M^*}{!A}[w]$ for any filtration of~$\mModel{M}$ through the set $\Gamma$ of sub-!!{formula}s of~$!A$.
~~~~

**Correction or proposal**

~~~~text
Replace `$\mSat{M^*}{!A}[w]$` with `$\mSat{M^*}{!A}[{[w]}]$`.
~~~~

**Evidence**

~~~~text
Evaluates `$!A$` in the filtered model `$\mModel{M^*}$` at the original world `$w$` instead of its equivalence class `$[w]$`. (The domain of `$\mModel{M^*}$` is `$W^* = \{[w] : w \in W\}$`, not `$W$` (compare L58 in the same file: `$!A$ is false at $[w]$ in $\mModel{M^*}$`); upstream S5-fmp.tex at a699128f (L27) still writes `$\mSat{M^*}{!A}[w]$`.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L27)

**Attribution**  
bn, es, ta, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 717 · BN-SRC-362, ES-FORM-12-06, F9-EN-M22-008 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/filtrations/S5-fmp.tex#L25)

## OLP-b53ec923ac4

**Reported** · mathematics

content/normal-modal-logic/filtrations/euclidean-filtrations.tex · line 14

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
top of \olref{fig:ser-eucl}, which is both euclidean and serial. Let $\Gamma = \{p, \Box p \}$. When taking a filtration through $\Gamma$, then $[w_1] = [w_3]$ since $w_1$ and $w_3$ are the only worlds that agree on~$\Gamma$. Any filtration will also have the arrow inherited from $\mModel{M}$, as depicted in \olref{fig:ser-eucl2}. That model isn't euclidean. Moreover, we cannot add arrows to that model in order to make it euclidean. We would have to add double arrows between $[w_2]$ and $[w_4]$, and then also between $w_2$ and~$w_5$. But $\Box p$ is supposed to be true at~$w_2$, while $p$ is false at~$w_5$.
~~~~

**Correction or proposal**

~~~~text
Expand defined connectives and take the subformula closure explicitly before the filtration construction.
~~~~

**Evidence**

~~~~text
The literal set \(\Gamma=\{p,\Box p\}\) is not expanded for a feature configuration in which the box connective is defined using negation and diamond.
~~~~

**Scope**  
Review-time pull request reference yes (#480 L16)

**Attribution**  
ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 718 · F8-EN-FIDELITY-CM-004 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/filtrations/euclidean-filtrations.tex#L14)

## OLP-dee713da5d8

**Reported** · notation

content/normal-modal-logic/filtrations/euclidean-filtrations.tex · line 21

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
We would have to add double arrows between $[w_2]$ and $[w_4]$, and then also between $w_2$ and~$w_5$.
~~~~

**Correction or proposal**

~~~~text
Replace `between $w_2$ and~$w_5$` with `between $[w_2]$ and~$[w_5]$`.
~~~~

**Evidence**

~~~~text
Drops equivalence-class brackets on `$w_2$` and `$w_5$` when referring to worlds of the filtration model in the second half of the sentence. (Upstream euclidean-filtrations.tex at a699128f (L22) writes `$[w_2]$ and $[w_4]$` and then `$w_2$ and~$w_5$` in the same sentence, even though the arrows are being added in the quotient model `fig:ser-eucl2` whose worlds are `$[w_2]$` and `$[w_5]$`.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L22)

**Attribution**  
bn, es, ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 719 · BN-SRC-363, ES-FORM-12-07, F8-EN-FIDELITY-CM-005 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/filtrations/euclidean-filtrations.tex#L21)

## OLP-d21f67e0c37

**Reported** · mathematics

content/normal-modal-logic/filtrations/euclidean-filtrations.tex · line 62

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\node[world] (w2) [label={right: \mTrue{p}}, label = {below: $\mSat{{}}{\Box p}$}, right=of w1, yshift=1.5cm] {$[w_2]$}; \draw[->] (w1) to (w2); \node[world] (w4)
~~~~

**Correction or proposal**

~~~~text
Add `\draw[reflexive above] (w2) to (w2);` after `\draw[->] (w1) to (w2);` in `fig:ser-eucl2`.
~~~~

**Evidence**

~~~~text
Figure `fig:ser-eucl` (`\mModel{M}`, L36) has the required reflexive arrow `\draw[reflexive above] (w2) to (w2);`, but its filtration `fig:ser-eucl2` (L66-70) omits the inherited self-loop on `$[w_2]$`, violating filtration condition R1 ($Rw_2w_2 \implies R^*[w_2][w_2]$) and contradicting L18-19. (In `fig:ser-eucl` (L36), $Rw_2w_2$ holds; by `defn:filtration-R1`, every filtration must satisfy $R^*[w_2][w_2]$, yet `fig:ser-eucl2` at a699128f (L70) omits that self-loop (adding it preserves $\mSat{{}}{\Box p}$ at $[w_2]$ since $p$ is true at $[w_2]$).)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L69)

**Attribution**  
bn, es, ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 720 · BN-SRC-724, ES-FORM-12-08, F8-EN-FIDELITY-CM-006 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/filtrations/euclidean-filtrations.tex#L62)

## OLP-f8cacb93eb3

**Reported** · mathematics

content/normal-modal-logic/filtrations/euclidean-filtrations.tex · line 85

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
In particular, to obtain a euclidean filtration it is not enough to consider filtrations through arbitrary $\Gamma$'s closed under sub-!!{formula}s. Instead we need to consider sets $\Gamma$ that are \emph{modally closed} (see \olref[pre]{defn:modallyclosed}). Such sets of sentences are infinite, and therefore do not immediately yield a finite model property or the decidability of the corresponding system.
~~~~

**Correction or proposal**

~~~~text
State that nonempty modally closed sentence sets are infinite.
~~~~

**Evidence**

~~~~text
The modal-closure infinitude assertion omits the nonempty qualification; the empty set is closed under those closure operations.
~~~~

**Scope**  
Review-time pull request reference yes (#480 L92)

**Attribution**  
ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 721 · F8-EN-FIDELITY-CM-007 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/filtrations/euclidean-filtrations.tex#L85)

## OLP-eff9bf913a8

**Reported** · mathematics

content/normal-modal-logic/filtrations/euclidean-filtrations.tex · line 91

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Instead we need to consider sets $\Gamma$ that are \emph{modally closed} (see \olref[pre]{defn:modallyclosed}). Such sets of sentences are infinite,
~~~~

**Correction or proposal**

~~~~text
Qualify `Such non-empty sets of !!{formula}s are infinite` (since $\Gamma = \emptyset$ is vacuously modally closed and finite).
~~~~

**Evidence**

~~~~text
Claims unconditionally that modally closed sets are infinite, overlooking that the empty set $\emptyset$ satisfies `defn:modallyclosed` vacuously and is finite. (Under `defn:modallyclosed` (`preliminaries.tex` L20-26), $\Gamma = \emptyset$ is vacuously closed under subformulas and modal operators yet has size 0; infinitude holds for every *non-empty* modally closed set (generating $\Box^n !A$ for all $n \ge 0$).)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L92)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 722 · BN-SRC-725 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/filtrations/euclidean-filtrations.tex#L91)

## OLP-c0ec878e0dd

**Reported** · mathematics

content/normal-modal-logic/filtrations/euclidean-filtrations.tex · line 92

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Such sets of sentences are infinite, and therefore do not immediately yield a finite model property or the decidability of the corresponding system.
~~~~

**Correction or proposal**

~~~~text
Replace 'Such sets of sentences are infinite' with 'Such nonempty sets of sentences are infinite'.
~~~~

**Evidence**

~~~~text
Spanish added the qualification 'if nonempty' to 'Such sets of sentences are infinite', because the empty set is modally closed and finite. (The empty set $\emptyset$ is vacuously modally closed yet finite.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L92)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 723 · ES-FORM-12-09 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/filtrations/euclidean-filtrations.tex#L92)

## OLP-8c09a1ce725

**Reported** · mathematics

content/normal-modal-logic/filtrations/examples-of-filtrations.tex · line 102

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Let $W = \PosInt$, $Rnm$ iff $m = n + 1$, and $V(p) = \Setabs{2n}{n \in \Nat}$.
~~~~

**Correction or proposal**

~~~~text
Change $V(p) = \Setabs{2n}{n \in \Nat}$ to $V(p) = \Setabs{2n}{n \in \PosInt}$.
~~~~

**Evidence**

~~~~text
Defines $W = \PosInt = \{1, 2, 3, \dots\}$ while setting $V(p) = \Setabs{2n}{n \in \Nat}$, which puts $0 \in V(p)$ even though $0 \notin W$ (in OLP, $\Nat = \{0, 1, 2, \dots\}$), violating $V(p) \subseteq W$. (In `sets/important-sets.tex` (L17, L40), $\Nat = \{0, 1, 2, \dots\}$ and $\PosInt = \{1, 2, \dots\}$; for $n=0 \in \Nat$, $2n = 0 \in V(p)$ but $0 \notin \PosInt = W$, violating the definition of a valuation $V(p) \subseteq W$.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L103)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 726 · BN-SRC-720, ES-FORM-12-11, TR-CARRIED-BN-SRC-720 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/filtrations/examples-of-filtrations.tex#L102)

## OLP-ceb83992200

**Reported** · mathematics

content/normal-modal-logic/filtrations/examples-of-filtrations.tex · line 13

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
We have not yet shown that there are any filtrations. But indeed, for any model $\mModel{M}$, there are many filtrations of $\mModel{M}$ through $\Gamma$.
~~~~

**Correction or proposal**

~~~~text
Weaken to `for any model $\mModel{M}$, there is at least one filtration (and in general many filtrations) of $\mModel{M}$ through $\Gamma$`.
~~~~

**Evidence**

~~~~text
Claims that for *any* model $\mModel{M}$ there are *many* filtrations through $\Gamma$, which is false when finest and coarsest filtrations coincide (e.g., universal models). (Take any universal model (e.g. $W=\{w\}, R=\{(w,w)\}$): `defn:filtration-R1` ($Ruv \implies R^*[u][v]$) forces $R^*$ to be universal on $W^*$, so there is a unique filtration, not many.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L14)

**Attribution**  
bn, es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 724 · BN-SRC-719, ES-FORM-12-10, F8-EN-FIDELITY-CM-008, TR-CARRIED-BN-SRC-719 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/filtrations/examples-of-filtrations.tex#L13)

## OLP-5bdf3f82ad2

**Reported** · mathematics

content/normal-modal-logic/filtrations/examples-of-filtrations.tex · line 138

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Now let $\Gamma$ be the set of sub-!!{formula}s of~$\Box p \lif p$,   i.e., $\{p, \Box p, \Box p \lif p\}$. $p$ is true at all and only   the even numbers, $\Box p$ is true at all and only the odd numbers,   so $\Box p \lif p$ is true at all and only the even numbers. In   other words, every odd number makes $\Box p$ true but $p$ and~$\Box   p \lif p$ false; every even number makes $p$ and $\Box p \lif p$   true but $\Box p$ false. So $W^* = \{ [1], [2] \}$, where $[1] =   \{1, 3, 5, \dots\}$ and $[2] = \{2, 4, 6, \dots\}$. Since $2 \in   V(p)$, $[2] \in V^*(p)$; since $1 \notin V(p)$, $[1] \notin   V^*(p)$. So $V^*(p) = \{[2]\}$.
~~~~

**Correction or proposal**

~~~~text
Expand defined connectives before taking subformula closure and verify the resulting equivalence classes.
~~~~

**Evidence**

~~~~text
The displayed subformula set assumes the displayed box and conditional are primitive; feature configurations can define those connectives using others.
~~~~

**Scope**  
Review-time pull request reference yes (#480 L139)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 727 · F8-EN-FIDELITY-CM-010, TR-CARRIED-F8-EN-FIDELITY-CM-010 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/filtrations/examples-of-filtrations.tex#L138)

## OLP-c880b3843de

**Reported** · mathematics

content/normal-modal-logic/filtrations/examples-of-filtrations.tex · line 149

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Any filtration based on $W^*$ must have an accessibility relation   that includes $\tuple{[1], [2]}, \tuple{[2],[1]}$: since $R12$, we   must have $R^*[1][2]$ by   \olref[fil]{defn:filtration}\olref[fil]{defn:filtration-R1}, and   since $R23$ we must have $R^*[2][3]$, and $[3]=[1]$. It cannot   include $\tuple{[1],[1]}$: if it did, we'd have $R^*[1][1]$,   $\mSat{M}{\Box p}[1]$ but $\mSat/{M}{p}[1]$, contradicting   \olref[fil]{defn:filtration-R2}. Nothing requires or rules out that   $R^*[2][2]$. So, there are two possible filtrations of~$\mModel{M}$,   corresponding to the two accessibility relations
~~~~

**Correction or proposal**

~~~~text
Select the box condition in its feature branch and give the corresponding diamond-condition contradiction otherwise.
~~~~

**Evidence**

~~~~text
The exclusion of the odd-class loop cites the box filtration condition without selecting a primitive-box feature; the diamond-only configuration uses the diamond condition.
~~~~

**Scope**  
Review-time pull request reference yes (#480 L156)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 728 · F8-EN-FIDELITY-CM-011, TR-CARRIED-F8-EN-FIDELITY-CM-011 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/filtrations/examples-of-filtrations.tex#L149)

## OLP-e702912c402

**Reported** · mathematics

content/normal-modal-logic/filtrations/examples-of-filtrations.tex · line 166

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
where $W = \Setabs{0\sigma}{\sigma \in \Bin^*}$, the set of sequences of $0$s and~$1$s starting with~$0$, with $R\sigma\sigma'$ iff $\sigma' = \sigma 0$ or $\sigma' = \sigma 1$, and $V(p) = \Setabs{\sigma 0}{\sigma \in \Bin^*}$ and $V(q) = \Setabs{\sigma 1}{\sigma \in \Bin^* \setminus \{1\}}$.
~~~~

**Correction or proposal**

~~~~text
Intersect both set-builders with $W$ (or define $V(p) = \Setabs{w \in W}{w \text{ ends in } 0}$ and $V(q) = \Setabs{0\sigma 1}{\sigma \in \Bin^*}$).
~~~~

**Evidence**

~~~~text
Neither $V(p)$ nor $V(q)$ is a subset of $W = \Setabs{0\sigma}{\sigma \in \Bin^*}$: both include sequences starting with `1` (e.g., `10 \in V(p)` and `1, 101 \in V(q)`), violating $V(p), V(q) \subseteq W$. (With $\sigma = 1 \in \Bin^*$, $\sigma 0 = 10 \in V(p) \setminus W$; with $\sigma = \Lambda \in \Bin^* \setminus \{1\}$, $\sigma 1 = 1 \in V(q) \setminus W$ (and $\sigma = 10$ gives $101 \in V(q) \setminus W$). Both valuations fail $V(p), V(q) \subseteq W$.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L173)

**Attribution**  
bn, es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 729 · BN-SRC-721, ES-FORM-12-12, F8-EN-FIDELITY-CM-012, TR-CARRIED-BN-SRC-721 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/filtrations/examples-of-filtrations.tex#L166)

## OLP-65854935692

**Reported** · mathematics

content/normal-modal-logic/filtrations/examples-of-filtrations.tex · line 97

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{ex}   Let $W = \PosInt$, $Rnm$ iff $m = n + 1$, and $V(p) = \Setabs{2n}{n \in     \Nat}$. The model $\mModel{M} = \tuple{W, R, V}$ is depicted in   \olref{fig:ex-filtration}. The worlds are $1$, $2$, etc.; each   world can access exactly one other world---its successor---and $p$ is   true at all and only the even numbers.
~~~~

**Correction or proposal**

~~~~text
Use a positive-integer index or intersect the valuation with the world set.
~~~~

**Evidence**

~~~~text
The worlds are positive integers, while the natural-number index in the even valuation includes \(0\).
~~~~

**Scope**  
Review-time pull request reference yes (#480 L103)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 725 · F8-EN-FIDELITY-CM-009, TR-CARRIED-F8-EN-FIDELITY-CM-009 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/filtrations/examples-of-filtrations.tex#L97)

## OLP-d445f3f739f

**Reported** · mathematics

content/normal-modal-logic/filtrations/introduction.tex · line 118

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
we have to require that worlds $u$, $v$ count as equivalent not just when they agree on all !!{propositional variable}s, but on all sub-!!{formula}s of~$!A$. Since $!A$ has only finitely many sub-!!{formula}s, this will still guarantee that the filtration is finite.
~~~~

**Correction or proposal**

~~~~text
Replace `not just when they agree on all !!{propositional variable}s, but on all sub-!!{formula}s of~$!A$` with `when they agree on all sub-!!{formula}s of~$!A$` (which already include all propositional variables occurring in `$!A$`).
~~~~

**Evidence**

~~~~text
Requiring worlds to agree on *all* propositional variables of the language in addition to all subformulas of `$!A$` fails to guarantee a finite filtration because there are infinitely many propositional variables. (With infinitely many propositional variables $p_0, p_1, \dots$, agreement on all propositional variables can yield infinitely many (up to $2^{\aleph_0}$) equivalence classes even though `$!A$` has finitely many subformulas.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L119)

**Attribution**  
bn, ta, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 736 · BN-SRC-716, F9-EN-M22-009 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/filtrations/introduction.tex#L118)

## OLP-ec289ee3a8e

**Reported** · mathematics

content/normal-modal-logic/filtrations/introduction.tex · line 36

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
We can do that whenever the frames we are interested in are definable by modal !!{formula}s (e.g., by testing if \Ax{T} and \Ax{4} valid in the frame).
~~~~

**Correction or proposal**

~~~~text
Restrict to frames definable by *finitely many* modal formulas (and add `are` before `valid`).
~~~~

**Evidence**

~~~~text
Claims we can effectively test whether a finite frame belongs to a class whenever the class is definable by modal formulas, without restricting to *finitely many* defining modal formulas (testing infinitely many formulas does not terminate); also omits `are` before `valid`. (On a finite frame, validity of a single formula (or finite list like \Ax{T}, \Ax{4}) is decidable by checking finitely many valuations, whereas an infinite defining set of modal formulas cannot be checked exhaustively in finite time.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L37)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 730 · BN-SRC-713 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/filtrations/introduction.tex#L36)

## OLP-71b93984d8e

**Reported** · mathematics

content/normal-modal-logic/filtrations/introduction.tex · line 60

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If we can show in addition that there is some maximum size that the finite model our procedure provides can have, and that this maximum size depends only on the !!{formula}~$!A$, we will have a size up to which we have to test finite models in our search for countermodels.
~~~~

**Correction or proposal**

~~~~text
Specify that the maximum size must be *effectively computable* from `$!A$` (not merely exist as a function of `$!A$`).
~~~~

**Evidence**

~~~~text
Claims that mere existence of a maximum finite countermodel size depending only on `$!A$` yields a decision procedure, omitting that the bound must be *computable* from `$!A$`. (Whenever a logic has the FMP, $f(!A) = \min\{\card{W} : \text{countermodel of } !A\}$ (or $0$ if valid) trivially exists and depends only on `$!A$`, yet does not give a decision procedure unless an upper bound is computable from `$!A$`.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L62)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 731 · BN-SRC-714, ES-FORM-12-13 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/filtrations/introduction.tex#L60)

## OLP-9eb03941f62

**Reported** · mathematics

content/normal-modal-logic/filtrations/introduction.tex · line 73

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
In other words, we could try to partition the set of worlds in the right way, i.e., in such a way that each partition contains infinitely many worlds, but there are only finitely many partitions.
~~~~

**Correction or proposal**

~~~~text
Replace `each partition contains infinitely many worlds` with `some partitions may contain infinitely many worlds` (or `(possibly) infinitely many worlds`).
~~~~

**Evidence**

~~~~text
States that *each* partition class must contain infinitely many worlds (contradicting L74's `possibly infinite` and impossible whenever a class is finite, e.g., a unique world satisfying $p$). (Consider an infinite model where $p$ holds at a single world $w_0$ and fails at all other worlds: the partition class $[w_0] = \{w_0\}$ has cardinality 1 (finite), yet the filtration has finitely many classes (2).)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L76)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 732 · BN-SRC-715, ES-FORM-12-14 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/filtrations/introduction.tex#L73)

## OLP-6ca9aca2bee

**Reported** · mathematics

content/normal-modal-logic/filtrations/introduction.tex · line 86

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
To see how this would go, first imagine we have no accessibility relation. $\mSat{M}{\Box !B}[w]$ iff for some $v \in W$, $\mSat{M}{\Box !B}[v]$, and the same for $\mModel{M^*}$, except with $[w]$ and $[v]$.
~~~~

**Correction or proposal**

~~~~text
Say the accessibility relation is universal and write `$\mSat{M}{\Box !B}[w]$ iff for every $v \in W$, $\mSat{M}{!B}[v]$` (matching L106-108).
~~~~

**Evidence**

~~~~text
Gives a circular and wrongly quantified truth condition for $\Box !B$ (`for some $v \in W$, $\mSat{M}{\Box !B}[v]$` instead of `for all $v \in W$, $\mSat{M}{!B}[v]$`) and calls the universal relation `no accessibility relation`. (Upstream filtrations/introduction.tex at a699128f (L88-89) literally writes `for some $v \in W$, $\mSat{M}{\Box !B}[v]$`, which uses the wrong quantifier (`some` vs `every` on L106-107) and keeps `\Box` on the RHS.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L87)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 733 · BN-SRC-360 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/filtrations/introduction.tex#L86)

## OLP-137e0857ffe

**Reported** · mathematics

content/normal-modal-logic/filtrations/introduction.tex · line 89

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
As a first idea, let's say that two worlds $u$ and $v$ are equivalent (belong to the same partition) if they agree on all !!{propositional variable}s in~$\mModel{M}$, i.e., $\mSat{M}{p}[u]$ iff $\mSat{M}{p}[v]$.
~~~~

**Correction or proposal**

~~~~text
Restrict equivalence to the finitely many propositional variables occurring in $!A$ (and in the closing paragraph, to the subformulas of $!A$ alone).
~~~~

**Evidence**

~~~~text
Spanish restricted equivalence to the propositional variables occurring in the formula (and adjusted the closing paragraph accordingly), because agreeing on all propositional variables does not ensure finitely many equivalence classes. (Since the modal language has infinitely many propositional variables, equivalence across all of them can produce infinitely many (up to $2^{\aleph_0}$) classes.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L88)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 734 · ES-FORM-12-16 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/filtrations/introduction.tex#L89)

## OLP-94454396235

**Reported** · notation

content/normal-modal-logic/filtrations/introduction.tex · line 96

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
First suppose $\mSat{M}{p}[w]$. Then $[w] \in V^*$ by definition, so $\mSat{M^*}{p}[{[w]}]$.
~~~~

**Correction or proposal**

~~~~text
Replace `$[w] \in V^*$` with `$[w] \in V^*(p)$`.
~~~~

**Evidence**

~~~~text
Omits the argument `(p)` in `$[w] \in V^*$` in the induction base case. ($V^*$ is a function mapping propositional variables to subsets of $W^*$, not a set of worlds; L93 defines $V^*(p)$ and L98 writes `$[w] \in V^*(p)$`, whereas L97 at a699128f still writes `$[w] \in V^*$`.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L97)

**Attribution**  
bn, es, ta, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 735 · BN-SRC-361, ES-FORM-12-15, F9-EN-M22-010 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/filtrations/introduction.tex#L96)

## OLP-48d9a1c0889

**Reported** · mathematics

content/normal-modal-logic/filtrations/more-filtrations.tex · line 24

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If we stipulate $R^*[u][v]$ iff both $C_1(u,v)$ and $C_2(u, v)$ hold, we get a different filtration. It is ``finer'' than the coarsest since fewer pairs of worlds satisfy $C_1(u,v)$ and $C_2(u,v)$ than $C_1(u,v)$ alone.
~~~~

**Correction or proposal**

~~~~text
Qualify that $C_1(u,v) \land C_2(u,v)$ yields a filtration when $\mModel{M}$ is symmetric (as in `thm:more-filtrations` item 1) and is at least as fine as (not always strictly different from) the coarsest filtration.
~~~~

**Evidence**

~~~~text
Claims unconditionally for an arbitrary model $\mModel{M}$ that defining $R^*[u][v] \iff C_1(u,v) \land C_2(u,v)$ yields a filtration (and one strictly different/finer than the coarsest), whereas without symmetry of $\mModel{M}$ condition R1 ($Ruv \implies R^*[u][v]$) can fail. (Counterexample: $W=\{u,v\}$, $R=\{(u,v)\}$, $V(p)=\{v\}$, $\Gamma=\{p,\Box p\}$. Then $Ruv$ and $\mSat{M}{\Box p}[v]$ (vacuously) while $\mSat/{M}{p}[u]$, so $C_2(u,v)$ fails and $\neg R^*[u][v]$, violating `defn:filtration-R1`.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L25)

**Attribution**  
bn, ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 737 · BN-SRC-723, F9-EN-M22-011, F9-EN-M22-012, TR-CARRIED-BN-SRC-723 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/filtrations/more-filtrations.tex#L24)

## OLP-b3377243ab2

**Reported** · notation

content/normal-modal-logic/frame-definability/definability.tex · line 36

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item Suppose \Ax{D} is valid in $\mModel{F} = \tuple{W, R}$, i.e.,     $\mModel{F} \Entails \Box p \lif \Diamond p$. Let $\mModel{M} =     \tuple{W, R, V}$ be a model based on~$\mModel{F}$, and $w \in     W$. We have to show that there is a $v$ such that~$Rwv$.  Suppose     not: then both $\mSat{M}{\Box !A}$ and $\mSat/{M}{\Diamond !A}[w]$     for any~$!A$, including~$p$. But then $\mSat/{M}{\Box p \lif       \Diamond p}[w]$, contradicting the assumption that $\mModel{F}     \Entails \Box p \lif \Diamond p$.
~~~~

**Correction or proposal**

~~~~text
Evaluate the boxed expression explicitly at \(w\), matching the neighboring satisfaction claims.
~~~~

**Evidence**

~~~~text
The boxed satisfaction expression omits the world argument supplied by the paired diamond expression and the surrounding no-successor argument at \(w\).
~~~~

**Scope**  
Review-time pull request reference yes (#480 L42)

**Attribution**  
ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 738 · F8-EN-FIDELITY-CM-003 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/frame-definability/definability.tex#L36)

## OLP-8224de99194

**Reported** · notation

content/normal-modal-logic/frame-definability/definability.tex · line 41

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Suppose not: then both $\mSat{M}{\Box !A}$ and $\mSat/{M}{\Diamond !A}[w]$ for any~$!A$, including~$p$.
~~~~

**Correction or proposal**

~~~~text
Change `$\mSat{M}{\Box !A}$` to `$\mSat{M}{\Box !A}[w]$`.
~~~~

**Evidence**

~~~~text
Omits the world index `[w]` on `$\mSat{M}{\Box !A}$` in the seriality (`\Ax{D}`) case of `thm:fullCorrespondence`. (We only assumed there is no $v$ with $Rwv$ for the specific world $w$, so $\Box !A$ is vacuously true at $w$ (not necessarily at all worlds in $\mModel{M}$); upstream definability.tex at a699128f (L42) still omits `[w]`.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L42)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 739 · BN-SRC-343, EFR-210, FR-B-127 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/frame-definability/definability.tex#L41)

## OLP-cc917555679

**Reported** · mathematics

content/normal-modal-logic/frame-definability/first-order-definability.tex · line 46

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Let $!A_n$ be the !!{formula} \[ (\Atom{Q}{a_1,a_2} \land \dots \land \Atom{Q}{a_{n-1},a_{n}}) \] Now consider the set of !!{formula}s \[ \Gamma = \{!F, !A_1, !A_2, \dots\}. \] Every finite subset of $\Gamma$ is satisfiable: Let $k$ be largest such that $!A_k$ is in the subset, $\Domain{M_k} = \{1, \dots, k\}$, $\Assign{a_i}{M_k} = i$, and $\Assign{Q}{M_k} = <$.
~~~~

**Correction or proposal**

~~~~text
Start the chain formulas at $n \ge 2$ (`\Gamma = \{!F, !A_2, !A_3, \dots\}`), take $k \ge 2$ (defaulting to $k=2$ if no $!A_k$ is in the finite subset), set $\Assign{a_i}{M_k} = i$ for $i \le k$, and interpret remaining constants $a_i$ ($i > k$) arbitrarily in $\Domain{M_k}$.
~~~~

**Evidence**

~~~~text
Includes `$!A_1$` in `$\Gamma$` although `$!A_n$` has $n-1$ conjuncts (`\Atom{Q}{a_{n-1},a_n}`) and is undefined for $n=1$; also does not handle subsets containing no `$!A_k$` or assign interpretations to constants `$a_i$` for $i > k$. (At a699128f (L55-67), substituting $n=1$ into `$\Atom{Q}{a_1,a_2} \land \dots \land \Atom{Q}{a_{n-1},a_n}$` produces an empty/invalid formula referencing $a_0$, and for $i > k$, `$\Assign{a_i}{M_k} = i \notin \{1, \dots, k\} = \Domain{M_k}$`.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L64)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 740 · BN-SRC-345 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/frame-definability/first-order-definability.tex#L46)

## OLP-e2e9d79386d

**Reported** · mathematics

content/normal-modal-logic/frame-definability/first-order-definability.tex · line 53

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Let $!A_n$ be the !!{formula} \[ (\Atom{Q}{a_1,a_2} \land \dots \land \Atom{Q}{a_{n-1},a_{n}}) \] Now consider the set of !!{formula}s \[ \Gamma = \{!F, !A_1, !A_2, \dots\}. \]
~~~~

**Correction or proposal**

~~~~text
Expand the language with constant symbols $a_1, a_2, \dots$, define $!A_n$ for $n \ge 2$, and set $\Gamma = \{!F, !A_2, !A_3, \dots\}$.
~~~~

**Evidence**

~~~~text
Spanish introduced fresh constant symbols $a_1, a_2, \dots$ and defined $!A_1$ separately for $n=1$ because $!A_n = (\Atom{Q}{a_1,a_2} \land \dots \land \Atom{Q}{a_{n-1},a_n})$ is ill-formed for $n=1$ and uses undeclared constants. (The language initially contains only $Q$ (no constants $a_i$), and for $n = 1$ the formula $(\Atom{Q}{a_1,a_2} \land \dots \land \Atom{Q}{a_{n-1},a_n})$ is undefined.)
~~~~

**Scope**  
Review-time pull request reference other lines (#480)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 741 · ES-FORM-12-17 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/frame-definability/first-order-definability.tex#L53)

## OLP-835b7b3547a

**Reported** · mathematics

content/normal-modal-logic/frame-definability/first-order-definability.tex · line 63

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Every finite subset of $\Gamma$ is satisfiable: Let $k$ be largest such that $!A_k$ is in the subset, $\Domain{M_k} = \{1, \dots, k\}$, $\Assign{a_i}{M_k} = i$, and $\Assign{Q}{M_k} = <$.
~~~~

**Correction or proposal**

~~~~text
Set $k = 1$ if no $!A_j$ belongs to the finite subset, and define $\Assign{a_i}{M_k} = \min(i, k)$ for all $i \ge 1$.
~~~~

**Evidence**

~~~~text
Spanish added the fallback $k=1$ when no $!A_k$ is in the finite subset and set $\Assign{a_i}{M_k} = \min(i,k)$ because $i \notin \{1, \dots, k\}$ when $i > k$. (For finite subsets $\emptyset$ or $\{!F\}$ no largest $k$ exists, and for $i > k$ setting $\Assign{a_i}{M_k} = i$ assigns values outside $\Domain{M_k} = \{1, \dots, k\}$.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L64)

**Attribution**  
es, ta, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 742 · ES-FORM-12-18, F9-EN-M22-013 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/frame-definability/first-order-definability.tex#L63)

## OLP-5d087f7683b

**Reported** · mathematics

content/normal-modal-logic/frame-definability/introduction.tex · line 27

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
take the model with a single world~$w$, not accessible from itself, but with $w \in V(p)$. By picking the truth value of $p$ suitably, we can make $\Box !A \lif !A$ true in a model that is not reflexive.
~~~~

**Correction or proposal**

~~~~text
Replace `$\Box !A \lif !A$` with `$\Box p \lif p$` on L30.
~~~~

**Evidence**

~~~~text
Writes the schema `$\Box !A \lif !A$` instead of the specific formula `$\Box p \lif p$` in the conclusion of the one-world irreflexive example. (In the 1-world irreflexive model ($W=\{w\}, R=\emptyset, V(p)=\{w\}$), taking $!A = \lnot p$ (or $\lfalse$) yields $\mSat{M}{\Box \lnot p}[w]$ (vacuously) and $\mSat/{M}{\lnot p}[w]$, falsifying $\Box !A \lif !A$; the example only satisfies `$\Box p \lif p$`.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L30)

**Attribution**  
bn, es, ta, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 743 · BN-SRC-689, ES-FORM-12-19, F9-EN-M22-014 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/frame-definability/introduction.tex#L27)

## OLP-32766d131f6

**Reported** · mathematics

content/normal-modal-logic/frame-definability/properties-accessibility.tex · line 104

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{prop}\ollabel{prop:reflexive}   Let $\mModel{M} = \tuple{W, R, V}$ be a model such that $W = \{u, v   \}$, where worlds $u$ and $v$ are related by $R$: i.e., both $Ruv$   and $Rvu$.  Suppose that for all $p$: $u \in V(p) \Leftrightarrow v   \in V(p)$. Then:
~~~~

**Correction or proposal**

~~~~text
Specify two distinct worlds and exactly the two cross-world accessibility edges.
~~~~

**Evidence**

~~~~text
The stated model permits loops although the subsequent argument calls it irreflexive.
~~~~

**Scope**  
Review-time pull request reference yes (#480 L106)

**Attribution**  
ta, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 746 · F9-EN-M22-016 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/frame-definability/properties-accessibility.tex#L104)

## OLP-23a6bee0206

**Reported** · mathematics

content/normal-modal-logic/frame-definability/properties-accessibility.tex · line 88

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
let $W = \{w\}$ and $V(p) = \emptyset$. Then $R$ is not reflexive, but $\mSat{M}{\Box p}[w]$ and $\mSat/{M}{p}[w]$. But here we have just a single instance of \Ax{T} that fails in~$\mModel{M}$; other instances, e.g., $\Box \lnot p \lif \lnot p$ are true. It is harder to give examples where \emph{every substitution instance} of~\Ax{T} is true in~$\mModel{M}$ and $\mModel{M}$ is not reflexive. But there are such models, too: \begin{prop}\ollabel{prop:reflexive} Let $\mModel{M} = \tuple{W, R, V}$ be a model such that $W = \{u, v \}$, where worlds $u$ and $v$ are related by $R$: i.e., both $Ruv$ and $Rvu$.
~~~~

**Correction or proposal**

~~~~text
State `$R = \emptyset$` in the 1-world example and `$R = \{\tuple{u,v}, \tuple{v,u}\}$` (with distinct $u,v$) in `prop:reflexive`.
~~~~

**Evidence**

~~~~text
ERRATA_APPLIED record for the same missing relation specifications ($R = \emptyset$ on $\{w\}$ and $R = \{\tuple{u,v}, \tuple{v,u}\}$ with $u \neq v$ on $\{u,v\}$). (Verified properties-accessibility.tex at a699128f (L95-96, L105-107, L114-115): both examples still leave $R$ underdetermined, failing to guarantee non-reflexivity/irreflexivity.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L95)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 744 · EFR-211, FR-B-128 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/frame-definability/properties-accessibility.tex#L88)

## OLP-98601ec68b4

**Reported** · mathematics

content/normal-modal-logic/frame-definability/properties-accessibility.tex · line 95

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
let $W = \{w\}$ and $V(p) = \emptyset$. Then $R$ is not reflexive, but $\mSat{M}{\Box p}[w]$ and $\mSat/{M}{p}[w]$. But here we have just a single instance of \Ax{T} that fails in~$\mModel{M}$; other instances, e.g., $\Box \lnot p \lif \lnot p$ are true. It is harder to give examples where \emph{every substitution instance} of~\Ax{T} is true in~$\mModel{M}$ and $\mModel{M}$ is not reflexive. But there are such models, too: \begin{prop}\ollabel{prop:reflexive} Let $\mModel{M} = \tuple{W, R, V}$ be a model such that $W = \{u, v \}$, where worlds $u$ and $v$ are related by $R$: i.e., both $Ruv$ and $Rvu$. Suppose that for all $p$: $u \in V(p) \Leftrightarrow v \in V(p)$. Then: \begin{enumerate} \item For all $!A$: $\mSat{M}{!A}[u]$ if and only if $\mSat{M}{!A}[v]$ (use induction on $!A$). \item Every instance of~\Ax{T} is true in $\mModel{M}$. \end{enumerate} Since $\mModel{M}$ is not reflexive (it is, in fact, \emph{irreflexive}), the converse of \olref{thm:soundschemas} fails in the case of \Ax{T} (similar arguments can be given for some---though not all---the other schemas mentioned in \olref{thm:soundschemas}).
~~~~

**Correction or proposal**

~~~~text
Specify `$R = \emptyset$` on L95 and `$u \neq v$`, `$R = \{\tuple{u,v}, \tuple{v,u}\}$` (neither $Ruu$ nor $Rvv$) in `prop:reflexive` (L105-107).
~~~~

**Evidence**

~~~~text
Omits specifying $R = \emptyset$ in the 1-world example (L95-96), and in `prop:reflexive` (L105-107) only states `$Ruv$ and $Rvu$` without stating $u \neq v$ and forbidding self-loops (`$R = \{\tuple{u,v}, \tuple{v,u}\}$`), despite claiming $\mModel{M}$ is irreflexive on L114-115. (On $W=\{w\}$, leaving $R$ unspecified allows $R=\{\tuple{w,w}\}$ (which is reflexive and falsifies $\mSat{M}{\Box p}[w]$); on $W=\{u,v\}$, `$Ruv$ and $Rvu$` alone allows $R = W \times W$ (reflexive), contradicting `irreflexive` on L115.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L95)

**Attribution**  
bn, ta, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 745 · BN-SRC-690, F9-EN-M22-015 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/frame-definability/properties-accessibility.tex#L95)

## OLP-1f446e71d09

**Reported** · mathematics

content/normal-modal-logic/frame-definability/second-order-definability.tex · line 101

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
in the second-order language with a single two-place !!{predicate}~$P$ and quantifiers only over monadic set variables
~~~~

**Correction or proposal**

~~~~text
Replace 'quantifiers only over monadic set variables' with 'second-order quantifiers only over monadic set variables'.
~~~~

**Evidence**

~~~~text
Spanish specified 'second-order quantifiers only over monadic set variables', because 'quantifiers only over monadic set variables' literally excludes individual quantifiers. (Monadic second-order sentences like $!A'$ on line 79 and the reflexivity formula on line 124 also use first-order individual quantifiers $\lforall[x]$ and $\lforall[y]$.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L102)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 752 · ES-FORM-12-22 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/frame-definability/second-order-definability.tex#L101)

## OLP-6852227d4fb

**Reported** · notation

content/normal-modal-logic/frame-definability/second-order-definability.tex · line 129

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
the remainder must hold for any $x \in W$ and set~$X \subseteq W$, e.g., the set $\Setabs{z}{Rxz}$ where $R = \Assign{Q}{M}$. So, for any~$s$ with $s(x) \in W$ and $s(X) = \Setabs{z}{Rxz}$
~~~~

**Correction or proposal**

~~~~text
Use a domain element $w \in W$ (with $s(x) = w$ and $s(X) = \Setabs{z}{Rwz}$) instead of $x \in W$ and $\Setabs{z}{Rxz}$.
~~~~

**Evidence**

~~~~text
Spanish introduced a world $w \in W$ with $s(x) = w$ and $s(X) = \Setabs{z}{Rwz}$ because English conflates the syntactic variable $x$ with a domain element in $x \in W$ and $\Setabs{z}{Rxz}$. ($x$ is a syntactic object-language variable rather than the element $s(x) \in W$ needed in the set $\Setabs{z}{Rs(x)z}$.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L133)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 753 · ES-FORM-12-23 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/frame-definability/second-order-definability.tex#L129)

## OLP-046a2543ef3

**Reported** · notation

content/normal-modal-logic/frame-definability/second-order-definability.tex · line 132

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
So, for any~$s$ with $s(x) \in W$ and $s(X) = \Setabs{z}{Rxz}$ we have $\Sat{M}{\lforall[y][(\Atom{Q}{x,y} \lif \Atom{X}{y})] \lif \Atom{X}{x}}$.
~~~~

**Correction or proposal**

~~~~text
Append `[s]` inside `\Sat`: `$\Sat{M}{\lforall[y][(\Atom{Q}{x,y} \lif \Atom{X}{y})] \lif \Atom{X}{x}}[s]$`.
~~~~

**Evidence**

~~~~text
Omits the variable assignment `[s]` on the open-formula satisfaction claim `$\Sat{M}{\lforall[y][(\Atom{Q}{x,y} \lif \Atom{X}{y})] \lif \Atom{X}{x}}$`. (Variables `x` and `X` are free in the formula, `s` was just introduced on L132, and the very next sentence (L135-136) writes `[s]`; upstream L133-134 at a699128f still omits `[s]`.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L133)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 754 · BN-SRC-348, EFR-212, FR-B-129 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/frame-definability/second-order-definability.tex#L132)

## OLP-023ad463fd1

**Reported** · mathematics

content/normal-modal-logic/frame-definability/second-order-definability.tex · line 26

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The \emph{standard translation}~$\ST_x(!A)$ is inductively defined as follows:
~~~~

**Correction or proposal**

~~~~text
Specify in the $\Box$ and $\Diamond$ clauses that $y$ is a fresh variable distinct from $x$.
~~~~

**Evidence**

~~~~text
Spanish added that each modal clause chooses a fresh bound variable distinct from the subscript variable, because the $\Box$ and $\Diamond$ clauses hardcode $y$ without freshness. (For nested modalities such as $\Box\Box p$, applying the clause to $\ST_y(\Box p)$ reuses $y$ as both free and bound variable unless $y$ is chosen fresh.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L27)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 747 · ES-FORM-12-20 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/frame-definability/second-order-definability.tex#L26)

## OLP-d25f724b1a7

**Reported** · mathematics

content/normal-modal-logic/frame-definability/second-order-definability.tex · line 30

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\tagitem{prvTrue}{\indcase{!A}{\lfalse}{$\ST_x(\indfrm) = \ltrue$.}}{}
~~~~

**Correction or proposal**

~~~~text
Change `\indcase{!A}{\lfalse}` on L30 to `\indcase{!A}{\ltrue}`.
~~~~

**Evidence**

~~~~text
The `prvTrue` inductive clause writes `\indcase{!A}{\lfalse}` instead of `\indcase{!A}{\ltrue}`. (Upstream second-order-definability.tex at a699128f (L29-30) has `\indcase{!A}{\lfalse}` in both `prvFalse` (L29) and `prvTrue` (L30), so L30 wrongly defines $\ST_x(\lfalse) = \ltrue$.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L30)

**Attribution**  
bn, es, ta, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 748 · BN-SRC-346, EFR-213, FR-B-130, F9-EN-T002-MOD-TRUE-INDUCTION-CASE · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/frame-definability/second-order-definability.tex#L30)

## OLP-730b1e24e28

**Reported** · mathematics

content/normal-modal-logic/frame-definability/second-order-definability.tex · line 40

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\tagitem{prvBox}{\indcase{!A}{\Box !B}{$\ST_x(\indfrm) = \lforall[y][(\Atom{Q}{x,y} \lif \ST_y(!B))]$.}}{} \tagitem{prvDiamond}{\indcase{!A}{\Diamond !B}{$\ST_x(\indfrm) = \lexists[y][(\Atom{Q}{x,y} \land \ST_y(!B))]$.}}{}
~~~~

**Correction or proposal**

~~~~text
Specify that `$y$` is a fresh variable (not equal to `$x$` and not previously bound/occurring in the translation).
~~~~

**Evidence**

~~~~text
The recursive `\Box` and `\Diamond` clauses of the standard translation do not require `$y$` to be a fresh variable distinct from `$x$` (and free variables), causing variable capture on nested modalities. (Applying L41-42 literally to $\ST_x(\Box\Box p)$ yields $\lforall[y][(\Atom{Q}{x,y} \lif \ST_y(\Box p))]$, and expanding $\ST_y(\Box p)$ with the same fixed variable $y$ produces $\lforall[y][(\Atom{Q}{y,y} \lif \Atom{P}{y})]$, collapsing accessibility into reflexivity.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L27)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 749 · BN-SRC-691 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/frame-definability/second-order-definability.tex#L40)

## OLP-f6cf6f2736b

**Reported** · mathematics

content/normal-modal-logic/frame-definability/second-order-definability.tex · line 87

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
$\Sat{F'}{!A'}$ iff for every !!{structure}~$\mModel{M'}$ where $\Assign{P_i}{M'} \subseteq W$ for $i = 1$, \dots,~$n$, and for every $s$ with $s(x) \in W$, $\Sat{M'}{\ST_x(!A)}[s]$. By \olref{prop:st}, that is the case iff for all models~$\mModel{M}$ based on~$\mModel{F}$ and every world~$w \in W$, $\mSat{M}{!A}[w]$, i.e., $\mModel{F} \Entails !A$. \end{proof} \begin{defn} A class~$\mClass{F}$ of frames is \emph{second-order definable} if there is !!a{sentence}~$!A$ in the second-order language with a single two-place !!{predicate}~$P$ and quantifiers only over monadic set variables such that $\mModel{F} = \tuple{W, R} \in \mClass{F}$ iff $\Sat{M}{!A}$ in the !!{structure}~$\Struct{M}$ with $\Domain{M} = W$ and $\Assign{P}{M} = R$. \end{defn}
~~~~

**Correction or proposal**

~~~~text
Specify that $\Struct{M'}$ expands $\Struct{F'}$ (fixing $\Domain{M'}=W$ and $\Assign{Q}{M'}=R$) on L91, and write `*second-order* quantifiers only over monadic set variables` (allowing first-order quantifiers) on L102.
~~~~

**Evidence**

~~~~text
In the proof (L91-92), omits that $\Domain{M'} = W$ and $\Assign{Q}{M'} = R$ are held fixed; in the definition of second-order definability (L101-103), writes `quantifiers only over monadic set variables`, which literally excludes first-order individual quantifiers (even though L124 uses $\lforall[x]$ and $\lforall[y]$). (Without first-order individual quantifiers, a language with only a binary predicate $P$ and monadic set variables cannot form the reflexivity sentence $\lforall[X]\lforall[x](\lforall[y](Q(x,y) \lif X(y)) \lif X(x))$ on L124; and on L91 arbitrary structures with $\Assign{P_i}{M'} \subseteq W$ could alter $\Assign{Q}{M'}$ or $\Domain{M'}$.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L91)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 750 · BN-SRC-692 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/frame-definability/second-order-definability.tex#L87)

## OLP-4806309d63a

**Reported** · notation

content/normal-modal-logic/frame-definability/second-order-definability.tex · line 91

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
$\Sat{F'}{!A'}$ iff for every !!{structure}~$\mModel{M'}$ where $\Assign{P_i}{M'} \subseteq W$
~~~~

**Correction or proposal**

~~~~text
Replace `\mModel{M'}` on L91 with `\Struct{M'}`.
~~~~

**Evidence**

~~~~text
Uses modal-model macro `\mModel{M'}` instead of first-order structure macro `\Struct{M'}` for the first-order structure $M'$. (In `prop:st` (L61) and the preceding proposition (L75), first-order structures use `\Struct{M'}` and `\Struct{F'}` (whereas modal models use `\mModel{M}` on L94); upstream L91 at a699128f still writes `\mModel{M'}`.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L91)

**Attribution**  
bn, es, ta, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 751 · EFR-214, FR-B-131, ES-FORM-12-21, F9-EN-M22-017 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/frame-definability/second-order-definability.tex#L91)

## OLP-5a7fe5271b4

**Reported** · mathematics

content/normal-modal-logic/sequent-calculus/introduction.tex · line 40

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Not every modal logic has such a sequent calculus. Even $\Log{S5}$, which is semantically simple (it can be defined without using accessibility relations at all) is not known to have a sequent calculus that results from~$\Log{LK}$ which is complete without the rule~\Cut. However, it has a cut-free complete \emph{hypersequent} calculus.
~~~~

**Correction or proposal**

~~~~text
State that the sequent calculus obtained below from $\Log{LK}$ is not complete for $\Log{S5}$ without \Cut{}, and that cut-free sequent calculi for $\Log{S5}$ require additional rules or devices.
~~~~

**Evidence**

~~~~text
States $\Log{S5}$ is 'not known to have a sequent calculus that results from $\Log{LK}$ which is complete without the rule \Cut', conflating the known cut-free incompleteness of this chapter's calculus with cut-free sequent calculi using extra rules or devices. (Cut-free incompleteness of the standard $\Log{LK}$-based $\Log{S5}$ calculus is a known fact (as noted in more-rules.tex), whereas cut-free sequent calculi for $\Log{S5}$ with additional devices exist.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L46)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 755 · FR-B-132, TR-CARRIED-FR-B-132 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/sequent-calculus/introduction.tex#L40)

## OLP-01b02769c87

**Reported** · mathematics

content/normal-modal-logic/sequent-calculus/introduction.tex · line 44

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Even $\Log{S5}$, which is semantically simple (it can be defined without using accessibility relations at all) is not known to have a sequent calculus that results from~$\Log{LK}$ which is complete without the rule~\Cut.
~~~~

**Correction or proposal**

~~~~text
Restrict the claim to the standard modal rules of this chapter (or note that cut-free standard sequent calculi for `\Log{S5}` require additional rules/devices beyond the simple modal rules presented here).
~~~~

**Evidence**

~~~~text
Claims unconditionally that `\Log{S5}` is not known to have a cut-free complete standard sequent calculus extending `\Log{LK}`, whereas cut-free standard sequent calculi for `\Log{S5}` with additional rules (e.g., Indrzejczak 2016) have been published. (A. Indrzejczak (2016, Bulletin of the Section of Logic 45(2), 125-140) gives a cut-free complete standard sequent calculus for S5 extending LK with normal-form rules, so the unqualified `is not known to have` at a699128f (L46-48) is overbroad/outdated.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L46)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 756 · BN-SRC-737, EFR-216, TR-CARRIED-BN-SRC-737 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/sequent-calculus/introduction.tex#L44)

## OLP-bad52b47e09

**Reported** · mathematics

content/normal-modal-logic/sequent-calculus/more-rules.tex · line 173

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
$\Log{T} = \Log{KT}$ & reflexive & $\Box$, \iftag{prvBox}{T$\Box$}{}% \iftag{notprvBox,notprvDiamond}{}{, }% \iftag{prvDiamond}{T$\Diamond$}{}
~~~~

**Correction or proposal**

~~~~text
Replace hardcoded `$\Box$` in all six rows of `tab:logics-rules` (L174, 179, 183, 188, 197, 206) with `\iftag{prvBox}{$\Box$}{}\iftag{notprvBox,notprvDiamond}{}{, }\iftag{prvDiamond}{$\Diamond$}{}`.
~~~~

**Evidence**

~~~~text
All six rows of `tab:logics-rules` hardcode only `$\Box$` as the basic modal rule, omitting `$\Diamond$` when `prvDiamond` is active and wrongly listing `$\Box$` when only `prvDiamond` is primitive. (In `sequent-calculus/introduction.tex` (L19-39), `\Log{K}` has both `$\Box$` and `$\Diamond$` when both are primitive, and only `$\Diamond$` when only `$\Diamond$` is primitive; hardcoding `$\Box$` breaks both configurations in `tab:logics-rules`.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L174)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 757 · BN-SRC-740, EFR-217, FR-B-133, TR-CARRIED-BN-SRC-740 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/sequent-calculus/more-rules.tex#L173)

## OLP-12e9aba173f

**Reported** · mathematics

content/normal-modal-logic/sequent-calculus/more-rules.tex · line 174

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Logic & $R$ is \dots & Rules\\       \hline       $\Log{T} = \Log{KT}$ & reflexive & $\Box$,       \iftag{prvBox}{T$\Box$}{}%       \iftag{notprvBox,notprvDiamond}{}{, }%       \iftag{prvDiamond}{T$\Diamond$}{}       \\ \hline       $\Log{D} = \Log{KD}$ & serial & $\Box$,       \iftag{prvBox}{%         \iftag{prvDiamond}{D}{D$\Box$}}{D$\Diamond$}       \\ \hline       $\Log{K4}$ & transitive & $\Box$,       \iftag{prvBox}{4$\Box$}{}%        \iftag{notprvBox,notprvDiamond}{}{, }%       \iftag{prvDiamond}{4$\Diamond$}{}       \\ \hline       $\Log{B} = \Log{KTB}$ & reflexive, & $\Box$,       \iftag{prvBox}{T$\Box$}{}%       \iftag{notprvBox,notprvDiamond}{}{, }%       \iftag{prvDiamond}{T$\Diamond$}{}\\       & symmetric &       \iftag{prvBox}{B$\Box$}{}%       \iftag{notprvBox,notprvDiamond}{}{, }%       \iftag{prvDiamond}{B$\Diamond$}{}       \\ \hline       $\Log{S4} = \Log{KT4}$ & reflexive, & $\Box$,       \iftag{prvBox}{T$\Box$}{}%       \iftag{notprvBox,notprvDiamond}{}{, }%       \iftag{prvDiamond}{T$\Diamond$}{}\\       & transitive &       \iftag{prvBox}{4$\Box$}{}%       \iftag{notprvBox,notprvDiamond}{}{, }%       \iftag{prvDiamond}{4$\Diamond$}{}       \\ \hline       $\Log{S5} = \Log{KT5}$ & reflexive, & $\Box$,       \iftag{prvBox}{T$\Box$}{}%       \iftag{notprvBox,notprvDiamond}{}{, }%       \iftag{prvDiamond}{T$\Diamond$}{}\\       & transitive, &       \iftag{prvBox}{5$\Box$}{}%       \iftag{notprvBox,notprvDiamond}{}{, }%       \iftag{prvDiamond}{5$\Diamond$}{}\\       &  euclidean &       \\ \hline
~~~~

**Correction or proposal**

~~~~text
Select the appropriate primitive base rule or rules in each cell consistently with the feature configuration.
~~~~

**Evidence**

~~~~text
All six base-rule cells list only the box rule although this source also selects a diamond-only calculus and supplies tagged additional-rule cells.
~~~~

**Scope**  
Review-time pull request reference yes (#480 L174)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 758 · F8-EN-FIDELITY-CM2-021, TR-CARRIED-F8-EN-FIDELITY-CM2-021 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/sequent-calculus/more-rules.tex#L174)

## OLP-b96c2b23baf

**Reported** · mathematics

content/normal-modal-logic/sequent-calculus/more-rules.tex · line 264

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\Axiom$\Box\lnot!A \fCenter \Box\lnot!A$     \RightLabel{\RightR{\lnot}}     \UnaryInf$\fCenter \Box\lnot!A, \lnot\Box\lnot!A$     \RightLabel{5$\Box$}     \UnaryInf$ \fCenter \Box\lnot!A, \Box\lnot\Box\lnot!A$     \RightLabel{\LeftR{\lnot}}     \UnaryInf$\lnot\Box\lnot!A \fCenter \Box\lnot\Box\lnot!A$     \RightLabel{\RightR{\lif}}     \UnaryInf$\fCenter \lnot\Box\lnot!A \lif \Box\lnot\Box\lnot!A$
~~~~

**Correction or proposal**

~~~~text
Insert the explicit right exchange before that left-negation step.
~~~~

**Evidence**

~~~~text
The box-only axiom5 proof applies left negation to a succedent formula that is not in its required edge position under the displayed ordered sequent convention.
~~~~

**Scope**  
Review-time pull request reference yes (#480 L269)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 759 · F8-EN-FIDELITY-CM2-022, TR-CARRIED-F8-EN-FIDELITY-CM2-022 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/sequent-calculus/more-rules.tex#L264)

## OLP-880fabf131f

**Reported** · mathematics

content/normal-modal-logic/sequent-calculus/more-rules.tex · line 267

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\RightLabel{5$\Box$} \UnaryInf$ \fCenter \Box\lnot!A, \Box\lnot\Box\lnot!A$ \RightLabel{\LeftR{\lnot}} \UnaryInf$\lnot\Box\lnot!A \fCenter \Box\lnot\Box\lnot!A$
~~~~

**Correction or proposal**

~~~~text
Insert '\RightLabel{\RightR{\Exchange}}' and '\UnaryInf$ \fCenter \Box\lnot\Box\lnot!A, \Box\lnot!A$' before \LeftR{\lnot}.
~~~~

**Evidence**

~~~~text
Spanish inserted a \RightR{\Exchange} step before \LeftR{\lnot} in the only-$\Box$ derivation of \Ax{5}. (In OLP's \Log{LK}, \LeftR{\lnot} acts on the rightmost formula of the succedent, whereas $\Box\lnot!A$ sits on the left.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L269)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 760 · ES-FORM-12-24, TR-CARRIED-ES-FORM-12-24 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/sequent-calculus/more-rules.tex#L267)

## OLP-c5560248355

**Reported** · mathematics

content/normal-modal-logic/sequent-calculus/more-rules.tex · line 293

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The sequent calculus for \Log{S5} is not complete without the \Cut{} rule; e.g., \iftag{prvBox}{$\Diamond\Box !A \lif !A$}{$!A \lif \Box\Diamond !A$}, which is valid in~$\Log{S5}$, has no proof without~\Cut.
~~~~

**Correction or proposal**

~~~~text
Use a propositional variable `$p$` (e.g., `$\Diamond\Box p \lif p$` / `$p \lif \Box\Diamond p$`) or restrict `$!A$` to an atomic formula when stating that it has no proof without `\Cut`.
~~~~

**Evidence**

~~~~text
Claims that for arbitrary formula metavariable `$!A$`, `$\Diamond\Box !A \lif !A$` (or `$!A \lif \Box\Diamond !A$`) has no cut-free proof (Bengali had silently added `suppose $!A$ is a propositional variable`). (If `$!A$` is a tautology such as $p \lor \lnot p$, then `$\fCenter !A$` is provable in `\Log{LK}`, left-weakening gives `$\Diamond\Box !A \fCenter !A$`, and `\RightR{\lif}` gives a cut-free proof of `$\fCenter \Diamond\Box !A \lif !A$` (similarly $!A = p \land \lnot p$ gives a cut-free proof of `$!A \lif \Box\Diamond !A$`).)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L297)

**Attribution**  
bn, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 761 · unmarked-more-rules-2, F8-EN-FIDELITY-CM2-023, TR-CARRIED-unmarked-more-rules-2 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/sequent-calculus/more-rules.tex#L293)

## OLP-204007af095

**Reported** · mathematics

content/normal-modal-logic/sequent-calculus/more-rules.tex · line 319

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\Axiom$!A \fCenter !A$ \RightLabel{T$\Box$} \UnaryInf$\Box!A \fCenter !A$ \RightLabel{\Cut} \BinaryInf$ \fCenter \Box\lnot\Box!A, !A$ \RightLabel{\LeftR{\lnot}} \UnaryInf$\lnot\Box\lnot\Box!A \fCenter !A$ \RightLabel{\RightR{\lif}} \UnaryInf$\fCenter \lnot\Box\lnot\Box!A \lif !A$
~~~~

**Correction or proposal**

~~~~text
Insert the explicit right exchange between the Cut conclusion and left negation.
~~~~

**Evidence**

~~~~text
The box-only Cut proof likewise applies left negation before moving its target formula to the required last succedent position.
~~~~

**Scope**  
Review-time pull request reference yes (#480 L324)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 762 · F8-EN-FIDELITY-CM2-024, TR-CARRIED-F8-EN-FIDELITY-CM2-024 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/sequent-calculus/more-rules.tex#L319)

## OLP-9ebe8d8f736

**Reported** · mathematics

content/normal-modal-logic/sequent-calculus/more-rules.tex · line 322

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\RightLabel{\Cut} \BinaryInf$ \fCenter \Box\lnot\Box!A, !A$ \RightLabel{\LeftR{\lnot}} \UnaryInf$\lnot\Box\lnot\Box!A \fCenter !A$
~~~~

**Correction or proposal**

~~~~text
Insert '\RightLabel{\RightR{\Exchange}}' and '\UnaryInf$ \fCenter !A, \Box\lnot\Box!A$' before \LeftR{\lnot}.
~~~~

**Evidence**

~~~~text
Spanish inserted a \RightR{\Exchange} step before \LeftR{\lnot} in the only-$\Box$ \Cut{} derivation. (In OLP's \Log{LK}, \LeftR{\lnot} acts on the rightmost formula of the succedent, whereas $\Box\lnot\Box!A$ is the leftmost formula.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L324)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 763 · ES-FORM-12-25, TR-CARRIED-ES-FORM-12-25 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/sequent-calculus/more-rules.tex#L322)

## OLP-cd60b535f87

**Reported** · mathematics

content/normal-modal-logic/sequent-calculus/more-rules.tex · line 328

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\Axiom$!A \fCenter !A$ \RightLabel{T$\Diamond$} \UnaryInf$!A \fCenter \Diamond!A$ \Axiom$\Diamond !A \fCenter \Diamond!A$ \RightLabel{\LeftR{\lnot}} \UnaryInf$\lnot\Diamond!A , \Diamond!A \fCenter$ \RightLabel{5$\Diamond$} \UnaryInf$\Diamond\lnot\Diamond!A , \Diamond!A\fCenter$ \RightLabel{\RightR{\Exchange}} \UnaryInf$\Diamond!A, \Diamond\lnot\Diamond!A\fCenter $ \RightLabel{\Cut} \BinaryInf$\Diamond\lnot\Diamond!A, !A\fCenter $ \RightLabel{\RightR{\lnot}} \UnaryInf$!A \fCenter \lnot\Diamond\lnot\Diamond!A$ \RightLabel{\RightR{\lif}} \UnaryInf$\fCenter !A \lif \lnot\Diamond\lnot\Diamond!A$
~~~~

**Correction or proposal**

~~~~text
State the Cut conclusion in premise-concatenation order and display the subsequent left exchange before right negation.
~~~~

**Evidence**

~~~~text
The diamond-only Cut conclusion reverses the concatenated antecedent order of its two premises and then proceeds directly to right negation.
~~~~

**Scope**  
Review-time pull request reference yes (#480 L339)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 764 · F8-EN-FIDELITY-CM2-026, TR-CARRIED-F8-EN-FIDELITY-CM2-026 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/sequent-calculus/more-rules.tex#L328)

## OLP-91ab4a3a86c

**Reported** · notation

content/normal-modal-logic/sequent-calculus/more-rules.tex · line 331

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\Axiom$\Diamond !A \fCenter \Diamond!A$ \RightLabel{\LeftR{\lnot}} \UnaryInf$\lnot\Diamond!A , \Diamond!A \fCenter$ \RightLabel{5$\Diamond$} \UnaryInf$\Diamond\lnot\Diamond!A , \Diamond!A\fCenter$ \RightLabel{\RightR{\Exchange}} \UnaryInf$\Diamond!A, \Diamond\lnot\Diamond!A\fCenter $
~~~~

**Correction or proposal**

~~~~text
Use the left-exchange label at that permutation.
~~~~

**Evidence**

~~~~text
The diamond-only proof labels an antecedent permutation as right exchange.
~~~~

**Scope**  
Review-time pull request reference yes (#480 L339)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 765 · F8-EN-FIDELITY-CM2-025, TR-CARRIED-F8-EN-FIDELITY-CM2-025 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/sequent-calculus/more-rules.tex#L331)

## OLP-dc144664f9b

**Reported** · notation

content/normal-modal-logic/sequent-calculus/more-rules.tex · line 338

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\UnaryInf$\Diamond\lnot\Diamond!A , \Diamond!A\fCenter$ \RightLabel{\RightR{\Exchange}} \UnaryInf$\Diamond!A, \Diamond\lnot\Diamond!A\fCenter $
~~~~

**Correction or proposal**

~~~~text
Replace `\RightLabel{\RightR{\Exchange}}` on L339 with `\RightLabel{\LeftR{\Exchange}}`.
~~~~

**Evidence**

~~~~text
In the Diamond-only `\Cut` derivation for `\Log{S5}`, labels the exchange of two antecedent formulas on the left of `\fCenter` as `\RightR{\Exchange}` (right exchange) instead of `\LeftR{\Exchange}` (left exchange). (Both premise `$\Diamond\lnot\Diamond!A , \Diamond!A \fCenter$` and conclusion `$\Diamond!A, \Diamond\lnot\Diamond!A \fCenter$` have empty right-hand sides and swap the two formulas on the left, so the rule applied is left exchange (`\LeftR{\Exchange}`).)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L339)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 766 · BN-SRC-739, EFR-219, FR-B-134, TR-CARRIED-BN-SRC-739 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/sequent-calculus/more-rules.tex#L338)

## OLP-efb866eb230

**Reported** · mathematics

content/normal-modal-logic/sequent-calculus/more-rules.tex · line 341

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\RightLabel{\Cut} \BinaryInf$\Diamond\lnot\Diamond!A, !A\fCenter $ \RightLabel{\RightR{\lnot}} \UnaryInf$!A \fCenter \lnot\Diamond\lnot\Diamond!A$
~~~~

**Correction or proposal**

~~~~text
Write \BinaryInf$!A, \Diamond\lnot\Diamond!A\fCenter $ from \Cut{} and apply \LeftR{\Exchange} to derive $\Diamond\lnot\Diamond!A, !A\fCenter $.
~~~~

**Evidence**

~~~~text
Spanish split the \Cut{} conclusion into \BinaryInf$!A, \Diamond\lnot\Diamond!A\fCenter $ followed by \LeftR{\Exchange} to obtain $\Diamond\lnot\Diamond!A, !A \fCenter$. (Cutting $!A \fCenter \Diamond!A$ with $\Diamond!A, \Diamond\lnot\Diamond!A \fCenter$ yields $!A, \Diamond\lnot\Diamond!A \fCenter$ in that order, needing \LeftR{\Exchange} before \RightR{\lnot}.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L340)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 767 · ES-FORM-12-26, TR-CARRIED-ES-FORM-12-26 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/sequent-calculus/more-rules.tex#L341)

## OLP-62aced33626

**Reported** · notation

content/normal-modal-logic/sequent-calculus/proofs-in-K.tex · line 101

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\UnaryInf$\fCenter \Box !A, \Diamond\lnot !A$ \RightLabel{\RightR{\lnot}} \UnaryInf$\lnot\Diamond\lnot !A \fCenter \Box !A$
~~~~

**Correction or proposal**

~~~~text
Replace `\RightLabel{\RightR{\lnot}}` on L102 with `\RightLabel{\LeftR{\lnot}}`.
~~~~

**Evidence**

~~~~text
In the second branch of the `\Dual` derivation, labels the inference from `$\fCenter \Box !A, \Diamond\lnot !A$` to `$\lnot\Diamond\lnot !A \fCenter \Box !A$` as `\RightR{\lnot}` instead of `\LeftR{\lnot}`. (The rule moves `$\Diamond\lnot !A$` from the right to `$\lnot\Diamond\lnot !A$` on the LEFT of `\fCenter`, which is Left Negation (`\LeftR{\lnot}`); upstream L102 at a699128f still writes `\RightR{\lnot}`.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L102)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 769 · BN-SRC-738, TR-CARRIED-BN-SRC-738 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/sequent-calculus/proofs-in-K.tex#L101)

## OLP-5b06245c623

**Reported** · notation

content/normal-modal-logic/sequent-calculus/proofs-in-K.tex · line 106

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\RightLabel{\RightR{\land}} \BinaryInf$\fCenter \Box !A \liff \lnot\Diamond\lnot !A$
~~~~

**Correction or proposal**

~~~~text
Note that $\liff$ is treated as an abbreviation for the conjunction of both conditionals (or guard the final inference rule on prvIff).
~~~~

**Evidence**

~~~~text
Spanish added a prose note explaining that $\liff$ abbreviates the conjunction of both conditionals, because the proof concludes $\liff$ using \RightR{\land}. (When $\liff$ is primitive (prvIff), \RightR{\land} does not introduce $\liff$.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L82)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 770 · ES-FORM-12-27, TR-CARRIED-ES-FORM-12-27 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/sequent-calculus/proofs-in-K.tex#L106)

## OLP-b9a0da45f37

**Reported** · notation

content/normal-modal-logic/sequent-calculus/proofs-in-K.tex · line 84

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\Axiom$!A \fCenter !A$ \RightLabel{\RightR{\lnot}} \UnaryInf$\lnot !A, !A \fCenter $
~~~~

**Correction or proposal**

~~~~text
Replace `\RightLabel{\RightR{\lnot}}` on L85 with `\RightLabel{\LeftR{\lnot}}`.
~~~~

**Evidence**

~~~~text
In the first branch of the `\Dual` derivation, labels the inference from `$!A \fCenter !A$` to `$\lnot !A, !A \fCenter$` as `\RightR{\lnot}` instead of `\LeftR{\lnot}`. (The rule introduces `$\lnot !A$` on the LEFT of `\fCenter` from `$!A$` on the right, which is Left Negation (`\LeftR{\lnot}`); upstream L85 at a699128f still writes `\RightR{\lnot}`.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L83)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 768 · BN-SRC-389, EFR-221, FR-B-135, TR-CARRIED-BN-SRC-389 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/sequent-calculus/proofs-in-K.tex#L84)

## OLP-4a370148ee9

**Reported** · notation

content/normal-modal-logic/syntax-and-semantics/entailment.tex · line 68

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The model $\mModel{M'} = \{W', R', V'\}$ with $W' = \{w\}$, $R' = \emptyset$, and $V'(p) = \emptyset$ is also a counterexample:
~~~~

**Correction or proposal**

~~~~text
Replace $\mModel{M'} = \{W', R', V'\}$ with $\mModel{M'} = \tuple{W', R', V'}$.
~~~~

**Evidence**

~~~~text
Writes the relational model triple M' using unordered set braces \{W', R', V'\} instead of ordered tuple brackets \tuple{W', R', V'}. (Relational models are defined in relational-models.tex (and lines 24, 34, 46 of entailment.tex) as ordered triples \tuple{W, R, V}; an unordered set cannot distinguish the three components.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L69)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 771 · BN-SRC-340, EFR-223, FR-B-136 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/syntax-and-semantics/entailment.tex#L68)

## OLP-13f6da3a0b4

**Reported** · mathematics

content/normal-modal-logic/syntax-and-semantics/introduction.tex · line 50

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The major breakthrough in modal semantics came with Saul Kripke's article ``A Completeness Theorem in Modal Logic'' (JSL 1959). Kripke based his work on Leibniz's idea that a statement is necessarily true if it is true ``at all possible worlds.'' This idea, though, suffers from the same drawbacks as Carnap's, in that the truth of statement at a world $w$ (or a state description $s$) does not depend on $w$ at all. So Kripke assumed that worlds are related by an \emph{accessibility relation} $R$, and that a statement of the form ``Necessarily $!A$'' is true at a world $w$ if and only if $!A$ is true at all worlds $w'$ \emph{accessible from} $w$.
~~~~

**Correction or proposal**

~~~~text
Restrict world-independence to necessity/modal statements (not atomic statements whose truth varies across worlds), and distinguish Kripke's 1959 S5 completeness paper from his 1963 relational semantics introducing R.
~~~~

**Evidence**

~~~~text
Overgeneralizes world-independence to arbitrary statements (rather than modal/necessity claims) and conflates Kripke's 1959 JSL paper (which used universal S5 models without R) with Kripke's 1963 papers introducing the accessibility relation R. (In Carnapian state descriptions and universal-accessibility models, an atomic sentence p can hold at w1 and fail at w2 (only modalized formulas []A/<>A are world-independent); historically, Kripke (JSL 1959) used universal models (G, K) without R, introducing R in 1963.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L60)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 772 · BN-SRC-686 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/syntax-and-semantics/introduction.tex#L50)

## OLP-806cf18de01

**Reported** · mathematics

content/normal-modal-logic/syntax-and-semantics/introduction.tex · line 61

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
This idea, though, suffers from the same drawbacks as Carnap's, in that the truth of statement at a world $w$ (or a state description $s$) does not depend on $w$ at all.
~~~~

**Correction or proposal**

~~~~text
Replace 'the truth of statement' with 'the truth of a modal statement (such as \"Necessarily $!A$\")'.
~~~~

**Evidence**

~~~~text
Spanish specified 'a statement of the form \"Necessarily $!A$\"' because the truth of non-modal statements does depend on the world $w$ (and English also drops the article 'a'). (In Carnap's state descriptions and universal possible-world semantics, atomic statements depend on $w$; only modalized statements have world-independent truth.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L60)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 773 · ES-FORM-12-28 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/syntax-and-semantics/introduction.tex#L61)

## OLP-446e0078790

**Reported** · wording

content/normal-modal-logic/syntax-and-semantics/schemas.tex · line 154

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\caption{Valid and (or?) invalid schemas.}
~~~~

**Correction or proposal**

~~~~text
Change caption to '\caption{Valid and invalid schemas.}'.
~~~~

**Evidence**

~~~~text
Leaves an unresolved authorial editorial query '(or?)' in the published table caption. (Table tab:valid-invalidSchemas has two columns titled 'Valid Schemas' and 'Invalid Schemas'; '(or?)' is an unresolved drafting note.)
~~~~

**Scope**  
Review-time pull request reference other lines (#480)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 775 · BN-SRC-339, TR-CARRIED-BN-SRC-339 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/syntax-and-semantics/schemas.tex#L154)

## OLP-b30b1b4663f

**Reported** · mathematics

content/normal-modal-logic/syntax-and-semantics/schemas.tex · line 94

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Define $\mModel{M'} = \tuple{W, R, V'}$ by $V'(p_i) = \Setabs{w}{\mSat{M}{!D_i}[w]}$.
~~~~

**Correction or proposal**

~~~~text
Also specify V'(q) = V(q) for all propositional variables q not in {p_1,...,p_n}.
~~~~

**Evidence**

~~~~text
Defines V' only on the substituted variables p_1,...,p_n, leaving V'(q) undefined for other propositional variables q. (By relational-models.tex Def. 1, V' must be a total function on all propositional variables; moreover, by substitution.tex Def. 1 clause 3, if !A contains any unsubstituted variable q, V'(q) = V(q) is needed for M,w |= !B iff M',w |= !A (cf. tautological-instances.tex line 155-156).)
~~~~

**Scope**  
Review-time pull request reference other lines (#480)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 774 · BN-SRC-688, ES-FORM-12-29, TR-CARRIED-BN-SRC-688 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/syntax-and-semantics/schemas.tex#L94)

## OLP-c4c698ea808

**Reported** · mathematics

content/normal-modal-logic/syntax-and-semantics/substitution.tex · line 13

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
An \emph{instance} of !!a{formula}~$!A$ is the result of replacing all occurrences of !!a{propositional variable} in~$!A$ by some other !!{formula}.
~~~~

**Correction or proposal**

~~~~text
State that an instance is the result of simultaneously replacing all occurrences of propositional variables in $!A$ by formulas.
~~~~

**Evidence**

~~~~text
Spanish rewrote the opening description as simultaneous replacement of each propositional variable, because replacing only a single variable does not cover simultaneous substitution. (Simultaneous substitution (such as swapping $p_1$ and $p_2$ in $p_1 \lif p_2$) cannot in general be produced by replacing a single propositional variable.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L14)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 777 · ES-FORM-12-30, TR-CARRIED-ES-FORM-12-30 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/syntax-and-semantics/substitution.tex#L13)

## OLP-828df3d2d95

**Reported** · mathematics

content/normal-modal-logic/syntax-and-semantics/substitution.tex · line 6

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
An \emph{instance} of !!a{formula}~$!A$ is the result of replacing all occurrences of !!a{propositional variable} in~$!A$ by some other !!{formula}. We will refer to instances of !!{formula}s often, both when discussing validity and when discussing !!{derivability}. It therefore is useful to define the notion precisely. \begin{defn}\ollabel{def:subst-inst}   Where $!A$ is a modal !!{formula} all of whose !!{propositional     variable}s are among $p_1$, \dots, $p_n$, and $!D_1$, \dots,   $!D_n$ are also modal !!{formula}s, we define   $\SSubst{!A}{\subst{!D_1}{p_1}, \dots, \subst{!D_n}{p_n}}$ as the   result of simultaneously substituting each $!D_i$ for $p_i$   in~$!A$. Formally, this is a definition by induction on~$!A$:
~~~~

**Correction or proposal**

~~~~text
State simultaneous replacement of one or more propositional variables by their corresponding formulas.
~~~~

**Evidence**

~~~~text
The introductory instance description replaces one propositional variable, while the following definition simultaneously replaces the listed variables. The introductory scope is narrower than that subsequent construction.
~~~~

**Scope**  
Review-time pull request reference yes (#480 L14)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 776 · F8-EN-FIDELITY-CM-001, TR-CARRIED-F8-EN-FIDELITY-CM-001 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/syntax-and-semantics/substitution.tex#L6)

## OLP-550484aa647

**Reported** · notation

content/normal-modal-logic/syntax-and-semantics/substitution.tex · line 60

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item \indcase{!A}{\Box !B}{% $\SSubst{\indfrm}{\subst{!D_1}{p_1}, \dots, \subst{!D_n}{p_n}}$ is $\Box \SSubst{!B}{\subst{!D_1}{p_1}, \dots, \subst{!D_n}{p_n}}.$}
~~~~

**Correction or proposal**

~~~~text
Wrap the Box clause in \tagitem{prvBox}{...}{}.
~~~~

**Evidence**

~~~~text
Leaves the Box clause of def:subst-inst as an untagged \item instead of guarding it with \tagitem{prvBox} like all other primitive operators (including prvDiamond on line 65). (language-modal-logic.tex lines 26, 56, 97 tag Box with prvBox/defBox; leaving substitution.tex line 61 untagged emits a primitive Box clause in defBox builds.)
~~~~

**Scope**  
Review-time pull request reference other lines (#480)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 778 · BN-SRC-334, TR-CARRIED-BN-SRC-334 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/syntax-and-semantics/substitution.tex#L60)

## OLP-43f5083662f

**Reported** · mathematics

content/normal-modal-logic/syntax-and-semantics/substitution.tex · line 78

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\intertext{Note that simultaneous substitution is in general not       the same as iterated substitution, e.g., compare       $\SSubst{!A}{\subst{!D_1}{p_1}, \subst{!D_2}{p_2}}$ above with       $\Subst{(\Subst{!A}{!D_1}{p_1})}{!D_2}{p_2}$, which is:}     \Diamond(p_2 \lif p_3) & \Subst{\lif \Box(\Diamond(p_2 \lif p_3) \land p_2)}{\lnot\Box p_1}{p_2}, \text{ i.e.,}\\     \Diamond(\lnot\Box p_1 \lif p_3) &     \lif \Box(\Diamond(\lnot\Box p_1     \lif p_3) \land \lnot\Box p_1)\\     \intertext{and with $\Subst{(\Subst{!A}{!D_2}{p_2})}{!D_1}{p_1}$:}     p_1 & \lif \Subst{\Box(p_1 \land \lnot\Box p_1)}{\Diamond(p_2 \lif p_3)}{p_1}, \text{ i.e.,}\\     \Diamond(p_2 \lif p_3) &     \lif \Box(\Diamond(p_2     \lif p_3) \land \lnot\Box\Diamond(p_2 \lif p_3)).
~~~~

**Correction or proposal**

~~~~text
Place each entire intermediate implication inside its substitution operator, retaining the displayed expansions.
~~~~

**Evidence**

~~~~text
The two intermediate displayed substitutions leave their antecedents outside the substitution operator; the following expanded expressions substitute into those antecedents as well.
~~~~

**Scope**  
Review-time pull request reference yes (#480 L89)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 779 · F8-EN-FIDELITY-CM-002, TR-CARRIED-F8-EN-FIDELITY-CM-002 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/syntax-and-semantics/substitution.tex#L78)

## OLP-fa0fb587c4f

**Reported** · mathematics

content/normal-modal-logic/syntax-and-semantics/substitution.tex · line 85

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\Diamond(p_2 \lif p_3) & \Subst{\lif \Box(\Diamond(p_2 \lif p_3) \land p_2)}{\lnot\Box p_1}{p_2}, \text{ i.e.,}\\ \Diamond(\lnot\Box p_1 \lif p_3) & \lif \Box(\Diamond(\lnot\Box p_1 \lif p_3) \land \lnot\Box p_1)\\ \intertext{and with $\Subst{(\Subst{!A}{!D_2}{p_2})}{!D_1}{p_1}$:} p_1 & \lif \Subst{\Box(p_1 \land \lnot\Box p_1)}{\Diamond(p_2 \lif p_3)}{p_1}, \text{ i.e.,}\\
~~~~

**Correction or proposal**

~~~~text
Wrap the full conditional formula inside \Subst{...} on both lines: '& \Subst{(\Diamond(p_2 \lif p_3) \lif \Box(\Diamond(p_2 \lif p_3) \land p_2))}{\lnot\Box p_1}{p_2}' and '& \Subst{(p_1 \lif \Box(p_1 \land \lnot\Box p_1))}{\Diamond(p_2 \lif p_3)}{p_1}'.
~~~~

**Evidence**

~~~~text
In both iterated-substitution lines of the align* display, \Subst{} wraps only the portion after the alignment tab '&' instead of the entire conditional formula. (Line 89 puts '\lif' inside \Subst{} and excludes the leading $\Diamond(p_2 \lif p_3)$ whose $p_2$ is substituted on line 90; line 94 excludes the leading $p_1$ substituted on line 95.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L89)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 780 · ES-FORM-12-31, TR-CARRIED-ES-FORM-12-31 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/syntax-and-semantics/substitution.tex#L85)

## OLP-22c6a2333f6

**Reported** · mathematics

content/normal-modal-logic/syntax-and-semantics/substitution.tex · line 88

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\Diamond(p_2 \lif p_3) & \Subst{\lif \Box(\Diamond(p_2 \lif p_3) \land p_2)}{\lnot\Box p_1}{p_2}, \text{ i.e.,}\\ \Diamond(\lnot\Box p_1 \lif p_3) & \lif \Box(\Diamond(\lnot\Box p_1 \lif p_3) \land \lnot\Box p_1)\\ \intertext{and with $\Subst{(\Subst{!A}{!D_2}{p_2})}{!D_1}{p_1}$:} p_1 & \lif \Subst{\Box(p_1 \land \lnot\Box p_1)}{\Diamond(p_2 \lif p_3)}{p_1}, \text{ i.e.,}\\ \Diamond(p_2 \lif p_3) & \lif \Box(\Diamond(p_2 \lif p_3) \land \lnot\Box\Diamond(p_2 \lif p_3)).
~~~~

**Correction or proposal**

~~~~text
Place the entire conditional inside \Subst{...} on both lines 89 and 94.
~~~~

**Evidence**

~~~~text
In both intermediate lines of the iterated-substitution example, \Subst wraps only the consequent (starting with \lif in line 89) rather than the entire conditional, omitting the antecedent occurrences of p_2 and p_1. (Line 89 puts \lif \Box(...) inside \Subst (not even a well-formed formula) and excludes p_2 in \Diamond(p_2 \lif p_3), contradicting line 90 where p_2 in the antecedent is substituted; similarly line 94 excludes the antecedent p_1 contrary to line 95.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L89)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 781 · BN-SRC-687, TR-CARRIED-BN-SRC-687 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/syntax-and-semantics/substitution.tex#L88)

## OLP-a2ec19abe54

**Reported** · notation

content/normal-modal-logic/syntax-and-semantics/tautological-instances.tex · line 118

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\tagitem{prvIff}{\indcase{!A}{(!B \liff !C)}{%       \begin{align*}         \pSat{v}{!B \lif !C} \Leftrightarrow {} &         \text{either } \pSat{v}{!B} \text{ and } \pSat{v}{!C}\\         & \text{or } \pSat/{v}{!B} \text{ and } \pSat/{v}{!C}\\         &\qquad \text{by definition of $\pSat{v}{}$}\\
~~~~

**Correction or proposal**

~~~~text
Use the biconditional connective in that first expression.
~~~~

**Evidence**

~~~~text
The biconditional induction case begins its first expression with implication, while the following two truth-value alternatives express biconditional truth.
~~~~

**Scope**  
Review-time pull request reference yes (#480 L124)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 784 · F8-EN-FIDELITY-CM-014, TR-CARRIED-F8-EN-FIDELITY-CM-014 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/syntax-and-semantics/tautological-instances.tex#L118)

## OLP-af55c6d630e

**Reported** · notation

content/normal-modal-logic/syntax-and-semantics/tautological-instances.tex · line 122

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\tagitem{prvIff}{\indcase{!A}{(!B \liff !C)}{% \begin{align*} \pSat{v}{!B \lif !C} \Leftrightarrow {} &
~~~~

**Correction or proposal**

~~~~text
Replace \pSat{v}{!B \lif !C} on line 124 with \pSat{v}{!B \liff !C}.
~~~~

**Evidence**

~~~~text
The biconditional induction case begins with \pSat{v}{!B \lif !C} (material conditional) instead of \pSat{v}{!B \liff !C} (biconditional). (Line 122 states the case !A === (!B <-> !C) and lines 125-126 give the biconditional truth condition (both true or both false), which fails for !B -> !C when v(!B)=F, v(!C)=T.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L124)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 785 · BN-SRC-338, TR-CARRIED-BN-SRC-338 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/syntax-and-semantics/tautological-instances.tex#L122)

## OLP-c3818be1395

**Reported** · notation

content/normal-modal-logic/syntax-and-semantics/tautological-instances.tex · line 55

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\tagitem{prvNot}{\indcase{!A}{\lnot !B}{% \begin{align*} \pSat{v}{\lnot !B} \Leftrightarrow {} & \pSat/{v}{!B}\\ &\qquad \text{by definition of $\pSat{v}{}$};\\ \Leftrightarrow {} & \mSat/{M}{\SSubst{!B}{\subst{!D_1}{p_1}, \dots, \subst{!D_n}{p_n}}}[w]\\ &\qquad \text{by induction hypothesis}\\ \Leftrightarrow {} & \mSat{M}{\SSubst{\lnot !B}{\subst{!D_1}{p_1}, \dots, \subst{!D_n}{p_n}}}[w]\\ &\qquad \text{by definition of $\pSat{v}{}$}. \end{align*}}}{}
~~~~

**Correction or proposal**

~~~~text
Use \tagitem{prvNot}, \mSat{M}{}[w] on line 73, and \pSat{v}{!B \liff !C} on line 124.
~~~~

**Evidence**

~~~~text
ERRATA_APPLIED bundle covering BN-SRC-336 (prvFalse tag), BN-SRC-337 (\pSat{v}{} instead of \mSat{M}{}[w]), and BN-SRC-338 (!B \lif !C instead of !B \liff !C). (At a699128f \tagitem{prvNot} is already fixed upstream, but line 73 (\pSat{v}{}) and line 124 (!B \lif !C) remain confirmed errata.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L73)

**Attribution**  
bn, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 782 · EFR-224, F8-EN-FIDELITY-CM-013, TR-CARRIED-EFR-224 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/syntax-and-semantics/tautological-instances.tex#L55)

## OLP-19059675d2f

**Reported** · notation

content/normal-modal-logic/syntax-and-semantics/tautological-instances.tex · line 69

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\Leftrightarrow {} & \mSat{M}{\SSubst{\lnot !B}{\subst{!D_1}{p_1}, \dots, \subst{!D_n}{p_n}}}[w]\\ &\qquad \text{by definition of $\pSat{v}{}$}.
~~~~

**Correction or proposal**

~~~~text
Replace $\pSat{v}{}$ on line 73 with $\mSat{M}{}[w]$.
~~~~

**Evidence**

~~~~text
Final justification of the negation case cites propositional satisfaction $\pSat{v}{}$ instead of modal satisfaction at w, $\mSat{M}{}[w]$. (The equivalence relates \mSat/{M}{...}[w] and \mSat{M}{\SSubst{\lnot !B}{...}}[w], which uses the modal negation clause of \mSat{M}{}[w] (just as lines 89, 104, 120, 141 cite \mSat{M}{}[w]).)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L73)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 783 · BN-SRC-337, FR-B-137, TR-CARRIED-BN-SRC-337 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/syntax-and-semantics/tautological-instances.tex#L69)

## OLP-6c58b571d62

**Reported** · notation

content/normal-modal-logic/syntax-and-semantics/truth-at-w.tex · line 33

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item\ollabel{defn:sub:mmodels-box} \indcase{!A}{\Box !B}{$\mSat{M}{\indfrm}[w]$ iff $\mSat{M}{!B}[w']$ for all $w' \in W$ with $Rww'$.} \item\ollabel{defn:sub:mmodels-diamond} \indcase{!A}{\Diamond !B}{$\mSat{M}{\indfrm}[w]$ iff $\mSat{M}{!B}[w']$ for at least one $w' \in W$ with $Rww'$.}
~~~~

**Correction or proposal**

~~~~text
Guard the Box and Diamond clauses with \tagitem{prvBox} and \tagitem{prvDiamond} (and guard the line-46 reference to defn:sub:mmodels-box if prvBox is off).
~~~~

**Evidence**

~~~~text
The Box and Diamond truth clauses in defn:mmodels are untagged \item entries rather than guarded by \tagitem{prvBox} and \tagitem{prvDiamond}. (language-modal-logic.tex tags prvBox/prvDiamond as optional primitives and truth-at-w.tex lines 72 and 120 gate Diamond results with prvDiamond; leaving Diamond (and Box) untagged in defn:mmodels defines a primitive truth clause for an abbreviated operator in defDiamond/defBox builds.)
~~~~

**Scope**  
Review-time pull request reference other lines (#480)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 786 · BN-SRC-342 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/syntax-and-semantics/truth-at-w.tex#L33)

## OLP-2c4d28ac656

**Reported** · notation

content/normal-modal-logic/syntax-and-semantics/truth-at-w.tex · line 91

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item \iftag{probDiamond}{Exercise.}{$\mSat{M}{\lnot\Box\lnot !A}[w]$ iff $\mSat/{M}{\Box\lnot !A}$.
~~~~

**Correction or proposal**

~~~~text
Change $\mSat/{M}{\Box\lnot !A}$ to $\mSat/{M}{\Box\lnot !A}[w]$.
~~~~

**Evidence**

~~~~text
Omits the world parameter [w] on \mSat/{M}{\Box\lnot !A} in the first step of item 2 of the duality proof. (Modal satisfaction at a world requires the world argument [w], as used on the very next sentence (line 92) and in the symmetric clause of item 1 (line 82-83).)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L92)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 787 · BN-SRC-335, ES-FORM-13-01 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/syntax-and-semantics/truth-at-w.tex#L91)

## OLP-09da107641f

**Reported** · mathematics

content/normal-modal-logic/tableaux/completeness.tex · line 100

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
We show by induction on~$!A$ that if $\sFmla{\True}{!A}[\sigma] \in \Delta$ then $\mSat{M(\Delta)}{!A}[\sigma]$, and if $\sFmla{\False}{!A}[\sigma] \in \Delta$ then $\mSat/{M(\Delta)}{!A}[\sigma]$. \begin{enumerate} \item \indcase{!A}{p}{If $\sFmla{\True}{\indfrm}[\sigma] \in \Delta$ then $\sigma \in V(p)$ (by definition of~$V$) and so $\mSat{M(\Delta)}{\indfrm}[\sigma]$. If $\sFmla{\False}{\indfrm}[\sigma] \in \Delta$ then $\sFmla{\True}{\indfrm}[\sigma] \notin \Delta$, since the branch would otherwise be closed. So $\sigma \notin V(p)$ and thus $\mSat/{M(\Delta)}{\indfrm}[\sigma]$.}
~~~~

**Correction or proposal**

~~~~text
Add \iftag{prvFalse}, \iftag{prvTrue}, and \iftag{prvIff} induction cases (matching the rules for those primitive connectives).
~~~~

**Evidence**

~~~~text
Unmarked BN addition of \iftag{prvFalse}, \iftag{prvTrue}, and \iftag{prvIff} induction cases to thm:tableau-completeness because English omits \lfalse, \ltrue, and \liff from the induction. (open-logic-config.sty line 1593 enables prvFalse, prvTrue, prvIff by default and language-modal-logic.tex makes them primitive operators; omitting their induction cases leaves thm:tableau-completeness incomplete for the default basic modal language.)
~~~~

**Scope**  
Review-time pull request reference other lines (#480)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 796 · unmarked-completeness.tex-1, TR-CARRIED-unmarked-completeness.tex-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/tableaux/completeness.tex#L100)

## OLP-77b5fcd9c99

**Reported** · mathematics

content/normal-modal-logic/tableaux/completeness.tex · line 111

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{enumerate} \item \indcase{!A}{p}{
~~~~

**Correction or proposal**

~~~~text
Add tagged induction cases for $\lfalse$, $\ltrue$, and $\liff$ when those connectives are primitive.
~~~~

**Evidence**

~~~~text
Spanish added induction cases for $\lfalse$, $\ltrue$, and $\liff$ (guarded by prvFalse, prvTrue, prvIff), which are omitted from the induction in \olref{thm:tableau-completeness}. (If prvFalse, prvTrue, or prvIff is enabled, formulas containing those connectives are omitted by the structural induction.)
~~~~

**Scope**  
Review-time pull request reference other lines (#480)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 797 · ES-FORM-13-10, TR-CARRIED-ES-FORM-13-10 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/tableaux/completeness.tex#L111)

## OLP-72e0ee5871b

**Reported** · notation

content/normal-modal-logic/tableaux/completeness.tex · line 137

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If $\sFmla{\False}{\indfrm}[\sigma] \in \Delta$, then either $\sFmla{\False}{!B}[\sigma] \in \Delta$ or $\sFmla{\False}{!C}[\sigma] \in \Delta$ since the branch is complete. By induction hypothesis, either $\mSat/{M(\Delta)}{!B}[\sigma]$ or $\mSat/{M(\Delta)}{!B}[\sigma]$.
~~~~

**Correction or proposal**

~~~~text
Change the second $\mSat/{M(\Delta)}{!B}[\sigma]$ on line 146 to $\mSat/{M(\Delta)}{!C}[\sigma]$.
~~~~

**Evidence**

~~~~text
In the false-conjunction case, repeats !B in the second disjunct instead of !C. (The immediately preceding line has \sFmla{\False}{!B}[\sigma] or \sFmla{\False}{!C}[\sigma], so the IH yields !B fails or !C fails, not !B fails or !B fails.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L146)

**Attribution**  
bn, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 798 · BN-SRC-382, F8-EN-FIDELITY-CM2-007, TR-CARRIED-BN-SRC-382 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/tableaux/completeness.tex#L137)

## OLP-492eb91a41b

**Reported** · mathematics

content/normal-modal-logic/tableaux/completeness.tex · line 144

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
By induction hypothesis, either $\mSat/{M(\Delta)}{!B}[\sigma]$ or $\mSat/{M(\Delta)}{!B}[\sigma]$.
~~~~

**Correction or proposal**

~~~~text
Replace the second $\mSat/{M(\Delta)}{!B}[\sigma]$ with $\mSat/{M(\Delta)}{!C}[\sigma]$.
~~~~

**Evidence**

~~~~text
Spanish replaced the second $\mSat/{M(\Delta)}{!B}[\sigma]$ with $\mSat/{M(\Delta)}{!C}[\sigma]$ in the $\False$-conjunction case. (The previous sentence derives $\sFmla{\False}{!B}[\sigma] \in \Delta$ or $\sFmla{\False}{!C}[\sigma] \in \Delta$.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L146)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 799 · ES-FORM-13-07, TR-CARRIED-ES-FORM-13-07 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/tableaux/completeness.tex#L144)

## OLP-fcae667fc6a

**Reported** · notation

content/normal-modal-logic/tableaux/completeness.tex · line 153

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If $\sFmla{\False}{\indfrm}[\sigma] \in \Delta$, then both $\sFmla{\False}{!B}[\sigma] \in \Delta$ and $\sFmla{\False}{!C}[\sigma] \in \Delta$ since the branch is complete. By induction hypothesis, both $\mSat/{M(\Delta)}{!B}[\sigma]$ and $\mSat/{M(\Delta)}{!B}[\sigma]$.
~~~~

**Correction or proposal**

~~~~text
Change the second $\mSat/{M(\Delta)}{!B}[\sigma]$ on line 162 to $\mSat/{M(\Delta)}{!C}[\sigma]$.
~~~~

**Evidence**

~~~~text
In the false-disjunction case, repeats !B in the second conjunct instead of !C. (To conclude !B \lor !C fails at \sigma requires both !B and !C to fail at \sigma, not !B twice.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L162)

**Attribution**  
bn, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 800 · BN-SRC-383, F8-EN-FIDELITY-CM2-008, TR-CARRIED-BN-SRC-383 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/tableaux/completeness.tex#L153)

## OLP-9690cc680e2

**Reported** · mathematics

content/normal-modal-logic/tableaux/completeness.tex · line 160

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
By induction hypothesis, both $\mSat/{M(\Delta)}{!B}[\sigma]$ and $\mSat/{M(\Delta)}{!B}[\sigma]$.
~~~~

**Correction or proposal**

~~~~text
Replace the second $\mSat/{M(\Delta)}{!B}[\sigma]$ with $\mSat/{M(\Delta)}{!C}[\sigma]$.
~~~~

**Evidence**

~~~~text
Spanish replaced the second $\mSat/{M(\Delta)}{!B}[\sigma]$ with $\mSat/{M(\Delta)}{!C}[\sigma]$ in the $\False$-disjunction case. (The previous sentence derives $\sFmla{\False}{!B}[\sigma] \in \Delta$ and $\sFmla{\False}{!C}[\sigma] \in \Delta$.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L162)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 801 · ES-FORM-13-08, TR-CARRIED-ES-FORM-13-08 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/tableaux/completeness.tex#L160)

## OLP-e15c5316489

**Reported** · notation

content/normal-modal-logic/tableaux/completeness.tex · line 169

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If $\sFmla{\False}{\indfrm}[\sigma] \in \Delta$, then both $\sFmla{\True}{!B}[\sigma] \in \Delta$ and $\sFmla{\False}{!C}[\sigma] \in \Delta$ since the branch is complete. By induction hypothesis, both $\mSat{M(\Delta)}{!B}[\sigma]$ and $\mSat/{M(\Delta)}{!B}[\sigma]$.
~~~~

**Correction or proposal**

~~~~text
Change $\mSat/{M(\Delta)}{!B}[\sigma]$ on line 178 to $\mSat/{M(\Delta)}{!C}[\sigma]$.
~~~~

**Evidence**

~~~~text
In the false-conditional case, writes \mSat/{M(\Delta)}{!B}[\sigma] instead of \mSat/{M(\Delta)}{!C}[\sigma] (yielding a contradiction on !B). (Line 174-175 gives \sFmla{\True}{!B}[\sigma] and \sFmla{\False}{!C}[\sigma]; the IH yields !B holds and !C fails, whereas !B holding and !B failing is contradictory.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L178)

**Attribution**  
bn, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 802 · BN-SRC-384, F8-EN-FIDELITY-CM2-009, TR-CARRIED-BN-SRC-384 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/tableaux/completeness.tex#L169)

## OLP-49ec9e31f9a

**Reported** · mathematics

content/normal-modal-logic/tableaux/completeness.tex · line 176

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
By induction hypothesis, both $\mSat{M(\Delta)}{!B}[\sigma]$ and $\mSat/{M(\Delta)}{!B}[\sigma]$.
~~~~

**Correction or proposal**

~~~~text
Replace $\mSat/{M(\Delta)}{!B}[\sigma]$ with $\mSat/{M(\Delta)}{!C}[\sigma]$.
~~~~

**Evidence**

~~~~text
Spanish replaced $\mSat/{M(\Delta)}{!B}[\sigma]$ with $\mSat/{M(\Delta)}{!C}[\sigma]$ in the $\False$-conditional case. (Having both $\mSat{M(\Delta)}{!B}[\sigma]$ and $\mSat/{M(\Delta)}{!B}[\sigma]$ is contradictory; the second disjunct came from $\sFmla{\False}{!C}[\sigma]$.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L178)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 803 · ES-FORM-13-09, TR-CARRIED-ES-FORM-13-09 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/tableaux/completeness.tex#L176)

## OLP-3e1be926ce3

**Reported** · mathematics

content/normal-modal-logic/tableaux/completeness.tex · line 213

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Since $\Gamma \subseteq \Delta$, $\mSat{M(\Delta)}{\Gamma}$.
~~~~

**Correction or proposal**

~~~~text
Define f(\sigma) = \sigma (an interpretation of P(\Delta) in M(\Delta)) and conclude \mSat{M(\Delta)}{\Gamma}[f].
~~~~

**Evidence**

~~~~text
Unmarked BN addition defining the identity prefix interpretation f(\sigma)=\sigma and concluding \mSat{M(\Delta)}{\Gamma}[f] because English omits the prefix interpretation [f]. (soundness.tex lines 62-70 define satisfaction of a set of prefixed signed formulas \Gamma as \mSat{M}{\Gamma}[f] relative to a prefix interpretation f; \mSat{M(\Delta)}{\Gamma} drops [f].)
~~~~

**Scope**  
Review-time pull request reference other lines (#480)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 804 · unmarked-completeness.tex-2, ES-FORM-13-11, TR-CARRIED-unmarked-completeness.tex-2 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/tableaux/completeness.tex#L213)

## OLP-640fd98ff6c

**Reported** · mathematics

content/normal-modal-logic/tableaux/completeness.tex · line 35

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item one of the corresponding conclusion !!{formula}s in the case of propositional branching rules; \item at least one possible conclusion in the case of modal rules that require a new prefix; \item the corresponding conclusion for every prefix occurring on the branch in the case of modal rules that require a used prefix.
~~~~

**Correction or proposal**

~~~~text
State item 2 for one conclusion branch (if $\liff$ is present) and restrict item 4 to prefixes of the form required by the modal rule (e.g., $\sigma.n$ for $\Log{K}$).
~~~~

**Evidence**

~~~~text
Spanish broadened item 2 to all formulas of one branch (needed if $\liff$ is included) and narrowed item 4 to used prefixes of the form required by the rule rather than every prefix on the branch. (For $\TRule{\True}{\Box}$ applied at $\sigma$, the rule only applies to used extensions $\sigma.n$, not arbitrary prefixes on the branch.)
~~~~

**Scope**  
Review-time pull request reference other lines (#480)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 788 · ES-FORM-13-02, TR-CARRIED-ES-FORM-13-02 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/tableaux/completeness.tex#L35)

## OLP-8dba110419f

**Reported** · notation

content/normal-modal-logic/tableaux/completeness.tex · line 49

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
For instance, a complete branch contains $\sFmla{\True}{!B}[\sigma]$ and $\sFmla{\True}{!C}[\sigma]$ whenever it contains $\sFmla{\True}{!B \land !C}$.
~~~~

**Correction or proposal**

~~~~text
Replace $\sFmla{\True}{!B \land !C}$ with $\sFmla{\True}{!B \land !C}[\sigma]$.
~~~~

**Evidence**

~~~~text
Omits the prefix [\sigma] on the true conjunction premise \sFmla{\True}{!B \land !C}. (Every signed formula on a prefixed tableau branch carries a prefix, and the conclusions \sFmla{\True}{!B}[\sigma] and \sFmla{\True}{!C}[\sigma] require the premise to have prefix \sigma.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L51)

**Attribution**  
bn, es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 789 · BN-SRC-377, BN-SRC-378, ES-FORM-13-03, F8-EN-FIDELITY-CM2-002, TR-CARRIED-BN-SRC-377 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/tableaux/completeness.tex#L49)

## OLP-5996bcc6f50

**Reported** · mathematics

content/normal-modal-logic/tableaux/completeness.tex · line 52

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If it contains \iftag{prvBox} {$\sFmla{\False}{\Box}[\sigma]$} {$\sFmla{\True}{\Diamond}[\sigma]$} it also contains \iftag{prvBox} {$\sFmla{\False}{\Box}[\sigma.n]$} {$\sFmla{\True}{\Diamond}[\sigma.n]$} for at least one~$n$.
~~~~

**Correction or proposal**

~~~~text
Use \sFmla{\False}{\Box !B}[\sigma] / \sFmla{\True}{\Diamond !B}[\sigma] in the premise and \sFmla{\False}{!B}[\sigma.n] / \sFmla{\True}{!B}[\sigma.n] in the conclusion.
~~~~

**Evidence**

~~~~text
Omits the operand formula !B from the modal premises and puts bare \Box / \Diamond (instead of !B) in the conclusions at \sigma.n. (Bare \Box and \Diamond are not formulas; by tab:rules-K, the new-prefix modal rules strip the outer modal operator from \Box !B or \Diamond !B to yield !B at \sigma.n.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L51)

**Attribution**  
bn, es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 790 · BN-SRC-379, BN-SRC-380, ES-FORM-13-04, F8-EN-FIDELITY-CM2-003, F8-EN-FIDELITY-CM2-004, TR-CARRIED-BN-SRC-379 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/tableaux/completeness.tex#L52)

## OLP-fb362cad819

**Reported** · mathematics

content/normal-modal-logic/tableaux/completeness.tex · line 61

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{prop}\ollabel{prop:complete-tableau}   Every finite $\Gamma$ has !!a{tableau} in which every branch is complete. \end{prop} \begin{proof}   Consider an open branch in !!a{tableau} for~$\Gamma$. There are   finitely many prefixed !!{formula}s in the branch to which a rule   could be applied. In some fixed order (say, top to bottom), for each   of these prefixed !!{formula}s for which the conditions (1)--(4) do   not already hold, apply the rules that can be applied to it to   extend the branch. In some cases this will result in branching;   apply the rule at the tip of each resulting branch for all remaining   prefixed !!{formula}s. Since the number of prefixed !!{formula}s is   finite, and the number of used prefixes on the branch is finite,   this procedure eventually results in (possibly many) branches   extending the original branch. Apply the procedure to each, and   repeat. But by construction, every branch is closed.
~~~~

**Correction or proposal**

~~~~text
State closed-or-complete branches in the proposition and completeness for the branches that remain open in the construction proof.
~~~~

**Evidence**

~~~~text
The proposition calls every branch complete; the construction proof ends by calling every branch closed. Neither statement accounts explicitly for an early closed branch whose formulas were not exhaustively expanded.
~~~~

**Scope**  
Review-time pull request reference yes (#480 L60)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 791 · F8-EN-FIDELITY-CM2-005, TR-CARRIED-F8-EN-FIDELITY-CM2-005 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/tableaux/completeness.tex#L61)
