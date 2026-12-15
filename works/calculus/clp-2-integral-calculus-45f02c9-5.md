# CLP-2 · Integral Calculus

Joel Feldman, Andrew Rechnitzer and Elyse Yeager

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 editorial · 86 proposed

## CLP2-SRC-0449

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/app\_int04.xml and latex/textbook/clp\_int\_app\_notes.tex, Section 2.4 Malthusian world-population example, estimate of b

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The displayed value b=(log 2)/47=0.0147 is annotated 'to 3 decimal places'.
~~~~

**Correction or proposal**

~~~~text
The target annotates 0.0147 as rounded to 3 significant digits.
~~~~

**Evidence**

~~~~text
The number 0.0147 has four digits after the decimal point but three significant digits; the numerical approximation is consistent with three significant digits, not three decimal places.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0449

## CLP2-SRC-0447

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/app\_int04.xml and latex/textbook/clp\_int\_app\_notes.tex, Section 2.4 carbon-dating beta-decay footnote

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
After displaying 14C -> 14N + e^- + bar(nu)_e, the source calls bar(nu)_e an electron neutrino.
~~~~

**Correction or proposal**

~~~~text
The target calls bar(nu)_e an electron antineutrino.
~~~~

**Evidence**

~~~~text
The overbar denotes the electron antineutrino emitted in beta-minus decay; calling it a neutrino contradicts the displayed notation and the physical decay channel.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0447

## CLP2-SRC-0448

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/app\_int04.xml and latex/textbook/clp\_int\_app\_notes.tex, Section 2.4 carbon-dating half-life example, natural-logarithm identity

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
Immediately after stating that log x denotes the natural logarithm, both formats display log x = log_e x = log x, redundantly repeating the same notation.
~~~~

**Correction or proposal**

~~~~text
The target displays log x = log_e x = ln x.
~~~~

**Evidence**

~~~~text
The explanatory sentence is identifying equivalent notations for the natural logarithm; the final term must be ln x rather than a duplicate log x for the displayed identity to convey that equivalence.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0448

## CLP2-SRC-0453

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/app\_int04.xml and latex/textbook/clp\_int\_app\_notes.tex, Section 2.4 first mixing example eg\_SDEmixingA / eg:SDEmixingA, part (b) prompt

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
Part (b) asks for Q(t) when the amount of water in the tank is at maximum, while part (a) defines V(t) as the volume of solution and the solution explicitly maximizes V(t).
~~~~

**Correction or proposal**

~~~~text
Part (b) asks for Q(t) when the volume of solution in the tank is maximal.
~~~~

**Evidence**

~~~~text
The tank model and derivative V'(t)=2-2t track total solution volume, not a separately defined water amount; the requested time is obtained by maximizing that V(t).
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0453

## CLP2-SRC-0451

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/app\_int04.xml and latex/textbook/clp\_int\_app\_notes.tex, Section 2.4 logistic-growth forecast example, final year label

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The problem asks for forecasts in 2000, 2100, and 2500, but the final result is labeled 'In the year 2200' while using t=514.
~~~~

**Correction or proposal**

~~~~text
The final result is labeled 'Pada tahun 2500' while retaining t=514 and the same population formula.
~~~~

**Evidence**

~~~~text
Time is measured from 1986, so t=514 corresponds to 1986+514=2500; 2200 would correspond to t=214 and contradicts both the question and the displayed exponent based on t=514.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0451

**External comparison**  
[Author’s errata](https://personal.math.ubc.ca/~CLP/02c-errata.html) · Textbook p. 263 · Example 2.4.16. The third forecast refers to the year 2500.

## CLP2-SRC-0452

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/app\_int04.xml and latex/textbook/clp\_int\_app\_notes.tex, Section 2.4 logistic-growth qualitative analysis, two prose occurrences of the slope formula

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
Two inline occurrences write (6000-3P(t)\big)P(t), pairing an ordinary opening parenthesis with a sized \big) closing delimiter.
~~~~

**Correction or proposal**

~~~~text
Both target occurrences write \big(6000-3P(t)\big)P(t).
~~~~

**Evidence**

~~~~text
The opening and closing delimiters enclose the same factor and should use a matched sizing pair; the displayed differential equation and other occurrences in the same discussion use \big(...\big).
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0452

## CLP2-SRC-0450

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/app\_int04.xml and latex/textbook/clp\_int\_app\_notes.tex, Section 2.4 logistic-growth slope table

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The fourth row says the graph has negative slope and is decreasing if 0<P(t)<2000, duplicating the positive-slope interval in the second row.
~~~~

**Correction or proposal**

~~~~text
The fourth row says the graph has negative slope and is decreasing if P(t)>2000.
~~~~

**Evidence**

~~~~text
For P'(t)=3(2000-P(t))P(t), the derivative is positive on 0<P(t)<2000 and negative on P(t)>2000; the immediately preceding sign table and following discussion both confirm the latter interval.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0450

## CLP2-SRC-0446

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/app\_int04.xml and latex/textbook/clp\_int\_app\_notes.tex, Section 2.4 theorem thm\_linearODE / thm:linearODE, differentiable-function notation

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The closing parenthesis of y(x) is outside the inline mathematics node in both source formats: <m>y(x</m>) in PreTeXt and $y(x$) in LaTeX.
~~~~

**Correction or proposal**

~~~~text
The target keeps the complete function notation inside one mathematics node: <m>y(x)</m> in PreTeXt and $y(x)$ in LaTeX.
~~~~

**Evidence**

~~~~text
The closing parenthesis is part of the mathematical function notation; keeping it outside the math node is malformed machine-readable markup even though the rendered appearance may be similar.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0446

## CLP2-SRC-0445

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/app\_int04.xml, Section 2.4 intravenous-glucose example eg\_SDEgluclose, final limit sentence (paired LaTeX already has the intended punctuation)

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The PreTeXt source places a comma and trailing space inside the final math element for lim_{t->infinity} C(t)=r/k, then adds a period after the element.
~~~~

**Correction or proposal**

~~~~text
The target removes the stray comma and trailing space from the math element and retains one sentence-final period after it.
~~~~

**Evidence**

~~~~text
The comma inside the formula is not part of the mathematical expression and, together with the following period, creates duplicated terminal punctuation; the paired LaTeX source confirms that the intended formula ends at r/k and sentence punctuation follows outside math.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0445

## CLP2-SRC-0555

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/appendix\_Richardson.xml E5 elimination line in ap\_Richardson

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The K_2 term is printed with h^(k+1).
~~~~

