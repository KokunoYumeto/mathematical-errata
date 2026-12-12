# CLP-2 · Integral Calculus

Joel Feldman, Andrew Rechnitzer and Elyse Yeager

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

120 proposed

## CLP2-SRC-0563

**Proposed** · corrected\_in\_target\_not\_reported

Appendix F paired Euler/Euler-2step numerical example

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
Subscripts use periods and the surrounding text defines E as a magnitude.
~~~~

**Correction or proposal**

~~~~text
Use A_{1,n+1}, A_{2,n+1}, and E=|A1-A2|.
~~~~

**Evidence**

~~~~text
This restores the established index punctuation and nonnegative error magnitude.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0563

## CLP2-SRC-0562

**Proposed** · corrected\_in\_target\_not\_reported

Appendix F paired Euler/Euler-2step signed local-error chain and E5/E6

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The expansions and subtraction switch away from the declared exact-minus-approximation convention.
~~~~

**Correction or proposal**

~~~~text
Use A1=phi-Kh^2, A2=phi-(1/2)Kh^2, A2-A1=(1/2)Kh^2, the corresponding correction sign, and minus signs in E5/E6.
~~~~

**Evidence**

~~~~text
All expressions then follow one declared signed-error convention and preserve the Richardson value 2A2-A1.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0562

## CLP2-SRC-0566

**Proposed** · corrected\_in\_target\_not\_reported

Appendix F paired Fehlberg and Kutta-Merson signed-error discussion

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
Later formulas switch to approximation-minus-exact without declaring a new convention.
~~~~

**Correction or proposal**

~~~~text
Keep exact-minus-approximation; use A1-A2=-(5/720)Kh^5, K=720(A2-A1)/(5h^5), E=(A2-A1)/5, and accept y_{n+1}=A2+E; apply the corresponding Fehlberg sign.
~~~~

**Evidence**

~~~~text
The synchronized signs follow the formal convention and leave the corrected numerical value unchanged.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0566

## CLP2-SRC-0558

**Proposed** · corrected\_in\_target\_not\_reported

Appendix F paired Runge-Kutta worked calculation

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The substitution uses 3.4631923 although k_{3,1}=3.1631923 and the printed result uses the latter.
~~~~

**Correction or proposal**

~~~~text
Use 3.1631923 in the substitution in both formats.
~~~~

**Evidence**

~~~~text
Direct arithmetic and the preceding stage value determine the operand.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0558

## CLP2-SRC-0565

**Proposed** · corrected\_in\_target\_not\_reported

Appendix F paired adaptive error-rate heuristic

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
A nonnegative rate is approximated by Kh/2.
~~~~

**Correction or proposal**

~~~~text
Use |K|h/2.
~~~~

**Evidence**

~~~~text
The left side is defined through an absolute value.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0565

## CLP2-SRC-0567

**Proposed** · corrected\_in\_target\_not\_reported

Appendix F paired adaptive-controller boundary cases

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
Strict comparisons omit r=epsilon and accepted-step formulas divide by r when r=0.
~~~~

**Correction or proposal**

~~~~text
Reject iff r>epsilon; accept iff 0<=r<=epsilon; for r=0 accept and set h_new=h; otherwise use the positive-r formula.
~~~~

**Evidence**

~~~~text
This makes every controller total without adding the optional growth-cap redesign.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0567

## CLP2-SRC-0564

**Proposed** · corrected\_in\_target\_not\_reported

Appendix F paired adaptive-controller explanation

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The explanatory inequality reverses epsilon/r to r/epsilon.
~~~~

**Correction or proposal**

~~~~text
For 0<r<epsilon, use (epsilon/r)h>h and state that the 0.9-scaled update grows exactly when r<0.9 epsilon.
~~~~

**Evidence**

~~~~text
This matches the actual controller formula and its precise growth threshold.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0564

## CLP2-SRC-0559

**Proposed** · corrected\_in\_target\_not\_reported

Appendix F paired error-log derivation

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
Logs are applied to signed errors/differences and the intercept is treated as signed K.
~~~~

**Correction or proposal**

~~~~text
Use absolute values, recover |K| from the intercept, and recover sign(K) separately from the observed difference.
~~~~

**Evidence**

~~~~text
Real logarithms require magnitudes because K is not assumed positive.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0559

## CLP2-SRC-0560

**Proposed** · corrected\_in\_target\_not\_reported

Appendix F paired mean-value-theorem global-error chain

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
A magnitude is equated to an unbarred signed difference.
~~~~

**Correction or proposal**

~~~~text
Keep absolute-value bars around the F_{t_n} difference.
~~~~

**Evidence**

~~~~text
This is the exact mean-value-theorem magnitude identity used by the following bound.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0560

## CLP2-SRC-0561

**Proposed** · corrected\_in\_target\_not\_reported

Appendix F paired variable-step time notation

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The text mixes t_0+nh and y(t+(n+1)h), which is invalid for varying prior steps.
~~~~

**Correction or proposal**

~~~~text
Use y_n approximately y(t_n) and y_{n+1} approximately y(t_{n+1}), with t_{n+1}=t_n+h.
~~~~

**Evidence**

~~~~text
The current trial h does not encode all preceding variable step sizes.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0561

## CLP2-SRC-0207

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.1.tex and pretext/problems/prob\_s1.1.xml, solution of exercise concept\_int\_b

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The solution says merely that interval endpoints are integer multiples of pi and then concludes all midpoint y-values are 1 or -1. That conclusion fails, for example, on [0,2pi], whose midpoint value is sin(pi)=0.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target states the condition actually used by both examples: subintervals have width pi and endpoints at integer multiples of pi; their midpoint sine values then alternate between 1 and -1.
~~~~

**Evidence**

~~~~text
Endpoint multiples alone are insufficient. Adding the source's implicit width-pi condition makes the stated midpoint-value conclusion exact and leaves both supplied examples and all Riemann sums unchanged.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0207

## CLP2-SRC-0206

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.1.tex and pretext/problems/prob\_s1.1.xml, solution of the decreasing-function Riemann-sum exercise immediately before concept\_int\_b

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The solution calls integral_0^5 f(x) dx the 'actual area' although the only assumption is that f is decreasing; f is not assumed nonnegative, so the integral may be a signed value rather than geometric area.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target calls it the actual value of the integral in both formats, while preserving the right-sum < integral < left-sum comparison.
~~~~

**Evidence**

~~~~text
A decreasing function on a compact interval is integrable, but without f>=0 its definite integral need not equal an unsigned geometric area. 'Integral value' is valid in every case covered by the question.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0206

## CLP2-SRC-0208

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.1.tex and pretext/problems/prob\_s1.1.xml, solution part (c) of exercise p1\_1sigmaa / 1.1sigmaa

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
After identifying 2i+1 as an expression generating odd numbers, the source calls 2i+5 'the index'; the index remains i, while 2i+5 is another summand expression.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target calls 2i+5 an expression in both formats and leaves every index, bound, and sigma formula unchanged.
~~~~

**Evidence**

~~~~text
This is a terminology correction: confusing the summand expression with its index misidentifies the parts of sigma notation.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0208

## CLP2-SRC-0209

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.1.tex, Solution 1 for part (b) of the exercise evaluating four finite sums immediately before p1\_1sigmab

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The phrase 'dot-dot-dot' opens with TeX double backticks but closes with a straight double quote, while the paired PreTeXt source has a well-formed q element.
~~~~

**Correction or proposal**

~~~~text
The Indonesian LaTeX target translates the phrase as 'titik-titik' and closes it with matching TeX double apostrophes.
~~~~

**Evidence**

~~~~text
Matching quotation delimiters restores the intended typography without changing the described expansion or any mathematics.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0209

## CLP2-SRC-0205

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.1.tex, closing remark of exercise concept\_int\_a

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The quoted example range opens with TeX double backticks but closes with a straight double quote after the period, producing mismatched quotation punctuation; the paired PreTeXt source uses a well-formed q element.
~~~~

**Correction or proposal**

~~~~text
The Indonesian LaTeX target closes the translated quotation with the matching TeX double apostrophes.
~~~~

**Evidence**

~~~~text
Matching quotation delimiters restores the intended typography without changing the statement's content.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0205

## CLP2-SRC-0211

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.1.tex, final sentence of the unlabelled tangent left-Riemann-sum exercise immediately after 1.1RiemannInterp

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The quoted word 'trivial' opens with TeX double backticks but closes with a straight double quote, while the paired PreTeXt source uses a well-formed q element.
~~~~

