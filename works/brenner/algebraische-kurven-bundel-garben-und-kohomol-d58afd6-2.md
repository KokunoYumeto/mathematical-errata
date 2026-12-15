# Algebraische Kurven / Bündel, Garben und Kohomologie

Holger Brenner and Wikiversity contributors

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

43 editorial · 27 reported

## AGC-CORR-0014

**Reported** · source\_false\_universal\_claim

worksheet\_7\_exercise\_7\_26

*Version*  
Wikiversity Worksheet 7 revision 1112363; ordered exercise map SHA-256 8dfcc09854b47d83eaf9179462449a0a1fa307a3a72e5d1f252cfce35858e0e1

**Reading or claim**

~~~~text
The source asks for a proof that x^2+y^2=p and x^2+y^2=q are never affine-linearly equivalent over Q for distinct primes p and q; p=2 and q=5 are a counterexample.
~~~~

**Correction or proposal**

~~~~text
Preserve the source task and add the explicit rational similitude (x,y) maps to ((3x-y)/2,(x+3y)/2), which scales the norm by 5/2, warning that an additional hypothesis is required.
~~~~

**Evidence**

~~~~text
flags_false_exercise_claim
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-CORR-0014 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L26)

## AGC-CORR-0017

**Reported** · source\_hint\_ring\_mismatch

worksheet\_7\_exercise\_7\_26

*Version*  
Wikiversity Worksheet 7 revision 1112363 and exercise page 93691 revision 1112362 SHA1 508c844d660630bc8b45eb82284e2a568bd17506

**Reading or claim**

~~~~text
The direct worksheet hint switches from Q to unspecified K and writes (K[Y])[X]/(X^2-Y^2+p), which is not the coordinate ring of C=V(X^2+Y^2-p).
~~~~

**Correction or proposal**

~~~~text
Render the hint with R=Q[Y] and S=(Q[Y])[X]/(X^2+Y^2-p), and explicitly disclose both source changes; this notation repair does not repair the exercise's false universal claim.
~~~~

**Evidence**

~~~~text
restores_coordinate_ring_identity
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-CORR-0017 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L32)

## AGC-ADAPT-0025

**Reported** · source\_notation\_disclosure

worksheet\_solution\_12\_6

*Version*  
Wikiversity solution page 168418 revision 1068040 SHA1 88500a5837e42a256ca746ed0401cf878333259c

**Reading or claim**

~~~~text
The worksheet names the finite-type algebra R while the public source solution names the same role A.
~~~~

**Correction or proposal**

~~~~text
Retain A inside the translated source solution and disclose the local notation change explicitly; no substitution is made silently.
~~~~

**Evidence**

~~~~text
none
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-ADAPT-0025 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L47)

## AGC-CORR-0029

**Reported** · source\_set\_identity\_error

worksheet\_solution\_13\_11

*Version*  
Wikiversity solution page 21347 revision 1023327 SHA1 882f52537b8eab9deab4175b6a3d7af1fb2f48a9

**Reading or claim**

~~~~text
For g=X^2+1 over the reals the source displays V(g)=A_R^1=V(1) even though both zero loci in that equality are empty.
~~~~

**Correction or proposal**

~~~~text
Render V(g)=emptyset=V(1) and disclose the exact source display; the intended counterexample D(1) subset D(g) with g nonunit is unchanged.
~~~~

**Evidence**

~~~~text
repairs_false_displayed_set_identity
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-CORR-0029 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L51)

## AGC-CORR-0031

**Reported** · source\_sign\_typo

worksheet\_solution\_14\_7

*Version*  
Wikiversity solution page 94830 revision 1095255 SHA1 182ab478270c7a7c53b943d6f984be2c1fead121

**Reading or claim**

~~~~text
After displaying t^2(1+t)/((t+1)(t-1)) the source cancels t+1 but prints -t^2/(t-1).
~~~~

**Correction or proposal**

~~~~text
Render the algebraically required t^2/(t-1) and disclose the exact source sign; the pole at t=1 and nonextension argument are unchanged.
~~~~

**Evidence**

~~~~text
restores_correct_cancellation_sign
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-CORR-0031 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L53)

## AGC-CORR-0033

**Reported** · source\_proof\_gap

worksheet\_solution\_15\_19

*Version*  
Wikiversity solution page 21576 revision 1112864 SHA1 45f4d65002a1d754f687c2e62392bb1d3c90c456

**Reading or claim**

~~~~text
The source obtains preimages of the algebra generators only as equalities in S_n and immediately concludes surjectivity after one principal localization.
~~~~

**Correction or proposal**

~~~~text
Make explicit that localization equality yields h_i(phi(r_i)-phi(g_i)x_i)=0 for h_i outside n and cancel h_i using the stated integrality of S; disclose the added connective step.
~~~~

**Evidence**

~~~~text
supplies_the_omitted_integrality_cancellation_without_changing_the_claim
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-CORR-0033 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L55)

## AGC-CORR-0035

**Reported** · source\_formula\_typo

worksheet\_solution\_16\_11

*Version*  
Wikiversity solution page 95397 revision 1094645 SHA1 832e08650dd20eedb1dc808d560aa29bdec51a37

**Reading or claim**

~~~~text
The defined image coordinate is bx+ay but the first norm display prints the second square as (bx+ax)^2; its expansion uses bx+ay.
~~~~

**Correction or proposal**

~~~~text
Render (bx+ay)^2 and disclose the printed source form.
~~~~

**Evidence**

~~~~text
restores_the_defined_coordinate_and_displayed_expansion
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-CORR-0035 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L57)

## AGC-CORR-0036

**Reported** · source\_set\_identity\_error

worksheet\_solution\_16\_12\_part\_1

*Version*  
Wikiversity solution page 95122 revision 1112750 SHA1 0a6f51de4101856f5e6cfcf35a2ba614937d955c

**Reading or claim**

~~~~text
The source identifies V(XY,XZ,YZ) with V(XY) union V(XZ) union V(YZ); that union is not the common zero locus and is larger than the three coordinate axes named immediately afterward.
~~~~

**Correction or proposal**

~~~~text
Render V(X,Y) union V(X,Z) union V(Y,Z) and disclose the exact source display.
~~~~

**Evidence**

~~~~text
restores_the_three_coordinate_axis_decomposition
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-CORR-0036 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L58)

## AGC-CORR-0037

**Reported** · source\_sign\_typo

worksheet\_solution\_16\_12\_part\_3

*Version*  
Wikiversity solution page 95122 revision 1112750 SHA1 0a6f51de4101856f5e6cfcf35a2ba614937d955c

**Reading or claim**

~~~~text
After substituting Z=2AB/(A+B) the source prints (B-Z)Z as positive 2AB^2(A-B)/(A+B)^2 although B-Z=B(B-A)/(A+B).
~~~~

