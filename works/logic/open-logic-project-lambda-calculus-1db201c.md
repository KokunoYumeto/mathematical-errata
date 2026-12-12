# Open Logic Project · Lambda calculus

Open Logic Project contributors

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

80 reported

## OLP-4613777df18

**Reported** · mathematics

content/lambda-calculus/church-rosser/beta-eta-reduction.tex · line 16

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{lem}\ollabel{lem:one-par} If $M \beredone M'$, then $M \beredpar M'$. \end{lem} \begin{proof} By induction on the !!{derivation} of $M \beredone M'$. If $M \bredone M'$ by $\eta$-conversion (i.e., \olref[syn][eta]{defn:beredone}), we use \olref[pbe]{thm:refl}. The other cases are as in \olref[b]{lem:one-par}. \end{proof}
~~~~

**Correction or proposal**

~~~~text
Define $M \beredone M'$ as $M \bredone M'$ or $M \eredone M'$, write $M \eredone M'$ in the $\eta$-case, apply both \olref[pbe]{thm:refl} and \olref[pbe]{defn:beredpar5}, and treat the compatibility cases by induction.
~~~~

**Evidence**

~~~~text
Uses $\beredone$ without ever defining it in syntax/eta.tex, writes $\bredone$ ($\beta$-contraction) for $\eta$-conversion, cites only \olref[pbe]{thm:refl} without \olref[pbe]{defn:beredpar5}, and inherits the missing compatibility cases of lem:one-par. (syntax/eta.tex defines $\eredone$ (mislabeled defn:beredone) and $\bered$ but never defines $\beredone$; line 21 writes $\bredone$ for $\eta$-conversion; and thm:refl gives $N \beredpar N$, requiring defn:beredpar5 to get $\lambd[x][Nx] \beredpar N$.)
~~~~

