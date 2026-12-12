# CLP-2 · Integral Calculus

Joel Feldman, Andrew Rechnitzer and Elyse Yeager

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

120 proposed

## CLP2-SRC-0471

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s2.4.tex, Section 2.4 root-mean-square exercise, constant-function verification

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The LaTeX antiderivative evaluates [D^2 x] with bounds on t even though the integrand is D^2 dt.
~~~~

**Correction or proposal**

~~~~text
The target evaluates [D^2 t] from t=a to t=x, then obtains D^2x-D^2a.
~~~~

**Evidence**

~~~~text
The dummy variable of integration is t; the paired PreTeXt source already uses the correct antiderivative.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0471

## CLP2-SRC-0475

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s2.4.tex, Section 2.4 root-mean-square exercise, loss-of-solutions discussion

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The LaTeX source opens a TeX quotation around lost but closes it with a straight double quote.
~~~~

**Correction or proposal**

~~~~text
The target uses a properly paired Indonesian quotation, consistent with the paired PreTeXt q element.
~~~~

**Evidence**

~~~~text
The mixed quotation delimiters render inconsistently; paired PreTeXt gives unambiguous punctuation evidence.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0475

## CLP2-SRC-0529

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s3.5.tex, Section 3.5 ratio-test solution aligned definition of A

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The aligned definition of A omits the equals sign.
~~~~

**Correction or proposal**

~~~~text
The target restores the relation A &= \lim_{n\to\infty}|A_{n+1}/A_n|.
~~~~

**Evidence**

~~~~text
Without the equals sign the displayed line does not define A and the subsequent computation is syntactically incomplete.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0529

## CLP2-SRC-0557

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_Richardson\_Romberg.tex Romberg tables

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
Two table entries split the intended expression as $\pi/$8.
~~~~

**Correction or proposal**

~~~~text
Both table entries use the single mathematical expression $\pi/8$.
~~~~

**Evidence**

~~~~text
The split delimiter typesets 8 as prose; the table sequence and paired PreTeXt source establish pi/8.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0557

## CLP2-SRC-0004

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral01.xml, comments following def\_INTintegral

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The expressions x∫_0^1 e^x dx and ∫_0^x e^x dx are both described as gibberish.
~~~~

**Correction or proposal**

~~~~text
The formulas are preserved; the target explains that the first is x(e−1), with free outer x distinct from the bound integration variable, while the second is commonly interpreted by alpha-renaming the bound variable but is confusing notation.
~~~~

**Evidence**

~~~~text
A bound variable has scope only in the integrand/differential. The first expression is mathematically meaningful, and the second has a standard capture-avoiding interpretation after renaming the dummy variable, though its notation should be avoided.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0004

## CLP2-SRC-0007

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral01.xml, complete ssec\_careful\_defn

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
For a function not assumed nonnegative, the integral, A, and A_j are repeatedly described as ordinary area between y=f(x) and the x-axis, while the proof bounds A_j between signed rectangle sums and concludes I(P)→A.
~~~~

**Correction or proposal**

~~~~text
The same proof and formulas are preserved, but the relevant integral, A, and A_j are consistently identified as signed area (luas bertanda).
~~~~

**Evidence**

~~~~text
For f<0, ordinary geometric area is positive while the Riemann sums and integral are negative, so the stated inequalities and convergence are false for ordinary area. They are correct for signed area.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0007

## CLP2-SRC-0001

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral01.xml, paragraph referring to eg\_INTdistance

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
net distance travelled
~~~~

**Correction or proposal**

~~~~text
perpindahan bersih
~~~~

**Evidence**

~~~~text
For signed velocity, the definite integral gives net displacement, not distance travelled; the Indonesian target uses the mathematically precise term.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0001

## CLP2-SRC-0002

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral01.xml, rigorous area computation immediately before ssec\_sum\_notn

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The upper-bound limit contains a stray multiplication dot immediately after the limit operator and then uses the malformed subscript X=\to0.
~~~~

**Correction or proposal**

~~~~text
The first line is lim_{X=1/n→0} Xe^X/(e^X-1); the factored line uses lim_{X→0} for both factors.
~~~~

**Evidence**

~~~~text
These are syntactically malformed limit expressions. Removing the stray dot and repairing the second limit subscript yields the exact factorization of lim_{X→0} Xe^X/(e^X-1).
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0002

## CLP2-SRC-0006

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral01.xml, sine example in ssec\_knownareas

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The negative sine lobe on [−π,0] is called the reflection in the x-axis of the positive lobe on [0,π].
~~~~

**Correction or proposal**

~~~~text
The target states that reflection through the origin (0,0) maps the upper lobe to the lower lobe.
~~~~

**Evidence**

~~~~text
Reflection in the x-axis preserves x-coordinates and cannot move the lobe from the right half-plane to the left. The map (x,y)↦(−x,−y), equivalently a half-turn about the origin, gives the required correspondence for the odd sine graph.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0006

## CLP2-SRC-0011

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral02.xml, definition def\_INTevenodd

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The definition treats f as an unrestricted function and requires f(x)=±f(−x) for all x, without saying that the domain must be symmetric about zero.
~~~~

**Correction or proposal**

~~~~text
The target requires a domain symmetric about zero and states the identity for every x in that domain.
~~~~

**Evidence**

~~~~text
Otherwise f(−x) need not be defined when f(x) is defined. The clarification is also needed for the source's own example tan(x), which is not defined for every real x but has a zero-symmetric domain.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0011

## CLP2-SRC-0009

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral02.xml, example eg\_INTPROPabs

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The text says that the integrand |x| changes at x=0.
~~~~

**Correction or proposal**

~~~~text
The target says that the formula for the integrand changes at x=0.
~~~~

**Evidence**

~~~~text
The function |x| is continuous and does not become a different integrand at zero; only its piecewise formula changes there. The interval split remains correct.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0009

## CLP2-SRC-0018

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral02.xml, final optional-inequalities example

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The lower bound π/(3√2) is printed as decimal 0.7404804898.
~~~~

**Correction or proposal**

~~~~text
The target prints 0.7404804897.
~~~~

**Evidence**

~~~~text
π/(3√2)=0.740480489693061…, which rounds to 0.7404804897 at ten decimal places.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0018

## CLP2-SRC-0008

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral02.xml, proof of linearity in thm\_Intarith

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The derivation sets the definite integral equal to finite n-term Riemann sums and manipulates those sums without any n→∞ limits.
~~~~

**Correction or proposal**

~~~~text
Each Riemann-sum equality carries the required lim_{n→∞}; the final algebra distributes that limit and the constants before applying the definition of the definite integral.
~~~~

**Evidence**

~~~~text
A definite integral is the limit of the displayed Riemann sums, not any single finite-n sum. Omitting the limits makes the first equality and the subsequent derivation false.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0008

## CLP2-SRC-0016

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral02.xml, proof of thm\_INTineq part (d)

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The proof invokes part (c) after deriving f≤|f| and −f≤|f|.
~~~~

**Correction or proposal**

~~~~text
The target invokes part (b).
~~~~

**Evidence**

~~~~text
The required step is monotonicity of the integral, which is clause (b); clause (c) is the constant lower/upper bound estimate.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0016

## CLP2-SRC-0012

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral02.xml, theorem thm\_INTevenodd and proof

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The theorem assumes only a>0, then asserts and manipulates definite integrals of an arbitrary even or odd function.
~~~~

**Correction or proposal**

~~~~text
The target additionally requires f to be integrable on [−a,a], and the proof repeats that scope.
~~~~

**Evidence**

~~~~text
Parity alone does not imply Riemann integrability; without the added hypothesis the displayed integrals may not exist.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0012

## CLP2-SRC-0021

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral03.xml, example eg\_INTintegralA

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The second displayed differentiation line begins with a stray multiplication dot: \cdot \diff{}{x}(x^2/2)=x.
~~~~

