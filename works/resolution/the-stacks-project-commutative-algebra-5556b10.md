# The Stacks Project, Commutative Algebra

The Stacks Project Authors

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

9 documented

## RES-STGX1

**Documented** · misprint

Example~10.70.4, description of the generators of \\(I^e\\) (Tag \\texttt{0G8Q}).

*Version*  
HTML read 12 December 2026

**Reading or claim**

~~~~text
The final factor in \(t^E\) is printed \(x_n^{e_n}\).
~~~~

**Correction or proposal**

~~~~text
Read \(t_n^{e_n}\). This does not change the monomials or the exchange relations intended there.
~~~~

**Evidence**

~~~~text
The variables in \(P\) are \(t_1,\ldots,t_n\). The letter \(x_n\) is absent.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-chain-dilflat

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · STGX1

## RES-STG5

**Documented** · gap in a proof

Lemma~10.120.2, proof of the converse, last three sentences, after Definition~10.120.1.

*Version*  
HTML of 12 December 2026, Tag 034Q

**Reading or claim**

~~~~text
In a domain \(R\), the proof of the criterion for associates from equality of principal ideals chooses \(x=fy,\ y=gx\) with \(f,g\in A\), then concludes \(fg=1\) from \(x=fgx\).
~~~~

**Correction or proposal**

~~~~text
Write \(f,g\in R\). If \(x=0\), then \(y=0\) too, and \(x=1\cdot y\). Otherwise cancel \(x\) as in the proof. The lemma holds, and the node parameters being compared here are nonzerodivisors, so cancellation applies directly.
~~~~

**Evidence**

~~~~text
Definition~10.120.1 does not exclude zero for associates. For \(x=y=f=g=0\) over any field the chosen equations and equality of the principal ideals hold but \(fg\ne1\). The ring \(A\) has not been introduced.
~~~~

**Scope**  
Used in the resolution argument · thm:c7-smooth-nodes

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · STG5

## RES-STG4

**Documented** · missing hypothesis

Lemma~10.153.3(6), and proof of \\((1)\\Rightarrow(6)\\), first three sentences after choosing the polynomial.

*Version*  
HTML of 12 December 2026, Tag 04GG

**Reading or claim**

~~~~text
For every \(f\in R[T]\) over a henselian local ring and every factorization \(\overline f=g_0 h_0\) with \(\gcd(g_0,h_0)=1\), one can lift the factors to \(f=gh\) with \(\deg_T(g)=\deg_T(g_0)\). The proof normalizes \(g_0\) to be monic and infers that the coefficients of \(f\) generate the unit ideal.
~~~~

**Correction or proposal**

~~~~text
Read factorization in (6) as a factorization of a nonzero polynomial, or impose \(\bar f\ne0\) explicitly. With this convention the two steps are justified. The monic cases are unaffected, as is the independent implication \((1)\Rightarrow(8)\) used for the prescribed étale lift.
~~~~

**Evidence**

~~~~text
In \(R=k[[t]]\), take \(f=tT\) and \((g_0,h_0)=(0,1)\). The factors generate the unit ideal but the coefficients of \(f\) generate \((t)\). Zero cannot be made monic. With degree of zero equal to \(-\infty\), a lift would have \(g=0\). Even assigning zero degree \(0\) forces \(g\in(t)\) constant, and the coefficient of \(T\) in \(h\) lies in \((t)\) since \(\bar h=1\). Thus the coefficient of \(T\) in \(gh\) lies in \((t^2)\), whereas \(t\notin(t^2)\). Taking \(g=t,h=T\) does not lift \(h_0\).
~~~~

**Scope**  
Used in the resolution argument · lem:c7-window-cover

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · STG4

## RES-STGX2

**Documented** · misprint

Lemma~10.70.6, Tag 0G8S, last sentence of the proof.

*Version*  
HTML read 12 December 2026

**Reading or claim**

~~~~text
Lemma~10.70.3 is applied to \(P\to A\).
~~~~

**Correction or proposal**

~~~~text
Read \(P\to R\). After tensoring the polynomial presentation, Lemma~10.70.3 removes exactly the \(a_1\)-power torsion and gives the claimed surjection and kernel.
~~~~

**Evidence**

~~~~text
The structural map of this proof sends \(t_i\) to \(a_i\in R\). The letter \(A\) has no referent.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-chain-dilflat

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · STGX2

## RES-STG2

**Documented** · missing hypothesis

Proposition 10.38.7, proof, final paragraph beginning with \\(y=zg\\), also printed p.~86.

*Version*  
Tag 00H8, HTML checked 11 and 12 December 2026

**Reading or claim**

~~~~text
For \(z\in\mathfrak p S_{\mathfrak q^{\prime}}\cap R\) and \(y=zg\), the proof asserts that \(Q^{\prime}(T)=T^n+\sum_{j<n} z^{n-j}a_jT^j\) is minimal for \(y\) when \(Q(T)=T^n+\sum_{j<n}a_jT^j\) is minimal for \(g\).
~~~~

**Correction or proposal**

~~~~text
For \(z=0\), the desired \(z\in\mathfrak p\) already holds. For \(z\ne0\), the rescaling \(z^n Q(T/z)\) is irreducible over the fraction field by invertibility of the substitution. The divisibility step and Proposition 10.38.7 stand.
~~~~

**Evidence**