**Correction or proposal**

~~~~text
The K_2 term is printed with h^(k+2).
~~~~

**Evidence**

~~~~text
Equation E1, both E5 inputs, the immediately following equation, and the paired LaTeX source all require exponent k+2.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0555

## CLP2-SRC-0556

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/appendix\_Richardson.xml and latex/textbook/clp\_Richardson\_Romberg.tex adaptive-quadrature subdivision

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
One PreTeXt occurrence and two LaTeX occurrences use endpoint 3/6 between 1/8 and 1/4.
~~~~

**Correction or proposal**

~~~~text
All three occurrences use endpoint 3/16.
~~~~

**Evidence**

~~~~text
The neighboring subdivision endpoints, interval arithmetic, and subsequent sums uniquely determine 3/16.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0556

## CLP2-SRC-0554

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/appendix\_Richardson.xml unknown-variable sentence in ap\_Richardson

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The prose says the unknowns are A and K although the displayed equation and paired LaTeX identify them as script A and K.
~~~~

**Correction or proposal**

~~~~text
The unknowns are script A and K.
~~~~

**Evidence**

~~~~text
The same sentence, equation E2, the paired LaTeX source, and the following derivation make the intended symbol unambiguous.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0554

## CLP2-SRC-0017

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/integral02.xml, final example in the optional inequalities subsection

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The PTX example cites part (b) for the two-sided estimate obtained from constant bounds m≤f≤M.
~~~~

**Correction or proposal**

~~~~text
The target cites part (c), agreeing with the parallel LaTeX.
~~~~

**Evidence**

~~~~text
The displayed two-sided estimate is exactly clause (c), not the monotonicity-only clause (b).
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0017

## CLP2-SRC-0010

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/integral02.xml, paragraph before thm\_INTevenodd

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The sentence contains two consecutive copies of the same theorem reference: `Theorem [thm_Intdomain] Theorem [thm_Intdomain]`.
~~~~

**Correction or proposal**

~~~~text
The target retains one theorem name and one xref.
~~~~

**Evidence**

~~~~text
The second identical theorem name/xref is an accidental duplicate absent from the parallel LaTeX source; removing it restores the intended sentence.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0010

## CLP2-SRC-0104

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/integral07.xml, derivative check in example eg\_PRTSexsinx

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The first display row begins with &=\diff{}{x}[...], producing an orphaned leading equality sign without a left-hand expression.
~~~~

**Correction or proposal**

~~~~text
The Indonesian PreTeXt target begins the row directly with \diff{}{x}[...], matching the paired LaTeX representation.
~~~~

**Evidence**

~~~~text
The row starts the derivative calculation, so there is no preceding expression to which an equals sign could refer; the LaTeX source confirms the intended notation.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0104

## CLP2-SRC-0165

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/integral10.xml, closing application of lemPFpower; paired LaTeX wording is correct

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The PTX prose says 'Lemma Lemma' before the lemPFpower cross-reference.
~~~~

**Correction or proposal**

~~~~text
The Indonesian PTX target uses one occurrence of 'Lema'.
~~~~

**Evidence**

~~~~text
The repeated word is a clear duplication and has no semantic role.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0165

## CLP2-SRC-0135

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/integral10.xml, example eg\_PFb Step 1

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The PTX source closes Step 1 before the longdiv2ee summary figure and places that figure in a separate unlabeled outer list item, unlike the canonical LaTeX structure where the figure belongs to Step 1.
~~~~

**Correction or proposal**

~~~~text
The Indonesian PTX target moves the unchanged longdiv2ee sidebyside block inside Step 1 and removes the erroneous standalone outer list item, yielding the same ten-item nested-list topology as LaTeX.
~~~~

**Evidence**

~~~~text
The figure summarizes the polynomial long-division work in Step 1; a separate unlabeled bullet misrepresents the instructional structure and creates an avoidable PTX/LaTeX topology mismatch.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0135

## CLP2-SRC-0162

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/integral10.xml, nested factor-chain list in the proof of lemPFtwoFactors; paired LaTeX nesting is correct

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The inner list of factor implications is a sibling of the outer list item that introduces the degree-at-least-one case.
~~~~

**Correction or proposal**

~~~~text
The Indonesian PTX target nests the factor-implication list inside that outer list item, matching the semantic hierarchy already present in LaTeX while preserving all nineteen items and their order.
~~~~

**Evidence**

~~~~text
The inner implications justify the degree-at-least-one branch and therefore belong inside that list item; the source placement breaks the intended list hierarchy and may violate structural validation.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0162

## CLP2-SRC-0155

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/integral10.xml, optional justification subsection opening roadmap; paired LaTeX wording is correct

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The PTX opening says that only the case with linear denominator factors will be considered and that arguments with quadratic factors are merely similar.
~~~~

**Correction or proposal**

~~~~text
The Indonesian PTX opening follows the correct paired LaTeX roadmap: linear factors are considered first, and the later case allowing quadratic factors is considered afterward.
~~~~

**Evidence**

~~~~text
The same subsection later contains a fully general case that explicitly treats irreducible quadratic factors, so the PTX claim that only linear factors are considered contradicts the actual subsection contents.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0155

## CLP2-SRC-0273

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/integral11.xml and latex/textbook/clp\_integral\_notes.tex, Simpson three-eighths-rule footnote following eq\_SIMPrule / eq:SIMPrule

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The frozen PreTeXt authority omits the explicit composite three-eighths-rule formula and the condition that n be a multiple of 3, while the frozen LaTeX authority includes them.
~~~~

**Correction or proposal**

~~~~text
Both Indonesian formats contain the same mathematically corrected formula, the n-multiple-of-3 condition, the rule names, and the Runge-phenomenon caveat.
~~~~

**Evidence**

~~~~text
Reconciling the paired source formats preserves the fuller pedagogical content and prevents the two reader editions from making substantively different claims.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0273

## CLP2-SRC-0266

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/integral11.xml and latex/textbook/clp\_integral\_notes.tex, closing comparison after examples eg\_TrapB and eg\_Trap

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source says the observation is 'born out' by rigorous error analysis, using 'born' where the phrasal verb requires 'borne'.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target uses the grammatically complete equivalent 'didukung oleh analisis galat yang ketat' in both formats; the comparison and cross-reference are unchanged.
~~~~

**Evidence**

~~~~text
This is an unambiguous source-language word-choice correction with no mathematical or structural effect.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0266

