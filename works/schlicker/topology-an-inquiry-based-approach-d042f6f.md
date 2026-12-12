# Topology · An Inquiry-Based Approach

Steven Schlicker

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 historical · 118 reported

## O003-C003

**Reported** · font\_glyph

chapter\_01\_sets · repo/source/sec\_basic\_top.ptx · derivative line 47

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
literal Unicode hollow star is absent from the PDF font and rendered as a missing-glyph box
~~~~

**Correction or proposal**

~~~~text
represent the same symbol as semantic inline math <m>\\star</m>
~~~~

**Evidence**

~~~~text
schema pass; derivative PDF page 7 and HTML browser render show the star
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C003 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L4)

## O003-C002

**Reported** · upstream\_pdf\_typography

chapter\_01\_sets · repo/source/sec\_union\_int\_comp.ptx · authority lines 109-224

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the committed upstream PDF drops or weakly renders set-minus glyphs although source retains \\setminus
~~~~

**Correction or proposal**

~~~~text
preserve every source \\setminus and verify the derivative render
~~~~

**Evidence**

~~~~text
mathematics sequence preserved; derivative PDF page 10 visibly renders set difference throughout the proof
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C002 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L3)

## O003-C004

**Reported** · mathematical\_variable

chapter\_02\_functions · repo/source/sec\_fun\_set.ptx · authority line 10

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the definition of f(A) quantifies a in the undefined set C although A was declared as the domain subset
~~~~

**Correction or proposal**

~~~~text
replace a in C with a in A in the derivative formula
~~~~

**Evidence**

~~~~text
local context declares A subset X and the chapter summary independently gives f(C) with c in C
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C004 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L5)

## O003-C006

**Reported** · mathematical\_domain

chapter\_02\_functions · repo/source/sec\_fun\_set.ptx · authority line 14

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the definition assumes f:X to Y and B subset Y but defines f inverse of B using a in the unrelated subset A
~~~~

**Correction or proposal**

~~~~text
replace a in A with a in the full domain X in the derivative formula
~~~~

**Evidence**

~~~~text
by definition a preimage is taken over the full domain of f; the later summary correctly uses a in A only because its function there has domain A
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C006 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L7)

## O003-C015

**Reported** · source\_prose

chapter\_02\_functions · repo/source/sec\_func\_exer.ptx · authority line 144

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the source asks 'If f an injection?'
~~~~

**Correction or proposal**

~~~~text
translate the intended question 'Apakah f merupakan injeksi?'
~~~~

**Evidence**

~~~~text
local grammatical repair only; exercise topology is unchanged
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C015 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L16)

## O003-C009

**Reported** · mathematical\_codomain

chapter\_02\_functions · repo/source/sec\_func\_exer.ptx · authority line 162

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
choosing D subset B cannot make the already-declared f:A to B surjective unless the codomain is explicitly restricted
~~~~

**Correction or proposal**

~~~~text
state that the same rule is regarded as f:A to D
~~~~

**Evidence**

~~~~text
the preceding task similarly restricts the domain and the following task explicitly writes a restricted-domain/codomain function
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C009 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L10)

## O003-C014

**Reported** · source\_prose

chapter\_02\_functions · repo/source/sec\_func\_exer.ptx · authority line 29

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the source says 'that as exactly two preminages'
~~~~

**Correction or proposal**

~~~~text
translate the intended phrase as 'yang memiliki tepat dua prapeta'
~~~~

**Evidence**

~~~~text
local grammatical repair only; mathematical request is unchanged
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C014 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L15)

## O003-C010

**Reported** · mathematical\_typo

chapter\_02\_functions · repo/source/sec\_func\_exer.ptx · authority line 328

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the displayed identity for the preimage of a composite is missing its final closing parenthesis
~~~~

**Correction or proposal**

~~~~text
add the missing parenthesis
~~~~

**Evidence**

~~~~text
balanced formula is (h composed with g)^-1(O)=g^-1(h^-1(O))
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C010 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L11)

## O003-C011

**Reported** · mathematical\_subscript

chapter\_02\_functions · repo/source/sec\_func\_exer.ptx · authority line 385

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the inverse of f1 times f2 is printed as h1 times h1 although h_i was defined as the inverse of f_i
~~~~

**Correction or proposal**

~~~~text
replace the second h1 with h2
~~~~

**Evidence**

~~~~text
the product inverse acts coordinatewise and the immediately preceding definition assigns h2 as the inverse of f2
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C011 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L12)

## O003-C016

**Reported** · source\_prose

chapter\_02\_functions · repo/source/sec\_func\_exer.ptx · authority line 460

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the source omits 'is' in 'if g composed with f an injection'
~~~~

**Correction or proposal**

~~~~text
translate the intended conditional with a complete Indonesian predicate
~~~~

**Evidence**

~~~~text
local grammatical repair only; mathematical question is unchanged
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C016 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L17)

## O003-C012

**Reported** · mathematical\_composition

chapter\_02\_functions · repo/source/sec\_func\_exer.ptx · authority line 471

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the surjection question switches from the defined composite g composed with f to the domain-incompatible f composed with g
~~~~

**Correction or proposal**

~~~~text
restore g composed with f
~~~~

**Evidence**

~~~~text
the exercise introduction declares f:A to B and g:B to C; only g composed with f is defined
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C012 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L13)

## O003-C017

**Reported** · mathematical\_terminology

chapter\_02\_functions · repo/source/sec\_func\_exer.ptx · authority line 48

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the classification exercise warns about domain and range although its paired examples are designed to differ by codomain
~~~~

**Correction or proposal**

~~~~text
replace range with codomain in the derivative instruction
~~~~

**Evidence**

~~~~text
surjectivity is determined by comparing the range with the declared codomain; the rational-function pair has the same rule and domain but different codomains
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C017 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L18)

## O003-C013

**Reported** · missing\_hypothesis

chapter\_02\_functions · repo/source/sec\_func\_exer.ptx · authority lines 625-739

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the final true/false exercise uses f:X to Y throughout without introducing f X or Y locally
~~~~

**Correction or proposal**

~~~~text
add the hypothesis f:X to Y at the start of the exercise
~~~~

**Evidence**

~~~~text
all thirteen tasks then have declared domains for images and preimages
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C013 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L14)

## O003-C005

**Reported** · mathematical\_variable

chapter\_02\_functions · repo/source/sec\_func\_summ.ptx · authority line 66

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the summary declares f:A to B but then requires D to be a subset of the unrelated symbol Y
~~~~

**Correction or proposal**

~~~~text
replace Y with the declared codomain B in the derivative prose
~~~~

**Evidence**

~~~~text
the following preimage formula uses f(a) in D and therefore requires D subset B
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C005 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L6)

## O003-C007

**Reported** · mathematical\_direction

chapter\_02\_functions · repo/source/sec\_inv\_func.ptx · authority line 283

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
for g:B to C the source says g inverse maps B to C instead of C to B
~~~~

**Correction or proposal**

~~~~text
replace the stated domain and codomain of g inverse with C and B
~~~~

**Evidence**

~~~~text
the surrounding activity assumes bijections f:A to B and g:B to C and derives the inverse of g composed with f
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C007 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L8)

## O003-C008

**Reported** · mathematical\_typo

chapter\_02\_functions · repo/source/sec\_inv\_func.ptx · authority line 284

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the defined inverse composite is printed as f^{_1} composed with g inverse
~~~~

**Correction or proposal**

