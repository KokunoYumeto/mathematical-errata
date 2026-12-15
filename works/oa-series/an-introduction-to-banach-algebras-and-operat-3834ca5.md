# An introduction to Banach algebras and operator algebras

Laurent W. Marcoux

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

4 documented

## OA7-C7-2291-01

**Documented** · missing unital normalization hypothesis in a norm equality

Proposition5.11 and its complete proof, p68; the same unsupported isometry wording appears in the following Proposition5.12 proof.

*Version*  
Marcoux, L. W. (2021, April30). An introduction to Banach algebras and operator algebras. University of Waterloo. · 30 April2021 · Department of Pure Mathematics, University of Waterloo · https://www.math.uwaterloo.ca/~lwmarcou/notes/pmath810.pdf

**Reading or claim**

~~~~text
Proposition5.11 asserts \(\|\varphi\|=1\) for every nonzero multiplicative linear functional on a Banach algebra, explicitly reducing a nonunital algebra to its unitization. That reduction proves boundedness and contractivity, but it does not preserve the norm of the restricted functional. The subsequent5.12 proof describes the unrenormalized quotient-to-scalar isomorphism as isometric.
~~~~

**Correction or proposal**

~~~~text
Replace the general conclusion by \(0<\|\varphi\|\le1\). Equality follows when an identity of norm one is present, because \(\varphi(1)=1\). For a proof not presupposing continuity of the character, extend algebraically to \(\varphi^+(a,z)=\varphi(a)+z\) on the usual unitization. If \(|\varphi(a)|>\|a\|\), the element \(1-a/\varphi(a)\) is invertible by its Neumann series but has image zero under the unital multiplicative map \(\varphi^+\), a contradiction. In the proof of5.12, use the unique algebra isomorphism to \(\mathbb C\); no isometry is needed for the character-kernel bijection.
~~~~

**Evidence**

