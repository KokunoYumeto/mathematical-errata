# Federico Scavia and Fumiaki Suzuki, On direct summands of products of Jacobians over arbitrary fields

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

6 documented

## TT-C6-SF-SCAVIASUZUKI-CRYSTALLINE-INDICES

**Documented** · two typographical cohomological-degree omissions

Lemma2.4(1) and final sentence of proof(2),printed7; full short proofpp7–8

*Version*  
arXiv2507.09821v2,22July2025; official PDF and local original

**Reading or claim**

~~~~text
Rank of H^{2i} is printed binom(2g,i); final sentence of proof(2) prints c1(L)/i! in H^{2i}.
~~~~

**Correction or proposal**

~~~~text
Replace binom(2g,i) by binom(2g,2i) for H^{2i}; restore c1(L)^i/i! in the final sentence of proof(2).
~~~~

**Evidence**

~~~~text
Both full primary p7 images actually viewed by separate exposed readers. Exterior rank gives binom(2g,2i): g=i=1 requires1 rather than2. The missing exponent in c1(L)/i! has wrong degree for i>1; statement(2) and the preceding expansion retain the correct power. a file of the run
~~~~

**Scope**  
What still holds: Exterior freeness, integrality/Frobenius weight of divided divisor classes and integral crystalline Poincare Fourier isomorphism remain at the cited foundation scope. Current divided-index and projector arguments use the corrected degrees; neither full source main theorem nor foundations were re-audited.

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-809024026f5d50) · C6-SF-SCAVIASUZUKI-CRYSTALLINE-INDICES

## TT-C6-SF-SSMULTIPLIER

**Documented** · notation collision

Proposition3.4 proof, p.12

*Version*  
Official arXiv2507.09821v2, revised22July2025; bounded primary reading13December2026

**Reading or claim**

~~~~text
The proof first chooses a nonzero denominator-clearing integer \(n\) prime to \(S\), then reuses \(n\) for the number of curves while retaining it in \(n\alpha\) and the concluding scalar \(nm\).
~~~~

**Correction or proposal**

~~~~text
Keep \(n\) for the multiplier and write \(t\) for the number of curves, with \(1\leq j\leq t\). All sums and the final scalar then have the intended meanings.
~~~~

**Evidence**

~~~~text
The number of components has no asserted relation to the selected denominator-clearing multiplier. The two integers therefore cannot be identified by the stated construction.
~~~~

**Scope**  
What still holds: The factorization and its prime-to-S conclusion are retained.

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-809024026f5d50) · C6-SF-SSMULTIPLIER

## TT-C6-SF-SSZERODIM

**Documented** · undefined boundary expression

Proposition3.4 statement, p.11

*Version*  
Official arXiv2507.09821v2, revised22July2025; bounded primary reading13December2026

**Reading or claim**

~~~~text
The statement permits \(g\geq0\) while using \(\theta^{g-1}/(g-1)!\).
~~~~

**Correction or proposal**

~~~~text
State the minimal-class hypothesis for \(g\geq1\), and handle \(g=0\) separately with multiplier \(1\).
~~~~

**Evidence**

~~~~text
At \(g=0\), the displayed negative exponent and factorial do not define the indicated cycle class. The zero abelian variety nevertheless has the required scalar factorization through \(J(\mathbf P^1)=0\).
~~~~

**Scope**  
What still holds: The positive-dimensional theorem and the trivial zero-dimensional conclusion are retained.

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-809024026f5d50) · C6-SF-SSZERODIM

## TT-C6-SF-SSCRYSTOP

**Documented** · wrong variety and base field in a degree formula

Proposition6.1 proof, p.19, crystalline degree isomorphism

*Version*  
Official arXiv2507.09821v2, revised22July2025; bounded primary reading13December2026

**Reading or claim**

~~~~text
With \(g=\dim X'\) and \(X=\operatorname{Res}_{k'/k}X'\), the crystalline degree display uses \(H^{4g}((X\times\widehat X)_{k_p}/W(k_p))\).
~~~~

**Correction or proposal**

~~~~text
Use \(H^{4g}((X'\times\widehat X')_{k'_p}/W(k'_p))^{F=p^{2g}}\simeq\mathbf Z_p\), with the corresponding perfection of \(k'\). This is the top-degree trace for the actual cycle.
~~~~

**Evidence**

~~~~text
Writing \(N=[k':k]\), the product \(X\times\widehat X\) has dimension \(2gN\). For \(N>1\) and \(g>0\), degree \(4g\) is not its top cohomological degree. The cycle under discussion belongs to \(X'\times\widehat X'\).
~~~~

**Scope**  
What still holds: The intended top-degree comparison and the proof with the corrected signed beta are retained.

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-809024026f5d50) · C6-SF-SSCRYSTOP

## TT-C6-SF-SSTOPDEGREESIGN

**Documented** · missing parity sign

Proposition6.1 proof, p.19, the choice of the zero-cycle beta

*Version*  
Official arXiv2507.09821v2, revised22July2025; bounded primary reading13December2026

**Reading or claim**

~~~~text
The proof identifies the class of \(\beta=[0]\) with \(B=c_1(\mathscr P_{X'})^{2g}/(2g)!\), asserting that both degrees are one.
~~~~

**Correction or proposal**

~~~~text
Take \(\beta=(-1)^g[0]\). Its integral class is exactly \(B\); every product factor \(\beta^\tau\) in the subsequent descended cycle then has the correct sign.
~~~~

**Evidence**

~~~~text
For \(g=1\), on \(E\times E\) the normalized Poincare class is, up to dual identification, \(\Delta-F_1-F_2\). Its square has degree \(-2\), so \(\deg B=-1\). In general, ordering the \(2g\) pairs in the exterior expansion gives \(\deg B=(-1)^g\).
~~~~

**Scope**  
What still holds: The Weil-restriction argument and its concluding factorization are retained after this signed-cycle correction; effectivity is not required.

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-809024026f5d50) · C6-SF-SSTOPDEGREESIGN

## TT-C6-SF-SSCRYSAMBIENT

**Documented** · wrong ambient variety

Theorem5.2(3), p.15; compare Theorem1.2(2), p.3

*Version*  
Official arXiv2507.09821v2, revised22July2025; bounded primary reading13December2026

**Reading or claim**

~~~~text
The crystalline clause places \(\operatorname{ch}(\mathscr P)\) in cohomology of \(X_{k_p}\), while its etale clause uses \((X\times\widehat X)_{\overline k}\).
~~~~

**Correction or proposal**

~~~~text
Replace the crystalline ambient variety in Theorem5.2(3) by \((X\times\widehat X)_{k_p}\), retaining the Witt ring and Frobenius eigenspaces.
~~~~

**Evidence**

~~~~text
The normalized Poincare line bundle is a line bundle on \(X\times\widehat X\). Its Chern character is therefore a class on that product. Theorem1.2(2) already prints the product in both realizations.
~~~~

**Scope**  
What still holds: The equivalence is used here with the correctly typed product; its mathematical criterion is retained.

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-809024026f5d50) · C6-SF-SSCRYSAMBIENT