**Correction or proposal**

~~~~text
Render the algebraically correct negative sign and disclose it; multiplying an ideal generator by minus one does not change the ideal or conclusion.
~~~~

**Evidence**

~~~~text
restores_the_displayed_equality_without_changing_the_generated_ideal
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-CORR-0037 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L59)

## AGC-CORR-0038

**Reported** · source\_solution\_scope\_gap

worksheet\_solution\_16\_13

*Version*  
Wikiversity solution page 95083 revision 1089809 SHA1 c11d0af403e94e6efb33a059d9c1722efc9a89fe

**Reading or claim**

~~~~text
The public solution proves only that the image satisfies the circle equation and does not address the exercise claim that every fiber has two points.
~~~~

**Correction or proposal**

~~~~text
Translate only the available proof and explicitly disclose its stopping point; invent no missing solution.
~~~~

**Evidence**

~~~~text
preserves_exact_public_solution_scope
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-CORR-0038 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L60)

## AGC-CORR-0043

**Reported** · source\_proof\_overclaim

worksheet\_solution\_17\_12

*Version*  
Wikiversity solution page 95159 revision 1090071 SHA1 9485b535a618b88672d5a7c89b3b19fbe81f7676

**Reading or claim**

~~~~text
From T^m P=1 the source says every exponent m+n in the product must equal zero; for a noncancellative monoid different terms may coalesce and cancel away from zero.
~~~~

**Correction or proposal**

~~~~text
Use only the necessary and valid conclusion that the nonzero coefficient of T^0 forces at least one n with m+n=0 and disclose the stronger printed claim.
~~~~

**Evidence**

~~~~text
proves_the_same_unit_criterion_without_the_false_support_claim
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-CORR-0043 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L65)

## AGC-CORR-0044

**Reported** · source\_index\_typo

worksheet\_solution\_17\_31

*Version*  
Wikiversity solution page 72875 revision 1090074 SHA1 94e2dea048179cc6c3e89bf5a760e0d571c296dd

**Reading or claim**

~~~~text
In the displayed extreme-term form of PQ the final coefficient is printed a_(q_n)b_(r_n) even though Q has m ordered support terms and the following line correctly uses r_m.
~~~~

**Correction or proposal**

~~~~text
Render the final extreme coefficient as a_(q_n)b_(r_m) and disclose the printed index.
~~~~

**Evidence**

~~~~text
restores_the_defined_terminal_support_index
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-CORR-0044 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L66)

## AGC-CORR-0050

**Reported** · source\_missing\_unit\_factor

worksheet\_solution\_18\_10

*Version*  
Wikiversity solution page 94833 revision 1112399 SHA1 433f19b0eeda546d51704619023d8a7aaf81d6a6

**Reading or claim**

~~~~text
A polynomial in C[T] whose only zero is 1 has the form c(T-1)^n with c nonzero but the source prints equality to (T-1)^n without explaining a unit normalization.
~~~~

**Correction or proposal**

~~~~text
Retain the nonzero scalar c explicitly and disclose the omitted unit factor; the nonzero linear coefficient contradiction is unchanged.
~~~~

**Evidence**

~~~~text
restores_the_general_polynomial_form
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-CORR-0050 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L72)

## AGC-CORR-0054

**Reported** · source\_ambient\_ring\_error

worksheet\_solution\_19\_12

*Version*  
Wikiversity solution page 134951 revision 1089395 SHA1 c26f0725f98590aaca51e6ce16ca25e194ad76be

**Reading or claim**

~~~~text
The source calls the defining relation irreducible in K[X^(-1),YX^(-k)] where the evaluated relation is zero.
~~~~

**Correction or proposal**

~~~~text
State irreducibility in K[X^(-1)][Z] with Z formal and disclose the source ambient ring; the irreducibility claim is not needed for the requested conclusions.
~~~~

**Evidence**

~~~~text
restores_the_polynomial_ring_in_which_irreducibility_is_defined
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-CORR-0054 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L76)

## AGC-CORR-0058

**Reported** · source\_dummy\_index\_error

worksheet\_solution\_20\_14

*Version*  
Wikiversity solution page 95161 revision 1096447 SHA1 7123c4fc51e01c53aafd1dd174347cc8a95a499f

**Reading or claim**

~~~~text
The source repeatedly prints product index eta while every factor and the explanatory sentence use zeta for the nth roots of unity.
~~~~

**Correction or proposal**

~~~~text
Render the product as taken over zeta with zeta^n=1 and disclose the inconsistent dummy index.
~~~~

**Evidence**

~~~~text
restores_a_well_bound_factorization_index_without_changing_the_product
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-CORR-0058 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L80)

## AGC-CORR-0059

**Reported** · source\_type\_error

worksheet\_solution\_20\_17

*Version*  
Wikiversity solution page 95576 revision 1096446 SHA1 f725cb9edb043a3f516fcd037e9ca168cce3936b

**Reading or claim**

~~~~text
The source places the monomial T^m in the monoid difference M_(i+1) minus M_i.
~~~~

**Correction or proposal**

~~~~text
State m in the monoid difference and hence T^m in K[M_(i+1)] minus K[M_i]; disclose the typed correction.
~~~~

**Evidence**

~~~~text
restores_the_exponent_and_monomial_to_their_correct_ambient_objects
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-CORR-0059 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L81)

## AGC-CORR-0072

**Reported** · source\_equation\_omission

worksheet\_solution\_22\_10

*Version*  
Wikiversity solution page 168408 revision 1067981 SHA1 8b1009347c95ffe405e74b0cfb2961b7f264d5c9

**Reading or claim**

~~~~text
The source calls 2a(X-a)+2b(Y-b) and its simplified form a tangent-line equation but prints neither expression equal to zero.
~~~~

**Correction or proposal**

~~~~text
Render 2a(X-a)+2b(Y-b)=0 and equivalently aX+bY-1=0; disclose the restored equality.
~~~~

**Evidence**

~~~~text
turns_the_printed_linear_expression_into_the_claimed_tangent_line_equation
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-CORR-0072 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L94)

## AGC-CORR-0081

**Reported** · source\_degree\_bound\_and\_cancellation\_error

worksheet\_solution\_23\_4

*Version*  
Wikiversity solution page 95515 revision 1090216 SHA1 ff517116601591c109925dcf590b9f084f006e99

**Reading or claim**

~~~~text
The source says FG has monomials of degree below m when the needed bound is below n and does not isolate a lowest homogeneous component to rule out cancellation; its prose also invokes a homomorphism theorem without clarifying that multiplication by F is an S-module map rather than a ring map.
~~~~

**Correction or proposal**

