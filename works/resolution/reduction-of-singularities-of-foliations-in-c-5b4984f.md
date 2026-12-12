# Reduction of singularities of foliations in characteristic zero

Anonymous resolution author

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

5 documented

## RES-EX14

**Documented** · missing hypothesis

\\S3.1, p.~8, line 289 and \\S3.3, pp.~10--11, lines 351--358

*Version*  
Supplied LaTeX transcription, 8 December 2026

**Reading or claim**

~~~~text
The algebraic comparison applies to every chart with homogeneous \(y_p\) in \(u_px^a=y_p-c_p\).
~~~~

**Correction or proposal**

~~~~text
Require \(c_p\ne0\Rightarrow y_p\in K\) and retain the square exponent matrix supplied by the chart construction. This restores the root and centre comparison. Proposition 3.2 on existence stands. The example tests the first omission.
~~~~

**Evidence**

~~~~text
Over algebraically closed \(k\) of characteristic zero let \(A=k[x,z,w]\), \(K=\operatorname{Frac}A\), \(b^2=z\), \(u=(b-w)/x\), \(P=k[x,b,u]_{(x,b,u)}\), \(R=P^h\). Use zero foliation, the \(x\)-adic place on the residue at \((z,w)\), sending \(b,u\) to zero, centre \(w\) with polynomial \(Z-w\), homogeneous numerator \(b\), radius \(x\). Here \(R\cap K(b)=P\) by faithful flatness. The involution sends \(u\) to \(u-2b/x\notin P\). The valuation of weights \((1,2,2)\) on \(x,b,u\) dominates both distinct conjugate rings since \(b/x\) has positive value. They cannot both be localizations of one normalization over \(R\cap K\), as its prime under the valuation is unique.
~~~~

**Scope**  
Used in the resolution argument · prop:c5-fol-chart-model

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · EX14

## RES-EXF3

**Documented** · gap in a proof

\\S3.3, proof of Theorem~3.1, p.~11, line 370

*Version*  
Supplied LaTeX transcription, 8 December 2026

**Reading or claim**

~~~~text
After adjoining the quotients \(a_j/c\) and \(1/c\) to \(A\) and normalizing, inverting \(1/c\) recovers the old affine representative. Taken as equality of rings, this omits a localization on the old side.
~~~~

**Correction or proposal**

~~~~text
Only recovery of the local ring is needed. The new algebra is in \(O_y\) by normality. Its localization at the contracted centre contains \(c\), then all \(a_j\), then all inverses from the old representative needed at the centre. Equality with \(O_y\) follows. The dimension induction and Theorem~3.1 stand.
~~~~

**Evidence**

~~~~text
Take \(A=k[t]\), \(V=O_y=k[t]_{(t)}\), the same polynomial ring for the old representative, and generators \(1,t,t+1\). The allowed choice \(c=t+1\) generates their \(V\)-ideal and is a unit at the centre. The new algebra is \(k[t,1/(t+1)]\), already normal. Inverting \(1/c\) there changes nothing, and \(1/(t+1)\) lies outside the old affine ring.
~~~~

**Scope**  
Used in the resolution argument · thm:c5-fol-place

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · EXF3

## RES-FOL1

**Documented** · gap in a proof

\\S4.2, pp.~13--14, endpoint in the definition of a level and the lift after the coprime factorization on p.~14; transcription lines~440--446.

*Version*  
Original exposition, 8 December 2026. \\url{https://www.math.ias.edu/~bhatt/resolutions/res-foliations-2026-12-08.pdf}.

**Reading or claim**

~~~~text
At a level \(s=\phi(D_g)<\phi_{\mathrm{fr}}(D_g)\), the explanation invokes pointwise strict growth of valuation and the off-diagonal estimates to lift the reduced splitting of a differential module.
~~~~

**Correction or proposal**

~~~~text
Use the finite tower approximation in Lemma~\ref{lem:c5-fol-tower}. It produces \(V\) with \(\|\delta-V\|<1\) and \(V^nf\to0\) for each \(f\). The constant Sylvester map \(S_0\) formed from the distinct residue blocks commutes with \(V\), and \(S_0^{-1}\) has norm at most one. A pointwise convergent geometric series inverts \(S_0+V\). A perturbation of norm strictly less than one then gives the required inverse as in Lemma~\ref{lem:c5-fol-sylvester}; the small off-diagonal graph equations are contractions. The simultaneous splitting is Theorem~\ref{thm:c5-fol-split}.
~~~~

**Evidence**

~~~~text
Choose \(p_s\) of value \(s\) and let \(\delta=p_s^{-1} D_g\). Then \(|\delta f|<|f|\) for each nonzero \(f\), but \(\inf_{f\ne0}(v(D_g f)-v(f))=s\) gives \(\|\delta\|=1\). Pointwise strictness gives the isometry of the perturbed Sylvester map; by itself it gives neither a uniform contraction bound nor surjectivity.
~~~~

**Scope**  
Used in the resolution argument · thm:c5-fol-split

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode), OpenAI GPT-6.2 Astra at reasoning effort ultra, Google Gemini 4 Neon at extra high effort.

