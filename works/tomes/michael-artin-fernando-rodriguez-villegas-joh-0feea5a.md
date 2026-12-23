# Michael Artin; Fernando Rodriguez-Villegas; John Tate, On the Jacobians of Plane Cubics

Michael Artin, Fernando Rodriguez-Villegas, John Tate

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

6 documented

## T1-C6-SF-AVT-212-EQUALIZER-TARGET

**Documented** · Wrong target in a proof justification

Lemma2.12,p.10, equalizer-closedness sentence

*Version*  
Fifteen-page author-hosted PDF, SHA25666b07e1f2a06991010691af862ccc39eddafcdd15ab97a6255de08f23566e8a7; https://frvillegas.github.io/pdf/frv-et-al-jacobian-cubics.pdf

**Reading or claim**

~~~~text
The two maps \(H\times_S H\to W\) have closed equalizer because \(G/S\) is separated.
~~~~

**Correction or proposal**

~~~~text
Use separatedness of the projective \(W/S\), then flatness of \(H\times_S H\) over integral \(S\) to inject into the generic fibre and annihilate the equalizer ideal.
~~~~

**Evidence**

~~~~text
The equalizer is pulled back from \(\Delta_{W/S}\); a doubled-origin target gives a nonclosed equalizer for maps with separated domain.
~~~~

**Scope**  
What still holds: Lemma2.12 and Theorem2 unchanged.

**Attribution**  
No new proof of all preceding construction lemmas. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d1a3eb302a2295) · C6-SF-AVT-212-EQUALIZER-TARGET

## T1-C5-SF-AVT22B-GENERIC-FIBRE

**Documented** · Incorrect fibre-ring identification and ensuing injectivity step

Lemma2.2(b),p7, initial fibre-ring identification and injectivity

*Version*  
Undated fifteen-page author-hosted PDF, SHA25666b07e1f2a06991010691af862ccc39eddafcdd15ab97a6255de08f23566e8a7; https://frvillegas.github.io/pdf/frv-et-al-jacobian-cubics.pdf

**Reading or claim**

~~~~text
The special-fibre stalk \(\mathcal O_{X_y,x}\) is identified with \(\mathcal O_{X,x}\otimes_{\mathcal O_{Y,y}}\kappa(\eta)\), and flatness is used to infer injectivity.
~~~~

**Correction or proposal**

~~~~text
Use the whole generic-fibre ring. On reduced Noetherian etale charts tensor the injection into all minimal-component fields with the flat source algebra; finite separable generic residue extensions preserve reducedness, then descend.
~~~~

**Evidence**

~~~~text
The identity on \(\operatorname{Spec}k[t]\) at \((t)\) yields \(k\) versus \(k(t)\) as \(k[t]_{(t)}\)-algebras; \(t\) acts by zero versus a unit.
~~~~

**Scope**  
What still holds: Lemma2.2(b) remains valid under its original hypotheses.

**Attribution**  
No page-by-page comparison of journal typesetting. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d1a3eb302a2295) · C5-SF-AVT22B-GENERIC-FIBRE

## T1-C5-SF-AVT22B-SINGLE-COMPONENT

**Documented** · Invalid injection into a selected irreducible component field

Lemma2.2(b),p7, injection into one component function field

*Version*  
Undated fifteen-page author-hosted PDF, SHA25666b07e1f2a06991010691af862ccc39eddafcdd15ab97a6255de08f23566e8a7; https://frvillegas.github.io/pdf/frv-et-al-jacobian-cubics.pdf

**Reading or claim**

~~~~text
Reducedness alone makes the displayed fibre stalk inject into one component function field \(\kappa(\xi)\).
~~~~

**Correction or proposal**

~~~~text
Use the entire reduced generic-fibre ring, or the complete finite product over minimal-component fields on the base chart. The adjacent finding gives the full algebraic-space proof.
~~~~

**Evidence**

~~~~text
The reduced node \(k[u,v]/(uv)\) localized at \((u,v)\) maps to \(k(v)\) with nonzero kernel containing \(u\). This remains separate when the base is a field.
~~~~

**Scope**  
What still holds: Lemma2.2(b) remains valid; this is a distinct proof defect.

