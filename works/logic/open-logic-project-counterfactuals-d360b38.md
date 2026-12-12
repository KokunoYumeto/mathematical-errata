# Open Logic Project · Counterfactuals

Open Logic Project contributors

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

20 reported

## OLP-e74b3808e9e

**Reported** · wording

content/counterfactuals/introduction/counterfactuals.tex · line 65

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
According to them, a counterfactual ``if it were the case that~$S$ then it would be the case that~$T$'' is true iff $T$ is true in the counterfactual situation (``possible world'') that is closest to the way the actual world is and where~$S$ is true.
~~~~

**Correction or proposal**

~~~~text
Qualify that Stalnaker assumes a unique closest $S$-world whereas Lewis quantifies over closest $S$-worlds (and handles models without closest worlds).
~~~~

**Evidence**

~~~~text
Attributes Stalnaker's unique closest possible world condition to both Stalnaker and Lewis, whereas Lewis allows ties and systems without closest worlds. (Lewis's sphere semantics rejects both uniqueness and the limit assumption, so 'the' closest world describes Stalnaker rather than both authors.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L66)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 68 · ES-FORM-02-10 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/counterfactuals/introduction/counterfactuals.tex#L65)

## OLP-1355f7ba928

**Reported** · mathematics

content/counterfactuals/introduction/strict-conditional.tex · line 26

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\lnot !A \lor !B & \Entails/ !A \strictif !B\\   !B & \Entails/ !A \strictif !B\\   \lnot !A & \Entails/ !A \strictif !B\\   \lnot(!A \lif !B) & \Entails/ !A \land \lnot !B   \text{ but:}\\   !A \land \lnot !B & \Entails \lnot(!A \strictif !B)
~~~~

**Correction or proposal**

~~~~text
Negate the strict conditional in this row, matching the following converse comparison.
~~~~

**Evidence**

~~~~text
The negated material conditional is true exactly in the valuation \(!A\) true and \(!B\) false, which satisfies the displayed right-hand conjunction. The written non-entailment therefore conflicts with this exact truth-value correspondence.
~~~~

