# What is the Davenport Constant?

Austin Antoniou

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

11 documented

## RES-ANT7

**Documented** · missing hypothesis

Definition~3.5, p.~5, displayed condition for \\(\\eta(G)\\).

*Version*  
26 June 2018

**Reading or claim**

~~~~text
Existence of \(T\mid S\) with sum zero and length at most \(\exp(G)\) is required without an explicit lower bound.
~~~~

**Correction or proposal**

~~~~text
Use \(1\le \lvert T\rvert\le\exp(G)\). This is the convention needed in Lemma~3.6 and the disjoint-block argument of Theorem~3.7.
~~~~

**Evidence**

~~~~text
The empty divisor always qualifies, even for a single nonzero term of \(C_2\). This would give a threshold at most one.
~~~~

**Scope**  
Used in the resolution argument · thm:c3-q-weight

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · ANT7

## RES-ANT2

**Documented** · misprint

Lemma~3.1, p.~4, second sentence on prefix sums.

*Version*  
26 June 2018

**Reading or claim**

~~~~text
The collision for \(j<k\) is printed as \(S_j=S_k\).
~~~~

**Correction or proposal**

~~~~text
Use \(\sigma(S_j)=\sigma(S_k)\). The intervening nonempty word has sum zero, so the bound \(D(G)\le \lvert G\rvert\) stands.
~~~~

**Evidence**

~~~~text
These words have different lengths. In \(C_2\) the sequence \(1,0\) has both prefix sums equal to \(1\).
~~~~

**Scope**  
Used in the resolution argument · thm:c3-q-weight

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · ANT2

## RES-ANT3

**Documented** · misprint

Lemma~3.2, p.~4, last sentence of the proof.

*Version*  
26 June 2018

**Reading or claim**

~~~~text
The length of \(\prod_i e_i^{n_i-1}\) is given there as \(D^*(G)\).
~~~~

**Correction or proposal**

~~~~text
The length is \(D^*(G)-1\) as in the first sentence. Any nonempty divisor has a nonzero projection somewhere, giving the claimed lower bound. Corollary~3.3 follows.
~~~~

**Evidence**

~~~~text
Each summand contributes \(n_i-1\) copies. For \(C_3\) there are two copies and \(D^*=3\).
~~~~

**Scope**  
Used in the resolution argument · thm:c3-q-weight

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · ANT3

## RES-ANT9

**Documented** · gap in a proof

Lemma~3.6, p.~5, equality for \\(\\eta(C\_p^2)\\).

*Version*  
26 June 2018

**Reading or claim**

~~~~text
The argument proves the existence assertion at \(3p-2\) without the matching example below that threshold.
~~~~

**Correction or proposal**

~~~~text
Take \(p-1\) copies each of \(e_1,e_2,e_1+e_2\) for a basis. For a zero-sum block the counts \(a,b,c\) satisfy \(a+c=b+c=0\bmod p\). If \(c=0\) it is empty, and otherwise its length is \(2p-c>p\). This gives the reverse inequality and the stated equality.
~~~~

**Evidence**

~~~~text
An upper threshold alone does not prove equality for the minimum in Definition~3.5.
~~~~

**Scope**  
Used in the resolution argument · thm:c3-q-weight

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · ANT9

## RES-ANT8

**Documented** · gap in a proof

Lemma~3.6, p.~5, proof of the upper bound for \\(\\eta(C\_p^2)\\).

*Version*  
26 June 2018

**Reading or claim**

~~~~text
The order of the last coordinate is used to restrict \(\lvert U\rvert\) to \(p\) or \(2p\). The final split asserts that a part has length strictly less than \(p\).
~~~~

**Correction or proposal**

~~~~text
Choose \(U\) from the first \(3p-2\) lifted terms using Theorem~3.4. Its positive length is then \(p\) or \(2p\). In the second case the projection contains a zero-sum block of length at most \(2p-1\). Its complement also sums to zero, and the shorter part has length at most \(p\).
~~~~

**Evidence**

~~~~text
The last coordinate gives divisibility by \(p\) alone. A list of \(3p\) copies of the last basis vector sums to zero. In a split into two blocks of length \(p\), neither is shorter than \(p\).
~~~~

**Scope**  
Used in the resolution argument · thm:c3-q-weight

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · ANT8

## RES-ANT1

**Documented** · missing hypothesis

Sections 1.2--1.3, p.~2, minimal zero-sum sequences and the characterization of \\(D(G)\\).

*Version*  
26 June 2018

**Reading or claim**

~~~~text
The proper subsequences excluded by the minimality test include the empty divisor if read with the preceding definition.
~~~~

**Correction or proposal**

~~~~text
Require the sequence itself to be nonempty and exclude only nonempty proper zero-sum subsequences. Deleting one term leaves a zero-sum-free word. Conversely appending the negative sum to such a word gives a minimal example because any proper nonempty zero-sum divisor containing the added term would leave a nonempty zero-sum complement.
~~~~