~~~~text
Let q be the lowest degree of G; use the nonzero component F_m G_q of degree m+q below n and the quotient-module universal property; disclose both repairs.
~~~~

**Evidence**

~~~~text
proves_injectivity_with_the_correct_degree_bound_and_algebraic_category
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-CORR-0081 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L103)

## AGC-CORR-0082

**Reported** · source\_index\_and\_object\_type\_error

worksheet\_solution\_23\_5

*Version*  
Wikiversity solution page 95541 revision 1096444 SHA1 b38570ced97626358cc493bfa56a140f114e1fdf

**Reading or claim**

~~~~text
After introducing m_1 through m_n the source writes n_j at the inequality; it also denotes the quotient as K[M minus nM_+] as though the complement were a monoid ring.
~~~~

**Correction or proposal**

~~~~text
Correct n_j to m_j; write the quotient by the monomial ideal K[nM_+] and its K-linear monomial basis indexed by M minus nM_+; disclose both changes.
~~~~

**Evidence**

~~~~text
restores_the_indexed_inequality_and_avoids_a_false_monoid_ring_identification
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-CORR-0082 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L104)

## AGC-CORR-0084

**Reported** · source\_missing\_operand

worksheet\_solution\_24\_4

*Version*  
Wikiversity solution page 168447 revision 1068135 SHA1 c7d3afd4c8e56433e1d4b12c4ebb8e10b460bec0

**Reading or claim**

~~~~text
After P not in (T) the source displays a bare not-equal-zero sign without its left operand; the localization argument requires the constant term to be nonzero.
~~~~

**Correction or proposal**

~~~~text
Restore P(0) not equal to 0; state that every denominator maps to a unit in K[[T]] and invoke the localization universal property explicitly.
~~~~

**Evidence**

~~~~text
completes_the_unit_and_localization_argument_without_changing_the_source_solution_boundary
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-CORR-0084 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L106)

## AGC-CORR-0102

**Reported** · source\_line\_classification\_duplication

worksheet\_solution\_26\_4

*Version*  
Wikiversity solution page 21344 revision 1112503 SHA1 82d108d8f5b167d377b1f0a2ec03fa72073786d2

**Reading or claim**

~~~~text
The source says lines through the origin are V(Y-aX) or V(Y), duplicating the a=0 member and omitting the vertical line V(X), even though the next paragraph handles V(X) by symmetry.
~~~~

**Correction or proposal**

~~~~text
Classify them as V(Y-aX) for a in K together with V(X); retain the separate computations for a=0, the vertical line, and a nonzero.
~~~~

**Evidence**

~~~~text
makes_the_case_split_exhaustive_and_nonduplicative_without_changing_the_computed_multiplicities
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-CORR-0102 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L124)

## AGC-CORR-0122

**Reported** · source\_grammar\_number\_mismatch

worksheet\_solution\_28\_10

*Version*  
Wikiversity solution page 21591 revision 1112869 SHA1 85608d2ad2ee8515d39df596af6407dc0270b7f0

**Reading or claim**

~~~~text
The source uses a singular-plural mismatch before naming exactly the single point at infinity (0 1 0).
~~~~

**Correction or proposal**

~~~~text
Translate the mathematically evidenced statement as exactly one point at infinity and disclose the grammatical normalization.
~~~~

**Evidence**

~~~~text
aligns_the_prose_with_the_homogeneous_equation_and_named_point
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-CORR-0122 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L144)

## AGC-CORR-0134

**Reported** · source\_gradient\_component\_order

worksheet\_solution\_30\_3

*Version*  
Wikiversity solution page 21320 revision 1112942 SHA1 215860c3489569cac5d17132ae794a6720380a8d

**Reading or claim**

~~~~text
The solution lists the first partial-derivative vector in implicit Y-X order while the surrounding corpus uses the conventional X-Y order.
~~~~

**Correction or proposal**

~~~~text
Write both gradients in X-Y order as (-3x^2 1) and (-3x^2 2y); retain the identical transversality conclusion.
~~~~

**Evidence**

~~~~text
removes_an_ordering_ambiguity_without_changing_the_linear_independence_test
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-CORR-0134 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L156)

## AGC-CORR-0135

**Reported** · source\_wrong\_localization\_subscript

worksheet\_solution\_30\_4

*Version*  
Wikiversity solution page 21596 revision 1106652 SHA1 1ce667988ed88b94a1a3da789b92451c70a810bc

**Reading or claim**

~~~~text
The middle quotient line changes the local ring K[Y]_(Y) to K[Y]_Y which conventionally inverts Y and cannot represent the local ring at the origin.
~~~~

**Correction or proposal**

~~~~text
Retain K[Y]_(Y) through the quotient by Y^2(1-Y^8) and then use that 1-Y^8 is a unit.
~~~~

**Evidence**

~~~~text
restores_the_local_length_computation_that_yields_intersection_multiplicity_two
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-CORR-0135 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L157)

## AGC-CORR-0009

**Reported** · source\_factor\_coefficient\_typo

worksheet\_solution\_5\_03

*Version*  
Wikiversity solution page 168415 revision 1068012 SHA1 b0589aa0817396e302230b00d084db08a1984928

**Reading or claim**

~~~~text
The source places the leading coefficient a_n inside a product indexed from 1 to n, which would multiply it n times rather than once.
~~~~

**Correction or proposal**

~~~~text
Place a_n once outside both the dehomogenized and rehomogenized products and add an explicit edition note.
~~~~

**Evidence**

~~~~text
restores_intended_factorization
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-CORR-0009 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L13)

## AGC-CORR-0015

**Reported** · source\_proof\_gap

worksheet\_solution\_7\_10

*Version*  
Wikiversity solution page 53310 revision 1113188 SHA1 c6108c0cb765406af4f980d5397acbf234291642

**Reading or claim**

~~~~text
The source compares the Y^2 coefficient immediately after positing a general affine transformation, without first justifying that the translation terms vanish or that normalized defining polynomials agree.
~~~~

**Correction or proposal**

~~~~text
Add an explicit edition note: an affine equivalence sends the unique center to the unique center, so c=f=0; after normalized pullback the defining quadrics coincide, making the coefficient comparison valid.
~~~~

**Evidence**

~~~~text
fills_missing_justification_without_changing_conclusion
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-CORR-0015 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L30)

## AGC-CORR-0019

**Reported** · source\_curve\_referent

worksheet\_solution\_7\_22

*Version*  
Wikiversity solution page 93737 revision 1095499 SHA1 29dd8ab849071bd6ce8d01b4c9d6e0cceb277745

**Reading or claim**

~~~~text
After translating coordinates from X,Y to U,V, the source labels the intermediate parametrization target C even though C denotes the original unshifted curve.
~~~~

