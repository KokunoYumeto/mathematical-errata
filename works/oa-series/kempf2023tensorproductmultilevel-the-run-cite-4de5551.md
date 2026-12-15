# Kempf2023TensorProductMultilevel (the run cites the work by this key; the record gives no title)

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

7 documented

## OA7-C7-2142-01

**Documented** · unneeded false assertion in the proof

Printedp94, Lemma5.1.13, proof sentence after the displayed linearization calculation; PDFpage102.

*Version*  
Kempf, R. (2023). The Tensor Product Multilevel Method for High-dimensional Meshfree Approximation. Doctoral dissertation, University of Bayreuth. Author-deposited PDF; submitted5October2022, defence2February2023.

**Reading or claim**

~~~~text
The proof asserts that the induced map \(f:V\otimes W\to W\) is bijective.
~~~~

**Correction or proposal**

~~~~text
Delete bijectivity. The universal property supplies a linear map \(f\); apply it to the tensor equality to prove(5.1.8), then apply \(\phi^{(2)}\) to prove(5.1.9). The statement and subsequent operator construction stand.
~~~~

**Evidence**

~~~~text
Take \(V=W=\mathbb R\) and \(\phi^{(1)}=0\). The induced \(f\) is the zero map from the nonzero tensor product \(\mathbb R\otimes\mathbb R\) to \(\mathbb R\), hence is not injective or surjective. Lemma5.1.13 permits this functional.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2142-01

## OA7-C7-2143-04

**Documented** · typographical wording

Printedp95 opening paragraph ofSection5.2; p96 first sentence; p97 sentence introducing two presentations in Theorem5.2.7.

*Version*  
Kempf, R. (2023). The Tensor Product Multilevel Method for High-dimensional Meshfree Approximation. Doctoral dissertation, University of Bayreuth. Author-deposited PDF; submitted5October2022, defence2February2023.

**Reading or claim**

~~~~text
Three minor prose slips occur in the transition from algebraic to normed tensors and in the norm proof.
~~~~

**Correction or proposal**

~~~~text
Read from, are, and on the one hand, respectively. These repairs do not change a mathematical statement.
~~~~

**Evidence**

~~~~text
The page images read form in the source-to-target construction phrase, fare before a consequence, and one the hand when contrasting two presentations.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2143-04

## OA7-C7-2143-01

**Documented** · incorrect quantifier in positivity proof

Printedp96, Theorem5.2.7 proof, final paragraph and first inequality; PDFpage104.

*Version*  
Kempf, R. (2023). The Tensor Product Multilevel Method for High-dimensional Meshfree Approximation. Doctoral dissertation, University of Bayreuth. Author-deposited PDF; submitted5October2022, defence2February2023.

**Reading or claim**

~~~~text
From \(A_t\ne0\), the text asserts \(\|A_t\phi\|>0\) for every unit functional \(\phi\).
~~~~

**Correction or proposal**

~~~~text
Choose one unit functional with \(A_t\phi\ne0\), which exists because \(A_t\ne0\), and keep that functional fixed across presentations. Alternatively use \(0\le\|A_t\phi\|\) for every unit functional, take their supremum and obtain \(0<\|A_t\|\le\gamma(t)\).
~~~~

**Evidence**

