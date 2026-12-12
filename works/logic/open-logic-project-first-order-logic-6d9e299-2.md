# Open Logic Project · First order logic

Open Logic Project contributors

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

78 reported

## OLP-9604c22bb75

**Reported** · mathematics

content/first-order-logic/sequent-calculus/provability-consistency.tex · line 49

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
First suppose $\Gamma \Proves !A$, i.e., there is !!a{derivation}~$\pi_0$ of $\Gamma \Sequent !A$. By adding a $\LeftR{\lnot}$ rule, we obtain !!a{derivation} of~$\lnot !A, \Gamma \Sequent \quad$, i.e., $\Gamma \cup \{\lnot !A\}$ is inconsistent. If $\Gamma \cup \{\lnot !A\}$ is inconsistent, there is !!a{derivation}~$\pi_1$ of $\lnot !A, \Gamma \Sequent \quad$. The following is !!a{derivation} of $\Gamma \Sequent !A$:
~~~~

**Correction or proposal**

~~~~text
Use finite subsets $\Gamma_0 \subseteq \Gamma$ and $\Gamma_1 \subseteq \Gamma$ in the sequents $\Gamma_0 \Sequent !A$ and $\lnot !A, \Gamma_1 \Sequent \quad$ (adding $\lnot !A$ by weakening if needed), then conclude $\Gamma \Proves !A$ from $\Gamma_1 \subseteq \Gamma$.
~~~~

**Evidence**

~~~~text
Unmarked Bengali correction replaced $\Gamma$ inside the sequents of prop:prov-incons with finite subsets $\Gamma_0 \subseteq \Gamma$ and $\Gamma_1 \subseteq \Gamma$ (plus optional left weakening for $\lnot !A$), because $\Gamma$ may be infinite and cannot appear directly in a sequent. (By sequent-calculus/rules-and-proofs.tex:23 and proof-theoretic-notions.tex:38-40, sequents contain only finite sequences of sentences, whereas \Gamma may be infinite. All three other proofs in this exact file (lines 25, 82, 106) pass to finite subsets \Gamma_0, \Gamma_1 \subseteq \Gamma; only prop:prov-incons (lines 51-68) writes \Gamma directly in sequents.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L51)

**Attribution**  
bn, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 208 · unmarked-seq-provability-consistency-1, F8-MR-EN-012, TR-CARRIED-unmarked-seq-provability-consistency-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/sequent-calculus/provability-consistency.tex#L49)

## OLP-80cf061ed16

**Reported** · mathematics

content/first-order-logic/sequent-calculus/provability-propositional.tex · line 45

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{prooftree} \Axiom$!A \fCenter !A$ \Axiom$!B \fCenter !B$ \RightLabel{\RightR{\land}} \BinaryInf$!A, !B \fCenter !A \land !B$ \end{prooftree}
~~~~

**Correction or proposal**

~~~~text
Insert weakening (and exchange) steps yielding $!A, !B \fCenter !A$ and $!A, !B \fCenter !B$ before applying $\RightR{\land}$.
~~~~

**Evidence**

~~~~text
Applies the context-sharing rule $\RightR{\land}$ directly to premises with different antecedents $!A$ and $!B$. (In propositional-rules.tex, $\RightR{\land}$ requires both upper sequents to share the same antecedent $\Gamma$.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L50)

**Attribution**  
es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 209 · ES-FORM-04-18, F8-MR-EN-013, TR-CARRIED-ES-FORM-04-18 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/sequent-calculus/provability-propositional.tex#L45)

## OLP-7aedb5c25df

**Reported** · mathematics

content/first-order-logic/sequent-calculus/provability-propositional.tex · line 49

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\Axiom$!A \fCenter !A$ \Axiom$!B \fCenter !B$ \RightLabel{\RightR{\land}} \BinaryInf$!A, !B \fCenter !A \land !B$
~~~~

**Correction or proposal**

~~~~text
Insert structural weakening/exchange steps (e.g., via \doubleLine) from $!A \fCenter !A$ to $!A, !B \fCenter !A$ and from $!B \fCenter !B$ to $!A, !B \fCenter !B$ before applying \RightR{\land}.
~~~~

**Evidence**

~~~~text
Applies the context-sharing (additive) rule \RightR{\land} directly to $!A \fCenter !A$ and $!B \fCenter !B$, which do not share the common antecedent $!A, !B$. (In sequent-calculus/propositional-rules.tex:44-48, \RightR{\land} requires identical antecedents \Gamma in both upper sequents. In the very next proposition of this file (lines 69-84), \doubleLine is explicitly used to equalize contexts before additive \LeftR{\lor}, confirming the omission here is a slip.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L50)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 210 · BN-SRC-028, TR-CARRIED-BN-SRC-028 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/sequent-calculus/provability-propositional.tex#L49)

## OLP-a66ab027dae

**Reported** · notation

content/first-order-logic/sequent-calculus/provability-quantifiers.tex · line 29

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
Omits the hypothesis that $t$ is a closed term in the proposition statement. (In LK, $\RightR{\lexists}$ and $\LeftR{\lforall}$ only allow closed terms $t$.)
~~~~

**Scope**  
No pull request matched in the review.

**Attribution**  
es, ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 211 · ES-FORM-04-19, F8-MR-EN-014 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/sequent-calculus/provability-quantifiers.tex#L29)

## OLP-851990126e8

**Reported** · mathematics

content/first-order-logic/sequent-calculus/proving-things-quant.tex · line 107

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
(These all require the $\RightR{\Contraction}$~rule.)
~~~~

**Correction or proposal**

~~~~text
Qualify the parenthetical to note that items 2 and 3 require $\RightR{\Contraction}$ (item 1 does not).
~~~~

**Evidence**

~~~~text
States that all three sequents in Problem 2 require $\RightR{\Contraction}$, whereas item 1 does not. (In item 1, $\LeftR{\lnot}$ already supplies the second succedent formula needed without applying $\RightR{\Contraction}$.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L107)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 212 · ES-FORM-04-20, TR-CARRIED-ES-FORM-04-20 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/sequent-calculus/proving-things-quant.tex#L107)

## OLP-7d1c2cc5358

**Reported** · mathematics

content/first-order-logic/sequent-calculus/proving-things.tex · line 177

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
we have a choice to start with either the sequent $!A, \lnot !A \lor !B \Sequent \quad$ or the sequent $!B, \lnot !A \lor !B \Sequent \quad$.
~~~~

**Correction or proposal**

~~~~text
Write $!A, \lnot !A \lor \lnot !B \Sequent \quad$ and $!B, \lnot !A \lor \lnot !B \Sequent \quad$.
~~~~

**Evidence**

~~~~text
In Example 3, both candidate upper sequents in the prose omit \lnot before !B, writing \lnot !A \lor !B instead of \lnot !A \lor \lnot !B. (Example 3 derives $\lnot !A \lor \lnot !B \Sequent \lnot (!A \land !B)$ (line 155), the very next sentence invokes symmetry between $!A$ and $!B$ (which holds only for $\lnot !A \lor \lnot !B$), and the immediately following proof tree (line 183) writes $!A, \lnot !A \lor \lnot !B \fCenter$.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L178)

**Attribution**  
bn, es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 215 · BN-SRC-026, ES-FORM-04-22, F8-MR-EN-010, TR-CARRIED-BN-SRC-026 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/sequent-calculus/proving-things.tex#L177)

## OLP-e11ed1943a3

**Reported** · mathematics

content/first-order-logic/sequent-calculus/proving-things.tex · line 340

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
(These all require the $\RightR{\Contraction}$~rule.)
~~~~

**Correction or proposal**

~~~~text
Qualify the parenthetical so it does not claim every item requires $\RightR{\Contraction}$.
~~~~

**Evidence**

~~~~text
States that all eight sequents in Problem 3 require $\RightR{\Contraction}$, though several (such as items 1 and 4) do not. (In items 1 and 4, $\LeftR{\lnot}$ and $\RightR{\lnot}$ suffice without duplicating any succedent formula via $\RightR{\Contraction}$.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L340)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 216 · ES-FORM-04-23, TR-CARRIED-ES-FORM-04-23 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/sequent-calculus/proving-things.tex#L340)

## OLP-8e93a3706db

**Reported** · notation

content/first-order-logic/sequent-calculus/proving-things.tex · line 85

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\BinaryInf$ \lnot !A \lor !B, !A \fCenter !B $ \RightLabel{\RightR{\Exchange}} \UnaryInf$ !A, \lnot !A \lor !B \fCenter !B $
~~~~

**Correction or proposal**

~~~~text
Replace all four occurrences of \RightLabel{\RightR{\Exchange}} above $!A, \lnot !A \lor !B \fCenter !B$ with \RightLabel{\LeftR{\Exchange}}.
~~~~

**Evidence**

~~~~text
In all four successive proof trees of Example 2 (lines 86, 104, 125, 147), the exchange swapping $\lnot !A \lor !B$ and $!A$ in the antecedent is mislabeled \RightR{\Exchange} instead of \LeftR{\Exchange}. (Upper sequent is $\lnot !A \lor !B, !A \Sequent !B$ and lower sequent is $!A, \lnot !A \lor !B \Sequent !B$: the reordering occurs strictly in the antecedent (left side), while the succedent $!B$ is unchanged, so the rule is \LeftR{\Exchange}.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L86)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 213 · BN-SRC-025, ES-FORM-04-21, TR-CARRIED-BN-SRC-025 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/sequent-calculus/proving-things.tex#L85)

## OLP-aa504e905e9

**Reported** · notation

content/first-order-logic/sequent-calculus/proving-things.tex · line 86

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\RightLabel{\RightR{\Exchange}}
~~~~

**Correction or proposal**

~~~~text
Use the left-exchange labels at these exact four nodes, as proposed in PR #474.
~~~~

**Evidence**

~~~~text
Four displayed permutations exchange antecedent entries but are labelled as right exchange.
~~~~