## CLP2-SRC-0268

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/integral11.xml and latex/textbook/clp\_integral\_notes.tex, closing line of example eg\_Simpson / eg:Simpson

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
After computing 100(2.00027-2)/2=0.014%, the source calls the result '0.014% accuracy' even though the displayed quantity is the percentage error.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target identifies the displayed 0.014% quantity as 'galat persentase' in both formats.
~~~~

**Evidence**

~~~~text
The formula evaluates the defined percentage error; naming it accurately preserves the terminology established immediately before these examples.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0268

## CLP2-SRC-0267

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/integral11.xml and latex/textbook/clp\_integral\_notes.tex, closing sentence of example eg\_Trap / eg:Trap

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
After computing 100|1.974-2|/2=1.3%, the source calls the result '1.3% accuracy' even though the displayed quantity is the percentage error.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target identifies the displayed 1.3% quantity as 'galat persentase' in both formats; the numerical calculation and comparison with the midpoint rule are unchanged.
~~~~

**Evidence**

~~~~text
The formula is the defined percentage-error expression, not a direct measure of accuracy; naming it accordingly preserves the established terminology.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0267

## CLP2-SRC-0279

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/integral11.xml and latex/textbook/clp\_integral\_notes.tex, examples eg\_MidpointErr2 / eg:MidpointErr2 and eg\_SimpsonErr / eg:SimpsonErr

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The frozen PreTeXt authority supplies descriptive titles for both examples, while the frozen LaTeX authority omits the corresponding optional example titles.
~~~~

**Correction or proposal**

~~~~text
Both Indonesian formats carry the same localized titles: 'Berapa langkah untuk mencapai akurasi tertentu?' and 'Berapa langkah dengan aturan Simpson?'.
~~~~

**Evidence**

~~~~text
Restoring the titles to LaTeX reconciles paired reader formats, preserves the fuller source content, and improves navigation without changing mathematics or identifiers.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0279

## CLP2-SRC-0278

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/integral11.xml and latex/textbook/clp\_integral\_notes.tex, final Simpson-error summary bullet in the optional midpoint-error-bound subsection

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The final summary gives the Simpson error bound as M/180 times (b-a)^5/n^4, although theorem thm_num_int_err defines M as the second-derivative bound for midpoint/trapezoidal errors and L as the fourth-derivative bound required for Simpson's rule.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target gives the Simpson bound with L/180 in both formats, matching theorem thm_num_int_err and the preceding Simpson error example.
~~~~

**Evidence**

~~~~text
The composite Simpson error estimate depends on a bound L for the fourth derivative; using M here conflicts with the theorem's own notation and can state a false bound.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0278

## CLP2-SRC-0270

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/integral11.xml and latex/textbook/clp\_integral\_notes.tex, first list item of example eg\_Simpson / eg:Simpson

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The sine-integral Simpson example says its Delta x, a, b, and nodes are the same as Example eg_TrapB, which is the different integral from 0 to 1 of 4/(1+x^2).
~~~~

**Correction or proposal**

~~~~text
The Indonesian target references Example eg_Trap, the immediately preceding trapezoidal calculation of the same sine integral from 0 to pi, in both formats.
~~~~

**Evidence**

~~~~text
The nodes used in the displayed Simpson calculation are a=0, b=pi, and Delta x=pi/8, exactly those of eg_Trap rather than eg_TrapB; correcting the xref preserves the intended worked-example chain.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0270

## CLP2-SRC-0276

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/integral11.xml and latex/textbook/clp\_integral\_notes.tex, opening of example eg\_SimpsonErr / eg:SimpsonErr

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source says 'Suppose now that we wish evaluate', omitting 'to' before the verb evaluate.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target uses the grammatically complete equivalent 'Andaikan sekarang kita ingin menghitung' in both formats.
~~~~

**Evidence**

~~~~text
This is an unambiguous source-language infinitive-marker omission with no mathematical or structural effect.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0276

## CLP2-SRC-0277

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/integral11.xml and latex/textbook/clp\_integral\_notes.tex, opening of optional midpoint-error-bound subsection

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source says 'We now try develop', omitting 'to' before the verb develop.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target uses the grammatically complete equivalent 'Sekarang kita mencoba memahami' in both formats.
~~~~

**Evidence**

~~~~text
This is an unambiguous source-language infinitive-marker omission with no mathematical or structural effect.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0277

## CLP2-SRC-0265

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/integral11.xml and latex/textbook/clp\_integral\_notes.tex, opening sentence of example eg\_MidpointB / eg:MidpointB

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source says the midpoint-rule approximation uses 'n=8 step', with the singular noun after the value eight.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target uses the grammatically correct plural meaning 'n=8 langkah' in both formats; the step count and all mathematics are unchanged.
~~~~

**Evidence**

~~~~text
This is an unambiguous source-language number-agreement correction with no mathematical or structural effect.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0265

## CLP2-SRC-0274

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/integral11.xml and latex/textbook/clp\_integral\_notes.tex, paragraph before example eg\_MidpointErr2 / eg:MidpointErr2

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source says 'if you are manufacturer', omitting the article 'a'.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target uses the grammatically complete phrase 'jika Anda seorang produsen' in both formats.
~~~~

**Evidence**

~~~~text
This is an unambiguous source-language article omission with no mathematical or structural effect.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0274

## CLP2-SRC-0269

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/integral11.xml and latex/textbook/clp\_integral\_notes.tex, percentage-error formula in example eg\_Simpson / eg:Simpson

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The numerator is written 2.00027-2 without absolute-value delimiters, although the section defines percentage error with |A-alpha|.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target writes |2.00027-2| in both formats; the numerical value 0.014% is unchanged.
~~~~

**Evidence**

~~~~text
Restoring absolute-value delimiters makes the displayed computation conform to the stated definition of percentage error and remain valid independently of the sign of the approximation error.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0269

## CLP2-SRC-0271

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/integral11.xml and latex/textbook/clp\_integral\_notes.tex, transition immediately after theorem thm\_num\_int\_err / thm:num\_int\_err

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source says 'The first of these error bounds in proven', using 'in' where the passive construction requires 'is'.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target states naturally that the first of the three error bounds is proved in the following optional section, in both formats.
~~~~

**Evidence**

~~~~text
This is an unambiguous source-language typographical correction with no mathematical or structural effect.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0271

## CLP2-SRC-0327

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/integral12.xml and latex/textbook/clp\_integral\_notes.tex, Wolfgang Pauli footnote in example eg\_IMPtrap

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The word 'falisfyability' is misspelled.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target uses the correctly spelled term 'falsifiabilitas'.
~~~~

**Evidence**

