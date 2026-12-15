# What is the Davenport Constant?

Austin Antoniou

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

5 documented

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
