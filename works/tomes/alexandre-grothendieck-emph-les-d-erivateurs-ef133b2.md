# Alexandre Grothendieck, \\emph{Les D\\'erivateurs}, Chapter VIII; Montpellier II and Paris VII electronic edition, transcribed by M.~K\\"unzer and edited by M.~K\\"unzer, J.~Malgoire and G.~Maltsiniotis. \\url{https://webusers.imj-prg.fr/~georges.maltsiniotis/groth/Derivateurs.html}.

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

8 documented

## T6-C3-SF-VIII-004

**Documented** · Conditional false reading with an explicit finite counterexample. The word cartesian is ambiguous between the underlying strict square and the square equipped with its defining cell; no unconditional refutation is claimed.

Base-change theorem on manuscript p.~7, PDF leaf~440, archive sheet~439; edition printed p.~6, PDF leaf~8, theorem following the square \\((\*)\\). The manuscript deletes the identity requirement and retains an isomorphism.

*Version*  
Edition of 2 February 2002, 10 PDF leaves, receipt VIII-ED; manuscript photographs in Montpellier 157-2, receipt VIII-MS. Manuscript pp.~1--9 occupy PDF leaves~434--442; the archive footer is one less than the PDF leaf. The electronic text has printed pp.~1--8.

**Reading or claim**

~~~~text
Read literally as an underlying strict pullback plus an independently chosen invertible \(\gamma:pf'\Rightarrow fq\), the assertion is that \(f'_!q^*G\to p^*f_!G\) is an equivalence if \(f\) is \(1\)-smooth or \(p\) is \(1\)-proper.
~~~~

**Correction or proposal**

~~~~text
Use the identity cell for the strict pullback, or require the specified invertible cell to exhibit the square as a pseudopullback. These are precisely the versions established in the candidate.
~~~~

**Evidence**

~~~~text
Take \(T=\mathbf BC_2\), \(p:e\to T\), and the regular action cover \(S\to T\). The strict fibre is a discrete pair. With \(G=e_S\), target-comma components are indexed by \(v-a\in C_2\). The independent cell \(\gamma_v=v\) maps both source points to component zero. The fresh verifier calculates all four cells and the comma Hom sets.
~~~~

**Scope**  
What still holds: The corrected canonical base-change theorem remains valid. This example does not refute a pseudopullback together with its defining cell, since the collapsing cell does not exhibit that pseudopullback.

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-a1281ed5952076) · C3-SF-VIII-004

## T6-C3-SF-VIII-002

**Documented** · Verified pullback misprint, explicitly corrected by the editors on the same page. This is a known correction.

Counit pullback diagram on manuscript p.~5, PDF leaf~438, archive sheet~437; edition printed p.~4, PDF leaf~6, diagram and immediately following bracketed correction.

*Version*  
Edition of 2 February 2002, 10 PDF leaves, receipt VIII-ED; manuscript photographs in Montpellier 157-2, receipt VIII-MS. Manuscript pp.~1--9 occupy PDF leaves~434--442; the archive footer is one less than the PDF leaf. The electronic text has printed pp.~1--8.

**Reading or claim**

~~~~text
The diagram writes \(f^*H=H\times_S T\).
~~~~

**Correction or proposal**

~~~~text
Use \(f^*H=H\times_T S\), retaining the source wording and the credited editorial correction in the record.
~~~~

**Evidence**

~~~~text
Here \(H\to T\) and \(f:S\to T\) have common target \(T\), so their inverse image is \(H\times_T S\). The printed editorial correction gives exactly that fibre product.
~~~~

**Scope**

~~~~text
What still holds: The counit evaluates \(((s,h),a:t\to f(s))\) by \(a^*h\); the biadjunction construction is unaffected after the correction.
~~~~

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-a1281ed5952076) · C3-SF-VIII-002

## T6-C3-SF-VIII-003

**Documented** · Explicitly unfinished verification in the source; a gap in the written argument, not a counterexample to its theorem.

End of the adjunction discussion on manuscript p.~6, PDF leaf~439, archive sheet~438; edition printed p.~5, PDF leaf~7, final sentence before Section~2.

*Version*  
Edition of 2 February 2002, 10 PDF leaves, receipt VIII-ED; manuscript photographs in Montpellier 157-2, receipt VIII-MS. Manuscript pp.~1--9 occupy PDF leaves~434--442; the archive footer is one less than the PDF leaf. The electronic text has printed pp.~1--8.

**Reading or claim**

~~~~text
The claimed biadjunction is \(\operatorname{Hom}_S(G,f^*H)\simeq\operatorname{Hom}_T(f_!G,H)\); the source stops after constructing the proposed unit and counit.
~~~~

**Correction or proposal**

