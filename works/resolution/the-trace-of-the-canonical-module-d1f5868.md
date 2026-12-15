# The trace of the canonical module

J\\"{u}rgen Herzog, Takayuki Hibi and Dumitru I. Stamate

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

5 documented

## RES-HHS3

**Documented** · misprint

Lemma 1.5(i), p. 5, proof.

*Version*  
arXiv:1612.02723v3, 4 August 2020

**Reading or claim**

~~~~text
The linearity calculation replaces \(f(r_1m)\) by \(r_1 f(x)\) with no \(x\) specified.
~~~~

**Correction or proposal**

~~~~text
Write \(r_1 f(m)\).
~~~~

**Evidence**

~~~~text
The source map is \(R_1\)-linear and the argument throughout is \(m\).
~~~~

**Scope**  
Used in the resolution argument · lem:c3-parity-odd

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · HHS3

## RES-HHS2

**Documented** · gap in a proof

Lemma 1.5(iii), p. 5, proof p. 6.

*Version*  
arXiv:1612.02723v3, 4 August 2020

**Reading or claim**

~~~~text
The proof says each image after a flat base change extends the image of a single homomorphism before the change.
~~~~

**Correction or proposal**

~~~~text
Base change of \(\operatorname{Hom}\) gives finite sums of scalar multiples of extended maps. Every image lies in the extended trace. Extending each original map gives the reverse containment.
~~~~

**Evidence**

~~~~text
For the flat local extension \(k\to k[t]_{(t)}=S\) and \(M_1=k\), multiplication by \(t\) on \(S\) has image \((t)\), neither extension of an image over \(k\).
~~~~

**Scope**  
Used in the resolution argument · lem:c3-parity-odd

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · HHS2

## RES-HHS4

**Documented** · gap in a proof

Proposition 1.4, p. 5, proof of the first inclusion.

*Version*  
arXiv:1612.02723v3, 4 August 2020

**Reading or claim**

~~~~text
The check for \(bb'\in(IJ)^{-1}\) claims it suffices to have \((bb')(uv)\in(IJ)^{-1}\).
~~~~

**Correction or proposal**

~~~~text
End with \((bb')(uv)=(bu)(b'v)\in R\) for \(u\in I,\ v\in J\). The equality immediately following the weaker target already gives this.
~~~~

**Evidence**

~~~~text
For \(I=J=(t)\) in \(k[t]_{(t)}\), \(t^{-4}IJ\subseteq(IJ)^{-1}\) although \(t^{-4}\notin(IJ)^{-1}\). Membership of the products in the inverse ideal alone does not suffice.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-parity-odd

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · HHS4

## RES-HHS5

**Documented** · missing hypothesis

Remark 1.2, pp. 4--5.

*Version*  
arXiv:1612.02723v3, 4 August 2020

**Reading or claim**

~~~~text
For an arbitrary ideal the reformulation of the canonical isomorphism requires only that each homomorphism into the ring be multiplication by some element.
~~~~

**Correction or proposal**

~~~~text
Require a unique multiplier, or assume positive grade as in the preceding lemma. In the latter case any element annihilating the ideal kills a regular element.
~~~~

**Evidence**

~~~~text
In \(R=k[[x,y]]/(xy)\) let \(I=(x)\). Every image of \(x\) under a homomorphism \(I\to R\) belongs to \(\operatorname{ann}(y)=(x)\). Every such map is multiplication, but the kernel of the multiplier map is \((y)\neq0\) and \(\operatorname{grade}(I)=0\).
~~~~

**Scope**  
Used in the resolution argument · lem:c3-parity-odd

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · HHS5

## RES-HHS1

**Documented** · missing hypothesis

\\S1, p. 4 before Lemma 1.1. Local convention on p. 1.

*Version*  
arXiv:1612.02723v3, 4 August 2020

**Reading or claim**

~~~~text
The localization identity for the trace is phrased for a finitely generated module over a local ring.
~~~~

**Correction or proposal**

~~~~text
Require finite presentation, or explicitly retain the Noetherian context. Lemma 1.5(iii) in the same paper has sufficient hypotheses. The chapter uses finite presentation.
~~~~

**Evidence**

~~~~text
Take \(A=k[t]_{(t)},\ I=\bigoplus_{n>0} A/(t^n)\) and the local square-zero extension \(R=A\ltimes I\), with prime \(P=0\ltimes I\). For cyclic \(M=R/P\), its trace is \(\operatorname{ann}(P)=P\) since \(\bigcap_n(t^n)=0\). But \(P_P=0\) since each element is killed by some power of \(t\). Thus \(\operatorname{tr}(M)_P=0\) and \(\operatorname{tr}(M_P)=R_P\ne0\).
~~~~

**Scope**  
Used in the resolution argument · lem:c3-parity-odd

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · HHS1