**Correction or proposal**

~~~~text
The stray \cdot is removed, leaving \diff{}{x}(x^2/2)=x.
~~~~

**Evidence**

~~~~text
The preceding line divides the identity d(x²)/dx=2x by 2; no multiplicative factor remains before the derivative operator. The isolated dot is malformed mathematical typography and has no operand.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0021

## CLP2-SRC-0022

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral03.xml, example eg\_INTintegralE

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The prose says the integrand 1/x², being a square, is positive everywhere, immediately after noting it is undefined at x=0.
~~~~

**Correction or proposal**

~~~~text
The target says the integrand is positive at every point where it is defined and concludes that the putative integral cannot be negative.
~~~~

**Evidence**

~~~~text
The function 1/x² is not defined at x=0, so 'positive everywhere' is literally false. The qualified statement retains the intended sign check without contradicting the example's central domain warning.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0022

## CLP2-SRC-0049

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral04.xml, alternative substitution method and example eg\_substitution3

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The method replaces dx by du/u'(x), mixes x inside a u-integral, and cancels u'(x). In its own example u'(x)=3x² vanishes at the lower endpoint x=0, so the introduced factor 1/(3x²) is undefined there.
~~~~

**Correction or proposal**

~~~~text
The target keeps the differential factor intact: du=u'(x)dx. In the example, du=3x²dx gives x²dx=du/3, so the transformed integral is written directly without dividing by x² or mixing variables.
~~~~

**Evidence**

~~~~text
The standard differential-grouping mnemonic yields the same correct result while avoiding division by zero, an undefined intermediate integrand, and conflict with the preceding warning that du/dx is not an ordinary fraction.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0049

## CLP2-SRC-0053

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral04.xml, example eg\_substitution5

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source says but its not too hard, using the possessive its where the contraction it's is required.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target states that the computation is not too difficult without the theorem.
~~~~

**Evidence**

~~~~text
This is an unambiguous reader-facing typographical error in both authority formats.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0053

## CLP2-SRC-0054

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral04.xml, example eg\_substitution8

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The parenthetical says Look that integrand on the right hand side of Theorem..., omitting the required preposition at.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target asks the reader to inspect the integrand on the theorem's right-hand side.
~~~~

**Evidence**

~~~~text
The authority phrase is an unambiguous reader-facing grammar error; the target preserves its instructional meaning.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0054

## CLP2-SRC-0055

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral04.xml, example eg\_substitution9

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source presents an indefinite antiderivative for tan(x) without saying that it is interval-wise on components of tan's domain.
~~~~

**Correction or proposal**

~~~~text
The target asks for and presents the antiderivative on each interval where tan(x) is defined.
~~~~

**Evidence**

~~~~text
tan(x), log|cos(x)|, and log|sec(x)| are undefined where cos(x)=0; an antiderivative is therefore defined separately on each connected component of the domain.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0055

## CLP2-SRC-0051

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral04.xml, examples eg\_substitution3neg and eg\_substitution6 through eg\_substitution9

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The substitution steps repeatedly replace dx by du/u'(x), create mixed x/u integrands, and cancel factors even where u'(x)=0; this occurs at endpoints or interior points in the displayed examples.
~~~~

**Correction or proposal**

~~~~text
The target groups the differential factor directly: x²dx=-du/3, xdx=du/2, x³dx=du/4, and sin(x)dx=-du. The transformed integrals contain only u and never divide by a vanishing derivative.
~~~~

**Evidence**

~~~~text
The grouped differential mnemonic yields the same antiderivatives and definite-integral values while avoiding undefined intermediate expressions and the misleading treatment of du/dx as an ordinary fraction.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0051

## CLP2-SRC-0050

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral04.xml, paragraph introducing thm\_subs\_linear

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source calls ax+b a linear function for arbitrary b.
~~~~

**Correction or proposal**

~~~~text
The target calls ax+b an affine function.
~~~~

**Evidence**

~~~~text
Under the standard mathematical definition, a linear map sends 0 to 0; ax+b is linear only when b=0 and is affine in general. The structural theorem label is preserved.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0050

## CLP2-SRC-0039

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral04.xml, second opening substitution example

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The first equality is annotated as merely swapping factors although it rewrites both factors using u(x)=x³; the next equality is labeled as the substitution rule although it only swaps factors; the actual substitution equality is unannotated; and the final theorem annotation ends with an unmatched closing parenthesis.
~~~~

**Correction or proposal**

~~~~text
The three annotations are aligned respectively with rewriting via the definition of u, swapping factor order, and applying the substitution rule; the stray closing parenthesis is removed.
~~~~

**Evidence**

~~~~text
The algebraic equalities are correct, but the authority's annotations describe the wrong transformations and can misteach the substitution procedure. Realigning the labels makes each justification correspond to its equality without changing any expression or result; the unmatched delimiter is a separate visible typo in the same display.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0039

## CLP2-SRC-0047

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral04.xml, theorem thm\_subs\_def

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The formal definite-integral substitution theorem assumes only that u(x) is differentiable, omitting regularity and domain hypotheses for f and u that ensure the displayed integrals and change of variables are valid.
~~~~

**Correction or proposal**

~~~~text
The target assumes that u has a continuous derivative on [a,b] and that f is continuous on an interval containing u([a,b]).
~~~~

**Evidence**

~~~~text
These standard sufficient hypotheses make the standalone theorem mathematically well-formed and justify both definite integrals and the chain-rule/FTC derivation. The formula itself is unchanged.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0047

## CLP2-SRC-0038

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral04.xml, theorem thm\_subs\_indef

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The formal substitution theorem quantifies only over differentiable u(x), although its formula also requires f to possess an antiderivative on the values attained by u.
~~~~

**Correction or proposal**

~~~~text
The target assumes that f has an antiderivative on an interval I and that the differentiable function u(x) takes values in I.
~~~~

**Evidence**

~~~~text
Without an antiderivative for f on the relevant range, the right-hand indefinite integral and the chain-rule derivation need not be available. The preceding source prose mentions this premise, but the independently addressable theorem omits it; the target makes the theorem self-contained without changing its formula.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0038

## CLP2-SRC-0056

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral04.xml, theorem thm\_subs\_linear

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The standalone theorem says only that F is an antiderivative of f and does not state a domain on which F, f, and the composition ax+b are defined.
~~~~

**Correction or proposal**

~~~~text
The target places F and f on an interval I and states the formula on each interval where ax+b lies in I.
~~~~

**Evidence**

~~~~text
The added domain clause makes the modular theorem well-formed without changing its formula or proof; it is especially necessary when a learner extracts the theorem independently of surrounding context.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0056

## CLP2-SRC-0052

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral04.xml, transition before eg\_substitution3neg

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
We recommend that you after reading these that you practice many examples by yourself under exam conditions.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target states naturally that, after reading the examples, the learner should practice many examples independently under exam-like conditions.
~~~~

**Evidence**

~~~~text
The authority sentence contains a duplicated complementizer and misplaced phrase; the target repairs the unambiguous grammar without changing the recommendation.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0052

## CLP2-SRC-0048

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral04.xml, two-methods list after theorem thm\_subs\_def

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The second method cites the indefinite substitution theorem while describing direct substitution of the bounds from x=a,b to u=u(a),u(b).
~~~~

**Correction or proposal**

~~~~text
The target cites the definite-integral substitution theorem thm_subs_def for that method.
~~~~

**Evidence**

~~~~text
Changing the integration bounds directly is precisely the content of thm_subs_def; thm_subs_indef is correctly cited only for the first method, which finds an indefinite integral before evaluating in x.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0048

## CLP2-SRC-0071

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral05.xml, example eg\_AREAa

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source says 'the point with the largest value of y is is', duplicating 'is'.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target states the maximum point once, without the duplicated verb.
~~~~