**Correction or proposal**

~~~~text
Name the shifted curve tilde C, use it as the intermediate codomain, and add an explicit edition note before shifting the final formulas back to C.
~~~~

**Evidence**

~~~~text
restores_coordinate_referent
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-CORR-0019 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L34)

## AGC-ADAPT-0026

**Editorial** · generator\_clarity

lecture\_12\_spectrum\_injection\_proof

*Version*  
Wikiversity theorem page 18094 revision 1087856 SHA1 9be12a6d245756a845d5103ea341d84ec08adf0e

**Reading or claim**

~~~~text
The source says two distinct homomorphisms differ on a variable although R is presented as a quotient generated by the images of polynomial variables.
~~~~

**Correction or proposal**

~~~~text
Render this as differing on at least one image of a variable so the quotient-generator meaning is explicit; the injection argument is unchanged.
~~~~

**Evidence**

~~~~text
none
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-ADAPT-0026 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L48)

## AGC-ADAPT-0001

**Editorial** · typesetting\_compatibility

lecture\_1\_set\_builder

*Version*  
Our AI-translated Indonesian edition of Wikiversity lecture page 165889 revision 1108084 SHA1 sbohlbklicv2bb3w2dxf1d2h6qa1ogt. The entry concerns our edition, not the source page.

**Reading or claim**

~~~~text
The first translated serialization used \\mathrel{\\middle|}; LuaLaTeX cannot pair \\middle through that nested group.
~~~~

**Correction or proposal**

~~~~text
Serialize the same set-builder bar as \\;\\middle|\\; so both MathML and LuaLaTeX render the unchanged set.
~~~~

**Evidence**

~~~~text
none
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-ADAPT-0001 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L3)

## AGC-CORR-0069

**Editorial** · editorial\_bridge

lecture\_21\_dvr\_characterization\_proof

*Version*  
Wikiversity proof page 15878 revision 1106770 SHA1 a90460d4fd6c0928f6871f3b2a590813e05c6c2d

**Reading or claim**

~~~~text
The proof cites the zero-dimensional nilpotence lemma for R/(f) and immediately translates the conclusion back to R without naming the quotient maximal ideal or the preimage step.
~~~~

**Correction or proposal**

~~~~text
Add a visibly labeled Jembatan edisi identifying m/(f) as the maximal ideal of R/(f) and deriving (m/(f))^N=0 exactly as m^N contained in (f).
~~~~

**Evidence**

~~~~text
makes_the_quotient_application_explicit_without_altering_the_argument
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-CORR-0069 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L91)

## AGC-CORR-0070

**Editorial** · editorial\_bridge

lecture\_21\_nakayama\_generator\_corollary

*Version*  
Wikiversity lecture page 165910 revision 1112312 SHA1 05c51f6e29f6ec12aef400195396ca517924b094; Nakayama pages 20586 revision 975809 SHA1 8901bb72f153ce3db82d903fa384c6b425f8a098 and 20589 revision 1086679 SHA1 c433baa01be4633f4bf88b38fe2c3593c33f38fc

**Reading or claim**

~~~~text
The source states Nakayama's lemma but leaves implicit the generator criterion needed to connect it to embedding dimension and the submitted ideal-generator exercises.
~~~~

**Correction or proposal**

~~~~text
Add a visibly labeled Jembatan edisi: a finite family generates V iff its residue classes generate V/mV over R/m; hence the minimum number of generators is dim_(R/m)(V/mV).
~~~~

**Evidence**

~~~~text
supplies_the_standard_immediate_corollary_needed_for_self_study
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-CORR-0070 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L92)

## AGC-CORR-0068

**Editorial** · editorial\_bridge

lecture\_21\_nilpotence\_proof

*Version*  
Wikiversity proof page 15870 revision 1086502 SHA1 c876e45a56444d50cf7f8395f7e65c510f54495f

**Reading or claim**

~~~~text
The proof invokes an external course lemma asserting that a nonnilpotent element is avoided by some prime ideal without supplying the result or its argument.
~~~~

**Correction or proposal**

~~~~text
Add a visibly labeled Jembatan edisi proving the claim by choosing an ideal maximal among ideals disjoint from {1 f f^2 ...} and showing it is prime; do not attribute the bridge to the source.
~~~~

**Evidence**

~~~~text
makes_the_reader_proof_self_contained_without_changing_the_source_claim
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-CORR-0068 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L90)

## AGC-CORR-0076

**Editorial** · editorial\_scope\_note

lecture\_22\_derivative\_smoothness\_criterion

*Version*  
Wikiversity introduction page 95491 revision 1112315 SHA1 022aa2126153b173a2a4130d097ed4aee13c5664; smooth-point definition page 18158 revision 1090969 SHA1 1337371a8534ef5e8c6034bd483855d9e93f8754

**Reading or claim**

~~~~text
The elementary derivative criterion is introduced after the standing squarefree plane-polynomial premise but could be detached by a reader and mistaken for an unconditional identification with scheme-theoretic smoothness over arbitrary nonperfect fields.
~~~~

**Correction or proposal**

~~~~text
Add a visibly labeled scope note keeping the standing presentation premise attached and expressly declining the unconditional schemes-level identification; do not attribute the note to the source.
~~~~

**Evidence**

~~~~text
prevents_a_scope_category_error_while_preserving_the_course_definition
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-CORR-0076 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L98)

## AGC-CORR-0087

**Editorial** · historical\_pdf\_formula\_drift

lecture\_24\_example\_24\_4

*Version*  
Wikiversity live example page 18305 revision 1103507 SHA1 c57fad7d33fd7f316e704be807aa33293d5c838a; official lecture PDF SHA256 916b8d41a946cdf8ac978112a46e4f6d1dfb6c70fc0efc65a689cb8ff7205df1

**Reading or claim**

~~~~text
The historical PDF prints G=x^2+z^2-1 although its derivative row uses y; the frozen live semantic page correctly has G=y^2+z^2-1.
~~~~

**Correction or proposal**

~~~~text
Use the frozen live y^2 form and disclose the historical PDF drift without changing the authority witness.
~~~~

**Evidence**

~~~~text
keeps_the_cylinder_equations_consistent_with_the_jacobian_and_preserves_the_pdf_as_historical_evidence
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-CORR-0087 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L109)

## AGC-CORR-0116

**Editorial** · editorial\_field\_scope\_note

lecture\_28\_hyperbola\_motivation

*Version*  
Wikiversity lecture page 50734 revision 1052516 SHA1 d037d0173bca4c443e06c7991d830568fa8dc0ea

**Reading or claim**

~~~~text
The geometric claim that cone lines converge to the coordinate axes is Euclidean intuition meaningful over R or C rather than a formal statement over an arbitrary field K.
~~~~

