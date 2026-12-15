# Guillemin, V. (2005). Analysis II,18.101,Lecture12 (Fall2005). Massachusetts Institute of Technology OpenCourseWare.

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## PDE10-S10_GC235_GUILLEMIN_EXHAUSTION_INDEX_01

**Documented** · Previous exhaustion index used in the final inclusion chain

PDF3, final sentence following(3.121) in the proof of Theorem3.20.

*Version*  
06

**Reading or claim**

~~~~text
After defining \(C_N\) as the union of finitely many rectangles covering \(D_N\), the final sentence prints
\[
 C_N\subseteq\operatorname{Int}D_N
       \subseteq\operatorname{Int}C_{N+1}.
\]
~~~~

**Correction or proposal**

~~~~text
Replace the middle set by \(\operatorname{Int}D_{N+1}\):
\[
 C_N\subseteq\operatorname{Int}D_{N+1}
       \subseteq\operatorname{Int}C_{N+1}.
\]
The second inclusion follows from the same covering construction at index \(N+1\). Thus the compact rectifiable exhaustion theorem remains valid. The distance-and-radius exhaustion used in the current unit does not rely on the misindexed final sentence.
~~~~

**Evidence**

~~~~text
The rectangles have interiors covering \(D_N\) and are contained in \(\operatorname{Int}D_{N+1}\). Consequently the construction gives
\[
 D_N\subseteq\operatorname{Int}C_N,\qquad
 C_N\subseteq\operatorname{Int}D_{N+1}.
\]
In particular \(C_N\) need not lie inside \(\operatorname{Int}D_N\). For example, take \(A=(-3,3)\subset\mathbb R\). The source's definition gives \(D_1=[-1,1]\) and \(D_2=[-2,2]\). One admissible covering rectangle is \(C_1=[-3/2,3/2]\), which lies inside \(\operatorname{Int}D_2\) and covers \(D_1\) by its interior, but is not contained in \(\operatorname{Int}D_1\).
~~~~

**Scope**  
What still holds: The intended source theorem and the current mathematical units remain valid after this bounded repair. No global invalidity or priority claim is made.

**Attribution**  
Two Demailly p37 observations corroborate existing FT226 rows and create no new finding or event. No human expert or formal-machine certification is claimed. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_GC235\_GUILLEMIN\_EXHAUSTION\_INDEX\_01
