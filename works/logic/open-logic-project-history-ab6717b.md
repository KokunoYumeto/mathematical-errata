# Open Logic Project · History

Open Logic Project contributors

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

19 reported

## OLP-e560429bcc3

**Reported** · wording

content/history/biographies/emmy-noether.tex · line 60

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
During her time there she also lectured at Princeton, although she found the university to be unwelcoming to women \citep[81]{Dick1981}.
~~~~

**Correction or proposal**

~~~~text
Specify that she lectured at the Institute for Advanced Study in Princeton, distinct from Princeton University.
~~~~

**Evidence**

~~~~text
The prose implies Noether lectured at Princeton University ('lectured at Princeton, although she found the university to be unwelcoming'), conflating her lecturing institution (the Institute for Advanced Study in Princeton) with Princeton University. (From February 1934 Noether gave weekly lectures at the Institute for Advanced Study (then housed in Fine Hall, Princeton), an institution separate from Princeton University, which excluded women (Dick 1981, p. 81; Hermann Weyl's memorial address).)
~~~~

**Scope**  
No pull request matched in the review.

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 286 · BN-SRC-849 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/history/biographies/emmy-noether.tex#L60)

## OLP-b8af9e52df1

**Reported** · mathematics

content/history/set-theory/cantor-plane.tex · line 25

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Fix $a, b \in \unitline$. Write them in binary notation, so that we have infinite sequences of $0$s and $1$s, $a_1$, $a_2$, \dots, and $b_1$, $b_2$, \dots, such that:
~~~~

**Correction or proposal**

~~~~text
Fix a canonical binary expansion (e.g., no trailing $1$s for numbers $< 1$, and $0.111\ldots$ for $1$) so $f$ is well-defined and injective.
~~~~

**Evidence**

~~~~text
Omits fixing a unique binary expansion convention before defining $f(a,b)$ and asserting injectivity, leaving $1$ outside $0.a_1a_2\dots$ unless $1 = 0.111\ldots$. (Without choosing a unique binary representation for dyadic rationals, the interleaving map $f(a,b)$ is not well-defined.)
~~~~

**Scope**  
Review-time pull request reference yes (#470 L25)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 287 · ES-FORM-06-01, TR-CARRIED-ES-FORM-06-01 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/history/set-theory/cantor-plane.tex#L25)

## OLP-66cfa2d7aea

**Reported** · mathematics

content/history/set-theory/cantor-plane.tex · line 32

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Consider $0.\dot{1}\dot{0} = 0.1010101010\ldots$. We need that $f(a,b) = 0.\dot{1}\dot{0}$, where: \begin{align*} a&= 0.\dot{1}\dot{1} = 0.111111\ldots\\ b&= 0 \end{align*} But $a = 0.\dot{1}\dot{1} = 1$. So, when we say ``write $a$ and $b$ in binary notation'', we have to choose \emph{which} notation to use; and, since $f$ is to be a \emph{function}, we can use only \emph{one} of the two possible notations. But if, for example, we use the simple notation, and write $a$ as ``$1.000\ldots$'', then we have no pair $\tuple{a, b}$ such that $f(a, b) = 0.\dot{1}\dot{0}$.
~~~~

**Correction or proposal**

~~~~text
Specify a canonical binary convention on [0,1] (no trailing 1s for x<1, 0.111... for 1), verify injectivity under that convention, and use a genuine non-surjectivity witness such as 0.00101010... (which would require a = 0.0111... = 1/2, excluded by the convention).
~~~~

**Evidence**

~~~~text
The proof never specifies a canonical binary representation for [0,1] (nor justifies injectivity despite dual binary expansions), and writing 1 as '1.000...' does not fit the interleaving formula 0.a_1a_2...; under the valid canonical convention (terminating for x<1, 0.111... for 1), 0.101010... IS in the image as f(1,0), so it fails as a non-surjectivity witness. (Every input to f(a,b) = 0.a_1b_1a_2b_2... must have form 0.a_1a_2..., so 1 can only be represented as 0.111... (not 1.000...); then f(1,0) = 0.101010... IS hit, whereas 0.00101010... has unique binary expansion and uninterleaves to (0.0111..., 0) which is forbidden when 1/2 is written 0.1000....)
~~~~

**Scope**  
Review-time pull request reference yes (#470 L34)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 288 · BN-SRC-489, TR-CARRIED-BN-SRC-489 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/history/set-theory/cantor-plane.tex#L32)

## OLP-cbd14215c39

**Reported** · mathematics

content/history/set-theory/cantor-plane.tex · line 49

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
But if, for example, we use the simple notation, and write $a$ as ``$1.000\ldots$'', then we have no pair $\tuple{a, b}$ such that $f(a, b) = 0.\dot{1}\dot{0}$.
~~~~

**Correction or proposal**

~~~~text
Use an interior dyadic rational such as $a = 0.0\dot{1}\dot{1} = \nicefrac{1}{2}$ (written $0.1000\ldots$) with target $0.00\dot{1}\dot{0}$, and change "decimal" to "binary".
~~~~

**Evidence**

~~~~text
Writes $a = 1$ as $1.000\ldots$, which does not fit the $0.a_1a_2\dots$ form required by $f$ (and later refers to binary expansions as recurring decimal expansions). (The interleaving formula assumes $a = 0.a_1a_2\dots$, so $1.000\ldots$ is not a valid input to it.)
~~~~

**Scope**  
Review-time pull request reference yes (#470 L48)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 289 · ES-FORM-06-02, TR-CARRIED-ES-FORM-06-02 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/history/set-theory/cantor-plane.tex#L49)

## OLP-5ef74829687

**Reported** · wording

content/history/set-theory/cantor-plane.tex · line 53

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Dedekind pointed out that, given the possibility of certain recurring decimal expansions, Cantor's function $f$ is !!a{injection} but \emph{not} !!a{surjection}.
~~~~

**Correction or proposal**

~~~~text
Replace 'recurring decimal expansions' with 'recurring binary expansions'.
~~~~

**Evidence**

~~~~text
The summary calls the expansions 'recurring decimal expansions' even though the entire construction and counterexample use binary expansions. (Lines 25-51 work exclusively in base 2 (0s and 1s, where 0.111... = 1); in base 10, 0.111... = 1/9 != 1.)
~~~~

**Scope**  
Review-time pull request reference yes (#470 L52)

**Attribution**  
bn, ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 290 · BN-SRC-490, F9-EN-TA-STRUCT-CANTOR-01, TR-CARRIED-BN-SRC-490 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/history/set-theory/cantor-plane.tex#L53)

## OLP-866ff4ecd36

**Reported** · mathematics

content/history/set-theory/hilbert-curve.tex · line 104

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
That is: every point in $\unitsquare$ is $0$ distance from~$h$. In other words, every point of $\unitsquare$ lies \emph{on} the curve.
~~~~

**Correction or proposal**

~~~~text
Parameterize $h_n$, establish uniform convergence to continuous $h$, and invoke compactness or nested closed cells to conclude surjectivity.
~~~~

**Evidence**

~~~~text
Infers that every point of $\unitsquare$ lies on the curve $h$ solely from being at distance $0$ from $h$ (without parameterizing $h_n$ or proving convergence). (Having distance $0$ from the image of $h$ proves density in $\unitsquare$, not surjectivity, unless the image is shown to be closed.)
~~~~

**Scope**  
Review-time pull request reference yes (#470 L103)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 294 · ES-FORM-06-03, TR-CARRIED-ES-FORM-06-03 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/history/set-theory/hilbert-curve.tex#L104)

## OLP-6f0d460a536

**Reported** · mathematics

content/history/set-theory/hilbert-curve.tex · line 122

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
vernacular, we want to establish the following: \emph{If you specify a point $p$ in $\unitsquare$, together with any desired level of precision $\epsilon$, we can find an open section of $\unitline$ such that, given any $x$ in that open section, $h(x)$ is within $\epsilon$ of $p$.}
~~~~

**Correction or proposal**

~~~~text
Continuity of the specific map \(h:[0,1]\to[0,1]^2\) means \((\forall t_0\in[0,1])(\forall\epsilon>0)(\exists\delta>0)(\forall t\in[0,1])\bigl(|t-t_0|<\delta\;\Longrightarrow\;\|h(t)-h(t_0)\|<\epsilon\bigr)\). The input neighbourhood is centered at that same \(t_0\), and the output ball is centered at \(h(t_0)\). For the compatible center polylines, the shared proof supplies the explicit choices of \(N\) and \(\delta\) and verifies this formula at every \(t_0\), including the endpoints.
~~~~

**Evidence**

~~~~text
the stated output-point neighbourhood goal omits the prescribed input center
~~~~

**Scope**  
Review-time pull request reference yes (#470 L122)

**Attribution**  
ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 295 · F9-EN-T002-HIS-0639-03, TR-CARRIED-F9-EN-T002-HIS-0639-03 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/history/set-theory/hilbert-curve.tex#L122)

## OLP-806c80f3a91

**Reported** · mathematics

content/history/set-theory/hilbert-curve.tex · line 123

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\emph{If you specify a point $p$ in $\unitsquare$, together with any desired level of precision $\epsilon$, we can find an open section of $\unitline$ such that, given any $x$ in that open section, $h(x)$ is within $\epsilon$ of $p$.} So: assume that you have specified $p$ and $\epsilon$. This is, in effect, to draw a circle with centre $p$ and radius $\epsilon$ on $\unitsquare$. (The circle might spill off the edge of $\unitsquare$, but that doesn't matter.) Now, recall that, when describing the function $h_n$, we drew a $2^n \times 2^n$ grid upon $\unitsquare$. It is obvious that, no matter how small $\epsilon$ is, there is some $n$ such that some individual grid-location of the $2^n \times 2^n$ grid on $\unitsquare$ lies wholly within the circle with centre $p$ and radius $\epsilon$. So, take that $n$, and let $I$ be the largest open part of $\unitline$ which $h_n$ maps wholly into the relevant grid location. (It is clear that $(a,b)$ exists, since we already noted that $h_n$ passes through every grid-location in the $2^n\times 2^n$ grid.) It now suffices to show to show that, whenever $x \in I$ the point $h(x)$ lies in that same grid-location.
~~~~

**Correction or proposal**

~~~~text
Fix an arbitrary domain point x \in \unitline and \epsilon > 0, find a neighborhood I containing x using uniform convergence of continuous h_n (via an \epsilon/3 argument), fix $(a,b)$ -> $I$, and fix 'to show to show'.
~~~~

**Evidence**

~~~~text
The stated condition quantifies over a codomain point p and asks only for some open interval I in \unitline mapped into B_\epsilon(p), which does not establish continuity at each domain point x; the proof also references an undefined interval $(a,b)$ instead of $I$ and contains the typo 'to show to show'. (A function constant on disjoint open intervals for a dense sequence {p_k} in \unitsquare and discontinuous elsewhere satisfies EN's p-centered condition yet is discontinuous; moreover $(a,b)$ is never introduced on line 138-140.)
~~~~

**Scope**  
Review-time pull request reference yes (#470 L122)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 296 · BN-SRC-493, ES-FORM-06-04, TR-CARRIED-BN-SRC-493 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/history/set-theory/hilbert-curve.tex#L123)

## OLP-d834eb15704

**Reported** · notation

content/history/set-theory/hilbert-curve.tex · line 139

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
(It is clear that $(a,b)$ exists, since we already noted that $h_n$ passes through every grid-location in the $2^n\times 2^n$ grid.)
~~~~

**Correction or proposal**

~~~~text
Replace $(a,b)$ with $I$ (and fix the adjacent "show to show" duplication).
~~~~

**Evidence**

~~~~text
Refers to an undefined open interval $(a,b)$ instead of the open section $I$ introduced in the preceding sentence. (Neither $a$ nor $b$ is defined in the section; the interval was named $I$ on the previous line.)
~~~~

**Scope**  
Review-time pull request reference yes (#470 L138)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 297 · ES-FORM-06-05, TR-CARRIED-ES-FORM-06-05 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/history/set-theory/hilbert-curve.tex#L139)

## OLP-b90eb93604a

**Reported** · mathematics

content/history/set-theory/hilbert-curve.tex · line 80

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
And now we see the general pattern for defining $h_{n+1}$ from $h_n$. At last we define the curve $h$ \emph{itself} by considering the point-by-point limit of these successive functions $h_1$, $h_2$, \dots\@ That is, for each $x \in \unitsquare$: \begin{align*} h(x) &= \lim_{n \rightarrow \infty} h_n(x) \end{align*}
~~~~

**Correction or proposal**

~~~~text
For every \(t\in[0,1]\), define \(h(t)=\lim_{n\to\infty}h_n(t)\). With the compatible timing specified in the shared corrective construction, this defines a continuous surjection \(h:[0,1]\to[0,1]^2\). The square-indexed alternative is explicitly \(\widetilde h(u,v)=\lim_n h_n(q(u,v))\), and its restriction along \(i\) returns exactly \(h\).
~~~~

**Evidence**

~~~~text
parameter membership does not name the declared input domain or a conversion map
~~~~

**Scope**  
Review-time pull request reference yes (#470 L83)

**Attribution**  
ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 291 · F9-EN-T002-HIS-0639-01, TR-CARRIED-F9-EN-T002-HIS-0639-01 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/history/set-theory/hilbert-curve.tex#L80)

## OLP-92226ca9c01

**Reported** · mathematics

content/history/set-theory/hilbert-curve.tex · line 85

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
That is, for each $x \in \unitsquare$: \begin{align*} h(x) &= \lim_{n \rightarrow \infty} h_n(x) \end{align*}
~~~~

**Correction or proposal**

~~~~text
Change $x \in \unitsquare$ to $x \in \unitline$.
~~~~

**Evidence**

~~~~text
The domain of h and h_n is written as the unit square \unitsquare instead of the unit interval \unitline. (Lines 22 and 119 define h as a map from \unitline to \unitsquare (\Real^2); the argument x of h(x) and h_n(x) lies in the domain \unitline, not the range \unitsquare.)
~~~~

**Scope**  
Review-time pull request reference yes (#470 L84)

**Attribution**  
bn, es, ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 292 · BN-SRC-491, EFR-116, FR-B-067, F9-EN-T002-HIS-0639-02, TR-CARRIED-BN-SRC-491 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/history/set-theory/hilbert-curve.tex#L85)

## OLP-3086f0c5d2a

**Reported** · mathematics

content/history/set-theory/hilbert-curve.tex · line 96

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
So the maximum distance of any point from $h$ is given by: \[ \lim_{n \rightarrow \infty} 2^{(\frac{1}{2}-n)} = 0. \] That is: every point in $\unitsquare$ is $0$ distance from~$h$. In other words, every point of $\unitsquare$ lies \emph{on} the curve.
~~~~

**Correction or proposal**

~~~~text
Note that uniform convergence of consistently parametrized h_n gives density of h(\unitline), and continuity on the compact interval \unitline makes h(\unitline) closed, hence equal to \unitsquare.
~~~~

**Evidence**

~~~~text
Concluding surjectivity directly from finite-stage grid proximity fails on two counts: pointwise convergence alone does not imply distance 0 to the limit image (uniform convergence is needed), and distance 0 only gives density, not membership on the curve (compactness/closedness of h(\unitline) via continuity is needed). (Counterexamples: (1) pointwise limit of dense-approaching curves can be a single point; (2) Q^2 \cap \unitsquare has distance 0 from every point of \unitsquare without containing every point of \unitsquare.)
~~~~

**Scope**  
Review-time pull request reference yes (#470 L96)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 293 · BN-SRC-492, TR-CARRIED-BN-SRC-492 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/history/set-theory/hilbert-curve.tex#L96)

## OLP-ed9273648d0

**Reported** · mathematics

content/history/set-theory/limits.tex · line 16

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Indeed, as $\beta$ gets arbitrarily close to $0$, the value of $f'(c)$ ``tends without limit'' to the gradient we want. So, instead of considering what happens \emph{at} $\beta = 0$, we need only consider the \emph{trend} of $f'(c)$ as $\beta$ approaches $0$.
~~~~

**Correction or proposal**

~~~~text
Replace both occurrences of $f'(c)$ (lines 18 and 20) with the difference quotient $\frac{f(c+\beta)-f(c)}{\beta}$.
~~~~

**Evidence**

~~~~text
Both sentences write the fixed derivative $f'(c)$ where the varying difference quotient $\frac{f(c+\beta)-f(c)}{\beta}$ is meant. ($f'(c)$ is a constant independent of \beta (the target gradient itself); it does not vary or trend as \beta \to 0—the difference quotient (f(c+\beta)-f(c))/\beta does.)
~~~~

**Scope**  
Review-time pull request reference yes (#470 L18)

**Attribution**  
bn, es, ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 298 · BN-SRC-487, ES-FORM-06-06, F9-EN-T002-HIS-0635-01, TR-CARRIED-BN-SRC-487 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/history/set-theory/limits.tex#L16)

## OLP-ef40960d05c

**Reported** · mathematics

content/history/set-theory/limits.tex · line 34

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
More precisely, we stipulate that $\lim_{x \rightarrow c} g(x) = \ell$ will mean: \[ (\forall\epsilon > 0)(\exists \delta > 0)\forall x \left(|x - c| < \delta \lif |g(x) - \ell| < \epsilon \right). \]
~~~~

**Correction or proposal**

~~~~text
Replace $|x - c| < \delta$ with $0 < |x - c| < \delta$ in both the formal definition and its prose gloss.
~~~~

**Evidence**

~~~~text
ERRATA_APPLIED entry EFR-118 consolidates BN-SRC-486 and BN-SRC-857 for the missing punctured-neighborhood condition 0 < |x - c| < \delta in both the formula and prose (action: already so in BN). (Consolidates BN-SRC-486 and BN-SRC-857: without excluding x = c, the derivative difference quotient limit on line 65 fails because (f(c+x)-f(c))/x is undefined at x = 0.)
~~~~

**Scope**  
Review-time pull request reference yes (#470 L37)

**Attribution**  
bn, ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 299 · EFR-118, F9-EN-T002-HIS-0635-02, TR-CARRIED-EFR-118 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/history/set-theory/limits.tex#L34)

## OLP-d3eabdfe113

**Reported** · mathematics

content/history/set-theory/limits.tex · line 37

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
(\forall\epsilon > 0)(\exists \delta > 0)\forall x \left(|x - c| < \delta \lif |g(x) - \ell| < \epsilon \right).
~~~~

**Correction or proposal**

~~~~text
Replace $|x - c| < \delta$ with $0 < |x - c| < \delta$ in the displayed definition of limit.
~~~~

**Evidence**

~~~~text
The epsilon-delta definition of \lim_{x \to c} g(x) = \ell omits '0 <' (the punctured neighborhood condition 0 < |x - c| < \delta). (Without 0 < |x - c|, setting x = c forces g(c) to exist and equal \ell, breaking the derivative limit on line 65 where (f(c+x)-f(c))/x is undefined at x = 0.)
~~~~

**Scope**  
Review-time pull request reference yes (#470 L37)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 300 · BN-SRC-486, FR-B-068, TR-CARRIED-BN-SRC-486 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/history/set-theory/limits.tex#L37)

## OLP-4cecbe3ea76

**Reported** · notation

content/history/set-theory/limits.tex · line 47

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\foreach \x/\xtext in {-2/-2, -1,1, 1/1, 2/2}
~~~~

**Correction or proposal**

~~~~text
Change {-2/-2, -1,1, 1/1, 2/2} to {-2/-2, -1/-1, 1/1, 2/2}.
~~~~

**Evidence**

~~~~text
In the TikZ x-axis tick loop for y = |x|, '-1,1, 1/1' has a typo for '-1/-1, 1/1', creating five iterations (-2/-2, -1, 1, 1/1, 2/2) that draw the tick and label at x = 1 twice. (In pgffor, a bare item without '/' sets both \x and \xtext to the item, so '-1,1, 1/1' evaluates (x=-1, xtext=-1), (x=1, xtext=1), and again (x=1, xtext=1), overprinting the tick at x=1.)
~~~~

**Scope**  
Review-time pull request reference yes (#470 L47)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 301 · BN-SRC-488, TR-CARRIED-BN-SRC-488 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/history/set-theory/limits.tex#L47)

## OLP-294d910f99d

**Reported** · mathematics

content/history/set-theory/limits.tex · line 57

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
by choosing arguments which are no more than $\delta$ away from~$c$ (i.e., $|x - c| < \delta$).
~~~~

**Correction or proposal**

~~~~text
State strictly positive distance less than \delta from c (i.e., 0 < |x - c| < \delta) to match a corrected punctured-neighborhood limit definition.
~~~~

**Evidence**

~~~~text
The prose paraphrase of the limit definition repeats the missing punctured-neighborhood condition (omitting 0 < |x - c|; also loosely writing 'no more than \delta' for strict '<'). (Same mathematical defect as BN-SRC-486: including x = c forces g(c) = \ell and invalidates the derivative limit at x = 0 on line 65.)
~~~~

**Scope**  
Review-time pull request reference yes (#470 L58)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 302 · BN-SRC-857, TR-CARRIED-BN-SRC-857 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/history/set-theory/limits.tex#L57)

## OLP-a4f361e441c

**Reported** · notation

content/history/set-theory/limits.tex · line 72

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
As such, we might add that a function~$f$ is \emph{differentiable} at~$x$ iff such a limit exists.
~~~~

**Correction or proposal**

~~~~text
Replace at~$x$ with at~$c$.
~~~~

**Evidence**

~~~~text
States that $f$ is differentiable at~$x$ even though the preceding displayed definition defines the derivative at~$c$ with $x$ as the bound limit variable. (In the displayed definition above, $c$ is the point of differentiation while $x \to 0$ is the dummy increment variable.)
~~~~

**Scope**  
Review-time pull request reference other lines (#470)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 303 · ES-FORM-06-07, TR-CARRIED-ES-FORM-06-07 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/history/set-theory/limits.tex#L72)

## OLP-14a62a0e5bb

**Reported** · mathematics

content/history/set-theory/pathologies.tex · line 52

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Inspired by Cantor's result, Peano started to consider whether it might be possible to map a line \emph{smoothly} onto a plane.
~~~~

**Correction or proposal**

~~~~text
Replace '\emph{smoothly}' with '\emph{continuously}'.
~~~~

**Evidence**

~~~~text
English describes Peano's space-filling curve as mapping a line 'smoothly' onto a plane, whereas Peano's 1890 curve is continuous and nowhere differentiable. (By Sard's theorem (or Lipschitz measure bound), any smooth (even C^1) map from [0,1] into R^2 has 2D Lebesgue measure zero and cannot surject onto a square; Peano (1890) constructed a continuous nowhere-differentiable surjection.)
~~~~

**Scope**  
Review-time pull request reference yes (#470 L53)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 304 · BN-SRC-858, EFR-119, FR-B-069, TR-CARRIED-BN-SRC-858 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/history/set-theory/pathologies.tex#L52)
