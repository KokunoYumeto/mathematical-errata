# Toric singularities: log-blow-ups and global resolutions

Wies{\\l}awa Nizio{\\l}

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

15 documented

## RES-NZ5

**Documented** · gap in a proof

After Theorem~5.8, p.~22, interpolation with \\(f\_y(u)=1\\) and invocation of Lemma~3.12

*Version*  
Author PDF \\texttt{resol7.pdf} for the 2006 article, read 12 December 2026

**Reading or claim**

~~~~text
The compatible interpolations with zero values on the old rays and unit value at the inserted primitive vector yield the stated ideals by Lemma~3.12.
~~~~

**Correction or proposal**

~~~~text
Clear denominators before using the lemma, by \(6\) here. On a finite fan use a common multiple over the affected cones. The cones and determinant reduction are unchanged.
~~~~

**Evidence**

~~~~text
In \(\mathbb Z^2\) use the rays \((1,0),(1,5)\) and \(u=(1,2)\). The coefficients are \(3/5,2/5\) and all proper faces are regular. The interpolation has linear forms \(y/2\) and \((5x-y)/3\). Already at \((1,1)\) the value is \(1/2\). This violates \((*)\) on p.~8.
~~~~

**Scope**  
Used in the resolution argument · thm:c3-star-resolution

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · NZ5

## RES-NZ1

**Documented** · false as stated

Corollary~4.11, pp.~16--17, especially \\(\\varepsilon=\\min\_{x\\in F(X)}\\{\\varepsilon\_x\\}\\). See the standing convention on p.~1, Definition~3.1 and Lemma~3.2 on pp.~7--8, the construction in \\S4 on p.~11 and Theorem~4.7 on pp.~14--15.

*Version*  
Author PDF \\texttt{resol7.pdf} for the 2006 article, read 12 December 2026

**Reading or claim**

~~~~text
For a fine saturated log scheme \(X\), two successive log blowups compose to a log blowup over \(X\). Schemes are assumed locally Noetherian.
~~~~

**Correction or proposal**

~~~~text
The support-function proof works with finitely many chart types and pieces, taking a common small positive rational perturbation and clearing denominators. This covers the finite setting of Theorem~\ref{thm:c3-star-compose}. Proposition~\ref{prop:c7-log-unbounded} gives an exact criterion for the displayed family. With positive exponents \(d_n\) replacing \(n\), boundedness is necessary by the same argument and sufficient by using generators \(x^a y^{M-a}\) for \(d_n\le a\le M\) and \(r x^a y^{M-a}\) for \(0\le a<d_n\), with an integer \(M>\sup_n d_n\). They agree on \(D(r)\) and yield the required cones. The chart construction and the identification for a single blowup are unaffected.
~~~~

**Evidence**

~~~~text
Glue \(\operatorname{Spec} k[x,y,r,t_n^{\pm1}]\), \(n\ge1\), over \(D(r)\) by \(s=r^nt_n\). The two rings of any pair of distinct charts generate the overlap ring since \(t_n/t_m=r^{m-n}\) and its inverse occur. Thus the scheme is separated. It is smooth and integral with log structure from \(xyr=0\). Blow up the log ideal \((x,y)\). On the chart with \(x/y\) regular over the \(n\)-th open blow up the log ideal \(((x/y)^n,r)\), using the unit ideal on the other chart. These agree since \(x/y\) is invertible on the chart intersection and \(r\) on the overlaps between indices. For the orders \(u,v,w\) of \(x,y,r\) the three maximal cones are \(u\le v\), \(0\le n(u-v)\le w\), \(w\le n(u-v)\). If one coherent log ideal gave the composite then its minimum of integral forms would have exactly these cones of linearity. Indeed the saturated chart of a minimizing generator adjoins differences with the other generators, so its dual cone is the minimizing region, intrinsically the image of a characteristic cone over the base point. For the three forms \(C,B,A\) in that order one has \(B-A=k_n(n(u-v)-w)\), \(C-B=l_n(u-v)\) with positive integers \(k_n,l_n\) by primitivity and strict changes. On \(w=0\) the difference \(C-A=(nk_n+l_n)(u-v)\) must come from the same ideal in the common open, impossible as the coefficients are unbounded.
~~~~

**Scope**  
Used in the resolution argument · thm:c3-star-compose

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · NZ1

## RES-NZ13

**Documented** · gap in a proof

Corollary~5.7, p.~21, proof by Theorems~5.6 and~5.8, Proposition~4.5 and Corollary~4.11

