# Semi-classical analysis

Victor Guillemin and Shlomo Sternberg

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

10 documented

## OA7-C7-2261-01

**Documented** · wrong middle sign in a displayed resolvent identity

Section12.1, the second resolvent identity(12.2), p.391, compared with the resolvent definition on p.389.

*Version*  
Victor Guillemin and Shlomo Sternberg. (13 January2010). Semi-classical analysis. Author manuscript. · 13 January2010 · Author manuscript · https://math.mit.edu/~vwg/semiclassGuilleminSternberg.pdf

**Reading or claim**

~~~~text
The p.389 convention is \(R_T(z)=(zI-T)^{-1}\), but(12.2) prints \(R_A(z)-R_B(z)=R_A(z)(B-A)R_B(z)\). That middle sign is incorrect under the actual stated convention.
~~~~

**Correction or proposal**

~~~~text
Replace \(B-A\) by \(A-B\). Indeed \(A-B=(zI-B)-(zI-A)\), so two-sided inverse cancellation gives \(R_A(z)(A-B)R_B(z)=R_A(z)-R_B(z)\). The final two-element identity on the same authors’ p.431 already has the equivalent correct sign.
~~~~

**Evidence**

~~~~text
In the scalar Banach algebra, take \(A=0\), \(B=1\), \(z=2\). Both resolvents exist: \(R_A(2)=1/2\), \(R_B(2)=1\). The left side is \(-1/2\), whereas the printed right side is \(1/2\). All products are bounded and everywhere defined, so the historical unbounded-domain qualification cannot repair this example.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2261-01

## OA7-C7-2261-05

**Documented** · local missing sign in a finite resolvent expansion

Section12.7.3, commuting simplification after(12.32), p.432; repeated as the starting expression on p.433.

*Version*  
Guillemin, V., &amp; Sternberg, S. (2010, January13). Semi-classical analysis. Author manuscript. · 13 January2010 · Author manuscript · https://math.mit.edu/~vwg/semiclassGuilleminSternberg.pdf

**Reading or claim**

~~~~text
When \(a\) and \(b\) commute, the source replaces the correct summand \((-1)^j[R(z,a)(a-b)]^jR(z,a)\) by \(R(z,a)^{j+1}(a-b)^j\), losing \((-1)^j\).
~~~~

**Correction or proposal**

~~~~text
Retain the coefficient: \(\sum_{j=0}^n(-1)^jR(z,a)^{j+1}(a-b)^j+(-1)^{n+1}R(z,a)^{n+1}R(z,b)(a-b)^{n+1}\). Commutativity changes only factor order, not the coefficient. In the witness the repaired value is \(1/2+1/4+1/4=1\). The repetition on p.433 needs the same correction and is not counted separately.
~~~~

**Evidence**