~~~~text
replace f^{_1} with f^{-1}
~~~~

**Evidence**

~~~~text
the next line and the theorem goal both state (g composed with f) inverse equals f inverse composed with g inverse
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C008 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L9)

## O003-C023

**Reported** · mathematical\_delimiter

chapter\_03\_metric\_spaces · repo/source/sec\_euclid\_rn.ptx · authority line 286

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the closing taxicab formula encloses each absolute coordinate difference in literal set braces
~~~~

**Correction or proposal**

~~~~text
remove the stray set braces while retaining the absolute-value bars
~~~~

**Evidence**

~~~~text
the formula now matches the chapter introduction and summary definitions of d_T
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C023 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L24)

## O003-C022

**Reported** · missing\_hypothesis

chapter\_03\_metric\_spaces · repo/source/sec\_euclid\_rn.ptx · authority lines 149-150

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the Cauchy-Schwarz proof treats a=sum y_i^2 as a positive quadratic coefficient without handling y=0
~~~~

**Correction or proposal**

~~~~text
dispose of y=0 separately and state y nonzero hence a>0 before using the quadratic formula
~~~~

**Evidence**

~~~~text
the denominator 2a and discriminant argument now have their required hypothesis
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C022 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L23)

## O003-C021

**Reported** · mathematical\_operator

chapter\_03\_metric\_spaces · repo/source/sec\_euclid\_rn.ptx · authority lines 23 and 277

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
both expanded Euclidean-distance formulas omit the plus sign before the final squared coordinate difference
~~~~

**Correction or proposal**

~~~~text
insert the missing plus signs
~~~~

**Evidence**

~~~~text
both expanded expressions now match the summation formula beside them
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C021 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L22)

## O003-C019

**Reported** · mathematical\_domain

chapter\_03\_metric\_spaces · repo/source/sec\_metric\_space.ptx · authority line 126

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the finite example declares X={a,b,c} but gives d the unrelated domain A times A
~~~~

**Correction or proposal**

~~~~text
replace A times A with X times X
~~~~

**Evidence**

~~~~text
the table and every subsequent quantifier use X
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C019 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L20)

## O003-C020

**Reported** · missing\_case

chapter\_03\_metric\_spaces · repo/source/sec\_metric\_space.ptx · authority lines 168-175

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the finite-metric proof quantifies only x and y although z occurs and then claims only the all-distinct cases remain without treating z=y
~~~~

**Correction or proposal**

~~~~text
quantify x y z and add the z=y degenerate triangle case
~~~~

**Evidence**

~~~~text
the proof now exhausts x=y x=z z=y and the three all-distinct inequalities
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C020 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L21)

## O003-C029

**Reported** · mathematical\_coordinate

chapter\_03\_metric\_spaces · repo/source/sec\_metric\_space\_exer.ptx · authority line 313

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the product-metric definition names its first point as (x_1,y_2) instead of (x_1,y_1)
~~~~

**Correction or proposal**

~~~~text
replace y_2 with y_1 in the first ordered pair
~~~~

**Evidence**

~~~~text
the displayed definition immediately below uses (x_1,y_1) and (x_2,y_2)
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C029 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L30)

## O003-C025

**Reported** · mathematical\_domain

chapter\_03\_metric\_spaces · repo/source/sec\_metric\_space\_exer.ptx · authority line 35

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the modular-metric exercise calls d a metric on R^2 even though d was defined only on X={1,3,5}
~~~~

**Correction or proposal**

~~~~text
state the unit-circle sentence as general motivation using a metric space such as R^2 rather than attributing d to R^2
~~~~

**Evidence**

~~~~text
the following open-ball definition remains general and d is used only on its declared domain X
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C025 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L26)

## O003-C031

**Reported** · source\_prose

chapter\_03\_metric\_spaces · repo/source/sec\_metric\_space\_exer.ptx · authority line 367

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the logarithmic-distance exercise asks 'Is d is a metric'
~~~~

**Correction or proposal**

~~~~text
translate the intended single-copula question
~~~~

**Evidence**

~~~~text
the mathematical function and domain are unchanged
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C031 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L32)

## O003-C033

**Reported** · source\_prose

chapter\_03\_metric\_spaces · repo/source/sec\_metric\_space\_exer.ptx · authority line 46

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the open-ball definition says 'is the the set'
~~~~

**Correction or proposal**

~~~~text
translate the intended single article
~~~~

**Evidence**

~~~~text
the displayed definition is unchanged
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C033 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L34)

## O003-C032

**Reported** · source\_punctuation

chapter\_03\_metric\_spaces · repo/source/sec\_metric\_space\_exer.ptx · authority lines 113-142

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
two descriptions of Euclidean betweenness open a parenthesis without closing it
~~~~

**Correction or proposal**

~~~~text
close the parenthetical explanations in Indonesian
~~~~

**Evidence**

~~~~text
both sentences now have balanced punctuation without changing their claims
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C032 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L33)

## O003-C027

**Reported** · mathematical\_domain

chapter\_03\_metric\_spaces · repo/source/sec\_metric\_space\_exer.ptx · authority lines 171-178

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the max-metric lemma places A and B in R^n although max A and max B require finite subsets of the ordered set R
~~~~

**Correction or proposal**

~~~~text
replace R^n with R
~~~~

**Evidence**

~~~~text
the scalar inequality is then well-defined and supplies the coordinatewise estimate used for d_M
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C027 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L28)

## O003-C028

**Reported** · mathematical\_value

chapter\_03\_metric\_spaces · repo/source/sec\_metric\_space\_exer.ptx · authority lines 251-253

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
from p=5 m=34 n=7 the source correctly obtains 27=27 times 5^0 but then prints t(43,7)=27
~~~~

**Correction or proposal**

~~~~text
replace it with t(34,7)=0
~~~~

**Evidence**

~~~~text
the arguments and exponent now follow the immediately preceding factorization
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C028 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L29)

## O003-C030

**Reported** · source\_prose

chapter\_03\_metric\_spaces · repo/source/sec\_metric\_space\_exer.ptx · authority lines 436-438

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the concavity task inserts the fragment 'an interval' after already declaring [0,infinity) and produces an ungrammatical hypothesis
~~~~

**Correction or proposal**

~~~~text
state separately that a and b lie in the declared interval
~~~~

**Evidence**

~~~~text
the intended domain and inequality are unchanged and all variables are locally bound
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C030 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L31)

## O003-C035

**Reported** · function\_type

chapter\_03\_metric\_spaces · repo/source/sec\_metric\_space\_exer.ptx · authority lines 472-473

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the proposed product-distance function is declared X times Y to R even though its inputs are ordered pairs of points of X times Y
~~~~

**Correction or proposal**

~~~~text
declare its domain as (X times Y) times (X times Y)
~~~~

**Evidence**

~~~~text
the displayed rule takes (a,b) and (c,d) as its two arguments
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C035 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L36)

## O003-C026

**Reported** · open\_ball\_boundary

chapter\_03\_metric\_spaces · repo/source/sec\_metric\_space\_exer.ptx · authority lines 99-103

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the rational-metric task says distance no more than 1 but immediately identifies the requested set as the open ball of radius 1
~~~~

**Correction or proposal**

~~~~text
use distance strictly less than 1 to agree with the displayed open-ball definition
~~~~

**Evidence**

~~~~text
B(b,r) was defined with d(y,b)<r in the same exercise set
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C026 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L27)

## O003-C034