**Evidence**

~~~~text
This is an unambiguous prose duplication; the coordinates and mathematics are unchanged.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0071

## CLP2-SRC-0081

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral05.xml, example eg\_AREAb easier solution

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The horizontal-slice width is written [R(x_i^*)-L(x_i^*)]Δy even though L and R were defined as functions of y and the sample point is y_i^*.
~~~~

**Correction or proposal**

~~~~text
The target writes [R(y_i^*)-L(y_i^*)]Δy, agreeing with the construction and the immediately following Riemann sum.
~~~~

**Evidence**

~~~~text
This is an unambiguous variable-subscript error; the later sum and integral already use y_i^* and y correctly.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0081

## CLP2-SRC-0080

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral05.xml, example eg\_AREAb harder solution

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
In the split vertical-slice computation, the middle integral is printed as +∫_{-1}^5 sqrt(2x+6) with no differential.
~~~~

**Correction or proposal**

~~~~text
The target restores the missing dx to that integral.
~~~~

**Evidence**

~~~~text
Every integral requires a differential; the following substitution and evaluation already treat this term as an integral with respect to x.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0080

## CLP2-SRC-0082

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral05.xml, example eg\_AREAb opening solution

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The sentence says 'we should start by by sketching the region', duplicating 'by'.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target states once that the solution starts by sketching the region.
~~~~

**Evidence**

~~~~text
This is an unambiguous local prose duplication; no mathematical or structural content changes.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0082

## CLP2-SRC-0069

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral05.xml, opening paragraph of sec\_area

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The opening says 'we have now have sufficient tools', duplicating the auxiliary verb.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target states once that we now have sufficient tools.
~~~~

**Evidence**

~~~~text
This is an unambiguous prose duplication; the pedagogical and mathematical content is unchanged.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0069

