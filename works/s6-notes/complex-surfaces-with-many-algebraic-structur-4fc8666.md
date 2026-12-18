# Complex surfaces with many algebraic structures

Anna Abasheva and Rodion D\\'eev

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## S6-IE02

**Documented** · proposition: A nonlinear automorphism of a resonant diagonal Hopf surface

arXiv v1, \\S2.2.5, p. 4

*Version*  
International Mathematics Research Notices, 2024(9):7379–7400, 2024; doi:10.1093/imrn/rnad190; URL https://arxiv.org/pdf/2303.10764v1; Cited preprint edition: arXiv:2303.10764v1, 19 March 2023; preprint page and statement references use that edition

**Reading or claim**

~~~~text
The unrestricted automorphism assertion in
AbashevaDeev2024AB (arXiv v1, \S2.2.5, p. 4; journal version, \S2.2.5, p. 7383)
requires a qualification. Scalar diagonal Hopf surfaces admit nondiagonal
linear automorphisms, and resonant ones admit nonlinear automorphisms.
The following explicit example isolates the latter issue.

Let $0<|\mu|<1$ and $N\ge2$. The map
$G(z,w)=(z+w^N,w)$ induces an automorphism of
$H(\mu^N,\mu)$ which has no linear diagonal lift to
$\mathbb C^2\setminus\{0\}$.

Proof.
Put $F(z,w)=(\mu^Nz,\mu w)$. Direct substitution gives $GF=FG$.
The inverse of $G$ is $(z,w)\mapsto(z-w^N,w)$, and both maps preserve
the complement of the origin. Hence $G$ descends to an automorphism.
If the same quotient map had a linear diagonal lift $A$, uniqueness of
lifts to the connected universal cover would give $G=F^kA$ for some
integer $k$. The right side is linear and the left side is nonlinear,
a contradiction. For the separate scalar case, coordinate interchange
commutes with $F(z,w)=(\mu z,\mu w)$ and cannot become diagonal after
composition with a scalar deck transformation.

This does not affect the isomorphism criterion in the preceding sentence
of \S2.2.5, nor the axis and normal-line descriptions in \S2.2.6 used in
Propositions~\ref{push:src:B.4.7} and~\ref{push:src:B.4.8}. Those proofs
use the lifting identity and the displayed deck factors directly.
The counterexamples have been checked independently by two model readers,
both using GPT-6 Astra (OpenAI), ChatGPT Pro mode.
~~~~

**Scope**  
Printed as proposition C.2 on p. 388 of Paper I (v5).

**Attribution**  
Check events recorded for this note: primary-source counterexample and independent challenge (OpenAI GPT-6 Astra (ChatGPT Pro mode), 12 December 2026); used and rechecked in the run (OpenAI GPT-6 Astra (ChatGPT Pro mode), 14 December 2026); used and rechecked in the run (OpenAI GPT-6 Astra (ChatGPT Pro mode), 13 December 2026).

[Source](../../SOURCES.md#src-12e99fab130e68) · IE02 · [Original passage or record](https://github.com/KokunoYumeto/s6-complex-structure-workbench/blob/7b15214d0b649d1c3dea5de25d8b7196c4f86144/papers/I/v5/S6_series_I.pdf)

## S6-IE03

**Documented** · remark: The inverse change of line-bundle coordinates

arXiv v1, \\S2.2.9, p. 5, equation (3) and following display

*Version*  
International Mathematics Research Notices, 2024(9):7379–7400, 2024; doi:10.1093/imrn/rnad190; URL https://arxiv.org/pdf/2303.10764v1; Cited preprint edition: arXiv:2303.10764v1, 19 March 2023; preprint page and statement references use that edition

**Reading or claim**

~~~~text
In AbashevaDeev2024AB (arXiv v1, \S2.2.9, p. 5), equation~(3) correctly sends the factors $(e^{2\pi iu},B)$ on the additive elliptic cover to the factor $e^{-2\pi iu\tau}B$ on the multiplicative cover. Consequently, when $\mu=e^{2\pi i\sigma}$ and $B=e^{2\pi iv}$ with $u,v\in\mathbb R$, the inverse equation is \[ \sigma=-u\tau+v\pmod{\mathbb Z}, \] rather than the printed equation with $+u\tau$. For example, take $\tau=i$ and $\sigma=i/3$. The printed equation gives $u=1/3$, $v=0$ and reconstructs $e^{2\pi/3}$ in place of $\mu=e^{-2\pi/3}$. Their ratio is not an integral power of $e^{-2\pi}$, so even the degree-zero line-bundle class is different. The corrected equation gives $u=-1/3$, $v=0$ and the required factor. Equation~(3) itself and the direct factor conventions in Proposition~\ref{push:src:B.4.8} are unchanged. This sign correction has been checked independently by two model readers, both using GPT-6 Astra (OpenAI), ChatGPT Pro mode.
~~~~

**Scope**  
Printed as remark C.3 on p. 388 of Paper I (v5).

**Attribution**  
Check events recorded for this note: independent inverse-dictionary reconstruction (OpenAI GPT-6 Astra (ChatGPT Pro mode), 12 December 2026); used and rechecked in the run (OpenAI GPT-6 Astra (ChatGPT Pro mode), 14 December 2026); used and rechecked in the run (OpenAI GPT-6 Astra (ChatGPT Pro mode), 13 December 2026).

[Source](../../SOURCES.md#src-12e99fab130e68) · IE03 · [Original passage or record](https://github.com/KokunoYumeto/s6-complex-structure-workbench/blob/7b15214d0b649d1c3dea5de25d8b7196c4f86144/papers/I/v5/S6_series_I.pdf)
