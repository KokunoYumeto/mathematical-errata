# Lecture 18: 18.155

Richard B. Melrose

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

6 documented

## PDE10-S9_EG187_MELROSE_TARGET_DIM

**Documented** · incorrect target dimension in the smoothness conclusion

Printed page 141 / physical page 25, conclusion of Corollary 5.1.

*Version*  
05 · 2013

**Reading or claim**

~~~~text
The projected distribution is placed in \(C_c^\infty(\mathbb R^n)\), although the target of the stated projection is \(\mathbb R^p\).
~~~~

**Correction or proposal**

~~~~text
Replace the conclusion by \(\pi_*u\in C_c^\infty(\mathbb R^p)\).
~~~~

**Evidence**

~~~~text
The operation \(\pi_*\) in (5.171)--(5.175) produces a distribution on \(\mathbb R^p\), so any conclusion that it is smooth belongs to that same target space.
~~~~

**Scope**  
What still holds: The correction concerns the target label. It does not change the stated wavefront exclusion or the elementary projection identities used here.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EG187\_MELROSE\_TARGET\_DIM

## PDE9-S9_EG187_MELROSE_TARGET_DIM

**Documented** · incorrect target dimension in the smoothness conclusion

Printed page 141 / physical page 25, conclusion of Corollary 5.1.

*Version*  
05 · 2013

**Reading or claim**

~~~~text
The projected distribution is placed in \(C_c^\infty(\mathbb R^n)\), although the target of the stated projection is \(\mathbb R^p\).
~~~~

**Correction or proposal**

~~~~text
Replace the conclusion by \(\pi_*u\in C_c^\infty(\mathbb R^p)\).
~~~~

**Evidence**

~~~~text
The operation \(\pi_*\) in (5.171)--(5.175) produces a distribution on \(\mathbb R^p\), so any conclusion that it is smooth belongs to that same target space.
~~~~

**Scope**  
What still holds: The correction concerns the target label. It does not change the stated wavefront exclusion or the elementary projection identities used here.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EG187\_MELROSE\_TARGET\_DIM

## PDE10-S9_EG187_MELROSE_FIBER_DIM

**Documented** · incorrect fiber dimension in a quantifier

Printed page 141 / physical page 25, equation (5.183).

*Version*  
05 · 2013

**Reading or claim**

~~~~text
The equation quantifies the fiber variable as \(y\in\mathbb R^n\), although the standing projection is from \(\mathbb R^{p+k}\) with fiber \(\mathbb R^k\).
~~~~

**Correction or proposal**

~~~~text
Write \(y\in\mathbb R^k\) in the fiber quantifier.
~~~~

**Evidence**

~~~~text
The preceding projection definition and the pair \((x,y)\), with \(x\in\mathbb R^p\), fix the fiber dimension as \(k\). Using \(n\) in this quantifier is inconsistent with that displayed decomposition.
~~~~

**Scope**  
What still holds: This dimensional label correction leaves the projection and its support-relative construction unchanged.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EG187\_MELROSE\_FIBER\_DIM

## PDE9-S9_EG187_MELROSE_FIBER_DIM

**Documented** · incorrect fiber dimension in a quantifier

Printed page 141 / physical page 25, equation (5.183).

*Version*  
05 · 2013

**Reading or claim**

~~~~text
The equation quantifies the fiber variable as \(y\in\mathbb R^n\), although the standing projection is from \(\mathbb R^{p+k}\) with fiber \(\mathbb R^k\).
~~~~

**Correction or proposal**

~~~~text
Write \(y\in\mathbb R^k\) in the fiber quantifier.
~~~~

**Evidence**

~~~~text
The preceding projection definition and the pair \((x,y)\), with \(x\in\mathbb R^p\), fix the fiber dimension as \(k\). Using \(n\) in this quantifier is inconsistent with that displayed decomposition.
~~~~

**Scope**  
What still holds: This dimensional label correction leaves the projection and its support-relative construction unchanged.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EG187\_MELROSE\_FIBER\_DIM

## PDE10-S9_EG187_MELROSE_DIRECTION

**Documented** · fixed-direction hypothesis replaced by a whole sphere

Printed page 141 / physical page 25, proof of Proposition 5.13, equations (5.183)--(5.185).

*Version*  
05 · 2013

**Reading or claim**

~~~~text
The fixed horizontal covector exclusion in (5.183) is restated in (5.184) as exclusion of an entire sphere of horizontal directions. The printed sphere and product dimensions also do not match that cotangent space.
~~~~

**Correction or proposal**

~~~~text
Use the one normalized covector \((\bar\xi,0)/|\bar\xi|\). The wavefront set intersected with unit covectors over the compact support is closed and compact. Its exclusion above the fixed base point and fixed direction therefore persists in a base neighborhood and a conic neighborhood of that direction, giving the local statement needed in (5.185).
~~~~

**Evidence**

~~~~text
Let \(p=2\), \(k=1\), and \(u(x_1,x_2,y)=\chi_1(x_1)\delta_0(x_2)\chi_2(y)\), with compact smooth cutoffs equal to one near zero. The horizontal covector \((1,0)\), lifted with zero fiber covector, is absent from the wavefront over \(x=(0,0)\) for every \(y\): local Fourier transforms decay rapidly in a cone where the first covector component dominates. The horizontal covector \((0,1)\) is present near \(y=0\), since the normal delta factor has no decay in that direction. Thus the fixed-direction exclusion does not imply exclusion of a whole horizontal sphere, even if its printed dimension is repaired.
~~~~

**Scope**  
What still holds: The corrected compactness step supports the intended directional neighborhood argument. The elementary compact-input transpose, support bound and multiplier identity used by these entries are unaffected. This record is not an all-step certification of the neighboring wavefront theorem.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EG187\_MELROSE\_DIRECTION

## PDE9-S9_EG187_MELROSE_DIRECTION

**Documented** · fixed-direction hypothesis replaced by a whole sphere

Printed page 141 / physical page 25, proof of Proposition 5.13, equations (5.183)--(5.185).

*Version*  
05 · 2013

**Reading or claim**

~~~~text
The fixed horizontal covector exclusion in (5.183) is restated in (5.184) as exclusion of an entire sphere of horizontal directions. The printed sphere and product dimensions also do not match that cotangent space.
~~~~

**Correction or proposal**

~~~~text
Use the one normalized covector \((\bar\xi,0)/|\bar\xi|\). The wavefront set intersected with unit covectors over the compact support is closed and compact. Its exclusion above the fixed base point and fixed direction therefore persists in a base neighborhood and a conic neighborhood of that direction, giving the local statement needed in (5.185).
~~~~

**Evidence**

~~~~text
Let \(p=2\), \(k=1\), and \(u(x_1,x_2,y)=\chi_1(x_1)\delta_0(x_2)\chi_2(y)\), with compact smooth cutoffs equal to one near zero. The horizontal covector \((1,0)\), lifted with zero fiber covector, is absent from the wavefront over \(x=(0,0)\) for every \(y\): local Fourier transforms decay rapidly in a cone where the first covector component dominates. The horizontal covector \((0,1)\) is present near \(y=0\), since the normal delta factor has no decay in that direction. Thus the fixed-direction exclusion does not imply exclusion of a whole horizontal sphere, even if its printed dimension is repaired.
~~~~

**Scope**  
What still holds: The corrected compactness step supports the intended directional neighborhood argument. The elementary compact-input transpose, support bound and multiplier identity used by these entries are unaffected. This record is not an all-step certification of the neighboring wavefront theorem.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EG187\_MELROSE\_DIRECTION