**External comparison**  
[Author’s errata](https://personal.math.ubc.ca/~CLP/02c-errata.html) · Textbook p. 75 · §1.5. Remove the duplicated auxiliary.

## CLP2-SRC-0084

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral06.xml, cone example formal slicing construction

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
One step says each pancake's volume is approximated by the volume of a 'squat cone', but the preceding and following sentences, figure, and formula all use a squat cylinder.
~~~~

**Correction or proposal**

~~~~text
The target consistently calls the approximating solid a squat cylinder.
~~~~

**Evidence**

~~~~text
A thin horizontal slice of the cone is approximated by a cylinder of radius (x_i^*/h)r and height Δx; calling it a cone contradicts both geometry and the displayed volume formula.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0084

## CLP2-SRC-0087

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral06.xml, example eg\_VOLe

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The viewing-direction sentence says 'to the right of the end the line y=2', omitting 'of' before 'the line'.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target states that the eye symbol lies just to the right of the end of the line y=2.
~~~~

**Evidence**

~~~~text
This is an unambiguous local prose omission; the diagram and geometric construction are unchanged.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0087

## CLP2-SRC-0088

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral06.xml, napkin-ring example

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The slice bullet gives the pancake thickness as plain dz, while the adjacent volume formula and the integral consistently use the differential command \dee{z}.
~~~~

**Correction or proposal**

~~~~text
The target writes the thickness consistently as \dee{z}.
~~~~

**Evidence**

~~~~text
This is a notation consistency repair at the exact differential used in the slice volume; no value or integration variable changes.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0088

## CLP2-SRC-0090

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral06.xml, notch example Solution 1 substitution

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source rewrites dx as -du/(2x) on an interval that includes x=0, unnecessarily dividing by a factor that vanishes at the endpoint.
~~~~

**Correction or proposal**

~~~~text
The target states the grouped differential relation du=-2x dx, which directly transforms the existing factor 2x dx without division by x.
~~~~

**Evidence**

~~~~text
The displayed substitution result is unchanged, but the target avoids an undefined intermediate expression at x=0.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0090

## CLP2-SRC-0089

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral06.xml, notch example Solution 2

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The instruction says 'Concentrate of the notch' instead of 'Concentrate on the notch'.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target instructs the reader to focus on the notch.
~~~~

**Evidence**

~~~~text
This is an unambiguous local preposition error; the construction and mathematics are unchanged.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0089

**External comparison**  
[Author’s errata](https://personal.math.ubc.ca/~CLP/02c-errata.html) · Textbook p. 99 · Example 1.6.8. Correct the preposition in the direction to the reader.

## CLP2-SRC-0083

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral06.xml, section opening

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The opening says 'and then then take the limit', duplicating 'then'.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target states the limiting step once.
~~~~

**Evidence**

~~~~text
This is an unambiguous local prose duplication; no mathematical or structural content changes.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0083

## CLP2-SRC-0085

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral06.xml, sphere example

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The coordinate argument says the marked point 'lies the xy-plane', omitting the preposition 'in'.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target states that the point lies in/on the xy-plane.
~~~~

**Evidence**

~~~~text
This is an unambiguous local prose omission; the coordinate equation and geometry are unchanged.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0085

## CLP2-SRC-0103

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral07.xml, both integration-by-parts displays in example eg\_circularint

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The left-hand side of each display is written as \int e^x \sin x without a differential.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target restores \dee{x} on both left-hand sides in both formats.
~~~~

**Evidence**

~~~~text
The title, substitutions, and right-hand sides all identify integration with respect to x; the indefinite-integral notation requires the differential.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0103

## CLP2-SRC-0100

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral07.xml, integration-by-parts derivation before the first example

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source says a function whose integrand is a sum of products, but functions do not have integrands.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target says an integral whose integrand is a sum of products.
~~~~

**Evidence**

~~~~text
The surrounding derivation is about applying an integration identity to an integral; integrand is a property of an integral expression, not of a function in this categorical wording.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0100

## CLP2-SRC-0099

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral07.xml, integration-by-parts opening

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source says products of simpler function, using a singular noun after products of.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target correctly refers to hasil kali fungsi-fungsi yang lebih sederhana in both formats.
~~~~

**Evidence**

~~~~text
The intended phrase is products of simpler functions; this is an unambiguous English number-agreement error.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0099

## CLP2-SRC-0101

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral07.xml, repeated xe^x integration-by-parts example

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source says If take u(x)=x and v'(x)=e^x, omitting the subject we.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target gives the complete clause Jika kita mengambil u(x)=x dan v'(x)=e^x in both formats.
~~~~

**Evidence**

~~~~text
This is an unambiguous English grammatical omission; the intended mathematical choice is unchanged.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0101

## CLP2-SRC-0113

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral08.xml, bridge after example eg\_TRGINToptd

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source writes the integral as \int \sec^3 \dee{x}, omitting the argument x from the secant power.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target restores \int \sec^3 x\dee{x} in both formats.
~~~~

**Evidence**

~~~~text
The surrounding example and both alternative methods concern the cube of secant as a function of x; the omitted argument is an unambiguous notation error.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0113

## CLP2-SRC-0105

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral08.xml, fifth case in the tan/sec integration strategy

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source misspells polynomials as poynomials in the definition of a rational function.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target correctly says rasio dua polinom in both formats.
~~~~

**Evidence**

~~~~text
This is an unambiguous English spelling error; the mathematical definition is a ratio of two polynomials.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0105

## CLP2-SRC-0110

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral08.xml, first secant example eg\_TRGINTopta

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source says the numerator is exactly the derivative its denominator, omitting the preposition of.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target gives the complete relation: pembilang ... tepat merupakan turunan dari penyebutnya.
~~~~

**Evidence**

~~~~text
This is an unambiguous English grammatical omission; the quotient-substitution argument requires the numerator to be the derivative of the denominator.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0110

**External comparison**  
[Author’s errata](https://personal.math.ubc.ca/~CLP/02c-errata.html) · Textbook p. 123 · Example 1.8.19. Restore the relation between the numerator and the derivative of the denominator.

## CLP2-SRC-0112

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral08.xml, footnote defining rational functions of sine and cosine in eg\_TRGINToptc

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source requires the exponents m and n in every monomial a sin^m(x) cos^n(x) to be positive integers.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target says m and n are nonnegative integers in both formats.
~~~~

**Evidence**

~~~~text
Polynomial terms may have exponent zero; requiring both exponents to be positive incorrectly excludes constants and pure powers of sine or cosine from the stated class of rational functions.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0112

## CLP2-SRC-0114

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral08.xml, half-angle derivation in example eg\_TRGINToptc

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source writes x=2 arctan(u) as globally equivalent to u=tan(x/2), then derives sin(x/2)=u/sqrt(1+u^2) and cos(x/2)=1/sqrt(1+u^2) without choosing a branch.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target explicitly chooses the local branch -pi<x<pi, where x=2 arctan(u) and cos(x/2)>0, and notes that on other branches both half-angle signs may change together while the final rational identities remain unchanged.
~~~~

**Evidence**

~~~~text
The inverse tangent is principal-valued and the individual square-root identities assume a sign for cos(x/2); without a branch restriction they fail, for example at x=3pi/2, even though the final rational formulas for sin(x) and cos(x) are branch-independent.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0114

## CLP2-SRC-0106

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral08.xml, introduction to the m odd and n&gt;=1 tangent/secant case

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source writes tan x as plain italic letters (`tan x`) rather than the trigonometric operator \tan x.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target restores \tan x in both formats.
~~~~

**Evidence**

~~~~text
The sentence refers to powers of the tangent function; the operator command is required for correct mathematical typography and matches every surrounding occurrence.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0106

## CLP2-SRC-0109

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral08.xml, recurrence suggested after the tan^7 example

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source states an ellipsis-based odd-power tangent pattern for k>=0; its first coefficient is undefined at k=0, and at k=1 the separately printed second coefficient 1/(2k-2) is also undefined unless an unstated truncation convention is imposed.
~~~~

**Correction or proposal**

~~~~text
For every integer k>=1, the Indonesian target gives the exact finite sum sum_{j=1}^k (-1)^(k-j) tan^(2j)(x)/(2j) + (-1)^k log|sec x| + C in both formats; the k=0 base case is eg_TRGINTg.
~~~~

**Evidence**

~~~~text
The finite-sum form is the unambiguous repeated-reduction formula, has no zero denominators or overlapping endpoints, and separates the logarithmic base case already derived earlier.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0109

## CLP2-SRC-0108

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral08.xml, recurrence suggested after the tan^8 example

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source states an ellipsis-based even-power tangent pattern for k>=0; at k=0 it is invalid, and for small positive k its explicitly printed beginning and ending terms overlap unless an unstated truncation convention is imposed.
~~~~

**Correction or proposal**

~~~~text
For every integer k>=1, the Indonesian target gives the exact finite sum sum_{j=1}^k (-1)^(k-j) tan^(2j-1)(x)/(2j-1) + (-1)^k x + C in both formats.
~~~~

**Evidence**

~~~~text
The finite-sum form is the unambiguous result of repeated use of tan^2(x)=sec^2(x)-1 and remains valid without overlapping endpoints for every stated k.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0108

## CLP2-SRC-0111

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral08.xml, second secant example eg\_TRGINToptb

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source misspells observations as obervations.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target correctly introduces the listed pengamatan in both formats.
~~~~

**Evidence**

~~~~text
This is an unambiguous English spelling error in reader-facing prose.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0111

## CLP2-SRC-0107

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral08.xml, title of the odd-power tangent example following eg\_TRGINTi

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The example title is written as \int \tan^7 x without a differential.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target restores \dee{x} in the title in both formats.
~~~~

**Evidence**

~~~~text
The example evaluates an indefinite integral with respect to x, and every displayed calculation immediately below includes the differential.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0107

## CLP2-SRC-0126

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral09.xml, example eg\_INVTRIGa

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The disk-segment calculation uses x=r sin(u), u=arcsin(x/r), and divisions by r while stating only 0<=a<=r later in the solution; it never explicitly requires a positive radius.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target states r>0 and 0<=a<=r at the opening of the example in both formats.
~~~~

**Evidence**

~~~~text
A disk radius is positive, and r>0 is required for the displayed inverse substitution and divisions by r; r=0 would make those steps undefined.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0126

## CLP2-SRC-0127

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral09.xml, example eg\_INVTRIGaa

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The follow-up integral uses the parameters a and r from the preceding disk example but does not restate their constraints.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target explicitly carries forward r>0 and 0<=a<=r at the opening of the follow-up example in both formats.
~~~~

**Evidence**

~~~~text
These conditions make the definite integral real on [a,r], identify r as a positive radius, and make the example independently machine-extractable without relying on unstated context.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0127

## CLP2-SRC-0128

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral09.xml, example eg\_INVTRIGb

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source writes a malformed inclusive principal-arctangent range and does not scope the final antiderivative even though the original integrand is undefined at x=0.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target gives the open principal range (-pi/2,pi/2), derives cos(u)>0 from it, and states that the antiderivative holds on intervals avoiding x=0, with potentially different constants on (-infinity,0) and (0,infinity).
~~~~

**Evidence**

~~~~text
The principal arctangent never reaches its endpoint angles, and the factor x^2 in the denominator disconnects the real domain at zero; an indefinite antiderivative must be understood componentwise.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0128

## CLP2-SRC-0129

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral09.xml, example eg\_sec\_sub

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
After establishing 0<u<pi/2 and tan(u)>0, the source labels the cancellation tan(u)/|tan(u)|=1 and the subsequent square-root choice only with tan(u)>=0.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target retains the already-proved strict inequality tan(u)>0 at both cancellation and square-root-choice steps in both formats.
~~~~

**Evidence**

~~~~text
The quotient tan(u)/|tan(u)| is undefined at tan(u)=0, so nonnegativity alone does not justify cancellation; the open arcsec range provides the required strict positivity.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0129

## CLP2-SRC-0130

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral09.xml, example eg\_sec\_sub

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source gives one displayed antiderivative with +C across the disconnected real domain x<-1 or x>1 without saying that the integration constants are independent on the two components.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target states in both formats that the integration constant may be chosen independently on the two intervals.
~~~~

**Evidence**

~~~~text
An antiderivative is determined only up to a constant on each connected component; a single shared constant would describe only a subset of all antiderivatives on the disconnected domain.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0130

## CLP2-SRC-0125

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral09.xml, example eg\_trigsub2

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The example invokes the closed domain -1<=x<=1 and closed range -pi/2<=u<=pi/2 of arcsin, then cancels a factor cos(u) even though cos(u)=0 at the endpoints and the original integrand is undefined there.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target works on -1<x<1, uses -pi/2<u<pi/2 and cos(u)>0, and explicitly scopes the resulting antiderivative to (-1,1) in both formats.
~~~~

**Evidence**

~~~~text
The denominator sqrt(1-x^2) vanishes at x=+-1; the cancellation step divides by cos(u), so it is valid only away from u=+-pi/2.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0125

## CLP2-SRC-0124

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral09.xml, opening of sec\_trigsub

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The trigonometric-substitution templates use x=a sin(u), x=a tan(u), x=a sec(u), and the inverse u=arcsin(x/a) without stating any condition on a.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target states the standard convention a>0 before the three radical forms in both formats.
~~~~

**Evidence**

~~~~text
At minimum a must be nonzero for the displayed inverse x/a to be defined; taking a>0 is the standard convention that fixes the scale and avoids an otherwise unstated sign ambiguity.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0124

## CLP2-SRC-0169

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral10.xml, degree argument in the proof of lemPFpower

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The proof writes exact degree equalities for every successive quotient n_i and states degree bounds for all remainders without handling zero polynomials.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target states that each remainder is zero or has degree below deg(Q), handles the case in which a quotient becomes zero, and applies the exact degree chain only when the successive quotients are nonzero; the terminal quotient is therefore zero or has degree below deg(Q).
~~~~

**Evidence**

~~~~text
For example, P=1, Q=x, and m=2 produce the zero quotient n_1, whose degree is not the finite value deg(P)-deg(Q). Separating the zero case makes the proof valid without adopting an unstated degree convention for the zero polynomial.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0169

## CLP2-SRC-0133

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral10.xml, example eg\_PFa

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source gives one final +C without stating that the integrand domain excludes x=1 and x=2 and has three connected components.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target states that the formula holds on each of (-infinity,1), (1,2), and (2,infinity), with the integration constant independently selectable on each component.
~~~~

**Evidence**

~~~~text
An antiderivative is determined only up to a constant on each connected component; one shared constant does not describe the full family on the disconnected domain.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0133

## CLP2-SRC-0134

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral10.xml, example eg\_PFa clever method

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source motivates the cover-up calculation by evaluating at x=1 and x=2 after starting from a rational-function equality that is undefined at those values.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target explicitly clears denominators to obtain the polynomial identity x-3=A(x-2)+B(x-1) before substituting x=1 and x=2, while preserving all displayed calculations.
~~~~

**Evidence**

~~~~text
Substitution at the roots is rigorous in the cleared polynomial identity, whereas the original rational expressions are not defined at those roots.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0134

## CLP2-SRC-0136

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral10.xml, example eg\_PFb

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source gives one final +C without stating that the integrand domain excludes x=1 and x=2 and has three connected components.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target states that the formula holds componentwise for x not equal to 1 or 2 on (-infinity,1), (1,2), and (2,infinity), with the integration constant independently selectable on each interval.
~~~~

**Evidence**

~~~~text
An antiderivative is determined only up to a constant on each connected component; one shared constant does not describe the full family on the disconnected domain.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0136

## CLP2-SRC-0139

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral10.xml, example eg\_PFc Step 3 Sneaky Method

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
In order for [displayed identity] the equation must hold for all values of x.
~~~~

**Correction or proposal**

~~~~text
Agar persamaan [identitas yang ditampilkan] berlaku, persamaan tersebut harus benar untuk setiap nilai x.
~~~~

**Evidence**

~~~~text
The source leaves the construction 'In order for' syntactically incomplete and then repeats 'the equation'; the target restores the intended condition without changing the displayed identity.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0139

## CLP2-SRC-0137

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral10.xml, example eg\_PFc final antiderivative

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source gives one final +C without stating that the integrand domain excludes x=-1 and has the two connected components (-infinity,-1) and (-1,infinity).
~~~~

**Correction or proposal**

~~~~text
The Indonesian target states that the final formula applies componentwise for x not equal to -1 on (-infinity,-1) and (-1,infinity), with the integration constant C independently selectable on the two intervals.
~~~~

**Evidence**

~~~~text
An antiderivative is determined only up to a constant on each connected component; one shared constant does not describe the full family on the disconnected domain.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0137

## CLP2-SRC-0138

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral10.xml, example eg\_PFc quadratic-formula footnote

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
And if it is negative, there is no real solutions (you need complex numbers to say more than this).
~~~~

**Correction or proposal**

~~~~text
Jika diskriminan negatif, tidak ada solusi real (kita memerlukan bilangan kompleks untuk menjelaskan lebih jauh).
~~~~

**Evidence**

~~~~text
The English source has a number-agreement error: plural 'solutions' requires 'there are,' not 'there is'; the Indonesian rendering states the intended mathematical claim naturally.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0138

## CLP2-SRC-0140

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral10.xml, example eg\_PFdd final antiderivative

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source gives one final +C without stating that the integrand domain excludes x=-2 and x=-1 and has three connected components.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target states that the final formula applies componentwise for x not equal to -2 or -1 on (-infinity,-2), (-2,-1), and (-1,infinity), with the integration constant C independently selectable on the three intervals.
~~~~

**Evidence**

~~~~text
An antiderivative is determined only up to a constant on each connected component; one shared constant does not describe the full family on the disconnected domain.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0140

## CLP2-SRC-0142

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral10.xml, example eg\_PFe final domain statement and antiderivative

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source says that -1<=sin x<=1 permits dropping the absolute values, including equality cases where sec x and the logarithmic expression are undefined, and it leaves one final +C without specifying the disconnected domain.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target states that on the integrand domain cos x!=0 one has -1<sin x<1, so (1+sin x)/(1-sin x)>0 and the absolute values may be removed; it also scopes the primitive componentwise with C independently selectable on every connected component.
~~~~

**Evidence**

~~~~text
The strict inequalities follow from excluding cos x=0 and make the positivity argument valid on the actual integrand domain; an antiderivative constant is independently selectable on each connected component of that domain.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0142

## CLP2-SRC-0143

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral10.xml, example eg\_PFf partial-fraction identity and final antiderivative

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source uses the partial-fraction identity without stating u!=+/-1 and gives one final +C without specifying the disconnected domain cos x!=0.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target states that the identity applies for u!=+/-1, a condition automatic from u=sin x on the original cos x!=0 domain, and scopes the final primitive to each interval (-pi/2+k*pi, pi/2+k*pi), with C independently selectable on every interval.
~~~~

**Evidence**

~~~~text
The rational identity is undefined at u=+/-1; the substitution avoids those values precisely on the original integrand domain. An antiderivative constant is independently selectable on each connected component of that domain.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0143

## CLP2-SRC-0170

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral10.xml, existence claim in the statement of lemPFpower

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The statement says that for each i there is a polynomial P_i such that one identity involving all P_1 through P_m holds.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target states that the indexed polynomials P_i can be chosen simultaneously, each satisfying the stated zero-or-degree condition, so that the joint decomposition identity holds.
~~~~

**Evidence**

~~~~text
The displayed identity requires joint existence of the entire coefficient family; the source quantifier scopes one P_i at a time while referring to all of them.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0170

## CLP2-SRC-0160

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral10.xml, first application after the proof of lem:PFb / lem\_PFb

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The A_{1,n_1} term has denominator (x-a)^{n_1}, although this application sets a=a_1 and every neighboring term uses x-a_1.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target uses the intended denominator (x-a_1)^{n_1} in both paired displays.
~~~~

**Evidence**

~~~~text
The first repeated factor is (x-a_1)^{n_1}; leaving the subscript off a makes the displayed decomposition inconsistent with its hypotheses and adjacent terms.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0160

## CLP2-SRC-0161

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral10.xml, fully general partial-fraction decomposition

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The final numerator in the k-th quadratic family is B_{k,n_k}x+C_{1,n_k}.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target uses B_{k,n_k}x+C_{k,n_k} in both paired displays.
~~~~

**Evidence**

~~~~text
Both indices of the final coefficient must identify the k-th quadratic family and its n_k-th power; C_{1,n_k} incorrectly points back to the first family.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0161

## CLP2-SRC-0149

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral10.xml, general linear factor case antiderivative displays

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source gives the logarithmic and negative-power antiderivatives without stating the domain restriction x!=a or their interval-wise scope.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target states x!=a, applies the formulas on each interval contained in the domain, and makes the integration constants independently selectable on different domain components.
~~~~

**Evidence**

~~~~text
The integrands are undefined at x=a, and antiderivative constants are independently selectable on the connected components separated by that pole.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0149

## CLP2-SRC-0150

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral10.xml, general linear factor case decomposition claim

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The displayed decomposition uses coefficients A_{i,r} without explicitly asserting that suitable constants exist.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target explicitly states that suitable constants A_{i,r} exist so that the displayed decomposition holds.
~~~~

**Evidence**

~~~~text
The existence quantifier is the mathematical content of the general repeated-linear-factor decomposition and should not be left implicit in notation.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0150

## CLP2-SRC-0147

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral10.xml, general linear factor case explanatory prose

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source says that the displayed rational expression is a polynomial whose degree is m-1.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target states that the numerator in the last expression is a polynomial of degree at most m-1, strictly smaller than the degree of the denominator.
~~~~

**Evidence**

~~~~text
The displayed object is a rational function, not a polynomial, and cancellation can make the numerator degree smaller than m-1; the correct bound is at most m-1.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0147

## CLP2-SRC-0148

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral10.xml, general linear factor case k&gt;1 antiderivative

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The k>1 antiderivative omits the integration constant +C.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target restores +C to the k>1 antiderivative in both paired displays.
~~~~

**Evidence**

~~~~text
Indefinite integration gives the full family of primitives only when the integration constant is included.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0148

## CLP2-SRC-0131

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral10.xml, opening of sec\_parfrac

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The opening presents antiderivative formulas with a single +C even when the integrand domain is disconnected, including 1/x, 1/(2x+3), and (x^3+x)/(x^2-1).
~~~~

**Correction or proposal**

~~~~text
The Indonesian target preserves every formula and adds that each formula applies on an interval contained in the integrand domain and that integration constants may be chosen independently on different domain components.
~~~~

**Evidence**

~~~~text
An antiderivative family is determined up to one constant on each connected component; one shared C does not describe the full family on a disconnected domain.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0131

## CLP2-SRC-0153

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral10.xml, optional general linear and quadratic factor case decomposition claim

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The displayed decomposition uses coefficients A_{i,r}, B_{i,r}, and C_{i,r} without explicitly asserting that suitable constants exist; the PTX opening is also a dangling 'If D(x)=...' fragment without a consequent.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target explicitly states that suitable constants can be chosen so that the displayed decomposition holds, completing the conditional sentence in both representations.
~~~~

**Evidence**

~~~~text
The existence quantifier is the mathematical content of the fully repeated linear-and-quadratic partial-fraction decomposition, and the PTX conditional requires a consequent.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0153

## CLP2-SRC-0154

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral10.xml, optional general quadratic example final recurrence display

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The first I_2 row ends with +C, but the immediately following expanded equal expression drops the arbitrary integration constant.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target restores +C to the expanded I_2 antiderivative in both paired displays.
~~~~

**Evidence**

~~~~text
The two consecutive rows assert equality, and the expanded indefinite antiderivative requires an arbitrary integration constant just as the neighboring I_3 and I_4 expanded formulas do.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0154

## CLP2-SRC-0164

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral10.xml, proof of lemPFpower

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The proof says 'long divison'.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target uses the correctly spelled and natural term 'pembagian panjang polinom'.
~~~~

**Evidence**

~~~~text
'Divison' is a typographical error for 'division'; the repair does not alter the mathematical content.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0164

## CLP2-SRC-0156

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral10.xml, proof of the first optional partial-fraction lemma lem:PFa / lem\_PFa

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The proof says that A times D-tilde has degree exactly d and therefore N-tilde_1 has degree exactly d-1.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target states that N-tilde and A times D-tilde each have degree at most d and that N-tilde_1 has degree at most d-1.
~~~~

**Evidence**

~~~~text
A may be zero and leading terms may cancel. The proof needs only the upper bounds, which imply that the constructed P-tilde has degree less than d.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0156

## CLP2-SRC-0132

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral10.xml, sec\_parfrac introductory decomposition identity

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source presents the identity involving denominators x+1, x-1, and x^2-1 without stating its domain.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target states that the identity holds for x not equal to plus or minus 1, while preserving the displayed formula.
~~~~

**Evidence**

~~~~text
Both sides are undefined at x=-1 and x=1, so equality is an identity only on their common domain.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0132

## CLP2-SRC-0151

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral10.xml, simple linear and quadratic factor case decomposition claim

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The displayed decomposition uses coefficients A_i, B_i, and C_i without explicitly asserting that suitable constants exist.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target explicitly states that suitable constants exist so that the displayed decomposition holds.
~~~~

**Evidence**

~~~~text
The existence quantifier is the mathematical content of the mixed distinct-linear-and-quadratic partial-fraction decomposition and should not be left implicit in notation.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0151

## CLP2-SRC-0152

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral10.xml, simple linear and quadratic factor case degree statement

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source says that the numerator of each term has degree exactly one smaller than the degree of its denominator.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target states that each numerator has degree at most one less than the degree of its denominator.
~~~~

**Evidence**

~~~~text
A coefficient may vanish, making a numerator constant or zero and its degree lower than the stated exact value; the partial-fraction normal form requires a strict upper bound, not equality of degrees.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0152

## CLP2-SRC-0145

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral10.xml, simple linear factor case

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source writes the logarithmic antiderivative with one +C without stating its interval-wise scope across poles.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target states that each term is integrated on an interval contained in its domain.
~~~~

**Evidence**

~~~~text
A logarithmic antiderivative is determined up to an independent constant on each connected component separated by a pole.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0145

## CLP2-SRC-0146

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral10.xml, simple linear factor case

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The displayed decomposition uses A_1 through A_j without explicitly asserting that suitable constants exist.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target states that there exist constants A_1 through A_j such that the displayed decomposition holds.
~~~~

**Evidence**

~~~~text
The existence quantifier is the mathematical content of the partial-fraction statement and should be explicit rather than left implicit in notation.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0146

## CLP2-SRC-0157

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral10.xml, simple-linear-factor application immediately after lem:PFa / lem\_PFa

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The final iteration step refers to the preceding result by the hard-coded text 'Lemma 1' instead of its native label.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target uses the native lem:PFa / lem_PFa reference for the repeated application.
~~~~

**Evidence**

~~~~text
A hard-coded theorem number is unstable across formats and editions and can identify the wrong lemma; the existing native reference preserves the intended semantic dependency.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0157

## CLP2-SRC-0167

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral10.xml, statement and proof of lemPFpower

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The lemma assumes m>=2, although the closing derivation applies it to arbitrary positive factor exponents m_i, which may equal 1.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target states m>=1, writes the decomposition in summation form valid for every positive m, handles m=1 explicitly by taking P_1=P, and uses the repeated-division argument for m>=2.
~~~~

**Evidence**

~~~~text
The decomposition is true for m=1 and the explicit base case makes the later application valid for every positive exponent allowed by the factorization assumptions.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0167

## CLP2-SRC-0168

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral10.xml, statement of lemPFpower

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The lemma assumes that P(x) does not contain Q(x) as a factor.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target removes that assumption and retains only the real-coefficient and degree hypotheses.
~~~~

**Evidence**

~~~~text
The Q-adic decomposition holds whether or not Q divides P; divisibility merely makes one or more coefficient polynomials zero. The closing application also does not establish the removed premise for the numerator supplied by lemPFtwoFactors.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0168

## CLP2-SRC-0158

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral10.xml, statement of repeated-linear-factor lemma lem:PFb / lem\_PFb

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The symbol m is used as an exponent, a coefficient count, and an iteration count without being quantified or required to be a positive integer.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target explicitly assumes that m>=1 is an integer.
~~~~

**Evidence**

~~~~text
The indexed coefficients A_1 through A_m and the m-step argument require m to be a positive integer; otherwise the statement is not well-formed.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0158

## CLP2-SRC-0144

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral10.xml, subsection The Form of Partial Fraction Decompositions introductory assumptions

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source says only that the listed monic quadratics x^2+b_i x+c_i are all different; it does not require them to be irreducible over the reals.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target states that the listed monic quadratics are pairwise distinct and each is irreducible over the reals, equivalently b_i^2-4c_i<0 for i=1,...,k.
~~~~

**Evidence**

~~~~text
The real partial-fraction normal forms in this subsection require the quadratic factors to be irreducible; a monic real quadratic is irreducible over the reals exactly when its discriminant is negative. Distinctness alone does not exclude quadratics that split into linear factors.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0144

## CLP2-SRC-0159

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral10.xml, terminal degree claim in the proof of lem:PFb / lem\_PFb

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The final proof sentence says that N-tilde_m has degree exactly d-1.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target states that N-tilde_m has degree at most d-1.
~~~~

**Evidence**

~~~~text
The iterative construction proves only an upper bound, and cancellation can make the degree smaller; for example D=x^2+1, a=0, m=1, and N=x produce a constant terminal polynomial.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0159

## CLP2-SRC-0141

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex and pretext/text/integral10.xml, transition into and complete example eg\_PFdd

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The bounded source block contains six prose defects: 'a few a nice long examples'; 'Its also'; 'the first step to write'; 'two terms on the right hand arising'; 'two unknown B,C'; and 'Sub this value'.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target naturally renders the intended wording as several long examples, 'Ini juga', 'langkah pertama adalah menuliskan', two terms arising on the right-hand side, two unknown variables B and C, and 'Substitusikan nilai ini'.
~~~~

**Evidence**

~~~~text
The six defects are respectively a duplicated article, a missing apostrophe, a missing copula, a missing noun, incorrect number agreement, and an informal abbreviation; correcting them improves reader-facing grammar without changing mathematical content.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0141

## CLP2-SRC-0005

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex plus pretext/text/integral01.xml and integral02.xml, rectangle interpretations of ∫\_a^b 1 dx in ssec\_knownareas and the proof of thm\_Intarith

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
For unrestricted a and b, ∫_a^b 1 dx is described as the ordinary area of a rectangle of width b−a.
~~~~

**Correction or proposal**

~~~~text
The rectangle-area interpretation is explicitly conditioned on the lower limit not exceeding the upper limit; the oriented-width formula remains valid and is proved from the definition for either order.
~~~~

**Evidence**

~~~~text
Ordinary rectangle width and area are nonnegative. When a>b, b−a is negative and the integral is a signed quantity rather than an ordinary rectangular area.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0005

## CLP2-SRC-0003

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex, LaTeX-only Alternate proof 3 in ssec\_sum\_notn

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
After differentiating the immediately preceding exponential identity eq:INTpowergenfnlexp, the prose cites eq:INTpowergenfnl.
~~~~

**Correction or proposal**

~~~~text
The prose cites eq:INTpowergenfnlexp.
~~~~

**Evidence**

~~~~text
The derivation uses the exponential generating identity labeled on the immediately preceding display, not the earlier polynomial identity.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0003

## CLP2-SRC-0272

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex, Simpson three-eighths-rule footnote following eq:SIMPrule

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The composite three-eighths-rule formula assigns the displayed interior weights 1,3,3,2,2,3,3,2,...,1, incorrectly giving weight 2 to x_4 and x_7 and weight 3 to x_6.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target uses the correct repeating interior weights 3,3,2: 1,3,3,2,3,3,2,...,2,3,3,1, with n a multiple of 3.
~~~~

**Evidence**

~~~~text
For the composite Simpson three-eighths rule, interior nodes whose indices are multiples of 3 have weight 2 and all other interior nodes have weight 3.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0272

## CLP2-SRC-0166

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex, closing derivation of the fully general partial-fraction form

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The prose refers to the factorization display through the hard-coded text '(E1)'.
~~~~

**Correction or proposal**

~~~~text
The Indonesian LaTeX target uses the dynamic reference \eqref{eq:INTfactD}, matching PTX xref eq_INTfactD and the paired label added under CLP2-SRC-0163.
~~~~

**Evidence**

~~~~text
A dynamic reference preserves linkage and remains correct if numbering or presentation changes; the stable paired label is now present.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0166

## CLP2-SRC-0163

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_integral\_notes.tex, fully general factorization display tagged E1; paired PTX identifier eq\_INTfactD

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The LaTeX E1 display has a visual tag but no stable label, while the paired PTX equation has native identifier eq_INTfactD and is referenced dynamically.
~~~~

**Correction or proposal**

~~~~text
The Indonesian LaTeX target retains tag E1 and adds label eq:INTfactD, corresponding to PTX eq_INTfactD.
~~~~

**Evidence**

~~~~text
A stable paired label is required for deterministic cross-format references and prevents later prose from depending on a hard-coded display tag.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0163

## CLP2-SRC-0553

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_series.tex Section 3.7 heading All derivatives are integers

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The LaTeX heading is a subsection although its paired PreTeXt node and surrounding proof hierarchy make it a subsubsection.
~~~~

**Correction or proposal**

~~~~text
The heading is a subsubsection, matching the paired source and neighboring proof steps.
~~~~

**Evidence**

~~~~text
This repairs the reader hierarchy without changing the mathematical content or native label topology.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0553

## CLP2-SRC-0518

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_series.tex, Section 3.5 internal theorem thm:SRmoreOps

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The quotient power series has radius of convergence at least 0.
~~~~

**Correction or proposal**

~~~~text
The quotient power series has radius of convergence at least R.
~~~~

**Evidence**

~~~~text
When g(c) is nonzero, the quotient is analytic throughout the common disk of radius R; the lower bound 0 is vacuous and contradicts the paired product assertion and the correct PreTeXt surface.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0518

## CLP2-SRC-0534

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_series.tex, Section 3.6 optional further limit examples

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
One quoted phrase has an unmatched LaTeX quotation delimiter.
~~~~

**Correction or proposal**

~~~~text
The closing quotation delimiter is restored.
~~~~

**Evidence**

~~~~text
Balanced delimiters are required for faithful typography and deterministic reader output.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0534

## CLP2-SRC-0216

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s1.1.xml and latex/problembook/problems/prob\_s1.1.tex, Choice 4 of the 2016A exercise expressing one limit as several definite integrals

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
Choice 4 first defines the tagged sample point x_i^*, but then drops the star in both x_i = a+i Delta x and the exponent e^{-2x_i}; the same derivation's generic Riemann sum continues to use f(x_i^*).
~~~~

**Correction or proposal**

~~~~text
The Indonesian target consistently writes x_i^* = a+i Delta x and e^{-2x_i^*} in both formats; all values, bounds, and resulting integral remain unchanged.
~~~~

**Evidence**

~~~~text
Restoring the star keeps the sample-point identifier consistent within the derivation and with the Riemann-sum formula, without changing any numerical or functional content.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0216

## CLP2-SRC-0225

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s1.1.xml and latex/problembook/problems/prob\_s1.1.tex, TikZ diagram in the unlabelled quarter-circle exercise for the integral of sqrt(16-x^2) from 0 to 4

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The integral and curve label specify radius 4, but the plotted curve uses domain 0:3, sqrt(9-x^2), and closes at (3,0).
~~~~

**Correction or proposal**

~~~~text
The Indonesian target plots domain 0:4, sqrt(16-x^2), and closes at (4,0) in both formats, matching the integral, label, and stated answer 4pi.
~~~~

**Evidence**

~~~~text
The source diagram depicts a radius-3 quarter circle under a radius-4 label; aligning its geometry with the exercise corrects an unambiguous visual mathematical inconsistency.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0225

## CLP2-SRC-0230

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s1.1.xml and latex/problembook/problems/prob\_s1.1.tex, answer and solution to exercise p1\_1errornotaylor / 1.1errornotaylor

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
For a positive decreasing function on [a,b], the source gives the upper-minus-lower gap as [f(b)-f(a)](b-a)/n and propagates that negative quantity into the rectangle count, even though f(a)>=f(b) and the prose explicitly asks for the larger estimate minus the smaller.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target consistently uses [f(a)-f(b)](b-a)/n, height f(a)-f(b), and n>=100[f(a)-f(b)](b-a) in both formats; the method, hypotheses, diagrams, and 0.01 tolerance remain unchanged.
~~~~

**Evidence**

~~~~text
Reversing the function-value difference makes the error width nonnegative and matches the left-upper/right-lower geometry for a decreasing function.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0230

## CLP2-SRC-0220

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s1.1.xml and latex/problembook/problems/prob\_s1.1.tex, explanatory paragraph of the unlabelled exercise evaluating the integral of x for a&lt;=b&lt;=0

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
After identifying the trapezoid heights as |a| and |b|, the source says 'since these are both negative'; absolute values are never negative, and the stated bounds only guarantee that a and b are nonpositive.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target says that a and b are both nonpositive, hence |a|=-a and |b|=-b, in both formats.
~~~~

**Evidence**

~~~~text
This corrects both the referent and the strictness of the sign claim while preserving the trapezoid geometry and integral value.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0220

## CLP2-SRC-0219

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s1.1.xml and latex/problembook/problems/prob\_s1.1.tex, final explanatory paragraph of the unlabelled RQS exercise evaluating the integral of \|t-1\| from -3 to 5

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The negative branch explanation says 'when t=1 is negative (that is, when t<1)', although the quantity whose sign controls |t-1| is t-1, not the equation t=1.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target says 'ketika t-1 bernilai negatif (yakni ketika t<1)' in both formats; the piecewise function and integral remain unchanged.
~~~~

**Evidence**

~~~~text
Replacing t=1 with t-1 resolves the direct logical contradiction and correctly identifies the argument of the absolute value.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0219

## CLP2-SRC-0224

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s1.1.xml and latex/problembook/problems/prob\_s1.1.tex, final explanatory paragraph of the unlabelled exercise evaluating the integral of x for a&lt;=b&lt;=0

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source says b>a when simplifying |a-b| to b-a, although the hypothesis permits a=b.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target says b>=a, so |a-b|=b-a, in both formats.
~~~~

**Evidence**

~~~~text
This restores the equality case explicitly allowed by the exercise while leaving the formula and geometric argument unchanged.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0224

## CLP2-SRC-0218

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s1.1.xml and latex/problembook/problems/prob\_s1.1.tex, first sentence of the solution to exercise p1\_1geoma / 1.1geoma

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The word 'substitution' is misspelled 'subsitution' in both native formats.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target uses the correctly spelled term 'substitusi' in both formats.
~~~~

**Evidence**

~~~~text
This is a direct typographical correction with no change to the substitution x=r^3 or any mathematics.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0218

## CLP2-SRC-0217

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s1.1.xml and latex/problembook/problems/prob\_s1.1.tex, hint of exercise p1\_1geoma / 1.1geoma

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The English verb is typeset as 're--write', inserting an en dash into the word rather than spelling 'rewrite'.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target uses the natural phrase 'tuliskan kembali' in both formats.
~~~~

**Evidence**

~~~~text
This removes an unambiguous source typographical error while preserving the instruction to rewrite the sum in terms of x.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0217

## CLP2-SRC-0215

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s1.1.xml and latex/problembook/problems/prob\_s1.1.tex, hint of the 2012A/2014D exercise expressing lim R\_n as a definite integral

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The function notation in the phrase asking the reader to guess f(x is missing its closing parenthesis in both native formats.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target writes the complete function notation f(x) in both formats; all other formulas and the intended hint remain unchanged.
~~~~

**Evidence**

~~~~text
Balancing the function-argument delimiter restores syntactically complete mathematical notation without changing the identified integrand, bounds, or limit.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0215

## CLP2-SRC-0214

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s1.1.xml and latex/problembook/problems/prob\_s1.1.tex, hint of the 2016Q1 exercise expressing an exponential-cosine limit as a definite integral

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The function notation in the phrase asking the reader to guess f(x is missing its closing parenthesis in both native formats.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target writes the complete function notation f(x) in both formats; all other formulas and the intended hint remain unchanged.
~~~~

**Evidence**

~~~~text
Balancing the function-argument delimiter restores syntactically complete mathematical notation without changing the identified integrand, bounds, or solution.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0214

## CLP2-SRC-0212

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s1.1.xml and latex/problembook/problems/prob\_s1.1.tex, hint of the 2016Q1 exercise identifying a right-Riemann-sum limit with sine squared

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The function notation in the phrase asking the reader to guess Delta x and f(x is missing its closing parenthesis in both native formats.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target writes the complete function notation f(x) in both formats; all other formulas and the intended hint remain unchanged.
~~~~

**Evidence**

~~~~text
Balancing the function-argument delimiter restores syntactically complete mathematical notation without changing the requested function or solution.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0212

## CLP2-SRC-0213

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s1.1.xml and latex/problembook/problems/prob\_s1.1.tex, hint of the M105 2102A exercise identifying a right-Riemann-sum integrand

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The function notation in the phrase asking the reader to guess Delta x and f(x is missing its closing parenthesis in both native formats.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target writes the complete function notation f(x) in both formats; all other formulas and the intended hint remain unchanged.
~~~~

**Evidence**

~~~~text
Balancing the function-argument delimiter restores syntactically complete mathematical notation without changing the requested integrand or solution.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0213

## CLP2-SRC-0231

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s1.1.xml and latex/problembook/problems/prob\_s1.1.tex, hint to the final unlabelled Application exercise comparing left, right, and midpoint Riemann sums for a linear function

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The hint says to first examine a single triangle from each Riemann sum, although every sum and the ensuing proof use rectangles.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target says to examine one rectangle from each sum in both formats; the suggested proof strategy is otherwise unchanged.
~~~~

**Evidence**

~~~~text
Replacing triangle by rectangle repairs the unambiguous geometric-object mismatch and aligns the hint with the exercise definition and solution.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0231

## CLP2-SRC-0227

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s1.1.xml and latex/problembook/problems/prob\_s1.1.tex, l'Hopital explanation in the solution to exercise p1\_1\_2x / 1.1\_2x

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source recalls d(2^x)/dx = 2^x log x and describes log x, although the derivative of a fixed-base exponential is 2^x log 2 and the following calculation correctly uses log 2.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target states d(2^x)/dx = 2^x log 2 and describes log 2 (also ln 2) in both formats; every limit step and final answer remain unchanged.
~~~~

**Evidence**

~~~~text
Replacing the variable logarithm by the fixed-base factor corrects an unambiguous derivative error and makes the prose agree with the displayed differentiation immediately below it.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0227

## CLP2-SRC-0229

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s1.1.xml and latex/problembook/problems/prob\_s1.1.tex, l'Hopital explanation in the solution to the two-part base-10/base-c Application exercise

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source recalls d(10^x)/dx = 10^x log x and describes log x, although the fixed-base derivative is 10^x log 10 and the displayed differentiation immediately below correctly uses log 10.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target states d(10^x)/dx = 10^x log 10 and describes log 10 (also ln 10) in both formats; all limit steps and answers remain unchanged.
~~~~

**Evidence**

~~~~text
Replacing the variable logarithm by the fixed-base factor corrects the derivative and makes the prose agree with the calculation it introduces.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0229

## CLP2-SRC-0232

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s1.1.xml and latex/problembook/problems/prob\_s1.1.tex, midpoint-rectangle bullet in the solution to the final unlabelled Application exercise

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
After correctly deriving the midpoint height mx+c+(1/2)mw, the source gives its area as w(mx+c+(1/2)w), dropping the factor m; the displayed identity immediately below restores m.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target gives the area as w(mx+c+(1/2)mw) in both formats, consistent with the derived height and following identity.
~~~~

**Evidence**

~~~~text
Restoring the missing factor m corrects an unambiguous algebraic omission without changing the argument or conclusion.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0232