~~~~text
This is the standard Indonesian cognate of falsifiability and repairs the source typo without changing the concept.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0327

## CLP2-SRC-0346

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/integral12.xml and latex/textbook/clp\_integral\_notes.tex, all one-sided limit annotations in example eg\_IMPp4 / eg:IMPp4

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
Right- and left-hand endpoint approaches are typeset as 0+ and 0- on the baseline.
~~~~

**Correction or proposal**

~~~~text
The target consistently typesets the directional limits as 0^+ and 0^-.
~~~~

**Evidence**

~~~~text
Superscript plus and minus are the standard unambiguous notation for one-sided limits. The normalization preserves every approach direction, bound, and limiting value.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0346

## CLP2-SRC-0348

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/integral12.xml and latex/textbook/clp\_integral\_notes.tex, all one-sided limit annotations in example eg\_IMPtrapB / eg:IMPtrapB

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The four endpoint approaches are typeset as 0- and 0+ on the baseline.
~~~~

**Correction or proposal**

~~~~text
The target consistently typesets the four directional approaches as 0^- and 0^+.
~~~~

**Evidence**

~~~~text
Superscript plus and minus are the standard unambiguous notation for one-sided limits. The normalization preserves all approach directions, bounds, and limiting values.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0348

## CLP2-SRC-0329

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/integral12.xml and latex/textbook/clp\_integral\_notes.tex, computation of the original integral immediately after definition def\_IItype2

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The first truncated integral is evaluated as 1-1/a.
~~~~

**Correction or proposal**

~~~~text
The first truncated integral is evaluated as -1/a-1.
~~~~

**Evidence**

~~~~text
Since an antiderivative of 1/x^2 is -1/x, evaluation from -1 to a gives -1/a-1, not 1-1/a. The correction changes only the finite constant and leaves the +infinity divergence conclusion unchanged.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0329

## CLP2-SRC-0326

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/integral12.xml and latex/textbook/clp\_integral\_notes.tex, conclusion of example eg\_IMPtrap

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The text calls +infinity the correct answer to the improper integral.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target says that the integral diverges to +infinity.
~~~~

**Evidence**

~~~~text
Under the finite-limit definition introduced in the section, +infinity is a mode of divergence rather than a convergent integral value.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0326

## CLP2-SRC-0347

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/integral12.xml and latex/textbook/clp\_integral\_notes.tex, convergence calculation in example eg\_IMPtrapB / eg:IMPtrapB

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source places the whole improper integral in an equality chain through two divergent component limits and ends with infinity plus infinity.
~~~~

**Correction or proposal**

~~~~text
The target presents the left- and right-hand truncation limits as separate calculations, states that both one-sided integrals diverge toward positive infinity, and then concludes that the whole integral diverges toward positive infinity.
~~~~

**Evidence**

~~~~text
An improper integral across an interior singularity has a finite value only when both one-sided component integrals converge. The extended limit positive infinity proves divergence and cannot be used as a real-valued component in an equality chain or added as infinity plus infinity.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0347

## CLP2-SRC-0349

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/integral12.xml and latex/textbook/clp\_integral\_notes.tex, explanatory tail in example eg\_IMPp11 / eg:IMPp11

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source says "similar logic that that used in Example" and also contains doubled spacing in "but  with".
~~~~

**Correction or proposal**

~~~~text
The target uses natural Indonesian wording with one occurrence of "yang digunakan" and normal spacing: "Pada langkah terakhir ini, kita menggunakan logika serupa dengan yang digunakan pada Contoh".
~~~~

**Evidence**

~~~~text
The duplicated word and doubled spacing are obvious prose defects; the narrow correction preserves the mathematical argument and cross-reference.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0349

## CLP2-SRC-0334

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/integral12.xml and latex/textbook/clp\_integral\_notes.tex, final cases display in example eg\_IMPp1 / eg:IMPp1

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The cases display equates the improper-integral expression to the status word 'divergent' when p<=1, while the other branch gives the numerical value 1/(p-1).
~~~~

**Correction or proposal**

~~~~text
The target uses a predicate in the first branch: the integral diverges to +infinity for 0<p<=1. It retains an equality only for the convergent p>1 branch, where the value is 1/(p-1).
~~~~

**Evidence**

~~~~text
Divergence is a predicate, not a numerical value that can occupy the right-hand side of an equality. Recasting that branch as a predicate preserves the classification while making the mathematical types and the def_IItype1 finite-limit convention explicit.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0334

## CLP2-SRC-0340

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/integral12.xml and latex/textbook/clp\_integral\_notes.tex, final cases display in example eg\_IMPp2 / eg:IMPp2

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The cases display equates the improper-integral expression to the status word 'divergent' for p>=1, while the other branch gives the numerical value 1/(1-p).
~~~~

**Correction or proposal**

~~~~text
The target states as a predicate that the integral diverges to +infinity for p>=1 and retains an equality only for the convergent 0<p<1 branch, where the value is 1/(1-p).
~~~~

**Evidence**

~~~~text
Divergence is a predicate, not a numerical value that can occupy the right-hand side of an equality. Recasting that branch as a predicate preserves the classification while making the mathematical types and the def_IItype2 finite-limit convention explicit.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0340

## CLP2-SRC-0350

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/integral12.xml and latex/textbook/clp\_integral\_notes.tex, final two solution items in example eg\_IMPp7 / eg:IMPp7

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source contains the prose defects "proper integral integral", "its actually", and "The Theorem".
~~~~

**Correction or proposal**

~~~~text
The target uses "integral tentu biasa", "sebenarnya", and "Teorema di bawah".
~~~~

**Evidence**

~~~~text
The duplicated words/article and missing apostrophe are obvious prose defects; the narrow correction preserves the example's mathematical argument, all formulas, and the eg_IMPp6 cross-references.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0350

## CLP2-SRC-0331

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/integral12.xml and latex/textbook/clp\_integral\_notes.tex, first bullet of the unlabelled multiple-source example

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The domain of integration that extends to both +infinity and -infinity.
~~~~

**Correction or proposal**

~~~~text
Daerah integrasinya membentang hingga +infinity maupun -infinity.
~~~~

**Evidence**

~~~~text
The source bullet is a sentence fragment containing an unnecessary relative marker. The target supplies the intended finite predicate without changing the mathematical content.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0331

## CLP2-SRC-0343

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/integral12.xml and latex/textbook/clp\_integral\_notes.tex, first two one-sided displays and divergence conclusion in example eg\_IMPp4 / eg:IMPp4

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
Each display places a divergent one-sided improper integral on the left of an equality chain ending at +infinity or -infinity.
~~~~

