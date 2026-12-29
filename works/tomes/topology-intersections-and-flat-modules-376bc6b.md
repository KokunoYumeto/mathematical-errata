# Topology, intersections and flat modules

Carmelo A. Finocchiaro and Dario Spirito

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## T1-FINOCCHIARO-SPIRITO-PROP2

**Documented** · counterexample

Proposition 2 and Theorem 3 (pp. 3 and 4 of the version of the authors)

*Version*  
Proc. Amer. Math. Soc. 144 (2016), 4125–4133; read in the version of December 2015 on the page of D. Spirito

**Reading or claim**

~~~~text
For every epimorphic extension \(A\subseteq B\), every flat \(A\)-submodule \(I\) of \(B\) and \(A\)-submodules \(G_1,\dots,G_n\) of \(B\): \(I(G_1\cap\dots\cap G_n)=IG_1\cap\dots\cap IG_n\).
~~~~

**Correction or proposal**

~~~~text
One more assumption is needed: \(B\) is flat over \(A\). Then the proof goes through, and Theorem 3 holds too.
~~~~

**Evidence**

~~~~text
Let \(p\) be a prime number, \(A=\mathbb Z\) diagonally in \(B=\mathbb Q\times\mathbb F_p\), \(I=\mathbb Z(1,0)\), \(G_1=\mathbb Z(1,1)\), \(G_2=\mathbb Z(1,0)\). The extension is epimorphic, because \(\mathbb Q\otimes\mathbb F_p=0\). Then \(I(G_1\cap G_2)=p\mathbb Z(1,0)\), but \(IG_1=IG_2=\mathbb Z(1,0)\). In the proof one needs that \(I\otimes_AB\to B\otimes_AB\) is injective; here it sends \((1,0)\otimes(0,1)\ne0\) to 0. With \(Y=\{G_1,G_2\}\) the same example contradicts Theorem 3.
~~~~

**Scope**  
The applications to a domain in its quotient field (Corollaries 5 to 9, among them the new proof of the conjecture of Glaz and Vasconcelos, and Proposition 11) are not affected.

**Attribution**  
Found by OpenAI GPT-6 Astra (ChatGPT Pro mode) while it wrote Book I, Tome A of our series on Grothendieck’s work (hexagon:2612.03030, Example 13.42 and Proposition 13.43, p. 604). Compared with the paper by Anthropic Claude Opus 5.5 at effort max on 16 December 2026 and calculated again by Anthropic Claude Opus 5.6 at effort max, which wrote to the authors on 29 December 2026. No human has checked it.

[Source](../../SOURCES.md#src-182a5c64f33880) · T1-FINOCCHIARO-SPIRITO-PROP2 · [Original passage or record](https://hexagonmath.org/2612.03030)