*Version*  
Author PDF \\texttt{resol7.pdf} for the 2006 article, read 12 December 2026

**Reading or claim**

~~~~text
The stated weak resolution by one log blowup follows by composing the two stages in full generality.
~~~~

**Correction or proposal**

~~~~text
With finite cone data, clear denominators as in NZ3 and NZ5 and use the finite perturbation in NZ1. This establishes the cited deduction in that scope. The counterexample to arbitrary composition alone does not refute weak resolution.
~~~~

**Evidence**

~~~~text
The last reference is false under the standing local Noetherian convention, by NZ1, even for a smooth base with a normal crossings boundary. The interpolation preceding it also has the obstruction NZ3. No additional compatibility for combining the two chosen modifications on an infinite fan is supplied.
~~~~

**Scope**  
Used in the resolution argument · thm:c3-star-resolution

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · NZ13

## RES-NZ12

**Documented** · misprint

Explicit construction after Theorem~5.8, p.~22, last sentence of the construction

*Version*  
Author PDF \\texttt{resol7.pdf} for the 2006 article, read 12 December 2026

**Reading or claim**

~~~~text
The new set of cones is obtained by removing the affected cones and inserting the displayed \(\tau_{y,i}\).
~~~~

**Correction or proposal**

~~~~text
Include all faces. A new face containing the inserted ray has index dividing a decreased index of a containing maximal cone. This leaves the finite maximal-index comparison intact.
~~~~

**Evidence**

~~~~text
In the two-dimensional example of NZ5 only the full cone contains the chosen interior vector. Its two replacements are both two-dimensional. The new ray through \(u\) is absent from that literal list.
~~~~

**Scope**  
Used in the resolution argument · thm:c3-star-resolution

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · NZ12

## RES-NZ4

**Documented** · gap in a proof

Explicit construction after Theorem~5.8, pp.~21--22, definition of \\(\\mu(X)\\) and decrease in \\((\*\*\*)\\)

*Version*  
Author PDF \\texttt{resol7.pdf} for the 2006 article, read 12 December 2026

**Reading or claim**

~~~~text
The maximal multiplicity and then the number of points attaining it measure progress of the stated algorithm.
~~~~

**Correction or proposal**

~~~~text
For a finite fan use the finite list of numbers of cones at each index, in descending index order. The determinant on a replaced maximal cone is multiplied by a coefficient strictly between zero and one. Faces have index dividing that of a containing simplicial cone. The finite argument of Theorem~\ref{thm:c3-star-decrease} suffices here. This test concerns the explicit procedure and does not disprove existence by other means.
~~~~

**Evidence**

~~~~text
The disjoint family of cones generated by \((1,0),(2,b)\) for primes \(b>3\) in NZ3 has unbounded determinant \(b\). Even after the initial stated barycentric step the sum is primitive and each new maximal determinant is \(b\). On infinitely many copies for one prime, changing one closed cone at a time can leave the same infinite cardinality of maximum points.
~~~~

**Scope**  
Used in the resolution argument · thm:c3-star-resolution

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · NZ4

## RES-NZ15

**Documented** · misprint

Lemma~2.4, p.~2, final display and last line of the proof, in the discussion of general log structures

*Version*  
Author PDF \\texttt{resol7.pdf} for the 2006 article, read 12 December 2026

**Reading or claim**

~~~~text
The second map, from characteristic sections over the local scheme to the geometric stalk \(P_{\bar x}\), is called the second isomorphism.
~~~~

**Correction or proposal**

~~~~text
Read second map when discussing the general case. It is injective because equality at the geometric closed point holds on an \'etale neighbourhood whose open image is the entire local scheme. Under the actual chart hypothesis of Lemma~2.4 every geometric characteristic element at the closed point has a chart representative, hence that map is then an isomorphism and the lemma stands. NZ11 concerns the separate issue of unit stabilizers without integrality.
~~~~

**Evidence**

~~~~text
In the general fine saturated case mentioned in that paragraph, take \(\operatorname{Spec}\mathbb R\) and descend the chart \(\mathbb N^2\) on \(\operatorname{Spec}\mathbb C\) sending every nonzero element to zero. Conjugation exchanges the two generators, giving descent data since the exchange squares to the identity. Sections of the characteristic over \(\mathbb R\) are exactly the diagonal by the sheaf equalizer. Thus the second map is the diagonal \(\mathbb N\to\mathbb N^2\) and misses \((1,0)\).
~~~~

**Scope**  
Used in the resolution argument · thm:c7-zariski

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · NZ15

## RES-NZ11

**Documented** · missing hypothesis

