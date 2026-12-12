# Open Logic Project · Set theory

Open Logic Project contributors

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

81 reported

## OLP-74db54f6839

**Reported** · notation

content/set-theory/card-arithmetic/ch.tex · line 34

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
and Transfinite Induction guarantees that there is a \emph{least} cardinal greater than $\cardfont{a}$. The rest of the definition of $\cardfont{a}$ is provided by transfinite recursion.
~~~~

**Correction or proposal**

~~~~text
Change 'The rest of the definition of \cardfont{a}' to 'The rest of the definition of the sequences \aleph_\alpha and \beth_\alpha' (or 'the two sequences').
~~~~

**Evidence**

~~~~text
Claims (1) least greater cardinal follows from ordinal well-ordering rather than Transfinite Induction, and (2) line 36 wrongly says 'definition of \cardfont{a}' instead of the sequences \aleph and \beth. (Complaint (1) is mistaken in OLP because ordinductionschema ('Transfinite Induction', ordinals/basic.tex:43-50) is literally the least-ordinal principle, but complaint (2) is a genuine typo: \cardfont{a} is an arbitrary cardinal parameter, not what is being defined by transfinite recursion.)
~~~~

**Scope**  
Review-time pull request reference yes (#479 L36)

**Attribution**  
bn, es, ta, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1081 · BN-SRC-459, ES-FORM-15-16, F9-EN-T002-SET-0590-01 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/card-arithmetic/ch.tex#L34)

## OLP-bd8029e506f

**Reported** · mathematics

content/set-theory/card-arithmetic/ch.tex · line 61

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
By transfinite induction on cardinals. For induction, suppose that if $\cardfont{b} < \cardfont{a}$ then $\cardfont{b} = \aleph_{\gamma_\cardfont{b}}$. If $\cardfont{a} = \cardsucc{\cardfont{b}}$ for some $\cardfont{b}$, then $\cardfont{a} = \cardsucc{(\aleph_{\gamma_\cardfont{b}})}= \aleph_{\gamma_\cardfont{b}+1}$. If $\cardfont{a}$ is not the successor of any cardinal, then since cardinals are ordinals $\cardfont{a} = \bigcup_{\cardfont{b} < \cardfont{a}} \cardfont{b} = \bigcup_{\cardfont{b} < \cardfont{a}}{\aleph_{\gamma_\cardfont{b}}}$, so $\cardfont{a} = \aleph_\gamma$ where $\gamma = \bigcup_{\cardfont{b} < \cardfont{a}}\gamma_\cardfont{b}$.
~~~~

**Correction or proposal**

~~~~text
Handle \cardfont{a} = \omega = \aleph_0 separately and restrict the induction hypothesis and limit unions to infinite cardinals \omega \leq \cardfont{b} < \cardfont{a}.
~~~~

**Evidence**

~~~~text
Inducts over all cardinals \cardfont{b} < \cardfont{a} without restricting to infinite cardinals \omega \leq \cardfont{b} < \cardfont{a} or separating the base case \cardfont{a} = \omega, leaving \gamma_\cardfont{b} undefined for finite \cardfont{b}. (Also tracked as EFR-246.) (For finite \cardfont{b} < \omega, no ordinal \gamma_\cardfont{b} satisfies \cardfont{b} = \aleph_{\gamma_\cardfont{b}} since \aleph_0 = \omega; and for \cardfont{a} = \omega, \omega is not a successor cardinal yet \bigcup_{\omega \leq \cardfont{b} < \omega} \cardfont{b} = \emptyset \neq \omega.)
~~~~

**Scope**  
Review-time pull request reference yes (#479 L70)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1082 · BN-SRC-460, BN-SRC-819, FR-B-150 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/card-arithmetic/ch.tex#L61)

## OLP-da37e7d95ec

**Reported** · mathematics

content/set-theory/card-arithmetic/ch.tex · line 70

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
By transfinite induction on cardinals. For induction, suppose that if $\cardfont{b} < \cardfont{a}$ then
~~~~

**Correction or proposal**

~~~~text
The base case is $\cardfont a=\omega=\aleph_0$. For induction on infinite cardinals, use $\omega\le\cardfont b<\cardfont a$ in the hypothesis and both predecessor-cardinal unions.
~~~~

**Evidence**

~~~~text
The predecessor-cardinal clauses and union indices omit the restriction to infinite cardinals, so they use aleph indices for finite predecessor cardinals. The least infinite cardinal also lacks its explicit base case.
~~~~

**Scope**  
Review-time pull request reference yes (#479 L70)

**Attribution**  
ta, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1083 · F9-EN-T002-SET-0590-02 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/card-arithmetic/ch.tex#L70)

## OLP-0659ef76853

**Reported** · mathematics

content/set-theory/card-arithmetic/ch.tex · line 94

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
In particular, we could show that when $\cardfont{b} < \cardfont{a}$, the value of $\cardexpo{\cardfont{a}}{\cardfont{b}}$ is trapped by $\cardfont{a}\leq \cardexpo{\cardfont{a}}{\cardfont{b}} \leq \cardsucc{\cardfont{a}}$.
~~~~

**Correction or proposal**

~~~~text
State that \cardfont{a} is infinite and 0 < \cardfont{b} < \cardfont{a} (or 1 \leq \cardfont{b} < \cardfont{a}).
~~~~

**Evidence**

~~~~text
Claims \cardfont{a} \leq \cardexpo{\cardfont{a}}{\cardfont{b}} \leq \cardsucc{\cardfont{a}} whenever \cardfont{b} < \cardfont{a} under GCH, without requiring \cardfont{a} infinite and \cardfont{b} > 0. (Also tracked as EFR-247.) (Counterexamples: for \cardfont{a} = \omega, \cardfont{b} = 0, \omega^0 = 1 < \omega (violates lower bound); for finite \cardfont{a} = 3, \cardfont{b} = 2, 3^2 = 9 > 4 = \cardsucc{3} (violates upper bound).)
~~~~

**Scope**  
Review-time pull request reference yes (#479 L95)

**Attribution**  
bn, es, ta, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1084 · BN-SRC-461, FR-B-151, F9-EN-T002-SET-0590-03 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/card-arithmetic/ch.tex#L94)

## OLP-d5c93a4a643

**Reported** · notation

content/set-theory/card-arithmetic/expotough.tex · line 29

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The map $f \mapsto (f_{\cardfont{b}} \times f_\cardfont{c})$ is !!a{bijection} $\funfromto{\cardfont{b} \disjointsum \cardfont{c}}{\cardfont{a}} \to (\funfromto{\cardfont{b}}{\cardfont{a}} \times \funfromto{\cardfont{c}}{\cardfont{a}})$.
~~~~

**Correction or proposal**

~~~~text
Replace $(f_{\cardfont{b}} \times f_\cardfont{c})$ with $\tuple{f_{\cardfont{b}}, f_\cardfont{c}}$.
~~~~

**Evidence**

~~~~text
Writes the image of f as a Cartesian product of functions (f_b \times f_c) instead of the ordered pair \tuple{f_b, f_c}. (Also tracked as EFR-248.) (Members of (\funfromto{\cardfont{b}}{\cardfont{a}}) \times (\funfromto{\cardfont{c}}{\cardfont{a}}) are ordered pairs \tuple{f_b, f_c}, not Cartesian products f_b \times f_c of function graphs.)
~~~~

**Scope**  
Review-time pull request reference yes (#479 L30)

**Attribution**  
bn, es, ta, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1085 · BN-SRC-456, FR-B-152, F9-EN-T002-SET-0589-01 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/card-arithmetic/expotough.tex#L29)

## OLP-138955f1b3b

**Reported** · mathematics

content/set-theory/card-arithmetic/expotough.tex · line 38

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Now define $f^*(\beta, \gamma) = (f(\gamma))(\beta)$ for each $\tuple{\beta, \gamma} \in \cardfont{b} \times \cardfont{c}$. The map $f \mapsto f^*$ is !!a{bijection} $\funfromto{\cardfont{c}}{(\funfromto{\cardfont{b}}{\cardfont{a}})} \to \funfromto{\cardfont{b} \cardtimes \cardfont{c}}{\cardfont{a}}$.
~~~~

**Correction or proposal**

~~~~text
Write \funfromto{\cardfont{b} \times \cardfont{c}}{\cardfont{a}} for the codomain of f \mapsto f^*, and conclude equinumerosity with \funfromto{\cardfont{b} \cardtimes \cardfont{c}}{\cardfont{a}} since \card{\cardfont{b} \times \cardfont{c}} = \cardfont{b} \cardtimes \cardfont{c}.
~~~~

**Evidence**

~~~~text
Writes the codomain of f \mapsto f^* using the cardinal product \cardfont{b} \cardtimes \cardfont{c} (an initial ordinal) instead of the Cartesian product \cardfont{b} \times \cardfont{c} on which f^* was defined. (Also tracked as EFR-249.) (f^* takes ordered pairs \tuple{\beta, \gamma} \in \cardfont{b} \times \cardfont{c}, whereas \cardfont{b} \cardtimes \cardfont{c} is an ordinal, not literally the set of ordered pairs.)
~~~~

**Scope**  
Review-time pull request reference yes (#479 L42)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1086 · BN-SRC-457, FR-B-153 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/card-arithmetic/expotough.tex#L38)

## OLP-caa9532f067

**Reported** · mathematics

content/set-theory/card-arithmetic/expotough.tex · line 42

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\to \funfromto{\cardfont{b} \cardtimes \cardfont{c}}{\cardfont{a}}
~~~~

**Correction or proposal**

~~~~text
\to \funfromto{\cardfont{b} \times \cardfont{c}}{\cardfont{a}}
~~~~

**Evidence**

~~~~text
The defined curried function has a Cartesian-pair domain, while the claimed target function space uses the cardinal representative of that product without an explicit domain transport.
~~~~

**Scope**  
Review-time pull request reference yes (#479 L42)

**Attribution**  
ta, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1087 · F9-EN-T002-SET-0589-02 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/card-arithmetic/expotough.tex#L42)

## OLP-89200ed9b4f

**Reported** · mathematics

content/set-theory/card-arithmetic/expotough.tex · line 77

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If $\cardfont{a}$ is infinite and $n \in \omega$ then $\cardexpo{\cardfont{a}}{n} = \cardfont{a}$
~~~~

**Correction or proposal**

~~~~text
Restrict to nonzero n \in \omega (i.e., 0 < n \in \omega or n \in \omega \setminus \{0\}).
~~~~

**Evidence**

~~~~text
Allows n = 0 \in \omega, for which \cardexpo{\cardfont{a}}{0} = 1 \neq \cardfont{a}. (Also tracked as EFR-251.) (For n = 0 and infinite \cardfont{a}, \funfromto{0}{\cardfont{a}} = \{\emptyset\} has cardinality 1, not \cardfont{a}.)
~~~~

**Scope**  
Review-time pull request reference yes (#479 L77)

**Attribution**  
bn, es, ta, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1088 · BN-SRC-458, FR-B-155, F9-EN-T002-SET-0589-03 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/card-arithmetic/expotough.tex#L77)

## OLP-f09253744db

**Reported** · mathematics

content/set-theory/card-arithmetic/fix.tex · line 139

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{align*} \tau_0(A) & \defis \card{A}\\ \tau_{n+1}(A) & \defis \beth_{\tau_n(A)}\\ \tau(A) & \defis \bigcup_{n < \omega}\tau_n(A) \intertext{As in \olref{bethfixed}, $\tau(A)$ is a $\beth$-fixed point for any $A$, and trivially $\card{A} < \tau(A)$. So now consider this recursive definition:} W_0 &\defis 0\\ W_{\alpha + 1} & \defis \tau(W_\alpha)\\ W_\alpha & \defis \bigcup_{\beta < \alpha} W_\beta \text{, when $\alpha$ is a limit} \end{align*}
~~~~

**Correction or proposal**

~~~~text
Set \tau_0(A) \defis \cardsucc{\card{A}} (or \card{A} \ordplus 1) so that \tau(A) \geq \tau_0(A) > \card{A} for every A.
~~~~

**Evidence**

~~~~text
Starting the iteration at \tau_0(A) = \card{A} makes \tau(A) = \card{A} whenever \card{A} is already a \beth-fixed point, falsifying \card{A} < \tau(A) and making W_\alpha stationary at W_1 for all \alpha \geq 1. (Also tracked as EFR-252.) (W_1 = \tau(0) is a \beth-fixed point (\beth_{W_1} = W_1), so with \tau_0(A) = \card{A} we get \tau_0(W_1) = W_1, \tau_1(W_1) = \beth_{W_1} = W_1, ..., hence W_2 = \tau(W_1) = W_1, contradicting \card{W_1} < \tau(W_1) and breaking injectivity of W.)
~~~~

**Scope**  
Review-time pull request reference yes (#479 L148)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1089 · BN-SRC-812, TR-CARRIED-BN-SRC-812 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/card-arithmetic/fix.tex#L139)

## OLP-e3ee84d4e35

**Reported** · mathematics

content/set-theory/card-arithmetic/fix.tex · line 148

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\tau_0(A) & \defis \card{A}\\ \tau_{n+1}(A) & \defis \beth_{\tau_n(A)}\\ \tau(A) & \defis \bigcup_{n < \omega}\tau_n(A) \intertext{As in \olref{bethfixed}, $\tau(A)$ is a $\beth$-fixed point for any $A$, and trivially $\card{A} < \tau(A)$.
~~~~

**Correction or proposal**

~~~~text
Set $\tau_0(A) \defis \card{A} \ordplus 1$ (or $\cardsucc{\card{A}}$).
~~~~

**Evidence**

~~~~text
Defines $\tau_0(A) \defis \card{A}$ and claims $\card{A} < \tau(A)$ for every $A$, which fails when $\card{A}$ is already a $\beth$-fixed point. (If $\card{A} = \kappa = \beth_\kappa$ (e.g. $A = W_1$), then $\tau_n(A) = \kappa$ for all $n$, so $\tau(A) = \kappa = \card{A}$ and $W_2 = W_1$.)
~~~~

**Scope**  
Review-time pull request reference yes (#479 L148)

**Attribution**  
es, ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1090 · FR-B-156, F9-EN-T002-SET-0591-01, TR-CARRIED-FR-B-156 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/card-arithmetic/fix.tex#L148)

## OLP-1b25c90a76a

**Reported** · mathematics

content/set-theory/card-arithmetic/fix.tex · line 151

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
W_0 &\defis 0\\ W_{\alpha + 1} & \defis \tau(W_\alpha)\\ W_\alpha & \defis \bigcup_{\beta < \alpha} W_\beta \text{, when $\alpha$ is a limit} \end{align*} The construction is defined for all ordinals. Intuitively, then, $W$ is ``!!a{injection}'' from the ordinals to $\beth$-fixed points.
~~~~

**Correction or proposal**

~~~~text
Either set W_0 \defis \tau(0) or state that W maps nonzero/positive ordinals into \beth-fixed points.
~~~~

**Evidence**

~~~~text
Defines W_0 = 0, which is not a \beth-fixed point since \beth_0 = \omega \neq 0, falsifying that W maps all ordinals into \beth-fixed points. (Also tracked as EFR-253.) (By ch.tex line 23, \beth_0 = \omega \neq 0 = W_0, so W(0) is not a \beth-fixed point.)
~~~~

**Scope**  
Review-time pull request reference yes (#479 L160)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1091 · BN-SRC-462, FR-B-157, TR-CARRIED-BN-SRC-462 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/card-arithmetic/fix.tex#L151)

## OLP-a9644d2037c

**Reported** · mathematics

content/set-theory/card-arithmetic/fix.tex · line 154

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
W_0 &\defis 0
~~~~

**Correction or proposal**

~~~~text
W_0 &\defis \tau(0)
~~~~

**Evidence**

~~~~text
The zero stage is declared to lie in the stated beth-fixed-point codomain, but it is not a beth-fixed point.
~~~~

**Scope**  
Review-time pull request reference yes (#479 L160)

**Attribution**  
ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1092 · F9-EN-T002-SET-0591-02, TR-CARRIED-F9-EN-T002-SET-0591-02 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/card-arithmetic/fix.tex#L154)

## OLP-9d64f622816

**Reported** · mathematics

content/set-theory/card-arithmetic/opps.tex · line 29

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Working in $\ZF$, compute $\setrank{\funfromto{X}{Y}}$ from $\setrank{X}$ and $\setrank{Y}$, in the manner of \olref[sth][ord-arithmetic][using-addition]{rankcomputation}.
~~~~

**Correction or proposal**

~~~~text
Ask for upper/lower bounds and case analysis for \setrank{\funfromto{X}{Y}} in terms of \setrank{X} and \setrank{Y} (as in item 5 of rankcomputation).
~~~~

**Evidence**

~~~~text
Asks to compute \setrank{\funfromto{X}{Y}} from \setrank{X} and \setrank{Y}, but the rank of \funfromto{X}{Y} is not uniquely determined by \setrank{X} and \setrank{Y} alone. (Take X_0 = {\omega} and X_1 = \omega + 1 (both rank \omega + 1) and Y = \omega \ordtimes 2; using Kuratowski pairs (rank max+2), every f: X_0 -> Y has rank < \omega \ordtimes 2 so \setrank{\funfromto{X_0}{Y}} = \omega \ordtimes 2, while f(n) = \omega + n, f(\omega) = 0 in \funfromto{X_1}{Y} has rank \omega \ordtimes 2 so \setrank{\funfromto{X_1}{Y}} = (\omega \ordtimes 2) \ordplus 1.)
~~~~

**Scope**  
Review-time pull request reference yes (#479 L29)

**Attribution**  
bn, es, ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1093 · BN-SRC-808, ES-FORM-16-01, F9-EN-T002-SET-0587-01, TR-CARRIED-BN-SRC-808 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/card-arithmetic/opps.tex#L29)

## OLP-5cfa21af209

**Reported** · mathematics

content/set-theory/card-arithmetic/simp.tex · line 76

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
So, when $\gamma$ is infinite, observe: \begin{align*} \text{Seg}(\gamma_1, \gamma_2) & \precsim ((\gamma \ordplus 1)\ordtimes (\gamma \ordplus 1))\\ &\approx (\gamma \ordtimes \gamma) \text{, by \olref[ord-arithmetic][using-addition]{ordinfinitycharacter} and \olref{simplecardproduct}}\\ &\approx \gamma \text{, by the induction hypothesis}\\ & \prec \alpha\text{, since $\alpha$ is a cardinal} \end{align*} So $\ordtype{\alpha\times \alpha, \canonord} \leq \alpha$, and hence $\cardle{\alpha \times \alpha}{\alpha}$.
~~~~

**Correction or proposal**

~~~~text
Add that when \gamma is finite, Seg(\gamma_1, \gamma_2) is finite and therefore also \prec \alpha.
~~~~

**Evidence**

~~~~text
Explicitly restricts the initial-segment size bound to 'when \gamma is infinite' and then concludes \ordtype{\alpha \times \alpha, \canonord} \leq \alpha without stating the case when \gamma is finite. (The displayed chain uses ordinfinitycharacter and the induction hypothesis (both requiring infinite \gamma), leaving finite \gamma = max(\gamma_1, \gamma_2) unmentioned before concluding the bound on all proper initial segments.)
~~~~

**Scope**  
No pull request matched in the review.

**Attribution**  
bn, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1094 · BN-SRC-455, UPSTREAM-SIMP-FINITE-GAMMA, EN-F8-CARDINAL-FINITE-INITIAL-SEGMENT, TR-CARRIED-BN-SRC-455 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/card-arithmetic/simp.tex#L76)

## OLP-0d3a2a14347

**Reported** · mathematics

content/set-theory/cardinals/cardsasords.tex · line 103

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Now, chasing the arrows around from $\card{A}$ to $A$ to $B$ to $\card{B}$, we obtain !!a{injection} $\card{A} \to \card{B}$ (the dashed arrow). \end{proof}
~~~~

**Correction or proposal**

~~~~text
Complete the proof by showing that the range E \subseteq \card{B} of the injection has order type \rho \leq \card{B} (since e(\xi) \geq \xi for the isomorphism e: \rho -> E) and \card{A} \approx E \approx \rho implies \card{A} \leq \rho \leq \card{B} by minimality of \card{A} (avoiding circular use of Schröder-Bernstein).
~~~~

**Evidence**

~~~~text
The proof of lem:CardinalsBehaveRight purports to prove \cardle{A}{B} => \card{A} \leq \card{B} (ordinal order), but stops at producing an injection \card{A} -> \card{B} without deducing \card{A} \leq \card{B}. (An injection \alpha -> \beta between ordinals does not by itself imply \alpha \leq \beta (e.g., \omega + 1 injects into \omega); concluding \card{A} \leq \card{B} from \cardle{\card{A}}{\card{B}} is the core non-trivial step and cannot cite Schröder-Bernstein without circularity given lines 114-119.)
~~~~

**Scope**  
No pull request matched in the review.

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1095 · BN-SRC-806 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/cardinals/cardsasords.tex#L103)

## OLP-b5d8e6fa27c

**Reported** · mathematics

content/set-theory/cardinals/classing.tex · line 41

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item\ollabel{card:notinomega} $\card{A} \notin \omega$, i.e., $A$ is not a natural number;
~~~~

**Correction or proposal**

~~~~text
Change '$A$ is not a natural number' to '$\card{A}$ is not a natural number'.
~~~~

**Evidence**

~~~~text
Glosses \card{A} \notin \omega as '$A$ is not a natural number' instead of '$\card{A}$ is not a natural number'. (Also tracked as EFR-254.) (Take A = {{\emptyset}}; A is not a von Neumann natural number (A \notin \omega), yet \card{A} = 1 \in \omega and A is finite.)
~~~~

**Scope**  
Review-time pull request reference yes (#479 L42)

**Attribution**  
bn, es, ta, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1096 · BN-SRC-453, FR-B-158, F9-EN-T002-SET-0584-01 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/cardinals/classing.tex#L41)

## OLP-544d0e1c1e7

**Reported** · mathematics

content/set-theory/choice/banach.tex · line 20

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Any ball can be decomposed into finitely many pieces, which can be reassembled (by rotation and transportation) to form two copies of that ball.
~~~~

**Correction or proposal**

~~~~text
Specify any solid ball of positive radius in $\Real^3$.
~~~~

**Evidence**

~~~~text
States 'Any ball' without specifying dimension ($\Real^3$, or $n \geq 3$) or positive radius. (The Banach--Tarski decomposition fails for balls in $\Real^1$ and $\Real^2$ (and for a degenerate radius-$0$ ball).)
~~~~

**Scope**  
Review-time pull request reference other lines (#479)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1097 · ES-FORM-16-02 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/choice/banach.tex#L20)

## OLP-63baaefaebd

**Reported** · mathematics

content/set-theory/choice/countablechoice.tex · line 117

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Specifically, \citet{FefermanLevy1963} proved that it is consistent with $\ZF$ that a countable union of countable sets has cardinality~$\beth_1$.
~~~~

**Correction or proposal**

~~~~text
State that it is consistent with ZF that \Real (or a set equinumerous with \Real / \Pow{\omega}) is a countable union of countable sets.
~~~~

**Evidence**

~~~~text
Claims that in the Feferman-Levy model of ZF a countable union of countable sets 'has cardinality \beth_1', even though \card{A} and \beth_1 were defined in this book as initial ordinals requiring well-orderability, and \Real cannot be well-ordered in that model. (Also tracked as EFR-257.) (If \Real could be well-ordered in the Feferman-Levy model, then \Real^\omega \approx \Real could also be well-ordered, allowing one to pick the least enumeration of each countable A_n \subseteq \Real without Choice and making \Real countable; hence \card{\Real} = \beth_1 as an initial ordinal does not exist in that model.)
~~~~

**Scope**  
Review-time pull request reference yes (#479 L118)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1100 · BN-SRC-825, FR-B-160, TR-CARRIED-BN-SRC-825 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/choice/countablechoice.tex#L117)

## OLP-ad26c9977b1

**Reported** · notation

content/set-theory/choice/countablechoice.tex · line 60

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{align*} \card{\bigcup_{i < n}A_n} &\leq \card{A_0} + \card{A_1} + \ldots + \card{A_{n-1}}\\ &=1 + 2 + \ldots + 2^{n-1}\\ & = 2^n - 1\\ & < 2^n = \card{A_n} \end{align*}
~~~~

**Correction or proposal**

~~~~text
Replace $\card{\bigcup_{i < n}A_n}$ with $\card{\bigcup_{i < n}A_i}$.
~~~~

**Evidence**

~~~~text
Writes $\bigcup_{i < n} A_n$ with index $n$ instead of the bound index $i$. (For $n > 0$, $\bigcup_{i < n} A_n = A_n$, which would make the inequality chain assert $\card{A_n} < \card{A_n}$.)
~~~~

**Scope**  
Review-time pull request reference yes (#479 L64)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1098 · FR-B-161, TR-CARRIED-FR-B-161 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/choice/countablechoice.tex#L60)

## OLP-c1f0c0afa80

**Reported** · notation

content/set-theory/choice/countablechoice.tex · line 64

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\card{\bigcup_{i < n}A_n} &\leq \card{A_0} + \card{A_1} + \ldots + \card{A_{n-1}}
~~~~

**Correction or proposal**

~~~~text
Replace \bigcup_{i < n}A_n with \bigcup_{i < n}A_i.
~~~~

**Evidence**

~~~~text
Writes A_n instead of A_i inside the union indexed by i < n. (Also tracked as EFR-258.) (Line 60 writes \bigcup_{i < n} A_i and line 65 sums \card{A_0} + ... + \card{A_{n-1}}, whereas line 64 repeats the fixed set A_n across i < n.)
~~~~

**Scope**  
Review-time pull request reference yes (#479 L64)

**Attribution**  
bn, ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1099 · BN-SRC-470, F9-EN-T002-SET-0597-01, TR-CARRIED-BN-SRC-470 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/choice/countablechoice.tex#L64)

## OLP-60b0f081bfd

**Reported** · notation

content/set-theory/choice/hartogs.tex · line 32

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
then $\beta = \ordtype{B, R}$ for some $B \subseteq R$, whereupon $\gamma = \ordtype{B_b, R_b}$ for some $b \in B$
~~~~

**Correction or proposal**

~~~~text
Replace $B \subseteq R$ with $B \subseteq A$.
~~~~

**Evidence**

~~~~text
Writes B \subseteq R instead of B \subseteq A. (Also tracked as EFR-260.) (By line 22, elements \tuple{B, R} \in C satisfy B \subseteq A with R \subseteq B^2; B is a subset of A, not of the relation R.)
~~~~

**Scope**  
Review-time pull request reference yes (#479 L33)

**Attribution**  
bn, es, ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1101 · BN-SRC-463, FR-B-162, F9-EN-T002-SET-0595-01, TR-CARRIED-BN-SRC-463 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/choice/hartogs.tex#L32)

## OLP-c9e9827d251

**Reported** · notation

content/set-theory/choice/hartogs.tex · line 38

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{align*} B &= \ran{f}\\ R &= \Setabs{\tuple{f(\alpha), f(\beta)} \in A \times A}{\alpha \in \beta}. \end{align*}
~~~~

**Correction or proposal**

~~~~text
Use fresh variables $\gamma, \delta \in \alpha$, e.g., $R = \Setabs{\tuple{f(\gamma), f(\delta)} \in A \times A}{\gamma \in \delta \in \alpha}$.
~~~~

**Evidence**

~~~~text
Reuses the fixed enclosing ordinal $\alpha$ as a bound variable in $\Setabs{\tuple{f(\alpha), f(\beta)} \in A \times A}{\alpha \in \beta}$. (Line 37 already fixes $\alpha$ as the domain of $f$, so binding $\alpha$ inside $R$ clashes with the outer variable $\alpha$.)
~~~~

**Scope**  
Review-time pull request reference yes (#479 L41)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1102 · FR-B-163, TR-CARRIED-FR-B-163 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/choice/hartogs.tex#L38)

## OLP-0d7f82ca2be

**Reported** · mathematics

content/set-theory/choice/hartogs.tex · line 41

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
R &= \Setabs{\tuple{f(\alpha), f(\beta)} \in A \times A}{\alpha \in \beta}.
~~~~

**Correction or proposal**

~~~~text
Use fresh variables bound to \alpha, e.g. R = \Setabs{\tuple{f(\xi), f(\eta)} \in A \times A}{\xi, \eta \in \alpha \text{ and } \xi \in \eta}.
~~~~

**Evidence**

~~~~text
Reuses the fixed ordinal \alpha (= \dom{f}) as a bound variable and omits the domain constraint \xi, \eta \in \alpha. (Also tracked as EFR-261.) (\alpha is already fixed as the Hartogs ordinal and domain of f on line 37, so \tuple{f(\alpha), f(\beta)} applies f to an element outside its domain and leaves both variables unconstrained.)
~~~~

**Scope**  
Review-time pull request reference yes (#479 L41)

**Attribution**  
bn, ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1103 · BN-SRC-464, F9-EN-T002-SET-0595-02, TR-CARRIED-BN-SRC-464 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/choice/hartogs.tex#L41)

## OLP-ef0aaec04c2

**Reported** · mathematics

content/set-theory/choice/justifications.tex · line 25

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{thm}[in $\ZF$]\ollabel{choiceset} Choice is equivalent to the following principle. If the !!{element}s of $A$ are disjoint and non-empty, then there is some $C$ such that $C \cap x$ is a singleton for every $x \in A$. (We call such a $C$ a {choice set} for $A$.) \end{thm} The proof of this result is straightforward, and we leave it as an exercise for the reader. \begin{prob} Prove \olref[sth][choice][justifications]{choiceset}. If you struggle, you can find a proof in \cite[pp.~242--3]{Potter2004}. \end{prob} The essential point is that a choice set for $A$ is just the range of a choice function for $A$.
~~~~

**Correction or proposal**

~~~~text
Either add C \subseteq \bigcup A to the definition of choice set in Theorem choiceset, or state on line 43 that C \cap \bigcup A is the range of a choice function for A.
~~~~

**Evidence**

~~~~text
Because Theorem choiceset omits C \subseteq \bigcup A, a choice set C can contain arbitrary extra elements outside \bigcup A, making line 43 ('a choice set for A is just the range of a choice function for A') false. (For A = {{0}}, C = {0, 1} satisfies C \cap {0} = {0} (a singleton), so C is a choice set under lines 30-32, yet the unique choice function for A has range {0} \neq C.)
~~~~

**Scope**  
Review-time pull request reference yes (#479 L43)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1104 · BN-SRC-828 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/choice/justifications.tex#L25)

## OLP-598f0623a8d

**Reported** · mathematics

content/set-theory/choice/justifications.tex · line 43

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The essential point is that a choice set for $A$ is just the range of a choice function for $A$.
~~~~

**Correction or proposal**

~~~~text
Restrict choice set to a subset of \bigcup A, or say C \cap \bigcup A is the range of a choice function.
~~~~

**Evidence**

~~~~text
Claims a choice set for A is just the range of a choice function for A, whereas the earlier definition allows a choice set to contain extraneous elements outside \bigcup A. (If C only satisfies |C \cap x| = 1 for x in A, C could contain elements outside \bigcup A.)
~~~~

**Scope**  
Review-time pull request reference yes (#479 L43)

**Attribution**  
es, ta, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1105 · ES-RES-027, F9-EN-T002-SET-0598-01 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/choice/justifications.tex#L43)

## OLP-6a2097e5f40

**Reported** · mathematics

content/set-theory/choice/tarskiscott.tex · line 27

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Any singleton set is equinumerous with $\{\emptyset\}$. But new singleton sets are formed at every successor stage of the hierarchy (just consider the singleton of the previous stage). So $\Setabs{x}{\cardeq{A}{x}}$ does not exist, since it cannot have a rank.
~~~~

**Correction or proposal**

~~~~text
Restrict the conclusion to nonempty A (noting that for A = \emptyset the collection is {\emptyset}, which exists), and mention that for any nonempty A one can form copies A \times {V_\beta} of unbounded rank.
~~~~

**Evidence**

~~~~text
Concludes \Setabs{x}{\cardeq{A}{x}} does not exist for arbitrary A (after arguing only for singletons), which is false when A = \emptyset. (Also tracked as EFR-263.) (For A = \emptyset, \Setabs{x}{\cardeq{\emptyset}{x}} = {\emptyset}, which is a set of rank 1; the claim in lines 30-31 is false without A \neq \emptyset.)
~~~~

**Scope**  
Review-time pull request reference yes (#479 L28)

**Attribution**  
bn, es, ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1106 · BN-SRC-816, FR-B-164, F9-EN-T002-SET-0594-01, TR-CARRIED-BN-SRC-816 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/choice/tarskiscott.tex#L27)

## OLP-f269b6f469b

**Reported** · mathematics

content/set-theory/choice/tarskiscott.tex · line 30

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
So $\Setabs{x}{\cardeq{A}{x}}$ does not exist, since it cannot have a rank.
~~~~

**Correction or proposal**

~~~~text
Thus, for $A=\{\emptyset\}$, $\Setabs{x}{\cardeq{A}{x}}$ is not a set. For $A=\emptyset$, the displayed class is the set $\{\emptyset\}$.
~~~~

**Evidence**

~~~~text
The conclusion that the entire equinumerosity class does not exist as a set is unqualified in the parameter and fails for the empty set.
~~~~

**Scope**  
Review-time pull request reference yes (#479 L29)

**Attribution**  
ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1107 · F9-EN-T002-SET-0594-02, TR-CARRIED-F9-EN-T002-SET-0594-02 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/choice/tarskiscott.tex#L30)

## OLP-16c6b8c555d

**Reported** · mathematics

content/set-theory/choice/tarskiscott.tex · line 44

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
then we can let $\alpha$ be the least rank such that $(\exists x\subseteq V_\alpha)\phi(x)$, i.e., $(\forall \beta \in \alpha)(\forall x \subseteq V_\beta)\lnot \phi(x)$.
~~~~

**Correction or proposal**

~~~~text
Replace 'i.e.,' with 'and' (or write 'i.e., (\exists x \subseteq V_\alpha)\phi(x) and (\forall \beta \in \alpha)(\forall x \subseteq V_\beta)\lnot \phi(x)').
~~~~

**Evidence**

~~~~text
Glosses 'least rank \alpha such that (\exists x \subseteq V_\alpha)\phi(x)' with 'i.e., (\forall \beta \in \alpha)(\forall x \subseteq V_\beta)\lnot \phi(x)', omitting the existential conjunct. (The universal condition (\forall \beta \in \alpha)(\forall x \subseteq V_\beta)\lnot \phi(x) holds vacuously for \alpha = 0 (and every \alpha below the least witness rank) even when no x \subseteq V_\alpha satisfies \phi(x), so it is not equivalent to being the least rank with a witness.)
~~~~

**Scope**  
Review-time pull request reference other lines (#479)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1108 · BN-SRC-817, TR-CARRIED-BN-SRC-817 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/choice/tarskiscott.tex#L44)

## OLP-9fcebbe77bc

**Reported** · mathematics

content/set-theory/choice/tarskiscott.tex · line 62

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
For example, if we restate \olref[cardinals][cardsasords]{lem:CardinalsBehaveRight} and \olref[card-arithmetic][opps]{lem:SizePowerset2Exp} in terms of \textsc{ts}-cardinals, the proofs go through just fine in $\ZF$, without assuming Well-Ordering.
~~~~

**Correction or proposal**

~~~~text
State that once ordering and cardinal exponentiation are defined on TS-cardinals via representatives, the analogous results can be proved in ZF without Well-Ordering (rather than claiming the ordinal-cardinal proofs carry over directly).
~~~~

**Evidence**

~~~~text
Claims the proofs of lem:CardinalsBehaveRight and lem:SizePowerset2Exp 'go through just fine' when restated for TS-cardinals, whereas both proofs rely on A \approx \card{A} (and ordinal \leq), which fails for tsc(A). (In V_3 (4 elements) there are C(4,3) = 4 three-element sets of minimal rank 3, so |tsc(3)| = 4 \neq 3; thus A \not\approx tsc(A) and tsc(A) is not an ordinal, so the arrow-chasing proof of lem:CardinalsBehaveRight and the \funfromto{\card{A}}{2} step of lem:SizePowerset2Exp do not work as written.)
~~~~

**Scope**  
Review-time pull request reference other lines (#479)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1109 · BN-SRC-818, TR-CARRIED-BN-SRC-818 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/choice/tarskiscott.tex#L62)

## OLP-f2b69177c81

**Reported** · notation

content/set-theory/choice/vitali.tex · line 157

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
By construction, $D_1$ can be partitioned into countably many sets, $\funimage{\rho}{C}$ for each $\rho \in R_1$.
~~~~

**Correction or proposal**

~~~~text
Replace $\rho \in R_1$ with $\rho \in \rotationsgroup_1$.
~~~~

**Evidence**

~~~~text
Hardcodes $R_1$ instead of using the defined macro \rotationsgroup_1 used throughout the rest of the section. (Also tracked as EFR-264.) (Although \rotationsgroup defaults to R in open-logic-config.sty (rendering identically under defaults), lines 68, 73, 76, 151, 153, and 162 all use \rotationsgroup_1, so hardcoding R_1 breaks macro customization.)
~~~~

**Scope**  
Review-time pull request reference yes (#479 L159)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1113 · BN-SRC-474, FR-B-165, TR-CARRIED-BN-SRC-474 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/choice/vitali.tex#L157)

## OLP-b17b4fdee3f

**Reported** · mathematics

content/set-theory/choice/vitali.tex · line 183

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
any \emph{free group} can be split into four pieces, which intuitively we can ``move around'' to recover two copies of the whole group.
~~~~

**Correction or proposal**

~~~~text
Specify 'any non-abelian free group' (or 'the free group on two generators').
~~~~

**Evidence**

~~~~text
Claims any free group admits a 4-piece paradoxical decomposition, which is false for abelian free groups of rank 0 or 1. (Also tracked as EFR-265.) (The infinite cyclic group (\mathbb{Z}, +) is a free group (of rank 1) and the trivial group is free (of rank 0), yet abelian groups are amenable and admit no paradoxical decomposition.)
~~~~

**Scope**  
Review-time pull request reference yes (#479 L183)

**Attribution**  
bn, es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1114 · BN-SRC-473, FR-B-166, F8-EN-VITALI-FREE-GROUP-RANK, TR-CARRIED-BN-SRC-473 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/choice/vitali.tex#L183)

## OLP-32e85d71b08

**Reported** · mathematics

content/set-theory/choice/vitali.tex · line 189

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
We now regard points on the surface of the sphere as ``similar'' iff one can be obtained from the other by a rotation in~$F$. We then \emph{use Choice} to select exactly one point from each equivalence class of ``similar'' points. Applying our division of $F$ to the surface of the sphere, as in \olref{pseudobanachtarski}, we split that surface into four pieces, which we can ``move around'' to obtain two copies of the surface of the sphere. And this establishes \citep{Hausdorff1914}:
~~~~

**Correction or proposal**

~~~~text
Separate the points fixed by nonidentity rotations, perform the free orbit construction on the remaining surface, and supply the distinct countable-set absorption argument before the full-surface conclusion.
~~~~

**Evidence**

~~~~text
Take the first of the two nonidentity generating rotations named in the source and let \(p\) be a point where its axis meets the unit sphere. The identity and that generator both send \(p\) to \(p\), so the orbit map \(g\mapsto g(p)\) identifies these two group elements. The transfer paragraph does not account for this failure of injectivity. The retained source correction supplies the exceptional-set and separate absorption steps.
~~~~

**Scope**  
Review-time pull request reference yes (#479 L196)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1115 · F8-EN-VITALI-SPHERE-ACTION-TRANSFER, TR-CARRIED-F8-EN-VITALI-SPHERE-ACTION-TRANSFER · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/choice/vitali.tex#L189)

## OLP-bb3c5bf37e2

**Reported** · mathematics

content/set-theory/choice/vitali.tex · line 194

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Applying our division of $F$ to the surface of the sphere, as in \olref{pseudobanachtarski}, we split that surface into four pieces, which we can ``move around'' to obtain two copies of the surface of the sphere. And this establishes \citep{Hausdorff1914}:
~~~~

**Correction or proposal**

~~~~text
Note that the countable set D of fixed points of non-identity rotations in F must first be removed to apply the free-group division to S^2 \setminus D, and then absorbed by an additional rotation argument to obtain the full sphere decomposition.
~~~~

**Evidence**

~~~~text
Applies the 4-piece free-group decomposition directly to the entire 2-sphere as in pseudobanachtarski, overlooking that non-identity rotations in F \subset SO(3) fix two poles on S^2, so the action is only free after removing the countable set D of fixed points (which must then be absorbed). (Also applied to body as EFR-266.) (Every non-identity rotation \rho \in F has two antipodal fixed points on S^2, so \rho_1(r) = \rho_2(r) does not imply \rho_1 = \rho_2 on D, breaking the analogue of Lemma vitalinooverlap on the full sphere.)
~~~~

**Scope**  
Review-time pull request reference yes (#479 L196)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1116 · BN-SRC-830, FR-B-167, TR-CARRIED-BN-SRC-830 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/choice/vitali.tex#L194)

## OLP-5c49ad399b9

**Reported** · wording

content/set-theory/choice/vitali.tex · line 200

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{thm}[Hausdorff's Paradox (in $\ZFC$)]  The surface of any sphere can be decomposed into finitely many pieces, which can be reassembled (by rotation and transportation) to form two disjoint copies of that sphere. \end{thm}
~~~~

**Correction or proposal**

~~~~text
Attach the Hausdorff attribution to the punctured-surface result, and title/cite the complete-surface result after the separate absorption step as specified in C:140:2.
~~~~

**Evidence**

~~~~text
The accepted title attributes the complete sphere-surface decomposition to Hausdorff. The supplied C:140:2 authority instead attaches Hausdorff to the surface with exceptional points removed and identifies the full-surface result after absorption as Banach–Tarski. This records the exact supplied attribution conflict; no new historical verification is claimed.
~~~~

**Scope**  
Review-time pull request reference yes (#479 L199)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1117 · F8-EN-VITALI-SPHERE-ATTRIBUTION, TR-CARRIED-F8-EN-VITALI-SPHERE-ATTRIBUTION · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/choice/vitali.tex#L200)

## OLP-860451c8464

**Reported** · mathematics

content/set-theory/choice/vitali.tex · line 229

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
In \olref[banach]{sec}, we mentioned that the ``pieces'' of the sphere one obtains cannot be \emph{measurable}, but must be unpicturable ``infinite scatterings''. The same is true of our use of Choice in obtaining \olref{pseudobanachtarski}. And this is all worth explaining.
~~~~

**Correction or proposal**

~~~~text
State that not all Banach–Tarski pieces are measurable, then separately state that each piece in this particular Vitali family is nonmeasurable for normalized rotation-invariant length.
~~~~

**Evidence**

~~~~text
The wording about the pieces does not explicitly state the collective not-all-measurable conclusion for a Banach–Tarski decomposition. It then identifies that statement with the particular Vitali image family. The retained C:140:4 record distinguishes the first collective conclusion from the individual nonmeasurability conclusion proved for the specific Vitali pieces; the accepted wording leaves that scope distinction implicit.
~~~~

**Scope**  
Review-time pull request reference yes (#479 L230)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1118 · F8-EN-VITALI-PIECE-QUANTIFIER-SCOPE, TR-CARRIED-F8-EN-VITALI-PIECE-QUANTIFIER-SCOPE · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/choice/vitali.tex#L229)

## OLP-6fe861f9f6c

**Reported** · mathematics

content/set-theory/choice/vitali.tex · line 234

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
To define a measure for a set $X$ is to assign a value $\mu(E) \in \Real$ for each $E$ in some ``$\sigma$-algebra'' on $X$. Details here are not essential, except that the function $\mu$ must obey the principle of countable additivity: the measure of a countable union of disjoint sets is the sum of their individual measures, i.e., $\mu(\bigcup_{n < \omega} X_n) = \sum_{n < \omega}\mu(X_n)$ whenever the $X_n$s are disjoint.
~~~~

**Correction or proposal**

~~~~text
Specify that \mu(E) is a non-negative (extended) real number (and that the \sigma-algebra is closed under congruences).
~~~~

**Evidence**

~~~~text
Defines a measure as taking values in \Real without requiring non-negativity (\mu(E) \geq 0), leaving r < 0 unaddressed in lines 267-268, and leaves congruence-invariance of the \sigma-algebra implicit in Vitali's Corollary. (Also applied to body as EFR-267.) (Line 237 allows arbitrary \mu(E) \in \Real without stating \mu(E) \geq 0, yet lines 267-268 only consider the cases r = 0 and r > 0.)
~~~~

**Scope**  
Review-time pull request reference yes (#479 L233)

**Attribution**  
bn, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1119 · BN-SRC-831, F8-EN-VITALI-MEASURE-NONNEGATIVITY, TR-CARRIED-BN-SRC-831 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/choice/vitali.tex#L234)

## OLP-b86d8f79563

**Reported** · mathematics

content/set-theory/choice/vitali.tex · line 237

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
To define a measure for a set $X$ is to assign a value $\mu(E) \in \Real$ for each $E$ in some ``$\sigma$-algebra'' on $X$.
~~~~

**Correction or proposal**

~~~~text
Specify $\mu(E) \geq 0$ (in $[0, \infty]$, or $[0, \infty)$ for finite measures).
~~~~

**Evidence**

~~~~text
Defines a measure as assigning $\mu(E) \in \Real$ without requiring non-negativity $\mu(E) \geq 0$ (and allowing $+\infty$ in general). (The proof of Vitali's corollary on line 267 considers only $r = 0$ and $r > 0$, which requires $\mu(E) \geq 0$ to exclude $r < 0$.)
~~~~

**Scope**  
Review-time pull request reference yes (#479 L238)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1120 · FR-B-168, TR-CARRIED-FR-B-168 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/choice/vitali.tex#L237)

## OLP-56a3663fc4b

**Reported** · mathematics

content/set-theory/choice/vitali.tex · line 243

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
To say that a set is ``unmeasurable'' is to say that no measure can be suitably assigned. Now, using our $\rotationsgroup$ from before: \begin{cor}[Vitali] Let $\mu$ be a measure such that $\mu(\onesphere) = 1$, and such that $\mu(X) = \mu(Y)$ if $X$ and $Y$ are congruent. Then $\funimage{\rho}{C}$ is unmeasurable for all $\rho \in \rotationsgroup$.  \end{cor}
~~~~

**Correction or proposal**

~~~~text
Define nonmeasurability relative to the chosen measure domain, and specify a rotation-closed sigma algebra together with the required invariance in the corollary.
~~~~

**Evidence**

~~~~text
The suitable-measure wording leaves the prescribed domain and constraints implicit. The zero assignment \(\nu(E)=0\) on every subset of the underlying set satisfies the displayed countable-additivity equation, so the unrestricted existence of some measure does not express the intended obstruction. The corollary then uses congruent rotated pieces without explicitly specifying a rotation-closed measurable domain. C:140:5 supplies both missing scope qualifications.
~~~~

**Scope**  
Review-time pull request reference yes (#479 L243)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1121 · F8-EN-VITALI-MEASURE-DOMAIN, TR-CARRIED-F8-EN-VITALI-MEASURE-DOMAIN · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/choice/vitali.tex#L243)

## OLP-2114987f521

**Reported** · mathematics

content/set-theory/choice/vitali.tex · line 247

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Let $\mu$ be a measure such that $\mu(\onesphere) = 1$, and such that $\mu(X) = \mu(Y)$ if $X$ and $Y$ are congruent. Then $\funimage{\rho}{C}$ is unmeasurable for all $\rho \in \rotationsgroup$.
~~~~

**Correction or proposal**

~~~~text
Require $\mu$ to be defined on a rotation-invariant $\sigma$-algebra of subsets of $\onesphere$ (and clarify that 'unmeasurable' means not in that $\sigma$-algebra).
~~~~

**Evidence**

~~~~text
Vitali's corollary does not require the $\sigma$-algebra of $\mu$-measurable subsets of $\onesphere$ to be rotation-invariant (closed under congruences). (The proof infers from measurability of $\funimage{\sigma}{C}$ that every congruent rotated copy $\funimage{\rho}{C}$ is also in the domain of $\mu$.)
~~~~

**Scope**  
Review-time pull request reference yes (#479 L248)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1122 · ES-FORM-16-03, TR-CARRIED-ES-FORM-16-03 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/choice/vitali.tex#L247)

## OLP-4a7af5ea00f

**Reported** · notation

content/set-theory/choice/vitali.tex · line 255

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
For any $\rho \in C$, $\funimage{\rho}{C}$ and $\funimage{\sigma}{C}$ are congruent, and hence $\mu(\funimage{\rho}{C}) = r$ for any $\rho \in C$.
~~~~

**Correction or proposal**

~~~~text
Replace both occurrences of $\rho \in C$ with $\rho \in \rotationsgroup$.
~~~~

**Evidence**

~~~~text
Quantifies \rho over the Vitali point-set C \subseteq \onesphere instead of the rotation group \rotationsgroup in both occurrences. (Also tracked as EFR-269.) (C is a set of points on the unit circle \onesphere (line 100), not rotations, so \funimage{\rho}{C} is ill-typed for \rho \in C; lines 250, 256, 260, and 265 correctly use \rotationsgroup.)
~~~~

**Scope**  
Review-time pull request reference yes (#479 L257)

**Attribution**  
bn, es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1123 · BN-SRC-475, FR-B-169, F8-EN-VITALI-ROTATION-BINDERS, TR-CARRIED-BN-SRC-475 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/choice/vitali.tex#L255)

## OLP-74da13b6914

**Reported** · wording

content/set-theory/choice/vitali.tex · line 28

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
As \citet{Weston2003} puts it, Vitali's Paradox ``is certainly not nearly as striking as the Banach--Tarski paradox, but it does illustrate that geometric paradoxes can  happen even in `simple' situations.''
~~~~

**Correction or proposal**

~~~~text
Attribute the quoted comparison to the named circle-with-spokes example and its page-two citation, as recorded by C:140:1.
~~~~

**Evidence**

~~~~text
The accepted sentence directly makes Vitali’s Paradox the referent of the quotation. The supplied C:140:1 authority locates that wording in Weston’s discussion of a circle-with-spokes example on page two. This is an exact conflict with the retained attribution record, without a new verification of the cited book.
~~~~

**Scope**  
Review-time pull request reference yes (#479 L29)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1110 · F8-EN-VITALI-WESTON-QUOTE-ATTRIBUTION, TR-CARRIED-F8-EN-VITALI-WESTON-QUOTE-ATTRIBUTION · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/choice/vitali.tex#L28)

## OLP-0fff05bd44e

**Reported** · mathematics

content/set-theory/choice/vitali.tex · line 35

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Let $\rotationsgroup$ be the set of (clockwise) rotations of points around the origin by \emph{rational} radian values between $[0,2\pi)$.
~~~~

**Correction or proposal**

~~~~text
Define \rotationsgroup as rotations by rational multiples of 2\pi (rational fractions of a full turn) in [0, 2\pi), and \rotationsgroup_1 as those in [0, \pi) (and note 0^{-1} = 0 for r = 0).
~~~~

**Evidence**

~~~~text
Defines \rotationsgroup and \rotationsgroup_1 as rotations by rational radian values in [0, 2\pi) and [0, \pi), which is not closed under inverses or composition mod 2\pi and fails Lemma rotationsgroupabelian and Lemma disjointgroup. (Also tracked as EFR-270.) (For r = 1 \in \mathbb{Q} \cap [0, 2\pi), the inverse angle 2\pi - 1 is irrational, so \rho^{-1} \notin \rotationsgroup; similarly, for r \in \mathbb{Q} \cap [\pi, 2\pi), 2r - 2\pi \notin \mathbb{Q}, breaking \rotationsgroup_2.)
~~~~

**Scope**  
Review-time pull request reference yes (#479 L36)

**Attribution**  
bn, es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1111 · BN-SRC-472, FR-B-170, F8-EN-VITALI-RATIONAL-RADIANS, TR-CARRIED-BN-SRC-472 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/choice/vitali.tex#L35)

## OLP-188271a3b92

**Reported** · mathematics

content/set-theory/choice/vitali.tex · line 69

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Let $\rotationsgroup_{1}$ consist of the rotations by rational radian values in $[0, \pi)$; let $\rotationsgroup_{2} = \rotationsgroup \setminus \rotationsgroup_1$. By elementary algebra, $\Setabs{\comp{\rho}{\rho}}{\rho \in \rotationsgroup_1} = \rotationsgroup$. A similar result can be obtained for $\rotationsgroup_2$.
~~~~

**Correction or proposal**

~~~~text
After the full-turn parametrization repair, use coefficient intervals \([0,1/2)\) and \([1/2,1)\). Doubling modulo \(1\) has the two explicit inverse branches \(t\mapsto t/2\) and \(t\mapsto(t+1)/2\).
~~~~

**Evidence**

~~~~text
The similar-result sentence for the second half does not follow for the declared rational-radian family. The second half contains the rotation by \(4\) radians; its square has canonical angle \(8-2\pi\), an irrational number in \([0,2\pi)\). This square therefore leaves that declared family. The first-half equality does not supply the missing second-half argument.
~~~~

**Scope**  
Review-time pull request reference yes (#479 L73)

**Attribution**  
ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1112 · F8-EN-VITALI-SECOND-HALF, TR-CARRIED-F8-EN-VITALI-SECOND-HALF · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/choice/vitali.tex#L69)

## OLP-5e1a6a0d0fe

**Reported** · mathematics

content/set-theory/choice/wellorderingproblem.tex · line 39

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
By Choice, there is a choice function, $f$, for $\Pow{A} \setminus \{\emptyset\}$. Using Transfinite Recursion, define a function: \begin{align*} g(0) &= f(A)\\ g(\alpha) &= \begin{cases} \text{stop!{}} &\text{if }A = \funimage{g}{\alpha}\\ f(A \setminus \funimage{g}{\alpha}) & \text{otherwise}\\ \end{cases} \end{align*}
~~~~

**Correction or proposal**

~~~~text
Handle A = \emptyset separately (or drop the redundant g(0) = f(A) line so the general clause handles \alpha = 0).
~~~~

**Evidence**

~~~~text
Sets g(0) = f(A) where f has domain \Pow{A} \setminus \{\emptyset\}, leaving g(0) undefined when A = \emptyset. (When A = \emptyset, \Pow{A} \setminus \{\emptyset\} = \emptyset, so A \notin \dom{f} and f(A) = f(\emptyset) is undefined.)
~~~~

**Scope**  
Review-time pull request reference yes (#479 L48)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1124 · BN-SRC-467, TR-CARRIED-BN-SRC-467 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/choice/wellorderingproblem.tex#L39)

## OLP-fa0fb7b0ca3

**Reported** · mathematics

content/set-theory/choice/wellorderingproblem.tex · line 48

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\emph{Right-to-left.} Fix $A$. By Choice, there is a choice function, $f$, for $\Pow{A} \setminus \{\emptyset\}$. Using Transfinite Recursion, define a function: \begin{align*} g(0) &= f(A)
~~~~

**Correction or proposal**

~~~~text
Handle $A = \emptyset$ separately (well-ordered by the empty order) and assume $A \neq \emptyset$ before setting $g(0) = f(A)$.
~~~~

**Evidence**

~~~~text
Sets $g(0) = f(A)$ without handling the case $A = \emptyset$, where $A \notin \Pow{A} \setminus \{\emptyset\} = \dom{f}$. (If $A = \emptyset$, then $\Pow{A} \setminus \{\emptyset\} = \emptyset$, so $f(A)$ is undefined.)
~~~~

**Scope**  
Review-time pull request reference yes (#479 L48)

**Attribution**  
es, ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1125 · ES-FORM-16-04, F9-EN-T002-SET-0596-01, TR-CARRIED-ES-FORM-16-04 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/choice/wellorderingproblem.tex#L48)

## OLP-f75fe2357d3

**Reported** · mathematics

content/set-theory/choice/wellorderingproblem.tex · line 53

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
g(\alpha) &= \begin{cases} \text{stop!{}} &\text{if }A = \funimage{g}{\alpha}\\ f(A \setminus \funimage{g}{\alpha}) & \text{otherwise}\\ \end{cases}
~~~~

**Correction or proposal**

~~~~text
Replace the stopping guard 'if A = \funimage{g}{\alpha}' with 'if A \subseteq \funimage{g}{\alpha}' (and restrict injectivity/bijectivity to the pre-stop initial segment \alpha).
~~~~

**Evidence**

~~~~text
Checking A = \funimage{g}{\alpha} breaks at stage \alpha + 1 after assigning the sentinel g(\alpha) = A, because \funimage{g}{\alpha+1} = A \cup {A} \neq A causes the recurrence to take the 'otherwise' branch and evaluate undefined f(\emptyset). (By Foundation A \notin A, so after g(\alpha) = A we have \funimage{g}{\alpha+1} = A \cup {A} \neq A, making A = \funimage{g}{\alpha+1} false and forcing f(A \setminus (A \cup {A})) = f(\emptyset), which is undefined.)
~~~~

**Scope**  
Review-time pull request reference yes (#479 L55)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1126 · BN-SRC-822, TR-CARRIED-BN-SRC-822 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/choice/wellorderingproblem.tex#L53)

## OLP-3d1687d7796

**Reported** · mathematics

content/set-theory/choice/wellorderingproblem.tex · line 60

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
That is, when $A = \funimage{g}{\alpha}$ for the first time, let $g(\delta) = A$ for all $\delta \leq \alpha$.
~~~~

**Correction or proposal**

~~~~text
Replace $\delta \leq \alpha$ with $\delta \geq \alpha$ (and state that g restricted to the stopping ordinal \alpha is injective and bijective onto A).
~~~~

**Evidence**

~~~~text
Writes \delta \leq \alpha instead of \delta \geq \alpha, retroactively overwriting all earlier values of g with the sentinel A instead of assigning A from the stopping ordinal onward. (Setting g(\delta) = A for all \delta \leq \alpha erases all previously chosen elements of A and contradicts A = \funimage{g}{\alpha}; the sentinel must be assigned for \delta \geq \alpha.)
~~~~

**Scope**  
Review-time pull request reference yes (#479 L62)

**Attribution**  
bn, es, ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1127 · BN-SRC-468, ES-FORM-16-05, F9-EN-T002-SET-0596-02, TR-CARRIED-BN-SRC-468 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/choice/wellorderingproblem.tex#L60)

## OLP-17ee6235bec

**Reported** · mathematics

content/set-theory/choice/wellorderingproblem.tex · line 72

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
then as $g$ is !!{injective} we would have $\cardless{\alpha}{\Pow{A} \setminus \{\emptyset\}}$ for every ordinal $\alpha$, contradicting \olref[hartogs]{HartogsLemma}.
~~~~

**Correction or proposal**

~~~~text
Replace $\cardless{\alpha}{\Pow{A} \setminus \{\emptyset\}}$ with $\cardle{\alpha}{A}$.
~~~~

**Evidence**

~~~~text
Writes strict \cardless{\alpha}{\Pow{A} \setminus \{\emptyset\}} (\alpha \prec \Pow{A} \setminus \{\emptyset\}) instead of non-strict \cardle{\alpha}{A} (\alpha \preceq A): g injects into A, and injectivity yields \preceq rather than \prec. (For every \beta, g(\beta) = f(A \setminus \funimage{g}{\beta}) \in A (not \Pow{A} \setminus \{\emptyset\}); an injection \alpha -> A gives \alpha \preceq A (\cardle{\alpha}{A}), which directly contradicts Hartogs' Lemma (\exists \alpha\, \alpha \npreceq A).)
~~~~

**Scope**  
Review-time pull request reference other lines (#479)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1128 · BN-SRC-469, ES-FORM-16-06, TR-CARRIED-BN-SRC-469 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/choice/wellorderingproblem.tex#L72)

## OLP-5f49d04ddb1

**Reported** · mathematics

content/set-theory/ord-arithmetic/addition.tex · line 128

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Done correctly, though, the outcome is identical. For \olref[ordinals][ordtype]{thmOrdinalRepresentation} guarantees that these recursion equations pin down \emph{unique} ordinals.
~~~~

**Correction or proposal**

~~~~text
Cite Transfinite Induction (or the uniqueness part of the Transfinite Recursion Theorem) rather than thmOrdinalRepresentation as guaranteeing that the recursion equations determine unique ordinals.
~~~~

**Evidence**

~~~~text
Cites \olref[ordinals][ordtype]{thmOrdinalRepresentation} (uniqueness of an ordinal isomorphic to a given well-order) to justify that the recursion equations pin down unique ordinals, whereas uniqueness of operations satisfying recursion equations comes from Transfinite Induction / the Transfinite Recursion Theorem. (thmOrdinalRepresentation (ordtype.tex L10-12) states only that every well-ordering is isomorphic to a unique ordinal; uniqueness of two families obeying the recursion equations of ordadditionrecursion is proved by Transfinite Induction on $\beta$, and L129 at a699128f still cites thmOrdinalRepresentation.)
~~~~

**Scope**  
Review-time pull request reference yes (#479 L129)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1129 · BN-SRC-802, EFR-271, FR-B-171, TR-CARRIED-BN-SRC-802 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/ord-arithmetic/addition.tex#L128)

## OLP-6b43e884f2f

**Reported** · mathematics

content/set-theory/ord-arithmetic/exponentiation.tex · line 10

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Let $\text{finfun}(\alpha,\beta)$ be the set of all functions $f \colon \alpha \to \beta$ such that $\Setabs{\gamma \in \alpha}{f(\gamma) \neq 0}$ is equinumerous with some natural number. Define a well-ordering on $\text{finfun}(\alpha,\beta)$ by $f \sqsubset g$ iff $f \neq g$ and $f(\gamma_0) < g(\gamma_0)$, where $\gamma_0 = \text{max}\Setabs{\gamma \in \alpha}{f(\gamma) \neq g(\gamma)}$. Then we can define $\ordexpo{\alpha}{\beta}$ as $\ordtype{\text{finfun}(\alpha, \beta), \sqsubset}$.
~~~~

**Correction or proposal**

~~~~text
Define the finite-support functions as $f \colon \beta \to \alpha$ (with support subset of $\beta$ and $\gamma_0 = \max\{\gamma \in \beta : f(\gamma) \neq g(\gamma)\}$), so the order type is $\ordexpo{\alpha}{\beta}$ (matching Potter p. 199), and update the exercise accordingly.
~~~~

**Evidence**

~~~~text
In both the synthetic definition (L12-19) and the closing exercise (L54), $\text{finfun}(\alpha,\beta)$ is defined as finite-support functions $f \colon \alpha \to \beta$, which reverses base and exponent and computes $\ordexpo{\beta}{\alpha}$ rather than $\ordexpo{\alpha}{\beta}$. (Take $\alpha = 2, \beta = 3$: the set of functions $f \colon 2 \to 3$ has cardinality $3^2 = 9 \neq 8 = 2^3$. Likewise for $\alpha = \omega, \beta = 2$, finite-support $f \colon \omega \to 2$ has order type $\omega = 2^\omega \neq \omega^2$. Upstream at a699128f (L12-19, L54) still has $\alpha$ and $\beta$ swapped.)
~~~~

**Scope**  
Review-time pull request reference yes (#479 L19)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1130 · BN-SRC-451, EFR-273, TR-CARRIED-BN-SRC-451 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/ord-arithmetic/exponentiation.tex#L10)

## OLP-3f637646e03

**Reported** · mathematics

content/set-theory/ord-arithmetic/exponentiation.tex · line 18

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Then we can define $\ordexpo{\alpha}{\beta}$ as $\ordtype{\text{finfun}(\alpha, \beta), \sqsubset}$.
~~~~

**Correction or proposal**

~~~~text
Replace $\text{finfun}(\alpha, \beta)$ with $\text{finfun}(\beta, \alpha)$ in both the definition and the exercise.
~~~~

**Evidence**

~~~~text
Swaps the arguments of $\text{finfun}$ in both the definition (line 19) and exercise (line 54), writing $\text{finfun}(\alpha, \beta)$ instead of $\text{finfun}(\beta, \alpha)$. (Since $\text{finfun}(\alpha, \beta)$ consists of functions $\alpha \to \beta$, $|\text{finfun}(2, 3)| = 3^2 = 9 \neq 8 = \ordexpo{2}{3}$.)
~~~~

**Scope**  
Review-time pull request reference yes (#479 L19)

**Attribution**  
es, ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1131 · FR-B-172, F9-EN-T002-SET-0579-01, TR-CARRIED-FR-B-172 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/ord-arithmetic/exponentiation.tex#L18)

## OLP-e2eb28d71a3

**Reported** · notation

content/set-theory/ord-arithmetic/exponentiation.tex · line 30

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
But we have nothing pithy to say about $\text{finfun}(\alpha, \gamma)$.
~~~~

**Correction or proposal**

~~~~text
Replace $\text{finfun}(\alpha, \gamma)$ with $\text{finfun}(\beta, \alpha)$ (or $\text{finfun}(\alpha, \beta)$ matching the preceding paragraph).
~~~~

**Evidence**

~~~~text
Writes $\text{finfun}(\alpha, \gamma)$ with an undefined variable $\gamma$ (and swapped argument order relative to $\ordexpo{\alpha}{\beta}$). (The variable $\gamma$ is not introduced in this paragraph, which discusses $\alpha$ and $\beta$.)
~~~~

**Scope**  
Review-time pull request reference other lines (#479)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1132 · ES-FORM-16-07, TR-CARRIED-ES-FORM-16-07 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/ord-arithmetic/exponentiation.tex#L30)

## OLP-c90f9b1bc4b

**Reported** · mathematics

content/set-theory/ord-arithmetic/exponentiation.tex · line 37

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\ordexpo{\alpha}{0} &= 1\\ \ordexpo{\alpha}{\beta\ordplus 1} &=\ordexpo{\alpha}{\beta} \ordtimes \alpha\\ \ordexpo{\alpha}{\beta} &= \bigcup_{\delta < \beta}\ordexpo{\alpha}{\delta}& & \text{when $\beta$ is a limit ordinal}
~~~~

**Correction or proposal**

~~~~text
Restrict the limit-case union to positive indices, $\bigcup_{0 < \delta < \beta} \ordexpo{\alpha}{\delta}$ (or treat $\alpha = 0$ separately so $0^\beta = 0$ for all $\beta > 0$).
~~~~

**Evidence**

~~~~text
The limit recursion clause takes $\bigcup_{\delta < \beta} \ordexpo{\alpha}{\delta}$ including $\delta = 0$; for $\alpha = 0$ and limit $\beta$, since $0^0 = 1$ and $0^\delta = 0$ for $0 < \delta < \beta$, this yields $0^\beta = 1$ instead of $0$. (Evaluate Definition ordexporecursion (L37-39) at $\alpha = 0, \beta = \omega$: $0^0 = 1$, $0^1 = 0^0 \cdot 0 = 0$, $0^n = 0$ for $0 < n < \omega$, so $\bigcup_{\delta < \omega} 0^\delta = 1 \cup 0 = 1$, contradicting standard ordinal exponentiation ($0^\omega = 0$) and the synthetic definition ($\text{finfun}(\omega, 0) = \emptyset$ has order type $0$). Using $0 < \delta < \beta$ gives $0^\omega = 0$ while leaving $\alpha \ge 1$ unchanged since $\alpha^0 = 1 \le \alpha^1$.)
~~~~

**Scope**  
Review-time pull request reference yes (#479 L39)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1133 · BN-SRC-805, EFR-274, FR-B-173, TR-CARRIED-BN-SRC-805 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/ord-arithmetic/exponentiation.tex#L37)

## OLP-8bb2fedb990

**Reported** · mathematics

content/set-theory/ord-arithmetic/multiplication.tex · line 44

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\alpha \ordtimes \beta &= \supstrict_{\delta < \beta}(\alpha \ordtimes \delta) && \text{when $\beta$ is a limit ordinal}.
~~~~

**Correction or proposal**

~~~~text
Replace $\supstrict_{\delta < \beta}(\alpha \ordtimes \delta)$ with $\bigcup_{\delta < \beta}(\alpha \ordtimes \delta)$ in Lemma ordtimesrecursion.
~~~~

**Evidence**

~~~~text
Lemma ordtimesrecursion uses strict least upper bound $\supstrict_{\delta < \beta}(\alpha \ordtimes \delta)$ in the limit clause, which fails when $\alpha = 0$ because $\supstrict\{0\} = 1 \neq 0 = 0 \ordtimes \beta$. (Evaluate L44-45 at $\alpha = 0, \beta = \omega$: by the synthetic definition (L22), $0 \ordtimes \omega = \ordtype{0 \times \omega, \rlexless} = 0$, and $0 \ordtimes \delta = 0$ for all $\delta < \omega$, so $\supstrict_{\delta < \omega}(0 \ordtimes \delta) = \supstrict\{0\} = 1 \neq 0$. By contrast $\bigcup_{\delta < \beta}(\alpha \ordtimes \delta)$ equals $0$ when $\alpha = 0$ and equals $\supstrict_{\delta < \beta}(\alpha \ordtimes \delta)$ when $\alpha > 0$.)
~~~~

**Scope**  
Review-time pull request reference yes (#479 L45)

**Attribution**  
bn, es, ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1134 · BN-SRC-804, EFR-275, FR-B-174, F9-EN-T002-SET-0578-01, TR-CARRIED-BN-SRC-804 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/ord-arithmetic/multiplication.tex#L44)

## OLP-39bb9ad9e63

**Reported** · mathematics

content/set-theory/ord-arithmetic/using-addition.tex · line 43

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\emph{\olref{exranktimes}.} Note that $A \times B \subseteq \Pow{\Pow{A \cup B}}$, and invoke \olref{exranktuple}.
~~~~

**Correction or proposal**

~~~~text
Cite \olref{exrankpow} twice (together with \olref{exrankcup} and subset monotonicity of rank) instead of \olref{exranktuple}.
~~~~

**Evidence**

~~~~text
Proves item 5 ($\setrank{A \times B} \le \max(\alpha,\beta) + 2$) from $A \times B \subseteq \Pow{\Pow{A \cup B}}$ by citing \olref{exranktuple} (the rank of a single Kuratowski pair $\tuple{A,B}$), instead of citing \olref{exrankpow} twice (with \olref{exrankcup}). (Item 4 (exranktuple, L19-20) gives $\setrank{\tuple{A,B}} = \max(\alpha,\beta)+2$, which says nothing about $\setrank{\Pow{\Pow{A \cup B}}}$; applying exrankcup (L17) and exrankpow (L14) twice yields $\setrank{\Pow{\Pow{A \cup B}}} = \max(\alpha,\beta)+2$. Upstream L44 at a699128f still cites \olref{exranktuple}.)
~~~~

**Scope**  
No pull request matched in the review.

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1135 · BN-SRC-449, ES-FORM-16-08 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/ord-arithmetic/using-addition.tex#L43)

## OLP-8c17160f0f4

**Reported** · mathematics

content/set-theory/ordinals/iso.tex · line 126

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Suppose both $\ordeq{\tuple{A_{a_1}, <_{a_1}}}{\tuple{B_{b_1}, \lessdot_{b_1}}}$ and $\ordeq{\tuple{A_{{a_2}}, <_{a_2}}}{\tuple{B_{{b_2}}, \lessdot_{b_2}}}$, with $f \colon A_{{a_2}} \to B_{{b_2}}$ our isomorphism. Let ${a_1} < {a_2}$; then $\ordeq{\tuple{A_{a_1}, <_{a_1}}}{\tuple{B_{f({a_1})}, \lessdot_{f({a_1})}}}$ by \olref{wellordinitialsegment}. So $\ordeq{\tuple{B_{b_1}, \lessdot_{b_1}}}{\tuple{B_{f({a_1})}, \lessdot_{f({a_1})}}}$, and so ${b_1} = f({a_1})$ by \olref{wellordnotinitial}. Now ${b_1} \lessdot {b_2}$ as $f$'s domain is $B_{{b_2}}$.
~~~~

**Correction or proposal**

~~~~text
Replace '$f$'s domain is $B_{{b_2}}$' with '$f$'s range is $B_{{b_2}}$' (or codomain).
~~~~

**Evidence**

~~~~text
States '$f$'s domain is $B_{b_2}$' even though $f \colon A_{a_2} \to B_{b_2}$ has domain $A_{a_2}$ and range/codomain $B_{b_2}$. (L128-129 defines $f \colon A_{a_2} \to B_{b_2}$ as an isomorphism and L133 obtains $b_1 = f(a_1)$; thus $b_1 \in \ran{f} = B_{b_2}$, whereas $\dom{f} = A_{a_2}$. Upstream L134-135 at a699128f still says 'domain'.)
~~~~

**Scope**  
Review-time pull request reference yes (#479 L134)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1136 · BN-SRC-435 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/ordinals/iso.tex#L126)

## OLP-e5a4f0c6c5e

**Reported** · mathematics

content/set-theory/ordinals/iso.tex · line 134

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Now ${b_1} \lessdot {b_2}$ as $f$'s domain is $B_{{b_2}}$.
~~~~

**Correction or proposal**

~~~~text
Change 'domain' to 'range' on L134.
~~~~

**Evidence**

~~~~text
ERRATA_APPLIED record for the same domain/range confusion ($B_{b_2}$ is the range of $f \colon A_{a_2} \to B_{b_2}$, not its domain). (Checked upstream iso.tex at a699128f (L134-135): still reads 'as $f$'s domain is $B_{{b_2}}$'.)
~~~~

**Scope**  
Review-time pull request reference yes (#479 L134)

**Attribution**  
bn, es, ta, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1137 · EFR-276, FR-B-175, F9-EN-T002-SET-0551-01 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/ordinals/iso.tex#L134)

## OLP-066943a2fa6

**Reported** · mathematics

content/set-theory/ordinals/ordtype.tex · line 70

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\alpha \in \beta&\text{ iff }\funrestrictionto{f}{\alpha} \colon \alpha \to B_{f(\alpha)}\text{ is an isomorphism}\\ &\text{ iff }\ordeq{\tuple{A, <}}{\tuple{B_{f(\alpha)}, \lessdot_{f(\alpha)}}}\\ &\text{ iff }\ordeq{\tuple{A, <}}{\tuple{B_b, \lessdot_b}}\text{ for some $b \in B$}
~~~~

**Correction or proposal**

~~~~text
Prove the two directions separately: left-to-right assumes $\alpha \in \beta$ so $f(\alpha)$ is defined and applies wellordinitialsegment; right-to-left takes $\gamma = f^{-1}(b) \in \beta$, obtains $\gamma \isomorphic \tuple{B_b,\lessdot_b} \isomorphic \tuple{A,<} \isomorphic \alpha$ via wellordinitialsegment, and concludes $\alpha = \gamma \in \beta$ via ordisoidentity.
~~~~

**Evidence**

~~~~text
The proof of Corollary ordtypesworklikeyouwant chains biconditionals evaluating $f(\alpha)$ and $B_{f(\alpha)}$ where $f \colon \beta \to B$; in the right-to-left direction $f(\alpha)$ is undefined before $\alpha \in \beta$ is proved, and the concluding citations omit ordisoidentity (citing ordisounique instead). (Since $\dom{f} = \beta$, if $\alpha \notin \beta$ then $f(\alpha)$ is undefined, making lines 70-71 ill-formed in the reverse direction from $\exists b \in B\, \ordeq{\tuple{A,<}}{\tuple{B_b,\lessdot_b}}$ to $\alpha \in \beta$. Upstream L69-76 at a699128f still uses this unguarded iff-chain.)
~~~~

**Scope**  
Review-time pull request reference yes (#479 L70)

**Attribution**  
bn, ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1138 · BN-SRC-785, F9-EN-T002-SET-0556-01, TR-CARRIED-BN-SRC-785 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/ordinals/ordtype.tex#L70)

## OLP-b2b4e0f76e8

**Reported** · wording

content/set-theory/replacement/absinf.tex · line 80

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
its own is not strong enough to define the stages, so it is not clear
~~~~

**Correction or proposal**

~~~~text
Clarify that Z does not prove the existence of a stage for every ordinal.
~~~~

**Evidence**

~~~~text
States Z cannot define the stages rather than distinguishing the definable stage relation from Z's inability to prove the existence of a stage for every ordinal.
~~~~

**Scope**  
Review-time pull request reference yes (#479 L80)

**Attribution**  
tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1139 · GEMINI-TR-EF-020 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/replacement/absinf.tex#L80)

## OLP-1cade74baff

**Reported** · mathematics

content/set-theory/replacement/finiteaxiomatizability.tex · line 15

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Now, let $\psi(X)$ abbreviate: \[ \theta^X \land X\text{ is transitive} \land (\forall Y \in X)(Y\text{ is transitive}\lif \lnot \theta^{Y}) \] roughly this says: $X$ is a transitive model of $\theta$, and $\in$-minimal in this regard. Now, recalling that $\Th{T} \Proves \exists \beta\ \theta^{V_\beta}$, by basic facts about ranks within $\ZF$ and hence within $\Th{T}$, we have: \begin{equation} \Th{T} \Proves \exists M \psi(M). \tag{*}\label{Mpsi} \end{equation} Using the first conjunct of $\psi(X)$, whenever $\Th{T} \Proves \sigma$, we have that $\Th{T} \Proves \forall X(\psi(X) \lif \sigma^X)$.
~~~~

**Correction or proposal**

~~~~text
Require $X \neq \emptyset$ in $\psi(X)$ and $Y \neq \emptyset$ in the inner minimality quantifier $(\forall Y \in X)(Y \neq \emptyset \land Y\text{ is transitive} \lif \lnot \theta^Y)$ (and ensure the reflected stage $V_\beta$ is nonempty, e.g. $\beta > 0$).
~~~~

**Evidence**

~~~~text
In the proof of Theorem zfnotfinitely, $\psi(X)$ omits $X \neq \emptyset$ (and $Y \neq \emptyset$ in the minimality clause), so the relativization soundness step $\Th{T} \Proves \forall X(\psi(X) \lif \sigma^X)$ fails at $X = \emptyset$ whenever $\theta$ is vacuously true on $\emptyset$ (and L9 also tacitly assumes $\ZF$ is consistent). (If $\theta_0$ axiomatizes $\Th{T} \Proves \ZF$, let $\theta \equiv \forall v\, \theta_0$ (FOL-equivalent to $\theta_0$ over nonempty domains). Then $\theta^\emptyset \equiv (\forall v \in \emptyset)\theta_0^\emptyset$ is vacuously true and $\emptyset$ is transitive, so $\psi(\emptyset)$ holds, yet $\Th{T} \Proves \exists x(x=x)$ while $(\exists x(x=x))^\emptyset$ is false, refuting L24; moreover requiring only $X \neq \emptyset$ without $Y \neq \emptyset$ falsifies $\exists M\psi(M)$ because $\emptyset \in M$ for every nonempty transitive $M$.)
~~~~

**Scope**  
Review-time pull request reference yes (#479 L14)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1141 · BN-SRC-798, TR-CARRIED-BN-SRC-798 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/replacement/finiteaxiomatizability.tex#L15)

## OLP-cec0ed061d2

**Reported** · notation

content/set-theory/replacement/finiteaxiomatizability.tex · line 30

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\Th{T} &\Proves \exists M(\psi(M) \land (\exists N \in M)((N\text{ is transitive})^N \land (\theta^N)^M))
~~~~

**Correction or proposal**

~~~~text
Change $(N\text{ is transitive})^N$ to $(N\text{ is transitive})^M$ on L30.
~~~~

**Evidence**

~~~~text
Line 30 writes the relativized transitivity conjunct as $(N\text{ is transitive})^N$ instead of $(N\text{ is transitive})^M$. (Line 28 has $(\exists N\psi(N))^M$, which relativizes every conjunct of $\psi(N)$ to $M$, producing $(N\text{ is transitive})^M$. By contrast $(N\text{ is transitive})^N$ means $(\forall x \in N)(\forall y \in N)(y \in x \lif y \in N)$, a tautology holding even for non-transitive $N = \{\{0\}\}$, so L32 cannot follow from it. Upstream L30 at a699128f still has $^N$.)
~~~~

**Scope**  
Review-time pull request reference yes (#479 L30)

**Attribution**  
bn, es, ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1142 · BN-SRC-800, EFR-277, FR-B-176, F9-EN-T002-SET-0573-01, TR-CARRIED-BN-SRC-800 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/replacement/finiteaxiomatizability.tex#L30)

## OLP-a20d721fe63

**Reported** · mathematics

content/set-theory/replacement/finiteaxiomatizability.tex · line 43

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Defining $\psi$ from $\theta$ as in \olref{zfnotfinitely}, we can show that $\Th{T} \Proves \exists M \psi(M)$. As in \olref{zfnotfinitely}, we can establish the schema that, whenever $\Th{T} \Proves \sigma$, we have that $\Th{T} \Proves \forall X(\psi(X) \lif \sigma^X)$. We then finish our proof, exactly as in \olref{zfnotfinitely}. However, establishing the schema involves a little more work than in \olref{zfnotfinitely}. After all, the Separation-instances are in $\Th{T}$, but they are not conjuncts of $\theta$. However, we can overcome this obstacle by proving that $\Th{T} \Proves \forall X(X\text{ is transitive} \lif \sigma^X)$, for every Separation-instance $\sigma$.
~~~~

**Correction or proposal**

~~~~text
Define $\psi_*(X)$ using 'nonempty, transitive, and subset-closed (potent)' in both clauses, verify $\Z \Proves \forall X(X\text{ transitive and potent} \lif \sigma^X)$ for every Separation instance $\sigma$, and use potency of $M$ to lift potency of $N \in M$ from $M$ to $V$.
~~~~

**Evidence**

~~~~text
Because transitivity alone does not yield relativized Separation (BN-SRC-446), the proof of Proposition finiteextensionofZ must redefine $\psi$ to require nonempty, transitive, potent (subset-closed) sets in both outer and minimality clauses, and verify that potency lifts from $N \in M$ to $V$ when $M$ is potent. (Stages $V_\beta$ ($\beta > 0$) are nonempty, transitive, and potent; for transitive potent $X$ and $A \in X$, $B = \Setabs{x \in A}{\phi^X(x)} \subseteq A \in X$ implies $B \in X$; and if $M$ is potent, $N \in M$ is potent inside $M$, $y \in N$, and $x \subseteq y$, then $y \in M \Rightarrow x \in M \Rightarrow x \in N$. Upstream L43-50 still lacks potency.)
~~~~

**Scope**  
Review-time pull request reference yes (#479 L43)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1143 · BN-SRC-799, EFR-278, TR-CARRIED-BN-SRC-799 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/replacement/finiteaxiomatizability.tex#L43)

## OLP-1805c0a86d9

**Reported** · mathematics

content/set-theory/replacement/finiteaxiomatizability.tex · line 46

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
However, we can overcome this obstacle by proving that $\Th{T} \Proves \forall X(X\text{ is transitive} \lif \sigma^X)$, for every Separation-instance $\sigma$. We leave this to the reader. \end{proof} \begin{prob} Show that, for every Separation-instance $\sigma$, we have: $\Z \Proves \forall X(X\text{ is transitive} \lif \sigma^X)$.
~~~~

**Correction or proposal**

~~~~text
Strengthen the condition on $X$ (and on $Y$ in $\psi$) from 'transitive' to 'nonempty, transitive, and potent / supertransitive (closed under subsets)' in both the proof and the exercise.
~~~~

**Evidence**

~~~~text
Both Proposition finiteextensionofZ's proof (L47) and Problem 1 (L50) falsely assert that every Separation instance $\sigma$ holds relativized to every transitive set $X$. (Counterexample: $X = \omega$ (or $X = 3 = \{0,1,2\}$) is transitive and $A = 2 = \{0,1\} \in X$, yet for $\phi(x) \equiv (x = 1)$ the separated subset $\{x \in A : x = 1\} = \{1\} = \{\{\emptyset\}\} \notin X$, so $\sigma^X$ is false and $\Z$ actually refutes $\forall X(X\text{ is transitive} \lif \sigma^X)$.)
~~~~

**Scope**  
Review-time pull request reference yes (#479 L47)

**Attribution**  
bn, ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1144 · BN-SRC-446, F9-EN-T002-SET-0573-02, TR-CARRIED-BN-SRC-446 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/replacement/finiteaxiomatizability.tex#L46)

## OLP-114494118e7

**Reported** · mathematics

content/set-theory/replacement/finiteaxiomatizability.tex · line 50

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Show that, for every Separation-instance $\sigma$, we have: $\Z \Proves \forall X(X\text{ is transitive} \lif \sigma^X)$. (We used this schema in \olref[sth][replacement][finiteaxiomatizability]{finiteextensionofZ}.)
~~~~

**Correction or proposal**

~~~~text
Require $X$ to be transitive and potent (closed under subsets) in $\psi$, the proof of \olref{finiteextensionofZ}, and the exercise.
~~~~

**Evidence**

~~~~text
Claims Separation holds in every transitive set $X$ (in the proof of \olref{finiteextensionofZ} on lines 43 and 47 as well as this exercise), omitting potency (closure under subsets). (The ordinal $3 = \{0, 1, 2\}$ is transitive and contains $2$, yet lacks the subset $\{1\} = \Setabs{x \in 2}{x \neq 0}$.)
~~~~

**Scope**  
Review-time pull request reference yes (#479 L50)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1145 · FR-B-177, TR-CARRIED-FR-B-177 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/replacement/finiteaxiomatizability.tex#L50)

## OLP-5897833a534

**Reported** · mathematics

content/set-theory/replacement/finiteaxiomatizability.tex · line 9

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
$\ZF$ is not finitely axiomatizable. More generally: if $\Th{T}$ is finite and $\Th{T} \Proves \ZF$, then $\Th{T}$ is inconsistent.
~~~~

**Correction or proposal**

~~~~text
Qualify the first sentence as 'If $\ZF$ is consistent, then $\ZF$ is not finitely axiomatizable.'
~~~~

**Evidence**

~~~~text
States unconditionally that $\ZF$ is not finitely axiomatizable without assuming $\ZF$ is consistent. (If $\ZF$ were inconsistent, it would be finitely axiomatizable by a single contradiction.)
~~~~

**Scope**  
Review-time pull request reference yes (#479 L9)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1140 · ES-FORM-16-09, TR-CARRIED-ES-FORM-16-09 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/replacement/finiteaxiomatizability.tex#L9)

## OLP-1f9b28d56ae

**Reported** · notation

content/set-theory/replacement/ref.tex · line 14

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\forall \alpha \exists \beta > \alpha (\forall x_1 \ldots, x_n \in
~~~~

**Correction or proposal**

~~~~text
Insert the missing comma: \forall x_1, \ldots, x_n \in.
~~~~

**Evidence**

~~~~text
Missing comma after x_1 in the quantifier prefix \forall x_1 \ldots, x_n \in V_\beta of the Reflection Schema theorem statement (compare \phi(x_1, \ldots, x_n) on the next line).
~~~~

**Scope**  
No pull request matched in the review.

**Attribution**  
tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1146 · GEMINI-TR-EF-012 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/replacement/ref.tex#L14)

## OLP-d314bfcd84f

**Reported** · mathematics

content/set-theory/replacement/refproofs.tex · line 120

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Let $\phi$ be the formula $(z = 0 \land \psi) \lor (z = 1 \land \chi)$. Here we use an abbreviation; we should spell out ``$z = 0$'' as ``$\forall t\, t \notin z$'' and ``$z =1$'' as ``$\forall s(s \in z \liff \forall t\, t \notin s)$''. But since $0, 1 \in S$ and $S$ is transitive, these formulas are \emph{absolute} for $S$; that is, they will apply to the same object whether we restrict their quantifiers to $S$.\footnote{More formally, letting $\xi$ be either of these formulas, $\xi(z) \liff \xi^S(z)$.} By Weak-Reflection, we have some appropriate $S$ such that: \begin{align*} (\forall z, \overline{x} \in S)(&\phi \liff \phi^S)\\ \text{i.e. }(\forall z, \overline{x} \in S)(&((z = 0 \land \psi) \lor (z = 1 \land \chi)) \liff {}\\ &\phantom{(}((z = 0 \land \psi) \lor (z = 1 \land \chi))^S)\\ \text{i.e. }(\forall z, \overline{x} \in S)(&((z = 0 \land \psi) \lor (z = 1 \land \chi))\liff {}\\ &\phantom{(}((z = 0 \land \psi^S) \lor (z = 1 \land \chi^S)))\\ \text{i.e. }(\forall \overline{x} \in S)(&(\psi \liff \psi^S) \land (\chi \liff \chi^S)) \end{align*}
~~~~

**Correction or proposal**

~~~~text
Require $z$ (and auxiliary bound variables $s, t$) to be fresh variables not occurring in $\psi$ or $\chi$.
~~~~

**Evidence**

~~~~text
In Lemma lem:reflect, the tag variable $z$ (and bound variables $s, t$ used to expand $z=0$ and $z=1$) is never required to be fresh (not occurring free or bound in $\psi$ or $\chi$); if $z$ occurs free in $\psi$, the deduction of L138 fails. (In fact, Theorem thm:replacement on L154 immediately invokes lem:reflect with $\psi \equiv (\phi(x, z) \land A = A)$, where $z$ is free! More directly, for $\psi(z) \equiv \exists y(y = \Pow{z})$ and $\chi \equiv (0=0)$, $\phi \equiv (z=0 \land \psi(z)) \lor (z=1 \land 0=0)$ only tests $\psi$ at $z=0$, so $S = \{0,1,2\}$ reflects $\phi$ for all $z \in S$ even though $\psi(2)$ holds while $\psi^S(2)$ fails.)
~~~~

**Scope**  
Review-time pull request reference other lines (#479)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1150 · BN-SRC-797, TR-CARRIED-BN-SRC-797 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/replacement/refproofs.tex#L120)

## OLP-0d67f626fea

**Reported** · notation

content/set-theory/replacement/refproofs.tex · line 24

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\[ \exists x\phi_i(\overline{a}_i, x) \rightarrow (\exists x \in V) \phi_i(\overline{a}_i, x) \] It is easy to confirm that $\mu(\overline{a}_1, \ldots, \overline{a}_k)$ exists for all $\overline{a}_1, \ldots, \overline{a}_k$. Now, using Replacement and our recursion theorem, define: \begin{align*} S_0 & = V_{\alpha+1}\\ S_{n+1} & = S_n \cup \bigcup \Setabs{\mu(\overline{a}_1, \ldots, \overline{a}_k)} {\overline{a}_1, \ldots, \overline{a}_k \in S_n} \\ S &= \bigcup_{m < \omega} S_n. \end{align*}
~~~~

**Correction or proposal**

~~~~text
Keep L34 balanced and change $S_n$ to $S_m$ in $S = \bigcup_{m < \omega} S_m$ on L42.
~~~~

**Evidence**

~~~~text
ERRATA_APPLIED record flagging both the extra parenthesis on L34 and the mismatched union index $S = \bigcup_{m < \omega} S_n$ on L42. (While L34's stray parenthesis was fixed in commit de2ec5c, upstream refproofs.tex at a699128f (L42) still has $S &= \bigcup_{m < \omega} S_n.$ with unbound $n$.)
~~~~

**Scope**  
Review-time pull request reference yes (#479 L42)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1147 · EFR-282, TR-CARRIED-EFR-282 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/replacement/refproofs.tex#L24)

## OLP-1bab849e378

**Reported** · notation

content/set-theory/replacement/refproofs.tex · line 42

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
S &= \bigcup_{m < \omega} S_n.
~~~~

**Correction or proposal**

~~~~text
Change $S = \bigcup_{m < \omega} S_n$ to $S = \bigcup_{m < \omega} S_m$ (or $\bigcup_{n < \omega} S_n$).
~~~~

**Evidence**

~~~~text
In the recursive definition of $S$ in Lemma lemreflection, the union binds index $m < \omega$ while its body refers to the unbound index $S_n$. (Upstream refproofs.tex at a699128f (L42) literally writes $S &= \bigcup_{m < \omega} S_n.$ where $n$ is unbound while $m$ is bound.)
~~~~

**Scope**  
Review-time pull request reference yes (#479 L42)

**Attribution**  
bn, es, ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1148 · BN-SRC-443, FR-B-179, F9-EN-T002-SET-0572-01, TR-CARRIED-BN-SRC-443 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/replacement/refproofs.tex#L42)

## OLP-73790441883

**Reported** · mathematics

content/set-theory/replacement/refproofs.tex · line 99

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
So instead we will offer an apparently weaker formulation of Replacement, as follows: \begin{defish} \emph{Weak-Reflection.}
~~~~

**Correction or proposal**

~~~~text
Change 'Replacement' to 'Reflection' on L100.
~~~~

**Evidence**

~~~~text
Calls the immediately following principle ('Weak-Reflection') 'an apparently weaker formulation of Replacement' instead of 'an apparently weaker formulation of Reflection'. (L96-99 explain why we cannot state Reflection using $V_\alpha$ in $\Z$, L103 defines Weak-Reflection, and L109 says 'To use this to prove Replacement'; L100 at a699128f still mistakenly says 'Replacement'.)
~~~~

**Scope**  
Review-time pull request reference yes (#479 L98)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1149 · BN-SRC-444, EFR-280, FR-B-178, TR-CARRIED-BN-SRC-444 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/replacement/refproofs.tex#L99)

## OLP-fe5e1764c3d

**Reported** · notation

content/set-theory/spine/foundation.tex · line 74

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
By Foundation, there is some $B \in D \subseteq A$ such that $D \cap B = \emptyset$. If $x \in B$ then $x \in A$, since $A$ is transitive, and since $x \notin D$, it follows that $\exists \delta\ x \subseteq V_\delta$. So now let \[ \beta = \supstrict\Setabs{\delta}{(\exists x \in b)(x \subseteq V_\delta \land (\forall \gamma < \delta)x \nsubseteq V_\gamma)}. \]
~~~~

**Correction or proposal**

~~~~text
Replace $(\exists x \in b)$ with $(\exists x \in B)$ on L82.
~~~~

**Evidence**

~~~~text
Uses unbound lowercase $b$ instead of the Foundation-selected set uppercase $B$ in the definition of $\beta$. (L77-80 introduce uppercase $B \in D$ and reason about $x \in B$; lowercase $b$ is unbound in this proof (last used in the previous proof on L55). Upstream L82 at a699128f still writes $(\exists x \in b)$.)
~~~~

**Scope**  
Review-time pull request reference yes (#479 L82)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1151 · BN-SRC-440, TR-CARRIED-BN-SRC-440 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/spine/foundation.tex#L74)

## OLP-ed9a07dd8dd

**Reported** · notation

content/set-theory/spine/foundation.tex · line 82

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\beta = \supstrict\Setabs{\delta}{(\exists x \in b)(x \subseteq V_\delta \land (\forall \gamma < \delta)x \nsubseteq V_\gamma)}.
~~~~

**Correction or proposal**

~~~~text
Change $b$ to $B$ in $(\exists x \in B)$ on L82.
~~~~

**Evidence**

~~~~text
ERRATA_APPLIED record for the same unbound lowercase $b$ instead of $B$ on L82. (Checked upstream foundation.tex at a699128f (L82): still writes $(\exists x \in b)$.)
~~~~

**Scope**  
Review-time pull request reference yes (#479 L82)

**Attribution**  
bn, es, ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1152 · EFR-283, FR-B-180, F9-EN-T002-SET-0562-01, TR-CARRIED-EFR-283 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/spine/foundation.tex#L82)

## OLP-2da66ce38c8

**Reported** · mathematics

content/set-theory/spine/rank.tex · line 35

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Conversely, if $x \in V_\alpha$ then $x \subseteq V_\alpha$, so $\setrank{x} \leq \alpha$; now a simple transfinite induction shows that $x \notin V_\alpha$.
~~~~

**Correction or proposal**

~~~~text
Replace $x \notin V_\alpha$ with $\setrank{x} \in \alpha$ (or $\setrank{x} \neq \alpha$).
~~~~

**Evidence**

~~~~text
The converse proof of V_\alpha = {x : rank(x) \in \alpha} assumes x \in V_\alpha and then concludes x \notin V_\alpha, contradicting its own hypothesis instead of establishing strict rank inequality rank(x) \in \alpha (i.e. rank(x) \neq \alpha). (Assuming $x \in V_\alpha$ and concluding $x \notin V_\alpha$ is an outright contradiction; for $\alpha=1$ and $x=\emptyset \in V_1$, we have $\setrank{\emptyset}=0 \in 1$, not $\emptyset \notin V_1$.)
~~~~

**Scope**  
Review-time pull request reference yes (#479 L35)

**Attribution**  
bn, es, ta, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1153 · BN-SRC-441, EFR-285, FR-B-182, F9-EN-T002-SET-0564-01 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/spine/rank.tex#L35)

## OLP-2bbec776b30

**Reported** · mathematics

content/set-theory/spine/recursion.tex · line 102

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\xi(x) = \begin{cases} A &\text{if $x$ is not a function whose}\\ &\hspace{1em}\text{domain is an ordinal; otherwise:}\\ \tau(x(\alpha)) & \text{if $\dom{x} = \ordsucc{\alpha}$}\\ \theta(\ran{x}) & \text{if $\dom{x}$ is a limit ordinal} \end{cases}
~~~~

**Correction or proposal**

~~~~text
Change the first case condition to cover $x = \emptyset$ (e.g. 'if $x$ is not a function whose domain is a non-zero ordinal' or add 'or $x = \emptyset$').
~~~~

**Evidence**

~~~~text
The first branch of \xi(x) sends x to A only if x is not a function whose domain is an ordinal, leaving x = \emptyset (the empty function, whose domain is the ordinal 0 = \emptyset, neither successor nor limit) uncovered even though line 120 asserts \sigma(\emptyset) = \xi(\emptyset) = A. ($x = \emptyset$ IS a function with $\dom{\emptyset} = \emptyset$ (an ordinal), which is neither a successor ordinal nor a limit ordinal, so none of the three displayed cases matches $x = \emptyset$, breaking $\xi(\emptyset) = A$ on line 120.)
~~~~

**Scope**  
Review-time pull request reference yes (#479 L107)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1154 · BN-SRC-439, EFR-286, FR-B-183, TR-CARRIED-BN-SRC-439 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/spine/recursion.tex#L102)

## OLP-b07b77b11ce

**Reported** · mathematics

content/set-theory/spine/recursion.tex · line 107

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
A &\text{if $x$ is not a function whose}\\ &\hspace{1em}\text{domain is an ordinal; otherwise:}
~~~~

**Correction or proposal**

~~~~text
A &\text{if $x=\emptyset$ or $x$ is not a function whose}\\ &\hspace{1em}\text{domain is an ordinal; otherwise:}
~~~~

**Evidence**

~~~~text
The auxiliary case definition does not assign a value to the empty function, although the desired recursion needs that input to produce the initial value.
~~~~

**Scope**  
Review-time pull request reference yes (#479 L107)

**Attribution**  
ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1155 · F9-EN-T002-SET-0560-01, TR-CARRIED-F9-EN-T002-SET-0560-01 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/spine/recursion.tex#L107)

## OLP-d9adccec71f

**Reported** · mathematics

content/set-theory/story/predicativity.tex · line 10

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Spelled out more fully, $R$ would be the set which contains all and only those sets which are not non-self-membered.
~~~~

**Correction or proposal**

~~~~text
Replace 'which are not non-self-membered' with 'which are non-self-membered' (or 'which are not self-membered').
~~~~

**Evidence**

~~~~text
The double negation 'not non-self-membered' reverses the membership condition $x \notin x$ of Russell's set $R$ into self-membership ($x \in x$). (Line 9 defines $R = \Setabs{x}{x \notin x}$, whereas 'not non-self-membered' means $\neg(x \notin x)$, i.e. $x \in x$, directly contradicting line 9.)
~~~~

**Scope**  
Review-time pull request reference yes (#479 L11)

**Attribution**  
bn, es, ta, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1156 · BN-SRC-430, EFR-287, FR-B-184, F9-EN-T002-SET-0533-01 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/story/predicativity.tex#L10)

## OLP-57db97f3672

**Reported** · mathematics

content/set-theory/story/predicativity.tex · line 39

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If we follow them in rejecting the \emph{vicious-circle principle}, then we might attempt to replace the disastrous Na\"{i}ve Comprehension Scheme (of \olref[sth][story][rus]{sec}) with something like this:
~~~~

**Correction or proposal**

~~~~text
Replace 'rejecting' with 'accepting' (or 'adopting').
~~~~

**Evidence**

~~~~text
Says 'rejecting the vicious-circle principle' when Whitehead, Russell, Poincare, and Weyl accepted the vicious-circle principle (and rejected impredicative definitions) to motivate Predicative Comprehension. (Lines 29-36 quote Whitehead and Russell endorsing the vicious-circle principle to avoid paradoxes; following them to adopt Predicative Comprehension requires accepting, not rejecting, that principle.)
~~~~

**Scope**  
Review-time pull request reference yes (#479 L39)

**Attribution**  
bn, es, ta, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1157 · BN-SRC-431, EFR-288, FR-B-185, F9-EN-T002-SET-0533-02 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/story/predicativity.tex#L39)

## OLP-d6a729f94d9

**Reported** · mathematics

content/set-theory/z/arbintersections.tex · line 54

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
We began the proof of \olref[sfr][infinite][dedekind]{closureproperties} by noting that $o \in \ran{f}\cup\{o\}$ and that $\ran{f} \cup \{o\}$ is $f$-closed.
~~~~

**Correction or proposal**

~~~~text
Specify that $f \colon A \to A$ and $o \in A$ (both here and in closureproperties) so that $f(x)$ is defined for every $x \in \ran{f} \cup \{o\}$.
~~~~

**Evidence**

~~~~text
Asserts that \ran{f} \cup \{o\} is f-closed without stating the endomap hypothesis f : A -> A and o \in A (or \ran{f} \cup \{o\} \subseteq \dom{f}), which is also omitted in the cited Lemma closureproperties (where A is unbound in 'For any function f and any o \in A'). (For $f = \{\tuple{0,1}\}$ ($\dom{f}=\{0\}, \ran{f}=\{1\}$) and $o = 0$, we have $1 \in \ran{f} \cup \{o\} = \{0,1\}$ but $f(1)$ is undefined, so $(\forall x \in \ran{f}\cup\{o\}) f(x) \in \ran{f}\cup\{o\}$ fails.)
~~~~

**Scope**  
Review-time pull request reference other lines (#479)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1158 · BN-SRC-782 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/z/arbintersections.tex#L54)

## OLP-d4882903684

**Reported** · mathematics

content/set-theory/z/infinity-again.tex · line 47

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
It is easy to see that the set $I$ given to us by the Axiom of Infinity is Dedekind infinite. Its distinguished element is $\emptyset$, and the injection on $I$ is given by $s(x) = x\cup \{x\}$.
~~~~

**Correction or proposal**

~~~~text
Restrict $s$ to the minimal inductive subset $\omega = \closureofunder{s}{\emptyset}$ (where transitivity and $n \notin n$ are proved by induction without Foundation, establishing injectivity of $s\upharpoonright\omega$), and extend by the identity on $I \setminus \omega$ if an injection on all of $I$ is needed.
~~~~

**Evidence**

~~~~text
Claims in Z^- (without Foundation) that for any inductive set I given by the Axiom of Infinity, $s(x) = x \cup \{x\}$ is an injection on all of I. (In Z^- (without Foundation), take a 2-cycle $x = \{y\}, y = \{x\}$ with $x \neq y$ and close $\omega \cup \{x, y\}$ under $z \mapsto z \cup \{z\}$ to form $I$; then $I$ satisfies Infinity, yet $s(x) = \{x, y\} = s(y)$ with $x \neq y$, so $s$ is not injective on $I$.)
~~~~

**Scope**  
No pull request matched in the review.

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1159 · BN-SRC-781, ES-RES-028 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/z/infinity-again.tex#L47)

## OLP-2d20773ea10

**Reported** · mathematics

content/set-theory/z/pairs.tex · line 61

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
%\begin{proof} By two applications of Pairs, $\{\{a_1, a_2\}, \{a_1,
~~~~

**Correction or proposal**

~~~~text
Change 'two applications of Pairs' to 'three applications of Pairs'.
~~~~

**Evidence**

~~~~text
Commented proof counts 'two applications of Pairs' instead of three (two inner pairs plus their outer pair).
~~~~

**Scope**  
Review-time pull request reference yes (#479 L61)

**Attribution**  
tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1160 · GEMINI-TR-EF-021 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/z/pairs.tex#L61)

## OLP-e6f40c1a409

**Reported** · notation

content/set-theory/z/separation.tex · line 27

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
In keeping with the convention noted at the start of \olref[sth][][]{part}, the formulas~$\phi$ in the Separation axioms may have parameters.
~~~~

**Correction or proposal**

~~~~text
Drop the nonexistent back-reference to 'the convention noted at the start of \olref[sth][][]{part}' (or state the convention directly here, as the footnote already directs readers to sfr:infinite:induction).
~~~~

**Evidence**

~~~~text
Refers to a parameter convention 'noted at the start of \olref[sth][][]{part}', but no such convention appears anywhere at the start of the Set Theory part. (Searching all files in OpenLogic/content/set-theory/ confirms that z/separation.tex line 27 is the very first mention of parameters in Part sth; neither set-theory.tex nor story/* states any parameter convention.)
~~~~

**Scope**  
Review-time pull request reference yes (#479 L27)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1161 · BN-SRC-434, TR-CARRIED-BN-SRC-434 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/set-theory/z/separation.tex#L27)
