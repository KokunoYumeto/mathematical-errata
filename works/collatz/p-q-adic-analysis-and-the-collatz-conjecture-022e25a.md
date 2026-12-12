# (p,q)-adic Analysis and the Collatz Conjecture

Maxwell C. Siegel

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

12 documented · 2 reported · 1 unresolved

## COL-CLM-0045

**Documented** · corrected formulation

04 numen · eq:digit-cylinder-mass · lines 152-196 · arXiv:2412.02902v1 · lines 8826-8830 · The Hydra Map and Numen Formalisms for Collatz-Type Problems · arXiv:2601.17030v3 · lines 1609-1694

*Version*  
arXiv:2412.02902v1

**Correction or proposal**

~~~~text
Under the digit homeomorphism, normalized Haar probability is the product of uniform digit measures; every N-digit cylinder has mass p^{-N}, so digits are independent and uniform.
~~~~

**Evidence**

~~~~text
An N-digit cylinder is one coset of the index-p^N subgroup p^N Z_p^{dig}.
These cylinder masses are exactly the finite-dimensional uniform product probabilities.
~~~~

**Scope**  
Hypotheses · the compact digit group of CLM-0044

[Source](../../SOURCES.md#src-e9ba4255f50c99) · CLM-0045 · [Original passage or record](https://github.com/KokunoYumeto/collatz-workbench/blob/f5ee6fa82a5c5b39d40e94e48e7632f49f3474c0/siegel_edition/maxwell_siegel_critical_expository_edition_source/apparatus/CLAIM_LEDGER.jsonl#L45)

## COL-CLM-0147

**Documented** · corrected formulation

09 rising fseries · cor:unique-rising-continuation · lines 156-178 · arXiv:2412.02902v1 · lines 10282-10381

*Version*  
arXiv:2412.02902v1

**Correction or proposal**

~~~~text
A function g on the nonnegative integers has a rising-continuous extension to Z_p exactly when g([z]_{p^N}) converges for every z, and the extension is the displayed pointwise limit.
~~~~

**Evidence**

~~~~text
Any extension forces the limits, while defining them gives the original integer values and rising continuity.
~~~~

**Scope**  
Hypotheses · K is complete

[Source](../../SOURCES.md#src-e9ba4255f50c99) · CLM-0147 · [Original passage or record](https://github.com/KokunoYumeto/collatz-workbench/blob/f5ee6fa82a5c5b39d40e94e48e7632f49f3474c0/siegel_edition/maxwell_siegel_critical_expository_edition_source/apparatus/CLAIM_LEDGER.jsonl#L147)

## COL-CLM-0148

**Documented** · corrected formulation

09 rising fseries · cor:unique-rising-continuation · lines 156-178 · arXiv:2412.02902v1 · lines 10282-10381

*Version*  
arXiv:2412.02902v1

**Correction or proposal**

~~~~text
The rising-continuous extension in CLM-0147 is unique.
~~~~

**Evidence**

~~~~text
Rising continuity determines every value from the shared values on integer truncations.
~~~~

**Scope**  
Hypotheses · the convergence condition of CLM-0147 holds

[Source](../../SOURCES.md#src-e9ba4255f50c99) · CLM-0148 · [Original passage or record](https://github.com/KokunoYumeto/collatz-workbench/blob/f5ee6fa82a5c5b39d40e94e48e7632f49f3474c0/siegel_edition/maxwell_siegel_critical_expository_edition_source/apparatus/CLAIM_LEDGER.jsonl#L148)

## COL-CLM-0150

**Reported** · counterexample or contradiction

09 rising fseries · lines 215-224 · arXiv:2412.02902v1 · lines 10924-11058

*Version*  
arXiv:2412.02902v1

**Reading or claim**

~~~~text
The source claim that all rising-continuous functions form a Banach algebra under the del norm is false because rising continuity alone implies neither boundedness nor finite del norm.
~~~~

**Evidence**

~~~~text
CLM-0139 shows the del quantity is finite exactly on the bounded subclass.
~~~~

**Scope**  
Hypotheses · the class is unrestricted

[Source](../../SOURCES.md#src-e9ba4255f50c99) · CLM-0150 · [Original passage or record](https://github.com/KokunoYumeto/collatz-workbench/blob/f5ee6fa82a5c5b39d40e94e48e7632f49f3474c0/siegel_edition/maxwell_siegel_critical_expository_edition_source/apparatus/CLAIM_LEDGER.jsonl#L150)

## COL-CLM-0153

**Documented** · corrected formulation

09 rising fseries · lines 272-299 · arXiv:2412.02902v1 · fixed-target affine F-series discussion

*Version*  
arXiv:2412.02902v1

**Correction or proposal**

~~~~text
For the scalar affine F-series, z in D_X always implies pz+k in D_X and X(pz+k)=a_k X(z)+b_k, including the case a_k=0.
~~~~

**Evidence**

~~~~text
The zeroth term is b_k and each later term is a_k times the corresponding term at z.
~~~~

**Scope**  
Hypotheses · all values lie in one fixed complete field E

[Source](../../SOURCES.md#src-e9ba4255f50c99) · CLM-0153 · [Original passage or record](https://github.com/KokunoYumeto/collatz-workbench/blob/f5ee6fa82a5c5b39d40e94e48e7632f49f3474c0/siegel_edition/maxwell_siegel_critical_expository_edition_source/apparatus/CLAIM_LEDGER.jsonl#L153)

## COL-CLM-0154

**Documented** · corrected formulation

09 rising fseries · lines 289-299 · arXiv:2412.02902v1 · fixed-target affine F-series discussion

*Version*  
arXiv:2412.02902v1

**Correction or proposal**

~~~~text
The converse pz+k in D_X implies z in D_X holds exactly under the displayed nonzero-multiplier hypothesis a_k!=0.
~~~~

**Evidence**

~~~~text
Only a nonzero a_k permits recovery of convergence of the original tail.
~~~~

**Scope**  
Hypotheses · a\_k is nonzero

[Source](../../SOURCES.md#src-e9ba4255f50c99) · CLM-0154 · [Original passage or record](https://github.com/KokunoYumeto/collatz-workbench/blob/f5ee6fa82a5c5b39d40e94e48e7632f49f3474c0/siegel_edition/maxwell_siegel_critical_expository_edition_source/apparatus/CLAIM_LEDGER.jsonl#L154)

## COL-CLM-0139

**Documented** · corrected formulation

09 rising fseries · prop:del-norm-domain · lines 42-80 · arXiv:2412.02902v1 · lines 10705-11058

*Version*  
arXiv:2412.02902v1

**Correction or proposal**

~~~~text
For every rising-continuous f, the extended del quantity equals the supremum of |f|, including the possibility that both are infinite.
~~~~

**Evidence**

~~~~text
Level differences are bounded by the supremum and finite telescoping bounds every truncation value by the del quantity.
~~~~

**Scope**  
Hypotheses · f is rising-continuous

[Source](../../SOURCES.md#src-e9ba4255f50c99) · CLM-0139 · [Original passage or record](https://github.com/KokunoYumeto/collatz-workbench/blob/f5ee6fa82a5c5b39d40e94e48e7632f49f3474c0/siegel_edition/maxwell_siegel_critical_expository_edition_source/apparatus/CLAIM_LEDGER.jsonl#L139)

## COL-CLM-0140

**Documented** · corrected formulation

09 rising fseries · prop:del-norm-domain · lines 42-80 · arXiv:2412.02902v1 · lines 10705-11058

*Version*  
arXiv:2412.02902v1

**Correction or proposal**

~~~~text
The finite-del domain inside the rising-continuous class is exactly the bounded rising-continuous class.
~~~~

**Evidence**

~~~~text
This is the finite-valued specialization of CLM-0139.
~~~~

**Scope**  
Hypotheses · f is rising-continuous

[Source](../../SOURCES.md#src-e9ba4255f50c99) · CLM-0140 · [Original passage or record](https://github.com/KokunoYumeto/collatz-workbench/blob/f5ee6fa82a5c5b39d40e94e48e7632f49f3474c0/siegel_edition/maxwell_siegel_critical_expository_edition_source/apparatus/CLAIM_LEDGER.jsonl#L140)

## COL-CLM-0141

**Documented** · corrected formulation

09 rising fseries · prop:del-norm-domain · lines 42-80 · arXiv:2412.02902v1 · lines 10705-11058

*Version*  
arXiv:2412.02902v1

**Correction or proposal**

~~~~text
The bounded rising-continuous class is complete under the del norm.
~~~~

**Evidence**

~~~~text
The del norm is the supremum norm on this domain and uniform limits preserve rising continuity.
~~~~

**Scope**  
Hypotheses · K is complete

[Source](../../SOURCES.md#src-e9ba4255f50c99) · CLM-0141 · [Original passage or record](https://github.com/KokunoYumeto/collatz-workbench/blob/f5ee6fa82a5c5b39d40e94e48e7632f49f3474c0/siegel_edition/maxwell_siegel_critical_expository_edition_source/apparatus/CLAIM_LEDGER.jsonl#L141)

## COL-CLM-0144

**Documented** · corrected formulation

09 rising fseries · thm:rising-vdp · lines 129-154 · arXiv:2412.02902v1 · lines 10101-10256

*Version*  
arXiv:2412.02902v1

**Correction or proposal**

~~~~text
For a rising-continuous function, the van der Put path partial sum through level N telescopes exactly to f([z]_{p^N}), yielding the pointwise expansion.
~~~~

**Evidence**

~~~~text
At each digit level the sole new active ball contributes the difference of consecutive effective truncations.
~~~~

**Scope**  
Hypotheses · K is complete and nonarchimedean

[Source](../../SOURCES.md#src-e9ba4255f50c99) · CLM-0144 · [Original passage or record](https://github.com/KokunoYumeto/collatz-workbench/blob/f5ee6fa82a5c5b39d40e94e48e7632f49f3474c0/siegel_edition/maxwell_siegel_critical_expository_edition_source/apparatus/CLAIM_LEDGER.jsonl#L144)

## COL-CLM-0145

**Documented** · corrected formulation

09 rising fseries · thm:rising-vdp · lines 129-154 · arXiv:2412.02902v1 · lines 10101-10256

*Version*  
arXiv:2412.02902v1

**Correction or proposal**

~~~~text
The rising van der Put series converges at every z exactly when the displayed coefficient along each truncation path tends to zero.
~~~~

**Evidence**

~~~~text
A series in a complete nonarchimedean field converges exactly when its terms tend to zero.
~~~~

**Scope**  
Hypotheses · K is complete and nonarchimedean

[Source](../../SOURCES.md#src-e9ba4255f50c99) · CLM-0145 · [Original passage or record](https://github.com/KokunoYumeto/collatz-workbench/blob/f5ee6fa82a5c5b39d40e94e48e7632f49f3474c0/siegel_edition/maxwell_siegel_critical_expository_edition_source/apparatus/CLAIM_LEDGER.jsonl#L145)

## COL-CLM-0146

**Documented** · corrected formulation

09 rising fseries · thm:rising-vdp · lines 129-154 · arXiv:2412.02902v1 · lines 10101-10256

*Version*  
arXiv:2412.02902v1

**Correction or proposal**

~~~~text
The rising van der Put expansion is unique.
~~~~

**Evidence**

~~~~text
Successive evaluation on the nested digit balls recovers every coefficient.
~~~~

[Source](../../SOURCES.md#src-e9ba4255f50c99) · CLM-0146 · [Original passage or record](https://github.com/KokunoYumeto/collatz-workbench/blob/f5ee6fa82a5c5b39d40e94e48e7632f49f3474c0/siegel_edition/maxwell_siegel_critical_expository_edition_source/apparatus/CLAIM_LEDGER.jsonl#L146)

## COL-CLM-0189

**Reported** · counterexample or contradiction

10 synthesis · lines 682-687 · arXiv:2412.02902v1 · lines 22264-22275

*Version*  
arXiv:2412.02902v1

**Reading or claim**

~~~~text
The printed multidimensional repeated-block identity with coordinate denominators 1-p^{lambda_p(n_i)} is false when the coordinate digit lengths differ.
~~~~

**Evidence**

~~~~text
Repeating one common vector block uses one common length N in every denominator.
~~~~

**Scope**  
Hypotheses · at least two coordinate digit lengths differ

[Source](../../SOURCES.md#src-e9ba4255f50c99) · CLM-0189 · [Original passage or record](https://github.com/KokunoYumeto/collatz-workbench/blob/f5ee6fa82a5c5b39d40e94e48e7632f49f3474c0/siegel_edition/maxwell_siegel_critical_expository_edition_source/apparatus/CLAIM_LEDGER.jsonl#L189)

## COL-CLM-0190

**Documented** · corrected formulation

10 synthesis · lines 682-687 · arXiv:2412.02902v1 · lines 22264-22275

*Version*  
arXiv:2412.02902v1

**Correction or proposal**

~~~~text
For one synchronized vector block of common length N, the correct repeated coordinate is n_i/(1-p^N) in every coordinate.
~~~~

**Evidence**

~~~~text
Each coordinate repeats at offsets N,2N,... and sums its geometric series with denominator 1-p^N.
~~~~

**Scope**  
Hypotheses · all coordinates are padded to the same block length N

[Source](../../SOURCES.md#src-e9ba4255f50c99) · CLM-0190 · [Original passage or record](https://github.com/KokunoYumeto/collatz-workbench/blob/f5ee6fa82a5c5b39d40e94e48e7632f49f3474c0/siegel_edition/maxwell_siegel_critical_expository_edition_source/apparatus/CLAIM_LEDGER.jsonl#L190)

## COL-CLM-0191

**Unresolved** · open question

10 synthesis · lines 682-687 · arXiv:2412.02902v1 · multidimensional Correspondence Principle

*Version*  
arXiv:2412.02902v1

**Reading or claim**

~~~~text
The multidimensional Correspondence Principle built on the false unsynchronized identity is not established by replacing only that identity; its remaining hypotheses and proof must be rebuilt.
~~~~

**Evidence**

~~~~text
The source proof depends on CLM-0189 and no complete corrected argument is supplied.
~~~~

**Scope**  
Hypotheses · the printed proof is used

[Source](../../SOURCES.md#src-e9ba4255f50c99) · CLM-0191 · [Original passage or record](https://github.com/KokunoYumeto/collatz-workbench/blob/f5ee6fa82a5c5b39d40e94e48e7632f49f3474c0/siegel_edition/maxwell_siegel_critical_expository_edition_source/apparatus/CLAIM_LEDGER.jsonl#L191)