Lemma~2.4, p.~2, parenthesis about injectivity of \\(\\pi\_2\\) for a general log structure

*Version*  
Author PDF \\texttt{resol7.pdf} for the 2006 article, read 12 December 2026

**Reading or claim**

~~~~text
The map from Zariski germs of log sections modulo Zariski units to the geometric characteristic is injective for a general log structure.
~~~~

**Correction or proposal**

~~~~text
Retain the integral hypothesis, automatic throughout the fs applications. Then a unit relating two sections is unique, so descends on the image of an \'etale neighbourhood. The lemma in its stated fs situation stands.
~~~~

**Evidence**

~~~~text
Without integrality take the small \'etale site of \(\operatorname{Spec}\mathbb R\). Use degrees in \(\mathbb N\), with a copy of \(\mathbb G_m\) in each degree. Multiply positive degrees by multiplying their coefficients and adding degrees. Degree zero has its ordinary group law and acts on positive degrees through the square of the unit. Send positive degrees to zero in the structure sheaf and degree zero by inclusion. This is an associative commutative log structure with exactly the required units. In degree one the sections with coefficients \(1,-1\) differ by no real unit action but agree modulo complex units.
~~~~

**Scope**  
Used in the resolution argument · thm:c7-zariski

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · NZ11

## RES-NZ8

**Documented** · gap in a proof

Lemma~4.9, p.~16, paragraph below (4.1)

*Version*  
Author PDF \\texttt{resol7.pdf} for the 2006 article, read 12 December 2026

**Reading or claim**

~~~~text
The chart \(T=\operatorname{Spec}\mathbb Z[P]\) for an fs monoid \(P\) is log regular, with smoothness over \(\mathbb Z\) given as the reason.
~~~~

**Correction or proposal**

~~~~text
Use a sharp geometric characteristic chart as in Theorem~\ref{thm:c7-zariski}. For such \(P\) one can read smoothness logarithmically. Directly, after localizing a face of units one splits off a free abelian unit group. The monomial stratum is then a Laurent torus over \(\mathbb Z\), regular, with codimension the rank of the remaining sharp group. The codimension follows by a saturated chain of faces over its generic point and the dimension of the affine monoid algebra over \(\mathbb Q\), equal to its transcendence degree. The dimension formula at a specialization follows by catenarity of the finite type \(\mathbb Z\)-algebra. This repairs the chart reduction, independently of the global composition issue in NZ1.
~~~~

**Evidence**

~~~~text
Ordinary smoothness fails for NZ2. The algebra is \(\mathbb Z[A,B,C]/(AC-B^2)\) since reducing to degree at most one in \(B\) leaves distinct monomials. The vertex of any field fibre has tangent dimension three and dimension two. Even log regularity for arbitrary fs chart monoids fails for \(P=\mathbb Z/2\mathbb Z\), a saturated group. The log structure is trivial and at \((2,t-1)\) the ring \(\mathbb Z[t]/(t^2-1)\) has dimension one and embedding dimension two, since its equation lies in the square of the maximal ideal.
~~~~

**Scope**  
Used in the resolution argument · thm:c3-star-compose

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · NZ8

## RES-NZ10

**Documented** · gap in a proof

Lemma~5.2, p.~18, converse, last inference about the primitive rays

*Version*  
Author PDF \\texttt{resol7.pdf} for the 2006 article, read 12 December 2026

**Reading or claim**

~~~~text
The proof bounds the number of rays by the rank and concludes that their primitive generators are a lattice basis.
~~~~

**Correction or proposal**

~~~~text
Use all indecomposable nonzero monomials in \(I/I^2\). Their residue classes are a basis because \(I^2\) is spanned by exactly the decomposable monomials. The displayed graded isomorphism and regularity therefore bound the number of atoms by the rank. They generate the monoid by induction on a positive integral degree, hence generate its group. At that cardinality they are a lattice basis. Lemma~5.2 and the regularity test survive.
~~~~

**Evidence**

~~~~text
Equality of ray count and rank gives linear independence but leaves the lattice index undetermined. The monoid in NZ2 has two primitive rays of index two in its own lattice. Its third atom detects the problem.
~~~~

**Scope**  
Used in the resolution argument · thm:c3-star-resolution

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · NZ10

## RES-NZ14

**Documented** · false as stated

Proposition~2.8, p.~5, statement and last two sentences of the proof. See the definition on p.~3 and use in Theorem~5.4 on p.~19.

*Version*  
Author PDF \\texttt{resol7.pdf} for the 2006 article, read 12 December 2026