**Scope**  
Review-time pull request reference yes (#481 L33)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 69 · F8-EN-RP-031, TR-CARRIED-F8-EN-RP-031 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/counterfactuals/introduction/strict-conditional.tex#L26)

## OLP-c47913492c3

**Reported** · mathematics

content/counterfactuals/introduction/strict-conditional.tex · line 33

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\lnot(!A \lif !B) & \Entails/ !A \land \lnot !B
~~~~

**Correction or proposal**

~~~~text
Change \lnot(!A \lif !B) \Entails/ !A \land \lnot !B to \lnot(!A \strictif !B) \Entails/ !A \land \lnot !B.
~~~~

**Evidence**

~~~~text
Line 33 uses the material conditional \lif instead of the strict conditional \strictif in the non-entailment claim. (In classical logic and every normal modal logic, \lnot(!A \lif !B) entails !A \land \lnot !B (they are truth-functionally equivalent); the section and Problem 1(3) (\lnot\Box(p \lif q) \Entails/ p \land \lnot q) concern \strictif.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L33)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 70 · BN-SRC-420, ES-RES-005, TR-CARRIED-BN-SRC-420 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/counterfactuals/introduction/strict-conditional.tex#L33)

## OLP-a2e6255c6f0

**Reported** · mathematics

content/counterfactuals/introduction/strict-conditional.tex · line 80

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Moreover, any true strict conditional is necessarily true, and any false strict conditional is necessarily false. In other words, we have \begin{align} \Box \lnot !A & \Entails !A \strictif !B\\ \Box !B & \Entails !A \strictif !B\\ !A \strictif !B& \Entails \Box(!A \strictif !B)\\ \lnot(!A \strictif !B) & \Entails \Box\lnot(!A \strictif !B) \end{align}
~~~~

**Correction or proposal**

~~~~text
Specify that the listed entailments for \strictif hold in \Log{S5} (matching Problems 1-3).
~~~~

**Evidence**

~~~~text
Lines 26-48 and 78-89 assert modal entailments (including reflexivity T, 4, and 5) under unspecified 'alethic modal logic' without stating that \Entails is S5-entailment. (Line 88 (\lnot(!A \strictif !B) \Entails \Box\lnot(!A \strictif !B)) requires axiom 5 and fails in K, T, and S4 (e.g., an S4 frame with wRu, not uRw, where p & ~q holds at u and p -> q holds at u's successors); line 28 requires T and fails in K.)
~~~~

**Scope**  
Review-time pull request reference other lines (#481)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 71 · BN-SRC-421, TR-CARRIED-BN-SRC-421 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/counterfactuals/introduction/strict-conditional.tex#L80)

## OLP-1c48e2f35a8

**Reported** · wording

content/counterfactuals/minimal-change-semantics/antecedent-strengthening.tex · line 11

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
But it is not true that if I were to light this match in outer space, it would light. So the following inference is invalid: \begin{quote} If the match were struck, it would light. Therefore, if the match were struck in outer space, it would light. \end{quote} The Lewis--Stalnaker account of conditionals explains this: the closest world where I light the match and I do so in outer space is much further removed from the actual world than the closest world where I light the match is.
~~~~

**Correction or proposal**

~~~~text
Replace 'light this match' (line 19) and both 'light the match' (lines 28, 30) with 'strike this match' / 'strike the match'.
~~~~

**Evidence**

~~~~text
Lines 18-19, 28, and 30 write 'light this match'/'light the match' in the antecedent instead of 'strike this match'/'strike the match'. (With 'light' in the antecedent, 'if I were to light this match in outer space, it would light' is a trivial tautology, and line 31 ('it is not [true that the match lights] in the former') contradicts 'where I light the match'; the quoted inference on lines 22-24 says 'struck'.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L19)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 72 · BN-SRC-425 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/counterfactuals/minimal-change-semantics/antecedent-strengthening.tex#L11)

## OLP-9bf21bc3a5e

**Reported** · notation

content/counterfactuals/minimal-change-semantics/contraposition.tex · line 27

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
We can capture this in a model $\mModel{M_1} = \tuple{W, O, V}$ with $W = \{w, w_1, w_2\}$, $O = \{\{w\}, \{w, w_1\}, \{w, w_1, w_2\}\}$, $V(p) = \{w_1, w_2\}$ and $V(q) = \{w, w_1\}$.
~~~~

**Correction or proposal**

~~~~text
Change \mModel{M_1} on line 29 to \mModel{M} (or use \mModel{M_1} consistently).
~~~~

**Evidence**

~~~~text
Line 29 names the model \mModel{M_1}, whereas lines 58 and 61 evaluate satisfaction in \mModel{M}. (There is only one model in the example; introducing it as \mModel{M_1} and referring to it twice as \mModel{M} is a direct symbol mismatch.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L29)

**Attribution**  
bn, ta, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 73 · BN-SRC-428, F9-EN-T004-CF-MODEL-NAME · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/counterfactuals/minimal-change-semantics/contraposition.tex#L27)

## OLP-bda9be91360

**Reported** · notation

content/counterfactuals/minimal-change-semantics/contraposition.tex · line 30

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
$O = \{\{w\}, \{w, w_1\}, \{w, w_1, w_2\}\}$
~~~~

**Correction or proposal**

~~~~text
Change O = \{\{w\}, \{w, w_1\}, \{w, w_1, w_2\}\} to O_w = \{\{w\}, \{w, w_1\}, \{w, w_1, w_2\}\}.
~~~~

**Evidence**

~~~~text
Line 30 writes O = \{\{w\}, \{w, w_1\}, \{w, w_1, w_2\}\} instead of O_w = ..., conflating the function O with its value at w. (By sphere-models.tex line 22, O: W -> Pow(Pow(W)) maps each world to a system of spheres O_w; writing O = \{\{w\},...\} is a type error (cf. O_w in antecedent-strengthening.tex line 36 and transitivity.tex line 55).)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L29)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 74 · BN-SRC-427, ES-FORM-02-11 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/counterfactuals/minimal-change-semantics/contraposition.tex#L30)

## OLP-df5fc6966ac

**Reported** · mathematics

content/counterfactuals/minimal-change-semantics/introduction.tex · line 63

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The closest $!A$-worlds are those worlds $w'$ where~$!A$ is satisfied which lie in the smallest sphere around the center world~$w$ (the gray area).
~~~~

**Correction or proposal**

~~~~text
Qualify 'the smallest sphere around the center world w' with 'that contains !A-worlds' (or 'that intersects !A').
~~~~

**Evidence**

~~~~text
Lines 63-65 say 'the smallest sphere around the center world w (the gray area)', omitting the qualifier that it must be the smallest sphere containing an !A-world (intersecting !A). (In the immediately preceding figure, the smallest sphere around w is the innermost circle around w, which is disjoint from !A; the gray area lies in the 4th sphere, the smallest !A-admitting sphere.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L64)

**Attribution**  
bn, es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 75 · BN-SRC-768, ES-FORM-02-12, F8-EN-RP-032, TR-CARRIED-BN-SRC-768 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/counterfactuals/minimal-change-semantics/introduction.tex#L63)

## OLP-d22f11788be

**Reported** · mathematics

content/counterfactuals/minimal-change-semantics/sphere-models.tex · line 102

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
we may have an infinite sequence $S_1 \supsetneq S_2 \supsetneq \dots \supsetneq \{w\}$ of $!B$-admitting spheres, and hence no innermost $!B$-admitting spheres. In that case, $\mSat{M}{!B \cif !C}[w]$ iff $!B \lif !C$ holds throughout the spheres $S_i$, $S_{i+1}$, \dots, for some~$i$.
~~~~

**Correction or proposal**

~~~~text
Require that the intersection of all !B-admitting spheres contains no !B-world (and that any sequence used for the iff criterion is coinitial in the !B-admitting spheres).
~~~~

**Evidence**

~~~~text
Lines 106-111 falsely infer from an infinite descending sequence S_1 \supsetneq S_2 \supsetneq ... \supsetneq \{w\} of !B-admitting spheres that no innermost !B-admitting sphere exists, and state an iff criterion for that sequence without requiring it to be coinitial among !B-admitting spheres. (Counterexample: W=\{w,u_0,u_1,...\}, V(!B)=\{u_0,u_1,...\}, V(!C)=\{u_0\}, S_n=\{w,u_0\}\cup\{u_k:k\ge n\}, O_w=\{\{w\},\{w,u_0\}\}\cup\{S_n:n\ge 1\}. This valid sphere system has S_1\supsetneq S_2\supsetneq...\supsetneq\{w\}, yet \{w,u_0\}=\bigcap S_n IS an innermost !B-admitting sphere, and \mSat{M}{!B\cif !C}[w] holds while !B\lif !C fails at u_i in every S_i.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L102)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 81 · BN-SRC-769 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/counterfactuals/minimal-change-semantics/sphere-models.tex#L102)

## OLP-a475aef6667

**Reported** · mathematics

content/counterfactuals/minimal-change-semantics/sphere-models.tex · line 105

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
we may have an infinite sequence $S_1 \supsetneq S_2 \supsetneq \dots \supsetneq \{w\}$ of $!B$-admitting spheres, and hence no innermost $!B$-admitting spheres.
~~~~

**Correction or proposal**

~~~~text
Specify that $\bigcap_i S_i$ contains no $!B$-world (e.g., $\bigcap_i S_i = \{w\}$ with $!B$ false at $w$) and every $!B$-admitting sphere contains some $S_i$.
~~~~

**Evidence**

~~~~text
Claims an infinite descending chain of $!B$-admitting spheres above $\{w\}$ implies there is no innermost $!B$-admitting sphere, which fails if their intersection (or $\{w\}$) admits $!B$. (Because $O_w$ is closed under non-empty intersections, $\bigcap_i S_i \in O_w$ would still be an innermost $!B$-admitting sphere if it contained a $!B$-world.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L104)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 82 · ES-FORM-02-16 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/counterfactuals/minimal-change-semantics/sphere-models.tex#L105)

## OLP-b1b92c862cf

**Reported** · mathematics

content/counterfactuals/minimal-change-semantics/sphere-models.tex · line 36

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The innermost sphere is just $w$ by itself, i.e., the set~$\{w\}$: $w$ is closer to~$w$ than the worlds in any other sphere.
~~~~

**Correction or proposal**

~~~~text
Either require spheres in O_w to be non-empty (or contain w) in the definition, or qualify line 36 as 'innermost non-empty sphere'.
~~~~

**Evidence**

~~~~text
The definition of sphere model (lines 19-33) does not forbid \emptyset \in O_w, contradicting line 36-37's claim that \{w\} is the innermost sphere. (O_w = \{\emptyset, \{w\}\} satisfies all four conditions of the definition (centered: \{w\} \in O_w; nested: \emptyset \subseteq \{w\}; closed under non-empty unions and intersections), yet \{w\} is not its innermost sphere because \emptyset \subsetneq \{w\}.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L36)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 77 · BN-SRC-766 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/counterfactuals/minimal-change-semantics/sphere-models.tex#L36)

## OLP-b5403796b05

**Reported** · wording

content/counterfactuals/minimal-change-semantics/sphere-models.tex · line 67

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The innermost sphere $S_1 = \{w\}$. The closest worlds to $w$ are $w_1, w_2, w_3$,
~~~~

**Correction or proposal**

~~~~text
Change 'The closest worlds to $w$' to 'The closest worlds to $w$ other than $w$ itself' (and insert 'is' before $S_1$).
~~~~

**Evidence**

~~~~text
Calls $w_1, w_2, w_3$ 'The closest worlds to $w$' without excluding $w$ itself (and omits 'is' in 'The innermost sphere $S_1 = \{w\}$'). (Lines 37-38 state that $w$ itself is closer to $w$ than the worlds in any other sphere.)
~~~~

**Scope**  
Review-time pull request reference other lines (#481)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 78 · ES-FORM-02-13 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/counterfactuals/minimal-change-semantics/sphere-models.tex#L67)

## OLP-35bbcb4f5cf

**Reported** · mathematics

content/counterfactuals/minimal-change-semantics/sphere-models.tex · line 76

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
To define satisfaction of a formula~$!A$ at world~$w$ in a sphere model~$\mModel M$, $\mSat{M}{!A}[w]$, we expand the definition for modal !!{formula}s to include a clause for $!B \cif !C$:
~~~~

**Correction or proposal**

~~~~text
Refer to the clauses for propositional !!{formula}s (evaluated at worlds) rather than modal !!{formula}s.
~~~~

**Evidence**

~~~~text
Lines 77-78 say satisfaction expands 'the definition for modal formulas', even though the language has no modal operators and sphere models \tuple{W, O, V} have no accessibility relation R. (introduction.tex lines 35-37 add \cif to propositional logic (no \Box/\Diamond), and sphere models \tuple{W,O,V} omit R, so the modal \Box/\Diamond satisfaction clauses cannot even be evaluated on a sphere model.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L78)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 79 · BN-SRC-771, ES-FORM-02-14 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/counterfactuals/minimal-change-semantics/sphere-models.tex#L76)

## OLP-572de8b3f31

**Reported** · notation

content/counterfactuals/minimal-change-semantics/sphere-models.tex · line 9

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\olfileid{con}{min}{sph}
~~~~

**Correction or proposal**

~~~~text
Change \olfileid{con}{min}{sph} to \olfileid{cnt}{min}{sph}.
~~~~

**Evidence**

~~~~text
Line 9 uses part identifier 'con' instead of 'cnt' in \olfileid{con}{min}{sph}. (minimal-change-semantics.tex declares \olchapter{cnt}{min}, and all other counterfactuals sections use 'cnt'; only sphere-models.tex and true-false.tex mistype 'con'.)
~~~~

**Scope**  
Review-time pull request reference other lines (#481)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 76 · BN-SRC-423 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/counterfactuals/minimal-change-semantics/sphere-models.tex#L9)

## OLP-7ef8f1ca438

**Reported** · mathematics

content/counterfactuals/minimal-change-semantics/sphere-models.tex · line 99

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
But if the condition in~\olref{sphere-nonvac} is satisfied for some sphere~$S$, then it is also satisfied for all spheres~$S$ contains, and hence in particular for the innermost sphere.
~~~~

**Correction or proposal**

~~~~text
Restrict to all !B-admitting spheres contained in S, and hence the innermost !B-admitting sphere (if one exists).
~~~~

**Evidence**

~~~~text
Lines 100-103 claim that if non-vacuous condition (2) holds for S, it holds for all spheres contained in S and in particular for the innermost sphere, omitting the '!B-admitting' restriction (and assuming an innermost !B-admitting sphere exists). (In fig:sphere-model (lines 66-74), V(p)=\{w_5,w_6,w_7\}: S_3 satisfies (2) for p \cif p, and S_1=\{w\} \subsetneq S_3, yet S_1 fails clause (2)(a) because no world in S_1 satisfies p.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L102)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 80 · BN-SRC-422, ES-FORM-02-15 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/counterfactuals/minimal-change-semantics/sphere-models.tex#L99)

## OLP-9d3555cdf9e

**Reported** · wording

content/counterfactuals/minimal-change-semantics/transitivity.tex · line 22

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If Hoover had been born (at the same time he actually did), not in the United States, but in Russia, he would have grown up in the Soviet Union and become a Communist (let's assume). So the first premise is true. Likewise, the second premise, considered in isolation is true. The conclusion, however, is false: in all likelihood, Hoover would have been a fervent Communist if he had been born in the USSR, and not been a traitor (to his country).
~~~~

**Correction or proposal**

~~~~text
Keep birthplace and childhood in Russia (1895) and distinguish later life/Communism in the Soviet Union (founded 1922).
~~~~

**Evidence**

~~~~text
Lines 25-30 specify Hoover was born at the same time he actually was (1895) in Russia, then anachronistically say he would have grown up in the Soviet Union and been 'born in the USSR'. (J. Edgar Hoover was born on Jan 1, 1895, whereas the Soviet Union (USSR) was founded on Dec 30, 1922 when Hoover was 27; given '(at the same time he actually did)', he could neither have been born in the USSR nor grown up in the Soviet Union.)
~~~~

**Scope**  
Review-time pull request reference other lines (#481)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 83 · BN-SRC-429 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/counterfactuals/minimal-change-semantics/transitivity.tex#L22)

## OLP-b07ed4ab882

**Reported** · mathematics

content/counterfactuals/minimal-change-semantics/transitivity.tex · line 59

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
There is also a $q$-admitting sphere $S' = \{w, w_1\}$ and $\mSat/{M}{q \lif r}$ is true at all worlds in it, so $\mSat{M}{q \cif r}[w]$.
~~~~

**Correction or proposal**

~~~~text
Remove the erroneous non-satisfaction slash and write 'and $q \lif r$ is true at all worlds in it'.
~~~~

**Evidence**

~~~~text
Line 60 writes \mSat/{M}{q \lif r} with a negation slash '/', reversing the truth polarity needed for \mSat{M}{q \cif r}[w]. (With V(q)=\{w_1,w_2\} and V(r)=\{w_1\}, q \lif r is TRUE at w (q false) and TRUE at w_1 (q, r true), so q \lif r holds at all worlds in S'=\{w,w_1\}; \mSat/ wrongly states non-satisfaction.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L60)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 84 · BN-SRC-426, BN-SRC-775, ES-FORM-02-17 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/counterfactuals/minimal-change-semantics/transitivity.tex#L59)

## OLP-3bdc4abf6d5

**Reported** · mathematics

content/counterfactuals/minimal-change-semantics/true-false.tex · line 49

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
It can be false in two ways. One way is if the closest $!A$-worlds are not all $!B$-worlds, but some of them are.
~~~~

**Correction or proposal**

~~~~text
Qualify that this two-way classification assumes closest $!A$-worlds exist.
~~~~

**Evidence**

~~~~text
States a counterfactual can be false in only two ways phrased via closest $!A$-worlds, overlooking sphere models without closest $!A$-worlds. (In sphere models lacking the limit assumption, $!A \cif !B$ can be false even when there are no closest $!A$-worlds.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L13)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 86 · ES-FORM-02-18 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/counterfactuals/minimal-change-semantics/true-false.tex#L49)

## OLP-019a9e18b42

**Reported** · mathematics

content/counterfactuals/minimal-change-semantics/true-false.tex · line 87

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
In contrast to the strict conditional, counterfactuals may be contingent.
~~~~

**Correction or proposal**

~~~~text
Specify 'the strict conditional in S5' (or with universal accessibility).
~~~~

**Evidence**

~~~~text
Claims strict conditionals cannot be contingent, which holds in S5 (universal frames) but fails in general modal models. (In a non-universal Kripke model, $\Box(!A \lif !B)$ can be true at one world and false at another.)
~~~~

**Scope**  
Review-time pull request reference yes (#481 L87)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 87 · ES-FORM-02-19 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/counterfactuals/minimal-change-semantics/true-false.tex#L87)

## OLP-2218e31c7e9

**Reported** · notation

content/counterfactuals/minimal-change-semantics/true-false.tex · line 9

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\olfileid{con}{min}{tf}
~~~~

**Correction or proposal**

~~~~text
Change \olfileid{con}{min}{tf} to \olfileid{cnt}{min}{tf}.
~~~~

**Evidence**

~~~~text
Line 9 uses part identifier 'con' instead of 'cnt' in \olfileid{con}{min}{tf}. (minimal-change-semantics.tex declares \olchapter{cnt}{min}; all other files in content/counterfactuals use 'cnt' except sphere-models.tex and true-false.tex.)
~~~~

**Scope**  
Review-time pull request reference other lines (#481)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 85 · BN-SRC-424 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/counterfactuals/minimal-change-semantics/true-false.tex#L9)