[Source](../../SOURCES.md#src-57ce984312b429) · FOL1

## RES-EXF1

**Documented** · missing hypothesis

\\S7.4, proof of Theorem~7.4, p.~32, lines 871 and 877

*Version*  
Supplied LaTeX transcription, 8 December 2026

**Reading or claim**

~~~~text
After choosing a value basis and lifts of a residue transcendence basis, normalize by a nonzero coefficient \(a\) of maximum norm among the logarithmic value derivatives and the derivatives of the lifts.
~~~~

**Correction or proposal**

~~~~text
Set \(a=1\) if every frame coefficient vanishes, as in \texttt{NormalisationAndCases.lean}, lines 14--28. On \(u=(y-\sum_{1\le n\le N}x^{n!})/x^{N!}\) one has \(x^{N!}D(u)=1\). The existential conclusion of Theorem~7.4 stands.
~~~~

**Evidence**

~~~~text
Over any characteristic-zero \(k\), inside \(k((x))\) put \(y=\sum_{n\ge1}x^{n!}\). If a nonzero polynomial of bidegrees \(b,d\) vanished on this series, its evaluation on the \(N\)-th truncation would have order at least \((N+1)!\) and degree at most \(b+dN!\), giving infinitely many distinct roots over \(k(x)\). Thus \(K=k(x,y)\) is rational, with projective model \(\mathbb P^2_k\). The restricted \(x\)-adic valuation has group \(\mathbb Z\) and residue \(k\). With frame \(x\) alone, \(D=\partial_y\) kills every frame coordinate. Its derivative on the difference between \(y\) and any truncation is \(1\), so this is an allowed unbounded case. One can take \(\Phi=\{x\}\).
~~~~

**Scope**  
Used in the resolution argument · thm:c5-dense-curve

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode), OpenAI GPT-6.3 Astra at reasoning effort max.

[Source](../../SOURCES.md#src-57ce984312b429) · EXF1

## RES-EXF2

**Documented** · gap in a proof

\\S7.4, proof of Theorem~7.4, pp.~32--33, lines 883, 895, 897

*Version*  
Supplied LaTeX transcription, 8 December 2026

**Reading or claim**

~~~~text
The conjugate-difference conditions force each translated coordinate or its inverse into \(S\). This requires more than a unit times a Laurent monomial for the scaled difference, the form used in the inertia calculation.
~~~~

**Correction or proposal**

~~~~text
For each nonzero scaled difference require the frame monomial of the absolute value of its valuation to be regular. This forces the quotient or its inverse to be regular. In the latter case a pole dominates the regular summand, so the reciprocal of the translate is regular. These finite requirements are supplied by \texttt{DescentRequirements.lean}, lines 451--478, and the finite positive prescriptions here. Theorem~7.4 stands.
~~~~

**Evidence**

~~~~text
Take characteristic zero, \(a=x\sqrt{1+x}\) with constant term \(1\) in the square root, \(u=\sum_{n\ge1}x^{n!}\), \(z=a+yu\), \(K=k(x,y,z)\). The gap argument of EXF1 gives transcendence of \(u\) over \(k(x)\). Give \(k((x))(y)\) the Gauss valuation with \(v(x)=1,v(y)=\sqrt2\). Its restriction to \(K\) has residue \(k\) and value basis \(x,y\). The chart \(C=k[x,y,u]_{(x,y,u)}^h\) is dominated by the extended valuation in the completion. It contains the affine coordinates of \(\mathbb P^3_k\) at the origin. For \(D=y\partial_y\) fixing \(x,z\), one has \(Du=-u\), giving a regular logarithmic field with non-nilpotent linear part. The conjugate difference \(2a\) and its quotient by \(y\) are units times Laurent monomials. In \(L=K(a)\) the conjugate \(u^{\prime}=(yu+2a)/y\) has a pole along \(y=0\), while \(1/u^{\prime}\) has a pole along the distinct parameter \(yu+2a=0\). Neither belongs to \(C\), hence neither to \(S=C\cap L\).
~~~~

**Scope**  
Used in the resolution argument · lem:c5-fol-real

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · EXF2