**Reported** · source\_prose

chapter\_03\_metric\_spaces · repo/source/sec\_metric\_space\_summ.ptx · authority line 43

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the summary says 'These metric are different'
~~~~

**Correction or proposal**

~~~~text
translate the intended plural statement
~~~~

**Evidence**

~~~~text
all three named metrics remain the subject
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C034 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L35)

## O003-C024

**Reported** · mathematical\_operator

chapter\_03\_metric\_spaces · repo/source/sec\_metric\_space\_summ.ptx · authority line 53

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the summary's expanded Euclidean-distance formula omits the plus sign before the final squared coordinate difference
~~~~

**Correction or proposal**

~~~~text
insert the missing plus sign
~~~~

**Evidence**

~~~~text
the expansion now matches its adjacent summation formula
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C024 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L25)

## O003-C039

**Reported** · mathematical\_coordinate

chapter\_04\_metric\_space\_applications · repo/source/sec\_hamming.ptx · authority line 18

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the displayed general word repeats x_1 as its second coordinate
~~~~

**Correction or proposal**

~~~~text
replace the second x_1 with x_2
~~~~

**Evidence**

~~~~text
the corrected tuple now agrees with the indexed n-coordinate notation used in the definition immediately below
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C039 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L40)

## O003-C042

**Reported** · mathematical\_delimiter

chapter\_04\_metric\_space\_applications · repo/source/sec\_levenshtein.ptx · authority line 120

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the first spell-check candidate opens but does not close its quotation mark inside the displayed mathematics
~~~~

**Correction or proposal**

~~~~text
add the missing closing quotation mark to topography
~~~~

**Evidence**

~~~~text
all three candidate strings now have balanced quotation marks
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C042 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L43)

## O003-C040

**Reported** · source\_typo

chapter\_04\_metric\_space\_applications · repo/source/sec\_levenshtein.ptx · authority line 87

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the prose says 'a sting x' where the mathematical object is a string
~~~~

**Correction or proposal**

~~~~text
translate the intended word string as untai
~~~~

**Evidence**

~~~~text
the surrounding paragraph and every operation concern finite strings
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C040 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L41)

## O003-C043

**Reported** · mathematical\_domain

chapter\_04\_metric\_space\_applications · repo/source/sec\_levenshtein.ptx · authority lines 87-116

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the source calls the domain all possible words without fixing an alphabet, so the alleged metric domain is not a single well-defined set
~~~~

**Correction or proposal**

~~~~text
fix an alphabet Sigma, state that x and y are strings over it, and formulate the proof task on Sigma-star
~~~~

**Evidence**

~~~~text
deletion, insertion, and substitution are then closed operations on the stated set of finite strings
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C043 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L44)

## O003-C056

**Reported** · build\_configuration

chapter\_05\_greatest\_lower\_bounds · repo/source/chapters\_01\_05\_reader.ptx · Chapter 5 build wrapper

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the source uses custom macros glb and lub that are not defined in the current cumulative wrapper
~~~~

**Correction or proposal**

~~~~text
define lossless display macros for greatest and least upper bounds before strict PDF preflight
~~~~

**Evidence**

~~~~text
cumulative pinned-schema HTML build and strict XeLaTeX PDF build pass with both macros defined
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C056 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L57)

## O003-C044

**Reported** · mathematical\_hypothesis

chapter\_05\_greatest\_lower\_bounds · repo/source/sec\_dist\_point\_set.ptx · authority lines 10-11

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the completeness-axiom paraphrase says any subset of the reals bounded below has a greatest lower bound but omits nonemptiness
~~~~

**Correction or proposal**

~~~~text
require the subset to be nonempty
~~~~

**Evidence**

~~~~text
source-fidelity QA and pinned-schema validation pass; the empty set is bounded below but has no real infimum
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C044 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L45)

## O003-C045

**Reported** · mathematical\_hypothesis

chapter\_05\_greatest\_lower\_bounds · repo/source/sec\_dist\_point\_set.ptx · authority lines 60-64

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the least-upper-bound and supremum assertion omits nonemptiness
~~~~

**Correction or proposal**

~~~~text
require the subset to be nonempty
~~~~

**Evidence**

~~~~text
source-fidelity QA and pinned-schema validation pass; the empty set has no real supremum
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C045 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L46)

## O003-C053

**Reported** · notation\_definition

chapter\_05\_greatest\_lower\_bounds · repo/source/sec\_glb\_exer.ptx · authority line 340

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the exercise uses R positive without defining whether zero is included
~~~~

**Correction or proposal**

~~~~text
define R positive as the set of positive real numbers at first use
~~~~

**Evidence**

~~~~text
explicit element-insertion allowance and pinned-schema validation pass; the construction requires x greater than zero
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C053 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L54)

## O003-C049

**Reported** · function\_domain

chapter\_05\_greatest\_lower\_bounds · repo/source/sec\_glb\_exer.ptx · authority lines 126-131

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
C[a,b] is described as functions from R to R on [a,b], making the displayed supremum rule only a pseudometric when functions differ outside the interval
~~~~

**Correction or proposal**

~~~~text
define X as continuous functions f:[a,b] to R for a nonempty compact interval a<b
~~~~

**Evidence**

~~~~text
explicit protected-math allowances pass and the displayed supremum separates every distinct pair in X
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C049 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L50)

## O003-C050

**Reported** · mathematical\_hypothesis

chapter\_05\_greatest\_lower\_bounds · repo/source/sec\_glb\_exer.ptx · authority lines 279-303

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the quoted well-ordering principle omits nonempty and the proof invokes it before establishing the particular integer set S is nonempty
~~~~

**Correction or proposal**

~~~~text
state the principle for a nonempty integer subset and explicitly establish S is nonempty
~~~~

**Evidence**

~~~~text
source-fidelity QA and pinned-schema validation pass; the Archimedean property supplies an integer greater than nx
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C050 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L51)

## O003-C051

**Reported** · mathematical\_hypothesis

chapter\_05\_greatest\_lower\_bounds · repo/source/sec\_glb\_exer.ptx · authority lines 478-500

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the final true-false exercise uses infima and suprema after assuming only that S and T are bounded
~~~~

**Correction or proposal**

~~~~text
require S and T to be nonempty bounded subsets
~~~~

**Evidence**

~~~~text
source-fidelity QA and pinned-schema validation pass; empty bounded subsets have no real infimum or supremum
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C051 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L52)

## O003-C052

**Reported** · mathematical\_hypothesis

chapter\_05\_greatest\_lower\_bounds · repo/source/sec\_glb\_exer.ptx · authority lines 523-524

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the final point-to-set item uses d(x,A) without requiring A nonempty and leaves the metric on R unspecified
~~~~

**Correction or proposal**

~~~~text
require A nonempty and identify the Euclidean metric d_E
~~~~

**Evidence**

~~~~text
protected-math allowance and pinned-schema validation pass; the chapter definition requires A nonempty
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C052 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L53)

## O003-C054

**Reported** · notation\_consistency

chapter\_05\_greatest\_lower\_bounds · repo/source/sec\_glb\_intro.ptx · authority lines 24 30 and 40

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the opening example fixes the Euclidean metric d_E but alternates d and d_E for the resulting point-to-set distance
~~~~

**Correction or proposal**

~~~~text
use d_E consistently in the three example displays
~~~~

**Evidence**

~~~~text
four explicit protected-math allowances pass and the surrounding prose fixes the Euclidean metric
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C054 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L55)