**Correction or proposal**

~~~~text
The target displays only the right- and left-hand truncation limits, then states that the interior singularity requires both one-sided integrals to converge separately and that both components, hence the whole integral, diverge.
~~~~

**Evidence**

~~~~text
Definition def_IItype2 assigns an improper-integral value only when the corresponding one-sided limit exists and is finite. The extended limits +infinity and -infinity establish divergence rather than values of the two improper integrals.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0343

## CLP2-SRC-0333

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/integral12.xml and latex/textbook/clp\_integral\_notes.tex, inherited parameter scope in the case split and summary of example eg\_IMPp1 / eg:IMPp1

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
After fixing p>0, the source abbreviates the third case as p<1 and the final divergent range as p<=1, relying on the surrounding premise for the omitted lower bound.
~~~~

**Correction or proposal**

~~~~text
The target writes the three cases as p>1, p=1, and 0<p<1; labels the third branch 0<p<1; and gives the final divergent range as 0<p<=1.
~~~~

**Evidence**

~~~~text
The authority is correct when read continuously, but the extracted case and summary units otherwise appear to include p<=0, outside the example's stated scope and with materially different endpoint and domain behavior. Restating the inherited lower bound preserves the exact scoped result and makes each modular unit dependency-complete.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0333

## CLP2-SRC-0342

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/integral12.xml and latex/textbook/clp\_integral\_notes.tex, inherited parameter scope in the cited second-component range and conclusion of example eg\_IMPp3 / eg:IMPp3

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
After fixing p>0, the source cites the second component as divergent for p<=1 and concludes divergence for all values of p, relying on or exceeding the stated scope.
~~~~

**Correction or proposal**

~~~~text
The target gives the cited range as 0<p<=1 and concludes that the whole integral diverges for every p>0.
~~~~

**Evidence**

~~~~text
The proof uses the preceding examples only in their stated p>0 scope. Restating that lower bound makes the cited modular unit self-contained and keeps the conclusion exactly within the range established by the argument.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0342

## CLP2-SRC-0339

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/integral12.xml and latex/textbook/clp\_integral\_notes.tex, inherited parameter scope in the convergent branch and final summary of example eg\_IMPp2 / eg:IMPp2

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
After fixing p>0, the source abbreviates the convergent case as p<1 in both the branch and summary, relying on the surrounding premise for the omitted lower bound.
~~~~

**Correction or proposal**

~~~~text
The target writes the convergent case as 0<p<1 in both locations.
~~~~

**Evidence**

~~~~text
The authority is correct when read continuously, but an extracted p<1 unit otherwise includes p<=0, where the endpoint behavior and convergence classification differ. Restating the inherited lower bound preserves the exact scoped result and makes the modular units self-contained.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0339

## CLP2-SRC-0335

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/integral12.xml and latex/textbook/clp\_integral\_notes.tex, initial truncation display in example eg\_IMPp1 / eg:IMPp1

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
After fixing an arbitrary p>0, the source writes the improper integral equal to its truncation limit before establishing that the limit exists and is finite.
~~~~

**Correction or proposal**

~~~~text
The target says that convergence is determined by examining the truncation limit and displays only that limit, without assigning it as the value of the improper integral in advance.
~~~~

**Evidence**

~~~~text
For 0<p<=1 the truncation limit is +infinity, so def_IItype1 classifies the improper integral as divergent and does not define a finite integral value. The target avoids a blanket equality while preserving the subsequent convergent p>1 evaluation and both divergent cases.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0335

## CLP2-SRC-0328

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/integral12.xml and latex/textbook/clp\_integral\_notes.tex, item (c) of definition def\_IItype2

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
when both limit exist (and are finite).
~~~~

**Correction or proposal**

~~~~text
apabila kedua limit tersebut ada (dan berhingga).
~~~~

**Evidence**

~~~~text
The English source has a number-agreement error: 'both' requires the plural noun 'limits'. The Indonesian target repairs the grammar without changing the mathematics.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0328

## CLP2-SRC-0345

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/integral12.xml and latex/textbook/clp\_integral\_notes.tex, left-hand logarithmic limit in the first display of example eg\_IMPp4 / eg:IMPp4

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
A lone terminal backslash follows log|T| before the next aligned equality.
~~~~

**Correction or proposal**

~~~~text
The target removes the stray backslash and preserves the equality to -infinity.
~~~~

**Evidence**

~~~~text
The terminal backslash is an unnecessary TeX control-space artifact with no mathematical role. Removing it repairs the source token without changing the limit.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0345

## CLP2-SRC-0352

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/integral12.xml and latex/textbook/clp\_integral\_notes.tex, limiting-comparison motivation immediately before theorem thm\_IMPcomparisonLim / thm:IMPcomparisonLim

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
After assuming only L != 0, the source asserts (1/2)L <= f(x)/g(x) <= 2L, which is valid only for L > 0; it then changes x > B to x >= B and embeds $x>B$ inside a text command.
~~~~

**Correction or proposal**

~~~~text
The target states that the ratio eventually has the sign of L, uses (1/2)|L| <= |f(x)/g(x)| <= 2|L|, bounds |f(x)| accordingly, uses x > B consistently, and keeps x > B outside the localized text command.
~~~~

**Evidence**

~~~~text
Absolute-value bounds plus eventual sign cover both positive and negative nonzero limiting ratios and justify the convergence/divergence equivalence without narrowing the following theorem. The strict-bound and markup normalizations remove two adjacent source inconsistencies while preserving the intended argument.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0352

## CLP2-SRC-0325

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/integral12.xml and latex/textbook/clp\_integral\_notes.tex, naive evaluation in example eg\_IMPtrap

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The text says that because 1/x^2 is positive, the improper integral has to be positive, even though the integral has not yet been defined or shown to converge.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target states that the integrand is positive wherever it is defined, so the claimed value -2 is impossible.
~~~~

**Evidence**

~~~~text
This rejects the negative finite value without presupposing that the improper integral converges to a finite positive number.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0325

## CLP2-SRC-0336

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/integral12.xml and latex/textbook/clp\_integral\_notes.tex, opening truncation display in example eg\_IMPp2 / eg:IMPp2

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
After fixing an arbitrary p>0, the source writes the improper integral equal to its right-endpoint truncation limit before establishing that the limit exists and is finite.
~~~~

**Correction or proposal**

~~~~text
The target says that convergence is determined by examining the right-hand truncation limit and displays only that limit, without assigning it as the value of the improper integral in advance.
~~~~

