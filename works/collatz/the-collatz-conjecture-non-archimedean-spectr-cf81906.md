# The Collatz Conjecture &amp; Non-Archimedean Spectral Theory: Part I -- Arithmetic Dynamical Systems and Non-Archimedean Value Distribution Theory

Maxwell C. Siegel

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

7 documented · 1 reported

## COL-CLM-0053

**Documented** · corrected formulation

05 correspondence · eq:repeated-code-value · lines 26-51 · arXiv:2007.15936v3 · lines 2223-2301 · The Hydra Map and Numen Formalisms for Collatz-Type Problems · arXiv:2601.17030v3 · lines 1523-1547

*Version*  
arXiv:2007.15936v3

**Correction or proposal**

~~~~text
For a centered Hydra and a word with ||M||<1 at a complete place, the rising numen at the purely periodic code converges to (I-M)^{-1}X.
~~~~

**Evidence**

~~~~text
Whole-block truncations are operator geometric sums.
The remaining finite prefix is multiplied by M^m and has the same limit.
~~~~

**Scope**  
Hypotheses · the word multiplier has norm less than one · The source's wrong modulus exponent is repaired by retaining the full block length.

[Source](../../SOURCES.md#src-e9ba4255f50c99) · CLM-0053 · [Original passage or record](https://github.com/KokunoYumeto/collatz-workbench/blob/f5ee6fa82a5c5b39d40e94e48e7632f49f3474c0/siegel_edition/maxwell_siegel_critical_expository_edition_source/apparatus/CLAIM_LEDGER.jsonl#L53)

## COL-CLM-0061

**Documented** · corrected formulation

05 correspondence · lem:one-correct-Tq-branch · lines 480-497 · arXiv:2007.15936v3 · lines 2387-2439

*Version*  
arXiv:2007.15936v3

**Correction or proposal**

~~~~text
For odd q and x in Z_2, exactly one shortened-map branch H_0(x), H_1(x) lies in Z_2, namely the branch selected by x modulo 2.
~~~~

**Evidence**

~~~~text
Even and odd x give the two mutually exclusive integral branches.
~~~~

**Scope**  
Hypotheses · q is odd x belongs to Z\_2

[Source](../../SOURCES.md#src-e9ba4255f50c99) · CLM-0061 · [Original passage or record](https://github.com/KokunoYumeto/collatz-workbench/blob/f5ee6fa82a5c5b39d40e94e48e7632f49f3474c0/siegel_edition/maxwell_siegel_critical_expository_edition_source/apparatus/CLAIM_LEDGER.jsonl#L61)

## COL-CLM-0062

**Documented** · corrected formulation

05 correspondence · lem:one-correct-Tq-branch · lines 480-497 · arXiv:2007.15936v3 · lines 2387-2439

*Version*  
arXiv:2007.15936v3

**Correction or proposal**

~~~~text
A wrong shortened-map branch at an integral 2-adic input has valuation -1, and once a value has negative 2-adic valuation, either branch lowers that valuation by exactly one.
~~~~

**Evidence**

~~~~text
The unequal-valuation ultrametric rule gives v_2(qy+1)=v_2(y) for v_2(y)<0.
~~~~

**Scope**  
Hypotheses · q is odd

[Source](../../SOURCES.md#src-e9ba4255f50c99) · CLM-0062 · [Original passage or record](https://github.com/KokunoYumeto/collatz-workbench/blob/f5ee6fa82a5c5b39d40e94e48e7632f49f3474c0/siegel_edition/maxwell_siegel_critical_expository_edition_source/apparatus/CLAIM_LEDGER.jsonl#L62)

## COL-CLM-0076

**Reported** · counterexample or contradiction

05 correspondence · lines 578-589 · arXiv:2007.15936v3 · shortest-word converse and truncation argument

*Version*  
arXiv:2007.15936v3

**Reading or claim**

~~~~text
The stronger shortest-word biconditional for every phase is false: the point 2 on the T_3 cycle 1<->2 requires the padded length-two code B_{2,2}(1), not B_2(1).
~~~~

**Evidence**

~~~~text
B_{2,2}(1)=-1/3 preserves the phase while B_2(1)=-1 does not.
~~~~

**Scope**  
Hypotheses · the claim quantifies over every cycle phase

[Source](../../SOURCES.md#src-e9ba4255f50c99) · CLM-0076 · [Original passage or record](https://github.com/KokunoYumeto/collatz-workbench/blob/f5ee6fa82a5c5b39d40e94e48e7632f49f3474c0/siegel_edition/maxwell_siegel_critical_expository_edition_source/apparatus/CLAIM_LEDGER.jsonl#L76)

## COL-CLM-0063

**Documented** · corrected formulation

05 correspondence · prop:Tq-correct-fixed-point · lines 499-516 · arXiv:2007.15936v3 · lines 2442-2461

*Version*  
arXiv:2007.15936v3

**Correction or proposal**

~~~~text
If a finite formal shortened-map word fixes z in Z_2, every branch in its right-to-left evaluation is correct and the formal return is the genuine T_q iterate return.
~~~~

**Evidence**

~~~~text
A first wrong branch creates negative valuation and later branches cannot return to Z_2.
~~~~

**Scope**  
Hypotheses · q is odd z belongs to Z\_2 H\_word(z)=z

[Source](../../SOURCES.md#src-e9ba4255f50c99) · CLM-0063 · [Original passage or record](https://github.com/KokunoYumeto/collatz-workbench/blob/f5ee6fa82a5c5b39d40e94e48e7632f49f3474c0/siegel_edition/maxwell_siegel_critical_expository_edition_source/apparatus/CLAIM_LEDGER.jsonl#L63)

## COL-CLM-0073

**Documented** · corrected formulation

05 correspondence · thm:Tq-periodic-word-CP · lines 525-559 · arXiv:2007.15936v3 · lines 2486-2509 and 2677-2708

*Version*  
arXiv:2007.15936v3

**Correction or proposal**

~~~~text
For the shortest binary word of a positive n, the repeated-code identity gives chi_q(B_2(n))=chi_q(n)/(1-M_q(n)); if this rational lies in Z_2 it is a periodic 2-adic T_q point, and if it lies in Z it is a periodic integer point.
~~~~

**Evidence**

~~~~text
The repeated-code affine fixed point is genuine by CLM-0063 whenever it is 2-adically integral.
~~~~

**Scope**  
Hypotheses · q is an odd prime n is positive the shortest word contains an odd branch

[Source](../../SOURCES.md#src-e9ba4255f50c99) · CLM-0073 · [Original passage or record](https://github.com/KokunoYumeto/collatz-workbench/blob/f5ee6fa82a5c5b39d40e94e48e7632f49f3474c0/siegel_edition/maxwell_siegel_critical_expository_edition_source/apparatus/CLAIM_LEDGER.jsonl#L73)

## COL-CLM-0074

**Documented** · corrected formulation

05 correspondence · thm:Tq-periodic-word-CP · lines 525-576 · 05 correspondence · lines 540-576 · arXiv:2007.15936v3 · lines 2776-2835

*Version*  
arXiv:2007.15936v3

**Correction or proposal**

~~~~text
Every nonzero integer T_q cycle point of exact period L is represented by the padded reversed itinerary code B_{2,L}(n), with no requirement that the high zero digits be discarded.
~~~~

**Evidence**

~~~~text
The reversed complete itinerary gives the formal return, whose unique affine fixed point is x.
~~~~

**Scope**  
Hypotheses · q is an odd prime x is a nonzero integer point of exact period L

[Source](../../SOURCES.md#src-e9ba4255f50c99) · CLM-0074 · [Original passage or record](https://github.com/KokunoYumeto/collatz-workbench/blob/f5ee6fa82a5c5b39d40e94e48e7632f49f3474c0/siegel_edition/maxwell_siegel_critical_expository_edition_source/apparatus/CLAIM_LEDGER.jsonl#L74)

## COL-CLM-0075

**Documented** · corrected formulation

05 correspondence · thm:Tq-periodic-word-CP · lines 525-576 · 05 correspondence · lines 548-575 · arXiv:2007.15936v3 · lines 2776-2835

*Version*  
arXiv:2007.15936v3

**Correction or proposal**

~~~~text
On each nonzero T_q cycle, at least one cyclic phase has a reversed length-L itinerary ending in 1, so that phase admits the shortest-code abbreviation B_2(n); other phases may require the padded code.
~~~~

**Evidence**

~~~~text
A complete nonzero cycle has an odd branch and can be rotated to place that digit last.
~~~~

**Scope**  
Hypotheses · the cycle is nonzero

[Source](../../SOURCES.md#src-e9ba4255f50c99) · CLM-0075 · [Original passage or record](https://github.com/KokunoYumeto/collatz-workbench/blob/f5ee6fa82a5c5b39d40e94e48e7632f49f3474c0/siegel_edition/maxwell_siegel_critical_expository_edition_source/apparatus/CLAIM_LEDGER.jsonl#L75)
