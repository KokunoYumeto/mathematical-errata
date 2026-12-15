# PU(2) Monopoles, I: Regularity, Uhlenbeck Compactness, and Transversality

Paul M. N. Feehan, Thomas G. Leness

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented

## S4-src-feehan-leness-doubletrace-sign

**Documented** · wrong sign

Equation (2.11), arXiv p. 25, journal p. 295

*Version*  
arXiv v1 and published author reprint

**Reading or claim**

~~~~text
\(P_W\otimes P_E=1-(P_W\otimes Q_E+Q_W\otimes P_E)+Q_W\otimes Q_E\).
~~~~

**Correction or proposal**

~~~~text
The final sign is minus; this follows by expanding \((P_W+Q_W)\otimes(P_E+Q_E)=1\).
~~~~

**Evidence**

~~~~text
On \(I_W\otimes I_E\), the left side is zero and the printed right side is \(2I_W\otimes I_E\).
~~~~

**Scope**  
What still holds: Only the displayed projection identity is repaired; corrected local bounds are separately proved.

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-24ab0b39c9048b) · src:feehan-leness-doubletrace-sign

## S4-src-feehan-leness-unperturbed-bounds

**Documented** · false quantitative bounds

Lemma 2.19(2)–(3), arXiv pp. 25–26, journal pp. 296–297

*Version*  
arXiv v1 and published author reprint

**Reading or claim**

~~~~text
The pairing bounds use \(5/4-1/\sqrt2\) and \(1/\sqrt2\); the displayed norm convention is \(\|T\|^2=\tfrac12\operatorname{tr}(T^*T)\).
~~~~

**Correction or proposal**

~~~~text
lem:corrected-doubletrace; complete partial-trace proof gives sharp constants.
~~~~

**Evidence**

~~~~text
Unit product and balanced tensors give pairings \(1/4\) and \(3/4\), and half-trace squared norms \(1/8\) and \(3/8\).
~~~~

**Scope**  
What still holds: Strict positive quartic coercivity survives. Later numerical constants and global theorems are not certified by this repair.

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-24ab0b39c9048b) · src:feehan-leness-unperturbed-bounds

## S4-src-feehan-leness-perturbed-bounds

**Documented** · false lower and upper bounds

Lemma 2.26 and Remark 2.27, arXiv p. 36, journal p. 310

*Version*  
arXiv v1 and published author reprint

**Reading or claim**

~~~~text
For all sufficiently small perturbations of the identity, pairing bounds \([1/2,3/4]\|\Phi\|^4\), and squared norm bounds \([1/4,3/8]\|\Phi\|^4\).
~~~~

**Correction or proposal**

~~~~text
lem:corrected-perturbed-doubletrace fixes \(\|A-I\|_{op}\le\varepsilon<1\) and supplies explicit positive lower and enlarged upper constants.
~~~~

**Evidence**

~~~~text
At the identity the product tensor violates the lower bounds. For every \(t>0\), the balanced tensor and \(\tau=(1+t)I\) violate the upper bounds; arbitrarily small \(t\) suffice.
~~~~

**Scope**  
What still holds: Qualitative local coercivity persists; downstream global arguments have not been recalculated.

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-24ab0b39c9048b) · src:feehan-leness-perturbed-bounds
