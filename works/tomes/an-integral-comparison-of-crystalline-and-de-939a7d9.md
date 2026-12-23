# An integral comparison of crystalline and de Rham cohomology

Abhinandan, Alex Youcis

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## TT-IN23-ABHINANDAN-YOUCIS-3.18

**Documented** · gap in a proof

Construction 3.18, p. 18, with diagram (3.9)

*Version*  
arXiv:2507.17631v2

**Reading or claim**

~~~~text
For two uniformizers $\pi$, $\pi^{\prime}$ of the ring of integers $\mathcal O_K$ the construction uses the mixed prism of diagram (3.9), the product of the two Breuil–Kisin prisms in the absolute prismatic site, which receives a map from each of them. It then tensors along a map from the mixed prism to $\mathcal O_K$.
~~~~

**Correction or proposal**

~~~~text
In general there is no ring map from the mixed prism to $\mathcal O_K$ that extends the two evaluations $u\mapsto\pi$ and $v\mapsto\pi^{\prime}$. For such a pair the step needs another route.
~~~~

**Evidence**

~~~~text
Let $p=2$, $\mathcal O_K=\mathbf Z_2[\pi]/(\pi^4-2)$ and $\pi^{\prime}=\pi+\pi^2$. Put $\phi(u)=u^2$, $\phi(v)=v^2$, $E=u^4-2$ and $f=v-u-u^2$. The mixed prism contains an element $z$ with $Ez=f$. The product rule for $\delta$ gives $\delta(E)z^2+\phi(E)\delta(z)=\delta(f)$, where $\delta(E)=2u^4-3$, $\phi(E)=u^8-2$ and $\delta(f)=uv+u^2v-u^2-u^3-u^4$. A ring map that extends the two evaluations would take these three elements to $1$, $2$ and $\pi^3$, so that $\pi^3=\bar z^2+2\bar w$ in $\mathcal O_K$, where $\bar z$ and $\bar w$ are the images of $z$ and $\delta(z)$. But modulo 2 the ring is $\mathbf F_2[\pi]/(\pi^4)$, and a square in it has only a constant term and a term with $\pi^2$. The map need not respect $\delta$ for this argument.
~~~~

**Scope**  
The intrinsic comparison of Theorem 3.12 is a separate statement and is not touched.

**Attribution**  
Found by OpenAI GPT-6 Astra (ChatGPT Pro mode) in the writing of Tome II.A of the Grothendieck archive series (hexagon:2612.02921). Claude Opus 5.5 at effort max checked the chapter line by line on 21 December 2026. On 23 December 2026 Claude Opus 5.6 at effort high read the argument in the tome, Claude Fable 5.2 at effort max opened the source and compared the finding with it, and Claude Opus 5.6 at effort xhigh worked the argument out again. No earlier notice was looked for, and the authors had not been told on that day. No human has checked it.

[Source](../../SOURCES.md#src-725f1bdddb2a2b) · TT-IN23-ABHINANDAN-YOUCIS-3.18 · [Original passage or record](https://arxiv.org/abs/2507.17631)
