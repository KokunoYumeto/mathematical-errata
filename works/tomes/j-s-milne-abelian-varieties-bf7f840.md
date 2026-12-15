# J. S. Milne, Abelian Varieties

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

7 documented

## T1-C4-MILNE-AV-10-12-UNIFORM-DEGREE

**Documented** · Missing uniform-degree hypothesis in auxiliary lemma

Lemma10.12 and proof, printed47/PDF53; repaired application Proposition10.13 printed48

*Version*  
Version 2.0, title-page date March 16, 2008; PDF SHA f5ca4e63e5092a4b102daad1470e4cbed5fe8f82115e3a28c8881e3f67f6aaef

**Reading or claim**

~~~~text
For an infinite field \(K\), any function \(f:V\to K\) whose restriction to every affine line is polynomial is a polynomial function.
~~~~

**Correction or proposal**

~~~~text
Assume a common degree bound \(D\) for all affine-line restrictions. Multivariate interpolation then proves polynomiality of total degree at most \(D\). In Proposition10.13 the intersection calculation already supplies \(D=2g\).
~~~~

**Evidence**

~~~~text
The claimed common degree in the proof is not supplied by the hypotheses; a pointwise-finite sum over enumerated rational affine-line equations gives a counterexample on \(\mathbb Q^2\). Full rational counterexample printed in appendix.
~~~~

**Scope**  
What still holds: The auxiliary lemma as stated is false; the degree-polynomial application used for566 has the missing bound and survives.

**Attribution**  
Exact2008 author PDF and actual page47 image; no whole-source or novelty claim. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d1a3eb302a2295) · C4-MILNE-AV-10-12-UNIFORM-DEGREE

## T5-BV-SF-0101

**Documented** · The entire unqualified abelian-surface assertion is refuted, including the underlying-variety-isomorphism reading.

Printed p.2, footnote 1, complete quantified sentence about all abelian varieties of dimension two; zero-based PDF7. Complete opening context on1--3 and Jacobian complete-nonsingular-curve convention III.6 on104. Theta input III.6.6 and6.7--6.9, printed105--108.

*Version*  
Version 2.0, title 16 March 2008; revision log 17 March 2008 retained separately; official AV.pdf 1291594 bytes SHA256 f5ca4e63e5092a4b102daad1470e4cbed5fe8f82115e3a28c8881e3f67f6aaef

**Reading or claim**

~~~~text
For every abelian variety A of dimension 2, A is the Jacobian variety of a curve of genus 2. The sentence includes no chosen polarization, simplicity or isogeny qualification. The introductory algebraically closed ground-field convention permits C; the later characteristic exclusion concerns the explicit-equation construction.
~~~~

**Correction or proposal**

~~~~text
The full counterexample is printed at ex:av-surface-not-jacobian, with all maps in its proof. For every smooth complete genus-two C, Theta=W1 is the proper irreducible Abel-map image, and its line bundle is ample principal with theta inverse minus Abel pullback. Every proposed variety isomorphism f:A->J gives v=t_-f(0) f and w=f^-1 t_f(0), whose based analytic lifts give inverse matrices and hence inverse group maps. The actual f-pullback has lambda=v^vee lambda_Theta v, inverse w(-a_P^vee)w^vee, and irreducible support. Its contradiction with the full principal-bundle classification refutes the source sentence. The normalized-v pullback route and the exact Picard-zero twist relating the two routes are retained. No added-hypothesis replacement theorem is asserted.
~~~~

**Evidence**

~~~~text
Take E1=C/(Z+iZ), E2=C/(Z+zeta Z), zeta=(-1+i sqrt(3))/2, and A=E1 times E2 with their Weierstrass algebraic structures. Based analytic lifts of homomorphisms are scalar maps. A nonzero mixed scalar would force i in Q(zeta), or zeta in Q(i), contradicted by exact rational real/imaginary coefficient comparisons. Both mixed Hom groups are zero. Product-Picard maps Phi(N1,N2)=p1^*N1 tensor p2^*N2 and Psi(N)=(j1^*N,j2^*N) have both inverse identities. Every line bundle on A factors by its axis restrictions; every ample principal one has restriction degrees1,1 and exactly one section up to scalar, with divisor {q1} times E2 plus E1 times {q2}.
~~~~

