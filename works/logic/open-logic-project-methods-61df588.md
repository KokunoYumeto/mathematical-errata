# Open Logic Project · Methods

Open Logic Project contributors

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

8 reported

## OLP-124402ecca8

**Reported** · notation

content/methods/induction/induction-on-N.tex · line 30

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
From (2) again, now taking $1$ for~$n$, we have: if $P(1)$ then~$P(2)$.
~~~~

**Correction or proposal**

~~~~text
Replace 'taking $1$ for~$n$' with 'taking $1$ for~$k$'.
~~~~

**Evidence**

~~~~text
Writes 'taking $1$ for $n$', whereas clause (2) quantifies over $k$ ('for any $k$, if $P(k)$ then $P(k+1)$'), as used on the previous line ('putting $0$ for $k$'). (L24 states (2) as 'for any $k$, if $P(k)$ then $P(k+1)$', and L30 puts '$0$ for $k$'; L31 slips to '$1$ for $n$' even though $n$ does not occur in (2).)
~~~~

**Scope**  
Review-time pull request reference yes (#471 L31)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 571 · BN-SRC-483, ES-FORM-10-14 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/methods/induction/induction-on-N.tex#L30)

## OLP-9dfcf2be97a

**Reported** · mathematics

content/methods/induction/induction-on-N.tex · line 57

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Let $P(n)$ be the claim: ``It is possible to throw any number between $n$ and~$6n$ using $n$~dice.'' To use induction, we prove: \begin{enumerate} \item The \emph{induction basis} $P(1)$, i.e., with just one die, you can throw any number between $1$ and $6$.
~~~~

**Correction or proposal**

~~~~text
Either note `$n=0$` separately before starting induction at `$P(1)$`, or state the theorem for `$n \ge 1$`.
~~~~

**Evidence**

~~~~text
Spanish added a remark discharging `$n=0$` and restricting the induction to `$n \geq 1$` because the proof uses base case `$P(1)$`. (The paragraph before the theorem explicitly includes `$n=0$` dice, yet the induction proof begins at `$P(1)$` without mentioning `$n=0$`.)
~~~~

**Scope**  
Review-time pull request reference other lines (#471)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 572 · ES-FORM-10-15 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/methods/induction/induction-on-N.tex#L57)

## OLP-33ba3f58b50

**Reported** · notation

content/methods/induction/relations.tex · line 34

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
= [\mathrm{b} \circ \mathrm{a}]$, or $\mathrm{a} \sqsubseteq b$, or
~~~~

**Correction or proposal**

~~~~text
Change $b$ to $\mathrm{b}$.
~~~~

**Evidence**

~~~~text
Uses italic b instead of upright \mathrm{b} in '$\mathrm{a} \sqsubseteq b$'. (Surrounding occurrences all use \mathrm{b} for the literal letter b.)
~~~~

**Scope**  
Review-time pull request reference yes (#471 L34)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 573 · ES-RES-024 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/methods/induction/relations.tex#L34)

## OLP-a3d4b954b07

**Reported** · notation

content/methods/induction/strong-induction.tex · line 42

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
And if $k=0$ that's exactly the case: no $l<0$, hence ``for all $l<0$, $P(0)$'' is true, whatever $P$ is.
~~~~

**Correction or proposal**

~~~~text
Change 'for all $l<0$, $P(0)$' to 'for all $l<0$, $P(l)$'.
~~~~

**Evidence**

~~~~text
Writes 'for all $l<0$, $P(0)$' instead of 'for all $l<0$, $P(l)$' when instantiating $\lforall[l][(l < k \lif P(l))]$ at $k = 0$. (Substituting $k=0$ into $\lforall[l][(l < k \lif P(l))]$ (L41) yields $\lforall[l][(l < 0 \lif P(l))]$, i.e., 'for all $l<0$, $P(l)$', which is the antecedent needed on L44 to derive $P(0)$.)
~~~~

**Scope**  
Review-time pull request reference yes (#471 L43)

**Attribution**  
bn, es, ta

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 574 · BN-SRC-484, EFR-158, FR-B-089, GEMINI-TA-EF-004 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/methods/induction/strong-induction.tex#L42)

## OLP-25c4ca39c17

**Reported** · mathematics

content/methods/induction/structural-induction.tex · line 68

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
a proper initial segment of a string~$t$ of symbols is any string~$s$ that agrees with $t$ symbol by symbol, read from the left, but $t$ is longer.
~~~~

**Correction or proposal**

~~~~text
Change `any string~$s$` to `any nonempty string~$s$`.
~~~~

**Evidence**

~~~~text
Defines a proper initial segment as `any string~$s$` without excluding the empty string. (If the empty string counts as a proper initial segment, a single-letter nice term has a proper initial segment and that segment has zero `$[$` and zero `$]$`, refuting `prop:initial`.)
~~~~

**Scope**  
Review-time pull request reference yes (#471 L69)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 575 · FR-B-090 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/methods/induction/structural-induction.tex#L68)

## OLP-9812c744512

**Reported** · mathematics

content/methods/induction/structural-induction.tex · line 76

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Every proper initial segment of a nice term~$t$ has more $[$'s than $]$'s.
~~~~

**Correction or proposal**

~~~~text
Restrict 'proper initial segment' on L68-70 (or in prop:initial and its proof) to nonempty strings.
~~~~

**Evidence**

~~~~text
Under the definition of proper initial segment on L68-70 (which does not exclude the empty string), the empty string is a proper initial segment of every nice term $t$ (including a single letter), yet has $0$ '['s and $0$ ']'s rather than strictly more '['s than ']'s. (The empty string $\varepsilon$ agrees symbol-by-symbol from the left with any letter $t = a$ and $t$ is longer, yet $\varepsilon$ has $0$ '['s and $0$ ']'s (violating prop:initial) and contradicts proof item 1 ('Then $t$ has no proper initial segments').)
~~~~

**Scope**  
Review-time pull request reference yes (#471 L69)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 576 · BN-SRC-485, EFR-159 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/methods/induction/structural-induction.tex#L76)

## OLP-c808582452e

**Reported** · notation

content/methods/proofs/inference-patterns.tex · line 310

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
So $x \neq \emptyset$ iff for some $x$, $x \in A$.
~~~~

**Correction or proposal**

~~~~text
Replace '$x \neq \emptyset$' with '$A \neq \emptyset$'.
~~~~

**Evidence**

~~~~text
Writes '$x \neq \emptyset$' instead of '$A \neq \emptyset$' for the nonempty set $A$ being analyzed. (L295-309 unpack the hypothesis $A \neq \emptyset$; on L310, $x$ is the bound element variable in 'for some $x$, $x \in A$', not the set $A$ itself.)
~~~~

**Scope**  
Review-time pull request reference yes (#471 L310)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 577 · BN-SRC-478, ES-FORM-10-16 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/methods/proofs/inference-patterns.tex#L310)

## OLP-f3e71750b5a

**Reported** · notation

content/methods/proofs/proof-by-contradiction.tex · line 133

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
it's false that every $x \in A$ is also $\in A \cup B$ iff there is \emph{some}~$x \in A$ that is $\notin C$.
~~~~

**Correction or proposal**

~~~~text
Replace $\notin C$ with $\notin A \cup B$ on L134.
~~~~

**Evidence**

~~~~text
In the proof of $A \subseteq A \cup B$, L134 negates membership in $A \cup B$ as $\notin C$, referring to an undefined set $C$ instead of $A \cup B$. (The proposition (L116) is $A \subseteq A \cup B$ with no set $C$ in scope, and the very next sentence (L139) writes $x \in A$ and $x \notin A \cup B$; $\notin C$ is a copy-paste slip from the next proposition (L165).)
~~~~

**Scope**  
Review-time pull request reference yes (#471 L134)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 578 · BN-SRC-480, ES-FORM-10-17 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/methods/proofs/proof-by-contradiction.tex#L133)
