# Open Logic Project · Incompleteness

Open Logic Project contributors

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

106 reported

## OLP-d8d62ba344e

**Reported** · mathematics

content/incompleteness/arithmetization-syntax/coding-formulas.tex · line 25

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item There are $n$, $j < x$, and $z < x$ such that for each $i < n$, $\fn{Term}((z)_i)$ and $x = $ \[ \Gn{\Obj P^n_j(} \concat \fn{flatten}(z) \concat \Gn{)}. \]
~~~~

**Correction or proposal**

~~~~text
Add the length requirement '\len{z} = n' to clause (1).
~~~~

**Evidence**

~~~~text
Clause (1) in the Atom(x) proof checks that the first n entries of z are terms but omits \len{z} = n, permitting sequences with extra entries. (For n = 1 and z = \tuple{\Gn{t_0}, \Gn{t_1}} of length 2, \forall i < 1 \fn{Term}((z)_i) holds, while \fn{flatten}(z) outputs both entries, making Atom accept the ill-formed 2-argument string P^1_j(t_0, t_1).)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L25)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 305 · BN-SRC-205, EFR-120, FR-B-070, TR-CARRIED-BN-SRC-205 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/arithmetization-syntax/coding-formulas.tex#L25)

## OLP-946f0f604db

**Reported** · mathematics

content/incompleteness/arithmetization-syntax/coding-formulas.tex · line 50

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The code for each $s_i$ (and indeed of the code of the sequence $\tuple{s_0, \dots, s_{k-1}}$) is less than the code~$x$ of~$s$.
~~~~

**Correction or proposal**

~~~~text
State that each subformula code is \le x and hence the formation-sequence code is bounded by a primitive recursive function of x (e.g. p_{k-1}^{k(x+1)} with k = \len{x}, as in coding-terms.tex); also fix 'of the code of'.
~~~~

**Evidence**

~~~~text
Proof of prop:frm-primrec falsely claims that the code of each subformula s_i and of the entire formation sequence \tuple{s_0, ..., s_{k-1}} is strictly less than x. (Even for a 1-step atomic formula s_0 = s with code x >= 2, \Gn{s_0} = x is not strictly less than x, and the sequence code \tuple{x} = 2^{x+1} > x.)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L49)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 306 · BN-SRC-206, ES-FORM-06-08, TR-CARRIED-BN-SRC-206 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/arithmetization-syntax/coding-formulas.tex#L50)

## OLP-6e2f43d59ee

**Reported** · mathematics

content/incompleteness/arithmetization-syntax/coding-formulas.tex · line 85

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
So $\fn{Sent}(x)$ holds iff \begin{multline*} \bforall{i<\len{x}}{\bforall{z<x}{}}\\ (\bexists{j<z}{z=\Gn{\Obj v_j}} \lif \lnot\fn{FreeOcc}(x,z,i)). \end{multline*}
~~~~

**Correction or proposal**

~~~~text
Prepend '\fn{Frm}(x) \land ' to the defining formula for \fn{Sent}(x).
~~~~

**Evidence**

