# Applications of Vector Measures with Tensor Products of Banach Spaces

Philip Ludwig Scheberan

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

7 documented · 1 editorial

## OA7-C6-2125-03

**Documented** · notation in indexed version

Corollary 4.1.11 p. 51 proof lines 3832 and 3839.

*Version*  
TU Wien thesis, 26 September 2022. Indexed repository text. No conclusion about unseen print glyphs. · Diplomarbeit, TU Wien, 26 September 2022, doi:10.34726/hss.2022.101805

**Reading or claim**

~~~~text
The subscript for bounded maps changes to a capital letter, and the space of forms is written using two arguments separated by a comma.
~~~~

**Correction or proposal**

~~~~text
Use \(L_b(X,Y^*)\) and \(B(X\times Y)\) consistently as in the statement and the start of the proof.
~~~~

**Evidence**

~~~~text
The domain of the inverse map is the bounded operator space from the corollary statement. Its values are scalar forms on the Cartesian product.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2125-03

## OA7-C7-2218-01

**Documented** · dual-space quantifier label

Corollary7.1.7 proof, printed p.93, the final line in the displayed chain characterizing the kernel of the quotient map.

*Version*  
Scheberan, P. L. (2022, September 26). Applications of vector measures with tensor products of Banach spaces \[Diplomarbeit, Technische Universität Wien\]. https://doi.org/10.34726/hss.2022.101805 · Diplomarbeit, TU Wien, 26 September 2022, doi:10.34726/hss.2022.101805

**Reading or claim**

~~~~text
The final line quantifies \(y'\in Y\) in \(\sum_i y'(y_i)x_i'=0\). The preceding line correctly uses \(y'\in Y'\), and the application \(y'(y_i)\) requires a bounded scalar-linear functional on \(Y\).
~~~~

**Correction or proposal**

~~~~text
Replace the last quantifier by \(\forall y'\in Y'\). Then bounded dual functionals may be moved across the absolutely convergent vector series, and their point separation gives exactly the preceding equivalence.
~~~~

**Evidence**

