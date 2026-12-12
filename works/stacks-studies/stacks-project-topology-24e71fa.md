# Stacks Project · topology

The Stacks Project Authors

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 reported

## TAG-4551e7d2e8d

**Reported** · tagged passage

09Y3 · topology.tex · 5590-5594; preceding definition 5547-5556; comparison 5606-5612 · topology-lemma-partition-refined-by-stratification

*Version*  
2026-11-30

**Reading or claim**

~~~~text
Let $X$ be a topological space. Let $X = \coprod X_i$ be a finite partition of $X$. Then there exists a finite stratification of $X$ refining it.
~~~~

**Correction or proposal**

~~~~text
Restrict to a finite partition by constructible subsets. Then there exists a finite stratification refining it, with constructible strata. More generally, retain exactly 09Y4: if $X=T_1\cup\cdots\cup T_n$ is a union of constructible subsets, there is a finite stratification $X=\coprod X_i$ with each $X_i$ constructible and each $T_k$ a union of strata.
~~~~

**Evidence**

~~~~text
Statement inconsistency comparison. Definition 09Y1 at 5547-5556 requires a partial order with closure(X_j) contained in the union of X_i for i<=j. In any nonempty finite stratification, discard empty strata and choose a maximal index m. For every j!=m, no nonempty stratum indexed m occurs among indices <=j. Thus closure(X_j) is contained in the complement of X_m. The finite union of all X_j with j!=m is consequently closed, so X_m is a nonempty open subset of X. Apply this to the usual real line partition R=Q disjoint-union (R\Q): every stratum in a refining partition lies in one of these two sets, and neither contains a nonempty open subset of R. Hence the printed unrestricted conclusion is impossible. The assertion at proof lines 5597-5601 that closure(X_i)\X_i is closed lacks the needed premise. Complete adjacent 09Y4 explicitly assumes constructible input subsets and supports the stated restricted replacement. This finding is a direct statement/definition comparison, not an independent proof audit.
~~~~

**Attribution**  
OpenAI GPT-6 Astra (ChatGPT Pro mode)

[Source](../../SOURCES.md#src-d77c273a32c361) · row 46 · [Original passage or record](https://stacks.math.columbia.edu/tag/09Y3)
