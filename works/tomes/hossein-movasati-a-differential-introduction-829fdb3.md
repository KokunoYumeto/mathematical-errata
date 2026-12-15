# Hossein Movasati, A Differential Introduction to Modular Forms and Elliptic Curves

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

5 documented

## T5-BV-SF-0034

**Documented** · replacement opens fail to cover the point at infinity

Proposition 11.4 proof p.170; chart definitions p.168

*Version*  
author version dated 9 February 2026

**Reading or claim**

~~~~text
The source uses \(U_0=\{Z\ne0\}\), \(U_1=\{Y\ne0\}\), then replaces the second chart by the complement of the zero locus of its first coordinate \(X/Y\).
~~~~

**Correction or proposal**

~~~~text
The reciprocal chart \(V=\operatorname{Spec}R[\xi,\zeta]/(\zeta^2-4\xi+g_2\xi^3+g_3\xi^4)\), with \(\xi=1/x,\zeta=y/x^2\), has the displayed projective map and inverse. With \(a=X/Y,b=Z/Y,H=1+g_2ab+g_3b^2\), the inverse is \((4a^2/H,4a/H)\); \(bH=4a^3\), \(DH=1\) prove both compositions without dividing by \(a,b\).
~~~~

**Evidence**

~~~~text
The replacement excludes \(O=[0:1:0]\), the origin in \((X/Y,Z/Y)\), and \(U_0\) also excludes \(O\).
~~~~

**Scope**  
What still holds: The repaired cover includes infinity and proves extension of the two affine de Rham classes over the source's characteristic-zero rings. The jets theorem uses this complete cover and direct integral frame.

**Attribution**  
The cover and parameter repairs have a distinct targeted event based on native p.170. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-24f6fa9c4e54bd) · BV-SF-0034

## T5-BV-SF-0035

**Documented** · reciprocal local parameter

Proposition 11.4 proof p.170; compare p.169

*Version*  
author version dated 9 February 2026

**Reading or claim**

~~~~text
The paragraph calls \(y/x\) the local parameter; p.169 uses \(x/y\).
~~~~

**Correction or proposal**

~~~~text
Use \(x/y\) as the local parameter on the specified curve. The chapter's reciprocal-cover formulas keep the actual functions and their inverse coordinate maps.
~~~~

**Evidence**

~~~~text
The displayed pole orders give \(\operatorname{ord}_O(x/y)=1\), whereas \(\operatorname{ord}_O(y/x)=-1\).
~~~~

**Scope**  
What still holds: The repaired affine-to-complete comparison and the direct Cech frame retain their proved scope; no renaming of a rational function is used to hide the discrepancy.

**Attribution**  
The cover and parameter repairs have a distinct targeted event based on native p.170. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-24f6fa9c4e54bd) · BV-SF-0035

## T5-BV-SF-0032

**Documented** · differential placed in the function component

Theorem 11.1, printed p.174; complex defined on p.173

*Version*  
author version dated 9 February 2026

**Reading or claim**

~~~~text
The third component of the displayed Cech triple is \(-\tfrac12d(y/x)\).
~~~~

**Correction or proposal**

~~~~text
Delete the differential in the third component only; the inverse textual edit restores it there. No inverse to differentiation is claimed.
~~~~

**Evidence**

~~~~text
The defined complex requires a function in the third component. The exact cocycle is \((x\,dx/y,\ x\,dx/y-\tfrac12d(y/x),\ -y/(2x))\); differentiating the last component verifies its cocycle identity.
~~~~

**Scope**  
What still holds: The complete-curve integral frame used by the jets chapter is constructed directly with its cocycle and unit residue. No verification of every later part of the source theorem is inferred.

**Attribution**  
Milne and Movasati are bounded primary-page readings. The later integral-model proof in Movasati was not certified by the nonwriter. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-24f6fa9c4e54bd) · BV-SF-0032

## T5-BV-SF-0031

**Documented** · incorrect second Laurent coefficient

printed p.172, Laurent coefficient assertion and associated exercise

*Version*  
author version dated 9 February 2026

**Reading or claim**

~~~~text
For \(x=z^{-2}+g_0+g_2z^2+\cdots\), the source asserts \(g_0=g_2=0\).
~~~~

**Correction or proposal**

~~~~text
Replace the second zero by \(t_2/20\), including the repeated exercise occurrence; reverse substitution is the recorded textual inverse.
~~~~

**Evidence**

~~~~text
Substitution into \((dx/dz)^2=4x^3-t_2x-t_3\) gives \(g_0=0,g_2=t_2/20\). At the used fibre \(t_2=1\), the coefficient is \(1/20\).
~~~~

**Scope**

~~~~text
What still holds: The main Laurent expression and the next page's \(G_4=t_2/60\) agree with the corrected coefficient. The chapter's connection and integral-frame arguments retain their independent calculations.
~~~~

**Attribution**  
Milne and Movasati are bounded primary-page readings. The later integral-model proof in Movasati was not certified by the nonwriter. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-24f6fa9c4e54bd) · BV-SF-0031

## T5-BV-SF-0033

**Documented** · sign and denominator in one reduction step

printed p.174, leading-term reduction in the proof of Theorem 11.1

*Version*  
author version dated 9 February 2026

**Reading or claim**

~~~~text
The leading-term step switches the sign in \(\omega_0+df=\omega_1\) and uses denominator \(2n+1\).
~~~~

**Correction or proposal**

~~~~text
Set \(h=a x^{n-2}y/(2(2n-1))\) and send \((\omega_0,\omega_1,f)\) to \((\omega_0-dh,\omega_1,f+h)\); the inverse adds \(dh\) and subtracts \(h\). The printed identity supplies the stated divisibility where \(2\) is a unit.
~~~~

**Evidence**

~~~~text
For a leading term \(a x^n\omega\), \(n\ge2\), \(d(x^{n-2}y)=(2(2n-1)x^n+\text{lower terms})\omega\). For \(f=b u^{-(2n-1)}\), \(u=x/y\), the cocycle equation gives \(2a4^{-n}=-(2n-1)b\).
~~~~

**Scope**  
What still holds: Only the inspected leading step is repaired. The chapter explicitly claims neither a full repair nor verification of the remainder of Theorem 11.1's proof; its own frame is constructed directly.

**Attribution**  
Milne and Movasati are bounded primary-page readings. The later integral-model proof in Movasati was not certified by the nonwriter. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-24f6fa9c4e54bd) · BV-SF-0033
