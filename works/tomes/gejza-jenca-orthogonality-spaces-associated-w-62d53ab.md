# Gejza Jenca, Orthogonality spaces associated with posets

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

5 documented

## T5-BV-SF-0039

**Documented** · missing bound qualification in a closure equality

Corollary 4.5, p.8

*Version*  
arXiv:2206.08113v1

**Reading or claim**

~~~~text
The principal-quotient closure equality \(\{[x,y]\}^{\perp\perp}=\{[a,b]:x\le a<b\le y\}\) is printed without a bound qualification.
~~~~

**Correction or proposal**

~~~~text
The chapter proves the displayed equality for bounded posets using the explicit separating quotients at the two bounds; it does not require joins or meets in the base.
~~~~

**Evidence**

~~~~text
For \(P=\{a<b\}\sqcup\{c<d\}\), the two proper quotients \(q=[a,b],r=[c,d]\) have no orthogonality edge, so \(\{q\}^{\perp\perp}=\{q,r\}\), while the subquotients of \(q\) form \(\{q\}\).
~~~~

**Scope**  
What still holds: The finite bounded theorem and the subsequent correctly bounded applications retain their proved scope.

**Attribution**  
The displayed Jenča corrections and credited N-free correction retain the exact edition/read scope. No Lean certificate is rerun, and no unrecorded final-journal collation is claimed. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-24f6fa9c4e54bd) · BV-SF-0039

## T5-BV-SF-0080

**Documented** · minor comparator misprint; the printed inequality and example conclusion remain true

Example3.4 and Figure2, printed/physical p5; supplied author orthospaces.tex274--286; complete native page5 viewed by worker21:26:12 and root21:30:37

*Version*  
arXiv2206.08113v1,16June2022; official PDF14pages,448095bytes,SHA2562f788ad87f9269c6dba0ff493465089dce180431f242a35d3abaeb7920e54372

**Reading or claim**

~~~~text
X={b,d}, D={b}; displayed final comparison reads {b}^{perpperp}={a,c}^{perp}={b}!={b,c}, then concludes that {b,d} is not a Dacey set.
~~~~

**Correction or proposal**

~~~~text
Replace only the final comparator {b,c} by the declared closed set {b,d}; retain the correct closure equalities and non-Dacey conclusion.
~~~~

**Evidence**

~~~~text
For native path a-b-c-d, N(a)={b}, N(b)={a,c}, N(c)={b,d}, N(d)={c}. Thus X={b,d} is closed, D={b} is its basis, and cl(D)={b} != X={b,d}. All closed supports are empty,{b},{c},{a,c},{b,d},E, the depicted hexagon. For A={b}<B={b,d}, B meet N(A)=empty and A join(B meet N(A))=A != B, so the nonorthomodular/non-Dacey conclusions survive. The printed inequality {b}!={b,c} is true but has the wrong comparator for the declared X.
~~~~

**Scope**  
What still holds: The example's six-element ortholattice, nonorthomodularity and basis-spanning failure; Dacey Theorem3.3, Lemma3.5, complete support construction and Boolean Proposition2.3; all other source statements retain their separately recorded scopes.

**Attribution**  
Native PDF/image outside the run, public source version/hash retained. Existing SF0037--0040 checked for duplication and preserved. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-24f6fa9c4e54bd) · BV-SF-0080

## T5-BV-SF-0038

**Documented** · unbounded statement fails on three elements

Fact 2.1, p.3

*Version*  
arXiv:2206.08113v1; journal text not separately collated

**Reading or claim**

~~~~text
A finite nonlattice has a closed order ideal with at least two maximal elements, without a bound qualification.
~~~~

**Correction or proposal**

~~~~text
The chapter's chain-finite argument constructs the nonempty lower-bound cut of the actual common upper bounds of a specified pair lacking a join, and proves its maximal-element property at those precise hypotheses.
~~~~

**Evidence**

~~~~text
For \(P=\{a,b,c\}\) with \(a<c,b<c\) and incomparable \(a,b\), the meet of \(a,b\) does not exist. The full MacNeille closure table gives closed ideals \(\varnothing,\{a\},\{b\},P\), with respectively zero, one, one and one maximal elements.
~~~~

**Scope**  
What still holds: The finite bounded result used in the interval comparison retains its separately verified scope. No arbitrary-unbounded replacement of Fact 2.1 is asserted.

**Attribution**  
The displayed Jenča corrections and credited N-free correction retain the exact edition/read scope. No Lean certificate is rerun, and no unrecorded final-journal collation is claimed. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-24f6fa9c4e54bd) · BV-SF-0038

## T5-BV-SF-0040

**Documented** · missing finiteness of the enumerated basis

Lemma 4.6 proof, p.8

*Version*  
arXiv:2206.08113v1

**Reading or claim**

~~~~text
The proof enumerates an arbitrary orthogonal basis by finitely many intervals and derives the stated principal-ideal Dacey claim for arbitrary posets.
~~~~

**Correction or proposal**

~~~~text
The current chain-finite proof establishes finiteness of each relevant basis before listing its pieces. The arbitrary-poset version is not asserted.
~~~~

**Evidence**

~~~~text
In \(0<1<2<\cdots<b<t\), \(0<1<2<\cdots<c<t\), with incomparable \(b,c\), let \(X=\{q:q\subseteq[0,b]\}\), \(B_0=\{[n,n+1]:n\ge0\}\). The printed calculation proves \(B_0\) is a basis of the closed \(X\), but \([c,t]\in B_0^\perp\setminus X^\perp\).
~~~~

**Scope**  
What still holds: The finite bounded theorem and its finite predecessor use retain their verified scope; boundedness alone does not remove this infinite-basis counterexample.

**Attribution**  
The displayed Jenča corrections and credited N-free correction retain the exact edition/read scope. No Lean certificate is rerun, and no unrecorded final-journal collation is claimed. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-24f6fa9c4e54bd) · BV-SF-0040

## T5-BV-SF-0037

**Documented** · wrong cardinality of empty orthogonality-space logic

final paragraph after Theorem 4.12, p.11; Definitions 3.2 and logic conventions pp.3--5

*Version*  
arXiv:2206.08113v1, fourteen pages; journal version not collated

**Reading or claim**

~~~~text
For the two-element antichain \(P=\{a,b\}\), the text correctly has \(Q^+(P)=\varnothing\), but assigns two elements to its logic.
~~~~

**Correction or proposal**

~~~~text
The proper-quotient logic has one element. The full point-form logic has two elements and the explicit trace to the former is a complete ortholattice quotient with one fibre and no left inverse.
~~~~

**Evidence**

~~~~text
The only subset of \(\varnothing\) is \(\varnothing\), equal to its polar and double polar, so its orthoclosed-set lattice is \(\{\varnothing\}\). The source's axioms allow \(0=1\).
~~~~

**Scope**  
What still holds: The paragraph still supplies its nonchain Boolean example. The current support/split proofs include the empty quotient with the correct cardinality.

**Attribution**  
The displayed Jenča corrections and credited N-free correction retain the exact edition/read scope. No Lean certificate is rerun, and no unrecorded final-journal collation is claimed. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-24f6fa9c4e54bd) · BV-SF-0037
