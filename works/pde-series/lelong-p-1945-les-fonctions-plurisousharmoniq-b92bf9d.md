# Lelong, P. (1945). Les fonctions plurisousharmoniques. Annales scientifiques de l’École Normale Supérieure, 3e série, 62, 301–338. https://doi.org/10.24033/asens.927

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## PDE10-S10_FR224_LELONG_LOCAL_GLOBAL_01

**Documented** · Missing local/global scope qualification

Lelong(1945),§VI.13,printed322,final italic equivalence in the Fonctions pluriharmoniques paragraph

*Version*  
06

**Reading or claim**

~~~~text
The paragraph defines pluriharmonicity on a domain \(D\) and concludes that a function is pluriharmonic if and only if it is the real part of a holomorphic function. Read as a global assertion on arbitrary \(D\), the conclusion lacks a locality or period hypothesis. Its preceding analytic calculation supplies local holomorphic primitives.
~~~~

**Correction or proposal**

~~~~text
Insert \emph{locally}: a real function is pluriharmonic if and only if it is locally the real part of a holomorphic function. For a global representation on \(D\), the closed holomorphic one-form \(2\partial u\) must have zero periods, which is also sufficient by path integration. In particular a simply connected domain suffices. The local holomorphic logarithm conclusion used in MA043U is unaffected.
~~~~

**Evidence**

~~~~text
Let \(A=\{z\in\mathbb C:1<|z|<2\}\) and \(u(z)=\log|z|\). The function is smooth and harmonic on \(A\), so both \(u\) and \(-u\) are subharmonic and \(u\) is pluriharmonic. If a single-valued holomorphic \(F\) on \(A\) satisfied \(\Re F=u\), the Cauchy--Riemann equations would give \(F^{\prime}=2\partial_z u=1/z\). For the closed circle \(\gamma(t)=\tfrac32e^{it}\), \(0\le t\le2\pi\), the chain rule gives \(\int_\gamma F^{\prime}(z)\,dz=F(\gamma(2\pi))-F(\gamma(0))=0\), while \(\int_\gamma dz/z=2\pi i\). This contradiction excludes a global representation. The same example on \(A\times\mathbb D^{n-1}\), independent of the other coordinates, applies in every complex dimension.
~~~~

**Scope**  
What still holds: The local real-part characterization and local holomorphic logarithm argument remain valid. A global representation is valid with the stated exactness hypothesis.

**Attribution**  
The finding qualifies global scope rather than claiming the source intended a global assertion. No human-expert or formal-machine certification is claimed. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_FR224\_LELONG\_LOCAL\_GLOBAL\_01
