# The Hydra Map and Numen Formalisms for Collatz-Type Problems

Maxwell C. Siegel

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

24 documented · 2 reported · 4 unresolved

## COL-CLM-0017

**Documented** · corrected formulation

02 arithmetic dynamics · prop:minkowski-lattice · lines 67-98 · arXiv:2601.17030v3 · lines 730-740 motivate the lattice premise but do not supply this full proof

*Version*  
arXiv:2601.17030v3

**Correction or proposal**

~~~~text
For a number field K, the full Minkowski embedding maps O_K onto a full lattice and hence a locally finite subset of the ambient real vector space.
~~~~

**Evidence**

~~~~text
The integral-basis matrix has nonzero discriminant.
An invertible real-linear image of Z^d meets bounded sets finitely.
~~~~

**Scope**  
Hypotheses · K is a number field the full set of real embeddings and one from each complex-conjugate pair is used · The exact full-embedding theorem is standard; the edition supplies the proof needed to repair the one-embedding ambiguity.

[Source](../../SOURCES.md#src-e9ba4255f50c99) · CLM-0017 · [Original passage or record](https://github.com/KokunoYumeto/collatz-workbench/blob/f5ee6fa82a5c5b39d40e94e48e7632f49f3474c0/siegel_edition/maxwell_siegel_critical_expository_edition_source/apparatus/CLAIM_LEDGER.jsonl#L17)

## COL-CLM-0018

**Documented** · corrected formulation

02 arithmetic dynamics · prop:preperiodic-or-escaping · lines 100-118 · arXiv:2601.17030v3 · lines 671-726

*Version*  
arXiv:2601.17030v3

**Correction or proposal**

~~~~text
For a self-map of a locally finite subset of a finite-dimensional normed real vector space, every point is exactly one of preperiodic or norm-escaping to infinity.
~~~~

**Evidence**

~~~~text
A preperiodic orbit is finite.
A nonpreperiodic orbit has distinct points and therefore eventually leaves each bounded set by local finiteness.
~~~~

**Scope**  
Hypotheses · the state set is locally finite · Bare uniform discreteness from the source is not sufficient in a non-proper metric space.

[Source](../../SOURCES.md#src-e9ba4255f50c99) · CLM-0018 · [Original passage or record](https://github.com/KokunoYumeto/collatz-workbench/blob/f5ee6fa82a5c5b39d40e94e48e7632f49f3474c0/siegel_edition/maxwell_siegel_critical_expository_edition_source/apparatus/CLAIM_LEDGER.jsonl#L18)

**External comparison**  
[Google Formal Papers · same passage in v4](https://github.com/google-deepmind/formal-papers-2026/blob/704d409a167f1834d9c4b31e8c03bba27373ed83/arxiv/2601.17030/README.md#formalization-notes) · Note 4. Finiteness of bounded subsets gives the orbit dichotomy. The local note cites v3.

## COL-CLM-0034

**Documented** · corrected formulation

03 hydra maps · cor:closed-word-formulas · lines 471-490 · 03 hydra maps · eq:M-word · lines 471-490 · arXiv:2601.17030v3 · lines 930-981

*Version*  
arXiv:2601.17030v3

**Correction or proposal**

~~~~text
For a word (j_0,...,j_{m-1}), its multiplier is the ordered composition product r_{j_0}...r_{j_{m-1}}.
~~~~

**Evidence**

~~~~text
Appending one letter and applying CLM-0032 proves the ordered formula.
~~~~

**Scope**  
Hypotheses · a finite Hydra word · The order is part of the claim.

[Source](../../SOURCES.md#src-e9ba4255f50c99) · CLM-0034 · [Original passage or record](https://github.com/KokunoYumeto/collatz-workbench/blob/f5ee6fa82a5c5b39d40e94e48e7632f49f3474c0/siegel_edition/maxwell_siegel_critical_expository_edition_source/apparatus/CLAIM_LEDGER.jsonl#L34)

## COL-CLM-0033

**Documented** · corrected formulation

03 hydra maps · eq:X-cocycle · lines 447-469 · arXiv:2601.17030v3 · lines 930-981

*Version*  
arXiv:2601.17030v3

**Correction or proposal**

~~~~text
The word numen satisfies X_H(i wedge j)=M_H(i)X_H(j)+X_H(i)=H_i(X_H(j)).
~~~~

**Evidence**

~~~~text
Comparison of translation parts after affine composition gives both equal expressions.
~~~~

**Scope**  
Hypotheses · i and j are finite Hydra words · The cocycle is typed in K and does not assume commuting multipliers.

[Source](../../SOURCES.md#src-e9ba4255f50c99) · CLM-0033 · [Original passage or record](https://github.com/KokunoYumeto/collatz-workbench/blob/f5ee6fa82a5c5b39d40e94e48e7632f49f3474c0/siegel_edition/maxwell_siegel_critical_expository_edition_source/apparatus/CLAIM_LEDGER.jsonl#L33)

## COL-CLM-0035

**Documented** · corrected formulation

03 hydra maps · eq:X-word · lines 471-490 · arXiv:2601.17030v3 · lines 930-981

*Version*  
arXiv:2601.17030v3

**Correction or proposal**

~~~~text
For a word (j_0,...,j_{m-1}), its numen is the ordered prefix sum sum_a (r_{j_0}...r_{j_{a-1}})c_{j_a}.
~~~~

**Evidence**

~~~~text
Appending one letter and applying the numen cocycle adds exactly the next ordered-prefix term.
~~~~

**Scope**  
Hypotheses · a finite Hydra word · Empty products are identity endomorphisms.

[Source](../../SOURCES.md#src-e9ba4255f50c99) · CLM-0035 · [Original passage or record](https://github.com/KokunoYumeto/collatz-workbench/blob/f5ee6fa82a5c5b39d40e94e48e7632f49f3474c0/siegel_edition/maxwell_siegel_critical_expository_edition_source/apparatus/CLAIM_LEDGER.jsonl#L35)

## COL-CLM-0037

**Documented** · corrected formulation

03 hydra maps · eq:operator-geometric · lines 502-531 · arXiv:2601.17030v3 · lines 1523-1547

*Version*  
arXiv:2601.17030v3

**Correction or proposal**

~~~~text
For n at least 1, the numen of the n-fold repeated word is (I+M+...+M^{n-1})X.
~~~~

**Evidence**

~~~~text
The affine cocycle adds one further left power of M at each repetition.
~~~~

**Scope**  
Hypotheses · M and X are the multiplier and numen of one word · This is an endomorphism-algebra identity, not scalar division.

[Source](../../SOURCES.md#src-e9ba4255f50c99) · CLM-0037 · [Original passage or record](https://github.com/KokunoYumeto/collatz-workbench/blob/f5ee6fa82a5c5b39d40e94e48e7632f49f3474c0/siegel_edition/maxwell_siegel_critical_expository_edition_source/apparatus/CLAIM_LEDGER.jsonl#L37)

## COL-CLM-0038

**Documented** · corrected formulation

03 hydra maps · eq:operator-geometric-inverse · lines 502-531 · arXiv:2601.17030v3 · lines 1523-1547

*Version*  
arXiv:2601.17030v3

**Correction or proposal**

~~~~text
If I-M is invertible, the repeated-word numen equals (I-M^n)(I-M)^{-1}X.
~~~~

**Evidence**

~~~~text
M commutes with its polynomials, so (I-M)sum_{k<n}M^k=I-M^n.
~~~~

**Scope**  
Hypotheses · I-M is invertible · Inverse is in the endomorphism algebra.

[Source](../../SOURCES.md#src-e9ba4255f50c99) · CLM-0038 · [Original passage or record](https://github.com/KokunoYumeto/collatz-workbench/blob/f5ee6fa82a5c5b39d40e94e48e7632f49f3474c0/siegel_edition/maxwell_siegel_critical_expository_edition_source/apparatus/CLAIM_LEDGER.jsonl#L38)

## COL-CLM-0020

**Documented** · corrected formulation

03 hydra maps · eq:translated-Hydra-branch · lines 130-189 · arXiv:2601.17030v3 · lines 742-785,867-918

*Version*  
arXiv:2601.17030v3

**Correction or proposal**

~~~~text
On the class Lambda_j, tau_a^{-1} H tau_a selects source branch pi_a(j) and equals r_{pi_a(j)}x+r_{pi_a(j)}a+c_{pi_a(j)}-a.
~~~~

**Evidence**

~~~~text
x+a lies in Lambda_{pi_a(j)}.
Applying tau_a^{-1} after the selected affine branch gives the formula.
~~~~

**Scope**  
Hypotheses · the hypotheses of CLM-0019 H has affine branches r\_j x+c\_j · Atomic subclaim of CLM-0010.

[Source](../../SOURCES.md#src-e9ba4255f50c99) · CLM-0020 · [Original passage or record](https://github.com/KokunoYumeto/collatz-workbench/blob/f5ee6fa82a5c5b39d40e94e48e7632f49f3474c0/siegel_edition/maxwell_siegel_critical_expository_edition_source/apparatus/CLAIM_LEDGER.jsonl#L20)

## COL-CLM-0023

**Documented** · corrected formulation

03 hydra maps · eq:translation-centering-condition · lines 150-189 · arXiv:2601.17030v3 · lines 867-918

*Version*  
arXiv:2601.17030v3

**Correction or proposal**

~~~~text
The translated zero-class branch is centered exactly when H_{pi_a(0)}(a)=a; the old zero-branch fixed point centers it without another branch equation only when it lies in Lambda.
~~~~

**Evidence**

~~~~text
Evaluating the translated zero-class branch at zero yields the displayed fixed-point equation.
pi_a(0)=0 exactly when a belongs to Lambda.
~~~~

**Scope**  
Hypotheses · the hypotheses of CLM-0020 · Atomic subclaim of CLM-0010; it prevents silent retention of the old branch label.

[Source](../../SOURCES.md#src-e9ba4255f50c99) · CLM-0023 · [Original passage or record](https://github.com/KokunoYumeto/collatz-workbench/blob/f5ee6fa82a5c5b39d40e94e48e7632f49f3474c0/siegel_edition/maxwell_siegel_critical_expository_edition_source/apparatus/CLAIM_LEDGER.jsonl#L23)

## COL-CLM-0019

**Documented** · corrected formulation

03 hydra maps · eq:translation-coset-permutation · lines 130-189 · arXiv:2601.17030v3 · lines 742-785,867-918

*Version*  
arXiv:2601.17030v3

**Correction or proposal**

~~~~text
For a in O_K, addition by a induces the quotient permutation pi_a uniquely determined by Lambda_{pi_a(j)}=Lambda_j+a, with inverse pi_{-a}.
~~~~

**Evidence**

~~~~text
Translation is a bijection on O_K/Lambda and carries every coset to one unique coset.
~~~~

**Scope**  
Hypotheses · a belongs to O\_K Lambda is a nonzero proper ideal with enumerated quotient · Atomic subclaim of the umbrella record CLM-0010.

[Source](../../SOURCES.md#src-e9ba4255f50c99) · CLM-0019 · [Original passage or record](https://github.com/KokunoYumeto/collatz-workbench/blob/f5ee6fa82a5c5b39d40e94e48e7632f49f3474c0/siegel_edition/maxwell_siegel_critical_expository_edition_source/apparatus/CLAIM_LEDGER.jsonl#L19)

## COL-CLM-0039

**Documented** · corrected formulation

03 hydra maps · eq:word-fixed-point · lines 502-531 · arXiv:2601.17030v3 · lines 1523-1547

*Version*  
arXiv:2601.17030v3

**Correction or proposal**

~~~~text
The affine word map has a unique fixed point exactly when I-M is invertible, and then the fixed point is (I-M)^{-1}X.
~~~~

**Evidence**

~~~~text
The fixed-point equation is (I-M)x=X; uniqueness is equivalent to trivial kernel and hence invertibility.
~~~~

**Scope**  
Hypotheses · the affine word map is x maps to Mx+X on finite-dimensional K

[Source](../../SOURCES.md#src-e9ba4255f50c99) · CLM-0039 · [Original passage or record](https://github.com/KokunoYumeto/collatz-workbench/blob/f5ee6fa82a5c5b39d40e94e48e7632f49f3474c0/siegel_edition/maxwell_siegel_critical_expository_edition_source/apparatus/CLAIM_LEDGER.jsonl#L39)

## COL-CLM-0032

**Documented** · corrected formulation

03 hydra maps · prop:affine-concatenation · lines 447-469 · 03 hydra maps · eq:M-concat · lines 447-469 · arXiv:2601.17030v3 · lines 930-981

*Version*  
arXiv:2601.17030v3

**Correction or proposal**

~~~~text
The word multiplier satisfies M_H(i wedge j)=M_H(i)M_H(j) in the displayed composition order.
~~~~

**Evidence**

~~~~text
Comparison of linear parts after composing the two affine word maps gives the identity.
~~~~

**Scope**  
Hypotheses · i and j are finite Hydra words · Noncommutative composition order is explicit.

[Source](../../SOURCES.md#src-e9ba4255f50c99) · CLM-0032 · [Original passage or record](https://github.com/KokunoYumeto/collatz-workbench/blob/f5ee6fa82a5c5b39d40e94e48e7632f49f3474c0/siegel_edition/maxwell_siegel_critical_expository_edition_source/apparatus/CLAIM_LEDGER.jsonl#L32)

## COL-CLM-0036

**Documented** · corrected formulation

03 hydra maps · prop:repeated-word · lines 502-531 · arXiv:2601.17030v3 · lines 1523-1547

*Version*  
arXiv:2601.17030v3

**Correction or proposal**

~~~~text
For n at least 1, the multiplier of the n-fold repeated word is M^n.
~~~~

**Evidence**

~~~~text
Repeated concatenation and CLM-0032 yield powers in the endomorphism algebra.
~~~~

**Scope**  
Hypotheses · M is the word multiplier

[Source](../../SOURCES.md#src-e9ba4255f50c99) · CLM-0036 · [Original passage or record](https://github.com/KokunoYumeto/collatz-workbench/blob/f5ee6fa82a5c5b39d40e94e48e7632f49f3474c0/siegel_edition/maxwell_siegel_critical_expository_edition_source/apparatus/CLAIM_LEDGER.jsonl#L36)

## COL-CLM-0021

**Documented** · corrected formulation

03 hydra maps · prop:translation-conjugacy-cosets · lines 130-189 · 03 hydra maps · lines 147-180 · arXiv:2601.17030v3 · lines 867-918

*Version*  
arXiv:2601.17030v3

**Correction or proposal**

~~~~text
Integral translation conjugacy preserves Hydra admissibility and preserves exact-integrality whenever the original Hydra is exact-integral.
~~~~

**Evidence**

~~~~text
Integral translation and subtraction preserve O_K.
The exact branch-recognition biconditional transports through the quotient permutation.
~~~~

**Scope**  
Hypotheses · the hypotheses of CLM-0020 · Atomic subclaim of CLM-0010.

[Source](../../SOURCES.md#src-e9ba4255f50c99) · CLM-0021 · [Original passage or record](https://github.com/KokunoYumeto/collatz-workbench/blob/f5ee6fa82a5c5b39d40e94e48e7632f49f3474c0/siegel_edition/maxwell_siegel_critical_expository_edition_source/apparatus/CLAIM_LEDGER.jsonl#L21)

## COL-CLM-0048

**Documented** · corrected formulation

04 numen · eq:density-lyapunov-upper-bound · lines 254-278 · arXiv:2601.17030v3 · lines 1231-1238 contain the reversed printed criterion

*Version*  
arXiv:2601.17030v3

**Correction or proposal**

~~~~text
The upper digit-frequency Lyapunov exponent is bounded using liminf frequencies for negative log norms and limsup frequencies for positive log norms.
~~~~

**Evidence**

~~~~text
Multiplication by a negative coefficient reverses the frequency inequality; positive coefficients preserve it.
~~~~

**Scope**  
Hypotheses · digit frequencies are defined branch log norms are finite · This is the proved replacement for the contradicted printed criterion recorded later.

[Source](../../SOURCES.md#src-e9ba4255f50c99) · CLM-0048 · [Original passage or record](https://github.com/KokunoYumeto/collatz-workbench/blob/f5ee6fa82a5c5b39d40e94e48e7632f49f3474c0/siegel_edition/maxwell_siegel_critical_expository_edition_source/apparatus/CLAIM_LEDGER.jsonl#L48)

**External comparison**  
[Google Formal Papers · same passage in v4](https://github.com/google-deepmind/formal-papers-2026/blob/704d409a167f1834d9c4b31e8c03bba27373ed83/arxiv/2601.17030/README.md#formalization-notes) · Note 5(a). This is the corrected inequality corresponding to COL-CLM-0188. The local note cites v3.

## COL-CLM-0050

**Documented** · corrected formulation

04 numen · eq:numen-FE-adic · lines 281-310 · arXiv:2601.17030v3 · lines 1274-1347

*Version*  
arXiv:2601.17030v3

**Correction or proposal**

~~~~text
On the conull domain of almost-everywhere convergence, the rising numen obeys X(pz+j)=r_j X(z)+c_j.
~~~~

**Evidence**

~~~~text
The digits of pz+j are j followed by those of z; separating the first summand proves the equation.
~~~~

**Scope**  
Hypotheses · the hypotheses and convergence domain of CLM-0049

[Source](../../SOURCES.md#src-e9ba4255f50c99) · CLM-0050 · [Original passage or record](https://github.com/KokunoYumeto/collatz-workbench/blob/f5ee6fa82a5c5b39d40e94e48e7632f49f3474c0/siegel_edition/maxwell_siegel_critical_expository_edition_source/apparatus/CLAIM_LEDGER.jsonl#L50)

## COL-CLM-0044

**Documented** · corrected formulation

04 numen · prop:digit-compactum-haar · lines 152-196 · arXiv:2601.17030v3 · lines 1088-1104,1609-1694

*Version*  
arXiv:2601.17030v3

**Correction or proposal**

~~~~text
The digit-sequence map to the inverse limit Z_p^{dig} is a homeomorphism, including for composite p.
~~~~

**Evidence**

~~~~text
Compatibility recursively determines one digit at each level.
Both maps depend coordinatewise on finitely many coordinates; compact-to-Hausdorff also applies.
~~~~

**Scope**  
Hypotheses · p is at least 2 · For composite p this is a compact digit ring, not a DVR.

[Source](../../SOURCES.md#src-e9ba4255f50c99) · CLM-0044 · [Original passage or record](https://github.com/KokunoYumeto/collatz-workbench/blob/f5ee6fa82a5c5b39d40e94e48e7632f49f3474c0/siegel_edition/maxwell_siegel_critical_expository_edition_source/apparatus/CLAIM_LEDGER.jsonl#L44)

## COL-CLM-0041

**Documented** · corrected formulation

04 numen · prop:numen-descent · lines 36-53 · arXiv:2601.17030v3 · lines 1048-1055 · The Collatz Conjecture &amp; Non-Archimedean Spectral Theory: Part I -- Arithmetic Dynamical Systems and Non-Archimedean Value Distribution Theory · arXiv:2007.15936v3 · lines 1539-1582

*Version*  
arXiv:2601.17030v3

**Correction or proposal**

~~~~text
For a centered Hydra, the finite-word numen depends only on the digit sum and therefore descends to a well-defined function on N_0.
~~~~

**Evidence**

~~~~text
Centeredness gives H_0(0)=0, so appending zero does not change the numen.
~~~~

**Scope**  
Hypotheses · the zero branch is centered

[Source](../../SOURCES.md#src-e9ba4255f50c99) · CLM-0041 · [Original passage or record](https://github.com/KokunoYumeto/collatz-workbench/blob/f5ee6fa82a5c5b39d40e94e48e7632f49f3474c0/siegel_edition/maxwell_siegel_critical_expository_edition_source/apparatus/CLAIM_LEDGER.jsonl#L41)

## COL-CLM-0046

**Documented** · corrected formulation

04 numen · prop:numen-pointwise-convergence · lines 229-252 · arXiv:2601.17030v3 · lines 1208-1264

*Version*  
arXiv:2601.17030v3

**Correction or proposal**

~~~~text
An eventual negative prefix Lyapunov bound makes the primitive numen series converge absolutely in an archimedean completion and converge in a complete nonarchimedean completion.
~~~~

**Evidence**

~~~~text
The a-th summand is bounded by C exp(A-eta a).
This bound is summable archimedeanly and tends to zero nonarchimedeanly.
~~~~

**Scope**  
Hypotheses · sum\_{k&lt;a} log\|\|r\_{d\_k}\|\| is at most A-eta a eventually the completion is complete

[Source](../../SOURCES.md#src-e9ba4255f50c99) · CLM-0046 · [Original passage or record](https://github.com/KokunoYumeto/collatz-workbench/blob/f5ee6fa82a5c5b39d40e94e48e7632f49f3474c0/siegel_edition/maxwell_siegel_critical_expository_edition_source/apparatus/CLAIM_LEDGER.jsonl#L46)

## COL-CLM-0042

**Documented** · corrected formulation

04 numen · thm:digit-recursive-characterization · lines 88-124 · arXiv:2601.17030v3 · lines 1066-1087

*Version*  
arXiv:2601.17030v3

**Correction or proposal**

~~~~text
Digit-recursive functions f(pn+j)=r_j f(n)+c_j are in bijection with solutions a of (I-r_0)a=c_0, through a=f(0).
~~~~

**Evidence**

~~~~text
The n=j=0 recurrence gives the terminal equation.
Unique Euclidean digit decomposition recursively defines all positive values.
~~~~

**Scope**  
Hypotheses · affine branches r\_j,c\_j are fixed · The terminal value is retained for noncentered branches.

[Source](../../SOURCES.md#src-e9ba4255f50c99) · CLM-0042 · [Original passage or record](https://github.com/KokunoYumeto/collatz-workbench/blob/f5ee6fa82a5c5b39d40e94e48e7632f49f3474c0/siegel_edition/maxwell_siegel_critical_expository_edition_source/apparatus/CLAIM_LEDGER.jsonl#L42)

## COL-CLM-0049

**Documented** · corrected formulation

04 numen · thm:numen-ae-extension · lines 281-310 · arXiv:2601.17030v3 · lines 1208-1347

*Version*  
arXiv:2601.17030v3

**Correction or proposal**

~~~~text
If the product of branch operator norms is less than one, the rising numen converges for Haar-almost every digit string and is measurable on its conull domain.
~~~~

**Evidence**

~~~~text
Uniform independent digits give a negative almost-sure average log norm.
Locally constant partial sums converge pointwise on the conull domain.
~~~~

**Scope**  
Hypotheses · the Hydra is centered and proper the geometric mean contraction holds

[Source](../../SOURCES.md#src-e9ba4255f50c99) · CLM-0049 · [Original passage or record](https://github.com/KokunoYumeto/collatz-workbench/blob/f5ee6fa82a5c5b39d40e94e48e7632f49f3474c0/siegel_edition/maxwell_siegel_critical_expository_edition_source/apparatus/CLAIM_LEDGER.jsonl#L49)

## COL-CLM-0051

**Documented** · corrected formulation

04 numen · thm:numen-uniform-contraction · lines 312-336 · arXiv:2601.17030v3 · lines 1348-1392

*Version*  
arXiv:2601.17030v3

**Correction or proposal**

~~~~text
If max_j ||r_j|| is less than one, the primitive numen series converges uniformly on the digit compactum, and its sum is continuous and satisfies the digit functional equation.
~~~~

**Evidence**

~~~~text
Every tail is uniformly controlled by powers of rho.
Uniform limit of locally constant partial sums is continuous; the shifted-series identity passes to the limit.
~~~~

**Scope**  
Hypotheses · uniform branch contraction the completion is complete

[Source](../../SOURCES.md#src-e9ba4255f50c99) · CLM-0051 · [Original passage or record](https://github.com/KokunoYumeto/collatz-workbench/blob/f5ee6fa82a5c5b39d40e94e48e7632f49f3474c0/siegel_edition/maxwell_siegel_critical_expository_edition_source/apparatus/CLAIM_LEDGER.jsonl#L51)

## COL-CLM-0136

**Documented** · corrected formulation

08 pq fourier · lines 508-535 · arXiv:2601.17030v3 · self-similar numen measure discussion

*Version*  
arXiv:2601.17030v3

**Correction or proposal**

~~~~text
The pushforward of normalized Haar probability by a measurable numen exists and satisfies both the typed characteristic-function recursion and the displayed self-similar measure equation.
~~~~

**Evidence**

~~~~text
Partitioning Z_p into its p digit cosets and applying the numen recursion gives both equations.
~~~~

**Scope**  
Hypotheses · the numen is measurable and satisfies its typed functional equation

[Source](../../SOURCES.md#src-e9ba4255f50c99) · CLM-0136 · [Original passage or record](https://github.com/KokunoYumeto/collatz-workbench/blob/f5ee6fa82a5c5b39d40e94e48e7632f49f3474c0/siegel_edition/maxwell_siegel_critical_expository_edition_source/apparatus/CLAIM_LEDGER.jsonl#L136)

## COL-CLM-0187

**Reported** · counterexample or contradiction

10 synthesis · lines 670-674 · arXiv:2601.17030v3 · lines 834-849 and 868-878

*Version*  
arXiv:2601.17030v3

**Reading or claim**

~~~~text
The 2026 source's simultaneous universal-integrality and exact-integrality clauses, both quantified over all of O_K, are inconsistent for p>=2 and incompatible with the shortened T_3 map.
~~~~

**Evidence**

~~~~text
Universal branch integrality and exact selection of one branch on each residue class cannot both hold over the same full domain.
~~~~

**Scope**  
Hypotheses · p is at least 2

[Source](../../SOURCES.md#src-e9ba4255f50c99) · CLM-0187 · [Original passage or record](https://github.com/KokunoYumeto/collatz-workbench/blob/f5ee6fa82a5c5b39d40e94e48e7632f49f3474c0/siegel_edition/maxwell_siegel_critical_expository_edition_source/apparatus/CLAIM_LEDGER.jsonl#L187)

**External comparison**  
[Google Formal Papers · same passage in v4](https://github.com/google-deepmind/formal-papers-2026/blob/704d409a167f1834d9c4b31e8c03bba27373ed83/arxiv/2601.17030/README.md#formalization-notes) · Note 11. Restrict the integrality requirement to the residue class on which the branch acts. The local note cites v3.

## COL-CLM-0188

**Reported** · counterexample or contradiction

10 synthesis · lines 676-680 · arXiv:2601.17030v3 · lines 1231-1238

*Version*  
arXiv:2601.17030v3

**Reading or claim**

~~~~text
The printed pointwise digit-density convergence criterion has its limsup and liminf directions reversed and therefore does not give the required upper Lyapunov bound.
~~~~

**Evidence**

~~~~text
Contractive frequencies need a lower bound and expansive frequencies an upper bound to control the logarithmic growth from above.
~~~~

[Source](../../SOURCES.md#src-e9ba4255f50c99) · CLM-0188 · [Original passage or record](https://github.com/KokunoYumeto/collatz-workbench/blob/f5ee6fa82a5c5b39d40e94e48e7632f49f3474c0/siegel_edition/maxwell_siegel_critical_expository_edition_source/apparatus/CLAIM_LEDGER.jsonl#L188)

**External comparison**  
[Google Formal Papers · same passage in v4](https://github.com/google-deepmind/formal-papers-2026/blob/704d409a167f1834d9c4b31e8c03bba27373ed83/arxiv/2601.17030/README.md#formalization-notes) · Note 5(a). The two limiting frequencies in the convergence test must be exchanged. The local note cites v3.

## COL-CLM-0010

**Documented** · corrected formulation

arXiv:2601.17030v3 · lines 742-785,867-918 · 03 hydra maps · prop:translation-conjugacy-cosets

*Version*  
arXiv:2601.17030v3

**Correction or proposal**

~~~~text
For an integral translation tau_a(x)=x+a, translation of O_K induces the quotient permutation Lambda_{pi_a(j)}=Lambda_j+a, and the conjugate tau_a^{-1} H tau_a has branch r_{pi_a(j)}x+r_{pi_a(j)}a+c_{pi_a(j)}-a on Lambda_j. It preserves admissibility and exact-integrality, is proper exactly when I-r_{pi_a(0)} is invertible, and has centered zero-class branch exactly when H_{pi_a(0)}(a)=a.
~~~~

**Evidence**

~~~~text
Addition by a bijects every Lambda-coset onto a unique Lambda-coset and has inverse permutation pi_{-a}.
Direct expansion of tau_a^{-1} H_{pi_a(j)} tau_a gives the displayed linear and translation parts.
Integrality after subtracting a is equivalent to integrality before translation; exact branch recognition transports through Lambda_{pi_a(j)}=Lambda_j+a.
At j=0, centeredness is exactly r_{pi_a(0)}a+c_{pi_a(0)}-a=0, and properness uses the same branch's linear part.
~~~~

**Scope**  
Hypotheses · K is a finite extension of the stated global base field Lambda is a nonzero proper ideal of O\_K with an enumerated finite quotient H is an admissible Hydra on O\_K a belongs to O\_K · The source's phrase affine lattice morphism names all invertible affine F-linear self-maps of K; lattice preservation is not part of that group definition. The fixed point a\_0=(I-r\_0)^{-1}c\_0 centers the translated zero-class branch without another branch equation only when a\_0 lies in Lambda.

[Source](../../SOURCES.md#src-e9ba4255f50c99) · CLM-0010 · [Original passage or record](https://github.com/KokunoYumeto/collatz-workbench/blob/f5ee6fa82a5c5b39d40e94e48e7632f49f3474c0/siegel_edition/maxwell_siegel_critical_expository_edition_source/apparatus/CLAIM_LEDGER.jsonl#L10)

## COL-CLM-0186

**Unresolved** · open question

05 correspondence · lines 591-601 · arXiv:2601.17030v3 · general Correspondence Principle zero-fibre formulation

*Version*  
arXiv:2601.17030v3

**Reading or claim**

~~~~text
The centered zero orbit exposes a separate boundary gap in the 2026 CP: its allowed rational codes exclude 0, while no theorem supplies a non-eventually-zero rational code in the zero fibre.
~~~~

**Evidence**

~~~~text
The periodic point 0 exists, but the displayed source domain removes its evident all-zero code.
~~~~

**Scope**  
Hypotheses · H is centered

[Source](../../SOURCES.md#src-e9ba4255f50c99) · CLM-0186 · [Original passage or record](https://github.com/KokunoYumeto/collatz-workbench/blob/f5ee6fa82a5c5b39d40e94e48e7632f49f3474c0/siegel_edition/maxwell_siegel_critical_expository_edition_source/apparatus/CLAIM_LEDGER.jsonl#L186)

## COL-CLM-0183

**Unresolved** · open question

05 correspondence · lines 591-630 · arXiv:2601.17030v3 · general Correspondence Principle proof sketch

*Version*  
arXiv:2601.17030v3

**Reading or claim**

~~~~text
The periodic-point equivalence in CLM-0182 is unresolved because the source sketch does not establish the zero fibre, branch correctness, or all required rational-fibre steps.
~~~~

**Evidence**

~~~~text
The displayed hypotheses do not supply the missing zero-fibre and correctness implications.
~~~~

**Scope**  
Hypotheses · only H1-H2 are assumed

[Source](../../SOURCES.md#src-e9ba4255f50c99) · CLM-0183 · [Original passage or record](https://github.com/KokunoYumeto/collatz-workbench/blob/f5ee6fa82a5c5b39d40e94e48e7632f49f3474c0/siegel_edition/maxwell_siegel_critical_expository_edition_source/apparatus/CLAIM_LEDGER.jsonl#L183)

## COL-CLM-0185

**Unresolved** · open question

05 correspondence · lines 620-630 · arXiv:2601.17030v3 · general Correspondence Principle proof sketch

*Version*  
arXiv:2601.17030v3

**Reading or claim**

~~~~text
The divergence conclusion in CLM-0184 is not proved by the source sketch because its irrational-fibre and orbit-control steps are not established from H1-H2.
~~~~

**Evidence**

~~~~text
No complete implication from the stated fibre hypotheses to every archimedean orbit is supplied.
~~~~

**Scope**  
Hypotheses · only the printed hypotheses are available

[Source](../../SOURCES.md#src-e9ba4255f50c99) · CLM-0185 · [Original passage or record](https://github.com/KokunoYumeto/collatz-workbench/blob/f5ee6fa82a5c5b39d40e94e48e7632f49f3474c0/siegel_edition/maxwell_siegel_critical_expository_edition_source/apparatus/CLAIM_LEDGER.jsonl#L185)

## COL-CLM-0137

**Unresolved** · open question

08 pq fourier · lines 530-539 · arXiv:2601.17030v3 · unconditional uniqueness wording

*Version*  
arXiv:2601.17030v3

**Reading or claim**

~~~~text
Uniqueness of a probability measure satisfying the numen self-similar equation is not unconditional; it requires a separate IFS uniqueness hypothesis such as strict contraction on a complete metric space.
~~~~

**Evidence**

~~~~text
Existence and the functional equation alone do not provide uniqueness.
~~~~

**Scope**  
Hypotheses · the self-similar equation of CLM-0136 holds

[Source](../../SOURCES.md#src-e9ba4255f50c99) · CLM-0137 · [Original passage or record](https://github.com/KokunoYumeto/collatz-workbench/blob/f5ee6fa82a5c5b39d40e94e48e7632f49f3474c0/siegel_edition/maxwell_siegel_critical_expository_edition_source/apparatus/CLAIM_LEDGER.jsonl#L137)