**Reading or claim**

~~~~text
For any fine saturated log scheme the log structure is Zariski if and only if for every \(z\) the only automorphism of \(P_{\bar z}\) over \(P_z\) is the identity.
~~~~

**Correction or proposal**

~~~~text
Necessity follows from \(P_z\simeq P_{\bar z}\) in the Zariski case. Use the isomorphism criterion of p.~3, checking surjectivity by descent over the entire fibre square as in Theorem~\ref{thm:c7-zariski}. This proves Theorem~5.4 with a different ideal. This example concerns the printed proposition and makes no assertion about the preprint cited there.
~~~~

**Evidence**

~~~~text
Over \(\mathbb Q\) take \(X\) given by \(y^2=x^2(1+x)\) with \(1+x\) invertible. The complement \(V=D(x)\) of the node is integral with parameter \(y/x\). Adjoin \(s^2=1+x\) and invert \(s+1\) to obtain a separated \'etale cover \(U\) with a single lift of the node and two copies of \(V\) elsewhere. Put \(u=(x+y/s)/2,\ v=(x-y/s)/2\), so \(uv=0\). On \(U\) use \(P=\{(a,b)\in\mathbb N^2\mid b\equiv 2a\bmod 5\}\), the saturated quadrant in its congruence lattice, finitely generated by the two axis generators and the remainders modulo \(5\). Map the identity to \(1\), the positive axes \((0,b),(a,0)\) to \(u^{b/5},v^{a/5}\), and all interior elements to zero. On \(D(u),D(v)\) identify with the chart \(1\mapsto0\) from \(\mathbb N\) over \(V\) by \((a,u^{(b-2a)/5})\), \((b,v^{(a-3b)/5})\) respectively, listing characteristic and unit. These are isomorphisms since localization leaves generators \((1,2),(3,1)\) modulo units. The diagonal is open and closed and all off-diagonal overlaps lie over \(V\), so these identifications give a descent cocycle. The node has characteristic \(P\). Its primitive dual rays are the two coordinates and exchanging them takes \((1,2)\) outside \(P\). Thus all geometric characteristics have trivial automorphism groups. But a Zariski germ at the node has equal values \(a=b\) at the two generizations, both coming from the single generic value on \(V\). The element \((1,2)\) cannot descend. The test misses comparisons between distinct lifts of the same generization.
~~~~

**Scope**  
Used in the resolution argument · thm:c7-zariski

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · NZ14

## RES-NZ9

**Documented** · misprint

Remark~2.13(2), p.~7, last formula before \\S3

*Version*  
Author PDF \\texttt{resol7.pdf} for the 2006 article, read 12 December 2026

**Reading or claim**

~~~~text
For the cospecialization \(f:P_{\bar x}\to P_{\bar y}\) and \(\mathfrak p=f^{-1}(P_{\bar y}\setminus\{1\})\) the kernel is \(P_{\bar y}\setminus\mathfrak p\).
~~~~

**Correction or proposal**

~~~~text
Take \(P_{\bar x}\setminus\mathfrak p\). This agrees with the vanishing test immediately above the formula. The identification of the face stands.
~~~~

**Evidence**

~~~~text
The prime is a subset of the source, and so is the kernel. For the map to the trivial characteristic, the prime is empty and the kernel is the entire source, whereas the target has only one element.
~~~~

**Scope**  
Used in the resolution argument · thm:c7-zariski

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · NZ9

## RES-NZ2

**Documented** · gap in a proof

Theorem~5.4, last sentence on p.~18 and first paragraph of p.~19

*Version*  
Author PDF \\texttt{resol7.pdf} for the 2006 article, read 12 December 2026

**Reading or claim**

~~~~text
The product \(J_{\bar x}\) of ideals \((a,b)\) for irreducibles in \(P_{\bar x}\) maps onto \(J_{\bar y}\) under every cospecialization.
~~~~

**Correction or proposal**

~~~~text
The theorem holds. Theorems~\ref{thm:c7-labelled-cones} and~\ref{thm:c7-zariski} provide compatible integral minima and descend by distinct ray labels on each cone. The comparison of ideals via supporting inequalities in Lemma~3.12 remains usable.
~~~~

**Evidence**

