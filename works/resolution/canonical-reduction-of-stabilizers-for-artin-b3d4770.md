# Canonical reduction of stabilizers for Artin stacks with good moduli spaces

Dan Edidin and David Rydh

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## RES-ERJ1

**Documented** · false as stated

Proposition~3.7(1), pp.~11--12, second inference in the proof on p.~12. Compare the conventions on p.~4 and Definition~3.2 on p.~9.

*Version*  
arXiv:1710.03220v3, 26 August 2020, and author PDF of 9 August 2020. Journal wording unverified.

**Reading or claim**

~~~~text
The proof claims that any common multiple of the generator degrees of the pushed Rees algebra gives a Veronese generated in degree one.
~~~~

**Correction or proposal**

~~~~text
The existence statement and the suggested factorial work. If generator degrees are bounded by \(m\ge2\), in any monomial of weight \(n m!\) with \(n\ge2\) reserve all copies of a weight \(a\) occurring at least \(m-1\) times. Partition the remaining weights into packets divisible in total by \(a\) with at most \(a\) members each, by partial sums modulo \(a\). Stop before passing \(m!\) and fill the gap with the reserved copies. Iterate. See the proof after Lemma~\ref{lem:c3-laurent-square}.
~~~~

**Evidence**

~~~~text
Over \(\mathbb C\) take the quotient by \(\prod_{i=6,10,15}\mu_i\) scaling the respective \(y_i\) and fixing \(z\). Set \(x_i=y_i^i\), \(I=(z,y_6^5,y_{10}^9,y_{15}^{14})\). A monomial \(z^a\prod x_i^{b_i}\) has greatest invariant Rees degree \(a+\sum_i\lfloor i b_i/(i-1)\rfloor\). Degrees \(1,6,10,15\) generate. At their common multiple \(30\), \(z x_6^{20} x_{10}^{18} x_{15}^{14}\) has degree \(60\) but admits no split into degree \(30\) factors. The floors force complete blocks of sizes \(6,10,15\). The weights \(1,6,6,6,6,10,10,15\) have no subcollection of sum \(30\).
~~~~

**Scope**  
Used in the resolution argument · lem:c3-laurent-square

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · ERJ1
