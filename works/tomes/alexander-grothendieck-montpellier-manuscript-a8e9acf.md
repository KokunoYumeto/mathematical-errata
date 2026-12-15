# Alexander Grothendieck, Montpellier manuscript cote 94

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## T4-IV-SF-C94-HOM-COEFFICIENT-BOUNDARY

**Documented** · incorrect coefficient and omitted boundary obstruction

Physical10, folio9, displayed complex and criterion; coherent context physical9

*Version*  
Montpellier archival PDF; exact SHA-256 below

**Reading or claim**

~~~~text
\(L_0^\vee\otimes P\to L_1^\vee\otimes P\), in the computation of \(\operatorname{Hom}(P,\Omega)\); and \(\operatorname{Tor}_1^A(M,H^1(K))=\operatorname{Tor}_1^A(M,Z^1(K))=0\).
~~~~

**Correction or proposal**

~~~~text
Use \(L_i^\vee\otimes\Omega\), with the inverse evaluation maps. Replace the sufficient \(Z^1\) vanishing by the \(B^1=\operatorname{im}d\) vanishing; the full arbitrary-module criterion is the printed two-cokernel sequence. Coefficient maps act by postcomposition.
~~~~

**Evidence**

~~~~text
The exact comparison sequence has kernel \(\operatorname{coker}(\operatorname{Tor}_1(M,K^0)\to\operatorname{Tor}_1(M,B))\) and cokernel \(\operatorname{coker}(\operatorname{Tor}_1(M,K^1)\to\operatorname{Tor}_1(M,H))\). Over \(A=k[x,y]/(xy)\), with \(P=A/(y),\Omega=A,M=A/(x)\), the written vanishings hold while \(\theta:k\to0\). The periodic resolution and all obstruction groups are computed.
~~~~

**Scope**

~~~~text
What still holds: The coherent regular-quotient Hom conclusion survives by gf:cor-hom-regular-sequence. The prior assertion that \(Z^1=K^1\) is free requires the coefficient module to be free; the source only assumes it coherent, and the exact isomorphism is \(K^1\simeq\Omega^{\oplus\operatorname{rank}L_1}\).
~~~~

**Attribution**  
Full printed proof and fixed statement-only independent derivation, followed by author comparison. Check events recorded: independent re-proof; targeted proof check; refuted, with the refined statement's id. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C94-HOM-COEFFICIENT-BOUNDARY

## T4-IV-SF-C94-GENERIC-TOR-COEFFICIENT

**Documented** · inconsistent quantified coefficient letter

Physical20, folio19, Lemma16; finite-type context physical18–19 and Lemma6 physical9

*Version*  
Montpellier archival PDF; exact SHA-256 below

**Reading or claim**

~~~~text
The lemma binds a coherent module \(R\) on \(X\) but displays \(\operatorname{Tor}_i^A(F,A_{\mathfrak p}/fA_{\mathfrak p})=0\).
~~~~

**Correction or proposal**

~~~~text
Use the bound \(R\), or consistently rename that binder as \(F\). A specified isomorphism \(u:\mathcal R\to\mathcal F\) gives inverse maps \(1\otimes u,1\otimes u^{-1}\) on the Koszul complexes. The exact balanced localization maps compare the \(A\) and \(A_{\mathfrak p}\) Tor presentations.
~~~~

**Evidence**

~~~~text
The printed nilradical/generic-freeness argument gives one dense open for the actual bound coefficient, all regular sequences and every positive Tor degree. The strict quotient maps and the graded Koszul chain isomorphisms are explicit, including a nonreduced base.
~~~~

**Scope**  
What still holds: The generic Tor result and coherent Hom corollary stand at the printed finite-type Noetherian scope. A specified finite family has a common dense open; an unspecified second module is not assigned the open for the first.

**Attribution**  
Full printed proof and fixed statement-only independent derivation, followed by author comparison. Check events recorded: independent re-proof; targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C94-GENERIC-TOR-COEFFICIENT
