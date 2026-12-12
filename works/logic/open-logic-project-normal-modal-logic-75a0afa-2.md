# Open Logic Project · Normal modal logic

Open Logic Project contributors

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

34 reported

## OLP-f2216115c33

**Reported** · mathematics

content/normal-modal-logic/tableaux/completeness.tex · line 65

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{prop}\ollabel{prop:complete-tableau} Every finite $\Gamma$ has !!a{tableau} in which every branch is complete. \end{prop} \begin{proof} Consider an open branch in !!a{tableau} for~$\Gamma$. There are finitely many prefixed !!{formula}s in the branch to which a rule could be applied. In some fixed order (say, top to bottom), for each of these prefixed !!{formula}s for which the conditions (1)--(4) do not already hold, apply the rules that can be applied to it to extend the branch. In some cases this will result in branching; apply the rule at the tip of each resulting branch for all remaining prefixed !!{formula}s. Since the number of prefixed !!{formula}s is finite, and the number of used prefixes on the branch is finite, this procedure eventually results in (possibly many) branches extending the original branch. Apply the procedure to each, and repeat. But by construction, every branch is closed. \end{proof} \begin{thm}[Completeness] \ollabel{thm:tableau-completeness} If $\Gamma$ has no closed !!{tableau}, $\Gamma$ is satisfiable. \end{thm} \begin{proof} By the proposition, $\Gamma$ has !!a{tableau} in which every branch is complete. Since it has no closed !!{tableau}, it thas has !!a{tableau} in which at least one branch is open and complete.
~~~~

**Correction or proposal**

~~~~text
Qualify prop:complete-tableau to 'every open branch is complete', and either restrict thm:tableau-completeness to finite Gamma or extend the construction via countable enumeration of Gamma and Konig's lemma.
~~~~

**Evidence**

~~~~text
prop:complete-tableau claims every branch (not just every open branch) is complete even though the proof only extends open branches, and thm:tableau-completeness applies this finite-Gamma proposition to an unrestricted (possibly infinite) Gamma without a countable fair enumeration and Konig's lemma limit argument. (A branch containing T p[1], F p[1], T (q & r)[1] closes immediately and is never expanded by the open-branch procedure, so it is not complete; also prop:complete-tableau assumes finite Gamma while thm:tableau-completeness invokes it for arbitrary Gamma.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L65)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 792 · BN-SRC-734, TR-CARRIED-BN-SRC-734 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/tableaux/completeness.tex#L65)

## OLP-61552732b6b

**Reported** · mathematics

content/normal-modal-logic/tableaux/completeness.tex · line 79

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Apply the procedure to each, and repeat. But by construction, every branch is closed.
~~~~

**Correction or proposal**

~~~~text
Replace 'closed' with 'complete' (or 'every open branch is complete').
~~~~

**Evidence**

~~~~text
Concludes 'every branch is closed' at the end of the proof of prop:complete-tableau, which states that every branch is complete. (Saying every branch is closed contradicts the statement of prop:complete-tableau (line 65) and would imply every finite \Gamma is unsatisfiable.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L80)

**Attribution**  
bn, es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 793 · BN-SRC-381, ES-FORM-13-05, F8-EN-FIDELITY-CM2-006, TR-CARRIED-BN-SRC-381 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/tableaux/completeness.tex#L79)

## OLP-55f83094d0c

**Reported** · mathematics

content/normal-modal-logic/tableaux/completeness.tex · line 89

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
By the proposition, $\Gamma$ has !!a{tableau} in which every branch is complete. Since it has no closed !!{tableau}, it thas has !!a{tableau} in which at least one branch is open and complete.
~~~~

**Correction or proposal**

~~~~text
Restrict \olref{thm:tableau-completeness} to finite $\Gamma$ or extend the construction to infinite $\Gamma$, and fix 'it thas has' to 'it thus has'.
~~~~

**Evidence**

~~~~text
Spanish added separate handling for empty and infinite $\Gamma$ because \olref{prop:complete-tableau} was only stated for finite $\Gamma$ (also fixing 'it thas has'). (\olref{prop:complete-tableau} only covers finite $\Gamma$, whereas \olref{cor:entailment-completeness} allows infinite $\Gamma$.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L89)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 794 · ES-FORM-13-06, TR-CARRIED-ES-FORM-13-06 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/tableaux/completeness.tex#L89)

## OLP-1bf28359ed5

**Reported** · mathematics

content/normal-modal-logic/tableaux/completeness.tex · line 91

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Let $\Delta$ be the set of prefixed !!{formula}s on the branch, and $P(\Delta)$ the set of prefixes occurring in it. We define a model~$\mModel{M(\Delta)} = \tuple{P(\Delta), R, V}$
~~~~

**Correction or proposal**

~~~~text
Handle empty Gamma separately (any one-world model satisfies empty Gamma) or assume Gamma nonempty (or include root prefix 1 in P(Delta)).
~~~~

**Evidence**