**Attribution**  
No page-by-page comparison of journal typesetting. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d1a3eb302a2295) · C5-SF-AVT22B-SINGLE-COMPONENT

## T1-C6-SF-AVT-32-DISCRIMINANT-SQUARE

**Documented** · Missing square in prose identification

Lemma3.2,pp.11--12; concluding singular-point sentence p.12

*Version*  
Fifteen-page author-hosted PDF, SHA25666b07e1f2a06991010691af862ccc39eddafcdd15ab97a6255de08f23566e8a7; https://frvillegas.github.io/pdf/frv-et-al-jacobian-cubics.pdf

**Reading or claim**

~~~~text
\(c_4=(M^2-4QV)^2\) is identified with the discriminant of \(y^2+Mxy+QVx^2\).
~~~~

**Correction or proposal**

~~~~text
Write \(c_4=\operatorname{disc}(q_0)^2\). Both nonvanishing conditions agree, including characteristic two; completed parameter changes give the ordinary-double-point test.
~~~~

**Evidence**

~~~~text
With \(M=0,Q=V=1\), the quadratic discriminant is \(-4\), while \(c_4=16\).
~~~~

**Scope**  
What still holds: Local singularity criterion in Lemma3.2 and its use in Proposition3.1(iii) unchanged.

**Attribution**  
Exact singular-point substitution of(1.6), discriminant and all-characteristic nodal test checked; no exhaustive invariant-formula computation. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d1a3eb302a2295) · C6-SF-AVT-32-DISCRIMINANT-SQUARE

## T1-C6-SF-AVT-36-J-1728

**Documented** · Missing scalar in displayed formula

Lemma3.6(b),p.14 first fraction; equations(1.3),(1.7),p.2

*Version*  
Fifteen-page author-hosted PDF, SHA25666b07e1f2a06991010691af862ccc39eddafcdd15ab97a6255de08f23566e8a7; https://frvillegas.github.io/pdf/frv-et-al-jacobian-cubics.pdf

**Reading or claim**

~~~~text
\(j=64S^3/(64S^3+T^2)=1728c_4^3/(c_4^3-c_6^2)\).
~~~~

**Correction or proposal**

~~~~text
Use \(j=1728\cdot64S^3/(64S^3+T^2)\) from \(c_4=-2^43^4S,c_6=2^33^6T\).
~~~~

**Evidence**

~~~~text
For \(y^2=x^3-x\), \(c_4=48,c_6=0,\Delta=64,j=1728\), whereas the first fraction is one.
~~~~

**Scope**  
What still holds: Subsequent two fractions, Lemma3.6 and equality of generic j-invariants unchanged.

**Attribution**  
Characteristic-zero argument only. Journal typesetting not separately compared. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d1a3eb302a2295) · C6-SF-AVT-36-J-1728

## T1-C5-SF-AVT23-CODIMENSION-BASE

**Documented** · Wrong ambient-space symbol in proof

Proof of Lemma2.3,p7, prose after local-dimension identities

*Version*  
Undated fifteen-page author-hosted PDF, SHA25666b07e1f2a06991010691af862ccc39eddafcdd15ab97a6255de08f23566e8a7; https://frvillegas.github.io/pdf/frv-et-al-jacobian-cubics.pdf

**Reading or claim**

~~~~text
The target point \(y=f(x)\) is described as having codimension one in \(X\), after deriving \(\dim\mathcal O_{Y,y}=1\).
~~~~

**Correction or proposal**

~~~~text
Replace the ambient space by \(Y\): \(\operatorname{codim}_Y\overline{\{y\}}=\dim\mathcal O_{Y,y}=1\).
~~~~

**Evidence**

~~~~text
For \(\operatorname{Spec}k[t,z]\to\operatorname{Spec}k[t]\), the two primes denoted \((t)\) belong to different spectra; the dimension calculation is in the target.
~~~~

**Scope**  
What still holds: Lemma2.3 and its argument remain valid after the symbol correction.

**Attribution**  
No page-by-page comparison of journal typesetting. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d1a3eb302a2295) · C5-SF-AVT23-CODIMENSION-BASE
