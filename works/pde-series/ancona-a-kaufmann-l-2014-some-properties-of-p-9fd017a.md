# Ancona, A., &amp; Kaufmann, L. (2014). Some properties of plurisubharmonic functions. arXiv:1409.8145v1.

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## PDE9-S9_FP222_AK_ENDPOINT_POSTHANDOFF_01

**Documented** · Missing distinct-center hypothesis in the intended nonvacuous density lemma

Physical/printed p.16, complete Lemma4.8 and proof; full local application pp.13–14.

*Version*  
06

**Reading or claim**

~~~~text
The displayed hypotheses allow \(z=z^\prime\), set \(r=|z-z^\prime|\), and assert that \(A\cap A^\prime\cap D(z,r)\cap D(z^\prime,r)\) is nonempty at the supplied density threshold \(\alpha_0=1-c_0\). The source image prints unbarred disks.
~~~~

**Correction or proposal**

~~~~text
Add \(z\ne z^\prime\), so \(r>0\), to the geometric lemma. In its p.14 application, split off \(u^{\prime\prime}=v^{\prime\prime}\): since \(u,v\in B_n\subset B_{n-1}\), the induction hypothesis already controls the two points on that common last-coordinate slice. Use Lemma4.8 only when \(\rho=|u^{\prime\prime}-v^{\prime\prime}|>0\).
~~~~

**Evidence**

~~~~text
Take \(z=z^\prime=0\) and \(A=A^\prime=D(0,1)\). For every positive test radius, both sets have relative density one at zero and hence meet the intended threshold \(\alpha_0<1\). But \(r=0\) and \(D(0,0)=\varnothing\), so the asserted intersection is empty. No distinct-center restriction appears in the complete statement or its surrounding definition. A threshold above one would be vacuous and is not the threshold constructed in the printed proof.
~~~~

**Scope**  
What still holds: A bounded endpoint defect of this literal auxiliary lemma. The positive-radius argument and the intended local Lipschitz application survive the stated repair. No FP selected mathematical result depends on Lemma4.8; the previously inspected Lemma4.6 component and its nonactive radius qualification remain distinct.

**Attribution**  
Check events recorded: targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FP222\_AK\_ENDPOINT\_POSTHANDOFF\_01
