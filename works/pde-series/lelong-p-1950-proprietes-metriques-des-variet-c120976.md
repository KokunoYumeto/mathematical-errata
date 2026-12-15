# Lelong, P. (1950). Propriétés métriques des variétés analytiques complexes définies par une équation. Annales scientifiques de l’École Normale Supérieure, 67, 393–419. https://doi.org/10.24033/asens.984

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## PDE9-S9_FQ223_LL_01

**Documented** · Zero-dimensional normalization qualification

Printed p. 400 / physical p. 9, Remark 2 following Theorem 1.

*Version*  
06

**Reading or claim**

~~~~text
The extension of equation (9) to \(p=1\) assigns \(\tau_0=1/(2\pi)\).
~~~~

**Correction or proposal**

~~~~text
Use \(\tau_0=1\) for counting measure. If a rescaled zero-dimensional measure is intended, declare that convention and do not identify it with the standard unit-ball volume.
~~~~

**Evidence**

~~~~text
With the standard zero-dimensional counting measure used by the selected originals, take \(f(z)=z\) and a centered positive-radius disk. The zero count is one, and the normalized circle mean is \(\log R\), whose derivative with respect to \(\log R\) is one. Equation (9) therefore requires \(\tau_0=1\). The prior sphere mean is explicitly normalized on printed p. 395.
~~~~

**Scope**  
What still holds: The higher-dimensional theorem and the main monotonicity argument are unaffected. The present edition fixes counting measure explicitly.

**Attribution**  
Check events recorded: targeted proof check; targeted proof recheck. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FQ223\_LL\_01

## PDE9-S9_FQ223_LL_02

**Documented** · Convexity asserted in the radius instead of its logarithm

Printed p. 402 / physical p. 11, sentence after the mean expansion.

*Version*  
06

**Reading or claim**

~~~~text
The remainder \(\varepsilon(R)\) is described as convex and nondecreasing in \(R\).
~~~~

**Correction or proposal**

~~~~text
Replace convexity in \(R\) by convexity in \(\log R\); retain ordinary monotonicity and the limit at zero.
~~~~

**Evidence**

~~~~text
In complex dimension two take \(f(z)=z_1(z_1-1)\) at the origin. The first coordinate of a uniform point of the unit three-sphere has radial density \(2s\,ds\). Averaging the planar Jensen formula gives \(\varepsilon(R)=\log R-1/2+1/(2R^2)\) for \(R>1\). Its second ordinary-radius derivative is \(-R^{-2}+3R^{-4}<0\) when \(R>\sqrt3\). It is instead convex as a function of \(\log R\), exactly as the preceding paragraph states for the mean.
~~~~

**Scope**  
What still holds: The mean expansion and the Lelong monotonicity theorem remain valid.

**Attribution**  
Check events recorded: targeted proof check; targeted proof recheck. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FQ223\_LL\_02
