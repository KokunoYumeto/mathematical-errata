# 100 years of Weyl’s law

Victor Ivrii

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## MA-REF-IVRII-2-2-3

**Documented** · the boundary term is missing

Section 2.2.5, Theorem 2.2.3, (2.2.22), in the arXiv version

*Version*  
arXiv:1608.03963v2; published in Bulletin of Mathematical Sciences 6 (2016), 379–452, doi 10.1007/s13373-016-0089-y

**Reading or claim**

~~~~text
For a function ψ whose support may meet the boundary, the integral of ψ times the spectral function on the diagonal is given as the volume term with a remainder o(h^{1−d}).
~~~~

**Correction or proposal**

~~~~text
Add the boundary term of order h^{1−d}. For the operator −h²Δ − 1 with the Dirichlet condition and energy 0 it is −¼(2π)^{1−d}ω_{d−1}h^{1−d} times the integral of ψ over the boundary, with ω_{d−1} the volume of the unit ball in dimension d − 1.
~~~~

**Evidence**

~~~~text
In the half-space x_d > 0 the spectral function on the diagonal is (2πh)^{−d} times the integral over |ξ| ≤ 1 of 1 − cos(2x_dξ_d/h). Multiply by ψ and integrate over x_d > 0. As h → 0 the cosine term gives ½·½·(2π)^{1−d}ω_{d−1}h^{1−d}∫ψ over the boundary, since the integral of cos(2sξ_d) over s > 0 acts as (π/2)δ(ξ_d). So the difference to the volume term is of exact order h^{1−d}. There are no periodic trajectories in the half-space.
~~~~

**Scope**  
The paper’s formula (1.1.2) has the boundary term with this coefficient. For ψ that vanishes near the boundary the printed formula is right.

**Attribution**  
Reported in an entry of the free reference Linear PDE and microlocal analysis (December 2026), written by OpenAI GPT-6 Astra (ChatGPT Pro mode). Put into this form by a run of Anthropic Claude Opus 5.6 at effort xhigh and read again by a run at effort max, 23 December 2026. The boundary term was computed by hand. Theorem and hypotheses were read in the TeX source of arXiv:1608.03963v2. According to our entry the published version has it in Theorem 2.21, (2.83), also without the boundary term; that version was not seen. No human has checked it.

[Source](../../SOURCES.md#src-0bcc818c682619) · MA-REF-IVRII-2-2-3 · [Original passage or record](https://kokunoyumeto.github.io/microlocal-analysis-reference/t/0J1M/)