**Evidence**

~~~~text
For p>=1 the truncation limit is +infinity, so def_IItype2 classifies the improper integral as divergent and does not define a finite integral value. The target avoids a blanket equality while preserving the later convergent 0<p<1 evaluation.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0336

## CLP2-SRC-0338

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/integral12.xml and latex/textbook/clp\_integral\_notes.tex, p&gt;1 limit prose in example eg\_IMPp2 / eg:IMPp2

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The prose says to take the limit as t approaches 0 without indicating the direction, although the singular endpoint is approached within the domain from the right.
~~~~

**Correction or proposal**

~~~~text
The target explicitly states that t approaches 0 from the right and writes t->0^+.
~~~~

**Evidence**

~~~~text
The truncations have t>0, and for noninteger p the integrand need not even be real on the negative side. Making the one-sided direction explicit aligns the prose with the following display and the Type-II endpoint definition without changing the calculation.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0338

## CLP2-SRC-0351

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/integral12.xml and latex/textbook/clp\_integral\_notes.tex, paragraph immediately after example eg\_IMPp10 / eg:IMPp10

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source says "be able jump from the intuition to the conclusion", omitting "to" after "able".
~~~~

**Correction or proposal**

~~~~text
The target uses natural Indonesian: "langsung beranjak dari intuisi menuju kesimpulan".
~~~~

**Evidence**

~~~~text
The missing infinitive marker is an obvious prose defect; the correction does not alter the mathematical meaning or any cross-reference.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0351

## CLP2-SRC-0330

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/integral12.xml and latex/textbook/clp\_integral\_notes.tex, paragraph introducing multiple sources of impropriety

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
an infinite domain of integration and an integrand with an unbounded integrand
~~~~

**Correction or proposal**

~~~~text
daerah integrasi takhingga dan integran tak terbatas
~~~~

**Evidence**

~~~~text
The source redundantly assigns an integrand to an integrand. The target states the intended pair of independent sources of impropriety without changing the mathematical classification.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0330

## CLP2-SRC-0344

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/integral12.xml and latex/textbook/clp\_integral\_notes.tex, path-dependent -7t truncation discussion in example eg\_IMPp4 / eg:IMPp4

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source calls the right and left quantities areas and rhetorically says that a suitable replacement for 7 can make infinity minus infinity be any number.
~~~~

**Correction or proposal**

~~~~text
The target calls them signed contributions represented by truncation limits and states that varying the positive coupling constant makes the coupled truncation limit, not infinity minus infinity itself, equal any prescribed real number.
~~~~

**Evidence**

~~~~text
The calculation with -7t is correct and yields log 7, but infinity minus infinity remains undefined. Identifying the path-dependent coupled limit as the varying object preserves the demonstration while avoiding an ill-typed value claim.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0344

## CLP2-SRC-0341

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/integral12.xml and latex/textbook/clp\_integral\_notes.tex, split-at-x=1 display in example eg\_IMPp3 / eg:IMPp3

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source unconditionally writes the whole improper integral equal to the sum of its two component improper integrals.
~~~~

**Correction or proposal**

~~~~text
The target says that convergence is tested by splitting at x=1 and displays the two component improper-integral expressions as the pair to examine, without assigning their sum as a value of the whole integral.
~~~~

**Evidence**

~~~~text
For every p>0 at least one component diverges, so under the section's finite-limit convention the whole improper integral never has the displayed finite-sum value. Presenting the two components as convergence requirements preserves the split argument without instantiating an undefined equality.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0341

## CLP2-SRC-0332

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/integral12.xml and latex/textbook/clp\_integral\_notes.tex, the 0&lt;p&lt;1 and p=1 divergent branch displays in example eg\_IMPp1 / eg:IMPp1

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
In each divergent branch, the display equates the improper integral itself to +infinity: for p<1 it chains the integral through the truncation limit to +infinity, and for p=1 it writes the integral equal to the limit of log|R|, which is +infinity.
~~~~

**Correction or proposal**

~~~~text
For 0<p<1, the target assigns +infinity only to the truncation limit; for p=1, it assigns +infinity only to the limit of log|R|. In each branch the prose states that the improper integral diverges to +infinity rather than assigning +infinity as its value.
~~~~

**Evidence**

~~~~text
Definition def_IItype1 defines the improper integral only when the truncation limit exists and is finite. A truncation limit of +infinity establishes divergence, not a finite value of the improper integral. The correction preserves every antiderivative and limit and is consistent with the finite-limit convention already enforced by CLP2-SRC-0326.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0332

## CLP2-SRC-0337

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/integral12.xml and latex/textbook/clp\_integral\_notes.tex, the p&gt;1 and p=1 divergent branch displays in example eg\_IMPp2 / eg:IMPp2

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
In both divergent branches, the display places the improper integral on the left of an equality chain ending at +infinity.
~~~~

**Correction or proposal**

~~~~text
Each target display assigns +infinity only to the right-hand truncation limit; following prose states that the improper integral diverges to +infinity rather than assigning +infinity as its value.
~~~~

**Evidence**

~~~~text
Definition def_IItype2 defines the improper integral only when the one-sided truncation limit exists and is finite. A limit of +infinity establishes divergence, not an infinite integral value. Every antiderivative, sign, and limiting result is preserved.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0337

## CLP2-SRC-0476

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/series00.xml and latex/textbook/clp\_series.tex, Chapter 3 introduction closing paragraph

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source says 'in particularly' where the adverbial phrase requires 'in particular'.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target uses the grammatical adverb 'khususnya'.
~~~~

**Evidence**

~~~~text
This is a high-confidence inherited English grammar defect; translating it literally would introduce ungrammatical Indonesian without changing any mathematical content.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0476

## CLP2-SRC-0477

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/series00.xml and latex/textbook/clp\_series.tex, Chapter 3 introduction partial-sum sequence display

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The displayed sequence places standalone comma-separated ellipses after 2.666666, 2.708333, and 2.716666, visually suggesting omitted sequence terms between consecutive partial sums.
~~~~

**Correction or proposal**

~~~~text
The target attaches decimal ellipses directly to the three truncated decimal values and retains one final sequence ellipsis after the sixth partial sum.
~~~~

**Evidence**

~~~~text
The preceding aligned display proves these are the consecutive fourth, fifth, and sixth partial sums. The three local ellipses denote nonterminating decimal expansions, not omitted partial sums; the correction removes a high-confidence mathematical presentation ambiguity without changing any value.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0477