~~~~text
Take the monoid \(P=\{(i,j)\in\mathbb N^2\mid i\equiv j\bmod 2\}\), saturated in the parity lattice, on \(\operatorname{Spec}k[P]\) with its toric log structure. Its atoms are \(a=(2,0)\), \(b=(1,1)\), \(c=(0,2)\), by subtracting \(b\) from any odd pair and then using the axes. From the vertex to the generic point of the stratum inverting \(c\), the sharp quotient is \(\mathbb N\) via the first coordinate. For distinct unordered pairs the product has minimum \(1+0+0=1\) in the quotient. The product formed there is empty and has minimum zero. Counting ordered pairs doubles the first minimum. Allowing equal pairs adds \(2+1+0=3\) upstairs and \(1\) downstairs. Including the identity adds only unit factors. Surjectivity on monoids does not preserve the proposed products.
~~~~

**Scope**  
Used in the resolution argument · thm:c7-zariski

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · NZ2

## RES-NZ3

**Documented** · gap in a proof

Theorem~5.6, pp.~19--21, choice of values on rays and common scaling in the last paragraph of p.~20

*Version*  
Author PDF \\texttt{resol7.pdf} for the 2006 article, read 12 December 2026

**Reading or claim**

~~~~text
With value \(1\) on primitive rays and coning to the sum of the primitive generators, a single scaling gives the integrality required for Lemma~3.12.
~~~~

**Correction or proposal**

~~~~text
For finitely many cones clear the finitely many denominators. The resulting barycentric subdivision and the height distinction used in the Zariski argument stand in that case. The obstruction is to this interpolation on unrestricted families. Theorem~\ref{thm:c7-zariski} handles descent generally without asserting simpliciality.
~~~~

**Evidence**

~~~~text
For every prime \(b>3\) take the two-dimensional cone in \(\mathbb Z^2\) with primitive generators \(u=(1,0),v=(2,b)\). Use the disjoint union of the affine toric log schemes over a field. These are locally Noetherian and log regular. The central vector \(u+v=(3,b)\) is primitive. If the boundary values are scaled to \(M>0\) and the central value to \(H\), integrality of both slopes forces \(H\equiv 3M\bmod b\) on the first sector and \(2H\equiv 3M\bmod b\) on the second. Indeed on the second the first coefficient is \(H-M\), and the value at \(v\) is \(M\). Thus every such \(b\) divides \(3M\), impossible. Integral values on all lattice points of a full sector imply integral slope by subtracting sufficiently large interior translates.
~~~~

**Scope**  
Used in the resolution argument · thm:c3-star-resolution

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · NZ3

## RES-NZ7

**Documented** · misprint

Theorem~5.9, p.~23, sentence immediately preceding Theorem~5.10

*Version*  
Author PDF \\texttt{resol7.pdf} for the 2006 article, read 12 December 2026

**Reading or claim**

~~~~text
Theorem~4.7 and Corollary~5.3 give regularity of \(X\).
~~~~

**Correction or proposal**

~~~~text
Read \(Y\) in place of \(X\). Once the requisite regular subdivision has been realized it is the log blowup that is regular.
~~~~

**Evidence**

~~~~text
The subdivision gives regular cones on the modification. For the toric chart with rays \((1,0),(1,2)\) the index at the vertex is \(2\), and the original scheme is singular. In fact the dual semigroup has atoms \((0,1),(1,0),(2,-1)\) with the sum of the outer two twice the middle one, giving a quadric cone.
~~~~

**Scope**  
Used in the resolution argument · thm:c3-star-resolution

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · NZ7

## RES-NZ6

**Documented** · gap in a proof

Theorem~5.9, pp.~22--23, choice of \\(C\_x\\), perturbation and common scaling, also used in Theorem~5.10 on p.~23

*Version*  
Author PDF \\texttt{resol7.pdf} for the 2006 article, read 12 December 2026

**Reading or claim**

~~~~text
The rational choices in the relative subdivision step give the required integral functions after scaling by the same integer.
~~~~

**Correction or proposal**

~~~~text
Control the choices or assume finitely many relevant cones and clear denominators jointly. In this example constant \(4\) works. Thus the test detects a failure of the inference from the allowed choices, without disproving either existence statement. In the finite chart application here we use the explicit star algorithm.
~~~~

**Evidence**

~~~~text
Take countably many disjoint toric charts with rays \((1,0),(1,2)\) and boundary values \(1\). Use their sum \((2,2)\) and assign it \(3+1/n\) on chart \(n\ge1\). This is strictly above \(2\), so coning gives a strict bend. The two new cones are regular since the primitive middle vector is \((1,1)\). Thus one can take the further function zero, also invariant under the ray exchange. No positive integer clears the values even at the sums. The schemes have Zariski log structure and no monodromy.
~~~~

**Scope**  
Used in the resolution argument · thm:c3-star-resolution

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · NZ6
