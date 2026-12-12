# Open Logic Project · Many valued logic

Open Logic Project contributors

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

31 reported

## OLP-c71a44f4734

**Reported** · mathematics

content/many-valued-logic/infinite-valued-logics/goedel.tex · line 99

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
In fact, the converse holds as well.
~~~~

**Correction or proposal**

~~~~text
Restrict the converse to finite $\Gamma$ (e.g., 'In fact, for finite $\Gamma$, the converse holds as well.').
~~~~

**Evidence**

~~~~text
Asserts the converse of prop:god-infty-m (if $\Gamma \Entails[\LogGod[m]] !B$ for all $m \ge 2$, then $\Gamma \Entails[\LogGod[\infty]] !B$) without restricting $\Gamma$ to be finite, which fails for infinite premise sets. (Take $\Gamma = \{p_n \lif q, ((p_{n+1} \lif p_n) \lif p_n) : n \ge 1\}$ and $!B = q$. In any finite $V_m$, satisfying $\Gamma$ with $v(q) < 1$ forces $v(p_1) < v(p_2) < \dots \le v(q) < 1$, impossible in finite $V_m$, so $\Gamma \Entails[\LogGod[m]] q$ for all $m \ge 2$; yet in $V_\infty$, $v(q) = 1/2$ and $v(p_n) = n/(2(n+1))$ satisfy $\Gamma$ while $v(q) \ne 1$.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L99)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 540 · BN-SRC-328, ES-FORM-09-35 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/many-valued-logic/infinite-valued-logics/goedel.tex#L99)

## OLP-a85b898dd69

**Reported** · mathematics

content/many-valued-logic/infinite-valued-logics/introduction.tex · line 18

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
V_\infty & = \Setabs{\frac{n}{m}}{n,m \in \Nat \text{ and } n\le m}.
~~~~

**Correction or proposal**

~~~~text
Add the condition $m > 0$ (or $0 < m$, or $m \in \Nat^+$) in the definition of $V_\infty$.
~~~~

**Evidence**

~~~~text
The set-builder definition of $V_\infty$ allows $m = 0$ (since $0 \in \Nat$ in OLP), producing the undefined fraction $0/0$. (In OLP $0 \in \Nat$ (used immediately below in $V_m$ to obtain $0 \in V_5$), so $n = m = 0$ satisfies $n, m \in \Nat$ and $n \le m$, yielding division by zero.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L18)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 541 · BN-SRC-324, ES-FORM-09-36, TR-CARRIED-BN-SRC-324 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/many-valued-logic/infinite-valued-logics/introduction.tex#L18)

## OLP-a4e155a4132

**Reported** · mathematics

content/many-valued-logic/infinite-valued-logics/introduction.tex · line 21

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
V_m & = \Setabs{\frac{n}{m-1}}{n \in \Nat \text{ and } n\le m}
~~~~

**Correction or proposal**

~~~~text
Change $n \le m$ to $n \le m-1$ (or $n < m$).
~~~~

**Evidence**

~~~~text
The upper bound $n \le m$ in the definition of $V_m$ is off by one, giving $m+1$ values including $m/(m-1) > 1$ instead of $m$ values in $[0,1]$. (With $m = 5$ and $0 \in \Nat$, $n \le 5$ gives $V_5 = \{0, 1/4, 1/2, 3/4, 1, 5/4\}$ (6 values, with $5/4 \notin [0,1]$), directly contradicting the next line $V_5 = \{0, 1/4, 1/2, 3/4, 1\}$.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L20)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 542 · BN-SRC-325, BN-SRC-684, TR-CARRIED-BN-SRC-325 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/many-valued-logic/infinite-valued-logics/introduction.tex#L21)

## OLP-51661e98f37

**Reported** · mathematics

content/many-valued-logic/infinite-valued-logics/lukasiewicz.tex · line 21

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item The standard propositional language $\Lang L_0$ with $\lnot$, $\land$, $\lor$, $\lif$.
~~~~

**Correction or proposal**

~~~~text
Either omit calling the 4-connective language $\Lang L_0$, or include $\lfalse$ with $\tf{\lfalse} = 0$ (as goedel.tex L21, L26 does).
~~~~

**Evidence**

~~~~text
Unmarked Bengali edit restricted item 1 to the constant-free fragment of $\Lang L_0$, because connectives.tex defines $\Lang L_0$ as containing the $0$-place constant $\lfalse$, whereas this matrix lists only $\lnot, \land, \lor, \lif$ and defines no truth function for $\lfalse$. (connectives.tex (L56-62) defines $\Lang L_0$ with 5 connectives $\lfalse, \lnot, \land, \lor, \lif$, yet infinite-valued-logics/lukasiewicz.tex lists only 4 connectives while still naming it $\Lang L_0$ and gives no $\tf{\lfalse}$.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L21)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 543 · unmarked-inf-lukasiewicz-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/many-valued-logic/infinite-valued-logics/lukasiewicz.tex#L21)

## OLP-074e11eb00a

**Reported** · mathematics

content/many-valued-logic/infinite-valued-logics/lukasiewicz.tex · line 96

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
In fact, the converse holds as well.
~~~~

**Correction or proposal**

~~~~text
Restrict the converse to finite premise sets $\Gamma$ (e.g., 'In fact, for finite $\Gamma$, the converse holds as well.').
~~~~

