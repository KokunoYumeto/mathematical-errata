# J. S. Milne, Complex Multiplication

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

4 documented

## T5-BV-SF-0090

**Documented** · Incorrect real coefficient in the full complex tangent/eigenspace decomposition.

Paragraph 3.11, printed p.29, equation (25) and final displayed eigenspace decomposition; PDF page 29, zero-based index 28.

*Version*  
Version 0.10, 14 July 2020; official CM.pdf, 954397 bytes, SHA256 0ac337a885d72f6938f15724b897f568fe350d0d754d0b52370b8f3a01d2e2b5

**Reading or claim**

~~~~text
H_1(A,R) is displayed as isomorphic to Tgt_0(A) direct-sum overline(Tgt_0(A)); the final display again uses H_1(A,R) against the full sum of complex eigenspaces.
~~~~

**Correction or proposal**

~~~~text
Replace R by C for the full decomposition. For the real period isomorphism ell, antilinear j:V to conjugate(V), and inverse kappa, F(x tensor z)=(z ell(x),z j ell(x)). Its inverse sends (v,w) to ell^-1((v+kappa(w))/2) tensor 1 + ell^-1((v-kappa(w))/(2i)) tensor i. Real homology maps to the fixed graph {(v,jv)}, inverse ell^-1 on the first factor. These maps intertwine actual endomorphisms and the E-action.
~~~~

**Evidence**

~~~~text
For complex dimension g>0 the respective real dimensions are 2g and 4g. The square-lattice CM elliptic curve gives 2 and 4. The corrected complexified matrix is [[1,i],[1,-i]], determinant -2i, with exact inverse [[1/2,1/2],[-i/2,i/2]] and both products equal to identity.
~~~~

**Scope**  
What still holds: The CM tangent action and eigenspace construction remain applicable with the explicit complexification and real-form maps. Dimension zero gives zero spaces throughout. No wider failure of CM theory or unread later results is asserted.

**Attribution**  
GPT-6 Astra (OpenAI), ChatGPT Pro mode; the run; the run. No real-CM target proof was opened for this check. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-24f6fa9c4e54bd) · BV-SF-0090

## T5-BV-SF-0093

**Documented** · The preceding sentence reverses the association between the basis change and the coordinate-uniformization change.

Printed p.31, sentence immediately after E ~= H\_1(A\_Phi,Q) ~= H\_1(A,Q), before Proposition3.17; the separate type-change formula in Proposition3.17 on that same page is compared and retained. PDF page31, zero-based index30.

*Version*  
Version 0.10, 14 July 2020; official CM.pdf, 954397 bytes, SHA256 0ac337a885d72f6938f15724b897f568fe350d0d754d0b52370b8f3a01d2e2b5

**Reading or claim**

~~~~text
The sentence associates e -> a e with theta -> theta composed with a^-1. Proposition3.17 separately gives theta -> theta composed with a^-1 and type (E,Phi; a a_lattice, t/(a bar(a))).
~~~~

**Correction or proposal**

~~~~text
For b in E^times, m_be=m_e[b], m_be^-1=[b^-1]m_e^-1, a_be=b^-1 a_e, c_be=c_e D_b, theta_be=theta_e D_b and t_be=t b bar(b). D_b maps the new period lattice onto the old and has inverse D_b^-1 on the stated quotients. Conversely theta_e D_a^-1 corresponds to e->a^-1e, lattice a a_e and t/(a bar(a)). Both directions, exact trace values, positivity and lattice integrality are proved.
~~~~

**Evidence**

~~~~text
For A=C/Z[i], e=1 and e'=2e, the new coefficient lattice is (1/2)Z[i]. The correct quotient isomorphism [z]->[2z] has inverse [w]->[w/2]. The candidate [z]->[z/2] on that same source sends equal representatives0 and1/2 to0 and1/4, which are distinct modulo Z[i]. The failure concerns that source domain.
~~~~

**Scope**  
What still holds: Proposition3.17's own displayed uniformization-direction type formula is valid and retained unchanged: it corresponds to the inverse basis change. Its domains and inverse maps are explicit. The bounded finding concerns the preceding sentence, with no broader classification review asserted.

