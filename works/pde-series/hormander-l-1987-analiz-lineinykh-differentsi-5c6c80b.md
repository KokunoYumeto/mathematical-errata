# Hörmander, L. (1987). Analiz lineinykh differentsial'nykh operatorov s chastnymi proizvodnymi. Vol. 3: Psevdodifferentsial'nye operatory (M. A. Shubin, Ed.). Mir.

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## PDE9-S9_FG213_RUIII_02

**Documented** · Wrong variable in distribution-valued continuity wording

Printed p. 55, final proof paragraph, both occurrences of continuous functions of the displayed variable.

*Version*  
06

**Reading or claim**

~~~~text
The paragraph calls \(e_{\delta,0}\), \(e_{\delta,1/2}\), and the continued \(e_{\delta,a}\) continuous functions of \(t\) with values in distribution spaces.
~~~~

**Correction or proposal**

~~~~text
Replace the two occurrences of \(t\) in that continuity sentence by the parameter \(\delta\), or by \(x\) after composition \(\delta=|x|^2\), keeping the distributions in the variable \(t\).
~~~~

**Evidence**

~~~~text
Here \(t\) is the distribution variable, while \(e_{\delta,0}=\delta_{\sqrt\delta}+\delta_{-\sqrt\delta}\). The proof estimates pairings against fixed tests as \(\delta\) varies; at \(\delta=0\), the base is \(2\delta_0\), not an ordinary continuous function of \(t\). The actual English p. 36 wording and the preceding Russian paragraph concern dependence on the spatial parameter. Reviewer check: For example, \(e_{\delta,0}=\delta_{\sqrt\delta}+\delta_{-\sqrt\delta}\) is a distribution in \(t\), varying continuously with the nonnegative parameter \(\delta\) when paired with each fixed test. The recurrence transfers this parameter continuity to \(e_{\delta,a}\). Naming the distribution variable instead of the parameter in both sentences does not describe that construction.
~~~~

**Scope**  
What still holds: The even-test argument proves the intended distribution-valued parameter continuity. The selected finite-order and smooth-parameter results use exactly that reading.

**Attribution**  
The author continued an earlier source-only lead. The reviewer independently recorded this issue before candidate and author-source access. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FG213\_RUIII\_02

## PDE9-S9_FG213_RUIII_01

**Documented** · Missing center hypothesis in the delta-formula sentence

Printed pp. 54--55, Lemma 17.4.2, integer-index delta formula, compared with English printed p. 35 and Russian p. 73.

*Version*  
06

**Reading or claim**

~~~~text
The Russian sentence states the delta formula for \(\partial_t(E_\nu-\widetilde E_\nu)\) without specifying \(x=0\).
~~~~

**Correction or proposal**

~~~~text
Insert \(x=0\), and read the formula as the continuous distribution-valued center.
~~~~

**Evidence**

~~~~text
Take \(n=1\), \(\nu=0\), and \(k=0\). At \(x\ne0\), \(\partial_t(E_0-\widetilde E_0)=\tfrac12(\delta_{|x|}+\delta_{-|x|})\), whereas the unqualified displayed formula is \(\delta_0\). A smooth test supported near the positive time \(|x|\) and away from \(0\) separates them. The English lemma explicitly says \(x=0\), and Russian p. 73 writes that center argument in the formula. Reviewer check: The actual Russian sentence begins at the end of printed 54 and continues at the start of 55. It imposes the odd-dimension and integer-index conditions but does not state \(x=0\); the English statement explicitly adds that condition. At \(n=1\), \(\nu=0\), the causal kernel is \(E_0(t,x)=\tfrac12H(t-|x|)\). Hence for \(x\ne0\), \(\partial_t(E_0-\widetilde E_0)=\tfrac12(\delta_{|x|}+\delta_{-|x|})\), while the displayed central formula gives \(\delta_0\). A test near \(|x|\) supported away from zero distinguishes these distributions. The correct source formula is its continuous distribution-valued center.
~~~~

**Scope**  
What still holds: The correct center coefficient and the wave-family theorem remain valid. The selected center item makes the missing condition explicit.

**Attribution**  
The author continued an earlier source-only lead. The reviewer corroborated this issue after the author proposal, without an independent-discovery claim. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FG213\_RUIII\_01
