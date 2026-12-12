# Resolution in large characteristic

Anonymous resolution author

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

5 documented

## RES-EX8

**Documented** · misprint

\\S3.5, p.~17, line 527, final coefficient identity

*Version*  
Supplied LaTeX transcription, 8 December 2026

**Reading or claim**

~~~~text
The coefficient of \(\tau^{k_*}\) is \(\operatorname{ev}(\mathcal D(P_0))^{k_*}\operatorname{ev}(S_0)\).
~~~~

**Correction or proposal**

~~~~text
Use \(\operatorname{ev}(D(P_0))^{k_*}\operatorname{ev}(S_0)\), extracting the linear coefficient before powering. The bound stands. This is a transcription error only. The original PDF has the ordinary derivative according to the cited PDF checks.
~~~~

**Evidence**

~~~~text
The displayed Taylor series has constant term zero. Its linear coefficient is nonzero. Each of the \(k_*\) factors must contribute its linear term to obtain the indicated degree, since the remaining factor has nonzero constant coefficient. The entire series raised to a power is not this nonzero scalar.
~~~~

**Scope**  
Used in the resolution argument · prop:c4-lc-common

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · EX8

## RES-EX9

**Documented** · misprint

\\S3.8, p.~20, line 635, earlier transcription as recorded in the large-characteristic comparison

*Version*  
Supplied LaTeX transcription, 8 December 2026

**Reading or claim**

~~~~text
The earlier copy had \(B_n(r)=2n(2003)^r/\kappa_{n-1}\).
~~~~

**Correction or proposal**

~~~~text
Use \(2n(2003)r/\kappa_{n-1}\) as in the corrected transcription. The original PDF also places \(r\) on the baseline according to the cited checks. The numerical argument stands.
~~~~

**Evidence**

~~~~text
At \(r=2\) the factor would be \(4012009\) instead of \(4006\). This contradicts linearity \(M_n(r)=rM_n(1)\) using the defining multiple of \(B_n\) and \S3.1.
~~~~

**Scope**  
Used in the resolution argument · prop:c4-lc-common

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · EX9

## RES-EXL3

**Documented** · misprint

\\S5.4.1, p.~28, line 880, selected point formula

*Version*  
Supplied LaTeX transcription, 8 December 2026

**Reading or claim**

~~~~text
The LaTeX transcription reads \(I_b(\mathcal O)\). The original PDF correctly prints \(I_b(O)\).
~~~~

**Correction or proposal**

~~~~text
Read \(I_b(A_q)\) at the selected homogeneous prime \(q\) of the stage algebra \(A\). The change affects typography only.
~~~~

**Evidence**

~~~~text
The local ring is \(O\) as in \S5.1, p.~24. The 8 December PDF, p.~28, uses an italic letter at this point. Only the transcription uses a calligraphic letter.
~~~~

**Scope**  
Used in the resolution argument · prop:c4-lc-selected

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode), OpenAI GPT-6.3 Astra at reasoning effort max.

[Source](../../SOURCES.md#src-57ce984312b429) · EXL3

## RES-EXL1

**Documented** · missing hypothesis

\\S7.3, p.~36, lines 1067--1069. Compare p.~37, line 1114

*Version*  
Supplied LaTeX transcription, 8 December 2026

**Reading or claim**

~~~~text
The Laurent coefficient extension in the coheight-one reduction problem over algebraically closed \(K\) of characteristic zero is trivial and the evaluation point is the origin. These properties hold after changing the curve presentation.
~~~~

**Correction or proposal**

~~~~text
Pass to a uniformizer \(t\) of the normalized curve and translate by the resulting arc. In the example use \(z=t^2,\ x=t\). In general, include the finite residue extension in the algebraically closed constants and use the uniformizer to expand the normalized ring. The Laurent extension and evaluation point in the resulting limit problem are then trivial and zero. This is the setting produced in \texttt{MonicSystemSpecialisation.lean}, lines 20--48. The bounded-level argument and Theorem~B stand.
~~~~

**Evidence**

~~~~text
In \(K[[z,x]]\) take the prime \((x^2-z)\). The quotient is \(K[[x]]\), finite over \(K[[z]]\). Its fraction field has degree two over \(K((z))\) since the \(z\)-order of a square is even. The coordinate \(x\) at the generic point maps to a nonzero square root of \(z\), even though the constants are algebraically closed.
~~~~

**Scope**  
Used in the resolution argument · prop:c4-lc-zero

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · EXL1

## RES-EXL2

**Documented** · missing hypothesis

\\S7.5, pp.~38--39, lines 1150--1164, especially the lifts in the definition of \\(\\Omega^\*\\). Compare \\S7.6, p.~41, line 1192

*Version*  
Supplied LaTeX transcription, 8 December 2026

**Reading or claim**

~~~~text
The exceptional region is the union of the regions of lifts realizing the ordinary score on the reduced stratum. The definition there needs an ambient generation condition, explicit in the later local calculation.
~~~~

**Correction or proposal**

~~~~text
Require \(x,Y,u,e\) together to generate the maximal ideal of \(D\), as in \texttt{Mixed/LogGerm/Defs.lean}, lines 63--74. The subsequent vertex, specialization and termination arguments use genuine lifts and stand.
~~~~

**Evidence**

~~~~text
Let \(D=k[[t]]\), \(e_1=t^2\), over an infinite field of permitted positive characteristic. The dimension condition holds and the full quotient has length two, giving logarithmic multiplicity two. The reduced stratum is \(k\). Allowing the empty list merely because it generates on this field would admit weight zero and give second score zero. To generate the ambient maximal ideal together with \(t^2\), some \(x_i\) must have order one. For zero weight the \(t\)-adic valuation would then have to satisfy \(1\ge r\) at every scale \(r\). At positive weight \(\varepsilon\) it forces \(1\ge 2/\varepsilon\). Conversely \(x=t\) works for every valuation at \(\varepsilon=2\) by \(\nu(t^2)=2\nu(t)\). The intended region is \([2,\infty)\).
~~~~

**Scope**  
Used in the resolution argument · thm:c5-opt-all

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · EXL2