**Correction or proposal**

~~~~text
The Indonesian LaTeX target retains the mathematical term 'trivial' and closes it with matching TeX double apostrophes.
~~~~

**Evidence**

~~~~text
Matching quotation delimiters restores the intended typography without changing the zero-height first rectangle or any mathematics.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0211

## CLP2-SRC-0210

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.1.tex, solution of exercise 1.1Riemanna / p1\_1Riemanna

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The quoted word 'trivial' opens with TeX double backticks but closes with a straight double quote, while the paired PreTeXt source uses a well-formed q element.
~~~~

**Correction or proposal**

~~~~text
The Indonesian LaTeX target retains the translated mathematical term 'trivial' and closes it with matching TeX double apostrophes.
~~~~

**Evidence**

~~~~text
Matching quotation delimiters restores the intended typography without changing the rectangle interpretation or any mathematics.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0210

## CLP2-SRC-0201

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.10.tex and pretext/problems/prob\_s1.10.xml, Method 2 rewrite of the rationalized integrand in Application exercise prob\_s1\_10\_sqrt1ex / prob\_s1.10:sqrt1ex

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The expression is written as integral 2 plus 2/(w^2-1) dw without grouping, making the scope of the integral typographically ambiguous and unlike the identical correctly grouped expression in Method 1.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target groups the full integrand as integral (2 + 2/(w^2-1)) dw in both formats.
~~~~

**Evidence**

~~~~text
Both terms arise from the single quotient 2w^2/(w^2-1) and must remain inside the integral. Explicit grouping restores the intended scope and matches the following decomposition row.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0201

## CLP2-SRC-0176

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.10.tex and pretext/problems/prob\_s1.10.xml, answer and final display of the 2016A procedural exercise

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The solution first fixes C as the partial-fraction coefficient C=0 and then reuses +C for an arbitrary integration constant.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target retains the partial-fraction coefficient C and denotes the arbitrary integration constant by K in both the answer and final display.
~~~~

**Evidence**

~~~~text
The source assigns two incompatible meanings to C in one solution. Renaming only the integration constant makes the decomposition and antiderivative notation unambiguous without changing either formula's value.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0176

## CLP2-SRC-0200

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.10.tex and pretext/problems/prob\_s1.10.xml, answer and final four integration rows of the unlabeled exponential Application exercise

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The partial-fraction coefficient C is fixed as C=-1, then the same symbol +C is reused for the arbitrary integration constant in the answer and four final antiderivative formulas.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target retains coefficient C and uses K only for the integration constant in the answer and the four final integration rows.
~~~~

**Evidence**

~~~~text
The source assigns incompatible meanings to C within one solution. Renaming only the arbitrary constant removes the ambiguity without changing the decomposition or antiderivative.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0200

## CLP2-SRC-0186

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.10.tex and pretext/problems/prob\_s1.10.xml, answer and final integration row of the ninth active procedural exercise

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The solution fixes C as the partial-fraction coefficient C=0 and then reuses +C as the arbitrary integration constant in the answer and final antiderivative formula.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target retains coefficient C and uses K for the integration constant in the answer and final integration row.
~~~~

**Evidence**

~~~~text
The source assigns incompatible meanings to C in one solution. Renaming only the integration constant removes the ambiguity without changing the decomposition or antiderivative.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0186

## CLP2-SRC-0184

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.10.tex and pretext/problems/prob\_s1.10.xml, answer and final two integration rows of the eighth active procedural exercise

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The solution fixes C as the partial-fraction coefficient C=0 and then reuses +C as the arbitrary integration constant in three antiderivative formulas.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target retains coefficient C and uses K for the integration constant in the answer and both final integration rows.
~~~~

**Evidence**

~~~~text
The source assigns incompatible meanings to C in one solution. Renaming only the integration constant removes the ambiguity without changing the decomposition or antiderivative.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0184

## CLP2-SRC-0188

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.10.tex and pretext/problems/prob\_s1.10.xml, answer and final two integration rows of the tenth active procedural exercise

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The solution fixes C as the partial-fraction coefficient C=3 and then reuses +C as the arbitrary integration constant in the answer and two final antiderivative formulas.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target retains coefficient C and uses K for the integration constant in the answer and both final integration rows.
~~~~

**Evidence**

~~~~text
The source assigns incompatible meanings to C in one solution. Renaming only the integration constant removes the ambiguity without changing the decomposition or antiderivative.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0188

## CLP2-SRC-0197

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.10.tex and pretext/problems/prob\_s1.10.xml, answer and solution of Application exercise prob\_s1\_10\_sub1 / prob\_s1.10:sub1

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
A single unqualified integration constant is shown although the integrand is undefined whenever sin(theta)=1, so its real domain has infinitely many connected components.
~~~~

**Correction or proposal**

~~~~text
The Indonesian answer and solution state the exact excluded set pi/2 + 2k pi and allow C to be chosen independently on each component (pi/2+2k pi, pi/2+2(k+1) pi), k in Z.
~~~~

**Evidence**

~~~~text
An antiderivative constant is fixed only on a connected interval. The denominator factors as -(sin(theta)-1)(sin(theta)-2); only sin(theta)=1 is attainable, giving the stated components.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0197

## CLP2-SRC-0181

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.10.tex and pretext/problems/prob\_s1.10.xml, answer and solution of the 2014D procedural exercise

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
A single unqualified integration constant is shown although the integrand's real domain excludes -3 and -2 and has three connected components.
~~~~

**Correction or proposal**

~~~~text
The Indonesian answer and solution state that the formula holds intervalwise and that C may be chosen independently on (-infinity,-3), (-3,-2), and (-2,infinity).
~~~~

**Evidence**

~~~~text
An antiderivative constant is fixed only on a connected interval. Independent constants are required to describe all antiderivatives on the three components of the real domain.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0181

## CLP2-SRC-0177

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.10.tex and pretext/problems/prob\_s1.10.xml, answer and solution of the 2016A procedural exercise

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
A single unqualified integration constant is shown although the integrand's real domain is R without 3, which has two connected components.
~~~~

**Correction or proposal**

~~~~text
The Indonesian answer and solution state that the formula holds intervalwise and that K may be chosen independently on (-infinity,3) and (3,infinity).
~~~~

**Evidence**

~~~~text
An antiderivative constant is fixed only on a connected interval. Independent constants are required to describe all antiderivatives on the disconnected real domain.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0177

## CLP2-SRC-0179

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.10.tex and pretext/problems/prob\_s1.10.xml, answer and solution of the M105 2014A procedural exercise

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
A single unqualified integration constant is shown although the integrand's real domain excludes -2 and 3 and has three connected components.
~~~~

**Correction or proposal**

~~~~text
The Indonesian answer and solution state that the formula holds intervalwise and that C may be chosen independently on (-infinity,-2), (-2,3), and (3,infinity).
~~~~

**Evidence**

~~~~text
An antiderivative constant is fixed only on a connected interval. Independent constants are required to describe all antiderivatives on the three components of the real domain.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0179

## CLP2-SRC-0185

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.10.tex and pretext/problems/prob\_s1.10.xml, answer and solution of the eighth active procedural exercise

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
A single unqualified integration constant is shown although the integrand's real domain excludes 0 and has two connected components.
~~~~

**Correction or proposal**

~~~~text
The Indonesian answer and solution state that the formula holds intervalwise and that K may be chosen independently on (-infinity,0) and (0,infinity).
~~~~

**Evidence**

~~~~text
An antiderivative constant is fixed only on a connected interval. Independent constants are required to describe all antiderivatives on the two components of the real domain.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0185

## CLP2-SRC-0204

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.10.tex and pretext/problems/prob\_s1.10.xml, answer and solution of the final RQS exercise defining F(x)=integral\_1^x 1/(t^2-9) dt

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The displayed logarithmic formula and FTC derivative are stated without restricting x, even though the defining integral has singularities at t=-3 and t=3; the logarithmic expression by itself is finite on disconnected intervals where it does not equal the divergent integral from base point 1.
~~~~

**Correction or proposal**

~~~~text
The Indonesian answer and solution state the exact domain -3<x<3, the component of the integrand's domain containing the base point 1, for both F and F'.
~~~~

**Evidence**

~~~~text
A proper integral from 1 to x exists precisely when the integration path does not cross either singularity. For x outside (-3,3), the defining improper integral crosses t=3 or t=-3 and diverges, so the algebraic log expression is not an extension of the stated F.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0204

