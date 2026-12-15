# The Stacks Project

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

31 documented

## T1-C5-SF-STACKS-0FBM-CONORMAL-BASE

**Documented** · Conormal-rank statement correction with explicit counterexamples

Current Lemma 42.54.5, Tag 0FBM, conormal rank hypothesis, compared with the immediately preceding excess exact sequence in 0FBI

*Version*  
Official current HTML inspected on2026-12-13; no claim about every historical version.

**Reading or claim**

~~~~text
The excess-intersection rank is taken from \(\mathcal C_{W/Z}\), although the assumed regular immersion is \(W=Z\times_XY\hookrightarrow Y\).
~~~~

**Correction or proposal**

~~~~text
Use \(r=\operatorname{rank}\mathcal C_{W/Y}\), as in the defining excess exact sequence and the source proof.
~~~~

**Evidence**

~~~~text
For \(X=Y=\mathbf A^1_k\), \(Z=W=\{0\}\), the wrong rank is zero and gives a false cycle degree; a projection example shows \(W\to Z\) need not be an immersion at all. The complete corrected excess argument is printed. Complete checked proof: records/C5/BASIC32_CURRENT/FINDINGS_DISTINCT9_CATALOGUE_01/FINDING_09_CURRENT_01.tex. Raw proof and exact final reviews are bound by the catalogue.
~~~~

**Scope**  
What still holds: The intended excess-intersection theorem and admitted occurrence645 remain valid with the corrected conormal base.

**Attribution**  
Official current HTML inspected on2026-12-13; no claim about every historical version. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d1a3eb302a2295) · C5-SF-STACKS-0FBM-CONORMAL-BASE

## TT-C7-SF-STACKS-TAME-UNIT

**Documented** · A local variable typo in a proof; the lemma's conclusions are retained.

Lemma 15.116.2, proof, factorization of the nonconstant remainder

*Version*  
Official Tag 09EV read 14 December 2026

**Reading or claim**