## O003-C047

**Reported** · mathematical\_variable

chapter\_05\_greatest\_lower\_bounds · repo/source/sec\_glb\_summ.ptx · authority line 42

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the least-upper-bound condition calls k an upper bound for lowercase s instead of the declared set S
~~~~

**Correction or proposal**

~~~~text
replace s with S in the derivative formula
~~~~

**Evidence**

~~~~text
protected-math allowance is explicit and the surrounding statement declares only the set S
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C047 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L48)

## O003-C048

**Reported** · mathematical\_hypothesis

chapter\_05\_greatest\_lower\_bounds · repo/source/sec\_glb\_summ.ptx · authority line 50

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the point-to-set distance summary omits that A must be nonempty
~~~~

**Correction or proposal**

~~~~text
require A to be nonempty
~~~~

**Evidence**

~~~~text
source-fidelity QA and pinned-schema validation pass; the defining infimum is not a real number for an empty distance set
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C048 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L49)

## O003-C046

**Reported** · source\_typo

chapter\_05\_greatest\_lower\_bounds · repo/source/sec\_glb\_summ.ptx · authority line 8

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the summary says a lower bound or a subset instead of for a subset
~~~~

**Correction or proposal**

~~~~text
translate the intended preposition for
~~~~

**Evidence**

~~~~text
source-fidelity QA passes and the adjacent definition supplies the intended relation
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C046 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L47)

## O003-C059

**Reported** · mathematical\_choice

chapter\_06\_continuous\_functions · repo/source/sec\_cont\_func\_btwn.ptx · authority line 115

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
C is described as a function of epsilon alone despite being written C(a epsilon) and the proposed delta uses set braces rather than a scalar minimum
~~~~

**Correction or proposal**

~~~~text
state that delta depends on a and epsilon and use min of 1 and epsilon divided by 1 plus 2 absolute a
~~~~

**Evidence**

~~~~text
the corrected positive scalar choice is exactly the bound used by the proof that follows
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C059 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L60)

## O003-C057

**Reported** · mathematical\_symbol

chapter\_06\_continuous\_functions · repo/source/sec\_cont\_func\_btwn.ptx · authority line 16

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the prose defines the Euclidean metric d_E but the displayed rule names d_R
~~~~

**Correction or proposal**

~~~~text
replace d_R with d_E in the defining rule
~~~~

**Evidence**

~~~~text
the corrected symbol now agrees with the declared function and every subsequent use
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C057 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L58)

## O003-C058

**Reported** · mathematical\_reference

chapter\_06\_continuous\_functions · repo/source/sec\_cont\_func\_btwn.ptx · authority line 37

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the prose says to replace metric d although the surrounding definition uses d_E
~~~~

**Correction or proposal**

~~~~text
replace d with d_E
~~~~

**Evidence**

~~~~text
the repaired reference points to the metric actually used in the preceding definition
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C058 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L59)

## O003-C062

**Reported** · missing\_external\_surface

chapter\_06\_continuous\_functions · repo/source/sec\_cont\_func\_exer.ptx · authority line 181

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the sentence 'use the applet at to confirm' has neither a link nor an archived object
~~~~

**Correction or proposal**

~~~~text
link the prompt to the original dependency-free epsilon-delta lab packaged with the derivative
~~~~

**Evidence**

~~~~text
both Chapter 6 reader links resolve to the packaged lab; deterministic HTML preserves exact local bytes and the print prompt remains mathematically complete without it
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C062 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L63)

## O003-C061

**Reported** · mathematical\_variable

chapter\_06\_continuous\_functions · repo/source/sec\_cont\_func\_exer.ptx · authority lines 171-181

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the exercise fixes continuity at x equals 1 but asks for a bound involving undefined a
~~~~

**Correction or proposal**

~~~~text
replace f(a) with f(1)
~~~~

**Evidence**

~~~~text
the translated exercise now uses f(1) and Chapter 6 source QA receipts the sole protected-math change
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C061 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L62)

## O003-C065

**Reported** · missing\_hypothesis

chapter\_06\_continuous\_functions · repo/source/sec\_cont\_func\_exer.ptx · authority lines 257-266

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the integral formula is called a metric on C[a,b] without the necessary ordering assumption on the interval endpoints
~~~~

**Correction or proposal**

~~~~text
state a less than b before defining the function space and integral metric
~~~~

**Evidence**

~~~~text
with a less than b the nonnegative integral has the orientation required by the metric axioms; independent companion review confirmed the omission
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C065 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L66)

## O003-C060

**Reported** · mathematical\_domain

chapter\_06\_continuous\_functions · repo/source/sec\_cont\_func\_exer.ptx · authority lines 54-61

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the discrete metric is defined on arbitrary X but the prompt says the cited result proves it is a metric on R
~~~~

**Correction or proposal**

~~~~text
state that it is a metric on X
~~~~

**Evidence**

~~~~text
the translated exercise now uses X and Chapter 6 source QA receipts the sole protected-math change
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C060 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L61)

## O003-C064

**Reported** · unarchived\_interactive\_dependency

chapter\_06\_continuous\_functions · repo/source/sec\_cont\_func\_intro.ptx · authority lines 138-164

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the first two exploration prompts depend on a remote GeoGebra object absent from the frozen source closure and with no established copy grant
~~~~

**Correction or proposal**

~~~~text
replace the dependency with a separately identified original CC BY 4.0 offline-capable epsilon-delta lab while preserving both mathematical prompts
~~~~

**Evidence**

~~~~text
standalone live browser QA passed presets controls responsive reflow text and SVG alternatives sample-only disclosure no-network closure and zero lab console errors
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C064 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L65)

## O003-C063

**Reported** · source\_prose

chapter\_06\_continuous\_functions · repo/source/sec\_cont\_func\_intro.ptx · authority lines 25 28 and 42

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the English source has 'all of the value' duplicated 'if if' and 'require us to formally defining'
~~~~

**Correction or proposal**

~~~~text
translate the unambiguous intended prose naturally without reproducing the grammatical defects
~~~~

**Evidence**

~~~~text
the Indonesian translation states the same mathematical ideas with correct grammar and no protected-math change
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C063 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L64)

## O003-C071

**Reported** · mathematical\_classification

chapter\_07\_open\_balls · repo/source/sec\_cont\_neighborhoods.ptx · authority lines 71-75

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the paragraph after the counterexample activity calls the inverse image f inverse of B an open ball even though the activity has just shown it need not be one
~~~~

**Correction or proposal**

~~~~text
refer to the inverse image as a set that contains B(a delta), not as an open ball
~~~~

**Evidence**

~~~~text
the preceding activity and the displayed containment in the following theorem establish exactly the intended distinction
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C071 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L72)

## O003-C066

**Reported** · source\_typo

chapter\_07\_open\_balls · repo/source/sec\_cont\_neighborhoods.ptx · authority lines 82-83

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the theorem says f is a function a metric space X to Y and omits from
~~~~

**Correction or proposal**

~~~~text
translate the intended phrase as a function from X to Y
~~~~

**Evidence**

~~~~text
the declared domain and codomain plus every adjacent formulation establish the missing preposition
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C066 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L67)

## O003-C072

**Reported** · mathematical\_classification

chapter\_07\_open\_balls · repo/source/sec\_neighborhoods.ptx · authority lines 4-6

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the opening says the section introduces an open neighborhood although openness has not yet been defined and the section defines a neighborhood that need not itself be open
~~~~