## CLP2-SRC-0190

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.10.tex and pretext/problems/prob\_s1.10.xml, answer and solution of the first Application exercise prob\_s1\_10\_trig1 / prob\_s1.10:trig1

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
A single unqualified integration constant is shown although cosecant is undefined at every integer multiple of pi and its real domain has infinitely many connected components.
~~~~

**Correction or proposal**

~~~~text
The Indonesian answer and solution state that the formula holds intervalwise on R minus pi Z and that C may be chosen independently on every component (k pi,(k+1) pi), k in Z.
~~~~

**Evidence**

~~~~text
An antiderivative constant is fixed only on a connected interval. Independent constants are required to describe all antiderivatives across the components of the cosecant domain.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0190

## CLP2-SRC-0187

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.10.tex and pretext/problems/prob\_s1.10.xml, answer and solution of the ninth active procedural exercise

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
A single unqualified integration constant is shown although the integrand's real domain excludes 0 and 1 and has three connected components.
~~~~

**Correction or proposal**

~~~~text
The Indonesian answer and solution state that the formula holds intervalwise and that K may be chosen independently on (-infinity,0), (0,1), and (1,infinity).
~~~~

**Evidence**

~~~~text
An antiderivative constant is fixed only on a connected interval. Independent constants are required to describe all antiderivatives on the three components of the real domain.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0187

## CLP2-SRC-0192

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.10.tex and pretext/problems/prob\_s1.10.xml, answer and solution of the second Application exercise prob\_s1\_10\_trig2 / prob\_s1.10:trig2

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
A single unqualified integration constant is shown although cosecant cubed is undefined at every integer multiple of pi and its real domain has infinitely many connected components.
~~~~

**Correction or proposal**

~~~~text
The Indonesian answer and solution state that the formula holds intervalwise on R minus pi Z and that C may be chosen independently on every component (k pi,(k+1) pi), k in Z.
~~~~

**Evidence**

~~~~text
An antiderivative constant is fixed only on a connected interval. Independent constants are required to describe all antiderivatives across the components of the cosecant-cubed domain.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0192

## CLP2-SRC-0183

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.10.tex and pretext/problems/prob\_s1.10.xml, answer and solution of the seventh active procedural exercise

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
A single unqualified integration constant is shown although the integrand's real domain excludes -1 and 1 and has three connected components.
~~~~

**Correction or proposal**

~~~~text
The Indonesian answer and solution state that the formula holds intervalwise and that C may be chosen independently on (-infinity,-1), (-1,1), and (1,infinity).
~~~~

**Evidence**

~~~~text
An antiderivative constant is fixed only on a connected interval. Independent constants are required to describe all antiderivatives on the three components of the real domain.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0183

## CLP2-SRC-0189

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.10.tex and pretext/problems/prob\_s1.10.xml, answer and solution of the tenth active procedural exercise

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
A single unqualified integration constant is shown although the integrand's real domain excludes -2, 1/2, and 2 and has four connected components.
~~~~

**Correction or proposal**

~~~~text
The Indonesian answer and solution state that the formula holds intervalwise and that K may be chosen independently on (-infinity,-2), (-2,1/2), (1/2,2), and (2,infinity).
~~~~

**Evidence**

~~~~text
An antiderivative constant is fixed only on a connected interval. Independent constants are required to describe all antiderivatives on the four components of the real domain.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0189

## CLP2-SRC-0195

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.10.tex and pretext/problems/prob\_s1.10.xml, answer of Application exercise prob\_s1\_10\_repeatedquad / prob\_s1.10:repeatedquad

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The displayed answer begins with an isolated equality sign, although no left-hand expression precedes it.
~~~~

**Correction or proposal**

~~~~text
The Indonesian answer begins directly with the antiderivative formula, without the orphaned equality sign.
~~~~

**Evidence**

~~~~text
A standalone answer is an expression, not the right-hand side of an omitted equation. Removing the leading equality sign restores a syntactically complete display without changing any mathematical term.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0195

## CLP2-SRC-0174

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.10.tex and pretext/problems/prob\_s1.10.xml, coefficient-comparison sentence in the first active procedural exercise prob\_s1\_10\_xpxto2 / prob\_s1.10:x+x^2

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The sentence says 'if and only of a=1'.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target uses the logically and grammatically correct phrase 'jika dan hanya jika a=1' in both paired sources.
~~~~

**Evidence**

~~~~text
'If and only of' is a typographical error for 'if and only if'; the correction restores the intended biconditional without changing the mathematics.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0174

## CLP2-SRC-0196

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.10.tex and pretext/problems/prob\_s1.10.xml, cosine-power expansion in the unlabeled Application exercise integrating 1/(1+x^2)^3

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The integrand row has an extra closing parenthesis after cos(4 theta), producing mismatched grouping in both paired sources.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target removes the duplicated closing parenthesis so the integrand is grouped as (3/2 + 2 cos(2 theta) + 1/2 cos(4 theta)).
~~~~

**Evidence**

~~~~text
The preceding expansion and following antiderivative require exactly one outer pair of parentheses. Removing the stray delimiter repairs syntax without changing any term or coefficient.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0196

## CLP2-SRC-0182

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.10.tex and pretext/problems/prob\_s1.10.xml, final integration display in the seventh active procedural exercise

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The first alignment relation is malformed as '=&=' in both paired sources.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target uses a single alignment marker and equality, '&=', in both paired displays.
~~~~

**Evidence**

~~~~text
The duplicated equals sign is syntactically malformed and would render an unintended extra equality; the neighboring derivation requires one equality relation.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0182

## CLP2-SRC-0171

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.10.tex and pretext/problems/prob\_s1.10.xml, final zero-remainder remark in the fourth active conceptual exercise

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The remark writes the exact polynomial quotient as x^3+2x+6+0/x.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target writes x^3+2x+6+0/(2x^2+5), retaining the original denominator.
~~~~

**Evidence**

~~~~text
The original rational function is defined at x=0 because 2x^2+5 is positive for every real x, while 0/x is undefined there; using the original denominator preserves the pointwise identity and domain while still displaying a zero rational remainder.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0171

## CLP2-SRC-0180

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.10.tex and pretext/problems/prob\_s1.10.xml, first protocol step in the 2014D procedural exercise

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The prose misspells 'degree' as 'dergee'.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target uses the correctly spelled mathematical term 'derajat' in both paired sources.
~~~~

**Evidence**

~~~~text
'Dergee' is a typographical error. The repair preserves the stated comparison between numerator degree one and denominator degree two.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0180

## CLP2-SRC-0178

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.10.tex and pretext/problems/prob\_s1.10.xml, first protocol step in the M105 2014A procedural exercise

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The prose misspells 'degree' as 'dergee'.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target uses the correctly spelled mathematical term 'derajat' in both paired sources.
~~~~

**Evidence**

~~~~text
'Dergee' is a typographical error. The repair preserves the stated comparison between numerator degree one and denominator degree two.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0178

## CLP2-SRC-0194

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.10.tex and pretext/problems/prob\_s1.10.xml, first row of the final integration display in Application exercise prob\_s1\_10\_quad1 / prob\_s1.10:quad1

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The denominator is repeated as x^4+5x+10x^2, omitting the exponent 3 from the middle term used in the statement and decomposition.
~~~~

**Correction or proposal**

~~~~text
Both Indonesian sources retain the established denominator x^4+5x^3+10x^2 in the integration display.
~~~~

**Evidence**

~~~~text
The missing exponent changes the polynomial and contradicts every surrounding occurrence. Restoring x^3 preserves the integrand carried through the derivation.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0194

## CLP2-SRC-0191

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.10.tex and pretext/problems/prob\_s1.10.xml, hint of the second Application exercise prob\_s1\_10\_trig2 / prob\_s1.10:trig2

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The word 'Question' is misspelled as 'Queston' in both paired sources.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target uses the correctly spelled reference term 'Soal' in both formats.
~~~~

**Evidence**

~~~~text
This is a deterministic typographical repair and does not alter the referenced exercise or its instructional meaning.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0191

## CLP2-SRC-0198

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.10.tex and pretext/problems/prob\_s1.10.xml, hint of the unlabeled Application exercise integrating 1/(e^(2t)+e^t+1)

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The hint tells the reader to multiply by e^x even though the integration variable is t and x has not yet been introduced.
~~~~

**Correction or proposal**