~~~~text
Take \(A=c_0(\mathbb N)\) with coordinatewise multiplication and \(\|a\|'=2\sup_j|a_j|\). This is a complete nonunital complex algebra and \(\|ab\|'\le\tfrac12\|a\|'\|b\|'\le\|a\|'\|b\|'\). Coordinate evaluation \(\varphi(a)=a_1\) is nonzero, linear and multiplicative. It satisfies \(|\varphi(a)|\le\|a\|'/2\), with equality at the first coordinate vector; hence \(\|\varphi\|=1/2\). For \(M=\ker\varphi\), the original quotient norm is \(\|a+M\|=2|a_1|\), so its scalar identification is not isometric either. This satisfies the actual nonunital source hypotheses; the norm-one convention onp16 applies to unital algebras.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2291-01

## OA7-C7-2291-02

**Documented** · local erroneous addition in a displayed equality chain

Proposition5.14, first displayed chain in the continuation of its proof, p70.

*Version*  
Marcoux, L. W. (2021, April30). An introduction to Banach algebras and operator algebras. University of Waterloo. · 30 April2021 · Department of Pure Mathematics, University of Waterloo · https://www.math.uwaterloo.ca/~lwmarcou/notes/pmath810.pdf

**Reading or claim**

~~~~text
The chain contains \(\beta((a,\lambda))=\varphi_\beta(a)+\lambda+\varphi_\gamma(a)+\lambda\) while assuming \(\varphi_\beta=\varphi_\gamma\). The middle addition doubles the common value.
~~~~

**Correction or proposal**

~~~~text
Replace that middle plus by equality, giving \(\beta((a,\lambda))=\varphi_\beta(a)+\lambda=\varphi_\gamma(a)+\lambda=\gamma((a,\lambda))\). The restriction map is then injective exactly as asserted.
~~~~

**Evidence**

~~~~text
Let \(A=c_0(\mathbb N)\), and take both \(\beta\) and \(\gamma\) to be the augmentation character of its unitization: \(\beta(a,\lambda)=\gamma(a,\lambda)=\lambda\). Their restrictions are both zero. At \((a,\lambda)=(0,1)\), the displayed left side is one while the erroneous middle sum is two.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2291-02

## OA7-C7-2290-01

**Documented** · scalar normalization does not preserve the defining product inequality

The paragraph following Definition2.2, beginning at the bottom of p.15 and continuing in the first two lines of p.16.

*Version*  
Marcoux, L. W. (2021, April30). An introduction to Banach algebras and operator algebras. University of Waterloo. · 30 April2021 · Department of Pure Mathematics, University of Waterloo · https://www.math.uwaterloo.ca/~lwmarcou/notes/pmath810.pdf

**Reading or claim**

~~~~text
The source defines a Banach algebra using a submultiplicative norm, then says that scaling that norm permits the assumption \(\|1\|=1\). Downward scalar normalization need not retain submultiplicativity.
~~~~

**Correction or proposal**

~~~~text
Use an equivalent algebra norm, rather than a scalar multiple: \(\lVert a\rVert_{\mathrm L}=\sup_{\|x\|\le1}\|ax\|\). It satisfies \(\|a\|/\|1\|\le\lVert a\rVert_{\mathrm L}\le\|a\|\), since \(a=a1\), and \(\lVert ab\rVert_{\mathrm L}\le\lVert a\rVert_{\mathrm L}\lVert b\rVert_{\mathrm L}\), since \(L_{ab}=L_aL_b\). Also \(L_1\) is the identity operator, so \(\lVert1\rVert_{\mathrm L}=1\). Equivalence preserves completeness. This is the valid normalization method; it does not assert that the original norm was already normalized.
~~~~

**Evidence**

~~~~text
Let \(A=\mathbb C^2\) have coordinatewise multiplication and \(\|(z,w)\|=|z|+|w|\). This norm is complete and submultiplicative because \(|zz'|+|ww'|\le(|z|+|w|)(|z'|+|w'|)\). Its identity \(1=(1,1)\) has norm \(2\). The only positive scalar multiple that gives this identity norm one is \(N=\|\cdot\|/2\). For the nonzero idempotent \(e=(1,0)\), \(N(e^2)=1/2>1/4=N(e)^2\). Thus the asserted scalar normalization loses the preceding definition.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2290-01

## OA7-C7-2294-01

**Documented** · local domain/codomain clarification in the inverse scalar map

Theorem2.37, scalar-map sentence in the proof, p26.

*Version*  
Marcoux, L. W. (2021, April30). An introduction to Banach algebras and operator algebras. University of Waterloo. · 30 April2021 · Department of Pure Mathematics, University of Waterloo · https://www.math.uwaterloo.ca/~lwmarcou/notes/pmath810.pdf

**Reading or claim**

~~~~text
After writing \(a=\lambda_a1_A\), the proof calls \(\varphi:a\mapsto\lambda_a1_A\) a complex-valued algebra isomorphism. The displayed value is an element of \(A\), whereas the declared codomain is \(\mathbb C\).
~~~~

**Correction or proposal**

~~~~text
Write \(\varphi:A\to\mathbb C\), \(\varphi(a)=\lambda_a\), and retain \(\iota:\mathbb C\to A\), \(\iota(\lambda)=\lambda1_A\), as its inverse. Then \(\|a\|=|\lambda_a|=|\varphi(a)|\) under the stated unit normalization.
~~~~

**Evidence**

~~~~text
For the normalized division algebra \(A=\{\lambda I_2:\lambda\in\mathbb C\}\subseteq M_2(\mathbb C)\), the displayed expression \(\lambda_aI_2\) is a matrix. The scalar-valued inverse of \(\iota:\mathbb C\to A\), \(\iota(\lambda)=\lambda I_2\), is instead \(\varphi(\lambda I_2)=\lambda\). This is a typing clarification, not a counterexample to the Gelfand–Mazur theorem.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2294-01
