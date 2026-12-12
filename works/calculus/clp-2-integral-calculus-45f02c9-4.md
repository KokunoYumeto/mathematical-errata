# CLP-2 · Integral Calculus

Joel Feldman, Andrew Rechnitzer and Elyse Yeager

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

120 proposed

## CLP2-SRC-0399

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.1.xml and latex/problembook/problems/prob\_s2.1.tex, application exercise 23 pressure prose

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source omits 'of' in 'force the water depends'.
~~~~

**Correction or proposal**

~~~~text
The target states that the force of the water depends on depth.
~~~~

**Evidence**

~~~~text
The missing preposition is uniquely determined by the sentence's grammar and physics.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0399

## CLP2-SRC-0401

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.1.xml and latex/problembook/problems/prob\_s2.1.tex, application exercise 27 height definition

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source calls h the distance below the top although its formulas measure h upward from the bottom.
~~~~

**Correction or proposal**

~~~~text
The target defines h as height above the bottom.
~~~~

**Evidence**

~~~~text
The bounds, slice geometry, and lifting distance all uniquely use a bottom-based height coordinate.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0401

## CLP2-SRC-0402

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.1.xml and latex/problembook/problems/prob\_s2.1.tex, application exercise 27 two work integrals

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
Two source occurrences write int_0^19.8, conflating the upper bound 1 with the factor 9.8 through accidental TeX tokenization.
~~~~

**Correction or proposal**

~~~~text
Both target occurrences write int_0^1 9.8 with the bound and factor explicit.
~~~~

**Evidence**

~~~~text
The one-metre geometry and gravitational factor uniquely determine the normalized expression and make it parser-safe.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0402

## CLP2-SRC-0403

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.1.xml and latex/problembook/problems/prob\_s2.1.tex, application exercise 28 opening

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source duplicates the word 'that'.
~~~~

**Correction or proposal**

~~~~text
The target states the sentence once without duplication.
~~~~

**Evidence**

~~~~text
This is an unambiguous typographical repair.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0403

## CLP2-SRC-0406

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.1.xml and latex/problembook/problems/prob\_s2.1.tex, application exercise 28 two shell-volume expressions

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
Two source occurrences concatenate a square exponent and the factor 2y as (...)^22y, relying on accidental TeX token adjacency.
~~~~

**Correction or proposal**

~~~~text
Both target occurrences write (...)^2 2y with an explicit multiplication space.
~~~~

**Evidence**

~~~~text
The shell radius is squared and the derivative contributes 2y; separating the tokens preserves the intended mathematics for readers and parsers.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0406

## CLP2-SRC-0405

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.1.xml and latex/problembook/problems/prob\_s2.1.tex, application exercise 28 volume notation

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source has malformed prose introducing V for volume.
~~~~

**Correction or proposal**

~~~~text
The target clearly introduces V as the volume variable.
~~~~

**Evidence**

~~~~text
The immediately following integral fixes the notation and intended grammar.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0405

## CLP2-SRC-0404

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.1.xml and latex/problembook/problems/prob\_s2.1.tex, application exercise 28 volume setup

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source's sentence around needing to know the volume is grammatically incomplete.
~~~~

**Correction or proposal**

~~~~text
The target states directly that the volume must be known.
~~~~

**Evidence**

~~~~text
The following mass-density calculation uniquely determines the intended statement.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0404

## CLP2-SRC-0393

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.1.xml and latex/problembook/problems/prob\_s2.1.tex, procedural exercise 12

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source gives the tank's cross-sectional area as 3 m^3.
~~~~

**Correction or proposal**

~~~~text
The target gives the cross-sectional area as 3 m^2.
~~~~

**Evidence**

~~~~text
Area has dimensions of length squared, and the subsequent volume computation confirms the intended value.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0393

## CLP2-SRC-0394

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.1.xml and latex/problembook/problems/prob\_s2.1.tex, procedural exercise 12 terminal integral

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source writes int_0^19.8, whose intended upper bound and multiplicative factor are only recovered accidentally by TeX tokenization.
~~~~

**Correction or proposal**

~~~~text
The target writes int_0^1 9.8 with an explicit upper bound 1 and factor 9.8.
~~~~

**Evidence**

~~~~text
The tank depth and preceding force expression uniquely determine the intended integral while the normalized form is safe for TeX and machine parsers.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0394

## CLP2-SRC-0395

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.1.xml and latex/problembook/problems/prob\_s2.1.tex, procedural exercise 17 solution

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source integrates force with respect to time and thereby produces dimensions of N s while calling the result work.
~~~~

**Correction or proposal**

~~~~text
The target includes dx/dt=1 m/s and integrates force against distance, preserving the numerical answer with dimensions of joules.
~~~~

**Evidence**

~~~~text
Mechanical work is the integral of force with respect to displacement; the stated constant speed supplies the required change of variable.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0395

## CLP2-SRC-0396

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.1.xml and latex/problembook/problems/prob\_s2.1.tex, procedural exercise 18 solution

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source equates positive spring-work and kinetic-energy quantities even though the spring's signed work and the kinetic-energy change are negative during compression.
~~~~

**Correction or proposal**

~~~~text
The target gives negative signed work and kinetic-energy change, while identifying 1/40 J and v_0^2/2 as positive magnitudes transferred to the spring and lost from kinetic energy.
~~~~

**Evidence**

~~~~text
The force opposes the displacement and the object slows, so both signed quantities are negative while their magnitudes remain positive.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0396

## CLP2-SRC-0397

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.1.xml and latex/problembook/problems/prob\_s2.1.tex, procedural exercise 19 solution

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source repeats the signed-work defect and presents the numerical safety conclusion without sharply retaining its strut-work-only idealization.
~~~~

**Correction or proposal**

~~~~text
The target distinguishes negative signed strut work from its positive magnitude and explicitly conditions the result on the stated idealization that strut work alone accounts for the kinetic-energy change.
~~~~

**Evidence**

~~~~text
The sign follows from opposition to motion; including gravity during compression would change the model and numerical conclusion, so the source's idealization must remain explicit.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0397

## CLP2-SRC-0391

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.1.xml and latex/problembook/problems/prob\_s2.1.tex, procedural exercise 7 units

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source's prose notation makes the units of a machine-ambiguous as newton-square-root-meter followed by a stray plural s.
~~~~

**Correction or proposal**

~~~~text
The target expresses the units unambiguously as N m^(1/2).
~~~~

**Evidence**

~~~~text
Because F(x)=a/sqrt(x), dimensional analysis gives a=F sqrt(x), hence N m^(1/2); the normalized form preserves the source's intended unit without token ambiguity.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0391

## CLP2-SRC-0392

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.1.xml and latex/problembook/problems/prob\_s2.1.tex, procedural exercise 8 solution

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source misspells measured as 'meausured'.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target states the measurement relation without the inherited misspelling.
~~~~

**Evidence**

~~~~text
This is an unambiguous typographical repair.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0392

## CLP2-SRC-0434

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.2.xml and latex/problembook/problems/prob\_s2.2.tex, application exercise 10, prob\_s2\_2\_limitavg / prob\_s2.2:limitavg, solution

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The solution writes dee(t) instead of dee{t}, differentiates the numerator as f(t) although the limit variable and upper endpoint are x, and concludes by saying the finite-endpoint expression integral_0^x f(t) dt 'converges or not'.
~~~~

**Correction or proposal**

~~~~text
The target uses dee{t}, applies l'Hopital with numerator derivative f(x), and states the conclusion in terms of convergence or divergence of the improper integral from 0 to infinity.
~~~~

**Evidence**

~~~~text
The differential syntax is malformed; the Fundamental Theorem gives f(x) at the moving upper endpoint; and convergence is a property of the improper integral as x tends to infinity, not of one finite-endpoint integral.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0434