~~~~text
The Indonesian hint uses e^t, consistently with the stated integrand and the subsequent substitution x=e^t.
~~~~

**Evidence**

~~~~text
Multiplying by e^t supplies the differential numerator for x=e^t; e^x is a variable-name typo and gives an unrelated expression.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0198

## CLP2-SRC-0175

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.10.tex and pretext/problems/prob\_s1.10.xml, integer-root setup in part (d) of the fifth active conceptual exercise

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The prose calls -15 the constant term of 2x^4+12x^3-x^2-52x+15.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target identifies the constant term as 15 in both paired sources; the unchanged integer-root candidates remain plus or minus 1, 3, 5, and 15.
~~~~

**Evidence**

~~~~text
The polynomial's constant coefficient is +15. The sign does not change the integer divisors used by the rational-root test, but the stated coefficient itself must be correct.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0175

## CLP2-SRC-0173

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.10.tex and pretext/problems/prob\_s1.10.xml, part (d) fully linear factorization in the answer and closing solution of the fifth active conceptual exercise

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The fully linear factorization omits the leading scalar 2 and writes a product of four monic linear factors for a polynomial with leading coefficient 2.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target places a leading factor 2 before the four linear factors in both the answer and closing solution; the correct intermediate factorization with 2x^2-4x+1 is unchanged.
~~~~

**Evidence**

~~~~text
The source product has leading coefficient 1, not 2; at x=0 it equals 15/2 while the polynomial equals 15. Multiplying the fully linear product by 2 restores both the leading coefficient and the identity.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0173

## CLP2-SRC-0172

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.10.tex and pretext/problems/prob\_s1.10.xml, part (d) integer-root test table in the fifth active conceptual exercise

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The negative-candidate row gives f(-5)=0 and then repeats f(-5) != 0, omitting the stated candidate -15.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target retains f(-5)=0 and changes the duplicated final entry to f(-15) != 0.
~~~~

**Evidence**

~~~~text
The candidates listed immediately above are plus or minus 1, 3, 5, and 15; direct evaluation gives f(-5)=0 and f(-15)=61320, so the repeated label is internally contradictory and omits the required candidate.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0172

## CLP2-SRC-0199

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.10.tex and pretext/problems/prob\_s1.10.xml, substitution intertext for u=(2x+1)/sqrt(3) in the unlabeled exponential Application exercise

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The differential is written as du=2/sqrt(3), omitting the factor dx in both paired sources.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target uses du=(2/sqrt(3)) dx in both formats.
~~~~

**Evidence**

~~~~text
Differentiating u=(2x+1)/sqrt(3) gives du=(2/sqrt(3)) dx. The missing differential factor is required for the following change of variables and coefficient 1/sqrt(3).
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0199

## CLP2-SRC-0203

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.10.tex and pretext/problems/prob\_s1.10.xml, two integration differentials in the solution of the final RQS exercise defining F(x)=integral\_1^x 1/(t^2-9) dt

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
Both displayed partial-fraction integrals are integrated with respect to t but end in dx.
~~~~

**Correction or proposal**

~~~~text
Both Indonesian target formats use dt in those two integrals, consistently with the integration variable t and bounds 1 to x.
~~~~

**Evidence**

~~~~text
The integration variable is t throughout the integrand and antiderivative evaluation; dx is a differential-variable typo.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0203

## CLP2-SRC-0193

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.10.tex and pretext/problems/prob\_s1.10.xml, x=0 coefficient-evaluation display in Application exercise prob\_s1\_10\_quad1 / prob\_s1.10:quad1

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The factor multiplying zero is malformed as '(C(0+D)(0)', with misplaced parentheses that incorrectly place D inside C's argument.
~~~~

**Correction or proposal**

~~~~text
Both Indonesian sources use the intended factor '(C(0)+D)(0)'.
~~~~

**Evidence**

~~~~text
The partial-fraction numerator is Cx+D, so at x=0 the factor is (C(0)+D)(0). The repair restores the already established algebra and balanced grouping without changing the conclusion A=3.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0193

## CLP2-SRC-0202

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.10.tex, solution part (c) of Application exercise 1997D

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The cross-reference sentence contains a commented-out hyperlink fragment followed by two rendered copies of 'CLP-2 text.', producing a duplicated phrase in the LaTeX edition; the paired PreTeXt source has one clean example cross-reference.
~~~~

**Correction or proposal**

~~~~text
The Indonesian LaTeX target retains the exact external example reference once and completes it with a single 'dalam teks CLP-2' phrase.
~~~~

**Evidence**

~~~~text
Removing the duplicate rendered phrase restores one grammatical cross-reference without altering the referenced example, mathematics, or topology.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0202

## CLP2-SRC-0297

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.11.tex, hint to the 2012A exercise beginning I=integral\_1^2 (1/x) dx

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The hint sentence appears before an empty hint environment, so it is rendered outside the hint channel in the LaTeX problem book; the paired PreTeXt source places it correctly inside hint markup.
~~~~

**Correction or proposal**

~~~~text
The Indonesian LaTeX target moves the translated sentence inside the existing hint environment, matching the PreTeXt routing; no reader content is added or removed.
~~~~

**Evidence**

~~~~text
Question-hint-answer-solution topology requires the hint to remain hidden/routed as a hint rather than ordinary prose between the question and hint block.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0297

## CLP2-SRC-0020

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.2.tex and pretext/problems/prob\_s1.2.xml, ellipse-area exercise closing remark

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
For arbitrary positive a and b, the remark says the ellipses are obtained by shrinking horizontally by a and vertically by b.
~~~~

**Correction or proposal**

~~~~text
The target says the horizontal and vertical coordinates are scaled by 1/a and 1/b, respectively.
~~~~

**Evidence**

~~~~text
The map from x²+y²=1 to (ax)²+(by)²=1 is (x,y)↦(x/a,y/b). For 0<a<1 or 0<b<1 this is an expansion, not a shrink, and the scale factors that yield area π/(ab) are 1/a and 1/b.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0020

## CLP2-SRC-0019

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.2.tex and pretext/problems/prob\_s1.2.xml, first application exercise rectangle graphic

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The blue diagram labels the rectangle integral as ∫_{−2}^{2} 5 dx = 5.
~~~~

**Correction or proposal**

~~~~text
The diagram labels it as ∫_{−2}^{2} 5 dx = 20.
~~~~

**Evidence**

~~~~text
A constant height 5 over an interval of width 4 has integral 5·4=20, as the surrounding solution and final answer already state.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0019

## CLP2-SRC-0013

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.2.tex and pretext/problems/prob\_s1.2.xml, first conceptual exercise hint (a)

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The hint asks for the length of the pictured region, although the solution explains that its area is zero because it has no width.
~~~~

**Correction or proposal**

~~~~text
The hint asks for the width of the pictured region.
~~~~

**Evidence**

~~~~text
The bounds are both a, so the relevant geometric dimension is zero horizontal width; the drawn vertical segment may have nonzero length.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0013

## CLP2-SRC-0015

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.2.tex and pretext/problems/prob\_s1.2.xml, hint for the repeated \|2x\| integral exercise

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The hint says the integral was previously treated in Section 1.1 but links to the current Section 1.2 exercise itself (`prob:s1.2_2` / `prob_s1_2_2`).
~~~~

**Correction or proposal**

~~~~text
The target links to the actual earlier Section 1.1 exercise (`1.1defintgeoma` / `p1_1defintgeoma`).
~~~~

**Evidence**

~~~~text
The earlier exercise exists at that identifier and asks for the identical integral; the authority reference is a self-reference inconsistent with its own Section 1.1 description.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0015

## CLP2-SRC-0014

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.2.tex, 2016Q1 solution for integral of 3g−f

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The prose around the preserved commented legacy link contains `in the` both before and after the comment, rendering as `in the in the CLP-2 text`.
~~~~

**Correction or proposal**

~~~~text
The target contains one grammatical Indonesian location phrase, `dalam teks CLP-2`, after the preserved comment.
~~~~

**Evidence**

~~~~text
The repeated phrase is an accidental LaTeX-only copy/edit duplication; the parallel PTX has no duplicate.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0014

## CLP2-SRC-0033

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.3.tex and pretext/problems/prob\_s1.3.xml, 2016Q2 derivative with lower bound cos u

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The exercise requests the derivative of ∫_{cos u}^0 1/(1+t³) dt without a domain qualification.
~~~~

**Correction or proposal**

