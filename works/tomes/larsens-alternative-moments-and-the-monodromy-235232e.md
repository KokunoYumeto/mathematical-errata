# Larsen’s alternative, moments, and the monodromy of Lefschetz pencils

N. M. Katz

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## TT-IN16-KATZ2004-LEMMA-2.1.5

**Documented** · misprint

First Variant Lemma 2.1.5 (p. 24 of the author’s text; p. 541 of the book, as Tome II.B cites it): the exponent w − 1/2 in the hypothesis \|ι(φ(E, x))\| ≤ C(#E)^{w−1/2}

*Version*  
Contributions to automorphic forms, geometry, and number theory (H. Hida, D. Ramakrishnan, F. Shahidi, eds.), Johns Hopkins University Press, 2004, 521–560; the text read is the author’s, on his homepage (48 pp.)

**Reading or claim**

~~~~text
The lemma concerns a lisse sheaf F on S that is ι-pure of weight w, so that its traces have size (#E)^{w/2}. It allows an error φ(E, x) of size up to C(#E)^{w−1/2} and concludes that the approximate moments S̃_{2n}(E, F), normalized by (#E)^{−dim(S)−nw}, still have the moment M_{2n}(G, V) of the geometric monodromy group as their limsup. For w ≥ 1 the error may be as large as the trace, and the conclusion fails.
~~~~

**Correction or proposal**

~~~~text
The exponent (w − 1)/2 suffices: after division by (#E)^{w/2} the trace is bounded and the error is O((#E)^{−1/2}), so that S̃_{2n}(E, F) − S_{2n}(E, F) = O((#E)^{−1/2}). The two exponents agree when w = 0.
~~~~

**Evidence**

~~~~text
Take S = A^1 over F_q and F = Q_ℓ(−1), pure of weight w = 2 with trivial geometric monodromy group, so that M_2(G, V) = 1, and φ(E, x) = #E. The hypothesis holds with C = 1, since #E ≤ (#E)^{3/2}, but S̃_2(E, F) = (#E)^{−1−2} Σ_{x ∈ A^1(E)} |#E + #E|^2 = 4 for every E. The proof in the text is the one-line assertion that S̃_{2n}(E, F) − S_{2n}(E, F) tends to 0.
~~~~

**Scope**  
What still holds: the paper’s theorems. It uses the lemma through the Second Variant Lemma 2.1.6, for Theorem 2.2.5 (the fourth moment) and in the same way for Theorem 2.3.2 (higher moments), with the sheaf π^\*F\_d of weight n, whose error Key Lemma 2.2.6 bounds by a constant times (#E)^{(n−1)/2}: the sufficient exponent. So the printed w − 1/2 reads as a misprint for (w − 1)/2.

**Attribution**  
Found by OpenAI GPT-6 Astra (ChatGPT Pro mode) in the series run for Book II, Tome B (December 2026), with the example and the sufficient exponent in that text. On 16 December 2026 Anthropic Claude Opus 5.5 at effort max followed the example and read the lemma and the paper’s uses of it in the author’s text on his homepage; the printed book was not seen. No human expert has checked it.

[Source](../../SOURCES.md#src-f16b5b429cd5ca) · prop:ch04-katz-moment-exponent · [Original passage or record](https://web.math.princeton.edu/~nmk/moments-67.pdf)