~~~~text
Let \(V=\mathbb R^2\) with Euclidean norm, \(W=\mathbb R\), \(t=e_1\otimes1\), and \(\phi(x_1,x_2)=x_2\). Then \(\|\phi\|=1\), but \(A_t\phi=0\), while \(A_t\ne0\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2143-01

## OA7-C7-2143-02

**Documented** · missing subscript changes the bound

Printedp97, Theorem5.2.7 proof, last multiline estimate before the final infimum; PDFpage105.

*Version*  
Kempf, R. (2023). The Tensor Product Multilevel Method for High-dimensional Meshfree Approximation. Doctoral dissertation, University of Bayreuth. Author-deposited PDF; submitted5October2022, defence2February2023.

**Reading or claim**

~~~~text
The final sum uses \(\|v_i\|_V\|w\|_W\), with the original second factor rather than the indexed presentation factor.
~~~~

**Correction or proposal**

~~~~text
Replace the second factor by \(\|w_i\|_W\). Then \(|\widetilde\phi(v_i)|\|w_i\|_W\le\|v_i\|_V\|w_i\|_W\), and taking the infimum proves the crossnorm equality.
~~~~

**Evidence**

~~~~text
In \(V=W=\mathbb R\), take \(v=w=1\) and the representation \(v\otimes w=(1/2)\otimes2\). The displayed incorrect right side is \(1/2\), whereas the left side is1.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2143-02

## OA7-C7-2145-01

**Documented** · extended range and full domain need to be stated

Printedp98, Definition5.2.9 and paragraph immediately following it; PDFpage106.

*Version*  
Kempf, R. (2023). The Tensor Product Multilevel Method for High-dimensional Meshfree Approximation. Doctoral dissertation, University of Bayreuth. Author-deposited PDF; submitted5October2022, defence2February2023.

**Reading or claim**

~~~~text
The displayed codomain of \(\alpha^*\) is \([0,\infty)\), although \(\alpha\) is arbitrary and the following paragraph permits unbounded product functionals. The displayed rule gives values only on elementary dual tensors.
~~~~

**Correction or proposal**

~~~~text
Define \(\alpha^*(v)=\sup_{\alpha(u)\le1}|\langle u,v\rangle|\in[0,\infty]\) for every finite dual tensor \(v\). First form the linear pairing on arbitrary finite sums; do not extend a norm linearly. Finiteness is exactly boundedness of the pairing functional, as proved in OA058V.
~~~~

**Evidence**

~~~~text
Let \(V=\ell^1(\mathbb N;\mathbb R)\), \(W=\mathbb R\), identify \(V\otimes W\) with \(V\), and put \(\alpha(x)=\sum_n|x_n|/n\). This is a norm. The original continuous functional \(f(x)=\sum_nx_n\) has norm1, but \(\alpha(ne_n)=1\) and \(f(ne_n)=n\), so \(\alpha^*(f\otimes1)=\infty\). Values on pure tensors alone also do not specify a norm on their linear span.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2145-01

## OA7-C7-2147-01

**Documented** · reversed terminology under the usual topology ordering

Printedp99, paragraph immediately before Theorem5.2.12 and the theorem displayed inequalities; PDFpage107.

*Version*  
Kempf, R. (2023). The Tensor Product Multilevel Method for High-dimensional Meshfree Approximation. Doctoral dissertation, University of Bayreuth. Author-deposited PDF; submitted5October2022, defence2February2023.

**Reading or claim**

~~~~text
The descriptive sentence calls the injective norm strongest and the projective norm weakest, in the reverse order to the displayed comparison.
~~~~

**Correction or proposal**

~~~~text
Use smallest/weakest for the injective norm and largest/strongest for the projective norm, under the usual norm/topology ordering. The quantitative inequality in Theorem5.2.12 is already correct.
~~~~

**Evidence**

~~~~text
On \(\ell^2\odot\ell^2\), put \(t_n=\sum_{i=1}^ne_i\otimes e_i\). The injective norm is1. The projective norm is at most \(n\) by this presentation and at least \(n\) by the norm-one bilinear form \(B_n(x,y)=\sum_{i=1}^nx_iy_i\). Thus \(\lambda(t_n/n)=1/n\to0\), while \(\gamma(t_n/n)=1\). The projective topology is strictly stronger in this example.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2147-01

## OA7-C7-2143-03

**Documented** · empty test set at a zero factor

Printedpp95–96, Definition5.2.2 equation(5.2.1) and equation(5.2.2); printedp98, Definition5.2.9 equation(5.2.5).

*Version*  
Kempf, R. (2023). The Tensor Product Multilevel Method for High-dimensional Meshfree Approximation. Doctoral dissertation, University of Bayreuth. Author-deposited PDF; submitted5October2022, defence2February2023.

**Reading or claim**

~~~~text
The norming suprema use unit spheres without a stated zero-space convention.
~~~~

**Correction or proposal**

~~~~text
Use closed unit balls, as in OA058R and OA058V, or explicitly exclude the zero spaces or declare the empty nonnegative supremum to be0. All tensor norm identities then include the zero factors.
~~~~

**Evidence**

~~~~text
If \(V=\{0\}\), then \(V^*=\{0\}\) has no unit vector, and the test set in(5.2.1) is empty. The zero tensor space similarly has no tensor of \(\alpha\)-norm1 in(5.2.5). The zero norm should have value0.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2143-03