~~~~text
The target requests it at values of the variable where the integral and derivative are defined.
~~~~

**Evidence**

~~~~text
The integrand has a pole at t=−1. Since cos u can equal −1, the definite integral and the displayed derivative formula are not defined at every real u; away from those points the stated answer is valid.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0033

## CLP2-SRC-0034

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.3.tex and pretext/problems/prob\_s1.3.xml, M121 2000A recovery-of-f exercise

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The exercise asks to find f from x²=1+∫_1^x f(t)dt without any regularity assumption, then differentiates the integral pointwise by FTC Part 1.
~~~~

**Correction or proposal**

~~~~text
The target asks for the continuous function f satisfying the identity.
~~~~

**Evidence**

~~~~text
Continuity is the hypothesis that makes FTC Part 1 yield f(x) pointwise for every x. Without it, an integrable function can differ from 2x on a measure-zero set while having the same indefinite integral.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0034

## CLP2-SRC-0036

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.3.tex and pretext/problems/prob\_s1.3.xml, M121 2012A and 2014D solution openings

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
Each solution begins with the incomplete fragment 'Define / with / G(y)=...', omitting what is being defined before 'with'.
~~~~

**Correction or proposal**

~~~~text
The target says to name the function on the left side of the following calculation F and use the displayed auxiliary function G.
~~~~

**Evidence**

~~~~text
The subsequent aligned calculation uses F(x) without otherwise defining it. The repaired sentence supplies the missing grammatical and mathematical referent while leaving every formula unchanged.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0036

## CLP2-SRC-0041

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.3.tex and pretext/problems/prob\_s1.3.xml, antiderivative-table exercise solution

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The reader-facing word antideriative is misspelled.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target uses the correctly spelled term antiturunan.
~~~~

**Evidence**

~~~~text
This is an unambiguous reader-facing typographical error in both authority formats.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0041

## CLP2-SRC-0031

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.3.tex and pretext/problems/prob\_s1.3.xml, arcsine antiderivative exercise

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The indefinite integral ∫1/√(2−x²) dx is requested without a domain qualification.
~~~~

**Correction or proposal**

~~~~text
The target asks for the antiderivative on an interval where the integrand is defined as a real function.
~~~~

**Evidence**

~~~~text
The real integrand is finite only for |x|<√2. An antiderivative is an interval-wise object, and the formula shown in the answer applies on intervals inside that domain.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0031

## CLP2-SRC-0027

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.3.tex and pretext/problems/prob\_s1.3.xml, continuous-zero-integral exercise closing aside

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The example defines f(t) but writes its piecewise cases using x≠0 and x=0.
~~~~

**Correction or proposal**

~~~~text
The target writes the piecewise cases using t≠0 and t=0.
~~~~

**Evidence**

~~~~text
The displayed function's input variable is t. Using x in the cases introduces a different free variable and fails to specify f(t) consistently with the surrounding integral notation.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0027

## CLP2-SRC-0028

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.3.tex and pretext/problems/prob\_s1.3.xml, exercise p1\_3\_inttablea

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The exercise calls a merely 'some constant' in an identity involving log(ax), without requiring a≠0 or restricting to the real domain ax>0.
~~~~

**Correction or proposal**

~~~~text
The target requires a to be a nonzero constant and states that the identity is considered on each interval of its real domain.
~~~~

**Evidence**

~~~~text
For a=0, log(ax) is nowhere defined. For nonzero a, the differentiation and antiderivative identity are valid only where ax>0; antiderivatives are interval-wise statements.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0028

## CLP2-SRC-0030

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.3.tex and pretext/problems/prob\_s1.3.xml, exercise p1\_3\_inttableb

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The square-root/logarithmic antiderivative is presented for an arbitrary constant a without a real-domain qualification.
~~~~

**Correction or proposal**

~~~~text
The target states that the calculation is on each interval where all displayed expressions are defined as real functions.
~~~~

**Evidence**

~~~~text
The individual square roots √x and √(a+x), their denominators, and the logarithm impose domain restrictions. An antiderivative identity is valid only on open intervals satisfying those restrictions.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0030

## CLP2-SRC-0037

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.3.tex and pretext/problems/prob\_s1.3.xml, final graph-sketch exercise

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The prose places positive inflection abscissae near 2.5 and 4; the diagrams mark them at (2.25,-0.57) and (4,0.5), and omit the inflection at the origin.
~~~~

**Correction or proposal**

~~~~text
The target uses the recomputed positive inflection abscissae x≈2.22 and x≈4.16, marks the corresponding points near (2.22,-0.54) and (4.16,1.07), reflects them by odd symmetry, and marks the origin.
~~~~

**Evidence**

~~~~text
For the plotted f(x)=((x²/3)+1)cos(1.57x)/2, inflection points of F occur where F''=f' changes sign. Numerically these are x≈0, ±2.21926457, and ±4.16451261; the plotted antiderivative gives F(2.21926457)≈-0.53639749 and F(4.16451261)≈1.06816446. The authority's second point is substantially misplaced and the origin is missing.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0037

## CLP2-SRC-0044

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.3.tex and pretext/problems/prob\_s1.3.xml, final graph-sketch exercise first-lobe paragraph

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The parenthetical beginning with from x=0 to x=1 lacks its closing parenthesis.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target closes the parenthetical before continuing the sentence.
~~~~

**Evidence**

~~~~text
The unmatched reader-facing parenthesis is an unambiguous punctuation error in both formats.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0044

## CLP2-SRC-0040

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.3.tex and pretext/problems/prob\_s1.3.xml, final parity exercise optional proof

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The proof defines G(x)=∫₀ˣg(t)dt and invokes FTC Part 1 for an arbitrary odd g, without assuming continuity or another sufficient FTC hypothesis.
~~~~

**Correction or proposal**

~~~~text
The target proves the stronger intended result directly: on a zero-symmetric interval, for any antiderivative H of odd g, Q(x)=H(x)−H(−x) has derivative g(x)+g(−x)=0 and Q(0)=0, hence H is even.
~~~~

**Evidence**

~~~~text
An arbitrary odd function need not satisfy the continuity hypothesis used by the cited FTC statement. The direct derivative proof requires only the already-implied existence of an antiderivative and makes the necessary symmetric-interval domain explicit.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0040

## CLP2-SRC-0023

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.3.tex and pretext/problems/prob\_s1.3.xml, first true-or-false exercise part (a)

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The statement assumes only that f is continuous on [1,π] and differentiable on (1,π), then concludes ∫f'=f(π)−f(1) and labels it true by FTC Part 2.
~~~~

**Correction or proposal**

~~~~text
The target assumes f is differentiable on an open interval containing [1,π] and its derivative f' is continuous there.
~~~~

**Evidence**

~~~~text
A derivative need not be Riemann integrable, let alone continuous, under the source hypotheses, so the displayed integral may not exist and FTC Part 2 cannot be invoked. Continuity of f' supplies the theorem's missing hypothesis while preserving the intended true answer.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0023

## CLP2-SRC-0042

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.3.tex and pretext/problems/prob\_s1.3.xml, graph-derivative application

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
Two reader-facing sentences say a function increases all x>1, omitting the preposition for.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target states the interval condition grammatically and completely.
~~~~

**Evidence**

~~~~text
The missing preposition is an unambiguous prose typo repeated in both formats; the mathematical condition is preserved.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0042

## CLP2-SRC-0024

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.3.tex and pretext/problems/prob\_s1.3.xml, solution to first true-or-false exercise part (a)

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The theorem label is misspelled 'Thereom'.
~~~~

**Correction or proposal**

~~~~text
The target uses 'Teorema' as the localized correctly spelled label.
~~~~

**Evidence**

~~~~text
This is a determined reader-visible typographical error in both authority formats.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0024

## CLP2-SRC-0025

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.3.tex and pretext/problems/prob\_s1.3.xml, solution to first true-or-false exercise part (b)

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
After saying the expression makes no sense, the solution says the integrand is strictly positive, so 'the integral has to be strictly positive,' then calls it +∞.
~~~~

**Correction or proposal**

~~~~text
The target says the ordinary definite integral is not defined, the integrand is positive wherever defined, and the corresponding improper integral diverges to +∞.
~~~~

**Evidence**

~~~~text
The expression is not a finite real-valued Riemann integral; +∞ describes divergence of the improper integral, not a strictly positive ordinary integral. The target keeps the intended diagnosis while separating those notions.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0025