## CLP2-SRC-0492

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/series03.xml and latex/textbook/clp\_series.tex, Section 3.3 alternating-series discussion

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The English source repeats the quantifier phrase 'for all for all'.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target states the quantifier once.
~~~~

**Evidence**

~~~~text
The duplicated phrase is an obvious prose-level source typo; removing the duplicate preserves the exact intended assertion.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0492

## CLP2-SRC-0489

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/series03.xml and latex/textbook/clp\_series.tex, Section 3.3 alternating-series estimation discussion

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
A stray standalone letter 'a' follows the alternating-series theorem reference.
~~~~

**Correction or proposal**

~~~~text
The target removes the stray letter and continues directly with the intended sentence.
~~~~

**Evidence**

~~~~text
The isolated character is a source typographical artifact with no grammatical or mathematical role.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0489

## CLP2-SRC-0487

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/series03.xml and latex/textbook/clp\_series.tex, Section 3.3 direct-comparison example for sum (n+cos n)/(n^3-1/3)

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
After exactly factoring the summand, the displayed numerator factor changes from 1+(cos n)/n to 1+2/n.
~~~~

**Correction or proposal**

~~~~text
The target preserves the exact factorization 1+(cos n)/n before applying the upper bound by 3/n^2.
~~~~

**Evidence**

~~~~text
The factor 2/n is algebraically unequal to the preceding summand. Retaining cos n restores the displayed equality while leaving the comparison estimate and conclusion unchanged.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0487

## CLP2-SRC-0490

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/series03.xml and latex/textbook/clp\_series.tex, Section 3.3 factorial-size estimate

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source states 20! is approximately 2.4 times 10^27.
~~~~

**Correction or proposal**

~~~~text
The target states 20! is approximately 2.4 times 10^18.
~~~~

**Evidence**

~~~~text
20! equals 2,432,902,008,176,640,000, so the order of magnitude is 10^18, not 10^27.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0490

## CLP2-SRC-0478

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/series03.xml and latex/textbook/clp\_series.tex, Section 3.3 first integral-test example title

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source title is 'Convergence of the harmonic series', although the example demonstrates that the harmonic series diverges and contrasts it with the convergent p=2 series.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target title is 'Menguji Konvergensi Deret Harmonik', which describes the operation performed without falsely asserting convergence.
~~~~

**Evidence**

~~~~text
A literal nominal title would read as the mathematically false assertion that the harmonic series converges. The narrow verbal clarification preserves the example's actual purpose and conclusion without changing any formula, proof, or pedagogical sequence.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0478

## CLP2-SRC-0479

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/series03.xml and latex/textbook/clp\_series.tex, Section 3.3 integral-test proof recurrence

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
After defining s_ell as the sum from n=I through ell, the source writes s_{ell+1}=s_ell+a_{n+1}, leaving n as an incorrect free index.
~~~~

**Correction or proposal**

~~~~text
The target writes s_{ell+1}=s_ell+a_{ell+1} in both formats.
~~~~

**Evidence**

~~~~text
The next partial sum adds the term indexed ell+1. This follows directly from the immediately preceding definition and removes a high-confidence mathematical index defect.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0479

## CLP2-SRC-0480

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/series03.xml and latex/textbook/clp\_series.tex, Section 3.3 logarithmic p-series example conclusion

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source says the finite integral from 2 to R converges if and only if p>1.
~~~~

**Correction or proposal**

~~~~text
The target states that the improper integral from 2 to infinity converges if and only if p>1, while retaining the preceding finite-R substitution calculation.
~~~~

**Evidence**

~~~~text
For every finite R greater than 2 the displayed proper integral exists for all p>0. The p>1 criterion applies only after taking R to infinity, so the original bound makes the conclusion mathematically false.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0480

## CLP2-SRC-0505

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/series03.xml and latex/textbook/clp\_series.tex, Section 3.3 optional Basel discussion

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The displayed Maclaurin series states sin x = 1 - x^3/6 + x^5/24 - ... .
~~~~

**Correction or proposal**

~~~~text
The target states sin x = x - x^3/6 + x^5/120 - ... .
~~~~

**Evidence**

~~~~text
The constant term of sin x is zero, its linear term is x, and the x^5 coefficient is 1/5!=1/120. The source display has two coefficient errors.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0505

## CLP2-SRC-0506

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/series03.xml and latex/textbook/clp\_series.tex, Section 3.3 optional Euler sine-product display

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
After pairing factors (1-x/(n pi))(1+x/(n pi)), the denominators are written n^2 pi rather than n^2 pi^2.
~~~~

**Correction or proposal**

~~~~text
The target uses pi^2, 4 pi^2, and 9 pi^2 in the paired quadratic factors.
~~~~

**Evidence**

~~~~text
Multiplying the paired linear factors gives 1-x^2/(n^2 pi^2); the missing square makes the product identity and coefficient comparison false.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0506

## CLP2-SRC-0507

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/series03.xml and latex/textbook/clp\_series.tex, Section 3.3 optional comparison-test proof

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
From |a_n|<=Kc_n, the proof bounds Kc_n-a_n above by Kc_n.
~~~~

**Correction or proposal**

~~~~text
The target bounds Kc_n-a_n above by 2Kc_n and therefore uses 2K times the convergent tail in the partial-sum bound.
~~~~

**Evidence**

~~~~text
If a_n is negative, Kc_n-a_n can exceed Kc_n; the hypotheses imply -Kc_n<=a_n<=Kc_n, hence 0<=Kc_n-a_n<=2Kc_n. The corrected constant makes the proof valid.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0507

## CLP2-SRC-0488

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/series03.xml and latex/textbook/clp\_series.tex, Section 3.3 optional leaning-tower general derivation

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
After deriving (1/n){n x_1+(L/2)(n-1)}=L/2, the next displayed line changes the right-hand side to (L/2)(1/2).
~~~~

**Correction or proposal**

~~~~text
The target keeps the right-hand side equal to L/2, yielding x_1=(L/2)(1/n) as stated on the following line.
~~~~

**Evidence**

~~~~text
The inserted factor 1/2 contradicts the immediately preceding equality and does not imply the following result. Removing it restores the exact algebraic chain without changing the intended construction.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0488

## CLP2-SRC-0491

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/series03.xml and latex/textbook/clp\_series.tex, Section 3.3 ratio-test proof

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The comparison sequence is defined as A_ell=a_{n+ell} although the tail was fixed at the index M and every surrounding term is a_{M+ell}.
~~~~

**Correction or proposal**

~~~~text
The target defines A_ell=a_{M+ell}.
~~~~

**Evidence**