**Evidence**

~~~~text
Asserts the converse of prop:luk-infty-m (if $\Gamma \Entails[\LogLuk[m]] !B$ for all $m \ge 2$, then $\Gamma \Entails[\LogLuk[\infty]] !B$) without restricting $\Gamma$ to be finite, which fails for infinite $\Gamma$. (Let $p \oplus q := \lnot p \lif q$ (so $\tf{\oplus}(x,y) = \min(1, x+y)$) and $D_n$ be the $(n-1)$-fold $\oplus$-sum of $p_n$ for $n \ge 2$. In $\Gamma = \{(D_n \lif \lnot p_n) \land (\lnot p_n \lif D_n) : n \ge 2\}$, designating all premises forces $v(p_n) = 1/n$. Since $0 < 1/m < 1/(m-1)$, $1/m \notin V_m$, so $\Gamma$ is unsatisfiable in every $V_m$ and $\Gamma \Entails[\LogLuk[m]] q$; yet $v(p_n) = 1/n, v(q) = 0$ in $V_\infty$ refutes $\Gamma \Entails[\LogLuk[\infty]] q$.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L96)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 544 · BN-SRC-327, ES-FORM-09-38 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/many-valued-logic/infinite-valued-logics/lukasiewicz.tex#L96)

## OLP-04b8e20effa

**Reported** · notation

content/many-valued-logic/sequent-calculus/introduction.tex · line 17

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{align*} !A_1, \dots, !A_n & \Sequent !B_1, \dots, !B_n \intertext{can be interpreted as the !!{formula}} (!A_1 \land \cdots \land !A_m) & \lif (!B_1 \lor \cdots \lor !B_n) \end{align*}
~~~~

**Correction or proposal**

~~~~text
Replace `!A_n` with `!A_m` in the antecedent of the displayed sequent.
~~~~

**Evidence**

~~~~text
Spanish changed the first line's antecedent index from $!A_n$ to $!A_m$ to match the conjunction $!A_1 \land \cdots \land !A_m$ on the second line. (The antecedent ends with `!A_n` while the corresponding conjunction two lines below ends with `!A_m`.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L22)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 545 · ES-FORM-10-01, TR-CARRIED-ES-FORM-10-01 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/many-valued-logic/sequent-calculus/introduction.tex#L17)

## OLP-2c4de54da89

**Reported** · notation

content/many-valued-logic/sequent-calculus/introduction.tex · line 21

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
!A_1, \dots, !A_n & \Sequent !B_1, \dots, !B_n \intertext{can be interpreted as the !!{formula}} (!A_1 \land \cdots \land !A_m) & \lif (!B_1 \lor \cdots \lor !B_n)
~~~~

**Correction or proposal**

~~~~text
Change $!A_n$ to $!A_m$ on L22 so the antecedent has length $m$ and the succedent has length $n$, matching L24.
~~~~

**Evidence**

~~~~text
The sequent display uses terminal index $n$ on the left ($!A_n$), contradicting $!A_m$ in the interpreting formula on the next line. (L22 writes $!A_1, \dots, !A_n \Sequent !B_1, \dots, !B_n$ while L24 immediately interprets it as $(!A_1 \land \cdots \land !A_m) \lif (!B_1 \lor \cdots \lor !B_n)$; the antecedent upper index mismatches.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L22)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 546 · BN-SRC-329, TR-CARRIED-BN-SRC-329 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/many-valued-logic/sequent-calculus/introduction.tex#L21)

## OLP-dbde64293f7

**Reported** · notation

content/many-valued-logic/sequent-calculus/introduction.tex · line 31

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
because either $\pValue v(!A) = \True$ or $\pValue(!A) = \False$.
~~~~

**Correction or proposal**

~~~~text
Change $\pValue(!A) = \False$ to $\pValue{v}(!A) = \False$ (or $\pValue v(!A) = \False$).
~~~~

**Evidence**

