# Open Logic Project · Sets functions relations

Open Logic Project contributors

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

78 reported

## OLP-9f37e85a603

**Reported** · mathematics

content/sets-functions-relations/arithmetization/cauchy.tex · line 175

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{thm} Every non-empty set of Cauchy sequences with an upper bound has a least upper bound. \end{thm} \begin{proof}[Proof sketch] Let $S$ be any non-empty set of Cauchy sequences with an upper bound. So there is some $p \in \Rat$ such that $p_{\Real}$ is an upper bound for $S$. Let $r \in S$; then there is some $q \in \Rat$ such that $q_{\Real} < r$.
~~~~

**Correction or proposal**

~~~~text
State the completeness theorem for non-empty upper-bounded sets of equivalence classes of Cauchy sequences (reals), and use consistent notation for members of S throughout the proof.
~~~~

**Evidence**

~~~~text
While commit 4431d10 fixed the ordered-field theorem (line 162) and exercise (line 170) to name equivalence classes under \Realequiv, the completeness theorem (lines 176-179) and proof (lines 181-226) still call S a 'set of Cauchy sequences' and inconsistently treat r \in S as a real class ($q_\Real < r$ on line 184) while wrapping h \in S as $\equivrep{h}{}$ on lines 201, 206, 215, 224. (Raw Cauchy sequences are not even anti-symmetrically ordered (distinct sequences $f \neq g$ with $f \Realequiv g$ would both be least upper bounds), and lines 184 vs 201 type-clash by comparing $q_\Real < r$ for $r \in S$ vs $\equivrep{h}{} \leq (a_n)_\Real$ for $h \in S$.)
~~~~

