# CLP-3 · Multivariable Calculus

Joel Feldman, Andrew Rechnitzer and Elyse Yeager

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

120 proposed

## CLP3-SRC-0001

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/clp\_3\_mc\_problems.tex:160 \[clp3.problembook.root; LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
Section title misspells “Differential” as “Diferential”. Evidence: The active source heading reads “A First Look at Partial Diferential Equations”; standard English spelling is “Differential”.
~~~~

**Correction or proposal**

~~~~text
Correct upstream heading to “A First Look at Partial Differential Equations”; Indonesian target explicitly renders it as “Sekilas tentang Persamaan Diferensial Parsial”.
~~~~

**Evidence**

~~~~text
inherited_source_spelling_defect; severity=low; unit=clp3.problembook.root; surfaces=LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0001

## CLP3-SRC-0069

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s2.4.tex:238 \[clp3.problembook.prob\_s2.4; LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
A long solution truncates the word 'text' in a CLP-3 reference. Evidence: The source reads 'in the CLP-3 tex, gives'.
~~~~

**Correction or proposal**

~~~~text
Replace 'tex' with 'text'. The Indonesian target naturally renders 'teks CLP-3'.
~~~~

**Evidence**

~~~~text
inherited_source_truncated_word; severity=low; unit=clp3.problembook.prob_s2.4; surfaces=LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0069

## CLP3-SRC-0213

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s3.2.tex:1389 \[clp3.problembook.prob\_s3.2; LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The direction word 'left' is misspelled as 'leflt'. Evidence: This typo occurs only on the maintained LaTeX surface; the paired PreTeXt source does not reproduce it.
~~~~

**Correction or proposal**

~~~~text
Correct 'leflt' to 'left'. The Indonesian LaTeX target says 'gambar kiri'.
~~~~

**Evidence**

~~~~text
inherited_latex_spelling_defect; severity=low; unit=clp3.problembook.prob_s3.2; surfaces=LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0213

## CLP3-SRC-0253

**Proposed** · corrected\_in\_target\_not\_reported

latex/problembook/problems/prob\_s3.5.tex:345 \[clp3.problembook.prob\_s3.5; LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The LaTeX-only phrase 'The figure of the left below' uses the wrong preposition. Evidence: The paired PreTeXt surface has the grammatical but layout-specific phrase 'The top figure below'.
~~~~

**Correction or proposal**

~~~~text
Replace the LaTeX wording with 'The figure on the left below'. The Indonesian LaTeX target uses 'gambar kiri di bawah'.
~~~~

**Evidence**

~~~~text
inherited_latex_grammar_defect; severity=low; unit=clp3.problembook.prob_s3.5; surfaces=LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0253

## CLP3-SRC-0194

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp3\_integrals.tex:4499,4501,4504 \[clp3.section.sec\_int\_2d\_applications; LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
An active LaTeX-only remark repeatedly spells cardioid as 'Cardoid/cardiod'. Evidence: The analogous PreTeXt material is inside an XML comment and is not active reader content, but the LaTeX remark is active.
~~~~

**Correction or proposal**

~~~~text
Correct the active occurrences to 'Cardioid/cardioid'. The Indonesian LaTeX target uses 'Kardioid/kardioid'.
~~~~

**Evidence**

~~~~text
inherited_latex_repeated_spelling_defect; severity=low; unit=clp3.section.sec_int_2d_applications; surfaces=LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0194

## CLP3-SRC-0191

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp3\_integrals.tex:4790 \[clp3.section.sec\_surface\_area; LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The geometric interpretation says 'which corresponds the f being almost constant'. Evidence: The verb 'corresponds' requires 'to' before the following gerund phrase.
~~~~

**Correction or proposal**

~~~~text
Insert 'to'. The Indonesian LaTeX target renders the intended implication naturally.
~~~~

**Evidence**

~~~~text
inherited_latex_missing_preposition; severity=low; unit=clp3.section.sec_surface_area; surfaces=LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0191

## CLP3-SRC-0011

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_3d\_geometry.tex:2309 \[clp3.section.sec\_planes\_3d; LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The opening derivation for a plane incorrectly says that an arbitrary point is on the line. Evidence: The surrounding paragraph, normal-vector argument, and paired PreTeXt source all concern a point on the plane; “line” is inconsistent with the defined object.
~~~~

**Correction or proposal**

~~~~text
Change “on the line” to “on the plane”. The Indonesian LaTeX target uses “pada bidang”, matching the paired PreTeXt source.
~~~~

**Evidence**

~~~~text
inherited_source_semantic_noun_defect; severity=medium; unit=clp3.section.sec_planes_3d; surfaces=LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0011

## CLP3-SRC-0087

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_partial\_derivs.tex:3744 \[clp3.section.sec\_linear\_approximations; LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
Two numerical quantities are joined directly to the unit abbreviation cm. Evidence: The LaTeX source reads '$a=10.1$cm and $b=19.8$cm', without spacing between each closed math span and its unit.
~~~~

**Correction or proposal**

~~~~text
Insert appropriate nonbreaking spacing before both unit abbreviations. The Indonesian LaTeX target supplies the spacing without changing either value.
~~~~

**Evidence**

~~~~text
inherited_source_unit_spacing_defect; severity=low; unit=clp3.section.sec_linear_approximations; surfaces=LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0087

## CLP3-SRC-0109

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_partial\_derivs.tex:5308 \[clp3.section.sec\_pde; LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
A closing footnote brace is joined directly to the following word. Evidence: The source has no whitespace between the completed footnote command and reader-facing 'partial'.
~~~~

**Correction or proposal**

~~~~text
Insert a space after the footnote command. The Indonesian LaTeX target supplies reader-facing whitespace without changing TeX topology.
~~~~

**Evidence**

~~~~text
inherited_source_missing_whitespace; severity=low; unit=clp3.section.sec_pde; surfaces=LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0109

## CLP3-SRC-0132

**Proposed** · corrected\_in\_target\_not\_reported

latex/textbook/clp\_partial\_derivs.tex:6242,6250 \[clp3.section.sec\_max; LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
Two LaTeX quotations open with paired backticks but close with a straight double-quote character. Evidence: The source contains the endings 'best\' and 'error\'; the paired PreTeXt q elements are structurally balanced.
~~~~

**Correction or proposal**

~~~~text
Replace each straight double-quote with the matching TeX closing apostrophes. The Indonesian LaTeX target uses balanced reader-facing quotation marks.
~~~~

**Evidence**

~~~~text
inherited_cross_surface_quote_delimiter_defect; severity=low; unit=clp3.section.sec_max; surfaces=LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0132

## CLP3-SRC-0004

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s1.2.ptx:1866,1869;latex/problembook/problems/prob\_s1.2.tex:1618-1619 \[clp3.problembook.prob\_s1.2; PreTeXt\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The PreTeXt cube-diagonal solution has a duplicated or and gives 5.26 degrees instead of 35.26 degrees; the paired LaTeX source supplies the correct tokens. Evidence: PreTeXt reads 2 or 0 or or -2 and approximately 5.26 degrees. The LaTeX surface reads 2 or 0 or -2 and approximately 35.26 degrees; arccos(2/sqrt(6)) is approximately 35.26 degrees.
~~~~

**Correction or proposal**

~~~~text
Remove the duplicate or and change 5.26 degrees to 35.26 degrees in the PreTeXt source. The Indonesian PreTeXt target applies both paired-source-verified corrections.
~~~~

**Evidence**

~~~~text
inherited_source_pretext_formula_defects; severity=high; unit=clp3.problembook.prob_s1.2; surfaces=PreTeXt
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0004

## CLP3-SRC-0006

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s1.2.ptx:317,474,1318,2162;latex/problembook/problems/prob\_s1.2.tex:270,427

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
Section 1.2 problem solutions contain two inconsistent mathematical symbols and two unmarked answer lists. Evidence: A solution redefines the exercise's vector b as a; a scalar dot-product result is written as the zero vector; and two answer lists omit letter markers although their statements use parts (a)-(c). Paired context confirms b and scalar 0.
~~~~

**Correction or proposal**

~~~~text
Use b rather than a, scalar 0 rather than the zero vector, and explicit letter markers for the two answer lists. The Indonesian targets apply and deterministically validate these corrections.
~~~~

**Evidence**

~~~~text
inherited_source_symbol_scalar_and_list_markup_defects; severity=medium; unit=clp3.problembook.prob_s1.2; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0006

## CLP3-SRC-0002

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s1.2.ptx:543,410,447,758-759,766-767,1858,1912-1913,1963,1972,1997,1999,2190,2197;latex/problembook/problems/prob\_s1.2.tex:489,365,403,691-692,698-699,1602-1603,1611,1656-1657,1707,1716,1739,1741,1907,1913 \[clp3.problembook.prob\_s1.2; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
Section 1.2 contains a bounded cluster of high-confidence spelling and grammar defects. Evidence: Exact source forms include statment; base time its height; isoceles; line segement; one the cube diagonals; which remain ... remains of the surface ... ),we; directionn; This forces acts; The direction of motion [vector]; direction vector in perpendicular [vector]; and quadilateral.
~~~~

**Correction or proposal**

~~~~text
Correct to statement; base times its height; isosceles; line segment; one of the cube diagonals; which remains ... remains on the surface ... ), we; direction; This force acts; The direction of motion is [vector]; direction vector is perpendicular to [vector]; and quadrilateral. Indonesian targets render the intended meaning explicitly.
~~~~

**Evidence**

~~~~text
inherited_source_prose_defect_cluster; severity=low; unit=clp3.problembook.prob_s1.2; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0002

## CLP3-SRC-0003

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s1.2.ptx:767;latex/problembook/problems/prob\_s1.2.tex:699 \[clp3.problembook.prob\_s1.2; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The second circumcircle projection explanation names P_A where the construction and following formula require P_B. Evidence: The sentence describes the midpoint of OB and is followed by proj_OB(OC)=OP_B=(b/2,c/2), so P_A is inconsistent with both geometry and the adjacent formula.
~~~~

**Correction or proposal**

~~~~text
Change That is P_A is (b/2,c/2) to That is, P_B is (b/2,c/2). Both Indonesian targets apply and disclose this correction.
~~~~

**Evidence**

~~~~text
inherited_source_semantic_label_defect; severity=medium; unit=clp3.problembook.prob_s1.2; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0003

## CLP3-SRC-0007

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s1.3.ptx:27,75 \[clp3.problembook.prob\_s1.3; PreTeXt\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
Two Section 1.3 sentences use singular equation with plural determiners. Evidence: The source reads “these equation describe” and “in both equation”; both contexts refer to two parametric equations.
~~~~

**Correction or proposal**

~~~~text
Use “these equations describe” and “in both equations”. The Indonesian target renders both plurals explicitly as “kedua persamaan”.
~~~~

**Evidence**

~~~~text
inherited_source_grammar_defect_cluster; severity=low; unit=clp3.problembook.prob_s1.3; surfaces=PreTeXt
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0007

## CLP3-SRC-0015

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s1.5.ptx:1061 \[clp3.problembook.prob\_s1.5; PreTeXt\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
A Section 1.5 solution uses singular “vector” after the plural demonstrative “These two”. Evidence: The source reads “These two vector are perpendicular”; the subject refers to two vectors.
~~~~

**Correction or proposal**

~~~~text
Change “vector” to “vectors”. The Indonesian target renders the sentence grammatically as “Kedua vektor ini saling tegak lurus”.
~~~~

**Evidence**

~~~~text
inherited_source_grammar_defect; severity=low; unit=clp3.problembook.prob_s1.5; surfaces=PreTeXt
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0015

## CLP3-SRC-0022

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s1.6.ptx:11-13,179;hint-containing-'detemine' \[clp3.problembook.prob\_s1.6; PreTeXt\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
Three Section 1.6 problem-book sentences contain subject-verb, omitted-word, or spelling defects. Evidence: A singular gerund phrase is paired with “are essential ingredients”; “as” is missing from “Give the position of P a function of theta”; and “determine” is misspelled “detemine”.
~~~~

**Correction or proposal**

~~~~text
Correct the agreement, insert “as”, and correct the spelling. The Indonesian target renders all three idiomatically.
~~~~

**Evidence**

~~~~text
inherited_source_grammar_defect_cluster; severity=low; unit=clp3.problembook.prob_s1.6; surfaces=PreTeXt
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0022

## CLP3-SRC-0028

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s1.7.ptx:158 \[clp3.problembook.prob\_s1.7; PreTeXt\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source uses the nonstandard plural 'sketchs'. Evidence: The reader-facing spelling is ungrammatical English.
~~~~

**Correction or proposal**

~~~~text
Use 'sketches'. The Indonesian target renders the intended noun as 'sketsa'.
~~~~

**Evidence**

~~~~text
inherited_source_spelling_defect; severity=low; unit=clp3.problembook.prob_s1.7; surfaces=PreTeXt
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0028

## CLP3-SRC-0030

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s1.7.ptx:474-476 \[clp3.problembook.prob\_s1.7; PreTeXt\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
A solution repeats 'sketchs' and contains a sentence fragment missing its verb. Evidence: The phrase 'The sketch on the right of the full surface' has no predicate.
~~~~

**Correction or proposal**

~~~~text
Use 'sketches' and supply the intended grammatical relation. The Indonesian target describes the figures unambiguously without changing their content.
~~~~

**Evidence**

~~~~text
inherited_source_grammar_and_spelling_defect; severity=low; unit=clp3.problembook.prob_s1.7; surfaces=PreTeXt
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0030

## CLP3-SRC-0031

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s1.7.ptx:504 \[clp3.problembook.prob\_s1.7; PreTeXt\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source spells 'yz-plane' as 'yz-pane'. Evidence: The misspelling occurs in reader-facing prose describing a coordinate plane.
~~~~

**Correction or proposal**

~~~~text
Replace 'yz-pane' with 'yz-plane'. The Indonesian target renders the intended term as 'bidang yz'.
~~~~

**Evidence**

~~~~text
inherited_source_plane_name_typo; severity=low; unit=clp3.problembook.prob_s1.7; surfaces=PreTeXt
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0031

## CLP3-SRC-0032

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s1.7.ptx:736 \[clp3.problembook.prob\_s1.7; PreTeXt\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source misspells 'opening' as 'openning'. Evidence: The typo occurs in a surface-catalogue answer.
~~~~

**Correction or proposal**

~~~~text
Replace 'openning' with 'opening'. The Indonesian target is grammatical.
~~~~

**Evidence**

~~~~text
inherited_source_spelling_defect; severity=low; unit=clp3.problembook.prob_s1.7; surfaces=PreTeXt
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0032

## CLP3-SRC-0033

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s1.7.ptx:771 \[clp3.problembook.prob\_s1.7; PreTeXt\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
A paragraph ends with the dangling word 'Its'. Evidence: No predicate or recoverable semantic content follows the possessive fragment.
~~~~

**Correction or proposal**

~~~~text
Delete or complete the fragment after checking authorial intent. The Indonesian target omits only the semantically empty fragment.
~~~~

**Evidence**

~~~~text
inherited_source_dangling_fragment; severity=medium; unit=clp3.problembook.prob_s1.7; surfaces=PreTeXt
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0033

## CLP3-SRC-0035

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s1.7.ptx:947 \[clp3.problembook.prob\_s1.7; PreTeXt\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source misspells 'exactly' as 'eactly'. Evidence: The typo occurs in the final surface-equation solution.
~~~~

**Correction or proposal**

~~~~text
Replace 'eactly' with 'exactly'. The Indonesian target is grammatical.
~~~~

**Evidence**

~~~~text
inherited_source_spelling_defect; severity=low; unit=clp3.problembook.prob_s1.7; surfaces=PreTeXt
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0035

## CLP3-SRC-0040

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.1.ptx:184,187 \[clp3.problembook.prob\_s2.1; PreTeXt\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
A polar-coordinate bounding solution twice writes 'It smallest value'. Evidence: The possessive pronoun 'Its' is required in both occurrences.
~~~~

**Correction or proposal**

~~~~text
Replace 'It' with 'Its' twice. The Indonesian target is grammatical; values and formulas are unchanged.
~~~~

**Evidence**

~~~~text
inherited_source_pronoun_typo; severity=low; unit=clp3.problembook.prob_s2.1; surfaces=PreTeXt
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0040

## CLP3-SRC-0038

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.1.ptx:37-41 \[clp3.problembook.prob\_s2.1; PreTeXt\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
A conceptual-exercise solution omits an auxiliary or modal verb. Evidence: The clause 'we can guarantee that f(x,y) be very close' is ungrammatical English.
~~~~

**Correction or proposal**

~~~~text
Use 'will be' or another contextually correct modal construction. The Indonesian target is grammatical and preserves the assertion.
~~~~

**Evidence**

~~~~text
inherited_source_grammar_defect; severity=low; unit=clp3.problembook.prob_s2.1; surfaces=PreTeXt
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0038

## CLP3-SRC-0039

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.1.ptx:44-45 \[clp3.problembook.prob\_s2.1; PreTeXt\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
A solution twice forms an informal plural of an ordered pair with possessive punctuation. Evidence: The source writes '(x,y)'s' twice when referring to multiple ordered pairs.
~~~~

**Correction or proposal**

~~~~text
Rewrite as 'ordered pairs (x,y)' or an equivalent grammatical plural. The Indonesian target expresses the intended plural reference.
~~~~

**Evidence**

~~~~text
inherited_source_plural_punctuation_defect; severity=low; unit=clp3.problembook.prob_s2.1; surfaces=PreTeXt
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0039

## CLP3-SRC-0155

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.10.ptx:1242;latex/problembook/problems/prob\_s2.10.tex:1071-1078 \[clp3.problembook.prob\_s2.10; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
A substitution instruction cites equation (E3), but the displayed substitution uses the sphere constraint (E4). Evidence: The same wrong prose reference appears on both maintained source surfaces.
~~~~

**Correction or proposal**

~~~~text
Change the prose reference from (E3) to (E4). Both Indonesian targets preserve the labels while reporting the defect.
~~~~

**Evidence**

~~~~text
inherited_source_equation_reference_defect; severity=high; unit=clp3.problembook.prob_s2.10; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0155

## CLP3-SRC-0156

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.10.ptx:1631-1633 \[clp3.problembook.prob\_s2.10; PreTeXt\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
A displayed temperature definition is followed immediately by 'Find the hottest' without sentence-ending punctuation. Evidence: The display closes the definition and the following imperative begins a new sentence.
~~~~

**Correction or proposal**

~~~~text
Add sentence-ending punctuation after the display. The Indonesian target supplies a reader-facing sentence boundary.
~~~~

**Evidence**

~~~~text
inherited_source_missing_sentence_separator; severity=low; unit=clp3.problembook.prob_s2.10; surfaces=PreTeXt
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0156

## CLP3-SRC-0157

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.10.ptx:1642-1646;latex/problembook/problems/prob\_s2.10.tex:1404,1417-1421 \[clp3.problembook.prob\_s2.10; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
A task asking for hottest and coldest temperatures says only to minimize the temperature and calls all candidates minimizing variables. Evidence: Both extrema must be considered; the same one-sided wording occurs on both maintained sources.
~~~~

**Correction or proposal**

~~~~text
Refer to maximizing and minimizing variables or simply extrema candidates. Both Indonesian targets use neutral extrema wording; formulas and values are unchanged.
~~~~

**Evidence**

~~~~text
inherited_source_optimization_direction_defect; severity=high; unit=clp3.problembook.prob_s2.10; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0157

## CLP3-SRC-0158

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.10.ptx:1719-1721;pretext asset pfigs/inscSpher;latex/problembook/problems/prob\_s2.10.tex:1459-1463,1475-1480;latex asset inscSpher.pdf \[clp3.problembook.prob\_s2.10; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
A region bounded by an elliptic paraboloid is called a hemisphere and uses an asset named inscSpher. Evidence: The same prose/asset mismatch occurs on both maintained sources; the defining boundary is an elliptic paraboloid.
~~~~

**Correction or proposal**

~~~~text
Call the surface a paraboloid and review the figure/asset for geometric consistency. Both Indonesian prose surfaces use the mathematically defined surface while preserving asset references.
~~~~

**Evidence**

~~~~text
inherited_source_geometry_asset_mismatch; severity=high; unit=clp3.problembook.prob_s2.10; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0158

## CLP3-SRC-0159

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.10.ptx:1727;latex/problembook/problems/prob\_s2.10.tex:1482-1486 \[clp3.problembook.prob\_s2.10; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
A maximum-volume box derivation calls x,y,z 'the minimizing variables'. Evidence: The same wording precedes a maximizing Lagrange system on both maintained sources.
~~~~

**Correction or proposal**

~~~~text
Change 'minimizing' to 'maximizing'. Both Indonesian targets render the intended maximizers.
~~~~

**Evidence**

~~~~text
inherited_source_maximizer_wording_defect; severity=medium; unit=clp3.problembook.prob_s2.10; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0159

## CLP3-SRC-0146

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.10.ptx:1749,1912;latex/problembook/problems/prob\_s2.10.tex:1502,1648 \[clp3.problembook.prob\_s2.10; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
Two substitution instructions write the preposition 'into' as 'in to'. Evidence: Both maintained sources contain the same spacing error in substitution instructions.
~~~~

**Correction or proposal**

~~~~text
Join 'in to' as 'into'. Both Indonesian targets render both instructions naturally.
~~~~

**Evidence**

~~~~text
inherited_source_spacing_defect; severity=low; unit=clp3.problembook.prob_s2.10; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0146

## CLP3-SRC-0161

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.10.ptx:1928-1933;latex/problembook/problems/prob\_s2.10.tex:1662-1667 \[clp3.problembook.prob\_s2.10; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
Two linear constraints are called curves. Evidence: On both maintained sources, the equations define planes whose intersection is a line.
~~~~

**Correction or proposal**

~~~~text
Call them planes. Both Indonesian targets use the mathematically correct geometric type.
~~~~

**Evidence**

~~~~text
inherited_source_geometric_type_defect; severity=high; unit=clp3.problembook.prob_s2.10; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0161

## CLP3-SRC-0147

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.10.ptx:1963;latex/problembook/problems/prob\_s2.10.tex:1694 \[clp3.problembook.prob\_s2.10; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The prose has '(E1)and (E3)' without a space before 'and'. Evidence: The same missing whitespace occurs on both maintained source surfaces.
~~~~

**Correction or proposal**

~~~~text
Insert a space before 'and'. Both Indonesian targets use normal spacing.
~~~~

**Evidence**

~~~~text
inherited_source_missing_whitespace; severity=low; unit=clp3.problembook.prob_s2.10; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0147

## CLP3-SRC-0148

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.10.ptx:1976;latex/problembook/problems/prob\_s2.10.tex:1704 \[clp3.problembook.prob\_s2.10; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The word 'Substituting' is misspelled as 'Substituing'. Evidence: The same spelling error introduces a substitution step on both maintained source surfaces.
~~~~

**Correction or proposal**

~~~~text
Correct the spelling to 'Substituting'. Both Indonesian targets render the instruction naturally.
~~~~

**Evidence**

~~~~text
inherited_source_spelling_defect; severity=low; unit=clp3.problembook.prob_s2.10; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0148

## CLP3-SRC-0149

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.10.ptx:2130;latex/problembook/problems/prob\_s2.10.tex:1828 \[clp3.problembook.prob\_s2.10; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The phrase 'occurs a point' omits the preposition 'at'. Evidence: The same grammatical defect occurs on both maintained source surfaces.
~~~~

**Correction or proposal**

~~~~text
Insert 'at'. Both Indonesian targets render the intended location naturally.
~~~~

**Evidence**

~~~~text
inherited_source_missing_preposition; severity=low; unit=clp3.problembook.prob_s2.10; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0149

## CLP3-SRC-0150

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.10.ptx:2336;latex/problembook/problems/prob\_s2.10.tex:1988 \[clp3.problembook.prob\_s2.10; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The phrase 'if and only if' is misspelled as 'if ane only if'. Evidence: The same misspelling occurs on both maintained source surfaces.
~~~~

**Correction or proposal**

~~~~text
Change 'ane' to 'and'. Both Indonesian targets render the biconditional naturally.
~~~~

**Evidence**

~~~~text
inherited_source_spelling_defect; severity=low; unit=clp3.problembook.prob_s2.10; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0150

## CLP3-SRC-0151

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.10.ptx:755-757;latex/problembook/problems/prob\_s2.10.tex:674-679 \[clp3.problembook.prob\_s2.10; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
A displayed ellipsoid equation is followed immediately by 'Specify all points' without sentence-ending punctuation. Evidence: The missing sentence boundary occurs on both maintained source surfaces.
~~~~

**Correction or proposal**

~~~~text
Add sentence-ending punctuation after the display. Both Indonesian targets supply a reader-facing sentence boundary without changing mathematics.
~~~~

**Evidence**

~~~~text
inherited_source_missing_sentence_separator; severity=low; unit=clp3.problembook.prob_s2.10; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0151

## CLP3-SRC-0043

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.2.ptx:M200-2013D-solution \[clp3.problembook.prob\_s2.2; PreTeXt\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
A solution introduces a displayed definition with the standalone fragment 'The function'. Evidence: The display is followed immediately by 'So', leaving the introductory fragment without a predicate.
~~~~

**Correction or proposal**

~~~~text
Complete the introduction as 'The function can be written as' or equivalent. The Indonesian target supplies that evident relation while preserving the displayed formula.
~~~~

**Evidence**

~~~~text
inherited_source_sentence_fragment; severity=low; unit=clp3.problembook.prob_s2.2; surfaces=PreTeXt
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0043

## CLP3-SRC-0042

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.2.ptx:implicit-differentiation solution before equations E1 and E2 \[clp3.problembook.prob\_s2.2; PreTeXt\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
An implicit-differentiation solution twice omits the indirect object in 'This implicitly tells to treat'. Evidence: The grammatical construction requires 'tells us to treat' in both occurrences.
~~~~

**Correction or proposal**

~~~~text
Insert 'us' twice. The Indonesian target renders the intended instruction as 'mengarahkan kita untuk memperlakukan' without changing mathematics.
~~~~

**Evidence**

~~~~text
inherited_source_grammar_defect; severity=low; unit=clp3.problembook.prob_s2.2; surfaces=PreTeXt
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0042

## CLP3-SRC-0057

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.4.ptx:1102 \[clp3.problembook.prob\_s2.4; PreTeXt\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
A notation explanation ends an abbreviation with two full stops. Evidence: The source reads 'etc..'.
~~~~

**Correction or proposal**

~~~~text
Remove one full stop. The Indonesian target uses the conventional 'dan seterusnya.'.
~~~~

**Evidence**

~~~~text
inherited_source_duplicate_punctuation; severity=low; unit=clp3.problembook.prob_s2.4; surfaces=PreTeXt
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0057

## CLP3-SRC-0055

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.4.ptx:159;200 \[clp3.problembook.prob\_s2.4; PreTeXt\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
Two chain-rule solutions misspell 'functional dependence'. Evidence: Both occurrences read 'functional depedence'.
~~~~

**Correction or proposal**

~~~~text
Replace 'depedence' with 'dependence'. The Indonesian target renders the intended phrase idiomatically.
~~~~

**Evidence**

~~~~text
inherited_source_spelling_defect; severity=low; unit=clp3.problembook.prob_s2.4; surfaces=PreTeXt
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0055

## CLP3-SRC-0058

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.4.ptx:1879 \[clp3.problembook.prob\_s2.4; PreTeXt\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
An implicit-function remark duplicates its auxiliary construction. Evidence: The source reads 'is can be solved for z'.
~~~~

**Correction or proposal**

~~~~text
Use 'can be solved for z'. The Indonesian target renders the intended qualified proposition grammatically.
~~~~

**Evidence**

~~~~text
inherited_source_grammar_defect; severity=low; unit=clp3.problembook.prob_s2.4; surfaces=PreTeXt
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0058

## CLP3-SRC-0059

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.4.ptx:1983 \[clp3.problembook.prob\_s2.4; PreTeXt\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
A transformed second-derivative solution misspells 'Consequently'. Evidence: The source reads 'Consquently'.
~~~~

**Correction or proposal**

~~~~text
Replace 'Consquently' with 'Consequently'. The Indonesian target uses idiomatic wording and preserves the formulas.
~~~~

**Evidence**

~~~~text
inherited_source_spelling_defect; severity=low; unit=clp3.problembook.prob_s2.4; surfaces=PreTeXt
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0059

## CLP3-SRC-0060

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.4.ptx:2469 \[clp3.problembook.prob\_s2.4; PreTeXt\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
An implicit-system hint corrupts the phrase 'are implicitly'. Evidence: The source reads 'ar eimplicitly'.
~~~~

**Correction or proposal**

~~~~text
Replace it with 'are implicitly'. The Indonesian target conveys the intended system relation grammatically.
~~~~

**Evidence**

~~~~text
inherited_source_tokenization_typo; severity=low; unit=clp3.problembook.prob_s2.4; surfaces=PreTeXt
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0060

## CLP3-SRC-0065

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.4.ptx:2582 \[clp3.problembook.prob\_s2.4; PreTeXt\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
A solution list item begins with stray literal bracket characters. Evidence: The reader-facing source begins '[] Let'.
~~~~

**Correction or proposal**

~~~~text
Delete the stray '[]'. The Indonesian target omits those characters while preserving the intended sentence.
~~~~

**Evidence**

~~~~text
inherited_source_stray_literal; severity=low; unit=clp3.problembook.prob_s2.4; surfaces=PreTeXt
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0065

## CLP3-SRC-0056

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.4.ptx:347;391 \[clp3.problembook.prob\_s2.4; PreTeXt\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
A thermodynamics hint and solution misspell 'quantities'. Evidence: Both occurrences read 'quantites'.
~~~~

**Correction or proposal**

~~~~text
Replace 'quantites' with 'quantities'. The Indonesian target renders the intended word idiomatically.
~~~~

**Evidence**

~~~~text
inherited_source_spelling_defect; severity=low; unit=clp3.problembook.prob_s2.4; surfaces=PreTeXt
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0056

## CLP3-SRC-0076

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.5.ptx:1126-1127 \[clp3.problembook.prob\_s2.5; PreTeXt\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
A biconditional omits the verb 'is' before 'perpendicular'. Evidence: The source reads 'if and only if it perpendicular' and also contains doubled whitespace.
~~~~

**Correction or proposal**

~~~~text
Insert 'is' and normalize the whitespace. The Indonesian target renders the intended biconditional grammatically.
~~~~

**Evidence**

~~~~text
inherited_source_missing_word; severity=low; unit=clp3.problembook.prob_s2.5; surfaces=PreTeXt
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0076

## CLP3-SRC-0074

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.5.ptx:240 \[clp3.problembook.prob\_s2.5; PreTeXt\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
A tangent-plane exercise misspells 'perpendicular' as 'perpendiular'. Evidence: The active source sentence contains 'perpendiular' where the geometric relation is unambiguously perpendicularity.
~~~~

**Correction or proposal**

~~~~text
Correct the spelling to 'perpendicular'. The Indonesian target renders the intended relation grammatically without changing mathematics.
~~~~

**Evidence**

~~~~text
inherited_source_spelling_defect; severity=low; unit=clp3.problembook.prob_s2.5; surfaces=PreTeXt
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0074

## CLP3-SRC-0075

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.5.ptx:251;340 \[clp3.problembook.prob\_s2.5; PreTeXt\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
Two solution passages misspell 'Consequently' as 'Consquently'. Evidence: The same missing-e spelling occurs in two independently aligned reader-facing solution segments.
~~~~

**Correction or proposal**

~~~~text
Correct both occurrences to 'Consequently'. The Indonesian target renders the intended connective as 'Oleh karena itu'.
~~~~

**Evidence**

~~~~text
inherited_source_spelling_defect; severity=low; unit=clp3.problembook.prob_s2.5; surfaces=PreTeXt
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0075

## CLP3-SRC-0111

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.6.ptx:1240;latex/problembook/problems/prob\_s2.6.tex:1060 \[clp3.problembook.prob\_s2.6; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
An error-propagation sentence reads 'errors ... leads of errors'. Evidence: The plural subject requires 'lead', and the intended preposition is 'to'.
~~~~

**Correction or proposal**

~~~~text
Change the phrase to 'errors ... lead to errors'. Both Indonesian targets render the intended statement naturally.
~~~~

**Evidence**

~~~~text
inherited_source_grammar_defect; severity=low; unit=clp3.problembook.prob_s2.6; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0111

## CLP3-SRC-0118

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.6.ptx:1511;latex/problembook/problems/prob\_s2.6.tex:1278 \[clp3.problembook.prob\_s2.6; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
A sentence reads 'the change is z is approximately' instead of 'the change in z is approximately'. Evidence: The displayed computation immediately following estimates the change in z.
~~~~

**Correction or proposal**

~~~~text
Replace the first 'is' with 'in'. Both Indonesian targets render the intended relationship naturally.
~~~~

**Evidence**

~~~~text
inherited_source_preposition_typo; severity=low; unit=clp3.problembook.prob_s2.6; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0118

## CLP3-SRC-0112

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.6.ptx:1537;latex/problembook/problems/prob\_s2.6.tex:1297 \[clp3.problembook.prob\_s2.6; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The established name 'van der Waals equation' is written as singular possessive 'van der Waal's equation'. Evidence: Both maintained source surfaces contain the same name error.
~~~~

**Correction or proposal**

~~~~text
Use 'van der Waals equation'. Both Indonesian targets use 'persamaan van der Waals'; the equation is unchanged.
~~~~

**Evidence**

~~~~text
inherited_source_name_typo; severity=low; unit=clp3.problembook.prob_s2.6; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0112

## CLP3-SRC-0113

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.6.ptx:1786;latex/problembook/problems/prob\_s2.6.tex:1508 \[clp3.problembook.prob\_s2.6; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
A sentence reads 'The functions z(x,y) obeys', mixing a plural noun with a singular verb although one function is intended. Evidence: The surrounding exercise defines one function z(x,y).
~~~~

**Correction or proposal**

~~~~text
Change the subject to singular 'function' or the verb to plural consistently. Both Indonesian targets render the intended singular statement.
~~~~

**Evidence**

~~~~text
inherited_source_number_agreement_defect; severity=low; unit=clp3.problembook.prob_s2.6; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0113

## CLP3-SRC-0084

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.6.ptx:1857 \[clp3.problembook.prob\_s2.6; PreTeXt\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
A final solution misspells 'Substituting' as 'Substiututing'. Evidence: The active source begins 'Substiututing F(1,2)=0'.
~~~~

**Correction or proposal**

~~~~text
Correct the spelling to 'Substituting'. The Indonesian target renders 'Dengan menyubstitusikan'.
~~~~

**Evidence**

~~~~text
inherited_source_spelling_defect; severity=low; unit=clp3.problembook.prob_s2.6; surfaces=PreTeXt
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0084

## CLP3-SRC-0080

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.6.ptx:408 \[clp3.problembook.prob\_s2.6; PreTeXt\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
An implicit-resistance solution misspells 'implicitly' as 'implictly'. Evidence: The active source reads 'is defined implictly by'.
~~~~

**Correction or proposal**

~~~~text
Correct the spelling to 'implicitly'. The Indonesian target renders 'didefinisikan secara implisit'.
~~~~

**Evidence**

~~~~text
inherited_source_spelling_defect; severity=low; unit=clp3.problembook.prob_s2.6; surfaces=PreTeXt
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0080

## CLP3-SRC-0081

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.6.ptx:525 \[clp3.problembook.prob\_s2.6; PreTeXt\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
A solution transition contains duplicated punctuation and connectives. Evidence: The source reads 'respectively, then,'.
~~~~

**Correction or proposal**

~~~~text
Retain one grammatical transition. The Indonesian target renders a single connective.
~~~~

**Evidence**

~~~~text
inherited_source_duplicate_punctuation; severity=low; unit=clp3.problembook.prob_s2.6; surfaces=PreTeXt
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0081

## CLP3-SRC-0082

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.6.ptx:545 \[clp3.problembook.prob\_s2.6; PreTeXt\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
An error bound uses 'that' where the comparison requires 'than'. Evidence: The source reads 'no more that 0.5%'.
~~~~

**Correction or proposal**

~~~~text
Change 'that' to 'than'. The Indonesian target renders the intended upper bound.
~~~~

**Evidence**

~~~~text
inherited_source_wording_typo; severity=low; unit=clp3.problembook.prob_s2.6; surfaces=PreTeXt
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0082

## CLP3-SRC-0110

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.6.ptx:932;latex/problembook/problems/prob\_s2.6.tex:786 \[clp3.problembook.prob\_s2.6; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
A sentence beginning with 'Since' stops before an independent clause. Evidence: The next sentence contains the conclusion that completes this dependency; leaving the clauses separate produces a fragment.
~~~~

**Correction or proposal**

~~~~text
Join the dependent clause to the following conclusion. Both Indonesian targets render the complete relationship naturally without changing mathematics.
~~~~

**Evidence**

~~~~text
inherited_source_sentence_fragment; severity=medium; unit=clp3.problembook.prob_s2.6; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0110

## CLP3-SRC-0083

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.6.ptx:944 \[clp3.problembook.prob\_s2.6; PreTeXt\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
A linear-approximation solution misspells 'simplifies' as 'simpifies'. Evidence: The source reads 'the linear approximation simpifies to'.
~~~~

**Correction or proposal**

~~~~text
Correct the spelling to 'simplifies'. The Indonesian target renders 'menyederhana menjadi'.
~~~~

**Evidence**

~~~~text
inherited_source_spelling_defect; severity=low; unit=clp3.problembook.prob_s2.6; surfaces=PreTeXt
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0083

## CLP3-SRC-0107

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.7.ptx:1258 \[clp3.problembook.prob\_s2.7; PreTeXt\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
A solution omits '=0' after x(0). Evidence: The stated path gives x(0)=0 and y(0)=100, and the following calculation substitutes those values, but the prose reads 'Since x(0) and y(0)=100'.
~~~~

**Correction or proposal**

~~~~text
Insert '=0' after x(0). The Indonesian prose makes the intended equality explicit while preserving the protected source formula span.
~~~~

**Evidence**

~~~~text
inherited_source_missing_mathematical_equality; severity=high; unit=clp3.problembook.prob_s2.7; surfaces=PreTeXt
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0107

## CLP3-SRC-0101

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.7.ptx:1559 \[clp3.problembook.prob\_s2.7; PreTeXt\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
A solution misspells 'maximized' as 'mazimized'. Evidence: The sentence describes the direction in which a directional derivative is maximized.
~~~~

**Correction or proposal**

~~~~text
Correct the spelling to 'maximized'. The Indonesian target renders the intended meaning correctly.
~~~~

**Evidence**

~~~~text
inherited_source_spelling_defect; severity=low; unit=clp3.problembook.prob_s2.7; surfaces=PreTeXt
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0101

## CLP3-SRC-0102

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.7.ptx:1667 \[clp3.problembook.prob\_s2.7; PreTeXt\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
A solution misspells 'positive' as 'posiitve'. Evidence: The adjective qualifies a scalar multiplier in a gradient direction.
~~~~

**Correction or proposal**

~~~~text
Correct the spelling to 'positive'. The Indonesian target renders the intended adjective correctly.
~~~~

**Evidence**

~~~~text
inherited_source_spelling_defect; severity=low; unit=clp3.problembook.prob_s2.7; surfaces=PreTeXt
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0102

## CLP3-SRC-0104

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.7.ptx:1820;1823 \[clp3.problembook.prob\_s2.7; PreTeXt\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
Two ordered-list items repeat bracketed part labels inside already labelled list items. Evidence: Items that are structurally parts (b) and (c) also contain reader-visible '[(b)]' and '[(c)]'.
~~~~

**Correction or proposal**

~~~~text
Remove the redundant bracketed text while retaining the ordered-list structure. The Indonesian target presents each part label once.
~~~~

**Evidence**

~~~~text
inherited_source_duplicate_visible_label; severity=low; unit=clp3.problembook.prob_s2.7; surfaces=PreTeXt
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0104

## CLP3-SRC-0103

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.7.ptx:1906;1925 \[clp3.problembook.prob\_s2.7; PreTeXt\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
Two parallel passages use 'a sketch which show' with a singular subject. Evidence: Both occurrences introduce a sketch illustrating the same directional geometry.
~~~~

**Correction or proposal**

~~~~text
Change 'show' to 'shows' in both occurrences. The Indonesian target is grammatical in both places.
~~~~

**Evidence**

~~~~text
inherited_source_subject_verb_agreement_defect; severity=low; unit=clp3.problembook.prob_s2.7; surfaces=PreTeXt
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0103

## CLP3-SRC-0105

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.7.ptx:1950 \[clp3.problembook.prob\_s2.7; PreTeXt\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
A conditional sentence begins with 'It' instead of 'If'. Evidence: The source reads 'It the ant is moving' in a motion-direction problem.
~~~~

**Correction or proposal**

~~~~text
Change 'It' to 'If'. The Indonesian target renders the intended condition naturally.
~~~~

**Evidence**

~~~~text
inherited_source_wording_typo; severity=low; unit=clp3.problembook.prob_s2.7; surfaces=PreTeXt
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0105

## CLP3-SRC-0106

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.7.ptx:2391 \[clp3.problembook.prob\_s2.7; PreTeXt\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
A solution misspells 'infinitesimal' as 'infinitesmal'. Evidence: The word describes an infinitesimal displacement vector.
~~~~

**Correction or proposal**

~~~~text
Correct the spelling to 'infinitesimal'. The Indonesian target renders the intended mathematical adjective correctly.
~~~~

**Evidence**

~~~~text
inherited_source_spelling_defect; severity=low; unit=clp3.problembook.prob_s2.7; surfaces=PreTeXt
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0106

## CLP3-SRC-0090

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.8.ptx:396 \[clp3.problembook.prob\_s2.8; PreTeXt\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
A problem statement repeats the connective 'such that'. Evidence: The source reads 'Find all functions f(t) such that such that u_t=u_xx'.
~~~~

**Correction or proposal**

~~~~text
Remove one occurrence of 'such that'. The Indonesian target renders one grammatical connective.
~~~~

**Evidence**

~~~~text
inherited_source_duplicate_phrase; severity=low; unit=clp3.problembook.prob_s2.8; surfaces=PreTeXt
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0090

## CLP3-SRC-0091

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.8.ptx:533;537;latex/problembook/problems/prob\_s2.8.tex:474;477 \[clp3.problembook.prob\_s2.8; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
Two solution sentences on both maintained surfaces misspell 'mutually' as 'mutally'. Evidence: Both occurrences describe equal-length vectors that are mutually perpendicular.
~~~~

**Correction or proposal**

~~~~text
Correct both occurrences to 'mutually' in both formats. The Indonesian targets render the intended adverb as 'saling'.
~~~~

**Evidence**

~~~~text
inherited_source_spelling_defect; severity=low; unit=clp3.problembook.prob_s2.8; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0091

## CLP3-SRC-0092

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.8.ptx:708;latex/problembook/problems/prob\_s2.8.tex:627 \[clp3.problembook.prob\_s2.8; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The plural of the acronym ODE is formed with an apostrophe on both maintained surfaces. Evidence: The sources read \such ODE's\; the conventional plural of an acronym does not require an apostrophe.
~~~~

**Correction or proposal**

~~~~text
Change \ODE's\ to 'ODEs' in both formats. The Indonesian targets render the intended reference as 'PDB semacam itu'.
~~~~

**Evidence**

~~~~text
inherited_source_plural_punctuation_defect; severity=low; unit=clp3.problembook.prob_s2.8; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0092

## CLP3-SRC-0140

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.9.ptx:1135;latex/problembook/problems/prob\_s2.9.tex:998 \[clp3.problembook.prob\_s2.9; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source forms the plurals 'max's' and 'min's' with apostrophes. Evidence: The sentence refers to multiple local maxima and minima, not possessives.
~~~~

**Correction or proposal**

~~~~text
Use 'maxes/mins' or, preferably, 'maxima/minima'. Both Indonesian targets use the full mathematical terms.
~~~~

**Evidence**

~~~~text
inherited_source_apostrophe_plural_defect; severity=low; unit=clp3.problembook.prob_s2.9; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0140

## CLP3-SRC-0136

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.9.ptx:129;latex/problembook/problems/prob\_s2.9.tex:107 \[clp3.problembook.prob\_s2.9; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
A sentence begins 'From the diagram the looks like'. Evidence: The stray article 'the' leaves the clause without a grammatical subject; 'it' is intended.
~~~~

**Correction or proposal**

~~~~text
Replace 'the' with 'it'. Both Indonesian targets render the intended visual inference naturally.
~~~~

**Evidence**

~~~~text
inherited_source_missing_subject; severity=low; unit=clp3.problembook.prob_s2.9; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0136

## CLP3-SRC-0139

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.9.ptx:1433;latex/problembook/problems/prob\_s2.9.tex:1265 \[clp3.problembook.prob\_s2.9; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
Two numerical points are referred to as 'both of whom'. Evidence: The inanimate relative pronoun 'which' is required for points.
~~~~

**Correction or proposal**

~~~~text
Change 'whom' to 'which'. Both Indonesian targets use an inanimate construction.
~~~~

**Evidence**

~~~~text
inherited_source_animacy_defect; severity=low; unit=clp3.problembook.prob_s2.9; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0139

## CLP3-SRC-0137

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.9.ptx:178;latex/problembook/problems/prob\_s2.9.tex:155 \[clp3.problembook.prob\_s2.9; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The word 'maximum' is misspelled as 'maximium'. Evidence: The surrounding optimization statement unambiguously refers to a maximum.
~~~~

**Correction or proposal**

~~~~text
Correct the spelling to 'maximum'. Both Indonesian targets render the intended term naturally.
~~~~

**Evidence**

~~~~text
inherited_source_spelling_defect; severity=low; unit=clp3.problembook.prob_s2.9; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0137

## CLP3-SRC-0141

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.9.ptx:2167,2199;latex/problembook/problems/prob\_s2.9.tex:1874,1903 \[clp3.problembook.prob\_s2.9; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The word 'temperature' is misspelled as 'temperture' twice. Evidence: Both occurrences refer to the same temperature field.
~~~~

**Correction or proposal**

~~~~text
Correct both spellings to 'temperature'. Both Indonesian targets render both as 'suhu'.
~~~~

**Evidence**

~~~~text
inherited_source_spelling_defect; severity=low; unit=clp3.problembook.prob_s2.9; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0141

## CLP3-SRC-0142

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.9.ptx:2175 \[clp3.problembook.prob\_s2.9; PreTeXt\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
Plain PreTeXt prose contains the LaTeX-style double hyphen 'semi--circular'. Evidence: The double hyphen is a surface-format artifact rather than intended reader punctuation.
~~~~

**Correction or proposal**

~~~~text
Use 'semicircular' in the PreTeXt prose. The Indonesian target renders the intended boundary shape naturally.
~~~~

**Evidence**

~~~~text
inherited_pretext_surface_format_defect; severity=low; unit=clp3.problembook.prob_s2.9; surfaces=PreTeXt
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0142

## CLP3-SRC-0143

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.9.ptx:2549;latex/problembook/problems/prob\_s2.9.tex:2199 \[clp3.problembook.prob\_s2.9; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
An instruction begins 'The maximize the area'. Evidence: The intended infinitive construction is 'To maximize the area'.
~~~~

**Correction or proposal**

~~~~text
Change 'The' to 'To'. Both Indonesian targets render the optimization instruction naturally.
~~~~

**Evidence**

~~~~text
inherited_source_infinitive_defect; severity=low; unit=clp3.problembook.prob_s2.9; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0143

## CLP3-SRC-0144

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.9.ptx:2699;latex/problembook/problems/prob\_s2.9.tex:2331 \[clp3.problembook.prob\_s2.9; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The phrase 'rate f increase' omits the preposition 'of'. Evidence: The context asks for the rate of temperature increase.
~~~~

**Correction or proposal**

~~~~text
Insert 'of'. Both Indonesian targets render the intended rate naturally.
~~~~

**Evidence**

~~~~text
inherited_source_missing_preposition; severity=low; unit=clp3.problembook.prob_s2.9; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0144

## CLP3-SRC-0145

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.9.ptx:3027;latex/problembook/problems/prob\_s2.9.tex:2626 \[clp3.problembook.prob\_s2.9; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The word 'unknown' is misspelled as 'unkown'. Evidence: The sentence refers to a single unknown variable.
~~~~

**Correction or proposal**

~~~~text
Correct the spelling to 'unknown'. Both Indonesian targets render it as 'peubah tak diketahui'.
~~~~

**Evidence**

~~~~text
inherited_source_spelling_defect; severity=low; unit=clp3.problembook.prob_s2.9; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0145

## CLP3-SRC-0138

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s2.9.ptx:613;latex/problembook/problems/prob\_s2.9.tex:536 \[clp3.problembook.prob\_s2.9; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
A sentence says 'dividing by the first equation by'. Evidence: The first 'by' is misplaced; the intended operation is dividing the first equation by the displayed factor.
~~~~

**Correction or proposal**

~~~~text
Remove the first 'by'. Both Indonesian targets preserve both mathematical factors and render the intended division naturally.
~~~~

**Evidence**

~~~~text
inherited_source_duplicated_preposition; severity=low; unit=clp3.problembook.prob_s2.9; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0138

## CLP3-SRC-0198

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.1.ptx:1018;latex/problembook/problems/prob\_s3.1.tex:889 \[clp3.problembook.prob\_s3.1; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The standard word 'antiderivative' is written 'anti--derivative', producing an erroneous dash. Evidence: The same malformed term occurs on both maintained surfaces.
~~~~

**Correction or proposal**

~~~~text
Use 'antiderivative' as one word. Both Indonesian targets use 'antiturunan'.
~~~~

**Evidence**

~~~~text
inherited_source_typographic_dash_defect; severity=low; unit=clp3.problembook.prob_s3.1; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0198

## CLP3-SRC-0199

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.1.ptx:1585;latex/problembook/problems/prob\_s3.1.tex:1355 \[clp3.problembook.prob\_s3.1; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The plural noun 'sketches' is misspelled as 'sketchs'. Evidence: The same misspelling occurs on both maintained surfaces.
~~~~

**Correction or proposal**

~~~~text
Correct 'sketchs' to 'sketches'. Both Indonesian targets render the intended plural naturally.
~~~~

**Evidence**

~~~~text
inherited_source_spelling_defect; severity=low; unit=clp3.problembook.prob_s3.1; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0199

## CLP3-SRC-0205

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.1.ptx:1764;latex/problembook/problems/prob\_s3.1.tex:1508 \[clp3.problembook.prob\_s3.1; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The phrase says 'below parabola' rather than 'below the parabola'. Evidence: The same missing article occurs on both maintained surfaces.
~~~~

**Correction or proposal**

~~~~text
Insert 'the'. Both Indonesian targets render the phrase naturally.
~~~~

**Evidence**

~~~~text
inherited_source_missing_article; severity=low; unit=clp3.problembook.prob_s3.1; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0205

## CLP3-SRC-0200

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.1.ptx:1976;latex/problembook/problems/prob\_s3.1.tex:1695 \[clp3.problembook.prob\_s3.1; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The verb 'decompose' is misspelled as 'deompose'. Evidence: The same misspelling occurs on both maintained surfaces.
~~~~

**Correction or proposal**

~~~~text
Correct 'deompose' to 'decompose'. Both Indonesian targets render the intended decomposition naturally.
~~~~

**Evidence**

~~~~text
inherited_source_spelling_defect; severity=low; unit=clp3.problembook.prob_s3.1; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0200

## CLP3-SRC-0201

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.1.ptx:2096;latex/problembook/problems/prob\_s3.1.tex:1795 \[clp3.problembook.prob\_s3.1; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The noun 'integral' is misspelled as 'intergal'. Evidence: The same misspelling occurs on both maintained surfaces.
~~~~

**Correction or proposal**

~~~~text
Correct 'intergal' to 'integral'. Both Indonesian targets use the intended integral terminology.
~~~~

**Evidence**

~~~~text
inherited_source_spelling_defect; severity=low; unit=clp3.problembook.prob_s3.1; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0201

## CLP3-SRC-0202

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.1.ptx:2139-2142;latex/problembook/problems/prob\_s3.1.tex:1839-1840 \[clp3.problembook.prob\_s3.1; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The second decomposition is called only 'blue strips' although its role and the following paragraph identify vertical strips. Evidence: Both maintained surfaces omit the orientation needed to contrast these strips with the preceding horizontal pink strips.
~~~~

**Correction or proposal**

~~~~text
Identify them as vertical blue strips. Both Indonesian targets state the evidenced orientation explicitly.
~~~~

**Evidence**

~~~~text
inherited_source_geometric_orientation_omission; severity=medium; unit=clp3.problembook.prob_s3.1; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0202

## CLP3-SRC-0203

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.1.ptx:2199-2200;latex/problembook/problems/prob\_s3.1.tex:1882 \[clp3.problembook.prob\_s3.1; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The source calls an integration domain 'even' where the cancellation argument requires symmetry. Evidence: Odd/even parity applies to functions; the disk's relevant property in both formats is symmetry about the axis.
~~~~

**Correction or proposal**

~~~~text
Replace 'even' with 'symmetric'. Both Indonesian targets state the required symmetry.
~~~~

**Evidence**

~~~~text
inherited_source_mathematical_terminology_defect; severity=medium; unit=clp3.problembook.prob_s3.1; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0203

## CLP3-SRC-0206

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.1.ptx:2445;latex/problembook/problems/prob\_s3.1.tex:2097 \[clp3.problembook.prob\_s3.1; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The phrase ') . The bottom' contains a stray space before the full stop. Evidence: The same punctuation spacing defect occurs on both maintained surfaces.
~~~~

**Correction or proposal**

~~~~text
Remove the space before the full stop. Both Indonesian targets use normal punctuation spacing.
~~~~

**Evidence**

~~~~text
inherited_source_space_before_punctuation; severity=low; unit=clp3.problembook.prob_s3.1; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0206

## CLP3-SRC-0196

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.1.ptx:568;latex/problembook/problems/prob\_s3.1.tex:510 \[clp3.problembook.prob\_s3.1; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The imperative 'Rewrite' is written 'Re--write', producing an erroneous dash. Evidence: The same malformed single word occurs on both maintained surfaces.
~~~~

**Correction or proposal**

~~~~text
Use 'Rewrite' without the dash. Both Indonesian targets use 'Tulis ulang'.
~~~~

**Evidence**

~~~~text
inherited_source_typographic_dash_defect; severity=low; unit=clp3.problembook.prob_s3.1; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0196

## CLP3-SRC-0195

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.1.ptx:82;latex/problembook/problems/prob\_s3.1.tex:76 \[clp3.problembook.prob\_s3.1; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The phrase 'is the one quarter of the spherical ball' contains an extraneous definite article. Evidence: The same grammatical defect occurs on both maintained problem-book surfaces.
~~~~

**Correction or proposal**

~~~~text
Remove 'the' before 'one quarter'. Both Indonesian targets render the intended fraction naturally.
~~~~

**Evidence**

~~~~text
inherited_source_extraneous_article; severity=low; unit=clp3.problembook.prob_s3.1; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0195

## CLP3-SRC-0209

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.2.ptx:1591;latex/problembook/problems/prob\_s3.2.tex:1305 \[clp3.problembook.prob\_s3.2; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The phrase says 'x runs for 0 to 2'. Evidence: The range construction requires 'from', and the same defect occurs on both maintained surfaces.
~~~~

**Correction or proposal**

~~~~text
Replace 'for' with 'from'. Both Indonesian targets render the interval naturally.
~~~~

**Evidence**

~~~~text
inherited_source_wrong_preposition; severity=low; unit=clp3.problembook.prob_s3.2; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0209

## CLP3-SRC-0207

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.2.ptx:180;latex/problembook/problems/prob\_s3.2.tex:150 \[clp3.problembook.prob\_s3.2; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The verb 'suppress' is misspelled as 'supress'. Evidence: The same misspelling occurs on both maintained problem-book surfaces.
~~~~

**Correction or proposal**

~~~~text
Correct 'supress' to 'suppress'. Both Indonesian targets render the intended omission of subscripts naturally.
~~~~

**Evidence**

~~~~text
inherited_source_spelling_defect; severity=low; unit=clp3.problembook.prob_s3.2; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0207

## CLP3-SRC-0210

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.2.ptx:2358-2360;latex/problembook/problems/prob\_s3.2.tex:1948-1950 \[clp3.problembook.prob\_s3.2; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The order-reversal explanation misplaces 'observe' and omits the subject and verb needed before 'that'. Evidence: Both surfaces read 'To reverse the order of integration observe, we use ... From the figure ... above that, on the domain ...'.
~~~~

**Correction or proposal**

~~~~text
Recast as 'To reverse the order of integration, we use ... From the figure ... above, we see that on the domain ...'. Both Indonesian targets render the intended explanation grammatically.
~~~~

**Evidence**

~~~~text
inherited_source_grammar_defect; severity=low; unit=clp3.problembook.prob_s3.2; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0210

## CLP3-SRC-0212

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.2.ptx:2491;latex/problembook/problems/prob\_s3.2.tex:2063 \[clp3.problembook.prob\_s3.2; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The word 'horizontal' is misspelled as 'horzontal'. Evidence: The same misspelling occurs on both maintained problem-book surfaces.
~~~~

**Correction or proposal**

~~~~text
Correct 'horzontal' to 'horizontal'. Both Indonesian targets use the intended horizontal-strip wording.
~~~~

**Evidence**

~~~~text
inherited_source_spelling_defect; severity=low; unit=clp3.problembook.prob_s3.2; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0212

## CLP3-SRC-0208

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.2.ptx:82,2213,2215;latex/problembook/problems/prob\_s3.2.tex:73,1829,1831 \[clp3.problembook.prob\_s3.2; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
Two-dimensional xy-plane points and intersections are described as lying in octants. Evidence: An xy-plane location lies in a quadrant, not an octant; the same misuse occurs on both maintained surfaces.
~~~~

**Correction or proposal**

~~~~text
Replace 'octant' with 'quadrant' at these two-dimensional locations. The Indonesian targets use 'kuadran' in translatable prose, while the protected PreTeXt annotation at line 82 remains source-exact.
~~~~

**Evidence**

~~~~text
inherited_source_dimensional_terminology_defect; severity=medium; unit=clp3.problembook.prob_s3.2; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0208

## CLP3-SRC-0327

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.2.ptx;latex/problembook/problems/prob\_s3.2.tex \[clp3.problems.section3.2; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
Two physical Indonesian target residues used the unspaced form 'integral takwajar'.
~~~~

**Correction or proposal**

~~~~text
Use the term 'integral tak wajar' in both formats.
~~~~

**Evidence**

~~~~text
terminology_consistency_repair; severity=medium; semantic_terms=1; physical_surfaces=2
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0327

## CLP3-SRC-0328

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.2.ptx;latex/problembook/problems/prob\_s3.2.tex \[clp3.problems.section3.2; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The inherited wording says 'third octant' and the literal Indonesian localization says 'kuadran ketiga', but (x_4,y_4)=(-1,1) with theta_4=3pi/4 lies in quadrant II.
~~~~

**Correction or proposal**

~~~~text
Correct both maintained target surfaces to 'kuadran kedua'.
~~~~

**Evidence**

~~~~text
inherited_contextual_mathematics_defect_and_bad_literal_localization; severity=high; semantic_corrections=1; physical_surfaces=2; witness=(-1,1),3pi/4
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0328

## CLP3-SRC-0218

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.3.ptx:327;latex/problembook/problems/prob\_s3.3.tex:280 \[clp3.problembook.prob\_s3.3; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The word 'cardioid' is misspelled as 'cardiod'. Evidence: The same misspelling occurs on both maintained problem-book surfaces.
~~~~

**Correction or proposal**

~~~~text
Correct 'cardiod' to 'cardioid'. Both Indonesian targets use 'kardioid'.
~~~~

**Evidence**

~~~~text
inherited_source_spelling_defect; severity=low; unit=clp3.problembook.prob_s3.3; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0218

## CLP3-SRC-0214

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.3.ptx:37;latex/problembook/problems/prob\_s3.3.tex:38 \[clp3.problembook.prob\_s3.3; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The phrase 'is the three times the area' contains an extraneous article. Evidence: The same grammatical defect occurs on both maintained problem-book surfaces.
~~~~

**Correction or proposal**

~~~~text
Remove 'the' before 'three times'. Both Indonesian targets render the intended relation naturally.
~~~~

**Evidence**

~~~~text
inherited_source_extraneous_article; severity=low; unit=clp3.problembook.prob_s3.3; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0214

## CLP3-SRC-0223

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.3.ptx:426;latex/problembook/problems/prob\_s3.3.tex:360 \[clp3.problembook.prob\_s3.3; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The phrase says 'the area of circular disk'. Evidence: The singular count noun requires a determiner; the same defect occurs on both maintained surfaces.
~~~~

**Correction or proposal**

~~~~text
Insert 'the' before 'circular disk'. Both Indonesian targets render the intended phrase naturally.
~~~~

**Evidence**

~~~~text
inherited_source_missing_article; severity=low; unit=clp3.problembook.prob_s3.3; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0223

## CLP3-SRC-0215

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.3.ptx:46;latex/problembook/problems/prob\_s3.3.tex:46 \[clp3.problembook.prob\_s3.3; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The phrase says 'is area of the rectangle'. Evidence: The same missing definite article occurs on both maintained problem-book surfaces.
~~~~

**Correction or proposal**

~~~~text
Insert 'the' before 'area'. Both Indonesian targets render the intended statement naturally.
~~~~

**Evidence**

~~~~text
inherited_source_missing_article; severity=low; unit=clp3.problembook.prob_s3.3; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0215

## CLP3-SRC-0219

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.3.ptx:486-487;latex/problembook/problems/prob\_s3.3.tex:411-412 \[clp3.problembook.prob\_s3.3; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The first parenthetical beginning '(As a check note' has no closing parenthesis. Evidence: The same unclosed parenthetical occurs on both maintained surfaces.
~~~~

**Correction or proposal**

~~~~text
Close the parenthesis or remove the opening parenthesis and punctuate 'As a check, note that ...' as a sentence. Both Indonesian targets use a complete non-parenthetical sentence.
~~~~

**Evidence**

~~~~text
inherited_source_unclosed_parenthesis; severity=low; unit=clp3.problembook.prob_s3.3; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0219

## CLP3-SRC-0220

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.3.ptx:491-492;latex/problembook/problems/prob\_s3.3.tex:415-416 \[clp3.problembook.prob\_s3.3; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The second parenthetical beginning '(As a check note' has no closing parenthesis. Evidence: The same second unclosed parenthetical occurs on both maintained surfaces.
~~~~

**Correction or proposal**

~~~~text
Close the parenthesis or remove the opening parenthesis and punctuate 'As a check, note that ...' as a sentence. Both Indonesian targets use a complete non-parenthetical sentence.
~~~~

**Evidence**

~~~~text
inherited_source_unclosed_parenthesis; severity=low; unit=clp3.problembook.prob_s3.3; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0220

## CLP3-SRC-0225

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.3.ptx:747;latex/problembook/problems/prob\_s3.3.tex:628 \[clp3.problembook.prob\_s3.3; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The conjunction 'and' is concatenated directly with the following mathematical expression. Evidence: Both sources encode the boundary as 'and<m>' or 'and$', leaving no reader space before the formula.
~~~~

**Correction or proposal**

~~~~text
Insert whitespace before the mathematical expression on both source surfaces. Both Indonesian targets correct the reader boundary while preserving the mathematical expression and source topology.
~~~~

**Evidence**

~~~~text
inherited_source_missing_math_spacing; severity=low; unit=clp3.problembook.prob_s3.3; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0225

## CLP3-SRC-0221

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.3.ptx:797;latex/problembook/problems/prob\_s3.3.tex:678 \[clp3.problembook.prob\_s3.3; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The phrase says a triangle side 'is straight line'. Evidence: The singular count noun requires the article 'a'; the same defect occurs on both maintained surfaces.
~~~~

**Correction or proposal**

~~~~text
Insert 'a' before 'straight line'. Both Indonesian targets render the sentence naturally.
~~~~

**Evidence**

~~~~text
inherited_source_missing_article; severity=low; unit=clp3.problembook.prob_s3.3; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0221

## CLP3-SRC-0224

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.3.ptx:799;latex/problembook/problems/prob\_s3.3.tex:680 \[clp3.problembook.prob\_s3.3; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The subordinate construction 'So that the equation is' is used as a standalone sentence. Evidence: The same sentence fragment occurs on both maintained surfaces.
~~~~

**Correction or proposal**

~~~~text
Replace it with an independent conclusion such as 'Thus the equation is'. Both Indonesian targets use 'Jadi, persamaannya adalah'.
~~~~

**Evidence**

~~~~text
inherited_source_sentence_fragment; severity=low; unit=clp3.problembook.prob_s3.3; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0224

## CLP3-SRC-0222

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.3.ptx:801;latex/problembook/problems/prob\_s3.3.tex:682 \[clp3.problembook.prob\_s3.3; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The standalone sentence 'has equation cx-ay=-ac' has no subject. Evidence: The same subjectless fragment follows the preceding side equation on both maintained surfaces.
~~~~

**Correction or proposal**

~~~~text
Supply the clear antecedent, for example 'This side has equation ...'. Both Indonesian targets state the intended relation naturally.
~~~~

**Evidence**

~~~~text
inherited_source_missing_subject; severity=low; unit=clp3.problembook.prob_s3.3; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0222

## CLP3-SRC-0233

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.4.ptx:288;latex/problembook/problems/prob\_s3.4.tex:261 \[clp3.problembook.prob\_s3.4; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The word 'paraboloid' is misspelled as 'paraboliod'. Evidence: The same transposed-letter misspelling occurs on both maintained surfaces.
~~~~

**Correction or proposal**

~~~~text
Correct 'paraboliod' to 'paraboloid'. Both Indonesian targets use 'paraboloid'.
~~~~

**Evidence**

~~~~text
inherited_source_spelling_defect; severity=low; unit=clp3.problembook.prob_s3.4; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0233

## CLP3-SRC-0235

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.4.ptx:431;latex/problembook/problems/prob\_s3.4.tex:376 \[clp3.problembook.prob\_s3.4; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The phrase says 'the surface of Death Star'. Evidence: Both maintained surfaces omit the definite article conventionally required in 'the Death Star'.
~~~~

**Correction or proposal**

~~~~text
Insert 'the' before 'Death Star'. Both Indonesian targets render the intended possessive relation naturally.
~~~~

**Evidence**

~~~~text
inherited_source_missing_article; severity=low; unit=clp3.problembook.prob_s3.4; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0235

## CLP3-SRC-0236

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.4.ptx:450-451;latex/problembook/problems/prob\_s3.4.tex:393-394 \[clp3.problembook.prob\_s3.4; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The hint refers to 'the total surface area of (b) (ii)' as though the part label were an object. Evidence: Both surfaces intend the total surface area requested in part (b)(ii), but neither states that relation clearly.
~~~~

**Correction or proposal**

~~~~text
Rephrase as 'The total surface area requested in part (b)(ii) ...'. Both Indonesian targets make the intended reference explicit.
~~~~

**Evidence**

~~~~text
inherited_source_ambiguous_part_reference; severity=medium; unit=clp3.problembook.prob_s3.4; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0236

## CLP3-SRC-0241

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.4.ptx:457,459 \[clp3.problembook.prob\_s3.4; PreTeXt\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The nested answer labels are written '(b)-(i)' and '(b)-(ii)' instead of the standard part labels. Evidence: The paired LaTeX source uses '(b) (i)' and then '(ii)' without the hyphens; the sealed Indonesian PreTeXt target retains the first hyphen but normalizes the second label.
~~~~

**Correction or proposal**

~~~~text
Remove the hyphens and format both nested labels consistently as (b)(i) and (b)(ii). The Indonesian PreTeXt target contains a partial normalization that should be completed in the Indonesian text.
~~~~

**Evidence**

~~~~text
inherited_pretext_nested_answer_label_defect; severity=low; unit=clp3.problembook.prob_s3.4; surfaces=PreTeXt
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0241

## CLP3-SRC-0237

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.4.ptx:598-599;latex/problembook/problems/prob\_s3.4.tex:514-515 \[clp3.problembook.prob\_s3.4; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The phrase 'which is polar coordinates is becomes' is grammatically malformed. Evidence: The same clause in both formats contains duplicated finite verbs and omits the preposition needed for conversion to polar coordinates.
~~~~

**Correction or proposal**

~~~~text
Replace it with 'which in polar coordinates becomes ...'. Both Indonesian targets render the conversion naturally.
~~~~

**Evidence**

~~~~text
inherited_source_grammar_defect; severity=low; unit=clp3.problembook.prob_s3.4; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0237

## CLP3-SRC-0247

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.5.ptx:1403;latex/problembook/problems/prob\_s3.5.tex:1181 \[clp3.problembook.prob\_s3.5; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The word 'inequalities' is misspelled as 'inequalties'. Evidence: The same spelling defect occurs on both maintained surfaces.
~~~~

**Correction or proposal**

~~~~text
Correct 'inequalties' to 'inequalities'. Both Indonesian targets use 'pertidaksamaan'.
~~~~

**Evidence**

~~~~text
inherited_source_spelling_defect; severity=low; unit=clp3.problembook.prob_s3.5; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0247

## CLP3-SRC-0248

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.5.ptx:1611;latex/problembook/problems/prob\_s3.5.tex:1356 \[clp3.problembook.prob\_s3.5; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The phrase 'Here is are sketches' contains conflicting singular and plural verb forms. Evidence: The same malformed construction occurs on both maintained surfaces.
~~~~

**Correction or proposal**

~~~~text
Replace it with 'Here are sketches'. Both Indonesian targets render the plural construction naturally.
~~~~

**Evidence**

~~~~text
inherited_source_grammar_defect; severity=low; unit=clp3.problembook.prob_s3.5; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0248

## CLP3-SRC-0243

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.5.ptx:162;latex/problembook/problems/prob\_s3.5.tex:159 \[clp3.problembook.prob\_s3.5; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The phrase 'In the figure on the  below' is grammatically malformed. Evidence: The same phrase, including the doubled space, occurs on both maintained surfaces.
~~~~

**Correction or proposal**

~~~~text
Replace it with 'In the figure below'. Both Indonesian targets render the intended reference naturally.
~~~~

**Evidence**

~~~~text
inherited_source_grammar_defect; severity=low; unit=clp3.problembook.prob_s3.5; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0243

## CLP3-SRC-0249

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.5.ptx:1747;latex/problembook/problems/prob\_s3.5.tex:1460 \[clp3.problembook.prob\_s3.5; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The noun 'integral' is misspelled as 'intergal'. Evidence: The same spelling defect occurs on both maintained surfaces.
~~~~

**Correction or proposal**

~~~~text
Correct 'intergal' to 'integral'. Both Indonesian targets use the intended mathematical term.
~~~~

**Evidence**

~~~~text
inherited_source_spelling_defect; severity=low; unit=clp3.problembook.prob_s3.5; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0249

## CLP3-SRC-0242

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.5.ptx:18;latex/problembook/problems/prob\_s3.5.tex:17 \[clp3.problembook.prob\_s3.5; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The instruction says 'without using iteration' where the intended operation is iterated integration. Evidence: The wording occurs on both maintained surfaces and is imprecise in this integral-evaluation context.
~~~~

**Correction or proposal**

~~~~text
Replace 'iteration' with 'iterated integration'. Both Indonesian targets say 'tanpa menggunakan integral berulang'.
~~~~

**Evidence**

~~~~text
inherited_source_terminology_wording_defect; severity=low; unit=clp3.problembook.prob_s3.5; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0242

## CLP3-SRC-0250

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.5.ptx:1976;latex/problembook/problems/prob\_s3.5.tex:1645 \[clp3.problembook.prob\_s3.5; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The phrase 'intersects to plane y=0' uses an incorrect preposition and lacks an article. Evidence: The same malformed intersection statement occurs on both maintained surfaces.
~~~~

**Correction or proposal**

~~~~text
Replace it with 'intersects the plane y=0'. Both Indonesian targets render the relation naturally.
~~~~

**Evidence**

~~~~text
inherited_source_grammar_defect; severity=low; unit=clp3.problembook.prob_s3.5; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0250

## CLP3-SRC-0244

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.5.ptx:432-433;latex/problembook/problems/prob\_s3.5.tex:370-371 \[clp3.problembook.prob\_s3.5; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The phrase 'the inside integral is over over z' repeats 'over'. Evidence: The same duplicated preposition occurs across a line boundary on both maintained surfaces.
~~~~

**Correction or proposal**

~~~~text
Delete one occurrence of 'over'. Both Indonesian targets state the integration order once.
~~~~

**Evidence**

~~~~text
inherited_source_duplicate_word; severity=low; unit=clp3.problembook.prob_s3.5; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0244

## CLP3-SRC-0245

**Proposed** · corrected\_in\_target\_not\_reported

pretext/problems/prob\_s3.5.ptx:575;latex/problembook/problems/prob\_s3.5.tex:488 \[clp3.problembook.prob\_s3.5; PreTeXt;LaTeX\]

*Version*  
PreTeXt and LaTeX source readings

**Reading or claim**

~~~~text
The word 'condition' is misspelled as 'condtion'. Evidence: The same spelling defect occurs on both maintained surfaces.
~~~~

**Correction or proposal**

~~~~text
Correct 'condtion' to 'condition'. Both Indonesian targets use 'syarat'.
~~~~

**Evidence**

~~~~text
inherited_source_spelling_defect; severity=low; unit=clp3.problembook.prob_s3.5; surfaces=PreTeXt;LaTeX
~~~~

[Source](../../SOURCES.md#src-b2d3327695eb73) · CLP3-SRC-0245
