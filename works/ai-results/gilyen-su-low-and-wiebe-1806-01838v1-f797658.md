# Gilyén, Su, Low and Wiebe 1806.01838v1

András Gilyén, Yuan Su, Guang Hao Low, Nathan Wiebe

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

4 documented

## AIR-f283-scale

**Documented** · false estimate

Definition 43 p. 41, Lemma 52 p. 46, TeX 1671–1674, 1843–1854

*Version*  
Gilyén, Su, Low and Wiebe 1806.01838v1

**Reading or claim**

~~~~text
The error is at most \(\alpha\varepsilon_1+\alpha\beta\varepsilon_2\).
~~~~

**Correction or proposal**

~~~~text
Use \(\alpha\varepsilon_1+\beta\varepsilon_2\), taking absolute values of coefficients and keeping \(\alpha\) inside each block difference. Our implementation sums errors directly.
~~~~

**Evidence**

~~~~text
For \(\alpha=1/2,\beta=1,\varepsilon_1=1/16,\varepsilon_2=1/4\) a bit-flip preparation selecting \(3I/4\) from identity encodings cannot yield error \(5/32\). Every scaled block misses by at least \(1/4\).
~~~~

**Attribution**  
Check recorded: Section writer and second reader checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f283:scale

## AIR-f283-range

**Documented** · index mismatch

Definition 51 and Lemma 52 p. 46, TeX 1835–1843

*Version*  
Gilyén, Su, Low and Wiebe 1806.01838v1

**Reading or claim**

~~~~text
The right preparation and operator expansion start at one, while the selection starts at zero.
~~~~

**Correction or proposal**

~~~~text
Use zero-based indexing for both preparations and all \(m\) terms.
~~~~

**Evidence**

~~~~text
At a single summand the required coefficient at zero would be missing, and the final operator has no selected index.
~~~~

**Attribution**  
Check recorded: Section writer and second reader checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f283:range

## AIR-f283-sparse

**Documented** · index and register errors

Lemma 48 pp. 43–44, TeX 1744–1776

*Version*  
Gilyén, Su, Low and Wiebe 1806.01838v1

**Reading or claim**

~~~~text
Compare row counts with the row index and use one-based slot plus dimension for missing entries.
~~~~

**Correction or proposal**

~~~~text
Compare each count with the slot \(k\). Pad with \(2^w+k-1\) and value zero. The identity in \(V_L\) acts on \(w+1\) qubits.
~~~~

**Evidence**

~~~~text
A zero row indexed zero already defeats the first test. At slot \(2^w\) the filler is \(2^{w+1}\), outside the register.
~~~~

**Attribution**  
Check recorded: Section writer and second reader checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f283:sparse

## AIR-f283-our

**Documented** · typographical error

p. 46, before Definition 51

*Version*  
Gilyén, Su, Low and Wiebe 1806.01838v1

**Reading or claim**

~~~~text
our the result
~~~~

**Correction or proposal**

~~~~text
Read the result. No mathematical effect.
~~~~

**Evidence**

~~~~text
Checked the source at the specified locus.
~~~~

**Attribution**  
Check recorded: Section writer checked the claim and repair. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f283:our