## CLP2-SRC-0430

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.2.xml and latex/problembook/problems/prob\_s2.2.tex, application exercise 2, prob\_s2\_2\_var / prob\_s2.2:var, concluding explanation

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source says 'the change in magnitude involve in squaring' and calls the comparison quantity 'root-square-mean voltage'.
~~~~

**Correction or proposal**

~~~~text
The target says 'the change in magnitude involved in squaring' and uses the standard term 'root mean square voltage'.
~~~~

**Evidence**

~~~~text
The first phrase has a missing inflection, and the second reverses the established technical term root mean square; both are inherited source-language defects rather than Indonesian translation choices.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0430

## CLP2-SRC-0431

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.2.xml and latex/problembook/problems/prob\_s2.2.tex, application exercise 5, prob\_s2\_2\_quadraticaverage / prob\_s2.2:quadraticaverage, solution

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
After deriving a/3+b/2+c=a/2+b/2+c, the source simplifies it to a/3=a.
~~~~

**Correction or proposal**

~~~~text
The target simplifies it to a/3=a/2 and then a/6=0.
~~~~

**Evidence**

~~~~text
Cancelling b/2+c leaves a/2, not a, on the right; the corrected algebra yields the stated conclusion a=0.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0431

## CLP2-SRC-0432

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.2.xml and latex/problembook/problems/prob\_s2.2.tex, application exercise 6, quadratic endpoint-average generalization

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source does not require s<t, then answers 'Yes' by allowing s=t even though the average formula divides by t-s and is undefined on a one-point interval.
~~~~

**Correction or proposal**

~~~~text
The target states s<t, answers that a cannot be nonzero, and concludes a=0 from a(s-t)^2=0 with s-t nonzero.
~~~~

**Evidence**

~~~~text
An interval average of this form requires positive interval length. The s=t loophole is outside the definition and cannot support the source answer.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0432

## CLP2-SRC-0433

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.2.xml and latex/problembook/problems/prob\_s2.2.tex, application exercise 7, mirror-substitution solution

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
For u=a+b-x, the source writes dx=-dx.
~~~~

**Correction or proposal**

~~~~text
The target writes du=-dx.
~~~~

**Evidence**

~~~~text
Differentiating u=a+b-x gives du=-dx; the source equality is self-contradictory and does not define the substitution differential.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0433

## CLP2-SRC-0421

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.2.xml and latex/problembook/problems/prob\_s2.2.tex, conceptual exercise 2, prob\_s2\_2\_vel / prob\_s2.2:vel

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The problem gives only average velocity and asks for distance travelled; its solution identifies displacement with distance without ruling out reversal of direction.
~~~~

**Correction or proposal**

~~~~text
The target adds that the car does not reverse direction, computes displacement as 500 km, and then explicitly equates distance with the magnitude of displacement under that condition.
~~~~

**Evidence**

~~~~text
Average velocity determines net displacement, not total distance; no reversal is sufficient to make their magnitudes equal.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0421

## CLP2-SRC-0423

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.2.xml and latex/problembook/problems/prob\_s2.2.tex, conceptual exercise 4, expanded sample-average display in solution part (d)

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The expanded average concatenates f(a+(b-a)/n) and f(a+2(b-a)/n) with no plus sign.
~~~~

**Correction or proposal**

~~~~text
The target inserts the missing plus between the second and third sample values.
~~~~

**Evidence**

~~~~text
The numerator is the sum of all sampled function values; adjacent function values must be joined by addition.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0423

## CLP2-SRC-0422

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.2.xml and latex/problembook/problems/prob\_s2.2.tex, conceptual exercise 4, sample-coordinate solution part (b)

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The third sample point is written x=1+2(b-a)/n.
~~~~

**Correction or proposal**

~~~~text
The target writes x=a+2(b-a)/n.
~~~~

**Evidence**

~~~~text
Left-endpoint samples begin at a and advance by (b-a)/n; the third sample is therefore a+2(b-a)/n.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0422

## CLP2-SRC-0424

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.2.xml and latex/problembook/problems/prob\_s2.2.tex, conceptual exercise 5, hint and comparison counterexample in solution part (b)

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The hint suggests that f(0) may greatly exceed g(0), although changing one point cannot affect an integral average; the counterexample then defines f(x)=100 for 0<=x<=0.01 while simultaneously claiming f(x)<=g(x)=0 for every x in [0.01,10].
~~~~

**Correction or proposal**

~~~~text
The target makes the hint refer to values throughout [0,0.01), and uses f(x)=100 for 0<=x<0.01 and zero otherwise, so f<=g holds on [0.01,10].
~~~~

**Evidence**

~~~~text
The average can change only if the functions differ on a positive-length set, not merely at x=0. Including x=0.01 in the nonzero branch also violates the hypothesis at the shared endpoint; the half-open interval repairs both parts without changing the intended counterexample average.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0424

## CLP2-SRC-0427

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.2.xml and latex/problembook/problems/prob\_s2.2.tex, procedural exercise 12, prob\_s2\_2\_RMS3 / prob\_s2.2:RMS3, Hooke-law statement, answer, and solution

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source gives the spring's force as F(t)=+3f(t), treating the restoring force as pointing in the same direction as displacement.
~~~~

**Correction or proposal**

~~~~text
The target consistently gives the restoring force as F(t)=-3f(t)=-3 sin(pi t), including the hint, answer, average calculation, and RMS expression.
~~~~

**Evidence**

~~~~text
For signed displacement f(t), Hooke's restoring force is F=-kf; the negative sign encodes opposition to displacement and does not alter the RMS magnitude.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0427

## CLP2-SRC-0429

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.2.xml and latex/problembook/problems/prob\_s2.2.tex, procedural exercise 12, prob\_s2\_2\_RMS3 / prob\_s2.2:RMS3, prose after solution part (b)

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source contains the malformed phrases 'This it doesn't tell us' and 'force in one direction at is cancelled out'.
~~~~

**Correction or proposal**

~~~~text
The target states grammatically that the zero average reveals little about the usual force magnitude and only shows that forces in opposite directions cancel at different times.
~~~~

**Evidence**

~~~~text
Both source phrases contain unambiguous stray words that obscure the intended explanation; the correction changes no mathematical conclusion.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0429

## CLP2-SRC-0428

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.2.xml and latex/problembook/problems/prob\_s2.2.tex, procedural exercise 12, prob\_s2\_2\_RMS3 / prob\_s2.2:RMS3, solution part (a)

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The solution calls f(t) a displacement in metres although the statement and spring constant use centimetres, and its display writes F(x) while every quantity depends on t.
~~~~

**Correction or proposal**

~~~~text
The target says f(t) is measured in centimetres and writes F(t) throughout.
~~~~

**Evidence**

~~~~text
Using centimetres preserves the stated N/cm units, and the force variable must match the time variable used by f(t).
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0428

## CLP2-SRC-0425

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.2.xml and latex/problembook/problems/prob\_s2.2.tex, procedural exercise 3, trigonometric identity in the solution

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source states cos^2(x) dx = (1+cos(2x))/2, with a stray differential only on the left side.
~~~~

**Correction or proposal**

~~~~text
The target states cos^2(x) = (1+cos(2x))/2.
~~~~

**Evidence**

~~~~text
The double-angle identity is an equality of functions; attaching dx to only one side makes the displayed identity malformed.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0425

## CLP2-SRC-0426

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.2.xml and latex/problembook/problems/prob\_s2.2.tex, procedural exercise 8, carbon-dioxide solution part (a)

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The red zero term is typeset as textcolor{red}{(5/876)(0}}, with its closing brace and parenthesis in the wrong order.
~~~~

**Correction or proposal**

~~~~text
The target writes textcolor{red}{(5/876)(0)} with balanced grouping.
~~~~

**Evidence**

~~~~text
The source grouping leaves an unmatched parenthesis inside the color command and can break or misrender the formula.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0426

## CLP2-SRC-0442

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.3.xml and latex/problembook/problems/prob\_s2.3.tex, application prob\_s2\_3\_cone2 / prob\_s2.3:cone2 hourglass answer and concluding solution

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The problem asks for work and computes force times distance, but reports approximately 0.833 N/newtons.
~~~~