~~~~text
Take scalar \(a=0\), \(b=1\), \(z=2\), and \(n=1\). Then \(R(z,a)=1/2\) and \(R(z,b)=1\). The printed simplified sum plus remainder equals \(1/2-1/4+1/4=1/2\), whereas(12.32) and the true resolvent equal \(1\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2261-05

## OA7-C7-2261-02

**Documented** · missing negative sign in an inverse exponent

Section12.7.3, the definitions of the two resolvents in the proof paragraph, p.431.

*Version*  
Victor Guillemin and Shlomo Sternberg. (13 January2010). Semi-classical analysis. Author manuscript. · 13 January2010 · Author manuscript · https://math.mit.edu/~vwg/semiclassGuilleminSternberg.pdf

**Reading or claim**

~~~~text
The paragraph defines \(\phi=R(z,a)=(zI-a)^{-1}\), but prints \(\psi=R(z,b)=(zI-b)^1\). The exponent on the second resolvent must also be \(-1\).
~~~~

**Correction or proposal**

~~~~text
Write \(\psi=R(z,b)=(zI-b)^{-1}\). The preceding abstract inverse identity then yields exactly the following correctly printed formula \(R(z,b)=R(z,a)+R(z,a)(b-a)R(z,b)\).
~~~~

**Evidence**

~~~~text
In the scalar algebra, let \(a=b=0\) and \(z=2\). Then \(R(2,b)=1/2\), while the printed expression \((2-b)^1\) is \(2\). Both elements satisfy the paragraph’s resolvent hypotheses.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2261-02

## OA7-C7-2261-03

**Documented** · spurious equality for an inverse

Section12.7.3, the first display after the definition of the auxiliary element near the bottom of p.431.

*Version*  
Victor Guillemin and Shlomo Sternberg. (13 January2010). Semi-classical analysis. Author manuscript. · 13 January2010 · Author manuscript · https://math.mit.edu/~vwg/semiclassGuilleminSternberg.pdf

**Reading or claim**

~~~~text
After defining \(Q=\phi(\psi^{-1}-\phi^{-1})=\phi\psi^{-1}-I\), the source inserts \((I+Q)^{-1}=\phi\psi^{-1}-I\). That is not the inverse of \(I+Q\).
~~~~

**Correction or proposal**

~~~~text
Delete the spurious display, or replace it by \((I+Q)^{-1}=\psi\phi^{-1}\). The immediately following source lines already give the correct argument: \(I+Q=\phi\psi^{-1}\), and multiplying by \(\psi\phi^{-1}\) on either side gives \(I\).
~~~~

**Evidence**

~~~~text
Take the scalar algebra and \(\phi=\psi=1\). Both elements are invertible, \(Q=0\), and the printed equality becomes \(1=0\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2261-03

## OA7-C7-2261-06

**Documented** · local coefficient and bound-index errors in an operator identity

Section12.7.3, the left/right multiplication operator display near the bottom of p.432.

*Version*  
Guillemin, V., &amp; Sternberg, S. (2010, January13). Semi-classical analysis. Author manuscript. · 13 January2010 · Author manuscript · https://math.mit.edu/~vwg/semiclassGuilleminSternberg.pdf

**Reading or claim**

~~~~text
The lifted identity has summands \((L_{R(z,a)})^{j+1}C(a,b)^j\) without \((-1)^j\), and its remainder contains \((L_{R(z,a)})^{j+1}\) outside the summation. There is no bound value of \(j\) in that remainder.
~~~~

**Correction or proposal**

~~~~text
With \(C(a,b)=L_a-R_b\), use \(R_{R(z,b)}=\sum_{j=0}^n(-1)^j(L_{R(z,a)})^{j+1}C(a,b)^j+(-1)^{n+1}(L_{R(z,a)})^{n+1}R_{R(z,b)}C(a,b)^{n+1}\). Left multiplication commutes with right multiplication; applying this repaired operator identity to the identity element yields the correctly printed(12.33).
~~~~

**Evidence**

~~~~text
After correcting the remainder exponent to \(n+1\), the scalar example \(a=0\), \(b=1\), \(z=2\), \(n=1\), applied to the identity element, still gives \(1/2\) instead of \(1\) unless the alternating coefficient is restored. The free \(j\) cannot define an operator expression at all; the preceding geometric remainder has degree \(n+1\), and the following correct formula(12.33) uses precisely that degree.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2261-06

## OA7-C7-2261-04

**Documented** · local finite-sum index and sign errors

Section12.7.3, the second display on p.432, obtained by multiplying the preceding geometric identity on the right.

*Version*  
Guillemin, V., &amp; Sternberg, S. (2010, January13). Semi-classical analysis. Author manuscript. · 13 January2010 · Author manuscript · https://math.mit.edu/~vwg/semiclassGuilleminSternberg.pdf

**Reading or claim**

~~~~text
With \(Q=\phi(\psi^{-1}-\phi^{-1})\), the displayed finite sum is \(\sum_{j=0}^n Q^n\phi\), followed by the otherwise correct remainder \((-1)^{n+1}Q^{n+1}\psi\). Each summand should instead be \((-1)^jQ^j\phi\).
~~~~

**Correction or proposal**

~~~~text
Use \(\psi=\sum_{j=0}^n(-1)^jQ^j\phi+(-1)^{n+1}Q^{n+1}\psi\). The preceding source geometric identity is correct, and \((I+Q)^{-1}\phi=\psi\); multiplication on the right gives this repair without changing factor order. The immediately following numbered resolvent identity(12.32) already has the correct exponent and alternating coefficient.
~~~~

**Evidence**

~~~~text
For the exponent error take the scalar algebra, \(\phi=\psi=1\) and \(n=1\). Then \(Q=0\), so the printed right side is \(0\) while the left side is \(1\). To see the missing alternating coefficient independently, first repair the exponent and take \(\phi=1\), \(\psi=1/2\), \(n=1\); then \(Q=1\), and omitting the alternating coefficient gives \(1+1+1/2=5/2\) instead of \(\psi=1/2\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2261-04

## OA7-C6-2135-01

**Documented** · agreement and squared norm

p. 508, M21988–21993 and P29364–29369.

*Version*  
V. Guillemin and S. Sternberg, Semi-classical analysis, 13 January 2010 MIT copy, §15.16. M denotes its mathematical index and P its plain text extraction. Notes concern these readings, without inferring what may be printed differently. · 13 January 2010

**Reading or claim**

~~~~text
The joint subject for the condition and sum takes singular verbs. Only the numerical sum is named by the squared Hilbert–Schmidt norm.
~~~~

**Correction or proposal**

~~~~text
Separate the claims. The sum is independent of the basis, and the finiteness test therefore is also.
~~~~

**Evidence**

~~~~text
The displayed expression denotes a nonnegative scalar. The condition is that this scalar be finite.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Checked on 15 December 2026 against an image of the printed page (Anthropic Claude Opus 5.5 at effort max): p. 508: "This condition and sum does not depend on the orthonormal basis and is denoted by ‖A‖²\_HS".

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2135-01

## OA7-C6-2135-05

**Documented** · product measure convention for general spaces

p. 509, M22033–22039 and P29410–29417.

*Version*  
V. Guillemin and S. Sternberg, Semi-classical analysis, 13 January 2010 MIT copy, §15.16. M denotes its mathematical index and P its plain text extraction. Notes concern these readings, without inferring what may be printed differently. · 13 January 2010

**Reading or claim**

~~~~text
The assertion for an arbitrary measure space needs a product with dense rectangle span. Rectangle values alone need not determine the square-sum space without a finiteness hypothesis.
~~~~

**Correction or proposal**

~~~~text
Use the usual sigma-finite hypothesis, or specify the product construction with dense finite-measure rectangles. This conditional observation concerns freedom in extending rectangle values. The matrix-unit result needs no product measure.
~~~~

**Evidence**

~~~~text
On the Borel unit interval take the measure zero on countable sets and infinite on all others. Its square-integrable space is zero. On the Borel square assign a set infinite measure unless its off-diagonal part is covered by countably many horizontal and vertical lines. Otherwise assign Lebesgue measure of its diagonal preimage. This is countably additive since the coverable sets form a sigma ideal and the diagonal preimage preserves disjoint sums. A rectangle with one countable side has measure zero. A rectangle with two uncountable sides has infinite measure since after deleting countably many coordinates one can choose a pair of distinct points. Thus the rectangle values agree but the diagonal has measure one.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2135-05

## OA7-C6-2135-04

**Documented** · input and output order in kernel expansion

pp. 508–510, M21988, M22030 and M22054–22060, P29364, P29406 and P29428–29433.

*Version*  
V. Guillemin and S. Sternberg, Semi-classical analysis, 13 January 2010 MIT copy, §15.16. M denotes its mathematical index and P its plain text extraction. Notes concern these readings, without inferring what may be printed differently. · 13 January 2010

**Reading or claim**

~~~~text
The coefficients are defined input first, \(a_{ij}=(Ae_i,e_j)\), whereas \(E_{ij}\) sends \(e_j\) to \(e_i\). The concluding expansion uses the same two indices in both positions.
~~~~

**Correction or proposal**

~~~~text
Keep the source norm convention and use \(\sum a_{ji}K_{ij}\), or define matrix entries output first from the outset. The Hilbert–Schmidt norm is unchanged by transposition.
~~~~

**Evidence**

~~~~text
On the two-point counting space \(A=E_{12}\) has \(a_{21}=1\) and all other entries zero. The extracted kernel formula therefore gives \(E_{21}\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Checked on 15 December 2026 against an image of the printed page (Anthropic Claude Opus 5.5 at effort max): p. 508: "a\_ij := (Ae\_i, e\_j)"; p. 509: "E\_ij(x) := (x, e\_j)e\_i"; p. 510: "K = Σ a\_ij K\_ij with a\_ij the matrix of A as above".

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2135-04

## OA7-C6-2135-03

**Documented** · kernel integral and space letters

pp. 509–510, M22033–22052 and P29410–29427.

*Version*  
V. Guillemin and S. Sternberg, Semi-classical analysis, 13 January 2010 MIT copy, §15.16. M denotes its mathematical index and P its plain text extraction. Notes concern these readings, without inferring what may be printed differently. · 13 January 2010

**Reading or claim**

~~~~text
The domains change from \(M\) to \(V\) and \(Y\), and the differential changes from the specified measure.
~~~~

**Correction or proposal**

~~~~text
Both integrals should be over \(M\) against \(dm(y)\).
~~~~

**Evidence**

~~~~text
The space is \(\mathfrak H=L_2(M,dm)\) with \(e_{ij}\in L_2(M\times M)\), but the two displayed integrals are over \(V\) and \(Y\) against \(dy\).
~~~~

**Scope**  
Restated after a page check on 15 December 2026: the finding also said that the bar on e\_j(y) was missing; the page image shows the bar, so that part was a reading artefact and is withdrawn.

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. Checked on 15 December 2026 against an image of the printed page (Anthropic Claude Opus 5.5 at effort max): the page shows p. 509: "(E\_ij ψ)(x) = (ψ, e\_j)e\_i(x) = ∫\_V ψ(y) e\_j(y)-bar e\_i(x) dy = ∫\_Y K\_ij(x, y)ψ(y) dy", in the space ℌ = L\_2(M, dm). The bar on e\_j(y) is printed; the domains V and Y and the differential dy are as the finding says.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2135-03