**Correction or proposal**

~~~~text
refer to the introduced object simply as a neighborhood of a point
~~~~

**Evidence**

~~~~text
the displayed definition and the chapter's own continuity theorem use the broader neighborhood concept; open sets are deferred to the next chapter
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C072 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L73)

## O003-C070

**Reported** · mathematical\_variable

chapter\_07\_open\_balls · repo/source/sec\_open\_balls\_exer.ptx · authority line 94

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the weighted-graph exercise defines a metric on undeclared S although the graph metric space is declared as X immediately afterward
~~~~

**Correction or proposal**

~~~~text
replace S with X
~~~~

**Evidence**

~~~~text
the exercise introduces only X as the finite metric space and every subsequent reference uses X
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C070 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L71)

## O003-C069

**Reported** · missing\_imperative

chapter\_07\_open\_balls · repo/source/sec\_open\_balls\_exer.ptx · authority lines 141-154

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the quadratic-function task states that the inverse image contains an open ball instead of asking the learner to prove it, unlike the parallel linear task
~~~~

**Correction or proposal**

~~~~text
restore the intended imperative Show that before the containment claim
~~~~

**Evidence**

~~~~text
the parallel task structure and following instruction to conclude continuity establish the intended exercise prompt
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C069 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L70)

## O003-C068

**Reported** · source\_typo

chapter\_07\_open\_balls · repo/source/sec\_open\_balls\_summ.ptx · authority line 18

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the summary says is s neighborhood
~~~~

**Correction or proposal**

~~~~text
translate the unambiguous intended phrase is a neighborhood
~~~~

**Evidence**

~~~~text
the chapter definition and adjacent summary statements establish the intended article
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C068 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L69)

## O003-C080

**Reported** · source\_punctuation

chapter\_08\_open\_sets · repo/source/sec\_cont\_open\_sets.ptx · authority lines 63-65 and 135-139

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
two direct questions end with periods
~~~~

**Correction or proposal**

~~~~text
translate the questions with question marks
~~~~

**Evidence**

~~~~text
the interrogative syntax and surrounding activity prompt order make the intended punctuation certain
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C080 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L81)

## O003-C081

**Reported** · source\_prose

chapter\_08\_open\_sets · repo/source/sec\_interior\_set.ptx · authority lines 22-24 and 84-87

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the collection form has subject-verb disagreement and Then interior of A omits the article
~~~~

**Correction or proposal**

~~~~text
translate both statements with natural Indonesian agreement and grammar
~~~~

**Evidence**

~~~~text
the prose repairs do not change mathematical content or XML topology
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C081 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L82)

## O003-C075

**Reported** · mathematical\_containment

chapter\_08\_open\_sets · repo/source/sec\_interior\_set.ptx · authority lines 71-78

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the paragraph calls Int(A) the largest open subset of X that contains A and thereby reverses the required inclusion
~~~~

**Correction or proposal**

~~~~text
state that Int(A) is the largest open subset of X contained in A
~~~~

**Evidence**

~~~~text
the definition gives Int(A) as a subset of A and the immediately following theorem states the correct largest-open-subset characterization
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C075 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L76)

## O003-C074

**Reported** · mathematical\_containment

chapter\_08\_open\_sets · repo/source/sec\_open\_sets.ptx · authority line 97

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the informal phrase an open ball B in O that contains x can be misread as elementhood of B in O
~~~~

**Correction or proposal**

~~~~text
state explicitly that B is contained in O and contains x
~~~~

**Evidence**

~~~~text
O is assumed to be a union of open balls so x belongs to a constituent ball contained in O
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C074 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L75)

## O003-C077

**Reported** · missing\_copula

chapter\_08\_open\_sets · repo/source/sec\_open\_sets\_exer.ptx · authority line 195

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the phrase if f a continuous function omits is
~~~~

**Correction or proposal**

~~~~text
translate the question with the complete predicate f merupakan fungsi kontinu
~~~~

**Evidence**

~~~~text
the repaired grammar preserves the stated continuity question without choosing a theorem target
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C077 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L78)

## O003-C076

**Reported** · mathematical\_variable

chapter\_08\_open\_sets · repo/source/sec\_open\_sets\_exer.ptx · authority lines 108-114

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the exercise declares the finite point set S but asks about the complement of undefined A
~~~~

**Correction or proposal**

~~~~text
replace R squared setminus A with R squared setminus S
~~~~

**Evidence**

~~~~text
S is the only finite point set declared in the exercise and its complement is the intended object
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C076 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L77)

## O003-C073

**Reported** · source\_prose

chapter\_08\_open\_sets · repo/source/sec\_open\_sets\_intro.ptx · authority line 13

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the source omits the articles in the phrase to be neighborhood of point a
~~~~

**Correction or proposal**

~~~~text
translate the intended relation naturally as a neighborhood of point a
~~~~

**Evidence**

~~~~text
the following definition confirms the intended neighborhood relation
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C073 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L74)

## O003-C087

**Reported** · source\_prose

chapter\_09\_sequences · repo/source/sec\_seq\_cont\_metric.ptx · authority line 201

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the phrase the f continuity of f contains a stray f
~~~~

**Correction or proposal**

~~~~text
remove the stray symbol
~~~~

**Evidence**

~~~~text
the repaired phrase is the continuity of f
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C087 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L88)

## O003-C088

**Reported** · source\_prose

chapter\_09\_sequences · repo/source/sec\_seq\_cont\_metric.ptx · authority line 243

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
be finding is a typographical error
~~~~

**Correction or proposal**

~~~~text
translate the intended phrase by finding
~~~~

**Evidence**

~~~~text
the sentence describes a proof method
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C088 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L89)

## O003-C085

**Reported** · source\_prose

chapter\_09\_sequences · repo/source/sec\_seq\_cont\_metric.ptx · authority line 4

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the phrase different ways to characterize is missing its mathematical object
~~~~

**Correction or proposal**

~~~~text
state that the section gives different ways to characterize continuity
~~~~

**Evidence**

~~~~text
the section title and all following results concern sequential characterizations of continuity
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C085 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L86)

## O003-C086

**Reported** · mathematical\_limit

chapter\_09\_sequences · repo/source/sec\_seq\_cont\_metric.ptx · authority line 96

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the proof states that the limit of f(a_n) equals a rather than f(a)
~~~~

**Correction or proposal**

~~~~text
replace a with f(a)
~~~~

**Evidence**

~~~~text
the theorem assumes a_n converges to a and asserts continuity of f
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C086 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L87)

## O003-C091

**Reported** · mathematical\_notation

chapter\_09\_sequences · repo/source/sec\_seq\_exer.ptx · authority line 137

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the ambient real-number symbol is plain R rather than the established real-number macro
~~~~

**Correction or proposal**

~~~~text
use the established R macro
~~~~

**Evidence**

~~~~text
the exercise concerns a sequence of rational numbers converging in the real numbers
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C091 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L92)

## O003-C096

**Reported** · mathematical\_notation

chapter\_09\_sequences · repo/source/sec\_seq\_exer.ptx · authority line 299

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the target function f is written as the parenthesized expression (f), which incorrectly resembles a one-term sequence
~~~~

**Correction or proposal**

~~~~text
write the convergence target as the function f
~~~~

**Evidence**

~~~~text
the sequence is (f_n), while its proposed pointwise limit is the single function f defined immediately above
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C096 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L97)

## O003-C092