~~~~text
For \(X\to T\), extend \(F:X\to H\) by \((x,a)\mapsto a^*F(x)\). Restriction at \((x,1)\) and the cartesian arrows \((x,a)\to(x,1)\) give both inverse comparisons; uniqueness of cartesian factorization gives naturality, coherence and the triangle laws.
~~~~

**Evidence**

~~~~text
A unit and counit alone do not supply their triangle laws or naturality on transformations. The candidate constructs the equivalence on full Hom groupoids using cartesian factorization, not only on isomorphism classes of objects.
~~~~

**Scope**

~~~~text
What still holds: The left biadjunction, its transitivity and \(f_!\Pi(X/S)\simeq\Pi(X/T)\) hold with these supplied verifications.
~~~~

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-a1281ed5952076) · C3-SF-VIII-003

## T6-C3-SF-VIII-008

**Documented** · Verified false replacement of coherent fibre constancy by equivalence on vertical arrows.

Final corollary on manuscript p.~9, PDF leaf~442, archive sheet~441; edition printed p.~8, PDF leaf~10, below clause \\(3^\\circ\\).

*Version*  
Edition of 2 February 2002, 10 PDF leaves, receipt VIII-ED; manuscript photographs in Montpellier 157-2, receipt VIII-MS. Manuscript pp.~1--9 occupy PDF leaves~434--442; the archive footer is one less than the PDF leaf. The electronic text has printed pp.~1--8.

**Reading or claim**

~~~~text
Under the hypotheses of clause \(2^\circ\), the corollary says \(G\simeq f^*H\) if and only if every \(u\) with \(f(u)=1\) induces an equivalence on fibres.
~~~~

**Correction or proposal**

~~~~text
Use the coherent-constancy condition of clause \(2^\circ\). Extra conditions eliminating the two-dimensional obstruction require a separate proof; vertical-arrow equivalences alone do not do so.
~~~~

**Evidence**

~~~~text
Use the same twisted fibration as C3-SF-VIII-007 and \(f:Z\to e\). Every incoming or outgoing lift category for \(f\) has a terminal or initial object, and \(\Pi Z\simeq e\), so both degree-one alternatives hold. All arrows are vertical and all transports are identities, yet a descent to \(e\) would be a constant fibration, contradicted by the absence of a section.
~~~~

**Scope**  
What still holds: The coherent essential-image theorem remains valid. The failure is precisely the proposed simplification in this corollary.

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-a1281ed5952076) · C3-SF-VIII-008

## T6-C3-SF-VIII-005

**Documented** · Verified false reduction from all Hom groupoids to sections over the unchanged base.

Margin of manuscript p.~7, PDF leaf~440, archive sheet~439; edition printed p.~7, PDF leaf~9, footnote~2.

*Version*  
Edition of 2 February 2002, 10 PDF leaves, receipt VIII-ED; manuscript photographs in Montpellier 157-2, receipt VIII-MS. Manuscript pp.~1--9 occupy PDF leaves~434--442; the archive footer is one less than the PDF leaf. The electronic text has printed pp.~1--8.

**Reading or claim**

~~~~text
For \(i=0,1,2\), the source identifies \(i\)-faithfulness of \(f^*\) with the corresponding property of \(\Gamma(H/T)\to\Gamma(f^*H/S)\), testing only \(G=e_T\).
~~~~

**Correction or proposal**

~~~~text
Test all \(G,H\), equivalently use the categories \(D_f(u)\) of two-sided factorizations. A sections-only formulation must permit every changed base \(S\times_TG\to G\), because a map \(G\to H\) is a section of \(G\times_TH\to G\).
~~~~

**Evidence**

~~~~text
For \(f:\{1\}\hookrightarrow[1]\), every \(t\downarrow f\) is terminal, so evaluation at \(1\) gives an equivalence of section groupoids for every \(H\). Set \(G_1=H_1=\varnothing\), \(G_0=e\), \(H_0=\mathbf BC_2\). Then \(\operatorname{Hom}_T(G,H)\simeq\mathbf BC_2\), while its restriction is terminal, so even faithfulness fails.
~~~~

**Scope**  
What still holds: The definitions of the three degrees remain valid, as do the proper/aspherical and smooth/coaspherical sufficient conditions. The unaltered terminal test is the weaker one-sided comma condition.

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-a1281ed5952076) · C3-SF-VIII-005

## T6-C3-SF-VIII-006

**Documented** · Verified omission of the star in the electronic edition; the underlying functor need not be fully faithful.

Theorem~3, clause \\(2^\\circ\\), parenthesis at the foot of edition printed p.~7, PDF leaf~9. Compare manuscript p.~8, PDF leaf~441, archive sheet~440, and the corrected French transcription retaining \\(f^\*\\).