**Correction or proposal**

~~~~text
Label the convergence sentence as real-or-complex geometric intuition and keep the subsequent algebraic construction field-general.
~~~~

**Evidence**

~~~~text
separates_topological_motivation_from_the_algebraic_theorem_scope
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-CORR-0116 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L138)

## AGC-CORR-0120

**Editorial** · editorial\_terminology\_scope\_note

lecture\_28\_remark\_28\_15

*Version*  
Wikiversity lecture page 50734 revision 1052516 SHA1 d037d0173bca4c443e06c7991d830568fa8dc0ea

**Reading or claim**

~~~~text
The source calls every projective genus-one curve elliptic whereas modern terminology normally includes a chosen base point and smoothness is inherited from the paragraph context.
~~~~

**Correction or proposal**

~~~~text
Preserve the source exposition and add a compact note that an elliptic curve in the modern convention includes a chosen base point.
~~~~

**Evidence**

~~~~text
prevents_a_convention_shift_from_being_mistaken_for_new_curve_data
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-CORR-0120 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L142)

## AGC-ADAPT-0010

**Editorial** · accessibility\_description

lecture\_6\_cubic\_image

*Version*  
Our AI-translated Indonesian edition of Wikiversity Lecture 6 revision 1112253 image position for File:Cubic with double point.svg; source caption is empty. The entry concerns our edition, not the source page.

**Reading or claim**

~~~~text
The source provides the image without visible caption text, while an accessible local reader requires a useful alternative description.
~~~~

**Correction or proposal**

~~~~text
Use the literal descriptive file identity and surrounding example as the Indonesian alt text 'Kurva kubik dengan titik ganda'; no mathematical assertion beyond the source context is added.
~~~~

**Evidence**

~~~~text
none
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-ADAPT-0010 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L21)

## AGC-CORR-0010

**Editorial** · source\_notation\_precision

lecture\_6\_rational\_image\_theorem

*Version*  
Wikiversity Lecture 6 revision 1112253; lecture expanded LaTeX SHA-256 94f0263c04479d4cc74de20a705a5f6454a7734b042077460246ed89f8c54a5d

**Reading or claim**

~~~~text
The proof first names a homogeneous ternary polynomial F(U,V,W), then its concluding display writes F(P_1/Q,P_2/Q) with only two arguments without explicitly naming the dehomogenized polynomial.
~~~~

**Correction or proposal**

~~~~text
Define G(X,Y)=F(X,Y,1) and conclude G(P_1/Q,P_2/Q)=0; the homogeneous relation and all substitutions are unchanged.
~~~~

**Evidence**

~~~~text
restores_polynomial_arity_and_notation
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-CORR-0010 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L18)

## AGC-ADAPT-0014

**Editorial** · accessibility\_description

lecture\_7\_empty\_caption\_media

*Version*  
Our AI-translated Indonesian edition of Wikiversity Lecture 7 revision 1057689 image positions. The entry concerns our edition, not the source page.

**Reading or claim**

~~~~text
Source captions are empty except for the historically incorrect portrait caption.
~~~~

**Correction or proposal**

~~~~text
Provide concise Indonesian alternative descriptions grounded in file identities and surrounding source context for all nine positions; record exact per-component rights and separately flag the portrait correction.
~~~~

**Evidence**

~~~~text
none
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-ADAPT-0014 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L29)

## AGC-ADAPT-0019

**Editorial** · notation\_portability

lecture\_8\_definition\_equality

*Version*  
Our AI-translated Indonesian edition of Wikiversity Lecture 8 revision 1051293; source formula at the definition-equality step. The entry concerns our edition, not the source page.

**Reading or claim**

~~~~text
The source uses the TeX macro \\vcentcolon=, which Pandoc's MathML reader and the local PDF engine do not render warning-free.
~~~~

**Correction or proposal**

~~~~text
Render the equivalent portable definition-equality relation := in the Indonesian reader source while preserving the equation and its meaning.
~~~~

**Evidence**

~~~~text
none
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-ADAPT-0019 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L41)

## AGC-ADAPT-0018

**Editorial** · accessibility\_description

lecture\_8\_media\_positions

*Version*  
Our AI-translated Indonesian edition of Wikiversity Lecture 8 revision 1051293 image positions; RIGHTS-unit-08.csv. The entry concerns our edition, not the source page.

**Reading or claim**

~~~~text
The source image positions do not provide sufficient Indonesian alternative text for a standalone reader.
~~~~

**Correction or proposal**

~~~~text
Provide concise Indonesian alternative descriptions grounded in frozen file identities and surrounding source context for all six positions while preserving component attribution and licences.
~~~~

**Evidence**

~~~~text
none
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-ADAPT-0018 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L40)

## AGC-CORR-0020

**Editorial** · source\_precision

lecture\_8\_nonparallel\_lines\_reachable\_segments

*Version*  
Wikiversity page 17540 revision 1112240 SHA1 0fac141e902065dca10b725bbf563c3d0ddfef85

**Reading or claim**

~~~~text
The source says x_1 or y_2 must be sufficiently small but does not state that this means absolute value or give the exact reachable intervals.
~~~~

**Correction or proposal**

~~~~text
Preserve the source statement and add a labelled edition note deriving the exact bounds |x_1| <= d sqrt(1+e^2) and |y_2| <= d by minimization.
~~~~

**Evidence**

~~~~text
quantifies_the_same_reachability_claim
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-CORR-0020 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L37)

## AGC-ADAPT-0011

**Editorial** · format\_adaptation

pdf\_diocles\_cissoid\_float

*Version*  
Our AI-translated Indonesian edition of Unit 6 lecture image authority/assets/Dioklova\_kisoida.png. The entry concerns our edition, not the source page.

**Reading or claim**

~~~~text
The 430 x 793 portrait raster plus its caption exceeds the A4 text height at Pandoc's default image scaling, causing the caption to collide with the page number.
~~~~

**Correction or proposal**

~~~~text
Cap only the generated PDF-stage image at 72 percent of text height; preserve the exact raster, caption, source position, and responsive HTML surface.
~~~~

**Evidence**

~~~~text
none
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-ADAPT-0011 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L22)

## AGC-ADAPT-0002

**Editorial** · format\_adaptation

pdf\_gif\_surfaces

*Version*  
Our AI-translated Indonesian edition of RIGHTS.csv rows br-ak-media-003 and br-ak-media-020. The entry concerns our edition, not the source page.

**Reading or claim**

~~~~text
HTML can preserve the one-frame rational-function GIF and nine-frame Newton cubic GIF; LuaLaTeX rejects GIF graphics.
~~~~

**Correction or proposal**

