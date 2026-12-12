# Open Logic Project · Proof theory

Open Logic Project contributors

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

120 reported

## OLP-29858024684

**Reported** · mathematics

content/proof-theory/cut-elimination/ce-largest.tex · line 117

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Suppose $!A$ is atomic. Observe that by the condition that all \CutCS{} inferences in~$\pi_1$ and $\pi_2$ must have rank $< \depth{!A} = 0$, there can be no \CutCS{} inferences in~$\pi_1$ or~$\pi_2$. We show that $\Gamma \Sequent \Delta$ has a cut-free proof by induction on $\pheight{\pi_2}$. If $\pheight{\pi_2} = 0$, then $!A, \Gamma \Sequent \Delta$ is an axiom. If $!A$ is not principal, some atomic $!C$ is !!a{element} of both~$\Gamma$ and $\Delta$, and $\Gamma \Sequent \Delta$ itself is an axiom. If $!A$ is principal, then $\Delta = \Delta, !A$.
~~~~

**Correction or proposal**

~~~~text
Account for the falsum axiom \lfalse, \Gamma' \Sequent \Delta' (if \lfalse in \Gamma then \Gamma \Sequent \Delta is an axiom; if !A === \lfalse delete \lfalse from the succedent of \pi_1 as in ce-topmost.tex Alternative Case B).
~~~~

**Evidence**

~~~~text
Omits the \lfalse axiom schema \lfalse, \Gamma' \Sequent \Delta' of G3c both when \lfalse in \Gamma and when !A === \lfalse. (rules-G3c.tex line 12 includes the axiom \lfalse, \Gamma \Sequent \Delta; when !A === \lfalse (depth 0) or \lfalse in \Gamma, !A, \Gamma \Sequent \Delta is an axiom without any atomic !C appearing in both \Gamma and \Delta.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L122)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 836 · BN-SRC-867, TR-CARRIED-BN-SRC-867 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/cut-elimination/ce-largest.tex#L117)

## OLP-0d5d5a1d25e

**Reported** · mathematics

content/proof-theory/cut-elimination/ce-largest.tex · line 122

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If $!A$ is not principal, some atomic $!C$ is !!a{element} of both~$\Gamma$ and $\Delta$, and $\Gamma \Sequent \Delta$ itself is an axiom. If $!A$ is principal, then $\Delta = \Delta, !A$.
~~~~

**Correction or proposal**

~~~~text
Replace \Delta = \Delta, !A with \Delta = \Delta', !A and handle the \lfalse axiom case.
~~~~

**Evidence**

~~~~text
ERRATA_APPLIED record overlapping BN-SRC-514 (\Delta = \Delta, !A) and BN-SRC-867 (omitted \lfalse axiom case). (At a699128f line 126 still reads $\Delta = \Delta, !A$ and lines 122-129 still omit the \lfalse axiom case.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L122)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 837 · EFR-225, TR-CARRIED-EFR-225 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/cut-elimination/ce-largest.tex#L122)

## OLP-7da9da8f3cf

**Reported** · notation

content/proof-theory/cut-elimination/ce-largest.tex · line 125

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If $!A$ is principal, then $\Delta = \Delta, !A$. In this case, $\pi_1$ ends in $\Gamma \Sequent \Delta', !A, !A$.
~~~~

**Correction or proposal**

~~~~text
Replace $\Delta = \Delta, !A$ on line 126 with $\Delta = \Delta', !A$.
~~~~

**Evidence**

~~~~text
Writes the impossible multiset equation $\Delta = \Delta, !A$ instead of $\Delta = \Delta', !A$. (A finite multiset \Delta cannot equal \Delta, !A (which has strictly greater multiplicity of !A), and the very next sentence immediately uses \Delta'.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L124)

**Attribution**  
bn, es, ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 838 · BN-SRC-514, FR-B-138, F9-EN-PT-LARGEST-MISSING-PRIME, TR-CARRIED-BN-SRC-514 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/cut-elimination/ce-largest.tex#L125)

## OLP-01e84415779

**Reported** · mathematics

content/proof-theory/cut-elimination/ce-largest.tex · line 132

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\olref[seq][adm]{prop:weak-G3c-adm} applied to~$\pi_1$ and $\pi_2$ yields !!{proof}s of $\Gamma, \Gamma', \Pi \Sequent \Delta, \Delta', \Lambda, !A$ and $!A, \Gamma, \Gamma', \Pi \Sequent \Delta, \Delta', \Lambda$, to which the induction hypothesis applies.
~~~~

**Correction or proposal**

~~~~text
Replace 'applied to \pi_1 and \pi_2' with 'applied to \pi_1 and the immediate subproof of \pi_2 ending in that premise'.
~~~~

**Evidence**

~~~~text
Applies weakening to the entire proof \pi_2 instead of to the immediate subproof of \pi_2 ending in the premise $!A, \Gamma', \Pi \Sequent \Delta', \Lambda$. (Weakening \pi_2 itself preserves height \pheight{\pi_2} (not strictly smaller) and yields $!A, \Gamma, \dots$ rather than the premise's subproof, so the induction hypothesis on \pheight{\pi_2} cannot apply to weakened \pi_2.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L133)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 839 · BN-SRC-864, ES-FORM-13-30, TR-CARRIED-BN-SRC-864 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/cut-elimination/ce-largest.tex#L132)

## OLP-bde72c88d49

**Reported** · mathematics

content/proof-theory/cut-elimination/ce-largest.tex · line 221

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
By \olref{lem:inv-G3c-cut}, there is !!a{proof}~$\pi_1'$ of $\Gamma \Sequent \Delta, !B(c)$.
~~~~

**Correction or proposal**

~~~~text
Specify that $c$ is fresh and the eigenvariables of $\pi_1'$ avoid all instantiation terms $t$ used in $\pi_2$.
~~~~

**Evidence**

~~~~text
Spanish added freshness conditions on $c$ and the eigenvariables of $\pi_1'$ relative to the instantiation terms $t$ in $\pi_2$ so that $\Subst{\pi_1'}{t}{c}$ is well-formed. (Applying $\Subst{\pi_1'}{t}{c}$ requires $c$ not to occur in $\Gamma, \Delta$ and $t$ not to contain any eigenvariable of $\pi_1'$.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L221)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 840 · ES-FORM-13-31, TR-CARRIED-ES-FORM-13-31 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/cut-elimination/ce-largest.tex#L221)

## OLP-6a5f3fcfba4

**Reported** · mathematics

content/proof-theory/cut-elimination/ce-largest.tex · line 271

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
and add $\Gamma$ to the left and $\Delta$ to the right of every sequent below it.
~~~~

**Correction or proposal**

~~~~text
Note that for context-sharing binary rules below the replacement, the other premise subproof must also be weakened with $\Gamma$ on the left and $\Delta$ on the right.
~~~~

**Evidence**

~~~~text
Spanish added that at two-premise rules below the replaced inference, the sibling premise must also be weakened by $\Gamma \Sequent \Delta$ to preserve shared contexts. (Binary rules in $\Log{G3c}$ share contexts across both premises, so weakening only one premise breaks rule validity.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L272)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 841 · ES-FORM-13-32, TR-CARRIED-ES-FORM-13-32 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/cut-elimination/ce-largest.tex#L271)

## OLP-1e503418d9e

**Reported** · mathematics

content/proof-theory/cut-elimination/ce-largest.tex · line 274

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
We have replaced one cut on $\lforall[x][!B(x)]$ with (possibly many) cuts on $!B(t)$, but these are all of lower rank. Any cuts already occurring in $\pi_1$ or $\pi_2$ remain present, but they are also all of lower rank. \end{enumerate} \end{proof}
~~~~

**Correction or proposal**

~~~~text
Add item 6 for $!A \ident \lexists[x][!B(x)]$ (dual to item 5, or leave it explicitly as an exercise).
~~~~

**Evidence**

~~~~text
Omits the existential quantifier case $!A \ident \lexists[x][!B(x)]$ entirely from the case split in the proof of lem:max-cut-red-G3c (even the exercise for it on lines 305-308 is commented out). (G3c has six logical operators (\lnot, \lor, \land, \lif, \lforall, \lexists), but the enumeration in lem:max-cut-red-G3c lines 147-282 covers only five and omits \lexists entirely (contrast ce-topmost.tex line 565).)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L281)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 842 · EFR-226, TR-CARRIED-EFR-226 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/cut-elimination/ce-largest.tex#L274)

## OLP-4921ac62dfa

**Reported** · mathematics

content/proof-theory/cut-elimination/ce-largest.tex · line 274

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The end-sequent of the resulting !!{proof} (and it now is a correct !!{proof}) is of the form $\Gamma, \dots, \Gamma \Sequent \Delta, \dots, \Delta$. Apply admissibility of contraction to turn it into !!a{proof} of~$\Gamma \Sequent \Delta$ and replace $\pi$ with it.
~~~~

**Correction or proposal**

~~~~text
Note (or establish via lem:inv-G3c-cut) that admissibility of contraction extends to G3c + CutCS without introducing cuts of rank >= n.
~~~~

**Evidence**

~~~~text
Applies cut-free contraction admissibility (prop:G3c-cont-adm) to a proof containing cuts of rank < n without noting/proving that contraction is admissible in G3c + CutCS without increasing cut rank. (prop:G3c-cont-adm in invertibility.tex was proved only for cut-free G3c proofs; the proof being contracted on line 276 contains newly inserted cuts on !B(t) and existing cuts from \pi_1, \pi_2.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L273)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 843 · EFR-227, FR-B-140, TR-CARRIED-EFR-227 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/cut-elimination/ce-largest.tex#L274)

## OLP-2bf5ffcc676

**Reported** · mathematics

content/proof-theory/cut-elimination/ce-largest.tex · line 280

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Any cuts already occurring in $\pi_1$ or $\pi_2$ remain present, but they are also all of lower rank. \end{enumerate}
~~~~

**Correction or proposal**

~~~~text
Add the dual item for $!A \ident \lexists[x][!B(x)]$ (or leave it explicitly as an exercise).
~~~~

**Evidence**

~~~~text
The case $!A \ident \lexists[x][!B(x)]$ is completely absent from the active proof of \olref{lem:max-cut-red-G3c}. (The enumerate list covers $\lnot, \lor, \land, \lif, \lforall$ and omits $\lexists$ (its exercise is commented out below).)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L280)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 844 · FR-B-139, TR-CARRIED-FR-B-139 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/cut-elimination/ce-largest.tex#L280)

## OLP-6116fab8fd3

**Reported** · mathematics

content/proof-theory/cut-elimination/ce-largest.tex · line 29

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
and (b)~the number of \CutCS{} inferences as well as their ranks is the same in~$\pi'$ (and $\pi''$) as in~$\pi$.
~~~~

**Correction or proposal**

~~~~text
State that \pi' (and \pi'') has no more \CutCS{} inferences than \pi (or at most the same maximal cut rank / cut ranks drawn from those of \pi).
~~~~

**Evidence**

~~~~text
Claims inverted proofs \pi' (and \pi'') have the exact same number of \CutCS{} inferences and ranks as \pi, which fails when R is a two-premise rule and taking one immediate subproof discards cuts in the other branch. (Let \pi end in \LeftR{\lor} with left subproof \pi_1 having 1 cut of rank 3 and right subproof \pi_2 having 0 cuts; inverting \LeftR{\lor} gives \pi'' = \pi_2 with 0 cuts, not 1 cut of rank 3.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L29)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 835 · BN-SRC-513, ES-FORM-13-29, TR-CARRIED-BN-SRC-513 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/cut-elimination/ce-largest.tex#L29)

## OLP-26616a0683a

**Reported** · notation

content/proof-theory/cut-elimination/ce-topmost.tex · line 106

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
In the second case, $\pi_2$ is !!a{proof} of $\Gamma \Sequent \Delta', !A, !A$ and by admissibility of \RightR{\Contraction} we get !!a{proof} of $\Gamma \Sequent \Delta$.
~~~~

**Correction or proposal**

~~~~text
Replace $\pi_2$ on line 107 with $\pi_1$.
~~~~

**Evidence**

~~~~text
Writes $\pi_2$ instead of $\pi_1$ for the subproof ending in $\Gamma \Sequent \Delta', !A, !A$. (By lines 42-46, $\pi_1$ proves $\Gamma \Sequent \Delta, !A$ (which equals $\Gamma \Sequent \Delta', !A, !A$ when $\Delta = \Delta', !A$), while $\pi_2$ proves $!A, \Gamma \Sequent \Delta$.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L107)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 847 · BN-SRC-518, ES-FORM-13-35, TR-CARRIED-BN-SRC-518 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/cut-elimination/ce-topmost.tex#L106)

## OLP-72850d8d447

**Reported** · notation

content/proof-theory/cut-elimination/ce-topmost.tex · line 166

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\RightLabel{$R$} \UnaryInf$\Gamma, \fCenter \Delta', !D, !D$
~~~~

**Correction or proposal**

~~~~text
Remove the comma after \Gamma on line 167 so it reads $\Gamma \fCenter \Delta', !D, !D$.
~~~~

**Evidence**

~~~~text
Stray trailing comma after \Gamma before \fCenter in the permuted schematic proof diagram. (The rule R eliminates \Pi from the antecedent \Gamma, \Pi, leaving just \Gamma before \fCenter (not '\Gamma,').)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L167)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 848 · BN-SRC-519, ES-FORM-13-36, TR-CARRIED-BN-SRC-519 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/cut-elimination/ce-topmost.tex#L166)

## OLP-bd6dc481e99

**Reported** · mathematics

content/proof-theory/cut-elimination/ce-topmost.tex · line 251

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\Deduce$\lexists[x][!B(x)], \Gamma' \fCenter \Delta, !A$ \AxiomC{} \RightLabel{$\pi_3$} \Deduce$!A, !B(c), \Gamma' \fCenter \Delta$ \RightLabel{$\LeftR{\lexists}$} \UnaryInf$!A, \lexists[x][!B(x)], \Gamma' \fCenter \Delta$ \RightSubproofLabel{$\pi_2$} \RightLabel{\CutCS} \BinaryInf$\Gamma' \fCenter \Delta$
~~~~

**Correction or proposal**

~~~~text
Change line 260 from $\Gamma' \fCenter \Delta$ to $\lexists[x][!B(x)], \Gamma' \fCenter \Delta$.
~~~~

**Evidence**