~~~~text
Take \(R=\mathbf Z,\ S=\mathbf Z[\sqrt{2}],\ \mathfrak p=(0),\ \mathfrak q^{\prime}=(3)\), prime since \(T^2-2\) is irreducible modulo \(3\). Take \(g=\sqrt2\notin\mathfrak q^{\prime}\) and \(z=y=0\). Then \(Q^{\prime}=T^2\), whereas zero has minimal polynomial \(T\).
~~~~

**Scope**  
Used in the resolution argument · thm:subst-cut-not-isolated

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · STG2

## RES-STG1

**Documented** · misprint

Proposition 10.38.7, proof, penultimate paragraph after Tag 00H7, also printed p.~86.

*Version*  
Tag 00H8, HTML checked 11 and 12 December 2026

**Reading or claim**

~~~~text
With \(Q(T)=T^n+\sum_{j<n}a_jT^j\) minimal for \(g\), the proof writes \(g^n=\sum_{j<n}a_jg^j\).
~~~~

**Correction or proposal**

~~~~text
Take \(g^n=-\sum_{j<n}a_jg^j\) by \(Q(g)=0\). If all lower coefficients lie in \(\mathfrak p\), then \(g^n\in\mathfrak pS\subseteq\mathfrak q^{\prime}\) still contradicts \(g\notin\mathfrak q^{\prime}\). The going-down conclusion stands.
~~~~

**Evidence**

~~~~text
For \(g=1\) and \(Q=T-1\) in characteristic zero this would give \(1=-1\).
~~~~

**Scope**  
Used in the resolution argument · thm:subst-cut-not-isolated

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · STG1

## RES-STG6

**Documented** · misprint

Proposition~10.138.8, proof of \\((4)\\Rightarrow(6)\\), sentence beginning with the earlier implication \\((1)\\Rightarrow(6)\\).

*Version*  
HTML of 12 December 2026, Tag 031J

**Reading or claim**

~~~~text
For a formally smooth \(R\)-algebra \(P\) surjecting onto \(S\), the complex \(\mathrm{NL}_{P/R}\otimes_R S\) is said to be quasi-isomorphic to \(\Omega_{P/R}\otimes_P S\) in degree zero.
~~~~

**Correction or proposal**

~~~~text
Use \(\mathrm{NL}_{P/R}\otimes_P S\), as in the very next sentence. The two-term complex for formally smooth \(P\) is split by the injective conormal map and projectivity of \(\Omega_{P/R}\), so the conclusion remains valid after tensoring over \(P\). The proposition and the split exact sequence of Lemma~10.138.9 stand.
~~~~

**Evidence**

~~~~text
Take \(R=S=k\) a field and \(P=k[T]\to k\) at \(T=0\). The conormal sequence for the ideal \((T)\) is split exact. Tensoring the complex over \(k\) with \(k\) leaves its zeroth homology \(k[T]\,dT\), whereas the proposed right side is \(k\,dT\).
~~~~

**Scope**  
Used in the resolution argument · thm:c7-smooth-nodes

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · STG6

## RES-STG15

**Documented** · misprint

\\S10.12, Lemma~10.12.2, Tag~00CX, last paragraph of the proof, HTML line 185.

*Version*  
online, read 12 December 2026

**Reading or claim**

~~~~text
For universal pairs \((T,g),(T^\prime,g^\prime)\) and comparison maps \(j:T\to T^\prime\), \(j^\prime:T^\prime\to T\), the proof uses \((j\circ j^\prime)\circ g\) and \((j^\prime\circ j)\circ g^\prime\).
~~~~

**Correction or proposal**

~~~~text
Use \((j^\prime\circ j)\circ g=g\) and \((j\circ j^\prime)\circ g^\prime=g^\prime\), respectively. The two equalities follow from the defining comparison equations, so uniqueness gives the stated inverse identities.
~~~~

**Evidence**

~~~~text
The codomain of \(g\) is \(T\), whereas \(j\circ j^\prime\) has domain \(T^\prime\). The same domain mismatch occurs with the two roles reversed. The maps need only be isomorphisms between distinct objects.
~~~~

**Scope**  
Used in the resolution argument · thm:c7-diagonal

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · STG15

## RES-STG16

**Documented** · false as stated

\\S10.75, Remark~10.75.6 after Lemma~10.75.5, Tag 00M3. HTML lines 361--363 of the section.

*Version*  
Tag 00M4, online copy in Tag 00LY, read 12 December 2026

**Reading or claim**

~~~~text
The switch on \(V\otimes_k V\) for a vector space of dimension \(n\) is said to be nondiagonalizable in characteristic two without restriction on \(n\).
~~~~

**Correction or proposal**

~~~~text
In characteristic two require \(n\ge2\) for nondiagonalizability. The switch \(S\) then moves \(e_1\otimes e_2\), but \((S-1)^2=0\), so its only eigenvalue is \(1\). In other characteristics each pair \(i<j\) gives one symmetric and one alternating eigenvector, and each diagonal tensor is fixed. The two multiplicities refer to distinct eigenvalues only in these characteristics. Say that the symmetry need not be the identity.
~~~~

**Evidence**

~~~~text
For \(k=\mathbf F_2\) and \(V=ke\), the tensor square has basis \(e\otimes e\), which the switch fixes. The operator is the identity and is diagonalizable.
~~~~

**Scope**  
Used in the resolution argument · cor:c7-diagonal-local

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · STG16