**Scope**  
What still holds: The footnote curve-equation and explicit-equation-count clauses receive no verdict. Flynn1990 author pages1--3 begin with a given genus-two curve; only that bounded construction scope and publisher metadata were read. Cassels--Flynn1996 metadata only was read. Neither cited work is accused of the target sentence. The actual theta theorem and its duality maps remain named checked primary inputs; no use is made of the refuted unqualified I.8.9.

**Attribution**  
GPT-6 Astra (OpenAI), ChatGPT Pro mode; the run; the run. Both are post-disclosure verification, not independent discovery. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-24f6fa9c4e54bd) · BV-SF-0101

## T5-BV-SF-0097

**Documented** · The final object of the displayed factorization has the wrong label for the stated composite.

Printed p.36, Remark8.6, full isogeny diagram and degree formula; zero-based PDF41. Scheme-theoretic kernel/isogeny context on printed32 and multiplication Theorem7.2 on33.

*Version*  
Version 2.0, title 16 March 2008; revision log 17 March 2008 retained separately; official AV.pdf 1291594 bytes SHA256 f5ca4e63e5092a4b102daad1470e4cbed5fe8f82115e3a28c8881e3f67f6aaef

**Reading or claim**

~~~~text
For alpha:A->B with ker(alpha) subset A[n], the display is A --alpha--> B --beta--> C with beta alpha=n and deg(alpha)deg(beta)=n^(2g). The preceding n_A has domain and target A.
~~~~

**Correction or proposal**

~~~~text
Replace the final target C by A. The full proof shows beta is a homomorphism, alpha beta=[n]_B by fpqc cancellation, surjectivity of beta and ker(beta) subset B[n], hence beta is an isogeny. Multiplicativity and Theorem7.2 retain deg(alpha)deg(beta)=n^(2dim A). The rational inverse is beta/n with both composites identity. alpha=1, alpha=[n], n=1 and nonreduced kernels are retained.
~~~~

**Evidence**

~~~~text
The inverse scheme maps (a,h)->(a,a+h) and (a,a-prime)->(a,a-prime-a) identify A x ker(alpha) with A x_B A. The two pullbacks of [n]_A agree because [n] kills the whole kernel scheme. Fpqc descent therefore gives beta:B->A with beta alpha=[n]_A.
~~~~

**Scope**  
What still holds: The isogeny factorization and numerical degree conclusion survive the local target repair. No identification of an unspecified C with A is presumed.

**Attribution**  
GPT-6 Astra (OpenAI), ChatGPT Pro mode; the run; the run. Writer subsequently read all290 lines. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-24f6fa9c4e54bd) · BV-SF-0097

## T5-BV-SF-0098

**Documented** · The classifying arrow has the wrong target for its displayed pullback.

Printed p.37, universal-property paragraph immediately before Remark8.7, with the Poincare bundle and hypotheses on p.36; zero-based PDF42. Remark8.7(c) on the same page has Hom(T,A^vee).

*Version*  
Version 2.0, title 16 March 2008; revision log 17 March 2008 retained separately; official AV.pdf 1291594 bytes SHA256 f5ca4e63e5092a4b102daad1470e4cbed5fe8f82115e3a28c8881e3f67f6aaef

**Reading or claim**

~~~~text
For P on A x A^vee and a family L on A x T satisfying all stated Picard-zero fiber and zero-section conditions, the classifying arrow is printed alpha:T->A with (1 x alpha)^*P isomorphic to L.
~~~~

**Correction or proposal**

~~~~text
Use alpha:T->A^vee. Theta_T maps f to [(id_A x f)^*P]; its inverse is the representing-property classifying map. Pullback composition proves naturality. For two representing pairs, the actual classifying morphisms f and g satisfy both fg=id and gf=id by uniqueness. Geometric fibers are taken over their actual field K in Pic^0(A_K).
~~~~