~~~~text
For a general Banach space \(Y\), a vector of \(Y\) is not a map on \(Y\). In the concrete coordinate model \(Y=\mathbb C^2\), the vector \((1,0)\in Y\) cannot be applied to \((0,1)\in Y\) without supplying an additional identification with a functional. The source assumes no such identification. The immediately preceding quantified line supplies the correctly typed test space \(Y'\). This is a typing observation, not a counterexample to the corollary.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2218-01

## OA7-C7-2213-01

**Documented** · subspace label instead of the bounded set in a Minkowski-functional definition

Lemma 1.2.6(i), printed p.8, the displayed definition of the Minkowski functional; compare the first proof paragraph on the same page.

*Version*  
Scheberan, P. L. (2022, September 26). Applications of vector measures with tensor products of Banach spaces \[Diplomarbeit, Technische Universität Wien\]. https://doi.org/10.34726/hss.2022.101805 · Diplomarbeit, TU Wien, 26 September 2022, doi:10.34726/hss.2022.101805

**Reading or claim**

~~~~text
After defining \(Y=\operatorname{span}(K)\), part(i) prints \(\mu_K(y)=\inf\{t>0:y\in tY\}\) and says that this defines a norm on \(Y\). Because \(Y\) is a vector subspace, \(tY=Y\) for every \(t>0\); the printed expression therefore vanishes identically.
~~~~

**Correction or proposal**

~~~~text
Replace \(tY\) by \(tK\): \(\mu_K(y)=\inf\{t>0:y\in tK\}\). The following proof already uses \(Y=\bigcup_{t>0}tK\), then scaled membership in \(K\), so this is a local set-label correction. For a nonempty closed, bounded, convex, circular \(K\), the corrected gauge is the standard norm on its span: if \(\mu_K(y)=0\), there are \(t_n\downarrow0\) with \(y\in t_nK\), and boundedness of \(K\) forces \(y=0\). Its other norm properties follow from convexity and circularity. The correction does not change Lemma1.2.5 or refute the corrected Banach-disk result.
~~~~

**Evidence**

~~~~text
Take \(X=\mathbb C\), \(K=\{z\in\mathbb C:|z|\le1\}\), \(Y=\mathbb C\), and \(y=1\). These satisfy the stated closed, bounded, convex and circular hypotheses. For every \(t>0\), \(1=t(1/t)\in tY\), so the printed infimum is \(0\). The intended Minkowski functional has value \(1\), since \(1\in tK\) exactly when \(t\ge1\). Thus the printed formula is not a norm even in this scalar instance.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2213-01

## OA7-C6-2114-09

**Documented** · index range

Proposition 3.1.6 p. 43, lines 3337–3339.

*Version*  
TU Wien 2022, doi:10.34726/hss.2022.101805, indexed thesis text unless otherwise specified. No assertion about unverified print glyphs. · Diplomarbeit, TU Wien, 26 September 2022, doi:10.34726/hss.2022.101805

**Reading or claim**

~~~~text
The list of coefficients extends to \(\lambda_n\).
~~~~

**Correction or proposal**

~~~~text
Use \(n-1\) coefficients and reorder the terms to put a dependent vector last.
~~~~

**Evidence**

~~~~text
Only indices up to \(n-1\) occur in the dependence relation for \(y_n\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2114-09

## OA7-C7-2218-02

**Documented** · domain unit-ball label

Proposition7.1.8(i), forward implication, printed p.94: definition of the relatively compact image set and the subsequent quantified unit-ball estimate.

*Version*  
Scheberan, P. L. (2022, September 26). Applications of vector measures with tensor products of Banach spaces \[Diplomarbeit, Technische Universität Wien\]. https://doi.org/10.34726/hss.2022.101805 · Diplomarbeit, TU Wien, 26 September 2022, doi:10.34726/hss.2022.101805

**Reading or claim**

~~~~text
For \(T\in\mathcal K(Y,X)\), the proof defines \(K=T(K_1^X(0))\) and later quantifies \(y\in K_1^X(0)\). Both balls must belong to the domain \(Y\).
~~~~

**Correction or proposal**

~~~~text
Use \(K=T(K_1^Y(0))\) and quantify \(y\in K_1^Y(0)\). Apply AP to the compact closure of that image. Then \(\|Ty-STy\|\le\varepsilon\) on the domain unit ball implies \(\|T-ST\|\le\varepsilon\), as intended.
~~~~

**Evidence**

~~~~text
Take \(Y=\mathbb C\), \(X=\mathbb C^2\), and \(Tz=(z,0)\). This is a compact operator and \(X\) has AP. The displayed application of \(T\) to vectors of the \(X\)-unit ball is not defined, because its domain is \(\mathbb C\). Applying \(T\) to the \(Y\)-unit ball is well typed and gives the required relatively compact image.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2218-02

## OA7-C7-2218-06

**Documented** · linearization-map label change

Theorem7.1.11 proof of (i) implies (ii), printed p.96: final term in the estimate immediately after the absolute-series approximation bound.

*Version*  
Scheberan, P. L. (2022, September 26). Applications of vector measures with tensor products of Banach spaces \[Diplomarbeit, Technische Universität Wien\]. https://doi.org/10.34726/hss.2022.101805 · Diplomarbeit, TU Wien, 26 September 2022, doi:10.34726/hss.2022.101805

**Reading or claim**

~~~~text
The displayed chain begins with the defined map \(\Phi\), uses \(\Phi(T)\) and \(\Phi(S)\), and ends with \(|\Psi(S)(v)|\). The proof defines and uses the isometric map \(\Phi:L_b(X,Y')\to(X\widehat\otimes_\pi Y)'\); it has not supplied a replacement map \(\Psi\) in this argument.
~~~~

**Correction or proposal**

~~~~text
Replace \(\Psi(S)\) by \(\Phi(S)\) in that last term. This preserves the intended triangle-inequality calculation and the defined operator/tensor pairing.
~~~~

**Evidence**

~~~~text
The preceding error estimate is \(|(\Phi(T)-\Phi(S))(v)|<\varepsilon\). The triangle inequality therefore yields \(\|v\|_\pi-\varepsilon\le|\Phi(S)(v)|\). The next paragraph again uses \(\Phi(S)\). The actual printed image confirms the different Greek letter, so this is not an extraction artifact.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2218-06

## OA7-C6-2118-36

**Documented** · chapter reference

§7.2 p. 98 opening lines 7978–7986 vs Theorems 5.2.17 and 6.2.7 lines 5514–5518 and 7125–7126.

*Version*  
Diplomarbeit, TU Wien, 26 September 2022, doi:10.34726/hss.2022.101805. Indexed text only. No inference about uninspected print glyphs. · Diplomarbeit, TU Wien, 26 September 2022, doi:10.34726/hss.2022.101805

**Reading or claim**

~~~~text
The introduction places the integral versus Pietsch integral comparison in Chapter 6.
~~~~

**Correction or proposal**

~~~~text
Cite Chapter 5 for the former and Chapter 6 for the latter as in the actual proof of Theorem 7.2.1.
~~~~

**Evidence**

~~~~text
That comparison is Theorem 5.2.17. Theorem 6.2.7 compares Pietsch integral with nuclear maps.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2118-36

## OA7-C6-2114-06

**Editorial** · number agreement

Definition 3.1.1 p. 42 line 3264, Theorem 4.1.6 p. 50 line 3736, and the ending of the proof of Theorem 2.4.7 p. 38, line 2994.

*Version*  
TU Wien 2022, doi:10.34726/hss.2022.101805, indexed thesis text unless otherwise specified. No assertion about unverified print glyphs. · Diplomarbeit, TU Wien, 26 September 2022, doi:10.34726/hss.2022.101805

**Reading or claim**

~~~~text
The indexed expressions have a singular object after “all bilinear” and plural nouns after an indefinite article in the other two occurrences.
~~~~

**Correction or proposal**

~~~~text
Use “all bilinear mappings”, “a bilinear function”, and “as a function”.
~~~~

**Evidence**

~~~~text
The defining space takes all maps. The other two passages refer to one map each.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2114-06