**Correction or proposal**

~~~~text
The target reports approximately 0.833 J/joule.
~~~~

**Evidence**

~~~~text
The displayed computation multiplies kg by m/sec^2 by m, whose SI unit is kg m^2/sec^2 = joule; newton is a force unit and is dimensionally incorrect for work.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0442

## CLP2-SRC-0439

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.3.xml and latex/problembook/problems/prob\_s2.3.tex, conceptual introduction before prob\_s2\_3\_rod / prob\_s2.3:rod

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source says that understanding the derivations 'will you allow to generalize' the ideas.
~~~~

**Correction or proposal**

~~~~text
The target states naturally that understanding the derivations will allow the reader to generalize the ideas.
~~~~

**Evidence**

~~~~text
The authority phrase has an unambiguous stray pronoun and missing object; repairing it restores the intended grammar without changing the instruction.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0439

## CLP2-SRC-0440

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.3.xml and latex/problembook/problems/prob\_s2.3.tex, conceptual prob\_s2\_3\_rod / prob\_s2.3:rod part b and solution

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The approximation is indexed by n, but one source occurrence describes the limit as x goes to infinity.
~~~~

**Correction or proposal**

~~~~text
The target consistently takes the limit as n tends to infinity.
~~~~

**Evidence**

~~~~text
The Riemann-sum approximation is \bar x_n and the number of subintervals is n; x is the integration variable and is bounded on [a,b].
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0440

## CLP2-SRC-0441

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.3.xml and latex/problembook/problems/prob\_s2.3.tex, conceptual prob\_s2\_3\_xbar / prob\_s2.3:xbar statement

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The upper boundary is written T(X) although the same statement defines the region and lower boundary using the variable x.
~~~~

**Correction or proposal**

~~~~text
The target writes T(x).
~~~~

**Evidence**

~~~~text
The function argument must be the running coordinate x; capital X is otherwise undefined in this exercise.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0441

## CLP2-SRC-0443

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.3.xml and latex/problembook/problems/prob\_s2.3.tex, procedural centroid exercise with elliptical boundary, hint

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source says sin(1/2)=pi/6.
~~~~

**Correction or proposal**

~~~~text
The target says arcsin(1/2)=pi/6.
~~~~

**Evidence**

~~~~text
The sine of 1/2 is not pi/6; pi/6 is the principal inverse-sine value of 1/2. The hint requires the inverse trigonometric identity.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0443

## CLP2-SRC-0444

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.3.xml and latex/problembook/problems/prob\_s2.3.tex, procedural centroid exercise with exponential and linear boundaries, horizontal-slice diagram

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The horizontal-slice diagram labels the left boundary L(x)=0 while every other boundary in that diagram is expressed as a function of y.
~~~~

**Correction or proposal**

~~~~text
The target labels the left boundary L(y)=0.
~~~~

**Evidence**

~~~~text
For horizontal slices the left and right boundary functions are functions of the vertical coordinate y; the adjacent labels L(y), R(y), and the subsequent integrals confirm the intended argument.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0444

## CLP2-SRC-0472

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.4.xml and latex/problembook/problems/prob\_s2.4.tex, Section 2.4 application exercise 2001A integral-equation IVP

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source claims the solution increases for every x>=0 and omits the pole and maximal interval of f(x)=(4-e^x)/(2-e^x).
~~~~

**Correction or proposal**

~~~~text
The target uses uniqueness to keep the solution through f(0)=3 above the equilibrium f=2, removes the absolute values on its maximal interval, and states x in (-infinity,log 2) in the answer and solution.
~~~~

**Evidence**

~~~~text
The denominator vanishes at x=log 2, so the solution cannot exist for every nonnegative x; the maximal connected interval containing 0 is exactly (-infinity,log 2).
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0472

## CLP2-SRC-0454

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.4.xml and latex/problembook/problems/prob\_s2.4.tex, Section 2.4 application exercise M121 1999A, final domain interval in the solution

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The solution ends with -arccos(1-log 2)) > x > arccos(1-log 2), containing an extra closing parenthesis and reversed inequalities, although the exercise answer immediately above gives the correct interval.
~~~~

**Correction or proposal**

~~~~text
The solution now ends with -arccos(1-log 2) < x < arccos(1-log 2), matching the answer and the preceding domain analysis.
~~~~

**Evidence**

~~~~text
The maximal interval containing x=0 is bounded on the left by the negative singular point and on the right by the positive singular point; the authority's final displayed inequality is impossible as written and contradicts its own answer.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0454

## CLP2-SRC-0455

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.4.xml and latex/problembook/problems/prob\_s2.4.tex, Section 2.4 conceptual exercise 1(b), derivative stated in the solution

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
For y=-2/(x^2+1), the derivative is printed as 4x/(x+1)^2.
~~~~

**Correction or proposal**

~~~~text
The derivative is 4x/(x^2+1)^2.
~~~~

**Evidence**

~~~~text
Differentiating -2(x^2+1)^(-1) gives 4x(x^2+1)^(-2); the next displayed calculation already uses the corrected denominator.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0455