~~~~text
If Gamma is empty, then Delta and P(Delta) are empty, so M(Delta) violates the nonemptiness condition W != empty on relational models. (By relational-models.tex Def. 1 item 1, W must be nonempty; for Gamma = empty, the tableau has no prefixed formulas so P(Delta) = empty.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L90)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 795 · BN-SRC-735, TR-CARRIED-BN-SRC-735 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/tableaux/completeness.tex#L91)

## OLP-e0f960640b2

**Reported** · mathematics

content/normal-modal-logic/tableaux/countermodels.tex · line 200

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
the prefixed !!{formula} $\sFmla{\True}{\Diamond(p \land q)}[1]$ on line~$3$. The construction of the closed tableau says to apply the $\TRule{\True}{\Diamond}$ rule for every prefix used on the branch, i.e., for both $1.1$ and $1.2$: \begin{oltableau} [\pFmla{\False}{\Diamond(p \land q) \lif (\Diamond p \land \Diamond q)}{1},
~~~~

**Correction or proposal**

~~~~text
Write $\sFmla{\False}{\Diamond(p \land q)}[1]$, $\TRule{\False}{\Diamond}$, and $(\Diamond p \land \Diamond q) \lif \Diamond(p \land q)$ in line 1 of the second tableau.
~~~~

**Evidence**

~~~~text
Spanish corrected the sign on line 3 to $\sFmla{\False}{\Diamond(p \land q)}[1]$, the rule name to $\TRule{\False}{\Diamond}$, and the reversed root formula in the second tableau to $(\Diamond p \land \Diamond q) \lif \Diamond(p \land q)$. (Line 3 of the tableau has sign $\False$, uses rule $\TRule{\False}{\Diamond}$, and the example tests $(\Diamond p \land \Diamond q) \lif \Diamond(p \land q)$.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L205)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 808 · ES-FORM-13-14, TR-CARRIED-ES-FORM-13-14 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/tableaux/countermodels.tex#L200)

## OLP-3b0e38d5bef

**Reported** · mathematics

content/normal-modal-logic/tableaux/countermodels.tex · line 203

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
In the next step, we consider the only line without a checkmark: the prefixed !!{formula} $\sFmla{\True}{\Diamond(p \land q)}[1]$ on line~$3$. The construction of the closed tableau says to apply the $\TRule{\True}{\Diamond}$ rule for every prefix used on the branch, i.e., for both $1.1$ and $1.2$:
~~~~

**Correction or proposal**

~~~~text
Replace \sFmla{\True}{\Diamond(p \land q)}[1] with \sFmla{\False}{\Diamond(p \land q)}[1] and \TRule{\True}{\Diamond} with \TRule{\False}{\Diamond}.
~~~~

**Evidence**

~~~~text
Misstates line 3 as \sFmla{\True}{\Diamond(p \land q)}[1] and the applied rule as \TRule{\True}{\Diamond} instead of \False. (Line 3 of the tableau (line 185 and 213) is \pFmla{\False}{\Diamond(p \land q)}{1}, and lines 224 and 226 of the very next tableau apply \TRule{\False}{\Diamond}[3].)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L205)

**Attribution**  
bn, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 809 · BN-SRC-386, F8-EN-FIDELITY-CM2-014, TR-CARRIED-BN-SRC-386 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/tableaux/countermodels.tex#L203)

## OLP-589adebe8d6

**Reported** · mathematics

content/normal-modal-logic/tableaux/countermodels.tex · line 209

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
[\pFmla{\False}{\Diamond(p \land q) \lif (\Diamond p \land \Diamond q)}{1},
~~~~

**Correction or proposal**

~~~~text
Change root to (\Diamond p \land \Diamond q) \lif \Diamond(p \land q) matching stages 1 and 3.
~~~~

**Evidence**

~~~~text
Reverses the implication at the root of the second-stage tableau in the Diamond example. (Stages 1 and 3 (lines 181, 241) and the example statement (line 178) test (\Diamond p \land \Diamond q) \lif \Diamond(p \land q), and lines 2-3 right below line 209 expand that implication (whereas the reversed implication is valid in K).)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L209)

**Attribution**  
bn, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 810 · BN-SRC-387, F8-EN-FIDELITY-CM2-015, TR-CARRIED-BN-SRC-387 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/tableaux/countermodels.tex#L209)

## OLP-3559778e62f

**Reported** · notation

content/normal-modal-logic/tableaux/countermodels.tex · line 283

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
and $V(q) = \{1.2\}$ (because line~7 contains $\sFmla{\True}{q}[1.1]$).
~~~~

**Correction or proposal**

~~~~text
Change $\sFmla{\True}{q}[1.1]$ on line 285 to $\sFmla{\True}{q}[1.2]$.
~~~~

**Evidence**

~~~~text
Writes prefix 1.1 instead of 1.2 for the true q witness on line 7. (Line 7 of the tableau (line 253) is \pFmla{\True}{q}{1.2}, and line 284 itself sets V(q) = {1.2}.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L285)

**Attribution**  
bn, es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 811 · BN-SRC-388, ES-FORM-13-15, F8-EN-FIDELITY-CM2-016, TR-CARRIED-BN-SRC-388 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/tableaux/countermodels.tex#L283)