~~~~text
Keep the exact GIFs in HTML and generate deterministic first-frame PNG companions solely for PDF input.
~~~~

**Evidence**

~~~~text
none
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-ADAPT-0002 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L4)

## AGC-ADAPT-0006

**Editorial** · format\_adaptation

pdf\_hydrant\_float

*Version*  
Our AI-translated Indonesian edition of Unit 4 lecture image authority/assets/Hydrant\_Insel\_Krk\_Kroatien-500.jpg. The entry concerns our edition, not the source page.

**Reading or claim**

~~~~text
The 500 x 1409 portrait raster plus its caption exceeds the A4 text height when Pandoc scales it to the full bounded height.
~~~~

**Correction or proposal**

~~~~text
Cap only the generated PDF-stage image at 72 percent of text height; preserve the exact raster, caption, source position, and responsive HTML surface.
~~~~

**Evidence**

~~~~text
none
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-ADAPT-0006 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L16)

## AGC-ADAPT-0005

**Editorial** · typesetting\_compatibility

pdf\_media\_credit\_kappa

*Version*  
Our AI-translated Indonesian edition of Unit 1 media credit for File:Elliptic curve simple.svg. The entry concerns our edition, not the source page.

**Reading or claim**

~~~~text
The frozen Commons artist string contains a literal Greek kappa; LuaLaTeX's default Latin Modern text font lacks that glyph.
~~~~

**Correction or proposal**

~~~~text
Render only that literal character as the equivalent math-mode kappa in PDF-stage Markdown; canonical Markdown and HTML retain the exact Commons string.
~~~~

**Evidence**

~~~~text
none
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-ADAPT-0005 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L15)

## AGC-ADAPT-0004

**Editorial** · typesetting\_compatibility

pdf\_starred\_exercise\_markers

*Version*  
Our AI-translated Indonesian edition of All translated worksheet headings with source-star markers through Unit 5. The entry concerns our edition, not the source page.

**Reading or claim**

~~~~text
LuaLaTeX's default Latin Modern text and math fonts lack U+2605, causing every literal black-star heading marker to be omitted from the PDF while remaining present in HTML.
~~~~

**Correction or proposal**

~~~~text
Replace each star only in the generated PDF-stage Markdown with the equivalent pifont black-star glyph (ding 72); canonical Markdown and self-contained HTML retain U+2605.
~~~~

**Evidence**

~~~~text
none
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-ADAPT-0004 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L14)

## AGC-ADAPT-0003

**Editorial** · format\_adaptation

pdf\_svg\_surface

*Version*  
Our AI-translated Indonesian edition of RIGHTS.csv row br-ak-media-005. The entry concerns our edition, not the source page.

**Reading or claim**

~~~~text
HTML uses the exact Ellipse.svg original; the local LuaLaTeX svg pipeline lacks the generated PDF intermediary.
~~~~

**Correction or proposal**

~~~~text
Use the frozen Commons 250-pixel PNG thumbnail solely as the PDF companion while retaining the SVG in HTML.
~~~~

**Evidence**

~~~~text
none
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-ADAPT-0003 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L5)

## AGC-ADAPT-0009

**Editorial** · typesetting\_reflow

pdf\_third\_level\_headings\_through\_unit\_6

*Version*  
Our AI-translated Indonesian edition of Cumulative Indonesian reader through Unit 6; source/id-ID/pdf-header.tex. The entry concerns our edition, not the source page.

**Reading or claim**

~~~~text
The effective PDF class styling allowed some third-level headings and adjacent worksheet headings to run into following text in dense transitions.
~~~~

**Correction or proposal**

~~~~text
Force third-level headings to use an explicit block after-skip in the PDF header; canonical heading hierarchy and HTML remain unchanged.
~~~~

**Evidence**

~~~~text
none
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-ADAPT-0009 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L20)

## AGC-ADAPT-0008

**Editorial** · format\_adaptation

pdf\_unit\_6\_cubic\_svg

*Version*  
Our AI-translated Indonesian edition of RIGHTS-unit-06.csv row br-ak-u06-media-002. The entry concerns our edition, not the source page.

**Reading or claim**

~~~~text
HTML preserves the exact public-domain Cubic_with_double_point.svg original; the local LuaLaTeX svg pipeline lacks its generated PDF intermediary.
~~~~

**Correction or proposal**

~~~~text
Use the frozen Commons 500-pixel PNG thumbnail solely as the PDF companion while retaining the SVG in canonical Markdown and HTML.
~~~~

**Evidence**

~~~~text
none
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-ADAPT-0008 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L19)

## AGC-ADAPT-0012

**Editorial** · format\_adaptation

pdf\_unit\_7\_conic\_sections\_svg

*Version*  
Our AI-translated Indonesian edition of RIGHTS-unit-07.csv row br-ak-u07-media-002. The entry concerns our edition, not the source page.

**Reading or claim**

~~~~text
HTML preserves the exact CC BY-SA 3.0 Conic_sections.svg original; the local LuaLaTeX path requires a raster companion.
~~~~

**Correction or proposal**

~~~~text
Use the frozen official Commons 500-pixel PNG thumbnail solely in PDF-stage Markdown while retaining the SVG in canonical Markdown and HTML.
~~~~

**Evidence**

~~~~text
none
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-ADAPT-0012 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L27)

## AGC-ADAPT-0020

**Editorial** · pdf\_attribution\_portability

unit\_08\_commons\_uploader\_name

*Version*  
Our AI-translated Indonesian edition of Commons File:Ellipse tri.png; rights witness in authority/RIGHTS-unit-08.csv. The entry concerns our edition, not the source page.

**Reading or claim**

~~~~text
The exact Commons uploader name דוד שי is Hebrew and is not encodable by the selected PDF font.
~~~~

**Correction or proposal**

~~~~text
Preserve the exact uploader attribution in source and HTML; use the readable Latin transliteration David Shai only in the PDF-stage copy.
~~~~

**Evidence**

~~~~text
none
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-ADAPT-0020 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L42)

## AGC-ADAPT-0013

**Editorial** · format\_adaptation

unit\_7\_animated\_orbit\_media

*Version*  
Our AI-translated Indonesian edition of RIGHTS-unit-07.csv rows br-ak-u07-media-007 through br-ak-u07-media-009. The entry concerns our edition, not the source page.

**Reading or claim**

~~~~text
The three CC BY-SA 2.5 orbit files are animated GIFs; Commons directs automated clients to standard thumbnail sizes and LuaLaTeX cannot consume GIF graphics.
~~~~

**Correction or proposal**

~~~~text
Use official animated 250-pixel Commons GIF thumbnails in the self-contained HTML and deterministic local first-frame PNG companions only in PDF-stage Markdown; preserve original Commons hashes and metadata in the rights rows.
~~~~

