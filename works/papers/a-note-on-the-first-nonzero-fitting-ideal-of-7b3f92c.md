# A note on the first nonzero Fitting ideal of a module

Somayeh Hadjirezaei

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 reported

## ART-E09

**Reported** · source qualification

Theorem 2.2, pp. 27–28

*Version*  
doi:10.48308/cgasa.25.1.25

**Reading or claim**

~~~~text
Source: Somayeh Hadjirezaei, *A note on the first nonzero Fitting ideal of a module*, Categories and General Algebraic Structures with Applications 25(1) (2026), 25–34, DOI10.48308/cgasa.25.1.25, Theorem2.2, pp.27–28. The complete ten-page paper was read. SHA-256: `7d3c6792666f0b69ef6593c00502794d41470d4599325b32d2fdb830bbcbc067`. This is an exact source check;
~~~~

**Evidence**

~~~~text
Let R=Z[x], f=x²+5, P=(f), S=R/P=Z[s] with s²=−5, and M=I=(2,1+s)⊂S. The ring R is a Noetherian UFD and P is prime. In the Z-basis e1=2,e2=1+s of I, multiplication by s has matrix A=[[-1,−3],[2,1]], with A²=−5I. Therefore an exact R-module presentation is R² --(xI−A)--> R² --> I -->0, where xI−A=[[x+1,3],[−2,x−1]]. Exactness follows by reducing every polynomial vector using x=A to a unique constant vector in Z². Its determinant is x²+5, so the first nonzero Fitting ideal is Fitt0(M)=P. Moreover M_P is nonzero and is killed by f; it is one-dimensional over Frac(S), the residue field of R_P. All hypotheses of the published theorem hold.

The asserted decomposition M≅R/P⊕N with N projective of constant rank would imply rank_R(N)=0, because M is R-torsion. A projective module of rank zero over a domain is zero, so it would give I≅S. But [S:I]=2, and a principal ideal of index2 would have a generator a+bs with |N(a+bs)|=a²+5b²=2, which has no integral solution. Thus I is not principal and I≇S. In fact I²=(2): all products are even, and the generators4 and (2+2s)−(−4+2s)=6 generate2.

The proof's invalid step draws a conclusion about the original presentation row after a basis change performed only over the localization R_P. Such local row operations need not descend to a global basis change. A valid general replacement is Stacks tag07Z6, Lemma15.8.10: a principal regular first nonzero Fitting ideal gives a projective quotient after the indicated torsion submodule is removed; it does not make that torsion submodule globally cyclic.
~~~~

[Source](../../SOURCES.md#src-94999b180ae371) · Finding 9 · lines 74–80 · [Original passage or record](https://doi.org/10.48308/cgasa.25.1.25)
