# Open Logic Project · Applied modal logic

Open Logic Project contributors

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

12 reported

## OLP-6b471b4694a

**Reported** · notation

content/applied-modal-logic/epistemic-logic/bisimulations.tex · line 37

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item For all agents $a \in A$ and worlds $v_1 \in W_1$, if $R_{1_a} w_1 v_1$ then there is some $v_2 \in W_2$ such that $R_{2_a} w_2 v_2$, and $\tuple{v_1, v_2} \in \mathcal{R}$. \item For all agents $a \in A$ and worlds $v_2 \in W_2$, if $R_{2_a} w_2 v_2$ then there is some $v_1 \in W_1$ such that $R_{1_a} w_1 v_1$, and $\tuple{v_1, v_2} \in \mathcal{R}$.
~~~~

**Correction or proposal**

~~~~text
Replace $a \in A$ with $a \in G$ in items 2 and 3 of Definition (Bisimulation).
~~~~

**Evidence**

~~~~text
The forth and back clauses of the bisimulation definition quantify over agents $a \in A$, where $A$ is never defined as the set of agents (the chapter denotes the agent set by $G$, and $A$ is used for a formula on line 21). (In language-epistemic-logic.tex (L14) and relational-models.tex (L20, L32), the set of agent symbols is $G$; $A$ is unbound as an agent set in bisimulations.tex and clashes with formula $A$ on L21.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L39)

**Attribution**  
bn, es, ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1 · BN-SRC-750, EFR-002, FR-B-001, F9-EN-M22-001, TR-CARRIED-BN-SRC-750 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/applied-modal-logic/epistemic-logic/bisimulations.tex#L37)

## OLP-8c78da4549b

**Reported** · mathematics

content/applied-modal-logic/epistemic-logic/language-epistemic-logic.tex · line 73

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Where $G' \subseteq G$, we define $\EKnows_{G'} !A$ as an abbreviation for \[\bigwedge_{b \in G'} \Knows_b !A.\]
~~~~

**Correction or proposal**

~~~~text
Restrict $G' \subseteq G$ to be finite (and note the empty-group convention or require $G'$ finite nonempty) for the conjunctive abbreviation in the finitary language.
~~~~

**Evidence**

~~~~text
Defines $\EKnows_{G'} !A$ as a conjunctive abbreviation $\bigwedge_{b \in G'} \Knows_b !A$ for any subset $G' \subseteq G$ without requiring $G'$ (or $G$) to be finite, even though $G$ was introduced as an arbitrary set and formulas are finitary. (L14 introduces $G$ as an arbitrary set of agent-symbols and L35-65 define finitary formulas using binary $\land$ only; if $G'$ is infinite, $\bigwedge_{b \in G'} \Knows_b !A$ is not a formula of the defined language.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L73)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 2 · BN-SRC-747 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/applied-modal-logic/epistemic-logic/language-epistemic-logic.tex#L73)

## OLP-4c7071a3147

**Reported** · mathematics

content/applied-modal-logic/epistemic-logic/properties-accessibility.tex · line 73

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Both of these seem to admit of relatively ordinary counterexamples, in which I am unsure whether or not I know something that I do in fact know.
~~~~

**Correction or proposal**

~~~~text
Restrict that example to Positive Introspection ($\Knows p \land \lnot \Knows \Knows p$) and supply a separate counterexample for Negative Introspection where the agent does not know $p$ yet does not know that they do not know $p$ ($\lnot \Knows p \land \lnot \Knows \lnot \Knows p$).
~~~~

**Evidence**

~~~~text
Offers a single scenario ('I am unsure whether or not I know something that I do in fact know') as a counterexample to both Positive Introspection and Negative Introspection. (If I do in fact know $p$, then $\Knows p$ is true and the antecedent $\lnot \Knows p$ of Negative Introspection ($\lnot \Knows p \lif \Knows \lnot \Knows p$) is false, making the conditional vacuously true rather than falsified.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L73)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 3 · BN-SRC-748 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/applied-modal-logic/epistemic-logic/properties-accessibility.tex#L73)

## OLP-b668138858b

**Reported** · mathematics

content/applied-modal-logic/epistemic-logic/public-announcement-logic-lang.tex · line 16

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\tagitem{prvFalse}{The propositional constant for !!{falsity}~$\lfalse$.}{}   \tagitem{prvTrue}{The propositional constant for !!{truth}~$\ltrue$.}{}   \item A !!{denumerable} set of !!{propositional variable}s: $\Obj     p_0$, $\Obj p_1$, $\Obj p_2$, \dots   \item The propositional connectives: \startycommalist   \iftag{prvNot}{\ycomma $\lnot$ (negation)}{}%   \iftag{prvAnd}{\ycomma $\land$ (conjunction)}{}%   \iftag{prvOr}{\ycomma $\lor$ (disjunction)}{}%   \iftag{prvIf}{\ycomma $\lif$ (!!{conditional})}{}%   \item The knowledge operator $\Knows_a$ where $a \in G$.   \item The public announcement operator $[!B]$ where $!B$ is !!a{formula}.
~~~~