## OLP-daecc2c2056

**Reported** · mathematics

content/normal-modal-logic/tableaux/countermodels.tex · line 33

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
So the construction either results in a closed branch or a complete branch after finitely many stages.
~~~~

**Correction or proposal**

~~~~text
Say the construction yields either a closed tableau or a tableau with an open complete branch (for finite $\Gamma$).
~~~~

**Evidence**

~~~~text
Spanish changed 'a closed branch or a complete branch' to 'a closed tableau or one with an open complete branch' (and added 'for finite $\Gamma$' and 'with an open branch' in the next paragraph). (A single closed branch does not terminate the tableau if other open incomplete branches remain.)
~~~~

**Scope**  
Review-time pull request reference other lines (#480)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 805 · ES-FORM-13-12, TR-CARRIED-ES-FORM-13-12 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/tableaux/countermodels.tex#L33)

## OLP-527b3dba9f3

**Reported** · mathematics

content/normal-modal-logic/tableaux/countermodels.tex · line 39

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
only is it the case that if $\Gamma \Entails !A$, then a closed   !!{tableau} exists and $\Gamma \Proves !A$, if we look for the   closed !!{tableau} in the right way and end up with a ``complete''   !!{tableau}, we'll not only know that $\Gamma \Entails/ !A$ but   actually be able to construct a countermodel.
~~~~

**Correction or proposal**

~~~~text
State the finite-premise scope and the open-complete-branch outcome explicitly.
~~~~

**Evidence**

~~~~text
The final decision-procedure sentence omits a finite-premise qualification and says complete tableau where the preceding model construction requires an open complete branch.
~~~~

**Scope**  
Review-time pull request reference yes (#480 L40)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 806 · F8-EN-FIDELITY-CM2-012, TR-CARRIED-F8-EN-FIDELITY-CM2-012 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/tableaux/countermodels.tex#L39)

## OLP-da8dbd94b5b

**Reported** · mathematics

content/normal-modal-logic/tableaux/countermodels.tex · line 75

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The construction of the closed tableau says to apply the $\TRule{\True}{\Box}$ rule for every prefix used on the branch, i.e., for both $1.1$ and $1.2$:
~~~~

**Correction or proposal**

~~~~text
Say 'complete tableau' (or 'systematic tableau') and 'every prefix of the form $1.n$ used on the branch'.
~~~~

**Evidence**

~~~~text
Spanish replaced 'closed tableau' with 'systematic tableau' and 'every prefix used on the branch' with 'every child prefix of $1$ used on the branch'. (Prefix $1$ is also used on the branch, yet $\TRule{\True}{\Box}$ at prefix $1$ only applies to extensions $1.n$.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L76)

**Attribution**  
es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 807 · ES-FORM-13-13, F8-EN-FIDELITY-CM2-013, TR-CARRIED-ES-FORM-13-13 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/tableaux/countermodels.tex#L75)

## OLP-e846a40dc5f

**Reported** · mathematics

content/normal-modal-logic/tableaux/more-rules.tex · line 161

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
We give a closed tableau that shows $\Log{S5} \Proves \Ax{5}$, i.e., $\Box!A \lif \Box\Diamond!A$.
~~~~

**Correction or proposal**

~~~~text
Either show a tableau for Axiom 5 (\Diamond!A \lif \Box\Diamond!A) or state that the tableau shows \Log{S5} \Proves \Box!A \lif \Box\Diamond!A (not \Ax{5}).
~~~~

**Evidence**

~~~~text
Misidentifies \Box!A \lif \Box\Diamond!A as Axiom 5 (whereas Axiom 5 is \Diamond!A \lif \Box\Diamond!A). (schemas.tex line 126 defines \Ax{5} as \Diamond p \lif \Box\Diamond p; \Box!A \lif \Box\Diamond!A is a strictly weaker theorem (e.g., it holds in KD5/K5 and S5, but does not imply \Diamond p \lif \Box\Diamond p on its own).)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L161)

**Attribution**  
bn, es, ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 814 · BN-SRC-373, ES-FORM-13-16, F8-EN-FIDELITY-CM2-020 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/tableaux/more-rules.tex#L161)

## OLP-202c0409aea

**Reported** · mathematics

content/normal-modal-logic/tableaux/more-rules.tex · line 186

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Give closed !!{tableau}s that show the following: \begin{enumerate} \item $\Log{KT5} \Proves \Ax{B}$; \item $\Log{KT5} \Proves \Ax{4}$; \item $\Log{KDB4} \Proves \Ax{T}$; \item $\Log{KB4} \Proves \Ax{5}$; \item $\Log{KB5} \Proves \Ax{4}$; \item $\Log{KT} \Proves \Ax{D}$. \end{enumerate}
~~~~

**Correction or proposal**

~~~~text
Define tableau systems for KT5/KDB4/KB4/KB5 (including a Euclidean rule sufficient without 4, or clarify which rules belong to each logic).
~~~~

**Evidence**

~~~~text
Unmarked BN rewrite of the problem prompt asking students to first derive further frame properties and justify additional rules because tab:logics-rules never defines tableau systems for KT5, KDB4, KB4, or KB5 and the naive rule combinations cannot prove items 2, 4, and 5. (tab:logics-rules only defines T, D, K4, B, S4, S5 (no standalone rule 5); moreover K+T+4r cannot close a tableau for \Ax{4} (every K/T/4r step on F([]p -> [][]p)[1] stays satisfied in W={1,1.1,1.1.1}, R=reflexive+{(1,1.1),(1.1,1),(1.1,1.1.1)}, V(p)={1,1.1}), and K+B+4 cannot derive \Ax{5}.)
~~~~

**Scope**  
Review-time pull request reference other lines (#480)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 815 · unmarked-more-rules.tex-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/tableaux/more-rules.tex#L186)

## OLP-e211fbaee6c

**Reported** · mathematics

content/normal-modal-logic/tableaux/more-rules.tex · line 41

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\iftag{prvBox}{ \AxiomC{\sFmla{\True}{\Box !A}[\sigma.n]} \RightLabel{B$\Box$} \UnaryInfC{\sFmla{\True}{!A}[\sigma]} \DisplayProof}{} \iftag{notprvBox,notprvDiamond}{}{&} \iftag{prvDiamond}{ \AxiomC{\sFmla{\False}{\Diamond !A}[\sigma.n]} \RightLabel{B$\Diamond$} \UnaryInfC{\sFmla{\False}{!A}[\sigma]} \DisplayProof}{} \\[1ex]
~~~~

**Correction or proposal**

~~~~text
Add '$\sigma$ is used' beneath B\Box and B\Diamond in tab:more-rules (or restrict tableaux to prefix-closed initial sets).
~~~~

**Evidence**

~~~~text
Omits the side condition '$\sigma$ is used' on the backward B rules in tab:more-rules. (For general prefixed \Gamma = {T []p[1.1], T []~p[1.1]}, the symmetric model W={w1}, R=empty satisfies \Gamma via f(1.1)=w1, yet applying B\Box without requiring prefix 1 to be used derives T p[1] and T ~p[1] and closes the tableau; prop:soundness-B silently assumes \sigma in P(\Gamma).)
~~~~

**Scope**  
Review-time pull request reference other lines (#480)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 812 · BN-SRC-732 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/tableaux/more-rules.tex#L41)

## OLP-ff14241cd51

**Reported** · mathematics

content/normal-modal-logic/tableaux/more-rules.tex · line 71

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\iftag{prvBox}{ \AxiomC{\sFmla{\True}{\Box !A}[\sigma.n]} \RightLabel{4r$\Box$} \UnaryInfC{\sFmla{\True}{\Box!A}[\sigma]} \DisplayProof}{} \iftag{notprvBox,notprvDiamond}{}{&} \iftag{prvDiamond}{ \AxiomC{\sFmla{\False}{\Diamond !A}[\sigma.n]} \RightLabel{4r$\Diamond$} \UnaryInfC{\sFmla{\False}{\Diamond!A}[\sigma]} \DisplayProof}{} \\[1ex]
~~~~

**Correction or proposal**

~~~~text
Add '$\sigma$ is used' beneath 4r\Box and 4r\Diamond in tab:more-rules (or restrict tableaux to prefix-closed initial sets).
~~~~

**Evidence**

~~~~text
Omits the side condition '$\sigma$ is used' on the backward 4r rules in tab:more-rules. (For general prefixed \Gamma = {T []p[1.1], F p[1.1]}, the Euclidean model W={w1}, R=empty, V(p)=empty satisfies \Gamma via f(1.1)=w1, yet 4r\Box without requiring 1 to be used gives T []p[1] and then T\Box gives T p[1.1], closing the tableau; prop:soundness-4r silently assumes \sigma in P(\Gamma).)
~~~~

**Scope**  
Review-time pull request reference other lines (#480)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 813 · BN-SRC-733 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/tableaux/more-rules.tex#L71)

## OLP-f198c85fe15

**Reported** · mathematics

content/normal-modal-logic/tableaux/more-soundness.tex · line 108

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Since $f$ is an interpretation of prefixes on the branch into~$\mModel{M}$, we know that $Rf(\sigma)f(\sigma.n)$.
~~~~

**Correction or proposal**

~~~~text
State explicitly in prop:soundness-B and prop:soundness-4r that \sigma must already be used on the branch (as prop:soundness-4 does for \sigma.n on line 151).
~~~~

**Evidence**

~~~~text
Unmarked BN sentence added at line 15 stating that parent prefix \sigma is already used in B and 4r rules (matching the silent assumption in prop:soundness-B and prop:soundness-4r). (By soundness.tex line 49-50, Rf(\sigma)f(\sigma.n) follows from f being an interpretation only when BOTH \sigma and \sigma.n belong to P(\Gamma); prop:soundness-B (lines 108-110) and prop:soundness-4r (lines 194-196) omit requiring \sigma in P(\Gamma).)
~~~~

**Scope**  
Review-time pull request reference other lines (#480)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 816 · unmarked-more-soundness.tex-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/tableaux/more-soundness.tex#L108)

## OLP-e4d79f669b2

**Reported** · notation

content/normal-modal-logic/tableaux/more-soundness.tex · line 197

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Since $\mSat{M}{\Box !B}[f(\sigma).n]$, $\mSat{M}{!B}[w]$.
~~~~

**Correction or proposal**

~~~~text
Replace $f(\sigma).n$ on line 198 with $f(\sigma.n)$.
~~~~

**Evidence**

~~~~text
Misparenthesizes f(\sigma.n) as f(\sigma).n in the 4r\Box soundness proof. (f maps prefixes to worlds in W, so appending '.n' to the world f(\sigma) is ill-typed; lines 194 and 197 correctly write f(\sigma.n).)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L198)

**Attribution**  
bn, es, ta, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 817 · BN-SRC-374, ES-FORM-13-17, F9-EN-M22-021 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/tableaux/more-soundness.tex#L197)

## OLP-11336448c3e

**Reported** · mathematics

content/normal-modal-logic/tableaux/more-soundness.tex · line 200

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The branch is expanded by applying 4r$\Diamond$ to $\sFmla{\False}{\Diamond !B}[\sigma.n] \in \Gamma$: \iftag{probDiamond}{Exercise.}{This results in a new !!{signed formula}~$\sFmla{\True}{\Box!B}[\sigma]$ on the branch.
~~~~

**Correction or proposal**

~~~~text
Replace $\sFmla{\True}{\Box!B}[\sigma]$ on line 204 with $\sFmla{\False}{\Diamond!B}[\sigma]$.
~~~~

**Evidence**

~~~~text
Copy-paste error from 4r\Box: states the conclusion of 4r\Diamond is \sFmla{\True}{\Box !B}[\sigma] instead of \sFmla{\False}{\Diamond !B}[\sigma]. (tab:more-rules line 88 and the conclusion of the same proof on line 212 both have \sFmla{\False}{\Diamond !B}[\sigma].)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L204)

**Attribution**  
bn, es, ta, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 818 · BN-SRC-375, ES-FORM-13-18, F9-EN-M22-022 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/tableaux/more-soundness.tex#L200)

## OLP-54261ee04ce

**Reported** · notation

content/normal-modal-logic/tableaux/rules-for-K.tex · line 11

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\olsection{Rules for \Ax{K}}
~~~~

**Correction or proposal**

~~~~text
Replace \Ax{K} with \Log{K} on lines 11 and 167.
~~~~

**Evidence**

~~~~text
Uses the axiom macro \Ax{K} (roman K) instead of the logic/system macro \Log{K} (boldface K) in the section title and table caption. (open-logic-config.sty defines \Log as boldface (for logics) and \Ax as roman (for axioms); soundness.tex, completeness.tex, and countermodels.tex all use \Log{K} for the system.)
~~~~

**Scope**  
Review-time pull request reference other lines (#480)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 819 · BN-SRC-728, TR-CARRIED-BN-SRC-728 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/tableaux/rules-for-K.tex#L11)

## OLP-2aad9d1d517

**Reported** · wording

content/normal-modal-logic/tableaux/rules-for-K.tex · line 18

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
then $!A$ and $!B$ are true at~$\sigma$ (and not at any other world).
~~~~

**Correction or proposal**

~~~~text
Replace '(and not at any other world)' with '(and not necessarily at any other world)'.
~~~~

**Evidence**

~~~~text
Spanish softened '(and not at any other world)' to clarify that truth at $\sigma$ does not entail truth at other worlds. ($!A \land !B$ being true at $\sigma$ does not forbid $!A$ and $!B$ from also being true at other worlds.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L19)

**Attribution**  
es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 820 · ES-FORM-13-19, F8-EN-FIDELITY-CM2-017, TR-CARRIED-ES-FORM-13-19 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/tableaux/rules-for-K.tex#L18)

## OLP-6da6970e3e1

**Reported** · notation

content/normal-modal-logic/tableaux/rules-for-K.tex · line 199

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
[\pFmla{\False}{\lnot\formula{A}}{1.1}, just = {\TRule{\False}{\Diamond}[4]} [\pFmla{\True}{\formula{A}}{1.1}, just ={\TRule{\True}{\lnot}[5]}, close]
~~~~

**Correction or proposal**

~~~~text
Change \TRule{\True}{\lnot}[5] on line 203 to \TRule{\False}{\lnot}[5].
~~~~

**Evidence**

~~~~text
Line 6 of the first prvDiamond-only invalid tableau cites \TRule{\True}{\lnot}[5] instead of \TRule{\False}{\lnot}[5] when expanding line 5 (\False \lnot A). (Line 5 is \pFmla{\False}{\lnot\formula{A}}{1.1}; deriving \pFmla{\True}{\formula{A}}{1.1} from it uses \TRule{\False}{\lnot} per tab:prop-rules (cf. line 237).)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L203)

**Attribution**  
bn, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 823 · BN-SRC-727, F8-EN-FIDELITY-CM2-018, TR-CARRIED-BN-SRC-727 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/tableaux/rules-for-K.tex#L199)

## OLP-a8e41c75760

**Reported** · notation

content/normal-modal-logic/tableaux/rules-for-K.tex · line 230

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
[\pFmla{\False}{\Box \formula{A}}{1}, just = \TAss [\pFmla{\False}{\formula{A}}{1.1}, just = {\TRule{\True}{\Box}[2]}
~~~~

**Correction or proposal**

~~~~text
Change \TRule{\True}{\Box}[2] on line 231 to \TRule{\False}{\Box}[2].
~~~~

**Evidence**

~~~~text
Line 3 of the second prvBox-only invalid tableau cites \TRule{\True}{\Box}[2] instead of \TRule{\False}{\Box}[2] when expanding line 2 (\False \Box A). (Line 2 is \pFmla{\False}{\Box \formula{A}}{1} and line 3 is \pFmla{\False}{\formula{A}}{1.1}, which is an application of \TRule{\False}{\Box} (the very rule whose new-prefix restriction this example illustrates).)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L231)

**Attribution**  
bn, es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 824 · BN-SRC-371, ES-FORM-13-21, F8-EN-FIDELITY-CM2-019, TR-CARRIED-BN-SRC-371 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/tableaux/rules-for-K.tex#L230)

## OLP-4ce138d4abc

**Reported** · mathematics

content/normal-modal-logic/tableaux/rules-for-K.tex · line 71

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\caption{Prefixed !!{tableau} rules for the propositional connectives} \ollabel{tab:prop-rules} \end{table} The closure condition is the same as for ordinary !!{tableau}s, although we require that not just the !!{formula}s but also the prefixes must match. So a branch is closed if it contains both \[ \sFmla{\True}{!A}[\sigma] \quad\text{and}\quad \sFmla{\False}{!A}[\sigma] \] for some prefix $\sigma$ and !!{formula}~$!A$.
~~~~

**Correction or proposal**

~~~~text
Add closure conditions for \sFmla{\True}{\lfalse}[\sigma] and \sFmla{\False}{\ltrue}[\sigma] and branching rules for \liff guarded by prvFalse, prvTrue, prvIff.
~~~~

**Evidence**

~~~~text
BN-V2-NML-081 addition of \iftag{prvFalse}, \iftag{prvTrue}, and \iftag{prvIff} closure/branching rules because English omits rules/closure conditions for \lfalse, \ltrue, and \liff. (open-logic-config.sty line 1593 enables prvFalse, prvTrue, prvIff by default and language-modal-logic.tex makes them primitive operators, yet rules-for-K.tex provides no tableau rules or closure rules for them.)
~~~~

**Scope**  
Review-time pull request reference other lines (#480)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 821 · unmarked-rules-for-K.tex-1, TR-CARRIED-unmarked-rules-for-K.tex-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/tableaux/rules-for-K.tex#L71)

## OLP-1c3de00e3e6

**Reported** · mathematics

content/normal-modal-logic/tableaux/rules-for-K.tex · line 86

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
So a branch is closed if it contains both \[ \sFmla{\True}{!A}[\sigma] \quad\text{and}\quad \sFmla{\False}{!A}[\sigma] \] for some prefix $\sigma$ and !!{formula}~$!A$.
~~~~

**Correction or proposal**

~~~~text
Add tagged rules/closure conditions for $\liff$, $\lfalse$, and $\ltrue$ when prvIff, prvFalse, or prvTrue is active.
~~~~

**Evidence**

~~~~text
Spanish added tagged paragraphs specifying the prefixed rules for $\liff$ and closure conditions for $\lfalse$ and $\ltrue$. (The section omits prefixed rules for $\liff$ and closure for $\sFmla{\True}{\lfalse}[\sigma]$ and $\sFmla{\False}{\ltrue}[\sigma]$.)
~~~~

**Scope**  
Review-time pull request reference other lines (#480)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 822 · ES-FORM-13-20, TR-CARRIED-ES-FORM-13-20 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/tableaux/rules-for-K.tex#L86)

## OLP-3bf03fa0aec

**Reported** · mathematics

content/normal-modal-logic/tableaux/soundness.tex · line 119

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\tagfalse{prvDiamond}
~~~~

**Correction or proposal**

~~~~text
Remove \tagfalse{prvDiamond} on line 119.
~~~~

**Evidence**

~~~~text
Hardcodes \tagfalse{prvDiamond} inside the proof of thm:tableau-soundness (line 119), unconditionally suppressing the \iftag{prvDiamond} soundness cases on lines 188-220 even when Diamond is primitive. (With \tagfalse{prvDiamond} on line 119, lines 188-220 (\TRule{\True}{\Diamond} and \TRule{\False}{\Diamond} soundness cases) are never typeset in any build, even when prvDiamond is true.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L119)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 826 · BN-SRC-729, ES-FORM-13-23 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/tableaux/soundness.tex#L119)

## OLP-1f44e23d05a

**Reported** · notation

content/normal-modal-logic/tableaux/soundness.tex · line 140

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item The branch is expanded by applying $\TRule{\False}{\lor}$ to $\sFmla{\False}{!B \lor !C} \in \Gamma$: Exercise.
~~~~

**Correction or proposal**

~~~~text
Change $\sFmla{\False}{!B \lor !C}$ on line 141 to $\sFmla{\False}{!B \lor !C}[\sigma]$.
~~~~

**Evidence**

~~~~text
Omits the prefix [\sigma] on \sFmla{\False}{!B \lor !C}. (Every element of the branch \Gamma is a prefixed signed formula; all other cases in the same enumeration include [\sigma].)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L141)

**Attribution**  
bn, es, ta, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 827 · BN-SRC-372, ES-FORM-13-24, F9-EN-M22-018 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/tableaux/soundness.tex#L140)

## OLP-d1ef3802dd6

**Reported** · notation

content/normal-modal-logic/tableaux/soundness.tex · line 164

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item The branch is expanded by applying $\TRule{\False}{\Box}$ to $\sFmla{\False}{\Box !B}[\sigma] \in \Gamma$: \iftag{probBox}{Exercise.}{This results in a new !!{signed formula}~$\sFmla{\False}{!A}[\sigma.n]$,
~~~~

**Correction or proposal**

~~~~text
Replace $\sFmla{\False}{!A}[\sigma.n]$ on line 168 with $\sFmla{\False}{!B}[\sigma.n]$.
~~~~

**Evidence**

~~~~text
Writes formula letter !A instead of !B in the conclusion \sFmla{\False}{!A}[\sigma.n] of the \TRule{\False}{\Box} case. (The premise is \sFmla{\False}{\Box !B}[\sigma] and lines 173, 178, 182, 185 all use !B.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L168)

**Attribution**  
bn, es, ta, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 828 · BN-SRC-367, ES-FORM-13-25, F9-EN-M22-019 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/tableaux/soundness.tex#L164)

## OLP-e61528a2b94

**Reported** · mathematics

content/normal-modal-logic/tableaux/soundness.tex · line 177

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Since $\mSat/{M}{\Box !B}[f(\sigma)]$, there is a $w \in W$ such that $Rf(\sigma)w$ and $\mSat/{M}{!B}[w]$. Let $f'$ be like $f$, except that $f'(\sigma.n) = w$. Since $f'(\sigma) = f(\sigma)$ and $Rf(\sigma)w$, we have $Rf'(\sigma)f'(\sigma.n)$, so $f'$ is an interpretation of $P(\Gamma) \cup \{\sigma.n\}$.
~~~~

**Correction or proposal**

~~~~text
Restrict thm:tableau-soundness to prefix-closed initial sets (e.g., tableaux starting from a single root prefix 1), or strengthen 'new' so no extension of \sigma.n occurs on the branch.
~~~~

**Evidence**

~~~~text
For an arbitrary prefixed set Gamma (not prefix-closed), extending f to a fresh \sigma.n does not ensure f' is an interpretation if some longer extension \sigma.n.m is already in P(Gamma). (Let \Gamma = {F []p[1], T q[1.1.1]}, W={w0,w1,w2}, R={(w0,w1)}, V(p)=empty, V(q)={w2}, f(1)=w0, f(1.1.1)=w2; then 1.1 is not in P(\Gamma), but setting f'(1.1)=w1 fails Rf'(1.1)f'(1.1.1) since (w1,w2) is not in R.)
~~~~

**Scope**  
Review-time pull request reference other lines (#480)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 829 · BN-SRC-730 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/tableaux/soundness.tex#L177)

## OLP-ce4db815ff0

**Reported** · notation

content/normal-modal-logic/tableaux/soundness.tex · line 188

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item The branch is expanded by applying $\TRule{\True}{\Diamond}$ to $\sFmla{\True}{\Diamond !B}[\sigma] \in \Gamma$: \iftag{probDiamond}{Exercise.}{This results in a new !!{signed formula}~$\sFmla{\True}{!A}[\sigma.n]$,
~~~~

**Correction or proposal**

~~~~text
Replace $\sFmla{\True}{!A}[\sigma.n]$ on line 192 with $\sFmla{\True}{!B}[\sigma.n]$.
~~~~

**Evidence**

~~~~text
Writes formula letter !A instead of !B in the conclusion \sFmla{\True}{!A}[\sigma.n] of the \TRule{\True}{\Diamond} case. (The premise is \sFmla{\True}{\Diamond !B}[\sigma] and lines 197, 202, 206, 209 all use !B.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L192)

**Attribution**  
bn, es, ta, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 830 · BN-SRC-369, ES-FORM-13-26, F9-EN-M22-020 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/tableaux/soundness.tex#L188)

## OLP-1ff97c69fae

**Reported** · mathematics

content/normal-modal-logic/tableaux/soundness.tex · line 222

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Now let's consider the possible inferences with two premises.
~~~~

**Correction or proposal**

~~~~text
Replace 'with only one premise' / 'with two premises' with 'non-branching inferences' / 'branching inferences' (or 'with one branch' / 'splitting into two branches').
~~~~

**Evidence**

~~~~text
Mislabels non-branching vs. branching tableau rules as inferences with 'only one premise' vs. 'two premises'. (Every tableau rule in tab:prop-rules and tab:rules-K has a single premise \sFmla{S}{!A}[\sigma]; the second list (\False\land, \True\lor, \True\lif) consists of rules that split a branch into two conclusions, not two-premise rules.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L222)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 831 · BN-SRC-731, ES-FORM-13-27 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/tableaux/soundness.tex#L222)

## OLP-8c743e6a355

**Reported** · mathematics

content/normal-modal-logic/tableaux/soundness.tex · line 236

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item The branch is expanded by applying $\TRule{\True}{\lif}$ to $\sFmla{\True}{!B \lif !C}[\sigma] \in \Gamma$: Exercise. \end{enumerate} \end{proof}
~~~~

**Correction or proposal**

~~~~text
Add soundness cases for \lfalse, \ltrue, and \liff guarded by prvFalse, prvTrue, prvIff.
~~~~

**Evidence**

~~~~text
BN-V2-NML-082 addition of \iftag{prvFalse}, \iftag{prvTrue}, and \iftag{prvIff} soundness cases at the end of thm:tableau-soundness because English omits \lfalse, \ltrue, and \liff. (open-logic-config.sty line 1593 enables prvFalse, prvTrue, prvIff by default; omitting their soundness cases leaves thm:tableau-soundness incomplete for the default basic modal language.)
~~~~

**Scope**  
Review-time pull request reference other lines (#480)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 832 · unmarked-soundness.tex-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/tableaux/soundness.tex#L236)

## OLP-4e307ef5301

**Reported** · mathematics

content/normal-modal-logic/tableaux/soundness.tex · line 252

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
We want to show that $\Gamma \Entails !A$. Suppose not, so for some $\mModel{M}$ and $w$, $\mSat{M}{!B_i}[w]$ for $i=1$, \dots,~$n$, but $\mSat/{M}{!A}[w]$. Let $f(1) = w$; then $f$ is an interpretation of~$P(\Delta)$ into~$\mModel{M}$, and $\mModel{M}$ satisfies~$\Delta$ with respect to~$f$. But by \olref{thm:tableau-soundness}, $\Delta$ is unsatisfiable since it has a closed !!{tableau}, a contradiction. So we must have $\Gamma \Proves !A$ after all.
~~~~

**Correction or proposal**

~~~~text
Replace $\Gamma \Proves !A$ on line 261 with $\Gamma \Entails !A$.
~~~~

**Evidence**

~~~~text
Concludes $\Gamma \Proves !A$ (the hypothesis) instead of $\Gamma \Entails !A$ (the claim being proved) at the end of cor:entailment-soundness. (cor:entailment-soundness proves 'If \Gamma \Proves !A then \Gamma \Entails !A' by assuming not (\Gamma \Entails !A) on line 255 and deriving a contradiction, which establishes \Gamma \Entails !A.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L261)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 833 · BN-SRC-370 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/tableaux/soundness.tex#L252)

## OLP-4b00fa8ec16

**Reported** · mathematics

content/normal-modal-logic/tableaux/soundness.tex · line 261

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
So we must have $\Gamma \Proves !A$ after all.
~~~~

**Correction or proposal**

~~~~text
Replace $\Gamma \Proves !A$ with $\Gamma \Entails !A$.
~~~~

**Evidence**

~~~~text
Spanish replaced $\Gamma \Proves !A$ with $\Gamma \Entails !A$ at the end of the proof of \olref{cor:entailment-soundness}. (The corollary assumes $\Gamma \Proves !A$ and proves $\Gamma \Entails !A$ by contradiction.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L261)

**Attribution**  
es, ta, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 834 · ES-FORM-13-28, F9-EN-M22-023 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/tableaux/soundness.tex#L261)

## OLP-04ce4cd5258

**Reported** · mathematics

content/normal-modal-logic/tableaux/soundness.tex · line 83

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{thm}[Soundness] \ollabel{thm:tableau-soundness} If $\Gamma$ has a closed !!{tableau}, $\Gamma$ is unsatisfiable. \end{thm}
~~~~

**Correction or proposal**

~~~~text
Assume all assumptions in $\Gamma$ share prefix $1$ (or that $P(\Gamma)$ is prefix-closed) so that a new prefix $\sigma.n$ has no extensions already in $P(\Gamma)$.
~~~~

**Evidence**

~~~~text
Spanish restricted $\Gamma$ to assumptions with prefix $1$ and added a prefix-closure paragraph at the start of the proof. (If $\Gamma$ contained prefix $1.1.1$ without $1.1$, choosing $f'(1.1) = w$ could violate $Rf'(1.1)f'(1.1.1)$.)
~~~~

**Scope**  
Review-time pull request reference other lines (#480)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 825 · ES-FORM-13-22 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/normal-modal-logic/tableaux/soundness.tex#L83)