~~~~text
The definition of \fn{Sent}(x) omits the conjunct \fn{Frm}(x), allowing non-formulas to satisfy the free-occurrence test vacuously. (For x = 0 (\len{0} = 0) or a non-formula such as x = \Gn{(((}, \fn{FreeOcc}(x, z, i) is false for all z, i, so the implication holds vacuously and Sent(x) falsely accepts non-formulas.)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L87)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 307 · EFR-121, FR-B-071, TR-CARRIED-EFR-121 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/arithmetization-syntax/coding-formulas.tex#L85)

## OLP-b2c69e18175

**Reported** · mathematics

content/incompleteness/arithmetization-syntax/coding-symbols.tex · line 42

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\lexists & \eq & ( & ) & ,\\ \tuple{0, 6} & \tuple{0, 7} & \tuple{0, 8} & \tuple{0, 9} & \tuple{0, 10}
~~~~

**Correction or proposal**

~~~~text
Add tag-guarded symbol codes for \ltrue (e.g. \tuple{0, 11} under prvTrue) and \liff (e.g. \tuple{0, 12} under prvIff).
~~~~

**Evidence**

~~~~text
The logical-symbol code table ends at \tuple{0, 10} and omits symbol codes for \ltrue and \liff when tags prvTrue or prvIff are enabled. (coding-formulas.tex line 36 explicitly contains \tagitem{prvTrue}{$x = \Gn{\ltrue}$.}{}, which requires \scode{\ltrue} to be defined when prvTrue is active, yet coding-symbols.tex assigns no code to \ltrue.)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L42)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 308 · EFR-122, FR-B-072, TR-CARRIED-EFR-122 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/arithmetization-syntax/coding-symbols.tex#L42)

## OLP-4f868fd6ee7

**Reported** · mathematics

content/incompleteness/arithmetization-syntax/coding-terms.tex · line 66

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item there is an $n$ and a number~$z = \tuple{z_1, \dots, z_n}$ such that each $z_l$ is equal to some $(y)_{i'}$ for $i' < i$ and \[ (y)_i = \Gn{\Obj f^n_j(} \concat \fn{flatten}(z) \concat \Gn{)}, \]
~~~~

**Correction or proposal**

~~~~text
Change 'there is an $n$ and a number~$z$' to 'there are $n$, $j$, and a number~$z$'.
~~~~

**Evidence**

~~~~text
Clause (3) in the proof of prop:term-primrec uses the function index j in \Obj f^n_j without quantifying j alongside n. (In clause (3), j occurs free in \Gn{\Obj f^n_j(}, yet line 76 immediately refers to 'The indices $j$, $n$ ... in (3)'.)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L66)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 309 · EFR-123, FR-B-073, TR-CARRIED-EFR-123 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/arithmetization-syntax/coding-terms.tex#L66)

## OLP-5e4b04b4dac

**Reported** · notation

content/incompleteness/arithmetization-syntax/proofs-in-ax.tex · line 103

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
A line in $\delta$ is justified by \QR{} if it is of the form $!B \lif \lforall[x][!A(x)]$, a preceding line is $!B \lif !A(c)$ for some !!{constant}~$c$, and $c$ does on occur in~$!B$. This is the case iff \begin{enumerate} \item there is !!a{sentence}~$!B$ and \item !!a{formula}~$!A(x)$ with a single variable~$x$ free so that \item line $i$ contains $!B \lif \lforall[x][!A(x)]$ \item some line $j < i$ contains $!B \lif \Subst{!A}{c}{x}$ for a constant~$c$ \item which does not occur in~$!B$. \end{enumerate} All of these can be tested primitive recursively, since the G\"odel numbers of $!B$, $!A(x)$, and $x$ are less than the G\"odel number of the formula on line~$i$, and that of $a$ less than the G\"odel number of the formula on line~$j$:
~~~~

**Correction or proposal**

~~~~text
Change 'does on occur' to 'does not occur' on line 110 and change '$a$' to '$c$' on line 121.
~~~~

**Evidence**

~~~~text
Line 110 has typo 'does on occur' for 'does not occur', and line 121 says the Gödel number of a (rather than constant c) is less than that of line j. (Line 110 is a typographical error for 'does not occur'; line 120 already bounded $!A(x)$ (coded by $a$) by line $i$, so the remaining constant $c$ from line $j$ was clearly intended on line 121.)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L110)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 310 · BN-SRC-216, TR-CARRIED-BN-SRC-216 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/arithmetization-syntax/proofs-in-ax.tex#L103)

## OLP-5a1e6e80993

**Reported** · mathematics

content/incompleteness/arithmetization-syntax/proofs-in-ax.tex · line 121

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{multline*} \fn{QR}_1(d, i) \defiff \bexists{b < (d)_i}{\bexists{x < (d)_i}{\bexists{a < (d)_i}{\bexists{c < (d)_j}{(}}}} \\ \fn{Var}(x) \land \fn{Const}(c) \land {} \\ (d)_i = \Gn{(} \concat b \concat \Gn{\lif} \concat \Gn{\lforall} \concat x \concat a \concat \Gn{)} \land {}\\ (d)_j = \Gn{(} \concat b \concat \Gn{\lif} \concat \fn{Subst}(a,c,x) \concat \Gn{)} \land {}\\ \fn{Sent}(b) \land \fn{Sent}(\fn{Subst}(a,c,x)) \land {} \bforall{k < \len{b}}{(b)_k \neq (c)_0}) \end{multline*} Here we assume that $c$ and $x$ are the G\"odel numbers of the variable and constant considered as terms (i.e., not their symbol codes). We test that $x$ is the only free variable of~$!A(x)$ by testing if $\Subst{!A(x)}{c}{x}$ is !!a{sentence}, and ensure that $c$ does not occur in $!B$ by requiring that every symbol of~$!B$ is different from~$c$.
~~~~

**Correction or proposal**

~~~~text
Require that c occurs in neither !B nor !A(x) (adding \bforall{k<\len{a}}{(a)_k \neq (c)_0}), check \fn{Frm}(a), and handle vacuous x via a fresh-constant bound.
~~~~

**Evidence**

~~~~text
Unmarked Bengali rewrite of QR_1 fixes the missing side condition that c must not occur in !A(x) (and adds \fn{Frm}(a) and a fresh-constant bound when x is not free in !A(x)). (Without forbidding c in !A(x), take !A(x) to be (x = c); from valid premise !B \lif (c = c), Subst(!A,c,x) = (c = c) is a sentence and c does not occur in !B, so EN's QR_1 unsoundly accepts !B \lif \forall x (x = c).)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L121)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 311 · unmarked-proofs-in-ax-1, TR-CARRIED-unmarked-proofs-in-ax-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/arithmetization-syntax/proofs-in-ax.tex#L121)

## OLP-009514751ef

**Reported** · mathematics

content/incompleteness/arithmetization-syntax/proofs-in-ax.tex · line 124

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\fn{QR}_1(d, i) \defiff \bexists{b < (d)_i}{\bexists{x < (d)_i}{\bexists{a < (d)_i}{\bexists{c < (d)_j}{(}}}}
~~~~

**Correction or proposal**

~~~~text
Bind j with an outer bounded existential quantifier \bexists{j < i}.
~~~~

**Evidence**

~~~~text
In the displayed definition of \fn{QR}_1(d, i), the preceding-line index j used in (d)_j and c < (d)_j is never bound. (j is neither an argument of \fn{QR}_1(d, i) nor quantified inside its body, leaving (d)_j and c < (d)_j with an unbound variable.)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L124)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 312 · BN-SRC-215, TR-CARRIED-BN-SRC-215 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/arithmetization-syntax/proofs-in-ax.tex#L124)

## OLP-2aaed28cd25

**Reported** · mathematics

content/incompleteness/arithmetization-syntax/proofs-in-ax.tex · line 124

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\fn{QR}_1(d, i) \defiff \bexists{b < (d)_i}{\bexists{x < (d)_i}{\bexists{a < (d)_i}{\bexists{c < (d)_j}{(}}}}
~~~~

**Correction or proposal**

~~~~text
Add $\bexists{j < i}$, check that $c$ does not occur in $a$ (and prose $!A(x)$, fixing "does on" and "$a$" to "$c$"), and bound $c$ independently of its occurrence in $(d)_j$.
~~~~

**Evidence**

~~~~text
Leaves the premise line index $j$ unbound (missing $\bexists{j < i}$), omits checking that $c$ does not occur in $!A(x)$ (and prose writes $a$ instead of $c$), and bounds $c < (d)_j$ which fails when $x$ is not free in $!A(x)$. (Without $\bexists{j < i}$, $j$ is free in $\fn{QR}_1(d,i)$; without excluding $c$ from $!A(x)$, $!B \lif c=c$ would justify $!B \lif \lforall[x][x=c]$.)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L124)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 313 · ES-FORM-06-09 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/arithmetization-syntax/proofs-in-ax.tex#L124)

## OLP-c6cce0617de

**Reported** · mathematics

content/incompleteness/arithmetization-syntax/proofs-in-ax.tex · line 146

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\fn{Deriv}(d) \defiff \bforall{i < \len{d}}{(\fn{IsAx}((d)_i) \lor \fn{MP}(d,i) \lor \fn{QR}(d, i))}
~~~~

**Correction or proposal**

~~~~text
Conjoin a valid-sequence check \fn{Seq}(d) (and non-emptiness / sentence checks) to \fn{Deriv}(d).
~~~~

**Evidence**

~~~~text
Unmarked Bengali rewrite added \fn{Seq}(d) and \fn{Sent}((d)_i) to \fn{Deriv}(d) because EN accepts non-sequence numbers with prime gaps and empty codes 0, 1. (If !A is an axiom, non-sequence d = 2^{\Gn{!A}+1} \cdot 5 (skipping prime 3) has \len{d} = 1 and (d)_0 = \Gn{!A} under sequences.tex, so EN's \fn{Deriv}(d) falsely returns true; likewise d = 0, 1 satisfy \forall i < 0 vacuously.)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L145)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 314 · unmarked-proofs-in-ax-2, ES-FORM-06-10, TR-CARRIED-unmarked-proofs-in-ax-2 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/arithmetization-syntax/proofs-in-ax.tex#L146)

## OLP-350d89a47c9

**Reported** · notation

content/incompleteness/arithmetization-syntax/proofs-in-ax.tex · line 200

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\fn{hCond}(s, y, n+1) & = \Gn{(} \concat (s)_{n} \concat \Gn{\lif} \concat \fn{Cond}(s, y, n) \concat \Gn{)}
~~~~

**Correction or proposal**

~~~~text
Replace '\fn{Cond}(s, y, n)' with '\fn{hCond}(s, y, n)'.
~~~~

**Evidence**

~~~~text
The recursive step defining \fn{hCond}(s, y, n+1) calls the undefined 3-argument \fn{Cond}(s, y, n) instead of recursing on \fn{hCond}(s, y, n). (\fn{Cond} is defined on the next line as a 2-argument function \fn{Cond}(s, y) = \fn{hCond}(s, y, \len{s}); calling \fn{Cond}(s, y, n) is ill-defined and breaks the primitive recursion.)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L201)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 315 · BN-SRC-217, ES-FORM-06-11, TR-CARRIED-BN-SRC-217 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/arithmetization-syntax/proofs-in-ax.tex#L200)

## OLP-3dd0eded71b

**Reported** · mathematics

content/incompleteness/arithmetization-syntax/proofs-in-ax.tex · line 203

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\Prf[\Gamma](x, y) & \defiff \bexists{s < \fn{sequenceBound}(x,x)}{(} \\ &\qquad (x)_{\len{x}-1} = \fn{Cond}(s,y) \land {} \\ &\qquad\bforall{i<\len{s}}{(s)_i \in \Gamma} \land {} \\ &\qquad\fn{Deriv}(x)).
~~~~

**Correction or proposal**

~~~~text
Require \len{x} > 0 \land \fn{Sent}(y) (and \fn{Seq}(s)) in \Prf[\Gamma](x, y).
~~~~

**Evidence**

~~~~text
Unmarked Bengali rewrite added \len{x} > 0 \land \fn{Sent}(y) and \fn{Seq}(s) to \Prf[\Gamma](x, y) because EN accepts x = 0, y = 0. (Take x = 0, y = 0, s = 0: \len{0} = 0, (0)_0 = 0 = \fn{hCond}(0, 0, 0) = \fn{Cond}(0, 0), \forall i < 0 holds vacuously, and \fn{Deriv}(0) holds vacuously, so EN makes \Prf[\Gamma](0, 0) true even though 0 is neither a derivation nor a sentence.)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L202)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 316 · unmarked-proofs-in-ax-3, TR-CARRIED-unmarked-proofs-in-ax-3 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/arithmetization-syntax/proofs-in-ax.tex#L203)

## OLP-a31c50691b0

**Reported** · mathematics

content/incompleteness/arithmetization-syntax/proofs-in-lk.tex · line 102

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\len{s} = 2 \land \bforall{i<\len{(s)_0} + \len{(s)_1}}{\fn{Sent}(((s)_0 \concat (s)_1)_i)}
~~~~

**Correction or proposal**

~~~~text
Require valid sequence codes (no prime gaps) in Sequent(s) and valid node-tuple lengths (2, 4, or 5 according to (p)_0) in Correct(p).
~~~~

**Evidence**

~~~~text
Unmarked Bengali rewrite added \fn{Seq} checks to Sequent(s) and added \fn{LKNode}(p)/\fn{LKLocal}(p) to check sequence validity and tuple arities in Correct(p). (Non-sequence 42 = 2^1 \cdot 3^1 \cdot 7^1 has \len{42} = 2 and (42)_0 = (42)_1 = 0, so EN's Sequent(42) is true; likewise malformed tuple p = \tuple{0, s, 999} of length 3 passes EN's Correct(p) when InitSeq(s) holds.)
~~~~

**Scope**  
Review-time pull request reference other lines (#476)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 319 · unmarked-proofs-in-lk-2, TR-CARRIED-unmarked-proofs-in-lk-2 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/arithmetization-syntax/proofs-in-lk.tex#L102)

## OLP-40c65257851

**Reported** · mathematics

content/incompleteness/arithmetization-syntax/proofs-in-lk.tex · line 110

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
$\Gamma \Sequent \Delta$ is an initial sequent if either there is !!a{sentence}~$!A$ such that $\Gamma \Sequent \Delta$ is $!A \Sequent !A$, or there is a term~$t$ such that $\Gamma \Sequent \Delta$ is $\emptyset \Sequent \eq[t][t]$. In terms of G\"odel numbers, $\fn{InitSeq}(s)$ holds iff \begin{align*} \bexists{x < s}{} (\fn{Sent}(x) & \land s = \tuple{\tuple{x},\tuple{x}}) \lor {}\\ \bexists{t<s}{} (\fn{Term}(t) & \land s = \tuple{0, \tuple{\Gn{{\eq}(} \concat t \concat \Gn{,} \concat t \concat \Gn{)}}}). \end{align*}
~~~~

**Correction or proposal**

~~~~text
Include the \lfalse \Sequent (under prvFalse) and \Sequent \ltrue (under prvTrue) initial sequents in InitSeq(s) and replace \fn{Term}(t) with \fn{ClTerm}(t).
~~~~

**Evidence**

~~~~text
Unmarked Bengali rewrite of InitSeq(s) added initial sequents for \lfalse and \ltrue and tightened \fn{Term}(t) to \fn{ClTerm}(t) (plus added prvIff rule codes 21-22, which upstream LK does not define). (first-order-logic/sequent-calculus/rules-and-proofs.tex lines 57-58 define \lfalse \Sequent and \Sequent \ltrue as initial sequents of LK (and \lfalse is in coding-symbols.tex), yet InitSeq(s) omits them; also LK sequents here contain sentences, so t in t=t must be closed (\fn{ClTerm}(t)).)
~~~~

**Scope**  
Review-time pull request reference other lines (#476)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 320 · unmarked-proofs-in-lk-1, TR-CARRIED-unmarked-proofs-in-lk-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/arithmetization-syntax/proofs-in-lk.tex#L110)

## OLP-8a60598111c

**Reported** · mathematics

content/incompleteness/arithmetization-syntax/proofs-in-lk.tex · line 127

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\bexists{t<s}{} (\fn{Term}(t) & \land s = \tuple{0, \tuple{\Gn{{\eq}(} \concat t \concat \Gn{,} \concat t \concat \Gn{)}}}).
~~~~

**Correction or proposal**

~~~~text
Replace "a term~$t$" and $\fn{Term}(t)$ with "a closed term~$t$" and $\fn{ClTerm}(t)$ (and require closed terms in $\fn{FollowsBy}_{\RightR\lexists}$).
~~~~

**Evidence**

~~~~text
Uses $\fn{Term}(t)$ (and "a term~$t$") instead of $\fn{ClTerm}(t)$ for the initial sequent $\emptyset \Sequent \eq[t][t]$, allowing open terms even though sequents consist of sentences. ($\fn{Sequent}(s)$ requires all formulas in a sequent to be sentences, so $\eq[t][t]$ requires $t$ to be closed.)
~~~~

**Scope**  
Review-time pull request reference other lines (#476)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 321 · ES-FORM-06-13, TR-CARRIED-ES-FORM-06-13 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/arithmetization-syntax/proofs-in-lk.tex#L127)

## OLP-11182d863ba

**Reported** · notation

content/incompleteness/arithmetization-syntax/proofs-in-lk.tex · line 195

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
We then define $\fn{Correct}(p)$ as \begin{multline*}   \fn{Sequent}(\fn{EndSequent}(p)) \land {}\\    [(\fn{LastRule}(p) = 1 \land    \fn{FollowsBy}_{\LeftR\Weakening}(p)) \lor \dots \lor {}\\   (\fn{LastRule}(p) = 20 \land \fn{FollowsBy}_{\eq}(p)) \lor {}\\   (p)_0 = 0 \land \fn{InitSeq}(\fn{EndSequent}(p))] \end{multline*} The first line ensures that the end-sequent of~$d$ is actually a sequent consisting of !!{sentence}s. The last line covers the case where $p$ is just an initial sequent.
~~~~

**Correction or proposal**

~~~~text
Replace the explanatory \(d\) by \(p\), the argument in the displayed correctness condition. The translation retains the accepted \(d\) pending upstream review.
~~~~

**Evidence**

~~~~text
The correctness display is expressed in \(p\), but its next sentence describes the end-sequent of \(d\). The final sentence returns to \(p\). No local identification of \(d\) is given.
~~~~

**Scope**  
Review-time pull request reference yes (#476 L212)

**Attribution**  
ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 322 · F9-EN-TA-LK-02, TR-CARRIED-F9-EN-TA-LK-02 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/arithmetization-syntax/proofs-in-lk.tex#L195)

## OLP-8a268cd4fe1

**Reported** · notation

content/incompleteness/arithmetization-syntax/proofs-in-lk.tex · line 209

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
(p)_0 = 0 \land \fn{InitSeq}(\fn{EndSequent}(p))] \end{multline*} The first line ensures that the end-sequent of~$d$ is actually a sequent consisting of !!{sentence}s.
~~~~

**Correction or proposal**

~~~~text
Change 'the end-sequent of~$d$' on line 212 to 'the end-sequent of~$p$'.
~~~~

**Evidence**

~~~~text
Note flags both an undefined \fn{InitialSeq} in the formula (already fixed upstream to \fn{InitSeq} at line 210) and the wrong metavariable $d$ instead of $p$ on line 212. (While line 210 at a699128f already has \fn{InitSeq}, line 212 still refers to 'the end-sequent of~$d$' even though the derivation code throughout prop:followsby and line 214 is $p$.)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L212)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 323 · BN-SRC-210, TR-CARRIED-BN-SRC-210 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/arithmetization-syntax/proofs-in-lk.tex#L209)

## OLP-573a6de63c3

**Reported** · notation

content/incompleteness/arithmetization-syntax/proofs-in-lk.tex · line 212

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The first line ensures that the end-sequent of~$d$ is actually a sequent consisting of !!{sentence}s.
~~~~

**Correction or proposal**

~~~~text
Replace of~$d$ with of~$p$.
~~~~

**Evidence**

~~~~text
Refers to the derivation's G\"odel number as $d$ instead of $p$ in the explanation of $\fn{Correct}(p)$. ($\fn{Correct}(p)$ and the next sentence both denote the derivation code by $p$, not $d$.)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L212)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 324 · ES-FORM-06-14, TR-CARRIED-ES-FORM-06-14 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/arithmetization-syntax/proofs-in-lk.tex#L212)

## OLP-2e25619f2ed

**Reported** · notation

content/incompleteness/arithmetization-syntax/proofs-in-lk.tex · line 228

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{prop}   \ollabel{prop:deriv}   The relation $\fn{Deriv}(p)$ which holds if $p$ is the G\"odel   number of a correct !!{derivation}~$\pi$, is primitive recursive. \end{prop} \begin{proof}   !!^a{derivation}~$\pi$ is correct if every one of its inferences   is a correct application of a rule, i.e., if every one of its   sub-!!{derivation}s ends in a correct inference. So, $\fn{Deriv}(d)$   iff   \[   \bforall{i<\len{\fn{SubtreeSeq}(p)}}{\fn{Correct}((\fn{SubtreeSeq}(p))_i)}.   \]
~~~~

**Correction or proposal**

~~~~text
Replace the proof occurrence \(\fn{Deriv}(d)\) by \(\fn{Deriv}(p)\), or explicitly bind \(d=p\). The translation retains the accepted \(d\).
~~~~

**Evidence**

~~~~text
The proposition introduces \(\fn{Deriv}(p)\), and the displayed proof condition uses \(\fn{SubtreeSeq}(p)\), but the connecting sentence writes \(\fn{Deriv}(d)\).
~~~~

**Scope**  
Review-time pull request reference yes (#476 L243)

**Attribution**  
ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 325 · F9-EN-TA-LK-03, TR-CARRIED-F9-EN-TA-LK-03 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/arithmetization-syntax/proofs-in-lk.tex#L228)

## OLP-d5646854249

**Reported** · notation

content/incompleteness/arithmetization-syntax/proofs-in-lk.tex · line 243

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
So, $\fn{Deriv}(d)$ iff \[ \bforall{i<\len{\fn{SubtreeSeq}(p)}}{\fn{Correct}((\fn{SubtreeSeq}(p))_i)}. \]
~~~~

**Correction or proposal**

~~~~text
Change '$\fn{Deriv}(d)$' on line 243 to '$\fn{Deriv}(p)$'.
~~~~

**Evidence**

~~~~text
Note flags both unbound variable $d$ in \fn{Deriv}(d) on line 243 and a missing closing ')' of \fn{Correct} (already fixed upstream on line 246). (Although line 246 at a699128f already closes \fn{Correct}((\fn{SubtreeSeq}(p))_i), line 243 still defines \fn{Deriv}(d) in terms of free variable p instead of matching prop:deriv's \fn{Deriv}(p).)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L243)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 326 · BN-SRC-211, ES-FORM-06-15, TR-CARRIED-BN-SRC-211 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/arithmetization-syntax/proofs-in-lk.tex#L243)

## OLP-be530830cbe

**Reported** · notation

content/incompleteness/arithmetization-syntax/proofs-in-lk.tex · line 264

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
By the previous proposition, the property $\fn{Deriv}(x)$ which holds iff $x$ is the code of a correct !!{derivation}~$\pi$ in $\Log{LK}$ is primitive recursive.  If $x$ is such a code, then $\fn{EndSequent}(x)$ is the code of the end-sequent of~$\pi$, and so $(\fn{EndSequent}(x))_0$ is the code of the left side of the end sequent and $(\fn{EndSequent}(x))_1$ the right side.  So we can express ``the right side of the end-sequent of~$\pi$ is~$!A$'' as $\len{(\fn{EndSequent}(x))_1} = 1 \land ((\fn{EndSequent}(x))_1)_0 = x$.  The left side of the end-sequent of $\pi$ is of course automatically finite, we just have to express that every sentence in it is in~$\Gamma$.  Thus we can define $\Prf[\Gamma](x, y)$ by \begin{align*} & \fn{Deriv}(x) \land {} \\ & \bforall{i <   \len{(\fn{EndSequent}(x))_0}}{R_\Gamma(((\fn{EndSequent}(x))_0)_i)} \land {}\\ & \len{(\fn{EndSequent}(x))_1} = 1 \land ((\fn{EndSequent}(x))_1)_0 = y. \end{align*}
~~~~

**Correction or proposal**

~~~~text
Replace the prose formula right-hand \(x\) by \(y\), matching the declared role and final definition. The translation retains the accepted prose \(x\) pending upstream review.
~~~~

**Evidence**

~~~~text
The proposition uses \(x\) for the derivation code and \(y\) for the sentence code. The prose formula for its singleton succedent ends with equality to \(x\), while the final displayed definition ends with equality to \(y\). Those two literal right-hand variables disagree at the same stated sentence-code role.
~~~~

**Scope**  
Review-time pull request reference yes (#476 L274)

**Attribution**  
ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 327 · F9-EN-TA-LK-04, TR-CARRIED-F9-EN-TA-LK-04 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/arithmetization-syntax/proofs-in-lk.tex#L264)

## OLP-5f949b59fd1

**Reported** · notation

content/incompleteness/arithmetization-syntax/proofs-in-lk.tex · line 270

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
So we can express ``the right side of the end-sequent of~$\pi$ is~$!A$'' as $\len{(\fn{EndSequent}(x))_1} = 1 \land ((\fn{EndSequent}(x))_1)_0 = x$.
~~~~

**Correction or proposal**

~~~~text
Replace '= x' at line 274 with '= y'.
~~~~

**Evidence**

~~~~text
Lines 273-274 equate the sole right-side formula code to x (the derivation code) instead of y (the Gödel number of !A). (x is the derivation code and y is the sentence code; the displayed definition on line 282 right below correctly writes ((\fn{EndSequent}(x))_1)_0 = y.)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L274)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 328 · BN-SRC-212, TR-CARRIED-BN-SRC-212 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/arithmetization-syntax/proofs-in-lk.tex#L270)

## OLP-ef30940ba25

**Reported** · notation

content/incompleteness/arithmetization-syntax/proofs-in-lk.tex · line 273

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
$\len{(\fn{EndSequent}(x))_1} = 1 \land ((\fn{EndSequent}(x))_1)_0 = x$.
~~~~

**Correction or proposal**

~~~~text
Replace $= x$ with $= y$, matching the displayed definition of $\Prf[\Gamma](x, y)$.
~~~~

**Evidence**

~~~~text
Compares $((\fn{EndSequent}(x))_1)_0$ to $x$ (the derivation's G\"odel number) instead of $y$ (the G\"odel number of $!A$). (In $\Prf[\Gamma](x, y)$, $x$ codes $\pi$ and $y$ codes $!A$; the displayed definition below correctly writes $= y$.)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L274)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 329 · ES-FORM-06-16, TR-CARRIED-ES-FORM-06-16 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/arithmetization-syntax/proofs-in-lk.tex#L273)

## OLP-657f490d1cc

**Reported** · mathematics

content/incompleteness/arithmetization-syntax/proofs-in-lk.tex · line 33

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The last inference in~$\pi$ is a correct application of $\RightR\lexists$ iff there are sequences $\Gamma$ and $\Delta$, !!a{formula}~$!A$, a variable~$x$, and a term~$t$, such that the end-sequent of $\pi$ is $\Gamma \Sequent \Delta, \lexists[x][!A]$ and the end-sequent of $\pi_1$ is $\Gamma \Sequent \Delta, \Subst{!A}{t}{x}$. So in terms of G\"odel numbers, we have $\fn{FollowsBy}_{\RightR\lexists}(p)$ iff \begin{align*} & \bexists{g<p}{\bexists{d<p}{\bexists{a<p}{\bexists{x<p}{\bexists{t<p}{\quad}}}}}\\ & \qquad \fn{EndSequent}(p) = \tuple{ g, d \concat \tuple{\Gn{\lexists} \concat x \concat a} } \land {}\\ & \qquad \fn{EndSequent}((p)_1) = \tuple{ g, d \concat \tuple{\fn{Subst}(a, t, x)} } \land {}\\ & \qquad (p)_0 = 1 \land \fn{LastRule}(p) = 18. \end{align*}
~~~~

**Correction or proposal**

~~~~text
Require a closed term t in prose and conjoin \fn{Frm}(a) \land \fn{Var}(x) \land \fn{ClTerm}(t) in the definition of \fn{FollowsBy}_{\RightR\lexists}(p).
~~~~

**Evidence**

~~~~text
Unmarked Bengali edit to \fn{FollowsBy}_{\RightR\lexists}(p) changed 'a term t' to 'a closed term t' and added \fn{Frm}(a) \land \fn{Var}(x) \land \fn{ClTerm}(t). (LK sequents in this section consist of sentences, so \Subst{!A}{t}{x} requires a closed term t (compare proofs-in-nd.tex lines 205 & 212 which explicitly state 'closed term t' and check \fn{ClTerm}(t) \land \fn{Var}(x)); without these checks Correct(p) accepts open terms in premise (p)_1.)
~~~~

**Scope**  
Review-time pull request reference other lines (#476)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 317 · unmarked-proofs-in-lk-3, TR-CARRIED-unmarked-proofs-in-lk-3 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/arithmetization-syntax/proofs-in-lk.tex#L33)

## OLP-62b537e720b

**Reported** · notation

content/incompleteness/arithmetization-syntax/proofs-in-lk.tex · line 97

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
given a G\"odel number~$p$ of !!a{derivation}, $\fn{EndSeq}(p) = (p)_{(p)_0+1}$ gives us the G\"odel number of its end-sequent
~~~~

**Correction or proposal**

~~~~text
Rename '\fn{EndSeq}(p)' on line 98 to '\fn{EndSequent}(p)'.
~~~~

**Evidence**

~~~~text
Line 98 defines the end-sequent helper as \fn{EndSeq}(p), whereas every subsequent use in the file calls \fn{EndSequent}. (Line 98 is the sole occurrence of \fn{EndSeq}; lines 165, 168, 169, 192, 197, 206, 210, 268, 270, 271, 273, 281, 282 all use \fn{EndSequent}.)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L98)

**Attribution**  
bn, es, ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 318 · BN-SRC-209, ES-FORM-06-12, F9-EN-TA-LK-01, TR-CARRIED-BN-SRC-209 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/arithmetization-syntax/proofs-in-lk.tex#L97)

## OLP-420a16c6fca

**Reported** · mathematics

content/incompleteness/arithmetization-syntax/proofs-in-nd.tex · line 197

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\bexists{a<d}{(\fn{Discharge}(a, (d)_1, \fn{DischargeLabel}(d)) \land {}}
~~~~

**Correction or proposal**

~~~~text
Allow $\fn{DischargeLabel}(d) = 0$ as a disjunct, require $\fn{Sent}(a)$, and restrict the positive-label case to open assumptions with that label.
~~~~

**Evidence**

~~~~text
Applies $\fn{Discharge}(a, (d)_1, \fn{DischargeLabel}(d))$ unconditionally, so vacuous $\Intro{\lif}$ (discharge label $0$) falsely requires all undischarged assumptions of $\delta_1$ to equal $a$ (and checks already-discharged assumptions sharing the label). (When $\fn{DischargeLabel}(d) = 0$, $\fn{Discharge}(a, (d)_1, 0)$ fails whenever $\delta_1$ has any undischarged assumption distinct from $!A$.)
~~~~

**Scope**  
Review-time pull request reference other lines (#476)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 330 · ES-FORM-06-17, TR-CARRIED-ES-FORM-06-17 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/arithmetization-syntax/proofs-in-nd.tex#L197)

## OLP-a48bcfae7ca

**Reported** · mathematics

content/incompleteness/arithmetization-syntax/proofs-in-nd.tex · line 215

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
We then define $\fn{Correct}(d)$ as \begin{multline*} \fn{Sent}(\fn{EndFmla}(d)) \land {}\\ (\fn{LastRule}(d) = 1 \land \fn{FollowsBy}_{\Intro\land}(d)) \lor \dots \lor {}\\ (\fn{LastRule}(d) = 16 \land \fn{FollowsBy}_{\Elim\eq}(d)) \lor {}\\ \bexists{n<d}{\bexists{x<d}{(d = \tuple{0, x, n})}}. \end{multline*}
~~~~

**Correction or proposal**

~~~~text
Wrap the disjunction in Correct(d) in brackets/parentheses so \fn{Sent}(\fn{EndFmla}(d)) scopes over all disjuncts, check valid sequence/tuple structure, check \fn{Frm}(a) in \Intro\lexists, and include \fn{LastRule} consistently.
~~~~

**Evidence**

~~~~text
Unmarked Bengali fix wraps the disjunction in Correct(d) in brackets, adds \fn{NDNode}/\fn{NDLocal} (sequence and tuple-length checks), adds \fn{Frm}(a) to \Intro\lexists, and adds \fn{LastRule} to the FollowsBy examples. (Without brackets around the disjunction in Correct(d), \land binds tighter than \lor, so \fn{Sent}(\fn{EndFmla}(d)) applies only to rule 1 (\Intro\land) and non-sentence assumption d = \tuple{0, 0, 0} passes Correct(d).)
~~~~

**Scope**  
Review-time pull request reference other lines (#476)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 331 · unmarked-proofs-in-nd-4, TR-CARRIED-unmarked-proofs-in-nd-4 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/arithmetization-syntax/proofs-in-nd.tex#L215)

## OLP-d3571591a59

**Reported** · mathematics

content/incompleteness/arithmetization-syntax/proofs-in-nd.tex · line 283

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Being a subsequence of is a primitive recursive relation: $\fn{Subseq}(s, s')$ holds iff $\bforall{i<\len{s}}{\lexists[j<\len{s'}][(s)_i = (s')_j]}$. Being an immediate sub-!!{derivation} is as well: $\fn{Subderiv}(d, d')$ iff $\bexists{j<(d')_0}{d = (d')_j}$. So we can define $\fn{OpenAssum}(z, d)$ by \begin{multline*} \bexists{s<\fn{SubtreeSeq}(d)}{(\fn{Subseq}(s, \fn{SubtreeSeq}(d)) \land (s)_0 = d \land {}} \\ \bexists{n<d}{((s)_{\len{s} \tsub 1} = \tuple{0, z, n} \land {}}\\ \bforall{i<(\len{s} \tsub 1)}{(\fn{Subderiv}((s)_{i+1}, (s)_i) \land {}}\\ \fn{DischargeLabel}((s)_i) \neq n))). \end{multline*}
~~~~

**Correction or proposal**

~~~~text
Use i < \len{\fn{SubtreeSeq}(d)} in Assum, replace strict s < \fn{SubtreeSeq}(d) with a valid path bound (e.g. \le p_{d\tsub 1}^{d(d+1)} with \fn{Seq}(s) \land 0 < \len{s} \le d), and change \lexists to \bexists in Subseq.
~~~~

**Evidence**

~~~~text
Unmarked Bengali fix replaces invalid bounds i < d and s < \fn{SubtreeSeq}(d) with \len{\fn{SubtreeSeq}(d)} and PathBound(d), and fixes object-language \lexists in Subseq to \bexists. (For a 1-node open assumption d = \tuple{0, z, 0}, trees.tex gives \fn{SubtreeSeq}(d) = \tuple{d}, so the only path s = \tuple{d} satisfies s = \fn{SubtreeSeq}(d) and FAILS strict s < \fn{SubtreeSeq}(d); also for any 2-node tree, hSubtreeSeq(d, d) has length d+1 > d.)
~~~~

**Scope**  
Review-time pull request reference other lines (#476)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 332 · unmarked-proofs-in-nd-3, TR-CARRIED-unmarked-proofs-in-nd-3 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/arithmetization-syntax/proofs-in-nd.tex#L283)

## OLP-424ccf1a881

**Reported** · mathematics

content/incompleteness/arithmetization-syntax/proofs-in-nd.tex · line 292

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Being an immediate sub-!!{derivation} is as well: $\fn{Subderiv}(d, d')$ iff $\bexists{j<(d')_0}{d = (d')_j}$.
~~~~

**Correction or proposal**

~~~~text
Replace 'd = (d')_j' with 'd = (d')_{j+1}' (or '1 \le j \le (d')_0').
~~~~

**Evidence**

~~~~text
The index in \fn{Subderiv}(d, d') is off by one: j < (d')_0 checks slot (d')_0 (the premise count) and misses the last subderivation at slot (d')_{(d')_0}. (For a 1-premise derivation d' = \tuple{1, d_1, \Gn{!A}, n, k}, (d')_0 = 1, so j < 1 only tests j = 0, checking d = (d')_0 = 1 and returning false for the actual immediate subderivation d = d_1 = (d')_1.)
~~~~

**Scope**  
Review-time pull request reference other lines (#476)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 333 · BN-SRC-213, ES-FORM-06-18, TR-CARRIED-BN-SRC-213 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/arithmetization-syntax/proofs-in-nd.tex#L292)

## OLP-8fcb769acda

**Reported** · mathematics

content/incompleteness/arithmetization-syntax/proofs-in-nd.tex · line 293

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
So we can define $\fn{OpenAssum}(z, d)$ by \begin{multline*} \bexists{s<\fn{SubtreeSeq}(d)}{(\fn{Subseq}(s, \fn{SubtreeSeq}(d)) \land (s)_0 = d \land {}} \\ \bexists{n<d}{((s)_{\len{s} \tsub 1} = \tuple{0, z, n} \land {}}\\ \bforall{i<(\len{s} \tsub 1)}{(\fn{Subderiv}((s)_{i+1}, (s)_i) \land {}}\\ \fn{DischargeLabel}((s)_i) \neq n))). \end{multline*}
~~~~

**Correction or proposal**

~~~~text
Allow n = 0 in OpenAssum via '(n = 0 \lor \fn{DischargeLabel}((s)_i) \neq n)' and in FollowsBy_{\Intro\lif} via '(\fn{DischargeLabel}(d) = 0 \lor \fn{Discharge}(a, (d)_1, \fn{DischargeLabel}(d)))'.
~~~~

**Evidence**

~~~~text
Unmarked Bengali fix separates discharge label n = 0 (no discharge / undischarged assumption) from positive discharge labels n > 0 in FollowsBy_{\Intro\lif} and OpenAssum. (Take a 1-step \Elim{\land} derivation d = \tuple{1, \tuple{0, \Gn{!A\land!B}, 0}, \Gn{!A}, 0, 2} from open assumption !A\land!B (label n = 0). Since \fn{DischargeLabel}(d) = 0 = n, EN's OpenAssum(\Gn{!A\land!B}, d) fails (0 \neq 0 is false), wrongly declaring !A derived from \emptyset.)
~~~~

**Scope**  
Review-time pull request reference other lines (#476)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 334 · unmarked-proofs-in-nd-2, TR-CARRIED-unmarked-proofs-in-nd-2 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/arithmetization-syntax/proofs-in-nd.tex#L293)

## OLP-08cfb005786

**Reported** · mathematics

content/incompleteness/arithmetization-syntax/proofs-in-nd.tex · line 297

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\bexists{s<\fn{SubtreeSeq}(d)}{(\fn{Subseq}(s, \fn{SubtreeSeq}(d)) \land (s)_0 = d \land {}} \\ \bexists{n<d}{((s)_{\len{s} \tsub 1} = \tuple{0, z, n} \land {}}\\ \bforall{i<(\len{s} \tsub 1)}{(\fn{Subderiv}((s)_{i+1}, (s)_i) \land {}}\\ \fn{DischargeLabel}((s)_i) \neq n))).
~~~~

**Correction or proposal**

~~~~text
Allow $n = 0$ (restricting discharge to $n > 0$ on the rule's discharging premise branch) and use a non-strict bound covering $s = \tuple{d}$.
~~~~

**Evidence**

~~~~text
Treats undischarged label $n = 0$ as discharged by any non-discharging rule (which also has discharge label $0$), fails strict $s < \fn{SubtreeSeq}(d)$ for a single-assumption derivation, and ignores which premise branch a rule discharges. (An undischarged assumption has $n = 0 = \fn{DischargeLabel}((s)_i)$ on non-discharging inferences, and a leaf derivation has $s = \tuple{d} = \fn{SubtreeSeq}(d)$.)
~~~~

**Scope**  
Review-time pull request reference other lines (#476)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 335 · ES-FORM-06-19, TR-CARRIED-ES-FORM-06-19 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/arithmetization-syntax/proofs-in-nd.tex#L297)

## OLP-96e430dc68c

**Reported** · mathematics

content/incompleteness/incompleteness-provability/fixed-point-lemma.tex · line 93

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Given $!B(x)$, let $!E(x)$ be the formula $\lexists[y][(!D_{\fn{diag}}(x,y) \land !B(y))]$ and let $!A$~be its diagonalization, i.e., the formula $!E(\gn{!E(x)})$.
~~~~

**Correction or proposal**

~~~~text
Choose a variable $y$ distinct from $x$ that does not occur in $!B(x)$ (or rename bound variables of $!B(x)$ to avoid capture).
~~~~

**Evidence**

~~~~text
Substitutes the fixed variable $y$ into $!B(x)$ without requiring $y$ to be fresh (or free for $x$ in $!B(x)$), risking variable capture if $y$ occurs bound in $!B(x)$. (If $!B(x)$ is $\lexists[y][\lnot(y = x)]$, substituting $y$ for $x$ captures $y$ unless $y$ is chosen fresh.)
~~~~

**Scope**  
No pull request matched in the review.

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 336 · ES-FORM-06-20 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/incompleteness-provability/fixed-point-lemma.tex#L93)

## OLP-25175b019da

**Reported** · mathematics

content/incompleteness/incompleteness-provability/introduction.tex · line 21

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
there is no complete, consistent, !!{axiomatizable} formal system for arithmetic.
~~~~

**Correction or proposal**

~~~~text
Qualify arithmetic as including Q or full arithmetic with + and *.
~~~~

**Evidence**

~~~~text
Says 'no complete, consistent, axiomatizable formal system for arithmetic' without qualifying strength (e.g. extending Q or Presburger arithmetic is complete). (Presburger arithmetic is complete, consistent, and axiomatizable.)
~~~~

**Scope**  
Review-time pull request reference other lines (#476)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 337 · ES-RES-014 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/incompleteness-provability/introduction.tex#L21)

## OLP-86a0464f553

**Reported** · mathematics

content/incompleteness/incompleteness-provability/lob-thm.tex · line 13

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The G\"odel sentence for a theory~$\Th{T}$ is a fixed point of $\lnot \OProv[\Th{T}](y)$, i.e., !!a{sentence}~$!G$ such that \[ \Th{T} \Proves \lnot \OProv[\Th{T}](\gn{!G}) \liff !G. \] It is not !!{derivable}, because if $\Th{T} \Proves !G$, (a) by !!{derivability} condition~(1), $\Th{T} \Proves \OProv[\Th{T}](\gn{!G})$, and (b) $\Th{T} \Proves !G$ together with $\Th{T} \Proves \lnot \OProv[\Th{T}](\gn{!G}) \liff !G$ gives $\Th{T} \Proves \lnot \OProv[\Th{T}](\gn{!G})$, and so $\Th{T}$ would be inconsistent.
~~~~

**Correction or proposal**

~~~~text
Qualify the sentence as 'If \Th{T} is consistent, it is not derivable...'.
~~~~

**Evidence**

~~~~text
Opening paragraph asserts unconditionally that the Gödel sentence !G is not derivable in \Th{T} without assuming \Th{T} is consistent. (If \Th{T} is inconsistent, then \Th{T} \Proves !G, so the conclusion 'and so \Th{T} would be inconsistent' yields a contradiction only under the missing hypothesis that \Th{T} is consistent.)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L18)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 338 · BN-SRC-252, TR-CARRIED-BN-SRC-252 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/incompleteness-provability/lob-thm.tex#L13)

## OLP-cfc3afcd4dc

**Reported** · notation

content/incompleteness/incompleteness-provability/lob-thm.tex · line 145

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item If $T \Proves !A$, then $T \Proves \OProv[\Th{T}](\gn{!A})$. \item $T \Proves !A \lif \OProv[\Th{T}](\gn{!A})$.
~~~~

**Correction or proposal**

~~~~text
Replace all six occurrences of raw 'T' before '\Proves' in the problem with '\Th{T}'.
~~~~

**Evidence**

~~~~text
All four items of the problem write raw italic T instead of the theory macro \Th{T} before \Proves (six occurrences), clashing with \Th{T} in the premise and subscript. (Line 141 introduces the theory as \Th{T} and lines 145-148 write \OProv[\Th{T}] alongside raw T \Proves in the very same formulas.)
~~~~

**Scope**  
Review-time pull request reference other lines (#476)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 341 · BN-SRC-249, TR-CARRIED-BN-SRC-249 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/incompleteness-provability/lob-thm.tex#L145)

## OLP-d7e56ee47f4

**Reported** · mathematics

content/incompleteness/incompleteness-provability/lob-thm.tex · line 18

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
It is not !!{derivable}, because if $\Th{T} \Proves !G$, (a) by !!{derivability} condition~(1), $\Th{T} \Proves \OProv[\Th{T}](\gn{!G})$, and (b) $\Th{T} \Proves !G$ together with $\Th{T} \Proves \lnot \OProv[\Th{T}](\gn{!G}) \liff !G$ gives $\Th{T} \Proves \lnot \OProv[\Th{T}](\gn{!G})$, and so $\Th{T}$ would be inconsistent.
~~~~

**Correction or proposal**

~~~~text
State "If $\Th{T}$ is consistent, it is not !!{derivable}" and refer to condition~P1.
~~~~

**Evidence**

~~~~text
Spanish prefixed "If $\Th{T}$ is consistent" and changed "condition~(1)" to "condition~P1". (An inconsistent theory derives $!G$, so consistency of $\Th{T}$ is needed for the contradiction.)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L18)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 339 · ES-FORM-07-01, TR-CARRIED-ES-FORM-07-01 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/incompleteness-provability/lob-thm.tex#L18)

## OLP-5ca5a64192c

**Reported** · wording

content/incompleteness/incompleteness-provability/lob-thm.tex · line 51

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If $\Th{T}$ !!{derive}s $\OProv[\Th{T}](\gn{!A}) \lif !A$, then in fact $\Th{T}$ !!{derive}s $!A$.
~~~~

**Correction or proposal**

~~~~text
Prefix "For any !!{sentence}~$!A$," to the conditional in \olref{thm:lob}.
~~~~

**Evidence**

~~~~text
Spanish prefixed "For any sentence~$!A$" so $!A$ is explicitly quantified as a sentence. ($!A$ is not introduced in the theorem statement, yet the proof requires $!A$ to be a sentence (in particular, with $y$ not free).)
~~~~

**Scope**  
Review-time pull request reference other lines (#476)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 340 · ES-FORM-07-02, TR-CARRIED-ES-FORM-07-02 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/incompleteness-provability/lob-thm.tex#L51)

## OLP-dc9c06aa550

**Reported** · notation

content/incompleteness/incompleteness-provability/provability-conditions.tex · line 31

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
As before, we will take $\OPrf[\Th{PA}](x,y)$ to denote the formula representing the relation. Let $\OProv[\Th{PA}](y)$ be the formula $\lexists[x][\Prf[\Th{PA}](x,y)]$,
~~~~

**Correction or proposal**

~~~~text
Replace '\Prf[\Th{PA}](x,y)' on line 35 with '\OPrf[\Th{PA}](x,y)'.
~~~~

**Evidence**

~~~~text
The object-language formula \OProv[\Th{PA}](y) is defined using the metalanguage relation macro \Prf[\Th{PA}](x,y) instead of the representing object-language formula \OPrf[\Th{PA}](x,y). (open-logic-config.sty defines \Prf as \mathrm{Prf} (metalanguage relation) and \OPrf as \mathsf{Prf} (object-language formula); line 33 just introduced \OPrf[\Th{PA}](x,y) for this definition, and rosser-thm.tex line 26 correctly writes \lexists[x][\OPrf[\Th{T}](x, y)].)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L35)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 342 · BN-SRC-244, TR-CARRIED-BN-SRC-244 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/incompleteness-provability/provability-conditions.tex#L31)

## OLP-b62916ec0ae

**Reported** · notation

content/incompleteness/incompleteness-provability/provability-conditions.tex · line 34

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Let $\OProv[\Th{PA}](y)$ be the formula $\lexists[x][\Prf[\Th{PA}](x,y)]$,
~~~~

**Correction or proposal**

~~~~text
Change $\lexists[x][\Prf[\Th{PA}](x,y)]$ to $\lexists[x][\OPrf[\Th{PA}](x,y)]$.
~~~~

**Evidence**

~~~~text
Spanish replaced $\Prf[\Th{PA}](x,y)$ with $\OPrf[\Th{PA}](x,y)$ inside the object-language formula. (Line 33 designates $\OPrf[\Th{PA}](x,y)$ as the representing formula, whereas $\Prf[\Th{PA}](x,y)$ is the metalanguage relation.)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L35)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 343 · ES-FORM-07-03, TR-CARRIED-ES-FORM-07-03 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/incompleteness-provability/provability-conditions.tex#L34)

## OLP-e19878d0a4b

**Reported** · notation

content/incompleteness/incompleteness-provability/rosser-thm.tex · line 15

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Rosser's trick is to use a ``modified'' !!{derivability} predicate $\ORProv_T(y)$ instead of $\OProv[\Th{T}](y)$.
~~~~

**Correction or proposal**

~~~~text
Replace '\ORProv_T(y)' on line 16 with '\ORProv[\Th{T}](y)'.
~~~~

**Evidence**

~~~~text
Line 16 writes \ORProv_T(y) with raw italic T instead of using the optional macro argument \ORProv[\Th{T}](y). (\ORProv takes an optional theory argument [\Th{T}], and every other occurrence in the file (lines 37, 42, 44, 49, 58, 79, 92, 94, 97) uses \ORProv[\Th{T}](y).)
~~~~

**Scope**  
Review-time pull request reference other lines (#476)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 344 · BN-SRC-250, TR-CARRIED-BN-SRC-250 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/incompleteness-provability/rosser-thm.tex#L15)

## OLP-7a76da1ea80

**Reported** · mathematics

content/incompleteness/incompleteness-provability/rosser-thm.tex · line 47

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If $\Th{T}$ is \emph{in}consistent, then the two do \emph{not} hold of the same numbers!{}
~~~~

**Correction or proposal**

~~~~text
Qualify that for an inconsistent theory \Th{T} the two predicates need not hold of the same numbers (depending on the axiomatization/proof coding), rather than asserting they never do.
~~~~

**Evidence**

~~~~text
Unmarked Bengali rewrite replaces the unconditional claim that \ORProv and \OProv disagree on every inconsistent theory \Th{T} with a counterexample showing agreement depends on the axiomatization and proof coding. (Take the primitive-recursive inconsistent theory \Th{T} of all sentences in OLP's own ND coding (proofs-in-nd.tex): every sentence !A has 1-node derivation d = \tuple{0, \Gn{!A}, 0} = 10 \cdot 3^{\Gn{!A}+1}, while every derivation z of \lnot !A has \Gn{\lnot !A} > \Gn{!A} at slot (z)_0+1 >= 1, so z >= 10 \cdot 3^{\Gn{\lnot !A}+1} > d; hence \ORProv[\Th{T}] and \OProv[\Th{T}] hold of the exact same numbers.)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L48)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 345 · unmarked-rosser-thm-1, TR-CARRIED-unmarked-rosser-thm-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/incompleteness-provability/rosser-thm.tex#L47)

## OLP-8075cd7c97e

**Reported** · notation

content/incompleteness/incompleteness-provability/rosser-thm.tex · line 66

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
First, let's show that $\Th{T} \Proves/ !R_{\Th{T}}$. Suppose it did, so there is !!a{derivation} of~$!R_{\Th{T}}$ from~$T$;
~~~~

**Correction or proposal**

~~~~text
Replace 'from~$T$' on line 67 with 'from~$\Th{T}$'.
~~~~

**Evidence**

~~~~text
Line 67 writes raw italic '$T$' instead of the theory macro '$\Th{T}$' as the premise theory. (Both the theorem statement and the surrounding sentences on lines 66-70 use \Th{T}, including !R_{\Th{T}} immediately before 'from~$T$'.)
~~~~

**Scope**  
Review-time pull request reference other lines (#476)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 346 · BN-SRC-251, TR-CARRIED-BN-SRC-251 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/incompleteness-provability/rosser-thm.tex#L66)

## OLP-680934cb38c

**Reported** · notation

content/incompleteness/incompleteness-provability/second-incompleteness-thm.tex · line 102

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Then $\Th{T}$ does not !!{derive}~$\OCon[T]$.
~~~~

**Correction or proposal**

~~~~text
Replace '\OCon[T]' on line 102 with '\OCon[\Th{T}]'.
~~~~

**Evidence**

~~~~text
Line 102 writes \OCon[T] with raw italic T instead of the theory macro \Th{T}. (Every other reference in thm:second-incompleteness-gen (lines 99-102) uses \Th{T}, including '\Th{T} does not derive' immediately before '\OCon[T]'.)
~~~~

**Scope**  
Review-time pull request reference other lines (#476)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 350 · BN-SRC-248, TR-CARRIED-BN-SRC-248 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/incompleteness-provability/second-incompleteness-thm.tex#L102)

## OLP-94e0d894ab5

**Reported** · mathematics

content/incompleteness/incompleteness-provability/second-incompleteness-thm.tex · line 30

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
so the theorem generalizes to any theory with !!a{derivability} predicate having these properties.
~~~~

**Correction or proposal**

~~~~text
Write "any consistent theory extending $\Th{Q}$ with !!a{derivability} predicate having these properties".
~~~~

**Evidence**

~~~~text
Spanish added that the theory must be consistent and extend $\Th{Q}$. (Consistency and extending $\Th{Q}$ are required, as stated in Theorem \olref{thm:second-incompleteness-gen}.)
~~~~

**Scope**  
Review-time pull request reference other lines (#476)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 347 · ES-FORM-07-04, TR-CARRIED-ES-FORM-07-04 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/incompleteness-provability/second-incompleteness-thm.tex#L30)

## OLP-24ab39f0e27

**Reported** · notation

content/incompleteness/incompleteness-provability/second-incompleteness-thm.tex · line 42

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Now suppose $\Th{PA}$ !!{derive}s $\OCon[\Th{PA}]$. Then it !!{derive}s $\lnot \Prov[\Th{PA}](\gn{!G_\Th{PA}})$.
~~~~

**Correction or proposal**

~~~~text
Replace '\Prov[\Th{PA}]' on line 43 with '\OProv[\Th{PA}]'.
~~~~

**Evidence**

~~~~text
Line 43 uses the metalanguage macro \Prov[\Th{PA}] instead of the object-language provability predicate \OProv[\Th{PA}]. (Line 40 right above displays \OCon[\Th{PA}] \lif \lnot \OProv[\Th{PA}](\gn{!G_\Th{PA}}); line 43 is meant to apply modus ponens to line 40 and must use \OProv, not metalanguage \Prov.)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L43)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 348 · BN-SRC-245, ES-FORM-07-05, TR-CARRIED-BN-SRC-245 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/incompleteness-provability/second-incompleteness-thm.tex#L42)

## OLP-fb859b46c1e

**Reported** · mathematics

content/incompleteness/incompleteness-provability/second-incompleteness-thm.tex · line 82

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
& \OCon \lif \lnot \OProv(\gn{!G}) \ollabel{G2-9}\\ & \qquad\text{contraposition of \olref{G2-8} and $\OCon \ident \lnot \OProv(\gn{\lfalse})$}\notag
~~~~

**Correction or proposal**

~~~~text
Either define \OCon[\Th{PA}] as \lnot\OProv[\Th{PA}](\gn{\lfalse}) on line 16-17, or replace syntactic identity \ident on line 83 with provable equivalence \liff derived from \Th{Q} \Proves \lfalse \liff 0=1 and P1-P2.
~~~~

**Evidence**

~~~~text
Unmarked Bengali addition bridges the contradiction between line 16-17 defining \OCon as \lnot\OProv(\gn{0=1}) and line 83 asserting syntactic identity \OCon \ident \lnot\OProv(\gn{\lfalse}). (\gn{0=1} and \gn{\lfalse} are distinct Gödel numbers, so \lnot\OProv(\gn{0=1}) and \lnot\OProv(\gn{\lfalse}) are not syntactically identical (\ident), contradicting line 83.)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L83)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 349 · unmarked-second-incompleteness-thm-1, ES-FORM-07-06, TR-CARRIED-unmarked-second-incompleteness-thm-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/incompleteness-provability/second-incompleteness-thm.tex#L82)

## OLP-1ac69781317

**Reported** · wording

content/incompleteness/introduction/definitions.tex · line 281

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
A !!{formula}~$!A(x_1, \dots, x_k)$ \emph{!!{represents}} the relation $R \subseteq \Nat^k$ iff,
~~~~

**Correction or proposal**

~~~~text
Insert "in~$\Gamma$" after "$R \subseteq \Nat^k$".
~~~~

**Evidence**

~~~~text
Spanish inserted "in~$\Gamma$" because clauses 1 and 2 refer to $\Gamma$ without introducing it in the stem. (Clauses 1 and 2 use $\Gamma \Proves$, matching the preceding definition of function representability which specifies "in~$\Gamma$".)
~~~~

**Scope**  
Review-time pull request reference other lines (#476)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 351 · ES-FORM-07-07 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/introduction/definitions.tex#L281)

## OLP-ef056174c46

**Reported** · wording

content/incompleteness/introduction/historical-background.tex · line 122

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
In 1902 Russell discovered the paradox in Frege's logical system.
~~~~

**Correction or proposal**

~~~~text
Distinguish Russell's 1901 discovery of the paradox from his 1902 communication of it to Frege (e.g. 'In 1902 Russell communicated the paradox to Frege, having discovered it in 1901').
~~~~

**Evidence**

~~~~text
Line 122 dates Russell's discovery of Russell's paradox to 1902 instead of 1901 (conflating discovery with Russell's 1902 letter to Frege). (Russell discovered Russell's paradox in May/June 1901 and wrote his famous letter pointing it out in Frege's Grundgesetze on 16 June 1902 (line 55 already accurately says 'as Russell showed in 1902').)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L122)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 352 · EFR-129, FR-B-074 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/introduction/historical-background.tex#L122)

## OLP-08074e27847

**Reported** · wording

content/incompleteness/introduction/historical-background.tex · line 186

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The second aim, that the axiom systems developed would settle every mathematical question, can be made precise in two ways.
~~~~

**Correction or proposal**

~~~~text
Replace 'The second aim' with 'Another aim' (or 'A further aim').
~~~~

**Evidence**

~~~~text
Line 186 calls completeness/decidability 'The second aim', contradicting the preceding numbered list where aim (2) was consistency (already discussed in lines 169-184). (Lines 149-155 list two aims: (1) formalization, (2) finitary consistency proof. Line 157 discusses the first goal and lines 169-184 discuss consistency (goal 2), so completeness on line 186 is a separate third aim.)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L186)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 353 · BN-SRC-198 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/introduction/historical-background.tex#L186)

## OLP-eafa1de01a3

**Reported** · notation

content/incompleteness/introduction/overview.tex · line 41

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Such !!a{sentence} is called \emph{independent} (of~$\Gamma)$.
~~~~

**Correction or proposal**

~~~~text
Move the closing parenthesis outside math mode: `(of~$\Gamma$).`.
~~~~

**Evidence**

~~~~text
Spanish placed the closing parenthesis outside math mode as `(de~$\Gamma$).` instead of `(of~$\Gamma)$.`. (The opening `(` is in text mode while the closing `)` is accidentally inside `$\Gamma)$`.)
~~~~

**Scope**  
Review-time pull request reference other lines (#476)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 354 · ES-FORM-07-08 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/introduction/overview.tex#L41)

## OLP-537a3c50dea

**Reported** · mathematics

content/incompleteness/introduction/overview.tex · line 43

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
But the power of G\"odel's proof of the theorem lies in the fact that it exhibits a \emph{specific example} of such an independent !!{sentence}.
~~~~

**Correction or proposal**

~~~~text
Note that showing $\lnot !G_\Gamma$ is unprovable in Gödel's original proof requires $\omega$-consistency (beyond mere consistency).
~~~~

**Evidence**

~~~~text
Spanish qualified this to say Gödel's sentence is unprovable and needs an additional hypothesis (e.g. soundness) to ensure unrefutability. (For a merely consistent $\omega$-inconsistent $\Gamma$, the Gödel sentence $!G_\Gamma$ can be refutable.)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L44)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 355 · ES-FORM-07-09 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/introduction/overview.tex#L43)

## OLP-a7a6621463c

**Reported** · wording

content/incompleteness/introduction/overview.tex · line 60

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Before we investigate how syntax can be arithmetized, however, we will consider the condition that~$\Gamma$ is ``strong enough,'' i.e., !!{represents} all computable functions and !!{decidable} relations. This requires that we give a precise definition of ``computable.'' This can be done in a number of ways, e.g., via the model of Turing machines, or as those functions computable by programs in some general-purpose programming language. Since our aim is to !!{represents}s these functions and relations in a theory in the language~$\Lang L_A$, however, it is best to pick a simple definition of computability of just numerical functions. This is the notion of \emph{recursive function}. So we will first discuss the recursive functions. We will then show that $\Th{Q}$ already !!{represents} all recursive functions and relations.
~~~~

**Correction or proposal**

~~~~text
Align the roadmap prose with the actual chapter order (or frame it as logical dependency rather than physical order).
~~~~

**Evidence**

~~~~text
The roadmap claims representability in Q is presented before arithmetization of syntax, conflicting with the actual chapter order of OpenLogic. (Checked OpenLogic/content/incompleteness/incompleteness.tex (lines 18, 20), textbooks/incompleteness-computability/ic.tex (lines 24, 26, 28), and textbooks/intermediate-logic/il.tex (lines 28, 30, 32): all place arithmetization-syntax BEFORE representability-in-q.)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L67)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 356 · BN-SRC-201 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/introduction/overview.tex#L60)

## OLP-c29d3edb444

**Reported** · notation

content/incompleteness/introduction/overview.tex · line 84

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The end result of the arithmetization of syntax is !!a{formula} $\OProv[\Gamma](x)$ which, via the coding of !!{formula}s as numbers, expresses provability from the axioms of~$\Gamma$. Specifically, if $!A$ is coded by the number~$n$, and $\Gamma \Proves !A$, then $\Gamma \Proves \Prov[\Gamma](\num{n})$. This ``provability predicate'' for $\Gamma$ allows us also to express, in a certain sense, the consistency of $\Gamma$ as !!a{sentence} of~$\Lang L_A$: let the ``consistency statement'' for~$\Gamma$ be the !!{sentence} $\lnot \Prov[\Gamma](\num{n})$, where we take $n$ to be the code of a contradiction, e.g., of~$\lfalse$.
~~~~

**Correction or proposal**

~~~~text
Replace '\Prov[\Gamma]' with '\OProv[\Gamma]' on both lines 88 and 92.
~~~~

**Evidence**

~~~~text
After introducing the object-language formula \OProv[\Gamma](x) on line 85, lines 88 and 92 switch to the metalanguage macro \Prov[\Gamma] inside object-language formulas. (\Prov renders \mathrm{Prov} (metalanguage) while \OProv renders \mathsf{Prov} (object-language formula); both \Gamma \Proves \OProv[\Gamma](\num{n}) and \lnot\OProv[\Gamma](\num{n}) are object-language sentences.)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L88)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 357 · BN-SRC-202 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/introduction/overview.tex#L84)

## OLP-9ee66b3b242

**Reported** · notation

content/incompleteness/introduction/undecidability.tex · line 32

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The set $D$ is !!{decidable}, since we can test if $n \in D$ by first computing $!A_n(x)$, and from this $\lnot !A_n(\num{n})$. Obviously, substituting the term $\num{n}$ for every free occurrence of $x$ in $!A_n(x)$ and prefixing $!A(\num{n})$ by $\lnot$ is a mechanical matter.  By assumption, $\Gamma$ is !!{decidable}, so we can test if $\lnot !A(\num{n}) \in \Gamma$. If it is, $n \in D$, and if it isn't, $n \notin D$. So $D$ is likewise !!{decidable}.
~~~~

**Correction or proposal**

~~~~text
Use \(!A_n(\num{n})\) in the prefixing clause and \(\lnot !A_n(\num{n})\in\Gamma\) in the membership test.
~~~~

**Evidence**

~~~~text
The sequence member is \(!A_n\), but the prefixing and membership-test occurrences lose its subscript and use \(!A\). The two occurrences no longer name the displayed enumerated formula literally.
~~~~

**Scope**  
Review-time pull request reference yes (#476 L38)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 358 · F8-EN-FIDELITY-RP-001, TR-CARRIED-F8-EN-FIDELITY-RP-001 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/introduction/undecidability.tex#L32)

## OLP-ec888b5129e

**Reported** · notation

content/incompleteness/introduction/undecidability.tex · line 36

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
in $!A_n(x)$ and prefixing $!A(\num{n})$ by $\lnot$ is a mechanical matter. By assumption, $\Gamma$ is !!{decidable}, so we can test if $\lnot !A(\num{n}) \in \Gamma$.
~~~~

**Correction or proposal**

~~~~text
Restore the subscript n to write '$!A_n(\num{n})$' on line 38 and '$\lnot !A_n(\num{n}) \in \Gamma$' on line 40.
~~~~

**Evidence**

~~~~text
Lines 38 and 40 drop the family subscript n from !A_n(\num{n}), writing !A(\num{n}) and \lnot !A(\num{n}) \in \Gamma. (Lines 33, 36, and 38 use the indexed enumeration !A_n(x) and \lnot !A_n(\num{n}); without subscript n, !A(\num{n}) is an unbound formula symbol.)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L38)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 359 · BN-SRC-203, EFR-134, FR-B-075, TR-CARRIED-BN-SRC-203 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/introduction/undecidability.tex#L36)

## OLP-2406f3c5744

**Reported** · mathematics

content/incompleteness/introduction/undecidability.tex · line 61

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
this means that all theories that include $\Th{Q}$, such as $\Th{PA}$ and $\Th{TA}$, also do, and hence also are not !!{decidable}. (Since all these theories are true in the standard model, they are all consistent.)
~~~~

**Correction or proposal**

~~~~text
Restrict the undecidability conclusion to consistent theories extending \Th{Q}, and specify that \Th{Q}, \Th{PA}, and \Th{TA} (not all extensions of \Th{Q}) are true in the standard model and hence consistent.
~~~~

**Evidence**

~~~~text
Lines 62-65 claim that ALL theories including \Th{Q} are undecidable and true in the standard model (hence consistent), overlooking inconsistent extensions of \Th{Q}. (The inconsistent theory of all L_A-sentences includes \Th{Q}, is false in the standard model, and IS decidable (as explicitly proved on line 79 of the very same file).)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L63)

**Attribution**  
bn, es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 360 · EFR-135, FR-B-076, F8-EN-FIDELITY-RP-002, TR-CARRIED-EFR-135 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/introduction/undecidability.tex#L61)

## OLP-39ca5559c15

**Reported** · wording

content/incompleteness/introduction/undecidability.tex · line 89

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
A !!{sentence} is a theorem of~$\Gamma$ iff $\lnot !A$ is not a theorem, since $\Gamma$ is consistent and !!{complete}.
~~~~

**Correction or proposal**

~~~~text
Change "A !!{sentence} is" to "A !!{sentence}~$!A$ is".
~~~~

**Evidence**

~~~~text
Spanish inserted `~$!A$` after "A !!{sentence}" so the formula variable matches `$\lnot !A$`. (The right-hand side mentions $\lnot !A$ without $!A$ having been introduced on the left.)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L89)

**Attribution**  
es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 361 · ES-FORM-07-10, F8-EN-FIDELITY-RP-003, TR-CARRIED-ES-FORM-07-10 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/introduction/undecidability.tex#L89)

## OLP-e4d98a65007

**Reported** · wording

content/incompleteness/representability-in-q/basic-representable.tex · line 18

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
In each case, the appropriate representing function is entirely straightforward; for example, zero is represented by the formula $y = \Obj 0$,
~~~~

**Correction or proposal**

~~~~text
Change 'the appropriate representing function' on line 19 to 'the appropriate representing formula'.
~~~~

**Evidence**

~~~~text
Unmarked Bengali translation rendered 'representing function' on line 19 as 'উপস্থাপক সূত্র' ('representing formula'), correcting an English slip identical to BN-SRC-862 in c-representable.tex. (The sentence immediately exemplifies this with the formulas y = \Obj 0, x_0' = y, and (x_0 + x_1) = y, which are representing formulas, not functions.)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L19)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 362 · unmarked-basic-representable-1, TR-CARRIED-unmarked-basic-representable-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/representability-in-q/basic-representable.tex#L18)

## OLP-706c697b822

**Reported** · mathematics

content/incompleteness/representability-in-q/beta-function.tex · line 142

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
the function $\fn{rem}(x,y)$ which returns the remainder when $y$ is divided by~$x$.
~~~~

**Correction or proposal**

~~~~text
Specify a default value (such as $0$) for $\fn{rem}(0, y)$.
~~~~

**Evidence**

~~~~text
Spanish restricted this to $x > 0$ and set $\fn{rem}(0, y) = 0$ to make $\fn{rem}$ total. (Remainder upon division by $x = 0$ is undefined unless a total convention is fixed.)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L143)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 365 · ES-FORM-07-13, TR-CARRIED-ES-FORM-07-13 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/representability-in-q/beta-function.tex#L142)

## OLP-43b2aac390d

**Reported** · mathematics

content/incompleteness/representability-in-q/beta-function.tex · line 55

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Natural numbers $a$ and $b$ are \emph{congruent modulo~$c$}, $a \equiv b \mod c$, iff $c \mid (a-b)$, i.e., $a$ and $b$ have the same remainder when divided by~$c$.
~~~~

**Correction or proposal**

~~~~text
Require c > 0 in the remainder gloss of congruence modulo c and specify a total convention for \fn{rem}(0, y) (e.g. \fn{rem}(0, y) = y or 0) when x = 0.
~~~~

**Evidence**

~~~~text
Unmarked Bengali edit restricted congruence modulo c and Sunzi's moduli to positive integers and defined \fn{rem}(0, y) = y for x = 0. (In OpenLogic 0 \in \Nat, so dividing by c = 0 has no remainder, and \fn{rem}(x, y) must be a total function on \Nat^2 to be definable via composition and regular minimization, yet line 142 leaves \fn{rem}(0, y) undefined.)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L55)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 363 · unmarked-beta-function-1, ES-FORM-07-11, TR-CARRIED-unmarked-beta-function-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/representability-in-q/beta-function.tex#L55)

## OLP-8e3cab5404d

**Reported** · mathematics

content/incompleteness/representability-in-q/beta-function.tex · line 98

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
note that if $p$ is a prime number and $p \mid x_i$ and $p \mid x_k$, then $p \mid 1 + (i+1) m$ and $p \mid 1 + (k+1) m$.
~~~~

**Correction or proposal**

~~~~text
Add "$i \neq k$" to the hypothesis.
~~~~

**Evidence**

~~~~text
Spanish added $i \ne k$ because if $i = k$ then $i - k = 0$ and the proof fails. (For $i = k$, $p \mid (i-k) = 0$ does not imply $p \mid m$ since $0$ is not among $1, \dots, j$.)
~~~~

**Scope**  
Review-time pull request reference other lines (#476)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 364 · ES-FORM-07-12, TR-CARRIED-ES-FORM-07-12 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/representability-in-q/beta-function.tex#L98)

## OLP-361a0eeb106

**Reported** · mathematics

content/incompleteness/representability-in-q/c-representable.tex · line 147

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Here is the idea: suppose $\eq[(y'+x)][0]$. If $x$ is 0, we have $\eq[(y' + 0)][0]$. But by axiom 4 of $\Th{Q}$, we have $\eq[(y' + 0)][y']$, and by axiom 2 we have $\eq/[y'][0]$, a contradiction. So $\lforall[y][\eq/[(y' +x)][0]]$. If $x$ is not $0$, by axiom 3 there is a $z$ such that $\eq[x][z']$. But then we have $\eq[(y' + z')][0]$. By axiom~5, we have $\eq[(y' + z)'][0]$, again contradicting axiom~2.
~~~~

**Correction or proposal**

~~~~text
Cite 'from the inductive hypothesis and axiom 5' on line 129, move 'So \lforall[y][\eq/[(y'+x)][0]].' from line 153 to line 156 after the x \neq 0 case, and add consistency on lines 177-185.
~~~~

**Evidence**

~~~~text
Three slips in c-representable.tex: (1) line 129 cites only IH while skipping the second application of axiom 5 from ((x + \num n)')' to (x + \num n')'; (2) line 153 prematurely concludes \forall y (y'+x \neq 0) after only the x = 0 case instead of after both cases; (3) lines 177-185 omit consistency for the representable-implies-computable converse. (By IH alone (x'+\num n)' = ((x+\num n)')', requiring axiom 5 ((x+\num n)' = x+\num n') to reach (x+\num n')'; line 153 cannot conclude \forall y (y'+x \neq 0) before discharging the x \neq 0 case; inconsistent \Th{Q}+{0=1} represents all uncomputable functions.)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L153)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 368 · EFR-136, TR-CARRIED-EFR-136 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/representability-in-q/c-representable.tex#L147)

## OLP-3a24d62e269

**Reported** · mathematics

content/incompleteness/representability-in-q/c-representable.tex · line 166

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
From the definition of representability, it is not hard to see that any theory extending $\Th{Q}$ (or in which one can interpret $\Th{Q}$) can represent the computable functions; but, conversely, in any !!{derivation} system in which the notion of proof is computable, every representable function is computable. So, for example, the set of computable functions can be characterized as the set of functions represented in Peano arithmetic, or even Zermelo Fraenkel set theory. As G\"odel noted, this is somewhat surprising. We will see that when it comes to provability, questions are very sensitive to which theory you consider; roughly, the stronger the axioms, the more you can prove. But across a wide range of axiomatic theories, the representable functions are exactly the computable ones.
~~~~

**Correction or proposal**

~~~~text
Add the hypothesis that the theory is consistent to both claims.
~~~~

**Evidence**

~~~~text
Lines 176-185 assert that every function representable in a computable derivation system is computable without requiring the theory to be consistent. (In the inconsistent axiomatized theory \Th{Q} + {0 = 1} (which has a computable proof relation), the formula x = x \land y = y proves every required instance and thus trivially represents every uncomputable function f: \Nat -> \Nat.)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L178)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 369 · BN-SRC-504, TR-CARRIED-BN-SRC-504 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/representability-in-q/c-representable.tex#L166)

## OLP-e342618aa04

**Reported** · mathematics

content/incompleteness/representability-in-q/c-representable.tex · line 177

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
in any !!{derivation} system in which the notion of proof is computable, every representable function is computable.
~~~~

**Correction or proposal**

~~~~text
Cite axiom 5 alongside the inductive hypothesis on line 129, move "So $\lforall[y][\eq/[(y' +x)][0]]$." after the $x \neq 0$ case on line 156, and require consistency of the theory on lines 178--185.
~~~~

**Evidence**

~~~~text
Spanish added axiom 5 to the inductive step of $(x' + \num n') = (x + \num n')'$, moved the misplaced conclusion $\lforall[y][\eq/[(y' +x)][0]]$ after the $x \neq 0$ case, and added consistency to the claim that every representable function is computable. (Step 2 needs axiom 5 to rewrite $(x+\num n)'$ to $(x+\num n')$, the universal conclusion requires both cases, and inconsistent theories represent every function.)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L178)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 370 · FR-B-077, TR-CARRIED-FR-B-077 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/representability-in-q/c-representable.tex#L177)

## OLP-ab0fdcec587

**Reported** · wording

content/incompleteness/representability-in-q/c-representable.tex · line 49

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
In each case, the appropriate representing function is entirely straightforward; for example, zero is represented by the formula \[ y = 0, \]
~~~~

**Correction or proposal**

~~~~text
Change 'representing function' to 'representing formula'.
~~~~

**Evidence**

~~~~text
Line 54 says 'representing function' where it means 'representing formula'. (Immediately after the semicolon, the examples given are the representing formulas y = 0, x_0' = y, and x_0 + x_1 = y.)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L54)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 366 · BN-SRC-862, TR-CARRIED-BN-SRC-862 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/representability-in-q/c-representable.tex#L49)

## OLP-9192d81b687

**Reported** · notation

content/incompleteness/representability-in-q/c-representable.tex · line 89

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\lexists[z_0\dots][\lexists[z_{k-1}][(!A_{g_0}(x_0,\dots,x_{l-1},z_0) \land   \dots \land !A_{g_{k-1}}(x_0,\dots,x_{l-1},z_{k-1}) \land]]\\   !A_f(z_0,\dots,z_{k-1},y)).
~~~~

**Correction or proposal**

~~~~text
Keep the entire parenthesized conjunction inside the \lexists scope (or move the line break inside the scope).
~~~~

**Evidence**

~~~~text
Closes the \lexists macro brackets before \\ while the parenthesized conjunction continues with !A_f(z_0,...,z_{k-1},y)) on the next line.
~~~~

**Scope**  
Review-time pull request reference other lines (#476)

**Attribution**  
ta, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 367 · GEMINI-TA-EF-003, TR-CARRIED-GEMINI-TA-EF-003 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/representability-in-q/c-representable.tex#L89)

## OLP-9c3291fba4a

**Reported** · mathematics

content/incompleteness/representability-in-q/comp-representable.tex · line 37

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
But, conversely, in any !!{derivation} system in which the notion of !!{derivation} is computable, every representable function is computable. So, for example, the set of computable functions can be characterized as the set of functions representable in Peano arithmetic, or even Zermelo--Fraenkel set theory. As G\"odel noted, this is somewhat surprising. We will see that when it comes to provability, questions are very sensitive to which theory you consider; roughly, the stronger the axioms, the more you can prove. But across a wide range of axiomatic theories, the representable functions are exactly the computable ones; stronger theories do not represent more functions as long as they are axiomatizable.
~~~~

**Correction or proposal**

~~~~text
Require the theory to be consistent in both claims.
~~~~

**Evidence**

~~~~text
Lines 46-48 and 54-56 claim every function representable in a computable derivation system / axiomatizable theory is computable without assuming consistency. (Take the inconsistent axiomatizable extension \Th{Q} + {0 = 1}: it has computable derivations and is axiomatizable, yet x = x \land y = y represents every uncomputable function f: \Nat -> \Nat since every sentence is provable.)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L47)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 371 · BN-SRC-225, EFR-136, TR-CARRIED-BN-SRC-225 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/representability-in-q/comp-representable.tex#L37)

## OLP-5fafb14a4de

**Reported** · mathematics

content/incompleteness/representability-in-q/comp-representable.tex · line 46

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
But, conversely, in any !!{derivation} system in which the notion of !!{derivation} is computable, every representable function is computable.
~~~~

**Correction or proposal**

~~~~text
Restrict the converse and concluding characterization to consistent effective theories extending $\Th{Q}$, with the stated arithmetic interpretation for the named stronger theories.
~~~~

**Evidence**

~~~~text
The converse uses computability of derivations without consistency. An inconsistent effective extension of $\Th{Q}$ proves both defining representation clauses for every function. The concluding claim about stronger axiomatizable theories repeats this missing qualification.
~~~~

**Scope**  
Review-time pull request reference yes (#476 L47)

**Attribution**  
ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 372 · F9-EN-REPRESENTABILITY-CONSISTENCY-SCOPE, TR-CARRIED-F9-EN-REPRESENTABILITY-CONSISTENCY-SCOPE · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/representability-in-q/comp-representable.tex#L46)

## OLP-ccf673b0e47

**Reported** · mathematics

content/incompleteness/representability-in-q/minimization-representable.tex · line 178

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
We get $\lexists[u][\eq[(u' + b')][\num{m+1}]]$ by existentially generalizing on~$c'$ and keeping in mind that $\num{m}' \ident \num{m+1}$.
~~~~

**Correction or proposal**

~~~~text
Change 'existentially generalizing on~$c'$' to 'existentially generalizing on~$c$'.
~~~~

**Evidence**

~~~~text
Unmarked Bengali fix replaced $c'$ with $c$ in the proof of lem:trichotomy because existentially generalizing (c' + b') = \num{m}' on $c'$ yields \exists u(u + b' = \num{m+1}), not \exists u(u' + b' = \num{m+1}). (From \eq[(c' + b')][\num{m+1}], replacing the term c by u gives \lexists[u][\eq[(u' + b')][\num{m+1}]]; generalizing on c' instead drops the successor prime and produces \lexists[u][\eq[(u + b')][\num{m+1}]], which does not fit !Q_8.)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L179)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 375 · unmarked-minimization-representable.tex-1, ES-FORM-07-15, TR-CARRIED-unmarked-minimization-representable.tex-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/representability-in-q/minimization-representable.tex#L178)

## OLP-481b6e3c272

**Reported** · mathematics

content/incompleteness/representability-in-q/minimization-representable.tex · line 52

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\Th{Q} & \Proves \eq[(a' + \num n')][(a' + \num n)'] \quad \text{by axiom $!Q_5$} \ollabel{step5}\\ \Th{Q} & \Proves \eq[(a' + \num n')][(a + \num n')'] \quad \text{inductive hypothesis} \ollabel{step6}\\ \Th{Q} & \Proves \eq[(a' + \num n)'][(a + \num n')'] \quad \text{by \olref{step5} and \olref{step6}.} \notag
~~~~

**Correction or proposal**

~~~~text
Put the intermediate equality (a' + \num n)' = (a + \num n')' on step6 (derived from IH (a' + \num n) = (a + \num n)', identity logic, and !Q_5 on a + \num n' = (a + \num n)'), and conclude the target (a' + \num n') = (a + \num n')' on the final line by step5 and step6.
~~~~

**Evidence**

~~~~text
In the induction step of lem:succ, line step6 writes the goal equality (a' + \num n') = (a + \num n')' justified as 'inductive hypothesis', and the unnumbered conclusion writes the intermediate equality (a' + \num n)' = (a + \num n')' from step5 and step6 (circular and wrong final line). (L53-54 state the goal is \eq[(a' + \num{n}')][(a + \num{n}')'] and IH is \eq[(a' + \num n)][(a + \num n)']; L58 instead assumes the goal verbatim as IH and L60 concludes (a' + \num n)' = (a + \num n')', which is not the goal.)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L58)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 373 · BN-SRC-224, TR-CARRIED-BN-SRC-224 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/representability-in-q/minimization-representable.tex#L52)

## OLP-598172f6f7f

**Reported** · mathematics

content/incompleteness/representability-in-q/minimization-representable.tex · line 57

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\Th{Q} & \Proves \eq[(a' + \num n')][(a + \num n')'] \quad \text{inductive hypothesis} \ollabel{step6}\\ \Th{Q} & \Proves \eq[(a' + \num n)'][(a + \num n')'] \quad \text{by \olref{step5} and \olref{step6}.} \notag
~~~~

**Correction or proposal**

~~~~text
Swap $(a' + \num n')$ and $(a' + \num n)'$ on lines 58 and 60, and cite both the inductive hypothesis and $!Q_5$ in \olref{step6}.
~~~~

**Evidence**

~~~~text
Spanish swapped the left-hand sides of the last two lines and added $!Q_5$ to the justification of \olref{step6}. (Line \olref{step6} currently states the target conclusion prematurely instead of deriving $(a' + \num n)' = (a + \num n')'$ from IH and $!Q_5$.)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L58)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 374 · ES-FORM-07-14, TR-CARRIED-ES-FORM-07-14 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/representability-in-q/minimization-representable.tex#L57)

## OLP-92e91061bf0

**Reported** · notation

content/incompleteness/representability-in-q/prim-rec.tex · line 10

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
we have $f(\vec x)$ and $g(\vec x, y, z)$. Then the function~$h(x,\vec z)$ defined from $f$ and~$g$ by primitive recursion is \begin{align*} h(\vec x, 0) & =  f(\vec x) \\ h(\vec x, y+1) & =  g(\vec x, y, h(\vec x, y)). \end{align*}
~~~~

**Correction or proposal**

~~~~text
Use the exact introductory signature $h(\vec x,y)$ to match both defining equations and the later minimization.
~~~~

**Evidence**

~~~~text
The introductory signature is $h(x,\vec z)$, but the displayed recursion and every later use take $h(\vec x,y)$. The vector $\vec z$ has no introduced role in this passage. This is an unannounced argument-notation change, rather than evidence against the recurrence itself.
~~~~

**Scope**  
Review-time pull request reference yes (#476 L14)

**Attribution**  
ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 376 · EN-F8-TA-PRIMREC-SIGNATURE · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/representability-in-q/prim-rec.tex#L10)

## OLP-47a07ecc79f

**Reported** · notation

content/incompleteness/representability-in-q/prim-rec.tex · line 13

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Suppose we have $f(\vec x)$ and $g(\vec x, y, z)$. Then the function~$h(x,\vec z)$ defined from $f$ and~$g$ by primitive recursion is
~~~~

**Correction or proposal**

~~~~text
Change $h(x,\vec z)$ on L14-15 to $h(\vec x, y)$.
~~~~

**Evidence**

~~~~text
Introduces the primitive-recursively defined function as $h(x,\vec z)$, conflicting with $f(\vec x)$, $g(\vec x, y, z)$, and the recursion equations immediately below which all define $h(\vec x, y)$. (L17-18 immediately write h(\vec x, 0) = f(\vec x) and h(\vec x, y+1) = g(\vec x, y, h(\vec x, y)), and L53 writes h(\vec x, y); the variable tuple \vec z never appears anywhere else in the file.)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L14)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 377 · BN-SRC-220, ES-FORM-07-16 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/representability-in-q/prim-rec.tex#L13)

## OLP-ce6a0a15ead

**Reported** · wording

content/incompleteness/representability-in-q/prim-rec.tex · line 26

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
First, define an auxiliary function $\hat h(\vec x, y)$ which returns the least number~$d$ such that $d$ codes a sequence which satisfies \begin{enumerate} \item $(d)_0 = f(\vec x)$, and \item for each $i < y$, $(d)_{i+1} = g(\vec x, i, (d)_i)$, \end{enumerate} where now $(d)_i$ is short for $\beta(d,i)$. In other words, $\hat h$ returns the sequence $\tuple{h(\vec x, 0), h(\vec x, 1), \dots, h(\vec x, y)}$. We can write $\hat h$ as \[ \hat h(\vec x, y) = \umin{d}{(\beta(d,0) = f(\vec x) \land \bforall{i <   y}{\beta(d,i+1) = g(\vec x, i,\beta(d,i))})}.
~~~~

**Correction or proposal**

~~~~text
Say that $\hat h$ returns the least beta-code of the displayed sequence, retaining the existing minimization and decoding equations.
~~~~

**Evidence**

~~~~text
The auxiliary function is defined to return the least number $d$ coding the required sequence, then is described as returning the sequence itself. The later application $\beta(\hat h(\vec x,y),y)$ requires the numerical code. The missing decoding step is explicit in the surrounding beta-function definition.
~~~~

**Scope**  
Review-time pull request reference yes (#476 L41)

**Attribution**  
ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 378 · EN-F8-TA-PRIMREC-CODE-SEQUENCE · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/representability-in-q/prim-rec.tex#L26)

## OLP-07f1a0be40f

**Reported** · mathematics

content/incompleteness/representability-in-q/prim-rec.tex · line 47

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
But now we have \[ h(\vec x, y) = \beta(\hat h(\vec x, y), y), \] so $h$ can be defined from the basic functions using just composition and regular minimization.
~~~~

**Correction or proposal**

~~~~text
Conclude that $h$ is definable from $f$, $g$ and the basic functions using composition and regular minimization, matching the lemma statement.
~~~~

**Evidence**

~~~~text
The final sentence names only the basic functions, although this lemma and its displayed construction retain $f$ and $g$ as supplied functions. The explicit relative dependency in the lemma is omitted from its local conclusion.
~~~~

**Scope**  
Review-time pull request reference yes (#476 L55)

**Attribution**  
ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 379 · EN-F8-TA-PRIMREC-DEPENDENCIES · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/representability-in-q/prim-rec.tex#L47)

## OLP-f7b15197de0

**Reported** · mathematics

content/incompleteness/representability-in-q/prim-rec.tex · line 55

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
so $h$ can be defined from the basic functions using just composition and regular minimization.
~~~~

**Correction or proposal**

~~~~text
Change 'from the basic functions' on L55 to 'from $f$, $g$, and the basic functions'.
~~~~

**Evidence**

~~~~text
Unmarked Bengali insertion added '$f$, $g$ and' before 'the basic functions' in the concluding sentence of lem:prim-rec's proof because $h$ is defined from $f$, $g$, and the basic functions (not from the basic functions alone for arbitrary $f, g$). (Lemma lem:prim-rec (L27-30) takes arbitrary functions f and g and states h is defined from f, g, and the listed basic functions; L44-45 explicitly use f and g in defining \hat h, so omitting f and g makes L55 false when f or g is non-computable.)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L55)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 380 · unmarked-prim-rec.tex-1, ES-FORM-07-17 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/representability-in-q/prim-rec.tex#L55)

## OLP-c44116cad31

**Reported** · wording

content/incompleteness/representability-in-q/representable-comp.tex · line 103

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
there is !!a{derivation}~$\delta$ of $\Th{Q} \Proves !A_f(\num{n_0}, \dots, \num{n_k}, \num{f(n_0, \dots, n_k)})$,
~~~~

**Correction or proposal**

~~~~text
Change "of $\Th{Q} \Proves !A_f(\dots)$" to "from $\Th{Q}$ of $!A_f(\dots)$".
~~~~

**Evidence**

~~~~text
Spanish rephrased this so $\delta$ is not described as a derivation of the metalanguage statement $\Th{Q} \Proves !A_f(\dots)$. ($\delta$ derives the object-language formula $!A_f(\dots)$ from $\Th{Q}$, not the metalanguage assertion $\Th{Q} \Proves !A_f(\dots)$.)
~~~~

**Scope**  
Review-time pull request reference other lines (#476)

**Attribution**  
es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 385 · ES-FORM-07-22, EN-F8-TA-REPRESENTABLE-COMP-DERIVATION-JUDGMENT, TR-CARRIED-ES-FORM-07-22 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/representability-in-q/representable-comp.tex#L103)

## OLP-40f9812f0f3

**Reported** · notation

content/incompleteness/representability-in-q/representable-comp.tex · line 14

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If $f(x_0, \dots, x_k)$ is representable in~$\Th{Q}$, there is !!a{formula}~$!A(x_0, \dots, x_k, y)$ such that \[ \Th{Q} \Proves !A_f(\num{n_0}, \dots, \num{n_k}, \num{m}) \quad\text{iff}\quad m = f(n_0, \dots, n_k). \]
~~~~

**Correction or proposal**

~~~~text
Change $!A(x_0, \dots, x_k, y)$ on L19 to $!A_f(x_0, \dots, x_k, y)$.
~~~~

**Evidence**

~~~~text
Lemma lem:rep-q introduces the representing formula as $!A(x_0, \dots, x_k, y)$ without the subscript $f$, while the displayed equivalence on the very next line and the entire proof refer to $!A_f$. (L19 binds $!A$ while L21 immediately writes $!A_f(\num{n_0}, \dots, \num{n_k}, \num{m})$ (leaving $!A_f$ unbound in the lemma statement), and L29-37 continue using $!A_f$.)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L19)

**Attribution**  
bn, es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 381 · BN-SRC-218, ES-FORM-07-18, EN-F8-TA-REPRESENTABLE-COMP-WITNESS-NAME, TR-CARRIED-BN-SRC-218 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/representability-in-q/representable-comp.tex#L14)

## OLP-12fa5d1bc46

**Reported** · notation

content/incompleteness/representability-in-q/representable-comp.tex · line 32

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
By \olref[int]{defn:representable-fn}\olref[int]{defn:rep:b}, $\lforall[y][(!A_f(\num{n_0}, \dots, \num{n_k}, y) \lif \num{l} = y)]$.
~~~~

**Correction or proposal**

~~~~text
Insert $\Th{Q} \Proves$ before $\lforall[y]$.
~~~~

**Evidence**

~~~~text
Spanish inserted $\Th{Q} \Proves$ before $\lforall[y][\dots]$. (Representability yields provability in $\Th{Q}$, not a bare unasserted formula.)
~~~~

**Scope**  
Review-time pull request reference other lines (#476)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 382 · ES-FORM-07-19, TR-CARRIED-ES-FORM-07-19 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/representability-in-q/representable-comp.tex#L32)

## OLP-a3dd5b7a885

**Reported** · mathematics

content/incompleteness/representability-in-q/representable-comp.tex · line 56

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
List all the possible !!{derivation}s~$\delta$ in the language of arithmetic.
~~~~

**Correction or proposal**

~~~~text
Add "from $\Th{Q}$" after "$\delta$".
~~~~

**Evidence**

~~~~text
Spanish specified that the enumerated derivations are from the axioms of $\Th{Q}$. (Applying \olref{lem:rep-q} requires $\delta$ to be a derivation from $\Th{Q}$, not an arbitrary derivation.)
~~~~

**Scope**  
Review-time pull request reference other lines (#476)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 383 · ES-FORM-07-20, TR-CARRIED-ES-FORM-07-20 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/representability-in-q/representable-comp.tex#L56)

## OLP-a6da0f44c26

**Reported** · notation

content/incompleteness/representability-in-q/representable-comp.tex · line 98

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
such that $(s)_0$ is the G\"odel number of !!a{derivation} of~$A_f(\num{n_0}, \dots, \num{n_k}, (s)_1)$.
~~~~

**Correction or proposal**

~~~~text
Change $A_f(\num{n_0}, \dots, \num{n_k}, (s)_1)$ on L99-100 to $!A_f(\num{n_0}, \dots, \num{n_k}, \num{(s)_1})$.
~~~~

**Evidence**

~~~~text
Omits \num{...} around $(s)_1$ (and also drops the formula-metavariable prefix '!' on $A_f$) in the object-language formula whose derivation is coded by $(s)_0$. (L92 writes $!A_f(\num{n_0}, \dots, \num{n_k}, \num{(s)_1})$ and L84-88 define $A(n_0,\dots,n_k,m) = \Gn{!A_f(\num{n_0},\dots,\num{n_k},\num{m})}$ using \fn{num}(m); L99-100 drops both \num on (s)_1 and the '!' token on !A_f (rendering Roman A_f, clashing with the function A).)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L99)

**Attribution**  
bn, es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 384 · BN-SRC-219, ES-FORM-07-21, EN-F8-TA-REPRESENTABLE-COMP-FINAL-NUMERAL, TR-CARRIED-BN-SRC-219 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/representability-in-q/representable-comp.tex#L98)

## OLP-c5935a44952

**Reported** · notation

content/incompleteness/representability-in-q/sigma1-completeness.tex · line 115

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Suppose $!A \ident t_1 = t_2$. By \olref{lem:q-proves-clterm-id}, $\Th{Q} \Proves \eq[t_1][\num n]$ and $\Th{Q} \Proves \eq[t_2][\num n]$.
~~~~

**Correction or proposal**

~~~~text
Change $\Th{Q} \Proves \eq[t_2][\num n]$ on L116 to $\Th{Q} \Proves \eq[t_2][\num m]$.
~~~~

**Evidence**

~~~~text
Writes $\Th{Q} \Proves \eq[t_2][\num n]$ instead of $\Th{Q} \Proves \eq[t_2][\num m]$ after fixing $m = \Value{t_2}{N}$ on L113. (L112-113 set $n = \Value{t_1}{N}$ and $m = \Value{t_2}{N}$; when $n \neq m$ (the second branch on L119), $\Th{Q} \Proves \eq[t_2][\num n]$ is false in $\Struct{N}$ and unprovable in $\Th{Q}$.)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L116)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 389 · BN-SRC-227, ES-FORM-07-24, TR-CARRIED-BN-SRC-227 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/representability-in-q/sigma1-completeness.tex#L115)

## OLP-ee9682f3901

**Reported** · mathematics

content/incompleteness/representability-in-q/sigma1-completeness.tex · line 129

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
and by the first part of this lemma, $\Th{Q} \Proves \eq[\num n + {\num k}'][\num m]$. By the transitivity of identity it follows that $\Th{Q} \Proves \eq[{\num k}' + t_1][t_2]$,
~~~~

**Correction or proposal**

~~~~text
Change $\Th{Q} \Proves \eq[\num n + {\num k}'][\num m]$ on L131 to $\Th{Q} \Proves \eq[{\num k}' + \num n][\num m]$ (true in $\Struct{N}$ since $(k+1)+n = m$, so provable by part 1).
~~~~

**Evidence**

~~~~text
Proves $\eq[\num n + {\num k}'][\num m]$ and then jumps by transitivity of identity to $\eq[{\num k}' + t_1][t_2]$ with reversed addends, even though $\Th{Q}$ does not prove commutativity of addition. (Substituting $t_1 = \num n$ and $t_2 = \num m$ into $\num n + {\num k}' = \num m$ yields $t_1 + {\num k}' = t_2$, not ${\num k}' + t_1 = t_2$; to match axiom $!Q_8$ ($z' + x = y$), part 1 must be applied directly to the closed term ${\num k}' + \num n$ whose value is also $m$.)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L131)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 390 · BN-SRC-228, ES-FORM-07-25, TR-CARRIED-BN-SRC-228 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/representability-in-q/sigma1-completeness.tex#L129)

## OLP-f2147fb2f95

**Reported** · notation

content/incompleteness/representability-in-q/sigma1-completeness.tex · line 146

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If $m = n$ then $\eq/[z'][\Obj 0]$, giving a contradiction via~$!Q_3$. If $m < n$ then $\eq[(z' + \num{n - m - 1})'][\Obj 0]$ by~$!Q_5$ again, giving a contradiction via~$!Q_3$.
~~~~

**Correction or proposal**

~~~~text
Replace both citations of $!Q_3$ on L146 and L148 with $!Q_2$.
~~~~

**Evidence**

~~~~text
Cites axiom $!Q_3$ twice for the contradiction that a successor equals $\Obj 0$, whereas the relevant axiom stating $\lforall[x][\eq/[\Obj 0][x']]$ is $!Q_2$. (In representability-in-q/introduction.tex (L33-34), $!Q_2$ is $\lforall[x][\eq/[\Obj 0][x']]$ whereas $!Q_3$ is $\lforall[x][(\eq[x][\Obj 0] \lor \lexists[y][\eq[x][y']])]$, which is consistent with $0 = z'$ and yields no contradiction.)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L145)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 391 · BN-SRC-229, unmarked-sigma1-completeness.tex-2, ES-FORM-07-26, TR-CARRIED-BN-SRC-229 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/representability-in-q/sigma1-completeness.tex#L146)

## OLP-a2b4a649469

**Reported** · mathematics

content/incompleteness/representability-in-q/sigma1-completeness.tex · line 206

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
We prove this by induction on !!{formula} complexity. % The base case is given by \olref{lem:atomic-completeness}, so we move to the induction step.
~~~~

**Correction or proposal**

~~~~text
Add cases for \lif (and \lnot(!A\lif !B)), \liff (and \lnot(!A\liff !B)), and \ltrue/\lfalse (or note their reduction to \land, \lor, \lnot) in the proof of lem:delta0-completeness.
~~~~

**Evidence**

~~~~text
Unmarked Bengali rewrite reformulated lem:delta0-completeness as a dual truth/falsity induction and inserted cases for \ltrue, \lfalse, !A\lif !B, and !A\liff !B, because defn:delta0-sigma1-pi1-frm allows all propositional connectives while upstream items 1-9 only treat \land, \lor, \lnot, and bounded quantifiers. (In OLP's first-order language, \lif (used in defn:bd-quant L30 itself) and \lfalse are primitive propositional connectives, so a \Delta_0 sentence such as (\Obj 0 = \Obj 0 \lif \Obj 0 = \Obj 0) is omitted from items 1-9 of lem:delta0-completeness at a699128f.)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L207)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 392 · unmarked-sigma1-completeness.tex-3, ES-FORM-07-27, TR-CARRIED-unmarked-sigma1-completeness.tex-3 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/representability-in-q/sigma1-completeness.tex#L206)

## OLP-58524f1b53b

**Reported** · mathematics

content/incompleteness/representability-in-q/sigma1-completeness.tex · line 22

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
A \emph{bounded existential !!{formula}} is one of the form $\lexists[x][(x < t \land !A(x))]$ where $t$ is any term, which we conventionally write as $\bexists{x < t}{!A(x)}$. % A \emph{bounded universal !!{formula}} is one of the form $\lforall[x][(x < t \lif !A(x))]$ where $t$ is any term, which we conventionally write as $\bforall{x < t}{!A(x)}$.
~~~~

**Correction or proposal**

~~~~text
Change 'where $t$ is any term' to 'where $t$ is any term not containing $x$' in both clauses of defn:bd-quant (L26 and L30).
~~~~

**Evidence**

~~~~text
Unmarked Bengali edit restricted $t$ to a term in which $x$ does not occur in both clauses of defn:bd-quant, because allowing $x$ in $t$ permits \Delta_0 sentences whose bounding term $t$ is not closed. (If $x$ may occur in $t$, then $\bexists{x < x'}{x = \Obj 0}$ is a \Delta_0 sentence by defn:bd-quant and defn:delta0-sigma1-pi1-frm, yet $t = x'$ is not a closed term, contradicting the premise 'where $t$ is a closed term' used in items 5-8 of lem:delta0-completeness (L241, 253, 259).)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L26)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 387 · unmarked-sigma1-completeness.tex-1, TR-CARRIED-unmarked-sigma1-completeness.tex-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/representability-in-q/sigma1-completeness.tex#L22)

## OLP-6114cdbdd3a

**Reported** · mathematics

content/incompleteness/representability-in-q/sigma1-completeness.tex · line 25

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
A \emph{bounded existential !!{formula}} is one of the form $\lexists[x][(x < t \land !A(x))]$ where $t$ is any term, which we conventionally write as $\bexists{x < t}{!A(x)}$.
~~~~

**Correction or proposal**

~~~~text
Specify "where $t$ is any term not containing $x$" in both clauses of \olref{defn:bd-quant}.
~~~~

**Evidence**

~~~~text
Spanish required that $x$ not occur in $t$ in both the existential and universal bounded-quantifier definitions. (If $x$ occurs in $t$, the quantifier binds $x$ inside the bounding term $t$.)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L26)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 388 · ES-FORM-07-23, TR-CARRIED-ES-FORM-07-23 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/representability-in-q/sigma1-completeness.tex#L25)

## OLP-c1e44bc8115

**Reported** · notation

content/incompleteness/representability-in-q/sigma1-completeness.tex · line 258

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item Similarly, suppose that $\lnot \bexists{x<t}!A(x)$ is
~~~~

**Correction or proposal**

~~~~text
Change \bexists{x<t}!A(x) on L258 to \bexists{x<t}{!A(x)}.
~~~~

**Evidence**

~~~~text
Omits the required second-argument braces around {!A(x)} in \bexists{x<t}!A(x) (so \bexists captures only the single token '!' as #2). (open-logic-config.sty (L628) defines \bexists{m}{m}; commit 5d6fb8a added braces to every other \bforall/\bexists in sigma1-completeness.tex (L240-261) and missed only L258, which breaks if \bexists wraps #2 in braces or parentheses.)
~~~~

**Scope**  
Review-time pull request reference other lines (#476)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 393 · BN-SRC-231, TR-CARRIED-BN-SRC-231 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/representability-in-q/sigma1-completeness.tex#L258)

## OLP-a259e91d309

**Reported** · notation

content/incompleteness/representability-in-q/sigma1-completeness.tex · line 289

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If $\lexists{x}!A(x)$ is a $\Sigma_1$ !!{sentence} which
~~~~

**Correction or proposal**

~~~~text
Change $\lexists{x}!A(x)$ on L289 to $\lexists[x][!A(x)]$.
~~~~

**Evidence**

~~~~text
Invokes \lexists with curly braces {x} instead of its optional square-bracket arguments [x][!A(x)], leaving the macro with no arguments and dropping quantifier spacing/formatting. (open-logic-config.sty (L137) defines \lexists{t{!} o o} taking optional [...] arguments; commit 5d6fb8a fixed L17 and L297 to \lexists[x][...] and missed L289, which drops thin spacing \, and breaks custom parenthesized-quantifier configurations.)
~~~~

**Scope**  
Review-time pull request reference other lines (#476)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 394 · BN-SRC-232, TR-CARRIED-BN-SRC-232 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/representability-in-q/sigma1-completeness.tex#L289)

## OLP-a01955aa152

**Reported** · notation

content/incompleteness/representability-in-q/sigma1-completeness.tex · line 9

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\olfileid{inc}{inp}{s1c}
~~~~

**Correction or proposal**

~~~~text
Change \olfileid{inc}{inp}{s1c} on L9 to \olfileid{inc}{req}{s1c}.
~~~~

**Evidence**

~~~~text
Uses chapter identifier 'inp' (incompleteness-provability) instead of 'req' (representability-in-q), even though the file lives in and is imported by representability-in-q.tex. (representability-in-q.tex declares \olchapter{inc}{req}{...} and imports sigma1-completeness alongside 10 other sections all using \olfileid{inc}{req}{...}; 'inp' belongs to the incompleteness-provability chapter.)
~~~~

**Scope**  
Review-time pull request reference other lines (#476)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 386 · BN-SRC-226, TR-CARRIED-BN-SRC-226 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/representability-in-q/sigma1-completeness.tex#L9)

## OLP-7da6b1ecfdb

**Reported** · mathematics

content/incompleteness/theories-computability/complete-decidable.tex · line 22

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Suppose $\Th{T}$ is complete and $A$ is a computable set of axioms. If $\Th{T}$ is inconsistent, it is clearly computable. (Algorithm: ``just say yes.'') So we can assume that $\Th{T}$ is also consistent.
~~~~

**Correction or proposal**

~~~~text
Check first whether the input codes a sentence before answering yes.
~~~~

**Evidence**

~~~~text
For inconsistent T, 'just say yes' accepts non-sentence codes as well as sentence codes. (The set of codes of theorems of an inconsistent theory is the set of codes of sentences, not all natural numbers.)
~~~~

**Scope**  
Review-time pull request reference other lines (#476)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 395 · ES-RES-015, TR-CARRIED-ES-RES-015 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/theories-computability/complete-decidable.tex#L22)

## OLP-e48f3571f84

**Reported** · mathematics

content/incompleteness/theories-computability/complete-decidable.tex · line 26

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
To decide whether or not a sentence $!A$ is in~$\Th{T}$, simultaneously search for !!a{derivation} of~$!A$ from~$\Th{T}$ and !!a{derivation} of~$\lnot !A$.
~~~~

**Correction or proposal**

~~~~text
Replace 'from~$\Th{T}$' with 'from~$A$' (and clarify both searches are from $A$).
~~~~

**Evidence**

~~~~text
Searches for derivations from the theory $\Th{T}$ itself rather than from the computable axiom set $A$ introduced on L22 (and never used thereafter). (L22 introduces a computable axiom set $A$ for $\Th{T}$ specifically so validity of candidate derivations can be checked effectively; searching derivations directly from $\Th{T}$ (whose decidability is what is being proved) makes leaf-membership checking circular without enumerating from $A$.)
~~~~

**Scope**  
Review-time pull request reference other lines (#476)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 396 · BN-SRC-239, ES-RES-016, TR-CARRIED-BN-SRC-239 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/theories-computability/complete-decidable.tex#L26)

## OLP-d1c0d00c7db

**Reported** · mathematics

content/incompleteness/theories-computability/complete-decidable.tex · line 34

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
But !!a{formula}~$!A$ is in~$\Th{\bar T}$ if and only if $\lnot !A$ is in~$\Th{T}$; so $\Th{\bar T} \leq_m \Th{T}$.
~~~~

**Correction or proposal**

~~~~text
Change '!!a{formula}~$!A$' to 'a sentence~$!A$' and note that the many-one reduction maps non-sentence numbers to a fixed logically valid sentence in $\Th{T}$ while mapping sentence codes $\Gn{!A}$ to $\Gn{\lnot !A}$.
~~~~

**Evidence**

~~~~text
Unmarked Bengali revision changed '!!a{formula}' to 'sentence' and inserted two sentences mapping non-sentence codes to a fixed theorem, because for open formulas or non-sentence codes $n \in \Th{\bar T}$ negation does not lie in $\Th{T}$. (Since $\Th{T}$ consists only of sentences, an open formula like $x=x$ (or any non-sentence code in $\Nat$) lies in the complement $\Th{\bar T}$ while $\lnot(x=x) \notin \Th{T}$; thus negation alone fails the equivalence for $\Th{\bar T} \leq_m \Th{T}$ on $\Nat$.)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L34)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 397 · unmarked-complete-decidable.tex-1, ES-RES-017, TR-CARRIED-unmarked-complete-decidable.tex-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/theories-computability/complete-decidable.tex#L34)

## OLP-0a1e8e8c2ed

**Reported** · mathematics

content/incompleteness/theories-computability/computably-axiomatizable.tex · line 26

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Suppose $A$ is a computable set of axioms for $\Th{T}$. To determine if $!A \in T$, just search for !!a{derivation} of $!A$ from the axioms.
~~~~

**Correction or proposal**

~~~~text
Replace 'To determine if $!A \in T$, just search...' with 'To semi-decide $!A \in T$ (or to enumerate $T$), search through all derivations from $A$ and confirm $!A \in T$ when a derivation of $!A$ is found.'
~~~~

**Evidence**

~~~~text
Says searching for a derivation of $!A$ from the axioms 'determine[s] if $!A \in T$', overclaiming a decision procedure when unbounded search only semi-decides/confirms $!A \in T$ and diverges when $!A \notin T$. (For an undecidable computably axiomatizable theory such as $\Th{Q}$ (proved undecidable two sections later in q-is-ce.tex), searching for a derivation of an unprovable sentence $!A \notin T$ never terminates and never determines that $!A \notin T$.)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L26)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 398 · BN-SRC-238, ES-FORM-07-28, TR-CARRIED-BN-SRC-238 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/theories-computability/computably-axiomatizable.tex#L26)

## OLP-e11322c15e0

**Reported** · mathematics

content/incompleteness/theories-computability/computably-axiomatizable.tex · line 29

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Put slightly differently, $!A$ is in $\Th{T}$ if and only if there is a finite list of axioms $!B_1$, \dots, $!B_k$ in $A$ and !!a{derivation} of $(!B_1 \land \dots \land !B_k) \lif !A$ in first-order logic.
~~~~

**Correction or proposal**

~~~~text
Allow $k = 0$ (i.e., $!A$ itself derivable in first-order logic when $A = \emptyset$).
~~~~

**Evidence**

~~~~text
Spanish added a $k = 0$ convention interpreting the empty conjunction as $\ltrue$. (When $A = \emptyset$, valid sentences belong to $\Th{T}$ despite there being no non-empty list $!B_1, \dots, !B_k \in A$.)
~~~~

**Scope**  
Review-time pull request reference other lines (#476)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 399 · ES-FORM-07-29, TR-CARRIED-ES-FORM-07-29 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/theories-computability/computably-axiomatizable.tex#L29)

## OLP-19e2d76136b

**Reported** · notation

content/incompleteness/theories-computability/extensions-of-q-not-decidable.tex · line 50

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{eqnarray*} S(\num n) & \lif & T \vdash !D_S(\num n) \\ & \lif & R(\Gn{!D_S(u)}, n) \end{eqnarray*} and \begin{eqnarray*} \lnot S(\num n) & \lif & T \vdash \lnot !D_S(\num n) \\ & \lif & T \not\vdash !D_S(\num n) \quad \text{(since $\Th{T}$ is consistent)} \\ & \lif & \lnot R(\Gn{!D_S(u)}, n). \end{eqnarray*}
~~~~

**Correction or proposal**

~~~~text
Change $S(\num n)$ on L60 and $\lnot S(\num n)$ on L65 to $S(n)$ and $\lnot S(n)$, keeping $\num n$ inside $!D_S(\num n)$.
~~~~

**Evidence**

~~~~text
Passes the object-language numeral term $\num n$ as the argument of the metalanguage number-theoretic relation $S$ in both displayed eqnarray* chains, whereas $S$ takes natural numbers $n$. (L56 defines $S(y)$ as a computable relation on $\Nat$ and L61, L68 pass $n$ (not $\num n$) to $R(\Gn{!D_S(u)}, n)$; applying $S$ to the syntactic numeral $\num n$ confuses object-language terms with natural numbers.)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L60)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 400 · BN-SRC-236, ES-RES-019 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/theories-computability/extensions-of-q-not-decidable.tex#L50)

## OLP-99d7dcc18cc

**Reported** · notation

content/incompleteness/theories-computability/extensions-of-q-not-decidable.tex · line 53

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
$x$ codes a formula $!D(u)$, and $\Th{T}$ proves $!D(\num y)$.
~~~~

**Correction or proposal**

~~~~text
Require u to be the only free variable of !D(u).
~~~~

**Evidence**

~~~~text
Does not restrict !D(u) to having at most u free when defining R(x,y). (If !D(u) had extra free variables, !D(\num y) would not be a sentence.)
~~~~

**Scope**  
Review-time pull request reference other lines (#476)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 401 · ES-RES-018 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/theories-computability/extensions-of-q-not-decidable.tex#L53)

## OLP-53e8ab7ea33

**Reported** · notation

content/incompleteness/theories-computability/extensions-of-q-not-decidable.tex · line 75

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Let ``true arithmetic'' be the theory $\Setabs{!A}{ \Sat{\Nat}{!A}}$,
~~~~

**Correction or proposal**

~~~~text
Change $\Sat{\Nat}{!A}$ on L75 to $\Sat{N}{!A}$.
~~~~

**Evidence**

~~~~text
Passes the carrier set macro \Nat (\mathbb{N}) into \Sat{...}{!A} instead of the standard-structure letter N, conflicting with def:standard-model and the macro definition of \Sat. (open-logic-config.sty (L350-359, L1096) defines \Sat{M}{!A} as \Struct{M} \vDash !A = \applytofirst{\mathfrak}{M} \vDash !A; passing \Nat applies \mathfrak to \mathbb{N} and uses the set of natural numbers instead of the standard structure \Struct{N} (cf. representable-comp.tex L42 \Sat{N}{\Th{Q}}).)
~~~~

**Scope**  
Review-time pull request reference other lines (#476)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 402 · BN-SRC-237 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/theories-computability/extensions-of-q-not-decidable.tex#L75)

## OLP-4df0b934f10

**Reported** · notation

content/incompleteness/theories-computability/inseparability.tex · line 26

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{eqnarray*} S(\num n) & \lif & \Th{Q} \Proves !D_S(\num n) \\ & \lif & !D_S(\num n) \in C \end{eqnarray*} and \begin{eqnarray*} \lnot S(\num n) & \lif & \Th{Q} \Proves \lnot !D_S(\num n) \\ & \lif & !D_S(\num n) \in \Th{\bar Q} \\ & \lif & !D_S(\num n) \not\in C \end{eqnarray*} So $S(y)$ is equivalent to $R(\#(!D_S(\num u)),y)$.
~~~~

**Correction or proposal**

~~~~text
Change $S(\num n)$ and $\lnot S(\num n)$ on L36 and L41 to $S(n)$ and $\lnot S(n)$, and change $R(\#(!D_S(\num u)),y)$ on L45 to $R(\Gn{!D_S(u)},y)$.
~~~~

**Evidence**

~~~~text
Passes the numeral $\num n$ to the metalanguage relation $S$ in both eqnarray* displays, and on L45 writes $R(\#(!D_S(\num u)),y)$, applying \num to the free object-language variable $u$ and using raw \# instead of \Gn. (By L29 and L34, $R(x,y)$ requires $x$ to code the open formula $!D_S(u)$ with free variable $u$ (compare extensions-of-q-not-decidable.tex L71 $R(\Gn{!D_S(u)}, y)$); $\num u$ is ill-typed because $u$ is a variable rather than a natural number, and $S$ takes natural numbers $n$, not numerals $\num n$.)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L36)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 403 · BN-SRC-241, TR-CARRIED-BN-SRC-241 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/theories-computability/inseparability.tex#L26)

## OLP-dc1d1f218b3

**Reported** · notation

content/incompleteness/theories-computability/inseparability.tex · line 36

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
S(\num n) & \lif & \Th{Q} \Proves !D_S(\num n) \\
~~~~

**Correction or proposal**

~~~~text
Change $S(\num n)$ and $\lnot S(\num n)$ to $S(n)$ and $\lnot S(n)$, keeping $!D_S(\num n)$.
~~~~

**Evidence**

~~~~text
Spanish replaced $\num n$ with $n$ in $S(\num n)$ and $\lnot S(\num n)$ (and also inadvertently dropped $\num$ from $!D_S(\num n)$). ($S$ is a relation on natural numbers (taking $n$), whereas $!D_S$ is an object-language formula taking the numeral $\num n$.)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L36)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 404 · ES-FORM-07-30, TR-CARRIED-ES-FORM-07-30 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/theories-computability/inseparability.tex#L36)

## OLP-4896e65d594

**Reported** · notation

content/incompleteness/theories-computability/inseparability.tex · line 45

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
So $S(y)$ is equivalent to $R(\#(!D_S(\num u)),y)$.
~~~~

**Correction or proposal**

~~~~text
Replace $R(\#(!D_S(\num u)),y)$ with $R(\Gn{!D_S(u)}, y)$.
~~~~

**Evidence**

~~~~text
Spanish replaced $\#(!D_S(\num u))$ with $\Gn{!D_S(u)}$ because $u$ is a free variable and OLP writes Gödel numbers with $\Gn{\dots}$. (In $!D_S(u)$, $u$ is a free object-language variable rather than a numeral $\num u$, and the OLP Gödel-number macro is $\Gn{\dots}$.)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L45)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 405 · ES-FORM-07-31, TR-CARRIED-ES-FORM-07-31 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/theories-computability/inseparability.tex#L45)

## OLP-3eeb6ecbd92

**Reported** · wording

content/incompleteness/theories-computability/interpretability.tex · line 32

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
In $\Th{ZFC}$ one can define the natural numbers, and via this interpretation, the axioms of $\Th{Q}$ are true.
~~~~

**Correction or proposal**

~~~~text
Change "are true" to "are provable in $\Th{ZFC}$".
~~~~

**Evidence**

~~~~text
Spanish changed "are true" to say the translations of the axioms of $\Th{Q}$ are provable in $\Th{ZFC}$. (The preceding theorem requires $\Th{T}$ to prove the interpretation of the axioms of $\Th{Q}$.)
~~~~

**Scope**  
Review-time pull request reference other lines (#476)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 406 · ES-FORM-07-32 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/theories-computability/interpretability.tex#L32)

## OLP-8064eef9081

**Reported** · mathematics

content/incompleteness/theories-computability/interpretability.tex · line 37

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
There is no decidable extension of $\Th{ZFC}$.
~~~~

**Correction or proposal**

~~~~text
Change 'There is no decidable extension of $\Th{ZFC}$.' on L37 to 'There is no consistent decidable extension of $\Th{ZFC}$.'
~~~~

**Evidence**

~~~~text
Omits the hypothesis 'consistent' in the first corollary, making the statement false because the inconsistent extension of $\Th{ZFC}$ is decidable. (The immediately preceding theorem (L24-25) states 'no consistent extension of $\Th{T}$ is decidable' and the next corollary (L41) includes 'consistent'; without consistency, the inconsistent theory containing all sentences is a trivially decidable extension of $\Th{ZFC}$.)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L37)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 407 · BN-SRC-242, EFR-138, FR-B-078 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/theories-computability/interpretability.tex#L37)

## OLP-bc5cd5a4c04

**Reported** · mathematics

content/incompleteness/theories-computability/q-is-ce.tex · line 40

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Conversely, if $\Th{Q} \Proves \lexists[s][!A_T(\num x, \num x, s)]$,
~~~~

**Correction or proposal**

~~~~text
State explicitly that all axioms of Q are true in N so Q only proves true sentences.
~~~~

**Evidence**

~~~~text
Proof uses soundness of Q in the standard model ('must be true', 'Q proves a false formula') without explicitly stating that Q is true in the standard model. (The proof assumes Q cannot prove a false sentence without mentioning soundness of Q in N.)
~~~~

**Scope**  
Review-time pull request reference other lines (#476)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 408 · ES-RES-020, TR-CARRIED-ES-RES-020 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/theories-computability/q-is-ce.tex#L40)

## OLP-7a18c22ba70

**Reported** · notation

content/incompleteness/theories-computability/q-is-ce.tex · line 47

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
In short, we have that for every $x$, $x$ is in $K$ if and only if $\Th{Q}$ proves $\lexists[s][T(\num x,\num x,s)]$. So the function $f$ which takes $x$ to (a code for) the sentence $\lexists[s][T(\num x, \num x, s)]$ is a reduction of $K$ to $\Th{Q}$.
~~~~

**Correction or proposal**

~~~~text
Replace both occurrences of $\lexists[s][T(\num x,\num x,s)]$ on L49 and L50-51 with $\lexists[s][!A_T(\num x,\num x,s)]$.
~~~~

**Evidence**

~~~~text
Uses the metalanguage predicate $T$ instead of the object-language representing formula $!A_T$ inside both occurrences of the arithmetic sentence $\lexists[s][T(\num x,\num x,s)]$. ($T(e,x,s)$ is Kleene's primitive recursive meta-predicate, not a symbol of the language of arithmetic; L32-44 and the next section (oconsis-ext-of-q-undec.tex L41-43) correctly write $\lexists[s][!A_T(\num x,\num x,s)]$.)
~~~~

**Scope**  
Review-time pull request reference yes (#476 L46)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 409 · BN-SRC-235, ES-RES-021, TR-CARRIED-BN-SRC-235 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/theories-computability/q-is-ce.tex#L47)

## OLP-0ff134d0d1d

**Reported** · wording

content/incompleteness/theories-computability/theories-computability.tex · line 6

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{editorial} This chapter depends on material in the chapter on computability theory, but can be left out if that hasn't been covered. It's currently a basic conversion of Jeremy Avigad's notes, has not been revised, and is missing exercises. \end{editorial} \olchapter{inc}{tcp}{Theories and Computability}
~~~~

**Correction or proposal**

~~~~text
Move the \begin{editorial}...\end{editorial} block after \olchapter{inc}{tcp}{Theories and Computability}.
~~~~

**Evidence**

~~~~text
Editorial box is placed before \olchapter, so it prints stranded at the bottom of the preceding chapter. (Checked upstream a699128f L8-15: editorial block precedes \olchapter.)
~~~~

**Scope**  
No pull request matched in the review.

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 410 · VIS-EN-004 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/incompleteness/theories-computability/theories-computability.tex#L6)
