# Open Logic Project · Computability

Open Logic Project contributors

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

55 reported

## OLP-44c3487846f

**Reported** · mathematics

content/computability/computability-theory/application-fixed-point.tex · line 28

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
There is no partial computable function $f$ with the following property: whenever $W_e$ is computable, then $f(e)$ is defined and $\cfind{f(e)}$ is its characteristic function. \end{thm} \begin{proof} Let $f$ be any computable function; we will construct an $e$ such that $W_e$ is computable, but $\cfind{f(e)}$ is not its characteristic function. Using the fixed point theorem, we can find an
~~~~

**Correction or proposal**

~~~~text
Align the proof opening explicitly with the theorem’s partial-computable scope and supply the undefined-$f(e)$ case in the proof. Keep this as an upstream English proposal; the edition retains the accepted source.
~~~~

**Evidence**

~~~~text
The theorem at lines 29–31 quantifies over partial computable $f$, while the proof opening at line 35 says computable $f$ without the partial qualifier. The final paragraph also writes the index $f(e)$ throughout and does not explicitly discuss its being undefined. This records the exact scope wording and omitted case; it does not claim the theorem is false.
~~~~

**Scope**  
Review-time pull request reference yes (#475 L35)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 13 · F8-EN-FIXED-POINT-PARTIAL-SCOPE, TR-CARRIED-F8-EN-FIXED-POINT-PARTIAL-SCOPE · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/computability/computability-theory/application-fixed-point.tex#L28)

## OLP-dc7d3c187a2

**Reported** · mathematics

content/computability/computability-theory/application-fixed-point.tex · line 35

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Let $f$ be any computable function; we will construct an $e$ such that $W_e$ is computable, but $\cfind{f(e)}$ is not its characteristic function.
~~~~

**Correction or proposal**

~~~~text
Change 'Let $f$ be any computable function' to 'Let $f$ be any partial computable function' (and adjust the proof target to cover $f(e)$ undefined).
~~~~

**Evidence**

~~~~text
The theorem denies the existence of a partial computable function $f$, but the proof begins 'Let $f$ be any computable function', narrowing $f$ to total computable functions under OLP terminology. (Theorem (L29-31) explicitly quantifies over partial computable $f$; in OLP computability-theory, 'computable function' without 'partial' means total, so the proof as written proves a weaker statement.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L35)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 14 · BN-SRC-159, EFR-007, FR-B-005, TR-CARRIED-BN-SRC-159 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/computability/computability-theory/application-fixed-point.tex#L35)

## OLP-541ba3fb7d8

**Reported** · mathematics

content/computability/computability-theory/application-fixed-point.tex · line 58

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
But now notice that if $\cfind{f(e)}(0)$ is defined and equal to $0$, then $\cfind{e}(y)$ is defined exactly when $y$ is equal to $0$, so $W_e = \{ 0 \}$. If $\cfind{f(e)}(0)$ is not defined, or is defined but not equal to $0$, then $W_e = \emptyset$. Either way, $\cfind{f(e)}$ is not the characteristic function of~$W_e$, since it gives the wrong answer on input $0$.
~~~~

**Correction or proposal**

~~~~text
Handle the case '$f(e)$ is undefined' first: then $W_e = \emptyset$ is computable, contradicting the requirement that $f(e)$ be defined whenever $W_e$ is computable; then assume $f(e)$ is defined and run the two-way analysis on $\cfind{f(e)}(0)$.
~~~~

**Evidence**

~~~~text
The case split at the end of the proof implicitly assumes $f(e)$ is defined and omits the case where the partial computable function $f$ is undefined at $e$. (When $f$ is partial computable and $f(e)\fundefined$, computing $f(e)$ in $g(e,y)$ diverges, so $W_e = \emptyset$ (computable) while $\cfind{f(e)}$ does not even exist to 'give the wrong answer on input $0$'.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L65)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 15 · BN-SRC-160, TR-CARRIED-BN-SRC-160 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/computability/computability-theory/application-fixed-point.tex#L58)

## OLP-49b53932167

**Reported** · wording

content/computability/computability-theory/coding-computations.tex · line 21

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
configurations (state of the machine, contents of the tape) for each
~~~~

**Correction or proposal**

~~~~text
Include head position alongside machine state and tape contents.
~~~~

**Evidence**

~~~~text
Omits head position as the third component of a Turing machine configuration.
~~~~

**Scope**  
Review-time pull request reference yes (#475 L21)

**Attribution**  
tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 16 · GEMINI-TR-EF-013 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/computability/computability-theory/coding-computations.tex#L21)

## OLP-6b58b5c6939

**Reported** · mathematics

content/computability/computability-theory/complement-ce.tex · line 29

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
But now we have that for every~$x$, $x \in A$ if and only if $T(e, x, h(x))$, i.e., if $\cfind{e}$ is the one that is defined. Since $T(e, x, h(x))$ is a computable relation, $A$~is computable. \end{proof} \begin{explain} It is easier to understand what is going on in informal computational terms: to decide $A$, on input $x$ search for halting computations of $\cfind{e}$ and $\cfind{f}$. One of them is bound to halt; if it is $\cfind{e}$, then $x$ is in~$A$, and otherwise, $x$ is in~$\Complement{A}$.
~~~~

**Correction or proposal**

~~~~text
Use $d$ for $A$ ($T(d, x, h(x))$, $\cfind{d}$) in L39-40 and $\cfind{d}, \cfind{e}$ (with $\cfind{d}$ witnessing $x \in A$) in L47.
~~~~

**Evidence**

~~~~text
ERRATA_APPLIED record combining the wrong index $e$ in the proof (BN-SRC-150) and the inconsistent indices $e, f$ in the explanation (BN-SRC-151). (Verified at a699128f: both L39-40 and L47-48 still retain the mismatched $e$ / $e, f$ indices.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L39)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 17 · EFR-011 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/computability/computability-theory/complement-ce.tex#L29)

## OLP-811f0348038

**Reported** · mathematics

content/computability/computability-theory/complement-ce.tex · line 37

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
But now we have that for every~$x$, $x \in A$ if and only if $T(e, x, h(x))$, i.e., if $\cfind{e}$ is the one that is defined. Since $T(e, x, h(x))$ is a computable relation, $A$~is computable.
~~~~

**Correction or proposal**

~~~~text
Replace both occurrences of $T(e, x, h(x))$ with $T(d, x, h(x))$ and $\cfind{e}$ with $\cfind{d}$ on L39-40.
~~~~

**Evidence**

~~~~text
Uses index $e$ (which was assigned to $\Complement{A}$ on L30) instead of index $d$ (assigned to $A$ on L29) in the membership test for $x \in A$. (Since $A = \mathrm{dom}(\cfind{d})$ and $\Complement{A} = \mathrm{dom}(\cfind{e})$ are disjoint, $T(e, x, h(x))$ holds iff $x \in \Complement{A}$, the exact opposite of $x \in A$.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L39)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 18 · BN-SRC-150, FR-B-006 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/computability/computability-theory/complement-ce.tex#L37)

## OLP-efeb2811ad5

**Reported** · notation

content/computability/computability-theory/complement-ce.tex · line 46

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
to decide $A$, on input $x$ search for halting computations of $\cfind{e}$ and $\cfind{f}$. One of them is bound to halt; if it is $\cfind{e}$, then $x$ is in~$A$, and otherwise, $x$ is in~$\Complement{A}$.
~~~~

**Correction or proposal**

~~~~text
Change '$\cfind{e}$ and $\cfind{f}$' to '$\cfind{d}$ and $\cfind{e}$' and 'if it is $\cfind{e}$' to 'if it is $\cfind{d}$'.
~~~~

**Evidence**

~~~~text
The informal explanation switches without explanation from the proof's declared indices $d, e$ to $e, f$ (where $f$ is never introduced and $e$ was just bound to $\Complement{A}$, not $A$). (L29-30 fix $d$ for $A$ and $e$ for $\Complement{A}$; $f$ appears nowhere else in the file, showing an incomplete rename from $(e,f)$ to $(d,e)$.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L47)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 19 · BN-SRC-151 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/computability/computability-theory/complement-ce.tex#L46)

## OLP-a103446491d

**Reported** · mathematics

content/computability/computability-theory/complete-ce-sets.tex · line 40

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
$K$ can be reduced to $K_0$ in much the same way. \end{proof} \begin{prob} Give a reduction of $K$ to $K_0$. \end{prob}
~~~~

**Correction or proposal**

~~~~text
Change both L44 and L48 so that $K_0$ is reduced to $K$.
~~~~

**Evidence**

~~~~text
Flags both the reversed proof sentence (BN-SRC-154) and the matching reversed exercise asking to reduce $K$ to $K_0$ instead of $K_0$ to $K$. (Reducing $K$ to $K_0$ is trivial ($x \mapsto \tuple{x,x}$) and already subsumed by L35-37, whereas the skipped non-trivial completeness step for $K$ is $K_0 \leq_m K$; both L44 and L48 remain reversed at a699128f.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L44)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 20 · EFR-012, FR-B-007, TR-CARRIED-EFR-012 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/computability/computability-theory/complete-ce-sets.tex#L40)

## OLP-0081c3d60f4

**Reported** · mathematics

content/computability/computability-theory/complete-ce-sets.tex · line 44

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
$K$ can be reduced to $K_0$ in much the same way.
~~~~

**Correction or proposal**

~~~~text
Replace '$K$ can be reduced to $K_0$ in much the same way.' with '$K_0$ can be reduced to $K$ in much the same way.'
~~~~

**Evidence**

~~~~text
Reverses the reduction direction in the completeness proof for $K$: proving $K$ is c.e.-complete requires reducing $K_0$ to $K$ ($K_0 \leq_m K$), not reducing $K$ to $K_0$. (Completeness of $K$ requires $B \leq_m K$ for every c.e. set $B$; since $B \leq_m K_0$ is already shown, transitivity needs $K_0 \leq_m K$, whereas $K \leq_m K_0$ follows trivially from $K$ being c.e. and proves nothing about $K$'s completeness.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L44)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 21 · BN-SRC-154, TR-CARRIED-BN-SRC-154 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/computability/computability-theory/complete-ce-sets.tex#L44)

## OLP-1ad46a87012

**Reported** · mathematics

content/computability/computability-theory/complete-ce-sets.tex · line 53

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Are there any examples of computably enumerable sets that are neither computable nor complete? The answer is yes, but it wasn't until the middle of the 1950s that this was established by Friedberg and Muchnik, independently.
~~~~

**Correction or proposal**

~~~~text
Note that Emil Post already proved this for many-one reducibility in 1944 (via simple sets), whereas Friedberg and Muchnik independently established the analogous result for Turing reducibility in the mid-1950s.
~~~~

**Evidence**

~~~~text
Attributes the first existence proof of non-computable incomplete c.e. sets (defined in this section under many-one reducibility) to Friedberg and Muchnik in the mid-1950s, conflating many-one completeness with Turing completeness. (Definition (L13-18) defines 'complete' strictly under many-one reducibility $\leq_m$; Post (1944) constructed simple sets, which are c.e., non-computable, and not $m$-complete; Friedberg (1957) and Muchnik (1956) solved Post's problem for Turing reducibility $\leq_T$.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L56)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 22 · EFR-013, FR-B-008, TR-CARRIED-EFR-013 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/computability/computability-theory/complete-ce-sets.tex#L53)

## OLP-c310992ad45

**Reported** · wording

content/computability/computability-theory/computability-theory.tex · line 12

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
particular, there are no exercises yet.
~~~~

**Correction or proposal**

~~~~text
Remove the obsolete 'In particular, there are no exercises yet.' sentence.
~~~~

**Evidence**

~~~~text
Stale editorial note claims this chapter has no exercises yet, though computability-theory now has exercises (and computability.tex was updated in a699128f).
~~~~

**Scope**  
Review-time pull request reference yes (#475 L11)

**Attribution**  
tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 23 · GEMINI-TR-EF-014 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/computability/computability-theory/computability-theory.tex#L12)

## OLP-537b7bd7685

**Reported** · notation

content/computability/computability-theory/def-functions-self-reference.tex · line 31

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
and then using the fixed-point lemma to find an index~$e$ such that $\cfind{e}(y) = g(e,y)$.
~~~~

**Correction or proposal**

~~~~text
Replace '$\cfind{e}(y) = g(e,y)$' with '$\cfind{e}(y) \simeq g(e,y)$'.
~~~~

**Evidence**

~~~~text
Uses ordinary equality '=' instead of Kleene partial-function equality '\simeq' in the fixed-point equation $\cfind{e}(y) = g(e,y)$ for possibly undefined partial functions. (Lines 17 and 25 define $f$ and $g$ with '\simeq' as partial functions that may diverge, and the invoked fixed-point lemma (fixed-point-thm.tex L67) states $\cfind{e}(y) \simeq g(e,y)$; per introduction.tex L25-27, OLP uses '\simeq' for Kleene equality.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L32)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 24 · BN-SRC-161, EFR-014, FR-B-009 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/computability/computability-theory/def-functions-self-reference.tex#L31)

## OLP-f29e9645b91

**Reported** · notation

content/computability/computability-theory/equiv-ce-defs.tex · line 55

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
By Kleene's normal form theorem, we can write \[ \cfind{e}(x) = U(\umin{s}{T(e, x, s)}). \]
~~~~

**Correction or proposal**

~~~~text
Replace '=' with '\simeq' in L58.
~~~~

**Evidence**

~~~~text
Writes ordinary '=' instead of Kleene equality '\simeq' when quoting Kleene's normal form theorem for the partial computable function $\cfind{e}$. (In normal-form.tex (L33, L80), Kleene's normal form theorem is stated with '\simeq' ($\cfind{e}(x) \simeq U(\umin{s}{T(e,x,s)})$), and equiv-ce-defs.tex L83-85 itself takes '=' on partial functions to mean defined-and-equal.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L58)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 25 · BN-SRC-147, TR-CARRIED-BN-SRC-147 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/computability/computability-theory/equiv-ce-defs.tex#L55)

## OLP-225c540bcf4

**Reported** · wording

content/computability/computability-theory/equiv-ce-defs.tex · line 68

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\iftag{TMs}{Expressed in terms of Turing machines, if $z$ codes a pair $\tuple{(z)_0, (z)_1}$ such that $(z)_1$ is a halting computation of machine~$M_e$ on input $(z)_0$, then $f$ returns the output of the computation; otherwise, it returns~$a$.}{}
~~~~

**Correction or proposal**

~~~~text
Describe $f(z)$ in terms of $(z)_0$ and $(z)_1$ directly (without claiming $f$ returns $a$ when $z$ is not a pair code).
~~~~

**Evidence**

~~~~text
Spanish omitted 'if $z$ codes a pair $\tuple{(z)_0, (z)_1}$' because the formal definition of $f(z)$ checks only $T(e,(z)_0,(z)_1)$ without verifying that $z$ is a pair code. (The formal definition tests $T(e,(z)_0,(z)_1)$ without requiring $z = \tuple{(z)_0,(z)_1}$, so non-pair $z$ can also take the first branch.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L69)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 26 · ES-FORM-01-03, TR-CARRIED-ES-FORM-01-03 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/computability/computability-theory/equiv-ce-defs.tex#L68)

## OLP-af270813747

**Reported** · notation

content/computability/computability-theory/equiv-ce-defs.tex · line 79

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Then either $y = a$, or for some~$z$, $T(e,(z)_0,(z)_1)$ and $U((z)_1) = y$. Since, in the latter case, $\cfind{e}(x) \fdefined = y$, either way, $y$ is in~$S$.
~~~~

**Correction or proposal**

~~~~text
Replace '$\cfind{e}(x) \fdefined = y$' on L80 with '$\cfind{e}((z)_0) \fdefined = y$'.
~~~~

**Evidence**

~~~~text
Writes $\cfind{e}(x) \fdefined = y$ using the unbound variable $x$ from the previous (forward) direction instead of the paired input projection $(z)_0$ witnessed by $z$. (In the converse direction (L78-81), $x$ is out of scope; $T(e, (z)_0, (z)_1)$ and $U((z)_1) = y$ directly entail $\cfind{e}((z)_0) \fdefined = y$, not $\cfind{e}(x) \fdefined = y$.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L80)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 27 · BN-SRC-148, EFR-015, FR-B-010, TR-CARRIED-BN-SRC-148 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/computability/computability-theory/equiv-ce-defs.tex#L79)

## OLP-47294517932

**Reported** · mathematics

content/computability/computability-theory/equiv-ce-defs.tex · line 89

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
First, let us show that \olref{case:ce} implies~\olref{case:ce-domain}. Suppose $S$ is the range of a computable function~$f$, i.e.,
~~~~

**Correction or proposal**

~~~~text
First note that if $S = \emptyset$, then $S$ is the domain of the nowhere-defined partial computable function; otherwise, let $S$ be the range of a computable function $f$.
~~~~

**Evidence**

~~~~text
Proves (1) => (4) by immediately assuming $S$ is the range of a total computable function $f$, omitting the case $S = \emptyset$. (By ce-sets.tex L13, a set is c.e. iff it is empty or the range of a (total) computable function; a total computable function $f : \mathbb{N} \to \mathbb{N}$ cannot have empty range, so the empty case is omitted from L90-91 (unlike L49, L55, and L113).)
~~~~

**Scope**  
Review-time pull request reference other lines (#475)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 28 · BN-SRC-149, ES-FORM-01-04, TR-CARRIED-BN-SRC-149 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/computability/computability-theory/equiv-ce-defs.tex#L89)

## OLP-e2f4537d35b

**Reported** · notation

content/computability/computability-theory/fixed-point-thm.tex · line 111

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Let $\fn{diag}(x)$ be a computable function which for each $x$ returns an index for the function $f_x(y) \simeq \cfind{x}(x,y)$, i.e. \[ \cfind{\fn{diag}(x)}(y) \simeq \cfind{x}(x,y). \]
~~~~

**Correction or proposal**

~~~~text
Write $\cfind{x}[2](x,y)$ and $\cfind{\gn{l}}[2](\gn{l}, y)$ for consistency with the arity superscript notation.
~~~~

**Evidence**

~~~~text
Spanish added the binary arity optional argument '[2]' to $\cfind{x}(x,y)$ (twice) and $\cfind{\gn{l}}(\gn{l}, y)$ because these are 2-ary functions. (Elsewhere in the chapter (e.g., s-m-n.tex, k-1.tex), non-unary indexed partial computable functions carry the explicit arity superscript $\cfind{x}[2]$.)
~~~~

**Scope**  
Review-time pull request reference other lines (#475)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 31 · ES-FORM-01-06, TR-CARRIED-ES-FORM-01-06 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/computability/computability-theory/fixed-point-thm.tex#L111)

## OLP-5558ab1d58c

**Reported** · mathematics

content/computability/computability-theory/fixed-point-thm.tex · line 222

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
using our notational conventions; in other words, $l$ is the term $\lambd[x][g(xx)]$. Let $k$ be the term $ll$.
~~~~

**Correction or proposal**

~~~~text
Specify that the variable $x$ is chosen so that it does not occur free in $g$.
~~~~

**Evidence**

~~~~text
Spanish added the side condition choosing $x$ not free in $g$, because the English lambda-calculus digression omits freshness of $x$. (If $x$ occurs free in $g$, then $(\lambd[x][g(xx)])(\lambd[x][g(xx)])$ substitutes into $g$ and does not $\beta$-reduce to $g(k)$.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L214)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 32 · ES-FORM-01-07, TR-CARRIED-ES-FORM-01-07 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/computability/computability-theory/fixed-point-thm.tex#L222)

## OLP-acb1473bcbe

**Reported** · notation

content/computability/computability-theory/fixed-point-thm.tex · line 72

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
$(1) \Rightarrow (2)$: Given $f$, define $g$ by $g(x,y) \simeq \fn{Un}(f(x),y)$. Use (1) to get an index~$e$ such that for every~$y$, \begin{align*} \cfind{e}(y) & = \fn{Un}(f(e),y) \\ & = \cfind{f(e)}(y). \end{align*} $(2) \Rightarrow (1)$: Given $g$, use the $s$-$m$-$n$ theorem to get $f$ such that for every $x$ and~$y$, $\cfind{f(x)}(y) \simeq g(x,y)$. Use (2) to get an index~$e$ such that \begin{align*} \cfind{e}(y) & = \cfind{f(e)}(y) \\ & = g(e,y). \end{align*}
~~~~

**Correction or proposal**

~~~~text
Replace all four '& =' in L81, L82, L89, L90 with '& \simeq'.
~~~~

**Evidence**

~~~~text
Uses ordinary equality '=' four times in the two align* chains proving lem:fixed-equiv, even though the functions are partial and may be undefined. (Lemma lem:fixed-equiv (L67, L72), the definitions in L78 and L86, and the main theorem proof (L142-146) all use Kleene equality '\simeq'; '=' fails when $\cfind{e}(y)$ is undefined.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L81)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 29 · BN-SRC-158, TR-CARRIED-BN-SRC-158 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/computability/computability-theory/fixed-point-thm.tex#L72)

## OLP-0fbe44d4078

**Reported** · notation

content/computability/computability-theory/fixed-point-thm.tex · line 79

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{align*} \cfind{e}(y) & = \fn{Un}(f(e),y) \\ & = \cfind{f(e)}(y). \end{align*}
~~~~

**Correction or proposal**

~~~~text
Replace '=' with '\simeq' in both align* displays of the proof of \olref{lem:fixed-equiv}.
~~~~

**Evidence**

~~~~text
Spanish changed '=' to '\simeq' in both align* displays of the proof of \olref{lem:fixed-equiv} because the functions may be undefined. (Both sides of both chains are partial functions that may diverge, matching the \simeq used in the lemma statement.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L81)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 30 · ES-FORM-01-05, TR-CARRIED-ES-FORM-01-05 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/computability/computability-theory/fixed-point-thm.tex#L79)

## OLP-8dbf4c7818c

**Reported** · mathematics

content/computability/computability-theory/halting-problem.tex · line 73

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If it is, then, by the definition of~$g$, $h(e,e) = 0$ ($h$~can only take the value~$0$ if it is defined).
~~~~

**Correction or proposal**

~~~~text
Replace '($h$~can only take the value~$0$ if it is defined)' with '($g$~can only take the value~$0$ if it is defined)' (or note $g$ is defined only when $h(e,e)=0$).
~~~~

**Evidence**

~~~~text
States in the parenthetical that '$h$ can only take the value $0$ if it is defined', naming $h$ instead of $g$. (By Theorem thm:halting-problem (L27-31), $h$ is total and takes both values $0$ and $1$; by L65-69, it is $g$ that can only take the value $0$ if defined.)
~~~~

**Scope**  
No pull request matched in the review.

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 33 · BN-SRC-145, ES-RES-003 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/computability/computability-theory/halting-problem.tex#L73)

## OLP-8a725f5cfb8

**Reported** · mathematics

content/computability/computability-theory/k-1.tex · line 76

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
So the function $g$ defined by \[ g(w) = s(e,(w)_0,(w)_1) \] is a reduction of $K_0$ to~$K_1$.
~~~~

**Correction or proposal**

~~~~text
Define g(w) = s(e,(w)_0,(w)_1) if w = \tuple{(w)_0,(w)_1}, and g(w) = a (an index of the nowhere-defined function) otherwise.
~~~~

**Evidence**

~~~~text
g(w) = s(e,(w)_0,(w)_1) lacks a pair-code guard, so a natural number w that does not code a pair can decode to a halting pair and map into K_1 despite w \notin K_0. (Pick any halting pair (x,y) with \cfind{x}(y)\fdefined and let w = \tuple{x,y,0} = 2^{x+1} 3^{y+1} 5^1. Since sequence coding is injective, w does not code a pair, so w \notin K_0; yet (w)_0 = x and (w)_1 = y, so g(w) = s(e,x,y) \in K_1, violating w \in K_0 iff g(w) \in K_1.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L78)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 34 · EFR-018, FR-B-011, TR-CARRIED-EFR-018 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/computability/computability-theory/k-1.tex#L76)

## OLP-9267fad1c59

**Reported** · wording

content/computability/computability-theory/no-universal-function.tex · line 12

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Although there is a partial computable function that is total for the partial computable functions, there is no total computable function that is universal for the total computable functions.
~~~~

**Correction or proposal**

~~~~text
Replace "total for the partial computable functions" with "universal for the partial computable functions".
~~~~

**Evidence**

~~~~text
The opening clause says "total for the partial computable functions" instead of "universal for the partial computable functions". (A function cannot be "total for" a class of functions; Theorem thm:univ-comp immediately preceding gives a universal partial computable function, and the second clause contrasts it with "no total computable function that is universal for the total computable functions".)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L12)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 35 · BN-SRC-144, EFR-019, FR-B-012 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/computability/computability-theory/no-universal-function.tex#L12)

## OLP-d13dd6623c2

**Reported** · mathematics

content/computability/computability-theory/non-comp-set.tex · line 25

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
f(z) = \umin{y}{(\len{z} = 2 \land T((z)_0, (z)_1, y))}.
~~~~

**Correction or proposal**

~~~~text
Replace \len{z} = 2 with z = \tuple{(z)_0, (z)_1}.
~~~~

**Evidence**

~~~~text
The guard \len{z} = 2 does not exclude non-pair codes, since numbers with missing initial primes or extra higher prime factors can still satisfy \len{z} = 2 and decode to a halting pair. (Pick halting (e,x) with T(e,x,y) and set z = 2^{e+1} 3^{x+1} 7. By sequences.tex, R(0,z) fails (2|z and 3|z) while R(1,z) holds (3|z and 5\nmid z), so \len{z} = 2, (z)_0 = e, (z)_1 = x, and f(z)\fdefined even though z \notin K_0. Even z = 3 has \len{3} = 2. Requiring z = \tuple{(z)_0,(z)_1} excludes all non-codes.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L25)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 36 · EFR-021, FR-B-013, TR-CARRIED-EFR-021 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/computability/computability-theory/non-comp-set.tex#L25)

## OLP-80e100e1861

**Reported** · mathematics

content/computability/computability-theory/normal-form.tex · line 82

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
to be the \emph{definition} of $\cfind{e}$.
~~~~

**Correction or proposal**

~~~~text
Specify tuple coding for multi-place functions and that T(e,x,s) is false for invalid codes e.
~~~~

**Evidence**

~~~~text
Leaves implicit how multi-place functions and non-code indices e are handled in the definition of \cfind{e}. (Text defines unary \cfind{e}(x) without stating what happens when e does not code a program.)
~~~~

**Scope**  
No pull request matched in the review.

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 37 · ES-RES-004 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/computability/computability-theory/normal-form.tex#L82)

## OLP-edac514d04a

**Reported** · mathematics

content/computability/computability-theory/prop-reduce.tex · line 45

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
For the first claim, just check that if $B$ is the domain of a partial function~$g$, then $A$ is the domain of~$\comp{f}{g}$:
~~~~

**Correction or proposal**

~~~~text
Change "partial function~$g$" to "partial computable function~$g$", and change "$f\colon A \to B$ is a many-one reduction" to "$f\colon \Nat \to \Nat$ is a many-one reduction of $A$ to~$B$".
~~~~

**Evidence**

~~~~text
Omits "computable" in "domain of a partial function g" in the proof of prop:reduce(1), and writes $f\colon A \to B$ in the second problem (same type error as BN-SRC-153); the introductory "says that" typo mentioned in EFR-024 is already clean at a699128f. (Every set B \subseteq \Nat is the domain of some arbitrary partial function g, so computability of g is essential for \comp{f}{g} to be partial computable and witness that A is c.e.; and $f\colon A \to B$ fails on \Nat \setminus A as checked in BN-SRC-153.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L46)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 38 · EFR-024 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/computability/computability-theory/prop-reduce.tex#L45)

## OLP-928e17a960c

**Reported** · mathematics

content/computability/computability-theory/prop-reduce.tex · line 69

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Show that if $f\colon A \to B$ is a many-one reduction, then $\Char{A} = \comp{f}{\Char{B}}$.
~~~~

**Correction or proposal**

~~~~text
Change "$f\colon A \to B$ is a many-one reduction" to "$f\colon \Nat \to \Nat$ is a many-one reduction of $A$ to~$B$".
~~~~

**Evidence**

~~~~text
Writes the type of the many-one reduction as f\colon A \to B instead of f\colon \Nat \to \Nat (a many-one reduction of A to B). (By reducibility.tex, a many-one reduction of A to B is a computable total function f\colon \Nat \to \Nat with x \in A iff f(x) \in B. If f had domain A and codomain B, \comp{f}{\Char{B}} would not even be defined on \Nat \setminus A, where \Char{A}(x) = 0 requires f(x) \in \Nat \setminus B.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L69)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 39 · BN-SRC-153, FR-B-014 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/computability/computability-theory/prop-reduce.tex#L69)

## OLP-ea562a2ab27

**Reported** · mathematics

content/computability/computability-theory/reducibility.tex · line 38

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Recall that $K_0$ is the set \[ K_0 = \Setabs{\tuple{e, x}}{\cfind{e}(x) \fdefined }, \] i.e., $K_0 = \Setabs{\tuple{x,e}}{x \in W_e}$.
~~~~

**Correction or proposal**

~~~~text
Replace $K_0 = \Setabs{\tuple{x,e}}{x \in W_e}$ with $K_0 = \Setabs{\tuple{e,x}}{x \in W_e}$.
~~~~

**Evidence**

~~~~text
Reverses the pair order to \tuple{x,e} in the equivalent set-builder description of K_0, contradicting the immediately preceding definition \tuple{e,x} with \cfind{e}(x)\fdefined. (Since W_e = \Setabs{x}{\cfind{e}(x)\fdefined}, picking e with W_e = \Nat and x with W_x = \emptyset gives x \in W_e so \tuple{x,e} is in the written set, yet \cfind{x}(e)\fundefined so \tuple{x,e} \notin K_0.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L42)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 40 · BN-SRC-152 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/computability/computability-theory/reducibility.tex#L38)

## OLP-aceddf21ca4

**Reported** · mathematics

content/computability/computability-theory/reducibility.tex · line 42

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
i.e., $K_0 = \Setabs{\tuple{x,e}}{x \in W_e}$.
~~~~

**Correction or proposal**

~~~~text
Replace $K_0 = \Setabs{\tuple{x,e}}{x \in W_e}$ with $K_0 = \Setabs{\tuple{e,x}}{x \in W_e}$.
~~~~

**Evidence**

~~~~text
Same reversed halting pair \tuple{x,e} vs \tuple{e,x} as BN-SRC-152 (EFR-025 also mentions two prose typos not present at a699128f or in Bengali). (At a699128f line 42 still has \tuple{x,e} while line 40 defines K_0 with \tuple{e,x}; swapping index and input yields a different set whenever \cfind{e}(x)\fdefined and \cfind{x}(e)\fundefined.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L42)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 41 · EFR-025, FR-B-015 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/computability/computability-theory/reducibility.tex#L42)

## OLP-107af900edb

**Reported** · mathematics

content/computability/computability-theory/rice-theorem.tex · line 117

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item $\Setabs{x}{\text{whenever $y < y'$, $\cfind{x}(y) \fdefined$, and if $\cfind{x}(y') \fdefined$, then $\cfind{x}(y) < \cfind{x}(y')$}}$
~~~~

**Correction or proposal**

~~~~text
Change to $\Setabs{x}{\text{whenever $y < y'$, if $\cfind{x}(y) \fdefined$ and $\cfind{x}(y') \fdefined$, then $\cfind{x}(y) < \cfind{x}(y')$}}$.
~~~~

**Evidence**

~~~~text
Misplaces "if" after "\cfind{x}(y) \fdefined, and", making \cfind{x}(y)\fdefined a consequent of y < y' (which forces totality for all y via y' = y+1 and renders "if \cfind{x}(y') \fdefined" redundant) instead of placing both definedness conditions in the antecedent. (Literally, "whenever y < y', \cfind{x}(y)\fdefined" implies \cfind{x}(y)\fdefined for every y \in \Nat (taking y' = y+1), making the subsequent clause "and if \cfind{x}(y')\fdefined" vacuous; the intended strict-increase condition on partial functions puts both definedness assumptions in the antecedent.)
~~~~

**Scope**  
Review-time pull request reference other lines (#475)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 44 · BN-SRC-157, TR-CARRIED-BN-SRC-157 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/computability/computability-theory/rice-theorem.tex#L117)

## OLP-5dd6c9d1681

**Reported** · notation

content/computability/computability-theory/rice-theorem.tex · line 97

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
More formally, since $h$~is partial computable, it is equal to the function $\cfind{e}$ for some index~$e$.
~~~~

**Correction or proposal**

~~~~text
Write $\cfind{e}[2]$ for the binary partial computable function $h$.
~~~~

**Evidence**

~~~~text
Spanish added the binary arity argument '[2]' writing $\cfind{e}[2]$ because $h(x,y)$ is a 2-ary function. ($h(x,y)$ has arity 2, which the chapter's arity notation denotes by $\cfind{e}[2]$.)
~~~~

**Scope**  
Review-time pull request reference other lines (#475)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 42 · ES-FORM-01-08, TR-CARRIED-ES-FORM-01-08 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/computability/computability-theory/rice-theorem.tex#L97)

## OLP-9e3169fe424

**Reported** · notation

content/computability/computability-theory/rice-theorem.tex · line 98

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
By the $s$-$m$-$n$ theorem there is a primitive recursive function~$s$ such that for each~$x$, $\cfind{s(e,x)}(y) = h_x(y)$.
~~~~

**Correction or proposal**

~~~~text
Replace $\cfind{s(e,x)}(y) = h_x(y)$ with $\cfind{s(e,x)}(y) \simeq h_x(y)$.
~~~~

**Evidence**

~~~~text
Uses ordinary equality "=" instead of Kleene partial equality "\simeq" between potentially undefined partial function values \cfind{s(e,x)}(y) and h_x(y). (When \cfind{x}(x)\fundefined, both \cfind{s(e,x)}(y) and h_x(y) are undefined for every y; OLP's partial-function convention (partial-functions.tex, s-m-n.tex, and lines 69, 79, 90, 94 of this proof) requires \simeq rather than =.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L100)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 43 · BN-SRC-156, EFR-026, FR-B-016, TR-CARRIED-BN-SRC-156 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/computability/computability-theory/rice-theorem.tex#L98)

## OLP-e45569caec3

**Reported** · notation

content/computability/computability-theory/s-m-n.tex · line 32

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
it returns a program $s^m_n(x, a_0, \dots, a_{m-1})$ for the $n$-ary function of the remaining arguments. \iftag{TMs}{It you think of $x$ as the description of a Turing machine, then $s^m_n(e, a_0, \dots, a_{m-1})$
~~~~

**Correction or proposal**

~~~~text
Replace both occurrences of x with e: $s^m_n(e, a_0, \dots, a_{m-1})$ and "think of $e$ as the description of a Turing machine".
~~~~

**Evidence**

~~~~text
Switches the program-index variable from e to unbound x twice in the explanatory paragraph: in $s^m_n(x, a_0, \dots, a_{m-1})$ and in "think of $x$ as the description of a Turing machine". (Line 32 introduces "a program e" and lines 36 and 38 immediately write $s^m_n(e, a_0, \dots, a_{m-1})$ and "runs e"; x is never bound anywhere in the section.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L34)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 45 · BN-SRC-142, EFR-029, FR-B-017 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/computability/computability-theory/s-m-n.tex#L32)

## OLP-c50ab4030d3

**Reported** · notation

content/computability/computability-theory/total.tex · line 40

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\[ \cfind{k(x)}(y) = \begin{cases} 0 & \text{if $x \in K$} \\ \fundefined & \text{otherwise} \end{cases} \]
~~~~

**Correction or proposal**

~~~~text
Replace \cfind{k(x)}(y) = with \cfind{k(x)}(y) \simeq.
~~~~

**Evidence**

~~~~text
Uses ordinary "=" instead of Kleene partial equality "\simeq" in the piecewise display for \cfind{k(x)}(y), whose second branch is \fundefined. (Sixteen lines earlier in the same proof (line 28), the identical piecewise definition of h(x,y) correctly uses \simeq; when x \notin K, both sides are undefined and OLP's convention (partial-functions.tex) requires \simeq.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L44)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 46 · BN-SRC-155, TR-CARRIED-BN-SRC-155 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/computability/computability-theory/total.tex#L40)

## OLP-58228b54156

**Reported** · mathematics

content/computability/computability-theory/total.tex · line 44

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\cfind{k(x)}(y) = \begin{cases} 0 & \text{if $x \in K$} \\ \fundefined & \text{otherwise} \end{cases}
~~~~

**Correction or proposal**

~~~~text
Use \simeq in place of = to match the partial-function convention used elsewhere in the chapter.
~~~~

**Evidence**

~~~~text
Uses = instead of \simeq for a partial function definition whose second branch is \fundefined.
~~~~

**Scope**  
Review-time pull request reference yes (#475 L44)

**Attribution**  
ta, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 47 · GEMINI-TA-EF-001, TR-CARRIED-GEMINI-TA-EF-001 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/computability/computability-theory/total.tex#L44)

## OLP-dfee4e86383

**Reported** · mathematics

content/computability/computability-theory/universal-part-function.tex · line 37

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
if $f(x,y,z)$ is a $3$-place partial recursive function, then the function $g(x) \simeq f((x)_0, (x)_1, (x)_2)$ is a unary recursive function.
~~~~

**Correction or proposal**

~~~~text
Change "unary recursive function" to "unary partial recursive function".
~~~~

**Evidence**

~~~~text
Calls g a "unary recursive function" (which means total in OLP) rather than a "unary partial recursive function", even though the premise only assumes f is partial recursive. (Let f(x,y,z) be the nowhere-defined 3-place partial recursive function; then g(x) \simeq f((x)_0,(x)_1,(x)_2) is nowhere defined, hence not total ("recursive"), only partial recursive.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L39)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 48 · BN-SRC-143, EFR-030, FR-B-018 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/computability/computability-theory/universal-part-function.tex#L37)

## OLP-d039096d724

**Reported** · mathematics

content/computability/recursive-functions/bounded-minimization.tex · line 11

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If $P$ is decidable, we can compute this function simply by trying out all the possible numbers, $0$, $1$, $2$, \dots, until we find the least one satisfying~$P$. This kind of unbounded search takes us out of the realm of primitive recursive functions. However, if we're only interested in the least number \emph{less than some independently given bound}, we stay primitive recursive.
~~~~

**Correction or proposal**

~~~~text
Specify that $P$ is primitive recursive before claiming that bounded search stays primitive recursive.
~~~~

**Evidence**

~~~~text
Assumes only that $P$ is decidable yet claims bounded search over $P$ stays primitive recursive without requiring $P$ itself to be primitive recursive. (Bounded minimization of a decidable but non-primitive-recursive property $P$ need not be primitive recursive.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L14)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 49 · ES-FORM-02-02 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/computability/recursive-functions/bounded-minimization.tex#L11)

## OLP-4642c96be27

**Reported** · notation

content/computability/recursive-functions/bounded-minimization.tex · line 47

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item There is no $z < y+1$ such that $R(\vec{x}, z)$, then $m_R(\vec{z}, y+1) = y+1$.
~~~~

**Correction or proposal**

~~~~text
Replace $m_R(\vec{z}, y+1) = y+1$ with $m_R(\vec{x}, y+1) = y+1$.
~~~~

**Evidence**

~~~~text
Writes parameter vector \vec{z} instead of \vec{x} in m_R(\vec{z}, y+1) = y+1 in case 3 of the proof. (Throughout the proposition and proof, the parameter tuple is \vec{x} and z is the scalar search variable; items 1 and 2 (lines 44, 46) and lines 52-58 all write m_R(\vec{x}, ...).)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L48)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 50 · BN-SRC-140, EFR-031, FR-B-019 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/computability/recursive-functions/bounded-minimization.tex#L47)

## OLP-2ae11b2e1e9

**Reported** · notation

content/computability/recursive-functions/bounded-minimization.tex · line 50

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
So we can define $m_R(\vec x, 0)$ by primitive recursion as follows:
~~~~

**Correction or proposal**

~~~~text
Replace $m_R(\vec x, 0)$ with $m_R(\vec x, y)$ (or $m_R$).
~~~~

**Evidence**

~~~~text
Silently corrected in Bengali without a note: English writes "define $m_R(\vec x, 0)$ by primitive recursion" where the primitive recursion defines the full function $m_R(\vec x, y)$ (or $m_R$), not merely the base case at y = 0. (Lines 51-59 define both m_R(\vec{x}, 0) and m_R(\vec{x}, y+1) for arbitrary y, defining the full function m_R(\vec{x}, y); m_R(\vec{x}, 0) is just the constant 0 base value.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L49)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 51 · unmarked-bounded-minimization.tex-1, ES-FORM-02-01 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/computability/recursive-functions/bounded-minimization.tex#L50)

## OLP-7da881fc3b3

**Reported** · notation

content/computability/recursive-functions/composition.tex · line 20

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Then feed these values into $f$ to compute $h(x_0, \dots, x_{k-1}) = f(y_0, \dots, y_{k-1})$. This may seem like an overly restrictive characterization of what happens when we compute a new function using some existing ones. For one thing, sometimes we do not use all the arguments of a function, as when we defined $g(x, y, z) = \Succ(z)$ for use in the primitive recursive definition of~$\Add$. Suppose we are allowed use of the following functions: \[ \Proj{n}{i}(x_0, \dots, x_{n-1}) = x_i \] The functions~$\Proj{k}{i}$ are called \emph{projection} functions: $\Proj{n}{i}$ is an $n$-place function.
~~~~

**Correction or proposal**

~~~~text
Change $h(x_0, \dots, x_{k-1})$ to $h(x_0, \dots, x_{n-1})$ and change $\Proj{k}{i}$ to $\Proj{n}{i}$.
~~~~

**Evidence**

~~~~text
Uses k-1 instead of n-1 for the input arity of h in $h(x_0, \dots, x_{k-1}) = f(y_0, \dots, y_{k-1})$, and writes $\Proj{k}{i}$ instead of $\Proj{n}{i}$ right between two occurrences of $\Proj{n}{i}$. (Lines 17-25 define h as an n-place function of (x_0,\dots,x_{n-1}) and f as k-place (e.g. lines 43-46 have k=1, n=3, where h takes 3 arguments, not 1); lines 36 and 39 define and describe \Proj{n}{i}, so \Proj{k}{i} on line 38 is an inconsistent arity letter.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L27)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 52 · EFR-032, FR-B-020, TR-CARRIED-EFR-032 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/computability/recursive-functions/composition.tex#L20)

## OLP-bc7464597fa

**Reported** · notation

content/computability/recursive-functions/examples.tex · line 18

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
if we want to define the function $f(x) = 2 \cdot x$ can obtain it by composition from $\fn{const}_n(x)$ and multiplication as $f(x) = \Mult(\fn{const}_2(x), \Proj{1}{0}(x))$.
~~~~

**Correction or proposal**

~~~~text
Replace $\fn{const}_n(x)$ with $\fn{const}_2(x)$ and insert 'we' before 'can obtain'.
~~~~

**Evidence**

~~~~text
Writes $\fn{const}_n(x)$ instead of $\fn{const}_2(x)$ for the constant function used to define $2 \cdot x$ (and omits 'we' before 'can obtain'). (The immediately following formula uses $\fn{const}_2(x)$, so the subscript must be $2$ rather than $n$.)
~~~~

**Scope**  
Review-time pull request reference other lines (#475)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 53 · ES-FORM-02-03, TR-CARRIED-ES-FORM-02-03 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/computability/recursive-functions/examples.tex#L18)

## OLP-8215d5720f5

**Reported** · mathematics

content/computability/recursive-functions/halting-problem.tex · line 47

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Note that $h(e, x) = 0$ if $\cfind{e}(x) \fundefined$, but also when~$e$ is not the index of a partial recursive function at all.
~~~~

**Correction or proposal**

~~~~text
Drop the non-index clause here and in the corresponding branches of the proof of Theorem thm:halting-problem.
~~~~

**Evidence**

~~~~text
Treats some numbers $e$ as not indexing any partial recursive function, contradicting the previous paragraph's definition of $\cfind{e}$ for every $e$. (Lines 31-35 define $\cfind{e}(x) \simeq U(\mu s \; T(e, x, s))$ as partial recursive for every natural number $e$, so every $e$ is an index.)
~~~~

**Scope**  
No pull request matched in the review.

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 54 · ES-FORM-02-04 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/computability/recursive-functions/halting-problem.tex#L47)

## OLP-74372f18133

**Reported** · mathematics

content/computability/recursive-functions/non-pr-functions.tex · line 69

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
We will later see that one can not computably avoid these repetitions; for example, there is no computable function that decides whether or not a given notation represents the constant zero function.
~~~~

**Correction or proposal**

~~~~text
Replace "one can not computably avoid these repetitions" with "one cannot computably decide which notations represent the same function".
~~~~

**Evidence**

~~~~text
Claims one cannot computably avoid repetitions in an enumeration of all unary primitive recursive functions, conflating undecidability of extensional equality of notations with nonexistence of a repetition-free computable enumeration. (While extensional equality of PR notations is undecidable (reducing halting via \Char{T}(e,x,\cdot)), the unary PR functions DO admit a computable repetition-free enumeration (Pour-El & Howard 1964: at stage s emit the least unsatisfied f_e differing on [0,s] from all earlier g_k and unsatisfied f_i (i<e), else emit a fresh finite-support PR function g_s(0)=1+\max_{k<s} g_k(0), g_s(x)=0 for x>0).)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L70)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 55 · EFR-035, FR-B-021, TR-CARRIED-EFR-035 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/computability/recursive-functions/non-pr-functions.tex#L69)

## OLP-3598a19b2ad

**Reported** · mathematics

content/computability/recursive-functions/normal-form.tex · line 11

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
if $f$ is any partial recursive function, then for some~$e$, \[ f(x) \simeq U(\umin{s}{T(e, x, s)}) \] for every $x$.
~~~~

**Correction or proposal**

~~~~text
Change 'any partial recursive function' to 'any unary partial recursive function'.
~~~~

**Evidence**

~~~~text
States the normal form equation for 'any partial recursive function' $f$ even though the equation $f(x)$ and $T(e,x,s)$ apply to unary functions. (Because $f(x)$ takes a single argument $x$, the stated normal form covers unary partial recursive functions.)
~~~~

**Scope**  
No pull request matched in the review.

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 56 · ES-FORM-02-05 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/computability/recursive-functions/normal-form.tex#L11)

## OLP-dbf73b360ee

**Reported** · wording

content/computability/recursive-functions/pr-relations.tex · line 43

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item The less-than relation, $x \leq y$, defined by $\fn{IsZero}(x \tsub y)$
~~~~

**Correction or proposal**

~~~~text
Change "The less-than relation" to "The less-than-or-equal relation".
~~~~

**Evidence**

~~~~text
Names the relation "The less-than relation" even though both the symbol x \leq y and the definition \fn{IsZero}(x \tsub y) define the less-than-or-equal relation. (For x = y = 2, 2 \tsub 2 = 0 so \fn{IsZero}(2 \tsub 2) = 1 (true), matching 2 \leq 2 and falsifying strict less-than 2 < 2.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L43)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 57 · BN-SRC-139, EFR-039, FR-B-022, TR-CARRIED-BN-SRC-139 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/computability/recursive-functions/pr-relations.tex#L43)

## OLP-4162f5dc140

**Reported** · mathematics

content/computability/recursive-functions/primes.tex · line 17

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
(If it doesn't hold, i.e., the remainder when dividing $x$ by $y$ is $> 0$, we write $x \nmid y$.)
~~~~

**Correction or proposal**

~~~~text
Replace "dividing $x$ by $y$" with "dividing $y$ by $x$".
~~~~

**Evidence**

~~~~text
Reverses dividend and divisor in explaining x \nmid y: says "dividing $x$ by $y$" instead of "dividing $y$ by $x$". (Line 16 defines x \mid y as division of y by x without remainder; for x=2, y=4 we have 2 \mid 4 (so 2 \nmid 4 is false), yet dividing x=2 by y=4 leaves remainder 2 > 0.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L18)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 58 · BN-SRC-141, EFR-040, FR-B-023 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/computability/recursive-functions/primes.tex#L17)

## OLP-5721cdfdd7f

**Reported** · mathematics

content/computability/recursive-functions/primes.tex · line 31

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
To test if $x$~is prime, we only have to check if $y \mid x$ for all $y \le x$, since if $y > x$, then automatically~$y \nmid x$.
~~~~

**Correction or proposal**

~~~~text
Restrict the statement to $x \ge 2$ (or $x > 0$) before claiming that $y > x$ implies $y \nmid x$.
~~~~

**Evidence**

~~~~text
Claims $y > x$ automatically implies $y \nmid x$, which fails for $x = 0$, and omits checking $x \ge 2$ in the prose. (For $x = 0$ and $y = 1$, we have $y > x$ yet $1 \mid 0$ because $1 \cdot 0 = 0$.)
~~~~

**Scope**  
Review-time pull request reference other lines (#475)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 59 · ES-FORM-02-06 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/computability/recursive-functions/primes.tex#L31)

## OLP-f11ae6988db

**Reported** · mathematics

content/computability/recursive-functions/primes.tex · line 64

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Suppose $p_n$ is the largest prime $\le x$ and consider the product $p = p_0\cdot p_1 \cdot \dots \cdot p_n$ of all primes~$\le x$.
~~~~

**Correction or proposal**

~~~~text
Handle $x < 2$ separately (with prime $2$) and assume $x \ge 2$ before letting $p_n$ be the largest prime $\le x$.
~~~~

**Evidence**

~~~~text
Assumes a largest prime $p_n \le x$ exists, which fails when $x = 0$ or $x = 1$. (There are no primes $\le 1$, so $p_n$ does not exist for $x = 0$ or $x = 1$.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L64)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 60 · ES-FORM-02-07 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/computability/recursive-functions/primes.tex#L64)

## OLP-55ae1798ce1

**Reported** · mathematics

content/computability/recursive-functions/primitive-recursion.tex · line 22

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
For every natural number~$x$, we'll eventually reach the step where we define $h(x)$ from $h(x+1)$, and so $h(x)$ is defined for all $x \in \Nat$.
~~~~

**Correction or proposal**

~~~~text
Change "define $h(x)$ from $h(x+1)$" to "define $h(x+1)$ from $h(x)$" (or for $x>0$, "$h(x)$ from $h(x-1)$").
~~~~

**Evidence**

~~~~text
Reverses the recursion direction by writing "define $h(x)$ from $h(x+1)$" instead of "define $h(x+1)$ from $h(x)$". (Lines 18-22 explicitly define h(x+1) from h(x) (computing h(1) from h(0), h(2) from h(1), etc.); primitive recursion builds upward from x to x+1, never downward from x+1 to x.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L24)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 61 · EFR-042, FR-B-024 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/computability/recursive-functions/primitive-recursion.tex#L22)

## OLP-07b866c2098

**Reported** · mathematics

content/computability/recursive-functions/sequences.tex · line 145

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
In other words, if we define \[ \fn{sequenceBound}(x,k) = p_{k-1}^{k \cdot (x+1)}, \] then the numeric code of the sequence~$s$ described above is at most~$\fn{sequenceBound}(x,k)$.
~~~~

**Correction or proposal**

~~~~text
Define \fn{sequenceBound}(x,k) piecewise as 1 when k = 0 and p_{k-1}^{k \cdot (x+1)} when k > 0 (and restrict the prime-factor sentence to k > 0).
~~~~

**Evidence**

~~~~text
Silently corrected in Bengali without a note: at k = 0 (empty sequence, which is actually invoked by concat(\emptyseq,\emptyseq) on line 163), p_{k-1} = p_{-1} is undefined because primes are indexed from p_0 = 2. (In primes.tex p(x) is defined on \Nat starting at p_0 = 2, so p_{0-1} = p_{-1} is undefined; yet line 163 calls \fn{sequenceBound}(s+t, \len{s}+\len{t}) with \len{\emptyseq}+\len{\emptyseq} = 0.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L151)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 62 · unmarked-sequences.tex-1, ES-FORM-02-08, TR-CARRIED-unmarked-sequences.tex-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/computability/recursive-functions/sequences.tex#L145)

## OLP-590ec330330

**Reported** · mathematics

content/computability/recursive-functions/sequences.tex · line 151

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\fn{sequenceBound}(x,k) = p_{k-1}^{k \cdot (x+1)},
~~~~

**Correction or proposal**

~~~~text
Specify the zero-length bound explicitly and retain the positive-length formula. The edition candidate preserves the currently accepted single formula.
~~~~

**Evidence**

~~~~text
The same source permits the empty sequence and defines its length as \(0\). The bound at \(k=0\) uses \(p_{-1}\), while primes.tex41–44 starts the indexed prime sequence at \(p_0=2\). This branch has no defined prime index in the stated convention.
~~~~

**Scope**  
Review-time pull request reference yes (#475 L151)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 63 · F8-TA-EN-SEQUENCE-BOUND-ZERO, TR-CARRIED-F8-TA-EN-SEQUENCE-BOUND-ZERO · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/computability/recursive-functions/sequences.tex#L151)

## OLP-080014cffb0

**Reported** · mathematics

content/computability/recursive-functions/sequences.tex · line 159

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{align*} \fn{concat}(s,t) = {} & \bmin{v < \fn{sequenceBound}(s+t,\len{s} + \len{t})}{} \\ & \quad(\len{v} = \len{s} + \len{t} \land {}\\ & \qquad \bforall{i < \len{s}}{((v)_i = (s)_i) \land {} \\ & \qquad \bforall{j < \len{t}}{((v)_{\len{s}+j} = (t)_j)})} \end{align*}
~~~~

**Correction or proposal**

~~~~text
Close the \bforall{i<\len{s}} scope before \bforall{j<\len{t}} and conjoin \bforall{i<\len{v}}{(p_i \mid v)}.
~~~~

**Evidence**

~~~~text
Two bugs in the bounded-search definition of concat: (1) \bforall{j<\len{t}} is mistakenly nested inside \bforall{i<\len{s}}, becoming vacuous when s = \emptyseq; (2) without requiring p_i \mid v for all i < \len{v}, the least v can be a non-sequence code such as 3. ((1) For s = \emptyseq (\len{s}=0) and t = \tuple{5} = 64, \bforall{i<0}{...} is vacuously true, so the formula returns v = 2 = \tuple{0} \neq \tuple{5}; (2) for s = t = \tuple{0} = 2, non-code v = 3 < 6 has \len{3} = 2 and (3)_0 = (3)_1 = 0, so without \bforall{i<\len{v}}{(p_i \mid v)} the search returns 3 instead of 6 = \tuple{0,0}.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L161)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 64 · EFR-044, TR-CARRIED-EFR-044 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/computability/recursive-functions/sequences.tex#L159)

## OLP-2815c15ba4b

**Reported** · mathematics

content/computability/recursive-functions/sequences.tex · line 166

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
& \qquad \bforall{i < \len{s}}{((v)_i = (s)_i) \land {} \\ & \qquad \bforall{j < \len{t}}{((v)_{\len{s}+j} = (t)_j)})}
~~~~

**Correction or proposal**

~~~~text
Close $\bforall{i < \len{s}}{((v)_i = (s)_i)}$ before $\land \bforall{j < \len{t}}{((v)_{\len{s}+j} = (t)_j)}$ and add $\bforall{i < \len{v}}{(p_i \mid v)}$.
~~~~

**Evidence**

~~~~text
Nests the second bounded quantifier inside the first (making it vacuous when $\len{s}=0$) and omits a prime-divisibility check that $v$ is a valid sequence code. (Nesting drops the $t$-clause when $\len{s}=0$, and omitting $p_i \mid v$ lets non-code $v=3$ beat $6$ for $\fn{concat}(2,2)$.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L166)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 65 · FR-B-025, TR-CARRIED-FR-B-025 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/computability/recursive-functions/sequences.tex#L166)

## OLP-f5c19acb57b

**Reported** · mathematics

content/computability/recursive-functions/sequences.tex · line 189

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The function $\fn{subseq}(s, i, n)$ which returns the subsequence of $s$ of length~$n$ beginning at the $i$th element, is primitive recursive.
~~~~

**Correction or proposal**

~~~~text
Specify the value of $\fn{subseq}(s, i, n)$ when $i + n > \len{s}$ (e.g., padding with $0$s or truncating).
~~~~

**Evidence**

~~~~text
Omits specifying the output of $\fn{subseq}(s, i, n)$ when $i + n > \len{s}$. (A total primitive recursive function on $\Nat^3$ must be specified even when the requested slice passes the end of $s$.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L190)

**Attribution**  
es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 66 · ES-FORM-02-09, F8-TA-EN-SUBSEQUENCE-RANGE, TR-CARRIED-ES-FORM-02-09 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/computability/recursive-functions/sequences.tex#L189)

## OLP-4047949c756

**Reported** · mathematics

content/computability/recursive-functions/trees.tex · line 38

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Now we can define a helper function $\fn{hSubtreeSeq}(t,n)$ which computes the sequence of all subtrees which are $n$ nodes removed from the root. The sequence of subtrees of~$t$ which is $0$ nodes removed from the root---in other words, begins at the root of~$t$---is the sequence consisting just of~$t$. To obtain a sequence of all level~$n+1$ subtrees of $t$, we concatenate the level $n$ subtrees with a sequence consisting of all immediate subtrees of the level $n$ subtrees.
~~~~

**Correction or proposal**

~~~~text
Change "$n$ nodes removed" to "at most $n$ nodes removed", and "level $n+1$" / "level $n$" to "up to level $n+1$" / "up to level $n$".
~~~~

**Evidence**

~~~~text
Describes \fn{hSubtreeSeq}(t,n) as computing subtrees that are (exactly) n nodes removed / level n, whereas the actual recurrence concatenates previous levels and computes all subtrees at distance at most n (up to level n). (For a root t with two leaves d_1, d_2, \fn{hSubtreeSeq}(t,1) = \tuple{t} \concat \tuple{d_1,d_2} = \tuple{t,d_1,d_2} includes depth 0 and depth 1; likewise line 67 obtains ALL subtrees via \fn{hSubtreeSeq}(t,t), which only holds because depth \leq t is accumulated.)
~~~~

**Scope**  
Review-time pull request reference yes (#475 L42)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 67 · EFR-045, FR-B-026 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/computability/recursive-functions/trees.tex#L38)