**Evidence**

~~~~text
The specified pullback requires id_A x alpha:A x T->A x A^vee, so alpha has target A^vee. No morphism A->A^vee or chosen polarization appears in the supplied data. The adjacent Remark8.7(c) already prints the Hom(T,A^vee) formulation.
~~~~

**Scope**  
What still holds: All family hypotheses and Remark8.7(c) are retained. The correction concerns the definition arrow and its natural maps; it makes no new existence claim for every dual abelian variety or unchosen identification A=A^vee.

**Attribution**  
GPT-6 Astra (OpenAI), ChatGPT Pro mode; the run; the run. Writer subsequently read all290 lines. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-24f6fa9c4e54bd) · BV-SF-0098

## T5-BV-SF-0099

**Documented** · The coefficient ring needed for the quotient map is repeated incorrectly; finiteness of R over itself remains a true tautology.

Printed p.38, Remark8.11(b), affine quotient setup S=R^G followed by the finite-algebra sentence; zero-based PDF43. Complete Proposition8.10 and surrounding remark read at their printed scope.

*Version*  
Version 2.0, title 16 March 2008; revision log 17 March 2008 retained separately; official AV.pdf 1291594 bytes SHA256 f5ca4e63e5092a4b102daad1470e4cbed5fe8f82115e3a28c8881e3f67f6aaef

**Reading or claim**

~~~~text
After defining W=Specm(S), S=R^G, the text asks that R be a finite R-algebra.
~~~~

**Correction or proposal**

~~~~text
Use that R is finite as an S=R^G-module. The proof gives the spanning map, finite-type coefficient ring S_0, finite generation of S, actual contraction quotient map, and inverse affine-target factorization operations. In the positive C[x] sign-action model, S=C[x^2]; even/odd coefficient extraction inverts (a,b)->a+xb. The explicit coordinate isomorphism C[u]->S, u->x^2, types the alternative evaluation formula a(x^2)+xb(x^2). The trivial-group case is included and the general orbit proof divides by no group order.
~~~~

**Evidence**

~~~~text
The actual structure map is S->R. Each r satisfies the monic invariant orbit polynomial product_(g in G)(T-g(r)). For finite algebra generators r_i, the bounded monomials with exponents less than |G| give an explicit surjection from a finite free S-module onto R. The inclusion k->k[x] shows why self-finiteness alone implies no arbitrary-subring finiteness, by unbounded polynomial degree.
~~~~

**Scope**  
What still holds: The required finite-map step of the affine quotient construction is supplied. The source self-module assertion is not refuted as a false ring-theoretic statement. Other global gluing and etaleness clauses of Proposition8.10 are not newly audited by this local correction.

**Attribution**  
GPT-6 Astra (OpenAI), ChatGPT Pro mode; the run; the run. Writer subsequently read all290 lines. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-24f6fa9c4e54bd) · BV-SF-0099

## T5-BV-SF-0094

**Documented** · The displayed Hom-product target omits the multiplicity coordinates of the stated decompositions.

Printed p.50, first display continuing the proof of Theorem10.15, after isogenies product A\_i^(r\_i) -&gt; A and B -&gt; product B\_j^(s\_j); zero-based PDF55. Full statement and preceding proof on native49 also viewed.

*Version*  
Version2.0, title16March2008; revision log17March2008 retained separately; official AV.pdf1291594bytes SHA256f5ca4e63e5092a4b102daad1470e4cbed5fe8f82115e3a28c8881e3f67f6aaef

**Reading or claim**

~~~~text
Hom(A,B) -> product_(i,j) Hom(A_i,B_j) is asserted injective after choosing decompositions with multiplicities r_i and s_j.
~~~~

**Correction or proposal**

