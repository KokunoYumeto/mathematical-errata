# Open Logic Project · Second order logic

Open Logic Project contributors

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

19 reported

## OLP-81bea541efb

**Reported** · notation

content/second-order-logic/metatheory/compactness.tex · line 34

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\ollabel{thm:sol-undecidable}
~~~~

**Correction or proposal**

~~~~text
Rename to \ollabel{thm:sol-not-compact} and update references (or keep for backwards compat).
~~~~

**Evidence**

~~~~text
Theorem states failure of compactness for second-order logic, not undecidability, so the label is misnamed. (Theorem body proves second-order logic is not compact; label says thm:sol-undecidable.)
~~~~

**Scope**  
Review-time pull request reference other lines (#478)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1062 · UPSTREAM-LABEL-thm:sol-undecidable · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/second-order-logic/metatheory/compactness.tex#L34)

## OLP-7c7e797dbe0

**Reported** · mathematics

content/second-order-logic/metatheory/compactness.tex · line 54

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
for any finite subset~$\Gamma_0 \subseteq \Gamma$ there is some $k$ so that $!A^{\ge k} \in \Gamma$ but no $!A^{\ge n} \in \Gamma$ for $n>k$.
~~~~

**Correction or proposal**

~~~~text
Replace both occurrences of \Gamma with \Gamma_0 and handle the case where \Gamma_0 contains no $!A^{\ge n}$ (e.g., take $k=1$, or say there is $k \ge 1$ such that no $!A^{\ge n} \in \Gamma_0$ for $n>k$).
~~~~

**Evidence**

~~~~text
Writes \Gamma twice instead of the finite subset \Gamma_0, and omits the case where \Gamma_0 contains no $!A^{\ge n}$. (Since $\Gamma = \{\lnot\fn{Inf}, !A^{\ge 1}, !A^{\ge 2}, \dots\}$ contains $!A^{\ge n}$ for ALL $n \ge 1$, no $k$ satisfies 'no $!A^{\ge n} \in \Gamma$ for $n>k$'; and for $\Gamma_0 = \{\lnot\fn{Inf}\}$, no $!A^{\ge k} \in \Gamma_0$ exists.)
~~~~

**Scope**  
Review-time pull request reference yes (#478 L57)

**Attribution**  
bn, es, ta, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1063 · BN-SRC-258, FR-B-141, F9-EN-SOL-COMPACTNESS-FINITE-MAXIMUM · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/second-order-logic/metatheory/compactness.tex#L54)

## OLP-47e437b275a

**Reported** · mathematics

content/second-order-logic/metatheory/compactness.tex · line 57

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
there is some $k$ so that $!A^{\ge k} \in \Gamma$ but no $!A^{\ge n} \in \Gamma$ for $n>k$.
~~~~

**Correction or proposal**

~~~~text
Replace both occurrences of $\Gamma$ with $\Gamma_0$ (and cover $\Gamma_0$ containing no $!A^{\ge n}$).
~~~~

**Evidence**

~~~~text
ERRATA_APPLIED entry flagging that the finite-subset bound writes $!A^{\ge k} \in \Gamma$ and $!A^{\ge n} \in \Gamma$ instead of $\Gamma_0$ (2x), when $\Gamma$ contains all $!A^{\ge n}$. ($\Gamma$ contains $!A^{\ge n}$ for every $n \ge 1$, so the maximal index $k$ must be taken over the finite subset $\Gamma_0$ (with $k=1$ if $\Gamma_0$ has no $!A^{\ge n}$).)
~~~~

**Scope**  
Review-time pull request reference yes (#478 L57)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1064 · EFR-231 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/second-order-logic/metatheory/compactness.tex#L57)

## OLP-53f0f13ba39

**Reported** · mathematics

content/second-order-logic/metatheory/second-order-arithmetic.tex · line 112

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Clearly, $!B(\num n, Y)$ is satisfied by a set $Y \subseteq \Nat$ iff $\Setabs{m}{n \le m} \subseteq Y$, so we can take $!A_\le(x, y) \ident \lforall[Y][(!B(x, Y) \lif Y(y))]$.
~~~~

**Correction or proposal**

~~~~text
Change 'iff $\Setabs{m}{n \le m} \subseteq Y$' to 'only if $\Setabs{m}{n \le m} \subseteq Y$, and $\Setabs{m}{n \le m}$ itself satisfies $!B(\num n, Y)$'.
~~~~

**Evidence**

~~~~text
Unmarked Bengali correction replaced the false 'iff' with 'only if' plus the observation that $\Setabs{m}{n \le m}$ itself satisfies $!B(\num n, Y)$. (Counterexample to reverse direction: take $n=2$ and $Y = \{0\} \cup \{m \in \Nat : 2 \le m\}$. Then $\Setabs{m}{2 \le m} \subseteq Y$, yet $0 \in Y$ and $1 \notin Y$ falsifies $\lforall[y][(Y(y) \lif Y(y'))]$ in $!B(\num 2, Y)$.)
~~~~

**Scope**  
Review-time pull request reference yes (#478 L112)

**Attribution**  
bn, es, ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1065 · unmarked-second-order-arithmetic.tex-1, ES-FORM-15-11, F9-EN-SOL-SUCCESSOR-CLOSED-TAIL, TR-CARRIED-unmarked-second-order-arithmetic.tex-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/second-order-logic/metatheory/second-order-arithmetic.tex#L112)

## OLP-40224b8ba5f

**Reported** · mathematics

content/second-order-logic/metatheory/second-order-arithmetic.tex · line 121

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
!A_+(x,y,z) \ident \lexists[u][(u(\Obj 0)=x \land \lforall[w][u(x')=u (x)'] \land u(y)=z)]
~~~~

**Correction or proposal**

~~~~text
Replace $u(x') = u(x)'$ with $u(w') = u(w)'$.
~~~~

**Evidence**

~~~~text
The universal quantifier binds $w$, but the recursive clause writes $u(x') = u(x)'$ using the free variable $x$ instead of $w$. (In $\Struct{N}$ with $x=0, y=2, z=99$, the function $u(0)=0, u(1)=1, u(2)=99$ satisfies $u(0)=0$, $u(0')=u(0)'$ (vacuously for all $w$), and $u(2)=99$, so $!A_+(\num 0, \num 2, \num{99})$ holds even though $0+2 \neq 99$.)
~~~~

**Scope**  
Review-time pull request reference yes (#478 L121)

**Attribution**  
bn, es, ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1066 · BN-SRC-255, EFR-234, FR-B-143, F9-EN-SOL-ADDITION-RECURRENCE-VARIABLE, TR-CARRIED-BN-SRC-255 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/second-order-logic/metatheory/second-order-arithmetic.tex#L121)

## OLP-d5fa1148f18

**Reported** · mathematics

content/second-order-logic/metatheory/undecidability-and-axiomatizability.tex · line 30

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
$\lforall[z][\lforall[u][\lforall[u'][\lforall[u''][\lforall[L][(!P' \lif !A')]]]]]$ resulting by replacing $\Obj{0}$ by $z$, $\prime$ by the one-place function variable $u$, $+$ and $\times$ by the two-place function-variables  $u'$ and  $u''$, respectively, and $<$ by the two-place relation variable~$L$ and universally quantifying.  It is a valid sentence of pure second-order
~~~~

**Correction or proposal**

~~~~text
First rename bound variables away from fresh parameters $z,u,u\prime,u\prime\prime,L$. Then perform the displayed replacements and universally quantify those parameters.
~~~~

**Evidence**

~~~~text
The stated symbol replacement has no fresh-variable or bound-variable renaming instruction. A bound occurrence of the chosen individual parameter can capture the replacement of the constant.
~~~~

**Scope**  
Review-time pull request reference yes (#478 L33)

**Attribution**  
ta, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1067 · F9-EN-SOL-PARAMETER-SUBSTITUTION-FRESHNESS · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/second-order-logic/metatheory/undecidability-and-axiomatizability.tex#L30)

## OLP-a2a30974ae6

**Reported** · mathematics

content/second-order-logic/sol-and-set-theory/cardinalities.tex · line 23

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\lexists[u][(\lforall[x][\lforall[y][(\eq[u(x)][u(y)] \lif \eq[x][y])]] \land {} \\\lexists[y][(X(y) \land \lforall[x][(X(x) \lif \eq/[y][u(x)])]])]
~~~~

**Correction or proposal**

~~~~text
Add $\lforall[x][(X(x) \lif X(u(x)))]$ (and optionally restrict injectivity to $X$).
~~~~

**Evidence**

~~~~text
Definition of $\fn{Inf}(X)$ omits closure of $u$ on $X$ ($\lforall[x][(X(x) \lif X(u(x)))]$), allowing $u$ to map a finite $X$ outside itself. (Counterexample: take $\Domain{M} = \{0, 1\}$, finite $s(X) = \{0\}$, and swap $u(0)=1, u(1)=0$. Then $u$ is globally injective and $y=0 \in s(X)$ satisfies $u(x)=1 \neq 0$ for all $x \in s(X)$, falsely satisfying $\fn{Inf}(X)$.)
~~~~

**Scope**  
Review-time pull request reference yes (#478 L23)

**Attribution**  
bn, es, ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1068 · BN-SRC-261, ES-FORM-15-12, F9-EN-SOL-SUBSET-INFINITY-CLOSURE, TR-CARRIED-BN-SRC-261 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/second-order-logic/sol-and-set-theory/cardinalities.tex#L23)

## OLP-28e266ec3de

**Reported** · mathematics

content/second-order-logic/sol-and-set-theory/cardinalities.tex · line 34

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\lexists[z][\lexists[u][(X(z) \land \lforall[x][(X(x) \lif X(u(x)))] \land {} \\ \lforall[Y][((Y(z) \land \lforall[x][(Y(x) \lif Y(u(x)))]) \lif X = Y])]])
~~~~

**Correction or proposal**

~~~~text
Allow empty $X$ via $\lnot\lexists[x][X(x)] \lor \dots$, and replace $X = Y$ by $X \subseteq Y$ (or restrict the universal quantifier to $Y \subseteq X$).
~~~~

**Evidence**

~~~~text
Definition of $\fn{Count}(X)$ forces $X = Y$ for EVERY $u$-closed $Y$ containing $z$ (failing for all proper subsets of $\Domain{M}$ via $Y=\Domain{M}$) and also excludes $s(X) = \emptyset$. (For $\Domain{M} = \{0, 1\}$ and $s(X) = \{0\}$, taking $Y = \Domain{M}$ satisfies $Y(z)$ and $u$-closure while $X \neq Y$, making $\fn{Count}(\{0\})$ false; for $s(X) = \emptyset$, $\lexists[z][X(z)\dots]$ is false even though $\emptyset$ is enumerable.)
~~~~

**Scope**  
Review-time pull request reference yes (#478 L33)

**Attribution**  
bn, es, ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1069 · BN-SRC-262, ES-FORM-15-13, F9-EN-SOL-SUBSET-COUNTABILITY-MINIMALITY, TR-CARRIED-BN-SRC-262 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/second-order-logic/sol-and-set-theory/cardinalities.tex#L34)

## OLP-62b46837259

**Reported** · mathematics

content/second-order-logic/sol-and-set-theory/cardinalities.tex · line 48

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
$X$ has size $\aleph_1$ iff all its subsets are finite or have size~$\aleph_0$, but is not itself of size~$\aleph_0$. Hence we can express this by the formula $\fn{Aleph_1}(X) \ident \lforall[Y][(Y \subseteq X \lif (\lnot\fn{Inf}(Y) \lor \fn{Aleph}_0(Y)))] \land \lnot \fn{Aleph}_0(X)$.
~~~~

**Correction or proposal**

~~~~text
Define $\fn{Aleph}_1(X) \ident \lnot\fn{Count}(X) \land \lforall[Y][(Y \subseteq X \lif (\fn{Count}(Y) \lor \cardeq{X}{Y}))]$.
~~~~

**Evidence**

~~~~text
Defines $\fn{Aleph_1}(X)$ as saying every subset $Y \subseteq X$ is finite or of size $\aleph_0$ while $X$ is not of size $\aleph_0$, which characterizes finite sets instead of size $\aleph_1$ (and places `_1` inside `\fn{Aleph_1}`). (Taking $Y = X$ in the universal clause together with $\lnot\fn{Aleph}_0(X)$ forces $X$ to be finite.)
~~~~

**Scope**  
Review-time pull request reference yes (#478 L53)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1070 · ES-FORM-15-14, TR-CARRIED-ES-FORM-15-14 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/second-order-logic/sol-and-set-theory/cardinalities.tex#L48)

## OLP-3b90e663939

**Reported** · mathematics

content/second-order-logic/sol-and-set-theory/cardinalities.tex · line 55

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
$\fn{Aleph_1}(X) \ident \lforall[Y][(Y \subseteq X \lif (\lnot\fn{Inf}(Y) \lor \fn{Aleph}_0(Y)))] \land \lnot \fn{Aleph}_0(X)$.
~~~~

**Correction or proposal**

~~~~text
Add $\fn{Inf}(X)$ and allow $\cardeq{Y}{X}$ (or restrict to subsets $Y \subseteq X$ with $\lnot \cardeq{Y}{X}$): $\fn{Inf}(X) \land \lnot\fn{Aleph}_0(X) \land \lforall[Y][(Y \subseteq X \lif (\lnot\fn{Inf}(Y) \lor \fn{Aleph}_0(Y) \lor \cardeq{Y}{X}))]$.
~~~~

**Evidence**

~~~~text
Definition of $\fn{Aleph_1}(X)$ omits $\fn{Inf}(X)$ (so every finite set satisfies it) and fails to exclude $Y = X$ (or $Y$ equinumerous to $X$), making it false for every set of cardinality $\aleph_1$. (For finite $X = \emptyset$, every $Y \subseteq X$ is finite and $\lnot\fn{Aleph}_0(\emptyset)$, so $\fn{Aleph_1}(\emptyset)$ holds; for $|X| = \aleph_1$, taking $Y = X \subseteq X$ makes $\lnot\fn{Inf}(X) \lor \fn{Aleph}_0(X)$ false, so $\fn{Aleph_1}(X)$ fails.)
~~~~

**Scope**  
Review-time pull request reference yes (#478 L54)

**Attribution**  
bn, ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1071 · BN-SRC-263, F9-EN-SOL-ALEPH-ONE-SMALLER-SUBSETS, TR-CARRIED-BN-SRC-263 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/second-order-logic/sol-and-set-theory/cardinalities.tex#L55)

## OLP-e9222415aaa

**Reported** · notation

content/second-order-logic/sol-and-set-theory/power-of-continuum.tex · line 118

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
This is ruled out be the last conjunct, which requires the association between elements of $s(Y)$ and subsets of $s(Z)$ via $s(R)$ to be !!{injective}.
~~~~

**Correction or proposal**

~~~~text
Change 'subsets of $s(Z)$' to 'subsets of $s(X)$' and 'ruled out be' to 'ruled out by'.
~~~~

**Evidence**

~~~~text
Proof of $\fn{Cont}(Y)$ says 'subsets of $s(Z)$' instead of 'subsets of $s(X)$' (and typos 'be' for 'by'). (The variable $Z$ does not appear in $\fn{Cont}(Y)$ (which uses $Y, X, R, x, y, z$); the proof concerns $s(Y)$ coding subsets of $s(X)$ via $s(R)$.)
~~~~

**Scope**  
Review-time pull request reference yes (#478 L118)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1073 · BN-SRC-264, EFR-235, FR-B-144, TR-CARRIED-BN-SRC-264 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/second-order-logic/sol-and-set-theory/power-of-continuum.tex#L118)

## OLP-2591213ba07

**Reported** · mathematics

content/second-order-logic/sol-and-set-theory/power-of-continuum.tex · line 124

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
$\cardeq{\Domain{M}}{\Real}$ iff \begin{multline*} \Sat{M}{\lexists[X][\lexists[Y][\lexists[R][(\fn{Aleph}_0(X) \land \fn{Pow}(Y, R, X) \land \\ \lexists[u][(\lforall[x][\lforall[y][(\eq[u(x)][u(y)] \lif \eq[x][y])]] \land {} \\\lforall[y][(Y(y) \lif \lexists[x][\eq[y][u(x)]])])])]]]}. \end{multline*}
~~~~

**Correction or proposal**

~~~~text
Use $\fn{Cont}(Y)$ and require $\lforall[x][Y(u(x))]$ so $u$ injects $\Domain{M}$ into (and bijects with) $Y$.
~~~~

**Evidence**

~~~~text
Displayed formula uses $\fn{Pow}(Y,R,X)$ (allowing repeated codes) and fails to require $u(\Domain{M}) \subseteq Y$, making it true for every domain of size $\ge |\Real|$. (Counterexample: take $|\Domain{M}| = 2^{|\Real|} > |\Real|$, pick $X \subseteq \Domain{M}$ of size $\aleph_0$, $Y \subseteq \Domain{M}$ coding $\Pow{X}$, and $u = \mathrm{id}_{\Domain{M}}$; then $u$ is injective and hits every $y \in Y$, satisfying the formula even though $|\Domain{M}| > |\Real|$.)
~~~~

**Scope**  
Review-time pull request reference yes (#478 L126)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1074 · BN-SRC-265, EFR-236, FR-B-145, TR-CARRIED-BN-SRC-265 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/second-order-logic/sol-and-set-theory/power-of-continuum.tex#L124)

## OLP-c5795d228fc

**Reported** · notation

content/second-order-logic/sol-and-set-theory/power-of-continuum.tex · line 62

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\lforall[x][(Y(x) \lif \lforall[Z][(\fn{Codes}(x, R, Z) \lif Z \subseteq X)]]
~~~~

**Correction or proposal**

~~~~text
Insert the missing ')' before the final ']': \lforall[x][(Y(x) \lif \lforall[Z][(\fn{Codes}(x, R, Z) \lif Z \subseteq X)])].
~~~~

**Evidence**

~~~~text
ERRATA_APPLIED entry flagging a missing closing outer parenthesis in the second conjunct of $\fn{Pow}(Y, R, X)$. (Counting parentheses in (Y(x) \lif \lforall[Z][(\fn{Codes}(x, R, Z) \lif Z \subseteq X)] shows two '(' after \lforall[x][ and only one ')', leaving the outer implication unclosed.)
~~~~

**Scope**  
Review-time pull request reference yes (#478 L63)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1072 · EFR-237, FR-B-146, TR-CARRIED-EFR-237 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/second-order-logic/sol-and-set-theory/power-of-continuum.tex#L62)

## OLP-586f925fc3e

**Reported** · mathematics

content/second-order-logic/syntax-and-semantics/inf-count.tex · line 56

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
A set $M$ is !!{enumerable} if there is an enumeration \[ m_0, m_1, m_2, \dots \] of its !!{element}s (without repetitions but possibly finite). Such an enumeration exists iff there is !!a{element} $z \in M$ and a function $f\colon M \to M$ such that $z$, $f(z)$, $f(f(z))$, \dots, are all the !!{element}s of~$M$.
~~~~

**Correction or proposal**

~~~~text
Specify 'A non-empty set $M$' (which holds automatically for structure domains).
~~~~

**Evidence**

~~~~text
States the characterization of enumerability via $z \in M$ and $f\colon M \to M$ for any set $M$ without requiring $M$ to be non-empty. (The empty set is enumerable but has no element $z \in \emptyset$.)
~~~~

**Scope**  
Review-time pull request reference yes (#478 L63)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1075 · ES-FORM-15-15, TR-CARRIED-ES-FORM-15-15 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/second-order-logic/syntax-and-semantics/inf-count.tex#L56)

## OLP-7261b8ad40d

**Reported** · mathematics

content/second-order-logic/syntax-and-semantics/inf-count.tex · line 63

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Such an enumeration exists iff there is !!a{element} $z \in M$ and a function $f\colon M \to M$ such that $z$, $f(z)$, $f(f(z))$, \dots, are all the !!{element}s of~$M$.
~~~~

**Correction or proposal**

~~~~text
Restrict the characterization to nonempty sets M (such as domains of structures).
~~~~

**Evidence**

~~~~text
Unmarked Bengali addition ('সেটটি অশূন্য হলে') restricts the equivalence to nonempty sets M, since an empty set has no element z in M. (If M = \emptyset, M is enumerable via the empty list, yet no z \in M exists; requiring M to be nonempty makes the biconditional true for arbitrary sets.)
~~~~

**Scope**  
Review-time pull request reference yes (#478 L63)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1076 · unmarked-inf-count.tex-1, TR-CARRIED-unmarked-inf-count.tex-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/second-order-logic/syntax-and-semantics/inf-count.tex#L63)

## OLP-677f6145623

**Reported** · mathematics

content/second-order-logic/syntax-and-semantics/inf-count.tex · line 68

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
On the other hand, if such a $z$ and $f$ exist, then $z$, $f(z)$, $f(f(z))$, \dots, is an enumeration of~$M$, and $M$ is !!{enumerable}.
~~~~

**Correction or proposal**

~~~~text
State that removing repetitions from z, f(z), f(f(z)), ... yields an enumeration of M (or drop the repetition-free stipulation in line 63).
~~~~

**Evidence**

~~~~text
Unmarked Bengali addition ('থেকে পুনরাবৃত্তি বাদ দিয়ে') observes that z, f(z), f(f(z)), ... can repeat elements (and must when M is finite), conflicting with '(without repetitions)' in line 63. (Line 63 stipulates an enumeration is without repetitions, while lines 66-67 set f(m_k) = m_k on the last element of a finite set, so z, f(z), f(f(z)), ... repeats that element indefinitely.)
~~~~

**Scope**  
Review-time pull request reference yes (#478 L69)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1077 · unmarked-inf-count.tex-2, TR-CARRIED-unmarked-inf-count.tex-2 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/second-order-logic/syntax-and-semantics/inf-count.tex#L68)

## OLP-560d72a2ac2

**Reported** · mathematics

content/second-order-logic/syntax-and-semantics/inf-count.tex · line 87

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Define $f(m_k) = m_{k+1}$ and let $s(z) = m_0$ and $s(u) = f$.
~~~~

**Correction or proposal**

~~~~text
Define f(m_k) = m_{k+1} if m_{k+1} exists, and f(m_k) = m_k if m_k is the last element of a finite enumeration.
~~~~

**Evidence**

~~~~text
In the forward proof of Count, the repetition-free enumeration may be finite (lines 85-86), yet f(m_k) = m_{k+1} leaves f undefined on the last element (unlike lines 66-67, which add f(m_k) = m_k). (Also tracked as EFR-241.) (For a finite domain {m_0, ..., m_n}, m_{n+1} does not exist so f(m_k) = m_{k+1} fails to define a total function |M| -> |M|; setting f(m_n) = m_n matches lines 66-67 and fixes the proof.)
~~~~

**Scope**  
Review-time pull request reference yes (#478 L87)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1078 · BN-SRC-254, FR-B-147, TR-CARRIED-BN-SRC-254 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/second-order-logic/syntax-and-semantics/inf-count.tex#L87)

## OLP-930be756b1f

**Reported** · notation

content/second-order-logic/syntax-and-semantics/satisfaction.tex · line 58

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If $s$ is !!a{variable} assignment for !!a{structure}~$\Struct M$ and $m \in \Domain{M}$, then the assignment~$\Subst{s}{m}{x}$ is the !!{variable} assignment defined by \[\Subst{s}{m}{y} = \begin{cases} m & \text{if } y \ident x\\ s(y) & \text{otherwise}, \end{cases}\] If $X$ is an $n$-place relation !!{variable} and $M \subseteq \Domain{M}^n$, then $\Subst{s}{M}{X}$ is the !!{variable} assignment defined by \[\Subst{s}{M}{y} = \begin{cases} M & \text{if } y \ident X\\ s(y) & \text{otherwise}. \end{cases}\] If $u$ is an $n$-place function !!{variable} and $f\colon \Domain{M}^n \to \Domain{M}$, then $\Subst{s}{f}{u}$ is the !!{variable} assignment defined by \[\Subst{s}{f}{y} = \begin{cases} f & \text{if } y \ident u\\ s(y) & \text{otherwise}. \end{cases}\]
~~~~

**Correction or proposal**

~~~~text
Write \Subst{s}{m}{x}(y), \Subst{s}{M}{X}(y), and \Subst{s}{f}{u}(y) on the left-hand sides of the three displays.
~~~~

**Evidence**

~~~~text
The three modified-assignment displays write \Subst{s}{m}{y}, \Subst{s}{M}{y}, and \Subst{s}{f}{y} on the LHS instead of evaluating \Subst{s}{m}{x}, \Subst{s}{M}{X}, and \Subst{s}{f}{u} at y. (In lines 69, 76, and 83 at a699128f, \Subst{s}{m}{y} renders as s[m/y] (an assignment, not its value at y, and missing x/X/u) instead of s[m/x](y), s[M/X](y), s[f/u](y).)
~~~~

**Scope**  
Review-time pull request reference yes (#478 L69)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1079 · EFR-244, TR-CARRIED-EFR-244 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/second-order-logic/syntax-and-semantics/satisfaction.tex#L58)

## OLP-ffda38f9fc5

**Reported** · notation

content/second-order-logic/syntax-and-semantics/satisfaction.tex · line 67

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\[\Subst{s}{m}{y} = \begin{cases} m & \text{if } y \ident x\\ s(y) & \text{otherwise}, \end{cases}\] If $X$ is an $n$-place relation !!{variable} and $M \subseteq \Domain{M}^n$, then $\Subst{s}{M}{X}$ is the !!{variable} assignment defined by \[\Subst{s}{M}{y} = \begin{cases} M & \text{if } y \ident X\\ s(y) & \text{otherwise}. \end{cases}\] If $u$ is an $n$-place function !!{variable} and $f\colon \Domain{M}^n \to \Domain{M}$, then $\Subst{s}{f}{u}$ is the !!{variable} assignment defined by \[\Subst{s}{f}{y} = \begin{cases} f & \text{if } y \ident u\\ s(y) & \text{otherwise}. \end{cases}\]
~~~~

**Correction or proposal**

~~~~text
Replace the three left-hand sides with \Subst{s}{m}{x}(y), \Subst{s}{M}{X}(y), and \Subst{s}{f}{u}(y).
~~~~

**Evidence**

~~~~text
Writes \Subst{s}{m}{y}, \Subst{s}{M}{y}, and \Subst{s}{f}{y} on the left-hand sides instead of \Subst{s}{m}{x}(y), \Subst{s}{M}{X}(y), and \Subst{s}{f}{u}(y). (The defined assignments are \Subst{s}{m}{x}, \Subst{s}{M}{X}, and \Subst{s}{f}{u} evaluated at the variable y.)
~~~~

**Scope**  
Review-time pull request reference yes (#478 L69)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1080 · FR-B-149, TR-CARRIED-FR-B-149 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/second-order-logic/syntax-and-semantics/satisfaction.tex#L67)