## CLP2-SRC-0026

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.3.tex and pretext/problems/prob\_s1.3.xml, solution to the log(x²) antiderivative question

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The check rewrites log(x²) as 2 log x without restricting to x>0.
~~~~

**Correction or proposal**

~~~~text
The target rewrites log(x²) as 2 log|x| before differentiating.
~~~~

**Evidence**

~~~~text
For every real x≠0, log(x²)=2 log|x|. The authority identity 2 log x is undefined for x<0, even though the exercise concerns 1/x² on both components of its natural domain.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0026

## CLP2-SRC-0032

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.3.tex and pretext/problems/prob\_s1.3.xml, tan² antiderivative exercise

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The indefinite integral ∫tan²x dx is requested without acknowledging the integrand's poles.
~~~~

**Correction or proposal**

~~~~text
The target asks for the antiderivative on each interval where the integrand is defined.
~~~~

**Evidence**

~~~~text
tan²x and tan x−x are defined only between consecutive zeros of cos x; the arbitrary constant may differ on disconnected components, so the identity is properly stated interval by interval.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0032

## CLP2-SRC-0029

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.3.tex and pretext/problems/prob\_s1.3.xml, third antiderivative-table exercise

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The logarithmic formula for ∫1/√(x²+a²) dx is stated for an arbitrary constant a.
~~~~

**Correction or proposal**

~~~~text
The target requires the given constant a to be nonzero.
~~~~

**Evidence**

~~~~text
When a=0, the integrand is 1/|x|, but log|x+√(x²)| is undefined for x<0, so the displayed expression is not an antiderivative on that real-domain component. For real a≠0 the formula is well-defined and differentiates correctly.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0029

## CLP2-SRC-0043

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.3.tex and pretext/problems/prob\_s1.3.xml, trigonometric signed-area exercise

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The reader-facing phrase says the first lobe runs from to 0 to π.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target states that the lobe runs from 0 to π.
~~~~

**Evidence**

~~~~text
The duplicated preposition is an unambiguous reader-facing typo in both formats.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0043

## CLP2-SRC-0045

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.3.tex and pretext/problems/prob\_s1.3.xml, two-students antiderivative exercise solution

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The reader-facing word anditerivative is misspelled.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target uses the correctly spelled term antiturunan.
~~~~

**Evidence**

~~~~text
This is an unambiguous reader-facing typographical error in both authority formats.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0045

## CLP2-SRC-0035

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.3.tex, M121 2012A derivative-with-two-bounds exercise

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The displayed derivative closes math mode before \bigg\}, leaving the closing delimiter outside math and then reopening a stray dollar after it.
~~~~

**Correction or proposal**

~~~~text
The closing \bigg\} is kept inside the single balanced math span.
~~~~

**Evidence**

~~~~text
The authority has malformed TeX delimiter placement; the PreTeXt counterpart confirms the intended formula and delimiter order.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0035

## CLP2-SRC-0046

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.3.tex, two-students antiderivative exercise solution

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The TeX quotation around +C opens with two backticks but closes with a single straight double quote.
~~~~

**Correction or proposal**

~~~~text
The target closes the TeX quotation with two apostrophes.
~~~~

**Evidence**

~~~~text
The authority delimiter pair is mismatched and can render incorrect quotation marks; the repair is TeX-only and leaves the quoted mathematics unchanged.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0046

## CLP2-SRC-0063

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.4.tex and pretext/problems/prob\_s1.4.xml, 2016A application exercise first solution

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source says 'is a antiderivative for', with an incorrect article and preposition.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target naturally states that the displayed function is an antiderivative of the integrand.
~~~~

**Evidence**

~~~~text
This is an unambiguous English grammar error; the mathematical formula is unchanged.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0063

## CLP2-SRC-0059

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.4.tex and pretext/problems/prob\_s1.4.xml, 2016A conceptual substitution exercise

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The exercise gives no regularity hypothesis on f and divides by cos(x) at the endpoint x=π/2, where cos(x)=0, before merely noting that the transformed integral is improper.
~~~~

**Correction or proposal**

~~~~text
The target assumes f continuous on [0,1] and explicitly interprets the division and substitution first on [0,b] with b<π/2, followed by the left-hand limit b→π/2.
~~~~

**Evidence**

~~~~text
The qualification makes the endpoint substitution rigorous and ensures the displayed improper integral exists, while preserving the intended transformed integral and answer.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0059

## CLP2-SRC-0061

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.4.tex and pretext/problems/prob\_s1.4.xml, 2016Q2 square-root procedural exercise

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source gives a real antiderivative for (x²-4)x/sqrt(4-x²) without stating the domain, although the denominator is real and nonzero only for -2<x<2.
~~~~

**Correction or proposal**

~~~~text
The target states the problem, answer, and substitution on -2<x<2.
~~~~

**Evidence**

~~~~text
The interval qualification is required for the real-valued integrand and makes the extracted exercise self-contained; the formula is unchanged.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0061

## CLP2-SRC-0060

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.4.tex and pretext/problems/prob\_s1.4.xml, M121 2014A procedural exercise

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source presents the antiderivative of x²/(x³+1)^101 without excluding x=-1, where the integrand and formula are undefined.
~~~~

**Correction or proposal**

~~~~text
The target states the antiderivative on each interval that does not contain x=-1.
~~~~

**Evidence**

~~~~text
An antiderivative is defined on intervals contained in the integrand's domain; the constants may be chosen independently on the two connected components.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0060

## CLP2-SRC-0065

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.4.tex and pretext/problems/prob\_s1.4.xml, exponential application exercise hint

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
After rearranging the integrand, the hint asks what function it 'looks like the antiderivative of', reversing the intended recognition step.
~~~~

**Correction or proposal**

~~~~text
The target asks which familiar function has a derivative resembling the rearranged integrand.
~~~~

**Evidence**

~~~~text
The learner is meant to recognize the derivative of arctan(e^x), not claim the integrand is itself an antiderivative of that function.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0065

## CLP2-SRC-0067

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.4.tex and pretext/problems/prob\_s1.4.xml, final application Riemann-sum exercise

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The identity is posed without hypotheses on a, b, or f, and the geometric explanation calls the rectangle products ordinary areas even when f may be negative.
~~~~

**Correction or proposal**

~~~~text
The target assumes a<b and f Riemann-integrable on [2a,2b], and describes corresponding terms as equal signed-area contributions.
~~~~

**Evidence**

~~~~text
These hypotheses make both definite integrals and right Riemann sums well-defined; signed contributions preserve the argument without adding an unnecessary nonnegativity assumption.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0067

## CLP2-SRC-0058

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.4.tex and pretext/problems/prob\_s1.4.xml, final conceptual exercise remark

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
Two concluding displays integrate f'(g(x))g'(x) with respect to t even though the integrand and all preceding work use x as the bound variable.
~~~~

**Correction or proposal**

~~~~text
Both displays use dx.
~~~~

**Evidence**

~~~~text
The differential must match the bound variable x; dt leaves x free and does not express the antiderivative established in the preceding lines.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0058

## CLP2-SRC-0062

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.4.tex and pretext/problems/prob\_s1.4.xml, final procedural exercise

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source gives an antiderivative containing sqrt(log x) and divides by sqrt(log x) without stating a real domain.
~~~~

**Correction or proposal**

~~~~text
The target scopes the exercise and answer to x>1; Solution 1 repeats that condition explicitly, and Solution 2 inherits the same exercise-level domain.
~~~~

**Evidence**

~~~~text
For real variables, sqrt(log x) requires x≥1 and the displayed integrand is undefined at x=1, so its real domain is x>1.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0062

## CLP2-SRC-0066

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.4.tex and pretext/problems/prob\_s1.4.xml, rough-substitution application exercise p1\_4\_roughsubb

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source uses real log(cos x) without stating its domain and presents one global antiderivative.
~~~~

**Correction or proposal**

~~~~text
The target scopes the statement, answer, and both solution routes to each interval where cos(x)>0.
~~~~

**Evidence**

~~~~text
The real logarithm requires cos(x)>0, and the antiderivative is interval-wise on the connected components of that domain.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0066

## CLP2-SRC-0064

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.4.tex and pretext/problems/prob\_s1.4.xml, tan-cubed application exercise

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source gives an antiderivative of tan³(theta) without restricting the interval, although tan(theta) is undefined at odd multiples of π/2.
~~~~

**Correction or proposal**

~~~~text
The target states the problem, answer, and derivation on each interval where tan(theta) is defined.
~~~~