~~~~text
Drops $\lexists[x][!B(x)]$ from the antecedent of the \CutCS{} conclusion in the \LeftR{\lexists} Case C diagram. (Both premises of \CutCS{} have shared antecedent $\lexists[x][!B(x)], \Gamma'$, and the permuted proof (lines 274, 280) derives $\lexists[x][!B(x)], \lexists[x][!B(x)], \Gamma' \fCenter \Delta$ and contracts to $\lexists[x][!B(x)], \Gamma' \fCenter \Delta$.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L260)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 849 · BN-SRC-520, TR-CARRIED-BN-SRC-520 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/cut-elimination/ce-topmost.tex#L251)

## OLP-da1e90c8106

**Reported** · mathematics

content/proof-theory/cut-elimination/ce-topmost.tex · line 256

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\UnaryInf$!A, \lexists[x][!B(x)], \Gamma' \fCenter \Delta$ \RightSubproofLabel{$\pi_2$} \RightLabel{\CutCS} \BinaryInf$\Gamma' \fCenter \Delta$
~~~~

**Correction or proposal**

~~~~text
Replace \BinaryInf$\Gamma' \fCenter \Delta$ with \BinaryInf$\lexists[x][!B(x)], \Gamma' \fCenter \Delta$.
~~~~

**Evidence**

~~~~text
Spanish restored the missing formula $\lexists[x][!B(x)]$ in the conclusion of \CutCS. (Both premises of \CutCS share $\lexists[x][!B(x)], \Gamma'$ in the antecedent context, so $\lexists[x][!B(x)]$ must appear in the conclusion.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L260)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 850 · ES-FORM-13-37, TR-CARRIED-ES-FORM-13-37 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/cut-elimination/ce-topmost.tex#L256)

## OLP-1abad804104

**Reported** · notation

content/proof-theory/cut-elimination/ce-topmost.tex · line 322

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\[ \AxiomC{} \RightLabel{$\pi_1''$} \Deduce$\Gamma \fCenter \Delta, !B \land !C, !C, !A$ \AxiomC{} \RightLabel{$\pi_4'$} \Deduce$!A, \Gamma \fCenter \Delta', !B \land !C, !C$ \RightLabel{\CutCS} \BinaryInf$\Gamma \fCenter \Delta', !B \land !C, !C$ \DisplayProof \] Here, the \Log{G3c} !!{proof}s $\pi_1'$ and $\pi_1''$ are obtained by !!{height}-preserving weakening (\olref[seq][adm]{prop:weak-G3c-adm}) from~$\pi_1$ (once weakening on the right with $!B$, and once with $!C$). The !!{proof}s $\pi_3'$ and~$\pi_4'$ are obtained from $\pi_3$ and~$\pi_4$ also by !!{height}-preserving weakening from $\pi_3$ and~$\pi_4$, respectively (by weakening with $!B \land !C$ on the right). The inductive hypothesis gives us !!{proof}s~$\pi_5$ and~$\pi_6$ in \Log{G3c} of $\Gamma \fCenter \Delta', !B \land !C, !B$ and $\Gamma \fCenter \Delta', !B \land !C, !C$. We combine these into !!a{proof} of $\Gamma \Sequent \Delta', !B \land !C, !B \land !C$ using the rule~$\RightR{\land}$: \[ \AxiomC{} \RightLabel{$\pi_5$} \Deduce$\Gamma \fCenter \Delta', !B \land !C, !B$ \AxiomC{} \RightLabel{$\pi_6$} \Deduce$\Gamma \fCenter \Delta', !B \land !C, !C$ \RightLabel{\RightR{\land}} \BinaryInf$\Gamma \fCenter \Delta, !B \land !C, !B \land !C$ \DisplayProof \]
~~~~

**Correction or proposal**

~~~~text
Replace $\Delta$ with $\Delta'$ on lines 323 and 352.
~~~~

**Evidence**

~~~~text
Writes $\Delta$ instead of $\Delta'$ in two sequents (lines 323 and 352) of the Case D \RightR{\land} example, where $\Delta = \Delta', !B \land !C$. (Line 323 must share succedent context $\Delta', !B \land !C, !C$ with line 326 for \CutCS{}, and line 352 is the \RightR{\land} conclusion of lines 347 and 350 (which have $\Delta', !B \land !C$, matching prose line 342).)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L323)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 851 · BN-SRC-521, ES-FORM-13-38, TR-CARRIED-BN-SRC-521 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/cut-elimination/ce-topmost.tex#L322)

## OLP-49bf6ddbc88

**Reported** · notation

content/proof-theory/cut-elimination/ce-topmost.tex · line 351

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\RightLabel{\RightR{\land}} \BinaryInf$\Gamma \fCenter \Delta, !B \land !C, !B \land !C$
~~~~

**Correction or proposal**

~~~~text
Replace $\Delta$ with $\Delta'$ to match the premises and the preceding sentence $\Gamma \Sequent \Delta', !B \land !C, !B \land !C$.
~~~~

**Evidence**

~~~~text
Spanish changed $\Delta$ to $\Delta'$ in the conclusion of $\RightR{\land}$. (Both premises have $\Delta'$ on the right, not $\Delta$, and line 342 explicitly states $\Gamma \Sequent \Delta', !B \land !C, !B \land !C$.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L352)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 852 · ES-FORM-13-39, TR-CARRIED-ES-FORM-13-39 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/cut-elimination/ce-topmost.tex#L351)

## OLP-469fbba5db1

**Reported** · mathematics

content/proof-theory/cut-elimination/ce-topmost.tex · line 478

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\RightLabel{$\pi_1'$} \Deduce$!B, \Gamma \fCenter \Delta, !C$ \AxiomC{} \RightLabel{$\pi_2''$} \Deduce$!C, \Gamma \fCenter \Delta$ \RightLabel{\CutCS} \BinaryInf$!B, \Gamma \fCenter \Delta$
~~~~

**Correction or proposal**

~~~~text
Weaken $\pi_2''$ on the left with $!B$ to obtain $!C, !B, \Gamma \fCenter \Delta$ before applying \CutCS{} (as done in ce-largest.tex lines 199-214).
~~~~

**Evidence**

~~~~text
In both Case E item 4 (lines 480-488) and the recap diagram (lines 600-614), applies context-sharing \CutCS{} to premises with mismatched antecedents ($!B, \Gamma$ vs. $\Gamma$), omitting height-preserving weakening of $\pi_2''$ by $!B$. (Context-sharing \CutCS{} requires identical contexts on both premises; without weakening $\pi_2''$ by $!B$, the right premise $!C, \Gamma \Sequent \Delta$ lacks $!B$ in its antecedent.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L484)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 853 · BN-SRC-865, ES-FORM-13-40, TR-CARRIED-BN-SRC-865 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/cut-elimination/ce-topmost.tex#L478)

## OLP-279443151ea

**Reported** · notation

content/proof-theory/cut-elimination/ce-topmost.tex · line 577

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Verify the sub-case of case~D in the proof of \olref{lem:cut-adm-G3c} where $!A$ is not principal in the last inference of~$\pi_1$, which ends in~$\LeftR{\lforall}$.
~~~~

**Correction or proposal**

~~~~text
Change 'case~D' on line 577 to 'case~C'.
~~~~

**Evidence**

~~~~text
Classifies the one-premise rule \LeftR{\lforall} under Case D (two-premise rules) instead of Case C (one-premise rules). (rules-G3c.tex lines 57-60 define \LeftR{\lforall} as a one-premise rule, and ce-topmost.tex line 190 explicitly lists all four quantifier rules under Case C.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L577)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 854 · BN-SRC-866, ES-FORM-13-41, TR-CARRIED-BN-SRC-866 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/cut-elimination/ce-topmost.tex#L577)

## OLP-13fd24b293f

**Reported** · mathematics

content/proof-theory/cut-elimination/ce-topmost.tex · line 596

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\[ \AxiomC{} \RightLabel{$\pi_2'$} \Deduce$\Gamma \fCenter \Delta, !B$ \AxiomC{} \RightLabel{$\pi_1'$} \Deduce$!B, \Gamma \fCenter \Delta, !C$ \AxiomC{} \RightLabel{$\pi_2''$} \Deduce$!C, \Gamma \fCenter \Delta$ \RightLabel{\CutCS} \BinaryInf$!B, \Gamma \fCenter \Delta$ \RightSubproofLabel{$\pi_1''$} \RightLabel{\CutCS} \BinaryInf$!B, \Gamma \fCenter \Delta$ \DisplayProof \]
~~~~

**Correction or proposal**

~~~~text
Change line 613 from \BinaryInf$!B, \Gamma \fCenter \Delta$ to \BinaryInf$\Gamma \fCenter \Delta$.
~~~~

**Evidence**

~~~~text
Leaves an extra copy of the cut formula $!B$ in the conclusion of the lower \CutCS{} in the nested-cut recap diagram. (Cutting $\Gamma \Sequent \Delta, !B$ with $!B, \Gamma \Sequent \Delta$ on cut formula $!B$ eliminates $!B$ and yields $\Gamma \Sequent \Delta$ (as on line 501).)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L607)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 855 · BN-SRC-523, TR-CARRIED-BN-SRC-523 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/cut-elimination/ce-topmost.tex#L596)

## OLP-33f7fb41c72

**Reported** · mathematics

content/proof-theory/cut-elimination/ce-topmost.tex · line 604

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\RightLabel{$\pi_2''$} \Deduce$!C, \Gamma \fCenter \Delta$ \RightLabel{\CutCS} \BinaryInf$!B, \Gamma \fCenter \Delta$ \RightSubproofLabel{$\pi_1''$} \RightLabel{\CutCS} \BinaryInf$!B, \Gamma \fCenter \Delta$
~~~~

**Correction or proposal**

~~~~text
Weaken $\pi_2''$ to $!C, !B, \Gamma \fCenter \Delta$ and replace the final conclusion $!B, \Gamma \fCenter \Delta$ with $\Gamma \fCenter \Delta$.
~~~~

**Evidence**

~~~~text
Spanish weakened $\pi_2''$ with $!B$ on the left and corrected the final \CutCS conclusion from $!B, \Gamma \fCenter \Delta$ to $\Gamma \fCenter \Delta$. (Cutting $\Gamma \fCenter \Delta, !B$ with $!B, \Gamma \fCenter \Delta$ eliminates $!B$ and yields $\Gamma \fCenter \Delta$, not $!B, \Gamma \fCenter \Delta$.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L607)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 856 · ES-FORM-13-42, TR-CARRIED-ES-FORM-13-42 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/cut-elimination/ce-topmost.tex#L604)

## OLP-89d491559ec

**Reported** · notation

content/proof-theory/cut-elimination/ce-topmost.tex · line 69

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The cases where $\cheight{\pi} > 0$ are covered by cases C--D.
~~~~

**Correction or proposal**

~~~~text
Change 'cases C--D' on line 70 to 'cases C--E'.
~~~~

**Evidence**

~~~~text
Says cases C--D cover $\cheight{\pi} > 0$, omitting Case E. (Case E (lines 359-566, where !A is principal in both premises) is part of the $\cheight{\pi} > 0$ inductive step.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L70)

**Attribution**  
bn, es, ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 845 · BN-SRC-517, ES-FORM-13-33, F9-EN-PT-TOPMOST-CASE-RANGE, TR-CARRIED-BN-SRC-517 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/cut-elimination/ce-topmost.tex#L69)

## OLP-a96c0b4991b

**Reported** · mathematics

content/proof-theory/cut-elimination/ce-topmost.tex · line 73

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\paragraph{Case A:} Some $!B$ occurs in both $\Gamma$ and~$\Delta$. Then $\Gamma \Sequent \Delta$ is an axiom (if $!B$~is atomic), or has !!a{proof}~$\pi'$ in \Log{G3c} without \CutCS{} by \olref[seq][ex]{prop:G3c-axioms}. This covers case~(a) of the induction basis, since if $!A$ is not principal in $\Gamma \Sequent \Delta, !A$ or not principal in $!A, \Gamma \Sequent \Delta$ and these are axioms, then some other atomic~$!B$ must occur in both $\Gamma$ and~$\Delta$. It also covers the inductive step if one of the premises is an axiom in which $!A$ is not principal (even if the other premise is the conclusion of a rule). \paragraph{Case B:} Both premises are axioms, and $!A$ is principal and hence atomic. Consider the left premise, $\Gamma \Sequent \Delta, !A$. Since $!A$ is principal, it must occur in $\Gamma$ (otherwise $\Gamma \Sequent \Delta, !A$ wouldn't be an axiom). Similarly, $!A$ must occur in $\Delta$, or else $!A, \Gamma \Sequent \Delta$ wouldn't be an axiom. Thus $!A$ is atomic and occurs in both $\Gamma$ and $\Delta$, i.e., $\Gamma \Sequent \Delta$ is an axiom. This covers case~(b) of the induction basis. \begin{center} Alternative cases A and B \end{center}
~~~~

**Correction or proposal**

~~~~text
Remove the superseded first Cases A and B (which omit G3c's \lfalse, \Gamma' \Sequent \Delta' axiom) or explicitly integrate the \lfalse axiom case into them.
~~~~

**Evidence**

~~~~text
Unmarked BN sentence inserted at line 75 explaining that the first Cases A and B cover only atomic-identity axioms while the falsum-left axiom is handled in Alternative Case B below. (In lines 72-91, Case A claims an axiom with !A non-principal must have an atomic !B in both \Gamma and \Delta, and Case B claims both axioms with !A principal imply !A is in both \Gamma and \Delta; both fail when the axiom is \lfalse, \Gamma' \Sequent \Delta' (handled only in lines 93-121).)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L71)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 846 · unmarked-ce-topmost.tex-1, ES-FORM-13-34, TR-CARRIED-unmarked-ce-topmost.tex-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/cut-elimination/ce-topmost.tex#L73)

## OLP-26dcf790852

**Reported** · notation

content/proof-theory/cut-elimination/interpolation.tex · line 224

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\Deduce$\maeh{!B, \Gamma_1}{\Gamma_2} \fCenter \maeh{\Delta_1}{\Delta_2}$ \BinaryInf$\maeh{!A \lif !B, \Gamma_1}{\Gamma_2} \fCenter \maeh{\Delta_1}{\Delta_2}$
~~~~

**Correction or proposal**

~~~~text
Insert \RightLabel{\LeftR{\lif}} before \BinaryInf.
~~~~

**Evidence**

~~~~text
Spanish added the missing inference rule label \RightLabel{\LeftR{\lif}} to the \BinaryInf inference. (All other proof trees in the lemma label their concluding rule, and this case explicitly treats \LeftR{\lif}.)
~~~~

**Scope**  
Review-time pull request reference other lines (#482)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 858 · ES-FORM-13-44, TR-CARRIED-ES-FORM-13-44 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/cut-elimination/interpolation.tex#L224)

## OLP-34f9ab9d3c8

**Reported** · mathematics

content/proof-theory/cut-elimination/interpolation.tex · line 396

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
That means the term~$t$ can only     be !!a{constant}, i.e., $t \ident b$.
~~~~

**Correction or proposal**

~~~~text
Thus the term~$t$ is a !!{variable} or !!a{constant}. Handle the variable case $t\ident y$ using the same induction-hypothesis interpolant; then consider $t\ident b$.
~~~~

**Evidence**

~~~~text
The absence of function symbols does not remove variable terms. The accepted term grammar explicitly includes every variable.
~~~~

**Scope**  
Review-time pull request reference other lines (#482)

**Attribution**  
ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 859 · F9-EN-PT-INTERPOLATION-VARIABLE-TERM, TR-CARRIED-F9-EN-PT-INTERPOLATION-VARIABLE-TERM · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/cut-elimination/interpolation.tex#L396)

## OLP-1f2aa47fdff

**Reported** · mathematics

content/proof-theory/cut-elimination/interpolation.tex · line 403

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
by replacing all occurrences of~$b$ in~$!C_1$ by !!a{variable}~$y$ we can write $!C_1 \ident \Subst{!C_1'}{b}{y}$
~~~~

**Correction or proposal**

~~~~text
Specify 'a variable $y$ not occurring in $!C_1$'.
~~~~

**Evidence**

~~~~text
Spanish required the variable $y$ to be fresh (not occurring in $!C_1$). (If $y$ already occurred free or bound in $!C_1$, replacing $b$ by $y$ would conflate $b$ with $y$ or suffer variable capture.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L404)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 860 · ES-FORM-13-45, TR-CARRIED-ES-FORM-13-45 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/cut-elimination/interpolation.tex#L403)

## OLP-e8faccaf565

**Reported** · mathematics

content/proof-theory/cut-elimination/interpolation.tex · line 502

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
$\Gamma$ \emph{explicitly defines}~$R$ iff there is some~$!A(x_1, \dots, x_n)$ not containing~$R$ such that
~~~~

**Correction or proposal**

~~~~text
Specify 'some formula $!A(x_1, \dots, x_n)$ in $\Lang L$ not containing $R$'.
~~~~

**Evidence**

~~~~text
Spanish added 'in the language $\Lang L$' to require that the defining formula $!A(x_1, \dots, x_n)$ belongs to $\Lang L \setminus \{R\}$. (Explicit definability in $\Lang L$ requires $!A$ to use only non-logical symbols of $\Lang L \setminus \{R\}$.)
~~~~

**Scope**  
Review-time pull request reference other lines (#482)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 861 · ES-FORM-13-46, TR-CARRIED-ES-FORM-13-46 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/cut-elimination/interpolation.tex#L502)

## OLP-99bb2f5a0f8

**Reported** · mathematics

content/proof-theory/cut-elimination/interpolation.tex · line 517

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Let $R'$, $\Gamma'$ be as above and $\Lang L' = \Lang L(\Gamma') = \Lang L \setminus \{R\} \cup \{R'\}$.
~~~~

**Correction or proposal**

~~~~text
Use inclusion $\Lang L(\Gamma') \subseteq (\Lang L(\Gamma) \setminus \{R\}) \cup \{R'\}$ (or define $\Lang L' = (\Lang L \setminus \{R\}) \cup \{R'\}$ without equating it to $\Lang L(\Gamma')$).
~~~~

**Evidence**

~~~~text
Equates $\Lang L(\Gamma')$ (symbols actually occurring in $\Gamma'$) with the declared language $\Lang L \setminus \{R\} \cup \{R'\}$. (By lines 37-39, $\Lang L(\Gamma')$ is the set of symbols occurring in $\Gamma'$; if the declared language $\Lang L$ has an unused predicate $P$, then $P \in (\Lang L \setminus \{R\}) \cup \{R'\}$ while $P \notin \Lang L(\Gamma')$, and if $R$ does not occur in $\Gamma$ then $R' \notin \Lang L(\Gamma')$.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L518)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 862 · BN-SRC-525, ES-FORM-13-47, TR-CARRIED-BN-SRC-525 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/cut-elimination/interpolation.tex#L517)

## OLP-108fe6dcd75

**Reported** · mathematics

content/proof-theory/cut-elimination/interpolation.tex · line 524

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Let $c_1$, \dots,~$c_n$ be !!{constant}s not occurring in~$\Gamma$.
~~~~

**Correction or proposal**

~~~~text
Specify 'distinct !!{constant}s $c_1, \dots, c_n$ not occurring in $\Gamma$'.
~~~~

**Evidence**

~~~~text
Spanish added that the constants $c_1, \dots, c_n$ are distinct. (Re-generalizing $c_1, \dots, c_n$ back to distinct variables $x_1, \dots, x_n$ via $\RightR{\lforall}$ requires $c_1, \dots, c_n$ to be pairwise distinct.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L524)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 863 · ES-FORM-13-48, TR-CARRIED-ES-FORM-13-48 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/cut-elimination/interpolation.tex#L524)

## OLP-d79a988328d

**Reported** · mathematics

content/proof-theory/cut-elimination/interpolation.tex · line 532

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Since $\Lang L(!A) = \Lang L_1 \cap \Lang L_2 = \Lang L(\Gamma) \setminus \{R\}$, $!A$~does not contain~$R$.
~~~~

**Correction or proposal**

~~~~text
State that Maehara's Lemma gives an interpolant $!A(c_1,\dots,c_n)$ with $\Lang L(!A(c_1,\dots,c_n)) \subseteq (\Lang L(\Gamma) \setminus \{R\}) \cup \{c_1,\dots,c_n\}$, so replacing $c_1,\dots,c_n$ by $x_1,\dots,x_n$ gives $\Lang L(!A(x_1,\dots,x_n)) \subseteq \Lang L(\Gamma) \setminus \{R\}$.
~~~~

**Evidence**

~~~~text
Writes language equality (instead of inclusion from Maehara's Lemma), uses undefined symbols $\Lang L_1, \Lang L_2$, and skips abstracting the fresh constants $c_1,\dots,c_n$ (which occur in both sides of the Maehara partition). (Maehara's Lemma yields $\subseteq$ (not $=$), $\Lang L_1$ and $\Lang L_2$ are never defined in the proof, and $c_1,\dots,c_n$ appear in both sides of line 527-528 so they remain in the intersection until replaced by variables.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L532)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 864 · BN-SRC-526, ES-FORM-13-49, TR-CARRIED-BN-SRC-526 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/cut-elimination/interpolation.tex#L532)

## OLP-56155712981

**Reported** · mathematics

content/proof-theory/cut-elimination/interpolation.tex · line 546

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If two consistent theories~$\Gamma_1$, $\Gamma_2$ contain a complete theory $\Gamma$ in the language~$\Lang L(\Gamma) \subseteq \Lang L(\Gamma_1) \cap \Lang L(\Gamma_2)$, then $\Gamma_1 \cup \Gamma_2$ is consistent.
~~~~

**Correction or proposal**

~~~~text
Change $\subseteq$ on line 549 to $=$ (so $\Gamma$ is complete in $\Lang L(\Gamma_1) \cap \Lang L(\Gamma_2)$).
~~~~

**Evidence**

~~~~text
Only requires $\Lang L(\Gamma) \subseteq \Lang L(\Gamma_1) \cap \Lang L(\Gamma_2)$ instead of equality $\Lang L(\Gamma) = \Lang L(\Gamma_1) \cap \Lang L(\Gamma_2)$ (or $\Gamma$ complete in the full joint language). (Counterexample: let $\Gamma$ be a complete theory in $\{P, c\}$, $\Gamma_1 = \Gamma \cup \{Q(c)\}$, $\Gamma_2 = \Gamma \cup \{\lnot Q(c)\}$. Both are consistent and contain $\Gamma$ with $\Lang L(\Gamma) = \{P,c\} \subseteq \{P,Q,c\} = \Lang L(\Gamma_1) \cap \Lang L(\Gamma_2)$, yet $\Gamma_1 \cup \Gamma_2$ is inconsistent.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L548)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 865 · BN-SRC-528, ES-FORM-13-50, TR-CARRIED-BN-SRC-528 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/cut-elimination/interpolation.tex#L546)

## OLP-8c7ea2e1e8a

**Reported** · mathematics

content/proof-theory/cut-elimination/interpolation.tex · line 549

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
$\Lang L(\Gamma) \subseteq \Lang L(\Gamma_1) \cap \Lang L(\Gamma_2)$
~~~~

**Correction or proposal**

~~~~text
$\Lang L(\Gamma) = \Lang L(\Gamma_1) \cap \Lang L(\Gamma_2)$
~~~~

**Evidence**

~~~~text
The stated inclusion lets the complete common theory omit a predicate in the actual language intersection. The proof then invokes its completeness for a sentence containing that omitted predicate.
~~~~

**Scope**  
Review-time pull request reference yes (#482 L548)

**Attribution**  
ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 866 · F9-EN-PT-ROBINSON-COMMON-LANGUAGE, TR-CARRIED-F9-EN-PT-ROBINSON-COMMON-LANGUAGE · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/cut-elimination/interpolation.tex#L549)

## OLP-a647063bb5b

**Reported** · mathematics

content/proof-theory/cut-elimination/interpolation.tex · line 563

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
So $\Gamma \Entails/ \lnot !A$, or $\Gamma_2$ would be inconsistent.
~~~~

**Correction or proposal**

~~~~text
Replace $\Gamma \Entails/ \lnot !A$ with $\Gamma_2 \Entails/ \lnot !A$.
~~~~

**Evidence**

~~~~text
Spanish replaced $\Gamma \Entails/ \lnot !A$ with $\Gamma_2 \Entails/ \lnot !A$. (The paragraph proves we cannot have $\Gamma_1 \Entails !A$ and $\Gamma_2 \Entails \lnot !A$, and the immediately preceding line established $\Gamma_2 \Entails !A$.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L563)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 867 · ES-FORM-13-51, TR-CARRIED-ES-FORM-13-51 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/cut-elimination/interpolation.tex#L563)

## OLP-73d5e529411

**Reported** · wording

content/proof-theory/cut-elimination/interpolation.tex · line 72

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If $n=0$, then $\maeh{\Gamma_1}{\Gamma_2} \Sequent \maeh{\Delta_1}{\Delta_2}$ is an axiom, and some atomic !!{formula}~$!A$ occurs in both $\Gamma_1, \Gamma_2$ and $\Delta_1, \Delta_2$.
~~~~

**Correction or proposal**

~~~~text
Qualify that this covers the identity axiom case (alongside the $\lfalse$ axioms noted below).
~~~~

**Evidence**

~~~~text
Spanish qualified this to identity axioms because $\lfalse$-axioms are handled separately at lines 98--100 (and softened 'Our only option' in item 1 and 'would not be able to find an interpolant' in item 1 of $n>0$). (A sequent with $\lfalse \in \Gamma_1 \cup \Gamma_2$ is an axiom even when no atomic formula occurs on both sides.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L74)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 857 · ES-FORM-13-43, TR-CARRIED-ES-FORM-13-43 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/cut-elimination/interpolation.tex#L72)

## OLP-aeda632f36c

**Reported** · notation

content/proof-theory/cut-elimination/introduction.tex · line 92

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
In fact, we'll show not that \Cut{} can be eliminated, but \emph{context-sharing cut}~\CutCS: \[ \Axiom$\Gamma \fCenter \Delta, !A$ \Axiom$!A, \Gamma \fCenter \Delta$ \RightLabel{\Cut} \BinaryInf$\Gamma \fCenter \Delta$ \DisplayProof \]
~~~~

**Correction or proposal**

~~~~text
Change \RightLabel{\Cut} on line 98 to \RightLabel{\CutCS}.
~~~~

**Evidence**

~~~~text
Labels the displayed context-sharing cut rule with \RightLabel{\Cut} instead of \RightLabel{\CutCS}. (Line 94 explicitly introduces \emph{context-sharing cut}~\CutCS and the displayed rule shares contexts \Gamma, \Delta, so its label must be \CutCS, not \Cut.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L98)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 868 · BN-SRC-529, TR-CARRIED-BN-SRC-529 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/cut-elimination/introduction.tex#L92)

## OLP-86d890f35a8

**Reported** · notation

content/proof-theory/cut-elimination/introduction.tex · line 95

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\Axiom$\Gamma \fCenter \Delta, !A$ \Axiom$!A, \Gamma \fCenter \Delta$ \RightLabel{\Cut} \BinaryInf$\Gamma \fCenter \Delta$
~~~~

**Correction or proposal**

~~~~text
Replace \RightLabel{\Cut} with \RightLabel{\CutCS}.
~~~~

**Evidence**

~~~~text
Spanish replaced \RightLabel{\Cut} with \RightLabel{\CutCS} in the display defining context-sharing cut. (This displayed rule defines context-sharing cut \CutCS introduced in the preceding sentence.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L98)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 869 · ES-FORM-13-52, TR-CARRIED-ES-FORM-13-52 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/cut-elimination/introduction.tex#L95)

## OLP-937021d995a

**Reported** · mathematics

content/proof-theory/cut-elimination/intuitionistic.tex · line 47

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\RightLabel{\Cut} \BinaryInf$!B, \Gamma, \Pi \fCenter \Delta, \Lambda$
~~~~

**Correction or proposal**

~~~~text
Replace the conclusion with $\Gamma, \Gamma, \Pi, \Pi, \Pi \fCenter \Delta, \Delta, \Lambda, \Lambda, \Lambda$ (eliminating cut formula $!B$ and merging both premises' side contexts).
~~~~

**Evidence**

~~~~text
In the third displayed cut between $\Gamma, \Pi \fCenter \Delta, \Lambda, !B$ and $!B, \Gamma, \Pi, \Pi \fCenter \Delta, \Lambda, \Lambda$, the conclusion retains the cut formula $!B$ and drops the combined contexts. (By the G3c Cut rule on $\Gamma,\Pi \fCenter \Delta,\Lambda,!B$ and $!B,\Gamma,\Pi,\Pi \fCenter \Delta,\Lambda,\Lambda$, $!B$ is removed and the combined sequent has $2\Gamma, 3\Pi$ on the left and $2\Delta, 3\Lambda$ on the right; L65 is a copy-paste of L48.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L65)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 870 · BN-SRC-533, TR-CARRIED-BN-SRC-533 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/cut-elimination/intuitionistic.tex#L47)

## OLP-c11e2bc27b9

**Reported** · mathematics

content/proof-theory/cut-elimination/intuitionistic.tex · line 52

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
so the induction hypothesis yields a \Log{G3c}-!!{proof}~$\pi_2'''$ of $!B, \Gamma, \Pi, \Pi \fCenter \Delta, \Lambda, \Lambda$.
~~~~

**Correction or proposal**

~~~~text
Write $!B, \Gamma, \Pi \fCenter \Delta, \Lambda$ as the end-sequent of $\pi_2'''$ (matching L48) or explicitly invoke admissible weakening for the duplicated $\Pi, \Lambda$.
~~~~

**Evidence**

~~~~text
Claims the induction hypothesis on the cut ending in $!B, \Gamma, \Pi \fCenter \Delta, \Lambda$ yields a proof of $!B, \Gamma, \Pi, \Pi \fCenter \Delta, \Lambda, \Lambda$ with unstated duplicated contexts $\Pi$ and $\Lambda$. (L48 ends in $!B, \Gamma, \Pi \fCenter \Delta, \Lambda$ (one $\Pi$, one $\Lambda$); cut elimination preserves the end-sequent and does not duplicate $\Pi$ or $\Lambda$, so attributing the extra copies directly to the IH is a slip.)
~~~~

**Scope**  
Review-time pull request reference other lines (#482)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 871 · BN-SRC-532, ES-FORM-13-53, TR-CARRIED-BN-SRC-532 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/cut-elimination/intuitionistic.tex#L52)

## OLP-04ca7fc6157

**Reported** · mathematics

content/proof-theory/cut-elimination/intuitionistic.tex · line 68

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
to obtain !!a{proof} of $\Gamma, \Gamma, \Pi, \Pi, \Pi \fCenter \Delta, \Lambda, \Lambda, \Lambda$.
~~~~

**Correction or proposal**

~~~~text
Include both copies of $\Delta$ on the right: $\Gamma, \Gamma, \Pi, \Pi, \Pi \fCenter \Delta, \Delta, \Lambda, \Lambda, \Lambda$.
~~~~

**Evidence**

~~~~text
The prose conclusion of the final cut has only one $\Delta$ on the right even though both premises $\pi_1''$ and $\pi_2'''$ contain $\Delta$ in their succedents. (Left premise succedent minus $!B$ is $\Delta, \Lambda$ (L59) and right premise succedent is $\Delta, \Lambda, \Lambda$ (L62-63), whose union has two $\Delta$s and three $\Lambda$s, not one $\Delta$.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L69)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 872 · BN-SRC-534, TR-CARRIED-BN-SRC-534 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/cut-elimination/intuitionistic.tex#L68)

## OLP-b2925d450e8

**Reported** · mathematics

content/proof-theory/cut-elimination/midsequent.tex · line 104

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If $o(\pi) = 0$, then no quantifier inference has a propositional inference below it, and we are done: Since all quantifier inferences have one premise, there is a single topmost quantifier inference. Its premise is the midsequent.
~~~~

**Correction or proposal**

~~~~text
Note that if $\pi$ contains no quantifier inferences, the end-sequent itself is the midsequent; otherwise, the premise of the unique topmost quantifier inference is the midsequent.
~~~~

**Evidence**

~~~~text
The base case $o(\pi) = 0$ assumes $\pi$ contains at least one quantifier inference ('a single topmost quantifier inference'), overlooking purely propositional proofs with zero quantifier inferences. (Let $\pi$ be the axiom $!P \Sequent !P$ (all formulas quantifier-free, hence prenex). Then $o(\pi) = 0$, yet $\pi$ has no quantifier inferences at all, so there is no topmost quantifier inference.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L106)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 877 · BN-SRC-537, ES-FORM-13-57, TR-CARRIED-BN-SRC-537 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/cut-elimination/midsequent.tex#L104)

## OLP-288b0638eb4

**Reported** · mathematics

content/proof-theory/cut-elimination/midsequent.tex · line 151

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\AxiomC{} \RightLabel{$\pi_3$} \Deduce$!C, \Gamma' \fCenter \Delta', \lforall[x][!A(x)], !A(c)$
~~~~

**Correction or proposal**

~~~~text
Label the weakened right subproof $\pi_3'$ and note it is obtained from $\pi_3$ by weakening with $\lforall[x][!A(x)]$ on the right.
~~~~

**Evidence**

~~~~text
Spanish renamed the right subproof label to $\pi_3'$ and stated that $\pi_3'$ is obtained from $\pi_3$ by weakening with $\lforall[x][!A(x)]$ on the right. (On line 137, $\pi_3$ proves $!C, \Gamma' \fCenter \Delta', !A(c)$ without $\lforall[x][!A(x)]$, so weakening is required.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L152)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 878 · ES-FORM-13-58, TR-CARRIED-ES-FORM-13-58 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/cut-elimination/midsequent.tex#L151)

## OLP-96646ddef98

**Reported** · mathematics

content/proof-theory/cut-elimination/midsequent.tex · line 173

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Thus, there are no more quantifier inferences in~$\pi_1''$ than in~$\pi_1$, and each quantifier inference in~$\pi_1''$ has the same number of proposional inferences below it as its corresponding inference in~$\pi_1$---with the exception of the last \RightR{\lforall}:
~~~~

**Correction or proposal**

~~~~text
Replace 'has the same number of proposional inferences below it' with 'has at most as many propositional inferences below it' (also fixing the spelling 'proposional').
~~~~

**Evidence**

~~~~text
Claims each remaining quantifier inference in $\pi_1''$ has the exact same number of propositional inferences below it as in $\pi_1$, even though L172-173 just noted that contraction and invertibility may delete inferences. (In G3c, contracting $\lforall x(!P(x)\lor !Q(x))$ applies invertibility of $\RightR{\lor}$, which can delete a propositional $\RightR{\lor}$ below a higher quantifier inference in $\pi_2'$, strictly decreasing its order rather than keeping it equal.)
~~~~

**Scope**  
Review-time pull request reference other lines (#482)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 879 · BN-SRC-871, TR-CARRIED-BN-SRC-871 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/cut-elimination/midsequent.tex#L173)

## OLP-8def678e60b

**Reported** · mathematics

content/proof-theory/cut-elimination/midsequent.tex · line 18

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
(!!^a{formula}~$!A$ is \emph{prenex} (or in \emph{prenex form}) if it is of the form \[\mathsf{Q}_1x_1\dots\mathsf{Q}_nx_n\,!B(x_1,\dots,x_n)\] where each $\mathsf{Q}_i$ is either $\lforall$ or~$\lexists$.)
~~~~

**Correction or proposal**

~~~~text
Add 'and $!B(x_1,\dots,x_n)$ is quantifier-free' to the definition of prenex form.
~~~~

**Evidence**

~~~~text
The definition of prenex form omits the requirement that the matrix $!B(x_1,\dots,x_n)$ is quantifier-free. (Without requiring $!B$ to be quantifier-free, taking $n=0$ makes $(\lforall x !P(x)) \lif !Q$ trivially prenex, contradicting L117-122 where prenex formulas cannot contain a quantifier in the scope of a propositional connective.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L22)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 873 · BN-SRC-870, TR-CARRIED-BN-SRC-870 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/cut-elimination/midsequent.tex#L18)

## OLP-f1a52cf995d

**Reported** · mathematics

content/proof-theory/cut-elimination/midsequent.tex · line 21

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\[\mathsf{Q}_1x_1\dots\mathsf{Q}_nx_n\,!B(x_1,\dots,x_n)\] where each $\mathsf{Q}_i$ is either $\lforall$ or~$\lexists$.)
~~~~

**Correction or proposal**

~~~~text
Add 'and $!B(x_1, \dots, x_n)$ is quantifier-free'.
~~~~

**Evidence**

~~~~text
Spanish added 'and $!B$ is quantifier-free' to the definition of prenex form. (Without requiring $!B$ to be quantifier-free, taking $n=0$ makes every formula prenex.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L22)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 874 · ES-FORM-13-54, TR-CARRIED-ES-FORM-13-54 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/cut-elimination/midsequent.tex#L21)

## OLP-336d1ef0dac

**Reported** · mathematics

content/proof-theory/cut-elimination/midsequent.tex · line 48

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
E.g., here is !!a{proof} in~$\Log{G3c}$ for the case where $n=2$:
~~~~

**Correction or proposal**

~~~~text
Note that the top sequents have $\Log{G3c}$ proofs by \olref[seq][ex]{prop:G3c-axioms} (since $!B$ need not be atomic).
~~~~

**Evidence**

~~~~text
Spanish noted that the top sequents are derivable in $\Log{G3c}$ by \olref[seq][ex]{prop:G3c-axioms} rather than axioms, because $!B(t_i)$ is quantifier-free rather than necessarily atomic. (In $\Log{G3c}$, identity axioms are restricted to atomic formulas, whereas $!B(t_1)$ and $!B(t_2)$ can be compound quantifier-free formulas.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L48)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 875 · ES-FORM-13-55, TR-CARRIED-ES-FORM-13-55 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/cut-elimination/midsequent.tex#L48)

## OLP-2f0608eae22

**Reported** · notation

content/proof-theory/cut-elimination/midsequent.tex · line 74

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If these are all the $\RightR{\lexists}$ inferences in~$\pi$ with $\lexists[x][!B(x)]$ active, then there are no other quantifier inferences in~$\pi_1'$.
~~~~

**Correction or proposal**

~~~~text
Replace $\pi_1'$ on L76 with $\pi_1$.
~~~~

**Evidence**

~~~~text
Refers to undefined subproof $\pi_1'$ when the displayed subproof (L66) and later reference (L82) name it $\pi_1$. (In the displayed proof on L64-73 the upper subproof is labeled $\pi_1$, and L82 refers back to $\pi_1$; $\pi_1'$ is unbound at L76.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L75)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 876 · BN-SRC-536, ES-FORM-13-56, TR-CARRIED-BN-SRC-536 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/cut-elimination/midsequent.tex#L74)

## OLP-6fafbc8eeda

**Reported** · notation

content/proof-theory/natural-deduction/grafting.tex · line 12

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
One option is to remove the assumption~$!B$ from the !!{proof} of~$!A$ by applying~\Intro{\lif}. Then we can combine the resulting !!{proof} of~$!B \lif !A$ with the !!{proof} of~$!B$ to obtain \[ \AxiomC{$\Discharge{!B}{x}$} \DeduceC{$!A$} \DischargeRule{\Intro{\lif}}{x} \UnaryInfC{$!B \lif !C$} \AxiomC{} \DeduceC{$!B$} \RightLabel{\Elim{\lif}} \BinaryInfC{$!A$} \DisplayProof \]
~~~~

**Correction or proposal**

~~~~text
Change the selected displayed conclusion to \(!B\lif !A\), matching the adjacent prose and both rule instances. The Tamil edition retains the currently accepted \(!B\lif !C\).
~~~~

**Evidence**

~~~~text
The displayed implication introduction has premise conclusion \(!A\) and discharged assumption \(!B\), but its conclusion is \(!B\lif !C\). The exact introduction-rule substitution yields \(!B\lif !A\), which also makes the following elimination conclude the printed \(!A\).
~~~~

**Scope**  
Review-time pull request reference yes (#483 L25)

**Attribution**  
ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 880 · F9-EN-TA-T002-GRAFTING-01, TR-CARRIED-F9-EN-TA-T002-GRAFTING-01 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/natural-deduction/grafting.tex#L12)

## OLP-de3dad727ad

**Reported** · notation

content/proof-theory/natural-deduction/grafting.tex · line 20

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\DischargeRule{\Intro{\lif}}{x} \UnaryInfC{$!B \lif !C$} \AxiomC{} \DeduceC{$!B$} \RightLabel{\Elim{\lif}} \BinaryInfC{$!A$}
~~~~

**Correction or proposal**

~~~~text
Replace $!B \lif !C$ on L25 with $!B \lif !A$.
~~~~

**Evidence**

~~~~text
The intermediate formula concluded by \Intro{\lif} from $!A$ and eliminated to $!A$ is written $!B \lif !C$ instead of $!B \lif !A$. (Both the premise above \Intro{\lif} (L23) and the conclusion below \Elim{\lif} (L29) are $!A$, and L20 and L34 both say $!B \lif !A$; $!C$ never occurs in the section.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L25)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 881 · BN-SRC-539, TR-CARRIED-BN-SRC-539 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/natural-deduction/grafting.tex#L20)

## OLP-a591c48e2af

**Reported** · mathematics

content/proof-theory/natural-deduction/grafting.tex · line 24

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\DischargeRule{\Intro{\lif}}{x} \UnaryInfC{$!B \lif !C$}
~~~~

**Correction or proposal**

~~~~text
Replace $!B \lif !C$ with $!B \lif !A$.
~~~~

**Evidence**

~~~~text
Spanish replaced $!B \lif !C$ with $!B \lif !A$. (The premise is $!A$, the preceding line announces $!B \lif !A$, and the following \Elim{\lif} concludes $!A$.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L25)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 882 · ES-FORM-13-59, TR-CARRIED-ES-FORM-13-59 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/natural-deduction/grafting.tex#L24)

## OLP-a03cee534b4

**Reported** · mathematics

content/proof-theory/natural-deduction/grafting.tex · line 46

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Provided that $\delta_1$ and $\delta_2$ don't have different assumption !!{formula}s labelled with the same label, and no open assumption of~$\delta_2$ contains an eigenvariable of~$\delta_1$, the resulting $\Subst{\delta_1}{\delta_2}{!B^x}$ is a correct !!{proof}, and its open assumptions are those of $\delta_1$ together with those of~$\delta_2$.
~~~~

**Correction or proposal**

~~~~text
Require that no open assumption label of $\delta_2$ is discharged in $\delta_1$ (by relabelling if needed), and state that the open assumptions of $\Subst{\delta_1}{\delta_2}{!B^x}$ are the open assumptions of $\delta_1$ other than $!B^x$, together with those of $\delta_2$ (when $!B^x$ occurs in $\delta_1$).
~~~~

**Evidence**

~~~~text
Two errors: (1) forbidding only *different* formulas with the same label fails to prevent inadvertent discharge of an open assumption $!C^y$ of $\delta_2$ by a discharge rule in $\delta_1$ carrying the same label $y$ for the same formula $!C$; (2) listing the open assumptions as 'those of $\delta_1$ together with those of $\delta_2$' forgets to exclude the replaced assumption $!B^x$ of $\delta_1$. (If $\delta_1$ discharges $!C^y$ below open $!B^x$ and $\delta_2$ has open assumption $!C^y$, both assign $y$ to the *same* formula $!C$ yet grafting captures $!C^y$; also for $\delta_1 = !B^x$ and closed $\delta_2 \Proves !B$, $!B^x$ is no longer open in $\Subst{\delta_1}{\delta_2}{!B^x} = \delta_2$.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L51)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 883 · BN-SRC-873, TR-CARRIED-BN-SRC-873 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/natural-deduction/grafting.tex#L46)

## OLP-dfbb6539291

**Reported** · mathematics

content/proof-theory/natural-deduction/grafting.tex · line 54

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
and its open assumptions are those of $\delta_1$ together with those of~$\delta_2$.
~~~~

**Correction or proposal**

~~~~text
State that the open assumptions are those of $\delta_1$ other than $!B^x$ together with those of $\delta_2$, and require no open assumption label of $\delta_2$ to be discharged in $\delta_1$.
~~~~

**Evidence**

~~~~text
Spanish excluded the replaced assumptions $!B^x$ from the open assumptions of $\delta_1$ and added the side condition that no open assumption label of $\delta_2$ is discharged in $\delta_1$. (Grafting replaces every undischarged $!B^x$, so $!B^x$ is no longer an open assumption of $\Subst{\delta_1}{\delta_2}{!B^x}$ unless it occurs open in $\delta_2$.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L53)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 884 · ES-FORM-13-60, TR-CARRIED-ES-FORM-13-60 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/natural-deduction/grafting.tex#L54)

## OLP-92974815ddb

**Reported** · notation

content/proof-theory/natural-deduction/grafting.tex · line 60

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
A corresponding definition applies to \Log{N2c} and~\Log{N2i}. \begin{defn} If $\delta_1$ is a \Log{N2c}-!!{proof} (or \Log{N2i}-!!{proof}) of~$x:!B, \Gamma_1 \Sequent !A$, and $\delta_2$ is a \Log{N1c}-!!{proof} (\Log{N1i}-!!{proof}) of~$\Gamma_2 \Sequent !B$, then $\Subst{\delta_1}{\delta_2}{x:!B}$ is the result of replacing every axiom $x:!B \Sequent !B$ in~$\delta_1$ by~$\delta_2$, and adding $\Gamma_2$ to the context of every sequent below such axioms.
~~~~

**Correction or proposal**

~~~~text
Use \(\Log{N2c}\) and \(\Log{N2i}\) for the second derivation in this corresponding definition. The translation retains the accepted \(\Log{N1c}\) and \(\Log{N1i}\) labels.
~~~~

**Evidence**

~~~~text
The paragraph announces \(\Log{N2c}\) and \(\Log{N2i}\), and gives the first derivation those labels, but gives the second derivation \(\Log{N1c}\) and \(\Log{N1i}\).
~~~~

**Scope**  
Review-time pull request reference yes (#483 L66)

**Attribution**  
ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 885 · F9-EN-TA-STRUCT-GRAFTING-01, TR-CARRIED-F9-EN-TA-STRUCT-GRAFTING-01 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/natural-deduction/grafting.tex#L60)

## OLP-429c4d1f00b

**Reported** · notation

content/proof-theory/natural-deduction/grafting.tex · line 63

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{prop} If $\delta_1 \Proves x:!B, \Gamma_1 \Sequent !A$ and $\delta_2 \Proves \Gamma_2 \Sequent !B$, then $\Subst{\delta_1}{\delta_2}{x:!B} \Proves \Gamma_1, \Gamma_2 \Sequent !A$, provided no eigenvariable of~$\delta_1$ occurs in~$\Gamma_2$. \end{prop} \begin{proof}   By induction on $\pheight{\delta}$. \end{proof}
~~~~

**Correction or proposal**

~~~~text
Bind \(\delta=\delta_1\) explicitly or replace the proof-height argument by \(\delta_1\). The Tamil restoration preserves the accepted unindexed argument.
~~~~

**Evidence**

~~~~text
The proposition introduces \(\delta_1\) and \(\delta_2\), but its one-line proof inducts on \(\pheight{\delta}\) without identifying \(\delta\) with either introduced derivation.
~~~~

**Scope**  
Review-time pull request reference yes (#483 L66)

**Attribution**  
ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 886 · F9-EN-TA-STRUCT-GRAFTING-02, TR-CARRIED-F9-EN-TA-STRUCT-GRAFTING-02 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/natural-deduction/grafting.tex#L63)

## OLP-34fb9b1fd68

**Reported** · notation

content/proof-theory/natural-deduction/grafting.tex · line 64

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If $\delta_1$ is a \Log{N2c}-!!{proof} (or \Log{N2i}-!!{proof}) of~$x:!B, \Gamma_1 \Sequent !A$, and $\delta_2$ is a \Log{N1c}-!!{proof} (\Log{N1i}-!!{proof}) of~$\Gamma_2 \Sequent !B$,
~~~~

**Correction or proposal**

~~~~text
Replace '\Log{N1c}-!!{proof} (\Log{N1i}-!!{proof})' on L66 with '\Log{N2c}-!!{proof} (\Log{N2i}-!!{proof})'.
~~~~

**Evidence**

~~~~text
Calls the sequent proof $\delta_2$ of $\Gamma_2 \Sequent !B$ a \Log{N1c}-proof (\Log{N1i}-proof) instead of a \Log{N2c}-proof (\Log{N2i}-proof). (L61 introduces this definition for \Log{N2c} and \Log{N2i}, and $\Gamma_2 \Sequent !B$ is a sequent; \Log{N1c}/\Log{N1i} prove formulas, not sequents.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L66)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 887 · BN-SRC-540, ES-FORM-13-61, TR-CARRIED-BN-SRC-540 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/natural-deduction/grafting.tex#L64)

## OLP-bb4e6de88bc

**Reported** · mathematics

content/proof-theory/natural-deduction/grafting.tex · line 67

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
then $\Subst{\delta_1}{\delta_2}{x:!B}$ is the result of replacing every axiom $x:!B \Sequent !B$ in~$\delta_1$ by~$\delta_2$, and adding $\Gamma_2$ to the context of every sequent below such axioms.
~~~~

**Correction or proposal**

~~~~text
Specify replacing $x:!B$ by $\Gamma_2$ (removing $x:!B$ unless also present from another branch and adding $\Gamma_2$) in the context of every sequent below the replaced axioms.
~~~~

**Evidence**

~~~~text
The N2 grafting definition adds $\Gamma_2$ below replaced axioms $x:!B \Sequent !B$ without removing $x:!B$ from those contexts, leaving $x:!B$ behind in sequents below $\delta_2$ and contradicting the end-sequent $\Gamma_1, \Gamma_2 \Sequent !A$ of the following Proposition. (If $\delta_1$ is the single axiom $x:!B \Sequent !B$ (with $\Gamma_1 = \emptyset$) followed by $\Intro{\lor}$ to $x:!B \Sequent !B \lor !C$, replacing the axiom by $\delta_2 \Proves \Gamma_2 \Sequent !B$ and only *adding* $\Gamma_2$ leaves $x:!B, \Gamma_2 \Sequent !B \lor !C$, which is not a valid $\Intro{\lor}$ step from $\Gamma_2 \Sequent !B$ and contradicts L75.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L66)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 888 · BN-SRC-872, TR-CARRIED-BN-SRC-872 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/natural-deduction/grafting.tex#L67)

## OLP-8f4a87814e1

**Reported** · notation

content/proof-theory/natural-deduction/grafting.tex · line 72

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
provided no eigenvariable of~$\delta_1$ occurs in~$\Gamma_2$. \end{prop} \begin{proof} By induction on $\pheight{\delta}$.
~~~~

**Correction or proposal**

~~~~text
Require label compatibility (and no label of $\Gamma_2$ discharged in $\delta_1$) and replace $\pheight{\delta}$ with $\pheight{\delta_1}$.
~~~~

**Evidence**

~~~~text
Spanish added label-compatibility conditions to the proposition and corrected $\pheight{\delta}$ to $\pheight{\delta_1}$ in the proof. (The proposition names $\delta_1$ and $\delta_2$, leaving $\delta$ unbound in $\pheight{\delta}$.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L76)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 889 · ES-FORM-13-62, TR-CARRIED-ES-FORM-13-62 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/natural-deduction/grafting.tex#L72)

## OLP-112f917ac2e

**Reported** · notation

content/proof-theory/natural-deduction/grafting.tex · line 81

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
By induction on $\pheight{\delta}$.
~~~~

**Correction or proposal**

~~~~text
Replace $\pheight{\delta}$ on L81 with $\pheight{\delta_1}$.
~~~~

**Evidence**

~~~~text
Inducts on the height of undefined proof $\delta$, whereas the Proposition names the two proofs $\delta_1$ and $\delta_2$. (L73-76 introduce only $\delta_1$ and $\delta_2$ (never $\delta$), and grafting recurses on the structure of $\delta_1$.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L81)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 890 · BN-SRC-541, TR-CARRIED-BN-SRC-541 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/natural-deduction/grafting.tex#L81)

## OLP-fb8cf94c541

**Reported** · mathematics

content/proof-theory/natural-deduction/quantifiers.tex · line 106

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
By induction hypothesis, $\Subst{\delta_1'}{t}{c}$ and $\Subst{\delta_2'}{t}{c}$ are regular !!{proof}s of $\lexists[x][!A(x,c)]$ and of $!C$ from the open assumption~$!A(a,t)$. Since $a$ is an eigenvariable of~$\delta$, $a$~does not occur in~$t$. Therefore, the last inference in $\Subst{\delta}{t}{c}$, \[ \AxiomC{} \RightLabel{$\Subst{\delta'}{t}{c}$} \DeduceC{$!A(a,t)$} \RightLabel{\Intro{\lforall}} \UnaryInfC{$\lforall[x][!A(x,t)]$} \DisplayProof \] is correct: $\Subst{!A(x,t)}{a}{x} \ident \Subst{!A(a,c)}{t}{c}$, neither the conclusion~$!C$ nor any open assumption contains~$a$.
~~~~

**Correction or proposal**

~~~~text
Replace $\lexists[x][!A(x,c)]$ with $\lexists[x][!A(x,t)]$ on L113, and replace both occurrences of $!C$ (L113 and L125) with $\Subst{!C}{t}{c}$.
~~~~

**Evidence**

~~~~text
In Case 3 (\Elim{\lexists}), the induction hypothesis fails to substitute $t$ for $c$ in the major premise $\lexists[x][!A(x,c)]$ and in the conclusion $!C$ (both L113 and L125). (Applying the IH for $\Subst{\cdot}{t}{c}$ to $\delta_1'$ (of $\lexists[x][!A(x,c)]$) and $\delta_2'$ (of $!C$) replaces $c$ by $t$, producing $\lexists[x][!A(x,t)]$ and $\Subst{!C}{t}{c}$ (which differs from $!C$ whenever $c$ occurs in $!C$).)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L113)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 893 · BN-SRC-544, ES-FORM-13-64, TR-CARRIED-BN-SRC-544 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/natural-deduction/quantifiers.tex#L106)

## OLP-77757047f0c

**Reported** · mathematics

content/proof-theory/natural-deduction/quantifiers.tex · line 139

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Otherwise, pick a highest eigenvariable inference, say \Intro{\lforall}. The sub-!!{proof}~$\delta_1$ of~$\delta$ ending in it is of the form \[ \AxiomC{} \RightLabel{$\delta_2$} \DeduceC{$!A(c)$} \RightLabel{\Intro{\lforall}} \UnaryInfC{$\lforall[x][!A(x)]$} \DisplayProof \] Note that as $c$ is an eigenvariable, it does not occur in~$\lforall[x][!A(x)]$ or an open assumption. The proof $\delta_2$ is regular, since it contains no eigenvariable inferences at all.
~~~~

**Correction or proposal**

~~~~text
Change L145 to 'pick a highest dirty eigenvariable inference' (and L182 similarly in the problem), and change L157-158 to 'since all eigenvariable inferences in $\delta_2$ are clean' (so $\delta_2$ is regular).
~~~~

**Evidence**

~~~~text
In Proposition prop:regular, picking 'a highest eigenvariable inference' (not a highest *dirty* eigenvariable inference) can pick an already-clean inference, failing to replace a dirty one (L174); conversely, for a highest dirty inference, $\delta_2$ may still contain clean eigenvariable inferences (so L158's 'contains no eigenvariable inferences at all' is false, though $\delta_2$ is still regular). (If $\delta$ has a clean $\Intro{\lforall}$ strictly above a dirty $\Intro{\lforall}$, the highest eigenvariable inference is already clean, so renaming its eigenvariable leaves $n$ dirty inferences unchanged, falsifying L174 and L176.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L140)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 894 · BN-SRC-546, TR-CARRIED-BN-SRC-546 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/natural-deduction/quantifiers.tex#L139)

## OLP-24f1733da1f

**Reported** · mathematics

content/proof-theory/natural-deduction/quantifiers.tex · line 145

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Otherwise, pick a highest eigenvariable inference, say \Intro{\lforall}.
~~~~

**Correction or proposal**

~~~~text
Pick a highest dirty eigenvariable inference, clarify 'immediate subproof leading to the minor premise' for $\Elim{\lexists}$, and note $\delta_2$ is regular because all eigenvariable inferences in it are clean.
~~~~

**Evidence**

~~~~text
Spanish changed 'highest eigenvariable inference' to 'highest dirty eigenvariable inference' (also clarifying 'immediate sub-proof' for $\Elim{\lexists}$ and changing 'contains no eigenvariable inferences at all' to 'contains only clean eigenvariable inferences'). (A highest eigenvariable inference overall may already be clean, in which case replacing it does not decrease the number $n$ of dirty inferences.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L145)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 895 · ES-FORM-13-65, TR-CARRIED-ES-FORM-13-65 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/natural-deduction/quantifiers.tex#L145)

## OLP-0aaefdccd9c

**Reported** · mathematics

content/proof-theory/natural-deduction/quantifiers.tex · line 32

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
and $t$~is a term not containing any eigenvariables of~$\delta$, then $\Subst{\delta}{t}{c}$ resulting from~$\delta$ by replacing every occurrence of~$c$ by~$t$ is a regular !!{proof}.
~~~~

**Correction or proposal**

~~~~text
Require '$t$ is a closed term not containing any eigenvariables of $\delta$'.
~~~~

**Evidence**

~~~~text
Lemma lem:subst-regular does not require $t$ to be a *closed* term, even though the chapter's quantifier rules require closed terms (and substituting a variable can also be captured by a quantifier). (By rules-proofs.tex L116-120, \Intro{\lexists} requires a closed term $t$; if $t$ is an open variable $x$, substituting $x$ for $c$ in $P(c) \vdash \lexists[x][P(x)]$ yields an invalid rule step with an open term (and in Case 1/2 causes variable capture under $\lforall[x]$).)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L32)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 891 · BN-SRC-874, ES-FORM-13-63, TR-CARRIED-BN-SRC-874 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/natural-deduction/quantifiers.tex#L32)

## OLP-b43f4d5f622

**Reported** · mathematics

content/proof-theory/natural-deduction/quantifiers.tex · line 61

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\AxiomC{} \RightLabel{$\Subst{\delta'}{t}{c}$} \DeduceC{$!A(a,t)$} \RightLabel{\Intro{\lforall}} \UnaryInfC{$\lforall[x][!A(x,t)]$} \DisplayProof
~~~~

**Correction or proposal**

~~~~text
Replace L117-124 with the \Elim{\lexists} tree combining $\Subst{\delta_1'}{t}{c}$ ending in $\lexists[x][!A(x,t)]$ and $\Subst{\delta_2'}{t}{c}$ from $\Discharge{!A(a,t)}{x}$ ending in $\Subst{!C}{t}{c}$, concluding $\Subst{!C}{t}{c}$ with discharge label $x$.
~~~~

**Evidence**

~~~~text
In Case 3 (\Elim{\lexists}), the second displayed derivation (L117-124) is an erroneous copy-paste of the \Intro{\lforall} tree from Case 1 instead of the two-premise \Elim{\lexists} tree. (Case 3 is the $\Elim{\lexists}$ case (L98) with subproofs $\delta_1', \delta_2'$ and conclusion $!C$, yet L117-124 displays $\Subst{\delta'}{t}{c}$ ending in $\Intro{\lforall}$, identical to L64-71.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L119)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 892 · BN-SRC-545, TR-CARRIED-BN-SRC-545 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/natural-deduction/quantifiers.tex#L61)

## OLP-2b077f13ceb

**Reported** · mathematics

content/proof-theory/natural-deduction/rules-N2.tex · line 102

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
In $\Intro{\forall}$ and $\Elim{\exists}$, the !!{constant}~$a$ must not occur in the conclusion sequent. $\Gamma_i$~are sets of labelled !!{formula}s~$x : !A$. The rules \Intro{\lforall} and \Elim{\lexists} must satisfy the eigenvariable condition: $a$ must not occur in the conclusion sequent.
~~~~

**Correction or proposal**

~~~~text
Require for \Elim{\lexists} that $a$ does not occur in $\lexists[x][!A(x)]$ or in the conclusion sequent $\Gamma_1, \Gamma_2 \Sequent !C$ (and remove the duplicate sentence).
~~~~

**Evidence**

~~~~text
For \Elim{\lexists}, requiring only that $a$ not occur in the conclusion sequent $\Gamma_1, \Gamma_2 \Sequent !C$ omits the requirement that $a$ not occur in the major premise $\lexists[x][!A(x)]$, making \Elim{\lexists} unsound. (Take $\Gamma_1 = \{y:\lforall[z][\lexists[x][R(x,z)]]\}$. By \Elim{\lforall} derive $\Gamma_1 \Sequent \lexists[x][R(x,a)]$; from $x:R(a,a) \Sequent \lexists[w][R(w,w)]$ apply \Elim{\lexists} with $!A(x)=R(x,a)$ to get $\Gamma_1 \Sequent \lexists[w][R(w,w)]$. Here $a$ is absent from the conclusion sequent, yet the sequent fails in $(\mathbb{N}, <)$.)
~~~~

**Scope**  
No pull request matched in the review.

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 896 · BN-SRC-549 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/natural-deduction/rules-N2.tex#L102)

## OLP-6fec6c4bd97

**Reported** · mathematics

content/proof-theory/natural-deduction/rules-proofs.tex · line 131

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
!!^{proof}s in \Log{N1c} and~\Log{N1i} are finite trees of sequents that are inductively generated from axioms using the rules of inference.
~~~~

**Correction or proposal**

~~~~text
Replace 'finite trees of sequents that are inductively generated from axioms' with 'finite trees of !!{formula}s that are inductively generated from assumptions'.
~~~~

**Evidence**

~~~~text
Describes \Log{N1c}/\Log{N1i} proofs as 'finite trees of sequents that are inductively generated from axioms', contradicting the very next sentence ('Each leaf is an assumption') and Definition defn:proof (L141-142: 'finite trees of formulas'). (\Log{N1c}/\Log{N1i} are formula-tree natural deduction systems without axioms or sequents (L141-147); L131-132 is a copy-paste holdover from sequent-calculus/rules-proofs.tex.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L131)

**Attribution**  
bn, es, ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 898 · BN-SRC-551, ES-FORM-13-67, F9-EN-PT-ND-NODE-LABEL, TR-CARRIED-BN-SRC-551 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/natural-deduction/rules-proofs.tex#L131)

## OLP-4b00bcfede8

**Reported** · notation

content/proof-theory/natural-deduction/rules-proofs.tex · line 176

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\RightLabel{$\delta_3$} \DeduceC{$!A_2$} \RightLabel{$R$} \TrinaryInfC{$!A$}
~~~~

**Correction or proposal**

~~~~text
Replace '\DeduceC{$!A_2$}' on L178 with '\DeduceC{$!A_3$}'.
~~~~

**Evidence**

~~~~text
In the trinary rule schema of Definition defn:proof, the third subproof $\delta_3$ ends in $!A_2$ instead of $!A_3$. (L149-151 state that $\delta_1, \delta_2, \delta_3$ end in $!A_1, !A_2, !A_3$, respectively; L178 repeats $!A_2$ instead of $!A_3$.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L178)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 899 · BN-SRC-552, ES-FORM-13-68, TR-CARRIED-BN-SRC-552 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/natural-deduction/rules-proofs.tex#L176)

## OLP-3d7b2366e96

**Reported** · mathematics

content/proof-theory/natural-deduction/rules-proofs.tex · line 191

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
then for \Intro{\lif} and~\Intro{\lnot}, that is all open assumptions in~$\delta_1$ labelled~$x$;
~~~~

**Correction or proposal**

~~~~text
Include \FalseCl alongside \Intro{\lif} and \Intro{\lnot}.
~~~~

**Evidence**

~~~~text
Spanish added \FalseCl alongside \Intro{\lif} and \Intro{\lnot} because \FalseCl in \Log{N1c} also discharges assumptions in $\delta_1$. (In \Log{N1c}, classical absurdity \FalseCl is a one-premise rule that discharges open assumptions labelled $x$ in $\delta_1$.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L191)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 900 · ES-FORM-13-69, TR-CARRIED-ES-FORM-13-69 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/natural-deduction/rules-proofs.tex#L191)

## OLP-315996af7be

**Reported** · notation

content/proof-theory/natural-deduction/rules-proofs.tex · line 202

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The rules of \Log{N2c} and \Log{N2i} are given in \olref{tab:N1}
~~~~

**Correction or proposal**

~~~~text
Replace '\Log{N2c} and \Log{N2i}' on L202 with '\Log{N1c} and \Log{N1i}' (and add the missing period after \olref{tab:N1}).
~~~~

**Evidence**

~~~~text
Names the systems \Log{N2c} and \Log{N2i} while pointing to \olref{tab:N1} and immediately importing rules-N1.tex. (L203 references \olref{tab:N1} and L205 executes \subfile{rules-N1}, which defines \Log{N1i} and \Log{N1c}, not \Log{N2c}/\Log{N2i}.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L202)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 901 · BN-SRC-553, ES-FORM-13-70, TR-CARRIED-BN-SRC-553 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/natural-deduction/rules-proofs.tex#L202)

## OLP-6dc282444e8

**Reported** · mathematics

content/proof-theory/natural-deduction/rules-proofs.tex · line 221

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If a sequent~$S$ has !!a{proof} of height $\le n$, we write $\Proves[n] S$.
~~~~

**Correction or proposal**

~~~~text
Replace 'a sequent~$S$' on L221 with '!!a{formula}~$!A$' (and '$\Proves[n] !A$').
~~~~

**Evidence**

~~~~text
Unmarked Bengali edit replaced 'sequent' with 'formula' because this section defines height for \Log{N1c}/\Log{N1i} formula proofs, not sequents. (\Log{N1c}/\Log{N1i} proofs are trees of formulas (L141-142); 'a sequent~$S$' on L221 is another copy-paste holdover from sequent-calculus/rules-proofs.tex.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L221)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 902 · unmarked-rules-proofs.tex-1, TR-CARRIED-unmarked-rules-proofs.tex-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/natural-deduction/rules-proofs.tex#L221)

## OLP-b7e41ca6c12

**Reported** · notation

content/proof-theory/natural-deduction/rules-proofs.tex · line 246

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
We have $\pheight{\delta_1} = \pheight{\delta_2} = 1$.
~~~~

**Correction or proposal**

~~~~text
Replace '$\pheight{\delta_1} = \pheight{\delta_2} = 1$' on L247 with '$\pheight{\delta_2} = \pheight{\delta_3} = 1$'.
~~~~

**Evidence**

~~~~text
States $\pheight{\delta_1} = \pheight{\delta_2} = 1$, contradicting L230 ('Its height is $0$' for $\delta_1$) and L265-266 (which uses $\pheight{\delta_2} = \pheight{\delta_3} = 1$). ($\delta_1$ is the single assumption $!A \land !B^x$ of height $0$ (L230), while $\delta_2$ and $\delta_3$ each apply one $\Elim{\land}$ step and have height $1$ (used on L265-266).)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L247)

**Attribution**  
bn, es, ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 903 · BN-SRC-554, ES-FORM-13-71, F9-EN-PT-ND-HEIGHT-INDEX, TR-CARRIED-BN-SRC-554 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/natural-deduction/rules-proofs.tex#L246)

## OLP-efa971eae9b

**Reported** · notation

content/proof-theory/natural-deduction/rules-proofs.tex · line 66

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\[ \AxiomC{$\Discharge{!A}{y}$} \DischargeRule{\Intro{\lif}}{x} \UnaryInfC{$!B \lif !A$} \DischargeRule{\Intro{\lif}}{y} \UnaryInfC{$!A \lif (!B \lif !A)$} \DisplayProof \] When a rule does not discharge any assumptions, we just leave out the discharge label (as we did here).
~~~~

**Correction or proposal**

~~~~text
Replace '\DischargeRule{\Intro{\lif}}{x}' on L68 with '\RightLabel{\Intro{\lif}}' so the display matches '(as we did here)'.
~~~~

**Evidence**

~~~~text
The prose claims '(as we did here)' that the discharge label was left out on the vacuous first \Intro{\lif} inference, whereas the displayed proof on L68 actually includes label $x$ ('\DischargeRule{\Intro{\lif}}{x}'). (L68 displays label $x$ on the first \Intro{\lif}, directly contradicting L74-75 'we just leave out the discharge label (as we did here)'.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L68)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 897 · BN-SRC-550, ES-FORM-13-66, TR-CARRIED-BN-SRC-550 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/natural-deduction/rules-proofs.tex#L66)

## OLP-4a3d8ffa88a

**Reported** · notation

content/proof-theory/natural-deduction/sequents.tex · line 13

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
!!^a{proof}~$\delta$ in \Log{G1c} or \Log{G1i} shows that its end-!!{formula}~$!A$ follows from its open assumptions.
~~~~

**Correction or proposal**

~~~~text
Replace '\Log{G1c} or \Log{G1i}' on L13 with '\Log{N1c} or \Log{N1i}'.
~~~~

**Evidence**

~~~~text
Names the natural deduction formula-tree systems \Log{G1c} and \Log{G1i} (which are sequent calculi) instead of \Log{N1c} and \Log{N1i}. (L13-16 talk about an end-formula $!A$ and open assumptions $!B^x$, and L24 continues 'the correspondence between \Log{N1} and \Log{N2}'; \Log{G1c}/\Log{G1i} are sequent calculi, not natural deduction.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L13)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 904 · BN-SRC-555, ES-FORM-13-72, TR-CARRIED-BN-SRC-555 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/natural-deduction/sequents.tex#L13)

## OLP-0783193acf8

**Reported** · notation

content/proof-theory/natural-deduction/sequents.tex · line 137

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
By inductive hypothesis, there is !!a{proof} in~\Log{N1c} (\Log{N1i}) of~$!C$. In the first case, $!B^x$ is an open assumption of~$\delta'$; in the second case it is not.
~~~~

**Correction or proposal**

~~~~text
Name the IH proof $\delta_1'$ on L137 and state that in the first case $!B^x$ is an open assumption of $\delta_1'$ (not $\delta'$).
~~~~

**Evidence**

~~~~text
States that $!B^x$ is an open assumption of the final proof $\delta'$ instead of the inductive-hypothesis subproof $\delta_1'$ of $!C$ (since $\delta'$ discharges $!B^x$ via \Intro{\lif}). (In the first displayed tree on L142-148, $\Intro{\lif}$ with label $x$ discharges $!B^x$, so $!B^x$ is open in the subproof of $!C$ ($\delta_1'$), not in the final proof $\delta'$ of $!B \lif !C$.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L137)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 907 · BN-SRC-558, TR-CARRIED-BN-SRC-558 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/natural-deduction/sequents.tex#L137)

## OLP-645a6c840ec

**Reported** · notation

content/proof-theory/natural-deduction/sequents.tex · line 138

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\[ \bottomAlignProof \AxiomC{$\Discharge{!B}{x}$} \RightLabel{$\delta_1$} \DeduceC{$!C$} \DischargeRule{\Intro{\lif}}{x} \UnaryInfC{$!B \lif !C$} \DisplayProof \quad\text{ or }\quad \bottomAlignProof \AxiomC{} \RightLabel{$\delta_1$} \DeduceC{$!C$} \RightLabel{\Intro{\lif}} \UnaryInfC{$!B \lif !C$} \DisplayProof \]
~~~~

**Correction or proposal**

~~~~text
Replace both occurrences of '\RightLabel{$\delta_1$}' (L144, L152) with '\RightLabel{$\delta_1'$}' (matching the IH proof of $!C$).
~~~~

**Evidence**

~~~~text
Labels the two N1 subproofs of $!C$ in the constructed $\delta'$ with $\delta_1$ (the given N2 sequent subproof) instead of the N1 subproof $\delta_1'$ obtained from the induction hypothesis. ($\delta_1$ was defined on L123/L131 as an N2 sequent subproof ending in $x:!B,\Gamma \Sequent !C$ or $\Gamma \Sequent !C$; an N1 formula-tree proof requires the translated N1 subproof $\delta_1'$ of $!C$.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L137)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 908 · BN-SRC-557, ES-FORM-13-75, TR-CARRIED-BN-SRC-557 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/natural-deduction/sequents.tex#L138)

## OLP-01aaf38fd71

**Reported** · wording

content/proof-theory/natural-deduction/sequents.tex · line 28

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
rules of \Log{N2} only operate on the succedent of the sequent.
~~~~

**Correction or proposal**

~~~~text
Clarify that the logical connectives are only introduced/eliminated in the succedent while discharging rules remove formulas from the antecedent context.
~~~~

**Evidence**

~~~~text
Spanish qualified that logical operations act on the succedent while the context tracks assumptions and their discharges. (Discharging rules in \Log{N2} (such as \Intro{\lif} and \Elim{\lor}) also remove labelled formulas from the antecedent.)
~~~~

**Scope**  
Review-time pull request reference other lines (#483)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 905 · ES-FORM-13-73, TR-CARRIED-ES-FORM-13-73 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/natural-deduction/sequents.tex#L28)

## OLP-ce9b6b00597

**Reported** · mathematics

content/proof-theory/natural-deduction/sequents.tex · line 36

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
that the rules \Intro{\lif}, \Intro{\lnot}, \Elim{\lor}, and \Elim{\lexists} may, but need not actually discharge assumptions, we allow correct applications of the corresponding rules in \Log{N2c} and~\Log{N2i} also when the corresponding context !!{formula}s $!A$, $!B$, and $!A(a)$ are not present in the context of the relevant premise.
~~~~

**Correction or proposal**

~~~~text
Include \FalseCl and its context formula $\lnot !A$ in the list of vacuous-discharge rules for \Log{N2c}.
~~~~

**Evidence**

~~~~text
Spanish added \FalseCl and its discharged context formula $\lnot !A$ to the list of vacuous-discharge rules. (In \Log{N2c}, \FalseCl may also be applied vacuously without $x:\lnot !A$ in the premise context.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L45)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 906 · ES-FORM-13-74, TR-CARRIED-ES-FORM-13-74 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/natural-deduction/sequents.tex#L36)

## OLP-829c4166dc2

**Reported** · notation

content/proof-theory/natural-deduction/translation-G2i.tex · line 105

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
We can take $\delta_1$ to be $\delta$ plus an application of \Intro{\lif}.
~~~~

**Correction or proposal**

~~~~text
Swap $\delta_1$ and $\delta$: 'We can take $\delta$ to be $\delta_1$ plus an application of \Intro{\lif}.'
~~~~

**Evidence**

~~~~text
Reverses $\delta$ and $\delta_1$, claiming to define the already-given IH proof $\delta_1$ as the target proof $\delta$ plus \Intro{\lif}. (L103 obtains $\delta_1$ of $x:!A, \Gamma' \Sequent !B$ (or $\Gamma' \Sequent !B$) from the IH, and the goal is to construct $\delta$ of $\Gamma' \Sequent !A \lif !B$ by appending \Intro{\lif} to $\delta_1$.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L105)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 914 · BN-SRC-563, ES-FORM-13-81, TR-CARRIED-BN-SRC-563 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/natural-deduction/translation-G2i.tex#L105)

## OLP-720095c67ea

**Reported** · mathematics

content/proof-theory/natural-deduction/translation-G2i.tex · line 121

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Replace every axiom $x:!B \Sequent !B$ in~$\delta_2$ with the !!{proof}~$\delta_3$ \[ \Axiom$x: !A \lif !B \fCenter !A \lif !B$ \AxiomC{} \RightLabel{$\delta_1$} \Deduce$\Gamma_1' \fCenter !A$ \RightLabel{\Elim{\lif}} \BinaryInf$x: !A \lif !B \fCenter !B$ \DisplayProof \] and every occurrence of $x:!B$ in~$\delta_2$ by $x:!A \lif !B$. The result $\Subst{\delta_2}{\delta_3}{x:!B}$ is !!a{proof} of $x:!A \lif !B, \Gamma_1', \Gamma_2' \Sequent !C$.
~~~~

**Correction or proposal**

~~~~text
Change L138 to replace $x:!B$ by $x:!A \lif !B, \Gamma_1'$ in every sequent below the replaced axioms (matching the corrected end-sequent of $\delta_3$).
~~~~

**Evidence**

~~~~text
When grafting $\delta_3$ into $\delta_2$, L138 only replaces $x:!B$ by $x:!A \lif !B$ and omits adding $\Gamma_1'$ to the contexts of sequents below the replaced axioms, which is required to obtain the claimed end-sequent $x:!A \lif !B, \Gamma_1', \Gamma_2' \Sequent !C$. (Since $\delta_3$ ends in $x:!A \lif !B, \Gamma_1' \fCenter !B$, merely replacing $x:!B$ by $x:!A \lif !B$ drops $\Gamma_1'$ at the inference directly below $\delta_3$ and fails to produce $x:!A \lif !B, \Gamma_1', \Gamma_2' \Sequent !C$ on L140.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L138)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 915 · BN-SRC-878, TR-CARRIED-BN-SRC-878 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/natural-deduction/translation-G2i.tex#L121)

## OLP-fa5b81f92c7

**Reported** · notation

content/proof-theory/natural-deduction/translation-G2i.tex · line 122

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Otherwise, we can relabel all formulas and discharge labels in~$\pi_1$ to ensure that no label occurs in both $\delta_1$ and~$\delta_2$.
~~~~

**Correction or proposal**

~~~~text
Replace '$\pi_1$' on L123 with '$\delta_1$'.
~~~~

**Evidence**

~~~~text
Instructs relabelling discharge labels in the unlabelled \Log{G2i} subproof $\pi_1$ instead of in the \Log{N2i} subproof $\delta_1$. ($\pi_1$ is a \Log{G2i} proof with no labels; disjointness of labels between $\delta_1$ and $\delta_2$ requires relabelling $\delta_1$.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L123)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 916 · BN-SRC-564, ES-FORM-13-82, TR-CARRIED-BN-SRC-564 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/natural-deduction/translation-G2i.tex#L122)

## OLP-b2ab5b19bc3

**Reported** · mathematics

content/proof-theory/natural-deduction/translation-G2i.tex · line 126

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\Axiom$x: !A \lif !B \fCenter !A \lif !B$ \AxiomC{} \RightLabel{$\delta_1$} \Deduce$\Gamma_1' \fCenter !A$ \RightLabel{\Elim{\lif}} \BinaryInf$x: !A \lif !B \fCenter !B$
~~~~

**Correction or proposal**

~~~~text
Replace the conclusion on L135 with '$x: !A \lif !B, \Gamma_1' \fCenter !B$'.
~~~~

**Evidence**

~~~~text
The conclusion of \Elim{\lif} in $\delta_3$ omits the context $\Gamma_1'$ from the minor premise $\Gamma_1' \fCenter !A$. (By the \Log{N2i} rule \Elim{\lif} (rules-N2.tex L16-19), combining $x:!A \lif !B \fCenter !A \lif !B$ and $\Gamma_1' \fCenter !A$ yields context $x:!A \lif !B, \Gamma_1'$, not just $x:!A \lif !B$.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L135)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 917 · BN-SRC-565, TR-CARRIED-BN-SRC-565 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/natural-deduction/translation-G2i.tex#L126)

## OLP-03f6847b13e

**Reported** · mathematics

content/proof-theory/natural-deduction/translation-G2i.tex · line 129

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\Axiom$x: !A \lif !B \fCenter !A \lif !B$ \AxiomC{} \RightLabel{$\delta_1$} \Deduce$\Gamma_1' \fCenter !A$ \RightLabel{\Elim{\lif}} \BinaryInf$x: !A \lif !B \fCenter !B$ \DisplayProof \] and every occurrence of $x:!B$ in~$\delta_2$ by $x:!A \lif !B$.
~~~~

**Correction or proposal**

~~~~text
Write \BinaryInf$x: !A \lif !B, \Gamma_1' \fCenter !B$ and note that $\Gamma_1'$ is added to contexts below the replaced axioms.
~~~~

**Evidence**

~~~~text
Spanish added the missing context $, \Gamma_1'$ to the conclusion of $\delta_3$ and noted adding $\Gamma_1'$ to contexts below the replaced axioms. (In \Log{N2i}, \Elim{\lif} combines the contexts of both premises, yielding $x: !A \lif !B, \Gamma_1' \fCenter !B$ (matching the final sequent on line 140).)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L135)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 918 · ES-FORM-13-83, TR-CARRIED-ES-FORM-13-83 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/natural-deduction/translation-G2i.tex#L129)

## OLP-a05e8f291ab

**Reported** · notation

content/proof-theory/natural-deduction/translation-G2i.tex · line 152

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The inductive hypothesis yields proof $\delta_1$ of $\Gamma_1' \Sequent !A$ and $\delta_2$ of $\Gamma_2' \Sequent !A$. By relabelling all formulas and discharge labels in~$\pi_2$ we can ensure that no label occurs in both $\delta_1$ and $\delta_2$.
~~~~

**Correction or proposal**

~~~~text
Replace '$\Gamma_2' \Sequent !A$' with '$\Gamma_2' \Sequent !B$' on L154 and '$\pi_2$' with '$\delta_2$' on L155.
~~~~

**Evidence**

~~~~text
Two typos in Case 6 (\RightR{\land}): states $\delta_2$ proves $\Gamma_2' \Sequent !A$ instead of $\Gamma_2' \Sequent !B$, and tells us to relabel the unlabelled \Log{G2i} subproof $\pi_2$ instead of $\delta_2$. (The second premise $\pi_2$ of \RightR{\land} (L148) is $\Gamma_2 \fCenter !B$, so the IH yields $\delta_2$ of $\Gamma_2' \Sequent !B$, and $\pi_2$ has no labels to relabel.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L154)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 919 · BN-SRC-566, ES-FORM-13-84, TR-CARRIED-BN-SRC-566 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/natural-deduction/translation-G2i.tex#L152)

## OLP-3511566de30

**Reported** · notation

content/proof-theory/natural-deduction/translation-G2i.tex · line 24

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
where $!C \ident \lfalse$ if $\Delta$ is empty and $\Delta = \{!A\}$ otherwise,
~~~~

**Correction or proposal**

~~~~text
Replace '$\Delta = \{!A\}$' on L25 with '$\Delta = \{!C\}$'.
~~~~

**Evidence**

~~~~text
Writes $\Delta = \{!A\}$ instead of $\Delta = \{!C\}$ when $\Delta$ is nonempty, leaving the conclusion formula $!C$ of $\Gamma' \Sequent !C$ undefined in the nonempty case. (Proposition prop:G2i-to-N2i concludes $\Gamma' \Sequent !C$; writing '$\Delta = \{!A\}$ otherwise' introduces an unused symbol $!A$ and never identifies $!C$ with the sole element of $\Delta$.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L25)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 909 · BN-SRC-876, ES-FORM-13-76, TR-CARRIED-BN-SRC-876 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/natural-deduction/translation-G2i.tex#L24)

## OLP-e40adb2fe6a

**Reported** · notation

content/proof-theory/natural-deduction/translation-G2i.tex · line 30

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
We show that if $\pi$ is !!a{proof} of $\Gamma \Sequent \Delta$ in \Log{G2ci},
~~~~

**Correction or proposal**

~~~~text
Replace '\Log{G2ci}' on L31 with '\Log{G2i} + \Cut'.
~~~~

**Evidence**

~~~~text
Uses undefined system name \Log{G2ci} (and omits '+ \Cut') instead of \Log{G2i} + \Cut. (Proposition prop:G2i-to-N2i (L23) states $\Log{G2i} + \Cut$, Case 8 (L185) handles \Cut, and no system \Log{G2ci} exists in the textbook.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L31)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 910 · BN-SRC-559, ES-FORM-13-77, TR-CARRIED-BN-SRC-559 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/natural-deduction/translation-G2i.tex#L30)

## OLP-ee48ae1a790

**Reported** · notation

content/proof-theory/natural-deduction/translation-G2i.tex · line 40

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The inductive hypothesis guarantees that there are !!{proof}s of sequents corresponding to the premises of that rule in~\Log{N2c}.
~~~~

**Correction or proposal**

~~~~text
Replace '\Log{N2c}' on L42 with '\Log{N2i}'.
~~~~

**Evidence**

~~~~text
States the induction hypothesis gives proofs in \Log{N2c} instead of \Log{N2i}. (The section title, Proposition (L23), proof setup (L32), and Case 3 (L93) are all strictly for \Log{N2i}; \Log{N2c} is a typo.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L42)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 911 · BN-SRC-560, ES-FORM-13-78, TR-CARRIED-BN-SRC-560 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/natural-deduction/translation-G2i.tex#L40)

## OLP-ec0f63212da

**Reported** · notation

content/proof-theory/natural-deduction/translation-G2i.tex · line 61

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item If $R$ is \LeftR{\Weakening}, $\pi$ ends in \[ \AxiomC{} \RightLabel{$\pi_1$} \Deduce$\Gamma \fCenter \Delta$ \RightLabel{\RightR{\Weakening}} \UnaryInf$!A, \Gamma \fCenter \Delta$ \DisplayProof \]
~~~~

**Correction or proposal**

~~~~text
Replace '\RightLabel{\RightR{\Weakening}}' on L67 with '\RightLabel{\LeftR{\Weakening}}'.
~~~~

**Evidence**

~~~~text
Labels the left-weakening inference in the Case 2 display tree as \RightR{\Weakening} instead of \LeftR{\Weakening}. (Case 2 is explicitly $R = \LeftR{\Weakening}$ (L62) and adds $!A$ to the left antecedent ($!A, \Gamma \fCenter \Delta$), so the rule label must be \LeftR{\Weakening}.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L67)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 912 · BN-SRC-561, ES-FORM-13-79, TR-CARRIED-BN-SRC-561 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/natural-deduction/translation-G2i.tex#L61)

## OLP-967f4ade657

**Reported** · notation

content/proof-theory/natural-deduction/translation-G2i.tex · line 84

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
replace all labelled !!{formula}s $y:!A$ in~$\pi_1$ by $x:!A$. Since $x$~occurs in the context of the end-sequent of~$\pi_1$ we can assume that no inference in~$\pi_1$ discharges !!a{formula} of the form~$x:!B$, i.e., no $x:!B$ on the left side of a sequent in~$\pi_1$ is active.
~~~~

**Correction or proposal**

~~~~text
Name the IH proof $\delta_1$ on L86 and replace all four occurrences of $\pi_1$ on L89-92 with $\delta_1$.
~~~~

**Evidence**

~~~~text
Performs label replacement and discharge checking four times on the \Log{G2i} subproof $\pi_1$ (which has unlabelled multisets) instead of on the labelled \Log{N2i} proof $\delta_1$ yielded by the induction hypothesis. ($\pi_1$ is a \Log{G2i} proof whose sequents carry no labels at all; $y:!A$ and $x:!B$ only exist in the \Log{N2i} proof returned by the induction hypothesis.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L86)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 913 · BN-SRC-562, ES-FORM-13-80, TR-CARRIED-BN-SRC-562 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/natural-deduction/translation-G2i.tex#L84)

## OLP-153a2585a71

**Reported** · mathematics

content/proof-theory/natural-deduction/translation-N2i.tex · line 105

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
By inductive hypothesis, there is !!a{proof} $\pi_1$ of $\lnot !A, \Gamma' \Sequent \ $. We take the !!{proof}~$\pi$ to be
~~~~

**Correction or proposal**

~~~~text
Note that if `$x:\lnot !A$` is absent from the premise context, apply `\LeftR{\Weakening}` with `$\lnot !A$`, and if `$!A \ident \lfalse$`, cut with `$\lfalse \Sequent \ $` to obtain an empty succedent.
~~~~

**Evidence**

~~~~text
Spanish added handling for vacuous discharge of `$x: \lnot !A$` and for `$!A \ident \lfalse$` in the `\FalseCl` case. (In `\FalseCl`, discharge may be vacuous and `$!A$` may be `$\lfalse$`, in which case `$\Gamma' \Sequent !A$` violates `$\Delta = \emptyset$`.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L117)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 924 · ES-FORM-14-05, TR-CARRIED-ES-FORM-14-05 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/natural-deduction/translation-N2i.tex#L105)

## OLP-a9637afe43a

**Reported** · notation

content/proof-theory/natural-deduction/translation-N2i.tex · line 107

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\AxiomC{} \RightLabel{$\pi_1$} \Deduce$x: \lnot !A, \Gamma' \fCenter $ \RightLabel{\Cut} \BinaryInf$\Gamma' \fCenter !A$ \DisplayProof
~~~~

**Correction or proposal**

~~~~text
Change `\Deduce$x: \lnot !A, \Gamma' \fCenter $` to `\Deduce$\lnot !A, \Gamma' \fCenter $`.
~~~~

**Evidence**

~~~~text
Spanish removed the stray N2 label `x:` from the G2 sequent `\Deduce$x: \lnot !A, \Gamma' \fCenter $`. (Sequents in `\Log{G2c}` are unlabelled multisets, and line 105 states `$\pi_1$` proves `$\lnot !A, \Gamma' \Sequent \ $` without `x:`.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L113)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 925 · ES-FORM-14-04, TR-CARRIED-ES-FORM-14-04 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/natural-deduction/translation-N2i.tex#L107)

## OLP-ceeb2aacc51

**Reported** · mathematics

content/proof-theory/natural-deduction/translation-N2i.tex · line 111

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\RightLabel{$\pi_1$} \Deduce$x: \lnot !A, \Gamma' \fCenter $ \RightLabel{\Cut} \BinaryInf$\Gamma' \fCenter !A$
~~~~

**Correction or proposal**

~~~~text
Remove 'x:' on L113 so it reads '\Deduce$\lnot !A, \Gamma' \fCenter $', and note the cut with $\lfalse \Sequent \ $ if $!A \ident \lfalse$.
~~~~

**Evidence**

~~~~text
In Case 4 (\FalseCl), the \Log{G2} subproof $\pi_1$ carries a stray N2 label 'x:' on $x:\lnot !A, \Gamma' \fCenter$ (and if $!A \ident \lfalse$, an extra cut with $\lfalse \Sequent \ $ is needed to get the required empty succedent). (L105-106 state $\pi_1$ is a \Log{G2} proof of $\lnot !A, \Gamma' \Sequent \ $ without labels; \Log{G2} multisets have no discharge labels, and Prop L17 requires $\Delta = \emptyset$ when $!A \ident \lfalse$.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L113)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 926 · BN-SRC-572, TR-CARRIED-BN-SRC-572 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/natural-deduction/translation-N2i.tex#L111)

## OLP-aff1057c8ef

**Reported** · mathematics

content/proof-theory/natural-deduction/translation-N2i.tex · line 120

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
That is, the translation of a~\Log{N2i} !!{proof} is a \Log{G2i}-!!{proof}.
~~~~

**Correction or proposal**

~~~~text
Replace '\Log{G2i}-!!{proof}' on L121 with '(\Log{G2i} + \Cut)-!!{proof}'.
~~~~

**Evidence**

~~~~text
Calls the translation of an \Log{N2i} proof a \Log{G2i}-proof (which is cut-free), even though Case 3 (\Elim{\lif}) uses \Cut. (Case 3 (L72-85) applies \Cut in translating \Elim{\lif} (an \Log{N2i} rule), and Proposition prop:N2-to-G2 explicitly includes '+ \Cut' on L14.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L119)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 927 · BN-SRC-573, TR-CARRIED-BN-SRC-573 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/natural-deduction/translation-N2i.tex#L120)

## OLP-5d81b6975a3

**Reported** · notation

content/proof-theory/natural-deduction/translation-N2i.tex · line 13

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If $\Log{N2c}\ (\Log{N2i}) \Proves \Gamma \Sequent !A$ then $\Log{G2c}\ (\Log{N2i}) + \Cut \Proves \Gamma' \Sequent \Delta$
~~~~

**Correction or proposal**

~~~~text
Replace '(\Log{N2i})' on L14 with '(\Log{G2i})'.
~~~~

**Evidence**

~~~~text
Writes the parenthetical target system for \Log{N2i} as (\Log{N2i}) instead of (\Log{G2i}). (The section translates from \Log{N2} to \Log{G2} (L11); the classical system translates to \Log{G2c} + \Cut, so the intuitionistic counterpart is \Log{G2i} + \Cut, not \Log{N2i} + \Cut.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L14)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 920 · BN-SRC-568, ES-FORM-14-01, TR-CARRIED-BN-SRC-568 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/natural-deduction/translation-N2i.tex#L13)

## OLP-26bb162048e

**Reported** · mathematics

content/proof-theory/natural-deduction/translation-N2i.tex · line 54

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The inductive hypothesis yields !!a{proof}~$\pi_1$ of $\Gamma' \Sequent !C$, from which we obtain $\pi$ by applying \LeftR{\Weakening} with~$!B$, and then~\RightR{\lif}.
~~~~

**Correction or proposal**

~~~~text
Note that if $!C \ident \lfalse$, the IH yields $\Gamma' \Sequent \ $, so apply \RightR{\Weakening} with $\lfalse$ before \RightR{\lif}.
~~~~

**Evidence**

~~~~text
Case 2 (vacuous \Intro{\lif}) omits the subcase $!C \ident \lfalse$, where the IH produces $\Gamma' \Sequent \ $ (empty succedent) and requires \RightR{\Weakening} with $\lfalse$ before \RightR{\lif} (just as Case 1 handles on L40-43). (When deriving $\Gamma \Sequent !B \lif \lfalse$ vacuously from $\Gamma \Sequent \lfalse$, Proposition prop:N2-to-G2 gives $\pi_1$ of $\Gamma' \Sequent \ $; \RightR{\lif} cannot be applied until $\lfalse$ is restored on the right via \RightR{\Weakening}.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L55)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 921 · BN-SRC-569, ES-FORM-14-02, TR-CARRIED-BN-SRC-569 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/natural-deduction/translation-N2i.tex#L54)

## OLP-a082692b44a

**Reported** · mathematics

content/proof-theory/natural-deduction/translation-N2i.tex · line 69

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The inductive hypothesis yields !!{proof}s $\pi_1$ of $\Gamma_1' \Sequent !B \lif !A$ and $\pi_2$ of $\Gamma_2' \Sequent !B$.
~~~~

**Correction or proposal**

~~~~text
Note that if $!B \ident \lfalse$, the IH on $\delta_2$ yields $\Gamma_2' \Sequent \ $, from which $\Gamma_2' \Sequent \lfalse$ is obtained by \RightR{\Weakening} (or $\pi$ directly by weakenings).
~~~~

**Evidence**

~~~~text
In Case 3 (\Elim{\lif}), overlooks the subcase $!B \ident \lfalse$, where the IH on $\delta_2$ yields $\Gamma_2' \Sequent \ $ (empty succedent) rather than $\Gamma_2' \Sequent !B$. (Take $\Gamma_1 = \{x: \lfalse \lif !A\}$, $\Gamma_2 = \{y: \lfalse\}$ ($!B \ident \lfalse$). By Prop prop:N2-to-G2 (L17), the IH on $\delta_2$ yields $\lfalse \Sequent \ $, not $\lfalse \Sequent \lfalse$, so the displayed \LeftR{\lif} tree requires \RightR{\Weakening} on $\pi_2$ first.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L71)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 922 · BN-SRC-570, TR-CARRIED-BN-SRC-570 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/natural-deduction/translation-N2i.tex#L69)

## OLP-06e27137eed

**Reported** · mathematics

content/proof-theory/natural-deduction/translation-N2i.tex · line 91

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
In the event that $!A \ident \lfalse$, the inductive hypothesis applied to $\delta_2$ yields !!a{proof} of $\Gamma_2' \Sequent \ $, from which we can obtain the !!{proof}~$\pi$ by adding suitable \LeftR{\Weakening} inferences and a \RightR{\Weakening} with~$!A$.
~~~~

**Correction or proposal**

~~~~text
Handle $!B \ident \lfalse$ via $\delta_2 \mapsto \Gamma_2' \Sequent \ $ plus weakenings, and when $!A \ident \lfalse$ obtain $\Gamma_1', \Gamma_2' \Sequent \lfalse$ from the displayed tree and cut it with the axiom $\lfalse \Sequent \ $ to get the empty succedent.
~~~~

**Evidence**

~~~~text
Confuses $!A \ident \lfalse$ with $!B \ident \lfalse$: when $!A \ident \lfalse$, $\delta_2$ proves $\Gamma_2 \Sequent !B$ (not $\lfalse$, so $\Gamma_2' \Sequent \ $ need not be valid), and the required conclusion sequent has an empty succedent (not weakened with $!A$). (Let $!B = P$, $!A = \lfalse$, $\Gamma_1 = \{x: P \lif \lfalse\}$, $\Gamma_2 = \{y: P\}$. Then $\delta_2$ proves $y:P \Sequent P$, and $P \Sequent \ $ is invalid (false when $P$ is true); moreover Proposition L17 demands empty succedent $\Delta = \emptyset$, not $\Delta = \{\lfalse\}$.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L92)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 923 · BN-SRC-571, ES-FORM-14-03, TR-CARRIED-BN-SRC-571 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/natural-deduction/translation-N2i.tex#L91)

## OLP-bde45045209

**Reported** · notation

content/proof-theory/normalization/introduction.tex · line 13

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
This would of course also require !!a{proof}~$\delta_1$ of~$!A$. Your !!{proof}~$\delta_1$ of~$!A \lif !B$, more likely than not, ends in~\Intro{\lif}, which turns !!a{proof}~$\delta_2$ of~$!B$ from the open assumption~$!A$ into one of~$!A \lif !B$. If it does, your final !!{proof} has the form \[ \AxiomC{$\Discharge{!A}{x}$} \RightLabel{$\delta_2$} \DeduceC{$!B$} \DischargeRule{\Intro{\lif}}{x} \UnaryInfC{$!A \lif !B$} \AxiomC{} \RightLabel{$\delta_2$} \DeduceC{$!A$} \RightLabel{\Elim{\lif}} \BinaryInfC{$!B$} \DisplayProof \]
~~~~

**Correction or proposal**

~~~~text
Remove '~\delta_1' from 'Your !!{proof} of $!A \lif !B$' on L16 and replace '\RightLabel{$\delta_2$}' on L27 with '\RightLabel{$\delta_1$}'.
~~~~

**Evidence**

~~~~text
Uses $\delta_1$ for both the proof of $!A$ (L15) and the proof of $!A \lif !B$ (L16), and then labels the right subproof of $!A$ in the displayed tree (L27) as $\delta_2$ instead of $\delta_1$. (L15 defines $\delta_1$ as the proof of $!A$ and L17 defines $\delta_2$ as the proof of $!B$ from $!A$; L16 collides by naming the proof of $!A \lif !B$ also $\delta_1$, and L27 wrongly labels the proof of $!A$ with $\delta_2$.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L16)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 928 · BN-SRC-574, ES-FORM-14-06, ES-FORM-14-07, TR-CARRIED-BN-SRC-574 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/normalization/introduction.tex#L13)

## OLP-713b01278c7

**Reported** · mathematics

content/proof-theory/normalization/introduction.tex · line 54

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The sub-!!{formula} property, that you can always !!{prove} a result using only sub-!!{formula}s of the result in your !!{proof},
~~~~

**Correction or proposal**

~~~~text
State 'subformulas of the result or its open assumptions' (paralleling the formal omission in translations.tex L315-317).
~~~~

**Evidence**

~~~~text
States the subformula property in terms of subformulas of 'the result' only, omitting open assumptions (premises) in natural deduction proofs. (In natural deduction, proving $Q$ from assumptions $P, P \lif Q$ requires $P$ and $P \lif Q$, neither of which is a subformula of $Q$.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L54)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 929 · BN-SRC-575, BN-SRC-879, ES-FORM-14-08, TR-CARRIED-BN-SRC-575 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/normalization/introduction.tex#L54)

## OLP-294370cc2b7

**Reported** · notation

content/proof-theory/normalization/permutations.tex · line 21

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
For instance, if the inferences involved are \Elim{\lor} and \Elim{\land}, $!A \ident !B \lor !C$ and there is a sub-!!{proof}~$\delta_1$ that ends in:
~~~~

**Correction or proposal**

~~~~text
Replace '$!A \ident !B \lor !C$' on L22 with '$!A \ident !B \land !C$'.
~~~~

**Evidence**

~~~~text
States the cut formula is $!A \ident !B \lor !C$ when the displayed derivation and L41 eliminate the conjunction $!B \land !C$ via \Elim{\land}[1]. (In the displayed proof on L24-39, the conclusion of \Elim{\lor} and major premise of \Elim{\land}[1] is $!B \land !C$ (confirmed on L41 'the lower $!B \land !C$'), not $!B \lor !C$.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L22)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 930 · BN-SRC-577, ES-FORM-14-09, TR-CARRIED-BN-SRC-577 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/normalization/permutations.tex#L21)

## OLP-2c5640ac7d6

**Reported** · mathematics

content/proof-theory/normalization/permutations.tex · line 214

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\caption{Some permutation conversions for \Log{N1i}.}
~~~~

**Correction or proposal**

~~~~text
Move \ollabel{tab:permutation-conversions} inside \caption{Some permutation conversions for \Log{N1i}.\ollabel{tab:permutation-conversions}} (or immediately after \end{longtable}).
~~~~

**Evidence**

~~~~text
Lines 306-308 place \ollabel{tab:permutation-conversions} immediately after \caption{...} (without \\) inside \begin{longtable}...\end{longtable}. When open-logic-debug.sty is loaded (standalone section/chapter/part or debug reader), \ollabel invokes \oldebugnote* -> \marginnote inside longtable's alignment and triggers a 100% deterministic infinite loop under both pdflatex and xelatex.
~~~~

**Scope**  
Review-time pull request reference other lines (#483)

**Attribution**  
ta, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 932 · GEMINI-TA-EF-010, TR-CARRIED-GEMINI-TA-EF-010, GEMINI-TR-EF-005 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/normalization/permutations.tex#L214)

## OLP-6b695448fe2

**Reported** · mathematics

content/proof-theory/normalization/permutations.tex · line 377

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
would be violated. Recall, however, that we assume our !!{proof}s are regular: every eigenvariable is the eigenvariable of a single inference and only occurs above the minor premise of \Elim{\lexists} in the !!{proof}. In particular, $c$~cannot occur in $\delta_3$ or~$\delta_4$.
~~~~

**Correction or proposal**

~~~~text
Note that after duplicating `$\delta_5$`, eigenvariables inside the two copies must be renamed apart so the resulting proof remains regular.
~~~~

**Evidence**

~~~~text
Spanish added that eigenvariables in the duplicated copies of `$\delta_5$` must be renamed to maintain regularity. (Duplicating `$\delta_5$` duplicates every eigenvariable inference inside `$\delta_5$`, violating regularity unless renamed.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L353)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 933 · ES-FORM-14-11, TR-CARRIED-ES-FORM-14-11 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/normalization/permutations.tex#L377)

## OLP-062b2a83afa

**Reported** · mathematics

content/proof-theory/normalization/permutations.tex · line 386

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
no maximal cut in $\delta_5$. We will ensure this by always selecting a \emph{topmost} maximal cut, that is a maximal cut such that the sub-!!{proof} (in this case,~$\delta_1$) contains no maximal cut that ends above the last inference in the sub-!!{proof}. This rules out the
~~~~

**Correction or proposal**

~~~~text
Define topmost maximal cut so that `$\delta_1$` contains no other maximal cut ending above the premises of its last inference.
~~~~

**Evidence**

~~~~text
Spanish changed `ends above the last inference in the sub-!!{proof}` to ending strictly above the premises of the last inference (and softened `have not reduced` to `might not have reduced`). (The maximal cut being permuted itself ends at a premise of the last inference of `$\delta_1$`, i.e., above the last inference.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L385)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 934 · ES-FORM-14-12, TR-CARRIED-ES-FORM-14-12 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/normalization/permutations.tex#L386)

## OLP-0d4001e2959

**Reported** · mathematics

content/proof-theory/normalization/permutations.tex · line 67

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
So the cut rank of the new !!{proof} has not increased, and the cut length of the new !!{proof} is less than that of the old !!{proof}. \begin{prob} After a permutation conversion, the length of at least one cut is reduced by~$1$. If we permute \Elim{\land} across an~\Elim{\lor}, there are actually two cut segments the length of which decrease, so in this case the cut length of the !!{proof} decreases by at least~$2$. Can the cut length of !!a{proof} decrease by more than~$2$ by a single such permutation? Can the cut \emph{rank} decrease? \end{prob}
~~~~

**Correction or proposal**

~~~~text
Qualify both claims with 'either the cut rank decreases, or the cut rank stays the same and the cut length decreases (by at least $2$)'.
~~~~

**Evidence**

~~~~text
Unmarked Bengali edit added 'if the cut rank is unchanged' in both L75-77 and L82-84 because permuting \Elim{\land} over \Elim{\lor} can eliminate the only maximal cut and drop the cut rank, in which case the new cut length (sum of lengths of lower-rank maximal cuts) can actually increase. (If $!D \ident !E \ident !B \land !C$ are open assumptions in $\delta_3, \delta_4$, permuting \Elim{\land} above \Elim{\lor} turns the sole maximal cut of length $2$ into non-cuts (assumptions), dropping the cut rank; if $\delta$ has lower-rank cuts of total length $10$, the cut length jumps from $2$ to $10$ (cf. L85 asking 'Can the cut rank decrease?').)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L68)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 931 · unmarked-permutations.tex-1, ES-FORM-14-10, TR-CARRIED-unmarked-permutations.tex-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/normalization/permutations.tex#L67)

## OLP-c8de96ff5d1

**Reported** · mathematics

content/proof-theory/normalization/reductions.tex · line 12

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If a cut in !!a{proof} in \Log{N1i} has length~$1$, it is a segment consisting of a single !!{formula} occurrence, and that !!{formula} is both the conclusion of !!a{introduction} inference and the major premise of !!a{elimination} inference. In the normalization proof,
~~~~

**Correction or proposal**

~~~~text
Mention `or \FalseInt` in the initial characterization of length-1 cuts (and in item 2 when `$\delta_3$` ends in `\FalseInt`).
~~~~

**Evidence**

~~~~text
Spanish added `\FalseInt` alongside `!!a{introduction} inference` for cuts of length 1 (and likewise in item 2, lines 88-94). (Both `segments.tex` and lines 266-269 define a length-1 cut to include conclusions of `\FalseInt` as well as introduction rules.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L15)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 935 · ES-FORM-14-13, TR-CARRIED-ES-FORM-14-13 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/normalization/reductions.tex#L12)

## OLP-aaf1efd6cd9

**Reported** · notation

content/proof-theory/normalization/reductions.tex · line 299

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\AxiomC{$\Discharge{!B}{x}$} \RightLabel{$\delta_3$} \DeduceC{$!D$} \AxiomC{$\Discharge{!C}{x}$} \RightLabel{$\delta_4$} \DeduceC{$!D$} \RightLabel{\Elim{\lor}} \TrinaryInfC{$!D$}
~~~~

**Correction or proposal**

~~~~text
Change '\Discharge{!C}{x}' on L304 to '\Discharge{!C}{y}' and '\RightLabel{\Elim{\lor}}' on L307 to '\DischargeRule{\Elim{\lor}}{x\,y}'.
~~~~

**Evidence**

~~~~text
Assigns the same discharge label $x$ to both distinct assumptions $!B$ and $!C$ (violating N1i's label compatibility rule) and omits the discharge labels on \Elim{\lor}. (By rules-proofs.tex L95-96 and L184-185, no two different formulas in an N1i proof may share a discharge label; assigning $x$ to both $!B$ and $!C$ is illegal in N1i.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L304)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 941 · BN-SRC-581, ES-FORM-14-17, TR-CARRIED-BN-SRC-581 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/normalization/reductions.tex#L299)

## OLP-c8fdc4086e8

**Reported** · mathematics

content/proof-theory/normalization/reductions.tex · line 52

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
By $\Subst{\delta_2}{\delta_3}{!B^x}$ we mean the !!{proof} that results from~$\delta_2$ by replacing every assumption~$!B$ that's labelled~$x$ with the entire !!{proof}~$\delta_3$.
~~~~

**Correction or proposal**

~~~~text
Insert 'undischarged' (or 'open') before 'assumption~$!B$' on L53 (and note discharge-label hygiene from grafting.tex).
~~~~

**Evidence**

~~~~text
Says 'every assumption $!B$ that's labelled $x$' instead of 'every *open* (undischarged) assumption $!B$ labelled $x$' in $\delta_2$, omitting the undischarged qualifier from grafting.tex L47. (In grafting.tex L47, $\Subst{\delta_2}{\delta_3}{!B^x}$ explicitly replaces every *undischarged* occurrence of $!B^x$; if $\delta_2$ contains an inner discharge of $!B^x$ (allowed since same formula/same label), replacing that already-discharged leaf corrupts the proof.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L53)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 936 · BN-SRC-880, ES-FORM-14-14, TR-CARRIED-BN-SRC-880 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/normalization/reductions.tex#L52)

## OLP-510bf47a1a8

**Reported** · mathematics

content/proof-theory/normalization/reductions.tex · line 54

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
This !!{proof} no longer has open assumptions of the form~$!B$ with label~$x$.
~~~~

**Correction or proposal**

~~~~text
State only that the replaced occurrences of $!B^x$ from $\delta_2$ are no longer open (any remaining open $!B^x$ come from $\delta_3$, which were already open in $\delta_1$).
~~~~

**Evidence**

~~~~text
Claims $\Subst{\delta_2}{\delta_3}{!B^x}$ has no open assumptions $!B^x$, overlooking that $\delta_3$ itself may have open assumptions $!B^x$ (same formula, same label, which is compatible under N1i rules). (Let $\delta_3$ be the height-0 assumption $!B^x$ and $\delta_2$ be $!B^x$ (so $!C = !B$). In $\delta_1$, all $x$-labelled assumptions are $!B$ (compatible!), and $\Subst{\delta_2}{\delta_3}{!B^x} = !B^x$ still has $!B^x$ as an open assumption.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L53)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 937 · BN-SRC-881, TR-CARRIED-BN-SRC-881 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/normalization/reductions.tex#L54)

## OLP-3f1245e4198

**Reported** · mathematics

content/proof-theory/normalization/reductions.tex · line 57

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Hence, the new !!{proof} has the same open assumptions as~$\delta_1$,
~~~~

**Correction or proposal**

~~~~text
Replace 'has the same open assumptions as $\delta_1$' with 'has its open assumptions among those of $\delta_1$' (a subset).
~~~~

**Evidence**

~~~~text
Claims $\Subst{\delta_2}{\delta_3}{!B^x}$ has the *same* open assumptions as $\delta_1$, which fails when \Intro{\lif} discharges $!B^x$ vacuously and $\delta_3$ is discarded together with its open assumptions. (Let $\delta_2$ be the assumption $!C^y$ (no $!B^x$ occurs) and $\delta_3$ be the assumption $!B^z$. Then $\delta_1$ has open assumptions $\{!C^y, !B^z\}$, while $\Subst{\delta_2}{\delta_3}{!B^x} = !C^y$ has open assumptions only $\{!C^y\} \subsetneq \{!C^y, !B^z\}$.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L56)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 938 · BN-SRC-882, TR-CARRIED-BN-SRC-882 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/normalization/reductions.tex#L57)

## OLP-10405f11693

**Reported** · notation

content/proof-theory/normalization/reductions.tex · line 65

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Any cut that lies entirely within $\delta_2$, $\delta_3$, or $\delta_4$, or entirely outside~$\delta_1$ in~$\delta$ is unchanged:
~~~~

**Correction or proposal**

~~~~text
Replace '$\delta_2$, $\delta_3$, or $\delta_4$' on L65-66 with '$\delta_2$ or $\delta_3$'.
~~~~

**Evidence**

~~~~text
Mentions an undefined subproof $\delta_4$, whereas the \Intro{\lif}/\Elim{\lif} example on L29-41 has only $\delta_2$ and $\delta_3$. (L29-41 define only $\delta_1, \delta_2, \delta_3$; '$\delta_4$' on L66 is a copy-paste leftover from permutations.tex L71-72.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L64)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 939 · BN-SRC-578, ES-FORM-14-15, TR-CARRIED-BN-SRC-578 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/normalization/reductions.tex#L65)

## OLP-3d2b98a9c8d

**Reported** · mathematics

content/proof-theory/normalization/reductions.tex · line 76

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
happen. We do so by applying reduction conversions only to \emph{rightmost} maximal cuts, that is, to cuts which are such that no maximal cut lies on a branch through~$\delta$ to the right of the cut being reduced. If there were a cut in~$\delta_3$ it would be to the right of the cut being reduced here, and so we wouldn't be working on a rightmost cut. By always selecting rightmost cuts, we
~~~~

**Correction or proposal**

~~~~text
Write `a maximal cut in~$\delta_3$` on line 83 and clarify how topmost/rightmost selection avoids duplicating maximal cuts in other reduction rules.
~~~~

**Evidence**

~~~~text
Spanish added the topmost condition alongside rightmost and added `maximal` in `If there were a cut in~$\delta_3$`. (A non-maximal cut in `$\delta_3$` does not disqualify a rightmost maximal cut, nor does duplicating it increase cut length.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L80)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 940 · ES-FORM-14-16, TR-CARRIED-ES-FORM-14-16 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/normalization/reductions.tex#L76)

## OLP-d8e1759d8c1

**Reported** · mathematics

content/proof-theory/normalization/segments.tex · line 100

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The \emph{rank} of a cut is~$\depth{!A}$. The \emph{cut rank}~$\cutrank{\delta}$ of !!a{proof}~$\delta$ is the maximal rank of cuts in~$\delta$. A cut is \emph{maximal} in~$\delta$ if its rank
~~~~

**Correction or proposal**

~~~~text
Add `and $0$ if $\delta$ contains no cuts` to the definition of `$\cutrank{\delta}$`.
~~~~

**Evidence**

~~~~text
Spanish added that `$\cutrank{\delta} = 0$` when `$\delta$` contains no cuts. (Without the empty-set base case, the maximal rank of cuts in a normal proof is undefined.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L104)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 944 · ES-FORM-14-20 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/normalization/segments.tex#L100)

## OLP-58f1ea04fe1

**Reported** · wording

content/proof-theory/normalization/segments.tex · line 64

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
called \emph{segments}. In our example, it's a sequence of occurrences of~$!A \lif !B$, where a minor premise of $\Elim{\lor}$ or $\Elim{\lexists}$ follows its conclusion. In the example, there are two such segments, each containing three occurrences of~$!A \lif !B$.
~~~~

**Correction or proposal**

~~~~text
Change `where a minor premise of $\Elim{\lor}$ or $\Elim{\lexists}$ follows its conclusion` to `where the conclusion of $\Elim{\lor}$ or $\Elim{\lexists}$ follows a minor premise`.
~~~~

**Evidence**

~~~~text
Spanish reversed `where a minor premise of $\Elim{\lor}$ or $\Elim{\lexists}$ follows its conclusion` so the conclusion follows a minor premise. (Item 3 of the definition immediately below specifies `$!A_i$` is a minor premise and `$!A_{i+1}$` is the conclusion, so the conclusion follows the minor premise.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L66)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 942 · ES-FORM-14-18 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/normalization/segments.tex#L64)

## OLP-3c0eb66e06e

**Reported** · mathematics

content/proof-theory/normalization/segments.tex · line 95

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
However, a segment of length~$1$ does have to be the conclusions of !!{introduction} rules to count as a cut.
~~~~

**Correction or proposal**

~~~~text
Change L96 to 'the conclusion of !!a{introduction} rule or of \FalseInt' (also fixing plural 'the conclusions of introduction rules').
~~~~

**Evidence**

~~~~text
Omits 'or of \FalseInt' when restating the length-1 cut condition immediately after Definition L88-91 (which explicitly includes conclusions of \FalseInt). (Definition L88-91 defines a length-1 cut as 'the conclusion of !!a{introduction} inference or of \FalseInt'; L96 contradicts it 6 lines later by excluding \FalseInt.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L96)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 943 · BN-SRC-583, ES-FORM-14-19 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/normalization/segments.tex#L95)

## OLP-77ad30f27d5

**Reported** · mathematics

content/proof-theory/normalization/translations.tex · line 121

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
We now distiguish cases according to the form of~$!C$. Since every $S_i$ in the main branch is major premise of !!a{elimination} rule, this also applies to $x:!C \Sequent !C$.
~~~~

**Correction or proposal**

~~~~text
Change `every $S_i$ in the main branch` to `every $S_i$ in the main branch with $i < n$`.
~~~~

**Evidence**

~~~~text
Spanish restricted `every $S_i$ in the main branch` to `with $i < n$`. (The final sequent `$S_n$` on the main branch is the end-sequent of `$\delta$`, not a major premise of an elimination rule.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L121)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 952 · ES-FORM-14-27, TR-CARRIED-ES-FORM-14-27 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/normalization/translations.tex#L121)

## OLP-19e212820fb

**Reported** · mathematics

content/proof-theory/normalization/translations.tex · line 133

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The main branch includes $x:!D \land !E \Sequent !D$ contains no   major premise of \Intro{\lif}, \Intro{\lnot} nor a minor premise of   \Elim{\lor} or \Elim{\lexists}, the context !!{formula}s in $x:!D
~~~~

**Correction or proposal**

~~~~text
Rewrite as 'Since the main branch containing $x:!D \land !E \Sequent !D$ contains no major premise...'.
~~~~

**Evidence**

~~~~text
Run-on sentence with two adjacent finite verbs ('includes ... contains') and comma splice.
~~~~

**Scope**  
Review-time pull request reference yes (#483 L133)

**Attribution**  
tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 953 · GEMINI-TR-EF-008 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/normalization/translations.tex#L133)

## OLP-c5c4405c89a

**Reported** · mathematics

content/proof-theory/normalization/translations.tex · line 136

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Moreover, we can turn the !!{proof} $\delta$ into a !!{proof}~$\delta_1$ by replacing the sub-!!{proof} ending in \Elim{\land} by $x:!D \Sequent !D$ and replacing $x:!D \land !E$ in the context of every sequent along the main branch by $x:!D$, i.e., turn \[ \bottomAlignProof \Axiom$x:!D \land !E \fCenter !D \land !E$ \RightLabel{\Elim{\land}[1]} \UnaryInf$x:!D \land !E \fCenter !D$ \Deduce$x:!D \land !E, \Gamma_1 \fCenter !A$ \DisplayProof \quad\text{ into }\quad \bottomAlignProof \Axiom$x:!D \fCenter !D$ \Deduce$x:!D, \Gamma_1 \fCenter !A$ \DisplayProof \]
~~~~

**Correction or proposal**

~~~~text
Use a fresh label `$z$` for the new axiom `$z:!D \Sequent !D$` (and `$z:!E \Sequent !E$` on line 255) and preserve copies of `$x:!D \land !E$` originating from minor premises.
~~~~

**Evidence**

~~~~text
Spanish used a fresh label `$z$` and recalculated contexts along the main branch in the `\land` and `\lif` cases instead of blindly replacing `$x:!D \land !E$` by `$x:!D$`. (Label `x` or the assumption `$x:!D \land !E$` may also enter the context from a minor premise along the main branch, so global replacement breaks validity.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L83)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 954 · ES-FORM-14-28, TR-CARRIED-ES-FORM-14-28 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/normalization/translations.tex#L136)

## OLP-8b673656587

**Reported** · mathematics

content/proof-theory/normalization/translations.tex · line 139

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
by replacing the sub-!!{proof} ending in \Elim{\land} by $x:!D \Sequent !D$ and replacing $x:!D \land !E$ in the context of every sequent along the main branch by $x:!D$,
~~~~

**Correction or proposal**

~~~~text
Use a fresh label $y:!D$ on the main branch, rebuild contexts from all branches (keeping $x:!D \land !E$ if still used in side branches), and apply \LeftR{\Contraction} in \Log{G2i} after \LeftR{\land} if needed.
~~~~

**Evidence**

~~~~text
Reusing label $x$ for $!D$ along the main branch causes a label clash if another branch of $\delta$ also uses the open assumption $x:!D \land !E$, violating N2i's requirement that each label designates a unique formula. (Let $\delta$ derive $x:!D \land (!D \lif !A) \Sequent !A$ by \Elim{\lif} from \Elim{\land}[2] (main branch) and \Elim{\land}[1] (minor branch). Replacing $x:!D \land (!D \lif !A)$ by $x:!D \lif !A$ on the main branch leaves $x:!D \lif !A$ and $x:!D \land (!D \lif !A)$ colliding at the same \Elim{\lif} step.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L83)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 955 · BN-SRC-884, TR-CARRIED-BN-SRC-884 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/normalization/translations.tex#L139)

## OLP-2d2fad6ab13

**Reported** · notation

content/proof-theory/normalization/translations.tex · line 14

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
First of all, the result of translating cut-free \Log{2i} !!{proof}s results in normal \Log{N2i}-!!{proof}s.
~~~~

**Correction or proposal**

~~~~text
Replace '\Log{2i}' on L15 with '\Log{G2i}'.
~~~~

**Evidence**

~~~~text
Writes non-existent system name \Log{2i} instead of \Log{G2i} (also awkward 'the result of translating ... results in'). (The section title (L11) and L13 discuss \Log{G2i} and \Log{N2i}; \Log{2i} is a missing-G typo.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L15)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 945 · BN-SRC-584, ES-FORM-14-21, TR-CARRIED-BN-SRC-584 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/normalization/translations.tex#L14)

## OLP-ea667db01e9

**Reported** · notation

content/proof-theory/normalization/translations.tex · line 156

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The induction hypothesis applies to $\delta_1$, since the number of inferences in $\delta$ is the number of inferences in $\delta'$ plus~$1$.
~~~~

**Correction or proposal**

~~~~text
Replace '$\delta'$' on L158 with '$\delta_1$'.
~~~~

**Evidence**

~~~~text
Refers to undefined proof $\delta'$ instead of the newly constructed $\delta_1$. (L139 and L156 both name the reduced proof $\delta_1$; $\delta'$ is never defined in Case 3.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L158)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 956 · BN-SRC-587, ES-FORM-14-29, TR-CARRIED-BN-SRC-587 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/normalization/translations.tex#L156)

## OLP-1911911e09e

**Reported** · notation

content/proof-theory/normalization/translations.tex · line 160

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
By induction hypothesis, there is a \Log{G2i}-!!{proof} $\pi_1$ of $x:!D, \Gamma_1 \Sequent !A$.
~~~~

**Correction or proposal**

~~~~text
Replace '$x:!D, \Gamma_1 \Sequent !A$' on L161 with '$!D, \Gamma_1' \Sequent !A$' (matching L166).
~~~~

**Evidence**

~~~~text
Writes the end-sequent of the \Log{G2i} proof $\pi_1$ with N2 labels ($x:!D, \Gamma_1 \Sequent !A$) instead of the unlabelled multiset $!D, \Gamma_1' \Sequent !A$. (\Log{G2i} sequents have unlabelled multisets, and the very next display on L166 writes '\Deduce$!D, \Gamma_1' \fCenter !A$'.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L159)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 957 · BN-SRC-588, ES-FORM-14-30, TR-CARRIED-BN-SRC-588 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/normalization/translations.tex#L160)

## OLP-bd473b77a42

**Reported** · mathematics

content/proof-theory/normalization/translations.tex · line 163

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If $!A \ident \lfalse$ we insert a \RightR{\Weakening}, e.g, \[ \AxiomC{} \RightLabel{$\pi_1$} \Deduce$!D, \Gamma_1' \fCenter $ \RightLabel{\LeftR{\land}} \UnaryInf$!D \land !E, \Gamma_1' \fCenter $ \RightLabel{\RightR{\Weakening}} \UnaryInf$!D \land !E, \Gamma_1' \fCenter !A$ \DisplayProof \]
~~~~

**Correction or proposal**

~~~~text
Remove the final \RightR{\Weakening} restoring $!A$ in Cases 3, 4, and 5 (keeping only the \RightR{\Weakening} for $!D$ on $\pi_1$ in Case 5 when $!D \ident \lfalse$) so the conclusion sequent retains an empty succedent.
~~~~

**Evidence**

~~~~text
All three $!A \ident \lfalse$ diagrams (L171-182, L213-233, L292-308) apply \RightR{\Weakening} to put $!A$ (i.e. $\lfalse$) back in the succedent, violating Proposition prop:normal-N2i-to-G2i's requirement that $\Delta = \emptyset$ whenever $!A \ident \lfalse$. (Proposition prop:normal-N2i-to-G2i (L77-78) explicitly defines $\Delta = \emptyset$ if $!A \ident \lfalse$, so the target \Log{G2i} sequent must be $\Gamma' \Sequent \ $, not $\Gamma' \Sequent \lfalse$.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L162)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 958 · BN-SRC-887, ES-FORM-14-31, TR-CARRIED-BN-SRC-887 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/normalization/translations.tex#L163)

## OLP-52c09f5411d

**Reported** · mathematics

content/proof-theory/normalization/translations.tex · line 25

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If $\Log{G2i} \Proves \Gamma \Sequent \Delta$ then there is a normal \Log{N2c}-!!{proof}~$\delta$ of $\Gamma' \Sequent !C$, where the set~$\Gamma'$ of labelled !!{formula}s corresponds to the multiset~$\Gamma$,
~~~~

**Correction or proposal**

~~~~text
Replace '\Log{N2c}' on L27 with '\Log{N2i}', and add 'where $!C \ident \lfalse$ if $\Delta$ is empty and $\Delta = \{!C\}$ otherwise'.
~~~~

**Evidence**

~~~~text
Two errors in the Corollary: names the target system \Log{N2c} instead of \Log{N2i}, and leaves $!C$ completely unbound relative to $\Delta$. (The section and L15 concern \Log{N2i} (via prop:G2i-to-N2i), and $!C$ on L27 is never tied to $\Delta$ anywhere in the Corollary.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L28)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 946 · BN-SRC-585, ES-FORM-14-22, TR-CARRIED-BN-SRC-585 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/normalization/translations.tex#L25)

## OLP-96ff7e81276

**Reported** · mathematics

content/proof-theory/normalization/translations.tex · line 253

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
by replacing the sub-!!{proof} ending in \Elim{\lif} by $x:!E \Sequent !E$ and replacing $x:!D \lif !E, \Gamma_1$ in the context of every sequent along the main branch by $x:!E$,
~~~~

**Correction or proposal**

~~~~text
Use a fresh label $y:!E$ for the replaced axiom, recompute sequent contexts from the actual unions of branches in $\delta_2'$, and contract duplicated multisets in \Log{G2i} via \LeftR{\Contraction}.
~~~~

**Evidence**

~~~~text
Replacing $x:!D \lif !E, \Gamma_1$ with $x:!E$ along the main branch both risks clashing label $x$ with $x:!D \lif !E$ used in another branch of $\delta_2$ and wrongly strips shared assumptions in $\Gamma_1 \cap \Gamma_2$ that also come from minor branches of $\delta_2$. (If $\Gamma_1$ and $\Gamma_2$ share an assumption $z:!F$ (or another branch of $\delta_2$ also uses $x:!D \lif !E$), deleting $\Gamma_1$ along the main branch loses $z:!F$ coming from $\delta_2$'s side branch, and reusing label $x$ for $!E$ clashes with $x:!D \lif !E$.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L83)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 959 · BN-SRC-885, TR-CARRIED-BN-SRC-885 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/normalization/translations.tex#L253)
