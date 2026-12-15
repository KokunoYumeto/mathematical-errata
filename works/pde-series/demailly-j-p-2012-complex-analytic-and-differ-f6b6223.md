# Demailly, J.-P. (2012). Complex analytic and differential geometry (June 21 version). Institut Fourier.

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented

## PDE9-S9_FL218_DEM_06

**Documented** · reversed substitution in prose

Printed/physical 26, Newton-kernel normalization, sentence immediately before the rescaled integral.

*Version*  
03

**Reading or claim**

~~~~text
The prose specifies \(y=\varepsilon x\), while the displayed transformed integral contains \(f(\varepsilon y)\).
~~~~

**Correction or proposal**

~~~~text
Read \(x=\varepsilon y\), equivalently \(y=x/\varepsilon\).
~~~~

**Evidence**

~~~~text
The printed prose substitution is \(y=\varepsilon x\), but the displayed right side has \(f(\varepsilon y)\). Substitution \(x=\varepsilon y\) gives \(\varepsilon^2\varepsilon^{-2-m}\varepsilon^m=1\) and the displayed kernel; the printed prose substitution gives the reciprocal scaling. The integral identity and Newton-kernel conclusion are correct after replacing the prose by \(x=\varepsilon y\), equivalently \(y=x/\varepsilon\). Reviewer check: In \(\varepsilon^2(|x|^2+\varepsilon^2)^{-1-m/2}\,dx\), the substitution \(x=\varepsilon y\) cancels all powers of \(\varepsilon\) and gives \((|y|^2+1)^{-1-m/2}\,dy\). The stated reverse substitution does not give the displayed result.
~~~~

**Scope**  
What still holds: The displayed rescaling and the fundamental-solution conclusion remain valid.

**Attribution**  
Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FL218\_DEM\_06

## PDE9-S9_FL218_DEM_07

**Documented** · test-support symbol

Printed/physical 27, Koppelman formula 3.26 proof, first well-definedness sentence.

*Version*  
03

**Reading or claim**

~~~~text
The support separation is written with \(\operatorname{Supp}v\), although \(v\) is only assumed smooth up to the boundary and the compactly supported test form is \(w\).
~~~~

**Correction or proposal**

~~~~text
Use \(\partial\Omega\times\operatorname{Supp}w\Subset\partial\Omega\times\Omega\) in that sentence, with the same integration-variable order as the proof.
~~~~

**Evidence**

~~~~text
The source chooses the compactly supported test form \(w\), while \(v\) is merely smooth up to the boundary and may be nonzero there. The first well-definedness justification incorrectly uses \(\partial\Omega\times\operatorname{Supp}v\Subset\partial\Omega\times\Omega\). The compact interior support belongs to \(w\); replace \(\operatorname{Supp}v\) by \(\operatorname{Supp}w\). This separates the two kernel variables from the diagonal and justifies the boundary integral. Reviewer check: The kernel singularity is on the diagonal. Its exclusion from the boundary integration is ensured by \(\operatorname{Supp}w\Subset\Omega\), not by any such property of \(v\). For instance a nonzero constant coefficient of \(v\) need not vanish near the boundary.
~~~~

**Scope**  
What still holds: The proof and Koppelman formula survive after this support-symbol correction.

**Attribution**  
Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FL218\_DEM\_07

## PDE9-S9_FL218_DEM_08

**Documented** · wrong form symbol

Printed/physical 29, proof preceding Corollary 3.30, sentence beginning the differential-form type argument.

*Version*  
03

**Reading or claim**

~~~~text
The sentence names \(u_1\) as having type \((p,0)\) in one variable and \((q,0)\) in the other, before \(u_1\) is defined.
~~~~

**Correction or proposal**

~~~~text
Replace that first \(u_1\) by \(v_1\).
~~~~

**Evidence**

~~~~text
At the first type argument the source has defined \(u_0\) and \(v_1\), but not \(u_1\). The form having types \((p,0)\) and \((q,0)\) is \(v_1\). The later homotopy primitive \(u_1\) has second type \((q-1,0)\). Replacing the first \(u_1\) by \(v_1\) makes the stated type and subsequent closedness argument consistent. Reviewer check: The already defined form with those types is \(v_1\). The later constructed \(u_1\) has second type \((q-1,0)\), so its name cannot stand in the earlier sentence.
~~~~

**Scope**  
What still holds: The homotopy argument and corollary remain unchanged.

**Attribution**  
Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FL218\_DEM\_08