**Evidence**

~~~~text
An antiderivative is defined on an interval contained in the integrand's domain; constants can be chosen independently on distinct components.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0064

## CLP2-SRC-0068

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.4.tex, sixth and seventh application exercise solutions

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
Both occurrences of the quoted word ``inside use a double quote character instead of the matching TeX closing apostrophes.
~~~~

**Correction or proposal**

~~~~text
Both Indonesian occurrences use balanced TeX quotation marks around ``bagian dalam''.
~~~~

**Evidence**

~~~~text
The source syntax produces mismatched typography; the target repair is presentation-only and leaves the mathematics unchanged.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0068

## CLP2-SRC-0073

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.5.tex and pretext/problems/prob\_s1.5.xml, 2001A conceptual exercise solution

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The derivation prints (4a)^24ax without multiplication punctuation, visually merging the exponent 2 and the following factor 4ax.
~~~~

**Correction or proposal**

~~~~text
The target writes (4a)^2(4ax) before simplifying to (4a)^3x.
~~~~

**Evidence**

~~~~text
Explicit parentheses remove a genuine visual ambiguity while preserving the exact algebraic step intended by the following line.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0073

## CLP2-SRC-0074

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.5.tex and pretext/problems/prob\_s1.5.xml, 2014A procedural exercise

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source guesses x=1 as an intersection of sqrt(2)cos(πx/4) and x, then proceeds as if it were the only nonnegative intersection without proving uniqueness.
~~~~

**Correction or proposal**

~~~~text
The target retains the guess and adds that any nonnegative solution has x≤sqrt(2), while h(x)=sqrt(2)cos(πx/4)-x is strictly decreasing on [0,sqrt(2)], proving uniqueness.
~~~~

**Evidence**

~~~~text
The finite-region bounds require the first positive intersection to be established, not merely guessed; the monotonicity argument is short and elementary.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0074

## CLP2-SRC-0072

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.5.tex and pretext/problems/prob\_s1.5.xml, 2016Q2 procedural exercise

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source says x(2-x) is positive for all 0≤x≤2 and that one curve lies above the other throughout that closed interval.
~~~~

**Correction or proposal**

~~~~text
The target says the difference is nonnegative on 0≤x≤2, positive on 0<x<2, and that the curves coincide at the endpoints.
~~~~

**Evidence**

~~~~text
x(2-x)=0 at x=0 and x=2, so strict positivity and strict vertical ordering hold only in the interior.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0072

## CLP2-SRC-0079

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.5.tex and pretext/problems/prob\_s1.5.xml, final application exercise

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The prompt asks for the area of a singular finite region, while the three intersections form two bounded regions and the stated answer sums both lobes.
~~~~

**Correction or proposal**

~~~~text
The target asks for the total area of the two finite regions bounded by the curves.
~~~~

**Evidence**

~~~~text
This makes the prompt agree with the solution's two-interval decomposition and total-area answer without changing any formula.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0079

## CLP2-SRC-0076

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.5.tex and pretext/problems/prob\_s1.5.xml, first application exercise prob\_s1\_5q5

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source guesses three intersections and verifies that they satisfy the equations, but never establishes that there are no other intersections before using them as all integration breakpoints.
~~~~

**Correction or proposal**

~~~~text
The target adds a bounded range-and-convexity argument proving that the three displayed values are the only intersections.
~~~~

**Evidence**

~~~~text
Substitution verifies candidate roots but not completeness; the area decomposition requires all sign-change/intersection points.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0076

## CLP2-SRC-0075

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.5.tex and pretext/problems/prob\_s1.5.xml, penultimate procedural exercise

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The hint omits 'be' in 'whether it will easier', and the solution says the singular 'length ... are'.
~~~~

**Correction or proposal**

~~~~text
The Indonesian hint and solution use complete, grammatically agreeing sentences.
~~~~

**Evidence**

~~~~text
Both are unambiguous local prose errors; the construction, formulas, and answer are unchanged.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0075

## CLP2-SRC-0078

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.5.tex and pretext/problems/prob\_s1.5.xml, second application exercise (2016Q2)

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The hint and solution describe one curve as lying strictly above the other for all 0≤x≤4, although the curves coincide at x=0 and x=4.
~~~~

**Correction or proposal**

~~~~text
The target uses 'above or coincident with' and explicitly notes equality at both endpoints.
~~~~

**Evidence**

~~~~text
The difference x(sqrt(25-x^2)-3) is positive only for 0<x<4 and zero at both endpoints; the integration and numerical answer are unchanged.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0078

## CLP2-SRC-0070

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.5.tex and pretext/problems/prob\_s1.5.xml, second conceptual exercise solution part (b)

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
While explaining part (b), the source says the switch is from horizontal rectangles to vertical rectangles, even though part (a) used vertical rectangles and part (b) uses horizontal rectangles.
~~~~

**Correction or proposal**

~~~~text
The target correctly describes the switch from vertical rectangles to horizontal rectangles.
~~~~

**Evidence**

~~~~text
The direction is determined unambiguously by the two exercise parts and their diagrams; reversing it contradicts the immediately surrounding construction.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0070

## CLP2-SRC-0086

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.5.tex and pretext/problems/prob\_s1.5.xml, sixth procedural exercise solution

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
After identifying y=-1 and y=0 as intercepts of x=y(y+1), the source says x is negative on -1<y<0 and positive everywhere else.
~~~~

**Correction or proposal**

~~~~text
The target says x is negative on -1<y<0 and nonnegative elsewhere, with equality at y=-1 and y=0.
~~~~

**Evidence**

~~~~text
The factorization y(y+1) vanishes at both intercepts, so strict positivity fails there; the subsequent area integral remains correct.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0086

## CLP2-SRC-0077

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.5.tex and pretext/problems/prob\_s1.5.xml, third application exercise

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The question omits the x-axis although the diagram and answer use its segment from x=2 to x=3 as a boundary; the solution also names only the intersection (1,1) of y=x with the smaller semicircle, omitting their intersection at the origin.
~~~~

**Correction or proposal**

~~~~text
The target explicitly includes the x-axis among the boundaries and states that the line and smaller semicircle meet both at the origin and at (1,1).
~~~~

**Evidence**

~~~~text
These details make the described region agree with the closed region in the diagrams and with the decomposition A3-(A1+A2); formulas and the numerical answer are unchanged.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0077

## CLP2-SRC-0094

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.6.tex and pretext/problems/prob\_s1.6.xml, final conceptual exercise opening

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source defines every tetrahedron as having four equilateral-triangle faces, although a general tetrahedron can have non-equilateral triangular faces.
~~~~

**Correction or proposal**

~~~~text
The target explicitly asks about a regular tetrahedron, whose four faces are equilateral triangles and whose edges all have length ell.
~~~~

**Evidence**

~~~~text
The given height formula and the entire solution assume the regular case; naming it removes a false general definition without changing the intended problem.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0094

## CLP2-SRC-0093

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.6.tex and pretext/problems/prob\_s1.6.xml, final conceptual exercise tetrahedron-height derivation

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source says an equilateral triangle of side length ell has height sqrt(3/2) ell.
~~~~

**Correction or proposal**

~~~~text
The target gives the height as (sqrt(3)/2) ell.
~~~~

**Evidence**

~~~~text
Dropping an altitude bisects the equilateral triangle, so the height is sqrt(ell^2-(ell/2)^2)=sqrt(3)ell/2. The source itself uses this correct value later as AB=sqrt(3)ell/2.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0093

## CLP2-SRC-0096

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.6.tex and pretext/problems/prob\_s1.6.xml, first application exercise hint (b)

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source misspells equatorial as equitorial.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target correctly uses khatulistiwa in both formats.
~~~~

**Evidence**

~~~~text
This is an unambiguous English spelling error in the source hint; the intended contrast is between the polar and equatorial radii.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0096

## CLP2-SRC-0098

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.6.tex and pretext/problems/prob\_s1.6.xml, fourth application exercise solution

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The problem allows c>=0 and the final answer includes c=0, but the solution immediately uses y^2/c^2 and antiderivatives containing 1/c^2 without separating the degenerate c=0 case.
~~~~

**Correction or proposal**

~~~~text
The target first observes that c=0 collapses the region to a line segment and gives V1=V2=0, then explicitly assumes c>0 for the washer computation that divides by c.
~~~~

**Evidence**

~~~~text
Division by c is undefined when c=0. Handling the degenerate case separately preserves the intended answer and makes every subsequent formula well-defined.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0098