**Reported** · mathematical\_domain

chapter\_09\_sequences · repo/source/sec\_seq\_exer.ptx · authority line 306

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
C[0,1] is described as continuous functions from R to R
~~~~

**Correction or proposal**

~~~~text
state continuous functions from [0,1] to R
~~~~

**Evidence**

~~~~text
the standard space C[0,1] and the following supremum metric both use the compact interval domain
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C092 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L93)

## O003-C093

**Reported** · mathematical\_notation

chapter\_09\_sequences · repo/source/sec\_seq\_exer.ptx · authority line 312

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
C[01] omits the comma
~~~~

**Correction or proposal**

~~~~text
replace C[01] with C[0,1]
~~~~

**Evidence**

~~~~text
the same exercise defines and uses C[0,1]
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C093 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L94)

## O003-C094

**Reported** · mathematical\_scope

chapter\_09\_sequences · repo/source/sec\_seq\_exer.ptx · authority lines 135-145

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the rational sequence converging to sqrt(2) is called a counterexample to the literal converse although the retained converse assumes the limit a lies in the subspace Y
~~~~

**Correction or proposal**

~~~~text
state that the literal converse with all hypotheses retained is true; then present the example only as ambient convergence to a point outside the subspace
~~~~

**Evidence**

~~~~text
the subspace metric is the restriction of the ambient metric, so convergence to a point of Y is equivalent in the two spaces; the sqrt(2) example instead demonstrates failure of convergence in Y when the ambient limit lies outside Y
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C094 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L95)

## O003-C083

**Reported** · mathematical\_variable

chapter\_09\_sequences · repo/source/sec\_seq\_intro.ptx · authority line 197

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the Euclidean-distance equality has d_E(a,y) on the left but absolute value x-y on the right
~~~~

**Correction or proposal**

~~~~text
replace the first argument a with x
~~~~

**Evidence**

~~~~text
the surrounding comparison uses arbitrary points x and y
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C083 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L84)

## O003-C084

**Reported** · mathematical\_variable

chapter\_09\_sequences · repo/source/sec\_seq\_intro.ptx · authority line 208

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the taxicab metric repeats the coordinates y_1,y_1
~~~~

**Correction or proposal**

~~~~text
replace the second occurrence with y_1,y_2
~~~~

**Evidence**

~~~~text
a point of R squared requires the two coordinates y_1 and y_2
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C084 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L85)

## O003-C082

**Reported** · mathematical\_inequality

chapter\_09\_sequences · repo/source/sec\_seq\_intro.ptx · authority line 97

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the hypothesis uses n greater than or equal to N but the proof writes the stricter n greater than N
~~~~

**Correction or proposal**

~~~~text
use n greater than or equal to N consistently
~~~~

**Evidence**

~~~~text
the epsilon definition and chosen threshold require the non-strict inequality
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C082 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L83)

## O003-C089

**Reported** · source\_prose

chapter\_09\_sequences · repo/source/sec\_seq\_summ.ptx · authority line 20

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
to m metric space contains a stray m
~~~~

**Correction or proposal**

~~~~text
translate the intended phrase to a metric space
~~~~

**Evidence**

~~~~text
the summary statement requires an indefinite article and no variable m
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C089 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L90)

## O003-C095

**Historical** · audit\_reversal

chapter\_09\_sequences · repo/source/sec\_seq\_summ.ptx · authority lines 3-23

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
an earlier derivative audit incorrectly classified the source list nested in a paragraph as invalid
~~~~

**Correction or proposal**

~~~~text
restore the source-valid nested list topology
~~~~

**Evidence**

~~~~text
the pinned PreTeXt 1.7.5 TextParagraph model explicitly permits List; moving the list to section level is invalid and the cumulative Chapters 1-11 wrapper passes only after restoration
~~~~

**Scope**  
Edition decision · superseded

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C095 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L96)

## O003-C100

**Reported** · mathematical\_indexing

chapter\_10\_closed\_sets\_metric · repo/source/sec\_closed\_limits\_seq.ptx · authority lines 12-15

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the sequence a_n=1/n indexed by every positive integer is claimed to lie in A=(0,1), but a_1=1 is not in A
~~~~

**Correction or proposal**

~~~~text
use a_n=1/(n+1) for every positive integer n
~~~~

**Evidence**

~~~~text
the repaired sequence lies in both A=(0,1) and B=[0,1] and retains the intended limit 0 with standard positive-integer indexing
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C100 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L101)

## O003-C101

**Reported** · mathematical\_notation

chapter\_10\_closed\_sets\_metric · repo/source/sec\_closed\_set\_exer.ptx · authority line 40

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the set-builder expression for {1/n} omits its bound variable after the vertical bar
~~~~

**Correction or proposal**

~~~~text
insert n before the membership relation n in Z+
~~~~

**Evidence**

~~~~text
the numerator sequence and positive-integer domain require the missing index n
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C101 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L102)

## O003-C102

**Reported** · mathematical\_identity

chapter\_10\_closed\_sets\_metric · repo/source/sec\_closed\_set\_exer.ptx · authority line 90

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the asserted identity A union A^i = A union A' is false in general because A^i is already contained in A
~~~~

**Correction or proposal**

~~~~text
replace the left side with A' union A^i
~~~~

**Evidence**

~~~~text
every point of A is either a limit point or an isolated point in a metric space; hence A' union A^i equals A union A' and the next task states the needed containment
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C102 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L103)

## O003-C103

**Reported** · mathematical\_notation

chapter\_10\_closed\_sets\_metric · repo/source/sec\_closed\_set\_exer.ptx · authority lines 204-207

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the prose defines the distance from x to A but the displayed left side is d(a,X)
~~~~

**Correction or proposal**

~~~~text
replace d(a,X) with d(x,A)
~~~~

**Evidence**

~~~~text
the infimum on the right is over a in A of d(x,a), and the following statement uses the same point-to-set notation
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C103 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L104)

## O003-C107

**Reported** · mathematical\_notation

chapter\_10\_closed\_sets\_metric · repo/source/sec\_closed\_set\_summ.ptx · authority line 29

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the ambient metric-space expression is written =(R,d_E) with a spurious leading equals sign
~~~~

**Correction or proposal**

~~~~text
remove the leading equals sign
~~~~

**Evidence**

~~~~text
the phrase is as a subset of (R,d_E) and no equation occurs at that point
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C107 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L108)

## O003-C111

**Historical** · audit\_reversal

chapter\_10\_closed\_sets\_metric · repo/source/sec\_closed\_set\_summ.ptx · authority lines 3-96

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
an earlier derivative audit incorrectly classified the source list nested in a paragraph as invalid
~~~~

**Correction or proposal**

~~~~text
restore the source-valid nested list topology
~~~~

**Evidence**

~~~~text
the pinned PreTeXt 1.7.5 TextParagraph model explicitly permits List; moving the list to section level is invalid and the cumulative Chapters 1-11 wrapper passes only after restoration
~~~~

**Scope**  
Edition decision · superseded

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C111 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L112)

## O003-C108

**Reported** · mathematical\_equivalence

chapter\_10\_closed\_sets\_metric · repo/source/sec\_closed\_set\_summ.ptx · authority lines 50-51

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the summary states only that closed preimages imply continuity although the chapter theorem proves an equivalence
~~~~

**Correction or proposal**

~~~~text
state if and only if
~~~~

**Evidence**

~~~~text
thm_closed_sets_continuity_MS in the same chapter gives both directions
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C108 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L109)

