# Éléments de géométrie algébrique I

Alexander Grothendieck and Jean Dieudonné

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

16 documented · 2 historical

## EGA1-ERR-0001

**Documented** · author\_error\_topological\_space\_referent

0.3.2.2 · p. 27

*Version*  
NUMDAM, French original

**Reading or claim**

~~~~text
X
~~~~

**Correction or proposal**

~~~~text
U · une base de la topologie de U
~~~~

**Evidence**

~~~~text
Every member of B' is contained in some U_alpha subset U, and the U_alpha cover U. Hence the union of B' is U, so B' is a basis of the topology of the open subspace U, not of X in general. · The paragraph can be read as tacitly replacing the ambient space X by U, but it does not state that replacement.
~~~~

[Source](../../SOURCES.md#src-df5b50180672fd) · EGA1-CANON-ERR-0001

## EGA1-ERR-0002

**Historical** · published\_erratum\_sheaf\_component\_variables

0.4.1.1 · p. 36

*Version*  
NUMDAM, French original

**Reading or claim**

~~~~text
theta:G->F
~~~~

**Correction or proposal**

~~~~text
theta:B->A
~~~~

**Evidence**

~~~~text
For a morphism (X,A)->(Y,B), the sheaf component has source B and target A in the stated convention; G and F are not introduced here. The publisher explicitly orders this replacement.
~~~~

[Source](../../SOURCES.md#src-df5b50180672fd) · EGA1-CANON-ERR-0002

## EGA1-ERR-0003

**Documented** · author\_error\_local\_variable\_name

0.4.4.8 · p. 44

*Version*  
NUMDAM, French original

**Reading or claim**

~~~~text
u'
~~~~

**Correction or proposal**

~~~~text
v' · introduce v'
~~~~

**Evidence**

~~~~text
The next sentence defines v''=v o v', and both following arrows are labelled v'; no v' is otherwise introduced and u' is never reused.
~~~~

[Source](../../SOURCES.md#src-df5b50180672fd) · EGA1-CANON-ERR-0003

## EGA1-ERR-0014

**Documented** · author\_error\_filtration\_quotient\_index

0.7.2.9 · p. 65

*Version*  
NUMDAM, French original

**Reading or claim**

~~~~text
M^{(0)}
~~~~

**Correction or proposal**

~~~~text
M^{(1)} · replace M^{(0)} by M^{(1)}
~~~~

**Evidence**

~~~~text
M^{(0)}=M by definition, so the printed classes vanish; the degree-zero associated-graded piece is M^{(0)}/M^{(1)}.
~~~~

[Source](../../SOURCES.md#src-df5b50180672fd) · EGA1-CANON-ERR-0014

## EGA1-ERR-0015

**Documented** · author\_error\_inverse\_limit\_index

0.7.3.1 · p. 66

*Version*  
NUMDAM, French original

**Reading or claim**

~~~~text
varprojlim_u
~~~~

**Correction or proposal**

~~~~text
varprojlim_n · replace u by n
~~~~

**Evidence**

~~~~text
The system consists of M/J^nM and is indexed by n; u is introduced only afterward as M'->M.
~~~~

[Source](../../SOURCES.md#src-df5b50180672fd) · EGA1-CANON-ERR-0015

## EGA1-ERR-0016

**Documented** · author\_error\_unmatched\_display\_delimiter

0.7.5.2 · p. 70

*Version*  
NUMDAM, French original

**Reading or claim**

~~~~text
unmatched opening square delimiter
~~~~

**Correction or proposal**

~~~~text
no delimiter · delete only the lone opening delimiter
~~~~

**Evidence**

~~~~text
The bracket has no closing mate and groups no mathematical subexpression.
~~~~

[Source](../../SOURCES.md#src-df5b50180672fd) · EGA1-CANON-ERR-0016

## EGA1-ERR-0026

**Documented** · author\_error

I.2.5.5 · p. 104

*Version*  
NUMDAM, French original

**Reading or claim**

~~~~text
S-morphisme
~~~~

**Correction or proposal**

~~~~text
S-préschéma · Si X est un S-préschéma
~~~~

**Evidence**

~~~~text
X is the object equipped with the structural morphism X→S; I.2.5.1 distinguishes an S-prescheme from an S-morphism, and the ensuing definition of an S-section requires X to be an S-prescheme.
~~~~

[Source](../../SOURCES.md#src-df5b50180672fd) · EGA1-CANON-ERR-0026

## EGA1-ERR-0028

**Documented** · author\_error\_local\_codomain\_typo

I.3.3.12 · p. 111

*Version*  
NUMDAM, French original

**Reading or claim**

~~~~text
Y_(S')
~~~~

**Correction or proposal**

~~~~text
X'_(S') · f_(S'):X_(S')->X'_(S')
~~~~

**Evidence**

~~~~text
The same paragraph assumes f:X->X' and g:Y->Y'. By I.3.3.7, base change preserves the domain and codomain of f, so f_(S') has codomain X'_(S'); Y_(S') is instead the source-side object associated with g.
~~~~

[Source](../../SOURCES.md#src-df5b50180672fd) · EGA1-CANON-ERR-0028

## EGA1-ERR-0029

**Documented** · author\_error\_local\_arrow\_direction

I.3.3.15 · p. 111

*Version*  
NUMDAM, French original

**Reading or claim**

~~~~text
Z[T]->X
~~~~

**Correction or proposal**

~~~~text
X->Z[T] · morphismes X->Z[T]
~~~~

**Evidence**

~~~~text
Applying I.3.3.14 with S'=X identifies X-sections after base change with morphisms from X to Z[T]. Contravariantly, the following affine-local calculation uses A_alpha[T]->A_alpha, which confirms the scheme arrow X->Z[T].
~~~~

[Source](../../SOURCES.md#src-df5b50180672fd) · EGA1-CANON-ERR-0029

## EGA1-ERR-0027

**Documented** · author\_error\_local\_variable\_referent

I.3.3.8 · p. 109

*Version*  
NUMDAM, French original

**Reading or claim**

~~~~text
(f, psi)
~~~~

**Correction or proposal**

~~~~text
(g, psi) · définition du produit appliquée aux S-morphismes g et psi:T→S'
~~~~

**Evidence**

~~~~text
The paragraph first gives the S-morphism g:T→X and then defines f:T→X_(S') as the unique map satisfying g=p∘f. The product universal property constructs f from the given pair (g,psi); using f in that defining pair is circular and has the wrong codomain for the first product projection.
~~~~

[Source](../../SOURCES.md#src-df5b50180672fd) · EGA1-CANON-ERR-0027

## EGA1-ERR-0030

**Documented** · author\_error\_tensor\_product\_injectivity

I.3.4.9 · p. 114

*Version*  
NUMDAM, French original

**Reading or claim**

~~~~text
monomorphisme
~~~~

**Correction or proposal**

~~~~text
homomorphisme · un k(s)-homomorphisme produit tensoriel
~~~~

**Evidence**

~~~~text
The universal property of the tensor product yields a homomorphism, not an injection. For k=Q and L=Q(sqrt(2)), the multiplication map L tensor_Q L -> L induced by the two identity embeddings kills sqrt(2) tensor 1 - 1 tensor sqrt(2), which is nonzero (apply the nontrivial Q-automorphism to the first factor). The following morphism of spectra needs only a homomorphism.
~~~~

[Source](../../SOURCES.md#src-df5b50180672fd) · EGA1-CANON-ERR-0030

## EGA1-ERR-0031

**Documented** · author\_error\_missing\_prime\_and\_french\_fidelity\_repair

I.3.7.2 · p. 119

*Version*  
NUMDAM, French original

**Reading or claim**

~~~~text
qui majore X
~~~~

**Correction or proposal**

~~~~text
qui majore X' · qui majore X'
~~~~

**Evidence**

~~~~text
The schematic closure X=overline{X'} is the smallest closed subprescheme containing X'; saying that X contains X is tautological, and the following clause identifies X' as the prescheme induced on an open of X.
~~~~

[Source](../../SOURCES.md#src-df5b50180672fd) · EGA1-CANON-ERR-0031

## EGA1-ERR-0032

**Documented** · author\_error\_named\_sheaf\_map\_direction

I.4.2.2(a) · p. 122

*Version*  
NUMDAM, French original

**Reading or claim**

~~~~text
theta-sharp: O_Y -> psi^*(O_X)
~~~~

**Correction or proposal**

~~~~text
theta-sharp: psi^*(O_X) -> O_Y · swap the two sheaves
~~~~

**Evidence**

~~~~text
For f=(psi,theta), theta-sharp is the adjoint structural-sheaf map psi^*(O_X)->O_Y; Proposition 4.2.2(a), its stalk maps, the p.123 square, and I.4.1.9 all use this direction. The inverse exists when theta-sharp is an isomorphism but is not the named theta-sharp.
~~~~

[Source](../../SOURCES.md#src-df5b50180672fd) · EGA1-CANON-ERR-0017

## EGA1-ERR-0033

**Documented** · author\_error\_wrong\_morphism\_component\_name

I.4.2.3 · p. 123

*Version*  
NUMDAM, French original

**Reading or claim**

~~~~text
Gamma(psi)
~~~~

**Correction or proposal**

~~~~text
Gamma(theta) · replace the single Greek component psi by theta
~~~~

**Evidence**

~~~~text
At this locus f=(psi,theta), psi is only the underlying continuous map and theta:O_X->f_*O_Y is the sheaf homomorphism constructed immediately above. The displayed global-section ring map is induced by theta; psi alone does not induce that map in the displayed direction.
~~~~

[Source](../../SOURCES.md#src-df5b50180672fd) · EGA1-CANON-ERR-0018

## EGA1-ERR-0034

**Documented** · author\_notational\_imprecision\_literal\_kernel\_error

I.4.3.1 · p. 125

*Version*  
NUMDAM, French original

**Reading or claim**

~~~~text
u(b) and v(c) are direct-image subsets under the displayed ring homomorphisms
~~~~

**Correction or proposal**

~~~~text
Im(b tensor_A C -> B tensor_A C) + Im(B tensor_A c -> B tensor_A C), equivalently the sum of the ideals generated by u(b) and v(c) · state the two image ideals or explicitly say the ideals generated by u(b) and v(c)
~~~~

**Evidence**

~~~~text
For A=k, B=k[t], C=k[s], b=(t), c=0, the kernel of k[t,s]->k[s] is the ideal (t) and contains ts, whereas the direct-image subset u(b) does not contain ts and v(c)=0. The explicit image-ideal formula is the standard tensor-cokernel kernel and is also used in Chapter 0 at lines 5840-5842.
~~~~

[Source](../../SOURCES.md#src-df5b50180672fd) · EGA1-CANON-ERR-0019

## EGA1-ERR-0035

**Historical** · published\_erratum\_algebra\_direction\_reversal

I.4.4.5 · p. 126

*Version*  
NUMDAM, French original

**Reading or claim**

~~~~text
B is an A-algebra
~~~~

**Correction or proposal**

~~~~text
A is a B-algebra · if A is a B-algebra and K an ideal of B
~~~~

**Evidence**

~~~~text
The displayed A tensor_B (B/K) and the extended ideal KA require a structural map B->A. The printed A->B direction does not define these constructions in general.
~~~~

[Source](../../SOURCES.md#src-df5b50180672fd) · EGA1-CANON-ERR-0020

## EGA1-ERR-0036

**Documented** · author\_internal\_cross\_reference\_error

I.4.5.5(i) · p. 127

*Version*  
NUMDAM, French original

**Reading or claim**

~~~~text
I.4.2.4 is the open-cover locality criterion for immersions. The immediately following Proposition I.4.2.5 states that composites of immersions, open immersions, and closed immersions are again of the same kind, which is exactly the transitivity invoked here.
~~~~

**Correction or proposal**

~~~~text
replace reference 4.2.4 by 4.2.5 · replace reference 4.2.4 by 4.2.5
~~~~

**Evidence**

~~~~text
I.4.2.4 is the open-cover locality criterion for immersions. The immediately following Proposition I.4.2.5 states that composites of immersions, open immersions, and closed immersions are again of the same kind, which is exactly the transitivity invoked here.
~~~~

[Source](../../SOURCES.md#src-df5b50180672fd) · EGA1-CANON-ERR-0021

## EGA1-ERR-0037

**Documented** · author\_omitted\_point\_quantification\_and\_image\_definition

I.4.5.5(ii) · p. 127

*Version*  
NUMDAM, French original

**Reading or claim**

~~~~text
To prove locality of the product map, the argument must start with an arbitrary point z of X times_S Y and its image z-prime under f times_S g. Only then are p(z), q(z), p-prime(z-prime), q-prime(z-prime) defined and the final product opens neighborhoods of the required source point and image.
~~~~

**Correction or proposal**

~~~~text
the intended variables and relation are locally inferable from the projection notation and final neighborhood statement, but the printed proof is formally incomplete · prepend: let z be in X times_S Y and set z-prime=(f times_S g)(z)
~~~~

**Evidence**

~~~~text
To prove locality of the product map, the argument must start with an arbitrary point z of X times_S Y and its image z-prime under f times_S g. Only then are p(z), q(z), p-prime(z-prime), q-prime(z-prime) defined and the final product opens neighborhoods of the required source point and image.
~~~~

[Source](../../SOURCES.md#src-df5b50180672fd) · EGA1-CANON-ERR-0022