## CLP2-SRC-0456

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.4.xml and latex/problembook/problems/prob\_s2.4.tex, Section 2.4 conceptual exercise 1(c), final comparison in the solution

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
After evaluating (y')^2+y', the solution compares the result with y' using != y'.
~~~~

**Correction or proposal**

~~~~text
The result is compared with y using != y.
~~~~

**Evidence**

~~~~text
The differential equation being tested is (y')^2+y'=y, so failure must be established by comparison with its right-hand side y, not with y'.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0456

## CLP2-SRC-0457

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.4.xml and latex/problembook/problems/prob\_s2.4.tex, Section 2.4 conceptual exercise 4, closing conclusion

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The work proves C=0, then says f(x)+C is not a solution for any constant C.
~~~~

**Correction or proposal**

~~~~text
The Indonesian conclusion states that f(x)+C is not a solution for an arbitrary constant C, while preserving that C=0 is the sole admissible case.
~~~~

**Evidence**

~~~~text
The zero constant reproduces f and therefore is a solution; the intended answer is that the assertion does not hold for arbitrary C, not that no constant works.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0457

## CLP2-SRC-0458

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.4.xml and latex/problembook/problems/prob\_s2.4.tex, Section 2.4 conceptual exercise 5, final remark

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The English source misspells occurs as occurrs.
~~~~

**Correction or proposal**

~~~~text
The Indonesian translation uses the correctly spelled equivalent terjadi.
~~~~

**Evidence**

~~~~text
This is a determined source spelling error removed by translation without changing meaning.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0458

## CLP2-SRC-0459

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.4.xml and latex/problembook/problems/prob\_s2.4.tex, Section 2.4 conceptual exercise 8, direction-field explanation

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
A zero-slope mark at y=2 is said to agree with the computed derivative when y=0.
~~~~

**Correction or proposal**

~~~~text
The zero-slope mark at y=2 is said to agree with the computed derivative when y=2.
~~~~

**Evidence**

~~~~text
For y'=y/2-1, the derivative equals zero at y=2; at y=0 it equals -1, as the adjacent sentence correctly states.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0459

## CLP2-SRC-0460

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.4.xml and latex/problembook/problems/prob\_s2.4.tex, Section 2.4 conceptual exercise 8, later direction-field explanation

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The English sentence says but we now y'=..., omitting know.
~~~~

**Correction or proposal**

~~~~text
The Indonesian sentence naturally states that we now have the formula y'=..., with complete grammar.
~~~~

**Evidence**

~~~~text
This is a determined missing-word error removed by translation without altering the formula or argument.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0460

## CLP2-SRC-0461

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.4.xml and latex/problembook/problems/prob\_s2.4.tex, Section 2.4 conceptual exercise 9, first direction-field monotonicity bullet

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
With x increasing and y fixed, the source says y decreases.
~~~~

**Correction or proposal**

~~~~text
With x increasing and y fixed, the target says y' decreases.
~~~~

**Evidence**

~~~~text
The field equation is y'=y-x/2; holding y fixed while increasing x decreases the displayed slope y', not the fixed coordinate y.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0461

## CLP2-SRC-0462

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.4.xml and latex/problembook/problems/prob\_s2.4.tex, Section 2.4 conceptual exercise 9, second direction-field monotonicity bullet

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
With y increasing and x fixed, the source says y increases.
~~~~

**Correction or proposal**

~~~~text
With y increasing and x fixed, the target says y' increases.
~~~~

**Evidence**

~~~~text
The field equation is y'=y-x/2; holding x fixed while increasing y increases the displayed slope y', while saying the already-assumed y increases is tautological.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0462

## CLP2-SRC-0463

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.4.xml and latex/problembook/problems/prob\_s2.4.tex, Section 2.4 conceptual exercise 9, y'=-1 coordinate list and yellow TikZ points

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
For y'=-1 the source derives y=-1+x/2 but lists (0,-1), (2,-2), and (4,-3); its yellow plot instead uses the first three correct points but omits (6,2).
~~~~

**Correction or proposal**

~~~~text
The prose and yellow plot consistently use (0,-1), (2,0), (4,1), and (6,2).
~~~~

**Evidence**

~~~~text
Substitution into y=-1+x/2 gives exactly those four in-grid points; the source prose has the wrong sign trend and the figure's otherwise correct sequence is incomplete.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0463

## CLP2-SRC-0464

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.4.xml and latex/problembook/problems/prob\_s2.4.tex, Section 2.4 procedural exercise 10, exam 2014A

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source infers x>=1 from y(1)=-1, removes absolute values on that basis, and does not state the maximal solution interval.
~~~~

**Correction or proposal**

~~~~text
The target uses that the connected interval through x=1 cannot cross the ODE singularity x=0, hence x>0; it selects the correct local sign branch, obtains y=1/(1-2x), and states the maximal interval (1/2,infinity).
~~~~

**Evidence**

~~~~text
An initial condition at x=1 does not imply x>=1. The explicit solution has its nearest pole at x=1/2, so the maximal connected interval containing 1 is (1/2,infinity).
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0464

## CLP2-SRC-0465

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.4.xml and latex/problembook/problems/prob\_s2.4.tex, Section 2.4 procedural exercise 12, exam M105 2013A

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source infers x>=1 from the initial point and omits the exact maximal interval of the square-root solution.
~~~~

**Correction or proposal**

~~~~text
The target justifies x>0 from the connected interval through x=1, solves the radicand inequality, and states the maximal interval (1/(2e^2-1),infinity).
~~~~

**Evidence**

~~~~text
The normal form is singular at x=0, while the radicand first vanishes at x=1/(2e^2-1); this is the left endpoint of the maximal interval containing 1.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0465

## CLP2-SRC-0469

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.4.xml and latex/problembook/problems/prob\_s2.4.tex, Section 2.4 root-mean-square exercise, statement and equivalent-form hint

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
Both surfaces write the integration differential with parenthesized notation dee(t) at two logical occurrences.
~~~~

**Correction or proposal**

~~~~text
Both target surfaces use the macro's required braced form dee{t} at both occurrences.
~~~~

**Evidence**

~~~~text
The macro is defined with a mandatory braced argument; the surrounding integrals and every adjacent use confirm t is the differential variable.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0469

## CLP2-SRC-0473

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.4.xml and latex/problembook/problems/prob\_s2.4.tex, Section 2.4 spherical-tank application hint

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source misspells Torricelli as Toricelli.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target uses the standard proper-name spelling Torricelli.
~~~~

**Evidence**

~~~~text
The law is named after Evangelista Torricelli; the correction is a high-confidence proper-name spelling repair.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0473

## CLP2-SRC-0467

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.4.xml, Section 2.4 application exercise M121 2001A cylindrical-tank solution TikZ CDATA

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The PreTeXt latex-image CDATA contains three literal opening p tags and three literal closing p tags embedded in the TikZ program.
~~~~

**Correction or proposal**

~~~~text
The target removes only the six stray markup fragments and retains the uninterrupted TikZ program proved by the paired LaTeX source.
~~~~

**Evidence**

~~~~text
The fragments are not PreTeXt elements because they occur inside CDATA, but they are invalid TikZ input and break rendering; the paired LaTeX figure establishes the intended bytes.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0467

## CLP2-SRC-0466

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.4.xml, Section 2.4 procedural exercise 12, exam M105 2013A

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The PreTeXt solution says y(1)=1.
~~~~

**Correction or proposal**

~~~~text
The PreTeXt target says y(1)=2, matching the problem statement and paired LaTeX.
~~~~

**Evidence**

~~~~text
Direct substitution into the stated initial condition gives y(1)=2; the paired LaTeX source supplies the same value.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0466

## CLP2-SRC-0470

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.4.xml, Section 2.4 root-mean-square exercise, Equation E3

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The PreTeXt denominator contains 2(x!!a), omitting the subtraction sign.
~~~~

**Correction or proposal**

~~~~text
The target denominator is 2(x-a), with local negative spacing preserved as 2(x!-!a), matching the paired LaTeX and preceding equations.
~~~~

**Evidence**

~~~~text
Differentiating 1/sqrt(x-a) produces the factor 1/[2(x-a)]; the paired LaTeX surface independently confirms it.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0470

## CLP2-SRC-0413

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.1.xml and latex/problembook/problems/prob\_s3.1.tex, application exercise 3 solution

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source replaces sqrt(1)-sqrt(2) by -1 in the limit derivation.
~~~~

**Correction or proposal**

~~~~text
The target records that the bracketed factor tends to 1-sqrt(2), which is negative, and therefore its product with n tends to negative infinity.
~~~~

**Evidence**

~~~~text
1-sqrt(2) is not -1, but its strict negativity uniquely preserves the final extended-real limit.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0413

## CLP2-SRC-0414

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.1.xml and latex/problembook/problems/prob\_s3.1.tex, application exercise 6 figure

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The three diagrams label areas A(3), A(4), and A(5) although the exercise defines the sequence A_n.
~~~~

**Correction or proposal**

~~~~text
The target labels the diagrams A_3, A_4, and A_5 in both figure surfaces.
~~~~

**Evidence**

~~~~text
Subscript notation makes the figures consistent with the sequence defined in the statement.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0414

## CLP2-SRC-0415

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.1.xml and latex/problembook/problems/prob\_s3.1.tex, application exercise 8 solution 2

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
After defining g(x), the second method concludes with the unrelated expression lim f(x)=e^3.
~~~~

**Correction or proposal**

~~~~text
The target concludes the second method with lim g(x)=e^3.
~~~~

**Evidence**

~~~~text
The entire second method operates on g, so the source's f is an unambiguous carryover from method 1.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0415

## CLP2-SRC-0407

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.1.xml and latex/problembook/problems/prob\_s3.1.tex, conceptual exercise 2

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source asks for and affirms unconditional equality of two limits merely because the sequences have a common tail, even when neither limit exists.
~~~~

**Correction or proposal**

~~~~text
The target states that the two sequences converge equivalently and that their limits are equal when they converge.
~~~~

**Evidence**

~~~~text
A common tail preserves convergence and, conditional on existence, the limit value; equality is not defined for two nonexistent limits.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0407

## CLP2-SRC-0408

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.1.xml and latex/problembook/problems/prob\_s3.1.tex, conceptual exercise 3 solution

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source equates a_(2n+5)/b_n to A/B term by term.
~~~~

**Correction or proposal**

~~~~text
The target places the missing n-to-infinity limit around a_(2n+5)/b_n before equating it to A/B.
~~~~

**Evidence**

~~~~text
The hypotheses determine the quotient's limit, not every term of the quotient sequence.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0408

## CLP2-SRC-0409

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.1.xml and latex/problembook/problems/prob\_s3.1.tex, conceptual exercise 8 solution

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source duplicates the limit operator in lim lim_(n to infinity) a_n.
~~~~

**Correction or proposal**

~~~~text
The target retains exactly one limit operator.
~~~~

**Evidence**

~~~~text
The duplicate is an unambiguous typographical error.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0409

## CLP2-SRC-0410

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.1.xml and latex/problembook/problems/prob\_s3.1.tex, conceptual exercise 9 answer

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source reports cos(220) approximately as 0.09961.
~~~~

**Correction or proposal**

~~~~text
The target reports a_220=cos(220) approximately as 0.9961.
~~~~

**Evidence**

~~~~text
Direct evaluation gives cos(220 radians)=0.9960851708..., consistent with the source solution and inconsistent with the answer's decimal point.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0410

## CLP2-SRC-0411

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.1.xml and latex/problembook/problems/prob\_s3.1.tex, procedural exercise 8 solution 2

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source differentiates expressions in the discrete sequence index n while invoking l'Hopital's rule.
~~~~

**Correction or proposal**

~~~~text
The target defines the real-variable function F(x)=e^x/(2^x+x^2), applies l'Hopital as x tends to infinity, and then infers the sequence limit from b_n=F(n).
~~~~

**Evidence**

~~~~text
l'Hopital's rule applies to differentiable real-variable functions, not directly to discrete sequences.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0411

## CLP2-SRC-0412

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.1.xml and latex/problembook/problems/prob\_s3.1.tex, procedural exercise 9 solution

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source states n!=n(n-1)...(2)(1) for every nonnegative integer n without specifying the empty product at n=0.
~~~~

**Correction or proposal**

~~~~text
The target states the displayed product for positive integers and separately defines 0!=1.
~~~~

**Evidence**

~~~~text
The product display is literal only for positive n; the standard zero-factorial convention must be stated separately.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0412

## CLP2-SRC-0497

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.3.xml and latex/problembook/problems/prob\_s3.3.tex, Section 3.3 M105 2013A solution

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The solution mixes a_n with a k-indexed derivation and writes an unindexed comparison quantity b.
~~~~

**Correction or proposal**

~~~~text
The target consistently uses a_k and b_k throughout the k-indexed comparison.
~~~~

**Evidence**

~~~~text
Consistent subscripts bind both sequences to the active index and remove two otherwise free or mismatched symbols.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0497

## CLP2-SRC-0503

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.3.xml and latex/problembook/problems/prob\_s3.3.tex, Section 3.3 Zipf-law solution

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The prose calls the derivation of alpha<100/log(20001) a lower bound and the derivation of alpha>100/(1+log(20000)) an upper bound.
~~~~

**Correction or proposal**

~~~~text
The target labels the first as an upper bound and the second as a lower bound.
~~~~

**Evidence**

~~~~text
The displayed inequality directions determine the bound types; the source prose reverses them.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0503

## CLP2-SRC-0504

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.3.xml and latex/problembook/problems/prob\_s3.3.tex, Section 3.3 Zipf-law solution

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
One integral upper limit is printed as 20,00 while the surrounding word count and logarithm use 20,000.
~~~~

**Correction or proposal**

~~~~text
The target uses 20,000 consistently.
~~~~

**Evidence**

~~~~text
The missing zero is an unambiguous numeric transcription error in a repeated quantity.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0504

## CLP2-SRC-0486

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.3.xml and latex/problembook/problems/prob\_s3.3.tex, Section 3.3 age-threshold analogy solution

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source encloses 'not as old as Olaf' in raw braces; PreTeXt exposes them as reader text while LaTeX treats them only as grouping.
~~~~

**Correction or proposal**

~~~~text
Both target surfaces emphasize the phrase without rendering literal braces.
~~~~

**Evidence**

~~~~text
The paired formats disagree on visible punctuation. Semantic emphasis is the stable common intent and avoids stray braces in the structured reader.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0486

## CLP2-SRC-0500

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.3.xml and latex/problembook/problems/prob\_s3.3.tex, Section 3.3 application improper-integral solution

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
After comparing |sin x|/(1+x^2), the first conclusion repeats the non-absolute sine integral, making the following consequence a duplicate.
~~~~

**Correction or proposal**

~~~~text
The target first concludes convergence of the absolute-value integral and then convergence of the original sine integral.
~~~~

**Evidence**

~~~~text
The comparison proves absolute convergence; ordinary convergence follows from it. Restoring the absolute-value bars makes the two-step argument valid and nonduplicative.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0500

## CLP2-SRC-0502

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.3.xml and latex/problembook/problems/prob\_s3.3.tex, Section 3.3 application truncation-error bound

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
After proving E_N is at most 2e^{-sqrt(N)}, the source writes E_14=2e^{-sqrt(14)}.
~~~~

**Correction or proposal**

~~~~text
The target writes E_14 less than or equal to 2e^{-sqrt(14)}=0.047.
~~~~

**Evidence**

~~~~text
The integral argument establishes an upper bound, not equality; the corrected relation is the one needed to justify truncation.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0502

## CLP2-SRC-0501

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.3.xml and latex/problembook/problems/prob\_s3.3.tex, Section 3.3 application truncation-error comparison

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The comparison's right side is e^{sqrt(n)}/sqrt(n), despite every surrounding term being e^{-sqrt(n)}/sqrt(n).
~~~~

**Correction or proposal**

~~~~text
The target uses e^{-sqrt(n)}/sqrt(n) on the right side.
~~~~

**Evidence**

~~~~text
The function is decreasing and the subsequent integral comparison requires the negative exponent; the positive exponent would make the inequality false.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0501

## CLP2-SRC-0481

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.3.xml and latex/problembook/problems/prob\_s3.3.tex, Section 3.3 conceptual direct-comparison exercise

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source repeatedly calls {a_n} a red or blue series and says a positive sequence converges or diverges to infinity with partial sums always increasing without bound.
~~~~

**Correction or proposal**

~~~~text
The target calls {a_n} the red or blue sequence and states that the partial sums of the series formed from a positive-term sequence increase, with the series either converging to a finite value or diverging to positive infinity.
~~~~

**Evidence**

~~~~text
A braced family {a_n} is a sequence, whereas sum a_n is the associated series. Increasing partial sums need not be unbounded in the convergent case. The correction preserves the comparison-test direction while removing two inherited conceptual falsehoods.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0481

## CLP2-SRC-0485

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.3.xml and latex/problembook/problems/prob\_s3.3.tex, Section 3.3 conceptual integral-test applicability exercise

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source says f(x) is positive for every integer n, mixing an unbound x with a quantified n.
~~~~

**Correction or proposal**

~~~~text
The target states f(n)>0 for every integer n before separately examining whether f(x) is decreasing.
~~~~

**Evidence**

~~~~text
The exercise is distinguishing sampled sequence values from behavior of the continuous extension. Consistent variable binding is necessary for the stated positivity claim.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0485

## CLP2-SRC-0482

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.3.xml and latex/problembook/problems/prob\_s3.3.tex, Section 3.3 conceptual integral-test counterexample hint

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The hint says the integral and series both increase or both decrease when the integral-test hypotheses hold.
~~~~

**Correction or proposal**

~~~~text
The target says the integral and series are both convergent or both divergent.
~~~~

**Evidence**

~~~~text
The integral test establishes equivalence of convergence, not common monotonic direction. The source wording misstates the theorem used by the exercise.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0482

## CLP2-SRC-0484

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.3.xml and latex/problembook/problems/prob\_s3.3.tex, Section 3.3 conceptual invalid-integral-test argument

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The argument defines f(x)=sin(pi x)+2 but justifies positivity using sin(x)+2.
~~~~

**Correction or proposal**

~~~~text
The target consistently uses sin(pi x)+2 greater than or equal to -1+2=1.
~~~~

**Evidence**

~~~~text
The positivity bound is valid for the defined function, but the source silently changes its argument inside the justification. The correction restores variable-expression consistency without changing the intended invalid-test example.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0484

## CLP2-SRC-0483

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.3.xml and latex/problembook/problems/prob\_s3.3.tex, Section 3.3 conceptual sine-integral counterexample solution

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
After integrating sin(pi x), the source drops the coefficient 1/pi from the cos(pi R) term in the final limit expression.
~~~~

**Correction or proposal**

~~~~text
The target retains the exact antiderivative coefficient and writes lim_{R to infinity}[-(1/pi)cos(pi R)-1/pi].
~~~~

**Evidence**

~~~~text
The antiderivative of sin(pi x) is -(1/pi)cos(pi x). Dropping the factor makes the displayed equality false even though the divergence conclusion remains correct.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0483

## CLP2-SRC-0493

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.3.xml and latex/problembook/problems/prob\_s3.3.tex, Section 3.3 procedural geometric-series solution

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The factorization ends 3^{k+2}=3^k 3^2=9 times 3^2.
~~~~

**Correction or proposal**

~~~~text
The target ends the exact factorization with 9 times 3^k.
~~~~

**Evidence**

~~~~text
Since 3^{k+2}=3^k times 9, the repeated exponent 2 is an algebraic typo.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0493

## CLP2-SRC-0498

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.3.xml and latex/problembook/problems/prob\_s3.3.tex, Section 3.3 procedural integral-test explanation

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source quantifies n while asserting monotonic behavior of the continuous function f(x).
~~~~

**Correction or proposal**

~~~~text
The target quantifies x greater than or equal to 3 when discussing f(x).
~~~~

**Evidence**

~~~~text
The integral test requires the continuous extension's behavior on a real interval; the source variable n is unbound in that assertion.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0498

## CLP2-SRC-0494

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.3.xml and latex/problembook/problems/prob\_s3.3.tex, Section 3.3 procedural limit-comparison solution

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The concluding series changes the numerator from n^2+1 to n^1+1.
~~~~

**Correction or proposal**

~~~~text
The target consistently retains n^2+1.
~~~~

**Evidence**

~~~~text
The comparison calculation and original summand both use n^2+1; n^1+1 is a transcription error.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0494

## CLP2-SRC-0495

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.3.xml and latex/problembook/problems/prob\_s3.3.tex, Section 3.3 procedural p-series comparison

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
A sum indexed by n has summand 1/k^{7/6}.
~~~~

**Correction or proposal**

~~~~text
The target uses 1/n^{7/6} in the n-indexed sum.
~~~~

**Evidence**

~~~~text
The free k is inconsistent with the summation index; the surrounding derivation later uses k only after explicitly switching notation.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0495

## CLP2-SRC-0496

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.3.xml and latex/problembook/problems/prob\_s3.3.tex, Section 3.3 procedural p-series explanation

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source calls p the ratio of a p-series.
~~~~

**Correction or proposal**

~~~~text
The target identifies p as the exponent.
~~~~

**Evidence**

~~~~text
In sum 1/n^p, p is the exponent; a p-series has no common ratio in general.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0496

## CLP2-SRC-0499

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.3.xml and latex/problembook/problems/prob\_s3.3.tex, Section 3.3 procedural ratio statement

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source claims a_{n+1}/a_n is strictly less than 1 for every n greater than or equal to 1, although equality holds at n=1.
~~~~

**Correction or proposal**

~~~~text
The target states that the ratio is not greater than 1 for n greater than or equal to 1.
~~~~

**Evidence**

~~~~text
The non-strict inequality is exact at the boundary and retains the monotonicity conclusion.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0499

## CLP2-SRC-0515

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.4.xml and latex/problembook/problems/prob\_s3.4.tex, Section 3.4 application alternating-series error estimate

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
Part (a) defines a_n=24n^2e^{-n^3} as a positive magnitude, but part (b) then equates S=sum a_n with the signed alternating series and says the error lies between zero and the first omitted a_{N+1}.
~~~~

**Correction or proposal**

~~~~text
Part (b) defines b_n=24n^2e^{-n^3}, writes S=sum (-1)^{n-1}b_n and S_N=sum_{n=1}^N(-1)^{n-1}b_n, and states the exact bound 0<=|S-S_N|<=b_{N+1} (specifically b_6 for N=5).
~~~~

**Evidence**

~~~~text
The alternating-series error theorem is stated in terms of decreasing positive magnitudes; separating b_n from the signed summands removes the contradictory equality and makes the absolute omitted-term bound valid for either remainder sign.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0515

## CLP2-SRC-0514

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.4.xml and latex/problembook/problems/prob\_s3.4.tex, Section 3.4 application solution for the piecewise sequence a\_n

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The definition gives a_n=n^2 when n is not prime, but the absolute-value computation inserts -n^2/e^n.
~~~~

**Correction or proposal**

~~~~text
For nonprime n the target writes |a_n/e^n|=|n^2/e^n|=n^2/e^n.
~~~~

**Evidence**

~~~~text
The negative sign belongs only to the prime branch a_n=-e^(n/2); inserting it in the nonprime branch contradicts the piecewise definition.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0514

## CLP2-SRC-0512

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.4.xml and latex/problembook/problems/prob\_s3.4.tex, Section 3.4 cosine-series approximation solution

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
After correctly stating the remainder bound 1/(2(N+1))!, the source evaluates it as 1/(2(N+1)!)=1/40320 for N=3.
~~~~

**Correction or proposal**

~~~~text
The target consistently writes 1/(2(N+1))!=1/40320 for N=3.
~~~~

**Evidence**

~~~~text
For N=3 the first omitted cosine-series denominator is 8!=(2(N+1))!, whereas 2(N+1)!=48 and would not equal 40320.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0512

## CLP2-SRC-0513

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.4.xml and latex/problembook/problems/prob\_s3.4.tex, Section 3.4 cosine-series partial-sum display

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The summation is indexed by N from 0 to 3, but its summand uses n.
~~~~

**Correction or proposal**

~~~~text
The target indexes the sum by n from 0 to 3, matching the summand (-1)^n/(2n)!.
~~~~

**Evidence**

~~~~text
A finite sum requires the same bound index in its limits and summand; N was otherwise free in the displayed summand.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0513

## CLP2-SRC-0511

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.4.xml and latex/problembook/problems/prob\_s3.4.tex, Section 3.4 procedural comparison proof for sum (sin n/4-1/8)^n

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
After defining the series with sin n, six displayed or inline expressions in its comparison proof use sin x.
~~~~

**Correction or proposal**

~~~~text
The target consistently uses sin n throughout the sequence and series comparison.
~~~~

**Evidence**

~~~~text
The summand is indexed by the integer n; x is otherwise unbound in the proof and changes the expression being compared.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0511

## CLP2-SRC-0510

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.4.xml and latex/problembook/problems/prob\_s3.4.tex, Section 3.4 procedural logarithmic-series solution

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source asserts that the continuous function f(x) is positive and decreasing for n>=3.
~~~~

**Correction or proposal**

~~~~text
The target states that f(x) is positive and decreasing for x>=3.
~~~~

**Evidence**

~~~~text
The assertion concerns the real-variable function used by the integral test; x, not the discrete index n, is the bound variable.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0510

## CLP2-SRC-0516

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.4.xml and latex/problembook/problems/prob\_s3.4.tex, Section 3.4 procedural solution for sum sin(n)/n^2

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The solution calls the displayed infinite series a sequence.
~~~~

**Correction or proposal**

~~~~text
The target calls it a series and continues to discuss its terms.
~~~~

**Evidence**

~~~~text
A sequence is the ordered family of terms, while the displayed object is their infinite sum; the source immediately applies series convergence tests to it.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0516

## CLP2-SRC-0524

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.5.xml and latex/problembook/problems/prob\_s3.5.tex, Section 3.5 critical-point exercise answer

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The short answer omits the A_2=0 case stated in the solution.
~~~~

**Correction or proposal**

~~~~text
The target adds that the second-derivative test is inconclusive when A_2=0.
~~~~

**Evidence**

~~~~text
The question asks for the relationship for all values of A_2.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0524

## CLP2-SRC-0519

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.5.xml and latex/problembook/problems/prob\_s3.5.tex, Section 3.5 derivative exercise answer

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The displayed derivative answer is labelled f(x).
~~~~

**Correction or proposal**

~~~~text
The target labels the displayed derivative as f'(x).
~~~~

**Evidence**

~~~~text
The question requests f'(x), and the displayed summand is the derivative.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0519

## CLP2-SRC-0521

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.5.xml and latex/problembook/problems/prob\_s3.5.tex, Section 3.5 differentiated-series solution

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The differentiated series is temporarily reindexed from n=1 to n=0, introducing division by zero.
~~~~

**Correction or proposal**

~~~~text
The target keeps the lower summation index n=1.
~~~~

**Evidence**

~~~~text
The given equation, following row, and answer all use n=1, and the n=0 term is undefined.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0521

## CLP2-SRC-0522

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.5.xml and latex/problembook/problems/prob\_s3.5.tex, Section 3.5 endpoint check

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source says that leaves x\pm1.
~~~~

**Correction or proposal**

~~~~text
The target says that leaves x=\pm1.
~~~~

**Evidence**

~~~~text
The equality sign is required to identify the two endpoint values.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0522

## CLP2-SRC-0527

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.5.xml and latex/problembook/problems/prob\_s3.5.tex, Section 3.5 factorial-series convergence exercise

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The lower summation bound a and centre c are both called positive constants.
~~~~

**Correction or proposal**

~~~~text
The target requires a to be a positive integer and c to be a real constant.
~~~~

**Evidence**

~~~~text
A summation lower bound must be integral, while a power-series centre need not be positive.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0527

## CLP2-SRC-0528

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.5.xml and latex/problembook/problems/prob\_s3.5.tex, Section 3.5 factorial-series convergence solution

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The example changes the already defined lower summation bound from n=a to n=0.
~~~~

**Correction or proposal**

~~~~text
The target retains n=a in the example series.
~~~~

**Evidence**

~~~~text
The surrounding exercise assumes a is positive, and changing the lower bound is unnecessary for the convergence argument.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0528

## CLP2-SRC-0525

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.5.xml and latex/problembook/problems/prob\_s3.5.tex, Section 3.5 log(1.05) exercise answer

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The short answer gives only the polynomial and omits the requested rational approximation.
~~~~

**Correction or proposal**

~~~~text
The target also gives the rational approximation 93677/1920000.
~~~~

**Evidence**

~~~~text
The statement asks for both outputs, and the solution derives this exact rational value.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0525

## CLP2-SRC-0526

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.5.xml and latex/problembook/problems/prob\_s3.5.tex, Section 3.5 logarithm-approximation error answer

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The absolute-error bound is x^7/7 on an interval containing negative x.
~~~~

**Correction or proposal**

~~~~text
The target uses |x|^7/7.
~~~~

**Evidence**

~~~~text
An absolute-error bound cannot be negative.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0526

## CLP2-SRC-0523

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.5.xml and latex/problembook/problems/prob\_s3.5.tex, Section 3.5 weighted-point application

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source places a point at every whole number n.
~~~~

**Correction or proposal**

~~~~text
The target places a point at every positive integer n.
~~~~

**Evidence**

~~~~text
The formulas and solution sum over n>=1; all integers would duplicate positions and make the stated weights divergent.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0523

## CLP2-SRC-0520

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.5.xml, Section 3.5 quotient-limit row; latex/problembook/problems/prob\_s3.5.tex is the correct cross-surface witness

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The quotient-limit row inserts a second limit inside an unclosed absolute value.
~~~~

**Correction or proposal**

~~~~text
The target uses the quotient (n^2+1)/((n+1)^2+1) inside one absolute value.
~~~~

**Evidence**

~~~~text
The paired LaTeX authority and the surrounding derivation establish the intended formula.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0520

## CLP2-SRC-0537

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.6.xml and latex/problembook/problems/prob\_s3.6.tex, Taylor-series evaluation group arctangent exercise

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The Maclaurin series for arctan is asserted to converge for every real argument.
~~~~

**Correction or proposal**

~~~~text
The convergence domain is stated as [-1,1].
~~~~

**Evidence**

~~~~text
The arctangent Maclaurin series has radius one and converges at both endpoints, not on all real numbers.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0537

## CLP2-SRC-0540

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.6.xml and latex/problembook/problems/prob\_s3.6.tex, Taylor-series evaluation group decimal interval

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The displayed lower endpoint is -0.199.
~~~~

**Correction or proposal**

~~~~text
The displayed lower endpoint is -2.553.
~~~~

**Evidence**

~~~~text
The corrected decimal is the value implied by the preceding exact expression and restores the stated interval.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0540

## CLP2-SRC-0538

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.6.xml and latex/problembook/problems/prob\_s3.6.tex, Taylor-series evaluation group factorial estimate

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The solution asserts the false equality 3/11! = 1/9^10.
~~~~

**Correction or proposal**

~~~~text
The estimate retains the correct quantity 3/11! without the false equality.
~~~~

**Evidence**

~~~~text
The two rational numbers are not equal; the latter expression is not needed for the bound.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0538

## CLP2-SRC-0539

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.6.xml and latex/problembook/problems/prob\_s3.6.tex, Taylor-series evaluation group hyperbolic-sine remainder bound

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The bound compares sinh(c) directly with cosh(c) and omits absolute values from the derivative bound.
~~~~

**Correction or proposal**

~~~~text
The target proves |sinh c| < cosh c and bounds |f^{(N+1)}(c)|.
~~~~

**Evidence**

~~~~text
A Taylor-remainder magnitude bound requires absolute values; sinh can be negative.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0539

## CLP2-SRC-0541

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.6.xml and latex/problembook/problems/prob\_s3.6.tex, application group cube-root short answer

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The short answer gives 3.
~~~~

**Correction or proposal**

~~~~text
The short answer gives 2.
~~~~

**Evidence**

~~~~text
The corresponding cube-root evaluation equals 2.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0541

## CLP2-SRC-0542

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.6.xml and latex/problembook/problems/prob\_s3.6.tex, application group exercise 15 answer

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The answer's leading power is x^8.
~~~~

**Correction or proposal**

~~~~text
The leading power is x^7.
~~~~

**Evidence**

~~~~text
The displayed integrand and term-by-term integration produce x^7 at this step.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0542

## CLP2-SRC-0543

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.6.xml and latex/problembook/problems/prob\_s3.6.tex, application group exercise 15 divided-integrand line

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
After division, the constant coefficient is written (1/2!)t.
~~~~

**Correction or proposal**

~~~~text
After division, the constant coefficient is 1/2!.
~~~~

**Evidence**

~~~~text
Dividing the preceding t term by t removes the factor t.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0543

## CLP2-SRC-0544

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.6.xml and latex/problembook/problems/prob\_s3.6.tex, application group exercise 15 first displayed integral

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The first displayed integral omits its differential.
~~~~

**Correction or proposal**

~~~~text
The differential dt is restored.
~~~~

**Evidence**

~~~~text
The integral is syntactically incomplete without a differential and the following line integrates with respect to t.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0544

## CLP2-SRC-0546

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.6.xml and latex/problembook/problems/prob\_s3.6.tex, application group exercise 19 convergence statement

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The expansion about x=1 is asserted to converge for every real x.
~~~~

**Correction or proposal**

~~~~text
The convergence interval is stated as [0,2].
~~~~

**Evidence**

~~~~text
The nearest branch singularity is one unit from the centre, giving radius one with the source's endpoint behavior.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0546

## CLP2-SRC-0545

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.6.xml and latex/problembook/problems/prob\_s3.6.tex, application group exercise 19 cube-root expansion

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The linear coefficient and evaluated series use 1/6.
~~~~

**Correction or proposal**

~~~~text
The linear coefficient and evaluated series use 1/3.
~~~~

**Evidence**

~~~~text
The derivative of x^{1/3} at x=1 is 1/3.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0545

## CLP2-SRC-0547

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.6.xml and latex/problembook/problems/prob\_s3.6.tex, application group exercise 20 coefficient denominators

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
Three denominators contain extra factorial factors.
~~~~

**Correction or proposal**

~~~~text
The denominators are 7·11!, 9·17!, and 11·23!.
~~~~

**Evidence**

~~~~text
These are the coefficients obtained by substituting into the stated Taylor series; the extra factorials duplicate factors already present.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0547

## CLP2-SRC-0536

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.6.xml and latex/problembook/problems/prob\_s3.6.tex, procedural Taylor-series solution

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The final expansion uses g^{(n)}(1) although every preceding line expands about x=10.
~~~~

**Correction or proposal**

~~~~text
The final expansion uses g^{(n)}(10).
~~~~

**Evidence**

~~~~text
Taylor coefficients must be evaluated at the stated centre 10.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0536

## CLP2-SRC-0535

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.6.xml, conceptual group derivative-coefficient solution

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The numerator is written h^{(22)(0)}, placing the evaluation point inside the derivative superscript.
~~~~

**Correction or proposal**

~~~~text
The numerator is h^{(22)}(0).
~~~~

**Evidence**

~~~~text
The target restores the intended 22nd derivative evaluated at zero and matches the equation that follows.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0535

## CLP2-SRC-0389

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/app\_int01.xml and latex/textbook/clp\_int\_app\_notes.tex, Newton's-law footnote in Section 2.1

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source says 'the second of Newton's three law of motion'.
~~~~

**Correction or proposal**

~~~~text
The target says the second of Newton's three laws of motion.
~~~~

**Evidence**

~~~~text
Newton formulated three laws; plural agreement is uniquely determined.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0389

## CLP2-SRC-0390

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/app\_int01.xml and latex/textbook/clp\_int\_app\_notes.tex, kinetic-energy footnote in Section 2.1

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source calls Lord Kelvin's earlier name William Thompson.
~~~~

**Correction or proposal**

~~~~text
The target gives the correct name William Thomson.
~~~~

**Evidence**

~~~~text
Lord Kelvin was born William Thomson; Thompson is a factual name error.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0390

## CLP2-SRC-0418

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/app\_int02.xml and latex/textbook/clp\_int\_app\_notes.tex, eg\_AVvelocity / eg:AVvelocity

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The numerator x(b)-x(a) is called 'displacement (net distance travelled)', even though the parenthetical later concedes that it equals distance travelled only when x'(t)>=0.
~~~~

**Correction or proposal**

~~~~text
The target calls the numerator displacement (net change in position) and states separately that it also equals distance travelled when x'(t)>=0 throughout the interval.
~~~~

**Evidence**

~~~~text
Signed displacement and total distance are different whenever direction reverses; the conditional qualification belongs only to distance.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0418

## CLP2-SRC-0420

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/app\_int02.xml and latex/textbook/clp\_int\_app\_notes.tex, eg\_needPositive / eg:needPositive

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The purported counterexample to dropping the sign condition uses piecewise w and f that are also discontinuous at zero, so it does not isolate failure caused by a sign-changing continuous weight.
~~~~

**Correction or proposal**

~~~~text
The target uses a=-1, b=2, w(x)=x, and f(x)=x; both functions are continuous, the weighted average is 2, and that value occurs only at the excluded endpoint c=2.
~~~~

**Evidence**

~~~~text
The theorem assumes continuity as well as positivity of the weight. A valid counterexample to the positivity condition must preserve continuity and fail the interior-point conclusion solely because the weight changes sign.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0420

## CLP2-SRC-0419

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/app\_int02.xml and latex/textbook/clp\_int\_app\_notes.tex, eg\_peakvsrms / eg:peakvsrms

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source says the square of the voltage is always positive.
~~~~

**Correction or proposal**

~~~~text
The target says the squared voltage is always nonnegative.
~~~~

**Evidence**

~~~~text
A square equals zero when the voltage is zero, so nonnegative is the exact mathematical claim.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0419

## CLP2-SRC-0417

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/app\_int02.xml and latex/textbook/clp\_int\_app\_notes.tex, footnote immediately before def\_avg, geometric- and harmonic-mean definitions

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The geometric- and harmonic-mean formulas are introduced for unrestricted y_1,...,y_n without a domain condition.
~~~~

**Correction or proposal**

~~~~text
The target explicitly introduces these two means for positive inputs y_1,...,y_n.
~~~~

**Evidence**

~~~~text
The displayed real geometric mean is not generally defined for arbitrary negative data, and the harmonic mean is undefined when any input is zero; positivity is the standard common domain for both formulas.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0417

## CLP2-SRC-0416

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/app\_int02.xml and latex/textbook/clp\_int\_app\_notes.tex, footnote immediately before def\_avg, harmonic-mean formula

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The harmonic-mean denominator has '+ ... 1/y_n', omitting the plus sign before its final reciprocal term.
~~~~

**Correction or proposal**

~~~~text
The target writes '+ ... + 1/y_n'.
~~~~

**Evidence**

~~~~text
Every reciprocal is a separate summand; the omitted plus would concatenate the ellipsis and final term rather than express the intended sum.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0416

## CLP2-SRC-0436

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/app\_int03.xml and latex/textbook/clp\_int\_app\_notes.tex, Section 2.3 Optional—Torque opening Newton-law paragraph

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
For particle i, the source writes m x_i''(t)=F_i although the particles were assigned individual masses m_i.
~~~~

**Correction or proposal**

~~~~text
The target writes m_i x_i''(t)=F_i.
~~~~

**Evidence**

~~~~text
Newton's second law for particle i uses that particle's mass m_i; the subsequent component equations and summations consistently use m_i.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0436

## CLP2-SRC-0435

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/app\_int03.xml and latex/textbook/clp\_int\_app\_notes.tex, Section 2.3 centre-of-mass component decomposition

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source says 'the center of masses of the component parts'.
~~~~

**Correction or proposal**

~~~~text
The Indonesian target refers to the respective component parts' 'pusat massa', preserving the intended plural collection without pluralizing 'mass' inside the fixed term.
~~~~

**Evidence**

~~~~text
The established English compound is 'centers of mass'; the authority phrase pluralizes the wrong noun. The Indonesian wording states the intended meaning without changing the mathematics.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0435

## CLP2-SRC-0438

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/app\_int03.xml and latex/textbook/clp\_int\_app\_notes.tex, Section 2.3 stationary rigid-body condition

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source writes X''(y)=Y''(t)=L(t)=0 although X is defined as a function of time t.
~~~~

**Correction or proposal**

~~~~text
The target writes X''(t)=Y''(t)=L(t)=0.
~~~~

**Evidence**

~~~~text
Both centre-of-mass coordinates and angular momentum are functions of t throughout the derivation; y is neither the independent variable nor the declared argument of X.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0438

## CLP2-SRC-0437

**Proposed** · corrected\_in\_target\_not\_reported

pretext/text/app\_int03.xml and latex/textbook/clp\_int\_app\_notes.tex, Section 2.3 triangle-centroid derivation

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
One aligned row begins with the invalid token \amp= instead of the alignment marker &amp;= in PreTeXt / &= in LaTeX.
~~~~

**Correction or proposal**

~~~~text
The target uses the valid alignment marker &amp;= in PreTeXt and &= in LaTeX.
~~~~

**Evidence**

~~~~text
The authority token is a typographical markup error; restoring the established alignment marker preserves the displayed equality and allows correct rendering.
~~~~

[Source](../../SOURCES.md#src-e9d2cafc1df364) · CLP2-SRC-0437