## O003-C104

**Reported** · mathematical\_attribution

chapter\_10\_closed\_sets\_metric · repo/source/sec\_closed\_sets\_metric.ptx · authority line 106

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the complement-of-intersection identity is attributed to DeMoivre's Theorem
~~~~

**Correction or proposal**

~~~~text
identify it as De Morgan's law
~~~~

**Evidence**

~~~~text
the displayed identity is the arbitrary-family form of De Morgan's law, not de Moivre's formula
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C104 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L105)

## O003-C105

**Reported** · source\_prose

chapter\_10\_closed\_sets\_metric · repo/source/sec\_closed\_sets\_metric.ptx · authority line 112

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the clause and so it an open set omits the verb is
~~~~

**Correction or proposal**

~~~~text
translate the intended clause as and therefore it is an open set
~~~~

**Evidence**

~~~~text
the subject is an arbitrary union of open sets and the conclusion requires the copula
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C105 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L106)

## O003-C106

**Reported** · source\_prose

chapter\_10\_closed\_sets\_metric · repo/source/sec\_cont\_closed\_sets.ptx · authority line 15

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the phrase Let f be a function f repeats the function symbol
~~~~

**Correction or proposal**

~~~~text
recast the sentence as f is given and this function f maps X to Y while retaining both source math nodes
~~~~

**Evidence**

~~~~text
the sentence introduces one function f from X to Y and the structural translation keeps the source mathematics intact
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C106 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L107)

## O003-C099

**Reported** · mathematical\_variable

chapter\_10\_closed\_sets\_metric · repo/source/sec\_limit\_bound\_iso\_seq.ptx · authority lines 102-110

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the theorem introduces boundary point b but says the two constructed sequences converge to undefined x
~~~~

**Correction or proposal**

~~~~text
replace the convergence target x with b
~~~~

**Evidence**

~~~~text
the theorem hypothesis names b; its source exercise ex_CS_2 and the chapter summary both state the sequences converge to b
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C099 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L100)

## O003-C112

**Reported** · mathematical\_scope

chapter\_10\_closed\_sets\_metric · repo/source/sec\_limit\_bound\_iso\_seq.ptx · authority lines 58 and 73-82

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the prose can be read as claiming that the singular constant sequence (a) is the only sequence in A converging to isolated point a, although sequences with arbitrary finite prefixes also converge to a
~~~~

**Correction or proposal**

~~~~text
state that every sequence in A converging to a is eventually constant with value a
~~~~

**Evidence**

~~~~text
isolation forces all sufficiently late terms to equal a but imposes no restriction on a finite initial segment; the converse follows from the same eventual-constancy condition
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C112 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L113)

## O003-C109

**Reported** · source\_prose

chapter\_10\_closed\_sets\_metric · repo/source/sec\_limit\_bound\_iso\_seq.ptx · authority lines 58 and 81

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
plural sequences is paired with singular converges in two sentences
~~~~

**Correction or proposal**

~~~~text
translate with plural agreement
~~~~

**Evidence**

~~~~text
both clauses have sequences as their grammatical subject
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C109 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L110)

## O003-C110

**Reported** · source\_prose

chapter\_10\_closed\_sets\_metric · repo/source/sec\_limit\_closed.ptx · authority line 74

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the question What does the conclusion of part (b) tells us has an inflected verb after does
~~~~

**Correction or proposal**

~~~~text
translate the intended question What does the conclusion of part (b) tell us
~~~~

**Evidence**

~~~~text
English auxiliary does requires the base verb tell
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C110 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L111)

## O003-C097

**Reported** · mathematical\_variable

chapter\_10\_closed\_sets\_metric · repo/source/sec\_set\_closure.ptx · authority line 194

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the first case of the boundary-intersection proof concludes that the ambient space X is an element of the two closures rather than the point x
~~~~

**Correction or proposal**

~~~~text
replace the membership subject X with x
~~~~

**Evidence**

~~~~text
the case assumes x is a boundary point and proves x belongs to both closures; the following sentence states the resulting containment for x
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C097 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L98)

## O003-C098

**Reported** · mathematical\_variable

chapter\_10\_closed\_sets\_metric · repo/source/sec\_set\_closure.ptx · authority line 203

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the second case of the boundary-intersection proof concludes that the ambient space X is an element of the two closures rather than the point x
~~~~

**Correction or proposal**

~~~~text
replace the membership subject X with x
~~~~

**Evidence**

~~~~text
the case assumes x is a boundary point and proves x belongs to both closures; the following sentence states the resulting containment for x
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C098 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L99)

## O003-C114

**Reported** · mathematical\_scope

chapter\_11\_metric\_subspaces\_products · repo/source/sec\_open\_closed\_sub.ptx · authority lines 21-28

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
openness of O_A supplies a ball only for each a in O_A rather than for every a in A
~~~~

**Correction or proposal**

~~~~text
replace the quantified set A with O_A
~~~~

**Evidence**

~~~~text
the defining union and all subsequent uses already range over O_A
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C114 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L115)

## O003-C115

**Reported** · mathematical\_containment

chapter\_11\_metric\_subspaces\_products · repo/source/sec\_open\_closed\_sub.ptx · authority lines 63-75

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the reverse-implication activity asks for a ball in A contained in A which is automatic and does not prove openness
~~~~

**Correction or proposal**

~~~~text
ask for the natural ball B_A(a,delta) contained in O_A
~~~~

**Evidence**

~~~~text
B_A(a,delta)=B_X(a,delta) intersection A is contained in O_X intersection A=O_A
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C115 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L116)

## O003-C119

**Reported** · mathematical\_scope

chapter\_11\_metric\_subspaces\_products · repo/source/sec\_prod\_metric.ptx · authority lines 134-143

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
any number overclaims the displayed unweighted Euclidean construction while the following definition quantifies only i=1 through n
~~~~

**Correction or proposal**

~~~~text
state any finite number of metric spaces
~~~~

**Evidence**

~~~~text
the displayed sum and product are finite and indexed by a positive integer n
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C119 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L120)

## O003-C116

**Reported** · mathematical\_variable

chapter\_11\_metric\_subspaces\_products · repo/source/sec\_prod\_metric.ptx · authority lines 4 and 12

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the first factor is introduced twice as (X,d_1) although every product and coordinate uses X_1
~~~~

**Correction or proposal**

~~~~text
replace X with X_1 in both factor declarations
~~~~

**Evidence**

~~~~text
the paired factor is X_2 and all displayed domains and coordinates use X_1 times X_2
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C116 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L117)

## O003-C117

**Reported** · mathematical\_inequality

chapter\_11\_metric\_subspaces\_products · repo/source/sec\_prod\_metric.ptx · authority lines 60-75

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the triangle proof falsely drops a positive cross term and asserts d(x,z)^2 is at most d(x,y)^2+d(y,z)^2
~~~~

**Correction or proposal**

~~~~text
apply Cauchy-Schwarz to bound the cross term and obtain d(x,z)^2 at most (d(x,y)+d(y,z))^2 before taking square roots
~~~~

**Evidence**

~~~~text
Cauchy-Schwarz gives d_1(x_1,y_1)d_1(y_1,z_1)+d_2(x_2,y_2)d_2(y_2,z_2) at most d(x,y)d(y,z)
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C117 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L118)

## O003-C118

**Reported** · mathematical\_ambient\_space