## CLP2-SRC-0102

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.6.tex and pretext/problems/prob\_s1.6.xml, fourth application exercise solution before the first sketch

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source says we only consider positive values of x, although the stated interval is [0,1] and includes x=0.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target correctly says nilai x taknegatif in both formats.
~~~~

**Evidence**

~~~~text
The monotonicity argument is over the full closed interval [0,1]. The derivative equals zero at x=0 and is positive for x>0, so nonnegative is the exact domain description.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0102

## CLP2-SRC-0095

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.6.tex and pretext/problems/prob\_s1.6.xml, fourth procedural exercise solution

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source calls pi(R^2-r^2) the surface area of the washer.
~~~~

**Correction or proposal**

~~~~text
The target calls pi(R^2-r^2) the washer's cross-sectional area.
~~~~

**Evidence**

~~~~text
The expression is the planar area of an annulus; multiplying it by differential thickness dx gives the slice volume. It is not the surface area of the resulting three-dimensional washer.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0095

## CLP2-SRC-0097

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.6.tex and pretext/problems/prob\_s1.6.xml, third application exercise solution (a)

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source misspells circular as cicular in the phrase one quarter of a circular disk.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target correctly says seperempat cakram lingkaran in both formats.
~~~~

**Evidence**

~~~~text
This is an unambiguous English spelling error; the integral is evaluated geometrically as the area of a quarter unit disk.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0097

## CLP2-SRC-0091

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.6.tex and pretext/problems/prob\_s1.6.xml, third conceptual exercise answer and solution

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The upper washer range is printed as 1<y<=6 even though the plotted piecewise-linear graph has maximum y=3; paired with 0<=y<1, it also omits the transition slice y=1.
~~~~

**Correction or proposal**

~~~~text
The target gives the single-washer range as 1<=y<=3 in both the answer and solution, while the double-washer range remains 0<=y<1.
~~~~

**Evidence**

~~~~text
The graph vertices are (0,0), (1,1), (2,0), (4,3), and (6,0), so no part of the region exists above y=3. At y=1 the first washer degenerates because r1=R1=1 while the outer washer remains; assigning that level to the single-washer range covers the boundary. The outer radius formulas collapse together at y=3.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0091

## CLP2-SRC-0092

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.6.tex and pretext/problems/prob\_s1.6.xml, third conceptual exercise answer and solution

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The prose calls dy the washer's height, while the prompt and all four diagrams identify dy as its thickness.
~~~~

**Correction or proposal**

~~~~text
The target consistently calls dy the washer thickness.
~~~~

**Evidence**

~~~~text
A washer perpendicular to the y-axis has differential thickness dy; its radial dimensions are the stated inner and outer radii.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0092

## CLP2-SRC-0120

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.7.tex and pretext/problems/prob\_s1.7.xml, Application exercise evaluating x exp(-x)/(1-x)^2

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The indefinite-integral exercise gives no domain although its integrand and answer are singular at x=1.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target scopes the calculation to an interval that does not contain x=1 in both formats.
~~~~

**Evidence**

~~~~text
An antiderivative is defined separately on each connected component of the integrand's real domain; no single differentiable antiderivative crosses the pole at x=1.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0120

## CLP2-SRC-0119

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.7.tex and pretext/problems/prob\_s1.7.xml, Application exercise evaluating x^2 arctan(x), Option 2

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The second integration-by-parts option writes dv=arctan x without the differential dx.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target writes dv=arctan(x) dx in both formats.
~~~~

**Evidence**

~~~~text
dv must include the integration differential; the stated v=x arctan(x)-(1/2)log(1+x^2) is the antiderivative of arctan(x) dx.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0119

## CLP2-SRC-0121

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.7.tex and pretext/problems/prob\_s1.7.xml, Application reduction-formula exercise for powers of sine

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The requested formula divides by n and uses the lower power sin^(n-2)(x), but the source does not state the intended values of n.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target states the formula for integers n>=2 in both formats.
~~~~

**Evidence**

~~~~text
The stated range is the one used by the recurrence and the subsequent n=8,6,4,2 calculation; it excludes division by zero and avoids unstated real-power domain complications.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0121

## CLP2-SRC-0122

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.7.tex and pretext/problems/prob\_s1.7.xml, Application reduction-formula exercise, duplicated answer and solution

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
Both integration-by-parts setups write du=(n-1)sin^(n-2)(x)cos(x) without the differential dx.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target restores dx in both duplicated du formulas and in both formats.
~~~~

**Evidence**

~~~~text
du is the differential of u=sin^(n-1)(x), so the chain-rule factor must include dx; the following integrals already use that differential.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0122

## CLP2-SRC-0116

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.7.tex and pretext/problems/prob\_s1.7.xml, Procedural exercise evaluating (3t^2-5t+6) log(t)

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The integration-by-parts assignment writes dv=3t^2-5t+6 without the differential dt.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target writes dv=(3t^2-5t+6) dt in both formats.
~~~~

**Evidence**

~~~~text
dv is a differential form and its stated antiderivative v=t^3-(5/2)t^2+6t is obtained only when the missing dt is included.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0116

## CLP2-SRC-0117

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.7.tex and pretext/problems/prob\_s1.7.xml, Procedural exercise evaluating log^2(x), Solution 2

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The second integration-by-parts solution writes dv=log x without the differential dx.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target writes dv=log(x) dx in both formats.
~~~~

**Evidence**

~~~~text
dv must include the integration differential; the stated v=x log(x)-x is the antiderivative of log(x) dx.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0117

## CLP2-SRC-0115

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.7.tex and pretext/problems/prob\_s1.7.xml, final Conceptual exercise p1\_7\_badchoices, duplicated answer and solution

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
For the integration-by-parts choice u=1, the source states du=dx and inserts dx as du in the second integral.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target correctly states du=0 dx, inserts 0 dx as du in both duplicated displays, and explains that the second integral vanishes while finding v already requires the original antiderivative.
~~~~

**Evidence**

~~~~text
The derivative of the constant function u=1 is zero, not one. With the correct differential, integration by parts returns only the tautology that the original integral equals itself, which precisely explains why the choice makes no progress.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0115

**External comparison**  
[Author’s errata](https://personal.math.ubc.ca/~CLP/02c-errata.html) · Problem book p. 337 · §1.7 S-5. A constant has zero differential.

## CLP2-SRC-0123

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.7.tex, Application exercises for exp(x/2)cos(2x), sin(log x), the sine reduction formula, and f''(sqrt(x))

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
Six reader-facing quotations open with TeX double backticks but close with a straight double quote, including the repeated phrases 'we can add any real constant' and 'inside function'.
~~~~

**Correction or proposal**

~~~~text
The Indonesian TeX target uses matched TeX opening and closing quotation marks in all six locations.
~~~~

**Evidence**

~~~~text
Matched TeX quotation delimiters are required for correct typesetting; the paired PreTeXt representation uses structural q elements and is unaffected.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0123

## CLP2-SRC-0118

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s1.7.tex, Procedural substitution exercise evaluating 2x exp(x^2+1)

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The TeX source opens the quoted phrase inside function with two backticks but closes it with a straight double quote.
~~~~

**Correction or proposal**

~~~~text
The Indonesian TeX target uses the matched TeX quotation ``fungsi dalam''.
~~~~

**Evidence**

~~~~text
Matched TeX opening and closing quotation marks are required for correct typesetting; the PreTeXt representation already uses a structural q element and is unaffected.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0118

## CLP2-SRC-0468

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s2.4.tex, Section 2.4 application exercise 2002A tank

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The LaTeX source opens and immediately closes the question environment before the entire problem statement.
~~~~

**Correction or proposal**

~~~~text
The target closes the question environment after the complete statement and its note about c, matching the paired PreTeXt exercise structure.
~~~~

**Evidence**

~~~~text
The early environment closure leaves the reader-facing statement outside the question and breaks semantic grouping; paired PreTeXt provides direct structural evidence.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0468

## CLP2-SRC-0474

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s2.4.tex, Section 2.4 root-mean-square exercise conclusion

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The LaTeX source says root square mean.
~~~~

**Correction or proposal**

~~~~text
The target uses akar rata-rata kuadrat, the established Indonesian term for root mean square, matching the correctly worded paired PreTeXt source.
~~~~

**Evidence**

~~~~text
Root mean square is the defined statistic; root square mean is a transposition error.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0474