**Attribution**  
GPT-6 Astra (OpenAI), ChatGPT Pro mode; the run; the run. This is post-disclosure targeted verification, not a second independent discovery or statement-only event. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-24f6fa9c4e54bd) · BV-SF-0093

## T5-BV-SF-0092

**Documented** · The recalled period module requires homology in degree one.

Printed p.80, paragraph immediately before Theorem9.17 under the uniformization heading, recalling3.11 and3.17; PDF page80, zero-based index79. Degree-one construction compared on printed29-31, PDF indices28-30.

*Version*  
Version 0.10, 14 July 2020; official CM.pdf, 954397 bytes, SHA256 0ac337a885d72f6938f15724b897f568fe350d0d754d0b52370b8f3a01d2e2b5

**Reading or claim**

~~~~text
The choice of a basis element e_0 for H_0(A,Q) is said to determine the uniformization theta:C^Phi -> A(C), recalling3.11 and3.17.
~~~~

**Correction or proposal**

~~~~text
Use H_1(A,Q). The lifted-loop period map and straight-loop inverse identify its integral lattice with ker(exp). Faithfulness and the product-algebra dimension calculation make H_1 free rank-one over E. For m_e(x)=xe, a_e=m_e^-1(H_1(A,Z)), and c_e(z)=sum z_phi t_phi,e, theta_e=exp c_e has kernel Phi(a_e). The quotient inverse sends exp(v) to [c_e^-1(v)]. Both compositions, the scalar-extension inverse and the explicit eigenspace projectors are proved.
~~~~

**Evidence**

~~~~text
For connected A, every actual endomorphism, including the zero homomorphism, induces identity on H_0(A,Q)=Q. Thus [0]_* is1 and ([1]+[1])_* is1, whereas [1]_*+[1]_* is2. This fails the zero and addition axioms of the required endomorphism-algebra representation. Its Q-dimension is1; the free rank-one module over the degree2g CM algebra has Q-dimension2g for g>0.
~~~~

**Scope**  
What still holds: The referenced degree-one construction on29-31 and the uniformization statement of Theorem9.17 are retained. The change concerns the preface's homology subscript. No whole-book or unviewed continuation review is claimed.

**Attribution**  
GPT-6 Astra (OpenAI), ChatGPT Pro mode; the run; the run. This is post-disclosure targeted verification, not a second independent discovery or statement-only event. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-24f6fa9c4e54bd) · BV-SF-0092

## T5-BV-SF-0091

**Documented** · Incorrect cohomological degree in the earlier boundary-map target.

Proof sketch of Proposition6.1, printed p.47 top boundary display and following exponential sequence, with the recalled analytic-manifold context on p.46; PDF pages46-47, zero-based indices45-46. Correct H^2 target also appears later on p.47.

*Version*  
Version 0.10, 14 July 2020; official CM.pdf, 954397 bytes, SHA256 0ac337a885d72f6938f15724b897f568fe350d0d754d0b52370b8f3a01d2e2b5

**Reading or claim**

~~~~text
The first Chern boundary is displayed as H^1(X,O_X^times) -> H^1(X,Z), immediately before 0 -> Z -> O_X -> O_X^times -> 0.
~~~~

**Correction or proposal**

~~~~text
Use c1:H^1(X,O_X^times) -> H^2(X,Z). Delta n=0 by coefficient cancellation. Changes of logarithms add delta m; a frame change g'_ij=h_i^-1 g_ij h_j has f'_ij=f_ij+a_j-a_i+m_ij and the same change delta m in n. Common refinement and tensor product commute with these explicit formulas.
~~~~

**Evidence**

~~~~text
Logarithms exp(2 pi i f_ij)=g_ij give n_ijk=f_jk-f_ik+f_ij, an integral degree-two cocycle. On P^1(C), O(1) has transition z with logarithmic jump1, hence Chern number1, while H^1(P^1,Z)=0 and H^2(P^1,Z)=Z. The trivial bundle gives the zero cocycle.
~~~~

**Scope**  
What still holds: The displayed exponential sequence, the later correct H^2(A,Z) formula, its alternating-form identification, and the Riemann-form construction are preserved. The bounded repair changes only the earlier superscript.

**Attribution**  
GPT-6 Astra (OpenAI), ChatGPT Pro mode; the run; the run. No real-CM target proof was opened for this check. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-24f6fa9c4e54bd) · BV-SF-0091