chapter\_11\_metric\_subspaces\_products · repo/source/sec\_prod\_metric.ptx · authority lines 85-90

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the real intervals [1,2] and [3,4] are called subspaces of R squared without an embedding
~~~~

**Correction or proposal**

~~~~text
replace the ambient space with (R,d_E)
~~~~

**Evidence**

~~~~text
their Cartesian product is then the intended rectangle in R squared
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C118 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L119)

## O003-C123

**Reported** · mathematical\_classification

chapter\_11\_metric\_subspaces\_products · repo/source/sec\_sub\_metric\_exer.ptx · authority line 6

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the pair (R,d_E) is called a topological space although d_E is a metric rather than a topology
~~~~

**Correction or proposal**

~~~~text
replace topological space with metric space
~~~~

**Evidence**

~~~~text
the chapter and exercise use the Euclidean metric and metric-subspace definition
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C123 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L123)

## O003-C126

**Reported** · mathematical\_domain

chapter\_11\_metric\_subspaces\_products · repo/source/sec\_sub\_metric\_exer.ptx · authority lines 165-170

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the function f is declared only on E^m but the asserted distance identity quantifies arbitrary elements of H
~~~~

**Correction or proposal**

~~~~text
replace H with E^m in that quantifier
~~~~

**Evidence**

~~~~text
f((x_n)) and f((y_n)) are defined only when both sequences lie in E^m
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C126 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L126)

## O003-C127

**Reported** · function\_domain

chapter\_11\_metric\_subspaces\_products · repo/source/sec\_sub\_metric\_exer.ptx · authority lines 226-243

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
both true-false product-distance functions take two product points but are declared only on X times Y
~~~~

**Correction or proposal**

~~~~text
declare each function from (X times Y) times (X times Y) to R
~~~~

**Evidence**

~~~~text
each displayed rule has two ordered-pair arguments
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C127 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L127)

## O003-C128

**Reported** · mathematical\_notation

chapter\_11\_metric\_subspaces\_products · repo/source/sec\_sub\_metric\_exer.ptx · authority lines 35-37

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the subspace metric is abbreviated as d restricted to O although its two-variable domain is O times O
~~~~

**Correction or proposal**

~~~~text
write the restricted metric as d restricted to O times O
~~~~

**Evidence**

~~~~text
the chapter definition declares a subspace metric by restricting d to A times A
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C128 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L128)

## O003-C124

**Reported** · function\_domain

chapter\_11\_metric\_subspaces\_products · repo/source/sec\_sub\_metric\_exer.ptx · authority lines 65-74

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the sum-distance rule takes two points of X times Y but its declared function domain contains only one product point
~~~~

**Correction or proposal**

~~~~text
declare d from (X times Y) times (X times Y) to R
~~~~

**Evidence**

~~~~text
the displayed rule has ordered-pair arguments (x_1,y_1) and (x_2,y_2)
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C124 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L124)

## O003-C125

**Reported** · function\_domain

chapter\_11\_metric\_subspaces\_products · repo/source/sec\_sub\_metric\_exer.ptx · authority lines 79-89

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the finite-product metric has only the point space as its function domain and then refers to undefined X
~~~~

**Correction or proposal**

~~~~text
define X as the finite product and declare d from X times X to R
~~~~

**Evidence**

~~~~text
the displayed rule evaluates d(x,y) for two elements x and y of that finite product
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C125 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L125)

## O003-C120

**Reported** · mathematical\_containment

chapter\_11\_metric\_subspaces\_products · repo/source/sec\_sub\_metric\_summ.ptx · authority lines 15-17

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the relative-open summary writes O_A=X intersection O which collapses to O
~~~~

**Correction or proposal**

~~~~text
replace X with the subspace A
~~~~

**Evidence**

~~~~text
this matches thm_relatively_open_ms in the same chapter
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C120 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L121)

## O003-C121

**Reported** · mathematical\_complement

chapter\_11\_metric\_subspaces\_products · repo/source/sec\_sub\_metric\_summ.ptx · authority lines 18-21

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the first closed-set characterization writes C_A=A intersection O_A for open O_A and therefore describes an open set
~~~~

**Correction or proposal**

~~~~text
restore the definition C_A=A setminus O_A
~~~~

**Evidence**

~~~~text
the subsequent ambient-closed intersection characterization remains correct
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C121 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L122)

## O003-C133

**Reported** · mathematical\_typing

chapter\_12\_topological\_spaces · repo/companion/chapter\_12\_source\_guides\_a.ptx · companion guide 01

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the source writes tau={a,b}, which is a set of points rather than a collection of subsets; the intended singleton collection is ambiguous
~~~~

**Correction or proposal**

~~~~text
state the literal type error and separately solve the intended tau={{a,b}} reading
~~~~

**Evidence**

~~~~text
the companion now preserves the source while making both readings explicit
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C133 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L133)

## O003-C134

**Reported** · mathematical\_closure

chapter\_12\_topological\_spaces · repo/companion/chapter\_12\_source\_guides\_a.ptx · companion guide 04

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
adding only {a,b,c} does not close the source collection under unions; {a} union {b,d} forces {a,b,d}, and further missing subsets follow
~~~~

**Correction or proposal**

~~~~text
add the missing pair {b,c} and four missing three-element subsets; identify the resulting power-set topology
~~~~

**Evidence**

~~~~text
finite closure computation gives all 16 subsets of X and proves the five additions are necessary
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C134 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L134)

## O003-C135

**Reported** · coverage\_and\_naming

chapter\_12\_topological\_spaces · repo/companion/chapter\_12\_source\_guides\_a.ptx · companion guide 05

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the source prompt asks for three finite and three nonfinite examples, and the original title conflated finite-subset collection with the cofinite topology
~~~~

**Correction or proposal**

~~~~text
include the requested examples and rename the guide to distinguish the failed finite-subset collection from the cofinite topology
~~~~

**Evidence**

~~~~text
the corrected guide answers every source subprompt and preserves the established glossary distinction
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C135 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L135)

## O003-C138

**Reported** · logical\_scope

chapter\_12\_topological\_spaces · repo/source/sec\_base\_top.ptx · authority line 337

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the discrete-topology basis task asks about a symbol tau that is not defined in that task
~~~~

**Correction or proposal**

~~~~text
refer directly to the discrete topology on X, whose topology is already defined as the power set
~~~~

**Evidence**

~~~~text
the clarification makes the intended topology explicit without changing the candidate basis or requested minimal addition
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C138 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L138)

## O003-C136

**Reported** · mathematical\_notation

chapter\_12\_topological\_spaces · repo/source/sec\_base\_top.ptx · authority line 38

*Version*  
Edition recorded at 43222b97d817628a37d5d1f81f12ef6e7d143b74

**Reading or claim**

~~~~text
the finite topology collection closes with X) rather than the required set brace X}
~~~~

**Correction or proposal**

~~~~text
replace the closing parenthesis with the set delimiter and preserve the listed topology
~~~~

**Evidence**

~~~~text
the correction restores the displayed collection as a set and changes no membership or topology claim
~~~~

**Scope**  
Edition decision · verified

[Source](../../SOURCES.md#src-23c3fc8eea576a) · O003-C136 · [Original passage or record](https://github.com/KokunoYumeto/program-matematika-indonesia/blob/43222b97d817628a37d5d1f81f12ef6e7d143b74/backend/course-capsule-v1/adapters/topology-capability-v1/input/00_control/SOURCE_CORRECTIONS.csv#L136)
