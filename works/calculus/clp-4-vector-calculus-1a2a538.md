# CLP-4 · Vector Calculus

Joel Feldman, Andrew Rechnitzer and Elyse Yeager

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

10 unresolved

## CLP4-SRC-0007

**Unresolved** · inherited\_source\_defect\_preserved

latex/textbook/clp\_diff\_forms.tex \[def\_differentialForm\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source symbol list contains malformed inline math $\dee{x}\wedge\dee{y$}: the math delimiter closes inside the final \dee argument instead of after it.
~~~~

**Correction or proposal**

~~~~text
Preserve the source formula byte-equivalently in the translated LaTeX surface and record the defect; do not silently repair target math.
~~~~

**Evidence**

~~~~text
High-confidence delimiter/bracing defect; the paired PreText surface does not contain this malformed inline spelling.
~~~~

[Source](../../SOURCES.md#src-124f626fe9e867) · CLP4-SRC-0007

## CLP4-SRC-0009

**Unresolved** · inherited\_source\_defect\_preserved

pretext/problems/prob\_s3.3.ptx; latex/problembook/problems/prob\_s3.3.tex \[M317\_2001D\_solution\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The problem defines the paraboloid by z=1-(1/4)x^2-y^2 and the next normal-element calculation treats it as z=f(x,y), but one solution line in both maintained surfaces instead writes x=f(x,y)=1-(1/4)x^2-y^2.
~~~~

**Correction or proposal**

~~~~text
Preserve the inherited variable name in both translated surfaces and record the likely x/z typo for comparison.
~~~~

**Evidence**

~~~~text
High-confidence paired-source variable-name defect found during translation.
~~~~

[Source](../../SOURCES.md#src-124f626fe9e867) · CLP4-SRC-0009

## CLP4-SRC-0001

**Unresolved** · inherited\_source\_defect\_preserved

pretext/text/appendix\_3dcoord.ptx; latex/textbook/clp\_3d\_coord.tex \[ap\_cartCoord\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source sentence lists three coordinate surfaces as constant x, constant x, and constant z; the middle coordinate is duplicated and likely intended to be y.
~~~~

**Correction or proposal**

~~~~text
Preserve the duplicated x in both translated surfaces; do not silently correct inherited mathematical prose.
~~~~

**Evidence**

~~~~text
High-confidence paired-source defect found during translation.
~~~~

[Source](../../SOURCES.md#src-124f626fe9e867) · CLP4-SRC-0001

## CLP4-SRC-0003

**Unresolved** · inherited\_source\_defect\_preserved

pretext/text/appendix\_ISO.ptx; latex/textbook/clp\_ISO.tex \[ap\_ISO\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The ISO 80000-2 footnote ends with an unresolved price placeholder: 'for $$.' / 'for \\$\\$.'
~~~~

**Correction or proposal**

~~~~text
Preserve the literal placeholder in translation because the correct price is temporally variable and not part of the frozen source.
~~~~

**Evidence**

~~~~text
High-confidence incomplete source placeholder found during translation.
~~~~

[Source](../../SOURCES.md#src-124f626fe9e867) · CLP4-SRC-0003

## CLP4-SRC-0006

**Unresolved** · inherited\_source\_defect\_preserved

pretext/text/appendix\_ode.ptx; latex/textbook/clp\_ODE\_review.tex \[eg\_RLC\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
Both surfaces correctly derive the repeated-root second solution as y_2(t)=t e^{-r_1 t}, then the immediately following sentence says y_2(t)=t e^{r_1 t} without the minus sign.
~~~~

**Correction or proposal**

~~~~text
Preserve the source formula in translation and record the contradictory exponent sign here.
~~~~

**Evidence**

~~~~text
High-confidence mathematical sign defect found during translation.
~~~~

[Source](../../SOURCES.md#src-124f626fe9e867) · CLP4-SRC-0006

## CLP4-SRC-0005

**Unresolved** · inherited\_source\_defect\_preserved

pretext/text/appendix\_ode.ptx; latex/textbook/clp\_ODE\_review.tex \[eqnbvODE\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The PreTeXt surface states y'+y=0 in the defining equation and three boundary-value displays, whereas the paired LaTeX surface states y''+y=0; the subsequent characteristic equation r^2+1=0 and second-order discussion agree only with the LaTeX version.
~~~~

**Correction or proposal**

~~~~text
Preserve each frozen source surface exactly and flag the cross-surface mathematical divergence for comparison.
~~~~

**Evidence**

~~~~text
High-confidence substantive paired-source divergence; no silent helper correction.
~~~~

[Source](../../SOURCES.md#src-124f626fe9e867) · CLP4-SRC-0005

## CLP4-SRC-0002

**Unresolved** · inherited\_source\_defect\_preserved

pretext/text/appendix\_quad.ptx; latex/textbook/clp\_quadric.tex \[app\_quadric\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source footnote says 'linear algeba course' in both maintained surfaces.
~~~~

**Correction or proposal**

~~~~text
Translate the intended phrase naturally while recording the inherited spelling defect here.
~~~~

**Evidence**

~~~~text
High-confidence spelling defect found during translation.
~~~~

[Source](../../SOURCES.md#src-124f626fe9e867) · CLP4-SRC-0002

## CLP4-SRC-0004

**Unresolved** · inherited\_source\_defect\_preserved

pretext/text/appendix\_taylor.ptx; latex/textbook/clp\_app\_taylor.tex \[app\_taylor\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
Both source surfaces begin the hypothesis with n\\ge followed by no lower bound.
~~~~

**Correction or proposal**

~~~~text
Preserve the incomplete inequality in both translated surfaces; do not infer and insert the likely lower bound.
~~~~

**Evidence**

~~~~text
High-confidence incomplete mathematical hypothesis found during translation.
~~~~

[Source](../../SOURCES.md#src-124f626fe9e867) · CLP4-SRC-0004

## CLP4-SRC-0008

**Unresolved** · inherited\_source\_defect\_preserved

pretext/text/fields03.ptx; latex/textbook/clp\_vector\_fields.tex \[eg\_screeningCounterexample\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The frozen source states tan(theta)=arctan(y/x), although the surrounding prose says theta has tangent y/x; the mathematically consistent formula would omit arctan on the right-hand side.
~~~~

**Correction or proposal**

~~~~text
Preserve the inherited formula in both translated surfaces; do not silently change mathematical source content.
~~~~

**Evidence**

~~~~text
High-confidence inherited formula defect found during translation.
~~~~

[Source](../../SOURCES.md#src-124f626fe9e867) · CLP4-SRC-0008

## CLP4-SRC-0010

**Unresolved** · inherited\_source\_defect\_preserved

pretext/text/surfint02.ptx; latex/textbook/clp\_surface\_integrals.tex \[sec\_tangentPlanes\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
Both maintained English sources say 'find it's tangent plane', using the contraction where the possessive 'its' is required.
~~~~

**Correction or proposal**

~~~~text
Translate the unambiguous intended possessive meaning naturally while recording the inherited English typo.
~~~~

**Evidence**

~~~~text
High-confidence paired-source grammar defect found during translation.
~~~~

[Source](../../SOURCES.md#src-124f626fe9e867) · CLP4-SRC-0010