~~~~text
Omits the mandatory valuation argument $v$ in $\pValue(!A) = \False$, causing \pValue{m d() o} to consume '(' as its mandatory argument. (In open-logic-config.sty (L450-454), \pValue{m d() o} takes a mandatory first argument for the valuation; \pValue(!A) parses '(' as #1 and typesets an overlined fraktur '(' before '!A)', dropping $v$.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L31)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 547 · BN-SRC-330, ES-FORM-10-02, TR-CARRIED-BN-SRC-330 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/many-valued-logic/sequent-calculus/introduction.tex#L31)

## OLP-15f32262545

**Reported** · notation

content/many-valued-logic/sequent-calculus/rules-and-proofs.tex · line 18

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\[ \Gamma_1 \nSequent \dots \nSequent \Gamma_n \] where each $\Gamma_1$ is a finite (possibly empty) sequences of !!{sentence}s of the language~$\Lang L$.
~~~~

**Correction or proposal**

~~~~text
Change `each $\Gamma_1$ is a finite (possibly empty) sequences` to `each $\Gamma_i$ is a finite (possibly empty) sequence`.
~~~~

**Evidence**

~~~~text
Spanish replaced `$\Gamma_1$` with `$\Gamma_i$` in `where each $\Gamma_1$ is a finite (possibly empty) sequences`. (Quantifying over each component of $\Gamma_1 \nSequent \dots \nSequent \Gamma_n$ requires a generic index `$\Gamma_i$`, not the fixed index `$\Gamma_1$`.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L21)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 548 · ES-FORM-10-03 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/many-valued-logic/sequent-calculus/rules-and-proofs.tex#L18)

## OLP-3b7c3828dac

**Reported** · notation

content/many-valued-logic/sequent-calculus/rules-and-proofs.tex · line 21

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
where each $\Gamma_1$ is a finite (possibly empty) sequences of !!{sentence}s of the language~$\Lang L$.
~~~~

**Correction or proposal**

~~~~text
Replace 'each $\Gamma_1$ is a finite (possibly empty) sequences' with 'each $\Gamma_i$ is a finite (possibly empty) sequence'.
~~~~

**Evidence**

~~~~text
Writes 'each $\Gamma_1$' instead of a generic index $\Gamma_i$ for the positions of $\Gamma_1 \nSequent \dots \nSequent \Gamma_n$ (also has singular/plural typo 'a ... sequences'). (L19 displays $\Gamma_1 \nSequent \dots \nSequent \Gamma_n$; quantifying 'each $\Gamma_1$' fixes the index at 1 instead of ranging over $i \in \{1, \dots, n\}$.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L21)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 549 · BN-SRC-331 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/many-valued-logic/sequent-calculus/rules-and-proofs.tex#L21)

## OLP-69760bb8027

**Reported** · mathematics

content/many-valued-logic/sequent-calculus/rules-and-proofs.tex · line 40

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
and if a sequent stands below one or more other sequents, it must follow correctly by a rule of inference for the connectives of~$\Log{L}$.
~~~~

**Correction or proposal**

~~~~text
Broaden 'by a rule of inference for the connectives of $\Log{L}$' to 'by a rule of inference (logical or structural) of $\Log{L}$'.
~~~~

**Evidence**

~~~~text
Unmarked Bengali edit replaced 'a rule of inference for the connectives of $\Log{L}$' with 'a logical or structural rule of inference of $\Log{L}$', because sequent derivations also use structural rules (weakening, contraction, exchange, cut). (The immediately following section structural-rules.tex defines weakening, contraction, exchange, and cut as rules of the $n$-sided sequent calculus; without structural rules (e.g., weakening), even simple derivability sequents $\Gamma \nSequent \Gamma \nSequent !A$ with extra premises cannot be derived from initial sequents $!A \nSequent !A \nSequent !A$.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L41)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 550 · unmarked-rules-and-proofs-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/many-valued-logic/sequent-calculus/rules-and-proofs.tex#L40)

## OLP-df23a3a09b8

**Reported** · mathematics

content/many-valued-logic/sequent-calculus/rules-and-proofs.tex · line 46

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
if there is !!a{derivation} of the $n$-sequent containing $!A$ in each position corresponding to a designated truth value of~$\Log{L}$.
~~~~

**Correction or proposal**

~~~~text
Specify that the $n$-sequent has $!A$ in each designated position and is empty in all other (undesignated) positions.
~~~~

**Evidence**

~~~~text
The definition of theorem does not require undesignated positions of the $n$-sequent to be empty; without that requirement, every sentence $!A$ would be a theorem via the initial sequent $!A \nSequent \dots \nSequent !A$. (The note also briefly flagged $\Gamma$ being a finite sequence in the final example.) (By L27, $!A \nSequent \dots \nSequent !A$ is an initial sequent for every sentence $!A$, and it contains $!A$ in every designated position; only by requiring undesignated positions to be empty (matching derivability on L58-60 with $\Gamma = \emptyset$) does the definition capture theorems.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L48)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 551 · BN-SRC-685, ES-FORM-10-04 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/many-valued-logic/sequent-calculus/rules-and-proofs.tex#L46)

## OLP-f748efb327f

**Reported** · mathematics

content/many-valued-logic/sequent-calculus/rules-and-proofs.tex · line 67

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Since only $\True$ is designated, $\Gamma \Proves[\LogLuk[3]] !A$ iff the sequent $\Gamma \nSequent \Gamma \nSequent !A$ has !!a{derivation}.
~~~~

**Correction or proposal**

~~~~text
Clarify that `$\Gamma$` is a finite sequence (or finite set written as a sequence) when forming the sequent `$\Gamma \nSequent \Gamma \nSequent !A$`.
~~~~

**Evidence**

~~~~text
Spanish prefixed the condition that `$\Gamma$` is finite and written as a sequence before placing `$\Gamma$` inside a sequent. (In the preceding definition, `$\Proves$` takes an arbitrary set `$\Gamma$` while sequent positions contain only finite sequences.)
~~~~

**Scope**  
Review-time pull request reference other lines (#481)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 552 · ES-FORM-10-05 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/many-valued-logic/sequent-calculus/rules-and-proofs.tex#L67)

## OLP-6e144bea1f1

**Reported** · mathematics

content/many-valued-logic/syntax-and-semantics/connectives.tex · line 27

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\iftag{defNot,defOr,defAnd,defIf,defIff,defTrue,defFalse,defEx,defAll}{%
~~~~

**Correction or proposal**

~~~~text
Remove defEx,defAll from the propositional connective \iftag list.
~~~~

**Evidence**

~~~~text
Propositional connective guard includes unused quantifier tags defEx,defAll.
~~~~

**Scope**  
Review-time pull request reference yes (#481 L27)

**Attribution**  
tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 553 · GEMINI-TR-EF-018 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/many-valued-logic/syntax-and-semantics/connectives.tex#L27)

## OLP-ae9dbc9d33d

**Reported** · mathematics

content/many-valued-logic/syntax-and-semantics/sublogics.tex · line 19

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Suppose that a many-valued logic~$\Log L$ contains the connectives $\lnot$, $\land$, $\lor$, $\lif$ in its language, $\True, \False \in V$, and its truth functions satisfy: \begin{enumerate} \item\ollabel{prop:not} $\tf{\lnot}[\Log L](x) = \tf{\lnot}[\LogCL](x)$ if $x = \True$ or $x = \False$; \item\ollabel{prop:land} $\tf{\land}[\Log L](x,y) = \tf{\land}[\LogCL](x,y)$, \item\ollabel{prop:lor} $\tf{\lor}[\Log L](x,y) = \tf{\lor}[\LogCL](x,y)$, \item\ollabel{prop:lif} $\tf{\lif}[\Log L](x,y) = \tf{\lif}[\LogCL](x,y)$, if $x, y \in \{\True, \False\}$. \end{enumerate} Then, for any valuation $\pAssign v$ into~$V$ such that $\pAssign v(p) \in \{\True,\False\}$, $\pValue v[\Log L](!A) = \pValue v[\LogCL](!A)$.
~~~~

**Correction or proposal**

~~~~text
Restrict $!A$ in prop:mvl-cl (and $\Gamma, !B$ / tautologies in the corollary) to formulas built from propositional variables using only $\lnot, \land, \lor, \lif$ (or require that the language of $\Log L$ has only those connectives).
~~~~

**Evidence**

~~~~text
Hypothesizes only that $\Log L$ 'contains' $\lnot, \land, \lor, \lif$, yet states the proposition and corollary for arbitrary formulas $!A$ (and $\Gamma, !B$) without restricting them to formulas built using only those four connectives. (If $\Log L$ includes an extra connective (e.g., $+$ in $\LogHal$ or a constant $\star$ with $\tf{\star} = \Undef$), $\pValue v[\LogCL](!A)$ is undefined for formulas containing it, and the induction proof on L43-67 covers only atomic $p$ and $\lnot, \land, \lor, \lif$.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L37)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 554 · BN-SRC-316 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/many-valued-logic/syntax-and-semantics/sublogics.tex#L19)

## OLP-2a4929e0167

**Reported** · mathematics

content/many-valued-logic/syntax-and-semantics/sublogics.tex · line 36

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Then, for any valuation $\pAssign v$ into~$V$ such that $\pAssign v(p) \in \{\True,\False\}$, $\pValue v[\Log L](!A) = \pValue v[\LogCL](!A)$.
~~~~

**Correction or proposal**

~~~~text
Quantify 'for every propositional variable $p$' and restrict $!A$ to formulas built using the four connectives $\lnot, \land, \lor, \lif$.
~~~~

**Evidence**

~~~~text
ERRATA_APPLIED record noting that $p$ is unbound in '$\pAssign v(p) \in \{\True,\False\}$' (missing 'for every propositional variable $p$') and that extra connectives in $\Log L$ break the conclusion. (Checked upstream sublogics.tex at a699128f (L36-38): $p$ is still unbound (contrast three-valued-logics/lukasiewicz.tex L132 'for all $p$ in $!A$') and no restriction excludes extra connectives or constants.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L37)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 555 · EFR-152, FR-B-084 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/many-valued-logic/syntax-and-semantics/sublogics.tex#L36)

## OLP-6beb82a39c0

**Reported** · mathematics

content/many-valued-logic/syntax-and-semantics/sublogics.tex · line 70

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If a many-valued logic satisfies the conditions of \olref{prop:mvl-cl}, $\True \in V^+$ and $\False \notin V^+$, then ${\Entails[\Log L]} \subseteq {\Entails[\LogCL]}$, i.e., if $\Gamma \Entails[\Log L] !B$ then $\Gamma \Entails[\LogCL] !B$.
~~~~

**Correction or proposal**

~~~~text
Restrict the corollary's formulas (`$\Gamma$` and `$!B$`) to those built solely from `$\lnot, \land, \lor, \lif$`.
~~~~

**Evidence**

~~~~text
Spanish restricted the corollary to formulas built only from the four classical connectives. (If `$\Log L$` includes extra connectives (e.g., `$+$` in Hallden's logic), `$\Gamma \Entails[\LogCL] !B$` is undefined on formulas containing them.)
~~~~

**Scope**  
Review-time pull request reference other lines (#481)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 556 · ES-FORM-10-06 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/many-valued-logic/syntax-and-semantics/sublogics.tex#L70)

## OLP-d25cff2e1ec

**Reported** · notation

content/many-valued-logic/syntax-and-semantics/sublogics.tex · line 86

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Since $\True \in V^+$ and $\False \notin V^+$ that means $\pAssign v \Entails[\Log L] \Gamma$ and $\pAssign v \Entails/[\Log L] !B$, i.e., $\Gamma \Entails/[\Log L] !B$.
~~~~

**Correction or proposal**

~~~~text
Replace $\pAssign v \Entails[\Log L] \Gamma$ and $\pAssign v \Entails/[\Log L] !B$ with $\pSat{v}{\Gamma}[\Log L]$ and $\pSat/{v}{!B}[\Log L]$.
~~~~

**Evidence**

~~~~text
Uses the semantic consequence macro \Entails with a valuation $\pAssign v$ on the left instead of the dedicated satisfaction macro \pSat. (valuations-sat.tex (L38-44) and open-logic-config.sty (L391-464) explicitly distinguish \pSat (satisfaction by a valuation) from \Entails (consequence between formulas); using \Entails with \pAssign v breaks semantic macro separation if a textbook customizes \Entails.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L86)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 557 · BN-SRC-315, EFR-153, FR-B-085 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/many-valued-logic/syntax-and-semantics/sublogics.tex#L86)

## OLP-b99cad524b0

**Reported** · mathematics

content/many-valued-logic/three-valued-logics/kleene.tex · line 185

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{prob} Can you define $\sim$ in Bochvar's logic in terms of $\lnot$ and~$+$, i.e., find !!a{formula} with only the !!{propositional variable}~$p$ and not involving $\sim$ which always takes the same truth value as~$\mathord{\sim}p$? Give a truth table to show you're right. \end{prob}
~~~~

**Correction or proposal**

~~~~text
Ask the reader to prove by induction that `$\sim$` is not definable from `$\lnot, +$` and the weak Kleene connectives.
~~~~

**Evidence**

~~~~text
Spanish rewrote the Bochvar problem to ask for an inductive proof of undefinability because `$\sim$` cannot be defined from `$\lnot, +$` and weak Kleene connectives. (Every unary formula built from `$\lnot, \land, \lor, \lif, +$` either evaluates to `$\Undef$` at `$p=\Undef$` or gives equal values at `$p=\True$` and `$p=\False$`, unlike `$\sim$`.)
~~~~

**Scope**  
Review-time pull request reference other lines (#481)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 559 · ES-FORM-10-08, TR-CARRIED-ES-FORM-10-08 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/many-valued-logic/three-valued-logics/kleene.tex#L185)

## OLP-6a93cd43aec

**Reported** · mathematics

content/many-valued-logic/three-valued-logics/kleene.tex · line 189

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Can you define $\sim$ in Bochvar's logic in terms of $\lnot$ and~$+$, i.e., find !!a{formula} with only the !!{propositional variable}~$p$ and not involving $\sim$ which always takes the same truth value as~$\mathord{\sim}p$? Give a truth table to show you're right.
~~~~

**Correction or proposal**

~~~~text
Either ask the student to prove $\sim$ cannot be defined from weak Kleene connectives and $+$, or invert the exercise to define $+$ in terms of $\lnot$ and $\sim$ (e.g., $+p := \mathord{\sim}p \land \mathord{\sim}\lnot p$ in strong Kleene, or note weak Kleene requires external connectives).
~~~~

**Evidence**

~~~~text
Unmarked Bengali edit appended 'If definability is not possible, explain why not', because $\sim$ is in fact NOT definable in Bochvar's logic (weak Kleene + $+$) without $\sim$, contrary to the prompt's presupposition ('Give a truth table to show you're right'). (By structural induction on any formula $F(p)$ built from $p, \lnot, \land_w, \lor_w, \lif_w, +$: (i) $F(\True), F(\False) \in \{\True,\False\}$, and (ii) if $F(\Undef) \ne \Undef$ then $F(\True) = F(\False)$ (holds vacuously for $p$; holds for $+B$ since $+(\True)=+(\False)=\False$; preserved by $\lnot$ and weak Kleene $\land_w,\lor_w,\lif_w$ because any $\Undef$ input yields $\Undef$). Yet $(\sim p)(\Undef) = \True \ne \Undef$ while $(\sim p)(\True) = \False \ne \True = (\sim p)(\False)$, so $\sim p$ is undefinable.)
~~~~

**Scope**  
Review-time pull request reference other lines (#481)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 560 · unmarked-kleene-2, TR-CARRIED-unmarked-kleene-2 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/many-valued-logic/three-valued-logics/kleene.tex#L189)

## OLP-cccf343b98b

**Reported** · mathematics

content/many-valued-logic/three-valued-logics/kleene.tex · line 48

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item The standard propositional language $\Lang L_0$ with $\lnot$, $\land$, $\lor$, $\lif$.
~~~~

**Correction or proposal**

~~~~text
Either drop calling the 4-connective language $\Lang L_0$ or explicitly exclude $\lfalse$ from $\LogKs$ and $\LogKw$.
~~~~

**Evidence**

~~~~text
Unmarked Bengali edit restricted both $\LogKs$ and $\LogKw$ to the constant-free fragment of $\Lang L_0$, because connectives.tex defines $\Lang L_0$ as containing $\lfalse$, whereas neither matrix defines $\tf{\lfalse}$ and including $\lfalse$ breaks the no-tautology proposition. (connectives.tex (L58) puts $\lfalse$ in $\Lang L_0$, yet kleene.tex (L48-49, L92-93) lists only $\lnot, \land, \lor, \lif$ with no $\tf{\lfalse}$; if $\lfalse$ were present with $\tf{\lfalse} = \False$, then $\lnot \lfalse$ would be a tautology, refuting L134 ('$\LogKs$ and $\LogKw$ have no tautologies').)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L48)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 558 · unmarked-kleene-1, ES-FORM-10-07, TR-CARRIED-unmarked-kleene-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/many-valued-logic/three-valued-logics/kleene.tex#L48)

## OLP-8dbc0f1cc8b

**Reported** · mathematics

content/many-valued-logic/three-valued-logics/lukasiewicz.tex · line 235

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
However, if $\pAssign v(p) = \Undef$, then $\pValue v(\lnot \Diamond(p \land \lnot p)) = \Undef$.
~~~~

**Correction or proposal**

~~~~text
Change the final value from $\Undef$ to $\False$: $\pValue v(\lnot \Diamond(p \land \lnot p)) = \False$.
~~~~

**Evidence**

~~~~text
Computes $\pValue v(\lnot \Diamond(p \land \lnot p)) = \Undef$ when $\pAssign v(p) = \Undef$, whereas the displayed truth tables yield $\False$. (From the tables on L86-100 and L206-212: $v(p)=\Undef \Rightarrow v(\lnot p)=\Undef \Rightarrow v(p \land \lnot p)=\Undef \Rightarrow v(\Diamond(p \land \lnot p))=\True \Rightarrow v(\lnot \Diamond(p \land \lnot p))=\False \ne \Undef$.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L237)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 563 · BN-SRC-323, ES-FORM-10-11, TR-CARRIED-BN-SRC-323 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/many-valued-logic/three-valued-logics/lukasiewicz.tex#L235)

## OLP-f241d00e0e3

**Reported** · notation

content/many-valued-logic/three-valued-logics/lukasiewicz.tex · line 54

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
so \[\tf{\land}(\False, \Undef) = \tf{\land}(\False, \Undef) = \False.\]
~~~~

**Correction or proposal**

~~~~text
Change the second term to $\tf{\land}(\Undef, \False)$: $\tf{\land}(\False, \Undef) = \tf{\land}(\Undef, \False) = \False$.
~~~~

**Evidence**

~~~~text
Duplicates $\tf{\land}(\False, \Undef)$ twice instead of writing both symmetric argument orders $(\False, \Undef)$ and $(\Undef, \False)$. (L49-51 writes the symmetric pair $\tf{\land}(\True, \Undef) = \tf{\land}(\Undef, \True) = \Undef$, whereas L54-55 repeats $(\False, \Undef)$ identically on both sides of the first '='.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L55)

**Attribution**  
bn, es, ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 561 · BN-SRC-318, ES-FORM-10-09, F9-EN-T004-LUKASIEWICZ-REPEATED-CONJUNCTION-INPUT, TR-CARRIED-BN-SRC-318 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/many-valued-logic/three-valued-logics/lukasiewicz.tex#L54)

## OLP-092a7d6f770

**Reported** · mathematics

content/many-valued-logic/three-valued-logics/lukasiewicz.tex · line 80

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item The standard propositional language $\Lang L_0$ with $\lnot$, $\land$, $\lor$, $\lif$.
~~~~

**Correction or proposal**

~~~~text
Either omit calling the 4-connective language $\Lang L_0$, or include $\lfalse$ with $\tf{\lfalse} = \False$.
~~~~

**Evidence**

~~~~text
Unmarked Bengali edit restricted item 1 to the constant-free fragment of $\Lang L_0$, because connectives.tex defines $\Lang L_0$ as containing $\lfalse$, whereas $\LogLuk[3]$ lists only $\lnot, \land, \lor, \lif$ and defines no truth table for $\lfalse$. (connectives.tex (L56-62) defines $\Lang L_0$ with $\lfalse$, yet def:lukasiewicz (L80-81) lists only 4 connectives and gives no $\tf{\lfalse}$ (which directly causes the missing $\tf{\lfalse}$ erratum BN-SRC-322 in multiple-designation.tex).)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L80)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 562 · unmarked-thr-lukasiewicz-1, ES-FORM-10-10, TR-CARRIED-unmarked-thr-lukasiewicz-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/many-valued-logic/three-valued-logics/lukasiewicz.tex#L80)

## OLP-64006e030b9

**Reported** · notation

content/many-valued-logic/three-valued-logics/multiple-designation.tex · line 105

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item Suppose $\pValue v(!B \land !C)[\LogKs] = \False$. By the definition of $\tf{\land}[\LogKs]$, $\pValue v(!B)[\LogKs] = \False$ or $\pValue v(!B)[\LogKs] = \False$. By inductive hypothesis, case~(a), we get $\pValue {v'}(!B)[\LogCL] = \False$ or $\pValue {v'}(!C)[\LogCL] = \False$, so $\pValue {v'}(!B \land !C)[\LogCL] = \False$. \item Suppose $\pValue v(!B \land !C)[\LogKs] = \True$. By the definition of $\tf{\land}[\LogKs]$, $\pValue v(!B)[\LogKs] = \True$ and $\pValue v(!B)[\LogKs] = \True$.
~~~~

**Correction or proposal**

~~~~text
Replace the second `$\pValue v(!B)[\LogKs]$` with `$\pValue v(!C)[\LogKs]$` in both subcases (a) and (b).
~~~~

**Evidence**

~~~~text
In both the False and True cases of the conjunction step, the second conjunct repeats `$\pValue v(!B)[\LogKs]$` instead of `$\pValue v(!C)[\LogKs]$`. (The conjunction is `$!B \land !C$` and the next line applies the induction hypothesis to `$!B$` and `$!C$`.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L108)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 567 · FR-B-086, TR-CARRIED-FR-B-086 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/many-valued-logic/three-valued-logics/multiple-designation.tex#L105)

## OLP-c81c986fca2

**Reported** · mathematics

content/many-valued-logic/three-valued-logics/multiple-designation.tex · line 139

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Although they have the same tautologies as classical logic, their consequence relations are different.
~~~~

**Correction or proposal**

~~~~text
Restrict the comparison of $\LogHal$'s tautologies with classical tautologies to formulas not containing $+$.
~~~~

**Evidence**

~~~~text
Unmarked Bengali edit restricted L139-140 to the language of the common connectives, because 'they' refers to both $\LogLP$ and $\LogHal$, yet $\LogHal$ includes the extra connective $+$ and therefore has tautologies outside the classical language. (In $\LogHal$ (L30-49), $+p \lor \lnot +p$ takes value $\True$ on every valuation (since $+p \in \{\True,\False\}$), so it is a tautology of $\LogHal$ that is not even a formula of classical logic; L136 itself only claims every classical tautology is a tautology in $\LogHal$.)
~~~~

**Scope**  
Review-time pull request reference other lines (#481)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 568 · unmarked-multiple-designation-2, ES-FORM-10-13, TR-CARRIED-unmarked-multiple-designation-2 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/many-valued-logic/three-valued-logics/multiple-designation.tex#L139)

## OLP-f14c3c8ee16

**Reported** · mathematics

content/many-valued-logic/three-valued-logics/multiple-designation.tex · line 151

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
What if you make $\Undef$ designated in $\LogLuk[3]$? \begin{defn} The logic \emph{3-valued R-Mingle}~$\LogRM[3]$ is defined using the matrix: \begin{enumerate} \item The standard propositional language $\Lang L_0$ with $\lfalse$, $\lnot$, $\land$, $\lor$, $\lif$. \item The set of truth values $V = \{\True, \Undef, \False\}$. \item $\True$ and $\Undef$ are designated, i.e., $V^+ = \{\True, \Undef\}$. \item Truth functions are the same as \L ukasiewicz logic~$\LogLuk[3]$. \end{enumerate} \end{defn}
~~~~

**Correction or proposal**

~~~~text
Give the true $\LogRM[3]$ conditional table with $\tf{\lif}[\LogRM[3]](\True,\Undef)=\False$, $\tf{\lif}[\LogRM[3]](\Undef,\Undef)=\Undef$, and $\tf{\lif}[\LogRM[3]](\Undef,\False)=\False$ (and revise the intro sentence accordingly), or rename the logic if keeping $\LogLuk[3]$'s tables.
~~~~

**Evidence**

~~~~text
Misidentifies $\LogLuk[3]$ with $V^+ = \{\True, \Undef\}$ as 3-valued R-Mingle ($\LogRM[3]$); the true $\LogRM[3]$ (Sugihara matrix $S_3$) has a different conditional table where modus ponens holds. (In $\LogLuk[3]$ with $V^+=\{\True,\Undef\}$, setting $v(p)=\Undef, v(q)=\False$ gives $v(p)=\Undef \in V^+$ and $v(p \lif q)=\Undef \in V^+$ while $v(q)=\False \notin V^+$, violating modus ponens; in standard $\LogRM[3]$ (Sugihara $S_3$ on $\{-1,0,+1\}$), $\True \to \Undef = \False$, $\Undef \to \Undef = \Undef$, $\Undef \to \False = \False$ and modus ponens holds.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L159)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 569 · BN-SRC-683, FR-B-087, TR-CARRIED-BN-SRC-683 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/many-valued-logic/three-valued-logics/multiple-designation.tex#L151)

## OLP-6e088e55ef3

**Reported** · mathematics

content/many-valued-logic/three-valued-logics/multiple-designation.tex · line 161

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{defn} The logic \emph{3-valued R-Mingle}~$\LogRM[3]$ is defined using the matrix: \begin{enumerate} \item The standard propositional language $\Lang L_0$ with $\lfalse$, $\lnot$, $\land$, $\lor$, $\lif$. \item The set of truth values $V = \{\True, \Undef, \False\}$. \item $\True$ and $\Undef$ are designated, i.e., $V^+ = \{\True, \Undef\}$. \item Truth functions are the same as \L ukasiewicz logic~$\LogLuk[3]$. \end{enumerate} \end{defn}
~~~~

**Correction or proposal**

~~~~text
Specify $\tf{\lfalse} = \False$ (or remove $\lfalse$ from item 1).
~~~~

**Evidence**

~~~~text
Includes the $0$-place constant $\lfalse$ in the language of $\LogRM[3]$, yet defines truth functions only by referring to $\LogLuk[3]$, which has no $\lfalse$ and defines no $\tf{\lfalse}$. (L165 includes $\lfalse$ in the language while three-valued-logics/lukasiewicz.tex (L80-118) defines truth tables only for $\lnot, \land, \lor, \lif$, leaving $\tf{\lfalse}$ undefined.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L160)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 570 · BN-SRC-322, EFR-155, TR-CARRIED-BN-SRC-322 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/many-valued-logic/three-valued-logics/multiple-designation.tex#L161)

## OLP-edc66269f6f

**Reported** · mathematics

content/many-valued-logic/three-valued-logics/multiple-designation.tex · line 22

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item The standard propositional language $\Lang L_0$ with $\lnot$, $\land$, $\lor$, $\lif$.
~~~~

**Correction or proposal**

~~~~text
Either distinguish the $\lfalse$-free language from $\Lang L_0$ (as defined in connectives.tex), or define $\tf{\lfalse} = \False$ in $\LogKs$/$\LogKw$/$\LogLP$/$\LogHal$.
~~~~

**Evidence**

~~~~text
Unmarked Bengali edits restricted $\LogLP$ (L22-23), $\LogHal$ (L33-34), and prop:LP-taut-CL (L54-55) to the constant-free four-connective fragment of $\Lang L_0$, because connectives.tex puts $\lfalse$ in $\Lang L_0$ whereas neither $\LogLP$ nor $\LogHal$ lists $\lfalse$ or defines $\tf{\lfalse}$. (connectives.tex (L58) includes $\lfalse$ in $\Lang L_0$, whereas multiple-designation.tex (L22-23, L33-34) omits $\lfalse$ while still naming the language $\Lang L_0$ and inherits strong/weak Kleene tables that lack $\tf{\lfalse}$.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L22)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 564 · unmarked-multiple-designation-1, ES-FORM-10-12, TR-CARRIED-unmarked-multiple-designation-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/many-valued-logic/three-valued-logics/multiple-designation.tex#L22)

## OLP-8ed9ce3f0c5

**Reported** · mathematics

content/many-valued-logic/three-valued-logics/multiple-designation.tex · line 85

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item Induction basis: $!A \ident p$. By \olref[syn][val]{defn:pValue}, $\pValue v(!A)[\LogKs] = \pAssign v(p) = \pValue {v'}(!A)[\LogCL]$, which implies both (a) and~(b).
~~~~

**Correction or proposal**

~~~~text
Establish (a) and (b) separately from the piecewise definition of $\pAssign {v'}$: if $\pValue v(p)[\LogKs] = \False$ then $\pAssign v(p) = \False$ so $\pValue{v'}(p)[\LogCL] = \False$; if $\pValue v(p)[\LogKs] = \True$ then $\pAssign v(p) = \True$ so $\pValue{v'}(p)[\LogCL] = \True$.
~~~~

**Evidence**

~~~~text
Asserts unconditionally that $\pAssign v(p) = \pValue {v'}(!A)[\LogCL]$, which is false whenever $\pAssign v(p) = \Undef$ since $\pAssign {v'}(p) = \True$. (By L75-79, when $\pAssign v(p) = \Undef$, $\pValue v(p)[\LogKs] = \Undef$ while $\pValue {v'}(p)[\LogCL] = \pAssign{v'}(p) = \True \ne \Undef$, so the displayed equality is false.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L88)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 565 · BN-SRC-320, EFR-157, FR-B-088, TR-CARRIED-BN-SRC-320 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/many-valued-logic/three-valued-logics/multiple-designation.tex#L85)

## OLP-a4a8cc62b40

**Reported** · notation

content/many-valued-logic/three-valued-logics/multiple-designation.tex · line 99

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item $!A \ident (!B \land !C)$. \begin{enumerate} \item Suppose $\pValue v(!B \land !C)[\LogKs] = \False$. By the definition of $\tf{\land}[\LogKs]$, $\pValue v(!B)[\LogKs] = \False$ or $\pValue v(!B)[\LogKs] = \False$. By inductive hypothesis, case~(a), we get $\pValue {v'}(!B)[\LogCL] = \False$ or $\pValue {v'}(!C)[\LogCL] = \False$, so $\pValue {v'}(!B \land !C)[\LogCL] = \False$. \item Suppose $\pValue v(!B \land !C)[\LogKs] = \True$. By the definition of $\tf{\land}[\LogKs]$, $\pValue v(!B)[\LogKs] = \True$ and $\pValue v(!B)[\LogKs] = \True$. By inductive hypothesis, case~(b), we get $\pValue {v'}(!B)[\LogCL] = \True$ and $\pValue {v'}(!C)[\LogCL] = \True$, so $\pValue {v'}(!B \land !C)[\LogCL] = \True$. \end{enumerate}
~~~~

**Correction or proposal**

~~~~text
Replace the second occurrence of $!B$ with $!C$ on L108 and L114.
~~~~

**Evidence**

~~~~text
In both subcases (a) and (b) of the conjunction step $!A \ident (!B \land !C)$, duplicates $\pValue v(!B)[\LogKs]$ instead of writing $\pValue v(!C)[\LogKs]$ for the second conjunct. (Checked L106-117: both L108 ('or $\pValue v(!B)[\LogKs] = \False$') and L114 ('and $\pValue v(!B)[\LogKs] = \True$') omit $!C$, yet L110 and L116 immediately invoke the inductive hypothesis on $!C$.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L108)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 566 · BN-SRC-321, EFR-154, TR-CARRIED-BN-SRC-321 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/many-valued-logic/three-valued-logics/multiple-designation.tex#L99)