**Evidence**

~~~~text
none
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-ADAPT-0013 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L28)

## AGC-ADAPT-0017

**Editorial** · format\_adaptation

unit\_8\_animated\_media

*Version*  
Our AI-translated Indonesian edition of RIGHTS-unit-08.csv rows br-ak-u08-media-001 and br-ak-u08-media-004. The entry concerns our edition, not the source page.

**Reading or claim**

~~~~text
The two CC BY-SA 3.0 GIFs are animated and LuaLaTeX cannot consume GIF graphics.
~~~~

**Correction or proposal**

~~~~text
Preserve the byte-exact animated GIFs in self-contained HTML and use deterministic local first-frame PNG companions only in PDF-stage Markdown.
~~~~

**Evidence**

~~~~text
none
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-ADAPT-0017 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L39)

## AGC-ADAPT-0016

**Editorial** · terminology\_evidence

units\_1\_7\_field\_and\_quotient\_ring

*Version*  
Our AI-translated Indonesian edition of Indonesian terminology QA report SHA-256 379478bd8ad2cfb82a2df22208b51a63c438b1cc0d86bec46d43f7573ed6d1f9; manifest SHA-256 ee90cac811cf13acb7db45fa067e404b8a474c12518a37d2b693edf8fc133a36; DOI 10.29244/jmap.16.2.13-26 and DOI 10.20956/jmsk.v11i1.3431. The entry concerns our edition, not the source page.

**Reading or claim**

~~~~text
The representative Indonesian algebraic-curve and commutative-algebra papers use lapangan rather than medan; the commutative-algebra paper explicitly uses gelanggang faktor for quotient rings.
~~~~

**Correction or proposal**

~~~~text
Replace 117 standalone field-term occurrences with lapangan and 22 quotient-ring occurrences with gelanggang faktor across the frozen Unit 1-7 source set; preserve all formulas, identifiers, links, ordering, and mathematical claims.
~~~~

**Evidence**

~~~~text
none
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-ADAPT-0016 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L36)

## AGC-ADAPT-0024

**Editorial** · notation\_parenthesization

worksheet\_11\_exercise\_11\_19

*Version*  
Wikiversity exercise page 53513 revision 1112377 SHA1 52ba908bf6aa7020c5ecce2066d203ba14740aed

**Reading or claim**

~~~~text
The source prints +a outside the quotient denominator in the proposed coordinate-ring expression.
~~~~

**Correction or proposal**

~~~~text
Add parentheses so the denominator is the sum of the Frobenius ideal and a; disclose the typography normalization in an edition note.
~~~~

**Evidence**

~~~~text
none
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-ADAPT-0024 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L46)

## AGC-CORR-0094

**Editorial** · editorial\_field\_scope\_note

worksheet\_25\_exercise\_6

*Version*  
Wikiversity exercise page 21106 revision 1112458 SHA1 cdead97508bad8241931c6a923332be04abd67a2

**Reading or claim**

~~~~text
The cardioid task names a geometric curve and tangent parameter but supplies no base field; the intended real-curve reading is not explicit and the displayed point and tangent computation degenerate in characteristic 2.
~~~~

**Correction or proposal**

~~~~text
State that the reader uses the real characteristic-zero geometric interpretation for this task; do not attribute that scope sentence to the source.
~~~~

**Evidence**

~~~~text
binds_the_geometric_cardioid_and_tangent_parameter_to_a_coherent_field_context
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-CORR-0094 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L116)

## AGC-CORR-0103

**Editorial** · editorial\_geometric\_scope\_note

worksheet\_26\_exercise\_7

*Version*  
Wikiversity exercise page 21124 revision 1112507 SHA1 f9e86980c977ccaabc6f94b4e45d9584acdffc43

**Reading or claim**

~~~~text
The task calls D a circle with center (0,r) and radius r but gives no base field or positivity condition, so its geometric language and case split are underdetermined and r=0 is degenerate.
~~~~

**Correction or proposal**

~~~~text
State that the reader uses the real geometric interpretation with r>0; preserve the parameter-dependent tangency cases for the requested computation.
~~~~

**Evidence**

~~~~text
binds_circle_and_radius_to_a_coherent_real_nondegenerate_geometry
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-CORR-0103 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L125)

## AGC-CORR-0121

**Editorial** · editorial\_case\_scope\_note

worksheet\_28\_exercise\_3

*Version*  
Wikiversity exercise page frozen in Unit 28 worksheet closure; worksheet page 50763 revision 793497 SHA1 7ee8f07ea803541b23e8e1fa686c7b2c17e6f67a

**Reading or claim**

~~~~text
The source deliberately quantifies over every integer n; fiber behavior differs for n=0 negative n and characteristic dividing absolute n.
~~~~

**Correction or proposal**

~~~~text
Retain n in Z and explicitly require the solver to distinguish those cases rather than silently imposing n positive or characteristic zero.
~~~~

**Evidence**

~~~~text
preserves_the_full_source_quantifier_and_the_distinct_morphism_fibers
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-CORR-0121 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L143)

## AGC-CORR-0002

**Editorial** · derivative\_fidelity\_fix

worksheet\_2\_exercise\_2\_16

*Version*  
Our AI-translated Indonesian edition of Wikiversity Worksheet 2 revision 1062654; expanded LaTeX SHA-256 1f3568806f039cdcd7761b7cc21c904ce43daa7636ef31455925b38281b19a64. The entry concerns our edition, not the source page.

**Reading or claim**

~~~~text
The draft Indonesian identity serialized F(X^2+Y^2+1), which denotes function evaluation rather than the source product F multiplied by X^2+Y^2+1.
~~~~

**Correction or proposal**

~~~~text
Restore the explicit multiplication as F\cdot(X^2+Y^2+1) in the exercise and its frozen public solution.
~~~~

**Evidence**

~~~~text
restores_source_semantics
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-CORR-0002 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L6)

## AGC-CORR-0003

**Editorial** · derivative\_fidelity\_fix

worksheet\_2\_exercise\_2\_21

*Version*  
Our AI-translated Indonesian edition of Wikiversity Worksheet 2 revision 1062654; expanded LaTeX SHA-256 1f3568806f039cdcd7761b7cc21c904ce43daa7636ef31455925b38281b19a64. The entry concerns our edition, not the source page.

**Reading or claim**

~~~~text
The draft Indonesian ideal-power formula contained an extraneous comma in the exponent serialization.
~~~~

**Correction or proposal**

~~~~text
Replace the malformed exponent with \widetilde{\mathfrak a}^{\,n}, preserving the source identity \mathfrak a^nS=\widetilde{\mathfrak a}^n.
~~~~

**Evidence**

