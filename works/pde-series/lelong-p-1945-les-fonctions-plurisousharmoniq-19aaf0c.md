# Lelong, P. (1945). Les fonctions plurisousharmoniques. Annales scientifiques de l’École Normale Supérieure (3e série), 62, 301–338. https://doi.org/10.24033/asens.927

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## PDE9-S9_FS225_LL45_02

**Documented** · Ambient-domain symbol substituted for the chosen polydisc boundary

Lelong (1945), printed p. 323 / physical p. 24, paragraph specifying S(M,r\_k) immediately before formula (4).

*Version*  
06

**Reading or claim**

~~~~text
After specifying a coordinate polydisc \(S(M;r_k)\) contained in an ambient domain \(D\), the source calls the displayed coordinate faces the boundary of \(D\).
~~~~

**Correction or proposal**

~~~~text
Replace this occurrence of \(D\) by \(S(M;r_k)\). This is a local domain-label correction; it does not change the divergence construction.
~~~~

**Evidence**

~~~~text
The equations impose one coordinate modulus equal to its radius and bound the remaining coordinate moduli by their respective radii. Their union is the boundary of the chosen polydisc. For a concrete check, take the unit polydisc in \(\mathbb C^2\) inside \(D=B(0,3)\). The point \((1,0)\) lies on a polydisc face but is interior to \(D\). The following flux formula computes the mass inside the chosen polydisc, so the intended region is fixed by the same calculation.
~~~~

**Scope**  
What still holds: The flux calculation and the selected divisor examples remain valid for the intended polydisc.

**Attribution**  
Their individual phases preserve independent discovery, later corroboration and subsequent adjudication; no human-expert or formal-machine certification. Check events recorded: targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FS225\_LL45\_02

## PDE9-S9_FS225_LL45_01

**Documented** · Missing factor two in the primed smooth density

Printed 324 / physical 25, application a immediately after Theorem 4; definitions on printed 321–323.

*Version*  
06

**Reading or claim**

~~~~text
The application prints \(\rho^{\prime}=\sum_k\rho_k^{\prime}=2\sum_k s_{kk}\).
~~~~

**Correction or proposal**

~~~~text
Use \(\rho^{\prime}=\sum_k\rho_k^{\prime}=4\sum_k s_{kk}\). The following logarithmic surface calculation has its own correct \(2\pi\) normalization.
~~~~

**Evidence**

~~~~text
The full primed-kernel definition on printed323 has unit Laplacian mass and identifies the primed mass with outward gradient flux. With the source convention \(s_{kk}=\tfrac14(V_{x_kx_k}+V_{y_ky_k})\), the primed density is \(\Delta V=4\sum_k s_{kk}\). The actual printed324 smooth application instead has coefficient2. For \(V=|z_1|^2\), its claimed density is2 while the flux density is4. The following logarithmic application separately gives the correct \(2\pi\) factor.
~~~~

**Scope**  
What still holds: True

**Attribution**  
Their individual phases preserve independent discovery, later corroboration and subsequent adjudication; no human-expert or formal-machine certification. Check events recorded: targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FS225\_LL45\_01