*Version*  
Edition of 2 February 2002, 10 PDF leaves, receipt VIII-ED; manuscript photographs in Montpellier 157-2, receipt VIII-MS. Manuscript pp.~1--9 occupy PDF leaves~434--442; the archive footer is one less than the PDF leaf. The electronic text has printed pp.~1--8.

**Reading or claim**

~~~~text
The edition attaches the parenthesis \(f\text{ pleinement fid\`ele}\) to \(i=2\).
~~~~

**Correction or proposal**

~~~~text
Read the parenthesis as \(f^*\) being \(2\)-faithful, namely an equivalence on every Hom groupoid, in the source's three-level terminology.
~~~~

**Evidence**

~~~~text
The relevant assertion concerns \(f^*\) on Hom groupoids. For \(f:[1]\to e\), the required proper/aspherical and smooth/coaspherical conditions hold, but \(f\) is not full: the empty Hom set from \(1\) to \(0\) maps to the singleton Hom set in \(e\). The handwritten and supplied transcription layers retain the star.
~~~~

**Scope**  
What still holds: The essential-image theorem with coherent constancy on each strict fibre survives; the error does not impose full faithfulness on the base functor.

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-a1281ed5952076) · C3-SF-VIII-006

## T6-C3-SF-VIII-007

**Documented** · Verified false sufficiency of equivalence transport over a \\(1\\)-connected base. The source's extra \\(Z\\) in the term for a fibre equivalence is a separate typing slip.

Theorem~3, clause \\(3^\\circ\\), manuscript p.~9, PDF leaf~442, archive sheet~441; edition printed p.~8, PDF leaf~10, including footnote~3.

*Version*  
Edition of 2 February 2002, 10 PDF leaves, receipt VIII-ED; manuscript photographs in Montpellier 157-2, receipt VIII-MS. Manuscript pp.~1--9 occupy PDF leaves~434--442; the archive footer is one less than the PDF leaf. The electronic text has printed pp.~1--8.

**Reading or claim**

~~~~text
For \(\Pi Z\simeq e\), the claim is \(G\simeq_Z K\times Z\) if and only if every transport \(u^*\) is an equivalence.
~~~~

**Correction or proposal**

~~~~text
Retain coherent constancy as a genuine additional condition. The proposed stronger repair using a section in every component and the universal \(\pi_2\) criterion is handled by the separate parent review; this row does not certify it by the finite test.
~~~~

**Evidence**

~~~~text
Let \(Z\) be three successively ordered discrete pairs, so \(|NZ|\cong S^2\). Over each object put \(\mathbf BC_2\), with identity transports and normalized composition cocycle equal to one on a single strict triangle. All 528 associativity and 76 cartesian tests pass. Every strict edge is in two of the eight triangles, so every coboundary has total parity zero, whereas this cocycle has parity one. Thus no section exists and the fibration cannot be constant.
~~~~

**Scope**

~~~~text
What still holds: Transport equivalences remain necessary. Theorem~3 clauses \(1^\circ\) and \(2^\circ\), with coherent constancy in \(2^\circ\), are not refuted by this example.
~~~~

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-a1281ed5952076) · C3-SF-VIII-007

## T6-C3-SF-VIII-001

**Documented** · Verified suppressed or incorrect comma index. Under the literal comma over \\(S\\), the displayed equality is false; reading the index via \\(f\\) repairs it.

Unit displays on manuscript p.~4, PDF leaf~437, archive sheet~436; edition printed p.~4, PDF leaf~6, all three comma expressions indexed by \\(s\\).

*Version*  
Edition of 2 February 2002, 10 PDF leaves, receipt VIII-ED; manuscript photographs in Montpellier 157-2, receipt VIII-MS. Manuscript pp.~1--9 occupy PDF leaves~434--442; the archive footer is one less than the PDF leaf. The electronic text has printed pp.~1--8.

**Reading or claim**

~~~~text
For \(s\in S\), the unit identifies \((f_!G)_{f(s)}\) with \(\Pi(s\backslash G)\).
~~~~

**Correction or proposal**

~~~~text
Read each occurrence as \(f(s)\backslash_TG\), so the unit sends \(x\in G_s\) to \((x,1_{f(s)})\).
~~~~

**Evidence**

~~~~text
The left side uses the composite \(G\to S\to T\). Its comma objects require arrows \(f(s)\to f(qg)\) in \(T\). For \(S\) a discrete pair, \(T=e\), and \(G=e_S\), the left side has two components, while the literal \(s\backslash_S G\) has one.
~~~~

**Scope**  
What still holds: The pointwise formula, unit, counit and biadjunction survive with this typed comma. The candidate gives the coherent Hom-groupoid proof.

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-a1281ed5952076) · C3-SF-VIII-001