~~~~text
In the proof, the nonconstant
remainder is written \(b=u(\pi')^t\), with \(t\ge1\), but the text
calls \(b\) a unit.
~~~~

**Correction or proposal**

~~~~text
The unit is \(u\). More explicitly, the
nonzero terms of \(b=\sum_{i=1}^{n-1}a_i(\pi')^i\) have valuations
\(nv_A(a_i)+i\) in distinct nonzero residue classes modulo \(n\).
Thus \(t=v(b)\) is not divisible by \(n\). If \(\zeta=a+b\) and
\(\zeta^n=1\), then \(a\) is a unit and
\[
 1-a^n\equiv na^{n-1}u(\pi')^t
       \pmod{(\pi')^{t+1}}.
\]
The right side has valuation \(t\); a nonzero left side has valuation
divisible by \(n\), and a zero left side also contradicts the
congruence. Hence \(b=0\), as required.
~~~~

**Evidence**

~~~~text
A nonzero element of positive valuation
is not a unit. For example, in \(k[[s]]\subset k[[z]]\), with
\(s=z^n\) and \(n\) invertible in \(k\), the factorization
\(z=1\cdot z\) has unit coefficient \(1\) and nonunit remainder
\(z\). This tests the sentence, not the root-of-unity conclusion. Earlier notice: The inspected official page had
no comments. A bounded search did not establish an earlier erratum;
no priority or all-revisions claim is made.
~~~~

**Scope**  
What still holds: The root-of-unity argument and all the lemma's degree, normalization, ramification, and subextension conclusions, under their original hypotheses.

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-809024026f5d50) · C7-SF-STACKS-TAME-UNIT

## T1-C5-SN-STACKS-01ZM-BASE-CHANGE

**Documented** · bounded base-change typing correction with full gluing proof

Lemma 32.10.1 proof; construction over the selected finite stage.

*Version*  
Live primary Tag 01ZM retrieved and completely read on 13 December 2026.

**Reading or claim**

~~~~text
The finite-stage construction uses \(\operatorname{id}_S\) where the base change is over \(S_i\).
~~~~

**Correction or proposal**

~~~~text
Use the identity of the selected finite-stage base scheme and retain the original gluing construction.
~~~~

**Evidence**

~~~~text
The displayed map must be \(\operatorname{id}_{S_i}\times_{S_{i_4}}\varphi\). The complete finite-overlap gluing argument is printed. Complete checked proof: records/C5/BASIC31_CURRENT/FINDINGS_TEN_CATALOGUE_01/FINDING_10_CURRENT_01.tex. Raw proof and exact final reviews are bound by the catalogue.
~~~~

**Scope**  
What still holds: The finite-presentation descent statement remains valid without a change of hypotheses.

**Attribution**  
Live primary Tag 01ZM retrieved and completely read on 13 December 2026. No broader work, source edition, independent rediscovery or new unit coverage is asserted. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d1a3eb302a2295) · C5-SN-STACKS-01ZM-BASE-CHANGE

## T1-C5-SN-STACKS-01ZM-PULLBACK-INDEX

**Documented** · bounded typing correction with full affected proof

Lemma 32.10.1 proof; inverse images of the opens at the later index.

*Version*  
Live primary Tag 01ZM retrieved and completely read on 13 December 2026.

**Reading or claim**

~~~~text
The inverse image of \(V_{j,i^\prime}\subset Y_{i^\prime}\) is written using a map with target \(Y_i\).
~~~~

**Correction or proposal**

~~~~text
Use the maps at \(i^\prime\), then apply the same finite affine-cover and eventual-equality argument.
~~~~

**Evidence**

~~~~text
The correctly typed inverse images use \(\varphi_{i^\prime}\) and \(\psi_{i^\prime}\). The complete eventual-equality argument is printed. Complete checked proof: records/C5/BASIC31_CURRENT/FINDINGS_TEN_CATALOGUE_01/FINDING_09_CURRENT_01.tex. Raw proof and exact final reviews are bound by the catalogue.
~~~~

**Scope**  
What still holds: The finite-presentation limit lemma and its hypotheses remain unchanged.

**Attribution**  
Live primary Tag 01ZM retrieved and completely read on 13 December 2026. No broader work, source edition, independent rediscovery or new unit coverage is asserted. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d1a3eb302a2295) · C5-SN-STACKS-01ZM-PULLBACK-INDEX

## TT-C7-SF-STACKS-07LD-INTEGRABLE-CONNECTION

**Documented** · A missing integrability hypothesis caused by a word substitution.

Lemma 60.20.2, Tag 07LD: completed statement, connection hypothesis

*Version*  
Official live HTML inspected 14 December 2026

**Reading or claim**

~~~~text
The completed statement asks for an \emph{integral connection}, whereas the first statement asks for an integrable connection and both conclusions concern de Rham complexes.
~~~~

**Correction or proposal**

~~~~text
Replace \emph{integral} by \emph{integrable} in the completed statement. This imposes zero curvature and makes the displayed de Rham objects complexes, as the proof requires.
~~~~

**Evidence**

~~~~text
Let \(k=\mathbf F_p\), \(A=k\), \(B=k[x,y]\), \(I=0\), \(P=B\langle t\rangle\), and \(M=B\). Since \(p=0\), the \(p\)-adic completions are \(D=B\) and \(D'=P\). The connection
\[
 \nabla(f)=df+f\,x\,dy
\]
has coefficients in \(B\) and satisfies the Leibniz rule, but
\[
 \nabla^2(1)=d(x\,dy)+(x\,dy)\wedge(x\,dy)
 =dx\wedge dy\ne0
\]
in the free rank-one module \(\Omega^2_{B/k}\). Thus the alleged source differential already fails to square to zero. Earlier notice: The six comments on the individual lemma were inspected. They address associated-graded notation, the PD ideal, the coefficient algebra and punctuation; none of those displayed comments reports this connection word. No exhaustive earlier-notice or priority claim is made.
~~~~

**Scope**  
What still holds: The corrected complete PD comparison is retained. The example is not a counterexample to the lemma with an integrable connection.

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-809024026f5d50) · C7-SF-STACKS-07LD-INTEGRABLE-CONNECTION

## TT-C7-SF-STACKS-07LD-TENSOR-BASE

**Documented** · An omitted scalar extension, equivalently an incorrect tensor base in the displayed target.

Lemma 60.20.2, Tag 07LD: first displayed comparison target

*Version*  
Official live HTML inspected 14 December 2026

**Reading or claim**

~~~~text
For a \(B\)-module \(M\) with integrable connection and \(P=B\langle x_i\rangle\), the first target is written \(M\otimes_P\Omega^\bullet_{P/A,\delta}\).
~~~~

**Correction or proposal**

~~~~text
Replace \(\otimes_P\) by \(\otimes_B\), or introduce \(M_P\) before tensoring over \(P\). The connection on the corrected target is
\[
 d_\nabla(m\otimes\alpha)=\nabla(m)\wedge\alpha+m\otimes d\alpha.
\]
The Leibniz rule makes it \(B\)-balanced, and integrability gives \(d_\nabla^2=0\). The integral PD contraction \(x^{[r]}dx\mapsto x^{[r+1]}\) gives the normal-direction Poincaré comparison. The proof already uses the tensor base \(B\).
~~~~

**Evidence**

~~~~text
The given coefficient module is a \(B\)-module. Its scalar extension is \(M_P=M\otimes_BP\), and the desired target is
\[
 M\otimes_B\Omega^\bullet_{P/A,\delta}
 \simeq M_P\otimes_P\Omega^\bullet_{P/A,\delta}.
\]
Using the augmentation \(P\to B\) to make the original \(M\) a \(P\)-module does not give this de Rham complex. For \(A=B=k\), \(I=0\), \(M=k\), and \(P=k\langle x\rangle\), that action has \(x\cdot1=0\), while the connection rule would require
\[
 0=\nabla_P(x\cdot1)=1\otimes dx+x\nabla_P(1)=1\otimes dx\ne0.
\]
Thus the printed target cannot be rescued by the augmentation interpretation. Earlier notice: The individual lemma has six public comments. Nils Waßmuth's Comment~4023 of 1 March 2019 and Johan's Comment~4129 of 6 April 2019 concern a related base-versus-polynomial-complex correction. Their linked change fixes an associated-graded display, not this tensor-base expression. No exhaustive earlier-notice search or priority claim is made.
~~~~

**Scope**

~~~~text
What still holds: The corrected PD Poincaré lemma is unchanged. The tensor base \(D\) in the completed display is already correct for the stated \(D\)-module and should remain \(D\).
~~~~

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-809024026f5d50) · C7-SF-STACKS-07LD-TENSOR-BASE

## TT-C7-SF-STACKS-07LD-FILTRATION-TARGET

**Documented** · The source complex is named where the target complex is intended.

Lemma 60.20.2, Tag 07LD: prose sentence after first associated-graded display

*Version*  
Official live HTML inspected 14 December 2026

**Reading or claim**

~~~~text
The sentence names a filtration on \(M\otimes_B\Omega^\bullet_{B/A,\delta}\), but its following definition filters \(M\otimes_B\Omega^\bullet_{P/A,\delta}\).
~~~~

**Correction or proposal**

~~~~text
Replace \(B/A\) by \(P/A\) in that sentence, retaining the displayed definition. Filter the source by its form degree and the target by the number of base-form factors. The split differential sequence makes the target filtration termwise split before tensoring with \(M\). With total degrees explicit,
\[
 (\operatorname{gr}_F^iT)^n
 =
 (M\otimes_B\Omega^i_{B/A,\delta})
       \otimes_B\Omega^{n-i}_{P/B,\delta}
 \quad(n\geq i).
\]
The differential is \((-1)^i(1\otimes d_{P/B})\): the connection and base differential raise the filtration. The graded source is \(M\otimes_B\Omega^i_{B/A,\delta}\) in total degree \(i\). Lemma~60.20.1 gives the comparison on these pieces, and the filtration is bounded in each total degree. The proof's language of degree zero can be read in the relative degree \(n-i\); that reindexing is not counted as a separate defect.
~~~~

**Evidence**

~~~~text
Put
\[
 S^\bullet=M\otimes_B\Omega^\bullet_{B/A,\delta},
 \qquad T^\bullet=M\otimes_B\Omega^\bullet_{P/A,\delta}.
\]
For \(A=B=k\) and \(P=k\langle x\rangle\), the source has no positive form terms, whereas the target contains \(P\,dx\). The displayed definition cannot literally define a filtration on the source named in the sentence. Earlier notice: Comment~4023 by Nils Waßmuth and the acknowledged 2019 correction already address a related \(\Omega_{B/A}\) versus \(\Omega_{P/A}\) error. The linked change replaces the left side of the preceding associated-graded display; it does not change this later prose sentence. That earlier public correction is retained explicitly, without a priority claim.
~~~~

**Scope**

~~~~text
What still holds: The filtered-complex proof works after the target name is corrected, with the stated degree convention. No flatness of \(M\) is introduced.
~~~~

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-809024026f5d50) · C7-SF-STACKS-07LD-FILTRATION-TARGET

## T1-C5-SF-STACKS-08QR-FINITE-SUPPORT

**Documented** · Local proof-index correction; transitivity retained

Lemma 92.7.2, polynomial-module colimit display

*Version*  
Official current HTML read on 2026-12-13; no claim about every historical version.

**Reading or claim**

~~~~text
The polynomial-module display indexes monomials by all functions \(E\to\mathbf N\).
~~~~

**Correction or proposal**

~~~~text
Index the basis by the finitely supported functions \(\mathbf N^{(E)}\).
~~~~

**Evidence**

~~~~text
For countably infinite \(E\) over \(\mathbf F_2\), the actual polynomial ring is countable while the enlarged free module has uncountably many basis vectors. Finite-coordinate lifting gives the repaired argument. Complete checked proof: records/C5/BASIC32_CURRENT/FINDINGS_DISTINCT9_CATALOGUE_01/FINDING_01_CURRENT_01.tex. Raw proof and exact final reviews are bound by the catalogue.
~~~~

**Scope**  
What still holds: The polynomial-module and cotangent-transitivity conclusions remain valid; the homotopical lifting criteria remain named foundations.

**Attribution**  
Official current HTML read on 2026-12-13; no claim about every historical version. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d1a3eb302a2295) · C5-SF-STACKS-08QR-FINITE-SUPPORT

## T1-C5-SF-STACKS-08QR-A-ALGEBRA

**Documented** · Coefficient-type correction; theorem retained

Lemma 92.7.3, case \\(i=2\\), description of a morphism

*Version*  
Official current HTML read on 2026-12-13; no claim about every historical version.

**Reading or claim**

~~~~text
An arrow of \(\mathcal C_{C/A}\) is called a \(B\)-algebra map.
~~~~

**Correction or proposal**

~~~~text
Use an \(A\)-algebra map \(Q\to Q'\).
~~~~

**Evidence**

~~~~text
With \(A=\mathbf Z\), \(B=C=\mathbf F_2\), the evaluation \(\mathbf Z[u]\to\mathbf Z\) is admissible, but neither ring has a unital \(B\)-algebra structure. Complete checked proof: records/C5/BASIC32_CURRENT/FINDINGS_DISTINCT9_CATALOGUE_01/FINDING_02_CURRENT_01.tex. Raw proof and exact final reviews are bound by the catalogue.
~~~~

**Scope**  
What still holds: The intended projection argument requires the corrected coefficient type; the separate lifted-object defect is treated independently.

**Attribution**  
Official current HTML read on 2026-12-13; no claim about every historical version. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d1a3eb302a2295) · C5-SF-STACKS-08QR-A-ALGEBRA

## T1-C5-SF-STACKS-08QR-LIFT-OBJECT

**Documented** · False intermediate construction with a complete replacement proof

Lemma 92.7.3, case \\(i=2\\), displayed proposed strongly cartesian lift

*Version*  
Official current HTML read on 2026-12-13; no claim about every historical version.

**Reading or claim**

~~~~text
Replacing \(Q\) by an arbitrary polynomial \(A\)-algebra \(Q'\) while retaining \(P\) is asserted to give an object of \(\mathcal C_{C/B/A}\).
~~~~

**Correction or proposal**

~~~~text
Use both standard resolutions over \(A\), the simplicial flat base-change lemma, the split differential sequence and the product reduction for a general map.
~~~~

**Evidence**

~~~~text
For \(P=\mathbf Z[t]\), \(Q=\mathbf Z[t,u]\), \(Q'=\mathbf Z\), the proposed \(P\)-algebra kills \(t\), so it is nonflat and cannot be polynomial. The entire valid transitivity replacement is printed. Complete checked proof: records/C5/BASIC32_CURRENT/FINDINGS_DISTINCT9_CATALOGUE_01/FINDING_03_CURRENT_01.tex. Raw proof and exact final reviews are bound by the catalogue.
~~~~

**Scope**  
What still holds: Cotangent transitivity remains valid. The local objecthood counterexample does not by itself refute the derived-functor identity or exclude another categorical proof.

**Attribution**  
Official current HTML read on 2026-12-13; no claim about every historical version. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d1a3eb302a2295) · C5-SF-STACKS-08QR-LIFT-OBJECT

## T1-C5-SF-STACKS-08QR-G2-PULLBACK

**Documented** · Functor-domain subscript correction; theorem retained

Lemma 92.7.3, case \\(i=2\\), homology-of-the-fibre sentence

*Version*  
Official current HTML read on 2026-12-13; no claim about every historical version.

**Reading or claim**

~~~~text
The second-projection paragraph applies \(g_1^{-1}\) to a sheaf on \(\mathcal C_{C/A}\).
~~~~

**Correction or proposal**

~~~~text
Use \(g_2^{-1}\), which has the required source category.
~~~~

**Evidence**

~~~~text
The exact domains of both topos morphisms and the surrounding formula identify the intended inverse-image functor. Complete checked proof: records/C5/BASIC32_CURRENT/FINDINGS_DISTINCT9_CATALOGUE_01/FINDING_04_CURRENT_01.tex. Raw proof and exact final reviews are bound by the catalogue.
~~~~

**Scope**  
What still holds: The intended evaluation formula is unchanged, and the separate objecthood issue retains its own row.

**Attribution**  
Official current HTML read on 2026-12-13; no claim about every historical version. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d1a3eb302a2295) · C5-SF-STACKS-08QR-G2-PULLBACK

## T1-C5-SF-STACKS-08QR-FIBRE-BASE

**Documented** · Category-base correction; theorem retained

Lemma 92.7.3, case \\(i=3\\), category from which the sheaf is pulled back

*Version*  
Official current HTML read on 2026-12-13; no claim about every historical version.

**Reading or claim**

~~~~text
The third-projection source category is written \(\mathcal C_{\overline Q/C}\) although \(\overline Q\) is polynomial over \(B\).
~~~~

**Correction or proposal**

~~~~text
Use \(\mathcal C_{\overline Q/B}\) and compose each augmentation with \(\overline Q\to C\).
~~~~

**Evidence**

~~~~text
The example \(B=\mathbf Z\), \(C=\mathbf F_2\), \(\overline Q=\mathbf Z[t]\) excludes a unital \(C\)-algebra structure; the corrected evaluation reproduces the needed pullback. Complete checked proof: records/C5/BASIC32_CURRENT/FINDINGS_DISTINCT9_CATALOGUE_01/FINDING_05_CURRENT_01.tex. Raw proof and exact final reviews are bound by the catalogue.
~~~~

**Scope**  
What still holds: The intended fiber computation and transitivity theorem remain valid.

**Attribution**  
Official current HTML read on 2026-12-13; no claim about every historical version. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d1a3eb302a2295) · C5-SF-STACKS-08QR-FIBRE-BASE