**Scope**  
Review-time pull request reference yes (#472 L184)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1162 · BN-SRC-015, TR-CARRIED-BN-SRC-015 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/arithmetization/cauchy.tex#L175)

## OLP-05f60a49854

**Reported** · mathematics

content/sets-functions-relations/arithmetization/cauchy.tex · line 211

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Note that the function $(f-g)$ tends to $0$, since the difference between $f$ and $g$ halves at each step.
~~~~

**Correction or proposal**

~~~~text
State that the difference between $f$ and $g$ is at most halved at each step (i.e. $0 \leq f(n+1) - g(n+1) \leq \frac{1}{2}(f(n)-g(n))$), or make one branch strict.
~~~~

**Evidence**

~~~~text
Claims the difference f(n) - g(n) strictly halves at every step, whereas both non-strict guards ($\leq (a_n)_\Real$ and $\geq (a_n)_\Real$) can hold simultaneously when $a_n = \max(S)$, collapsing the gap immediately to 0. (Take $S = \{c_1\}$, $p = f(0) = 2$, $q = g(0) = 0$; then $a_0 = 1$, both $(\forall h\in S)\equivrep{h}{} \leq 1_\Real$ and $(\exists h\in S)\equivrep{h}{} \geq 1_\Real$ hold, so $f(1) = g(1) = 1$ and $f(1) - g(1) = 0 \neq 1 = (f(0) - g(0))/2$.)
~~~~

**Scope**  
Review-time pull request reference yes (#472 L212)

**Attribution**  
bn, ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1163 · BN-SRC-016, F9-EN-SFR-CAUCHY-HALVING, TR-CARRIED-BN-SRC-016 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/arithmetization/cauchy.tex#L211)

## OLP-cf68299065d

**Reported** · mathematics

content/sets-functions-relations/arithmetization/checking-details.tex · line 107

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
In the context of order relations, connectedness is sometimes called \emph{trichotomy}, since for any $a$ and $b$ we have $a \leq b \lor a = b \lor a \geq b$.
~~~~

**Correction or proposal**

~~~~text
Change $a \leq b \lor a = b \lor a \geq b$ to $a < b \lor a = b \lor a > b$.
~~~~

**Evidence**

~~~~text
Writes non-strict inequalities $a \leq b \lor a = b \lor a \geq b$ for trichotomy, making the middle disjunct $a = b$ redundant instead of expressing the three mutually exclusive cases. (When $a = b$, all three disjuncts of $a \leq b \lor a = b \lor a \geq b$ hold simultaneously (not a trichotomy), whereas $a < b \lor a = b \lor a > b$ gives the standard three mutually exclusive alternatives.)
~~~~

**Scope**  
Review-time pull request reference yes (#472 L108)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1164 · EFR-290, FR-B-186 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/arithmetization/checking-details.tex#L107)

## OLP-3b2eb25d9e1

**Reported** · mathematics

content/sets-functions-relations/arithmetization/checking-details.tex · line 127

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{defn}\ollabel{orderedfield} An \emph{ordered field} is an ordered ring which also satisfies: \begin{align*} \emph{Multiplicative Inverse}& & (\forall a \in S \setminus \{0\})(\exists b \in S) a\times b& = 1 \end{align*} \end{defn}
~~~~

**Correction or proposal**

~~~~text
Add the requirement $0 \neq 1$ to Definition orderedfield.
~~~~

**Evidence**

~~~~text
The definition of ordered field omits the non-triviality axiom $0 \neq 1$, so the one-element zero ring $\{0\}$ satisfies the multiplicative inverse axiom vacuously. (Take $S = \{0\}$ with $0 = 1$, $0+0=0$, $0\times 0=0$, $0\leq 0$: all ordered-ring axioms hold and $S \setminus \{0\} = \emptyset$ satisfies Multiplicative Inverse vacuously, even though the zero ring is not a field.)
~~~~

**Scope**  
Review-time pull request reference yes (#472 L132)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1165 · BN-SRC-011 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/arithmetization/checking-details.tex#L127)

## OLP-aeb0b926a00

**Reported** · mathematics

content/sets-functions-relations/arithmetization/checking-details.tex · line 131

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
An \emph{ordered field} is an ordered ring which also satisfies: \begin{align*} \emph{Multiplicative Inverse}& & (\forall a \in S \setminus \{0\})(\exists b \in S) a\times b& = 1 \end{align*}
~~~~

**Correction or proposal**

~~~~text
Add the condition $0 \neq 1$ to the definition of an ordered field.
~~~~

**Evidence**

~~~~text
The definition of an ordered field omits the non-triviality requirement $0 \neq 1$. (Without $0 \neq 1$, the trivial one-element ring $\{0\}$ vacuously satisfies the multiplicative inverse axiom since $S \setminus \{0\} = \emptyset$.)
~~~~

**Scope**  
Review-time pull request reference yes (#472 L132)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1166 · ES-FORM-17-01 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/arithmetization/checking-details.tex#L131)

## OLP-0a9eac27d93

**Reported** · mathematics

content/sets-functions-relations/arithmetization/checking-details.tex · line 170

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Similar efforts will allow you to check that $\alpha - \beta$ and $\alpha \times \beta$ and $\alpha \div \beta$ are cuts (in the last case, ignoring the case where $\beta$ is the zero-cut).
~~~~

**Correction or proposal**

~~~~text
Either define $\alpha - \beta$ (e.g. $\alpha + (-\beta)$) and $\alpha \div \beta$ (via multiplicative inverses) in cuts.tex, or restrict this remark to $-\alpha$ and $\alpha \times \beta$.
~~~~

**Evidence**

~~~~text
Asks the reader to verify that $\alpha - \beta$ and $\alpha \div \beta$ are cuts even though neither subtraction nor division (nor multiplicative inverse) of Dedekind cuts was defined in cuts.tex (their draft lines 90 and 93-94 are commented out). (In OpenLogic/content/sets-functions-relations/arithmetization/cuts.tex lines 88-108, only $\alpha + \beta$, $-\alpha$, and $\alpha \times \beta$ are active; $\alpha - \beta$ and $\alpha \div \beta$ are commented out with `%`.)
~~~~

**Scope**  
Review-time pull request reference other lines (#472)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1167 · BN-SRC-012 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/arithmetization/checking-details.tex#L170)

## OLP-29b3072a517

**Reported** · mathematics

content/sets-functions-relations/arithmetization/cuts.tex · line 105

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\mathord{-}(\mathord{-}\alpha \times \beta) &\text{if }\alpha < 0_\Real \text{ and }\beta > 0_\Real\\ \mathord{-}(\alpha \times \mathord{-}\beta) &\text{if }\alpha > 0_\Real \text{ and }\beta < 0_\Real
~~~~

**Correction or proposal**

~~~~text
Change $\beta > 0_\Real$ to $\beta \geq 0_\Real$ and $\alpha > 0_\Real$ to $\alpha \geq 0_\Real$ on lines 105-106 (or uncomment the zero-product stipulation on line 96).
~~~~

**Evidence**

~~~~text
The four active cases for cut multiplication ($\alpha,\beta \geq 0_\Real$; $\alpha < 0_\Real, \beta < 0_\Real$; $\alpha < 0_\Real, \beta > 0_\Real$; $\alpha > 0_\Real, \beta < 0_\Real$) leave products of a negative cut with $0_\Real$ undefined because the explicit zero-product clause on line 96 is commented out. (For $\alpha = (-1)_\Real < 0_\Real$ and $\beta = 0_\Real$, none of the four active clauses applies, leaving $(-1)_\Real \times 0_\Real$ undefined; with $\beta \geq 0_\Real$ we get $-((1)_\Real \times 0_\Real) = -0_\Real = 0_\Real$.)
~~~~

**Scope**  
Review-time pull request reference yes (#472 L105)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1169 · unmarked-cuts.tex-1, ES-RES-029, TR-CARRIED-unmarked-cuts.tex-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/arithmetization/cuts.tex#L105)

## OLP-851de4bfe74

**Reported** · notation

content/sets-functions-relations/arithmetization/cuts.tex · line 91

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\alpha \times \beta &= \Setabs{p \times q}{0 \leq p \in \alpha \land 0 \leq q \in \beta} \cup 0^\mathbb{R} & \text{if }\alpha, \beta \geq 0_\Real
~~~~

**Correction or proposal**

~~~~text
Replace $0^\mathbb{R}$ with $0_\Real$.
~~~~

**Evidence**

~~~~text
Writes $0^\mathbb{R}$ (superscript with raw \mathbb{R}) for the real zero cut instead of $0_\Real$ (subscript macro) used on the very same line and stipulated on line 86 ($p_\Real$). (Line 86 defines the embedded rational cut with a subscript $p_\Real$, and the guard on line 92 itself writes $0_\Real$, so $0^\mathbb{R}$ on line 92 is a clear typographical slip.)
~~~~

**Scope**  
Review-time pull request reference other lines (#472)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1168 · BN-SRC-010, TR-CARRIED-BN-SRC-010 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/arithmetization/cuts.tex#L91)

## OLP-15bd3e40068

**Reported** · wording

content/sets-functions-relations/arithmetization/reals.tex · line 80

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
This has an upper bound in the rationals; its !!{element}s< are all smaller than $3$, for example.
~~~~

**Correction or proposal**

~~~~text
Delete the stray '<' so it reads 'its !!{element}s are all smaller than $3$'.
~~~~

**Evidence**

~~~~text
There is a stray '<' character immediately after the token '!!{element}s'. (Line 80 of OpenLogic/content/sets-functions-relations/arithmetization/reals.tex at a699128f still contains the typo '!!{element}s<' introduced in commit 9334d56616.)
~~~~

**Scope**  
Review-time pull request reference yes (#472 L80)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1170 · BN-SRC-007, TR-CARRIED-BN-SRC-007 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/arithmetization/reals.tex#L80)

## OLP-7fc3442aae6

**Reported** · notation

content/sets-functions-relations/functions/function-basics.tex · line 105

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Given a natural number~$n$, $g$ will output the predecessor of the successor of the successor of~$x$, i.e., $x+1$.
~~~~

**Correction or proposal**

~~~~text
Use $x$ consistently ('Given a natural number~$x$, $g$ will output ... of~$x$, i.e., $x+1$').
~~~~

**Evidence**

~~~~text
ERRATA_APPLIED record matching OLFUN-003: inconsistent variable naming ($n$ then $x$) in Example examplefunext. (In the sentence on lines 105-107, '$n$' is introduced and never used while '$x$' appears unbound twice; uniform '$x$' restores agreement with line 103.)
~~~~

**Scope**  
Review-time pull request reference yes (#472 L105)

**Attribution**  
bn, es, ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1172 · EFR-293, OLFUN-003, FR-B-187, F8-PS-EN-0021-ARGUMENT-NAME · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/functions/function-basics.tex#L105)

## OLP-4452bffebcf

**Reported** · mathematics

content/sets-functions-relations/functions/function-basics.tex · line 69

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
We can make it functional by only returning the positive square root: $\sqrt{\phantom{X}} \colon \Nat \to \Real$.
~~~~

**Correction or proposal**

~~~~text
Use 'nonnegative (principal) square root' instead of 'positive square root'.
~~~~

**Evidence**

~~~~text
ERRATA_APPLIED record matching OLFUN-002: returning only the positive square root on domain $\Nat$ excludes $0$ because $\sqrt{0}=0$ is not positive. (Since $0 \in \Nat$ in OpenLogic and $0$ is neither positive nor negative, $\sqrt{\phantom{X}} \colon \Nat \to \Real$ must take the nonnegative square root at $0$.)
~~~~

**Scope**  
Review-time pull request reference yes (#472 L70)

**Attribution**  
bn, es, ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1171 · EFR-295, OLFUN-002, FR-B-188, F8-PS-EN-0021-ZERO-SQUARE-ROOT · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/functions/function-basics.tex#L69)

## OLP-cf138069c44

**Reported** · mathematics

content/sets-functions-relations/functions/functions-relations.tex · line 61

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Every function $f\colon A \to B$ has a graph, i.e., a relation on $A \times B$ defined by $f(x) = y$.
~~~~

**Correction or proposal**

~~~~text
Change 'a relation on $A \times B$' to 'a relation between $A$ and~$B$'.
~~~~

**Evidence**

~~~~text
ERRATA_APPLIED record matching OLFUN-004: the graph of $f\colon A \to B$ is a relation between $A$ and $B$ (subset of $A \times B$), not a relation on $A \times B$. (A relation on $A \times B$ is a subset of $(A \times B)^2$, contradicting $R_f \subseteq A \times B$ on line 25.)
~~~~

**Scope**  
Review-time pull request reference yes (#472 L61)

**Attribution**  
bn, es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1173 · EFR-296, OLFUN-004, FR-B-189, F8-PS-EN-0023-GRAPH-RELATION-CARRIER, TR-CARRIED-EFR-296 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/functions/functions-relations.tex#L61)

## OLP-5f4114ac4fc

**Reported** · mathematics

content/sets-functions-relations/functions/functions-relations.tex · line 91

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\oliflabeldef{sfr:rel:ops:sec}{These notions are exactly as one would expect, given the definitions in \olref[sfr][rel][ops]{sec} and our identification of functions with relations. But two other operations---inverses and relative products---require a little more detail. We will provide that in \olref[inv]{sec} and \olref[cmp]{sec}.}{}
~~~~

**Correction or proposal**

~~~~text
Qualify the comparison: function restriction corresponds to $R_f\cap(C\times B)$, while the earlier relation restriction restricts both coordinates. Retain the exact image correspondence.
~~~~

**Evidence**

~~~~text
The cited relation restriction is $R\cap C^2$, whereas the displayed function restriction at lines81–85 retains all graph pairs whose first coordinate lies in $C$. For $f:\{0\}\to\{1\}$ with $f(0)=1$ and $C=\{0\}$, the function restriction has graph $\{(0,1)\}$ and the cited two-coordinate relation restriction has empty graph. The image definitions do agree by $\{f(x):x\in C\}=\{y:\exists x\in C\,R_fxy\}$.
~~~~

**Scope**  
Review-time pull request reference yes (#472 L95)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1174 · F8-PS-EN-0023-RESTRICTION-CARRIER, TR-CARRIED-F8-PS-EN-0023-RESTRICTION-CARRIER · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/functions/functions-relations.tex#L91)

## OLP-a1cc8d3d4d9

**Reported** · mathematics

content/sets-functions-relations/functions/functions-relations.tex · line 95

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\oliflabeldef{sfr:rel:ops:sec}{These notions are exactly as one would expect, given the definitions in \olref[sfr][rel][ops]{sec} and our identification of functions with relations.
~~~~

**Correction or proposal**

~~~~text
Explicitly note that function restriction restricts only the first coordinate to $C$ rather than intersecting $R_f$ with $C^2$.
~~~~

**Evidence**

~~~~text
ERRATA_APPLIED record matching OLFUN-005: function restriction restricts only the domain coordinate to $C$, differing from two-coordinate relation restriction $R \cap C^2$ in relations/operations.tex. (Line 84 defines $\funrestrictionto{f}{C}=\Setabs{\tuple{x,y}\in R_f}{x\in C}$ whereas relations/operations.tex line 28 defines $\funrestrictionto{R}{C}=R\cap C^2$; they disagree whenever $f(x)\notin C$ for some $x\in C$.)
~~~~

**Scope**  
Review-time pull request reference yes (#472 L95)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1175 · EFR-297, OLFUN-005, FR-B-190, TR-CARRIED-EFR-297 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/functions/functions-relations.tex#L95)

## OLP-6d76b036fda

**Reported** · mathematics

content/sets-functions-relations/functions/inverses.tex · line 142

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
There is a slightly more general way to extract inverses. We saw in \olref[kin]{sec} that every function $f$ induces !!a{surjection} $f' \colon A \to \ran{f}$ by letting $f'(x) = f(x)$ for all $x \in A$. Clearly, if $f$~is !!{injective}, then $f'$~is !!{bijective}, so that it has a unique inverse by \olref{prop:bijection-inverse}. By a very minor abuse of notation, we sometimes call the inverse of $f'$ simply ``the inverse of~$f$.''
~~~~

**Correction or proposal**

~~~~text
Cite prop:inverse-unique together with prop:bijection-inverse, or explicitly derive uniqueness from the inverse equations. The mathematical conclusion remains the same.
~~~~

**Evidence**

~~~~text
The cited prop:bijection-inverse at lines127–131 states existence and the inverse equations. The separate prop:inverse-unique at lines167–174 supplies the explicit uniqueness result. The present reference attributes both existence and uniqueness to the existence proposition.
~~~~

**Scope**  
Review-time pull request reference yes (#472 L149)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1176 · F8-PS-EN-0024-UNIQUENESS-REFERENCE, TR-CARRIED-F8-PS-EN-0024-UNIQUENESS-REFERENCE · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/functions/inverses.tex#L142)

## OLP-299dca30bbd

**Reported** · mathematics

content/sets-functions-relations/functions/inverses.tex · line 148

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Clearly, if $f$~is !!{injective}, then $f'$~is !!{bijective}, so that it has a unique inverse by \olref{prop:bijection-inverse}.
~~~~

**Correction or proposal**

~~~~text
Cite both prop:bijection-inverse and prop:inverse-unique (or drop 'unique' before prop:inverse-unique is established).
~~~~

**Evidence**

~~~~text
Cites only prop:bijection-inverse to justify that $f'$ has a 'unique inverse', whereas prop:bijection-inverse (lines 127-131) proves existence of an inverse without uniqueness; uniqueness is only proved later in prop:inverse-unique (line 167). (Lines 128-130 read 'there is a function $f^{-1}\colon B \to A$...' with no uniqueness clause; uniqueness is proved at lines 167-175 (prop:inverse-unique).)
~~~~

**Scope**  
Review-time pull request reference yes (#472 L149)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1177 · EFR-298, FR-B-191, TR-CARRIED-EFR-298 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/functions/inverses.tex#L148)

## OLP-f92595c5d34

**Reported** · mathematics

content/sets-functions-relations/inductive-defs-proofs/introduction.tex · line 62

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{ex} The sum of the first $n$ natural numbers is $\frac{n(n+1)}{2}$. \\ \textbf{Base case.} The sum of the first 0 natural numbers is $0= \frac{0\cdot 1}{2}$.\\
~~~~

**Correction or proposal**

~~~~text
Phrase the claim and base case as 'the sum of the natural numbers from $0$ to $n$' (and 'from $0$ to $0$') to match $0 + 1 + \ldots + k = k(k+1)/2$.
~~~~

**Evidence**

~~~~text
States 'the sum of the first $n$ natural numbers is $n(n+1)/2$' under the book's convention $0 \in \Nat$, whereas the proof sums $0 + 1 + \dots + n$ (the $n+1$ natural numbers from $0$ through $n$; the first $n$ natural numbers $0, \dots, n-1$ sum to $n(n-1)/2$). (Line 36 establishes $0 \in \Nat$. For $n=1$, the first $1$ natural number is $0$ (sum $0 \neq 1\cdot 2/2 = 1$), whereas line 71 explicitly sums $0 + 1 + \ldots + k$.)
~~~~

**Scope**  
Review-time pull request reference yes (#472 L63)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1178 · BN-SRC-680, EFR-300, FR-B-192, TR-CARRIED-BN-SRC-680 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/inductive-defs-proofs/introduction.tex#L62)

## OLP-dfa7c411582

**Reported** · mathematics

content/sets-functions-relations/inductive-defs-proofs/introduction.tex · line 81

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
&= \frac{2k + k + 2k +2}{2} \\
~~~~

**Correction or proposal**

~~~~text
Change '\frac{2k + k + 2k +2}{2}' to '\frac{k^2 + k + 2k + 2}{2}'.
~~~~

**Evidence**

~~~~text
In the algebraic expansion of $(k(k+1) + 2(k+1))/2$, the first term in the numerator is written as $2k$ instead of $k^2$. ($k(k+1) + 2(k+1) = k^2 + k + 2k + 2 = (k+1)(k+2)$; at $k=3$, $(2k+k+2k+2)/2 = 17/2 \neq 10 = (k+1)(k+2)/2$.)
~~~~

**Scope**  
Review-time pull request reference yes (#472 L81)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1179 · BN-SRC-679, EFR-301, FR-B-193, TR-CARRIED-BN-SRC-679 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/inductive-defs-proofs/introduction.tex#L81)

## OLP-9e19ca627a4

**Reported** · mathematics

content/sets-functions-relations/inductive-defs-proofs/introduction.tex · line 89

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Each operator can be seen as corresponding to a function of !!{formula}s that returns a new !!{formula} joining these two together with the operator in question.
~~~~

**Correction or proposal**

~~~~text
Say each operator corresponds to a function taking the appropriate number of formulas (one or two) and returning a new formula.
~~~~

**Evidence**

~~~~text
Asserts that every formula-building operator joins 'two' formulas together, conflating binary connectives with unary operators ($\lnot$, $\lforall[x]$, $\lexists[x]$) that act on a single formula. (Line 97 immediately gives $\lnot !A$ and lines 118, 128, 130 list unary cases $\lnot$, $\lforall[]$, and $\lexists[]$, which take one formula rather than joining two.)
~~~~

**Scope**  
Review-time pull request reference yes (#472 L92)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1181 · BN-SRC-682, ES-RES-030, TR-CARRIED-BN-SRC-682 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/inductive-defs-proofs/introduction.tex#L89)

## OLP-b9b02829047

**Reported** · notation

content/sets-functions-relations/inductive-defs-proofs/introduction.tex · line 89

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
For example, the function that joins two !!{formula}s $!!^a$ and $!B$ into a conjunction can be written as $\mathcal E _\land (!!^a, !B) = !!^a \land !B$. We can call these \emph{formula-building functions}. The set of !!{formula}s is closed these functions: whenever $!!^a$ and $!B$ are !!{formula}s, so are $\lnot !!^a$, $!!^a \land !B$, etc.
~~~~

**Correction or proposal**

~~~~text
Replace every occurrence of '!!^a' on lines 93-98 with '!A'.
~~~~

**Evidence**

~~~~text
Uses malformed non-compiling OLP token '$!!^a$' in five math expressions (lines 93-98) instead of formula metavariable '$!A$' (which is used properly on lines 112-130). (OpenLogic's formula-metavariable token is '!A' (matching '!B' right beside it and lines 112-130); '!!^a' is an invalid token syntax that fails LaTeX compilation (kept compilable '!A' in bn per Rule 4b).)
~~~~

**Scope**  
Review-time pull request reference yes (#472 L92)

**Attribution**  
bn, es, ta, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1180 · BN-SRC-681, ES-FORM-17-02, GEMINI-TA-EF-005, TR-CARRIED-BN-SRC-681 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/inductive-defs-proofs/introduction.tex#L89)

## OLP-07ff90a426d

**Reported** · notation

content/sets-functions-relations/inductive-defs-proofs/introduction.tex · line 93

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
question. For example, the function that joins two !!{formula}s $!!^a$ and $!B$ into a conjunction can be written as $\mathcal E _\land (!!^a, !B) = !!^a \land !B$. We can call these \emph{formula-building   functions}. The set of !!{formula}s is closed these functions: whenever $!!^a$ and $!B$ are !!{formula}s, so are $\lnot !!^a$, $!!^a \land
~~~~

**Correction or proposal**

~~~~text
Replace $!!^a$ with $!A$.
~~~~

**Evidence**

~~~~text
Non-compiling $!!^a$ triggers fatal TeX error when compiled.
~~~~

**Scope**  
Review-time pull request reference yes (#472 L92)

**Attribution**  
tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1182 · GEMINI-TR-EF-003 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/inductive-defs-proofs/introduction.tex#L93)

## OLP-93ed6ff08cf

**Reported** · mathematics

content/sets-functions-relations/infinite/card-sb.tex · line 27

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\[ \Closureofunder{f}{B} = \bigcap \Setabs{X}{B \subseteq X \text{ and $X$ is $f$-closed}} \] for each set $B$ and function~$f$. Defined thus, $\Closureofunder{f}{B}$ is the smallest $f$-closed set containing~$B$, in that: \begin{lem}\ollabel{Closureprops} For any function $f$, and any $B$:
~~~~

**Correction or proposal**

~~~~text
Restrict the definition and Lemma Closureprops to a function $f\colon D \to D$ and a subset $B \subseteq D$ (so $\ran{f} \cup B$ is $f$-closed and the intersection is nonempty).
~~~~

**Evidence**

~~~~text
Unmarked Bengali edit restricted both the definition of $\Closureofunder{f}{B}$ and Lemma Closureprops to $f\colon D \to D$ and $B \subseteq D$, because English quantifies over arbitrary $f$ and $B$ without requiring $B$ and $\ran{f}$ to lie in $\dom{f}$. (Take $f\colon\{0\}\to\{1\}$ with $f(0)=1$ and $B=\{0\}$ (or any $B \not\subseteq \dom{f}$): no set $X \supseteq B$ satisfies $(\forall x\in X) f(x)\in X$ since $f(1)$ is undefined, so $\Closureofunder{f}{B} = \bigcap\emptyset$ does not exist.)
~~~~

**Scope**  
Review-time pull request reference yes (#472 L28)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1183 · unmarked-card-sb-1, ES-FORM-17-03, TR-CARRIED-unmarked-card-sb-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/infinite/card-sb.tex#L27)

## OLP-33987d902af

**Reported** · notation

content/sets-functions-relations/infinite/card-sb.tex · line 52

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If $A \subseteq B \subseteq C$ and $\cardeq{A}{C}$, then $\cardeq{A}{B}$ and~$\cardeq{}{C}$.
~~~~

**Correction or proposal**

~~~~text
Replace '$\cardeq{}{C}$' with '$\cardeq{B}{C}$'.
~~~~

**Evidence**

~~~~text
Writes $\cardeq{}{C}$ with an empty first argument instead of $\cardeq{B}{C}$. (The empty first argument renders as $\approx C$ instead of $B \approx C$, matching line 67's proof target $\cardeq{B}{C}$.)
~~~~

**Scope**  
Review-time pull request reference yes (#472 L52)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1184 · ES-FORM-17-04, TR-CARRIED-ES-FORM-17-04 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/infinite/card-sb.tex#L52)

## OLP-adb2c7e222d

**Reported** · mathematics

content/sets-functions-relations/infinite/dedekind-algebra.tex · line 33

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item[3$'$.] The natural numbers are the smallest set that is \emph{closed under the successor function}: that is, if we apply $s$ to any !!{element} of the set, we obtain another !!{element} of the set.
~~~~

**Correction or proposal**

~~~~text
Add 'containing $0$' (i.e., 'the smallest set containing $0$ that is closed under the successor function').
~~~~

**Evidence**

~~~~text
Unmarked Bengali edit inserted 'containing $0$' into item 3', because English omits the base-element requirement and calls $\Nat$ 'the smallest set that is closed under the successor function'. (The empty set $\emptyset$ vacuously satisfies $(\forall x \in \emptyset)\, s(x) \in \emptyset$ and is strictly smaller than $\Nat$, so without requiring $0$ to belong to the set, the smallest $s$-closed set is $\emptyset$, not $\Nat$.)
~~~~

**Scope**  
Review-time pull request reference yes (#472 L34)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1185 · unmarked-dedekind-algebra-1, ES-FORM-17-05, TR-CARRIED-unmarked-dedekind-algebra-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/infinite/dedekind-algebra.tex#L33)

## OLP-1e34feafeb0

**Reported** · mathematics

content/sets-functions-relations/infinite/dedekind-algebra.tex · line 37

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{defn}\ollabel{Closure} For any function $f$, the set $X$ is $f$-\emph{closed} {iff} $(\forall x \in X)f(x) \in X$. Now define, for any $o$: $$\closureofunder{f}{o} = \bigcap\Setabs{X}{o \in X\text{ and }X \text{ is $f$-closed}}$$ \end{defn}
~~~~

**Correction or proposal**

~~~~text
State the definition for a function $f \colon A \to A$, subsets $X \subseteq A$, and $o \in A$, with $\Setabs{X \subseteq A}{o \in X \text{ and } X \text{ is $f$-closed}}$.
~~~~

**Evidence**

~~~~text
Defines $f$-closure via unrestricted comprehension over all $f$-closed sets $X$ without specifying a domain $A$ with $f \colon A \to A$, $o \in A$, and $X \subseteq A$. (Without $f \colon A \to A$ and $X \subseteq A$, $f(x)$ need not be defined on $X$ (or on $\ran{f} \cup \{o\}$ in the proof) and the comprehension is unrestricted.)
~~~~

**Scope**  
Review-time pull request reference yes (#472 L42)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1186 · ES-FORM-17-06, TR-CARRIED-ES-FORM-17-06 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/infinite/dedekind-algebra.tex#L37)

## OLP-35db83c2081

**Reported** · mathematics

content/sets-functions-relations/infinite/dedekind-algebra.tex · line 41

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
For any function $f$, the set $X$ is $f$-\emph{closed} {iff} $(\forall x \in X)f(x) \in X$. Now define, for any $o$: $$\closureofunder{f}{o} = \bigcap\Setabs{X}{o \in X\text{ and }X \text{ is $f$-closed}}$$
~~~~

**Correction or proposal**

~~~~text
Require $f\colon A \to A$ (with $X \subseteq A$) and $o \in A$ so $f(x)$ is defined on $X$ and the family of $f$-closed sets containing $o$ is guaranteed nonempty.
~~~~

**Evidence**

~~~~text
Defines $f$-closedness and $\closureofunder{f}{o}$ for arbitrary $f$ and $o$ without requiring $X \subseteq \dom{f}$ or ensuring that at least one $f$-closed set containing $o$ exists. (If $f\colon\{0\}\to\{1\}$ with $f(0)=1$ and $o=0$ (or $o \notin \dom{f}$), no $f$-closed set contains $o$, leaving $\closureofunder{f}{o} = \bigcap\emptyset$ undefined.)
~~~~

**Scope**  
Review-time pull request reference yes (#472 L42)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1187 · BN-SRC-783, TR-CARRIED-BN-SRC-783 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/infinite/dedekind-algebra.tex#L41)

## OLP-35143c28898

**Reported** · mathematics

content/sets-functions-relations/infinite/dedekind-algebra.tex · line 53

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{lem}\ollabel{closureproperties} For any function $f$ and any $o \in A$:
~~~~

**Correction or proposal**

~~~~text
State 'For any set $A$, any function $f\colon A \to A$, and any $o \in A$:'.
~~~~

**Evidence**

~~~~text
Mentions '$o \in A$' without binding the set $A$ or specifying $f\colon A \to A$, even though the proof relies on $\ran{f} \cup \{o\}$ being $f$-closed. ($A$ is completely unbound in Lemma closureproperties (never introduced earlier in the file), and for non-endomap $f\colon\{0\}\to\{1\}$ with $o=0$, $\ran{f}\cup\{o\}=\{0,1\}$ is not $f$-closed since $f(1)$ is undefined.)
~~~~

**Scope**  
Review-time pull request reference yes (#472 L54)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1188 · BN-SRC-018, ES-FORM-17-07, TR-CARRIED-BN-SRC-018 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/infinite/dedekind-algebra.tex#L53)

## OLP-3e6370c14b3

**Reported** · mathematics

content/sets-functions-relations/infinite/dedekind-induction.tex · line 24

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
By the definition of a Dedekind algebra, $N = \closureofunder{s}{o}$. Now if both ${o} \in X$ and $(\forall {n} \in N)(n \in X \lif {s}({n}) \in X)$, then $N = \closureofunder{s}{o} \subseteq X$.
~~~~

**Correction or proposal**

~~~~text
Show first that $N \cap X$ contains $o$ and is $s$-closed (using that $N$ is $s$-closed and the premise), hence by closure minimality $N = \closureofunder{s}{o} \subseteq N \cap X \subseteq X$.
~~~~

**Evidence**

~~~~text
Jumps directly from the theorem's hypotheses to $\closureofunder{s}{o} \subseteq X$ without passing to $N \cap X$, even though an arbitrary set $X$ need not itself be $s$-closed (since $s$ is only defined on $N$), so Lemma closureproperties(3) cannot be applied directly to $X$. (Take $X = N \cup \{a\}$ with $a \notin N$; $X$ satisfies the hypotheses yet $s(a)$ is undefined so $X$ is not $s$-closed. Minimality applies only to $N \cap X$, which the English proof omits.)
~~~~

**Scope**  
No pull request matched in the review.

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1189 · BN-SRC-017, TR-CARRIED-BN-SRC-017 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/infinite/dedekind-induction.tex#L24)

## OLP-438226ee297

**Reported** · mathematics

content/sets-functions-relations/relations/equivalence-relations.tex · line 56

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{ex} A nice example of equivalence relations comes from modular arithmetic. For any $a$, $b$, and $n \in \PosInt$, say that $a \equiv_n b$ iff dividing $a$ by~$n$ gives the same remainder as dividing $b$ by~$n$. (Somewhat more symbolically: $a \equiv_n b$ iff, for some $k \in \Int$, $a - b = kn$.) Now, $\equiv_n$ is an equivalence relation, for any~$n$. And there are exactly $n$ distinct equivalence classes generated by~$\equiv_n$; that is, $\equivclass{\Nat}{\equiv_n}$ has $n$ !!{element}s. These are: the set of numbers divisible by $n$ without remainder, i.e., $\equivrep{0}{\equiv_n}$; the set of numbers divisible by $n$ with remainder~$1$, i.e., $\equivrep{1}{\equiv_n}$; \ldots; and the set of numbers divisible by~$n$ with remainder~$n-1$, i.e.,~$\equivrep{n-1}{\equiv_n}$.
~~~~

**Correction or proposal**

~~~~text
Upstream review: state the intended domains explicitly, for example $a,b\in\Nat$ and $n\in\PosInt$, consistently with the later quotient and zero class. The Pashto candidate preserves the accepted coordinated wording and changes no mathematics in response to this note.
~~~~

**Evidence**

~~~~text
The exact coordinated phrase is “For any $a$, $b$, and $n \in \PosInt$”; its positive-integer domain can govern all three variables. The same example then takes the quotient over $\Nat$ and explicitly names the class of $0$. The active definitions give $\PosInt=\{1,2,3,\dots\}$ and $\Nat=\{0,1,2,3,\dots\}$. The domain scope of the coordinated phrase therefore needs clarification relative to the later quotient and zero class; this record makes no claim that the phrase supplies no domain for $a$ and $b$.
~~~~

**Scope**  
Review-time pull request reference yes (#472 L65)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1190 · EN-F8-PS-FIRST20-MODULAR-DOMAIN, TR-CARRIED-EN-F8-PS-FIRST20-MODULAR-DOMAIN · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/relations/equivalence-relations.tex#L56)

## OLP-db72bf4393e

**Reported** · mathematics

content/sets-functions-relations/relations/equivalence-relations.tex · line 63

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
For any $a$, $b$, and $n \in \PosInt$, say that $a \equiv_n b$ iff dividing $a$ by~$n$ gives the same remainder as dividing $b$ by~$n$. (Somewhat more symbolically: $a \equiv_n b$ iff, for some $k \in \Int$, $a - b = kn$.) Now, $\equiv_n$ is an equivalence relation, for any~$n$. And there are exactly $n$ distinct equivalence classes generated by~$\equiv_n$; that is, $\equivclass{\Nat}{\equiv_n}$ has $n$ !!{element}s. These are: the set of numbers divisible by $n$ without remainder, i.e., $\equivrep{0}{\equiv_n}$;
~~~~

**Correction or proposal**

~~~~text
Write 'For any $a, b \in \Nat$ and $n \in \PosInt$' (or '$a, b \in \Int$ and $n \in \PosInt$').
~~~~

**Evidence**

~~~~text
Scopes $a$, $b$, and $n$ all over $\PosInt$ (positive integers, excluding $0$), yet immediately takes the quotient $\equivclass{\Nat}{\equiv_n}$ and cites $\equivrep{0}{\equiv_n}$. (In OpenLogic $\PosInt = \{1, 2, \dots\}$ excludes $0$, so defining $\equiv_n$ only for $a, b \in \PosInt$ leaves $0$ outside its domain, contradicting $\equivclass{\Nat}{\equiv_n}$ and $\equivrep{0}{\equiv_n}$ on lines 70-72.)
~~~~

**Scope**  
Review-time pull request reference yes (#472 L65)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1191 · EFR-303, FR-B-194, TR-CARRIED-EFR-303 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/relations/equivalence-relations.tex#L63)

## OLP-6e358682aeb

**Reported** · mathematics

content/sets-functions-relations/relations/orders.tex · line 71

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{ex} The \emph{extension} relation on a set of sequences~$A^*$ is the following: $s \sqsubseteq s'$ iff $s = \emptyseq$ (the empty sequence), $s = s'$, or $s = \tuple{s_1, \dots, s_n}$ and $s' = \tuple{s_1, \dots, s_n, s_{n+1}, \dots, s_m}$. If $s \sqsubseteq s'$ we also say that $s$ is an \emph{initial segment} of~$s'$. The extension relation on $A^*$ is a partial order but not a linear order, e.g., if $a \neq b$, then $ab \not\sqsubseteq ba$ and $ba \not\sqsubseteq ab$. \end{ex}
~~~~

**Correction or proposal**

~~~~text
Upstream review: qualify the nonlinearity statement or its alphabet. The Pashto candidate retains the accepted claim, while the earlier subset-order example keeps its separately accepted generality phrase.
~~~~

**Evidence**

~~~~text
The extension-order example says that the order on $A^*$ is not linear. For the one-letter alphabet $A=\{0\}$, its words are $0^n$ and the prefix relation compares them by their lengths, so that example needs an alphabet qualification.
~~~~

**Scope**  
Review-time pull request reference yes (#472 L78)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1192 · EN-F8-PS-FIRST20-PREFIX-LINEARITY, TR-CARRIED-EN-F8-PS-FIRST20-PREFIX-LINEARITY · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/relations/orders.tex#L71)

## OLP-f548b915073

**Reported** · mathematics

content/sets-functions-relations/relations/orders.tex · line 77

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The extension relation on $A^*$ is a partial order but not a linear order, e.g., if $a \neq b$, then $ab \not\sqsubseteq ba$ and $ba \not\sqsubseteq ab$.
~~~~

**Correction or proposal**

~~~~text
Change 'not a linear order' to 'not in general a linear order' (as line 55 already does for $\subseteq$).
~~~~

**Evidence**

~~~~text
Unconditionally claims the extension relation on $A^*$ is not a linear order, which is false when $A$ has fewer than two elements. (If $A = \{a\}$, then $A^* = \{\emptyseq, a, aa, \dots\}$ is linearly ordered by $\sqsubseteq$ (since $a^m \sqsubseteq a^n$ iff $m \le n$); if $A = \emptyset$, $A^* = \{\emptyseq\}$ is also linearly ordered.)
~~~~

**Scope**  
Review-time pull request reference yes (#472 L78)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1193 · EFR-304, FR-B-195, TR-CARRIED-EFR-304 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/relations/orders.tex#L77)

## OLP-4c41b7d34cf

**Reported** · notation

content/sets-functions-relations/relations/relations-as-sets.tex · line 81

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\] is the \emph{identity relation on}~$\Nat$. (Since the identity relation is popular, let's define $\Id{A}=\Setabs{\tuple{ x,x }}{x \in A}$ for any set $A$.) The subset of all pairs lying above the diagonal, i.e., \[   L = \{\tuple{ 0,1 },\tuple{ 0,2 },\ldots,\tuple{ 1,2 },   \tuple{ 1,3 }, \dots, \tuple{ 2,3 }, \tuple{ 2,4 },\ldots\}, \] is the \emph{less than} relation, i.e., $Lnm$ iff $n<m$. The subset of pairs below the diagonal, i.e., \[   G=\{ \tuple{ 1,0 },\tuple{ 2,0 },\tuple{     2,1 }, \tuple{ 3,0 },\tuple{ 3,1 },\tuple{ 3,2 }, \dots\}, \] is the \emph{greater than} relation, i.e., $Gnm$ iff $n>m$. The union of $L$ with $I$, which we might call $K=L\cup I$, is the \emph{less than or equal to} relation: $Knm$ iff $n \le m$. Similarly, $H=G \cup I$ is the \emph{greater than or equal to relation.} These relations
~~~~

**Correction or proposal**

~~~~text
Upstream review: introduce $I=\Id{\Nat}$ before those unions, or use the declared identity notation consistently. The Pashto candidate restores the three accepted $I$ occurrences.
~~~~

**Evidence**

~~~~text
The paragraph defines $\Id{A}$ and later uses $I$ in the unions defining $K$ and $H$, without introducing that letter in this source.
~~~~

**Scope**  
Review-time pull request reference yes (#472 L98)

**Attribution**  
ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1194 · EN-F8-PS-FIRST20-IDENTITY-SYMBOL · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/relations/relations-as-sets.tex#L81)

## OLP-b180f836bd6

**Reported** · notation

content/sets-functions-relations/relations/relations-as-sets.tex · line 96

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The union of $L$ with $I$, which we might call $K=L\cup I$, is the \emph{less than or equal to} relation: $Knm$ iff $n \le m$. Similarly, $H=G \cup I$ is the \emph{greater than or equal to relation.}
~~~~

**Correction or proposal**

~~~~text
Replace $I$ with $\Id{\Nat}$ in all three occurrences ('union of $L$ with $\Id{\Nat}$', '$K = L \cup \Id{\Nat}$', and '$H = G \cup \Id{\Nat}$').
~~~~

**Evidence**

~~~~text
Uses the undefined symbol $I$ three times instead of the identity-relation notation $\Id{\Nat}$ defined immediately above on line 84. (Line 84 introduces $\Id{A} = \Setabs{\tuple{x,x}}{x\in A}$ and never defines the bare letter $I$, so $I$ on lines 98-100 is an unbound symbol.)
~~~~

**Scope**  
Review-time pull request reference yes (#472 L98)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1195 · EFR-306, FR-B-196 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/relations/relations-as-sets.tex#L96)

## OLP-6c1191ac40e

**Reported** · mathematics

content/sets-functions-relations/relations/special-properties.tex · line 74

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
A$ we have both $Rxy$ and~$Ryx$.  \end{defn} Note that if $A \neq \emptyset$, then no irreflexive relation on~$A$ is reflexive and every asymmetric relation on~$A$ is also anti-symmetric. However, there are $R \subseteq A^2$ that are not reflexive and also not irreflexive, and there are anti-symmetric relations that are not asymmetric.
~~~~

**Correction or proposal**

~~~~text
Upstream review: add an explicit at-least-two-elements premise to that existence sentence. The Pashto candidate follows the accepted sentence without that additional premise.
~~~~

**Evidence**

~~~~text
The concluding existence claim omits a size qualification. On $A=\{a\}$, the only relations are $\emptyset$ and $\{\langle a,a\rangle\}$: the first is irreflexive and the second reflexive. Thus this displayed one-element domain supplies no relation with neither property.
~~~~

**Scope**  
Review-time pull request reference yes (#472 L81)

**Attribution**  
ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1196 · EN-F8-PS-FIRST20-NEITHER-REFLEXIVE-NOR-IRREFLEXIVE · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/relations/special-properties.tex#L74)

## OLP-f677ddee25d

**Reported** · mathematics

content/sets-functions-relations/relations/special-properties.tex · line 79

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Note that if $A \neq \emptyset$, then no irreflexive relation on~$A$ is reflexive and every asymmetric relation on~$A$ is also anti-symmetric. However, there are $R \subseteq A^2$ that are not reflexive and also not irreflexive, and there are anti-symmetric relations that are not asymmetric.
~~~~

**Correction or proposal**

~~~~text
State that if $A$ has at least two elements, there are $R \subseteq A^2$ that are neither reflexive nor irreflexive.
~~~~

**Evidence**

~~~~text
Asserts without requiring $|A| \ge 2$ that there exist relations $R \subseteq A^2$ that are neither reflexive nor irreflexive. (For a singleton $A = \{a\}$ (which satisfies $A \neq \emptyset$), $A^2 = \{\tuple{a,a}\}$ has only two subsets: $\emptyset$ (irreflexive) and $A^2$ (reflexive); neither is simultaneously non-reflexive and non-irreflexive.)
~~~~

**Scope**  
Review-time pull request reference yes (#472 L81)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1197 · EFR-307, FR-B-197 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/relations/special-properties.tex#L79)

## OLP-63afb4dba2c

**Reported** · mathematics

content/sets-functions-relations/relations/trees.tex · line 110

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{ex} Slightly more generally, the set of finite sequences of natural numbers~$\Nat^*$ with the extension relation~$\sqsubseteq$ is also a tree. It is obviously not finitely branching: every $s \in \Nat^*$ has infinitely many successors~$sn$, one for every $n \in \Nat$. Every $A \subseteq \Nat^*$ which is closed under~$\sqsubseteq$ is a \emph{subtree} of~$\Nat^*$. (That is, $A$ is such that if $s \in A$ and $s' \sqsubseteq s$, then also $s' \in A$.) All finite trees can be represented as finite subtrees of~$\Nat^*$. \end{ex}
~~~~

**Correction or proposal**

~~~~text
Upstream review: add a nonempty premise to the subtree example. The Pashto candidate retains the accepted premise.
~~~~

**Evidence**

~~~~text
The example says every downward-closed $A\subseteq\Nat^*$ is a subtree. The empty set satisfies that closure condition and has no root, while the preceding tree definition requires a root.
~~~~

**Scope**  
Review-time pull request reference yes (#472 L114)

**Attribution**  
ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1198 · EN-F8-PS-FIRST20-EMPTY-SUBTREE · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/relations/trees.tex#L110)

## OLP-4daae370ca1

**Reported** · mathematics

content/sets-functions-relations/relations/trees.tex · line 113

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Every $A \subseteq \Nat^*$ which is closed under~$\sqsubseteq$ is a \emph{subtree} of~$\Nat^*$. (That is, $A$ is such that if $s \in A$ and $s' \sqsubseteq s$, then also $s' \in A$.)
~~~~

**Correction or proposal**

~~~~text
Add 'nonempty' ('Every nonempty $A \subseteq \Nat^*$ which is closed under~$\sqsubseteq$...').
~~~~

**Evidence**

~~~~text
Calls every downward-closed subset $A \subseteq \Nat^*$ a subtree, including $A = \emptyset$, which has no root and therefore fails the section's definition of a tree. (Definition Tree (lines 49-54) requires a unique least element $r \in A$ (the root). $A = \emptyset$ is vacuously closed under $\sqsubseteq$ yet has no root, so it is not a tree.)
~~~~

**Scope**  
Review-time pull request reference yes (#472 L114)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1199 · EFR-308, FR-B-198 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/relations/trees.tex#L113)

## OLP-82b7810a3a5

**Reported** · mathematics

content/sets-functions-relations/sets/basics.tex · line 86

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
And, more generally, extensionality guarantees that there is always only one set of $x$'s such that $\phi(x)$. So, extensionality justifies calling  $\Setabs{x}{\phi(x)}$ \emph{the} set of $x$'s such that~$\phi(x)$.
~~~~

**Correction or proposal**

~~~~text
State uniqueness separately and refer to the applicable set-existence assumptions, preserving the later Russell discussion.
~~~~

**Evidence**

~~~~text
The paragraph attributes an always-one set assertion for an arbitrary predicate to extensionality. Its existence reading conflicts with the same chapter’s Russell predicate $x\notin x$: the chapter explicitly proves there is no corresponding set. The uniqueness and existence scope of this sentence needs clarification.
~~~~

**Scope**  
No pull request matched in the review.

**Attribution**  
ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1200 · EN-F8-AR-FIRST20-EXTENSIONALITY-EXISTENCE · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/sets/basics.tex#L86)

## OLP-5eb663b6b84

**Reported** · mathematics

content/sets-functions-relations/sets/pairs-and-products.tex · line 107

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{ex} If $A$ is a set, a \emph{word} over~$A$ is any sequence of !!{element}s of~$A$. A sequence can be thought of as an $n$-tuple of !!{element}s of~$A$. For instance, if $A = \{a, b, c\}$, then the sequence ``$bac$'' can be thought of as the triple~$\tuple{b, a, c}$. Words, i.e., sequences of symbols, are of crucial importance in computer science. By convention, we count !!{element}s of~$A$ as sequences of length~$1$, and $\emptyset$ as the sequence of length~$0$. The set of \emph{all} words over~$A$ then is \[ A^* = \{\emptyset\} \cup A \cup A^2 \cup A^3 \cup \dots \]
~~~~

**Correction or proposal**

~~~~text
Upstream review: specify a length-disjoint encoding of finite words and its exact relationship to the displayed powers. The Pashto candidate retains the accepted convention and union display.
~~~~

**Evidence**

~~~~text
The accepted convention identifies letters with words of length $1$ and identifies $\emptyset$ with the word of length $0$. For $A=\{\emptyset\}$, the same object therefore receives both lengths. The inherited length-tagged replacement addresses that issue but exceeds the accepted source.
~~~~

**Scope**  
Review-time pull request reference yes (#472 L121)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1201 · EN-F8-PS-FIRST20-WORD-LENGTH-CODING, TR-CARRIED-EN-F8-PS-FIRST20-WORD-LENGTH-CODING · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/sets/pairs-and-products.tex#L107)

## OLP-7fb7bc5e5ca

**Reported** · mathematics

content/sets-functions-relations/sets/unions-and-intersections.tex · line 118

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If $A$ is a set of sets, then $\bigcap A$ is the set of objects which all elements of~$A$ have in common: \begin{align*} \bigcap A & = \Setabs{x}{x \text{ belongs to every !!{element} of } A}, \text{ i.e.,}\\ & = \Setabs{x}{\text{for all } B \in A, x \in B} \end{align*}
~~~~

**Correction or proposal**

~~~~text
Change 'a set of sets' to 'a nonempty set of sets'.
~~~~

**Evidence**

~~~~text
Defines the arbitrary intersection $\bigcap A$ for any set of sets $A$ without requiring $A$ to be nonempty. (When $A = \emptyset$, the condition 'for all $B \in \emptyset$, $x \in B$' holds vacuously for every object $x$, making $\Setabs{x}{\forall B \in \emptyset, x \in B}$ the universal class rather than a set.)
~~~~

**Scope**  
Review-time pull request reference yes (#472 L121)

**Attribution**  
bn, es, ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1202 · EFR-314, FR-B-199, EN-F8-PS-FIRST20-FAMILY-INTERSECTION · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/sets/unions-and-intersections.tex#L118)

## OLP-ff4301ef51b

**Reported** · mathematics

content/sets-functions-relations/size-of-sets/comparing-size.tex · line 43

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Using this notation, we can say that a set $A$ is !!{enumerable} iff $\cardle{A}{\Nat}$, and that $A$ is !!{nonenumerable} iff $\cardless{\Nat}{A}$.
~~~~

**Correction or proposal**

~~~~text
Note that the equivalence '$A$ is nonenumerable iff $\cardless{\Nat}{A}$' uses (countable) Axiom of Choice.
~~~~

**Evidence**

~~~~text
Asserts that $A$ is nonenumerable iff $\cardless{\Nat}{A}$ without noting dependence on the Axiom of Choice. (In ZF without Choice, an infinite Dedekind-finite set $A$ is nonenumerable ($\cardle{A}{\Nat}$ fails) yet admits no injection $\Nat \to A$, so $\cardless{\Nat}{A}$ fails.)
~~~~

**Scope**  
Review-time pull request reference yes (#472 L44)

**Attribution**  
bn, es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1203 · EFR-316, FR-B-200, F8-PS-EN-0036-COUNTABLE-SUBSET-PRINCIPLE, TR-CARRIED-EFR-316 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/size-of-sets/comparing-size.tex#L43)

## OLP-17cf06594bd

**Reported** · mathematics

content/sets-functions-relations/size-of-sets/comparing-size.tex · line 81

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If $x \in g(x)$, then it does not satisfy $x \notin g(x)$, and so by the definition of~$\overline{A}$, we have $x \notin \overline{A}$. If $x \in \overline{A}$, it must satisfy the defining property of~$\overline{A}$, i.e., $x \in A$ and $x \notin g(x)$. Since $x$ was arbitrary, this shows that for each $x \in \overline{A}$, $x \in g(x)$ iff $x \notin \overline{A}$, and so $g(x) \neq \overline{A}$.
~~~~

**Correction or proposal**

~~~~text
Replace 'If $x \in \overline{A}$, it must satisfy...' with 'If $x \notin g(x)$, then since $x \in A$, it satisfies the defining property of $\overline{A}$, so $x \in \overline{A}$', and change 'for each $x \in \overline{A}$' to 'for each $x \in A$'.
~~~~

**Evidence**

~~~~text
Proves the contrapositive of the first direction instead of the converse ($x \notin g(x) \Rightarrow x \in \overline{A}$) and restricts the quantifier to $x \in \overline{A}$ instead of $x \in A$. ($x \in \overline{A} \Rightarrow x \notin g(x)$ is just the contrapositive of $x \in g(x) \Rightarrow x \notin \overline{A}$, and showing $\overline{A} \neq g(x)$ is needed for every $x \in A$, not only $x \in \overline{A}$.)
~~~~

**Scope**  
Review-time pull request reference yes (#472 L86)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1204 · FR-B-201, TR-CARRIED-FR-B-201 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/size-of-sets/comparing-size.tex#L81)

## OLP-867f2180015

**Reported** · mathematics

content/sets-functions-relations/size-of-sets/comparing-size.tex · line 84

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If $x \in g(x)$, then it does not satisfy $x \notin g(x)$, and so by the definition of~$\overline{A}$, we have $x \notin \overline{A}$. If $x \in \overline{A}$, it must satisfy the defining property of~$\overline{A}$, i.e., $x \in A$ and $x \notin g(x)$.
~~~~

**Correction or proposal**

~~~~text
Replace the second conditional with the converse: 'If $x \notin g(x)$, then since $x \in A$, by definition $x \in \overline{A}$.'
~~~~

**Evidence**

~~~~text
Proves the same implication twice ($x \in g(x) \Rightarrow x \notin \overline{A}$ and its contrapositive $x \in \overline{A} \Rightarrow x \notin g(x)$) while omitting the converse direction ($x \notin g(x) \Rightarrow x \in \overline{A}$) needed for the biconditional '$x \in g(x)$ iff $x \notin \overline{A}$'. (Let $P$ be $x \in g(x)$ and $Q$ be $x \notin \overline{A}$. Sentence 1 proves $P \Rightarrow Q$ and sentence 2 proves $\neg Q \Rightarrow \neg P$ (equivalent to $P \Rightarrow Q$); $Q \Rightarrow P$ is never shown.)
~~~~

**Scope**  
Review-time pull request reference yes (#472 L86)

**Attribution**  
bn, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1205 · EFR-317, F8-PS-EN-0036-DIAGONAL-IMPLICATION-AND-DOMAIN, TR-CARRIED-EFR-317 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/size-of-sets/comparing-size.tex#L84)

## OLP-d36f2f89487

**Reported** · mathematics

content/sets-functions-relations/size-of-sets/comparing-size.tex · line 88

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Since $x$ was arbitrary, this shows that for each $x \in \overline{A}$, $x \in g(x)$ iff $x \notin \overline{A}$, and so $g(x) \neq \overline{A}$.
~~~~

**Correction or proposal**

~~~~text
Change 'for each $x \in \overline{A}$' to 'for each $x \in A$'.
~~~~

**Evidence**

~~~~text
Quantifies over 'each $x \in \overline{A}$' instead of 'each $x \in A$' (also tagged OLSIZ-007), even though $x$ was chosen arbitrarily from $A$ and ruling out $\overline{A} \in \ran{g}$ requires $g(x) \neq \overline{A}$ for every $x \in A$. (If $A = \{0\}$ and $g(0) = \{0\}$, then $\overline{A} = \emptyset$; quantifying only over $x \in \overline{A}$ is vacuous and fails to establish $g(0) \neq \overline{A}$.)
~~~~

**Scope**  
Review-time pull request reference yes (#472 L87)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1206 · BN-SRC-002, TR-CARRIED-BN-SRC-002 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/size-of-sets/comparing-size.tex#L88)

## OLP-b9327974c50

**Reported** · notation

content/sets-functions-relations/size-of-sets/enumerability.tex · line 143

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{array}{c c c c c c c c} f(1) & f(2) & f(3) & f(4) & f(5) & f(6) & f(7) & \dots \\ \\ - \lceil \tfrac{0}{2} \rceil & \lceil \tfrac{1}{2}\rceil & - \lceil \tfrac{2}{2} \rceil & \lceil \tfrac{3}{2} \rceil & - \lceil \tfrac{4}{2} \rceil & \lceil \tfrac{5}{2} \rceil & - \lceil \tfrac{6}{2} \rceil & \dots \\ \\ 0 & 1 & -1 & 2 & -2 & 3 & \dots \end{array}
~~~~

**Correction or proposal**

~~~~text
Insert '-3 &' before '\dots' in the third row of the array.
~~~~

**Evidence**

~~~~text
In the 8-column table evaluating $f(n) = (-1)^n \lceil (n-1)/2 \rceil$, column 7 lists $f(7)$ and $-\lceil \tfrac{6}{2} \rceil$, but the third row omits the value $-3$, shifting '\dots' into column 7. (The array declares 8 columns (`c c c c c c c c`), rows 1-2 have 8 entries with $f(7) = -\lceil 6/2 \rceil = -3$ in column 7, while row 3 has only 7 entries and puts '\dots' under $-\lceil 6/2 \rceil$.)
~~~~

**Scope**  
Review-time pull request reference yes (#472 L151)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1209 · OLSIZ-001, TR-CARRIED-OLSIZ-001 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/size-of-sets/enumerability.tex#L143)

## OLP-7aa416b1656

**Reported** · notation

content/sets-functions-relations/size-of-sets/enumerability.tex · line 147

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
f(1) & f(2) & f(3) & f(4) & f(5) & f(6) & f(7) & \dots \\ \\ - \lceil \tfrac{0}{2} \rceil & \lceil \tfrac{1}{2}\rceil & - \lceil \tfrac{2}{2} \rceil & \lceil \tfrac{3}{2} \rceil & - \lceil \tfrac{4}{2} \rceil & \lceil \tfrac{5}{2} \rceil & - \lceil \tfrac{6}{2} \rceil & \dots \\ \\ 0 & 1 & -1 & 2 & -2 & 3 & \dots
~~~~

**Correction or proposal**

~~~~text
Insert '-3 &' before '\dots' in the third row of the array.
~~~~

**Evidence**

~~~~text
The bottom row of the 8-column value array omits $-3$ under $f(7) = -\lceil \tfrac{6}{2} \rceil$, shifting $\dots$ into column 7. (The array has 8 columns and the first two rows give $f(7) = -\lceil 6/2 \rceil$, whose value is $-3$, missing from row 3.)
~~~~

**Scope**  
Review-time pull request reference yes (#472 L151)

**Attribution**  
es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1210 · ES-FORM-18-01, F8-PS-EN-0029-INTEGER-TABLE-LAST-CELL, TR-CARRIED-ES-FORM-18-01 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/size-of-sets/enumerability.tex#L147)

## OLP-5a4dfabbab0

**Reported** · mathematics

content/sets-functions-relations/size-of-sets/enumerability.tex · line 34

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item We count as enumerations only lists which have a beginning and   in which every !!{element} other than the first has a single   !!{element} immediately preceding it.  In other words, there are   only finitely many elements between the first !!{element} of the   list and any other !!{element}. In particular, this means that every   !!{element} of an enumeration has a finite position: the first   !!{element} has position~$1$, the second position~$2$, etc.
~~~~

**Correction or proposal**

~~~~text
State the finite-predecessor requirement separately rather than presenting it as a reformulation of the first two order conditions.
~~~~

**Evidence**

~~~~text
The two descriptions joined by “In other words” are not established by the preceding predecessor condition. In the concrete ordered set $(\Nat\times\{0\})\cup(\Int\times\{1\})$, order each block numerically and place the entire first block before the second. The least point is $(0,0)$; every other first-block point has predecessor $(n-1,0)$ and every second-block point $(z,1)$ has predecessor $(z-1,1)$. Each second-block point nevertheless has all infinitely many first-block points before it.
~~~~

**Scope**  
Review-time pull request reference yes (#472 L39)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1207 · F8-PS-EN-0029-PREDECESSOR-FINITE-POSITION, TR-CARRIED-F8-PS-EN-0029-PREDECESSOR-FINITE-POSITION · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/size-of-sets/enumerability.tex#L34)

## OLP-db21095274a

**Reported** · mathematics

content/sets-functions-relations/size-of-sets/enumerability.tex · line 43

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item We can have different enumerations of the same set~$A$ which   differ by the order in which the !!{element}s appear: $4$, $1$,   $25$, $16$,~$9$ enumerates the (set of the) first five square   numbers just as well as $1$, $4$, $9$, $16$,~$25$ does.
~~~~

**Correction or proposal**

~~~~text
Use first five positive square numbers, matching the five listed values and the later exercise.
~~~~

**Evidence**

~~~~text
The named five squares start at $1$. The surrounding convention includes $0$ among natural numbers, and $0^2=0$ supplies the omitted square. The later exercise at line137 explicitly says positive squares.
~~~~

**Scope**  
Review-time pull request reference yes (#472 L46)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1208 · F8-PS-EN-0029-POSITIVE-SQUARE-QUALIFIER, TR-CARRIED-F8-PS-EN-0029-POSITIVE-SQUARE-QUALIFIER · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/size-of-sets/enumerability.tex#L43)

## OLP-e410d56a4f6

**Reported** · notation

content/sets-functions-relations/size-of-sets/equinumerous-sets.tex · line 73

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If $A = \emptyset$, then $B = \emptyset$ also (otherwise there would be !!a{element}~$y \in B$ but no $x \in A$ with $g(x) = y$).
~~~~

**Correction or proposal**

~~~~text
Change '$g(x) = y$' to '$f(x) = y$' on line 75.
~~~~

**Evidence**

~~~~text
Writes '$g(x) = y$' instead of '$f(x) = y$' in the empty-$A$ argument of the primary enumeration branch (also tagged OLSIZ-006), even though $g$ does not exist when $A = \emptyset$ and the bijection $A \to B$ is $f$. (Line 69 introduces the bijection $f\colon A \to B$, while $g\colon \PosInt \to A$ only exists in the second disjunct ($A \neq \emptyset$) and maps into $A$, not $B$; surjectivity of $f$ is what forces $B = \emptyset$.)
~~~~

**Scope**  
Review-time pull request reference yes (#472 L75)

**Attribution**  
bn, es, ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1211 · BN-SRC-001, FR-B-202, F8-PS-EN-0035-EMPTY-CASE-FUNCTION-SURJECTION-BRANCH · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/size-of-sets/equinumerous-sets.tex#L73)

## OLP-417489e5931

**Reported** · notation

content/sets-functions-relations/size-of-sets/equinumerous-sets.tex · line 85

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Then either $A  = \emptyset$ or there is !!a{bijection}~$g$ whose   range is $A$ and whose domain is either $\Nat$ or an initial   sequence of natural numbers. If $A = \emptyset$, then $B =   \emptyset$ also (otherwise there would be some~$y \in B$ with no $x   \in A$ such that $g(x) = y$). So suppose we have our   !!{bijection}~$g$. Then $\comp{g}{f}$ is !!a{bijection} with   range~$B$ and domain the same as that of~$g$ (i.e., either $\Nat$ or   an initial segment of it), so that $B$ is !!{enumerable}.}
~~~~

**Correction or proposal**

~~~~text
Use $f(x)=y$ in this branch as well.
~~~~

**Evidence**

~~~~text
The alternative feature branch has the same carrier mismatch: its empty-set parenthesis invokes $g(x)=y$ before selecting an enumeration $g$ with range $A$. The given map into $B$ is $f$.
~~~~

**Scope**  
Review-time pull request reference yes (#472 L91)

**Attribution**  
ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1212 · F8-PS-EN-0035-EMPTY-CASE-FUNCTION-BIJECTION-BRANCH · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/size-of-sets/equinumerous-sets.tex#L85)

## OLP-7287648c5d5

**Reported** · notation

content/sets-functions-relations/size-of-sets/equinumerous-sets.tex · line 89

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If $A = \emptyset$, then $B = \emptyset$ also (otherwise there would be some~$y \in B$ with no $x \in A$ such that $g(x) = y$).
~~~~

**Correction or proposal**

~~~~text
Change '$g(x) = y$' to '$f(x) = y$' on line 91.
~~~~

**Evidence**

~~~~text
In the alternate (`enm-alt`) branch on lines 90-91, English repeats the same '$g(x) = y$' typo instead of '$f(x) = y$' (companion to BN-SRC-001 in the primary branch). (When $A = \emptyset$, no bijection $g$ from $\Nat$ or an initial segment onto $A$ exists; the contradiction is with surjectivity of $f\colon A \to B$, which requires an $x \in A$ with $f(x) = y$.)
~~~~

**Scope**  
Review-time pull request reference yes (#472 L91)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1213 · EFR-319 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/size-of-sets/equinumerous-sets.tex#L89)

## OLP-c5958d1d342

**Reported** · mathematics

content/sets-functions-relations/size-of-sets/non-enumerability-alt.tex · line 137

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{array}{r@{}rrrrrrr} N_0 = \{ & \mathbf{0}, & 1, & 2, & & & & \dots\}\\ N_1 = \{ & & \mathbf{1}, & & 3, & & 5, & \dots\}\\ N_2 = \{ & 0, & 1, & & & 4\phantom{,} & & \}\\ N_3 = \{ & & & 2, & \mathbf{3}, & 4, & & \dots\}\\ &\vdots & & & & & & \ddots\phantom{\}} \end{array}
~~~~

**Correction or proposal**

~~~~text
Fill in '3, & 4, & 5,' in row $N_0$ and '5,' in row $N_3$.
~~~~

**Evidence**

~~~~text
In the array illustrating $N_0 = \{0,1,2,\dots\}$ and $N_3 = \{2,3,4,\dots\}$, row $N_0$ leaves columns 3, 4, 5 blank and row $N_3$ leaves column 5 blank, violating line 135's rule that $m$ is written in column $m$ iff $m \in N_n$. (Line 135 specifies writing $m$ in the $m$th column iff $m \in N_n$; since $3,4,5 \in N_0$ and $5 \in N_3$ while the table displays columns 0 through 5, omitting those entries falsely depicts them as absent.)
~~~~

**Scope**  
Review-time pull request reference yes (#472 L141)

**Attribution**  
bn, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1220 · EFR-322, F8-PS-EN-0039-ARRAY-EMPTY-CELLS, TR-CARRIED-EFR-322 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/size-of-sets/non-enumerability-alt.tex#L137)

## OLP-516371e35b2

**Reported** · notation

content/sets-functions-relations/size-of-sets/non-enumerability-alt.tex · line 140

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
N_0 = \{ & \mathbf{0}, & 1, & 2, & & & & \dots\}\\ N_1 = \{ & & \mathbf{1}, & & 3, & & 5, & \dots\}\\ N_2 = \{ & 0, & 1, & & & 4\phantom{,} & & \}\\ N_3 = \{ & & & 2, & \mathbf{3}, & 4, & & \dots\}\\
~~~~

**Correction or proposal**

~~~~text
Fill in '3, & 4, & 5,' in the $N_0$ row and '5,' in the $N_3$ row.
~~~~

**Evidence**

~~~~text
The example array leaves columns 3, 4, 5 blank in $N_0 = \{0,1,2,\dots\}$ and column 5 blank in $N_3 = \{2,3,4,\dots\}$. (The preceding rule puts $m$ in column $m$ iff $m \in N_n$, so $3, 4, 5 \in N_0$ and $5 \in N_3$ should appear in columns 3--5.)
~~~~

**Scope**  
Review-time pull request reference yes (#472 L141)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1221 · FR-B-203, TR-CARRIED-FR-B-203 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/size-of-sets/non-enumerability-alt.tex#L140)

## OLP-feef9398ecc

**Reported** · mathematics

content/sets-functions-relations/size-of-sets/non-enumerability-alt.tex · line 18

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
This might be surprising. After all, to say that $A$ is !!{nonenumerable} is to say that there is \emph{no} !!{bijection} $f \colon \Nat \to A$; that is, no function mapping the infinitely many !!{element}s of~$\Nat$ to~$A$ exhausts all of~$A$.  So if $A$ is !!{nonenumerable}, there are ``more'' !!{element}s of~$A$ than there are natural numbers. To prove that a set is !!{nonenumerable}, you have to show that no appropriate !!{bijection} can exist. The best way to do this is to show that every attempt to enumerate !!{element}s of~$A$ must leave at least one !!{element} out; this shows that no function $f\colon \Nat \to A$ is !!{surjective}. And a general strategy for establishing this
~~~~

**Correction or proposal**

~~~~text
State the infinite-set scope for this criterion and its following proof instruction, preserving the separate finite and empty clauses of the definition.
~~~~

**Evidence**

~~~~text
The concrete set $A=\{0\}$ is enumerable by the accepted finite-initial-segment definition, but has no bijection from $\Nat$: all values of such a map would be $0$. The constant map $n\mapsto0$ is nevertheless a surjection onto $A$. Thus the unqualified bijection criterion and its “that is” surjection paraphrase need the infinite-set context.
~~~~

**Scope**  
Review-time pull request reference yes (#472 L26)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1214 · F8-PS-EN-0039-FINITE-SET-BIJECTION-CRITERION, TR-CARRIED-F8-PS-EN-0039-FINITE-SET-BIJECTION-CRITERION · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/size-of-sets/non-enumerability-alt.tex#L18)

## OLP-0fcebf389bc

**Reported** · mathematics

content/sets-functions-relations/size-of-sets/non-enumerability-alt.tex · line 26

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
After all, to say that $A$ is !!{nonenumerable} is to say that there is \emph{no} !!{bijection} $f \colon \Nat \to A$;
~~~~

**Correction or proposal**

~~~~text
Qualify $A$ as an infinite set (e.g., 'for an infinite set $A$, to say that $A$ is nonenumerable is to say that there is no bijection $f\colon \Nat \to A$').
~~~~

**Evidence**

~~~~text
Unmarked Bengali edit restricted this sentence to 'an infinite set $A$', because English equates '$A$ is nonenumerable' with 'there is no bijection $f\colon \Nat \to A$', which fails for finite sets. (For any finite set such as $A = \{0, 1\}$, there is no bijection $f\colon \Nat \to A$, yet $A$ is enumerable (not nonenumerable) by enm-alt/defn:enumerable.)
~~~~

**Scope**  
Review-time pull request reference yes (#472 L26)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1215 · unmarked-non-enumerability-alt-1, ES-FORM-18-02, TR-CARRIED-unmarked-non-enumerability-alt-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/size-of-sets/non-enumerability-alt.tex#L26)

## OLP-b58f7f82482

**Reported** · mathematics

content/sets-functions-relations/size-of-sets/non-enumerability-alt.tex · line 64

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Let $s_n(m)$ be the $n$th digit of the $m$th string in this list. So we can now think of our list as an array, where $s_n(m)$ is placed at the $n$th row and $m$th column:
~~~~

**Correction or proposal**

~~~~text
Change 'the $n$th digit of the $m$th string' to 'the $m$th digit of the $n$th string'.
~~~~

**Evidence**

~~~~text
Defines $s_n(m)$ as 'the $n$th digit of the $m$th string' (also tagged OLSIZ-008), reversing the roles of $n$ and $m$ relative to line 63 ($s_n$ is the $n$th string) and the array on lines 66-75. (In the array on lines 70-73, row $n$ lists $s_n(0), s_n(1), s_n(2), s_n(3), \dots$ (the digits of the $n$th string $s_n$), so $s_n(m)$ is the $m$th digit of the $n$th string.)
~~~~

**Scope**  
Review-time pull request reference yes (#472 L63)

**Attribution**  
bn, es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1216 · BN-SRC-003, EFR-324, FR-B-205, F8-PS-EN-0039-FINITE-SUBSET-DIAGONAL-INPUT, F8-PS-EN-0039-STRING-DIGIT-INDEX-ORDER, TR-CARRIED-BN-SRC-003 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/size-of-sets/non-enumerability-alt.tex#L64)

## OLP-a963b26d570

**Reported** · mathematics

content/sets-functions-relations/size-of-sets/non-enumerability-alt.tex · line 75

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
entries, i.e., we specify $d(n)$ for all $n \in \Nat$.  Intuitively, we do this by reading down the diagonal of the array above (hence the name ``diagonal method'') and then changing every $1$ to a $0$ and every $1$ to a~$0$. More abstractly, we define $d(n)$ to be $0$ or $1$ according to whether the $n$-th !!{element} of the diagonal, $s_n(n)$, is $1$ or $0$, that is:
~~~~

**Correction or proposal**

~~~~text
Change the second operation to $0\mapsto1$, retaining the cases definition.
~~~~

**Evidence**

~~~~text
The prose repeats the operation $1\mapsto0$ twice. The immediately following cases definition also needs $0\mapsto1$, and that second operation is absent from the prose.
~~~~

**Scope**  
Review-time pull request reference yes (#472 L81)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1217 · F8-PS-EN-0039-DUPLICATED-BIT-FLIP, TR-CARRIED-F8-PS-EN-0039-DUPLICATED-BIT-FLIP · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/size-of-sets/non-enumerability-alt.tex#L75)

## OLP-7c0644572da

**Reported** · mathematics

content/sets-functions-relations/size-of-sets/non-enumerability-alt.tex · line 78

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Intuitively, we do this by reading down the diagonal of the array above (hence the name ``diagonal method'') and then changing every $1$ to a $0$ and every $1$ to a~$0$.
~~~~

**Correction or proposal**

~~~~text
Change to 'changing every $0$ to a $1$ and every $1$ to a~$0$' (or 'every $1$ to a $0$ and every $0$ to a~$1$').
~~~~

**Evidence**

~~~~text
Repeats 'changing every $1$ to a $0$ and every $1$ to a~$0$' (also tagged OLSIZ-009) instead of stating both complementary bit flips ($0$ to $1$ and $1$ to $0$). (The piecewise definition on lines 86-90 flips $0 \mapsto 1$ and $1 \mapsto 0$; flipping only $1 \mapsto 0$ twice leaves diagonal $0$'s unchanged and fails to ensure $d(n) \neq s_n(n)$.)
~~~~

**Scope**  
Review-time pull request reference yes (#472 L81)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1218 · BN-SRC-004, TR-CARRIED-BN-SRC-004 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/size-of-sets/non-enumerability-alt.tex#L78)

## OLP-17028d0b1d4

**Reported** · mathematics

content/sets-functions-relations/size-of-sets/non-enumerability-alt.tex · line 81

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
and then changing every $1$ to a $0$ and every $1$ to a~$0$.
~~~~

**Correction or proposal**

~~~~text
Change the first clause to 'every $0$ to a $1$' (matching lines 86-90).
~~~~

**Evidence**

~~~~text
ERRATA_APPLIED record matching BN-SRC-004: duplicates 'every $1$ to a $0$' instead of giving both complementary flips. (If $s_n(n) = 0$, lines 88-89 set $d(n) = 1$, contradicting the prose sentence that only specifies changing $1$ to $0$.)
~~~~

**Scope**  
Review-time pull request reference yes (#472 L81)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1219 · EFR-325, FR-B-206, TR-CARRIED-EFR-325 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/size-of-sets/non-enumerability-alt.tex#L81)

## OLP-c1ab841005b

**Reported** · notation

content/sets-functions-relations/size-of-sets/non-enumerability.tex · line 15

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
It is designed to be a little more elementary and a little more detailed than the version in \olref[enm-alt]{sec}
~~~~

**Correction or proposal**

~~~~text
Replace \olref[enm-alt]{sec} with \olref[nen-alt]{sec}.
~~~~

**Evidence**

~~~~text
The editorial note contrasts this non-enumerability section (sfr:siz:nen) with \olref[enm-alt]{sec} (alternative enumerability) instead of the parallel alternative non-enumerability section \olref[nen-alt]{sec}. (Line 14-17 describes non-enumerability of Bin^omega and Pow(PosInt) and intends the parallel section non-enumerability-alt.tex (\olfileid{sfr}{siz}{nen-alt}), whereas enm-alt is enumerability-alt.tex.)
~~~~

**Scope**  
Review-time pull request reference yes (#472 L17)

**Attribution**  
bn, es, ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1222 · EFR-326, FR-B-207, F8-PS-EN-0033-ALTERNATIVE-SECTION-REFERENCE · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/size-of-sets/non-enumerability.tex#L15)

## OLP-8499bbc06b3

**Reported** · mathematics

content/sets-functions-relations/size-of-sets/non-enumerability.tex · line 22

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
First of all, it is perhaps already surprising that there are !!{nonenumerable} sets.  For any !!{enumerable} set~$A$ there is !!a{surjective} function $f \colon \PosInt \to A$.  If a set is !!{nonenumerable} there is no such function.  That is, no function mapping the infinitely many !!{element}s of~$\PosInt$ to~$A$ can exhaust all of~$A$.  So there are ``more'' !!{element}s of~$A$ than the infinitely many positive integers.
~~~~

**Correction or proposal**

~~~~text
Restrict the surjection clause to nonempty enumerable sets, retaining the explicit empty-set clause of the definition.
~~~~

**Evidence**

~~~~text
The accepted definition in enumerability.tex115 includes $\emptyset$ as enumerable. A function from the nonempty domain $\PosInt$ to $\emptyset$ would need a value for $1$ in the empty set, so the unqualified first implication omits this case.
~~~~

**Scope**  
Review-time pull request reference yes (#472 L26)

**Attribution**  
ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1223 · F8-PS-EN-0033-EMPTY-SET-SURJECTION · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/size-of-sets/non-enumerability.tex#L22)

## OLP-93c612bf396

**Reported** · mathematics

content/sets-functions-relations/size-of-sets/non-enumerability.tex · line 26

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
For any !!{enumerable} set~$A$ there is !!a{surjective} function $f \colon \PosInt \to A$.
~~~~

**Correction or proposal**

~~~~text
Restrict the statement to any nonempty !!{enumerable} set A.
~~~~

**Evidence**

~~~~text
Asserts that every enumerable set A admits a surjective function from PosInt to A, overlooking the empty set. (By enumerability.tex (defn:enumerable, L115), the empty set is enumerable, yet no function (hence no surjection) exists from nonempty PosInt to the empty set.)
~~~~

**Scope**  
Review-time pull request reference yes (#472 L26)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1224 · EFR-327, FR-B-208 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/size-of-sets/non-enumerability.tex#L26)

## OLP-1a3020c0026

**Reported** · mathematics

content/sets-functions-relations/size-of-sets/pairing.tex · line 107

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Let $f \colon A \times B \to \Nat$ be an arbitrary pairing function. Show that the inverse of $f$ is an enumeration of $A \times B$.
~~~~

**Correction or proposal**

~~~~text
Ask to use the inverse of f to show that A x B is enumerable (or restrict f to be bijective/surjective).
~~~~

**Evidence**

~~~~text
Asks to show that the inverse of an arbitrary pairing function f: A x B -> Nat is an enumeration of A x B, even though a pairing function is only required to be injective, not surjective. (By L51-53 a pairing function f: A x B -> Nat need only be injective (e.g., j(n,m) = 2^n 3^m). Its inverse has domain ran(f) != Nat (and not an initial segment), so f^{-1} is not a total enumeration under either enumerability.tex or enumerability-alt.tex.)
~~~~

**Scope**  
Review-time pull request reference yes (#472 L108)

**Attribution**  
bn, es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1228 · EFR-329, FR-B-209, F8-PS-EN-0031-INVERSE-ENUMERATION-DOMAIN, TR-CARRIED-EFR-329 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/size-of-sets/pairing.tex#L107)

## OLP-d57b3398233

**Reported** · mathematics

content/sets-functions-relations/size-of-sets/pairing.tex · line 29

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
First: if the $n$th row and $m$th column contains value~$v$, then the $(n+1)$st row and $(m-1)$st column contains value $v + 1$.
~~~~

**Correction or proposal**

~~~~text
Add the precondition 'if $m > 0$' (or 'for $m > 0$') before the rule.
~~~~

**Evidence**

~~~~text
States the diagonal step rule from (n, m) to (n+1, m-1) without requiring m > 0. (Columns in Nat^2 are indexed by m >= 0; when m = 0, column m - 1 = -1 does not exist in the array, and the zig-zag moves from (n, 0) to (0, n + 1) instead.)
~~~~

**Scope**  
Review-time pull request reference yes (#472 L30)

**Attribution**  
bn, es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1225 · unmarked-pairing-1, ES-FORM-18-03, F8-PS-EN-0031-ZERO-COLUMN-BOUNDARY, TR-CARRIED-unmarked-pairing-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/size-of-sets/pairing.tex#L29)

## OLP-36df4a0cd84

**Reported** · mathematics

content/sets-functions-relations/size-of-sets/pairing.tex · line 33

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The $k$th triangular number is the sum of the natural numbers $< k$, which can be computed as $k(k+1)/2$.
~~~~

**Correction or proposal**

~~~~text
Replace '$< k$' with '$\le k$'.
~~~~

**Evidence**

~~~~text
Defines the kth triangular number as the sum of natural numbers strictly less than k while equating it to k(k+1)/2. (For k = 1, the sum of natural numbers < 1 is 0, whereas k(k+1)/2 = 1 = 0 + 1 (the sum of natural numbers <= 1), matching the list 0, 1, 3, 6 starting at k = 0.)
~~~~

**Scope**  
Review-time pull request reference yes (#472 L34)

**Attribution**  
bn, es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1226 · EFR-330, FR-B-210, F8-PS-EN-0031-TRIANGULAR-SUM-BOUND, TR-CARRIED-EFR-330 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/size-of-sets/pairing.tex#L33)

## OLP-f97bee77375

**Reported** · wording

content/sets-functions-relations/size-of-sets/pairing.tex · line 92

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
A subset of $\Nat$ is said to be \emph{cofinite} iff it is the complement of a finite set $\Nat$; that is, $A \subseteq \Nat$ is cofinite iff $\Nat\setminus A$ is finite.
~~~~

**Correction or proposal**

~~~~text
Change 'complement of a finite set $\Nat$' to 'complement of a finite subset of $\Nat$' (or 'complement in $\Nat$ of a finite set').
~~~~

**Evidence**

~~~~text
The phrase 'complement of a finite set $\Nat$' is grammatically defective (omits 'in' or 'subset of'), leaving the intended meaning to be inferred from the following equivalence. (Checked upstream pairing.tex at a699128f (L92-93): 'complement of a finite set $\Nat$' still drops the preposition/noun, whereas L93-94 immediately clarifies '$\Nat\setminus A$ is finite'.)
~~~~

**Scope**  
Review-time pull request reference yes (#472 L93)

**Attribution**  
bn, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1227 · OLSIZ-002, F8-PS-EN-0031-COFINITE-MISSING-OF, TR-CARRIED-OLSIZ-002 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/size-of-sets/pairing.tex#L92)

## OLP-0d324b8b49f

**Reported** · notation

content/sets-functions-relations/size-of-sets/reduction-alt.tex · line 106

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{prob}\label{sfr:siz:red:prob:nat-nat} Show that the set~$X$ of all functions $f\colon \Nat \to \Nat$ is
~~~~

**Correction or proposal**

~~~~text
Change \label{sfr:siz:red:prob:nat-nat} to \ollabel{prob:nat-nat} (or \label{sfr:siz:red-alt:prob:nat-nat}); kept non-duplicate label in Spanish per Rule D.
~~~~

**Evidence**

~~~~text
Hardcodes \label{sfr:siz:red:prob:nat-nat} in reduction-alt.tex, duplicating the identical label in reduction.tex line 108. (Both reduction.tex and reduction-alt.tex declare \label{sfr:siz:red:prob:nat-nat}, producing a duplicate LaTeX label when both are compiled.)
~~~~

**Scope**  
Review-time pull request reference other lines (#472)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1235 · ES-FORM-18-04, TR-CARRIED-ES-FORM-18-04 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/size-of-sets/reduction-alt.tex#L106)

## OLP-7304db540ef

**Reported** · mathematics

content/sets-functions-relations/size-of-sets/reduction-alt.tex · line 31

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
To reduce the problem of enumerating a set~$B$ to that of enumerating a set~$A$, we provide a way of turning an enumeration of~$A$ into an enumeration of~$B$.  The easiest way to do that is to define !!a{surjection} $f\colon A \to B$.  If $x_1$, $x_2$, \dots{} enumerates~$A$, then $f(x_1)$, $f(x_2)$, \dots{} would enumerate~$B$. In our case, we are looking for !!a{surjection} $f\colon \Pow{\Nat} \to \Bin^\omega$.
~~~~

**Correction or proposal**

~~~~text
Remove repeated image values and reindex the remaining finite or infinite list before calling it an enumeration.
~~~~

**Evidence**

~~~~text
This alternative convention defines enumerations as bijections. For $A=\{0,1\}$, $B=\{0\}$, the bijective list $0,1$ and constant surjection produce the image list $0,0$; its two index positions have the same value. Thus the displayed image-list construction needs a repetition-removal step under this convention.
~~~~

**Scope**  
Review-time pull request reference yes (#472 L38)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1229 · F8-PS-EN-0040-IMAGE-LIST-REPETITIONS, TR-CARRIED-F8-PS-EN-0040-IMAGE-LIST-REPETITIONS · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/size-of-sets/reduction-alt.tex#L31)

## OLP-0e2ca31d60b

**Reported** · notation

content/sets-functions-relations/size-of-sets/reduction-alt.tex · line 48

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Define the function $f \colon \Pow{\Nat} \to \Bin^\omega$ by letting $f(N)$ be the string $s_{k}$ such that $s_{k}(n) = 1$ iff $n \in N$, and $s_k(n) = 0$ otherwise.   This clearly defines a function, since whenever $N \subseteq \Nat$, any $n \in \Nat$ either is !!a{element} of $N$ or isn't.  For
~~~~

**Correction or proposal**

~~~~text
Use the unindexed output string $s$ and replace both $s_k(n)$ occurrences by $s(n)$.
~~~~

**Evidence**

~~~~text
The input is an arbitrary set $N$, but the output is denoted $s_k$ without introducing $k$ or linking it to $N$. The pointwise characteristic-string construction uses only the string argument $n$.
~~~~

**Scope**  
Review-time pull request reference yes (#472 L53)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1230 · F8-PS-EN-0040-UNBOUND-SEQUENCE-INDEX, TR-CARRIED-F8-PS-EN-0040-UNBOUND-SEQUENCE-INDEX · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/size-of-sets/reduction-alt.tex#L48)

## OLP-727bdca44c7

**Reported** · notation

content/sets-functions-relations/size-of-sets/reduction-alt.tex · line 52

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Define the function $f \colon \Pow{\Nat} \to \Bin^\omega$ by letting $f(N)$ be the string $s_{k}$ such that $s_{k}(n) = 1$ iff $n \in N$, and $s_k(n) = 0$ otherwise.
~~~~

**Correction or proposal**

~~~~text
Replace $s_{k}$, $s_{k}(n)$, and $s_k(n)$ with $s$ and $s(n)$.
~~~~

**Evidence**

~~~~text
Introduces an unbound subscript k in $s_{k}$, $s_{k}(n) = 1$, and $s_k(n) = 0$ when defining f(N). (Checked upstream reduction-alt.tex at a699128f (L52-54): the variable k is never bound or defined anywhere in the proof, and L66 uses plain $s \in \Bin^\omega$.)
~~~~

**Scope**  
Review-time pull request reference yes (#472 L53)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1231 · BN-SRC-005, EFR-332, FR-B-211, TR-CARRIED-BN-SRC-005 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/size-of-sets/reduction-alt.tex#L52)

## OLP-2aae67a2dc2

**Reported** · mathematics

content/sets-functions-relations/size-of-sets/reduction-alt.tex · line 91

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
%\colon \Bin^\omega \to \Bin$ defined by $g(s) = s(1)$, the function %that maps a sequence of $0$'s and $1$'s to its first !!{element}.  It %is surjective, because some sequences start with $0$ and some start %with $1$. But $\Bin$ is finite.)  Note also that the function $f$ must
~~~~

**Correction or proposal**

~~~~text
Change the prose to the second entry and the corresponding second-entry surjectivity explanation, retaining the formula $g(s)=s(1)$.
~~~~

**Evidence**

~~~~text
The retained alternative convention starts sequence entries at index $0$, as the complete preceding diagonal array shows. In this commented block, $g(s)=s(1)$ reads the second entry, while the prose says first entry and describes how strings start.
~~~~

**Scope**  
Review-time pull request reference yes (#472 L93)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1232 · F8-PS-EN-0040-COMMENTED-FIRST-ENTRY, TR-CARRIED-F8-PS-EN-0040-COMMENTED-FIRST-ENTRY · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/size-of-sets/reduction-alt.tex#L91)

## OLP-dc0b820fc7c

**Reported** · mathematics

content/sets-functions-relations/size-of-sets/reduction-alt.tex · line 94

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
%all the !!{element}s of~$Y$. For instance, $h\colon \Nat \to %\Bin^\omega$ defined by %\[ %h(n) = \underbrace{000\dots0}_{\text{$n$ $0$'s}} %\] %is a function, but $\Nat$ is !!{enumerable}.
~~~~

**Correction or proposal**

~~~~text
Provide an explicit infinite continuation, such as $0^n1^\omega$, for the stated codomain and non-surjective example.
~~~~

**Evidence**

~~~~text
The commented formula specifies a string of exactly $n$ zeroes, including the empty string at $n=0$, while its declared codomain is $\Bin^\omega$. These finite strings supply no values at later natural-number indices.
~~~~

**Scope**  
Review-time pull request reference yes (#472 L93)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1233 · F8-PS-EN-0040-COMMENTED-FINITE-STRING, TR-CARRIED-F8-PS-EN-0040-COMMENTED-FINITE-STRING · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/size-of-sets/reduction-alt.tex#L94)

## OLP-4ab8b44b0b2

**Reported** · notation

content/sets-functions-relations/size-of-sets/reduction-alt.tex · line 95

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
%be surjective, or otherwise the argument does not go through: %$f(x_1)$, $f(x_2)$, \dots{} would then not be guaranteed to include %all the !!{element}s of~$Y$. For instance, $h\colon \Nat \to %\Bin^\omega$ defined by
~~~~

**Correction or proposal**

~~~~text
Use $B$ in this commented target occurrence.
~~~~

**Evidence**

~~~~text
The reduction uses $f:A\to B$; the commented caution changes its target to $Y$ without defining that name. The image-list target established earlier in the same file is $B$.
~~~~

**Scope**  
Review-time pull request reference yes (#472 L94)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1234 · F8-PS-EN-0040-COMMENTED-TARGET-NAME, TR-CARRIED-F8-PS-EN-0040-COMMENTED-TARGET-NAME · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/size-of-sets/reduction-alt.tex#L95)

## OLP-7141cb8f338

**Reported** · notation

content/sets-functions-relations/size-of-sets/reduction.tex · line 128

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Let $S$ be the set of all !!{surjective} functions from the set of positive integers to the set \{0,1\}, i.e., $S$ consists of all !!{surjective}~$f\colon \PosInt \to \Bin$.
~~~~

**Correction or proposal**

~~~~text
Wrap \{0,1\} in math mode: $\{0,1\}$.
~~~~

**Evidence**

~~~~text
Writes \{0,1\} outside math mode instead of $\{0,1\}$.
~~~~

**Scope**  
Review-time pull request reference other lines (#472)

**Attribution**  
ta, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1238 · GEMINI-TA-EF-006, TR-CARRIED-GEMINI-TA-EF-006 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/size-of-sets/reduction.tex#L128)

## OLP-13c6b532c10

**Reported** · notation

content/sets-functions-relations/size-of-sets/reduction.tex · line 51

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Define the function $f \colon \Pow{\PosInt} \to \Bin^\omega$ by letting $f(Z)$ be the sequence $s_{k}$ such that $s_{k}(n) = 1$ iff $n \in Z$, and $s_k(n) = 0$ otherwise.
~~~~

**Correction or proposal**

~~~~text
Use plain $s$ instead of $s_k$.
~~~~

**Evidence**

~~~~text
ERRATA_APPLIED record for the unbound subscript k in $s_k$ (OLSIZ-004). (At a699128f (L52-53), upstream still writes $s_{k}$, $s_{k}(n) = 1$, and $s_k(n) = 0$.)
~~~~

**Scope**  
Review-time pull request reference yes (#472 L52)

**Attribution**  
bn, es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1236 · EFR-333, OLSIZ-004, FR-B-212, F8-PS-EN-0034-UNBOUND-SEQUENCE-INDEX, TR-CARRIED-EFR-333 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/size-of-sets/reduction.tex#L51)

## OLP-c85da6fee1d

**Reported** · mathematics

content/sets-functions-relations/size-of-sets/reduction.tex · line 91

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
For instance, \[ h(n) = \underbrace{000\dots0}_{\text{$n$ $0$'s}} \] defines a function $h\colon \PosInt \to \Bin^\omega$,
~~~~

**Correction or proposal**

~~~~text
Extend $h(n)$ with an infinite tail $111\dots$ so $h(n) \in \Bin^\omega$.
~~~~

**Evidence**

~~~~text
ERRATA_APPLIED record for OLSIZ-005 where $h(n)$ outputs a finite sequence of n zeros rather than an infinite sequence in $\Bin^\omega$. (At a699128f (L97), upstream still displays only n zeros without an infinite tail.)
~~~~

**Scope**  
Review-time pull request reference yes (#472 L97)

**Attribution**  
bn, es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1237 · EFR-334, OLSIZ-005, FR-B-213, F8-PS-EN-0034-FINITE-STRING-INFINITE-CODOMAIN, TR-CARRIED-EFR-334 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/size-of-sets/reduction.tex#L91)

## OLP-46c8f62815e

**Reported** · wording

content/sets-functions-relations/size-of-sets/size-of-sets-complete.tex · line 10

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
This chapter discusses enumerations, countability and uncountability. Several sections come in two versions: a more elementary one, that takes enumerations to be lists, or surjections from $\PosInt$; and a more abstract one that defines enumerations as bijections with $\Nat$.
~~~~

**Correction or proposal**

~~~~text
Add the finite-initial-segment option to this initial summary.
~~~~

**Evidence**

~~~~text
The abstract definition summarized here also permits bijections from finite initial segments, as the later editorial at lines43–46 and enumerability-alt lines37–40 explicitly state. The initial summary mentions only $\Nat$, leaving out its nonempty finite instances.
~~~~

**Scope**  
Review-time pull request reference yes (#472 L14)

**Attribution**  
ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1239 · F8-PS-EN-0027-FINITE-ENUMERATION-SUMMARY · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/sets-functions-relations/size-of-sets/size-of-sets-complete.tex#L10)