**Evidence**

~~~~text
The empty sequence has sum \(0\) and divides every nonempty sequence. For instance the single term \(0\) is then excluded, although it is minimal among nonempty sequences of sum zero.
~~~~

**Scope**  
Used in the resolution argument · thm:c3-q-weight

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · ANT1

## RES-ANT4

**Documented** · misprint

Theorem~3.4, p.~4, inequality for \\(f=f\_i\\) before the congruence.

*Version*  
26 June 2018

**Reading or claim**

~~~~text
The exponent threshold is written \(p^{e_i}\) with \(e_i\) a chosen group generator.
~~~~

**Correction or proposal**

~~~~text
Use \(f_i\ge p^{k_i}\) for some \(i\). In characteristic \(p\), raising \(1-X^{e_i}\) to this power gives \(1-X^0=0\). The vanishing modulo \(p\) follows.
~~~~

**Evidence**

~~~~text
The order of that generator is \(p^{k_i}\). If every \(f_i\) were smaller than this order, their sum would be at most \(D^*(G)-1\).
~~~~

**Scope**  
Used in the resolution argument · thm:c3-q-weight

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · ANT4

## RES-ANT6

**Documented** · misprint

Theorem~3.4, p.~5, first line.

*Version*  
26 June 2018

**Reading or claim**

~~~~text
The vanishing condition is printed \(P\cong 0\).
~~~~

**Correction or proposal**

~~~~text
Read \(P\equiv 0\bmod p\), as established on p.~4. The group elements give a basis after reduction.
~~~~

**Evidence**

~~~~text
Here \(P\) is a group ring element. Over the integers it need not vanish, as \(P=2-2X^a\) for two copies of the nonzero element of \(C_2\).
~~~~

**Scope**  
Used in the resolution argument · thm:c3-q-weight

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · ANT6

## RES-ANT5

**Documented** · missing hypothesis

Theorem~3.4, pp.~4--5, definition of \\(N(S,g)\\), with Section 1.2, pp.~1--2.

*Version*  
26 June 2018

**Reading or claim**

~~~~text
The signed counts for a coefficient of \(\prod_i(1-X^{g_i})\) use divisors \(T\mid S\) of an unordered word.
~~~~

**Correction or proposal**

~~~~text
Count subsets of positions in the indexed product, with sign given by their parity. Equivalently each multiset divisor contributes the product of the corresponding binomial coefficients. The empty subset contributes \(1\), so vanishing modulo \(p\) forces another subset of sum zero. The theorem stands.
~~~~

**Evidence**

~~~~text
Counting distinct divisors once gives \(-1\) at \(g=a\) for \(S=a^2\) with \(a\) of order two. The coefficient in \(2-2X^a\) is \(-2\).
~~~~

**Scope**  
Used in the resolution argument · thm:c3-q-weight

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · ANT5

## RES-ANT11

**Documented** · misprint

Theorem~3.7, p.~5, last paragraph.

*Version*  
26 June 2018

**Reading or claim**

~~~~text
The sum of the final block \(T'\) is denoted by \(\sigma(T)\), and the inclusion of subsum sets uses lowercase \(\sigma\).
~~~~

**Correction or proposal**

~~~~text
Use \(\sigma(T')\in H\) and \(0\in\Sigma(S^*)\subseteq\Sigma(S)\). Each chosen subsequence of the block sums corresponds to the union of the disjoint blocks. This proves the upper bound in Theorem~3.7.
~~~~

**Evidence**

~~~~text
Section 1.2 gives a single group element for \(\sigma\) and a set for \(\Sigma\). A zero-sum subsequence need not make the entire word sum to zero.
~~~~

**Scope**  
Used in the resolution argument · thm:c3-q-weight

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · ANT11

## RES-ANT10

**Documented** · gap in a proof

Theorem~3.7, p.~5, removal of \\(T\_0,\\ldots,T\_\\ell\\).

*Version*  
26 June 2018

**Reading or claim**

~~~~text
The first short block is extracted even when \(\ell=m/p+n/p-3=-1\).
~~~~

**Correction or proposal**

~~~~text
For \(m=n=p\) apply Theorem~3.4 directly. Otherwise \(m/p+n/p-2\) short blocks can be removed, since before each removal at least \(3p-1\) terms remain. The last \(2p-1\) terms suffice for the final block.
~~~~

**Evidence**

~~~~text
For \(m=n=p\) there need only be \(2p-1\) terms. Taking \(p-1\) copies each of the two basis elements and one copy of their sum gives no nonempty zero-sum block of length at most \(p\).
~~~~

**Scope**  
Used in the resolution argument · thm:c3-q-weight

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · ANT10