## T1-C6-SF-STACKS051C-TENSOR-BASE

**Documented** · Missing ideal in a scalar-ring subscript.

Lemma10.99.8, proof first paragraph, second exact-sequence display, last tensor.

*Version*  
Current official HTML read13December2026, https://stacks.math.columbia.edu/tag/051C

**Reading or claim**

~~~~text
The last term is printed \(N\otimes_{R/}M/IM\).
~~~~

**Correction or proposal**

~~~~text
Write \(N\otimes_{R/I}(M/IM)\).
~~~~

**Evidence**

~~~~text
The input is an \(R/I\)-module and the preceding identities all use \(R/I\).
~~~~

**Scope**  
What still holds: The complete nilpotent flatness argument and its theorem remain valid.

**Attribution**  
Two actual current primary readings; exact notation and adjacent argument only, no historical-version claim. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d1a3eb302a2295) · C6-SF-STACKS051C-TENSOR-BASE

## T1-C5-SN-STACKS-062I-COEFFICIENT-SUBMODULE

**Documented** · bounded coefficient-submodule typing correction

Lemma15.31.6, final sentence

*Version*  
Live primary statement, complete proof and displayed local correction history inspected on 13 December 2026; no assertion that a later or undiscovered erratum does not exist.

**Reading or claim**

