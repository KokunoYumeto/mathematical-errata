# Google DeepMind · Formal Papers

[Comparison overview](README.md) · [Identifier results](formal-papers.tsv) · [Related works](related-works.tsv)

## An exact match in commutative algebra

In [Jacob Miller’s first version](https://arxiv.org/pdf/2609.25409v1#page=2), §2.1, the introductory uniqueness assertion is too broad if it permits arbitrary irreducible factors. [ART-E11](../works/papers/primary-decompositions-via-exponent-matrices-cc2e846.md#art-e11) and [Google’s first formalization note](https://github.com/google-deepmind/formal-papers-2026/blob/704d409a167f1834d9c4b31e8c03bba27373ed83/arxiv/2609.25409/README.md) both identify this issue.

Let m = (x,y) in k[x,y]. Both intersections below equal the same ideal.

$$
(y,x^2) \cap (x,y^2) = \mathfrak m^2 = (y,x^2) \cap (x+y,y^2).
$$

Pass to the quotient by m². In each pair the two ideals give distinct lines in m/m². Their intersection is zero and neither contains the other. The quotient by any one factor is the ring of dual numbers over k. Its nonzero proper ideal is unique, so each factor is irreducible. Both decompositions are irredundant.

The number of irreducible components is invariant. Uniqueness of the actual factors holds here when the components must be irreducible monomial ideals. The second pair includes a nonmonomial ideal. This distinction leaves Miller’s exponent-matrix construction in Theorem 3.1 separate from the objection.

See also [Janko Böhm, Computer Algebra, Example 7.2.9](https://agag-jboehm.math.rptu.de/~boehm/lehre/1213_CA/ca.pdf#page=196) on printed page 186. Interchanging the variables gives the local example. Google uses rational coefficients. The argument above works over every field.

## Three points in the Collatz literature

The notes on Maxwell C. Siegel’s *The Hydra Map and Numen Formalisms for Collatz-Type Problems* use [version 3](https://arxiv.org/abs/2601.17030v3). [Google’s formalization notes](https://github.com/google-deepmind/formal-papers-2026/blob/704d409a167f1834d9c4b31e8c03bba27373ed83/arxiv/2601.17030/README.md#formalization-notes) refer to [version 4](https://arxiv.org/abs/2601.17030v4). The passages cited below agree line by line in the two versions of `Hydra_Map_Formalism.tex`. Other parts of the paper differ.

**Orbit classification** · [COL-CLM-0018](../works/collatz/the-hydra-map-and-numen-formalisms-for-collat-bed3eea.md#col-clm-0018) · Proposition 4.2, lines 671–686 · Google note 4

A nonrepeating orbit eventually leaves every bounded set if each such set contains only finitely many states. Uniform separation alone does not give this finiteness in an arbitrary valued field. For instance, the nonnegative integers inside the field of rational Laurent series in t have pairwise t-adic distance one. The map taking n to n + 1 gives a bounded orbit with no repetition.

**Integrality of a branch** · [COL-CLM-0187](../works/collatz/the-hydra-map-and-numen-formalisms-for-collat-bed3eea.md#col-clm-0187) · Definition 5.3, lines 834–849 and 868–878 · Google note 11

If every branch has integral values on the entire ring of integers, integrality cannot distinguish residue classes when there are at least two of them. The requirement for defining the map belongs on the class where the branch is applied. For example, the branch taking n to n/2 has integral values on the even integers.

**Digit frequencies** · [COL-CLM-0188](../works/collatz/the-hydra-map-and-numen-formalisms-for-collat-bed3eea.md#col-clm-0188) and [COL-CLM-0048](../works/collatz/the-hydra-map-and-numen-formalisms-for-collat-bed3eea.md#col-clm-0048) · Lemma 6.1, lines 1231–1238 · Google note 5(a)

To bound the upper exponential growth rate, multiply each frequency by the logarithm of the branch norm. A negative logarithm reverses the inequality, so its contribution uses the lower limiting frequency. A positive logarithm uses the upper limiting frequency. One entry diagnoses the interchange and the other gives the corrected estimate. Together they describe one issue.

The correspondence principle and the Fourier inversion statements require separate comparisons. The three agreements above do not settle the other questions about the article. The project’s catalogue count for the paper also differs from the number of items in its detailed notes.

## Coverage and method

The [public manifest](https://google-deepmind.github.io/formal-papers/data/manifest.json) built on 12 December 2026 at 05:11 UTC lists 24,807 released works. The [downloaded catalogue](https://google-deepmind.github.io/formal-papers/data/catalog/opensource.json) flags 19,750 works and sums to 70,153 note items. The [project’s accuracy guidance](https://github.com/google-deepmind/formal-papers#formalization-accuracy-expect-mistakes) matters here. An amendment in a formalization can express a convention, repair a translation into Lean, or expose a mathematical problem.

The [identifier table](formal-papers.tsv) checks 420 distinct arXiv identifiers recovered from the cited works, versions, article locators and URLs. Version suffixes are kept for reading and dropped only for matching. Hexagon has its own numbering scheme. The digits 2610.00259 identify unrelated works on those two services. Exact title checks fold case and accents and omit punctuation, with a minimum of 18 letters and digits. They also use available arXiv metadata.

A separate bibliography search covered 372 distinct bibliography files and 64,623 rows, including repeated citations across editions. It yielded the 19 works below. Each link opens the version of the README compared here. A bibliography hit does not by itself establish that a local correction exists. No match is a limit of coverage and gives no evidence about priority.

| Work | Scope | Assessment |
| --- | --- | --- |
| [The steady states of coupled dynamical systems compose according to matrix arithmetic](https://github.com/google-deepmind/formal-papers-2015/blob/eabf051523dd1c024ff6bdbadbb167b9f8cf26fb/arxiv/1512.00802/README.md) | bibliography only | The notes address the size of output fibres in Corollary 4.32. The local citation includes Definition 2.11. No matching defect identified. |
| [On Rings of Baire one functions](https://github.com/google-deepmind/formal-papers-2018/blob/50bbdd6a664477fda99ab454706c2f2d338da42b/arxiv/1811.07606/README.md) | bibliography only | Google points out a possible unbounded negative tail under truncation in §4. The local use concerns bounded functions and ring operations in §2. |
| [Generalized Fresnel integrals as oscillatory integrals with positive real power phase functions and applications to asymptotic expansions](https://github.com/google-deepmind/formal-papers-2020/blob/fd59c33d2d81bbcb52241791c1cda550048191c8/arxiv/2005.12754/README.md) | bibliography only | A related estimate cites Theorem 5.2(ii). The local proof uses a Fourier moment bound. The Google note warns against choosing one Taylor remainder parameter for all integration points. |
| [Strong multiplicity one for the Selberg class](https://github.com/google-deepmind/formal-papers-2021/blob/44d59df0aa601f2129f6a1eab8d44caedfddbccc/arxiv/2101.02771/README.md) | bibliography only | The catalogue supplies no errata item for this work. |
| [Continuity of the roots of a polynomial](https://github.com/google-deepmind/formal-papers-2022/blob/a21e82040a1aeee5094971a08c6eac4fb58fe3d4/arxiv/2206.13013/README.md) | bibliography only | The local continuity statement concerns multisets of roots in fixed degree. Compare the quantifier dependency in the inverse direction in §2 and the induction in §4. |
| [Better bounds for the union-closed sets conjecture using the entropy approach](https://github.com/google-deepmind/formal-papers-2022/blob/a21e82040a1aeee5094971a08c6eac4fb58fe3d4/arxiv/2212.12500/README.md) | bibliography only | Theorem 3 requires a nontriviality condition. A reference for context on the uniform law does not establish that the faulty endpoint is used. |
| [A Useful Inequality for the Binary Entropy Function](https://github.com/google-deepmind/formal-papers-2023/blob/07aeb63067d9f2b6e2e31b0f56f66747f4ec7bfc/arxiv/2301.09664/README.md) | bibliography only | The catalogue supplies no errata item for this work. |
| [A note on regular polyhedra over finite fields](https://github.com/google-deepmind/formal-papers-2023/blob/07aeb63067d9f2b6e2e31b0f56f66747f4ec7bfc/arxiv/2304.03345/README.md) | bibliography only | Test the boundary modulus 2 and the denominator primes separately in any application to regular polyhedra over finite fields. |
| [The union-closed sets conjecture for non-uniform distributions](https://github.com/google-deepmind/formal-papers-2023/blob/07aeb63067d9f2b6e2e31b0f56f66747f4ec7bfc/arxiv/2305.19338/README.md) | bibliography only | Google flags an integral in §4 and an estimate for a derivative in §6. The bibliography cites Theorems 1.2 and 1.3. Their dependence on these steps requires a separate check. |
| [Riemann-Roch for the ring $\\mathbb Z$](https://github.com/google-deepmind/formal-papers-2023/blob/07aeb63067d9f2b6e2e31b0f56f66747f4ec7bfc/arxiv/2306.00456/README.md) | bibliography only | The catalogue supplies no errata item for this work. |
| [On the regularization of sequences and associated weight functions](https://github.com/google-deepmind/formal-papers-2023/blob/07aeb63067d9f2b6e2e31b0f56f66747f4ec7bfc/arxiv/2307.07902/README.md) | bibliography only | The notes address growth, normalization and discontinuities of regularized sequences. No specific local erratum was matched to these passages. |
| [Real and finite field versions of Chebotarev's theorem](https://github.com/google-deepmind/formal-papers-2025/blob/c35046c6f54f42487dcdc813a46d326f771723eb/arxiv/2506.02947/README.md) | bibliography only | The local Fourier-minor applications already impose odd primality. The note about the cosine minimal polynomial requires precisely this exclusion of 2. Other table and sign issues require separate comparisons. |
| [Grassmann cactus variety and socle dimension](https://github.com/google-deepmind/formal-papers-2025/blob/c35046c6f54f42487dcdc813a46d326f771723eb/arxiv/2507.21586/README.md) | bibliography only | Google flags an index in a lemma proof. The project cites the geometric framework as context. |
| [Quadratic Forms, Real Zeros and Echoes of the Spectral Action](https://github.com/google-deepmind/formal-papers-2025/blob/c35046c6f54f42487dcdc813a46d326f771723eb/arxiv/2511.23257/README.md) | bibliography only | The notes separate the distributional scope of Theorem 1.2 from Remark 4.3 and question a Cauchy–Schwarz bound. No local correction paired with either. |
| [Counterexamples to the Minimum Period Conjecture for Restricted Partition Functions](https://github.com/google-deepmind/formal-papers-2026/blob/704d409a167f1834d9c4b31e8c03bba27373ed83/arxiv/2608.02085/README.md) | bibliography only | The reported discrepancies in Examples 7 and 8 concern the final examples. The bibliography covers period collapse more generally. |
| [The Absolute Twistor Line and the Geometry of $\\overline{\\text{Spec}\\, \\mathbf Z}$](https://github.com/google-deepmind/formal-papers-2026/blob/704d409a167f1834d9c4b31e8c03bba27373ed83/arxiv/2609.00299/README.md) | bibliography only | The extra nondegeneracy and zero-divisor conditions concern Proposition 2.2. No matching local report located. |
| [Primary decompositions via exponent matrices](https://github.com/google-deepmind/formal-papers-2026/blob/704d409a167f1834d9c4b31e8c03bba27373ed83/arxiv/2609.25409/README.md) | same passage | Same sentence, obstruction and restriction. See the worked example above. |
| [An infinite completely normal basis theorem](https://github.com/google-deepmind/formal-papers-2026/blob/704d409a167f1834d9c4b31e8c03bba27373ed83/arxiv/2610.22247/README.md) | bibliography only | The catalogue supplies no errata item for this work. |
| [Hadamard inverse mapping theorem for certain continuously Gateaux differentiable mappings](https://github.com/google-deepmind/formal-papers-2026/blob/704d409a167f1834d9c4b31e8c03bba27373ed83/arxiv/2611.22939/README.md) | bibliography only | The README explicitly reports no formalization notes. The numeric catalogue field alone would be misleading. |
