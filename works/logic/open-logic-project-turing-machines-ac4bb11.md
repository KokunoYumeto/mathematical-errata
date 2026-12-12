# Open Logic Project · Turing machines

Open Logic Project contributors

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

58 reported

## OLP-ab3153b618e

**Reported** · mathematics

content/turing-machines/machines-computations/combining-machines.tex · line 152

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{prop} If $M$ and $M'$ are disciplined and compute the functions $f\colon \Nat^k \to \Nat$ and $f'\colon \Nat \to \Nat$, respectively, then $M \frown M'$ is disciplined and computes~$\comp{f}{f'}$. \end{prop}
~~~~

**Correction or proposal**

~~~~text
Assume $M$ and $M'$ have the same alphabet $\Sigma = \Sigma'$ (or explain how to pad transitions over $\Sigma \cup \Sigma'$).
~~~~

**Evidence**

~~~~text
Does not assume $M$ and $M'$ share the same alphabet (or extend their transitions to $\Sigma \cup \Sigma'$), so $M \frown M'$ may halt outside $h'$ on symbols in $\Sigma \setminus \Sigma'$. (If $\sigma \in \Sigma \setminus \Sigma'$, then in $M \frown M'$ the machine $M'$ has no transitions for $\sigma$ from non-halting states, violating the single halting state condition for disciplined machines.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L155)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1242 · ES-FORM-18-07, TR-CARRIED-ES-FORM-18-07 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/turing-machines/machines-computations/combining-machines.tex#L152)

## OLP-cddc9eb39cf

**Reported** · mathematics

