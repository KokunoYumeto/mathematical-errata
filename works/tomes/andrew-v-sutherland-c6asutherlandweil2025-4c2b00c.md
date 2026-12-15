# Andrew V. Sutherland; C6ASutherlandWeil2025

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

6 documented

## T3A-err-sutherland-alternation

**Documented** · incorrect intermediate identities; complete repair

p.11, Theorem 23.23 proof, Alternating paragraph

*Version*  
MIT 18.783 Fall 2025, Lecture 23, 4 December 2025; primary PDF SHA256 4931fbff1b32eed859f541a3e83606665f46d015e504fc195c995fd932f86715

**Reading or claim**

~~~~text
The displayed-function argument omits the exponent \(n\) in the translated identity, then writes \(F_P=G_P^n\) and \(n\operatorname{div}G_P=\operatorname{div}F_P\), omitting pullback by \([n]\).
~~~~

**Correction or proposal**

~~~~text
First conclude that \(F_P\) is constant. The correct identity implies that \(G_P^n\), hence \(G_P\), is constant. Comparing \(G_P\) with \(G_P\circ\tau_R\), where \(nR=P\), gives \(g_P=g_P\circ\tau_P\) and therefore \(e_n(P,P)=1\).
~~~~

**Evidence**

~~~~text
The defining identity is \(f_P\circ[n]=g_P^n\). Translation gives \(F_P\circ[n]=G_P^n\), not the printed identity. Independently \(\operatorname{div}F_P=0\) by cyclic permutation of the orbit of \(P\).
~~~~

**Scope**  
What still holds: The first four Weil-pairing properties used in the chapter remain valid with the full alternation repair. Isogeny adjointness is not disproved by this finding and is not used. No whole-lecture review.

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-7e282997e10b2a) · err:sutherland-alternation

## T3B-E10-err-sutherland-alternation

**Documented** · incorrect intermediate identities; complete repair

p.11, Theorem 23.23 proof, Alternating paragraph

*Version*  
MIT 18.783 Fall 2025, Lecture 23, 4 December 2025; primary PDF SHA256 4931fbff1b32eed859f541a3e83606665f46d015e504fc195c995fd932f86715

**Reading or claim**

~~~~text
The displayed-function argument omits the exponent \(n\) in the translated identity, then writes \(F_P=G_P^n\) and \(n\operatorname{div}G_P=\operatorname{div}F_P\), omitting pullback by \([n]\).
~~~~

**Correction or proposal**

~~~~text
First conclude that \(F_P\) is constant. The correct identity implies that \(G_P^n\), hence \(G_P\), is constant. Comparing \(G_P\) with \(G_P\circ\tau_R\), where \(nR=P\), gives \(g_P=g_P\circ\tau_P\) and therefore \(e_n(P,P)=1\).
~~~~

**Evidence**

~~~~text
The defining identity is \(f_P\circ[n]=g_P^n\). Translation gives \(F_P\circ[n]=G_P^n\), not the printed identity. Independently \(\operatorname{div}F_P=0\) by cyclic permutation of the orbit of \(P\).
~~~~

**Scope**  
Recorded in checkpoint 10 of the run; not in its later checkpoint (records), and the records do not say why

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d82047445c3827) · err:sutherland-alternation

## T3A-err-sutherland-cardinality

**Documented** · typographical omitted cardinality symbol

p.11, first sentence of the proof of Theorem 23.23

*Version*  
MIT 18.783 Fall 2025, Lecture 23, 4 December 2025; primary PDF SHA256 4931fbff1b32eed859f541a3e83606665f46d015e504fc195c995fd932f86715

**Reading or claim**

~~~~text
The third cardinality assertion is printed \(E[mn]=m^2n^2\), without a cardinality symbol.
~~~~

**Correction or proposal**

~~~~text
Write \(\#E[mn]=m^2n^2\).
~~~~

**Evidence**

~~~~text
The two preceding assertions have cardinality symbols, and the cited torsion theorem gives the number of torsion points.
~~~~

**Scope**  
What still holds: The first four Weil-pairing properties used in the chapter remain valid with the full alternation repair. Isogeny adjointness is not disproved by this finding and is not used. No whole-lecture review.

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-7e282997e10b2a) · err:sutherland-cardinality