~~~~text
The final sentence places coefficients \(m_\alpha\in M\) in the ideal \(J\subset R\).
~~~~

**Correction or proposal**

~~~~text
Replace \(m_\alpha\in J\) by \(m_\alpha\in JM\).
~~~~

**Evidence**

~~~~text
Laurent coefficient projections send \(J(M\otimes_R S)\) into \(JM\); the complete final descent calculation is printed. Complete checked proof: records/C5/BASIC32_CURRENT/FINDINGS_GROUP1_CATALOGUE_01/FINDING_06_CURRENT_01.tex. Raw proof and exact final reviews are bound by the catalogue.
~~~~

**Scope**  
What still holds: The final injectivity argument remains valid for arbitrary modules without an embedding into the ring.

**Attribution**  
Live primary statement, complete proof and displayed local correction history inspected on 13 December 2026; no assertion that a later or undiscovered erratum does not exist. No broader source edition, independent rediscovery, or new unit coverage is asserted. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d1a3eb302a2295) · C5-SN-STACKS-062I-COEFFICIENT-SUBMODULE

## T1-C5-SF-STACKS-062I-MODULE-FREENESS

**Documented** · false auxiliary freeness assertion with counterexample and repair

Lemma15.31.6, sentence after the degree-one conormal display

*Version*  
Live primary statement, complete proof and displayed local correction history inspected on 13 December 2026; no assertion that a later or undiscovered erratum does not exist.

**Reading or claim**

~~~~text
For arbitrary \(M\), the finite direct sum \((M/JM)^{\oplus r}\) is called finite free over \(R/J\).
~~~~

**Correction or proposal**

~~~~text
Retain the direct-sum isomorphism and delete the unsupported freeness assertion; the graded comparison uses no such freeness.
~~~~

**Evidence**

~~~~text
Take \(R=\mathbf Z[t]\), \(M=(\mathbf Z/2\mathbf Z)[t]\), and \(J=(t)\). The sequence is module-regular but its conormal quotient is nonzero torsion over \(\mathbf Z\). Complete checked proof: records/C5/BASIC32_CURRENT/FINDINGS_GROUP1_CATALOGUE_01/FINDING_05_CURRENT_01.tex. Raw proof and exact final reviews are bound by the catalogue.
~~~~

**Scope**  
What still holds: The module quasi-regularity conclusion remains valid. Existing public proof expansions and the different change-of-variables index correction are retained as known history.

**Attribution**  
Live primary statement, complete proof and displayed local correction history inspected on 13 December 2026; no assertion that a later or undiscovered erratum does not exist. No broader source edition, independent rediscovery, or new unit coverage is asserted. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d1a3eb302a2295) · C5-SF-STACKS-062I-MODULE-FREENESS

## T1-C5-SN-STACKS-05VD-INVERSE-IMAGE-TARGET

**Documented** · bounded inverse-image sheaf typing correction

Lemma18.39.1, last displayed factorization on \\(U\_i\\)

*Version*  
Live primary statement, complete proof and displayed local correction history inspected on 13 December 2026; no assertion that a later or undiscovered erratum does not exist.

**Reading or claim**

~~~~text
The last display on \(U_i\in\mathcal C\) has target \(\mathcal F|_{U_i}\), although \(\mathcal F\) is a sheaf on \(\mathcal D\).
~~~~