~~~~text
restores_source_semantics
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-CORR-0003 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L7)

## AGC-CORR-0018

**Editorial** · derivative\_link\_omission

worksheet\_7\_exercise\_7\_27

*Version*  
Our AI-translated Indonesian edition of Wikiversity exercise page 18912 revision 858073 SHA1 f2c87ca0352ad2e84c7b0136d1816156cd581489. The entry concerns our edition, not the source page.

**Reading or claim**

~~~~text
The first Indonesian draft rendered 'various real quadrics' as plain text and omitted the source's semantic link to the exact real-classification example that defines the requested cases.
~~~~

**Correction or proposal**

~~~~text
Restore the direct classification link around the Indonesian phrase without changing exercise prose or mathematics.
~~~~

**Evidence**

~~~~text
restores_source_referent
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-CORR-0018 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L33)

## AGC-ADAPT-0022

**Editorial** · type\_correspondence\_clarity

worksheet\_solution\_10\_17

*Version*  
Wikiversity solution page 140640 revision 743216 SHA1 645850e5fecf8070bedbcc98ff412c1ba55c2f2b

**Reading or claim**

~~~~text
The source moves from prime ideals of R/a to prime ideals of R containing a without naming the quotient correspondence.
~~~~

**Correction or proposal**

~~~~text
State the standard quotient-ring prime-ideal correspondence explicitly so the displayed intersection is type-clear; the equality and proof route are unchanged.
~~~~

**Evidence**

~~~~text
none
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-ADAPT-0022 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L44)

## AGC-ADAPT-0021

**Editorial** · notation\_clarity

worksheet\_solution\_10\_6

*Version*  
Wikiversity solution page 168416 revision 1068028 SHA1 ffd73f9cb31684103b33ed555d18ddedb77932dd

**Reading or claim**

~~~~text
The source serialization writes R/ I intersection J without grouping and likewise leaves the sum quotient visually ambiguous.
~~~~

**Correction or proposal**

~~~~text
Render the intended quotient rings as R/(I intersection J) and R/(I+J); the maps and exact-sequence claim are unchanged.
~~~~

**Evidence**

~~~~text
none
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-ADAPT-0021 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L43)

## AGC-CORR-0027

**Editorial** · translation\_tex\_typo

worksheet\_solution\_10\_6

*Version*  
Our AI-translated Indonesian edition of Indonesian worksheet-10-solutions.md protected-surface QA before the Unit 12 release. The entry concerns our edition, not the source page.

**Reading or claim**

~~~~text
The translated display accidentally serialized the spacing command as literal math letters `quad` in a membership statement.
~~~~

**Correction or proposal**

~~~~text
Restore the intended TeX spacing command `\\quad`; variables, memberships, equality, and proof meaning are unchanged.
~~~~

**Evidence**

~~~~text
restores_intended_math_typesetting
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-CORR-0027 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L49)

## AGC-CORR-0030

**Editorial** · source\_proof\_precision

worksheet\_solution\_13\_20

*Version*  
Wikiversity solution page 73535 revision 1095814 SHA1 528afe6d775f451b4ecb2f3a06f0953cc05aa145

**Reading or claim**

~~~~text
The source chooses p-adic exponents i and j with i+j=n although p^n dividing e(e-1) only directly gives a lower bound unless representatives are normalized further.
~~~~

**Correction or proposal**

~~~~text
Use the equivalent coprimality argument: p cannot divide both e and e-1 so p^n divides one factor; disclose the source valuation form.
~~~~

**Evidence**

~~~~text
same_conclusion_with_rigorous_divisibility_step
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-CORR-0030 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L52)

## AGC-CORR-0001

**Editorial** · source\_precision

worksheet\_solution\_1\_13

*Version*  
Wikiversity page 94816 revision 1096436 SHA1 f7f3c55fbba6565f1c11130f18b21323134a45ce

**Reading or claim**

~~~~text
The displayed quadratic factor begins with -x^2 but the next sentence calls that displayed factor monic.
~~~~

**Correction or proposal**

~~~~text
The Indonesian solution says that after multiplication by -1 the quadratic factor is monic; all displayed factors and the root argument remain unchanged.
~~~~

**Evidence**

~~~~text
semantic_clarification_only
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-CORR-0001 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L2)

## AGC-CORR-0004

**Editorial** · source\_precision

worksheet\_solution\_2\_09

*Version*  
Wikiversity page 90694 revision 1096689 SHA1 067bf0a2f36c434eb3666e61a8da67be431ca96c

**Reading or claim**

~~~~text
The source says both sides are positive on [-1,1], although each side is zero at an endpoint.
~~~~

**Correction or proposal**

~~~~text
The Indonesian solution says both sides are nonnegative on the interval; the displayed inequality and squaring argument are unchanged.
~~~~

**Evidence**

~~~~text
semantic_clarification_only
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-CORR-0004 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L8)

## AGC-ADAPT-0007

**Editorial** · typesetting\_compatibility

worksheet\_solution\_2\_16\_mathml

*Version*  
Our AI-translated Indonesian edition of Wikiversity public solution page 94378 revision 1112335 SHA1 f8cdee48d06320bcc5057014a26369e727c364f1; Indonesian Worksheet 2 solution source. The entry concerns our edition, not the source page.

**Reading or claim**

~~~~text
The semantically correct plain-TeX fraction form {1\over X^2+Y^2+1} is accepted by LuaLaTeX but rejected by Pandoc's TeX-to-MathML converter, leaving one display as raw TeX in HTML.
~~~~

**Correction or proposal**

~~~~text
Serialize the identical fraction as \frac{1}{X^2+Y^2+1}, which converts to MathML and preserves the PDF mathematics.
~~~~

**Evidence**

~~~~text
none
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-ADAPT-0007 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L17)

## AGC-ADAPT-0015

**Editorial** · terminology\_precision

worksheet\_solution\_7\_10\_infinite\_descent

*Version*  
Our AI-translated Indonesian edition of Wikiversity solution page 53310 revision 1113188 uses Absteigende Induktion. The entry concerns our edition, not the source page.

**Reading or claim**

~~~~text
The literal draft wording 'induksi menurun' is not the standard Indonesian name for the number-theoretic proof method used.
~~~~

**Correction or proposal**

~~~~text
Render the method as 'argumen penurunan tak hingga' while preserving every divisibility step.
~~~~

**Evidence**

~~~~text
none
~~~~

[Source](../../SOURCES.md#src-23a2f4afa6955e) · AGC-ADAPT-0015 · [Original passage or record](https://github.com/KokunoYumeto/algebraic-geometry-bridge-id/blob/e331b0add51a05adf32608c636d9331b773ccc12/00_control/CORRECTIONS.csv#L35)