~~~~text
Use product_(i,j) Mat_(s_j x r_i)(Hom(A_i,B_j)). Phi(h)_(jβ,iα)=rho_(jβ) h iota_(iα), with inverse Psi(m)=sum j_(jβ) m_(jβ,iα) pi_(iα). Correct injection Theta(f)=Phi(vfu). Both connected-image and torsion-free/quasi-inverse arguments prove injectivity, over the stated base field. Chosen quasi-inverses give Theta_Q^-1(m)=(MN)^-1 vprime Psi(m) uprime; both rational inverse composites are identity. On the integral image it is the integral inverse, with image characterized by this expression belonging to Hom(A,B). All multiplicities, zero Hom factors and the positive r_i=s_j=1 case are retained.
~~~~

**Evidence**

~~~~text
For A=B=E^2 with one simple type E and r_1=s_1=2, inclusions/projections give inverse additive maps End(E^2) <-> Mat_2(End(E)). The period-lattice argument makes End(E) free finite rank t>0, so source and printed target ranks are4t andt. Flat tensoring with Q excludes every additive injection with those ranks. No assumption End(E)=Z is needed.
~~~~

**Scope**  
What still holds: Theorem10.15 and its preceding simple-factor finite-generation proof survive. The repair supplies the missing matrix multiplicities in the arbitrary-product reduction; no whole-volume review or new general theorem beyond this bounded correction is asserted.

**Attribution**  
GPT-6 Astra (OpenAI), ChatGPT Pro mode; the run; the run. Both then read the other complete derivation. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-24f6fa9c4e54bd) · BV-SF-0094

## T5-BV-SF-0100

**Documented** · The entire four-way equivalence is false at its printed scope.

Printed pp.37-38, complete divisorial-correspondence definition and entire Theorem8.9, including all clauses(a)-(d) and the reference-only printed proof; zero-based PDF42-43. No dimension-equality hypothesis occurs there.

*Version*  
Version 2.0, title 16 March 2008; revision log 17 March 2008 retained separately; official AV.pdf 1291594 bytes SHA256 f5ca4e63e5092a4b102daad1470e4cbed5fe8f82115e3a28c8881e3f67f6aaef

**Reading or claim**

~~~~text
For L on A x B trivial on both zero axes, (a)(B,L) is dual to A, (b)trivial A-fiber implies b=0, (c)trivial B-fiber implies a=0, and (d)(A,s^*L) is dual to B are asserted equivalent.
~~~~

**Correction or proposal**

~~~~text
Retain the complete original statement and record its full refutation: (a)fails because p2^*M_t has no parameter in the fiber family; axis restrictions prove this. (d)fails because (o,o) and(o,t) are distinct parameters for the same trivial bundle, also with the compatible zero-fiber trivializations. The full pattern is(F,T,F,F); the switch and its explicit inverse give(F,F,T,F). The proof includes smoothness/genus, every zero and nonzero fiber, Riemann-Roch point-class inverse, exact identity-on-class maps between degree-zero and translation-invariant Picard groups via t_a^*D-D corresponding to -deg(D)a, both product-dual inverse derivations, and point/Picard coordinate maps. No additional-hypothesis replacement equivalence is proposed.
~~~~

**Evidence**

~~~~text
Over C take E:Y^2 Z=X^3-X Z^2, o=(0:1:0), t=(0:0:1), A=E^2, B=E and P_E=O(Delta-E x {o}-{o} x E). Pull back by ((a1,a2),b)->(a1,b). Fibers are p1^*M_b and M_a1, M_b=O_E((b)-(o)), with both zero axes trivial. Exact product-dual inverse maps put the two classifying maps in coordinates j1:b->(b,o) and p1:(a1,a2)->a1; p1 j1=id_E and j1 p1(a1,a2)=(a1,o). Thus(b)holds and(c)fails along {o} x E.
~~~~

**Scope**  
What still holds: The divisorial-correspondence zero-axis definition and the elliptic point-class identities used in the witness are retained and explicitly verified. The one-factor family gives positive point-kernel tests. Only Milne Theorem8.9 as displayed is assessed; no conclusion is attributed to the unviewed Mumford p81 reference, general biduality theorem, or later p2 footnote.

**Attribution**  
GPT-6 Astra (OpenAI), ChatGPT Pro mode; the run; the run. Writer subsequently read all290 lines. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-24f6fa9c4e54bd) · BV-SF-0100