**Correction or proposal**

~~~~text
Insert the inverse-image symbol on the transported module.
~~~~

**Evidence**

~~~~text
The complete typed display has target \((f^{-1}\mathcal F)|_{U_i}\) over \(f^{-1}\mathcal O\), followed by scalar extension. Complete checked proof: records/C5/BASIC32_CURRENT/FINDINGS_GROUP1_CATALOGUE_01/FINDING_04_CURRENT_01.tex. Raw proof and exact final reviews are bound by the catalogue.
~~~~

**Scope**  
What still holds: The flatness lemma remains valid with the same hypotheses.

**Attribution**  
Live primary statement, complete proof and displayed local correction history inspected on 13 December 2026; no assertion that a later or undiscovered erratum does not exist. No broader source edition, independent rediscovery, or new unit coverage is asserted. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d1a3eb302a2295) · C5-SN-STACKS-05VD-INVERSE-IMAGE-TARGET

## T1-C5-SN-STACKS-05VD-MORPHISM-CATEGORY

**Documented** · bounded category typing correction

Lemma18.39.1, proof: indexing pair \\((V,\\phi)\\) and morphism \\(\\phi:U\\to u(V)\\)

*Version*  
Live primary statement, complete proof and displayed local correction history inspected on 13 December 2026; no assertion that a later or undiscovered erratum does not exist.

**Reading or claim**

~~~~text
The map \(\phi:U\to u(V)\), whose source and target lie in \(\mathcal C\), is called a morphism of \(\mathcal D\).
~~~~

**Correction or proposal**

~~~~text
Use \(\mathcal C\) for the indexing morphism, keeping the original flatness and site hypotheses.
~~~~

**Evidence**

~~~~text
The filtered representative and cover \(U\times_{u(V)}u(V_i)\) belong to \(\mathcal C\); the complete finite-relations transport is printed. Complete checked proof: records/C5/BASIC32_CURRENT/FINDINGS_GROUP1_CATALOGUE_01/FINDING_02_CURRENT_01.tex. Raw proof and exact final reviews are bound by the catalogue.
~~~~

**Scope**  
What still holds: Inverse image followed by scalar extension preserves the stated flat module; no flatness of an arbitrary coefficient map is asserted.

**Attribution**  
Live primary statement, complete proof and displayed local correction history inspected on 13 December 2026; no assertion that a later or undiscovered erratum does not exist. No broader source edition, independent rediscovery, or new unit coverage is asserted. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d1a3eb302a2295) · C5-SN-STACKS-05VD-MORPHISM-CATEGORY

## T1-C5-SN-STACKS-05VD-PREPULLBACK-MATRIX

**Documented** · bounded pretransport matrix notation correction

Lemma18.39.1, relation following the factorization over \\(V\_i\\)

*Version*  
Live primary statement, complete proof and displayed local correction history inspected on 13 December 2026; no assertion that a later or undiscovered erratum does not exist.

**Reading or claim**

~~~~text
The zero relation over \(V_i\) uses \(B_i\) before that name is defined for the transported matrix.
~~~~

**Correction or proposal**

~~~~text
Use \(B_i^{\prime\prime}\) in the pretransport relation.
~~~~

**Evidence**

~~~~text
The complete two-stage calculation uses \(B_i^{\prime\prime}\) over \(V_i\) and \(B_i\) over \(U_i\), preserving both factorization equalities. Complete checked proof: records/C5/BASIC32_CURRENT/FINDINGS_GROUP1_CATALOGUE_01/FINDING_03_CURRENT_01.tex. Raw proof and exact final reviews are bound by the catalogue.
~~~~

**Scope**  
What still holds: The finite-relations proof and its conclusion remain unchanged.

**Attribution**  
Live primary statement, complete proof and displayed local correction history inspected on 13 December 2026; no assertion that a later or undiscovered erratum does not exist. No broader source edition, independent rediscovery, or new unit coverage is asserted. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d1a3eb302a2295) · C5-SN-STACKS-05VD-PREPULLBACK-MATRIX

## T1-C5-SF-STACKS079L-LIMIT-INDEX

**Documented** · Reversed indices in the limit-stage definition.

Lemma19.12.3, proof construction case(3)

*Version*  
Official HTML read by C5 on13December2026, exact input hashes in verified CP14; C6 root reopened the current proof on13December2026.

**Reading or claim**

~~~~text
The limit case prints \(K_\beta^\bullet=\operatorname{colim}K_\alpha^\bullet\).
~~~~

**Correction or proposal**

~~~~text
Use \(K_\alpha^\bullet=\varinjlim_{\beta<\alpha}K_\beta^\bullet\), with the full AB5 argument printed.
~~~~

**Evidence**

~~~~text
AB5 gives a subcomplex and acyclicity; finite rank versus countably infinite rank tests the literal index interchange.
~~~~

**Scope**  
What still holds: The stated criterion remains valid.

**Attribution**  
Missing pre-outage checks are not recreated. Current exact recovered proof body retained; no exhaustive history claim. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d1a3eb302a2295) · C5-SF-STACKS079L-LIMIT-INDEX

## TT-C6-SF-STACKS-02OH-IMAGE

**Documented** · index or morphism-type correction

Lemma30.21.2, proof, choice of the base neighbourhood

*Version*  
Official live text https://stacks.math.columbia.edu/tag/02OH read13December2026.

**Reading or claim**

~~~~text
The proof chooses \(V\subset S\) and writes \(Z\cap V=\varnothing\), although \(Z\subset X\).
~~~~

**Correction or proposal**

~~~~text
Choose \(f(Z)\cap V=\varnothing\), equivalently \(Z\cap f^{-1}(V)=\varnothing\).
~~~~

**Evidence**

~~~~text
The proper image \(f(Z)\) is closed and avoids \(s\). Removing that image gives the required open base neighbourhood. The two sets in the printed intersection have different ambient schemes.
~~~~

**Scope**  
What still holds: The finite-neighbourhood conclusion is unchanged.

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-809024026f5d50) · C6-SF-STACKS-02OH-IMAGE