**Scope**  
Review-time pull request reference yes (#484 L15)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 460 · BN-SRC-300, TR-CARRIED-BN-SRC-300 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/church-rosser/beta-eta-reduction.tex#L16)

## OLP-2fa1091d5d9

**Reported** · notation

content/lambda-calculus/church-rosser/beta-eta-reduction.tex · line 20

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
By induction on the !!{derivation} of $M \beredone M'$. If $M \bredone M'$ by $\eta$-conversion (i.e., \olref[syn][eta]{defn:beredone}), we use \olref[pbe]{thm:refl}. The other cases are as in \olref[b]{lem:one-par}.
~~~~

**Correction or proposal**

~~~~text
Replace '$M \bredone M'$' with '$M \beredone M'$' and cite both \olref[pbe]{thm:refl} and \olref[pbe]{defn:beredpar5}.
~~~~

**Evidence**

~~~~text
Spanish expanded the $\eta$-contraction case and replaced $M \bredone M'$ because EN writes \bredone instead of \beredone and omits citing \olref[pbe]{defn:beredpar5} alongside reflexivity. ($\eta$-conversion belongs to $\beredone$ (not $\bredone$), and reflexivity gives $N \beredpar N$, after which \olref[pbe]{defn:beredpar5} yields $\lambd[x][Nx] \beredpar N$.)
~~~~

**Scope**  
Review-time pull request reference yes (#484 L21)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 461 · ES-FORM-08-30, TR-CARRIED-ES-FORM-08-30 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/church-rosser/beta-eta-reduction.tex#L20)

## OLP-c1b09c5ec99

**Reported** · mathematics

content/lambda-calculus/church-rosser/beta-eta-reduction.tex · line 31

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Induction on the !!{derivation} of $M \beredpar M'$. If the last rule is \olref[pbe]{defn:beredpar5}, then $M$ is $\lambd[x][Nx]$ and $M'$ is $N'$
~~~~

**Correction or proposal**

~~~~text
Add 'The first four cases are as in \olref[b]{lem:par-red}.' before treating \olref[pbe]{defn:beredpar5}.
~~~~

**Evidence**

~~~~text
Announces induction on the 5-rule derivation of $M \beredpar M'$ but gives only the fifth rule case without mentioning rules 1-4. (defn:beredpar has five inductive rules; unlike line 23 and parallel-beta-eta-reduction.tex lines 68 and 85, lem:par-red completely omits any statement covering rules 1-4.)
~~~~

**Scope**  
Review-time pull request reference other lines (#484)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 462 · BN-SRC-302, TR-CARRIED-BN-SRC-302 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/church-rosser/beta-eta-reduction.tex#L31)

## OLP-b6d9fce83db

**Reported** · notation

content/lambda-calculus/church-rosser/beta-eta-reduction.tex · line 35

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
where $x \notin FV(N)$ and $N \beredpar N'$.
~~~~

**Correction or proposal**

~~~~text
Replace $x \notin FV(N)$ at line 36 with $x \notin \FV{N}$.
~~~~

**Evidence**

~~~~text
Writes raw math-italic $FV(N)$ instead of the defined OLP macro $\FV{N}$. (open-logic-config.sty defines \FV{m} as \mathrm{FV}(#1) and syntax/free-variables.tex introduces $\FV{P}$; raw $FV(N)$ renders italic $FV(N)$ and bypasses the configurable macro.)
~~~~

**Scope**  
Review-time pull request reference other lines (#484)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 463 · BN-SRC-301, TR-CARRIED-BN-SRC-301 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/church-rosser/beta-eta-reduction.tex#L35)

## OLP-4a78fb60e9f

**Reported** · mathematics

content/lambda-calculus/church-rosser/beta-reduction.tex · line 12

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{proof} If $M \bredone M'$, then $M$ is $(\lambd[x][N])Q$, $M'$ is $\Subst{N}{Q}{x}$, for some $x$, $N$, and~$Q$. Since $N \bredpar N$ and $Q \bredpar Q$ by \olref[pb]{thm:refl}, we immediately have $(\lambd[x][N])Q \bredpar \Subst{N}{Q}{x}$ by \olref[pb]{defn:bredpar}\olref[pb]{defn:bredpar4}. \end{proof}
~~~~

**Correction or proposal**

~~~~text
Prove by induction on the derivation of $M \bredone M'$, adding the compatibility cases via \olref[pb]{defn:bredpar2}, \olref[pb]{thm:refl}, and \olref[pb]{defn:bredpar3}.
~~~~

**Evidence**

~~~~text
Spanish rewrote the proof of \olref{lem:one-par} by induction on the derivation of $M \bredone M'$ because the English proof treats only root $\beta$-contraction and omits the abstraction and application compatibility cases. (A one-step $\beta$-reduction $M \bredone M'$ may contract a redex inside a subterm, so $M$ need not itself be a redex $(\lambd[x][N])Q$.)
~~~~

**Scope**  
Review-time pull request reference yes (#484 L16)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 464 · ES-FORM-08-31, TR-CARRIED-ES-FORM-08-31 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/church-rosser/beta-reduction.tex#L12)

## OLP-1eb6b3b3394

**Reported** · mathematics

content/lambda-calculus/church-rosser/beta-reduction.tex · line 16

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If $M \bredone M'$, then $M$ is $(\lambd[x][N])Q$, $M'$ is $\Subst{N}{Q}{x}$, for some $x$, $N$, and~$Q$.
~~~~

**Correction or proposal**

~~~~text
Prove by induction on the derivation of $M \bredone M'$ (treating root contraction plus compatibility under $\lambda$, left application, and right application via defn:bredpar2, defn:bredpar3, and thm:refl).
~~~~

**Evidence**

~~~~text
Falsely assumes every one-step $\beta$-contraction $M \bredone M'$ is a root redex contraction, ignoring the three compatibility cases under abstraction and application. (By syntax/beta.tex defn:betacontr, $\bredone$ is compatible, so $\lambd[z][(\lambd[x][x])y] \bredone \lambd[z][y]$ holds while $M$ is a $\lambda$-abstraction, not of the form $(\lambd[x][N])Q$.)
~~~~

**Scope**  
Review-time pull request reference yes (#484 L16)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 465 · BN-SRC-295, TR-CARRIED-BN-SRC-295 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/church-rosser/beta-reduction.tex#L16)

## OLP-311346762de

**Reported** · notation

content/lambda-calculus/church-rosser/beta-reduction.tex · line 41

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
$M$ is $(\lambd[x][N])Q$ and $M'$ is $\Subst{N'}{Q'}{x}$ for some $x$, $N$, $M'$, $Q$, $Q'$, where $N \bredpar N'$ and $Q \bredpar Q'$.
~~~~

**Correction or proposal**

~~~~text
Replace $M'$ with $N'$ in the witness list at line 43: 'for some $x$, $N$, $N'$, $Q$, $Q'$'.
~~~~

**Evidence**

~~~~text
Lists $M'$ instead of $N'$ in the existential witness list 'for some $x$, $N$, $M'$, $Q$, $Q'$'. ($M'$ is already the target term on the LHS, while $N'$ is used immediately in $\Subst{N'}{Q'}{x}$ and $N \bredpar N'$ without being introduced.)
~~~~

**Scope**  
Review-time pull request reference yes (#484 L43)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 466 · BN-SRC-296, ES-FORM-08-32, TR-CARRIED-BN-SRC-296 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/church-rosser/beta-reduction.tex#L41)

## OLP-cf8aca3921d

**Reported** · mathematics

content/lambda-calculus/church-rosser/beta-reduction.tex · line 58

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Suppose $M \bred M'$, i.e., $M \ident M_1 \bredone \dots \bredone M_k \ident M'$. By \olref{lem:one-par}, $M \ident M_1 \bredpar \dots \bredpar M_k \ident M'$. Since $\xred$ contains $\bredpar$ and is transitive, $M \xred M'$.
~~~~

**Correction or proposal**

~~~~text
Note explicitly that for zero contraction steps ($M \ident M'$), $M \bredpar M$ by \olref[pb]{thm:refl}, whence $M \xred M$ because $\bredpar \subseteq \xred$.
~~~~

**Evidence**

~~~~text
Unmarked Bengali addition handled the zero-step reflexive case ($k = 1$, $M \ident M'$), where lem:one-par is applied zero times and transitivity of $\xred$ alone does not yield $M \xred M$ without \olref[pb]{thm:refl}. ($\bred$ is reflexive-transitive (syntax/beta.tex), whereas $\xred$ is defined only as the smallest transitive relation containing $\bredpar$; when $k=1$, $M \xred M$ requires $M \bredpar M$ from thm:refl.)
~~~~

**Scope**  
Review-time pull request reference other lines (#484)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 467 · unmarked-beta-reduction-1, TR-CARRIED-unmarked-beta-reduction-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/church-rosser/beta-reduction.tex#L58)

## OLP-39cafb801e5

**Reported** · notation

content/lambda-calculus/church-rosser/definitions-and-properties.tex · line 80

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Now we have $N_{m,0} \xredone \dots \xredone N_{m,n}$ and $N_{0,n} \xredone \dots \xredone N_{m,n}$. Note $N_{m,0}$ is $P$ and $N_{0,n}$ is $Q$. By definition of $\xred$ the theorem follows.
~~~~

**Correction or proposal**

~~~~text
Start with 'Suppose $M \xred P$ and $M \xred Q$, i.e., $M \xredone P_1 \dots \xredone P_m = P$ and $M \xredone Q_1 \dots \xredone Q_n = Q$', or write 'Note $N_{m,0}$ is $P_m$ and $N_{0,n}$ is $Q_n$'.
~~~~

**Evidence**

~~~~text
Refers to unbound variables $P$ and $Q$ in 'Note $N_{m,0}$ is $P$ and $N_{0,n}$ is $Q$', even though neither thm:str nor the start of the proof introduced $P$ or $Q$ (only $P_m$ and $Q_n$); the Bengali note had retracted the claim, but 'Note' asserts identity with previously named variables rather than introducing them. (Lines 51-80 never mention $P$ or $Q$ (only $P_1, \dots, P_m$ and $Q_1, \dots, Q_n$ with $N_{m,0} = P_m, N_{0,n} = Q_n$), so 'Note $N_{m,0}$ is $P$ and $N_{0,n}$ is $Q$' uses unbound variables.)
~~~~

**Scope**  
No pull request matched in the review.

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 468 · BN-SRC-292 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/church-rosser/definitions-and-properties.tex#L80)

## OLP-33af047c3bd

**Reported** · mathematics

content/lambda-calculus/church-rosser/parallel-beta-eta-reduction.tex · line 22

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item \ollabel{defn:beredpar2} If $N \xrightarrow{\beta} N'$ then $\lambd[x][N] \beredpar \lambd[x][N']$.
~~~~

**Correction or proposal**

~~~~text
Replace $N \xrightarrow{\beta} N'$ at line 22 with $N \beredpar N'$.
~~~~

**Evidence**

~~~~text
Uses $N \xrightarrow{\beta} N'$ instead of $N \beredpar N'$ as the inductive premise of the abstraction rule in defn:beredpar. (With $N \xrightarrow{\beta} N'$, abstraction is not closed under parallel $\beta\eta$-reduction (even $\eta$-steps or reflexivity under $\lambda$ fail), contradicting thm:refl, lem:comp, and lem:cont.)
~~~~

**Scope**  
Review-time pull request reference yes (#484 L22)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 469 · BN-SRC-297, ES-FORM-08-33, TR-CARRIED-BN-SRC-297 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/church-rosser/parallel-beta-eta-reduction.tex#L22)

## OLP-e11496221d6

**Reported** · notation

content/lambda-calculus/church-rosser/parallel-beta-eta-reduction.tex · line 28

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item \ollabel{defn:beredpar5} If $N \beredpar N'$ then $\lambd[x][Nx] \beredpar N'$, provided $x \notin FV(N)$.
~~~~

**Correction or proposal**

~~~~text
Replace all four occurrences of $FV(N)$ with $\FV{N}$.
~~~~

**Evidence**

~~~~text
Writes raw math-italic $FV(N)$ four times (lines 29, 56, 71, 87) instead of the defined OLP macro $\FV{N}$. (open-logic-config.sty defines \FV{m} as \mathrm{FV}(#1); raw $FV(N)$ typesets italic $FV(N)$ instead of upright $\mathrm{FV}(N)$ and breaks macro configurability.)
~~~~

**Scope**  
Review-time pull request reference other lines (#484)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 470 · BN-SRC-298, TR-CARRIED-BN-SRC-298 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/church-rosser/parallel-beta-eta-reduction.tex#L28)

## OLP-f6b24d6e814

**Reported** · mathematics

content/lambda-calculus/church-rosser/parallel-beta-eta-reduction.tex · line 39

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{defn}[$\beta\eta$-complete development]\ollabel{defn:becd} The \emph{$\beta\eta$-complete development}~$\becd{M}$ of~$M$ is defined as follows: \begin{align} \becd{x} &= x \ollabel{defn:becd1} \\ \becd{(\lambd[x][N])} &= \lambd[x][\becd{N}] \ollabel{defn:becd2}\\ \becd{(PQ)} &= \becd{P}\becd{Q} && \text{if $P$ is not a $\lambd$-abstract} \ollabel{defn:becd3} \\ \becd{((\lambd[x][N])Q)} &= \Subst{\becd{N}}{\becd{Q}}{x} \ollabel{defn:becd4} \\ \becd{(\lambd[x][Nx])} &= \becd{N} \ollabel{defn:becd5} & \text{if $x \notin FV(N)$} \end{align} \end{defn}
~~~~

**Correction or proposal**

~~~~text
Restrict clause (2) of defn:becd to abstractions not of the form $\lambd[x][Px]$ with $x \notin \FV{P}$, and prove lem:cont by strong induction on term size handling the abstraction/$\eta$ and application/$\eta$ overlaps.
~~~~

**Evidence**

~~~~text
Clauses (2) and (5) of defn:becd overlap with conflicting values on $\eta$-redices, and lem:cont falsely claims cases 1-4 follow \olref[pb]{lem:cont}, breaking in Case 2 (abstraction of an $\eta$-redex) and Case 3 (application whose left side $\eta$-contracts). (On $M = \lambd[x][yx]$, clause (2) gives $\lambd[x][yx]$ while clause (5) gives $y$; in lem:cont Case 3 on $M = (\lambd[x][yx])z \beredpar yz = M'$ via rule 5 on $P = \lambd[x][yx]$, $P' = y$ is not a $\lambda$-abstraction, breaking pb's Case 3(a).)
~~~~

**Scope**  
Review-time pull request reference yes (#484 L50)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 471 · BN-SRC-299, TR-CARRIED-BN-SRC-299 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/church-rosser/parallel-beta-eta-reduction.tex#L39)

## OLP-cb5ca0ab322

**Reported** · mathematics

content/lambda-calculus/church-rosser/parallel-beta-eta-reduction.tex · line 50

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\becd{(\lambd[x][N])} &= \lambd[x][\becd{N}] \ollabel{defn:becd2}\\
~~~~

**Correction or proposal**

~~~~text
Add '&& \text{if $\lambd[x][N]$ is not an $\eta$-redex}' to clause \olref{defn:becd2}.
~~~~

**Evidence**

~~~~text
Spanish added 'if $\lambd[x][N]$ is not an $\eta$-redex' to clause \olref{defn:becd2} because without it, \olref{defn:becd2} and \olref{defn:becd5} assign conflicting values to every $\eta$-redex. (For $M = \lambd[x][yx]$ ($x \neq y$), \olref{defn:becd2} yields $\lambd[x][yx]$ while \olref{defn:becd5} yields $y$, making $\becd{M}$ ill-defined.)
~~~~

**Scope**  
Review-time pull request reference yes (#484 L50)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 472 · ES-FORM-08-34, TR-CARRIED-ES-FORM-08-34 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/church-rosser/parallel-beta-eta-reduction.tex#L50)

## OLP-df03623f2df

**Reported** · notation

content/lambda-calculus/church-rosser/parallel-beta-eta-reduction.tex · line 69

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If the last rule is \olref{defn:beredpar5}, then $M$ is $\lambd[x][Nx]$, $M'$ is $N'$ for some $x$ and~$N'$ where $x \notin FV(N)$, and $N \beredpar N'$.
~~~~

**Correction or proposal**

~~~~text
Write 'for some $x$, $N$, and~$N'$' (matching line 87 right below).
~~~~

**Evidence**

~~~~text
Omits $N$ from the witness list 'for some $x$ and~$N'$' at line 70. ($N$ appears three times in lines 70-71 ($\lambd[x][Nx]$, $FV(N)$, $N \beredpar N'$) yet is missing from 'for some $x$ and~$N'$'.)
~~~~

**Scope**  
Review-time pull request reference yes (#484 L70)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 473 · BN-SRC-303, TR-CARRIED-BN-SRC-303 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/church-rosser/parallel-beta-eta-reduction.tex#L69)

## OLP-cc73d3c1e0b

**Reported** · mathematics

content/lambda-calculus/church-rosser/parallel-beta-eta-reduction.tex · line 82

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{proof} By induction on the !!{derivation} of $M \beredpar M'$. The first four cases are like those in \olref[pb]{lem:cont}. If the last rule is \olref{defn:beredpar5}, then $M$ is $\lambd[x][Nx]$ and $M'$ is $N'$ for some $x$, $N$, $N'$ where $x \notin FV(N)$ and $N \beredpar N'$. We want to show that $N' \beredpar \becd{(\lambd[x][Nx])}$, i.e., $N' \beredpar \becd{N}$, which is immediate by induction hypothesis. \end{proof}
~~~~

**Correction or proposal**

~~~~text
Use strong induction on the size of $M$ and explicitly handle the $\eta$-redex overlaps in the abstraction case ($M = \lambd[x][Px]$) and application case ($M = (\lambd[x][Rx])Q$).
~~~~

**Evidence**

~~~~text
Spanish replaced the proof of \olref{lem:cont} with strong induction on term size because claiming the first four cases work like \olref[pb]{lem:cont} fails when $\eta$-redices overlap with rules \olref{defn:beredpar2} and \olref{defn:beredpar3}. (For $M = (\lambd[x][yx])Q$ ($x \neq y$), $P = \lambd[x][yx]$ reduces by \olref{defn:beredpar5} to $P' = y$, falsifying the assumption in \olref[pb]{lem:cont} case 3(a) that $P'$ must remain an abstraction $\lambd[x][N']$.)
~~~~

**Scope**  
Review-time pull request reference yes (#484 L83)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 474 · ES-FORM-08-36, TR-CARRIED-ES-FORM-08-36 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/church-rosser/parallel-beta-eta-reduction.tex#L82)

## OLP-f765d68aca0

**Reported** · mathematics

content/lambda-calculus/church-rosser/parallel-beta-reduction.tex · line 20

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item \ollabel{defn:bredpar2} If $N \xrightarrow{\beta} N'$ then $\lambd[x][N] \bredpar \lambd[x][N']$.
~~~~

**Correction or proposal**

~~~~text
Replace $N \xrightarrow{\beta} N'$ at line 20 with $N \bredpar N'$.
~~~~

**Evidence**

~~~~text
Uses $N \xrightarrow{\beta} N'$ instead of $N \bredpar N'$ as the inductive premise of the abstraction rule in defn:bredpar. (With $N \xrightarrow{\beta} N'$, abstraction is not closed under parallel $\beta$-reduction, contradicting thm:refl, lem:comp (lines 85, 90), and lem:cont (lines 115, 118).)
~~~~

**Scope**  
Review-time pull request reference yes (#484 L20)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 475 · BN-SRC-293, ES-FORM-08-37 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/church-rosser/parallel-beta-reduction.tex#L20)

## OLP-6f93460a61d

**Reported** · notation

content/lambda-calculus/church-rosser/parallel-beta-reduction.tex · line 85

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
We want to prove that $\Subst{(\lambd[x][N])}{R}{y} \bredpar \Subst{(\lambd[x][N'])}{R'}{y}$, i.e., $\lambd[x][\Subst{N}{R}{y}] \bredpar \lambd[x][\Subst{N'}{R}{y}]$.
~~~~

**Correction or proposal**

~~~~text
Replace $\lambd[x][\Subst{N'}{R}{y}]$ with $\lambd[x][\Subst{N'}{R'}{y}]$ at line 89.
~~~~

**Evidence**

~~~~text
Drops the prime on $R'$ after 'i.e.', writing $\Subst{N'}{R}{y}$ instead of $\Subst{N'}{R'}{y}$ at line 89. (The immediately preceding term is $\Subst{(\lambd[x][N'])}{R'}{y}$ and the induction hypothesis on $N \bredpar N'$ and $R \bredpar R'$ yields $\Subst{N}{R}{y} \bredpar \Subst{N'}{R'}{y}$.)
~~~~

**Scope**  
Review-time pull request reference yes (#484 L89)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 476 · BN-SRC-294, ES-FORM-08-38 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/church-rosser/parallel-beta-reduction.tex#L85)

## OLP-6958a6ed834

**Reported** · mathematics

content/lambda-calculus/introduction/basic-pr-lambda.tex · line 17

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
$\Zero$ is just $\lambd[x][\lambd[y][y]]$.
~~~~

**Correction or proposal**

~~~~text
Replace $\lambd[x][\lambd[y][y]]$ with $\lambd[u][\lambd[x][\lambd[y][y]]]$.
~~~~

**Evidence**

~~~~text
Gives the Church numeral $\num{0}$ ($\lambd[x][\lambd[y][y]]$) instead of the unary constant-zero function $\lambd[u][\lambd[x][\lambd[y][y]]]$ for $\Zero$. ($\Zero$ is a 1-ary function, so $\Zero(\num{n})$ must reduce to $\num{0} \equiv \lambd[x][\lambd[y][y]]$, whereas $(\lambd[x][\lambd[y][y]])\num{n} \redone \lambd[y][y] \neq \num{0}$.)
~~~~

**Scope**  
Review-time pull request reference yes (#484 L17)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 477 · ES-FORM-09-01 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/introduction/basic-pr-lambda.tex#L17)

## OLP-5195c893639

**Reported** · mathematics

content/lambda-calculus/introduction/composition.tex · line 16

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Suppose $f$ is defined by composition from $h$, $g_0,$ \dots,~$g_{k-1}$. Assuming $h$, $g_0$, \dots,~$g_{k-1}$ are !!{lambda defined} by $H$, $G_0$, \dots,~$G_{k-1}$, respectively, we need to find a term~$F$ that !!{lambda define}s~$f$. But we can simply define~$F$ by \[ F(x_0, \dots, x_{l-1}) = H(G_0(x_0, \dots, x_{l-1}), \dots, G_{k-1}(x_0, \dots, x_{l-1})). \]
~~~~

**Correction or proposal**

~~~~text
Restrict the direct construction to total inner functions, or enforce evaluation of undefined inner arguments.
~~~~

**Evidence**

~~~~text
Claims direct substitution $H(G_0(\vec{x}), \dots, G_{k-1}(\vec{x}))$ lambda-defines the composition of arbitrary (partial) lambda-definable functions without requiring the inner functions to be total. (If $H = \lambd[u][\num{0}]$ and $G_0(\num{0})$ has no normal form, then $H(G_0(\num{0})) \redone \num{0}$ has a normal form even though $h(g_0(0))$ is undefined.)
~~~~

**Scope**  
Review-time pull request reference yes (#484 L16)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 479 · ES-FORM-09-02, TR-CARRIED-ES-FORM-09-02 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/introduction/composition.tex#L16)

## OLP-47480309564

**Reported** · mathematics

content/lambda-calculus/introduction/composition.tex · line 9

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{lem} The !!{lambda definable} functions are closed under composition. \end{lem} \begin{proof} Suppose $f$ is defined by composition from $h$, $g_0,$ \dots,~$g_{k-1}$. Assuming $h$, $g_0$, \dots,~$g_{k-1}$ are !!{lambda defined} by $H$, $G_0$, \dots,~$G_{k-1}$, respectively, we need to find a term~$F$ that !!{lambda define}s~$f$. But we can simply define~$F$ by \[ F(x_0, \dots, x_{l-1}) = H(G_0(x_0, \dots, x_{l-1}), \dots, G_{k-1}(x_0, \dots, x_{l-1})). \] In other words, the language of the lambda calculus is well suited to represent composition. \end{proof}
~~~~

**Correction or proposal**

~~~~text
Restrict this direct proof to total functions (sufficient for primitive recursive functions), or force evaluation of all inner arguments / obtain general partial closure via Kleene's normal form.
~~~~

**Evidence**

~~~~text
Unmarked Bengali rewrite flagged that the naive composition term $F(\vec x) = H(G_0(\vec x), \dots, G_{k-1}(\vec x))$ fails for partial functions when $H$ ignores a diverging inner argument $G_i(\vec x)$. (By lambda-definability.tex, undefinedness requires no normal form; let $h(y)=0$ ($H=\lambd[y][\num{0}]$) and $g_0$ everywhere undefined ($G_0=\lambd[x][\Omega]$): $h(g_0(n))$ is undefined, yet $F(\num{n}) = (\lambd[y][\num{0}])(G_0\,\num{n}) \bred \num{0}$ has normal form $\num{0}$.)
~~~~

**Scope**  
Review-time pull request reference yes (#484 L16)

**Attribution**  
bn, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 478 · unmarked-composition-1, F8-EN-FIDELITY-RP-006, TR-CARRIED-unmarked-composition-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/introduction/composition.tex#L9)

## OLP-a1e7a9227a1

**Reported** · mathematics

content/lambda-calculus/introduction/computable-lambda.tex · line 23

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
To show that every primitive recursive function is !!{lambda defined} by a lambda term, it suffices to show that the initial functions are !!{lambda definable}, and that the partial functions that are !!{lambda definable} are closed under composition, primitive recursion, and unbounded search.
~~~~

**Correction or proposal**

~~~~text
For primitive recursive functions, require only initial functions and closure of total lambda-definable functions under composition and primitive recursion; then apply Kleene's normal form directly to define all partial computable functions.
~~~~

**Evidence**

~~~~text
Unmarked Bengali rewrite replaced the proof because the English proof wrongly states that showing primitive recursive functions are lambda-definable needs closure of partial functions under composition, primitive recursion, and unbounded search, and depends on the broken partial-composition proof in composition.tex. (Primitive recursive functions are total and do not require unbounded search; moreover naive partial composition in composition.tex fails on $h(g_0(x))$ with $H=\lambd[y][\num{0}], G_0=\lambd[x][\Omega]$, whereas Kleene's normal form needs only total primitive recursive $T, U$ plus one search loop.)
~~~~

**Scope**  
Review-time pull request reference yes (#484 L22)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 480 · unmarked-computable-lambda-1, TR-CARRIED-unmarked-computable-lambda-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/introduction/computable-lambda.tex#L23)

## OLP-841a3b9ba06

**Reported** · notation

content/lambda-calculus/introduction/currying.tex · line 63

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\bredone {} &\Subst{\Subst{P}{M_1}{x_1}\ldots}{M_n}{x_n}
~~~~

**Correction or proposal**

~~~~text
Replace P with N in \Subst{\Subst{P}{M_1}{x_1}\ldots}{M_n}{x_n}.
~~~~

**Evidence**

~~~~text
The final line of the curried n-argument beta-reduction substitutes into an undefined symbol P instead of the abstraction body N used throughout the paragraph and preceding lines of the display. (Lines 52-60 define the abstraction with body N and never introduce P; repeated beta-contraction of (\lambd[x_1][...\lambd[x_n][N]]) M_1 ... M_n yields \Subst{\Subst{N}{M_1}{x_1}\ldots}{M_n}{x_n}.)
~~~~

**Scope**  
Review-time pull request reference yes (#484 L63)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 481 · BN-SRC-267, ES-FORM-09-03, TR-CARRIED-BN-SRC-267 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/introduction/currying.tex#L63)

## OLP-56e4017e58a

**Reported** · mathematics

content/lambda-calculus/introduction/fixed-point-combinator.tex · line 21

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
using our notational conventions; in other words, $l$ is the term $\lambd[x][g(xx)]$. Let $k$ be the term $ll$. Then we have \begin{align*} k & = (\lambd[x][g(xx)])(\lambd[x][g(xx)]) \\ & \red  g((\lambd[x][g(xx)])(\lambd[x][g(xx)])) \\
~~~~

**Correction or proposal**

~~~~text
Before defining $l$, choose $x$ with $x\notin\operatorname{FV}(g)$.
~~~~

**Evidence**

~~~~text
The fixed-point construction binds $x$ inside the supplied term $g$ without choosing $x$ fresh. Its displayed beta contraction leaves $g$ unchanged even when that binding captures a free occurrence.
~~~~

**Scope**  
Review-time pull request reference yes (#484 L13)

**Attribution**  
ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 482 · F9-EN-LAMBDA-FIXED-POINT-FRESHNESS, TR-CARRIED-F9-EN-LAMBDA-FIXED-POINT-FRESHNESS · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/introduction/fixed-point-combinator.tex#L21)

## OLP-dee23a024c9

**Reported** · wording

content/lambda-calculus/introduction/lambda-definability.tex · line 18

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{defn} For each natural number~$n$, define the \emph{Church numeral} $\num{n}$ to be the lambda term $\lambd[x][\lambd[y][(x(x(x(\dots x(y)))))]]$, where there are $n$ $x$'s in all. \end{defn}
~~~~

**Correction or proposal**

~~~~text
Specify that the body contains \(n\) occurrences of \(x\), leaving the displayed Church numeral unchanged.
~~~~

**Evidence**

~~~~text
The expression includes the binder occurrence of \(x\) as well as its repeated body occurrences. “In all” does not isolate the intended body count.
~~~~

**Scope**  
Review-time pull request reference yes (#484 L21)

**Attribution**  
ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 483 · F8-EN-FIDELITY-RP-004 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/introduction/lambda-definability.tex#L18)

## OLP-5a198f1cb96

**Reported** · notation

content/lambda-calculus/introduction/lambda-definability.tex · line 30

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Let $f(x_0, \dots, x_{k-1})$ be an $n$-ary partial function from $\Nat$ to $\Nat$.
~~~~

**Correction or proposal**

~~~~text
Change $n$-ary to $k$-ary.
~~~~

**Evidence**

~~~~text
Calls f(x_0, ..., x_{k-1}) an n-ary partial function even though its arguments and numeral inputs n_0, ..., n_{k-1} are indexed from 0 to k-1 (arity k). (The list x_0, ..., x_{k-1} has k variables and the subsequent display applies F to k numerals \num{n_0}, ..., \num{n_{k-1}}, so the arity is k, not n.)
~~~~

**Scope**  
Review-time pull request reference yes (#484 L30)

**Attribution**  
bn, es, ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 484 · BN-SRC-268, ES-FORM-09-04, F8-EN-FIDELITY-RP-005 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/introduction/lambda-definability.tex#L30)

## OLP-a3ffa06e15c

**Reported** · mathematics

content/lambda-calculus/introduction/minimization.tex · line 33

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Here are the details. Since $f$ is primitive recursive, it is !!{lambda defined} by some term $F$.
~~~~

**Correction or proposal**

~~~~text
Replace 'Since $f$ is primitive recursive' with 'Since $f$ is !!{lambda definable}' (and restrict the construction to total f or handle partial f without non-strict erasure by D).
~~~~

**Evidence**

~~~~text
The proof states 'Since f is primitive recursive' although the lemma only assumes f is lambda-definable; additionally, the selector-based proof fails for arbitrary partial lambda-definable f whose undefined value can discard an argument or normalize under D. (The lemma (lines 13-17) only assumes f is lambda-definable, never primitive recursive; moreover, if F(\num{m},\num{0}) = \lambd[a][\lambd[b][a\Omega]] (no normal form) while f(m,1)=0, then D(\num{0}, H(S(\num{0})), F(\num{m},\num{0})) = F(\num{m},\num{0})(K(H(\num{1})))\num{0} reduces to K(H(\num{1}))\Omega -> H(\num{1}) -> \num{1} instead of failing to normalize.)
~~~~

**Scope**  
Review-time pull request reference yes (#484 L33)

**Attribution**  
bn, es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 485 · BN-SRC-274, ES-FORM-09-05, F8-EN-FIDELITY-RP-007, TR-CARRIED-BN-SRC-274 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/introduction/minimization.tex#L33)

## OLP-d148ade0fc5

**Reported** · mathematics

content/lambda-calculus/introduction/minimization.tex · line 57

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
as required. Notice that if you substitute a numeral $\num{m}$ for~$x$ in the last line, the expression reduces to $\num{n}$ if $F(\num{m}, \num{n})$ reduces to $\num{0}$, and it reduces to $H(S(\num{n}))$ if $F(\num{m}, \num{n})$ reduces to any other numeral. To finish off the proof, let $G$ be $\lambd[x][H(\num 0)]$. Then $G$ !!{lambda define}s~$g$; in other words, for every~$m$, $G(\num m)$ reduces to~$\overline {g(m)}$, if $g(m)$ is defined, and has no normal form otherwise.
~~~~

**Correction or proposal**

~~~~text
Provide the full reduction/normalization argument for unsuccessful required search and the general partial-input case, with the exact fixed-point and successor terms bound. Retain the existing theorem statement; the additional proof belongs upstream until accepted.
~~~~

**Evidence**

~~~~text
The final no-normal-form assertion is not established by the preceding finite unfolding statements. The text supplies neither the strictness treatment for partial input nor a normalization argument proving that unsuccessful required search has no normal form.
~~~~

**Scope**  
Review-time pull request reference yes (#484 L56)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 486 · F8-EN-FIDELITY-RP-008, TR-CARRIED-F8-EN-FIDELITY-RP-008 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/introduction/minimization.tex#L57)

## OLP-c98d2e19ca2

**Reported** · mathematics

content/lambda-calculus/introduction/minimization.tex · line 62

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
To finish off the proof, let $G$ be $\lambd[x][H(\num 0)]$. Then $G$ !!{lambda define}s~$g$; in other words, for every~$m$, $G(\num m)$ reduces to~$\overline {g(m)}$, if $g(m)$ is defined, and has no normal form otherwise.
~~~~

**Correction or proposal**

~~~~text
Justify non-existence of a normal form when $g(m)$ is undefined (e.g., via head-reduction normalization for total $f$) and address the partial-$f$ case.
~~~~

**Evidence**

~~~~text
Asserts without proof that $G(\num m)$ has no normal form when $g(m)$ is undefined and does not address partial $f$. (Exhibiting one infinite reduction path does not by itself rule out another normalizing path, and if $f(m, n)$ is undefined before a zero, the partial-$f$ case is left unhandled.)
~~~~

**Scope**  
Review-time pull request reference yes (#484 L61)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 487 · ES-FORM-09-06, TR-CARRIED-ES-FORM-09-06 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/introduction/minimization.tex#L62)

## OLP-f3b3c0c5dda

**Reported** · notation

content/lambda-calculus/introduction/primitive-recursion.tex · line 11

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
As before, on the assumption that we already have terms $G$ and $H$ that !!{lambda define} functions $g$ and~$h$, respectively, we want a term $H$ that !!{lambda define}s the function~$f$ defined by \begin{align*} f(0, \vec z) & = g(\vec z) \\ f(x+1, \vec z) & = h(z, f(x,\vec z), \vec z). \end{align*} So, in general, given lambda terms $G'$ and~$H'$, it suffices to find a term~$F$ such that \begin{align*} F(\num{0}, \vec z) & \equiv G(\vec z) \\ F(\overline{n+1}, \vec z) & \equiv H(\num{n}, F(\num{n}, \vec z), \vec z) \end{align*} for every natural number~$n$; the fact that $G'$ and~$H'$ !!{lambda define} $g$ and~$h$ means that whenever we plug in numerals $\num{\vec m}$ for $\vec z$, $F(\num{n+1}, \num{\vec m})$ will normalize to the right answer.
~~~~

**Correction or proposal**

~~~~text
Use G' and H' consistently for the given definers in line 14 and lines 24-25, use F for the desired definer of f in line 15, and reserve G and H for the wrappers defined in lines 37-38.
~~~~

**Evidence**

~~~~text
Inconsistent term naming: line 14 calls the given definers of g, h G and H but lines 21 and 27 call them G' and H'; line 15 calls the desired definer of f H instead of F; and lines 24-25 use the yet-undefined curried wrappers G, H instead of G', H' (with wrong arity for H). (Line 15 reuses H for both the definer of h and the desired definer of f, and line 38 defines H(u,v) as a 2-argument wrapper while line 25 applies H to 3 arguments (\num{n}, F(\num{n},\vec z), \vec z).)
~~~~

**Scope**  
Review-time pull request reference yes (#484 L13)

**Attribution**  
bn, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 489 · BN-SRC-271, F8-EN-RP-018, TR-CARRIED-BN-SRC-271 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/introduction/primitive-recursion.tex#L11)

## OLP-58445d2a1e6

**Reported** · wording

content/lambda-calculus/introduction/primitive-recursion.tex · line 121

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
For the second clause, we have \begin{align*} F(\num{n+1}) & \red (\num{n+1}(T, \tuple{\num 0, G}))_1 \\ & \equiv (T(\num{n} (T, \tuple{\num 0, G})))_1 \\ & \equiv (T(\tuple{\num{n}, F(\num{n})}))_1 \\ & \equiv (\tuple{\num{n+1}, H(\num{n}, F(\num{n}))})_1 \\ & \equiv H(\num{n}, F(\num{n})). \end{align*} Here we have used the induction hypothesis on the second-to-last line. For the first clause, we have
~~~~

**Correction or proposal**

~~~~text
Refer to the transition to the third line.
~~~~

**Evidence**

~~~~text
The induction hypothesis replaces the iterated pair in the transition from the second displayed line to the third; the prose points to the second-to-last line.
~~~~

**Scope**  
Review-time pull request reference yes (#484 L129)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 497 · F8-EN-RP-024, TR-CARRIED-F8-EN-RP-024 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/introduction/primitive-recursion.tex#L121)

## OLP-febc67f3a85

**Reported** · wording

content/lambda-calculus/introduction/primitive-recursion.tex · line 129

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Here we have used the induction hypothesis on the second-to-last line.
~~~~

**Correction or proposal**

~~~~text
Change 'second-to-last line' to 'third line'.
~~~~

**Evidence**

~~~~text
Says the induction hypothesis was used on the second-to-last line (line 4 of the 5-line derivation), whereas it is actually used on the third line. (In lines 123-127, line 3 replaces \num{n}(T, \tuple{\num 0, G}) by \tuple{\num{n}, F(\num{n})} (IH), whereas line 4 (second-to-last) evaluates T(\tuple{\num{n}, F(\num{n})}) using the property of T.)
~~~~

**Scope**  
Review-time pull request reference yes (#484 L129)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 498 · unmarked-primitive-recursion.tex-3, ES-FORM-09-10, TR-CARRIED-unmarked-primitive-recursion.tex-3 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/introduction/primitive-recursion.tex#L129)

## OLP-4e7a0723366

**Reported** · mathematics

content/lambda-calculus/introduction/primitive-recursion.tex · line 138

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
So we have shown $F(\num 0) \equiv G$ and, for every $n$, $F(\num {n+1}) \equiv H(\num n, F(\num{n}))$, which is exactly what we needed.
~~~~

**Correction or proposal**

~~~~text
Restrict the lemma to total functions, or handle undefined intermediate values so $F$ does not normalize when an earlier step diverges.
~~~~

**Evidence**

~~~~text
Concludes closure of all (partial) lambda-definable functions under primitive recursion without restricting $g, h$ to be total or addressing undefined intermediate values. (If $h(0, y, \vec z) = 0$ ignores $y$ while $g(\vec z)$ is undefined, $F(\num{1}, \num{\vec m})$ can normalize to $\num{0}$ even though $f(1, \vec m)$ is undefined.)
~~~~

**Scope**  
Review-time pull request reference yes (#484 L79)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 499 · ES-FORM-09-11, TR-CARRIED-ES-FORM-09-11 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/introduction/primitive-recursion.tex#L138)

## OLP-944c3d3589a

**Reported** · notation

content/lambda-calculus/introduction/primitive-recursion.tex · line 16

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{align*} f(0, \vec z) & = g(\vec z) \\ f(x+1, \vec z) & = h(z, f(x,\vec z), \vec z). \end{align*}
~~~~

**Correction or proposal**

~~~~text
Replace this first scalar argument by the recursion index \(x\).
~~~~

**Evidence**

~~~~text
The recursive step advances \(x\) but passes an otherwise undeclared scalar \(z\) as the first argument of \(h\); the auxiliary vector \(\vec z\) is already the final argument.
~~~~

**Scope**  
Review-time pull request reference yes (#484 L15)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 490 · F8-EN-RP-019, F8-EN-RP-022, TR-CARRIED-F8-EN-RP-019 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/introduction/primitive-recursion.tex#L16)

## OLP-0135434180d

**Reported** · notation

content/lambda-calculus/introduction/primitive-recursion.tex · line 19

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
f(x+1, \vec z) & = h(z, f(x,\vec z), \vec z).
~~~~

**Correction or proposal**

~~~~text
Change h(z, f(x,\vec z), \vec z) to h(x, f(x,\vec z), \vec z).
~~~~

**Evidence**

~~~~text
The first argument of h in the primitive recursion equation is unbound scalar z instead of the recursion variable x. (Scalar z is not a parameter of f(x+1, \vec z), and line 25 uses \num{n} (corresponding to x) as the first argument of H.)
~~~~

**Scope**  
Review-time pull request reference yes (#484 L19)

**Attribution**  
bn, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 491 · BN-SRC-272, F8-EN-RP-020, TR-CARRIED-BN-SRC-272 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/introduction/primitive-recursion.tex#L19)

## OLP-624c95b9481

**Reported** · mathematics

content/lambda-calculus/introduction/primitive-recursion.tex · line 23

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
But for this, it suffices to find a term~$F$ satisfying \begin{align*} F(\num 0) & \equiv G \\ F(\overline {n+1}) & \equiv H(\num{n},F(\num{n})) \intertext{for every natural number $n$,  where} G & = \lambd[\vec z][G'(\vec z)] \text{ and}\\ H(u,v) & = \lambd[\vec z][H'(u,v(u,\vec z),\vec z)]. \end{align*} In other words, with lambda trickery, we can avoid having to worry about the extra parameters $\vec z$---they just get absorbed in the lambda notation.
~~~~

**Correction or proposal**

~~~~text
Use \(v(\vec z)\) and explicitly identify the multivariate representative with \(F(u)(\vec z)\).
~~~~

**Evidence**

~~~~text
The previous value \(v=F(\num n)\) is already a function of the auxiliary vector. Applying \(v\) to \(u\) and that vector introduces an additional argument.
~~~~

**Scope**  
Review-time pull request reference yes (#484 L38)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 492 · F8-EN-RP-021, TR-CARRIED-F8-EN-RP-021 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/introduction/primitive-recursion.tex#L23)

## OLP-1c83e4d28fd

**Reported** · mathematics

content/lambda-calculus/introduction/primitive-recursion.tex · line 38

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
H(u,v) & = \lambd[\vec z][H'(u,v(u,\vec z),\vec z)].
~~~~

**Correction or proposal**

~~~~text
Change v(u,\vec z) to v(\vec z) so H(u,v) = \lambd[\vec z][H'(u, v(\vec z), \vec z)].
~~~~

**Evidence**

~~~~text
Applies v to (u, \vec z) even though v stands for F(\num{n}), which has already received the recursion index u = \num{n} and expects only \vec z. (With F(\overline{n+1}) \equiv H(\num{n}, F(\num{n})), substituting u=\num{n} and v=F(\num{n}) into v(u,\vec z) yields F(\num{n}, \num{n}, \vec z) instead of F(\num{n}, \vec z).)
~~~~

**Scope**  
Review-time pull request reference yes (#484 L38)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 493 · BN-SRC-273, ES-FORM-09-08, TR-CARRIED-BN-SRC-273 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/introduction/primitive-recursion.tex#L38)

## OLP-4da265acb3c

**Reported** · notation

content/lambda-calculus/introduction/primitive-recursion.tex · line 7

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
that we already have terms $G$ and $H$ that !!{lambda define} functions $g$ and~$h$, respectively, we want a term $H$ that !!{lambda define}s the function~$f$ defined by \begin{align*} f(0, \vec z) & = g(\vec z) \\ f(x+1, \vec z) & = h(z, f(x,\vec z), \vec z). \end{align*} So, in general, given lambda terms $G'$ and~$H'$, it suffices to find a term~$F$ such that \begin{align*} F(\num{0}, \vec z) & \equiv G(\vec z) \\ F(\overline{n+1}, \vec z) & \equiv H(\num{n}, F(\num{n}, \vec z), \vec z) \end{align*}
~~~~

**Correction or proposal**

~~~~text
Use $G', H'$ consistently for $g, h$ (on lines 14 and 24-25), write 'a term $F$' on line 15, and write $h(x, f(x, \vec z), \vec z)$ on line 19.
~~~~

**Evidence**

~~~~text
Writes 'a term $H$' instead of '$F$' for $f$, writes $h(z, \dots)$ instead of $h(x, \dots)$, and mixes unprimed $G, H$ with primed $G', H'$ between prose and equations. ($H$ clashes with the term for $h$, scalar $z$ is undefined (the recursion parameter is $x$ and $\vec z$ is a tuple), and lines 21 and 27 introduce $G', H'$ while lines 24-25 write $G, H$.)
~~~~

**Scope**  
Review-time pull request reference yes (#484 L13)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 488 · ES-FORM-09-07, TR-CARRIED-ES-FORM-09-07 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/introduction/primitive-recursion.tex#L7)

## OLP-412d5dda2ec

**Reported** · mathematics

content/lambda-calculus/introduction/primitive-recursion.tex · line 75

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The !!{lambda definable} functions are closed under primitive recursion.
~~~~

**Correction or proposal**

~~~~text
Restrict the construction to total lambda-definable functions (or note the partial-function subtlety separately).
~~~~

**Evidence**

~~~~text
In chapter introduction, lambda-definability was defined for partial functions, but the pair-iteration construction here fails for partial functions when h ignores its recursive argument on an undefined intermediate value. (If g(z) is undefined (G(\num{m}) has no normal form) and h(x,w,z)=0 (defined by H'=\lambd[x][\lambd[w][\lambd[z][\num{0}]]]), then f(1,m) is undefined under partial primitive recursion, yet F(\num{1},\num{m}) \equiv H'(\num{0}, F(\num{0},\num{m}), \num{m}) \red \num{0} normalizes.)
~~~~

**Scope**  
Review-time pull request reference yes (#484 L79)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 494 · unmarked-primitive-recursion.tex-1, TR-CARRIED-unmarked-primitive-recursion.tex-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/introduction/primitive-recursion.tex#L75)

## OLP-ab0a9bc5f9a

**Reported** · notation

content/lambda-calculus/introduction/primitive-recursion.tex · line 95

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The details are as follows. Define $T(u)$ by \[ T(u) = \tuple{S((u)_0), H((u)_0,(u)_1)}. \]
~~~~

**Correction or proposal**

~~~~text
Use \(\fn{Succ}\), or explicitly define \(S\) as that term before the display.
~~~~

**Evidence**

~~~~text
The iterator uses \(S\) without defining that abbreviation locally; the previously named successor term is \(\mathrm{Succ}\).
~~~~

**Scope**  
Review-time pull request reference yes (#484 L98)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 495 · F8-EN-RP-023, TR-CARRIED-F8-EN-RP-023 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/introduction/primitive-recursion.tex#L95)

## OLP-d21bf29091d

**Reported** · notation

content/lambda-calculus/introduction/primitive-recursion.tex · line 98

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
T(u) = \tuple{S((u)_0), H((u)_0,(u)_1)}.
~~~~

**Correction or proposal**

~~~~text
Use \fn{Succ} (or explicitly state that S denotes the successor term \fn{Succ}).
~~~~

**Evidence**

~~~~text
Uses undefined symbol S for the successor term, whereas the earlier section basic-pr-lambda.tex defined the successor term as \fn{Succ} and never introduced S. (In OpenLogic/content/lambda-calculus/introduction/, basic-pr-lambda.tex defines \fn{Succ}(u) and no section ever defines S before primitive-recursion.tex line 98.)
~~~~

**Scope**  
Review-time pull request reference yes (#484 L98)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 496 · unmarked-primitive-recursion.tex-2, ES-FORM-09-09, TR-CARRIED-unmarked-primitive-recursion.tex-2 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/introduction/primitive-recursion.tex#L98)

## OLP-3e7b6da34e6

**Reported** · mathematics

content/lambda-calculus/lambda-definability/arithmetical-functions.tex · line 29

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The embedded term $\num{n}fx$ is a redex, since $\num{n}$ is $\lambd[fx][f^nx]$. So $\num{n}fx \redone f^nx$ and so, for the entire term we have
~~~~

**Correction or proposal**

~~~~text
State that \num{n}fx contains a redex and reduces in two steps: \num{n}fx \red f^nx.
~~~~

**Evidence**

~~~~text
Calls \num{n}fx a single redex and writes one-step contraction \redone, whereas \num{n}fx = ((\lambd[f][\lambd[x][f^nx]])f)x is an application containing a redex and requires two beta-contraction steps. (By beta.tex defn:betacontr, a redex has the form (\lambd[u][N])Q; ((\lambd[f][\lambd[x][f^nx]])f)x \redone (\lambd[x][f^nx])x \redone f^nx takes two steps, so \num{n}fx \redone f^nx is false.)
~~~~

**Scope**  
Review-time pull request reference yes (#484 L29)

**Attribution**  
bn, es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 500 · unmarked-arithmetical-functions.tex-1, ES-FORM-09-12, F8-EN-RP-012, TR-CARRIED-unmarked-arithmetical-functions.tex-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/lambda-definability/arithmetical-functions.tex#L29)

## OLP-dc558c65967

**Reported** · mathematics

content/lambda-calculus/lambda-definability/arithmetical-functions.tex · line 71

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
(\lambd[{a}{b}][\lambd[fx][{a} f ({b} f x)]])\num n\,\num m & \redone \lambd[fx][\num{n}\, f (\num {m}\, f x)] \\ & \redone \lambd[fx][\num{n}\, f (f^m x)] \\ & \redone \lambd[fx][f^n (f^m x)] \ident \num {n+m}. \intertext{The second representation of addition $\fn{Add'}$ works differently: Applied to two Church numerals $\num{n}$ and $\num{m}$,} \fn{Add}' \num n \,\num m & \redone \num{n}\, \fn{Succ}\, \num{m}.
~~~~

**Correction or proposal**

~~~~text
Replace \redone with multi-step \red at lines 72, 74, 75, and 80 (or expand each into two \redone steps).
~~~~

**Evidence**

~~~~text
Uses one-step contraction \redone at four transitions in prop:add-ld (lines 72, 74, 75, 80) where each transition contracts two nested lambda abstractions. (Since \lambd[ab][M] abbreviates \lambd[a][\lambd[b][M]], applying it to two arguments takes two beta-contractions; similarly \num{m} f x \red f^m x takes two beta-contractions.)
~~~~

**Scope**  
Review-time pull request reference yes (#484 L72)

**Attribution**  
bn, es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 501 · unmarked-arithmetical-functions.tex-2, ES-FORM-09-13, F8-EN-RP-013, TR-CARRIED-unmarked-arithmetical-functions.tex-2 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/lambda-definability/arithmetical-functions.tex#L71)

## OLP-f8b1a11749f

**Reported** · notation

content/lambda-calculus/lambda-definability/fixpoints.tex · line 24

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\fn{Mult} \ident \lambd[ab][a (\fn{Add}\, b) 0]
~~~~

**Correction or proposal**

~~~~text
Change raw 0 to \num{0} so \fn{Mult} \ident \lambd[ab][a (\fn{Add}\, b) \num{0}].
~~~~

**Evidence**

~~~~text
Although the addition operand b is already fixed upstream, the initial argument is still written as raw 0 instead of Church numeral \num{0} in a paragraph claiming expanding defined terms yields a pure lambda term. (Raw 0 is not a pure lambda term, whereas \num{0} = \lambd[fx][x] is; compare arithmetical-functions.tex line 120 which writes \lambd[ab][a (\fn{Add}\, b) \num{0}].)
~~~~

**Scope**  
Review-time pull request reference yes (#484 L24)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 502 · BN-SRC-311, ES-FORM-09-14, TR-CARRIED-BN-SRC-311 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/lambda-definability/fixpoints.tex#L24)

## OLP-a83575ecb41

**Reported** · mathematics

content/lambda-calculus/lambda-definability/fixpoints.tex · line 50

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
That is, if we regard $\fn{Fac}'$ as a function accepting a function and returning a function, the value of $\fn{Fac'}\, f$ is just~$f$, provided $f$ is the factorial. A function~$f$ with the property that $\fn{Fac}' \, f \equal[\beta] f$ is called a \emph{fixpoint} of $\fn{Fac}'$. So, the factorial is a fixpoint of $\fn{Fac}'$.
~~~~

**Correction or proposal**

~~~~text
Distinguish extensional agreement on numerals from $\beta$-equivalence when introducing $\beta$-fixpoints (and write $\fn{Fac}'$).
~~~~

**Evidence**

~~~~text
Conflates extensional equality on numerals with $\beta$-equivalence by claiming any term representing factorial satisfies $\fn{Fac}'\,f \equal[\beta] f$ (and places the prime inside \fn{Fac'}). (Two lambda terms representing the same arithmetical function need not be $\beta$-equivalent, so representing factorial does not imply $\fn{Fac}'\,f \equal[\beta] f$.)
~~~~

**Scope**  
Review-time pull request reference yes (#484 L55)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 503 · ES-FORM-09-15, TR-CARRIED-ES-FORM-09-15 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/lambda-definability/fixpoints.tex#L50)

## OLP-b32540b91ee

**Reported** · mathematics

content/lambda-calculus/lambda-definability/fixpoints.tex · line 89

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Of course, since $Yg$ is a redex, the reduction can continue indefinitely:
~~~~

**Correction or proposal**

~~~~text
Change 'since $Yg$ is a redex' to 'since $Yg$ contains a redex'.
~~~~

**Evidence**

~~~~text
Calls Yg a redex, whereas Yg = (UU)g is an application whose left subterm UU is a redex (not a lambda abstraction). (By defn:Turing-Y, Y \ident UU where U = \lambd[ux][x(uux)], so Yg \ident (UU)g is not of the form (\lambd[x][N])Q; its proper subterm UU is the redex.)
~~~~

**Scope**  
Review-time pull request reference yes (#484 L89)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 504 · unmarked-fixpoints.tex-2, ES-FORM-09-16, TR-CARRIED-unmarked-fixpoints.tex-2 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/lambda-definability/fixpoints.tex#L89)

## OLP-0b3e2452a16

**Reported** · notation

content/lambda-calculus/lambda-definability/introduction.tex · line 61

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{defn} Suppose $f\colon \Nat^k \to \Nat$. We say that a lambda term~$F$ \emph{!!{lambda define}s} $f$ if for all  $n_0$, \dots,~$n_{k-1}$, \[ F \, \num{n_0} \, \num{n_1} \dots \num{n_{k-1}} \red \num{f(n_0, n_1, \dots,   n_{k-1})} \] if $f(n_0, \dots, n_{k-1})$ is defined, and $F \, \num{n_0} \, \num{n_1} \dots \num{n_{k-1}}$ has no normal form otherwise.
~~~~

**Correction or proposal**

~~~~text
Use the partial-function arrow in the declared signature, retaining both branches.
~~~~

**Evidence**

~~~~text
The definition declares a total-function arrow but explicitly includes the undefined-input branch of a partial function.
~~~~

**Scope**  
Review-time pull request reference other lines (#484)

**Attribution**  
ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 505 · F8-EN-RP-015 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/lambda-definability/introduction.tex#L61)

## OLP-03500e09c9c

**Reported** · notation

content/lambda-calculus/lambda-definability/introduction.tex · line 73

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The term $C_k \ident \lambd[x][\num{k}]$ !!{lambda define}s the function $c_k\colon \Nat \to \Nat$ such that $c(n) = k$.
~~~~

**Correction or proposal**

~~~~text
Change $c(n) = k$ to $c_k(n) = k$.
~~~~

**Evidence**

~~~~text
Introduces the constant function as c_k but drops the subscript k in its defining equation c(n) = k. (The function is named c_k immediately before 'such that', and c without subscript is never defined.)
~~~~

**Scope**  
Review-time pull request reference yes (#484 L75)

**Attribution**  
bn, es, ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 506 · BN-SRC-305, ES-FORM-09-17, F8-EN-RP-016 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/lambda-definability/introduction.tex#L73)

## OLP-1ad81c7135b

**Reported** · mathematics

content/lambda-calculus/lambda-definability/lists.tex · line 16

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Informally speaking, the term representing a list is the
~~~~

**Correction or proposal**

~~~~text
State that s and z are distinct variables not free in M_1, ..., M_n.
~~~~

**Evidence**

~~~~text
List encoding \lambda sz. s M_1 (... (s M_n z)) omits the freshness condition that s, z are distinct and not free in any M_i. (If s or z occurs free in some M_i, the outer \lambda sz captures it.)
~~~~

**Scope**  
Review-time pull request reference yes (#484 L15)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 507 · ES-RES-022 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/lambda-definability/lists.tex#L16)

## OLP-68c6580df05

**Reported** · mathematics

content/lambda-calculus/lambda-definability/minimization.tex · line 33

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
where $Y$ is any fixpoint combinator. Informally speaking,   $\fn{Search}$ is a self-referencing function: starting with~$y$,   test whether $f\, \vec x\, y$ is zero: if so, return~$y$, otherwise call   itself with $\fn{Succ}\, y$. Thus $(Y \, \fn{Search}) F   \num{n_1}\dots\num{n_k}\,\num{0}$ returns the least~$m$ for which $f(n_1,   \dots, n_k, m) = 0$.
~~~~

**Correction or proposal**

~~~~text
Describe Search as one search step using continuation parameter \(g\), and attribute recursion to the fixed-point application.
~~~~

**Evidence**

~~~~text
The displayed Search term receives the recursive continuation as its parameter \(g\); its body calls that parameter. The fixed point \(Y\,\mathrm{Search}\), rather than the open Search functional alone, supplies the self-reference.
~~~~

**Scope**  
Review-time pull request reference yes (#484 L37)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 508 · F8-EN-RP-017, TR-CARRIED-F8-EN-RP-017 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/lambda-definability/minimization.tex#L33)

## OLP-fb1289688e5

**Reported** · mathematics

content/lambda-calculus/lambda-definability/minimization.tex · line 36

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
where $Y$ is any fixpoint combinator. Informally speaking, $\fn{Search}$ is a self-referencing function: starting with~$y$, test whether $f\, \vec x\, y$ is zero: if so, return~$y$, otherwise call itself with $\fn{Succ}\, y$. Thus $(Y \, \fn{Search}) F \num{n_1}\dots\num{n_k}\,\num{0}$ returns the least~$m$ for which $f(n_1, \dots, n_k, m) = 0$. Specifically, observe that \begin{align*} (Y \, \fn{Search}) F \num{n_1} \dots\num{n_k}\, \num{m} & \red \num{m} \intertext{if $f(n_1, \dots, n_k, m) = 0$, or} & \red (Y \, \fn{Search}) F\, \num{n_1} \dots\num{n_k}\, \num{m+1} \intertext{otherwise. Since $f$ is regular, $f(n_1, \dots, n_k, y) = 0$ for some $y$, and so} (Y \, \fn{Search}) F \num{n_1} \dots\num{n_k}\,\num{0} & \red \num{h(n_1, \dots, n_k)}. \end{align*}
~~~~

**Correction or proposal**

~~~~text
Specify Turing's fixpoint combinator Y from \olref[fp]{defn:Turing-Y} (satisfying Yg \red g(Yg)).
~~~~

**Evidence**

~~~~text
Allows Y to be 'any fixpoint combinator', yet line 50 asserts direct beta-reduction \red back to (Y \fn{Search}) F \num{n_1}...\num{n_k} \num{m+1}, which fails for Church's fixpoint combinator Y_C from the preceding section. (For Church's Y_C = \lambd[g][VV], (Y_C \fn{Search}) F \vec{\num{n}} \num{m} \red \fn{Search}(VV) F \vec{\num{n}} \num{m} \red (VV) F \vec{\num{n}} \num{m+1} when f(\vec{n},m)!=0, which never beta-reduces back to (Y_C \fn{Search}) F \vec{\num{n}} \num{m+1} because VV does not reduce to Y_C \fn{Search}.)
~~~~

**Scope**  
Review-time pull request reference yes (#484 L37)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 509 · unmarked-minimization.tex-1, ES-FORM-09-18, TR-CARRIED-unmarked-minimization.tex-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/lambda-definability/minimization.tex#L36)

## OLP-de6c0369d31

**Reported** · mathematics

content/lambda-calculus/lambda-definability/pairs.tex · line 12

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The pair of $M$ and $N$ (written $\tuple{M,N}$) is defined as follows: \[ \tuple{M,N} \ident \lambd[f][fMN]. \]
~~~~

**Correction or proposal**

~~~~text
Add the side condition that f is a variable not occurring free in M or N (f \notin \FV{MN}).
~~~~

**Evidence**

~~~~text
Omits the freshness condition that f is not free in M or N; without it, \lambd[f][fMN] captures free occurrences of f in M or N and projections fail. (For M=f and N=x, without freshness \tuple{f,x} \ident \lambd[f][ffx], so \fn{Fst}\,\tuple{f,x} \red (\lambd[mn][m])(\lambd[mn][m])x \red \lambd[mn][m] != f.)
~~~~

**Scope**  
Review-time pull request reference yes (#484 L15)

**Attribution**  
bn, es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 510 · unmarked-pairs.tex-1, ES-FORM-09-19, F8-EN-RP-009, TR-CARRIED-unmarked-pairs.tex-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/lambda-definability/pairs.tex#L12)

## OLP-4e9cf66cd4a

**Reported** · notation

content/lambda-calculus/lambda-definability/pairs.tex · line 38

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Remember that $\num n\, f x$ reduces to $f^{n}(x)$; in this case $f$ is a function that accepts a pair $p$ and returns a new pair containing the second component of $p$ and the successor of the second component; $x$ is the pair $\tuple{0,0}$. Thus, the result is $\tuple{0,0}$ for $n=0$, and $\tuple{\num{n-1}, \num n}$ otherwise. $\fn{Pred}$ then returns the first component of the result.
~~~~

**Correction or proposal**

~~~~text
Write both prose pairs as \(\tuple{\num0,\num0}\), matching the displayed lambda term.
~~~~

**Evidence**

~~~~text
The explanation uses \(\tuple{0,0}\), while the displayed initializer is \(\tuple{\num0,\num0}\); the prose omits the encoding notation on both zero terms.
~~~~

**Scope**  
Review-time pull request reference other lines (#484)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 511 · F8-EN-RP-010, TR-CARRIED-F8-EN-RP-010 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/lambda-definability/pairs.tex#L38)

## OLP-04b73172351

**Reported** · notation

content/lambda-calculus/lambda-definability/pairs.tex · line 45

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
$x$ is the pair $\tuple{0,0}$. Thus, the result is $\tuple{0,0}$ for $n=0$, and $\tuple{\num{n-1}, \num n}$ otherwise.
~~~~

**Correction or proposal**

~~~~text
Change both occurrences of \tuple{0,0} to \tuple{\num{0}, \num{0}}.
~~~~

**Evidence**

~~~~text
Writes raw 0 in \tuple{0,0} twice while describing the Church-numeral pair lambda terms in \fn{Pred}, right next to \tuple{\num{n-1}, \num n} and after defining \fn{Pred} with \tuple{\num 0, \num 0}. (Line 40 defines \fn{Pred} with initial argument \tuple{\num 0, \num 0} and line 46 writes \tuple{\num{n-1}, \num n} for n>0; bare 0 is not a lambda term, so \num was accidentally omitted in both \tuple{0,0}.)
~~~~

**Scope**  
Review-time pull request reference other lines (#484)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 512 · BN-SRC-307, TR-CARRIED-BN-SRC-307 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/lambda-definability/pairs.tex#L45)

## OLP-19232328e9f

**Reported** · mathematics

content/lambda-calculus/lambda-definability/partial-recursive-functions.tex · line 20

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
!!{lambda definable}.  For instance, the composition of $f$ with $g$ is !!{lambda define}d by $\lambd[x][F (G x)]$ if $f$ and $g$ are !!{lambda define}d by terms $F$ and~$G$, respectively. However, when the functions are partial, this is problematic. When $g(x)$ is undefined, $G x$ has no normal form. In most cases this means that $F (G x)$ has no normal forms either, which is what we want.  But consider when $F$ is $\lambd[x][\lambd[y][y]]$, in which case $F (G x)$ does have a normal form ($\lambd[y][y]$).
~~~~

**Correction or proposal**

~~~~text
Use \(F=\lambda x.\num0\), which defines the constant-zero function and still discards the undefined inner argument in one beta step.
~~~~

**Evidence**

~~~~text
The proposed \(F=\lambda x.\lambda y.y\) returns the one-abstraction normal form \(\lambda y.y\) on every numeral. The source Church numerals have two abstractions, so this \(F\) supplies no numeral-valued component function of the kind assumed in the preceding sentence.
~~~~

**Scope**  
Review-time pull request reference yes (#484 L28)

**Attribution**  
ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 513 · F8-EN-RP-011 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/lambda-definability/partial-recursive-functions.tex#L20)

## OLP-d87a0400ef3

**Reported** · mathematics

content/lambda-calculus/lambda-definability/partial-recursive-functions.tex · line 27

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
But consider when $F$ is $\lambd[x][\lambd[y][y]]$, in which case $F (G x)$ does have a normal form ($\lambd[y][y]$).
~~~~

**Correction or proposal**

~~~~text
Replace \lambd[x][\lambd[y][y]] with \lambd[x][\num{0}] (i.e., \lambd[x][\lambd[fy][y]]) and the normal form (\lambd[y][y]) with (\num{0}).
~~~~

**Evidence**

~~~~text
Uses F = \lambd[x][\lambd[y][y]] as an example of a term lambda-defining a numerical function f, but \lambd[y][y] is not a Church numeral, so F does not lambda-define any arithmetical function. (For every numeral \num{n}, (\lambd[x][\lambd[y][y]])\num{n} \redone \lambd[y][y], which is normal and has only one binder so it equals no Church numeral \num{k} = \lambd[fx][f^k(x)]; \lambd[x][\num{0}] lambda-defines constant 0 and still drops an unnormalizable G x.)
~~~~

**Scope**  
Review-time pull request reference yes (#484 L28)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 514 · unmarked-partial-recursive-functions.tex-1, ES-FORM-09-20 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/lambda-definability/partial-recursive-functions.tex#L27)

## OLP-a4829cb1bcf

**Reported** · notation

content/lambda-calculus/lambda-definability/primitive-recursive-functions.tex · line 120

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Finally, consider   \begin{align*}     H\,\num n\,\num m &\ident \lambd[x][\lambd[y][\fn{Snd} (y         (\lambd[p].\tuple{\fn{Succ} (\fn{Fst}\, p), (G\, x\,           (\fn{Fst}\, p)\, (\fn{Snd}\, p))}) \tuple{\num{0}, F x})]]\\     & \qquad\,\num n\, \num m\\
~~~~

**Correction or proposal**

~~~~text
Enclose the complete two-abstraction term in parentheses before its two numeral arguments.
~~~~

**Evidence**

~~~~text
The expanded abstraction lacks outer grouping before the two numeral arguments on the continuation row. Under the stated rightward abstraction scope, those trailing arguments can attach to the body rather than applying the entire abstraction.
~~~~

**Scope**  
Review-time pull request reference yes (#484 L126)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 517 · F8-EN-RP-014, TR-CARRIED-F8-EN-RP-014 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/lambda-definability/primitive-recursive-functions.tex#L120)

## OLP-72dddbbba1c

**Reported** · mathematics

content/lambda-calculus/lambda-definability/primitive-recursive-functions.tex · line 31

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Suppose the $k$-ary function~$f$ and $n$-ary functions $g_0$, \dots,~$g_{k-1}$ are !!{lambda definable} by terms $F$, $G_0$, \dots, $G_{k-1}$, and $h$ is defined from them by composition. Then $h$ is !!{lambda definable}.
~~~~

**Correction or proposal**

~~~~text
State that $f$ and $g_0, \dots, g_{k-1}$ are total functions.
~~~~

**Evidence**

~~~~text
Omits the totality hypothesis on $f$ and $g_0, \dots, g_{k-1}$ in lem:comp even though line 55 explicitly remarks that totality is required. (The chapter allows partial lambda-definable functions, and $H$ can normalize when $F$ discards an undefined $G_i(\vec{\num{n}})$; line 55 itself notes totality is required.)
~~~~

**Scope**  
Review-time pull request reference other lines (#484)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 515 · ES-FORM-09-21, TR-CARRIED-ES-FORM-09-21 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/lambda-definability/primitive-recursive-functions.tex#L31)

## OLP-a2ff9a543be

**Reported** · mathematics

content/lambda-calculus/lambda-definability/primitive-recursive-functions.tex · line 57

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Suppose $f$ is an $n$-ary function and~$g$ is an $n+2$-ary function, they are !!{lambda definable} by terms $F$ and~$G$, and the function~$h$ is defined from $f$ and $g$ by primitive recursion. Then $h$ is also !!{lambda definable}.
~~~~

**Correction or proposal**

~~~~text
State that $f$ and $g$ are total functions.
~~~~

**Evidence**

~~~~text
Omits the totality hypothesis on $f$ and $g$ in lem:prim although the proof assumes $F\,\num{n}$ and $G\,\num{n}\,\num{m}\,\num{h(n,m)}$ always reduce to numerals. (For partial $f, g$, the induction only covers defined values and does not guarantee non-normalization when an earlier step diverges.)
~~~~

**Scope**  
Review-time pull request reference other lines (#484)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 516 · ES-FORM-09-22, TR-CARRIED-ES-FORM-09-22 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/lambda-definability/primitive-recursive-functions.tex#L57)

## OLP-b289223d0e8

**Reported** · notation

content/lambda-calculus/syntax/alpha.tex · line 125

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item If $x \in FV(N)$, then:
~~~~

**Correction or proposal**

~~~~text
Replace $FV(N)$ with $\FV{N}$ on lines 125 and 134.
~~~~

**Evidence**

~~~~text
Writes raw $FV(N)$ instead of the macro $\FV{N}$ in both subcases of lem:fv-one (lines 125 and 134). (All other free-variable expressions in the section use the \FV{...} macro.)
~~~~

**Scope**  
Review-time pull request reference other lines (#484)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 520 · ES-FORM-09-25, TR-CARRIED-ES-FORM-09-25 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/syntax/alpha.tex#L125)

## OLP-38013a05046

**Reported** · mathematics

content/lambda-calculus/syntax/alpha.tex · line 161

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
First, we have $y \notin \FV{\Subst{N}{y}{x}}$ by \olref[sub]{thm:clr}.
~~~~

**Correction or proposal**

~~~~text
Change $y \notin \FV{\Subst{N}{y}{x}}$ to $x \notin \FV{\Subst{N}{y}{x}}$.
~~~~

**Evidence**

~~~~text
Proof of lem:inv writes y \notin \FV{\Subst{N}{y}{x}}, which is false whenever x \in \FV{N} and is the wrong variable for applying defn:aconvone4 in reverse; thm:clr actually gives x \notin \FV{\Subst{N}{y}{x}}. (If N = x, then \Subst{N}{y}{x} = y so y \in \FV{\Subst{N}{y}{x}}, refuting the printed claim; thm:clr gives x \notin \FV{\Subst{N}{y}{x}}, which is needed to rename y back to x via defn:aconvone4.)
~~~~

**Scope**  
Review-time pull request reference yes (#484 L161)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 521 · unmarked-alpha.tex-1, ES-FORM-09-26, TR-CARRIED-unmarked-alpha.tex-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/syntax/alpha.tex#L161)

## OLP-a89641bc94b

**Reported** · mathematics

content/lambda-calculus/syntax/alpha.tex · line 17

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If a term $M$ contains an occurrence of $\lambd[x][N]$, $y \notin \FV{N}$, and $\Subst{N}{y}{x}$ is defined, then replacing this occurrence by \begin{equation*} \lambd[y][\Subst{N}{y}{x}] \end{equation*} resulting in $M'$ is called a \emph{change of bound variable}, written as $M \redone[\alpha] M'$.
~~~~

**Correction or proposal**

~~~~text
Add $x \neq y$ to the hypotheses of the first definition.
~~~~

**Evidence**

~~~~text
The first definition of one-step change of bound variable omits x \neq y, whereas the second and third definitions both require x \neq y and line 69 claims all three definitions are equivalent. (Without x \neq y, taking M = \lambd[x][z] (z != x) and y = x satisfies y \notin \FV{z} and \Subst{z}{x}{x}=z defined, so Definition 1 gives \lambd[x][z] \aconvone \lambd[x][z], whereas Definitions 2 and 3 forbid it.)
~~~~

**Scope**  
Review-time pull request reference yes (#484 L19)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 518 · BN-SRC-278, ES-FORM-09-23, TR-CARRIED-BN-SRC-278 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/syntax/alpha.tex#L17)

## OLP-d9d6486a433

**Reported** · notation

content/lambda-calculus/syntax/alpha.tex · line 242

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
We can do this because $z \ne x$, $z \notin FV(N')$ and $\Subst{N'}{z}{x}$ is defined. Finally, $\Subst{\lambd[z][\Subst{N'}{z}{x}]}{R}{y}$ is defined, because $z \neq y$ and $z \notin FV(R)$.
~~~~

**Correction or proposal**

~~~~text
Replace FV(N), FV(N'), and FV(R) with \FV{N}, \FV{N'}, and \FV{R}.
~~~~

**Evidence**

~~~~text
Four free-variable expressions (lines 125, 134, 244, 246) write raw italic FV(...) instead of the chapter's defined macro \FV{...} (upright \mathrm{FV}(...)) used everywhere else in the file. (open-logic-config.sty defines \FV{#1} as \mathrm{FV}({#1}); raw FV(N) typesets math italic F*V(N) inconsistently with \FV{N} on adjacent lines 123, 127-140, 237-238.)
~~~~

**Scope**  
Review-time pull request reference yes (#484 L241)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 522 · BN-SRC-284, ES-FORM-09-27, TR-CARRIED-BN-SRC-284 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/syntax/alpha.tex#L242)

## OLP-2cae2446232

**Reported** · mathematics

content/lambda-calculus/syntax/alpha.tex · line 245

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Finally, $\Subst{\lambd[z][\Subst{N'}{z}{x}]}{R}{y}$ is defined, because $z \neq y$ and $z \notin FV(R)$.
~~~~

**Correction or proposal**

~~~~text
Apply strong induction on term size a second time to P = \Subst{N'}{z}{x} to obtain P' \aeq P with \Subst{P'}{R}{y} defined, then take M' = \lambd[z][P'].
~~~~

**Evidence**

~~~~text
Existence proof of thm:sub claims \Subst{\lambd[z][\Subst{N'}{z}{x}]}{R}{y} is defined solely from z != y and z \notin FV(R), ignoring that \Subst{\Subst{N'}{z}{x}}{R}{y} itself may still be undefined due to inner binders capturing variables of R. (Take M = \lambd[x][\lambd[w][y]] and R = w; N' = \lambd[w][y] satisfies \Subst{N'}{z}{x} = \lambd[w][y] defined for fresh z, yet \Subst{(\lambd[z][\lambd[w][y]])}{w}{y} is undefined because w \in \FV{w}.)
~~~~

**Scope**  
Review-time pull request reference yes (#484 L244)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 523 · unmarked-alpha.tex-2, TR-CARRIED-unmarked-alpha.tex-2 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/syntax/alpha.tex#L245)

## OLP-bc5d2ae5cf0

**Reported** · mathematics

content/lambda-calculus/syntax/alpha.tex · line 248

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Moreover, if there is another $N''$ and $R''$ satisfying the same conditions,
~~~~

**Correction or proposal**

~~~~text
Prove uniqueness for an arbitrary M'' \aeq \lambd[x][N] (whose outer binder may differ from z), e.g. by renaming both to a common fresh outer binder or by induction on alpha-conversion.
~~~~

**Evidence**

~~~~text
Uniqueness proof of thm:sub only compares two terms \lambd[z][\Subst{N''}{z}{x}] and \lambd[z][\Subst{N'}{z}{x}] already sharing the same outer binder z, rather than arbitrary M'' \aeq M. (thm:sub quantifies over any M'' \aeq M with \Subst{M''}{R''}{y} defined, such as M'' = \lambd[w][N''] with w != z, which is not of the assumed form \lambd[z][\Subst{N''}{z}{x}].)
~~~~

**Scope**  
Review-time pull request reference yes (#484 L247)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 524 · unmarked-alpha.tex-3, TR-CARRIED-unmarked-alpha.tex-3 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/syntax/alpha.tex#L248)

## OLP-981bdaa6d46

**Reported** · mathematics

content/lambda-calculus/syntax/alpha.tex · line 254

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
&= \lambd[z][\Subst{\Subst{N''}{z}{x}}{R}{y}] && \text{by \olref{lem:sub:R}}\\ &=\lambd[z][\Subst{\Subst{N'}{z}{x}}{R}{y}] && \text{by inductive hypothesis}\\
~~~~

**Correction or proposal**

~~~~text
Change = to \aeq at lines 254 and 256.
~~~~

**Evidence**

~~~~text
Uses syntactic equality = instead of \aeq in the two middle steps justified by lem:sub:R and the induction hypothesis, both of which only establish alpha-equivalence. (Take R = \lambd[u][u] and R'' = \lambd[v][v] (R'' \aeq R) and body y: \Subst{y}{R''}{y} = \lambd[v][v] is alpha-equivalent (\aeq) but not syntactically equal (=) to \Subst{y}{R}{y} = \lambd[u][u].)
~~~~

**Scope**  
Review-time pull request reference yes (#484 L253)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 525 · BN-SRC-280, TR-CARRIED-BN-SRC-280 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/syntax/alpha.tex#L254)

## OLP-d9f87231c4b

**Reported** · mathematics

content/lambda-calculus/syntax/alpha.tex · line 273

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Moreover, if there is another pair $M'' \aeq M$ and $R''$ with $\Subst{M'}{R'}{y}$ defined, then $\Subst{M'}{R'}{y} \aeq \Subst{M''}{R''}{y}$.
~~~~

**Correction or proposal**

~~~~text
Change '$R''$ with $\Subst{M'}{R'}{y}$ defined' to '$R'' \aeq R$ with $\Subst{M''}{R''}{y}$ defined'.
~~~~

**Evidence**

~~~~text
Omits the condition R'' \aeq R and repeats definedness of the first pair \Subst{M'}{R'}{y} instead of requiring \Subst{M''}{R''}{y} to be defined. (Without R'' \aeq R, taking M=M'=M''=y, R=R'=a, R''=b yields a \aeq b (false); without \Subst{M''}{R''}{y} defined, the right-hand side of the conclusion may be undefined.)
~~~~

**Scope**  
Review-time pull request reference yes (#484 L273)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 526 · BN-SRC-281, ES-FORM-09-28, TR-CARRIED-BN-SRC-281 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/syntax/alpha.tex#L273)

## OLP-bcf00b5af19

**Reported** · mathematics

content/lambda-calculus/syntax/alpha.tex · line 77

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
As above, ``smallest'' means the relation only contains pairs required by transitivity, and $\aconvone$, which leads to the following equivalent definition:
~~~~

**Correction or proposal**

~~~~text
Insert 'reflexivity,' before 'transitivity, and $\aconvone$'.
~~~~

**Evidence**

~~~~text
The explanation of 'smallest' omits reflexivity (even leaving a stray comma before 'and \aconvone'), despite the immediately preceding definition and following inductive clause 3 both requiring reflexivity. (Line 73 defines \aconv as 'the smallest reflexive and transitive relation on terms containing \aconvone' and line 87 gives clause 3 'P \aconv P'; omitting reflexivity contradicts both.)
~~~~

**Scope**  
Review-time pull request reference yes (#484 L78)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 519 · BN-SRC-279, ES-FORM-09-24, TR-CARRIED-BN-SRC-279 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/syntax/alpha.tex#L77)

## OLP-70e7af33eb8

**Reported** · notation

content/lambda-calculus/syntax/beta.tex · line 9

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\olfileid{lam}{int}{bet}
~~~~

**Correction or proposal**

~~~~text
Change \olfileid{lam}{int}{bet} to \olfileid{lam}{syn}{bet}.
~~~~

**Evidence**

~~~~text
Uses chapter code int instead of syn in \olfileid{lam}{int}{bet} although beta.tex lives in content/lambda-calculus/syntax/ alongside {lam}{syn}{fv}, {lam}{syn}{sub}, {lam}{syn}{alp}, {lam}{syn}{tr}, and {lam}{syn}{eta}. (All other files in content/lambda-calculus/syntax/ use chapter ID syn; using int mismatches the chapter comment and breaks 1-argument \olref[bet]{...} references from sibling syntax files.)
~~~~

**Scope**  
No pull request matched in the review.

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 527 · BN-SRC-289 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/syntax/beta.tex#L9)

## OLP-f41e1c1c77f

**Reported** · mathematics

content/lambda-calculus/syntax/de-bruijn.tex · line 48

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
where $\Gamma$ is a list of variables indexed from zero, and $\Gamma(x)$ denotes the position of the variable $x$ in $\Gamma$.
~~~~

**Correction or proposal**

~~~~text
Specify that $\Gamma(x)$ denotes the position of the first occurrence of $x$ in $\Gamma$.
~~~~

**Evidence**

~~~~text
Says 'the position of the variable $x$ in $\Gamma$' without specifying the first occurrence, although pushing $x$ onto $\Gamma$ for shadowed abstractions duplicates $x$ in $\Gamma$. (For $\lambd[x][\lambd[x][x]]$, evaluating $F_{x,x,\Gamma}(x)$ finds two occurrences of $x$ in $x, x, \Gamma$.)
~~~~

**Scope**  
Review-time pull request reference yes (#484 L49)

**Attribution**  
es, ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 528 · ES-FORM-09-29, F8-EN-DE-BRUIJN-REPEATED-VARIABLE-POSITION · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/syntax/de-bruijn.tex#L48)

## OLP-97abf18341c

**Reported** · mathematics

content/lambda-calculus/syntax/eta.tex · line 39

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
We extend the equivalence relation $\equal$ with the $\eta$-conversion rule: \[ \lambd[x][f x] \equal f \]
~~~~

**Correction or proposal**

~~~~text
Write \lambd[x][M x] \equal M \text{ provided } x \notin \FV{M}.
~~~~

**Evidence**

~~~~text
States the eta-conversion rule as \lambd[x][fx] \equal f for f without the essential freshness condition x \notin \FV{M} (or x \notin \FV{f}) and without general term metavariable M. (Without x \notin \FV{M}, taking M = \lambd[y][x] gives \lambd[x][(\lambd[y][x])x] \equal[\eta] \lambd[y][x], i.e. \lambd[x][x] \equal[\eta] \lambd[y][x], whence applying to any A gives A \equal[\eta] x (inconsistent!); line 82 of the proof itself assumes x \notin FV(M).)
~~~~

**Scope**  
Review-time pull request reference yes (#484 L42)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 529 · BN-SRC-290, TR-CARRIED-BN-SRC-290 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/syntax/eta.tex#L39)

## OLP-7e3c22b3eed

**Reported** · notation

content/lambda-calculus/syntax/eta.tex · line 80

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Similarly we prove that the $\eta$ rule is contained in $\equal[ext]$. For any $\lambd[x][Mx]$ and $M$ with $x \notin FV(M)$, we have that $(\lambd[x][Mx])x \equal[\ext] Mx$, giving us $\lambd[x][Mx] \equal[\ext] M$ by the \ext{} rule.
~~~~

**Correction or proposal**

~~~~text
Use \FV{M} (lines 23, 83), \FV{MN} (line 53), \ext{} (line 71), and \equal[\ext] (line 82).
~~~~

**Evidence**

~~~~text
Uses raw italic FV(...) three times instead of \FV{...} (upright \mathrm{FV}) and raw math $ext$ / \equal[ext] twice instead of the defined \ext macro (\mathit{ext}) used elsewhere in the file. (open-logic-config.sty defines \FV{#1}=\mathrm{FV}({#1}) and \ext=\ensuremath{\mathit{ext}}; lines 51, 55, 66, 72-76, 83-84 already use \ext while lines 71 and 82 slip to raw math-italic e*x*t.)
~~~~

**Scope**  
Review-time pull request reference other lines (#484)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 530 · BN-SRC-291, TR-CARRIED-BN-SRC-291 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/syntax/eta.tex#L80)

## OLP-d6d69fec84a

**Reported** · mathematics

content/lambda-calculus/syntax/free-variables.tex · line 23

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If $\lambd[x][M]$ occurs inside a term~$N$, then the corresponding occurrence of~$N$ is the \emph{scope} of the~$\lambd[x]$.
~~~~

**Correction or proposal**

~~~~text
Change 'occurrence of~$N$' to 'occurrence of~$M$'.
~~~~

**Evidence**

~~~~text
Defines the scope of \lambd[x] in \lambd[x][M] occurring inside N as the enclosing term N instead of the abstraction body M. (In the Example immediately below (lines 40-41), for N = ((\lambd[x][xx])x) the scope of \lambd[x] is M = xx, not N, so the last x is free.)
~~~~

**Scope**  
Review-time pull request reference yes (#484 L24)

**Attribution**  
bn, es, ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 531 · BN-SRC-275, ES-RES-023, F8-EN-LAMBDA-SCOPE-CONTAINING-TERM · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/syntax/free-variables.tex#L23)

## OLP-af6e04c1695

**Reported** · notation

content/lambda-calculus/syntax/substitution.tex · line 104

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item $M$ is of the form $PQ$: Since $\Subst{(PQ)}{N}{y}$ is defined,
~~~~

**Correction or proposal**

~~~~text
Replace $\Subst{(PQ)}{N}{y}$ with $\Subst{(PQ)}{N}{x}$.
~~~~

**Evidence**

~~~~text
Writes $\Subst{(PQ)}{N}{y}$ instead of $\Subst{(PQ)}{N}{x}$ in case 2 of thm:infv. (The theorem and next line substitute for $x$, not $y$.)
~~~~

**Scope**  
Review-time pull request reference yes (#484 L105)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 535 · ES-FORM-09-32, ES-FORM-09-33, TR-CARRIED-ES-FORM-09-32 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/syntax/substitution.tex#L104)

## OLP-3822aabc7fc

**Reported** · mathematics

content/lambda-calculus/syntax/substitution.tex · line 162

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Because $\Subst{\lambd[z][N]}{y}{x}$ is defined, we know that $z \neq y$. So: \begin{align*} \Subst{\Subst{(\lambd[z][N])}{y}{x}}{x}{y}\\ & = \Subst{(\lambd[z][\Subst{N}{y}{x}])}{x}{y} \\ & = \lambd[z][\Subst{\Subst{N}{y}{x}}{x}{y}] \\ &= \lambd[z][N] \text{ by inductive hypothesis} \end{align*}
~~~~

**Correction or proposal**

~~~~text
State 'we know that $z \neq x$ and $z \neq y$'.
~~~~

**Evidence**

~~~~text
Cites only z \neq y from the definedness of \Subst{\lambd[z][N]}{y}{x}, omitting z \neq x which is equally required by clause 4 (z \notin \FV{x}) to perform the step \Subst{(\lambd[z][\Subst{N}{y}{x}])}{x}{y} = \lambd[z][\Subst{\Subst{N}{y}{x}}{x}{y}]. (By defn:substitution clause 4, \Subst{(\lambd[z][P])}{x}{y} = \lambd[z][\Subst{P}{x}{y}] requires both y \neq z and z \notin \FV{x} (i.e., z \neq x); both follow from definedness of \Subst{\lambd[z][N]}{y}{x}.)
~~~~

**Scope**  
Review-time pull request reference other lines (#484)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 536 · unmarked-substitution.tex-2, ES-FORM-09-34, TR-CARRIED-unmarked-substitution.tex-2 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/syntax/substitution.tex#L162)

## OLP-51f43bc26b6

**Reported** · mathematics

content/lambda-calculus/syntax/substitution.tex · line 38

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
For example, if we compute the substitution $\Subst{\lambd[x][x]}{y}{x}$, the result should not be $\lambd[x][y]$ but simply $\lambd[x][x]$.
~~~~

**Correction or proposal**

~~~~text
Clarify that defn:substitution-4 leaves $\Subst{\lambd[x][x]}{y}{x}$ undefined, while intuitively the desired result is $\lambd[x][x]$.
~~~~

**Evidence**

~~~~text
States that the result of $\Subst{\lambd[x][x]}{y}{x}$ should be $\lambd[x][x]$, whereas defn:substitution-4 leaves it undefined because $x = y$. (Clause 4 of defn:substitution requires $x \neq y$ and explicitly states 'otherwise undefined'.)
~~~~

**Scope**  
Review-time pull request reference other lines (#484)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 532 · ES-FORM-09-30, TR-CARRIED-ES-FORM-09-30 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/syntax/substitution.tex#L38)

## OLP-2c23534e66e

**Reported** · mathematics

content/lambda-calculus/syntax/substitution.tex · line 72

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item $M$ is of the form $PQ$: Since $\Subst{(PQ)}{N}{y}$ is defined, it has to be $(\Subst{P}{N}{x})(\Subst{Q}{N}{x})$ with both substitution defined. Also, since $x \in \FV{PQ}$, either $x \in \FV{P}$ or $x \in \FV{Q}$ or both. The rest is left as an exercise. \item $M$ is of the form $\lambd[y][P]$. Since $\Subst{\lambd[y][P]}{N}{x}$ is defined, it has to be $\lambd[y][\Subst{P}{N}{x}]$, with $\Subst{P}{N}{x}$ defined, $x \neq y$ and $y \notin \FV{N}$; also, since $y \in \FV{\lambd[x][P]}$, we have $y \in \FV{P}$ too. Now: \begin{multline*} \FV{\Subst{(\lambd[y][P])}{N}{x}} \\ \begin{aligned} & = \FV{\lambd[y][\Subst{P}{N}{x}]} \\ & = \FV{\Subst{P}{N}{x}} \setminus \{y\} \\ & = ((\FV{P} \setminus \{y\}) \cup (\FV{N} \setminus \{x\}) && \text{by inductive hypothesis} \\ & = (\FV{P} \setminus \{x, y\}) \cup \FV{N} && x \notin \FV{N} \\ & = (\FV{\lambd[y][P]} \setminus \{x\}) \cup \FV{N} \end{aligned} \end{multline*}
~~~~

**Correction or proposal**

~~~~text
Write \Subst{(PQ)}{N}{x} (line 105), x \in \FV{\lambd[y][P]} and x \in \FV{P} (lines 112-113), ((\FV{P}\setminus\{x\}) \cup \FV{N}) \setminus \{y\} (line 119), and y \notin \FV{N} (line 122).
~~~~

**Evidence**

~~~~text
Four linked variable/parenthesis slips in the proof of thm:infv: case 2 substitutes for y instead of x; case 3 swaps x and y in y \in \FV{\lambd[x][P]} / y \in \FV{P}; line 119 has mismatched parentheses and swaps x, y in ((\FV{P}\setminus\{y\}) \cup (\FV{N}\setminus\{x\}); line 122 cites x \notin \FV{N} instead of y \notin \FV{N}. (thm:infv substitutes N for x with x \in \FV{M}; in case M = \lambd[y][P], IH gives \FV{\Subst{P}{N}{x}} = (\FV{P}\setminus\{x\}) \cup \FV{N}, so removing {y} gives ((\FV{P}\setminus\{x\}) \cup \FV{N})\setminus\{y\}, which equals (\FV{P}\setminus\{x,y\})\cup\FV{N} because y \notin \FV{N} (not x \notin \FV{N}).)
~~~~

**Scope**  
Review-time pull request reference yes (#484 L105)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 533 · BN-SRC-277, TR-CARRIED-BN-SRC-277 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/syntax/substitution.tex#L72)

## OLP-8cd6c5c2085

**Reported** · notation

content/lambda-calculus/syntax/substitution.tex · line 75

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Then $\Subst{P}{N}{x}$ has to be defined; also, $x \neq y$ and $x \notin \FV{Q}$.
~~~~

**Correction or proposal**

~~~~text
Change $x \notin \FV{Q}$ to $x \notin \FV{P}$.
~~~~

**Evidence**

~~~~text
In case 3 (M = \lambd[y][P]) of thm:notinfv, writes x \notin \FV{Q} where Q does not exist, instead of x \notin \FV{P}. (In case 3, M = \lambd[y][P] has body P (no Q exists), and the induction hypothesis at line 84 (\FV{\Subst{P}{N}{x}} = \FV{P}) requires x \notin \FV{P}.)
~~~~

**Scope**  
Review-time pull request reference yes (#484 L76)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 534 · BN-SRC-276, ES-FORM-09-31, TR-CARRIED-BN-SRC-276 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/syntax/substitution.tex#L75)

## OLP-c1a0ebed1d0

**Reported** · notation

content/lambda-calculus/syntax/term-revisited.tex · line 24

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
and $\rep{M}[0], \rep{M}[1], etc. $ if we need more than one.
~~~~

**Correction or proposal**

~~~~text
Close math mode before 'etc.': $\rep{M}[0]$, $\rep{M}[1]$, etc.
~~~~

**Evidence**

~~~~text
Places the English prose abbreviation 'etc.' inside math delimiters $...$, causing LaTeX to typeset it as math-italic variables e*t*c. (In LaTeX math mode, 'etc.' inside $...$ sets letters in math italic with mathematical spacing; compare line 16 of the same file which writes '$\lambd[b][\lambd[a][b c]]$, etc.' outside math mode.)
~~~~

**Scope**  
Review-time pull request reference yes (#484 L24)

**Attribution**  
bn, ta, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 537 · BN-SRC-285, F9-EN-T004-LAMBDA-CONTINUATION-IN-MATH · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/syntax/term-revisited.tex#L24)

## OLP-e34feeabe9e

**Reported** · notation

content/lambda-calculus/syntax/term-revisited.tex · line 37

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{defn} \ollabel{def:fv} The \emph{free variables} of an $\alpha$-equivalence class~$M$, or $FV(M)$, is defined to be $FV(\rep{M})$. \end{defn} This is well defined since $FV(\rep{M}[0]) = FV(\rep{M}[1])$, as shown in \olref[alp]{thm:fv}.
~~~~

**Correction or proposal**

~~~~text
Replace all five occurrences of FV(...) with \FV{...}.
~~~~

**Evidence**

~~~~text
Uses raw math-italic FV(...) five times (lines 42, 45-46, 76) instead of the defined macro \FV{...} (upright \mathrm{FV}(...)). (open-logic-config.sty defines \FV{#1} as \mathrm{FV}({#1}); raw FV(...) renders math-italic F*V(...) rather than upright FV(...).)
~~~~

**Scope**  
Review-time pull request reference other lines (#484)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 538 · BN-SRC-286 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/syntax/term-revisited.tex#L37)

## OLP-f16f66b3a7b

**Reported** · mathematics

content/lambda-calculus/syntax/term-revisited.tex · line 50

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The \emph{substitution} of $R$ for $y$ in $M$, or $\Subst{M}{R}{y}$, is defined to be $\Subst{\rep{M}}{\rep{R}}{y}$, for any $\rep{M}$ and $\rep{R}$ making the substition defined.
~~~~

**Correction or proposal**

~~~~text
Change 'is defined to be $\Subst{\rep{M}}{\rep{R}}{y}$' to 'is defined to be the class containing $\Subst{\rep{M}}{\rep{R}}{y}$' and fix 'substition' -> 'substitution'.
~~~~

**Evidence**

~~~~text
Type mismatch: defines the alpha-equivalence class \Subst{M}{R}{y} to be the raw representative term \Subst{\rep{M}}{\rep{R}}{y} instead of the alpha-equivalence class containing it (and misspells 'substitution' as 'substition'). (Compare lines 31-33 ('is defined as the class containing ...'); cor:sub (line 55) only guarantees that different valid representatives give alpha-equivalent terms, not identical terms, so without 'the class containing' the definition is not well defined.)
~~~~

**Scope**  
Review-time pull request reference yes (#484 L51)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 539 · BN-SRC-287 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/lambda-calculus/syntax/term-revisited.tex#L50)