~~~~text
The free index n makes the comparison sequence inconsistent with the fixed tail and the immediately following sum. Replacing n by M restores the intended indexing.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0491

## CLP2-SRC-0509

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/series04.xml and latex/textbook/clp\_series.tex, Section 3.4 paragraph immediately before the absolute-convergence theorem

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The prose says all terms |a_n| are positive and that sum |a_n| must be bigger than sum a_n.
~~~~

**Correction or proposal**

~~~~text
The target says the terms |a_n| are nonnegative and that sum |a_n| is at least as large as sum a_n.
~~~~

**Evidence**

~~~~text
Absolute values may equal zero, and the exact termwise comparison is |a_n|>=a_n; strict inequality is not guaranteed.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0509

## CLP2-SRC-0508

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/series04.xml and latex/textbook/clp\_series.tex, Section 3.4 rearrangement example, positive-term reciprocal display

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The displayed positive-term list ends 1+1/3+1/5+1/7\cdots without an addition sign before the ellipsis.
~~~~

**Correction or proposal**

~~~~text
The target writes 1+1/3+1/5+1/7+\cdots.
~~~~

**Evidence**

~~~~text
The ellipsis continues a sum, so the missing plus sign is required to preserve the displayed additive pattern.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0508

## CLP2-SRC-0517

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/series05.xml and latex/textbook/clp\_series.tex, Section 3.5 example eg\_PWRd/eg:PWRd

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The decimal expansion is written pi=3.141591... and the derived digit is consequently listed as A_6=2.
~~~~

**Correction or proposal**

~~~~text
The target writes pi=3.141592... and A_6=3.
~~~~

**Evidence**

~~~~text
The seventh displayed digit of pi is 2, so adding one gives A_6=3; the inherited source repeats 1 instead of 2 and consequently lists A_6=2.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0517

## CLP2-SRC-0531

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/series06.xml and latex/textbook/clp\_series.tex, Section 3.6 final Cauchy-remainder proof conclusion

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The final point c is said to lie between a and b after the proof has specialized b=x.
~~~~

**Correction or proposal**

~~~~text
The final point c is said to lie between a and x.
~~~~

**Evidence**

~~~~text
The specialized endpoint is x; retaining b leaves an unbound symbol in the conclusion.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0531

## CLP2-SRC-0530

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/series06.xml and latex/textbook/clp\_series.tex, Section 3.6 generalized mean value theorem tag

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The theorem tag is GVMT although the surrounding theorem and references use generalized mean value theorem.
~~~~

**Correction or proposal**

~~~~text
The tag is GMVT.
~~~~

**Evidence**

~~~~text
GMVT is the conventional initialism and matches the theorem referenced in the proof.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0530

## CLP2-SRC-0532

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/series06.xml, Section 3.6 limit example

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The rule name is misspelled l'Hôptial.
~~~~

**Correction or proposal**

~~~~text
The rule name is l'Hôpital.
~~~~

**Evidence**

~~~~text
This restores the standard spelling of L'Hôpital's rule.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0532

## CLP2-SRC-0533

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/series06.xml, Section 3.6 optional further limit examples

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
A sentence boundary contains duplicated terminal punctuation.
~~~~

**Correction or proposal**

~~~~text
The duplicated terminal punctuation is reduced to one full stop.
~~~~

**Evidence**

~~~~text
The duplicate mark is a mechanical source typo and carries no mathematical meaning.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0533

## CLP2-SRC-0549

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/series07.xml Niven bound paragraph and paired latex/textbook Section 3.7

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The pointwise bound is said to hold for 0 <= x <= 1 although the defined integral runs over [0, pi].
~~~~

**Correction or proposal**

~~~~text
The pointwise bound is stated on the actual interval 0 <= x <= pi.
~~~~

**Evidence**

~~~~text
The preceding inequalities were proved on [0, pi], which is the integration domain used in I_n.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0549

## CLP2-SRC-0550

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/series07.xml Niven integrated upper-bound chain and paired latex/textbook Section 3.7

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
Integrating a constant pointwise upper bound over [0, pi] omits the interval-length factor.
~~~~

**Correction or proposal**

~~~~text
Every integrated and final upper-bound chain carries the fixed factor pi.
~~~~

**Evidence**

~~~~text
If 0 <= f(x)sin(x) <= C on [0,pi], then I_n <= pi C; factorial growth still makes pi C < 1 for sufficiently large n.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0550

## CLP2-SRC-0551

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/series07.xml line 507 and paired latex/textbook Section 3.7 kth-derivative display

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The isolated kth monomial is c_k x^k/k! although the preceding polynomial expansion has c_k x^k/n!.
~~~~

**Correction or proposal**

~~~~text
The isolated kth monomial is c_k x^k/n!.
~~~~

**Evidence**

~~~~text
Differentiating c_k x^k/n! gives the displayed k!c_k/n! value and closes the integer-valued derivative argument.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0551

## CLP2-SRC-0552

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/series07.xml line 569 and paired latex/textbook Section 3.7 final I\_n restatement

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The final restatement writes x^n(a-bx)/n!, losing exponent n on the second factor.
~~~~

**Correction or proposal**

~~~~text
The final restatement writes x^n(a-bx)^n/n!.
~~~~

**Evidence**

~~~~text
This restores the polynomial f defined and used throughout the proof.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0552

## CLP2-SRC-0548

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/series07.xml line 59 and latex/textbook/clp\_series.tex Section 3.7 first decimal-series derivation

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The geometric-series summand is 10^{-p}, independent of the summation index j.
~~~~

**Correction or proposal**

~~~~text
The summand is 10^{-pj}.
~~~~

**Evidence**

~~~~text
The subsequent geometric-series evaluation and the reverse derivation both require the j-dependent exponent.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0548

## CLP2-SRC-0275

**Editorial** · localized\_in\_target\_not\_reported

pretext/text/integral11.xml and latex/textbook/clp\_integral\_notes.tex, paragraph before example eg\_MidpointErr2 / eg:MidpointErr2

*Version*  
Our AI-translated Indonesian edition. The entry concerns our edition, not the source.

**Reading or claim**

~~~~text
The source encodes 'one tenth of a millimeter' as the English ordinal construction ({1/10})^th inside mathematics, twice.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target states the quantity naturally as 1/10 milimeter in both occurrences and both formats, without an English ordinal exponent.
~~~~

**Evidence**

~~~~text
The superscript 'th' is English-language prose embedded in math rather than mathematical content; removing it is required for a natural locale-complete Indonesian edition while preserving the exact quantity.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0275
