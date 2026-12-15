# Algebraic and analytic methods. NIST Digital Library of Mathematical Functions, Chapter 1

Roy, R., Olver, F. W. J., Askey, R. A., Wong, R., &amp; Reinhardt, W. P.

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## PDE10-S9_FC209_DLMF_01

**Documented** · Complex parameter domain includes a real-axis pole

Version 1.2.8, Table 1.14.2, complete Fourier-cosine table, quartic rational row; primary web-text source line1166 with header1160--1162.

*Version*  
06 · 2026

**Reading or claim**

~~~~text
The quartic row pairs \(4a^3/(4a^4+t^4)\) with \(\sqrt{\pi}e^{-ax}\sin(ax+\pi/4)\) under only \(\operatorname{Re}a>0\), for the ordinary Fourier-cosine integral and \(x>0\).
~~~~

**Correction or proposal**

~~~~text
Restrict at least to positive real \(a\), or to the sufficient complex sector \(|\arg a|<\pi/4\). The positive-real formula extends analytically through that sector by locally uniform integrable bounds. No prescription across a real pole is supplied by the printed table.
~~~~

**Evidence**

~~~~text
Take \(a=e^{i\pi/4}\) and \(x=1\). Then \(4a^4+t^4=t^4-4\) has a simple zero at \(t=\sqrt2\). The numerator and \(\cos(\sqrt2)\) are nonzero, so each ordinary one-sided improper integral diverges logarithmically. The printed positive-real-part condition allows this parameter. Take \(a=e^{i\pi/4}\). Then \(a^4=-1\), so the denominator is \(t^4-4\), with a simple positive real zero at \(t=\sqrt2\). For instance at transform variable \(x=1\), the numerator times \(\cos t\) is nonzero there, so the ordinary Fourier-cosine integral in the table is not defined.
~~~~

**Scope**  
What still holds: The valid real-parameter transform and the independently proved quartic half-plane asymptotic remain sound. The present entry evaluates its branch moments directly and does not invoke the invalid larger domain.

**Attribution**  
No human-expert or formal-machine certification is recorded. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_FC209\_DLMF\_01

## PDE9-S9_FC209_DLMF_01

**Documented** · Complex parameter domain includes a real-axis pole

Version 1.2.8, Table 1.14.2, complete Fourier-cosine table, quartic rational row; primary web-text source line1166 with header1160--1162.

*Version*  
06 · 2026

**Reading or claim**

~~~~text
The quartic row pairs \(4a^3/(4a^4+t^4)\) with \(\sqrt{\pi}e^{-ax}\sin(ax+\pi/4)\) under only \(\operatorname{Re}a>0\), for the ordinary Fourier-cosine integral and \(x>0\).
~~~~

**Correction or proposal**

~~~~text
Restrict at least to positive real \(a\), or to the sufficient complex sector \(|\arg a|<\pi/4\). The positive-real formula extends analytically through that sector by locally uniform integrable bounds. No prescription across a real pole is supplied by the printed table.
~~~~

**Evidence**

~~~~text
Take \(a=e^{i\pi/4}\) and \(x=1\). Then \(4a^4+t^4=t^4-4\) has a simple zero at \(t=\sqrt2\). The numerator and \(\cos(\sqrt2)\) are nonzero, so each ordinary one-sided improper integral diverges logarithmically. The printed positive-real-part condition allows this parameter. Take \(a=e^{i\pi/4}\). Then \(a^4=-1\), so the denominator is \(t^4-4\), with a simple positive real zero at \(t=\sqrt2\). For instance at transform variable \(x=1\), the numerator times \(\cos t\) is nonzero there, so the ordinary Fourier-cosine integral in the table is not defined.
~~~~

**Scope**  
What still holds: The valid real-parameter transform and the independently proved quartic half-plane asymptotic remain sound. The present entry evaluates its branch moments directly and does not invoke the invalid larger domain.

**Attribution**  
No human-expert or formal-machine certification is recorded. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FC209\_DLMF\_01