content/turing-machines/machines-computations/combining-machines.tex · line 34

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\delta''(q,\sigma) = \begin{cases} \delta(q,\sigma) & \text{if $q \in Q$}\\ \delta'(q,\sigma) & \text{if $q \in Q'$}\\ \tuple{q_0', \sigma, \TMstay} & \text{if $q \in Q$ and $\delta(q,\sigma)$ is undefined} \end{cases}
~~~~

**Correction or proposal**

~~~~text
Restrict branch 1 to 'if $q \in Q$ and $\delta(q,\sigma)$ is defined'.
~~~~

**Evidence**

~~~~text
In the piecewise definition of $\delta''$, branch 1 has condition 'if $q \in Q$', overlapping branch 3 'if $q \in Q$ and $\delta(q,\sigma)$ is undefined', so both branches apply whenever M would halt. (When $q \in Q$ and $\delta(q,\sigma)$ is undefined, branch 1 sets $\delta''(q,\sigma)$ to undefined while branch 3 sets it to $\tuple{q_0', \sigma, \TMstay}$, making the piecewise definition contradictory unless branch 1 requires $\delta(q,\sigma)$ to be defined.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L39)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1240 · BN-SRC-171, EFR-337, FR-B-214, TR-CARRIED-BN-SRC-171 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/turing-machines/machines-computations/combining-machines.tex#L34)

## OLP-1261e1ffb3e

**Reported** · mathematics

content/turing-machines/machines-computations/combining-machines.tex · line 74

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\path (A) edge node {\TMtrans{\TMblank}{\TMstroke}{\TMstay}} (B) edge [loop above] node {\TMtrans{\TMstroke}{\TMstroke}{\TMright}} (B)
~~~~

**Correction or proposal**

~~~~text
Change '(B)' to '(A)' on the 'edge [loop above]' line in all three TikZ diagrams.
~~~~

**Evidence**

~~~~text
All three TikZ state diagrams (lines 75, 98, 128) give target node (B) instead of (A) on the 'loop above' edge from (A) ($q_0$). (In TikZ, '(A) edge [loop above] ... (B)' draws a transition from $q_0$ to $q_1$ rather than a self-loop on $q_0$ to scan the first block of strokes.)
~~~~

**Scope**  
Review-time pull request reference other lines (#475)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1241 · ES-FORM-18-05, TR-CARRIED-ES-FORM-18-05 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/turing-machines/machines-computations/combining-machines.tex#L74)

## OLP-09e08209f7d

**Reported** · mathematics

content/turing-machines/machines-computations/configuration.tex · line 42

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{defn}[Initial configuration] The \emph{initial configuration} of $M$ for input $I \in \Sigma^*$ is \[ \tuple{\TMendtape \frown I, 1, q_0}. \] \end{defn} \begin{explain} The~$\frown$ symbol is for \emph{concatenation}---the input string begins immediately to the left end marker. \end{explain}
~~~~

**Correction or proposal**

~~~~text
Use $\TMendtape \frown I \frown \TMblank$ (or $\TMendtape \frown \TMblank$ when $I$ is empty) and write 'immediately to the right of the left end marker'.
~~~~

**Evidence**

~~~~text
When $I$ is the empty string, $\len{\TMendtape \frown I} = 1$ violates $m < \len{C}$ for $m = 1$; also 'to the left end marker' omits 'right of'. (By the Configuration definition, $m < \len{C}$, which fails for $m = 1$ when $I = \emptyseq$ gives $\len{\TMendtape \frown I} = 1$; and the input starts to the right of $\TMendtape$.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L54)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1243 · FR-B-215, TR-CARRIED-FR-B-215 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/turing-machines/machines-computations/configuration.tex#L42)

## OLP-444ce24ea6b

**Reported** · mathematics

content/turing-machines/machines-computations/configuration.tex · line 51

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The \emph{initial configuration} of $M$ for input $I \in \Sigma^*$ is \[ \tuple{\TMendtape \frown I, 1, q_0}. \]
~~~~

**Correction or proposal**

~~~~text
For empty input $I = \Lambda$, define the initial configuration as $\tuple{\TMendtape \frown \TMblank, 1, q_0}$ (so square 1 is present in C).
~~~~

**Evidence**

~~~~text
Defines the initial configuration as $\tuple{\TMendtape \frown I, 1, q_0}$ for all $I \in \Sigma^*$, which fails the configuration definition when $I$ is the empty string. (Definition (Configuration) on L30 requires $m < \len{C}$. When $I$ is empty, $C = \TMendtape \frown I = \TMendtape$ has $\len{C} = 1$, violating $1 < 1$; thus $\tuple{\TMendtape, 1, q_0}$ is not a configuration.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L54)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1244 · BN-SRC-166, EFR-339, TR-CARRIED-BN-SRC-166 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/turing-machines/machines-computations/configuration.tex#L51)

## OLP-81120db3fc9

**Reported** · wording

content/turing-machines/machines-computations/configuration.tex · line 59

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The~$\frown$ symbol is for \emph{concatenation}---the input string begins immediately to the left end marker.
~~~~

**Correction or proposal**

~~~~text
Change to 'the input string begins immediately to the right of the left end marker.'
~~~~

**Evidence**

~~~~text
Says 'the input string begins immediately to the left end marker', omitting 'right of the' (and the BN note misread it as placing the input to the left of the end marker); either way the direction phrase is defective. (Checked upstream configuration.tex at a699128f (L59-60): 'begins immediately to the left end marker' is missing 'right of the', contradicting the one-way tape layout in L44-48 where the input begins to the right of $\TMendtape$.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L60)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1245 · BN-SRC-165, TR-CARRIED-BN-SRC-165 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/turing-machines/machines-computations/configuration.tex#L59)

## OLP-3e47240f216

**Reported** · mathematics

content/turing-machines/machines-computations/configuration.tex · line 85

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
A \emph{run of $M$ on input~$I$} is a sequence $C_i$ of configurations of $M$, where $C_0$ is the initial configuration of $M$ for input~$I$, and each $C_i$ yields $C_{i+1}$ in one step.
~~~~

**Correction or proposal**

~~~~text
Define a run as a finite or infinite sequence $C_i$ such that each $C_i$ (except the last, if finite) yields $C_{i+1}$ in one step.
~~~~

**Evidence**

~~~~text
Requires unconditionally that 'each $C_i$ yields $C_{i+1}$ in one step' without permitting finite sequences ending at a halting configuration. (If M halts at $C_k$ because $\delta(q,\sigma)$ is undefined (L89-91), then $C_k$ yields no $C_{k+1}$, so literally no sequence satisfying 'each $C_i$ yields $C_{i+1}$' exists for a halting computation.)
~~~~

**Scope**  
Review-time pull request reference other lines (#475)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1246 · BN-SRC-167, ES-FORM-18-08, TR-CARRIED-BN-SRC-167 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/turing-machines/machines-computations/configuration.tex#L85)

## OLP-aa488ea98d3

**Reported** · mathematics

content/turing-machines/machines-computations/configuration.tex · line 90

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
In that case, the \emph{output} of~$M$ for input~$I$ is~$O$, where $O$ is a string of symbols not ending in~$\TMblank$ such that $C = \TMendtape \concat O \concat \TMblank^j$ for some~$j \in \Nat$.
~~~~

**Correction or proposal**

~~~~text
Specify that $O$ is the output if such a string exists (i.e., if square 0 still contains $\TMendtape$), and otherwise the output is undefined/absent.
~~~~

**Evidence**

~~~~text
Unconditionally defines the output $O$ of any halting run via $C = \TMendtape \concat O \concat \TMblank^j$, even though general Turing machines may overwrite $\TMendtape$ on square 0. (As disciplined-machines.tex (L18-20) explicitly confirms, general TMs are allowed to erase $\TMendtape$ on square 0; if $C$ begins with a symbol other than $\TMendtape$, no string $O$ satisfies $C = \TMendtape \concat O \concat \TMblank^j$.)
~~~~

**Scope**  
Review-time pull request reference other lines (#475)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1247 · BN-SRC-168, ES-FORM-18-09, TR-CARRIED-BN-SRC-168 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/turing-machines/machines-computations/configuration.tex#L90)

## OLP-088fdef7891

**Reported** · mathematics

content/turing-machines/machines-computations/disciplined-machines.tex · line 44

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
For instance, if the Turing machine halts and is not on square~$1$, we can add some instructions to make the head move left until it finds the tape-end marker, then move one square to the right, then halt.
~~~~

**Correction or proposal**

~~~~text
Note that this assumes $\TMendtape$ has been preserved on square $0$ and does not appear elsewhere on the tape.
~~~~

**Evidence**

~~~~text
Moving left until finding $\TMendtape$ only locates square $0$ after ensuring the machine neither erased $\TMendtape$ on square $0$ nor wrote $\TMendtape$ elsewhere. (If an arbitrary machine overwrote square $0$ or wrote $\TMendtape$ on a square $> 0$, scanning left for $\TMendtape$ would either stop early or never find it.)
~~~~

**Scope**  
Review-time pull request reference other lines (#475)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1248 · ES-FORM-18-10 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/turing-machines/machines-computations/disciplined-machines.tex#L44)

## OLP-48c4bdeb830

**Reported** · mathematics

content/turing-machines/machines-computations/disciplined-machines.tex · line 53

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
In \olref{fig:adder-disc}, we turn the addition machine from \olref[una]{ex:adder} into a disciplined machine.
~~~~

**Correction or proposal**

~~~~text
Clarify that \olref{fig:adder-disc} handles numeric inputs and requires additional transitions for arbitrary inputs to satisfy every clause of \olref{defn:disciplined}.
~~~~

**Evidence**

~~~~text
Claims \olref{fig:adder-disc} is a disciplined machine, though it lacks transitions for non-numeric inputs (e.g. $\TMblank$ in $q_2$) where it halts outside $h$. (On $\TMendtape$ in $q_0$ or $\TMblank$ in $q_2$, the machine halts in $q_0$ or $q_2 \neq h$, violating clause 1 of \olref{defn:disciplined}.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L54)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1249 · ES-FORM-18-11 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/turing-machines/machines-computations/disciplined-machines.tex#L53)

## OLP-0632cdc805a

**Reported** · mathematics

content/turing-machines/machines-computations/disciplined-machines.tex · line 66

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\path (A) edge node {\TMtrans{\TMblank}{\TMstroke}{\TMstay}} (B) edge [loop below] node {\TMtrans{\TMstroke}{\TMstroke}{\TMright}} (B)
~~~~

**Correction or proposal**

~~~~text
Change '(B)' to '(A)' on the 'edge [loop below]' line.
~~~~

**Evidence**

~~~~text
The TikZ diagram in \olref{fig:adder-disc} has target (B) instead of (A) on the 'loop below' edge from (A) ($q_0$). (With target (B), scanning $\TMstroke$ in $q_0$ jumps to $q_1$ instead of looping in $q_0$ across the first block of strokes.)
~~~~

**Scope**  
Review-time pull request reference other lines (#475)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1250 · ES-FORM-18-12 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/turing-machines/machines-computations/disciplined-machines.tex#L66)

## OLP-e9d4e148eed

**Reported** · mathematics

content/turing-machines/machines-computations/disciplined-machines.tex · line 92

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Find a disciplined machine which, when started on input $\TMstroke^n$ produces output $\TMstroke^n \concat \TMblank \concat \TMstroke^n$.
~~~~

**Correction or proposal**

~~~~text
Restrict to $n > 0$ (and specify empty output for $n = 0$).
~~~~

**Evidence**

~~~~text
Does not restrict to $n > 0$, even though for $n = 0$ the string $\TMstroke^0 \concat \TMblank \concat \TMstroke^0 = \TMblank$ ends in $\TMblank$ and cannot be an output. (By \olref[con]{defn:run-output}, a Turing machine output cannot end in $\TMblank$, so $\TMblank$ is impossible as an output.)
~~~~

**Scope**  
Review-time pull request reference other lines (#475)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1251 · ES-FORM-18-13 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/turing-machines/machines-computations/disciplined-machines.tex#L92)

## OLP-b07c73a7d00

**Reported** · wording

content/turing-machines/machines-computations/introduction.tex · line 118

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
seven years before Turing and his colleagues at Bletchley Park built the code-breaking Colossus (1943), nine years before the American ENIAC (1945), twelve years before the first British general purpose computer---the Manchester Small-Scale Experimental Machine---was built in Manchester (1948), and thirteen years before the Americans first tested the BINAC (1949). The Manchester SSEM has the distinction of being the first stored-program computer---previous machines had to be rewired by hand for each new task.
~~~~

**Correction or proposal**

~~~~text
Credit Tommy Flowers for building Colossus for Bletchley Park, and note that previous machines read programs from punched tape or had to be rewired by hand.
~~~~

**Evidence**

~~~~text
Contains two historical inaccuracies: attributing the building of Colossus to Turing and his colleagues at Bletchley Park (it was designed and built by Tommy Flowers at Dollis Hill for Bletchley Park), and claiming all previous machines had to be rewired by hand (ignoring punched-tape machines such as Zuse's Z3). (Historically verified: Tommy Flowers designed and built Colossus (1943) for Max Newman's section at Bletchley Park (Turing did not build Colossus), and Konrad Zuse's Z3 (1941, mentioned two lines earlier) read programs from punched film tape rather than being rewired by hand.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L119)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1253 · EFR-344, FR-B-217, TR-CARRIED-EFR-344 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/turing-machines/machines-computations/introduction.tex#L118)

## OLP-868f19d0dbe

**Reported** · wording

content/turing-machines/machines-computations/introduction.tex · line 119

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
(by the German Konrad Zuse in his parent's living room)
~~~~

**Correction or proposal**

~~~~text
Change 'parent's' to 'parents''.
~~~~

**Evidence**

~~~~text
Uses singular possessive 'parent's' instead of plural possessive 'parents''. (Checked upstream introduction.tex at a699128f (L119): still reads 'his parent's living room' instead of 'his parents' living room'.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L119)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1254 · EFR-343, FR-B-216, TR-CARRIED-EFR-343 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/turing-machines/machines-computations/introduction.tex#L119)

## OLP-693925babfe

**Reported** · mathematics

content/turing-machines/machines-computations/introduction.tex · line 42

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
At the outset, the head scans the leftmost square and in a specified \emph{initial state}.
~~~~

**Correction or proposal**

~~~~text
State that the head initially scans the leftmost square of the input (to the right of $\TMendtape$) and is in a specified initial state.
~~~~

**Evidence**

~~~~text
States that the head initially scans the leftmost square (which L39-40 just said contains $\TMendtape$), contradicting the chapter's formal initial configuration where the head starts on square 1 (the first input square to the right of $\TMendtape$); also omits the verb 'is' before 'in a specified initial state'. (Compare L39-40 ('leftmost square, which contains $\TMendtape$') with configuration.tex L46-48 & L54 ('scanning the leftmost square of the input (i.e., the square to the right of the left end marker)', $\tuple{\TMendtape \frown I, 1, q_0}$).)
~~~~

**Scope**  
Review-time pull request reference other lines (#475)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1252 · BN-SRC-162, EFR-345, FR-B-218, TR-CARRIED-BN-SRC-162 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/turing-machines/machines-computations/introduction.tex#L42)

## OLP-0c614acee0a

**Reported** · notation

content/turing-machines/machines-computations/representing-tms.tex · line 177

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{tabular}{lllll} \cline{2-4} \multicolumn{1}{l|}{} & \multicolumn{1}{c|}{$\TMblank$} & \multicolumn{1}{c|}{$\TMstroke$} & \multicolumn{1}{c|}{$\TMendtape$} & \\ \cline{1-4} \multicolumn{1}{|l|}{$q_0$} & \multicolumn{1}{l|}{} & \multicolumn{1}{l|}{\TMtrans{\TMstroke}{q_1}{\TMright}} & \multicolumn{1}{l|}{\phantom{\TMtrans{\TMstroke}{q_1}{\TMright}}} & \\ \cline{1-4} \multicolumn{1}{|l|}{$q_1$} & \multicolumn{1}{l|}{\TMtrans{\TMblank}{q_1}{\TMright}} & \multicolumn{1}{l|}{\TMtrans{\TMstroke}{q_0}{\TMright}} & \multicolumn{1}{l|}{\phantom{\TMtrans{\TMstroke}{q_1}{\TMright}}} & \\ \cline{1-4} \end{tabular}
~~~~

**Correction or proposal**

~~~~text
Change the three cells to \TMtrans{q_1}{\TMstroke}{\TMright}, \TMtrans{q_1}{\TMblank}{\TMright}, and \TMtrans{q_0}{\TMstroke}{\TMright}.
~~~~

**Evidence**

~~~~text
All three populated cells of the even-machine table reverse the order of the first two fields (new symbol before new state), contradicting the preceding specification 'new state, new symbol, and direction of movement' and the transition function on L59-63. (open-logic-config.sty L1041 defines \TMtrans{#1}{#2}{#3} as '#1, #2, #3', so L191-194 typeset '|, q_1, R' etc., reversing the 'new state, new symbol, and direction' order defined on L173 and L59-63.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L173)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1257 · BN-SRC-164, EFR-346 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/turing-machines/machines-computations/representing-tms.tex#L177)

## OLP-d4e6615ee86

**Reported** · wording

content/turing-machines/machines-computations/representing-tms.tex · line 69

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
For any machine and input, it is possible to trace through the \emph{configurations} of the machine in order to determine the output.
~~~~

**Correction or proposal**

~~~~text
Qualify with 'and, if the machine halts, determine the output'.
~~~~

**Evidence**

~~~~text
States unconditionally that tracing configurations determines the output, ignoring non-halting machines which have no output. (The immediately preceding sentence notes that machines may run indefinitely, in which case there is no output and tracing never terminates.)
~~~~

**Scope**  
Review-time pull request reference other lines (#475)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1255 · ES-FORM-18-14 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/turing-machines/machines-computations/representing-tms.tex#L69)

## OLP-ed2fa4e2a07

**Reported** · notation

content/turing-machines/machines-computations/representing-tms.tex · line 87

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
As can be seen, the machine starts in state one, scanning the leftmost~$\TMstroke$.
~~~~

**Correction or proposal**

~~~~text
Replace 'state one' with 'state~$q_0$' (or 'state zero').
~~~~

**Evidence**

~~~~text
Calls the initial state 'state one', contradicting the preceding sentence, the displayed configuration subscript 0, and the next sentence's transition $\delta(q_0, \TMstroke)$. (L82 states 'starts in state~$q_0$', L85 displays '$\TMendtape \TMstroke_0 \dots$', and L91 applies '$\delta(q_0, \TMstroke)$'; saying 'state one' on L88 is a clear slip.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L88)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1256 · BN-SRC-163, FR-B-219 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/turing-machines/machines-computations/representing-tms.tex#L87)

## OLP-89e596a614e

**Reported** · mathematics

content/turing-machines/machines-computations/unary-numbers.tex · line 232

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
$M$ does not halt at all, or with an output that is not a single block of~$\TMstroke$'s if $f(n_1, \dots, n_k)$ is undefined.
~~~~

**Correction or proposal**

~~~~text
Write '$M$ does not halt at all, or halts with no defined output or with an output that is not a single block of~$\TMstroke$'s'.
~~~~

**Evidence**

~~~~text
Omits the case where $M$ halts with no defined output (which happens if a non-disciplined TM overwrites $\TMendtape$ on square 0, per BN-SRC-168) and omits the verb 'halts' before 'with an output'. (Under configuration.tex (L91-94) and disciplined-machines.tex (L18-20), a non-disciplined TM can erase $\TMendtape$ and halt with no string $O$ satisfying $C = \TMendtape \concat O \concat \TMblank^j$; also 'does not halt at all, or with an output' lacks the verb 'halts'.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L232)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1259 · BN-SRC-173 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/turing-machines/machines-computations/unary-numbers.tex#L232)

## OLP-b1cb7944787

**Reported** · mathematics

content/turing-machines/machines-computations/unary-numbers.tex · line 55

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\path (A) edge node {\TMtrans{\TMblank}{\TMstroke}{\TMstay}} (B) edge [loop above] node {\TMtrans{\TMstroke}{\TMstroke}{\TMright}} (B)
~~~~

**Correction or proposal**

~~~~text
Change '(B)' to '(A)' on the 'edge [loop above]' line.
~~~~

**Evidence**

~~~~text
The TikZ state diagram in \olref{fig:adder} gives target (B) instead of (A) on the 'loop above' edge from (A) ($q_0$). (Scanning $\TMstroke$ in $q_0$ must self-loop on $q_0$ (A) to traverse the first block, not transition to $q_1$ (B).)
~~~~

**Scope**  
Review-time pull request reference other lines (#475)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1258 · ES-FORM-18-16 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/turing-machines/machines-computations/unary-numbers.tex#L55)

## OLP-57d9a1e6323

**Reported** · mathematics

content/turing-machines/machines-computations/variants.tex · line 51

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
we could simulate the behavior of a Turing machine that halts when it attempts to move left from square~$0$ by deleting every transition $\delta(q,\TMendtape) = \tuple{q',\sigma,\TMleft}$---then instead of attempting to move left on~$\TMendtape$ the machine halts.\footnote{This doesn't \emph{quite} work, since nothing prevents us from writing and reading $\TMendtape$ on squares other than square~$0$ (see \olref[una]{ex:mover}). We can get around that by adding a second~$\TMendtape'$ symbol to use instead for such a purpose.}
~~~~

**Correction or proposal**

~~~~text
Also ensure the simulated machine never overwrites the square-0 boundary marker (e.g., track square-0 contents via distinct states or reserve a never-overwritten boundary marker on square 0).
~~~~

**Evidence**

~~~~text
Even after introducing $\TMendtape'$ for internal uses, deleting $\delta(q,\TMendtape) = \tuple{q',\sigma,\TMleft}$ fails to simulate halt-on-left-from-square-0 if the simulated TM overwrites $\TMendtape$ on square 0 with another symbol and subsequently tries to move left from square 0. (Take a TM that moves left to square 0, writes $\TMblank$ over $\TMendtape$, stays put, and then executes $\delta(q, \TMblank) = \tuple{q', \TMblank, \TMleft}$: the halt-on-fall-off machine halts, whereas the proposed simulator keeps $\delta(q, \TMblank)$ and loops on square 0.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L53)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1260 · BN-SRC-174, TR-CARRIED-BN-SRC-174 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/turing-machines/machines-computations/variants.tex#L51)

## OLP-79388a59e94

**Reported** · wording

content/turing-machines/undecidability/decision-problem.tex · line 30

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
proved that the function~$h(e,w)$ that halts with output~$1$ if the
~~~~

**Correction or proposal**

~~~~text
Change 'halts with output 1' to 'takes value 1' (or 'is 1').
~~~~

**Evidence**

~~~~text
Says the function h(e,w) 'halts with output 1' rather than having value 1 (machines halt, functions take values).
~~~~

**Scope**  
Review-time pull request reference yes (#475 L30)

**Attribution**  
tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1261 · GEMINI-TR-EF-022 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/turing-machines/undecidability/decision-problem.tex#L30)

## OLP-209bfd3e46e

**Reported** · wording

content/turing-machines/undecidability/enumerating-tms.tex · line 148

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
You may define your own notion of ``standard'' machine, but say something about why every Turing machine can be computed by a ``standard'' machine in your new sense.
~~~~

**Correction or proposal**

~~~~text
Replace 'every Turing machine can be computed by' with 'every Turing machine can be simulated by' (or 'every Turing computable function can be computed by').
~~~~

**Evidence**

~~~~text
Says every Turing machine can be 'computed by' a standard machine, whereas Turing machines compute functions (or simulate/are equivalent to other Turing machines), not Turing machines themselves. (Checked upstream enumerating-tms.tex at a699128f (L149): still says 'why every Turing machine can be computed by a ``standard'' machine', contrasting with L133 ('every Turing computable function is computed by a standard Turing machine').)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L149)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1262 · BN-SRC-175 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/turing-machines/undecidability/enumerating-tms.tex#L148)

## OLP-1bffc4a973c

**Reported** · notation

content/turing-machines/undecidability/halting-problem.tex · line 15

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
place in the enumeration $M_1$, $M_2$, $M_3$, \dots{} of Turing machine
~~~~

**Correction or proposal**

~~~~text
Start enumeration at M_0 or restrict indices to positive integers.
~~~~

**Evidence**

~~~~text
Starts Turing machine enumeration at M_1 while halting function h(e,n) takes indices e in N including 0. (N includes 0, whereas the displayed list starts at M_1.)
~~~~

**Scope**  
Review-time pull request reference other lines (#475)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1263 · ES-RES-031 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/turing-machines/undecidability/halting-problem.tex#L15)

## OLP-6bed936bd19

**Reported** · mathematics

content/turing-machines/undecidability/representing-tms.tex · line 111

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
For the following, let $!A(x, y)$ be the conjunction of all !!{sentence}s of the form \[ \lforall[z][ (((z < x \lor x < z) \land \Obj S_\sigma(z, y)) \lif \Obj S_\sigma(z, y'))] \]
~~~~

**Correction or proposal**

~~~~text
Replace '!!{sentence}s' with '!!{formula}s' on L114.
~~~~

**Evidence**

~~~~text
Calls the frame formulas with free variables $x$ and $y$ '!!{sentence}s' instead of '!!{formula}s'. (In the displayed expression on L117-119, only $z$ is quantified while $x$ and $y$ occur free, so it is an open formula, not a sentence.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L114)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1264 · BN-SRC-178, FR-B-221, TR-CARRIED-BN-SRC-178 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/turing-machines/undecidability/representing-tms.tex#L111)

## OLP-9d3e48c3f14

**Reported** · mathematics

content/turing-machines/undecidability/representing-tms.tex · line 114

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
let $!A(x, y)$ be the conjunction of all !!{sentence}s of the form
~~~~

**Correction or proposal**

~~~~text
Use '!!{formula}s' instead of '!!{sentence}s'.
~~~~

**Evidence**

~~~~text
ERRATA_APPLIED record for BN-SRC-178 misclassifying open formulas with free variables $x, y$ as sentences. (At a699128f (L114), upstream still writes 'all !!{sentence}s'.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L114)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1265 · EFR-353, TR-CARRIED-EFR-353 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/turing-machines/undecidability/representing-tms.tex#L114)

## OLP-9daf4087fae

**Reported** · mathematics

content/turing-machines/undecidability/representing-tms.tex · line 141

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
& \lforall[x][\lforall[y][ ((\Obj Q_{q_i}(x', y) \land \Obj S_{\sigma}(x', y)) \lif {}]]\\ & \qquad (\Obj Q_{q_j}(x, y') \land \Obj S_{\sigma'}(x', y') \land !A(x, y))) \land {}\\
~~~~

**Correction or proposal**

~~~~text
Replace $!A(x, y)$ with $!A(x', y)$.
~~~~

**Evidence**

~~~~text
Writes $!A(x, y)$ instead of $!A(x', y)$ in the left-move transition axiom (while the 'ofter' typo on line 166 was fixed upstream in 6287140). (The instruction scans and writes on square $x'$, so the frame formula preserving all squares other than the written square must exclude $x'$, not $x$.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L145)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1266 · FR-B-222, TR-CARRIED-FR-B-222 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/turing-machines/undecidability/representing-tms.tex#L141)

## OLP-7078b7fe942

**Reported** · mathematics

content/turing-machines/undecidability/representing-tms.tex · line 144

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
(\Obj Q_{q_j}(x, y') \land \Obj S_{\sigma'}(x', y') \land !A(x, y))) \land {}
~~~~

**Correction or proposal**

~~~~text
Replace $!A(x, y)$ with $!A(x', y)$ on L145.
~~~~

**Evidence**

~~~~text
In the first branch of the left-move transition axiom (rep-left), uses $!A(x, y)$ (preserving all squares except the new head square $x$) instead of $!A(x', y)$ (preserving all squares except the written square $x'$). (The transition reads and writes on square $x'$ (L143-144) and moves the head to square $x$; $!A(x, y)$ wrongly forces square $x'$ to keep its old symbol $\sigma$ while failing to preserve the symbol on square $x$.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L145)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1267 · BN-SRC-179, EFR-354, TR-CARRIED-BN-SRC-179 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/turing-machines/undecidability/representing-tms.tex#L144)

## OLP-9a2e845fc30

**Reported** · mathematics

content/turing-machines/undecidability/trakhtenbrot.tex · line 114

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
& \lforall[x][\lforall[y][ ((\Obj Q_{q_i}(x', y) \land \Obj S_{\sigma}(x', y)) \lif {}]]\\ & \qquad (\Obj Q_{q_j}(x, y') \land \Obj S_{\sigma'}(x', y') \land !A(x, y))) \land {}\\
~~~~

**Correction or proposal**

~~~~text
Replace '$!A(x, y))) \land {}$' with '$!A(x', y) \land !B(y'))) \land {}$'.
~~~~

**Evidence**

~~~~text
In the positive-position left-move conjunct of $!T'(M, w)$, writes $!A(x, y)$ instead of $!A(x', y)$ and omits $\land !B(y')$. (Square $x'$ is the written square (not $x$), and line 135 states that $!B(y')$ is appended to every transition axiom.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L118)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1269 · FR-B-222, TR-CARRIED-FR-B-222 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/turing-machines/undecidability/trakhtenbrot.tex#L114)

## OLP-2904a89f2a2

**Reported** · mathematics

content/turing-machines/undecidability/trakhtenbrot.tex · line 117

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
(\Obj Q_{q_j}(x, y') \land \Obj S_{\sigma'}(x', y') \land !A(x, y))) \land {}
~~~~

**Correction or proposal**

~~~~text
Replace `!A(x, y)))` with `!A(x', y) \land !B(y')))` on L118.
~~~~

**Evidence**

~~~~text
In the first branch of the strengthened left-move axiom (L118), repeats the wrong frame condition $!A(x, y)$ instead of $!A(x', y)$ and omits the freshness conjunct $\land !B(y')$. (Omitting $!B(y')$ contradicts L134-135 ('except we add $!B(y')$ at the end') and breaks lem:sat-halts whenever a non-halting run makes a left move; $!A(x, y)$ also fails to exclude the written square $x'$.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L118)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1270 · BN-SRC-192, EFR-354, TR-CARRIED-BN-SRC-192 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/turing-machines/undecidability/trakhtenbrot.tex#L117)

## OLP-1e17871be1f

**Reported** · mathematics

content/turing-machines/undecidability/trakhtenbrot.tex · line 164

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Let $\Struct{M'}$ be as in the proof of \olref[ver]{lem:halt-if-valid}, except \begin{align*} \Domain{M'} & = \{0, \dots, n\},\\ \Assign{\prime}{M'}(x) & = \begin{cases} x + 1 &\text{if $x < n$}\\ n &\text{otherwise,} \end{cases} \\ \tuple{x,y} \in \Assign{<}{M'} &\text{iff $x < y$ or $x = y = n$,} \end{align*} where $n = \max(k,\len{w})$ and $k$~is the least number such that $M$ started on input~$w$ has halted after~$k$ steps.
~~~~

**Correction or proposal**

~~~~text
Set $n = \max(k, \len{w}) + 1$ in both the prose explanation (L36-37) and the proof of lem:halts-sat (L182).
~~~~

**Evidence**

~~~~text
Sets $n = \max(k, \len{w})$, which is too small by 1: (a) starting on square 1, after $k$ right moves the head reaches square $k+1$, and (b) when $n = k$, $\tuple{n, n} \in \Assign{<}{M'}$ falsifies $!B(\num{k})$ in the final transition of $!T'(M,w)$. (For $w = \emptyseq$ and $k = 1$ (one right move to square 2 then halt), $n = \max(1,0) = 1$ gives $\Domain{M'} = \{0, 1\}$ where $\tuple{1,1} \in \Assign{<}{M'}$ violates $!B(\num{1}) \equiv \forall x(x < \num{1} \to x \neq \num{1})$, and square 2 collapses onto 1.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L182)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1271 · BN-SRC-190, EFR-356, TR-CARRIED-BN-SRC-190 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/turing-machines/undecidability/trakhtenbrot.tex#L164)

## OLP-55f646dbf31

**Reported** · mathematics

content/turing-machines/undecidability/trakhtenbrot.tex · line 182

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
where $n = \max(k,\len{w})$ and $k$~is the least number such that $M$ started on input~$w$ has halted after~$k$ steps.
~~~~

**Correction or proposal**

~~~~text
Take $n = \max(k, \len{w}) + 1$ in both the introduction (line 37) and the proof of \olref{lem:halts-sat} (line 182).
~~~~

**Evidence**

~~~~text
Sets $n = \max(k, \len{w})$ (both here and on lines 36--37) instead of $\max(k, \len{w}) + 1$, making $!B(\num{k})$ false when $k = n$ since $n < n$ in $\Struct{M'}$. (In $\Struct{M'}$, $\tuple{n, n} \in \Assign{<}{M'}$, so $!B(\num{n})$ fails; when $k = n$ (and $k > 0$), the transition at step $k-1$ entails $!B(\num{k}) = !B(\num{n})$, refuting $\Sat{M'}{!T'(M,w)}$.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L182)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1272 · FR-B-223, TR-CARRIED-FR-B-223 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/turing-machines/undecidability/trakhtenbrot.tex#L182)

## OLP-89ea58f8144

**Reported** · mathematics

content/turing-machines/undecidability/trakhtenbrot.tex · line 188

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Complete the proof of \olref[tur][und][tra]{lem:halts-sat} by proving that $\Sat{M'}{!T(M,w) \land E(M,w)}$.
~~~~

**Correction or proposal**

~~~~text
Change `$\Sat{M'}{!T(M,w) \land E(M,w)}$` to `$\Sat{M'}{!T'(M,w) \land !E(M,w)}$`.
~~~~

**Evidence**

~~~~text
The exercise for lem:halts-sat writes `$!T(M,w) \land E(M,w)$`, missing both the prime on `$!T'$` and the `!` prefix on `$!E$`. (Lemma lem:halts-sat (L166) and its proof (L184) concern `$!T'(M,w) \land !E(M,w)$`, not `$!T(M,w) \land E(M,w)$`.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L189)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1273 · BN-SRC-194, TR-CARRIED-BN-SRC-194 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/turing-machines/undecidability/trakhtenbrot.tex#L188)

## OLP-05e985cc711

**Reported** · mathematics

content/turing-machines/undecidability/trakhtenbrot.tex · line 200

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
So assume $\Struct{M}$ is a model of~$!T(M,w) \land !E(M, w)$. We have to show that it cannot be finite.
~~~~

**Correction or proposal**

~~~~text
Replace `$!T(M,w) \land !E(M, w)$` with `$!T'(M,w) \land !E(M, w)$` on L200.
~~~~

**Evidence**

~~~~text
In the proof of lem:sat-halts, assumes $\Struct{M}$ is a model of the unstrengthened `$!T(M,w) \land !E(M, w)$` instead of `$!T'(M,w) \land !E(M, w)$`. (L55-64 explicitly showed `$!T(M,w) \land !E(M,w)$` CAN have a finite model for a non-halting TM; the contrapositive of lem:sat-halts (L193, L199, L214) requires `$!T'(M,w) \land !E(M,w)$`.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L200)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1274 · BN-SRC-195, EFR-357, TR-CARRIED-BN-SRC-195 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/turing-machines/undecidability/trakhtenbrot.tex#L200)

## OLP-b32cf0835cb

**Reported** · mathematics

content/turing-machines/undecidability/trakhtenbrot.tex · line 203

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
We can prove, just like in \olref[ver]{lem:config}, that if~$M$, started on input~$w$, has not halted after~$n$ steps, then $!T'(M,w) \Entails !C(M, w, n) \land !B(\num{n})$. Since $M$ started on input~$w$ does not halt, $!T'(M,w) \Entails !C(M, w, n) \land !B(\num{n})$ for all~$n \in \Nat$.
~~~~

**Correction or proposal**

~~~~text
Restrict the $!B(\num{n})$ entailment to positive $n$ ($n > 0$, where $M$ has not halted before step $n$), which still proves all $\num{k}$ for $k < n$ have distinct denotations.
~~~~

**Evidence**

~~~~text
Claims $!T'(M,w) \Entails !B(\num{n})$ for all $n \in \Nat$ including $n = 0$, even though $!B(y')$ appears only in transition consequents (for $n \ge 1$) and $!B(\num{0})$ is not entailed by $!T'(M,w)$. (Countermodel at $n = 0$: take domain $\Nat$ with standard $0, \prime$, $<^M = \{(a,b): a < b\} \cup \{(0,0)\}$, and standard tape/state predicates (adding $\Obj S_\TMblank(0,0)$ if $w=\emptyseq$). It satisfies transitivity, $\forall x(x < x')$, input axioms, and $!B(\num{m})$ for every $m \ge 1$, hence all of $!T'(M,w)$, yet $0 <^M 0$ falsifies $!B(\num{0})$.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L205)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1275 · BN-SRC-196, TR-CARRIED-BN-SRC-196 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/turing-machines/undecidability/trakhtenbrot.tex#L203)

## OLP-455e4175cac

**Reported** · mathematics

content/turing-machines/undecidability/trakhtenbrot.tex · line 239

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{cor}\ollabel{cor:fproof-incomp}% There can be no !!{derivation} system that is sound and complete for \emph{finite} validity, i.e., !!a{derivation} system which has $\Proves !B$ iff $\Sat{M}{!B}$ for every finite !!{structure}~$\Struct{M}$. \end{cor}
~~~~

**Correction or proposal**

~~~~text
Specify an effective (effectively enumerable) derivation system in \olref{cor:fproof-incomp} and include 'sound and complete' and effectiveness in the exercise on line 255.
~~~~

**Evidence**

~~~~text
Omits that the derivation system must have effectively enumerable derivations (and the following exercise on L255 omits 'sound and complete' as well). (Taking all finitely valid sentences as axioms yields a (non-effective) sound and complete system; the undecidability argument requires enumerability of derivations.)
~~~~

**Scope**  
Review-time pull request reference other lines (#475)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1276 · ES-FORM-18-17, TR-CARRIED-ES-FORM-18-17 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/turing-machines/undecidability/trakhtenbrot.tex#L239)

## OLP-b2396a0f2a9

**Reported** · notation

content/turing-machines/undecidability/trakhtenbrot.tex · line 68

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
single state $q_0$ and single instruction $\delta(q_0,\TMblank) = \tuple{q,\TMblank,\TMstay}$. Let $\Domain{M''} = \{0, 1, 2\}$, $\Assign{\prime}{M''}(0) = \Assign{\prime}{M'}(1) = 1$
~~~~

**Correction or proposal**

~~~~text
Replace $q$ with $q_0$ on L70 and $M'$ with $M''$ on L72.
~~~~

**Evidence**

~~~~text
Contains two typos in the exercise: writes $\tuple{q,\TMblank,\TMstay}$ instead of $\tuple{q_0,\TMblank,\TMstay}$ (when $q_0$ is the sole state), and writes $\Assign{\prime}{M'}(1)$ instead of $\Assign{\prime}{M''}(1)$. (Compare L59 ($\delta(q_0,\TMblank) = \tuple{q_0,\TMblank,\TMstay}$) and L71-73 (all other clauses define $\Struct{M''}$); both $q$ and $M'$ on L70 and L72 are clear typos.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L70)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1268 · BN-SRC-191, FR-B-224, TR-CARRIED-BN-SRC-191 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/turing-machines/undecidability/trakhtenbrot.tex#L68)

## OLP-578d9f30513

**Reported** · mathematics

content/turing-machines/undecidability/universal-tm.tex · line 111

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item Move to the place where it records the ``tape position'' and erase a~$\TMstroke$ or add a~$\TMstroke$ (if the instruction says to move left or right, respectively).
~~~~

**Correction or proposal**

~~~~text
Specify that erasing occurs only if $k > 0$ (staying at $k = 0$ on a left move and leaving $k$ unchanged on $\TMstay$), and append a coded $\TMblank$ block whenever $k$ moves past the represented tape.
~~~~

**Evidence**

~~~~text
Step 6 omits the boundary cases $k = 0$ on a left move, stationary moves ($\TMstay$), and extending the simulated tape with a coded blank when moving right past the last block. (A machine moving left from square $0$ stays on square $0$, a $\TMstay$ instruction leaves $k$ unchanged, and moving right past the last represented block requires adding a $\TMblank$ block.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L112)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1282 · ES-FORM-18-23 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/turing-machines/undecidability/universal-tm.tex#L111)

## OLP-f85aa88b618

**Reported** · mathematics

content/turing-machines/undecidability/universal-tm.tex · line 124

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
For each block of three~$\TMstroke$'s (representing a~$\TMstroke$ on $M_e$'s tape), it writes a $\TMstroke$ on the left end of its own tape, and successively erases the ``tape.'' When this is done, $U$'s~tape contains a single block of~$\TMstroke$'s of length~$m$. If $U$ encounters something other than a block of three~$\TMstroke$'s on the ``tape,'' it immediately halts.
~~~~

**Correction or proposal**

~~~~text
First discard the square-$0$ block and trailing coded-$\TMblank$ blocks, decode remaining three-$\TMstroke$ blocks (including empty output for $0$), and only treat another remaining block as non-numerical output.
~~~~

**Evidence**

~~~~text
Treating any block on the simulated 'tape' other than three $\TMstroke$'s as an immediate non-numerical halt fails on square $0$ (single $\TMstroke$ for $\TMendtape$) and trailing blanks (two $\TMstroke$'s for $\TMblank$). (Every simulated tape begins with $\TMstroke$ (coding $\TMendtape$) and may end with $\TMstroke\TMstroke$ (coding $\TMblank$), so halting on any non-triple block breaks even valid numerical outputs.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L123)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1283 · ES-FORM-18-24 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/turing-machines/undecidability/universal-tm.tex#L124)

## OLP-6905ba6f17d

**Reported** · notation

content/turing-machines/undecidability/universal-tm.tex · line 20

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If we fix one such enumeration, it now makes sense to talk of the $1$st, $2$nd, \dots, $e$th Turing machine.
~~~~

**Correction or proposal**

~~~~text
Include $0$th ('the $0$th, $1$st, $2$nd, \dots, $e$th Turing machine').
~~~~

**Evidence**

~~~~text
Starts indexing at $1$st, $2$nd even though line 17 enumerates descriptions from $\Nat$ (starting at $0$) and \olref{thm:universal-tm} takes $e \in \Nat$. ($\Nat$ includes $0$, and \olref{thm:universal-tm} defines $f \colon \Nat \times \Nat \pto \Nat$ using $M_e$ for all $e \in \Nat$.)
~~~~

**Scope**  
Review-time pull request reference other lines (#475)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1277 · ES-FORM-18-18 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/turing-machines/undecidability/universal-tm.tex#L20)

## OLP-868c663171d

**Reported** · wording

content/turing-machines/undecidability/universal-tm.tex · line 71

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
To actually produce~$U$ is basically impossible, since it is an extremely complicated machine.
~~~~

**Correction or proposal**

~~~~text
Soften to 'Writing out all instructions of $U$ in detail would be very tedious'.
~~~~

**Evidence**

~~~~text
Overstates that producing a universal Turing machine $U$ is 'basically impossible', when explicit constructions exist and writing it out is merely tedious. (Explicit universal Turing machines have been constructed since Turing (1936), including small ones by Minsky and Rogozhin.)
~~~~

**Scope**  
Review-time pull request reference other lines (#475)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1278 · ES-FORM-18-19 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/turing-machines/undecidability/universal-tm.tex#L71)

## OLP-a46602ec103

**Reported** · notation

content/turing-machines/undecidability/universal-tm.tex · line 73

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
When it starts, $U$'s tape contains a block of $e$ $\TMstroke$'s followed by a block of $n$~$\TMstroke$'s.
~~~~

**Correction or proposal**

~~~~text
Add 'separated by a $\TMblank$'.
~~~~

**Evidence**

~~~~text
Omits that the two unary input blocks of $e$ and $n$ strokes are separated by a $\TMblank$. (By the unary input convention in unary-numbers.tex, $\tuple{e, n}$ is written as $\TMstroke^e \TMblank \TMstroke^n$; without $\TMblank$, $e$ and $n$ cannot be separated.)
~~~~

**Scope**  
Review-time pull request reference other lines (#475)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1279 · ES-FORM-18-20 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/turing-machines/undecidability/universal-tm.tex#L73)

## OLP-6ad0994e456

**Reported** · mathematics

content/turing-machines/undecidability/universal-tm.tex · line 85

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
At the left end of this sequence of blocks (separated by $\TMblank$ symbols on the tape of~$U$), it writes a single~$\TMstroke$, the code for~$\TMendtape$.
~~~~

**Correction or proposal**

~~~~text
Append a block of two $\TMstroke$'s (coding $\TMblank$) to the right end and note that simulated tape blocks are indexed from $0$.
~~~~

**Evidence**

~~~~text
Omits a trailing coded blank cell (two $\TMstroke$'s) for square $1$ when $n = 0$ and leaves 0-based block indexing of the simulated tape implicit. (When $n = 0$, the simulated tape otherwise has only square $0$ ($\TMendtape$) and no block $k = 1$ for the initial head position.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L87)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1280 · ES-FORM-18-21 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/turing-machines/undecidability/universal-tm.tex#L85)

## OLP-42d7e0ec452

**Reported** · wording

content/turing-machines/undecidability/universal-tm.tex · line 89

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
$U$ now has on its tape: the index~$e$, the number~$n$, the code number of the start state (the ``current state''),
~~~~

**Correction or proposal**

~~~~text
Insert 'the description of~$M_e$,' between 'the number~$n$,' and 'the code number of the start state'.
~~~~

**Evidence**

~~~~text
Omits the decoded description of $M_e$ from the summary of what is currently on $U$'s tape. (Lines 75--78 just wrote the decoded description of $M_e$ between $n$ and the start state.)
~~~~

**Scope**  
Review-time pull request reference other lines (#475)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1281 · ES-FORM-18-22 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/turing-machines/undecidability/universal-tm.tex#L89)

## OLP-1545d77442f

**Reported** · mathematics

content/turing-machines/undecidability/unsolvability-decision-problem.tex · line 24

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
computes the corresponding !!{sentence}~$!T(M_e, w) \lif !E(M_e, w)$ and halts, scanning the leftmost square on the tape.
~~~~

**Correction or proposal**

~~~~text
Change 'scanning the leftmost square on the tape' to 'scanning square~$1$'.
~~~~

**Evidence**

~~~~text
Specifies that $E$ halts scanning 'the leftmost square on the tape' (square 0, which holds $\TMendtape$), whereas to compose $E$ with $D$, $E$ must halt scanning square 1 (the leftmost square of the input). (By configuration.tex L35-37 & L54 and combining-machines.tex L52-54, square 0 is the leftmost square on the tape ($\TMendtape$), while a disciplined machine composed before $D$ must halt scanning square 1.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L26)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1284 · EFR-359, FR-B-225 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/turing-machines/undecidability/unsolvability-decision-problem.tex#L24)

## OLP-bf6eb7cc4f8

**Reported** · mathematics

content/turing-machines/undecidability/unsolvability-decision-problem.tex · line 44

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Suppose satisfiability were decidable by a Turing machine~$S$. Then we could solve the decision problem as follows:
~~~~

**Correction or proposal**

~~~~text
Add 'which we may assume is disciplined (by \olref[tur][mac][dis]{prop:disciplined})' after 'Turing machine~$S$'.
~~~~

**Evidence**

~~~~text
Assumes the combined machine can inspect square $1$ immediately after $S$ halts without stating that $S$ may be assumed disciplined. (Line 51 tests whether square $1$ contains $\TMstroke$ after $S$ halts, which requires $S$ to halt with its head on square $1$.)
~~~~

**Scope**  
Review-time pull request reference other lines (#475)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1285 · ES-FORM-18-25 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/turing-machines/undecidability/unsolvability-decision-problem.tex#L44)

## OLP-9a9a52ca375

**Reported** · mathematics

content/turing-machines/undecidability/verification.tex · line 102

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
We will now show that for any time~$n$, $!T(M, w) \Entails !C(M, w, n)$. \end{explain} \begin{lem} \ollabel{lem:config} For each $n$, if $M$ has not halted after $n$ steps, $!T(M, w) \Entails !C(M, w, n)$. \end{lem}
~~~~

**Correction or proposal**

~~~~text
State 'if $M$ has not halted before the $n$th step' in lem:config and bound the summaries to times up to and including the first halting step.
~~~~

**Evidence**

~~~~text
The hypothesis 'has not halted after $n$ steps' in lem:config excludes the halting step $n = k$ itself, contradicting both its own inductive hypothesis (L117 'before the $n$th step') and its application in lem:valid-if-halt (L270-276 at halting time $k$); the summaries on L103, L238, L268 also state 'for any $n$' without bounding $n$ by the halting time. (If $M$ halts after $k$ steps, then 'has not halted after $k$ steps' is false, so lem:config as stated on L109 cannot yield $!T(M, w) \Entails !C(M, w, k)$ as needed on L276.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L109)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1289 · BN-SRC-183, EFR-360, TR-CARRIED-BN-SRC-183 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/turing-machines/undecidability/verification.tex#L102)

## OLP-ae25a69641c

**Reported** · mathematics

content/turing-machines/undecidability/verification.tex · line 107

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{lem} \ollabel{lem:config} For each $n$, if $M$ has not halted after $n$ steps, $!T(M, w) \Entails !C(M, w, n)$. \end{lem}
~~~~

**Correction or proposal**

~~~~text
Change 'after $n$ steps' to 'before the $n$th step' in \olref{lem:config}, remove '$n > 0$ and' on line 122, and qualify lines 103, 238, and 268 to run times up to halting.
~~~~

**Evidence**

~~~~text
States 'has not halted after $n$ steps' (excluding the halting step $k$ needed in \olref{lem:valid-if-halt}), assumes '$n > 0$' in the inductive step (line 122, skipping $n = 0 \to 1$), and drops the halting qualification on lines 103, 238, and 268. (Line 117 already states the IH as 'before the $n$th step', \olref{lem:valid-if-halt} applies \olref{lem:config} at halting time $k$, and assuming $n > 0$ on line 122 leaves $n = 0$ to $n = 1$ unproved.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L109)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1290 · FR-B-226, TR-CARRIED-FR-B-226 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/turing-machines/undecidability/verification.tex#L107)

## OLP-934fbfe3e3f

**Reported** · mathematics

content/turing-machines/undecidability/verification.tex · line 114

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Induction basis: If $n = 0$, then the conjuncts of $!C(M, w, 0)$ are also conjuncts of $!T(M, w)$, so entailed by it.
~~~~

**Correction or proposal**

~~~~text
Handle $w = \emptyseq$ separately: since the head starts at square 1 ($k = 1$), derive $\Obj S_\TMblank(\num{1},\num{0})$ and $\lforall[x][(\num{1} < x \lif \Obj S_\TMblank(x,\num{0}))]$ from $\num{0} < \num{1}$, transitivity of $<$, and $\lforall[x][(\num{0} < x \lif \Obj S_\TMblank(x,\num{0}))]$.
~~~~

**Evidence**

~~~~text
Claims the conjuncts of $!C(M, w, 0)$ are literally conjuncts of $!T(M, w)$, which fails for empty input $w = \emptyseq$. (For $w = \emptyseq$, $!T(M,\emptyseq)$ (representing-tms.tex L101-108) contains $\Obj S_\TMendtape(\num{0},\num{0})$ and $\lforall[x][(\num{0} < x \lif \Obj S_\TMblank(x,\num{0}))]$, whereas $!C(M,\emptyseq,0)$ with $k = 1$ contains $\Obj S_\TMblank(\num{1},\num{0})$ and $\lforall[x][(\num{1} < x \lif \Obj S_\TMblank(x,\num{0}))]$, neither a literal conjunct of $!T(M,\emptyseq)$.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L114)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1291 · unmarked-verification-2, ES-FORM-18-29, TR-CARRIED-unmarked-verification-2 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/turing-machines/undecidability/verification.tex#L114)

## OLP-360b113837f

**Reported** · mathematics

content/turing-machines/undecidability/verification.tex · line 122

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Suppose $n > 0$ and after $n$ steps, $M$ started on $w$ is in state~$q$ scanning square~$m$.
~~~~

**Correction or proposal**

~~~~text
Replace '$n > 0$' with '$n \ge 0$' (or drop the inequality).
~~~~

**Evidence**

~~~~text
Assumes $n > 0$ in the inductive step from $n$ to $n+1$, omitting the $n = 0 \to 1$ step. (The base case proves $n = 0$ ($!C(M, w, 0)$); an inductive step restricted to $n > 0$ never derives $!C(M, w, 1)$ from $!C(M, w, 0)$.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L122)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1292 · BN-SRC-184, TR-CARRIED-BN-SRC-184 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/turing-machines/undecidability/verification.tex#L122)

## OLP-5aa01750d72

**Reported** · mathematics

content/turing-machines/undecidability/verification.tex · line 199

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\lforall[x][\lforall[y][((\Obj Q_{q}(x', y) \land \Obj S_{\sigma}(x', y)) \lif {}]]\\ & \qquad (\Obj Q_{q'}(x, y') \land \Obj S_{\sigma'}(x', y') \land !A(x, y))) \land {}\\ & \lforall[y][((\Obj Q_{q_i}(\num{0}, y) \land \Obj S_{\sigma}(\num{0}, y)) \lif {}]\\ & \qquad (\Obj Q_{q_j}(\num{0}, y') \land \Obj S_{\sigma'}(\num{0}, y') \land !A(\num{0}, y))) \intertext{is a conjunct of $!T(M,w)$. If $m>0$, then let $l = m - 1$ (i.e., $m = l+1$). The first conjunct of the above !!{sentence} entails the following:} & (\Obj Q_{q}(\num{l}', \num{n}) \land \Obj S_{\sigma}(\num{l}', \num{n})) \lif {} \\ & \qquad (\Obj Q_{q'}(\num{l}, \num{n}') \land \Obj S_{\sigma'}(\num{l}', \num{n}') \land !A(\num{l}, \num{n}))
~~~~

**Correction or proposal**

~~~~text
Replace $!A(x, y)$ with $!A(x', y)$ on L207 and $!A(\num{l}, \num{n})$ with $!A(\num{l}', \num{n})$ on L218.
~~~~

**Evidence**

~~~~text
In the left-move case of lem:config, repeats the wrong frame condition $!A(x, y)$ (L207) and its instantiation $!A(\num{l}, \num{n})$ (L218) instead of $!A(x', y)$ and $!A(\num{l}', \num{n})$. (The square written is $\num{l}' \ident \num{m}$, not $\num{l}$; $!A(\num{l}, \num{n})$ fails to preserve square $\num{l}$ while wrongly preserving the old symbol on written square $\num{m}$.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L207)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1293 · BN-SRC-186, EFR-354, TR-CARRIED-BN-SRC-186 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/turing-machines/undecidability/verification.tex#L199)

## OLP-b656303e9b9

**Reported** · notation

content/turing-machines/undecidability/verification.tex · line 204

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\lforall[y][((\Obj Q_{q_i}(\num{0}, y) \land \Obj S_{\sigma}(\num{0}, y)) \lif {}]\\ & \qquad (\Obj Q_{q_j}(\num{0}, y') \land \Obj S_{\sigma'}(\num{0}, y') \land !A(\num{0}, y))) \intertext{is a conjunct of $!T(M,w)$. If $m>0$, then let $l = m - 1$ (i.e., $m = l+1$). The first conjunct of the above !!{sentence} entails the following:} & (\Obj Q_{q}(\num{l}', \num{n}) \land \Obj S_{\sigma}(\num{l}', \num{n})) \lif {} \\ & \qquad (\Obj Q_{q'}(\num{l}, \num{n}') \land \Obj S_{\sigma'}(\num{l}', \num{n}') \land !A(\num{l}, \num{n})) \intertext{Otherwise, let $l = m = 0$ and consider the following !!{sentence} entailed by the second conjunct:} & ((\Obj Q_{q_i}(\num{0}, \num{n}) \land \Obj S_{\sigma}(\num{0}, \num{n})) \lif {}\\ & \qquad (\Obj Q_{q_j}(\num{0}, \num{n}') \land \Obj S_{\sigma'}(\num{0}, \num{n}') \land !A(\num{0}, \num{n})))
~~~~

**Correction or proposal**

~~~~text
Replace $\Obj Q_{q_i}$ with $\Obj Q_{q}$ and $\Obj Q_{q_j}$ with $\Obj Q_{q'}$ on L208, L210, L221, and L222.
~~~~

**Evidence**

~~~~text
In the second conjunct of the left-move case (L208, L210) and its instantiation (L221, L222), uses unbound state names $q_i, q_j$ (copy-pasted from representing-tms.tex) instead of the case's state names $q, q'$. (Case 2 (L130) fixes $\delta(q, \sigma) = \tuple{q', \sigma', \TMleft}$ and the first conjunct (L204-207, L215-218) and conclusion (L225) use $q, q'$; $q_i$ and $q_j$ are unbound in verification.tex.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L207)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1294 · unmarked-verification-3, FR-B-222, TR-CARRIED-unmarked-verification-3 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/turing-machines/undecidability/verification.tex#L204)

## OLP-6279e725404

**Reported** · notation

content/turing-machines/undecidability/verification.tex · line 207

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
& \lforall[y][((\Obj Q_{q_i}(\num{0}, y) \land \Obj S_{\sigma}(\num{0}, y)) \lif {}]\\ & \qquad (\Obj Q_{q_j}(\num{0}, y') \land \Obj S_{\sigma'}(\num{0}, y') \land !A(\num{0}, y)))
~~~~

**Correction or proposal**

~~~~text
Replace $q_i$ with $q$ and $q_j$ with $q'$ on lines 208, 210, 221, and 222.
~~~~

**Evidence**

~~~~text
Uses unbound state indices $q_i, q_j$ instead of $q, q'$ in the square-$0$ conjunct of case 2 (lines 208, 210, 221, 222). (Item 2 on line 130 and the first conjunct on lines 204--206 use $q$ and $q'$; $q_i, q_j$ are copy-paste remnants from representing-tms.tex.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L207)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1295 · ES-FORM-18-31, TR-CARRIED-ES-FORM-18-31 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/turing-machines/undecidability/verification.tex#L207)

## OLP-096b773f4b6

**Reported** · notation

content/turing-machines/undecidability/verification.tex · line 247

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Give !!a{derivation} of $\Obj S_{\sigma_i}(\num{i}, \num{n}')$ from $\Obj S_{\sigma_i}(\num{i}, \num{n})$ and $!A(m, n)$ (assuming $i \neq m$, i.e., either $i < m$ or $m < i$).
~~~~

**Correction or proposal**

~~~~text
Replace `$!A(m, n)$` with `$!A(\num{m}, \num{n})$` on L248.
~~~~

**Evidence**

~~~~text
Writes bare metavariables $!A(m, n)$ instead of numeral terms $!A(\num{m}, \num{n})$, mismatching the numeral terms in $\Obj S_{\sigma_i}(\num{i}, \num{n})$ and $\Obj S_{\sigma_i}(\num{i}, \num{n}')$. ($!A(x, y)$ requires object-language terms (numerals $\num{m}, \num{n}$ as on L172-173 and L180-181), whereas $m, n$ are metalanguage natural numbers.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L248)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1296 · BN-SRC-187, unmarked-verification-4, ES-FORM-18-33, TR-CARRIED-BN-SRC-187 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/turing-machines/undecidability/verification.tex#L247)

## OLP-dc9f85c5d38

**Reported** · mathematics

content/turing-machines/undecidability/verification.tex · line 291

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
and the predicates $\Obj Q_q$ and~$\Obj S_\sigma$ as follows: \begin{align*} \Assign{\Obj Q_q}{M} & = \Setabs{\tuple{m, n}}{\begin{array}{ll}\text{started on~$w$, after~$n$ steps,}\\ \text{$M$ is in state $q$ scanning square~$m$}\end{array}}
~~~~

**Correction or proposal**

~~~~text
Specify that if $M$ has halted before time $n$, no pair with second coordinate $n$ belongs to $\Assign{\Obj Q_q}{M}$ or $\Assign{\Obj S_\sigma}{M}$ (or that the configuration stays frozen).
~~~~

**Evidence**

~~~~text
Does not specify the interpretation of $\Obj Q_q$ and $\Obj S_\sigma$ at times $n$ strictly after $M$ has halted. (If $M$ halts after $k$ steps, 'after $n$ steps' for $n > k$ is undefined unless the post-halting extension to all $n \in \Nat$ is stipulated.)
~~~~

**Scope**  
Review-time pull request reference other lines (#475)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1297 · ES-FORM-18-34, TR-CARRIED-ES-FORM-18-34 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/turing-machines/undecidability/verification.tex#L291)

## OLP-1c9e78b842a

**Reported** · notation

content/turing-machines/undecidability/verification.tex · line 51

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
So, e.g., $\Sat{M}{\Obj Q_q(\num{m}, \num{n})}$ iff $T$, when run on input~$w$ for $n$ steps, is in state~$q$ and scanning square~$m$.
~~~~

**Correction or proposal**

~~~~text
Replace `$T$` with `$M$` on L52.
~~~~

**Evidence**

~~~~text
Refers to the Turing machine as an undefined `$T$` instead of `$M$`. (Throughout verification.tex the Turing machine is named $M$ (never $T$, which appears only as the sentence $!T(M, w)$); L52 still has `iff $T$` at a699128f.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L52)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1286 · BN-SRC-181, ES-FORM-18-26, TR-CARRIED-BN-SRC-181 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/turing-machines/undecidability/verification.tex#L51)

## OLP-7a63b8f0dd5

**Reported** · mathematics

content/turing-machines/undecidability/verification.tex · line 69

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
and $k$ is the right-most non-blank square of the tape at time~$0$, or the right-most square the tape head has visited after $n$ steps, whichever is greater.
~~~~

**Correction or proposal**

~~~~text
Define $k$ using $\len{w}$ and the right-most square visited up to step $n$ (including initial head square 1), and account for the $w = \emptyseq$ case in the base step.
~~~~

**Evidence**

~~~~text
Defining $k$ via the right-most non-blank square at time 0 (rather than the length of input $w$) mismatches the input-configuration axiom of $!T(M, w)$ when $w$ is empty (head starts on square 1, giving $k = 1 > 0 = \len{w}$) or ends in $\TMblank$. (In representing-tms.tex L98-108, $!T(M, w)$ lists $\Obj S_{\sigma_{i_1}}(\num{1},\num{0}) \dots \Obj S_{\sigma_{i_k}}(\num{k},\num{0})$ with $k = \len{w}$; if $w = \emptyseq$ then $!T(M,\emptyseq)$ stops at square 0 while the head is at square 1, and if $w$ ends in $\TMblank$ the right-most non-blank square is $< \len{w}$.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L69)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1287 · unmarked-verification-1, ES-FORM-18-27, TR-CARRIED-unmarked-verification-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/turing-machines/undecidability/verification.tex#L69)

## OLP-65606334330

**Reported** · notation

content/turing-machines/undecidability/verification.tex · line 94

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
since $\Obj Q_{q'}(\num{m}, \num{n}) \land S_{\sigma'}(\num{m}, \num{n}) \Entails \bigvee_{\tuple{q, \sigma} \in X} (\Obj Q_q(\num{m}, \num{n}) \land \Obj S_{\sigma}(\num{m}, \num{n}))$, as $\tuple{q',\sigma'} \in X$.
~~~~

**Correction or proposal**

~~~~text
Keep the witnesses $q, \sigma$ in the antecedent (`\Obj Q_q(\num{m},\num{n}) \land \Obj S_\sigma(\num{m},\num{n})`, with `\tuple{q,\sigma} \in X`) and use bound variables $q', \sigma'$ in the disjunction.
~~~~

**Evidence**

~~~~text
Switches from the fixed halting state/symbol $q, \sigma$ (introduced on L81-89) to unbound $q', \sigma'$ in the antecedent and in $\tuple{q',\sigma'} \in X$, and omits `\Obj` before $S_{\sigma'}$. (L81-89 chose $q$ and $\sigma$ with $\delta(q,\sigma)$ undefined; $q'$ and $\sigma'$ are never introduced, and $S_{\sigma'}$ lacks `\Obj` on L95.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L95)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1288 · BN-SRC-182, ES-FORM-18-28, TR-CARRIED-BN-SRC-182 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/turing-machines/undecidability/verification.tex#L94)
