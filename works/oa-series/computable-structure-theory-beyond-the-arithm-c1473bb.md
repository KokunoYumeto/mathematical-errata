# Computable Structure Theory, Beyond the Arithmetic

Antonio Montalbán

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## OA7-C6-1999-01

**Documented** · nonempty tree required in the display

Notation p. xiv and sum display just before Theorem I.26, p. 12.

*Version*  
Computable Structure Theory, Beyond the Arithmetic, Berkeley revision of 22 April 2025 · 22 April 2025 revision

**Reading or claim**

~~~~text
The order on a tree is expressed as the ordered sum of the child orders followed by the singleton root.
~~~~

**Correction or proposal**

~~~~text
Use the displayed sum for nonempty trees, which necessarily contain the root. For the empty tree use the empty order. Theorem I.26 includes both cases.
~~~~

**Evidence**

~~~~text
The downward-closed definition permits \(T=\varnothing\). Its child trees are all empty. Its own order is empty, whereas adding the indicated root makes a singleton.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1999-01

## OA7-C6-1999-02

**Documented** · implicit tail restriction

Theorem I.26, p. 12, proof, coordinate inequalities after the choice of stabilization stage.

*Version*  
Computable Structure Theory, Beyond the Arithmetic, Berkeley revision of 22 April 2025 · 22 April 2025 revision

**Reading or claim**

~~~~text
After the shorter coordinates have settled, the next entry is compared starting at that same stage.
~~~~

**Correction or proposal**

~~~~text
Choose the sequence strictly descending. After fixing the length-\(n\) prefix, discard any term equal to that prefix and all preceding terms. On the remaining tail the next entries exist and are nonincreasing. Their least value persists. This proves the original theorem.
~~~~

**Evidence**

~~~~text
Let \(\sigma_i\) be the word of length \(i\) made entirely of the same letter. This sequence is strictly descending. At stage \(i=n\) its length-\(n\) prefix has stabilized but the zero-based entry \(\sigma_n(n)\) is undefined.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-1999-02