**Correction or proposal**

~~~~text
Add the tagged biconditional to the inventory to match the retained formation clause.
~~~~

**Evidence**

~~~~text
The connective inventory omits the biconditional although the same language definition has a tagged biconditional formation clause.
~~~~

**Scope**  
Review-time pull request reference yes (#480 L33)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 4 · F8-EN-FIDELITY-CM2-001, TR-CARRIED-F8-EN-FIDELITY-CM2-001 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/applied-modal-logic/epistemic-logic/public-announcement-logic-lang.tex#L16)

## OLP-b2b3c3ac3ad

**Reported** · notation

content/applied-modal-logic/epistemic-logic/public-announcement-logic-lang.tex · line 29

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item The propositional connectives: \startycommalist \iftag{prvNot}{\ycomma $\lnot$ (negation)}{}% \iftag{prvAnd}{\ycomma $\land$ (conjunction)}{}% \iftag{prvOr}{\ycomma $\lor$ (disjunction)}{}% \iftag{prvIf}{\ycomma $\lif$ (!!{conditional})}{}%
~~~~

**Correction or proposal**

~~~~text
Add \iftag{prvIff}{\ycomma $\liff$ (!!{biconditional})}{}. to the propositional connectives item.
~~~~

**Evidence**

~~~~text
The alphabet definition omits the biconditional connective $\liff$ (though 'knowlege' and '!!{denumerable}s' were fixed upstream in 57d76b4). (The immediately following inductive definition of formulas includes \tagitem{prvIff} with $\liff$, matching language-epistemic-logic.tex.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L33)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 5 · FR-B-003, TR-CARRIED-FR-B-003 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/applied-modal-logic/epistemic-logic/public-announcement-logic-lang.tex#L29)

## OLP-b026794e398

**Reported** · mathematics

content/applied-modal-logic/epistemic-logic/public-announcement-logic-lang.tex · line 33

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\iftag{prvIf}{\ycomma $\lif$ (!!{conditional})}{}%
~~~~

**Correction or proposal**

~~~~text
Add '\iftag{prvIff}{\ycomma $\liff$ (!!{biconditional})}{}.' after the prvIf line in Definition 1 (matching language-epistemic-logic.tex L26).
~~~~

**Evidence**

~~~~text
The connective inventory in the first definition omits the biconditional $\liff$, even though the inductive formula definition immediately below includes the prvIff clause for $(!A \liff !B)$. (L29-33 list only \lnot, \land, \lor, \lif (and omit the terminating period), while L65-66 define $(!A \liff !B)$ as a formula under prvIff.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L33)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 6 · BN-SRC-392, EFR-004, TR-CARRIED-BN-SRC-392 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/applied-modal-logic/epistemic-logic/public-announcement-logic-lang.tex#L33)

## OLP-106b8c39f62

**Reported** · mathematics

content/applied-modal-logic/epistemic-logic/public-announcement-logic-semantics.tex · line 104

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
We might wonder, though, whether this holds in the general case, and whether a truthful announcement of~$!A$ will \emph{always} result in $!A$ becoming common knowledge. It may be surprising that the answer is no. And in fact, it is possible to truthfully announce !!{formula}s that will no longer be true once they are announced. For example, consider the effects of announcing $p \land \lnot \Knows_b p$ at~$w_1$ in \olref{fig:announcement-example}. In fact, $\mModel M \mid p$ and $\mModel M \mid (p \land \lnot \Knows_b p)$ are the same model. However, as we have already noted, $\mSat{M \mid p}{\Knows_b p}[w'_1]$. Therefore, $\mSat{M \mid (p \land \lnot \Knows_b p)}{\lnot (p \land \lnot \Knows_b p)}[w'_1]$, so this is !!a{formula} that becomes false once it has been announced.
~~~~

**Correction or proposal**

~~~~text
Describe the additional removed world and verify the final knowledge claim at the designated surviving world directly.
~~~~

**Evidence**

~~~~text
The two restricted models are asserted to be identical. In the displayed model the world \(w_3\) satisfies the announced atom and the agent already knows that atom there, so that world is retained by one restriction and excluded by the other.
~~~~

**Scope**  
Review-time pull request reference yes (#480 L118)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 7 · F8-EN-FIDELITY-CM-015, TR-CARRIED-F8-EN-FIDELITY-CM-015 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/applied-modal-logic/epistemic-logic/public-announcement-logic-semantics.tex#L104)

## OLP-4d19191c265

**Reported** · mathematics

content/applied-modal-logic/epistemic-logic/public-announcement-logic-semantics.tex · line 117

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
In fact, $\mModel M \mid p$ and $\mModel M \mid (p \land \lnot \Knows_b p)$ are the same model. However, as we have already noted, $\mSat{M \mid p}{\Knows_b p}[w'_1]$.
~~~~

**Correction or proposal**

~~~~text
State that $\mModel M \mid (p \land \lnot \Knows_b p)$ retains only world $w_1$ (dropping $w_3$ where $\Knows_b p$ holds), whereas $\mModel M \mid p$ retains both $w_1$ and $w_3$; then observe that $\Knows_b p$ still holds at $w_1$ in the one-world model.
~~~~

**Evidence**

~~~~text
Incorrectly asserts that $\mModel M \mid p$ and $\mModel M \mid (p \land \lnot \Knows_b p)$ are the same model in Figure fig:announcement-example. (In fig:announcement-example (L74-79), $w_3$ satisfies $p$ and has $b$-accessibility only to itself, so $\mSat{M}{\Knows_b p}[w_3]$ and $\mSat/{M}{p \land \lnot \Knows_b p}[w_3]$; thus $W(\mModel M \mid p) = \{w_1, w_3\} \neq \{w_1\} = W(\mModel M \mid (p \land \lnot \Knows_b p))$.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L118)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 8 · BN-SRC-752, EFR-005, FR-B-004, TR-CARRIED-BN-SRC-752 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/applied-modal-logic/epistemic-logic/public-announcement-logic-semantics.tex#L117)

## OLP-3bb99172986

**Reported** · notation

content/applied-modal-logic/epistemic-logic/relational-models.tex · line 32

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item For each $a \in G$, ${R}_a$ is a binary accessibility relation
~~~~

**Correction or proposal**

~~~~text
Specify that R is an agent-indexed family of accessibility relations R_a.
~~~~

**Evidence**

~~~~text
Definition names R in triple <W, R, V> but item (2) defines indexed R_a without explicitly saying R is the agent-indexed family. (Definition triple writes R while item 2 defines R_a for each a in G.)
~~~~

**Scope**  
No pull request matched in the review.

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 9 · ES-RES-001, TR-CARRIED-ES-RES-001 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/applied-modal-logic/epistemic-logic/relational-models.tex#L32)

## OLP-b591de46219

**Reported** · mathematics

content/applied-modal-logic/epistemic-logic/truth-at-w.tex · line 101

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
R^+ &= \bigcup_{ n \in \mathbb{N}} R^n, \intertext{where} R^0 & = R \text{ and}\\
~~~~

**Correction or proposal**

~~~~text
Use R^1 = R and union over 0 < n in N.
~~~~

**Evidence**

~~~~text
Transitive closure sets R^0 = R and takes union over all n in N (including 0), conflicting with standard 1-indexed R^1 = R and 0 < n. (With R^0 = R, R^1 becomes R^2 rather than R.)
~~~~

**Scope**  
Review-time pull request reference other lines (#480)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 10 · ES-RES-002 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/applied-modal-logic/epistemic-logic/truth-at-w.tex#L101)

## OLP-81985624898

**Reported** · mathematics

content/applied-modal-logic/temporal-logic/possible-histories.tex · line 39

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Also, when two states $s_i$ and~$s_j$ appear in a sequence~$\sigma$, we say that $s_i \prec_\sigma s_j$ when $i < j$.
~~~~

**Correction or proposal**

~~~~text
Either require histories $\sigma \in C$ to have no repeated states, or index evaluation by position $(i, \sigma)$ with $j > i$ for $\Ftemp$ and matching state $\sigma'_j = \sigma_i$ for $\Diamond$.
~~~~

**Evidence**

~~~~text
Defines $\prec_\sigma$ on states and indexes truth by $(t, \sigma)$ without forbidding repeated states in sequences $\sigma \in C$, making precedence and future truth ambiguous whenever a state occurs more than once along a path. (If $\sigma = (a, b, a)$ with $s_1 = s_3 = a$ and $s_2 = b$, then $a \prec_\sigma b$ via $1 < 2$ even at the final occurrence $s_3 = a$ where $b$ is in the past, so $\mSat{M}{\Ftemp !B}[a, \sigma]$ is ill-defined.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L43)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 11 · BN-SRC-745, ES-FORM-01-02 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/applied-modal-logic/temporal-logic/possible-histories.tex#L39)

## OLP-4a73d4fa777

**Reported** · mathematics

content/applied-modal-logic/temporal-logic/possible-histories.tex · line 48

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
All of those are exactly as they were in \olref[sem]{defn:tmodels}, since none of those will make reference to~$\sigma$.
~~~~

**Correction or proposal**

~~~~text
Distinguish propositional variables (whose truth depends only on $V$ and $t$) from truth-functional connectives, whose inductive clauses must still carry the history parameter $\sigma$ into their subformulas (e.g. $\mSat{M}{\lnot !B}[t, \sigma]$ iff $\mSat/{M}{!B}[t, \sigma]$).
~~~~

**Evidence**

~~~~text
Claims that the semantic clauses for truth-functional connectives are unchanged from defn:tmodels because none of them make reference to the history $\sigma$. (On L70 the section itself evaluates $\lnot \Ftemp p \land \Diamond \Ftemp p$ at $t, \sigma$; evaluating $\lnot !B$ without passing $\sigma$ to $!B = \Ftemp p$ leaves $\Ftemp p$ unevaluable.)
~~~~

**Scope**  
Review-time pull request reference yes (#480 L47)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 12 · BN-SRC-744 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/applied-modal-logic/temporal-logic/possible-histories.tex#L48)
