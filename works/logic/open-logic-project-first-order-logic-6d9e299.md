# Open Logic Project · First order logic

Open Logic Project contributors

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

120 reported

## OLP-4bec059dd4e

**Reported** · mathematics

content/first-order-logic/axiomatic-deduction/axioms-rules-quantifiers.tex · line 21

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item If $!B \lif !A(a)$ already occurs in the !!{derivation} and $a$ does not occur in~$\Gamma$ or~$!B$, then $!B \lif \lforall[x][!A(x)]$ is a correct inference step. \item If $!A(a) \lif !B$ already occurs in the !!{derivation} and $a$ does not occur in~$\Gamma$ or~$!B$, then $\lexists[x][!A(x)] \lif !B$ is a correct inference step.
~~~~

**Correction or proposal**

~~~~text
Require that the constant symbol $a$ does not occur in $\Gamma$, $!B$, or $!A(x)$.
~~~~

**Evidence**

~~~~text
The eigenvariable side condition omits requiring that $a$ does not occur in $!A(x)$ (and does not specify that $a$ is a constant symbol or address finite support). (Without forbidding $a$ in $!A(x)$, taking $!A(x) \ident (x = a)$ lets rule 1 infer $!B \lif \lforall[x][x = a]$ from $!B \lif a = a$.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L25)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 88 · ES-FORM-02-20 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/axiomatic-deduction/axioms-rules-quantifiers.tex#L21)

## OLP-26be97c6e7a

**Reported** · mathematics

content/first-order-logic/axiomatic-deduction/axioms-rules-quantifiers.tex · line 25

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item If $!B \lif !A(a)$ already occurs in the !!{derivation} and $a$ does not occur in~$\Gamma$ or~$!B$, then $!B \lif \lforall[x][!A(x)]$ is a correct inference step.
~~~~

**Correction or proposal**

~~~~text
Change 'does not occur in \Gamma or !B' to 'does not occur in \Gamma, !B, or !A(x)' (or \lforall[x][!A(x)] / \lexists[x][!A(x)]) in both items.
~~~~

**Evidence**

~~~~text
Both \QR clauses (lines 25-30) state only that a does not occur in \Gamma or !B, omitting the essential eigenvariable condition that a also not occur in !A(x). (Without forbidding a in !A(x), take \Gamma=\emptyset, !B=\ltrue, !A(x)=(x=a): from valid \ltrue \lif (a=a), rule 1 would derive invalid \ltrue \lif \lforall[x][x=a]; soundness.tex lines 81-82 and 103 explicitly require c not to occur in !B(x).)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L25)

**Attribution**  
bn, ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 89 · unmarked-axioms-rules-quantifiers-1, F8-MR-EN-051 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/axiomatic-deduction/axioms-rules-quantifiers.tex#L25)

## OLP-94a796b7b6c

**Reported** · mathematics

content/first-order-logic/axiomatic-deduction/deduction-theorem-quantifiers.tex · line 27

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If the inference rule is \QR, we know that $!B \ident !C \lif \lforall[x][!D(x)]$ and !!a{formula} of the form $!C \lif !D(a)$ appears earlier in the !!{derivation}, where $a$ does not occur in~$!C$, $!A$, or $\Gamma$.
~~~~

**Correction or proposal**

~~~~text
Add $!D(x)$ to the formulas in which $a$ does not occur, and state the universal form as one of the two \QR{} cases.
~~~~

**Evidence**

~~~~text
Omits $!D(x)$ from the eigenvariable non-occurrence condition for $a$ (and asserts $!B$ has the universal form before deferring the existential case). (To apply \QR{} validly to $(!A \land !C) \lif !D(a)$, the constant $a$ must also not occur in $!D(x)$.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L31)

**Attribution**  
es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 90 · ES-FORM-02-21, F8-MR-EN-056, TR-CARRIED-ES-FORM-02-21 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/axiomatic-deduction/deduction-theorem-quantifiers.tex#L27)

## OLP-fee870e500b

**Reported** · mathematics

content/first-order-logic/axiomatic-deduction/deduction-theorem-quantifiers.tex · line 31

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
where $a$ does not occur in~$!C$, $!A$, or $\Gamma$.
~~~~

**Correction or proposal**

~~~~text
Change 'in !C, !A, or \Gamma' to 'in !C, !A, !D(x), or \Gamma'.
~~~~

**Evidence**

~~~~text
Line 31 omits !D(x) from the eigenvariable condition for \QR (mirroring axioms-rules-quantifiers.tex). (If a occurs in !D(x), then (!A \land !C) \lif !D(a) does not legitimately yield (!A \land !C) \lif \lforall[x][!D(x)] by sound \QR (e.g., !D(x)=(x=a)); soundness.tex line 81-82 requires freshness wrt the quantified formula.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L31)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 91 · unmarked-deduction-theorem-quantifiers-1, TR-CARRIED-unmarked-deduction-theorem-quantifiers-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/axiomatic-deduction/deduction-theorem-quantifiers.tex#L31)

## OLP-a8cb8deaf0b

**Reported** · notation

content/first-order-logic/axiomatic-deduction/deduction-theorem.tex · line 69

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\olref{prop:mp} gives $\Gamma \Proves !A \lif !B$. If $!B \in \{ !A\}$ then $\Gamma \Proves !A \lif !B$ because the last !!{sentence}~$!A \lif !B$ is the same as $!A \lif !A$, and we have !!{derive}d that in \olref[pro]{ex:identity}.
~~~~

**Correction or proposal**

~~~~text
Use the formula token at this point, as proposed in PR #474.
~~~~

**Evidence**

~~~~text
The deduction-theorem induction begins with a sentence token although its derivations are stated for formulas.
~~~~