**Scope**  
Review-time pull request reference yes (#474 L86)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 214 · F8-MR-EN-009, TR-CARRIED-F8-MR-EN-009 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/sequent-calculus/proving-things.tex#L86)

## OLP-8d14f486aa6

**Reported** · mathematics

content/first-order-logic/sequent-calculus/quantifier-rules.tex · line 76

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
In \RightR{\lexists} and \LeftR{\lforall} there are no restrictions on the term~$t$. On the other hand, in the \LeftR{\lexists} and \RightR{\lforall} rules, the eigenvariable condition requires that the !!{constant}~$a$ does not occur anywhere outside of~$!A(a)$ in the upper sequent. It is necessary to ensure that the system is sound, i.e., only !!{derive}s sequents that are valid. Without this
~~~~

**Correction or proposal**

~~~~text
Review the standing closed-term convention and state the nonoccurrence condition at the lower sequent. The accepted text is retained in translation.
~~~~

**Evidence**

~~~~text
The prose allows an arbitrary term in a sentence calculus and places the eigenconstant exclusion in the upper sequent. The displayed rule requires the exclusion in its conclusion.
~~~~

**Scope**  
No pull request matched in the review.

**Attribution**  
ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 217 · F8-MR-EN-008 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/sequent-calculus/quantifier-rules.tex#L76)

## OLP-00f67b7dda8

**Reported** · mathematics

content/first-order-logic/sequent-calculus/quantifier-rules.tex · line 82

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
the eigenvariable condition requires that the !!{constant}~$a$ does not occur anywhere outside of~$!A(a)$ in the upper sequent.
~~~~

**Correction or proposal**

~~~~text
Require that $a$ does not occur in $!A(x)$ or anywhere outside $!A(a)$ in the upper sequent (equivalently, nowhere in the lower sequent).
~~~~

**Evidence**

~~~~text
Spanish added a clause forbidding $a$ in $!A(x)$ as well, because forbidding $a$ only outside $!A(a)$ in the upper sequent fails to exclude occurrences of $a$ already inside $!A(x)$. (When $!A(x)$ is \Atom{\Obj P}{a,x}, $a$ does not occur outside $!A(a)$ in the premise yet occurs in the lower sequent, contradicting lines 73-76.)
~~~~

**Scope**  
No pull request matched in the review.

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 218 · ES-FORM-05-01 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/sequent-calculus/quantifier-rules.tex#L82)

## OLP-2193898a9f2

**Reported** · mathematics

content/first-order-logic/sequent-calculus/soundness-identity.tex · line 23

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Suppose the last inference in !!a{derivation} is $=$. Then the premise is $\eq[t_1][t_2], \Gamma \Sequent \Delta, !A(t_1)$ and the conclusion is $\eq[t_1][t_2], \Gamma \Sequent \Delta, !A(t_2)$.
~~~~

**Correction or proposal**

~~~~text
Acknowledge both variants of the $=$ rule and note that the reverse direction (!A(t_2) to !A(t_1)) follows identically by swapping t_1 and t_2.
~~~~

**Evidence**

~~~~text
The soundness proof treats only the first $=$ rule (replacing t_1 with t_2), asserting 'Then the premise is ... !A(t_1) and the conclusion is ... !A(t_2)' and omitting the symmetric second $=$ rule (replacing t_2 with t_1). (sequent-calculus/identity.tex:22-31 defines two symmetric $=$ rules (t_1 -> t_2 and t_2 -> t_1). Unlike sequent-calculus/soundness.tex:132-160 (which notes both variants for \LeftR{\land} and \RightR{\lor}), soundness-identity.tex ignores the second rule.)
~~~~

**Scope**  
Review-time pull request reference other lines (#474)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 219 · BN-SRC-032, TR-CARRIED-BN-SRC-032 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/sequent-calculus/soundness-identity.tex#L23)

## OLP-56ed87415df

**Reported** · mathematics

content/first-order-logic/sequent-calculus/soundness-identity.tex · line 40

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
By \olref[syn][ass]{prop:sentence-sat-true}, $\Sat{M}{!A(t_2)}$. \end{proof}
~~~~

**Correction or proposal**

~~~~text
Note that the other identity rule follows symmetrically by swapping t_1 and t_2.
~~~~

**Evidence**

~~~~text
Proof of soundness for LK identity rules treats only one orientation and omits the symmetric identity rule. (LK has two symmetric = rules; the proof only proves one.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L41)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 220 · ES-RES-012, TR-CARRIED-ES-RES-012 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/sequent-calculus/soundness-identity.tex#L40)

## OLP-7bc89b01127

**Reported** · notation

content/first-order-logic/sequent-calculus/soundness.tex · line 195

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
(c)~$\iftag{FOL}{\Sat/{M}}{\pSat/{v}}{!C}$ for some~$~!C \in \Gamma$, or
~~~~

**Correction or proposal**

~~~~text
Replace "for some~$~!C \in \Gamma$" with "for some~$!C \in \Gamma$".
~~~~

**Evidence**

~~~~text
Spanish omitted the stray non-breaking space tilde inside math mode in $~!C \in \Gamma$. (The second tilde sits inside the math delimiters $...$, adding unintended leading space before $!C$.)
~~~~

**Scope**  
Review-time pull request reference other lines (#474)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 224 · ES-FORM-05-03, TR-CARRIED-ES-FORM-05-03 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/sequent-calculus/soundness.tex#L195)

## OLP-5c7aadfe538

**Reported** · mathematics

content/first-order-logic/sequent-calculus/soundness.tex · line 215

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
or (c)~$\Sat{M}{!C}$ for some $!C \in \Delta$.  In case~(a), by   \olref[syn][sem]{prop:quant-terms}, if   $\Sat{M}{\lforall[x][!A(x)]}$, then $\Sat{M}{!A(t)}$. Since   $\Sat/{M}{!A(t)}$, $\Sat/{M}{\lforall[x][!A(x)]}$ . In case (b)   and~(c), $\Struct{M}$ also satisfies $\lforall[x][!A(x)], \Gamma   \Sequent \Delta$.  Since $\Struct M$ was arbitrary,
~~~~

**Correction or proposal**

~~~~text
Either state the supporting result with its full variable scope or supply the vacuous case in the English proof; the local case split has been removed from the translation.
~~~~

**Evidence**

~~~~text
The quantifier argument invokes a result stated for a free variable without spelling out the vacuous-quantifier case.
~~~~

**Scope**  
Review-time pull request reference other lines (#474)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 225 · F8-MR-EN-017, TR-CARRIED-F8-MR-EN-017 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/sequent-calculus/soundness.tex#L215)

## OLP-79265972077

**Reported** · mathematics

content/first-order-logic/sequent-calculus/soundness.tex · line 247

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
$\Sat{M}{\lforall[x][!A(x)]}$.  By   \olref[syn][ass]{prop:sat-quant}, it suffices to show that   $\Sat{M}{!A(x)}[s]$ for all variable assignments~$s$.  So let $s$ be   an arbitrary variable assignment. Consider the
~~~~

**Correction or proposal**

~~~~text
Check the cited proposition’s hypotheses against this proof step and make any reference change in accepted English first.
~~~~

**Evidence**

~~~~text
The universal-rule argument cites the assignment proposition at this step while the local edition had substituted the satisfaction definition. This exact reference choice needs source-level review.
~~~~

**Scope**  
Review-time pull request reference other lines (#474)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 226 · F8-MR-EN-018, TR-CARRIED-F8-MR-EN-018 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/sequent-calculus/soundness.tex#L247)

## OLP-55bf2ce92a6

**Reported** · mathematics

content/first-order-logic/sequent-calculus/soundness.tex · line 52

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If the number of inferences is~$0$, then $\pi$ consists only of an initial sequent. Every initial sequent $!A \Sequent !A$ is obviously valid, since for every \iftag{FOL}{$\Struct M$}{$\pAssign{v}$}, either $\iftag{FOL}{\Sat/{M}}{\pSat/{v}}{!A}$ or $\iftag{FOL}{\Sat{M}}{\pSat{v}}{!A}$. If the number of inferences is greater than~0, we distinguish cases according to the type of the lowermost inference. By induction hypothesis, we can assume that the premises of that inference are valid, since the number of inferences in the !!{derivation} of any premise is smaller than~$n$.
~~~~

**Correction or proposal**

~~~~text
Add the corresponding truth and falsity base cases to the English proof after upstream review.
~~~~

**Evidence**

~~~~text
The displayed soundness induction does not explicitly cover the logical-constant base cases provided by the feature-selected rules.
~~~~

**Scope**  
Review-time pull request reference other lines (#474)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 221 · F8-MR-EN-015, TR-CARRIED-F8-MR-EN-015 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/sequent-calculus/soundness.tex#L52)

## OLP-f04cb9224cb

**Reported** · mathematics

content/first-order-logic/sequent-calculus/soundness.tex · line 61

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If the number of inferences is~$0$, then $\pi$ consists only of an initial sequent. Every initial sequent $!A \Sequent !A$ is obviously valid, since for every \iftag{FOL}{$\Struct M$}{$\pAssign{v}$}, either $\iftag{FOL}{\Sat/{M}}{\pSat/{v}}{!A}$ or $\iftag{FOL}{\Sat{M}}{\pSat{v}}{!A}$.
~~~~

**Correction or proposal**

~~~~text
Add \iftag{prvFalse} and \iftag{prvTrue} clauses confirming validity of the initial sequents $\lfalse \Sequent \quad$ and $\quad \Sequent \ltrue$.
~~~~

**Evidence**

~~~~text
Unmarked Bengali addition inserted \iftag{prvFalse} and \iftag{prvTrue} base cases for initial sequents $\lfalse \Sequent \quad$ and $\quad \Sequent \ltrue$, which English omits in the $n=0$ base case. (In upstream sequent-calculus/rules-and-proofs.tex lines 52-60, \iftag{prvFalse,prvTrue} defines $\quad \Sequent \ltrue$ and $\lfalse \Sequent \quad$ as initial sequents (and prvFalse is enabled in open-logic-complete), yet soundness.tex lines 61-65 checks only $!A \Sequent !A$.)
~~~~

**Scope**  
Review-time pull request reference other lines (#474)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 222 · unmarked-soundness-1, TR-CARRIED-unmarked-soundness-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/sequent-calculus/soundness.tex#L61)

## OLP-502cb5fa46e

**Reported** · mathematics

content/first-order-logic/sequent-calculus/soundness.tex · line 97

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If $\iftag{FOL}{\Sat/{M}}{\pSat/{v}}{!C}$ for some $!C \in \Gamma$, then $!C \in \Theta$ as well since $\Theta = !A, \Gamma$, and so $\iftag{FOL}{\Sat/{M}}{\pSat/{v}}{!C}$ for some $!C \in \Theta$.
~~~~

**Correction or proposal**

~~~~text
Restrict '$\Theta = !A, \Gamma$' to \LeftR{\Weakening} (or write 'since $\Theta$ is either $!A, \Gamma$ or $\Gamma$' / '$\Gamma \subseteq \Theta$').
~~~~

**Evidence**

~~~~text
In the weakening case handling both \LeftR{\Weakening} and \RightR{\Weakening} together, English unconditionally writes '$\Theta = !A, \Gamma$', which is false for \RightR{\Weakening} where $\Theta = \Gamma$. (Lines 75-78 treat both weakenings together: under \RightR{\Weakening}, $\Theta \Sequent \Xi$ is $\Gamma \Sequent \Delta, !A$, so $\Theta = \Gamma \neq !A, \Gamma$; the slip remains on line 98 at a699128f.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L98)

**Attribution**  
bn, es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 223 · BN-SRC-031, ES-FORM-05-02, F8-MR-EN-016, TR-CARRIED-BN-SRC-031 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/sequent-calculus/soundness.tex#L97)

## OLP-c08f4d3b164

**Reported** · mathematics

content/first-order-logic/syntax-and-semantics/assignments.tex · line 107

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Now assume $\Sat{M}{!B}[s_1]$ iff $\Sat{M}{!B}[s_2]$ for all !!{formula}s $!B$ less complex than~$!A$.
~~~~

**Correction or proposal**

~~~~text
State the induction hypothesis for all formulas $!B$ less complex than $!A$ and all variable assignments $s_1, s_2$ agreeing on the free variables of $!B$.
~~~~

**Evidence**

~~~~text
The induction hypothesis of prop:satindep quantifies only over formulas $!B$ less complex than $!A$ without quantifying over all pairs of variable assignments $s_1, s_2$ agreeing on the free variables of $!B$. (Lines 167-168 and 187-188 apply the IH to $!B$ and the modified assignments $s_1', s_2'$; without quantifying over assignments in the IH on lines 107-108, the quantifier inductive steps are unjustified. Still missing at a699128f.)
~~~~

**Scope**  
Review-time pull request reference yes (#473 L107)

**Attribution**  
bn, es, ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 228 · EFR-089, FR-B-053, F8-MR-EN-092 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/syntax-and-semantics/assignments.tex#L107)

## OLP-c51905559f3

**Reported** · mathematics

content/first-order-logic/syntax-and-semantics/assignments.tex · line 164

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
$s_1'(x_i) = s_2'(x_i)$, since $s_1'$ and $s_2'$ are $x$-variants of $s_1$ and~$s_2$, respectively, and by hypothesis $s_1(x_i) = s_2(x_i)$.
~~~~

**Correction or proposal**

~~~~text
Prefix "For $x_i \not\ident x$," in both the \lexists and \lforall cases (lines 164 and 184).
~~~~

**Evidence**

~~~~text
Spanish restricted this sentence in both quantifier cases to $x_i \not\ident x$, because for $x_i \ident x$ equality follows from $s_1'(x) = s_2'(x) = m$ rather than from $s_1(x_i) = s_2(x_i)$. (When $x_i$ is $x$ itself, $s_1'(x_i) = m$ may differ from $s_1(x_i)$, so the $x$-variant justification applies only for $x_i \not\ident x$.)
~~~~

**Scope**  
Review-time pull request reference other lines (#473)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 229 · ES-FORM-05-04 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/syntax-and-semantics/assignments.tex#L164)

## OLP-2e96cb931db

**Reported** · notation

content/first-order-logic/syntax-and-semantics/assignments.tex · line 180

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
So let $m \in \Domain{M}$ be arbitrary, and consider $s_1' = \Subst{s}{m}{x}$ and $s_2' = \Subst{s}{m}{x}$.
~~~~

**Correction or proposal**

~~~~text
Write $s_1' = \Subst{s_1}{m}{x}$ and $s_2' = \Subst{s_2}{m}{x}$.
~~~~

**Evidence**

~~~~text
In the universal-quantifier inductive step of prop:satindep, both $s_1'$ and $s_2'$ are defined as $\Subst{s}{m}{x}$ using an unbound variable assignment $s$ instead of $s_1$ and $s_2$. (No assignment $s$ exists in the proof; lines 184-185 immediately call $s_1', s_2'$ '$x$-variants of $s_1$ and $s_2$, respectively' (cf. line 162 in the existential case). Still $\Subst{s}{m}{x}$ on lines 181-182 at a699128f.)
~~~~

**Scope**  
Review-time pull request reference yes (#473 L181)

**Attribution**  
bn, es, ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 230 · BN-SRC-101, ES-FORM-05-05, F8-MR-EN-093 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/syntax-and-semantics/assignments.tex#L180)

## OLP-e56638c4d3d

**Reported** · mathematics

content/first-order-logic/syntax-and-semantics/assignments.tex · line 343

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Suppose that $f$ is a function symbol not in~$!A(x,y)$.
~~~~

**Correction or proposal**

~~~~text
Specify that $f$ is a unary function symbol not in $!A(x,y)$, that $!A(x,y)$ has no free variables besides $x$ and $y$, and that $f(x)$ is free for $y$ in $!A(x,y)$.
~~~~

**Evidence**

~~~~text
Spanish added that $!A(x,y)$ has no free variables other than $x$ and $y$, $f$ is unary, and $f(x)$ is free for $y$ in $!A(x,y)$. (Applying $f(x)$ requires unary $f$, sentence truth requires no other free variables, and substituting $f(x)$ for $y$ requires avoiding capture of $x$.)
~~~~

**Scope**  
Review-time pull request reference other lines (#473)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 231 · ES-FORM-05-06 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/syntax-and-semantics/assignments.tex#L343)

## OLP-47b5b17ab76

**Reported** · mathematics

content/first-order-logic/syntax-and-semantics/assignments.tex · line 349

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
$\lforall[x][!A(x,f(x))]$ is called a \emph{Skolem normal form} of $\lforall[x][\lexists[y][!A(x,y)]]$.
~~~~

**Correction or proposal**

~~~~text
Clarify that $\lforall[x][!A(x,f(x))]$ is a Skolem normal form when $!A(x,y)$ is quantifier-free (otherwise this step eliminates only the displayed existential quantifier).
~~~~

**Evidence**

~~~~text
Spanish qualified this remark with the condition that $!A(x,y)$ is quantifier-free. (If $!A(x,y)$ still contains existential quantifiers, $\lforall[x][!A(x,f(x))]$ is not in Skolem normal form.)
~~~~

**Scope**  
Review-time pull request reference yes (#473 L349)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 232 · ES-FORM-05-07 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/syntax-and-semantics/assignments.tex#L349)

## OLP-be0de70cef1

**Reported** · notation

content/first-order-logic/syntax-and-semantics/assignments.tex · line 90

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
So we also have $\langle \Value{t_i}{M}[s_2], \ldots, \Value{t_k}{M}[s_2] \rangle \in \Assign{R}{M}$, and hence $\Sat{M}{\indfrm}[s_2]$.
~~~~

**Correction or proposal**

~~~~text
Replace $\Value{t_i}{M}[s_2]$ with $\Value{t_1}{M}[s_2]$ in the tuple.
~~~~

**Evidence**

~~~~text
In the atomic predicate base case of prop:satindep, the concluding tuple starts with $\Value{t_i}{M}[s_2]$ instead of $\Value{t_1}{M}[s_2]$. (The tuple lists the $k$ term values from index $1$ to $k$ (matching line 86 $\langle \Value{t_1}{M}[s_1], \ldots, \Value{t_k}{M}[s_1] \rangle$); $i$ was only the dummy index in the preceding sentence. Still $t_i$ on line 91 at a699128f.)
~~~~

**Scope**  
Review-time pull request reference yes (#473 L91)

**Attribution**  
bn, ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 227 · BN-SRC-100, F8-MR-EN-091 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/syntax-and-semantics/assignments.tex#L90)

## OLP-53f68c2f8ee

**Reported** · notation

content/first-order-logic/syntax-and-semantics/covered-structures.tex · line 54

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\Value{\times(\Obj{two}, +(\Obj{three},\Obj{zero}))}{M} =\\
~~~~

**Correction or proposal**

~~~~text
Remove trailing '=' on line 54.
~~~~

**Evidence**

~~~~text
Doubled '=' sign across line break in multline* display (= at end of first line and &= at start of aligned block). (Both line 54 end and line 56 start print '='.)
~~~~

**Scope**  
Review-time pull request reference yes (#473 L54)

**Attribution**  
es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 233 · ES-RES-013, F8-MR-EN-089, TR-CARRIED-ES-RES-013 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/syntax-and-semantics/covered-structures.tex#L54)

## OLP-e6435d7a9e7

**Reported** · mathematics

content/first-order-logic/syntax-and-semantics/extensionality.tex · line 10

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Extensionality, sometimes called relevance, can be expressed informally as follows: the only factors that bear upon the satisfaction of !!{formula}~$!A$ in !!a{structure}~$\Struct M$ relative to !!a{variable} assignment~$s$, are the size of the !!{domain} and the assignments made by~$\Struct M$ and~$s$ to the elements of the language that actually appear in~$!A$.
~~~~

**Correction or proposal**

~~~~text
Replace “the size of the domain” by “the domain” in the English introductory explanation. The subsequent formal proposition already requires identical domains.
~~~~

**Evidence**

~~~~text
Domain cardinality together with the same interpretations of the occurring symbols and the same variable assignment does not determine satisfaction in the concrete two-domain example below.
~~~~

**Scope**  
Review-time pull request reference yes (#473 L17)

**Attribution**  
ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 234 · F9-EN-T002-FOL-0165-01, TR-CARRIED-F9-EN-T002-FOL-0165-01 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/syntax-and-semantics/extensionality.tex#L10)

## OLP-12395a10b8d

**Reported** · mathematics

content/first-order-logic/syntax-and-semantics/extensionality.tex · line 104

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Let $\Struct M$ be !!a{structure}, $!A$ !!a{formula}, $t'$~a term, and $s$~a variable assignment. Then $\Sat{M}{\Subst{!A}{t'}{x}}[s]$ iff $\Sat{M}{!A}[\Subst{s}{\Value{t'}{M}[s]}{x}]$.
~~~~

**Correction or proposal**

~~~~text
Require that $t'$ is a term free for $x$ in $!A$.
~~~~

**Evidence**

~~~~text
Proposition prop:ext-formulas omits the hypothesis that the term $t'$ is free for $x$ in $!A$. (By substitution.tex lines 46-48, $\Subst{!A}{t'}{x}$ is only defined when $t'$ is free for $x$ in $!A$; without it, capture breaks the equivalence (e.g. $!A \ident \lexists[y][x \neq y]$, $t' \ident y$ on a 2-element domain). Still omitted at a699128f lines 105-109.)
~~~~

**Scope**  
Review-time pull request reference other lines (#473)

**Attribution**  
bn, es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 237 · BN-SRC-102, ES-FORM-05-09, F8-MR-EN-096, TR-CARRIED-BN-SRC-102 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/syntax-and-semantics/extensionality.tex#L104)

## OLP-1be16af3df4

**Reported** · mathematics

content/first-order-logic/syntax-and-semantics/extensionality.tex · line 40

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
First prove (by induction on~$t$) that for every term, $\Value{t}{M_1}[s] = \Value{t}{M_2}[s]$.
~~~~

**Correction or proposal**

~~~~text
Restrict $t$ to every term occurring in $!A$ (or whose constants and function symbols occur in $!A$).
~~~~

**Evidence**

~~~~text
In the proof sketch of prop:extensionality, English says 'for every term' instead of restricting to terms occurring in $!A$ (or terms whose constants and function symbols occur in $!A$). (prop:extensionality assumes $\Assign{c}{M_1}=\Assign{c}{M_2}$ and $\Assign{f}{M_1}=\Assign{f}{M_2}$ only for symbols occurring in $!A$; for a constant $d$ not in $!A$ with $\Assign{d}{M_1} \neq \Assign{d}{M_2}$, $\Value{d}{M_1}[s] \neq \Value{d}{M_2}[s]$. Still unrestricted on line 40 at a699128f.)
~~~~

**Scope**  
Review-time pull request reference yes (#473 L40)

**Attribution**  
bn, es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 235 · unmarked-extensionality-1, ES-FORM-05-08, F8-MR-EN-094, TR-CARRIED-unmarked-extensionality-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/syntax-and-semantics/extensionality.tex#L40)

## OLP-4db6c607689

**Reported** · notation

content/first-order-logic/syntax-and-semantics/extensionality.tex · line 88

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\Value{\Subst{t}{t'}{x}}{M}[s] = \\ \begin{aligned}[b] & = \Value{\Atom{f}{\Subst{t_1}{t'}{x}, \dots, \Subst{t_n}{t'}{x}}}{M}[s]\\
~~~~

**Correction or proposal**

~~~~text
Remove the redundant '=' at the end of line 88 (or at the start of line 90).
~~~~

**Evidence**

~~~~text
In item 4 of prop:ext-terms, English has a duplicated equals sign: one at the end of line 88 and another at the start of line 90. (Lines 88 and 90 at a699128f both emit '=' between $\Value{\Subst{t}{t'}{x}}{M}[s]$ and $\Value{\Atom{f}{...}}{M}[s]$, typesetting a spurious double equality.)
~~~~

**Scope**  
Review-time pull request reference yes (#473 L88)

**Attribution**  
bn, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 236 · unmarked-extensionality-2, F8-MR-EN-095, TR-CARRIED-unmarked-extensionality-2 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/syntax-and-semantics/extensionality.tex#L88)

## OLP-1bfcd0e5828

**Reported** · mathematics

content/first-order-logic/syntax-and-semantics/formation-sequences.tex · line 181

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Suppose $!A$ has a formation sequence $\tuple{!A_0,\dotsc,!A_n}$. We prove that $!A \in \Frm[L]$ by strong induction on~$n$. Our induction hypothesis is that every string of symbols with a formation sequence of length $m < n$ is in $\Frm[L]$.
~~~~

**Correction or proposal**

~~~~text
Use the explicit at-most-final-index length treatment proposed in PR #473.
~~~~

**Evidence**

~~~~text
The induction hypothesis and final sequence lengths are measured against a last index without accounting for the zero-based first entry.
~~~~

**Scope**  
Review-time pull request reference yes (#473 L185)

**Attribution**  
ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 239 · F8-MR-EN-085 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/syntax-and-semantics/formation-sequences.tex#L181)

## OLP-e647a8a6418

**Reported** · notation

content/first-order-logic/syntax-and-semantics/formation-sequences.tex · line 189

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If $!A$ is atomic then $!A_n \in \Frm[L_0]$. Suppose instead that $!A \equiv (!A_j \land !A_k)$. By \olref[fol][syn][fseq]{lem:fseq-init}, $\tuple{!A_0,\dotsc,!A_j}$ and $\tuple{!A_0,\dotsc,!A_k}$ are formation sequences for $!A_j$ and~$!A_k$, respectively. Since these are proper initial subsequences of the formation sequence for~$!A$, they both have length less than~$n$. Therefore by the induction hypothesis, $!A_j$ and~$!A_k$ are in~$\Frm[L_0]$, and by the definition of !!a{formula}, so is $(!A_j \land !A_k)$.
~~~~

**Correction or proposal**

~~~~text
Replace both occurrences of $\Frm[L_0]$ with $\Frm[L]$.
~~~~

**Evidence**

~~~~text
In the proof of thm:fseq-frm-equiv for an arbitrary language $\Lang L$, English twice writes $\Frm[L_0]$ instead of $\Frm[L]$. (No language $L_0$ is defined anywhere in formation-sequences.tex; the theorem (line 172) and start of the proof (lines 177-185) use $\Lang L$ and $\Frm[L]$. Still $\Frm[L_0]$ on lines 199 and 206 at a699128f.)
~~~~

**Scope**  
Review-time pull request reference yes (#473 L199)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 240 · BN-SRC-091, EFR-092 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/syntax-and-semantics/formation-sequences.tex#L189)

## OLP-6afe4c1dcb4

**Reported** · mathematics

content/first-order-logic/syntax-and-semantics/formation-sequences.tex · line 196

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Suppose instead that $!A \equiv (!A_j \land !A_k)$. By \olref[fol][syn][fseq]{lem:fseq-init}, $\tuple{!A_0,\dotsc,!A_j}$ and $\tuple{!A_0,\dotsc,!A_k}$ are formation sequences for $!A_j$ and~$!A_k$, respectively. Since these are proper initial subsequences of the formation sequence for~$!A$, they both have length less than~$n$.
~~~~

**Correction or proposal**

~~~~text
State the IH in terms of last index $m < n$ (i.e., length $m+1 < n+1$) rather than length $m < n$, and change $\equiv$ to $\ident$ on line 200.
~~~~

**Evidence**

~~~~text
In the proof of thm:fseq-frm-equiv, the strong induction on $n$ for $\tuple{!A_0,\dotsc,!A_n}$ wrongly states the IH for formation sequences of 'length $m < n$' (and claims initial subsequences $\tuple{!A_0,\dotsc,!A_j}$ have 'length less than $n$'), and uses $\equiv$ instead of $\ident$ in the conjunction case (while $!A$ vs $!A_n$ is merely stylistic since $!A \ident !A_n$). (A 0-indexed sequence $\tuple{!A_0,\dotsc,!A_n}$ has length $n+1$; when $j = n-1$ (e.g. $\tuple{P, \lnot P}$ with $n=1, j=0$), $\tuple{!A_0,\dotsc,!A_j}$ has length $n$, NOT less than $n$. Also line 200 uses $\equiv$ instead of syntactic identity $\ident$. Both remain at a699128f.)
~~~~

**Scope**  
Review-time pull request reference yes (#473 L199)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 241 · BN-SRC-092, FR-B-054 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/syntax-and-semantics/formation-sequences.tex#L196)

## OLP-11d9a98802e

**Reported** · notation

content/first-order-logic/syntax-and-semantics/formation-sequences.tex · line 198

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Now we reason by cases. If $!A$ is atomic then $!A_n \in \Frm[L_0]$. Suppose instead that $!A \equiv (!A_j \land !A_k)$. By
~~~~

**Correction or proposal**

~~~~text
Use the intended first-order language subscript at both occurrences, as proposed in PR #473.
~~~~

**Evidence**

~~~~text
Two first-order formation conclusions refer to the propositional language subscript.
~~~~

**Scope**  
Review-time pull request reference yes (#473 L199)

**Attribution**  
ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 242 · F8-MR-EN-086, F8-MR-EN-087 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/syntax-and-semantics/formation-sequences.tex#L198)

## OLP-a3872e116fd

**Reported** · mathematics

content/first-order-logic/syntax-and-semantics/formation-sequences.tex · line 44

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
or $\Lang L$ contains a $k$-ary !!{function}~$f$ and there exist $m_0,\dotsc,m_k < i$ such that $t_i \ident f(t_{m_0},\dotsc,t_{m_k})$.
~~~~

**Correction or proposal**

~~~~text
Use $m_0,\dotsc,m_{k-1} < i$ and $t_i \ident f(t_{m_0},\dotsc,t_{m_{k-1}})$ (or 1-based $m_1,\dotsc,m_k$).
~~~~

**Evidence**

~~~~text
In defn:fseq-trm, a $k$-ary function $f$ is given indices $m_0,\dotsc,m_k$, which supplies $k+1$ arguments instead of $k$. (For $k=1$, $m_0,\dotsc,m_1$ has two indices ($m_0, m_1$), giving a 1-ary function 2 arguments; counting $0..k$ yields $k+1$ terms. Still $m_0,\dotsc,m_k$ on lines 45-46 at a699128f.)
~~~~

**Scope**  
Review-time pull request reference yes (#473 L46)

**Attribution**  
bn, es, ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 238 · BN-SRC-090, EFR-093, FR-B-055, F8-MR-EN-084 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/syntax-and-semantics/formation-sequences.tex#L44)

## OLP-8e425dd00be

**Reported** · mathematics

content/first-order-logic/syntax-and-semantics/intro-semantics.tex · line 18

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
are assigned elements in the domain, !!{function}s are assigned functions from the !!{domain} to itself, and !!{predicate}s are assigned relations on the !!{domain}.  The !!{domain} together with
~~~~

**Correction or proposal**

~~~~text
Use the appropriate Cartesian power of the domain, as proposed in PR #473.
~~~~

**Evidence**

~~~~text
The function interpretation is described as a function from the domain to itself without the Cartesian power required by its arity.
~~~~

**Scope**  
Review-time pull request reference yes (#473 L19)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 243 · F8-MR-EN-088, TR-CARRIED-F8-MR-EN-088 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/syntax-and-semantics/intro-semantics.tex#L18)

## OLP-079a650ccc9

**Reported** · notation

content/first-order-logic/syntax-and-semantics/introduction.tex · line 39

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
functions from the !!{domain} to itself, and !!{predicate}s are
~~~~

**Correction or proposal**

~~~~text
Specify tuples of the appropriate arity from the domain to the domain.
~~~~

**Evidence**

~~~~text
Describes arbitrary n-ary function symbols as interpreted by functions from the domain to itself rather than from n-tuples of the domain to the domain.
~~~~

**Scope**  
Review-time pull request reference yes (#473 L39)

**Attribution**  
tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 244 · GEMINI-TR-EF-016 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/syntax-and-semantics/introduction.tex#L39)

## OLP-eeec4da8f49

**Reported** · notation

content/first-order-logic/syntax-and-semantics/main-operator.tex · line 90

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
$\land$ & conjunction & $(!A \land !B$) \\
~~~~

**Correction or proposal**

~~~~text
Move the closing '$' after ')' to write $(!A \land !B)$.
~~~~

**Evidence**

~~~~text
In tab:main-op, the closing math delimiter '$' precedes the closing parenthesis ')' in $(!A \land !B$). (On line 90 at a699128f, $(!A \land !B$) puts ')' in text mode instead of math mode (unlike line 93 $(!A \liff !B)$).)
~~~~

**Scope**  
Review-time pull request reference other lines (#473)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 245 · BN-SRC-089, unmarked-main-operator-1, TR-CARRIED-BN-SRC-089 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/syntax-and-semantics/main-operator.tex#L90)

## OLP-9e3731946c8

**Reported** · mathematics

content/first-order-logic/syntax-and-semantics/satisfaction.tex · line 31

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The case of the quantifiers here is a bit tricky, as the immediate !!{subformula} of a quantified !!{formula} has a free !!{variable}, and !!{structure}s don't specify the !!{value}s of !!{variable}s.  In order to deal with this difficulty, we also
~~~~

**Correction or proposal**

~~~~text
Use the possibility qualification proposed in PR #473.
~~~~

**Evidence**

~~~~text
The introduction says that the immediate subformula of every quantified formula has a free variable, overlooking vacuous quantification.
~~~~

**Scope**  
Review-time pull request reference yes (#473 L33)

**Attribution**  
ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 246 · F8-MR-EN-090 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/syntax-and-semantics/satisfaction.tex#L31)

## OLP-8c1ca888dcf

**Reported** · wording

content/first-order-logic/syntax-and-semantics/semantic-notions.tex · line 86

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Suppose $c$ does not occur in $!A$ or $\Gamma$. Show that $\Gamma \Entails \lforall[x][!A]$ iff $\Gamma \Entails \Subst{!A}{c}{x}$.
~~~~

**Correction or proposal**

~~~~text
State that $!A$ is a formula with at most $x$ free, $\Gamma$ is a set of sentences, and $c$ is a constant symbol not occurring in $!A$ or $\Gamma$.
~~~~

**Evidence**

~~~~text
Spanish added that $!A$ has at most $x$ free, $\Gamma$ is a set of sentences, and $c$ is a constant symbol. (Entailment \Entails is defined in this section only for sentences, which requires $!A$ to have no free variables other than $x$ and $c$ to be a constant.)
~~~~

**Scope**  
Review-time pull request reference other lines (#473)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 247 · ES-FORM-05-10, TR-CARRIED-ES-FORM-05-10 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/syntax-and-semantics/semantic-notions.tex#L86)

## OLP-51efb3a0349

**Reported** · mathematics

content/first-order-logic/syntax-and-semantics/terms-formulas.tex · line 126

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\tagitem{defTrue}{$\ltrue$ abbreviates \iftag{prvFalse}{$\lnot\lfalse$}{$(!A \lor \lnot !A)$ for some fixed atomic !!{formula}~$!A$}.}{} \tagitem{defFalse}{$\lfalse$ abbreviates \iftag{prvTrue}{$\lnot\ltrue$}{$(!A \land \lnot !A)$ for some fixed atomic !!{formula}~$!A$}.}{}
~~~~

**Correction or proposal**

~~~~text
Require $!A$ to be a fixed sentence (e.g., $\lforall[x][x=x]$) rather than an arbitrary atomic formula.
~~~~

**Evidence**

~~~~text
Unmarked Bengali edit replaced 'atomic !!{formula}' with '!!{sentence}' in the defined-operator abbreviations for $\ltrue$ and $\lfalse$. (In a first-order language with no constant symbols, every atomic formula ($R(t_1,\dots,t_n)$ or $t_1=t_2$) contains a free variable, so $(!A \lor \lnot !A)$ and $(!A \land \lnot !A)$ would have free variables and fail to be sentences; still 'atomic !!{formula}' on lines 131 and 135 at a699128f.)
~~~~

**Scope**  
Review-time pull request reference other lines (#473)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 248 · unmarked-terms-formulas-2 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/syntax-and-semantics/terms-formulas.tex#L126)

## OLP-d071d5a8dc7

**Reported** · mathematics

content/first-order-logic/syntax-and-semantics/terms-formulas.tex · line 129

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\tagitem{defTrue}{$\ltrue$ abbreviates \iftag{prvFalse}{$\lnot\lfalse$}{$(!A \lor \lnot !A)$ for some fixed atomic !!{formula}~$!A$}.}{}
~~~~

**Correction or proposal**

~~~~text
Use a fixed sentence (e.g., $\lforall[x][x = x]$) rather than an arbitrary atomic formula in both defTrue and defFalse.
~~~~

**Evidence**

~~~~text
Spanish replaced "atomic !!{formula}" with "oracion fija" (fixed sentence) in both defTrue and defFalse. (An atomic formula can have free variables (and a constant-free language has no atomic sentences), whereas $\ltrue$ and $\lfalse$ must be sentences.)
~~~~

**Scope**  
Review-time pull request reference other lines (#473)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 249 · ES-FORM-05-11 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/syntax-and-semantics/terms-formulas.tex#L129)

## OLP-68b3822288d

**Reported** · notation

content/first-order-logic/syntax-and-semantics/terms-formulas.tex · line 164

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Officially, however, these are just conventional abbreviations for $\Atom{\Obj A^2_0}{t_1, t_2}$, $\Obj f^2_0(t_1, t_2)$, $\Atom{\Obj A^2_0}{t_1, t_2}$ and $f^1_0(t)$, respectively.
~~~~

**Correction or proposal**

~~~~text
Write $\Obj f^1_0(t)$ to match $\Obj f^2_0(t_1, t_2)$ and $\Atom{\Obj A^2_0}{t_1, t_2}$.
~~~~

**Evidence**

~~~~text
In the list of official object-language abbreviations, $f^1_0(t)$ omits the \Obj macro used on the preceding three object-language symbols. (On line 167 at a699128f, $f^1_0(t)$ lacks \Obj while the immediately preceding official function symbol uses $\Obj f^2_0(t_1, t_2)$ (cf. formation-sequences.tex line 54 $\Obj f^1_0$), typesetting the official object symbol in metavariable italic.)
~~~~

**Scope**  
Review-time pull request reference yes (#473 L167)

**Attribution**  
bn, ta

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 250 · unmarked-terms-formulas-1, GEMINI-TA-EF-002 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/syntax-and-semantics/terms-formulas.tex#L164)

## OLP-c3dd4daf309

**Reported** · wording

content/first-order-logic/syntax-and-semantics/unique-readability.tex · line 52

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
!!{formula}, i.e., every !!{formula} must have exactly one !!{main
~~~~

**Correction or proposal**

~~~~text
Restrict to non-atomic formulas.
~~~~

**Evidence**

~~~~text
States that every formula must have a main operator, overlooking atomic formulas which have no main operator.
~~~~

**Scope**  
Review-time pull request reference yes (#473 L52)

**Attribution**  
tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 251 · GEMINI-TR-EF-017 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/syntax-and-semantics/unique-readability.tex#L52)

## OLP-874b51cca11

**Reported** · mathematics

content/first-order-logic/tableaux/derivations.tex · line 30

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item Every !!{signed formula} in the tree that is not one of the assumptions results from a correct application of an inference rule to !!a{signed formula} in the branch above it.
~~~~

**Correction or proposal**

~~~~text
Allow non-assumption signed formulas to also arise from rules with 0 premises (such as \Cut and reflexivity $\eq$) or 2 premises (such as $\TRule{\True}{\eq}$).
~~~~

**Evidence**

~~~~text
Unmarked Bengali edit added 'or is added by a correct application of the Cut rule' to clause 2 of the definition of a tableau. (In the immediately preceding section tableaux/propositional-rules.tex line 86, OLP explicitly states 'The \Cut{} rule is not applied "to" a previous signed formula'; clause 2 on lines 30-32 at a699128f contradicts that by requiring every non-assumption node to come from applying a rule to a signed formula above it.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L32)

**Attribution**  
bn, es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 252 · unmarked-derivations-1, ES-FORM-05-12, F8-MR-EN-034, TR-CARRIED-unmarked-derivations-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/tableaux/derivations.tex#L30)

## OLP-c7bc7b4672b

**Reported** · mathematics

content/first-order-logic/tableaux/derivations.tex · line 34

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
A branch of !!a{tableau} is \emph{closed} iff it contains both $\sFmla{\True}{!A}$ and~$\sFmla{\False}{!A}$, and \emph{open} otherwise.
~~~~

**Correction or proposal**

~~~~text
Add closure conditions for $\sFmla{\True}{\lfalse}$ under \iftag{prvFalse} and $\sFmla{\False}{\ltrue}$ under \iftag{prvTrue}.
~~~~

**Evidence**

~~~~text
Unmarked Bengali edit added \iftag{prvFalse} and \iftag{prvTrue} branch-closure clauses for $\sFmla{\True}{\lfalse}$ and $\sFmla{\False}{\ltrue}$ in the definition and example. (In open-logic-complete-config.sty, prvFalse is active by default (making $\lfalse$ a primitive atomic sentence), yet tableaux/derivations.tex lines 34-36 and 44-46 allow closure only on complementary pairs $\sFmla{\True}{!A}, \sFmla{\False}{!A}$, so $\sFmla{\False}{\lnot\lfalse}$ reduces to $\sFmla{\True}{\lfalse}$ and cannot close.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L35)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 253 · unmarked-derivations-2, TR-CARRIED-unmarked-derivations-2 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/tableaux/derivations.tex#L34)

## OLP-3bf8b0bab72

**Reported** · mathematics

content/first-order-logic/tableaux/derivations.tex · line 42

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{ex}   Every set of assumptions on its own is !!a{tableau}, but it will   generally not be closed. (Obviously, it is closed only if the   assumptions already contain a pair of !!{signed formula}s   $\sFmla{\True}{!A}$ and~$\sFmla{\False}{!A}$.)
~~~~

**Correction or proposal**

~~~~text
Use a finite set of assumptions in this example, as proposed in PR #474.
~~~~

**Evidence**

~~~~text
The finite tableau example starts from an unrestricted set of assumptions.
~~~~

**Scope**  
Review-time pull request reference yes (#474 L43)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 254 · F8-MR-EN-035, TR-CARRIED-F8-MR-EN-035 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/tableaux/derivations.tex#L42)

## OLP-4b9c068794a

**Reported** · mathematics

content/first-order-logic/tableaux/derivations.tex · line 78

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
This new !!{tableau} now contains additional !!{signed formula}s,   but to only one ($\sFmla{\True}{\lnot !A}$) can we apply a rule (in   this case, the $\TRule{\True}{\lnot}$ rule). This results in the closed   !!{tableau}
~~~~

**Correction or proposal**

~~~~text
Use the specific applicable-rule description proposed in PR #474 without the only-one claim.
~~~~

**Evidence**

~~~~text
The example says there is only one possible further signed formula although the displayed negated formula supports another rule application.
~~~~

**Scope**  
Review-time pull request reference yes (#474 L80)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 255 · F8-MR-EN-036, TR-CARRIED-F8-MR-EN-036 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/tableaux/derivations.tex#L78)

## OLP-ebed0cabe82

**Reported** · notation

content/first-order-logic/tableaux/identity.tex · line 69

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Line~$3$ is the second one, of the form $\sFmla{\True}{!A(s_2)}$---think of $!A(x)$ as $\eq[x][s_1]$, then $!A(s_1)$ is $\eq[s_1][s_1]$ and $!A(s_2)$ is $\eq[s_2][s_1]$.
~~~~

**Correction or proposal**

~~~~text
Change $\sFmla{\True}{!A(s_2)}$ on line 69 to $\sFmla{\True}{!A(s_1)}$.
~~~~

**Evidence**

~~~~text
In the symmetry example, line 3 is wrongly described as having the form $\sFmla{\True}{!A(s_2)}$ instead of $\sFmla{\True}{!A(s_1)}$. (Line 3 of the tableau (line 61) is $\sFmla{\True}{\eq[s_1][s_1]}$, which with $!A(x) = \eq[x][s_1]$ is $\sFmla{\True}{!A(s_1)}$ (and $\TRule{\True}{\eq}$ requires $\sFmla{\True}{\eq[s_1][s_2]}$ and $\sFmla{\True}{!A(s_1)}$ to yield $\sFmla{\True}{!A(s_2)}$). Still $!A(s_2)$ on line 69 at a699128f.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L69)

**Attribution**  
bn, es, ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 256 · EFR-097, FR-B-056, F8-MR-EN-048 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/tableaux/identity.tex#L69)

## OLP-7776966ff27

**Reported** · notation

content/first-order-logic/tableaux/identity.tex · line 81

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
In this !!{tableau}, the first prerequisite !!{formula} of $\TRule{\True}{\eq}$ is line~$3$, $\sFmla{\True}{\eq[s_2][s_3]}$ ($s_2$ plays the role of~$t_1$, and $s_3$ the role of~$t_2$). The second prerequisite, of the form~$\sFmla{\True}{!A(s_2)}$ is line~$2$. Here, think of $!A(x)$ as $\eq[s_1][x]$; that makes $!A(s_2)$ into $\eq[t_1][t_2]$ (i.e., line~$2$) and $!A(s_3)$ into the !!{formula}~$\eq[s_1][s_3]$ in the conclusion.
~~~~

**Correction or proposal**

~~~~text
Use the actual second-line equality, as proposed in PR #474.
~~~~

**Evidence**

~~~~text
The transitivity explanation names an equality different from the second line used by the derivation.
~~~~

**Scope**  
Review-time pull request reference yes (#474 L89)

**Attribution**  
ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 257 · F8-MR-EN-049 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/tableaux/identity.tex#L81)

## OLP-a60bc099734

**Reported** · notation

content/first-order-logic/tableaux/identity.tex · line 88

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Here, think of $!A(x)$ as $\eq[s_1][x]$; that makes $!A(s_2)$ into $\eq[t_1][t_2]$ (i.e., line~$2$) and $!A(s_3)$ into the !!{formula}~$\eq[s_1][s_3]$ in the conclusion.
~~~~

**Correction or proposal**

~~~~text
Replace $\eq[t_1][t_2]$ with $\eq[s_1][s_2]$.
~~~~

**Evidence**

~~~~text
In the transitivity example, after setting $!A(x) = \eq[s_1][x]$, English wrongly writes that $!A(s_2)$ is $\eq[t_1][t_2]$ instead of $\eq[s_1][s_2]$. (Substituting $s_2$ for $x$ in $\eq[s_1][x]$ gives $\eq[s_1][s_2]$, which is line 2 of the tableau (line 77); $\eq[t_1][t_2]$ is a leftover schematic typo still on line 89 at a699128f.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L89)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 258 · BN-SRC-056, EFR-098, FR-B-057 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/tableaux/identity.tex#L88)

## OLP-273e959b1b9

**Reported** · notation

content/first-order-logic/tableaux/proof-theoretic-notions.tex · line 104

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If $\Gamma \Proves !A$ then there are $!D_1$, \dots, $!D_m \subseteq \Gamma$ such that
~~~~

**Correction or proposal**

~~~~text
Enclose the list in braces as $\{!D_1, \dots, !D_m\} \subseteq \Gamma$ (or write $!D_1, \dots, !D_m \in \Gamma$).
~~~~

**Evidence**

~~~~text
In the proof of prop:transitivity, English applies $\subseteq$ directly to a bare list of sentences $!D_1, \dots, !D_m$ without set braces. ($!D_1, \dots, !D_m$ are individual sentences, not a set, so writing $!D_1, \dots, !D_m \subseteq \Gamma$ is a type error (contrast line 100 $\{!C_1, \dots, !C_n\} \subseteq \Delta$). Still unbraced on line 105 at a699128f.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L105)

**Attribution**  
bn, es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 259 · BN-SRC-049, EFR-099, FR-B-058, F8-MR-EN-040, TR-CARRIED-BN-SRC-049 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/tableaux/proof-theoretic-notions.tex#L104)

## OLP-b937b851f06

**Reported** · mathematics

content/first-order-logic/tableaux/proof-theoretic-notions.tex · line 124

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Since there is a closed !!{tableau} for these assumptions, we can attach it to that branch; every branch through $\sFmla{\True}{!A}$ closes.
~~~~

**Correction or proposal**

~~~~text
Under \iftag{FOL}, note that eigenvariables in the attached tableaux are renamed if necessary to avoid occurring in the other assumptions.
~~~~

**Evidence**

~~~~text
Unmarked Bengali \iftag{FOL} addition noted that eigenvariable constants in the attached tableaux must be renamed if needed so they do not clash with the newly merged assumptions. (In FOL tableaux, an eigenvariable constant $a$ used in the closed tableau for $\{\sFmla{\False}{!B}, \sFmla{\True}{!A}, \sFmla{\True}{!C_1}, \dots, \sFmla{\True}{!C_n}\}$ may occur in $!D_1,\dots,!D_m$; attaching the tableau verbatim below $\sFmla{\True}{!D_i}$ violates the freshness condition. Still unmentioned at a699128f lines 124-132.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L124)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 260 · unmarked-proof-theoretic-notions-1, TR-CARRIED-unmarked-proof-theoretic-notions-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/tableaux/proof-theoretic-notions.tex#L124)

## OLP-0c621bdf6d2

**Reported** · mathematics

content/first-order-logic/tableaux/propositional-rules.tex · line 89

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
not using \Cut---but it allows us to combine !!{tableau}s in a convenient way. \end{document}
~~~~

**Correction or proposal**

~~~~text
Add rules/closure clauses for primitive $\lfalse$ under \iftag{prvFalse} (and $\ltrue, \liff$ under \iftag{prvTrue}, \iftag{prvIff}).
~~~~

**Evidence**

~~~~text
Unmarked Bengali addition appended \iftag{prvFalse}, \iftag{prvTrue}, and \iftag{prvIff} subsections because upstream tableaux/propositional-rules.tex gives rules only for $\lnot, \land, \lor, \lif, \Cut$. (open-logic-complete-config.sty enables prvFalse by default, making $\lfalse$ a primitive atomic formula in the complete build, yet tableaux/propositional-rules.tex at a699128f provides no rule or closure condition for $\lfalse$ (nor $\ltrue, \liff$ if their tags are enabled).)
~~~~

**Scope**  
Review-time pull request reference other lines (#474)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 261 · unmarked-propositional-rules-1, TR-CARRIED-unmarked-propositional-rules-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/tableaux/propositional-rules.tex#L89)

## OLP-fec1b76a405

**Reported** · mathematics

content/first-order-logic/tableaux/provability-consistency.tex · line 16

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
They are independently interesting, but each will play a role in the proof of the completeness theorem.
~~~~

**Correction or proposal**

~~~~text
Under \iftag{FOL}, note that eigenvariables in combined tableaux are renamed if necessary so they do not occur in the merged assumptions.
~~~~

**Evidence**

~~~~text
Unmarked Bengali \iftag{FOL} addition noted that colliding eigenvariables must be renamed before combining two first-order tableaux. (In prop:provability-contr (lines 33-35) and prop:provability-exhaustive (lines 122-134), attaching a closed tableau for $\Gamma_0$ below assumptions from $\Gamma_1$ violates the FOL eigenvariable condition if an eigenvariable occurs in $\Gamma_1$. Still unmentioned at a699128f.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L33)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 262 · unmarked-provability-consistency-1, TR-CARRIED-unmarked-provability-consistency-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/tableaux/provability-consistency.tex#L16)

## OLP-7d32ac6d2ed

**Reported** · notation

content/first-order-logic/tableaux/provability-consistency.tex · line 25

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
There are finite $\Gamma_0 = \{!B_1, \dots, !B_n\}$ and $\Gamma_1 =\{!C_1, \dots, !C_n\} \subseteq \Gamma$ such that
~~~~

**Correction or proposal**

~~~~text
Change $\{!C_1, \dots, !C_n\}$ to $\{!C_1, \dots, !C_m\}$.
~~~~

**Evidence**

~~~~text
In prop:provability-contr, $\Gamma_1$ is written $\{!C_1, \dots, !C_n\}$ with index $n$ instead of $m$, conflicting with line 31 ($!C_m$) and forcing $|\Gamma_1| = |\Gamma_0|$. (Line 31 immediately displays $\sFmla{\True}{!C_1}, \dots, \sFmla{\True}{!C_m}$, and the two finite subsets need not have the same size. Still $!C_n$ on line 26 at a699128f.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L26)

**Attribution**  
bn, es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 263 · BN-SRC-050, EFR-102, FR-B-059, F8-MR-EN-041, TR-CARRIED-BN-SRC-050 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/tableaux/provability-consistency.tex#L25)

## OLP-6d9ac60aeeb

**Reported** · mathematics

content/first-order-logic/tableaux/provability-consistency.tex · line 86

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Replace the assumption \sFmla{\False}{!A} by \sFmla{\True}{\lnot !A}, and insert the conclusion of \TRule{\True}{\lnot} applied to \sFmla{\False}{!A} after the assumptions. Any !!{sentence} in the !!{tableau} justified by appeal to line~$1$ in the old !!{tableau} is now justified by appeal to line~$n+1$.
~~~~

**Correction or proposal**

~~~~text
Change '\sFmla{\False}{!A}' to '\sFmla{\True}{\lnot !A}', 'line~$n+1$' to 'line~$n+2$', and 'can applying' to 'can apply'.
~~~~

**Evidence**

~~~~text
In prop:explicit-inc, \TRule{\True}{\lnot} is wrongly applied to \sFmla{\False}{!A} (as in BN-SRC-051) and the inserted line after the $n+1$ assumptions is wrongly numbered $n+1$ instead of $n+2$; also line 138 has the grammar typo 'we can applying'. (There are $n+1$ assumptions (line 1 is \sFmla{\True}{\lnot !A}, lines $2..n+1$ are \sFmla{\True}{!B_1}..\sFmla{\True}{!B_n}), so the line inserted after them is line $n+2$, not $n+1$; all three slips remain on lines 92, 95, and 138 at a699128f.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L92)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 264 · EFR-103, FR-B-060, TR-CARRIED-EFR-103 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/tableaux/provability-consistency.tex#L86)

## OLP-9044d41e545

**Reported** · mathematics

content/first-order-logic/tableaux/provability-consistency.tex · line 89

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Replace the assumption \sFmla{\False}{!A} by \sFmla{\True}{\lnot !A}, and insert the conclusion of \TRule{\True}{\lnot} applied to \sFmla{\False}{!A} after the assumptions.
~~~~

**Correction or proposal**

~~~~text
Change 'applied to \sFmla{\False}{!A}' to 'applied to \sFmla{\True}{\lnot !A}'.
~~~~

**Evidence**

~~~~text
In prop:explicit-inc, English says \TRule{\True}{\lnot} is applied to \sFmla{\False}{!A} instead of \sFmla{\True}{\lnot !A}. (\TRule{\True}{\lnot} takes premise \sFmla{\True}{\lnot !A} and produces conclusion \sFmla{\False}{!A}; applying it to \sFmla{\False}{!A} is ill-typed. Still \sFmla{\False}{!A} on line 92 at a699128f.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L92)

**Attribution**  
bn, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 265 · BN-SRC-051, F8-MR-EN-042, TR-CARRIED-BN-SRC-051 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/tableaux/provability-consistency.tex#L89)

## OLP-77ce6b99992

**Reported** · notation

content/first-order-logic/tableaux/provability-propositional.tex · line 43

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
[\sFmla{\True{\formula{A}}},just={\TRule{\True}{\land}[2]} [\sFmla{\True{\formula{B}}},just={\TRule{\True}{\land}[2]}, close
~~~~

**Correction or proposal**

~~~~text
Write \sFmla{\True}{\formula{A}} and \sFmla{\True}{\formula{B}} in the four conjunction-tree calls (lines 43-44 and 53-54).
~~~~

**Evidence**

~~~~text
Claims eight \sFmla calls (four in the two conjunction trees and four in the two disjunction trees) nest the formula inside the first argument (\sFmla{\True{\formula{A}}}) instead of passing two separate arguments. (At a699128f, the four disjunction-tree calls (lines 106-107, 116-117) are already fixed, but the four conjunction-tree calls (lines 43-44, 53-54) still have malformed \sFmla{\True{\formula{A}}} and \sFmla{\True{\formula{B}}}, passing one argument to 2-arg \sFmla and squishing the formula into the sign box.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L43)

**Attribution**  
bn, es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 266 · BN-SRC-053, EFR-104, FR-B-061, F8-MR-EN-043, TR-CARRIED-BN-SRC-053, GEMINI-TR-EF-011 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/tableaux/provability-propositional.tex#L43)

## OLP-06f083abb56

**Reported** · mathematics

content/first-order-logic/tableaux/provability-quantifiers.tex · line 58

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{prop} \ollabel{prop:provability-quantifiers} \begin{tagenumerate}{prvEx,prvAll} \tagitem{prvEx}{$!A(t) \Proves \lexists[x][!A(x)]$.}{} \tagitem{prvAll}{$\lforall[x][!A(x)] \Proves !A(t)$.}{} \end{tagenumerate} \end{prop}
~~~~

**Correction or proposal**

~~~~text
State that term scope explicitly in the English proposition after review.
~~~~

**Evidence**

~~~~text
The tableau quantifier proposition does not repeat the closed-term hypothesis of its sentence-based rule.
~~~~

**Scope**  
No pull request matched in the review.

**Attribution**  
ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 267 · F8-MR-EN-044 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/tableaux/provability-quantifiers.tex#L58)

## OLP-e3d86a51720

**Reported** · mathematics

content/first-order-logic/tableaux/provability-quantifiers.tex · line 64

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\tagitem{prvEx}{$!A(t) \Proves \lexists[x][!A(x)]$.}{} \tagitem{prvAll}{$\lforall[x][!A(x)] \Proves !A(t)$.}{}
~~~~

**Correction or proposal**

~~~~text
Add "Let $t$ be a closed term and $!A(x)$ a formula with at most $x$ free." before the list (matching prop:quant-terms).
~~~~

**Evidence**

~~~~text
Spanish added a hypothesis line stating that $t$ is a closed term and $!A(x)$ has at most $x$ free. (Tableau rules \TRule{\False}{\lexists} and \TRule{\True}{\lforall} require $t$ to be a closed term and the assumptions to be sentences.)
~~~~

**Scope**  
No pull request matched in the review.

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 268 · ES-FORM-05-13 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/tableaux/provability-quantifiers.tex#L64)

## OLP-6f84d4aa6a5

**Reported** · mathematics

content/first-order-logic/tableaux/proving-things-quant.tex · line 128

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If we now apply $\TRule{\False}{\lexists}$ to line~$1$ or $\TRule{\True}{\lforall}$ to line~$3$, we have to decide which term~$t$ to substitute for~$x$. Since there is no eigenvariable condition for these rules, we can pick any term we like. In some cases we may even
~~~~

**Correction or proposal**

~~~~text
State the required closed-term scope in these English instructions after review.
~~~~

**Evidence**

~~~~text
The tableau proof-search text allows unrestricted or merely suitable terms without repeating the standing closed-term restriction.
~~~~

**Scope**  
Review-time pull request reference other lines (#474)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 270 · F8-MR-EN-038, TR-CARRIED-F8-MR-EN-038 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/tableaux/proving-things-quant.tex#L128)

## OLP-66dc126e194

**Reported** · mathematics

content/first-order-logic/tableaux/proving-things-quant.tex · line 260

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Both new !!{signed formula}s require rules with eigenvariable conditions, so these should be next:
~~~~

**Correction or proposal**

~~~~text
Note that both branches already close at line 5 (left via lines 1 and 5, right via lines 4 and 5), or adjust the example so quantifier rules are actually needed to close them.
~~~~

**Evidence**

~~~~text
Spanish noted that both branches are already closed at line 5 before continuing with the quantifier rules for illustration. (The left branch already contains both \sFmla{\True}{\lforall[x][!A(x)]} (line 1) and \sFmla{\False}{\lforall[x][!A(x)]} (line 5), and similarly lines 4 and 5 on the right.)
~~~~

**Scope**  
Review-time pull request reference other lines (#474)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 271 · ES-FORM-05-14, TR-CARRIED-ES-FORM-05-14 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/tableaux/proving-things-quant.tex#L260)

## OLP-9fb9dd7bfb9

**Reported** · notation

content/first-order-logic/tableaux/proving-things-quant.tex · line 280

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
To close the branches, we have to use the !!{signed formula}s on lines $1$ and~$3$. The corresponding rules (\TRule{\True}{\lforall} and \TRule{\False}{\lexists}) don't have eigenvariable conditions,
~~~~

**Correction or proposal**

~~~~text
Change 'lines $1$ and~$3$' to 'lines $1$ and~$4$'.
~~~~

**Evidence**

~~~~text
In the final worked example, English says the reusable signed formulas are on lines $1$ and $3$, whereas $\sFmla{\False}{\lexists[y][!B(y)]}$ is on line $4$ (line $3$ is the already-checked negation). (In the immediately following tableau (lines 286-314), line 3 is $\sFmla{\True}{\lnot\lexists[y][!B(y)]}$ (checked), line 4 is $\sFmla{\False}{\lexists[y][!B(y)]}$, and line 306 justifies \TRule{\False}{\lexists} with $[4]$. Still '$3$' on line 281 at a699128f.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L281)

**Attribution**  
bn, es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 272 · BN-SRC-048, ES-FORM-05-15, F8-MR-EN-039, TR-CARRIED-BN-SRC-048 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/tableaux/proving-things-quant.tex#L280)

## OLP-1cb99ed4757

**Reported** · mathematics

content/first-order-logic/tableaux/proving-things-quant.tex · line 39

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The next line to deal with is~$2$. We use $\TRule{\True}{\lexists}$. This requires a new !!{constant}; since no !!{constant}s yet occur, we can pick any one, say,~$a$.
~~~~

**Correction or proposal**

~~~~text
Check freshness against the actual branch, as proposed in PR #474.
~~~~

**Evidence**

~~~~text
The fresh-constant explanation asserts that no constants occur in a formula whose schematic matrix can contain constants.
~~~~

**Scope**  
Review-time pull request reference yes (#474 L40)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 269 · F8-MR-EN-037, TR-CARRIED-F8-MR-EN-037 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/tableaux/proving-things-quant.tex#L39)

## OLP-a7334904416

**Reported** · mathematics

content/first-order-logic/tableaux/proving-things.tex · line 42

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Once !!a{signed formula} has had the corresponding rule applied in every open branch, we will not have to return to it and apply the rule again.
~~~~

**Correction or proposal**

~~~~text
Qualify the claim (e.g., under \iftag{FOL}) as applying to propositional rules, not to $\TRule{\True}{\lforall}$ and $\TRule{\False}{\lexists}$.
~~~~

**Evidence**

~~~~text
Unmarked Bengali edit restricted this claim to propositional-connective signed formulas and added a sentence noting that FOL $\TRule{\True}{\lforall}$ and $\TRule{\False}{\lexists}$ may need to be applied multiple times. (proving-things.tex is included in FOL builds (line 10 \olfileid{fol}{tab}{pro}), where the very next section proving-things-quant.tex lines 132-133 and 153-154 explicitly notes that $\sFmla{\True}{\lforall[x][!A(x)]}$ and $\sFmla{\False}{\lexists[x][!A(x)]}$ are not checked off because their rules may have to be applied repeatedly. Still unqualified on lines 42-44 at a699128f.)
~~~~

**Scope**  
No pull request matched in the review.

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 273 · unmarked-proving-things-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/tableaux/proving-things.tex#L42)

## OLP-dbe21a9eec9

**Reported** · notation

content/first-order-logic/tableaux/quantifier-rules.tex · line 12

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{defish} \AxiomC{\sFmla{\True}{\lforall[x][!A(x)]}} \RightLabel{\TRule{\True}{\forall}} \UnaryInfC{\sFmla{\True}{!A(t)}} \DisplayProof \hfill \AxiomC{\sFmla{\False}{\lforall[x][!A(x)]}} \RightLabel{\TRule{\False}{\lforall}} \UnaryInfC{\sFmla{\False}{!A(a)}} \DisplayProof \end{defish} In \TRule{\True}{\lforall}, $t$ is a closed term (i.e., one without variables). In \TRule{\False}{\lforall}, $a$~is !!a{constant} which must not occur anywhere in the branch above \TRule{\False}{\lforall} rule. We call $a$ the \emph{eigenvariable} of the \TRule{\False}{\forall} inference.
~~~~

**Correction or proposal**

~~~~text
Replace \TRule{\True}{\forall} (line 17) and \TRule{\False}{\forall} (line 31) with \TRule{\True}{\lforall} and \TRule{\False}{\lforall}.
~~~~

**Evidence**

~~~~text
Two universal tableau rule labels use raw \forall instead of OpenLogic's configurable universal quantifier macro \lforall. (Every other universal rule label in quantifier-rules.tex (lines 22, 27, 28, 29, 54, 71, 76, 80, 82, 98) uses \lforall; raw \forall ignores OLP's configurable quantifier notation.)
~~~~

**Scope**  
No pull request matched in the review.

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 274 · BN-SRC-044 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/tableaux/quantifier-rules.tex#L12)

## OLP-ba50f31e5ce

**Reported** · mathematics

content/first-order-logic/tableaux/quantifier-rules.tex · line 80

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
In \TRule{\True}{\lforall} and \TRule{\False}{\lexists} there are no restrictions on the term~$t$.
~~~~

**Correction or proposal**

~~~~text
Specify that there are no further restrictions on the closed term t (beyond being a closed term).
~~~~

**Evidence**

~~~~text
Claiming there are no restrictions on the term t contradicts the earlier requirement in the same section that t must be a closed term (without free variables). (Lines 27 and 49 require t to be a closed term so that tableau nodes remain sentences; saying 'no restrictions on the term t' literally permits open terms containing free variables.)
~~~~

**Scope**  
No pull request matched in the review.

**Attribution**  
bn, ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 275 · BN-SRC-045, F8-MR-EN-033 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/tableaux/quantifier-rules.tex#L80)

## OLP-d60386f88cf

**Reported** · mathematics

content/first-order-logic/tableaux/rules-and-proofs.tex · line 32

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Each !!{signed formula} in the tree is either an \emph{assumption} (which are listed at the very top of the tree), or it is obtained from !!a{signed formula} above it by one of a number of rules of inference.
~~~~

**Correction or proposal**

~~~~text
Qualify the dichotomy to allow signed formulas introduced by the premise-free \Cut rule.
~~~~

**Evidence**

~~~~text
Unmarked Bengali addition notes that a signed formula may also be introduced by the zero-premise Cut rule, which is not applied to any signed formula above it. (propositional-rules.tex lines 77-88 explicitly include \Cut in this tableau system and state that \Cut 'is not applied "to" a previous signed formula', contradicting the universal claim here.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L31)

**Attribution**  
bn, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 276 · unmarked-rules-and-proofs.tex-1, F8-MR-EN-032, TR-CARRIED-unmarked-rules-and-proofs.tex-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/tableaux/rules-and-proofs.tex#L32)

## OLP-2e9fd43070e

**Reported** · mathematics

content/first-order-logic/tableaux/rules-and-proofs.tex · line 44

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
A branch is \emph{closed} when it contains both $\sFmla{\True}{!A}$ and $\sFmla{\False}{!A}$.
~~~~

**Correction or proposal**

~~~~text
Under \iftag{prvFalse} also close any branch containing \sFmla{\True}{\lfalse}, and under \iftag{prvTrue} also close any branch containing \sFmla{\False}{\ltrue} (with matching updates in derivations.tex and soundness.tex).
~~~~

**Evidence**

~~~~text
Unmarked Bengali addition adds \iftag{prvFalse} closure on \sFmla{\True}{\lfalse} and \iftag{prvTrue} closure on \sFmla{\False}{\ltrue}, which are missing from the upstream definition of a closed branch. (open-logic-complete-config.sty leaves prvFalse enabled, and completeness/construction-of-model.tex line 173 requires {\lfalse} to be inconsistent; without closing on \sFmla{\True}{\lfalse}, {\sFmla{\True}{\lfalse}} has no closed tableau and completeness fails for \lfalse.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L45)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 277 · unmarked-rules-and-proofs.tex-2, TR-CARRIED-unmarked-rules-and-proofs.tex-2 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/tableaux/rules-and-proofs.tex#L44)

## OLP-adc67c2f830

**Reported** · notation

content/first-order-logic/tableaux/soundness-identity.tex · line 30

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If the branch is expanded using $\TRule{\True}{\eq}$, we add a signed !!{formula}~$\sFmla{S}{!A(t_2)}$,
~~~~

**Correction or proposal**

~~~~text
Change $\sFmla{S}{!A(t_2)}$ to $\sFmla{\True}{!A(t_2)}$.
~~~~

**Evidence**

~~~~text
In the soundness case for the true-identity rule \TRule{\True}{\eq}, the added signed formula uses an arbitrary sign metavariable S instead of \True. (The paragraph proves specifically the \TRule{\True}{\eq} case (using \sFmla{\True}{!A(t_1)} and proving \Sat{M}{!A(t_2)}) while leaving \TRule{\False}{\eq} to the final sentence; \TRule{\True}{\eq} always adds \sFmla{\True}{!A(t_2)}.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L31)

**Attribution**  
bn, es, ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 278 · BN-SRC-057, EFR-108, FR-B-063, F8-MR-EN-050 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/tableaux/soundness-identity.tex#L30)

## OLP-1f33a1d82cb

**Reported** · notation

content/first-order-logic/tableaux/soundness.tex · line 119

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item The branch is expanded by applying $\TRule{\True}{\lforall}$ to $\sFmla{\True}{\lforall[x][!B(x)]} \in \Gamma$: This results in a new !!{signed formula}~$\sFmla{\True}{!A(t)}$ on the branch. Suppose $\Sat{M}{\Gamma}$, in particular, $\Sat{M}{\lforall[x][!A(x)]}$. By \olref[syn][sem]{prop:quant-terms}, $\Sat{M}{!A(t)}$. Consequently, $\Struct{M}$ satisfies $\sFmla{\True}{!A(t)}$. \item The branch is expanded by applying $\TRule{\False}{\lforall}$ to $\sFmla{\False}{\lforall[x][!B(x)]} \in \Gamma$: This results in a new !!{signed formula}~$\sFmla{\False}{!A(a)}$ where $a$ is !!a{constant} not occurring in~$\Gamma$.
~~~~

**Correction or proposal**

~~~~text
Use a single schema metavariable (!A throughout, or !B throughout) in items 6 and 7.
~~~~

**Evidence**

~~~~text
In both universal-quantifier cases (items 6 and 7 of the non-splitting soundness cases), the same formula schema switches inconsistently between !B(x) and !A(x). (In item 6, \TRule{\True}{\lforall} applied to \lforall[x][!B(x)] yields !B(t), not !A(t); in item 7, \Sat/{M}{!B(x)}[s] cannot yield \Sat/{M'}{!A(x)}[s] by extensionality unless !A and !B are the same formula.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L129)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 282 · BN-SRC-055, EFR-109, TR-CARRIED-BN-SRC-055 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/tableaux/soundness.tex#L119)

## OLP-414bcd5d7c3

**Reported** · notation

content/first-order-logic/tableaux/soundness.tex · line 128

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
$\sFmla{\True}{\lforall[x][!B(x)]} \in \Gamma$: This results in a
~~~~

**Correction or proposal**

~~~~text
Use one matrix consistently; PR #474 uses its second matrix name throughout, while the former Marathi repair used the first.
~~~~

**Evidence**

~~~~text
The quantifier witness proof mixes two matrix letters across the same inference argument.
~~~~

**Scope**  
Review-time pull request reference yes (#474 L129)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 283 · F8-MR-EN-047, TR-CARRIED-F8-MR-EN-047 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/tableaux/soundness.tex#L128)

## OLP-c5729bc26bf

**Reported** · notation

content/first-order-logic/tableaux/soundness.tex · line 132

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The branch is expanded by applying $\TRule{\False}{\lforall}$ to $\sFmla{\False}{\lforall[x][!B(x)]} \in \Gamma$: This results in a new !!{signed formula}~$\sFmla{\False}{!A(a)}$ where $a$ is !!a{constant} not occurring in~$\Gamma$. Since $\Gamma$ is satisfiable, there is a $\Struct{M}$ such that $\Sat{M}{\Gamma}$, in particular $\Sat/{M}{\lforall[x][!B(x)]}$. We have to show that $\Gamma \cup \{\sFmla{\False}{!A(a)}\}$ is satisfiable.
~~~~

**Correction or proposal**

~~~~text
Replace all five occurrences of $!B(x)$ in items 6 and 7 (lines 128, 136, 140, 144, 145) with $!A(x)$.
~~~~

**Evidence**

~~~~text
FR-B-064 unified five mismatched $!B(x)$ occurrences to $!A(x)$ across the \TRule{\True}{\lforall} and \TRule{\False}{\lforall} cases. (Both universal-rule cases switch between $!B(x)$ in the premise and $!A(t)$, $!A(a)$, $!A(x)$ in the conclusion and proof steps.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L131)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 284 · FR-B-064, TR-CARRIED-FR-B-064 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/tableaux/soundness.tex#L132)

## OLP-03288c1c8d6

**Reported** · notation

content/first-order-logic/tableaux/soundness.tex · line 35

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
We will first define what it means for !!a{signed formula} to be satisfied in a structure, and then show that if a !!{tableau} is closed, no structure satisfies all its assumptions.
~~~~

**Correction or proposal**

~~~~text
Replace the three unconditional 'structure' occurrences (lines 36, 37, 70) with \iftag{FOL}{!!a{structure}}{!!a{valuation}} / \iftag{FOL}{!!{structure}}{!!{valuation}}.
~~~~

**Evidence**

~~~~text
Three generic prose occurrences in this shared FOL/PL file hardcode 'structure' instead of conditionalizing on \iftag{FOL}{!!a{structure}}{!!a{valuation}}. (soundness.tex is shared by FOL and PL (lines 9-11) and already uses \iftag{FOL}{!!{structure}}{!!{valuation}} on lines 42, 49, and 219; in PL builds (notFOL), structures are undefined and valuations are used instead.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L36)

**Attribution**  
bn, es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 279 · EFR-110, FR-B-065, F8-MR-EN-045, TR-CARRIED-EFR-110 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/tableaux/soundness.tex#L35)

## OLP-0c01a611d2e

**Reported** · mathematics

content/first-order-logic/tableaux/soundness.tex · line 79

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Let $\Gamma$ be the set of !!{signed formula}s on that branch, and let $\sFmla{S}{!A} \in \Gamma$ be the !!{signed formula} to which the rule is applied. If the rule does not result in a split branch, we have to show that the extended branch, i.e., $\Gamma$ together with the conclusions of the rule, is still satisfiable. If the rule results in a split branch, we have to show that at least one of the two resulting branches is satisfiable.
~~~~

**Correction or proposal**

~~~~text
Add the Cut treatment proposed in PR #474.
~~~~

**Evidence**

~~~~text
The soundness paragraph says every rule adds formulas under the ordinary principal-formula pattern without an explicit Cut case.
~~~~

**Scope**  
Review-time pull request reference yes (#474 L83)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 280 · F8-MR-EN-046, TR-CARRIED-F8-MR-EN-046 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/tableaux/soundness.tex#L79)

## OLP-4166c1b190d

**Reported** · mathematics

content/first-order-logic/tableaux/soundness.tex · line 82

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Let $\Gamma$ be the set of !!{signed formula}s on that branch, and let $\sFmla{S}{!A} \in \Gamma$ be the !!{signed formula} to which the rule is applied.
~~~~

**Correction or proposal**

~~~~text
Qualify 'let \sFmla{S}{!A} \in \Gamma be the signed formula to which the rule is applied' as applying to rules other than \Cut.
~~~~

**Evidence**

~~~~text
Unmarked Bengali addition inserted 'other than Cut' because the premise-free \Cut rule is proved in split-branch case 4 (line 182) without being applied to any signed formula \sFmla{S}{!A} \in \Gamma. (Line 182 of the very same proof handles the \Cut rule, which propositional-rules.tex line 86 explicitly states is not applied to any previous signed formula in \Gamma.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L83)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 281 · unmarked-soundness.tex-2, ES-FORM-05-16, TR-CARRIED-unmarked-soundness.tex-2 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/tableaux/soundness.tex#L82)

## OLP-3105eb5c41c

**Reported** · wording

content/first-order-logic/tableaux/tableaux.tex · line 15

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
To include or exclude material relevant to natural deduction as a proof system, use the ``prfTab'' tag.
~~~~

**Correction or proposal**

~~~~text
Replace 'natural deduction' with 'tableaux' on line 15.
~~~~

**Evidence**

~~~~text
The chapter editorial note misidentifies the 'prfTab' tag as controlling material relevant to 'natural deduction' instead of 'tableaux'. (The file is content/first-order-logic/tableaux/tableaux.tex (chapter 'Tableaux'), and 'prfTab' is the tableaux tag (whereas natural deduction uses 'prfND'); this is a clear copy-paste slip.)
~~~~

**Scope**  
Review-time pull request reference yes (#474 L15)

**Attribution**  
bn, es, ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 285 · BN-SRC-043, EFR-111, FR-B-066, F8-MR-EN-031 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/first-order-logic/tableaux/tableaux.tex#L15)