## TT-C6-SF-STACKS-0BD6-PRIME-INDEX

**Documented** · index or morphism-type correction

Lemma31.29.1, proof, displayed symbolic-power intersections

*Version*  
Official live text https://stacks.math.columbia.edu/tag/0BD6 read13December2026.

**Reading or claim**

~~~~text
The final prime in intersections indexed from \(1\) to \(n\) is repeatedly written \(\mathfrak p_i\), with exponent indexed by \(n\).
~~~~

**Correction or proposal**

~~~~text
Replace those terminal primes by \(\mathfrak p_n\), also in the displayed flat-base-change equality for \(IA\).
~~~~

**Evidence**

~~~~text
The proof has listed the primes \(\mathfrak p_1,\ldots,\mathfrak p_n\); the exponents and the product valuation require each listed prime once. For example, in \(k[x,y]\), \((x)\cap(y)=(xy)\), whereas repeating \((x)\) gives \((x)\).
~~~~

**Scope**  
What still holds: The divisor-descent argument is unchanged with consistent indices.

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-809024026f5d50) · C6-SF-STACKS-0BD6-PRIME-INDEX

## TT-C6-SF-STACKS-0BD6-OPEN-INCLUSION

**Documented** · index or morphism-type correction

Lemma31.29.4, proof, final paragraph

*Version*  
Official live text https://stacks.math.columbia.edu/tag/0BD6 read13December2026.

**Reading or claim**

~~~~text
The pullback of a line bundle on \(U\) is written along \(j:U^\prime\to U^\prime\).
~~~~

**Correction or proposal**

~~~~text
The inclusion is \(j:U^\prime\hookrightarrow U\).
~~~~

**Evidence**

~~~~text
The preceding diagram gives \(U^\prime=D(f)\cup D(g)\subset U\). Both \(j^*\mathcal L\) and \(\mathcal L\to j_*j^*\mathcal L\) require that inclusion as their typed morphism. The local exact sequence printed afterward supplies the desired extension across \(U\setminus U^\prime\).
~~~~

**Scope**  
What still holds: The vanishing of the Picard group of an open subscheme of a UFD spectrum is unchanged.

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-809024026f5d50) · C6-SF-STACKS-0BD6-OPEN-INCLUSION

## TT-C6-SF-STACKS-0BXJ-DIMENSION

**Documented** · missing boundary hypothesis

Lemma31.29.5, statement and projective-space conclusion

*Version*  
Official live text https://stacks.math.columbia.edu/tag/0BXJ read13December2026.

**Reading or claim**

~~~~text
The statement identifies \(\operatorname{Pic}(\mathbb P_R^n)\) with \(\mathbb Z\) without specifying \(n\geq1\).
~~~~

**Correction or proposal**

~~~~text
Require \(n\geq1\). For \(n=0\), one has \(\mathbb P_R^0=\operatorname{Spec}R\) and its Picard group is zero for a UFD.
~~~~

**Evidence**

~~~~text
Already for a field \(k\), every line bundle on \(\mathbb P_k^0=\operatorname{Spec}k\) is trivial, and every twist \(\mathcal O(m)\) is the same trivial class. Thus the displayed map from \(\mathbb Z\) is not injective. The full surrounding Section31.29 supplies no positive-dimension convention. The printed cocycle proof proves the positive-dimensional result; in dimension one the single overlap gives the integer directly.
~~~~

**Scope**  
What still holds: Every use here is for a projective line, so the cusp proof and its parameter-curve calculation are unchanged.

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-809024026f5d50) · C6-SF-STACKS-0BXJ-DIMENSION

## T1-C5-SN-STACKS-07HC-VARIABLE-INDEX

**Documented** · bounded variable-index typing correction

Lemma60.2.4, proof item(2)

*Version*  
Live primary statement, complete proof and displayed local correction history inspected on 13 December 2026; no assertion that a later or undiscovered erratum does not exist.

**Reading or claim**

~~~~text
The variable labels in the second family of relation generators are quantified over the ideal \(I\), although the free variables are indexed by \(T\).
~~~~

**Correction or proposal**

~~~~text
Replace the quantified index set by \(T\); retain both relation families and their universal property.
~~~~

**Evidence**

~~~~text
The complete intersection calculation and integer divided-power stability formula are printed for \(t,t^{\prime}\in T\). Complete checked proof: records/C5/BASIC32_CURRENT/FINDINGS_GROUP1_CATALOGUE_01/FINDING_01_CURRENT_01.tex. Raw proof and exact final reviews are bound by the catalogue.
~~~~

**Scope**  
What still holds: The divided-power envelope presentation remains valid; the known earlier correction of the displayed PD-pair notation is a separate item.

**Attribution**  
Live primary statement, complete proof and displayed local correction history inspected on 13 December 2026; no assertion that a later or undiscovered erratum does not exist. No broader source edition, independent rediscovery, or new unit coverage is asserted. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d1a3eb302a2295) · C5-SN-STACKS-07HC-VARIABLE-INDEX

## T1-C6-SF-STACKS-08SP-BASE-ORDER

**Documented** · Bounded reversal of the base and target in an explanatory parenthesis.

Lemma92.16.1, proof of (1), parenthesis after the first Ext display.

*Version*  
Current official HTML retrieved13December2026, https://stacks.math.columbia.edu/tag/08SP; no historical-version claim.

**Reading or claim**

~~~~text
The parenthesis prints \(\mathrm{NL}_{A^{\prime}/A}=\tau_{\geq-1}L_{A^{\prime}/A}\).
~~~~

**Correction or proposal**

~~~~text
Use \(\mathrm{NL}_{A/A^{\prime}}=\tau_{\geq-1}L_{A/A^{\prime}}\) in that parenthesis.
~~~~

**Evidence**

~~~~text
The defining surjection and subsequent transitivity chain are \(A^{\prime}\to A\to B\); every adjacent Ext term uses \(L_{A/A^{\prime}}\). There is no supplied map in the reverse direction.
~~~~

**Scope**

~~~~text
What still holds: The obstruction in \(\operatorname{Ext}^2_B(L_{B/A},N)\), its existence criterion, the degree-one torsor and degree-zero automorphism group are unchanged. The transitivity exact sequence already has the correct order.
~~~~