**Scope**  
Review-time pull request reference yes (#474 L71)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 92 · F8-MR-EN-055, TR-CARRIED-F8-MR-EN-055 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/axiomatic-deduction/deduction-theorem.tex#L69)

## OLP-e51877796d3

**Reported** · mathematics

content/first-order-logic/axiomatic-deduction/identity.tex · line 36

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{prop}\ollabel{prop:iden1} $\Gamma \Proves \eq[t][t]$, for any term $t$ and set~$\Gamma$. \end{prop} \begin{prop}\ollabel{prop:iden2} If $\Gamma \Proves !A(t_1)$ and $\Gamma \Proves \eq[t_1][t_2]$, then $\Gamma \Proves !A(t_2)$. \end{prop}
~~~~

**Correction or proposal**

~~~~text
Restrict prop:iden1 to 'any closed term t' and prop:iden2 to 'closed terms t_1, t_2'.
~~~~

**Evidence**

~~~~text
Axioms ax:id1 and ax:id2 (line 23) are restricted to 'closed terms t, t_1, t_2', but prop:iden1 says 'for any term t' and prop:iden2 omits 'for closed terms t_1, t_2'. (For an open term t (e.g. a variable x), \eq[x][x] is not an instance of ax:id1 (which requires closed terms), and the proof of prop:iden2 invokes ax:id2 directly on t_1, t_2, which only applies when t_1, t_2 are closed.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L39)

**Attribution**  
bn, es, ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 93 · BN-SRC-066, EFR-054, FR-B-031, F8-MR-EN-061 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/axiomatic-deduction/identity.tex#L36)

## OLP-9fedaa6c173

**Reported** · mathematics

content/first-order-logic/axiomatic-deduction/proof-theoretic-notions.tex · line 123

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If $\Gamma \Proves !A$, then there is a finite sequence of !!{formula}s $!A_1$, \dots,~$!A_n$ so that $!A \ident !A_n$ and each $!A_i$ is either a logical axiom, !!a{element} of~$\Gamma$ or follows from previous !!{formula}s by modus ponens.
~~~~

**Correction or proposal**

~~~~text
Use $!B_i = !A$ on line 82 and permit all chapter inference rules (including \QR in FOL) on line 127.
~~~~

**Evidence**

~~~~text
Flags both the missing '!' metavariable prefix on B_i (line 82, BN-SRC-058) and the MP-only inference scope in Compactness (line 127, BN-SRC-059). (Both slips remain unfixed in a699128f: line 82 still reads $B_i = !A$ and line 127 still says 'by modus ponens' without \iftag{FOL}.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L127)

**Attribution**  
bn, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 97 · EFR-055, F8-MR-EN-054, TR-CARRIED-EFR-055 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/axiomatic-deduction/proof-theoretic-notions.tex#L123)

## OLP-cf80cfe7729

**Reported** · mathematics

content/first-order-logic/axiomatic-deduction/proof-theoretic-notions.tex · line 126

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
each $!A_i$ is either a logical axiom, !!a{element} of~$\Gamma$ or follows from previous !!{formula}s by modus ponens.
~~~~

**Correction or proposal**

~~~~text
Replace 'by modus ponens' with 'by a rule of inference' (or '\iftag{FOL}{by modus ponens or \QR}{by modus ponens}').
~~~~

**Evidence**

~~~~text
Line 127 in the Compactness proof mentions only modus ponens as an inference rule, omitting \QR in the FOL build. (Lines 9-11 share this file between FOL and PL; in FOL, derivations also use \QR (whose freshness condition is preserved when shrinking \Gamma to \Gamma_0 \subseteq \Gamma), so restricting to modus ponens makes the FOL proof incomplete.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L127)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 98 · BN-SRC-059, FR-B-032, TR-CARRIED-BN-SRC-059 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/axiomatic-deduction/proof-theoretic-notions.tex#L126)

## OLP-77634fd335b

**Reported** · mathematics

content/first-order-logic/axiomatic-deduction/proof-theoretic-notions.tex · line 59

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Any !!{derivation} of $!A$ from $\Gamma$ is also !!a{derivation} of $!A$ from~$\Delta$.
~~~~

**Correction or proposal**

~~~~text
In the FOL build, note that any eigenvariable constants occurring in \Delta must first be renamed to fresh constants before reusing the derivation from \Delta.
~~~~

**Evidence**

~~~~text
Unmarked Bengali \iftag{FOL} addition in the Monotonicity proof (lines 59-60) noted that eigenvariable constants in \QR steps may need renaming so they do not occur in \Delta. (Counterexample in FOL: \Gamma=\emptyset, \Delta=\{P(a)\}, !A=\lforall[x][P(x)\lor\lnot P(x)]. A derivation from \emptyset applying \QR to eigenvariable a violates the \QR side condition ('a does not occur in \Delta') when viewed unchanged as a derivation from \Delta.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L59)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 94 · unmarked-proof-theoretic-notions-1, TR-CARRIED-unmarked-proof-theoretic-notions-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/axiomatic-deduction/proof-theoretic-notions.tex#L59)

## OLP-a01b3dbc28f

**Reported** · mathematics

content/first-order-logic/axiomatic-deduction/proof-theoretic-notions.tex · line 77

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Now consider the sequence \[ !A_1, \dots, !A_k = !A, !B_1, \dots, !B_l = !B. \] This is a correct !!{derivation} of~$!B$ from $\Gamma \cup \Delta$
~~~~

**Correction or proposal**

~~~~text
In the FOL build, rename any eigenvariable constants of \QR steps in !A_1,...,!A_k occurring in \Delta (or in !B_1,...,!B_l occurring in \Gamma) before concatenating.
~~~~

**Evidence**

~~~~text
Unmarked Bengali \iftag{FOL} addition in the Transitivity proof (lines 77-83) noted that eigenvariable constants must be renamed before concatenating the two derivations. (If !A_1,...,!A_k uses \QR on constant a \notin \Gamma with a occurring in \Delta, the concatenated sequence violates the \QR freshness condition relative to \Gamma \cup \Delta.)
~~~~

**Scope**  
Review-time pull request reference other lines (#474)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 95 · unmarked-proof-theoretic-notions-2, TR-CARRIED-unmarked-proof-theoretic-notions-2 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/axiomatic-deduction/proof-theoretic-notions.tex#L77)

## OLP-276cafa745f

**Reported** · notation

content/first-order-logic/axiomatic-deduction/proof-theoretic-notions.tex · line 81

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
This is a correct !!{derivation} of~$!B$ from $\Gamma \cup \Delta$ since every $B_i = !A$ is now justified by the same rule which justifies~$!A_k = !A$.
~~~~

**Correction or proposal**

~~~~text
Change $B_i = !A$ on line 82 to $!B_i = !A$.
~~~~

**Evidence**

~~~~text
Line 82 writes $B_i = !A$ without the configurable formula-metavariable prefix '!', whereas lines 71, 73, and 79 all write $!B_i$. (In OLP builds using Greek metavariables (\varphi, \psi), !B_i renders as \psi_i while raw B_i renders as literal B_i; line 82 at a699128f still lacks '!'.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L82)

**Attribution**  
bn, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 96 · BN-SRC-058, BN-SRC-070, F8-MR-EN-053, TR-CARRIED-BN-SRC-058 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/axiomatic-deduction/proof-theoretic-notions.tex#L81)

## OLP-3fb15a08ea2

**Reported** · notation

content/first-order-logic/axiomatic-deduction/provability-quantifiers.tex · line 28

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
By the deduction theorem, $\Gamma \Proves \ltrue \lif !A(c)$. Since $c$ does not occur in $\Gamma$ or~$\top$, we get $\Gamma \Proves \ltrue \lif \lforall[x][!A(x)]$.
~~~~

**Correction or proposal**

~~~~text
Replace \top on line 29 with \ltrue.
~~~~

**Evidence**

~~~~text
Line 29 hardcodes raw \top instead of the configurable truth-constant macro \ltrue used on lines 28 and 30. (In an OLP build configuring \ltrue to a symbol other than \top, line 29 displays a mismatched symbol; line 29 at a699128f still writes \top.)
~~~~

**Scope**  
Review-time pull request reference other lines (#474)

**Attribution**  
bn, es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 99 · BN-SRC-065, BN-SRC-071, FR-B-035, ES-FORM-03-01, F8-MR-EN-057, TR-CARRIED-BN-SRC-065 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/axiomatic-deduction/provability-quantifiers.tex#L28)

## OLP-6b12f60b4f2

**Reported** · mathematics

content/first-order-logic/axiomatic-deduction/provability-quantifiers.tex · line 30

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{prop} \ollabel{prop:provability-quantifiers} \begin{tagenumerate}{prvEx,prvAll} \tagitem{prvEx}{$!A(t) \Proves \lexists[x][!A(x)]$.}{} \tagitem{prvAll}{$\lforall[x][!A(x)] \Proves !A(t)$.}{}
~~~~

**Correction or proposal**

~~~~text
Restrict t to closed terms in prop:provability-quantifiers.
~~~~

**Evidence**

~~~~text
Flags the same omitted closed-term scope for t in prop:provability-quantifiers as BN-SRC-072. (At a699128f, lines 34-41 still leave t unrestricted while lines 45-46 rely directly on ax:q1 and ax:q2.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L30)

**Attribution**  
bn, es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 101 · EFR-059, FR-B-036, F8-MR-EN-059, TR-CARRIED-EFR-059 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/axiomatic-deduction/provability-quantifiers.tex#L30)

## OLP-8147c0a00c1

**Reported** · mathematics

content/first-order-logic/axiomatic-deduction/provability-quantifiers.tex · line 30

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
By the deduction theorem again, $\Gamma \Proves \lforall[x][!A(x)]$.
~~~~

**Correction or proposal**

~~~~text
Use the truth axiom \olref[prp]{ax:ltrue} and modus ponens to deduce \Gamma \Proves \lforall[x][!A(x)] from \Gamma \Proves \ltrue \lif \lforall[x][!A(x)].
~~~~

**Evidence**

~~~~text
Flags the same wrong 'By the deduction theorem again' final justification on lines 30-31 as BN-SRC-071 (and added a Bengali caveat for defined truth constants). (Lines 30-31 at a699128f still invoke 'By the deduction theorem again', which leaves \ltrue in the premise set instead of discharging it via ax:ltrue and MP.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L30)

**Attribution**  
bn, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 100 · EFR-058, F8-MR-EN-058, TR-CARRIED-EFR-058 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/axiomatic-deduction/provability-quantifiers.tex#L30)

## OLP-e66d0ae3271

**Reported** · mathematics

content/first-order-logic/axiomatic-deduction/provability-quantifiers.tex · line 37

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\tagitem{prvEx}{$!A(t) \Proves \lexists[x][!A(x)]$.}{} \tagitem{prvAll}{$\lforall[x][!A(x)] \Proves !A(t)$.}{}
~~~~

**Correction or proposal**

~~~~text
State that t is any closed term in prop:provability-quantifiers.
~~~~

**Evidence**

~~~~text
prop:provability-quantifiers omits the condition that t is a closed term, even though its proof invokes ax:q1 and ax:q2 which apply only to closed terms. (axioms-rules-quantifiers.tex lines 16-20 restrict ax:q1 and ax:q2 to 'any closed term t', so neither axiom applies to open terms; lines 34-41 at a699128f omit this restriction.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L36)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 102 · BN-SRC-072, TR-CARRIED-BN-SRC-072 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/axiomatic-deduction/provability-quantifiers.tex#L37)

## OLP-ab1925e00c6

**Reported** · mathematics

content/first-order-logic/axiomatic-deduction/provability.tex · line 111

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
3. & $\Gamma_0 \Proves !A \lor !B$ & MP 1, 2 \\
~~~~

**Correction or proposal**

~~~~text
Replace !A \lor !B with !A on line 124.
~~~~

**Evidence**

~~~~text
Flags the same wrong disjunction conclusion !A \lor !B on line 124 as BN-SRC-495. (Line 124 at a699128f still reads '\Gamma_0 \Proves !A \lor !B' despite MP on (!A \land !B) and (!A \land !B) \lif !A yielding !A.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L124)

**Attribution**  
bn, es, ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 105 · EFR-061, FR-B-037, F9-EN-T002-FOL-0643-02, TR-CARRIED-EFR-061 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/axiomatic-deduction/provability.tex#L111)

## OLP-c676aee0483

**Reported** · mathematics

content/first-order-logic/axiomatic-deduction/provability.tex · line 122

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
1. & $\Gamma_0 \Proves !A \land !B$ & hyp \\ 2. & $\Gamma_0 \Proves (!A\land !B) \lif !A $ & Ax0\\ 3. & $\Gamma_0 \Proves !A \lor !B$ & MP 1, 2 \\
~~~~

**Correction or proposal**

~~~~text
Change line 124 to '3. & $\Gamma_0 \Proves !A$ & MP 1, 2 \\'.
~~~~

**Evidence**

~~~~text
Line 124 writes \Gamma_0 \Proves !A \lor !B as the result of MP on lines 1 and 2 instead of \Gamma_0 \Proves !A. (Modus ponens applied to !A \land !B (line 122) and (!A \land !B) \lif !A (line 123) yields !A, not !A \lor !B (and line 127 immediately concludes 'Hence, \Gamma \Proves !A').)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L124)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 106 · BN-SRC-495, TR-CARRIED-BN-SRC-495 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/axiomatic-deduction/provability.tex#L122)

## OLP-e7947df4c52

**Reported** · notation

content/first-order-logic/axiomatic-deduction/provability.tex · line 125

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
We assume both that $\Gamma_0 \Proves !A$ and $\Gamma_0 \Proves !A \lif !B $. \begin{derivation} 1. & $\Gamma_0 \Proves !A$ & hyp \\ 2. & $\Gamma_0 \Proves !A \lif !B $ & hyp\\ 3. & $\Gamma_0 \Proves !B$ & MP 1, 2\\ \end{derivation} Since $\Gamma_0 \cup \Gamma_1 \subseteq \Gamma$, this means that $\Gamma \Proves !B$.
~~~~

**Correction or proposal**

~~~~text
Change '\Gamma_0 \cup \Gamma_1 \subseteq \Gamma' on line 143 to '\Gamma_0 \subseteq \Gamma' (or introduce \Gamma_1 on line 135).
~~~~

**Evidence**

~~~~text
Line 143 refers to an undefined \Gamma_1 in '\Gamma_0 \cup \Gamma_1 \subseteq \Gamma', when both premises on lines 135-139 use the same finite context \Gamma_0. (\Gamma_1 never appears anywhere in prop:provability-mp (lines 134-144) before line 143, making \Gamma_1 an unbound/undefined symbol.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L143)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 107 · BN-SRC-496, TR-CARRIED-BN-SRC-496 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/axiomatic-deduction/provability.tex#L125)

## OLP-f69e02a251b

**Reported** · notation

content/first-order-logic/axiomatic-deduction/provability.tex · line 143

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Since $\Gamma_0 \cup \Gamma_1 \subseteq \Gamma$, this means that $\Gamma \Proves !B$.
~~~~

**Correction or proposal**

~~~~text
Replace $\Gamma_0 \cup \Gamma_1 \subseteq \Gamma$ with $\Gamma_0 \subseteq \Gamma$ (or use \Gamma_1 in line 2).
~~~~

**Evidence**

~~~~text
Conclusion of prop:provability-mp cites undefined \Gamma_1 although only \Gamma_0 appears in the derivation. (Both premises in lines 1-2 use \Gamma_0; \Gamma_1 is never introduced in this item.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L143)

**Attribution**  
es, ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 108 · ES-FORM-03-03, F9-EN-T002-FOL-0643-03, TR-CARRIED-ES-FORM-03-03 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/axiomatic-deduction/provability.tex#L143)

## OLP-4151a572bc2

**Reported** · notation

content/first-order-logic/axiomatic-deduction/provability.tex · line 196

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
In fact, for each $i=1,\ldots,n$: \begin{itemize} \item if $!A$ is an axiom, then so is $\Subst{!A_i}{x}{c}$;
~~~~

**Correction or proposal**

~~~~text
Change 'if $!A$ is an axiom' on line 197 to 'if $!A_i$ is an axiom'.
~~~~

**Evidence**

~~~~text
Line 197 checks 'if !A is an axiom' instead of 'if !A_i is an axiom' inside the loop over i = 1,...,n. (!A is the final formula !A_n (line 194); whether !A_n is an axiom says nothing about whether an arbitrary earlier line !A_i is an axiom (cf. items 2-3 on lines 198-199 using !A_i).)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L197)

**Attribution**  
bn, es, ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 109 · BN-SRC-497, ES-FORM-03-04, F9-EN-T002-FOL-0643-04, TR-CARRIED-BN-SRC-497 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/axiomatic-deduction/provability.tex#L196)

## OLP-f8ce3b5a6b4

**Reported** · notation

content/first-order-logic/axiomatic-deduction/provability.tex · line 226

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If $x$ is not !!{free for} $y$ in $\Subst{!A}{y}{x}$, then some free occurrence of $y$ in $\Subst{!A}{y}{c}$ falls within the scope of a quantifier $\lforall[x]$.
~~~~

**Correction or proposal**

~~~~text
Change \Subst{!A}{y}{x} on line 226 to \Subst{!A}{y}{c}.
~~~~

**Evidence**

~~~~text
Line 226 writes \Subst{!A}{y}{x} instead of \Subst{!A}{y}{c} at the start of the proof of lem:free-for. (lem:free-for (line 223) and the second half of the very same sentence (line 227) both state \Subst{!A}{y}{c}; \Subst{!A}{y}{x} is a clear typo.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L226)

**Attribution**  
bn, es, ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 110 · BN-SRC-498, EFR-062, FR-B-038, ES-FORM-03-05, F9-EN-T002-FOL-0643-05, TR-CARRIED-BN-SRC-498 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/axiomatic-deduction/provability.tex#L226)

## OLP-7b5fb46b593

**Reported** · mathematics

content/first-order-logic/axiomatic-deduction/provability.tex · line 280

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{thm} \ollabel{thm:provability-quantifiers} \begin{tagenumerate}{prvEx,prvAll} \tagitem{prvEx}{If $\Gamma \Proves !A(t)$ then $\Gamma \Proves \lexists[x][!A(x)]$.}{} \tagitem{prvAll}{If $\Gamma \Proves \lforall[x][!A(x)]$ then $\Gamma \Proves !A(t)$.}{} \end{tagenumerate} \end{thm}
~~~~

**Correction or proposal**

~~~~text
State the assumption that t is free for x in !A(x).
~~~~

**Evidence**

~~~~text
thm:provability-quantifiers omits the condition that t is free for x in !A(x). (Axiom Ax1 requires t to be free for x in !A(x) to avoid variable capture.)
~~~~

**Scope**  
Review-time pull request reference other lines (#474)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 111 · ES-FORM-03-06, TR-CARRIED-ES-FORM-03-06 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/axiomatic-deduction/provability.tex#L280)

## OLP-ec1ff658f96

**Reported** · mathematics

content/first-order-logic/axiomatic-deduction/provability.tex · line 74

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item We assume that $\Gamma_0 \cup\{\lnot !A\} \Proves \lfalse$. \begin{derivation} 1. & $\Gamma_0 \cup\{\lnot !A\} \Proves \lfalse$ & hyp. \\ 2. & $\Gamma_0 \Proves \lnot !A \lif \lfalse$ & Deduction Theorem\\ 3. & $\Gamma_0 \Proves (\lnot !A \lif \lfalse) \lif !A$ & Ax0\\ 4. & $\Gamma_0 \Proves !A$ & MP 2, 3 \\ \end{derivation}
~~~~

**Correction or proposal**

~~~~text
Assume \Gamma_0 \cup \{!A\} \Proves \lfalse, deduce !A \lif \lfalse by Deduction Theorem, use (!A \lif \lfalse) \lif \lnot !A by Ax0, and conclude \Gamma_0 \Proves \lnot !A by MP.
~~~~

**Evidence**

~~~~text
Proof of prop:provability-lnot (lines 76-83) assumes \Gamma_0 \cup \{\lnot !A\} \Proves \lfalse and concludes \Gamma_0 \Proves !A, proving the wrong polarity instead of the stated item 2 ('If \Gamma \cup \{!A\} \Proves \lfalse, then \Gamma \Proves \lnot !A'). (Item 2 on lines 32-33 states 'If \Gamma \cup \{!A\} \Proves \lfalse, then \Gamma \Proves \lnot !A', whereas lines 76-83 prove the converse-polarity rule with \lnot !A assumed and !A concluded.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L76)

**Attribution**  
bn, es, ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 103 · BN-SRC-494, EFR-065, FR-B-039, F9-EN-T002-FOL-0643-01, TR-CARRIED-BN-SRC-494 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/axiomatic-deduction/provability.tex#L74)

## OLP-7a7580cc16e

**Reported** · notation

content/first-order-logic/axiomatic-deduction/provability.tex · line 85

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item We assume that $\Gamma \cup \{ !A \} \Proves \lfalse$ and that $\Gamma_1 \cup \{\lnot !A \} \Proves \lfalse$.
~~~~

**Correction or proposal**

~~~~text
Change $\Gamma \cup \{ !A \}$ to $\Gamma_0 \cup \{ !A \}$.
~~~~

**Evidence**

~~~~text
Item (3) introduces \Gamma instead of the finite subset \Gamma_0 used immediately in line 1 of the derivation. (Line 1 of the derivation immediately writes \Gamma_0 \cup {!A} \Proves \lfalse and the closing line uses \Gamma_0 \subseteq \Gamma.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L85)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 104 · ES-FORM-03-02, TR-CARRIED-ES-FORM-03-02 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/axiomatic-deduction/provability.tex#L85)

## OLP-7c1acf61f69

**Reported** · mathematics

content/first-order-logic/axiomatic-deduction/proving-things-quant.tex · line 10

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{ex} Let us give !!a{derivation} of $(\lforall[x][!A(x)] \land \lforall[y][!B(y)]) \lif \lforall[x][(!A(x) \land !B(x))]$. First, note that \begin{align*}   (\lforall[x][!A(x)] \land \lforall[y][!B(y)]) & \lif \lforall[x][!A(x)]\\
~~~~

**Correction or proposal**

~~~~text
State the required freshness checks; PR #474 supplies a broader free-variable and matrix treatment.
~~~~

**Evidence**

~~~~text
The quantifier example introduces a constant without an explicit freshness instruction relative to its schematic formulas.
~~~~

**Scope**  
Review-time pull request reference yes (#474 L16)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 112 · F8-MR-EN-052, TR-CARRIED-F8-MR-EN-052 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/axiomatic-deduction/proving-things-quant.tex#L10)

## OLP-0b5a1d9bd57

**Reported** · mathematics

content/first-order-logic/axiomatic-deduction/proving-things-quant.tex · line 13

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
First, note that \begin{align*} (\lforall[x][!A(x)] \land \lforall[y][!B(y)]) & \lif \lforall[x][!A(x)]\\ \intertext{is an instance of \olref[prp]{ax:land1}, and} \lforall[x][!A(x)] & \lif !A(a) \\ \intertext{of \olref[qua]{ax:q1}. So, by \olref[pro]{prop:chain}, we know that} (\lforall[x][!A(x)] \land \lforall[y][!B(y)]) & \lif !A(a) \\ \intertext{is !!{derivable}. Likewise, since} (\lforall[x][!A(x)] \land \lforall[y][!B(y)]) & \lif \lforall[y][!B(y)] \qquad\text{and}\\ \lforall[y][!B(y)] & \lif !B(a)\\ \intertext{are instances of \olref[prp]{ax:land2} and \olref[qua]{ax:q1}, respectively,} (\lforall[x][!A(x)] \land \lforall[y][!B(y)]) & \lif !B(a)\\ \intertext{is derivable by \olref[pro]{prop:chain}. Using an appropriate instance of \olref[prp]{ax:land3} and two applications of~\MP, we see that} (\lforall[x][!A(x)] \land \lforall[y][!B(y)]) & \lif (!A(a) \land !B(a))\\ \intertext{is derivable. We can now apply \QR{} to obtain} (\lforall[x][!A(x)] \land \lforall[y][!B(y)]) & \lif \lforall[x][(!A(x) \land !B(x))].
~~~~

**Correction or proposal**

~~~~text
State at the start of the example (or before applying \QR) that a is a constant not occurring in !A(x) or !B(y).
~~~~

**Evidence**

~~~~text
Unmarked Bengali edit on line 17 added that a must be chosen as a fresh constant not occurring in the target formula; English never states that a does not occur in !A(x) or !B(y). (Applying \QR on line 31 to (\lforall[x][!A(x)] \land \lforall[y][!B(y)]) \lif (!A(a) \land !B(a)) requires a not to occur in the antecedent or quantified consequent; English introduces a without stating this freshness condition.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L16)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 113 · unmarked-proving-things-quant-1, TR-CARRIED-unmarked-proving-things-quant-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/axiomatic-deduction/proving-things-quant.tex#L13)

## OLP-d8a283bcb16

**Reported** · mathematics

content/first-order-logic/axiomatic-deduction/proving-things-quant.tex · line 29

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\intertext{is derivable by \olref[pro]{prop:chain}. Using an appropriate instance of \olref[prp]{ax:land3} and two applications of~\MP, we see that} (\lforall[x][!A(x)] \land \lforall[y][!B(y)]) & \lif (!A(a) \land !B(a))\\
~~~~

**Correction or proposal**

~~~~text
First chain P \lif !A(a) with ax:land3 (!A(a) \lif (!B(a) \lif (!A(a) \land !B(a)))) via prop:chain to obtain P \lif (!B(a) \lif (!A(a) \land !B(a))), then apply ax:lif2 and two applications of \MP.
~~~~

**Evidence**

~~~~text
Line 29 claims P \lif (!A(a) \land !B(a)) follows from P \lif !A(a) and P \lif !B(a) using only an instance of ax:land3 and two applications of \MP, which is impossible. (Let P = \lforall[x][!A(x)] \land \lforall[y][!B(y)]. From P \lif !A(a), P \lif !B(a), and !A(a) \lif (!B(a) \lif (!A(a) \land !B(a))), no formula matches the antecedent of another, so \MP cannot be applied even once (and Deduction Theorem is not yet proved at this point in axiomatic-deduction.tex).)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L29)

**Attribution**  
bn, es, ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 114 · unmarked-proving-things-quant-2, ES-FORM-03-08, F9-EN-T002-FOL-0117-01, TR-CARRIED-unmarked-proving-things-quant-2 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/axiomatic-deduction/proving-things-quant.tex#L29)

## OLP-2103dffabe9

**Reported** · mathematics

content/first-order-logic/axiomatic-deduction/proving-things-quant.tex · line 31

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\intertext{is derivable. We can now apply \QR{} to obtain}
~~~~

**Correction or proposal**

~~~~text
Specify at the start of the example that a is a fresh constant not occurring in !A(x) or !B(y).
~~~~

**Evidence**

~~~~text
Applies \QR to constant a without stating that a does not occur in !A(x) or !B(y). (Rule QR requires the eigenvariable constant a not to occur in the antecedent or quantified formula.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L16)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 115 · ES-FORM-03-07, TR-CARRIED-ES-FORM-03-07 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/axiomatic-deduction/proving-things-quant.tex#L31)

## OLP-1dc516fb0ee

**Reported** · mathematics

content/first-order-logic/axiomatic-deduction/soundness.tex · line 53

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
By induction on the length of the !!{derivation} of $!A$ from $\Gamma$. If there are no steps justified by inferences, then all !!{formula}s in the !!{derivation} are either instances of axioms or are in~$\Gamma$. By the previous proposition, all the axioms are \iftag{FOL}{valid}{tautologies}, and hence if $!A$ is an axiom then $\Gamma \Entails !A$. If $!A \in \Gamma$, then trivially $\Gamma \Entails !A$. If the last step of the !!{derivation} of~$!A$ is justified by modus ponens, then there are !!{formula}s $!B$ and $!B \lif !A$ in the !!{derivation}, and the induction hypothesis applies to the part of the !!{derivation} ending in those !!{formula}s (since they contain at least one fewer step justified by an inference).
~~~~

**Correction or proposal**

~~~~text
Change line 60 to 'By induction on the number of steps justified by inferences in the !!{derivation} of $!A$ from $\Gamma$' (or align lines 61 and 71-72 with length).
~~~~

**Evidence**

~~~~text
Line 60 declares induction 'on the length of the derivation', whereas line 61 takes the base case to be zero inference-justified steps and lines 71-72 justify IH because subderivations contain 'at least one fewer step justified by an inference'. (A derivation of length 5 consisting purely of axioms/premises falls under line 61's 'no steps justified by inferences' base case rather than length 1, and line 71-72 explicitly decrements inference steps rather than length.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L67)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 116 · BN-SRC-067, TR-CARRIED-BN-SRC-067 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/axiomatic-deduction/soundness.tex#L53)

## OLP-df365cba317

**Reported** · mathematics

content/first-order-logic/axiomatic-deduction/soundness.tex · line 53

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{thm}[Soundness] \ollabel{thm:soundness} If $\Gamma \Proves !A$ then $\Gamma \Entails !A$. \end{thm}
~~~~

**Correction or proposal**

~~~~text
Resolve the scope and proof in English first. PR #474 proposes a sentence restriction and a fresh-constant reduction; it does not contain the removed local assignment-wise proof.
~~~~

**Evidence**

~~~~text
The theorem is stated for formulas while its entailment notation is defined for sentences; the proof applies that notation to intermediate formulas. The removed Marathi assignment-wise expansion was not accepted English.
~~~~

**Scope**  
Review-time pull request reference yes (#474 L55)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 117 · F8-MR-EN-060, TR-CARRIED-F8-MR-EN-060 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/axiomatic-deduction/soundness.tex#L53)

## OLP-1078b496228

**Reported** · mathematics

content/first-order-logic/axiomatic-deduction/soundness.tex · line 90

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Since $\Gamma \cup \{!C\}$ consists entirely of sentences, $\Sat{M}{!D}[s]$ for all $!D \in \Gamma$ by \olref[syn][ass]{defn:sat} and \olref[syn][ass]{defn:satisfaction}.
~~~~

**Correction or proposal**

~~~~text
Prove soundness by induction on assignment-level satisfaction for arbitrary formulas rather than sentence-only entailment.
~~~~

**Evidence**

~~~~text
The QR soundness proof assumes intermediate formulas !C and !B(c) are sentences, though axiomatic derivations allow open formulas. (Because axioms and intermediate lines may contain free variables, !C and !B(c) need not be sentences.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L55)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 118 · ES-FORM-03-09, TR-CARRIED-ES-FORM-03-09 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/axiomatic-deduction/soundness.tex#L90)

## OLP-a2b95c00166

**Reported** · notation

content/first-order-logic/beyond/higher-order-logic.tex · line 21

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
In practice, higher-order logic is often !!{formula}ted in terms of
~~~~

**Correction or proposal**

~~~~text
Replace '!!{formula}ted' with plain English 'formulated'.
~~~~

**Evidence**

~~~~text
Accidental tokenization of the English verb 'formulated' as '!!{formula}ted'.
~~~~

**Scope**  
Review-time pull request reference other lines (#473)

**Attribution**  
ta, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 119 · GEMINI-TA-EF-009, TR-CARRIED-GEMINI-TA-EF-009 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/beyond/higher-order-logic.tex#L21)

## OLP-baa2372a2b6

**Reported** · mathematics

content/first-order-logic/beyond/higher-order-logic.tex · line 78

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Finally, $\lambd[x][s]$ denotes the function~$f$ defined by \[ f(x) = s \] for any~$x$ of type~$\sigma$;
~~~~

**Correction or proposal**

~~~~text
Change "of type~$\sigma$" to "of type~$\tau$" on line 87.
~~~~

**Evidence**

~~~~text
Explanation of \lambd[x][s] assigns input variable x type \sigma instead of \tau, contradicting item (6). (Item (6) (lines 67-68) declares s of type \sigma, x of type \tau, and \lambd[x][s] of type \tau -> \sigma; thus input x of f(x) = s has domain type \tau, not codomain type \sigma.)
~~~~

**Scope**  
Review-time pull request reference yes (#473 L87)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 120 · BN-SRC-111, TR-CARRIED-BN-SRC-111 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/beyond/higher-order-logic.tex#L78)

## OLP-c18ddf8ee25

**Reported** · notation

content/first-order-logic/beyond/higher-order-logic.tex · line 78

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\Obj{R}_{st}(x+1) & = t(x, R_{st}(x)),
~~~~

**Correction or proposal**

~~~~text
Write $t(x)(\Obj{R}_{st}(x))$ (or state that $t(x, R_{st}(x))$ abbreviates curried application).
~~~~

**Evidence**

~~~~text
Writes binary uncurried application t(x, R_{st}(x)) instead of curried t(x)(\Obj{R}_{st}(x)). (Item (4) gives t type \Nat \to (\sigma \to \sigma) and item (5) defines only unary application s(t).)
~~~~

**Scope**  
Review-time pull request reference other lines (#473)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 121 · ES-FORM-03-10, TR-CARRIED-ES-FORM-03-10 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/beyond/higher-order-logic.tex#L78)

## OLP-dcdd4cdfa76

**Reported** · mathematics

content/first-order-logic/beyond/higher-order-logic.tex · line 87

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
for any~$x$ of type~$\sigma$; so item (6) gives us a form of comprehension,
~~~~

**Correction or proposal**

~~~~text
Change "for any~$x$ of type~$\sigma$" to "for any~$x$ of type~$\tau$".
~~~~

**Evidence**

~~~~text
Errata-applied entry flagging the same domain-type mismatch (\sigma instead of \tau for x in \lambd[x][s]) as BN-SRC-111. (Line 87 at a699128f still says type \sigma for x, contradicting item (6) where \lambd[x][s] has type \tau -> \sigma with x : \tau and s : \sigma.)
~~~~

**Scope**  
Review-time pull request reference yes (#473 L87)

**Attribution**  
bn, es, ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 122 · EFR-069, FR-B-042, F9-EN-T002-FOL-0178-01, TR-CARRIED-EFR-069 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/beyond/higher-order-logic.tex#L87)

## OLP-54c7ea47e04

**Reported** · wording

content/first-order-logic/beyond/higher-order-logic.tex · line 99

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The result is essentially the \emph{simple theory of types} set forth by Alonzo Church in the 1930s.
~~~~

**Correction or proposal**

~~~~text
Replace "in the 1930s" with "in 1940" on line 100.
~~~~

**Evidence**

~~~~text
Dates Alonzo Church's formulation of the simple theory of types to the 1930s rather than 1940. (Church's "A Formulation of the Simple Theory of Types" (with type o/\Omega of truth values replacing formulas by terms) appeared in JSL 5(2):56-68 in June 1940, whereas his 1930s work was the untyped lambda calculus.)
~~~~

**Scope**  
Review-time pull request reference yes (#473 L100)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 123 · EFR-067, FR-B-041, TR-CARRIED-EFR-067 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/beyond/higher-order-logic.tex#L99)

## OLP-077d5423e4a

**Reported** · mathematics

content/first-order-logic/beyond/intuitionistic-logic.tex · line 136

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
It is defined inductively as follows (think of $!A^N$ as the ``intuitionist'' translation of the classical !!{formula}~$!A$):
~~~~

**Correction or proposal**

~~~~text
Add the clause (\lfalse)^N \ident \lfalse and state that \lnot !A abbreviates !A \lif \lfalse (or add (\lnot !A)^N \ident \lnot !A^N).
~~~~

**Evidence**

~~~~text
Inductive definition of the double-negation translation !A^N omits clauses for \lfalse and \lnot !A. (Without a clause for \lfalse or \lnot, the translation is undefined on negated formulas such as \lnot !A.)
~~~~

**Scope**  
Review-time pull request reference yes (#473 L143)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 124 · ES-FORM-03-11, TR-CARRIED-ES-FORM-03-11 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/beyond/intuitionistic-logic.tex#L136)

## OLP-d645bdffdf8

**Reported** · mathematics

content/first-order-logic/beyond/many-sorted-logic.tex · line 51

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
We need to add axioms that insure that the sorts are separate---e.g., $\lforall[x][\lnot (\Atom{\Obj{German}}{x} \land   \Atom{\Obj{French}}{x})]$---as well as axioms that guarantee that ``drinks wine'' only holds of objects satisfying the predicate $\Atom{\Obj{French}}{x}$, etc. With these conventions and axioms, it is not difficult to show that many-sorted !!{sentence}s translate to first-order !!{sentence}s, and many-sorted !!{derivation}s translate
~~~~

**Correction or proposal**

~~~~text
Supply the sort-existence and domain restrictions proposed in PR #473 before relying on the encoding in English.
~~~~

**Evidence**

~~~~text
The one-sorted encoding does not state the existence axioms for the sorts.
~~~~

**Scope**  
Review-time pull request reference yes (#473 L58)

**Attribution**  
ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 125 · F8-MR-EN-101 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/beyond/many-sorted-logic.tex#L51)

## OLP-b1a17cae6ae

**Reported** · mathematics

content/first-order-logic/beyond/many-sorted-logic.tex · line 54

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
We need to add axioms that insure that the sorts are separate---e.g., $\lforall[x][\lnot (\Atom{\Obj{German}}{x} \land \Atom{\Obj{French}}{x})]$---as well as axioms that guarantee that ``drinks wine'' only holds of objects satisfying the predicate $\Atom{\Obj{French}}{x}$, etc.
~~~~

**Correction or proposal**

~~~~text
Add sort non-emptiness axioms such as $\lexists[x][\Atom{\Obj{German}}{x}]$ and $\lexists[x][\Atom{\Obj{French}}{x}]$.
~~~~

**Evidence**

~~~~text
Embedding many-sorted logic into first-order logic omits non-emptiness axioms for each sort predicate. (A first-order model of the disjointness axioms alone can interpret a sort predicate as empty, failing to yield a valid many-sorted structure.)
~~~~

**Scope**  
Review-time pull request reference yes (#473 L58)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 126 · ES-FORM-03-12 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/beyond/many-sorted-logic.tex#L54)

## OLP-81609ae72bd

**Reported** · notation

content/first-order-logic/beyond/second-order-logic.tex · line 142

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item $\lforall[x][\lforall[y][(s(x) = s(y) \lif x = y)]]$
~~~~

**Correction or proposal**

~~~~text
Change s(x) = s(y) to x' = y' on line 142.
~~~~

**Evidence**

~~~~text
Arithmetic axiom (2) uses undeclared successor symbol s(x), s(y) instead of the declared prime notation x', y'. (Line 137 declares the language of arithmetic to have \Obj 0, \Obj \prime, +, \times, < and axioms (1), (4), (6), (7) and lines 135, 156, 163 all use prime notation; s is never declared, yet line 142 at a699128f still has s(x) = s(y).)
~~~~

**Scope**  
Review-time pull request reference yes (#473 L142)

**Attribution**  
bn, es, ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 128 · BN-SRC-110, EFR-074, FR-B-044, F8-MR-EN-103 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/beyond/second-order-logic.tex#L142)

## OLP-aef343cd0ef

**Reported** · mathematics

content/first-order-logic/beyond/second-order-logic.tex · line 54

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
where $\Subst{!A}{\lambd[\vec x][!B(\vec x)]}{R}$ denotes the result of replacing every atomic !!{formula} of the form $\Atom{R}{t_1,\dots,t_k}$ in~$!A$ by $!B(t_1, \dots, t_k)$.
~~~~

**Correction or proposal**

~~~~text
Restrict replacement to free occurrences of R in !A and specify capture-avoiding substitution.
~~~~

**Evidence**

~~~~text
Describes predicate substitution as replacing every atomic formula R(t_1,...,t_k) without restricting to free occurrences of R or capture avoidance. (Replacing bound occurrences of R or capturing free variables of !B invalidates the inference rule.)
~~~~

**Scope**  
Review-time pull request reference other lines (#473)

**Attribution**  
es, ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 127 · ES-FORM-03-13, F8-MR-EN-102 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/beyond/second-order-logic.tex#L54)

## OLP-791c2a67ff8

**Reported** · mathematics

content/first-order-logic/completeness/compactness-direct.tex · line 124

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Now suppose that $\Gamma$ is finitely satisfiable.\iftag{FOL}{ By   \olref{lem:fsat-henkin}, there is a finitely satisfiable, saturated   set $\Gamma' \supseteq \Gamma$.}{} By \olref{lem:fsat-lindenbaum}, $\iftag{FOL}{\Gamma'}{\Gamma}$ can be extended to !!a{complete} and finitely satisfiable set~$\Gamma^*$\iftag{FOL}{, and $\Gamma^*$ is   still saturated}{}. Construct the \iftag{FOL}{term   model~$\Struct{M(\Gamma^*)}$}{!!{valuation}~$\pAssign{v(\Gamma^*)}$} as in \olref[mod]{defn:termmodel}.\iftag{FOL}{ Note that \olref[mod]{prop:quant-termmodel} did not rely on the fact that $\Gamma^*$ is consistent (or !!{complete} or saturated, for that matter), but just on the fact that $\Struct{M(\Gamma^*)}$ is covered.}{} The proof of the Truth Lemma (\olref[mod]{lem:truth}) goes through if we replace references to \olref[ccs]{prop:ccs}\iftag{FOL}{ and \olref[hen]{prop:saturated-instances}}{} by references to \olref{prop:fsat-ccs}\iftag{FOL}{ and \olref{prop:fsat-instances}, respectively}{}. \end{proof}
~~~~

**Correction or proposal**

~~~~text
Add an English equality-quotient argument before translation; PR #473 proposes such an argument, with its own atomic identity clause.
~~~~

**Evidence**

~~~~text
The direct compactness proof stops after the term-model argument without the identity quotient treatment supplied by the local edition.
~~~~

**Scope**  
Review-time pull request reference yes (#473 L138)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 129 · F8-MR-EN-077, TR-CARRIED-F8-MR-EN-077 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/completeness/compactness-direct.tex#L124)

## OLP-057243b54af

**Reported** · mathematics

content/first-order-logic/completeness/compactness-direct.tex · line 133

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Construct the \iftag{FOL}{term model~$\Struct{M(\Gamma^*)}$}{!!{valuation}~$\pAssign{v(\Gamma^*)}$} as in \olref[mod]{defn:termmodel}.\iftag{FOL}{ Note that \olref[mod]{prop:quant-termmodel} did not rely on the fact that $\Gamma^*$ is consistent (or !!{complete} or saturated, for that matter), but just on the fact that $\Struct{M(\Gamma^*)}$ is covered.}{} The proof of the Truth Lemma (\olref[mod]{lem:truth}) goes through if we replace references to \olref[ccs]{prop:ccs}\iftag{FOL}{ and \olref[hen]{prop:saturated-instances}}{} by references to \olref{prop:fsat-ccs}\iftag{FOL}{ and \olref{prop:fsat-instances}, respectively}{}.
~~~~

**Correction or proposal**

~~~~text
In the FOL branch of the proof of thm:compactness-direct, handle sentences containing \eq by factoring \Struct{M(\Gamma^*)} by \approx as in \olref[ide]{defn:term-model-factor} (analogous to completeness-thm.tex).
~~~~

**Evidence**

~~~~text
Unmarked Bengali edits (line 21 and added paragraph lines 145-151) supplied the omitted identity-factoring step (\olref[ide]{defn:term-model-factor}) in the FOL direct proof of compactness. (Let \Gamma = {\eq[c][d]} for distinct constants c, d. Then \Gamma is finitely satisfiable, but in the unfactored term model \Struct{M(\Gamma^*)} of defn:termmodel we have \Value{c}{M(\Gamma^*)} = c != d = \Value{d}{M(\Gamma^*)}, so \nSat{M(\Gamma^*)}{\eq[c][d]}; the FOL direct proof omits the factoring step.)
~~~~

**Scope**  
Review-time pull request reference yes (#473 L138)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 130 · unmarked-compactness-direct-2, TR-CARRIED-unmarked-compactness-direct-2 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/completeness/compactness-direct.tex#L133)

## OLP-4d3662d19a6

**Reported** · mathematics

content/first-order-logic/completeness/compactness-direct.tex · line 138

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The proof of the Truth Lemma (\olref[mod]{lem:truth}) goes through if we replace references to \olref[ccs]{prop:ccs}\iftag{FOL}{ and \olref[hen]{prop:saturated-instances}}{} by references to \olref{prop:fsat-ccs}\iftag{FOL}{ and \olref{prop:fsat-instances}, respectively}{}.
~~~~

**Correction or proposal**

~~~~text
Note the factoring step (defn:term-model-factor) for first-order languages containing identity.
~~~~

**Evidence**

~~~~text
Direct proof of compactness invokes the identity-free Truth Lemma without treating the factoring construction for languages with identity. (lem:truth explicitly assumes the formula does not contain \eq, so languages with identity require quotienting by \approx.)
~~~~

**Scope**  
Review-time pull request reference yes (#473 L138)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 131 · ES-FORM-03-14, TR-CARRIED-ES-FORM-03-14 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/completeness/compactness-direct.tex#L138)

## OLP-b8462d270e3

**Reported** · mathematics

content/first-order-logic/completeness/compactness.tex · line 116

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
So there are models~$\Sat{M}{\Gamma \cup \Delta}$. Every such $\Struct{M}$ is a model of~$\Gamma$, but is not covered, since $\Value{c}{M} \neq \Value{t}{M}$ for all terms~$t$ of~$\Lang{L}$.
~~~~

**Correction or proposal**

~~~~text
Specify restricting \Struct{M} to the original language \Lang{L} (dropping \Assign{c}{M}) to obtain an uncovered \Lang{L}-model of \Gamma.
~~~~

**Evidence**

~~~~text
Unmarked Bengali edit added taking the \Lang{L}-reduct of \Struct{M} (dropping the interpretation of the new constant c) before concluding it is an uncovered model of \Gamma. (A model \Struct{M} of \Gamma \cup \Delta is a structure for \Lang{L} \cup {c} in which \Value{c}{M} IS denoted by the constant c; it is an uncovered \Lang{L}-model of \Gamma only after dropping \Assign{c}{M}.)
~~~~

**Scope**  
Review-time pull request reference yes (#473 L118)

**Attribution**  
bn, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 135 · unmarked-compactness-2, F8-MR-EN-075, TR-CARRIED-unmarked-compactness-2 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/completeness/compactness.tex#L116)

## OLP-fb868f969e3

**Reported** · mathematics

content/first-order-logic/completeness/compactness.tex · line 140

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
(where $\num{k} = (\Obj{1} + (\Obj{1} + \dots + (\Obj{1} + \Obj{1})\dots))$ with $k$~$\Obj{1}$'s). For any finite subset~$\Delta_0$ of~$\Delta$ there is a~$K$ such that for all the !!{sentence}s $c \times \num{k} < \Obj{1}$ in~$\Delta_0$ have $k < K$. If we expand $\Struct{Q}$ to~$\Struct{Q'}$ with $\Assign{c}{Q'} = 1/K$ we have that $\Sat{Q'}{\Gamma_0 \cup \Delta_0}$ for any finite $\Gamma_0 \subseteq \Gamma$, and so $\Gamma \cup \Delta$ is finitely
~~~~

**Correction or proposal**

~~~~text
Use the positive integer and explicit empty-subset bound proposed in PR #473.
~~~~

**Evidence**

~~~~text
The finite-model compactness example lacks the positive-index and empty-finite-subset cases used by its size bound.
~~~~

**Scope**  
Review-time pull request reference yes (#473 L145)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 136 · F8-MR-EN-076, TR-CARRIED-F8-MR-EN-076 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/completeness/compactness.tex#L140)

## OLP-41cbc229f9d

**Reported** · mathematics

content/first-order-logic/completeness/compactness.tex · line 144

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
For any finite subset~$\Delta_0$ of~$\Delta$ there is a~$K$ such that for all the !!{sentence}s $c \times \num{k} < \Obj{1}$ in~$\Delta_0$ have $k < K$.
~~~~

**Correction or proposal**

~~~~text
Require K \in \PosInt (a positive integer) and fix the grammar "such that all the !!{sentence}s ... in~$\Delta_0$ have $k < K$".
~~~~

**Evidence**

~~~~text
Unmarked Bengali edit constrained K to be a positive integer ("ধনাত্মক পূর্ণসংখ্যা K") instead of an unqualified "a K". (When \Delta_0 \subseteq {\Obj{0} < c}, no sentence c \times \num{k} < \Obj{1} occurs in \Delta_0, so K <= 0 satisfies the vacuous bound yet makes \Assign{c}{Q'} = 1/K undefined or <= 0 (failing \Obj{0} < c); requiring K \in \PosInt fixes this.)
~~~~

**Scope**  
Review-time pull request reference yes (#473 L145)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 137 · unmarked-compactness-3, TR-CARRIED-unmarked-compactness-3 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/completeness/compactness.tex#L144)

## OLP-aafbbde3b0f

**Reported** · mathematics

content/first-order-logic/completeness/compactness.tex · line 187

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Suppose $\Delta' \cup \Lambda' \subseteq \Delta \cup \Lambda$ is finite with $\Delta' \subseteq \Delta$ and $\Lambda' \subseteq \Lambda$. Let $n$ be the largest number such that $!A_{\ge n} \in \Delta'$.
~~~~

**Correction or proposal**

~~~~text
Handle \Delta' = \emptyset separately (e.g., set n = 1 when \Delta' = \emptyset, and otherwise let n be the largest number with !A_{\ge n} \in \Delta').
~~~~

**Evidence**

~~~~text
Chooses n as the largest index with !A_{\ge n} \in \Delta', which is undefined when \Delta' is empty. (Take the valid finite subset \Delta' = \emptyset, \Lambda' \subseteq \Lambda; then {m : !A_{\ge m} \in \Delta'} = \emptyset has no largest element, leaving n undefined.)
~~~~

**Scope**  
Review-time pull request reference yes (#473 L190)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 138 · BN-SRC-082, TR-CARRIED-BN-SRC-082 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/completeness/compactness.tex#L187)

## OLP-e14d61bd130

**Reported** · mathematics

content/first-order-logic/completeness/compactness.tex · line 190

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Let $n$ be the largest number such that $!A_{\ge n} \in \Delta'$.
~~~~

**Correction or proposal**

~~~~text
Take $n = 1$ (or any positive integer) when $\Delta'$ is empty.
~~~~

**Evidence**

~~~~text
Assumes \Delta' has a largest index n without handling the case where \Delta' is empty. (A finite subset \Delta' \cup \Lambda' of \Delta \cup \Lambda can have \Delta' = \emptyset.)
~~~~

**Scope**  
Review-time pull request reference yes (#473 L190)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 139 · ES-FORM-03-16, TR-CARRIED-ES-FORM-03-16 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/completeness/compactness.tex#L190)

## OLP-ebf6faf39e0

**Reported** · wording

content/first-order-logic/completeness/compactness.tex · line 32

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{thm}[Compactness Theorem] \ollabel{thm:compactness} The following hold for any sentences $\Gamma$ and $!A$: \begin{enumerate}   \item $\Gamma \Entails !A$ iff there is a finite $\Gamma_0     \subseteq \Gamma$ such that $\Gamma_0 \Entails !A$.   \item $\Gamma$ is satisfiable iff it is finitely     satisfiable. \end{enumerate}
~~~~

**Correction or proposal**

~~~~text
Distinguish the set and single-sentence cases, as proposed in PR #473.
~~~~

**Evidence**

~~~~text
The compactness introduction blurs a set of sentences and a single sentence in its satisfiability formulation.
~~~~

**Scope**  
Review-time pull request reference yes (#473 L35)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 132 · F8-MR-EN-073, TR-CARRIED-F8-MR-EN-073 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/completeness/compactness.tex#L32)

## OLP-b2520794dc0

**Reported** · mathematics

content/first-order-logic/completeness/compactness.tex · line 92

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
In every model~$\Struct{M}$ of a theory~$\Gamma$, each term~$t$ of course picks out !!a{element} of~$\Domain{M}$. Can we guarantee that it is also true that every !!{element} of~$\Domain{M}$ is picked out by some term or other? In other words, are there theories~$\Gamma$ all models of which are covered?  The compactness theorem shows that this is not the case if $\Gamma$ has infinite models. Here's how to see this: Let $\Struct{M}$ be an infinite model of~$\Gamma$, and let $c$ be !!a{constant} not in the language of~$\Gamma$. Let $\Delta$ be the set of all sentences $\eq/[c][t]$ for $t$ a term in the language~$\Lang{L}$ of~$\Gamma$, i.e.,
~~~~

**Correction or proposal**

~~~~text
Use the closed-term ranges proposed in PR #473.
~~~~

**Evidence**

~~~~text
The model-omission construction ranges over all terms while its named-element argument requires closed terms.
~~~~

**Scope**  
Review-time pull request reference yes (#473 L92)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 133 · F8-MR-EN-074, TR-CARRIED-F8-MR-EN-074 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/completeness/compactness.tex#L92)

## OLP-c37e2602fb1

**Reported** · mathematics

content/first-order-logic/completeness/compactness.tex · line 95

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Let $\Delta$ be the set of all sentences $\eq/[c][t]$ for $t$ a term in the language~$\Lang{L}$ of~$\Gamma$, i.e., \[ \Delta = \Setabs{\eq/[c][t]}{t \in \Trm[L]}. \]
~~~~

**Correction or proposal**

~~~~text
Restrict t to closed terms of \Lang{L} throughout Example 1 (lines 92, 95, 100, 103, 120).
~~~~

**Evidence**

~~~~text
Unmarked Bengali edits restricted t to closed terms in Example 1 prose and displayed \Delta, whereas English writes "term t" and t \in \Trm[L]. (By terms-formulas.tex line 19, \Trm[L] includes open terms such as variables v_0; for t = v_0, \eq/[c][v_0] is not a sentence and assignment-free \Value{v_0}{M} (lines 111, 120) is undefined.)
~~~~

**Scope**  
Review-time pull request reference yes (#473 L95)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 134 · unmarked-compactness-1, ES-FORM-03-15, TR-CARRIED-unmarked-compactness-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/completeness/compactness.tex#L95)

## OLP-f801aa2223c

**Reported** · notation

content/first-order-logic/completeness/completeness-thm.tex · line 33

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
!!{formula}~$!A(x)$, $\Gamma^*$ contains !!a{sentence} of the form
~~~~

**Correction or proposal**

~~~~text
Qualify !A(x) as having at most x free.
~~~~

**Evidence**

~~~~text
Does not state explicitly that x is the only free variable of !A(x) so that \exists x !A(x) -> !A(c) is a sentence. (If !A(x) had other free variables, \exists x !A(x) -> !A(c) would not be a sentence.)
~~~~

**Scope**  
No pull request matched in the review.

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 140 · ES-RES-006 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/completeness/completeness-thm.tex#L33)

## OLP-a3a8217ad29

**Reported** · mathematics

content/first-order-logic/completeness/completeness-thm.tex · line 38

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
does not contain~$\eq$, then by}{By}
~~~~

**Correction or proposal**

~~~~text
Restrict !A to sentences not containing = in the no-identity branch.
~~~~

**Evidence**

~~~~text
Applies Truth Lemma without restricting !A to sentences without identity when \Gamma does not contain =. (M(\Gamma^*) interprets = only if \Gamma lacks = and the Truth Lemma applies to =-free formulas.)
~~~~

**Scope**  
No pull request matched in the review.

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 141 · ES-RES-007 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/completeness/completeness-thm.tex#L38)

## OLP-e71c247211f

**Reported** · wording

content/first-order-logic/completeness/construction-of-model.tex · line 139

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
$\Sat{M(\Gamma^*)}{\lforall[x][!A(x)]}$ iff for every variable     assignment $s$, $\Sat{M(\Gamma^*)}{!A(x)}[s]$. Recall that     $\Domain{M(\Gamma^*)}$ consists of the closed terms of~$\Lang{L}$,     so for every closed term~$t$, $s(x) = t$ is such a variable     assignment, and for any variable assignment, $s(x)$ is some closed     term~$t$.  By \olref[fol][syn][ext]{prop:ext-formulas},
~~~~

**Correction or proposal**

~~~~text
Specify an assignment satisfying the equation, as proposed in PR #473.
~~~~

**Evidence**

~~~~text
An equation assigning a value to a variable is itself called a variable assignment.
~~~~

**Scope**  
Review-time pull request reference yes (#473 L146)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 143 · F8-MR-EN-068, TR-CARRIED-F8-MR-EN-068 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/completeness/construction-of-model.tex#L139)

## OLP-31af26e2bea

**Reported** · mathematics

content/first-order-logic/completeness/construction-of-model.tex · line 169

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
We prove both directions simultaneously, and by induction on $!A$.
~~~~

**Correction or proposal**

~~~~text
Specify induction on the complexity (number of logical connectives and quantifiers) of the sentence !A.
~~~~

**Evidence**

~~~~text
Unmarked Bengali edit replaced "by induction on !A" with "by induction on the number of logical connectives and quantifiers in !A". (In the quantifier cases (lines 242-257), the induction hypothesis is applied to substituted sentences !B(t) rather than the open immediate subformula !B(x), so subformula induction (terms-formulas.tex thm:frmind) does not directly apply; induction on logical complexity is required.)
~~~~

**Scope**  
Review-time pull request reference other lines (#473)

**Attribution**  
bn, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 144 · unmarked-construction-of-model-1, F8-MR-EN-069, TR-CARRIED-unmarked-construction-of-model-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/completeness/construction-of-model.tex#L169)

## OLP-444c412da9c

**Reported** · mathematics

content/first-order-logic/completeness/construction-of-model.tex · line 238

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\indcase{!A}{\lforall[x][!B(x)]}{$\Sat{M(\Gamma^*)}{\indfrm}$ iff       $\Sat{M(\Gamma^*)}{!B(t)}$ for all terms~$t$       (\olref{prop:quant-termmodel}).  By induction hypothesis, this       is the case iff $!B(t) \in \Gamma^*$ for all terms~$t$, by       \olref[hen]{prop:saturated-instances}, this in turn is the case       iff $\lforall[x][!A(x)] \in \Gamma^*$.}}}{}
~~~~

**Correction or proposal**

~~~~text
Use the matrix from that preceding family, as proposed in PR #473.
~~~~

**Evidence**

~~~~text
The final universal-membership expression changes matrix letters relative to the preceding family.
~~~~

**Scope**  
Review-time pull request reference yes (#473 L237)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 145 · F8-MR-EN-070, TR-CARRIED-F8-MR-EN-070 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/completeness/construction-of-model.tex#L238)

## OLP-240a97fa833

**Reported** · mathematics

content/first-order-logic/completeness/construction-of-model.tex · line 241

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
$\Sat{M(\Gamma^*)}{\indfrm}$ iff $\Sat{M(\Gamma^*)}{!B(t)}$ for all terms~$t$ (\olref{prop:quant-termmodel}). By induction hypothesis, this is the case iff $!B(t) \in \Gamma^*$ for all terms~$t$,
~~~~

**Correction or proposal**

~~~~text
Write "all closed terms~$t$" (lines 243, 245) and "at least one closed term~$t$" (lines 253, 255).
~~~~

**Evidence**

~~~~text
Universal and existential cases of lem:truth quantify over "all terms t" / "at least one term t" instead of closed terms. (Both cited results (prop:quant-termmodel lines 121/123 and prop:saturated-instances lines 164/166) quantify over closed terms only; for an open term t = y, !B(y) is not a sentence, so neither assignment-free \Sat{M(\Gamma^*)}{!B(y)} nor !B(y) \in \Gamma^* is defined/applicable.)
~~~~

**Scope**  
Review-time pull request reference yes (#473 L243)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 146 · BN-SRC-077, ES-FORM-03-17, TR-CARRIED-BN-SRC-077 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/completeness/construction-of-model.tex#L241)

## OLP-a7450dc05bc

**Reported** · notation

content/first-order-logic/completeness/construction-of-model.tex · line 245

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
by \olref[hen]{prop:saturated-instances}, this in turn is the case iff $\lforall[x][!A(x)] \in \Gamma^*$.
~~~~

**Correction or proposal**

~~~~text
Replace $\lforall[x][!A(x)] \in \Gamma^*$ with $\lforall[x][!B(x)] \in \Gamma^*$ on line 247.
~~~~

**Evidence**

~~~~text
Universal case of lem:truth writes \lforall[x][!A(x)] \in \Gamma^* at the end instead of \lforall[x][!B(x)] \in \Gamma^*. (Line 242 sets !A \ident \lforall[x][!B(x)] and lines 243-245 work with !B(t); prop:saturated-instances therefore yields \lforall[x][!B(x)] \in \Gamma^*, not \lforall[x][!A(x)] \in \Gamma^*.)
~~~~

**Scope**  
Review-time pull request reference yes (#473 L247)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 147 · BN-SRC-078, TR-CARRIED-BN-SRC-078 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/completeness/construction-of-model.tex#L245)

## OLP-a22989e55d2

**Reported** · mathematics

content/first-order-logic/completeness/construction-of-model.tex · line 260

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\tagprob[FOL]{probOr,probAnd,probIf,probIff,probEx,probAll} \begin{prob} Complete the proof of \olref[fol][com][mod]{lem:truth}. \end{prob} \tagendprob
~~~~

**Correction or proposal**

~~~~text
Supply the missing biconditional induction case proposed in PR #473.
~~~~

**Evidence**

~~~~text
The exercise flags include the biconditional case but the displayed induction lacks its corresponding case.
~~~~

**Scope**  
Review-time pull request reference yes (#473 L237)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 148 · F8-MR-EN-071, TR-CARRIED-F8-MR-EN-071 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/completeness/construction-of-model.tex#L260)

## OLP-5d340bd1cc2

**Reported** · mathematics

content/first-order-logic/completeness/construction-of-model.tex · line 79

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\ollabel{lem:val-in-termmodel} Let $\Struct M(\Gamma^*)$ be the term model of \olref{defn:termmodel}, then $\Value{t}{M(\Gamma^*)} = t$.
~~~~

**Correction or proposal**

~~~~text
State "then $\Value{t}{M(\Gamma^*)} = t$ for every closed term~$t$."
~~~~

**Evidence**

~~~~text
Leaves t unquantified in the statement of lem:val-in-termmodel rather than restricting to every closed term t. (Assignment-free \Value{t}{M(\Gamma^*)} is defined only for closed terms (variables are not in \Domain{M(\Gamma^*)}), and the proof's base case (line 84) and conclusion (line 95) explicitly apply only to closed terms.)
~~~~

**Scope**  
Review-time pull request reference other lines (#473)

**Attribution**  
bn, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 142 · BN-SRC-076, F8-MR-EN-067, TR-CARRIED-BN-SRC-076 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/completeness/construction-of-model.tex#L79)

## OLP-f0e8ada3208

**Reported** · mathematics

content/first-order-logic/completeness/downward-ls.tex · line 28

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
has a domain $\Domain{M}$ that is no larger than the set of the terms of the language~$\Lang L$.
~~~~

**Correction or proposal**

~~~~text
Replace "the set of the terms of the language~$\Lang L$" on line 29 with "the set of closed terms of the Henkin-expanded language~$\Lang L'$".
~~~~

**Evidence**

~~~~text
Unmarked Bengali edit changed "the set of the terms of the language \Lang L" to "the set of closed terms of the Henkin-expanded language \Lang L'". (The completeness proof builds \Domain{M} from the closed terms of the Henkin-expanded language \Lang L' (or their \approx-classes), not from the terms of \Lang L (note line 44 writes \Lang L', and \Lang L may even have no closed terms).)
~~~~

**Scope**  
Review-time pull request reference other lines (#473)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 150 · unmarked-downward-ls-1, ES-FORM-03-18, TR-CARRIED-unmarked-downward-ls-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/completeness/downward-ls.tex#L28)

## OLP-0d5ffe90db1

**Reported** · mathematics

content/first-order-logic/completeness/downward-ls.tex · line 37

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{proof} If $\Gamma$ is consistent and contains no sentences in which identity appears, then the !!{structure}~$\Struct M$ delivered by the proof of the completeness theorem has a domain $\Domain{M}$ identical to the set of terms of the language~$\Lang L'$. So $\Struct{M}$ is !!{denumerable}, since $\Trm[L']$ is. \end{proof}
~~~~

**Correction or proposal**

~~~~text
Use the closed-term carrier; PR #473 inserts closed here. The removed local subset and added-constant proof is not in that patch.
~~~~

**Evidence**

~~~~text
The second proof identifies the term-model domain with all terms, while the earlier model definition uses closed terms.
~~~~

**Scope**  
Review-time pull request reference yes (#473 L44)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 151 · F8-MR-EN-079, TR-CARRIED-F8-MR-EN-079 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/completeness/downward-ls.tex#L37)

## OLP-982f7577fb7

**Reported** · wording

content/first-order-logic/completeness/downward-ls.tex · line 42

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{ex}[Skolem's Paradox] Zermelo--Fraenkel set theory~$\Log{ZFC}$ is a very powerful framework in which practically all mathematical statements can be expressed, including facts about the sizes of sets. So for instance, $\Log{ZFC}$ can prove that the set~$\Real$ of real numbers is !!{nonenumerable}, it can prove Cantor's Theorem that the power set of any set is larger than the set itself, etc.  If $\Log{ZFC}$ is consistent, its models are all infinite, and moreover, they all contain !!{element}s about which the theory says that they are !!{nonenumerable}, such as the element that makes true the theorem of~$\Log{ZFC}$ that the power set of the natural numbers exists. By the L\"owenheim--Skolem Theorem, $\Log{ZFC}$ also has !!{enumerable} models---models that contain ``!!{nonenumerable}'' sets but which themselves are !!{enumerable}. \end{ex}
~~~~

**Correction or proposal**

~~~~text
Review whether the English name should explicitly include choice while retaining the displayed abbreviation.
~~~~

**Evidence**

~~~~text
The accepted example names Zermelo--Fraenkel set theory and displays $\Log{ZFC}$; the choice qualification supplied by the local edition is absent from that name.
~~~~

**Scope**  
Review-time pull request reference other lines (#473)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 152 · F8-MR-EN-080, TR-CARRIED-F8-MR-EN-080 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/completeness/downward-ls.tex#L42)

## OLP-96f7477d030

**Reported** · mathematics

content/first-order-logic/completeness/downward-ls.tex · line 43

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
has a domain $\Domain{M}$ identical to the set of terms of the language~$\Lang L'$. So $\Struct{M}$ is !!{denumerable}, since $\Trm[L']$ is.
~~~~

**Correction or proposal**

~~~~text
Replace "the set of terms of the language~$\Lang L'$" and "$\Trm[L']$" on lines 43-45 with the set of closed terms of $\Lang L'$, noting it is denumerable due to the denumerably many new Henkin constants.
~~~~

**Evidence**

~~~~text
Unmarked Bengali edit replaced "the set of terms of \Lang L'" / "\Trm[L']" with the set of closed terms of \Lang L' (denoted \Trm[L']_0), noting it is denumerable because infinitely many constants were added. (By construction-of-model.tex defn:termmodel, \Domain{M} is the set of closed terms of \Lang L', NOT \Trm[L'] (which by terms-formulas.tex line 19 contains all variables v_i \notin \Domain{M}); hence \Domain{M} != \Trm[L'] and its infinitude comes from the new constants.)
~~~~

**Scope**  
Review-time pull request reference yes (#473 L44)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 153 · unmarked-downward-ls-2, ES-FORM-03-19, TR-CARRIED-unmarked-downward-ls-2 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/completeness/downward-ls.tex#L43)

## OLP-a7b83470942

**Reported** · wording

content/first-order-logic/completeness/downward-ls.tex · line 9

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The L\"owenheim--Skolem Theorem says that if a theory has an infinite model, then it also has a model that is at most !!{denumerable}. An immediate consequence of this fact is that first-order logic cannot express that the size of !!a{structure} is !!{nonenumerable}: any !!{sentence} or set of !!{sentence}s satisfied in all !!{nonenumerable} !!{structure}s is also satisfied in some !!{enumerable} structure.
~~~~

**Correction or proposal**

~~~~text
Make the background language convention explicit in English before adopting those extra qualifications in a translation.
~~~~

**Evidence**

~~~~text
The local edition had made language and sentence-set qualifications explicit, while the accepted theorem relies on its surrounding standard-language context. This item requests an explicit statement of that background convention.
~~~~

**Scope**  
Review-time pull request reference other lines (#473)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 149 · F8-MR-EN-078, TR-CARRIED-F8-MR-EN-078 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/completeness/downward-ls.tex#L9)

## OLP-56eff1d5176

**Reported** · notation

content/first-order-logic/completeness/henkin-expansions.tex · line 135

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
{(Note that \iftag{prvAll} {$\lforall[x_n][\lnot !A_n(x_n)] \Proves   \lnot\lexists[x_n][!A_n(x_n)]$} {$\lforall[x_n][\lnot !A_n]$ is defined as   $\lnot\lexists[x_n][\lnot\lnot !A_n(x_n)]$ and   $\lnot\lexists[x_n][\lnot\lnot !A_n(x_n)] \Proves   \lnot\lexists[x_n][!A_n(x_n)]$}.)}{}
~~~~

**Correction or proposal**

~~~~text
Review the explicit matrix notation and use !A_n(x_n) consistently in that English branch.
~~~~

**Evidence**

~~~~text
The defined-universal feature branch writes \lforall[x_n][\lnot !A_n], omitting the explicit (x_n) that appears in its immediately following expansion \lnot\lexists[x_n][\lnot\lnot !A_n(x_n)].
~~~~

**Scope**  
No pull request matched in the review.

**Attribution**  
ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 154 · F8-MR-EN-065 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/completeness/henkin-expansions.tex#L135)

## OLP-6c508f10284

**Reported** · notation

content/first-order-logic/completeness/henkin-expansions.tex · line 140

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
{$\lforall[x_n][\lnot !A_n]$ is defined as $\lnot\lexists[x_n][\lnot\lnot !A_n(x_n)]$ and $\lnot\lexists[x_n][\lnot\lnot !A_n(x_n)] \Proves \lnot\lexists[x_n][!A_n(x_n)]$}.)}{}
~~~~

**Correction or proposal**

~~~~text
Change $\lforall[x_n][\lnot !A_n]$ on line 141 to $\lforall[x_n][\lnot !A_n(x_n)]$.
~~~~

**Evidence**

~~~~text
Drops the free-variable argument (x_n) in \lforall[x_n][\lnot !A_n] on line 141 while writing !A_n(x_n) on the immediately adjacent RHS and everywhere else in the proof. (All 18 other occurrences in lines 99-144 (including line 139 in the parallel prvAll branch and line 142 on the RHS of "is defined as") write !A_n(x_n); dropping (x_n) only on line 141 is a clear notational slip.)
~~~~

**Scope**  
No pull request matched in the review.

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 155 · BN-SRC-073 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/completeness/henkin-expansions.tex#L140)

## OLP-b33944cc170

**Reported** · mathematics

content/first-order-logic/completeness/identity.tex · line 163

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\ollabel{lem:val-in-termmodel-factored} Let $\Struct M = \Struct M (\Gamma^*)$, then $\Value{t}{\equivclass{M}{\approx}} = \equivrep{t} {\approx}$.
~~~~

**Correction or proposal**

~~~~text
Add "for every closed term~$t$" to lem:val-in-termmodel-factored.
~~~~

**Evidence**

~~~~text
Leaves t unquantified in lem:val-in-termmodel-factored instead of restricting to every closed term t. (Both assignment-free \Value{t}{\equivclass{M}{\approx}} and \equivrep{t}{\approx} (lines 28 and 88) are defined only for closed terms, not for open terms such as variables.)
~~~~

**Scope**  
Review-time pull request reference other lines (#473)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 158 · BN-SRC-081, TR-CARRIED-BN-SRC-081 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/completeness/identity.tex#L163)

## OLP-4fcc9ff16bb

**Reported** · mathematics

content/first-order-logic/completeness/identity.tex · line 194

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Note that while $\Struct{M(\Gamma^*)}$ is always !!{enumerable} and infinite, $\Struct{\equivclass{M}{\approx}}$ may be finite,
~~~~

**Correction or proposal**

~~~~text
Specify that \Struct{M(\Gamma^*)} is infinite because \Gamma^* is in the Henkin-expanded language \Lang L' (with infinitely many new constants).
~~~~

**Evidence**

~~~~text
Unmarked Bengali edit replaced "is always !!{enumerable} and infinite" with "in this Henkin-expanded language is !!{enumerable} and infinite" because \Struct{M(\Gamma^*)} can be finite for an arbitrary language \Lang L. (Take \Lang L = {c} (one constant, no functions), a 1-element model \Struct M, and \Gamma^* = Th(\Struct M). Then \Gamma^* is complete, consistent, and saturated in \Lang L (meeting defn:termmodel), yet \Domain{M(\Gamma^*)} = {c} is finite of size 1 unless \Lang L is the Henkin expansion \Lang L'.)
~~~~

**Scope**  
Review-time pull request reference other lines (#473)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 159 · unmarked-identity-2, TR-CARRIED-unmarked-identity-2 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/completeness/identity.tex#L194)

## OLP-da40ae600be

**Reported** · mathematics

content/first-order-logic/completeness/identity.tex · line 24

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{defn}   Let $\Gamma^*$ be a consistent and !!{complete} set of sentences   in~$\Lang L$.  We define the relation $\approx$ on the set of closed   terms of~$\Lang L$ by   \[   t \approx t' \text{\quad iff \quad} \eq[t][t'] \in \Gamma^*   \] \end{defn}
~~~~

**Correction or proposal**

~~~~text
Use one explicitly declared closed-term carrier throughout, as proposed in PR #473.
~~~~

**Evidence**

~~~~text
The equivalence relation is defined on closed terms but later equivalence classes and quotient carriers use the unrestricted term-set notation.
~~~~

**Scope**  
Review-time pull request reference yes (#473 L89)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 156 · F8-MR-EN-072, TR-CARRIED-F8-MR-EN-072 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/completeness/identity.tex#L24)

## OLP-6db2074cc90

**Reported** · mathematics

content/first-order-logic/completeness/identity.tex · line 89

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\[ \equivrep{t}{\approx} = \Setabs{t'}{t'\in \Trm[L], t \approx t'} \] and $\equivclass{\Trm[L]}{\approx} = \Setabs{\equivrep{t}{\approx}}{t \in \Trm[L]}$.
~~~~

**Correction or proposal**

~~~~text
Replace \Trm[L] with the set of closed terms of \Lang L (or \Domain{M}) in lines 91, 93, 102, and 116.
~~~~

**Evidence**

~~~~text
Unmarked Bengali edit introduced \Trm[L]_0 for closed terms and replaced \Trm[L] with \Trm[L]_0 in lines 86-111 because \approx is undefined on open terms in \Trm[L]. (Line 28 defines \approx only on closed terms of \Lang L, whereas terms-formulas.tex line 19 defines \Trm[L] to include all open terms (variables v_i); hence \equivrep{v_0}{\approx} in \Setabs{\equivrep{t}{\approx}}{t \in \Trm[L]} is undefined.)
~~~~

**Scope**  
Review-time pull request reference yes (#473 L89)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 157 · unmarked-identity-1, ES-FORM-03-20, TR-CARRIED-unmarked-identity-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/completeness/identity.tex#L89)

## OLP-895d420cc3b

**Reported** · notation

content/first-order-logic/completeness/introduction.tex · line 63

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
a certain property---consistency---and constructs !!a{structure} out
~~~~

**Correction or proposal**

~~~~text
Guard with \iftag{FOL}{!!a{structure}}{!!a{valuation}}.
~~~~

**Evidence**

~~~~text
Shared FOL/propositional introduction unconditionally mentions !!a{structure} without \iftag{FOL}{!!a{structure}}{!!a{valuation}}.
~~~~

**Scope**  
Review-time pull request reference other lines (#473)

**Attribution**  
tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 160 · GEMINI-TR-EF-015 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/completeness/introduction.tex#L63)

## OLP-a87cc9439d7

**Reported** · mathematics

content/first-order-logic/completeness/lindenbaums-lemma.tex · line 73

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
From this it follows that $\Gamma^*$ is consistent. Here's why: Let $\Gamma' \subseteq \Gamma^*$ be finite. Each $!B \in \Gamma'$ is also in~$\Gamma_i$ for some~$i$. Let $n$ be the largest of these. Since $\Gamma_i \subseteq \Gamma_n$ if $i \le n$, every $!B \in \Gamma'$ is also $\in \Gamma_n$, i.e., $\Gamma' \subseteq \Gamma_n$, and $\Gamma_n$~is consistent. So, every finite subset $\Gamma' \subseteq \Gamma^*$ is consistent. By \iftag{FOL}{%
~~~~

**Correction or proposal**

~~~~text
Add an explicit empty-subset case, as proposed in PR #473.
~~~~

**Evidence**

~~~~text
The largest-index proof step does not handle the empty finite subset.
~~~~

**Scope**  
Review-time pull request reference yes (#473 L78)

**Attribution**  
ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 161 · F8-MR-EN-066 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/completeness/lindenbaums-lemma.tex#L73)

## OLP-6b4c91c02b0

**Reported** · mathematics

content/first-order-logic/completeness/lindenbaums-lemma.tex · line 76

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Let $\Gamma' \subseteq \Gamma^*$ be finite. Each $!B \in \Gamma'$ is also in~$\Gamma_i$ for some~$i$. Let $n$ be the largest of these.
~~~~

**Correction or proposal**

~~~~text
Handle \Gamma' = \emptyset separately (\emptyset \subseteq \Gamma_0 is consistent) or set n = 0 when \Gamma' = \emptyset.
~~~~

**Evidence**

~~~~text
Takes n to be the largest index i across elements of a finite subset \Gamma' \subseteq \Gamma^*, which is undefined if \Gamma' = \emptyset. (If \Gamma' = \emptyset (a valid finite subset of \Gamma^*), there are no !B \in \Gamma' and thus no indices i of which to choose a largest element.)
~~~~

**Scope**  
Review-time pull request reference yes (#473 L78)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 162 · BN-SRC-075, ES-FORM-04-01 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/completeness/lindenbaums-lemma.tex#L76)

## OLP-b6f7272b776

**Reported** · notation

content/first-order-logic/completeness/maximally-consistent-sets.tex · line 126

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
By \tagrefs{prfSC/{fol:seq:prv:prop:provability-lor-left},prfND/{fol:ntd:prv:prop:provability-lor-left}}, $\Gamma \cup \{(!A \lor !B)\}$ is inconsistent.
~~~~

**Correction or proposal**

~~~~text
Deduce \lnot !A, \lnot !B \in \Gamma and replace non-existent fol:seq:prv:prop:provability-lor-left / fol:ntd:prv:prop:provability-lor-left with fol:seq:ppr:prop:provability-lor / fol:ntd:ppr:prop:provability-lor item (1).
~~~~

**Evidence**

~~~~text
Unmarked Bengali edit added deducing \lnot !A, \lnot !B \in \Gamma from item (2) and replaced broken labels prop:provability-lor-left with prop:provability-lor item (1) (and cited item (2) on line 133). (Neither fol:seq:prv:prop:provability-lor-left nor fol:ntd:prv:prop:provability-lor-left exists anywhere in OpenLogic at a699128f (prop:provability-lor-left exists only in axiomatic-deduction/provability.tex); sequent-calculus and natural-deduction define only ppr:prop:provability-lor.)
~~~~

**Scope**  
Review-time pull request reference yes (#473 L126)

**Attribution**  
bn, es, ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 164 · unmarked-maximally-consistent-sets-1, ES-FORM-04-02, F9-EN-T002-FOL-0644-01, TR-CARRIED-unmarked-maximally-consistent-sets-1, GEMINI-TR-EF-001 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/completeness/maximally-consistent-sets.tex#L126)

## OLP-e9dc9c93c39

**Reported** · notation

content/first-order-logic/completeness/maximally-consistent-sets.tex · line 84

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\tagrefs{prfSC/{fol:seq:prv:prop:provability-contr},prfND/{fol:ntd:prv:prop:provability-contr}},
~~~~

**Correction or proposal**

~~~~text
Include prfAX and prfTab targets in every \tagrefs call in the proof of prop:mcs (matching complete-consistent-sets.tex).
~~~~

**Evidence**

~~~~text
Unmarked Bengali edits added prfAX and prfTab references to all \tagrefs calls in the proof of prop:mcs (lines 84, 96, 107, 114, 127, 133, 144, 151, 157). (All corresponding fol:axd and fol:tab labels exist in a699128f (except provability-lor-left for tab), so omitting prfAX and prfTab from \tagrefs produces empty cross-references in prfAX/prfTab builds.)
~~~~

**Scope**  
Review-time pull request reference other lines (#473)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 163 · unmarked-maximally-consistent-sets-2, TR-CARRIED-unmarked-maximally-consistent-sets-2 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/completeness/maximally-consistent-sets.tex#L84)

## OLP-12926de9604

**Reported** · notation

content/first-order-logic/completeness/outline.tex · line 103

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
let $\Domain{M}$ be all \emph{terms} of the language!{} If we do this, there is an obvious assignment of functions (that take terms as arguments and have terms as values) to !!{function}s: we assign to the !!{function}~$\Obj f^n_i$ the function which, given $n$ terms $t_1$, \dots,~$t_n$ as input, produces the term $\Obj f^n_i(t_1, \dots, t_n)$ as value.
~~~~

**Correction or proposal**

~~~~text
Specify closed terms.
~~~~

**Evidence**

~~~~text
Informal outline says 'all terms' instead of 'all closed terms' for the domain of the term model. (Later in the same section (L156) the term model domain is explicitly closed terms.)
~~~~

**Scope**  
Review-time pull request reference yes (#473 L107)

**Attribution**  
es, ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 168 · ES-RES-010, F8-MR-EN-064 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/completeness/outline.tex#L103)

## OLP-bc63f1f30a2

**Reported** · mathematics

content/first-order-logic/completeness/outline.tex · line 62

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
This suggests the following idea: we add additional !!{formula}s to~$\Gamma$ so as to (a)~keep the resulting set consistent and (b)~make sure that for every possible atomic !!{sentence}~$!A$, either $!A$ is in the resulting set, or $\lnot !A$ is, and (c)~such that, whenever $!A \land !B$ is in the set, so are both $!A$ and $!B$, if $!A \lor !B$ is in the set, at least one of $!A$ or $!B$ is also, etc.
~~~~

**Correction or proposal**

~~~~text
Remove atomic from that condition, as proposed in PR #473.
~~~~

**Evidence**

~~~~text
The complete-set condition (b) is restricted to atomic formulas although the construction later uses completeness for arbitrary sentences.
~~~~

**Scope**  
Review-time pull request reference yes (#473 L68)

**Attribution**  
ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 165 · F8-MR-EN-062 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/completeness/outline.tex#L62)

## OLP-078d40db78b

**Reported** · mathematics

content/first-order-logic/completeness/outline.tex · line 68

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
for every possible atomic !!{sentence}~$!A$, either
~~~~

**Correction or proposal**

~~~~text
Remove 'atomic' from condition (b).
~~~~

**Evidence**

~~~~text
Condition (b) says 'atomic sentence' whereas completeness in the next paragraph requires (b) for every sentence !A (not just atomic). (Guaranteeing (a) and (b) for atomic sentences alone does not make a set complete.)
~~~~

**Scope**  
Review-time pull request reference yes (#473 L68)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 166 · ES-RES-008 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/completeness/outline.tex#L68)

## OLP-fd3158df986

**Reported** · wording

content/first-order-logic/completeness/outline.tex · line 72

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Call the set of all !!{formula}s so added~$\Gamma^*$.
~~~~

**Correction or proposal**

~~~~text
Define \Gamma^* as \Gamma union the formulas added.
~~~~

**Evidence**

~~~~text
Calls \Gamma^* 'the set of all formulas so added' instead of \Gamma together with the added formulas. (If \Gamma^* contains only the added formulas, \Gamma \subseteq \Gamma^* fails unless \Gamma is included.)
~~~~

**Scope**  
Review-time pull request reference yes (#473 L72)

**Attribution**  
es, ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 167 · ES-RES-009, F8-MR-EN-063 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/completeness/outline.tex#L72)

## OLP-1585f17f68b

**Reported** · mathematics

content/first-order-logic/introduction/models-theories.tex · line 32

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
As a very simple example, consider preorders. A preorder is a relation~$R$ on some set~$A$ which is both reflexive and transitive. A set~$A$ with a two-place relation $R \subseteq A \times A$ on it is
~~~~

**Correction or proposal**

~~~~text
State the nonempty-set qualification proposed in PR #473.
~~~~

**Evidence**

~~~~text
The preorder examples allow an arbitrary set while the first-order structures being constructed require a nonempty domain.
~~~~

**Scope**  
Review-time pull request reference yes (#473 L34)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 169 · F8-MR-EN-083, TR-CARRIED-F8-MR-EN-083 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/introduction/models-theories.tex#L32)

## OLP-d99f882a9b2

**Reported** · mathematics

content/first-order-logic/introduction/satisfaction.tex · line 23

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
since there will be many !!{predicate}s and !!{constant}s, the !!{constant}s can have more than one place, and there will also be !!{function}s.
~~~~

**Correction or proposal**

~~~~text
Replace "the !!{constant}s can have more than one place" with "the !!{predicate}s can have more than one place" on line 24.
~~~~

**Evidence**

~~~~text
Says "the !!{constant}s can have more than one place" instead of "the !!{predicate}s can have more than one place". (Constants are 0-ary symbols denoting single domain objects; predicates (relations) are the symbols that can have more than one place, yet line 24 at a699128f still says !!{constant}s.)
~~~~

**Scope**  
Review-time pull request reference yes (#473 L24)

**Attribution**  
bn, es, ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 170 · BN-SRC-085, EFR-078, FR-B-047, F8-MR-EN-081 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/introduction/satisfaction.tex#L23)

## OLP-f769054792d

**Reported** · mathematics

content/first-order-logic/introduction/satisfaction.tex · line 61

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
maps !!{variable}s to !!{element}s of~$\Domain{M}$ (in our example, to one of $1$, $2$, or~$3$).
~~~~

**Correction or proposal**

~~~~text
Replace "$1$, $2$, or~$3$" with "$0$, $1$, or~$2$" on line 63.
~~~~

**Evidence**

~~~~text
Gives $1$, $2$, or $3$ as possible variable-assignment values even though line 43 fixed \Domain{M} = {0, 1, 2}. (Line 43 defines \Domain{M} = {0, 1, 2} and line 99 assigns s(\Obj v_i) = 0; 3 \notin \Domain{M} and 0 \in \Domain{M}, confirming line 63 is an error at a699128f.)
~~~~

**Scope**  
Review-time pull request reference yes (#473 L63)

**Attribution**  
bn, es, ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 171 · BN-SRC-086, EFR-079, FR-B-048, F8-MR-EN-082 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/introduction/satisfaction.tex#L61)

## OLP-66e6d52dc44

**Reported** · notation

content/first-order-logic/introduction/substitution.tex · line 39

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
whether or not $\Sat{M}{!A(t)}$ holds depends only on the value of the term~$t$, i.e., if we let $m$ be whatever !!{element} of~$\Domain{M}$ is picked out by~$t$, then $\Sat{M}{!A(t)}[s]$ iff $\Sat{M}{!A(x)}[\Subst{s}{m}{x}]$.
~~~~

**Correction or proposal**

~~~~text
Write $\Sat{M}{!A(t)}[s]$ consistently and note that $t$ must be free for $x$ in $!A(x)$ with its value taken relative to $s$.
~~~~

**Evidence**

~~~~text
Omits the variable assignment $[s]$ in $\Sat{M}{!A(t)}$ even though the next clause writes $\Sat{M}{!A(t)}[s]$, and omits the free-for condition. (Satisfaction of an open formula $!A(t)$ requires an assignment $[s]$, as used later in the same sentence.)
~~~~

**Scope**  
No pull request matched in the review.

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 172 · ES-FORM-04-03 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/introduction/substitution.tex#L39)

## OLP-0d1b0cca493

**Reported** · mathematics

content/first-order-logic/models-theories/expressing-props-of-structures.tex · line 27

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
some conditions that we will not be able to express.  For instance, there is no sentence of~$\Lang L_A$ which is only true in a !!{structure}~$\Struct M$ if $\Domain M = \Nat$.  We cannot express ``the domain contains only natural numbers.''  But there are
~~~~

**Correction or proposal**

~~~~text
Add satisfiability, as proposed in PR #473.
~~~~

**Evidence**

~~~~text
The example claims the model property for a sentence without the satisfiability qualification needed by the surrounding discussion.
~~~~

**Scope**  
Review-time pull request reference yes (#473 L29)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 173 · F8-MR-EN-097, TR-CARRIED-F8-MR-EN-097 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/models-theories/expressing-props-of-structures.tex#L27)

## OLP-832e3d52db6

**Reported** · mathematics

content/first-order-logic/models-theories/expressing-relations.tex · line 85

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item $n$ is a prime number (i.e., no number other than $1$ and $n$ evenly divides~$n$).
~~~~

**Correction or proposal**

~~~~text
Insert "$n > 1$ and" so it reads "(i.e., $n > 1$ and no number other than $1$ and $n$ evenly divides~$n$)".
~~~~

**Evidence**

~~~~text
Parenthetical characterization of primality omits n > 1, admitting n = 1. (For n = 1, the only natural divisor of 1 is 1, so no number other than 1 and 1 evenly divides 1; yet 1 is not prime, confirming n > 1 is missing at a699128f.)
~~~~

**Scope**  
Review-time pull request reference yes (#473 L85)

**Attribution**  
bn, es, ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 174 · EFR-083, FR-B-050, F8-MR-EN-100 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/models-theories/expressing-relations.tex#L85)

## OLP-d5c59c0499f

**Reported** · mathematics

content/first-order-logic/models-theories/set-theory.tex · line 146

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If $!A(x)$ is a formula of set theory with the variable~$x$ free, we can consider the !!{sentence} \[ \lexists[y][\lforall[x][(x \in y \liff !A(x))]]. \]
~~~~

**Correction or proposal**

~~~~text
Require $y$ distinct from $x$ and not free in $!A(x)$, and take the universal closure over any remaining free variables.
~~~~

**Evidence**

~~~~text
States comprehension without forbidding $y$ from occurring free in $!A(x)$ or restricting other free variables. (If $y$ is free in $!A(x)$ it gets captured by $\lexists[y]$, and additional free variables keep the formula from being a sentence.)
~~~~

**Scope**  
Review-time pull request reference yes (#473 L151)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 175 · ES-FORM-04-04, TR-CARRIED-ES-FORM-04-04 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/models-theories/set-theory.tex#L146)

## OLP-e284734d498

**Reported** · mathematics

content/first-order-logic/models-theories/set-theory.tex · line 151

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
formula of set theory with the variable~$x$ free, we can consider the !!{sentence}
~~~~

**Correction or proposal**

~~~~text
formula of set theory with the variable~$x$ free, choose $y$ not occurring in $!A(x)$. We can consider the universal closure, over any remaining free parameters, of the following !!{formula}
~~~~

**Evidence**

~~~~text
The hypothesis permits a formula with free variables other than $x$, but the displayed expression is called a sentence. For the concrete formula $!A(x)\ident(x=x\land z=z)$, the displayed $\lexists[y][\lforall[x][(x\in y\liff !A(x))]]$ still has $z$ free.
~~~~

**Scope**  
Review-time pull request reference yes (#473 L151)

**Attribution**  
ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 176 · F9-EN-T002-FOL-0172-01, TR-CARRIED-F9-EN-T002-FOL-0172-01 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/models-theories/set-theory.tex#L151)

## OLP-202d58e22ac

**Reported** · mathematics

content/first-order-logic/models-theories/set-theory.tex · line 167

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
the separation principle: \[ \lforall[z][\lexists[y][\lforall[x][(x \in y \liff (x \in z \land !A(x)))]]]. \]
~~~~

**Correction or proposal**

~~~~text
Require that $y$ does not occur free in $!A(x)$ and universally quantify any remaining free variables.
~~~~

**Evidence**

~~~~text
States separation without stipulating that $y$ does not occur free in $!A(x)$ (and taking universal closure over parameters). (Allowing $y$ free in $!A(x)$ permits $!A(x) \ident x \notin y$, making separation inconsistent on any non-empty $z$.)
~~~~

**Scope**  
Review-time pull request reference yes (#473 L167)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 177 · ES-FORM-04-05, TR-CARRIED-ES-FORM-04-05 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/models-theories/set-theory.tex#L167)

## OLP-fae4986b432

**Reported** · notation

content/first-order-logic/models-theories/size-of-structures.tex · line 15

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
!A_{\ge n} \ident \lexists[x_1][\lexists[x_2][\dots\lexists[x_n][{}]]]\\ \begin{aligned} (\eq/[x_1][x_2] \land {} \eq/[x_1][x_3] \land \eq/[x_1][x_4] \land \dots \land \eq/[x_1][x_n] \land {}\\ \eq/[x_2][x_3] \land \eq/[x_2][x_4] \land \dots \land {} \eq/[x_2][x_n] \land {} \\ \vdots\\ \eq/[x_{n-1}][x_n]) \end{aligned} \end{multline*} is true in !!a{structure}~$\Struct M$ iff $\Domain M$ contains at least $n$ !!{element}s.
~~~~

**Correction or proposal**

~~~~text
Specify the $n = 1$ convention explicitly (e.g., $\lexists[x_1][x_1 = x_1]$ or empty conjunction $\ltrue$).
~~~~

**Evidence**

~~~~text
Schematic display of $!A_{\ge n}$ (and $!A_{= n}$) writes inequalities $\eq/[x_1][x_2] \land \dots \land \eq/[x_{n-1}][x_n]$ requiring $n \ge 2$ without stating the $n = 1$ case, though $!A_{\ge 1}$ is used in Proposition 3. (For $n = 1$ there are no distinct pairs $1 \le i < j \le n$, yet Proposition 3 explicitly cites $!A_{\ge 1}$.)
~~~~

**Scope**  
No pull request matched in the review.

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 178 · ES-FORM-04-06 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/models-theories/size-of-structures.tex#L15)

## OLP-bb3d2f67181

**Reported** · mathematics

content/first-order-logic/models-theories/theories.tex · line 22

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
It completely captures the intended !!{structure}s: every strict linear order is a model of this axiom system, and vice versa, if $R$ is a linear order on a set $X$, then the structure $\Struct M$ with $\Domain M = X$ and $\Assign{<}{M} = R$ is a model of this theory.
~~~~

**Correction or proposal**

~~~~text
State one direction for a strict linear order R on a nonempty set X giving a model \Struct M with \Domain M = X and \Assign{<}{M} = R, and state the converse that for any model \Struct M of the theory, \Assign{<}{M} is a strict linear order on \Domain M.
~~~~

**Evidence**

~~~~text
The clause after 'and vice versa' repeats the same direction (order -> model) instead of stating the converse (model -> strict linear order), omits 'strict' before 'linear order', and omits nonemptiness of X. (In lines 23-26 of theories.tex, both halves assert that a (strict) linear order yields a model of the axiom system; the converse direction (every model \Struct M has \Assign{<}{M} a strict linear order on \Domain M) is missing, and OLP first-order structures require nonempty domains.)
~~~~

**Scope**  
Review-time pull request reference yes (#473 L23)

**Attribution**  
bn, es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 179 · EFR-087, FR-B-052, F8-MR-EN-098, TR-CARRIED-EFR-087 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/models-theories/theories.tex#L22)

## OLP-abd090d3e54

**Reported** · wording

content/first-order-logic/models-theories/theories.tex · line 59

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The last axiom is an \emph{explicit definition} of~$<$.
~~~~

**Correction or proposal**

~~~~text
Change 'The last axiom' to 'The last axiom before the induction schema'.
~~~~

**Evidence**

~~~~text
Calls the explicit definition of $<$ 'The last axiom' even though the induction schema is listed after it. (In the displayed axiom list, the induction schema appears after the defining axiom for $<$.)
~~~~

**Scope**  
Review-time pull request reference yes (#473 L59)

**Attribution**  
es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 180 · ES-FORM-04-08, F8-MR-EN-099, TR-CARRIED-ES-FORM-04-08 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/models-theories/theories.tex#L59)

## OLP-9635607947a

**Reported** · notation

content/first-order-logic/models-theories/theories.tex · line 75

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
& \lforall[x][\lforall[y][(\lforall[z](z \in x \liff z \in y) \lif \eq[x][y])]]\\
~~~~

**Correction or proposal**

~~~~text
Write \lforall[z][(z \in x \liff z \in y)] so the matrix is passed as the second optional argument of \lforall.
~~~~

**Evidence**

~~~~text
The inner universal quantifier \lforall[z](z \in x \liff z \in y) omits the square-bracket delimiters [...] around its matrix argument, whereas the surrounding quantifiers pass the matrix as the second optional argument. (In open-logic-config.sty:152-159, \lforall{o}{o} inserts thin space \, only when argument #2 is given in [...]; across OpenLogic content, 1695/1698 quantifier matrices use [...] and only 3 omit them before '(', dropping the \, spacing and breaking custom #2 redefinitions.)
~~~~

**Scope**  
Review-time pull request reference other lines (#473)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 181 · BN-SRC-103, TR-CARRIED-BN-SRC-103 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/models-theories/theories.tex#L75)

## OLP-89e9405ad9d

**Reported** · mathematics

content/first-order-logic/models-theories/theories.tex · line 81

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\intertext{plus all sentences of the form} & \lexists[x][\lforall[y][(y \in x \liff !A(y))]]
~~~~

**Correction or proposal**

~~~~text
Stipulate that $x$ is not free in $!A(y)$ and take universal closure over any other free variables.
~~~~

**Evidence**

~~~~text
States naive comprehension without requiring that $x$ does not occur free in $!A(y)$ or quantifying over extra free variables. (Free occurrences of $x$ in $!A(y)$ are captured by $\lexists[x]$, and extra free variables prevent instances from being sentences.)
~~~~

**Scope**  
Review-time pull request reference yes (#473 L81)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 182 · ES-FORM-04-07, TR-CARRIED-ES-FORM-04-07 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/models-theories/theories.tex#L81)

## OLP-1cc63a450b3

**Reported** · notation

content/first-order-logic/natural-deduction/identity.tex · line 52

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Prove that $=$ is both symmetric and transitive, i.e., give !!{derivation}s of $\lforall[x][\lforall[y][(\eq[x][y] \lif     \eq[y][x])]]$ and $\lforall[x][\lforall[y][\lforall[z]((\eq[x][y]     \land \eq[y][z]) \lif \eq[x][z])]]$
~~~~

**Correction or proposal**

~~~~text
Review the opening and closing delimiters of the innermost quantifier matrix in English; use a separately bracketed second optional argument with the matching enclosing quantifier brackets.
~~~~

**Evidence**

~~~~text
The transitivity exercise spells the innermost quantifier as \lforall[z]((...). The declared signature of \lforall is { o o }; the following opening parenthesis supplies no second optional argument. Every \eq in the quoted formula already has its two separately delimited term arguments.
~~~~

**Scope**  
Review-time pull request reference other lines (#474)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 183 · F8-MR-EN-030, TR-CARRIED-F8-MR-EN-030 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/natural-deduction/identity.tex#L52)

## OLP-754c70ff940

**Reported** · notation

content/first-order-logic/natural-deduction/provability-consistency.tex · line 69

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\DeduceC{$\lfalse$} \RightLabel{\FalseCl} \DischargeRule{\FalseCl}{1} \UnaryInfC{$!A$}
~~~~

**Correction or proposal**

~~~~text
Remove the redundant \RightLabel{\FalseCl} line before \DischargeRule{\FalseCl}{1}.
~~~~

**Evidence**

~~~~text
The proof tree has a redundant \RightLabel{\FalseCl} directive immediately before \DischargeRule{\FalseCl}{1} on the same inference. (In open-logic-config.sty:243-246, \DischargeRule{#1}{#2} expands to \RightLabel{#1}\LeftLabel{\scriptsize $#2$}, so line 71 \RightLabel{\FalseCl} is an accidental duplicate directive silently overwritten by line 72 in bussproofs.)
~~~~

**Scope**  
No pull request matched in the review.

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 184 · BN-SRC-038, TR-CARRIED-BN-SRC-038 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/natural-deduction/provability-consistency.tex#L69)

## OLP-67d1fd22012

**Reported** · notation

content/first-order-logic/natural-deduction/provability-quantifiers.tex · line 32

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{prop} \ollabel{prop:provability-quantifiers} \begin{tagenumerate}{prvEx,prvAll} \tagitem{prvEx}{$!A(t) \Proves \lexists[x][!A(x)]$.}{} \tagitem{prvAll}{$\lforall[x][!A(x)] \Proves !A(t)$.}{} \end{tagenumerate} \end{prop}
~~~~

**Correction or proposal**

~~~~text
Add 'If $t$ is a closed term, then:' at the start of the proposition.
~~~~

**Evidence**

~~~~text
Omits the hypothesis that $t$ is a closed term in the proposition statement. (The quantifier rules $\Intro{\lexists}$ and $\Elim{\lforall}$ in this system require $t$ to be a closed term.)
~~~~

**Scope**  
No pull request matched in the review.

**Attribution**  
es, ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 185 · ES-FORM-04-09, F8-MR-EN-026 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/natural-deduction/provability-quantifiers.tex#L32)

## OLP-566c3a3e8fe

**Reported** · mathematics

content/first-order-logic/natural-deduction/proving-things-quant.tex · line 31

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Since there is no obvious rule to apply to $\lnot \lforall[x][!A(x)]$, we will proceed by setting up the !!{derivation} so we can use the \Elim{\lexists} rule. Here we must pay attention to the eigenvariable condition, and choose a constant that does not appear in $\lexists[x][!A(x)]$ or any assumptions that it depends on. (Since no !!{constant}s appear, however, any choice will do fine.)
~~~~

**Correction or proposal**

~~~~text
Use the actual matrix and explicit rule-local freshness checks proposed in PR #474.
~~~~

**Evidence**

~~~~text
The freshness discussion names a positive existential expression and asserts that no constants occur, rather than checking the actual negated matrix and rule-local assumption scope.
~~~~

**Scope**  
Review-time pull request reference yes (#474 L39)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 186 · F8-MR-EN-024, TR-CARRIED-F8-MR-EN-024 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/natural-deduction/proving-things-quant.tex#L31)

## OLP-06269fd7b9d

**Reported** · notation

content/first-order-logic/natural-deduction/proving-things-quant.tex · line 38

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
choose a constant that does not appear in $\lexists[x][!A(x)]$ or any assumptions that it depends on.
~~~~

**Correction or proposal**

~~~~text
Replace $\lexists[x][!A(x)]$ with $\lexists[x][\lnot !A(x)]$.
~~~~

**Evidence**

~~~~text
In the eigenvariable check of Example 1, the major existential premise is written $\lexists[x][!A(x)]$, omitting the negation sign $\lnot$. (Example 1 derives $\lexists[x][\lnot !A(x)] \lif \lnot \lforall[x][!A(x)]$, and every proof tree in the example (lines 30, 42, 57, 73) has major premise $\lexists[x][\lnot !A(x)]$, not $\lexists[x][!A(x)]$.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L39)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 187 · BN-SRC-036, ES-FORM-04-10, TR-CARRIED-BN-SRC-036 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/natural-deduction/proving-things-quant.tex#L38)

## OLP-cd1fbe41143

**Reported** · mathematics

content/first-order-logic/natural-deduction/proving-things-quant.tex · line 69

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Since we can use any term we want to replace the universally quantified~$x$,
~~~~

**Correction or proposal**

~~~~text
Replace 'any term' with 'any closed term'.
~~~~

**Evidence**

~~~~text
Says 'any term' for $\Elim{\lforall}$ instead of 'any closed term'. (Natural deduction in this chapter operates on sentences, so $\Elim{\lforall}$ only permits closed terms.)
~~~~

**Scope**  
Review-time pull request reference other lines (#474)

**Attribution**  
es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 188 · ES-FORM-04-11, F8-MR-EN-025, TR-CARRIED-ES-FORM-04-11 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/natural-deduction/proving-things-quant.tex#L69)

## OLP-6e0ef6dd61c

**Reported** · notation

content/first-order-logic/natural-deduction/proving-things-quant.tex · line 89

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Since the only rule we applied that is subject to the eigenvariable condition was \Elim{\exists}, and the eigenvariable~$a$ does not occur in any assumptions it depends on, this is a correct !!{derivation}.
~~~~

**Correction or proposal**

~~~~text
Replace \Elim{\exists} with \Elim{\lexists}.
~~~~

**Evidence**

~~~~text
Line 91 uses raw TeX \exists inside \Elim{\exists} instead of the configurable OpenLogic quantifier macro \lexists. (Every other existential-elimination reference in this file (lines 37, 45, 54, 62, 82, 114, 121, 133, 155, 174) uses \Elim{\lexists}; raw \exists ignores any custom redefinition of \lexists in open-logic-config.sty:133-148.)
~~~~

**Scope**  
Review-time pull request reference other lines (#474)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 189 · BN-SRC-037, TR-CARRIED-BN-SRC-037 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/natural-deduction/proving-things-quant.tex#L89)

## OLP-89deb7d6a47

**Reported** · wording

content/first-order-logic/natural-deduction/proving-things.tex · line 116

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
For the two missing parts of the !!{derivation}, we need !!{derivation}s of $!B$ from $\lnot !A$ and $!A$ in the middle, and from $!A$ and $!B$ on the left.
~~~~

**Correction or proposal**

~~~~text
Replace 'on the left' with 'on the right'.
~~~~

**Evidence**

~~~~text
Unmarked Bengali correction changed 'on the left' to 'on the right' (ডানের), because the subderivation with assumptions !A and !B is on the right side of the proof tree, not the left. (In the proof tree immediately above (lines 100-114), the leftmost branch is [\lnot !A \lor !B]^1, the middle branch has [\lnot !A]^2, [!A]^3, and the rightmost branch has [!B]^2, [!A]^4; line 149 itself says 'Let's now look at the rightmost branch.')
~~~~

**Scope**  
Review-time pull request reference yes (#474 L118)

**Attribution**  
bn, ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 191 · unmarked-nd-proving-things-1, F8-MR-EN-023 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/natural-deduction/proving-things.tex#L116)

## OLP-e4e46565e01

**Reported** · wording

content/first-order-logic/natural-deduction/proving-things.tex · line 65

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
We only care at the moment about the first occurrence of $\lif$ because it is the !!{main operator} of the !!{sentence} in the end-sequent,
~~~~

**Correction or proposal**

~~~~text
Replace 'in the end-sequent' with 'in the conclusion' (or 'of the conclusion').
~~~~

**Evidence**

~~~~text
Line 67 refers to 'the sentence in the end-sequent' inside the Natural Deduction chapter, where derivations end in a conclusion sentence rather than an end-sequent. (This file is content/first-order-logic/natural-deduction/proving-things.tex; natural deduction trees have sentences, not sequents. The wording is a stale copy-paste from sequent-calculus/proving-things.tex:62.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L67)

**Attribution**  
bn, ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 190 · BN-SRC-035, F8-MR-EN-022 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/natural-deduction/proving-things.tex#L65)

## OLP-f125ec63eed

**Reported** · notation

content/first-order-logic/natural-deduction/quantifier-rules.tex · line 100

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\RightLabel{\Elim{\lexists}}
~~~~

**Correction or proposal**

~~~~text
Use the discharge-labelled rule application proposed in PR #474.
~~~~

**Evidence**

~~~~text
The existential-elimination example lacks the discharge annotation for its temporary assumption.
~~~~

**Scope**  
Review-time pull request reference yes (#474 L100)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 195 · F8-MR-EN-021, TR-CARRIED-F8-MR-EN-021 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/natural-deduction/quantifier-rules.tex#L100)

## OLP-cdd715b363e

**Reported** · mathematics

content/first-order-logic/natural-deduction/quantifier-rules.tex · line 52

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Again, $t$ is a closed term, and $a$ is !!a{constant} which does not occur in the premise $\lexists[x][!A(x)]$, in the conclusion~$!C$, or any assumption which is !!{undischarged} in the !!{derivation}s ending with the two premises (other than the assumptions $!A(a)$). We call $a$ the \emph{eigenvariable} of the \Elim{\lexists} inference.
~~~~

**Correction or proposal**

~~~~text
State each rule’s own conclusion, premise and undischarged-assumption restriction; PR #474 addresses the combined-condition sentence, while the other qualifications require source review.
~~~~

**Evidence**

~~~~text
The prose combines different quantifier-rule freshness restrictions and does not delimit the discharged assumption in the existential exception.
~~~~

**Scope**  
Review-time pull request reference other lines (#474)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 192 · F8-MR-EN-020, TR-CARRIED-F8-MR-EN-020 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/natural-deduction/quantifier-rules.tex#L52)

## OLP-0fd18cdacb5

**Reported** · mathematics

content/first-order-logic/natural-deduction/quantifier-rules.tex · line 57

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The condition that an eigenvariable neither occur in the premises nor in any assumption that is !!{undischarged} in the !!{derivation}s leading to the premises for the \Intro{\lforall} or \Elim{\lexists} inference is called the \emph{eigenvariable condition}.
~~~~

**Correction or proposal**

~~~~text
Restate the rule-specific restrictions accurately: in \Intro{\lforall}, a does not occur in the conclusion \lforall[x][!A(x)] or any undischarged assumption; in \Elim{\lexists}, a does not occur in \lexists[x][!A(x)], !C, or any undischarged assumption other than !A(a).
~~~~

**Evidence**

~~~~text
The summary sentence says the eigenvariable must not occur in the premises nor in any undischarged assumption leading to the premises, contradicting both rules: in \Intro{\lforall} the eigenvariable a occurs in the premise !A(a), and in \Elim{\lexists} it occurs in the discharged assumption !A(a) which is undischarged in the subderivation leading to the right premise !C. (Lines 28-31 correctly forbid a from the conclusion \lforall[x][!A(x)] (not the premise !A(a), which contains a), and lines 52-55 correctly forbid a from \lexists[x][!A(x)], !C, and undischarged assumptions other than !A(a); line 58 contradicts both definitions.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L58)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 193 · BN-SRC-034, ES-FORM-04-12, TR-CARRIED-BN-SRC-034 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/natural-deduction/quantifier-rules.tex#L57)

## OLP-d2863e21e4a

**Reported** · mathematics

content/first-order-logic/natural-deduction/quantifier-rules.tex · line 86

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
In \Intro{\lexists} and \Elim{\lforall} there are no restrictions, and the term~$t$ can be anything, so we do not have to worry about any conditions.
~~~~

**Correction or proposal**

~~~~text
Clarify that there is no eigenvariable condition and $t$ can be any closed term.
~~~~

**Evidence**

~~~~text
States there are no restrictions and $t$ can be anything, conflicting with the closed-term requirement in the rule definitions above. (Both $\Intro{\lexists}$ and $\Elim{\lforall}$ require $t$ to be a closed term, as stated earlier in the same section.)
~~~~

**Scope**  
Review-time pull request reference other lines (#474)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 194 · ES-FORM-04-13, TR-CARRIED-ES-FORM-04-13 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/natural-deduction/quantifier-rules.tex#L86)

## OLP-e1b6a468c8b

**Reported** · wording

content/first-order-logic/natural-deduction/rules-and-proofs.tex · line 32

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
where the topmost !!{sentence}s are assumptions, and if !!a{sentence} stands below one, two, or three other sequents, it must follow correctly by a rule of inference.
~~~~

**Correction or proposal**

~~~~text
Replace 'other sequents' with 'other !!{sentence}s'.
~~~~

**Evidence**

~~~~text
Line 33 calls the upper nodes of a natural-deduction tree 'other sequents' instead of 'other !!{sentence}s'. (This is natural deduction, whose trees consist of sentences (lines 31-32: 'trees of !!{sentence}s', line 34: 'The !!{sentence}s at the top of the inference'); 'other sequents' is a copy-paste slip from sequent-calculus/rules-and-proofs.tex:64.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L32)

**Attribution**  
bn, es, ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 196 · BN-SRC-033, ES-FORM-04-14, F8-MR-EN-019 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/natural-deduction/rules-and-proofs.tex#L32)

## OLP-be337cd944b

**Reported** · mathematics

content/first-order-logic/natural-deduction/soundness-identity.tex · line 23

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Suppose the last inference in !!a{derivation} is \Elim{\eq}, i.e., the !!{derivation} has the following form: \begin{prooftree} \AxiomC{$\Gamma_1$} \RightLabel{$\delta_1$} \DeduceC{$\eq[t_1][t_2]$} \AxiomC{$\Gamma_2$} \RightLabel{$\delta_2$} \DeduceC{$!A(t_1)$} \RightLabel{\Elim{\eq}} \BinaryInfC{$!A(t_2)$} \end{prooftree} The premises $\eq[t_1][t_2]$ and $!A(t_1)$ are !!{derive}d from !!{undischarged} assumptions~$\Gamma_1$ and $\Gamma_2$, respectively. We want to show that $!A(t_2)$ follows from $\Gamma_1 \cup \Gamma_2$. Consider !!a{structure}~$\Struct{M}$ with $\Sat{M}{\Gamma_1 \cup \Gamma_2}$. By induction hypothesis, $\Sat{M}{!A(t_1)}$ and $\Sat{M}{\eq[t_1][t_2]}$. Therefore, $\Value{t_1}{M} = \Value{t_2}{M}$. Let $s$ be any variable assignment, and $m = \Value{t_1}{M} = \Value{t_2}{M}$. By \olref[fol][syn][ext]{prop:ext-formulas}, $\Sat{M}{!A(t_1)}[s]$ iff $\Sat{M}{!A(x)}[\Subst{s}{m}{x}]$ iff $\Sat{M}{!A(t_2)}[s]$. Since $\Sat{M}{!A(t_1)}$, we have $\Sat{M}{!A(t_2)}$. \end{proof}
~~~~

**Correction or proposal**

~~~~text
Acknowledge the two variants of \Elim{\eq} and note that the reverse direction (!A(t_2) to !A(t_1)) follows identically by swapping t_1 and t_2.
~~~~

**Evidence**

~~~~text
The soundness proof treats only the first \Elim{\eq} rule (inferring !A(t_2) from \eq[t_1][t_2] and !A(t_1)), asserting 'i.e., the derivation has the following form' and omitting the symmetric second \Elim{\eq} rule (inferring !A(t_1) from \eq[t_1][t_2] and !A(t_2)). (natural-deduction/identity.tex:21-33 defines two distinct \Elim{\eq} rules (t_1 -> t_2 and t_2 -> t_1). Unlike natural-deduction/soundness.tex:86-128 (which notes both variants for \Elim{\land} and \Intro{\lor}), soundness-identity.tex ignores the second rule.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L44)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 197 · BN-SRC-041, TR-CARRIED-BN-SRC-041 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/natural-deduction/soundness-identity.tex#L23)

## OLP-939b2e6d2e0

**Reported** · mathematics

content/first-order-logic/natural-deduction/soundness-identity.tex · line 43

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Since $\Sat{M}{!A(t_1)}$, we have $\Sat{M}{!A(t_2)}$. \end{proof}
~~~~

**Correction or proposal**

~~~~text
Add note that the symmetric form of =Elim follows by swapping t_1 and t_2.
~~~~

**Evidence**

~~~~text
Proof of soundness for =Elim treats only the t_1 -> t_2 direction and omits the symmetric t_2 -> t_1 form of the rule. (Natural deduction has two symmetric =Elim rules; the proof only displays one.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L44)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 198 · ES-RES-011, TR-CARRIED-ES-RES-011 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/natural-deduction/soundness-identity.tex#L43)

## OLP-fc8f0ff3bf3

**Reported** · mathematics

content/first-order-logic/natural-deduction/soundness.tex · line 186

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
show that $\Sat{M}{\lforall[x][!A(x)]}$. Since $\lforall[x][!A(x)]$   is !!a{sentence}, this means we have to show that for every variable   assignment~$s$, $\Sat{M}{!A(x)}[s]$   (\olref[syn][ass]{prop:sat-quant}). Since $\Gamma$ consists entirely   of sentences, $\Sat{M}{!B}[s]$ for all $!B \in \Gamma$ by
~~~~

**Correction or proposal**

~~~~text
Review the supporting reference in English and retain an explicit assignment-satisfaction justification there.
~~~~

**Evidence**

~~~~text
The proof’s cited quantifier proposition and the stated assignment-satisfaction inference require their exact hypotheses to be aligned; the local edition changed that reference.
~~~~

**Scope**  
Review-time pull request reference yes (#474 L191)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 200 · F8-MR-EN-028, TR-CARRIED-F8-MR-EN-028 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/natural-deduction/soundness.tex#L186)

## OLP-29a7c15a769

**Reported** · notation

content/first-order-logic/natural-deduction/soundness.tex · line 207

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item The last inference is \Elim{\forall}: Exercise.
~~~~

**Correction or proposal**

~~~~text
Replace \Elim{\forall} with \Elim{\lforall}.
~~~~

**Evidence**

~~~~text
Line 207 uses raw TeX \forall inside \Elim{\forall} instead of the configurable OpenLogic quantifier macro \lforall. (Lines 175, 205, 275 and quantifier-rules.tex all use \lforall/\lexists; raw \forall fails to follow custom definitions of \lforall in open-logic-config.sty:152-159.)
~~~~

**Scope**  
Review-time pull request reference other lines (#474)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 201 · BN-SRC-040, TR-CARRIED-BN-SRC-040 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/natural-deduction/soundness.tex#L207)

## OLP-bb15108b289

**Reported** · wording

content/first-order-logic/natural-deduction/soundness.tex · line 211

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Now let's consider the possible inferences with several premises: \Elim{\lor}, \Intro{\land}, \iftag{FOL}{\Elim{\lif}, and \Elim{\lexists}}{and \Elim{\lif}}.
~~~~

**Correction or proposal**

~~~~text
Include \Elim{\lnot} in the introductory list of multi-premise inferences.
~~~~

**Evidence**

~~~~text
Unmarked Bengali correction added \Elim{\lnot} to the introductory list of multi-premise inferences, because English omits \Elim{\lnot} here even though \Elim{\lnot} is a two-premise rule treated as item 4 right below. (In natural-deduction/propositional-rules.tex:89-93, \Elim{\lnot} takes two premises (\lnot !A and !A), and item 4 of the immediately following enumerate (soundness.tex:273) explicitly lists 'The last inference is \Elim{\lnot}: Exercise.')
~~~~

**Scope**  
Review-time pull request reference yes (#474 L212)

**Attribution**  
bn, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 202 · unmarked-nd-soundness-1, F8-MR-EN-029, TR-CARRIED-unmarked-nd-soundness-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/natural-deduction/soundness.tex#L211)

## OLP-a12379336ed

**Reported** · notation

content/first-order-logic/natural-deduction/soundness.tex · line 97

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Consider !!a{structure}~\iftag{FOL}{$\Struct{M}$}{$\pAssign{v}$}.
~~~~

**Correction or proposal**

~~~~text
Move !!a{structure} inside \iftag{FOL}: \iftag{FOL}{!!a{structure}~$\Struct{M}$}{!!a{valuation}~$\pAssign{v}$}.
~~~~

**Evidence**

~~~~text
In the \Elim{\land} case (line 98), !!a{structure}~ sits outside \iftag{FOL}, so in the propositional logic (notFOL) build it wrongly says 'Consider a structure \pAssign{v}' instead of 'a valuation \pAssign{v}'. (Every other case in the exact same proof (lines 48, 76, 121, 142, 146, 234, 260, 306, 309) uses \iftag{FOL}{!!a{structure}~$\Struct{M}$}{!!a{valuation}~$\pAssign{v}$}; line 98 accidentally placed !!a{structure} outside the conditional.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L98)

**Attribution**  
bn, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 199 · BN-SRC-039, F8-MR-EN-027, TR-CARRIED-BN-SRC-039 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/natural-deduction/soundness.tex#L97)

## OLP-83256e896d4

**Reported** · mathematics

content/first-order-logic/proof-systems/axiomatic-deduction.tex · line 45

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The $\Proves$ relation based on axiomatic !!{derivation}s is defined as follows: $\Gamma \Proves !A$ iff there is !!a{derivation} with the !!{sentence}~$!A$ as its last formula (and $\Gamma$ is taken as the set of !!{sentence}s in that !!{derivation} which are justified by~(2) above).  $!A$
~~~~

**Correction or proposal**

~~~~text
Use containment of the assumptions actually used, as proposed in PR #474.
~~~~

**Evidence**

~~~~text
The introductory derivability clause identifies the premise set with exactly the assumptions used in the finite derivation, whereas later premise-set usage permits unused members.
~~~~

**Scope**  
Review-time pull request reference yes (#474 L48)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 203 · F8-MR-EN-007, TR-CARRIED-F8-MR-EN-007 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/proof-systems/axiomatic-deduction.tex#L45)

## OLP-e0ddca8b976

**Reported** · notation

content/first-order-logic/proof-systems/sequent-calculus.tex · line 19

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
!A_1, \dots, !A_m \Sequent !B_1, \dots, !B_m,
~~~~

**Correction or proposal**

~~~~text
Replace the right-hand final index m with n: !A_1, \dots, !A_m \Sequent !B_1, \dots, !B_n.
~~~~

**Evidence**

~~~~text
The displayed general sequent reuses the same index m on both the antecedent and succedent, falsely restricting both sides to equal length. (The next sentence states 'Either sequence may be empty' (independent lengths), and sequent-calculus/rules-and-proofs.tex:31-32 writes \Gamma = \tuple{!A_1, \dots, !A_m} and \Delta = \tuple{!B_1, \dots, !B_n}.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L19)

**Attribution**  
bn, es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 204 · BN-SRC-021, ES-FORM-04-15, F8-MR-EN-004, TR-CARRIED-BN-SRC-021 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/proof-systems/sequent-calculus.tex#L19)

## OLP-21f4e446ae4

**Reported** · notation

content/first-order-logic/proof-systems/tableaux.tex · line 37

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
and the rule $\TRule{\False}{!A \land !B}$ allows a branch to be split by adding $\sFmla{\False}{!A}$ and $\sFmla{\False}{!B}$ side-by-side.
~~~~

**Correction or proposal**

~~~~text
Replace $\TRule{\False}{!A \land !B}$ with $\TRule{\False}{\land}$.
~~~~

**Evidence**

~~~~text
Passes the full formula !A \land !B as the second argument of \TRule{\False}{...} instead of the connective \land alone. (In open-logic-config.sty:293-298, \TRule{Sign}{Op} takes the operator Op, matching $\TRule{\True}{\land}$ three lines earlier (line 34) and tableaux/propositional-rules.tex:40 (\TRule{\False}{\land}).)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L38)

**Attribution**  
bn, es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 205 · BN-SRC-022, ES-FORM-04-16, F8-MR-EN-005, TR-CARRIED-BN-SRC-022 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/proof-systems/tableaux.tex#L37)

## OLP-37401bdc014

**Reported** · notation

content/first-order-logic/proof-systems/tableaux.tex · line 57

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
[\sFmla{\True}{\formula{A}}, just = {\TRule{\True}{\lif}[2]} [\sFmla{\True}{\formula{B}}, just = {\TRule{\True}{\lif}[2]}, close] ]
~~~~

**Correction or proposal**

~~~~text
Replace both occurrences of {\TRule{\True}{\lif}[2]} with {\TRule{\True}{\land}[2]}.
~~~~

**Evidence**

~~~~text
Both lines descending from line 2 (\sFmla{\True}{\formula{A} \land \formula{B}}) are mislabeled \TRule{\True}{\lif}[2] (true conditional) instead of \TRule{\True}{\land}[2] (true conjunction). (Line 2 of the example tableau is \sFmla{\True}{\formula{A} \land \formula{B}} (a conjunction, not a conditional), and lines 4-5 extend the branch linearly with \sFmla{\True}{\formula{A}} and \sFmla{\True}{\formula{B}}, which is the \TRule{\True}{\land} rule (tableaux/propositional-rules.tex:32-36), whereas \TRule{\True}{\lif} splits branches.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L57)

**Attribution**  
bn, es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 206 · BN-SRC-023, ES-FORM-04-17, F8-MR-EN-006, TR-CARRIED-BN-SRC-023 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/proof-systems/tableaux.tex#L57)

## OLP-011f8e0f98a

**Reported** · wording

content/first-order-logic/sequent-calculus/proof-theoretic-notions.tex · line 8

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{editorial} This section collects the definitions of the provability relation and consistency for natural deduction. \end{editorial}
~~~~

**Correction or proposal**

~~~~text
Replace 'for natural deduction' with 'for the sequent calculus'.
~~~~

**Evidence**

~~~~text
The opening editorial note says 'for natural deduction' inside the sequent-calculus chapter. (This file is content/first-order-logic/sequent-calculus/proof-theoretic-notions.tex and every definition and proof in it uses \Log{LK} sequents; 'for natural deduction' is a copy-paste slip from natural-deduction/proof-theoretic-notions.tex.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L11)

**Attribution**  
bn, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 207 · BN-SRC-027, F8-MR-EN-011, TR-CARRIED-BN-SRC-027 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/sequent-calculus/proof-theoretic-notions.tex#L8)