## T3B-E10-err-sutherland-cardinality

**Documented** · typographical omitted cardinality symbol

p.11, first sentence of the proof of Theorem 23.23

*Version*  
MIT 18.783 Fall 2025, Lecture 23, 4 December 2025; primary PDF SHA256 4931fbff1b32eed859f541a3e83606665f46d015e504fc195c995fd932f86715

**Reading or claim**

~~~~text
The third cardinality assertion is printed \(E[mn]=m^2n^2\), without a cardinality symbol.
~~~~

**Correction or proposal**

~~~~text
Write \(\#E[mn]=m^2n^2\).
~~~~

**Evidence**

~~~~text
The two preceding assertions have cardinality symbols, and the cited torsion theorem gives the number of torsion points.
~~~~

**Scope**  
Recorded in checkpoint 10 of the run; not in its later checkpoint (records), and the records do not say why

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d82047445c3827) · err:sutherland-cardinality

## T3A-err-sutherland-isogeny-domain

**Documented** · out-of-domain intermediate expressions; gap in this proof

p.12, Theorem 23.23 proof, Isogenies paragraph, case n=ell m

*Version*  
MIT 18.783 Fall 2025, Lecture 23, 4 December 2025; primary PDF SHA256 4931fbff1b32eed859f541a3e83606665f46d015e504fc195c995fd932f86715

**Reading or claim**

~~~~text
The chain starts \(e_n(P,\widehat\phi Q)=e_m(\ell P,\widehat\phi Q)=e_m(P,\widehat\phi Q)^\ell\).
~~~~

**Correction or proposal**

~~~~text
The chain cannot establish isogeny adjointness as written. No replacement proof of this unused property is claimed here; the four pairing properties used in the chapter are separately proved, with the alternation repair just given.
~~~~

**Evidence**

~~~~text
For \(P\in E[n]\), \(Q\in E^{\prime}[n]\), neither \(P\) nor \(\widehat\phi Q\) need belong to \(E[m]\). In the case \(n=\ell\) and \(m=1\), choose \(Q\) with \(\widehat\phi Q\ne0\), and choose \(P\) pairing nontrivially with it. The displayed \(e_1\) expressions are not defined on those arguments.
~~~~

**Scope**  
What still holds: The first four Weil-pairing properties used in the chapter remain valid with the full alternation repair. Isogeny adjointness is not disproved by this finding and is not used. No whole-lecture review.

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-7e282997e10b2a) · err:sutherland-isogeny-domain

## T3B-E10-err-sutherland-isogeny-domain

**Documented** · out-of-domain intermediate expressions; gap in this proof

p.12, Theorem 23.23 proof, Isogenies paragraph, case n=ell m

*Version*  
MIT 18.783 Fall 2025, Lecture 23, 4 December 2025; primary PDF SHA256 4931fbff1b32eed859f541a3e83606665f46d015e504fc195c995fd932f86715

**Reading or claim**

~~~~text
The chain starts \(e_n(P,\widehat\phi Q)=e_m(\ell P,\widehat\phi Q)=e_m(P,\widehat\phi Q)^\ell\).
~~~~

**Correction or proposal**

~~~~text
The chain cannot establish isogeny adjointness as written. No replacement proof of this unused property is claimed here; the four pairing properties used in the chapter are separately proved, with the alternation repair just given.
~~~~

**Evidence**

~~~~text
For \(P\in E[n]\), \(Q\in E^{\prime}[n]\), neither \(P\) nor \(\widehat\phi Q\) need belong to \(E[m]\). In the case \(n=\ell\) and \(m=1\), choose \(Q\) with \(\widehat\phi Q\ne0\), and choose \(P\) pairing nontrivially with it. The displayed \(e_1\) expressions are not defined on those arguments.
~~~~

**Scope**  
Recorded in checkpoint 10 of the run; not in its later checkpoint (records), and the records do not say why

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d82047445c3827) · err:sutherland-isogeny-domain