**Attribution**  
This is a typed notation correction, not a defect in the obstruction theorem. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d1a3eb302a2295) · C6-SF-STACKS-08SP-BASE-ORDER

## TT-C7-SF-STACKS-07MU-AUXILIARY-KOSZUL

**Documented** · A false auxiliary regularity assertion in proof hints. The example below does not refute the base-change conclusion.

Remark 60.24.9, Tag 07MU: auxiliary Koszul-regularity claim; PD basis in 07H4/07H5

*Version*  
Official live HTML inspected 14 December 2026

**Reading or claim**

~~~~text
The hypotheses are said to imply that \(\xi_1-f'_1,\ldots,\xi_c-f'_c\) is Koszul-regular in \(A'[x_1,\ldots,x_n]\langle\xi_1,\ldots,\xi_c\rangle\).
~~~~

**Correction or proposal**

~~~~text
A complete sufficient local case is the coordinate presentation
\[
 f'_j=x_j\quad(1\leq j\leq c).
\]
Write
\[
 P=B[x_1,\ldots,x_c],\qquad
 B=A'[x_{c+1},\ldots,x_n]\langle\xi_1,\ldots,\xi_c\rangle.
\]
Successive quotienting by \(\xi_j-x_j\) substitutes \(x_j=\xi_j\).
At each step the next relation is monic in an independent ordinary
variable, hence a non-zero-divisor even when the coefficient ring has
zero-divisors. This proves regularity in the coordinate case over any
PD base; flat étale localization preserves its exact Koszul complex.

That explicit elimination argument repairs the step in this sufficient
case. A repair covering every local complete intersection and every PD
base in the full remark would require a further argument or stronger
hypotheses. No such general repair is asserted.
~~~~

**Evidence**

~~~~text
Fix \(p>2\), put \(k=\mathbf F_p\), and take
\[
 A'=k[u,e]/(e^2,ue),\qquad I'=(e).
\]
The ideal is proper, \(I'^2=0\), and \(A'/I'=k[u]\). Give it the divided powers
\[
 \gamma_0(a)=1,\qquad\gamma_1(a)=a,\qquad
 \gamma_r(a)=0\quad(r\geq2,\ a\in I').
\]
These satisfy all PD axioms. Scalar compatibility and iteration reduce to the identity map or zero. Every mixed positive-order term in the addition formula is zero: the only case with two potentially nonzero factors has total order two and lies in \(I'^2\). The multiplication formula has the same property. The structure is compatible with the zero image of \((p)\), since \(p=0\) in \(A'\).

Use the identity map of PD bases, so \(A=A'\), \(I=I'\), and
\[
 S_0=S'_0=\operatorname{Spec}k[u],\qquad
 X=X'=\operatorname{Spec}k
\]
with \(u=0\). Take \(\mathcal F'=\mathcal O_{X'/S'}\).
Every assumption of the remark holds: \(p\) is nilpotent; the structure
sheaf is a quasi-coherent crystal, free of rank one over itself;
\(X'\to S'_0\) is affine of finite presentation; the required square is
the identity base-change square; and \(X'\to S'_0\) is the regular
closed immersion defined by \(u\). Tor independence follows from
\[
 k\otimes^{\mathbf L}_{k[u]}k[u]=k.
\]
This local complete-intersection morphism is not flat; the remark
does not require it to be syntomic.

Use \(n=0\), \(c=1\), \(\bar f'_1=u\), and the lift \(f'_1=u\).
Before taking any envelope quotient, the relevant algebra is
\[
 P=A'\langle\xi\rangle
   =\bigoplus_{r\geq0}A'\xi^{[r]},
 \qquad
 \xi^{[a]}\xi^{[b]}=\binom{a+b}{a}\xi^{[a+b]}.
\]
The coefficient \(e\) is nonzero: setting \(u=0\) maps it to the
nonzero element of \(k[e]/(e^2)\). The displayed free basis therefore
proves that
\[
 g=e\,\xi^{[p-1]}\ne0.
\]
However,
\[
 \begin{aligned}
 (\xi-u)g
 &=e\,\xi\,\xi^{[p-1]}-ue\,\xi^{[p-1]}\\
 &=p\,e\,\xi^{[p]}=0.
 \end{aligned}
\]
Thus \(\xi-u\) is a zero-divisor, and the first homology of its
one-element Koszul complex contains \(g\). Its ideal is proper,
as the augmentation sending \(u,e\) and all positive divided powers
to zero shows.

The failure can also be realized with \(n=c=1\): adjoin an ordinary
variable \(t\), set \(f'_1=u\), and use \(X'=\operatorname{Spec}k[t]\).
The same annihilator in \(A'[t]\langle\xi\rangle\) proves that this is
a distinct issue even when the written index bounds coincide.
The calculation precedes the quotient and makes no assumption about
the separate envelope-presentation claim. Earlier notice: The counterinstance arose while checking the supplied notation concerns and was independently recomputed by root. No exhaustive search for an earlier report was made, and no priority is claimed.
~~~~

**Scope**  
What still holds: The example uses identity base change, for which the comparison conclusion is tautological. It refutes only the auxiliary Koszul-regularity assertion. Section~60.24 itself presents these statements as remarks with proof hints awaiting detailed proofs. The proved coordinate case and the separate smooth PD comparison remain available.

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-809024026f5d50) · C7-SF-STACKS-07MU-AUXILIARY-KOSZUL

## TT-C7-SF-STACKS-07MU-RELATION-INDEX

**Documented** · The ambient-variable count is used in place of the equation count.

Remark 60.24.9, Tag 07MU: both relation lists following envelope displays

*Version*  
Official live HTML inspected 14 December 2026

**Reading or claim**

~~~~text
There are \(n\) ordinary variables but only \(c\) equations and divided-power variables. Both relation lists nevertheless end with index \(n\).
~~~~

**Correction or proposal**

~~~~text
The two lists are
\[
 \xi_1-f'_1,\ldots,\xi_c-f'_c,
 \qquad
 \xi_1-f_1,\ldots,\xi_c-f_c.
\]
There is one relation for each defining equation.
~~~~

**Evidence**

~~~~text
For
\[
 C'=C=k[x_1,x_2]/(x_1),\qquad
 P=k[x_1,x_2]\langle\xi_1\rangle,
\]
one has \(n=2\), \(c=1\). Neither \(\xi_2\) nor \(f_2\) exists. The corrected single relation \(\xi_1-x_1\) is a non-zero-divisor: it is monic in the ordinary variable \(x_1\) over \(k[x_2]\langle\xi_1\rangle\). Earlier notice: No relevant comment was displayed on the individual remark or its surrounding section. This is not an exhaustive historical search, and no priority is claimed.
~~~~

**Scope**  
What still holds: The indexing is corrected. General Koszul regularity of the corrected list requires a separate check and does not follow merely from this substitution.

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-809024026f5d50) · C7-SF-STACKS-07MU-RELATION-INDEX

## TT-C7-SF-STACKS-07MU-REGULARITY-RING

**Documented** · The polynomial variables are omitted from the ambient ring.

Remark 60.24.9, Tag 07MU: first paragraph of hints, ambient ring of primed sequence

*Version*  
Official live HTML inspected 14 December 2026

**Reading or claim**

~~~~text
The presentation is \(C'=(A'/I')[x_1,\ldots,x_n]/(\bar f'_1,\ldots,\bar f'_c)\), but its defining sequence is said to be Koszul-regular in \(A'/I'\).
~~~~

**Correction or proposal**

~~~~text
Read Koszul-regularity in \((A'/I')[x_1,\ldots,x_n]\). This is the ring containing the equations in the local complete-intersection presentation, and it matches the later unprimed statement.
~~~~

**Evidence**

~~~~text
Take \(A'=A=k=\mathbf F_3\), \(I'=I=0\), identity base change, and
\[
 X'=X=\operatorname{Spec}k[x]/(x^2).
\]
This local complete intersection is presented by the non-zero-divisor \(x^2\) in \(k[x]\). That element does not belong to \(k\). With the structure crystal the base-change assumptions hold, and the identity comparison is tautological. Earlier notice: No comment on this ring omission was displayed on the individual remark. The two surrounding-section comments concerned a URL. No exhaustive earlier-notice search or priority claim is made.
~~~~

**Scope**  
What still holds: The local presentation is repaired. This correction alone does not validate the subsequent divided-power Koszul-regularity assertion; that distinct issue is treated below.

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-809024026f5d50) · C7-SF-STACKS-07MU-REGULARITY-RING

## T1-C5-SF-STACKS-08QR-RESOLUTION-BASE

**Documented** · Standard-resolution base correction; theorem retained

Remark 92.7.5, first description of the resolution \\(Q\\)

*Version*  
Official current HTML read on 2026-12-13; no claim about every historical version.

**Reading or claim**

~~~~text
Remark92.7.5 initially describes \(Q_\bullet\) as a standard resolution over \(B\), contrary to its displayed free \(A\)-resolution.
~~~~

**Correction or proposal**

~~~~text
Take both \(P_\bullet\to B\) and \(Q_\bullet\to C\) initially over \(A\).
~~~~

**Evidence**

~~~~text
For \(A=\mathbf Z\), \(B=C=\mathbf F_2\), a \(B\)-free degree-zero algebra cannot be flat over the free \(A\)-algebra. The common-base construction restores the polynomial inclusions. Complete checked proof: records/C5/BASIC32_CURRENT/FINDINGS_DISTINCT9_CATALOGUE_01/FINDING_06_CURRENT_01.tex. Raw proof and exact final reviews are bound by the catalogue.
~~~~

**Scope**  
What still holds: The standard-resolution alternative proves the same transitivity theorem, with the named simplicial foundations retained.

**Attribution**  
Official current HTML read on 2026-12-13; no claim about every historical version. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d1a3eb302a2295) · C5-SF-STACKS-08QR-RESOLUTION-BASE

## TT-C6-SF-STACKS-07QY-GENERATOR

**Documented** · index or morphism-type correction

Theorem16.13.1, first displayed formula in the proof

*Version*  
Official live text https://stacks.math.columbia.edu/tag/07QY read13December2026.

**Reading or claim**

~~~~text
The final substituted coordinate uses an undefined \(d_{n,l}\), after the generators were defined as \(d_1,\ldots,d_M\).
~~~~

**Correction or proposal**

~~~~text
Use \(c_n+\sum_l x_{n,l}d_l\) in the final argument of \(f_j\).
~~~~

**Evidence**

~~~~text
The proof writes \(a_i=c_i+\sum_l a_{i,l}d_l\) and later reconstructs \(b_i=c_i+\sum_l b_{i,l}d_l\). The generator index is only \(l\); the coordinate index belongs to the unknown \(x_{i,l}\).
~~~~

**Scope**  
What still holds: The approximation theorem and its reduction to solvability are unchanged.

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-809024026f5d50) · C6-SF-STACKS-07QY-GENERATOR

## T1-C5-SF-STACKS079P-COMPLEX-TARGET

**Documented** · Wrong type of target in a chain-map factorization.

Theorem19.12.6, proof final condition(2)

*Version*  
Official HTML read by C5 on13December2026, exact input hashes in verified CP14; C6 root reopened the current proof on13December2026.

**Reading or claim**

~~~~text
The factorization of the chain map is written with target \(\mathbf T_{\alpha\prime}^{n}(M^\bullet)\), a single term.
~~~~

**Correction or proposal**

~~~~text
Use the whole complex at the common stage; the next attachment supplies the required null-homotopy.
~~~~

**Evidence**

~~~~text
Degreewise factorization admits a common stage by uncountable cofinality; monomorphic cancellation gives the chain-map identities. A two-term identity chain map cannot factor through a single-degree complex.
~~~~

**Scope**  
What still holds: The stated existence theorem remains valid.

**Attribution**  
Missing pre-outage checks are not recreated. Current exact recovered proof body retained; no exhaustive history claim. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d1a3eb302a2295) · C5-SF-STACKS079P-COMPLEX-TARGET
