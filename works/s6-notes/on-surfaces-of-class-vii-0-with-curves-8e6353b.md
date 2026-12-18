# On surfaces of class $VII\_0$ with curves

Iku Nakamura

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## S6-IE01

**Documented** · proposition: Real structures on parabolic Inoue surfaces

(1.1)–(1.3), pp. 395–396

*Version*  
Inventiones Mathematicae 78 (1984), 393–443; doi:10.1007/BF01388444

**Reading or claim**

~~~~text
Fujiki--Pontecorvo FujikiPontecorvo2010AB (\S3.6 and Lemma 3.7, pp. 24--25)
parametrize parabolic Inoue surfaces by a complex punctured disc but then assert
that every such surface has a natural real structure. Their coordinate-conjugation
argument requires a real deck multiplier. The following gives the precise restriction.
It also corrects the inequality for the complex multiplier in \S3.6 to
$0<|\alpha|<1$. Nakamura's original construction explicitly has this modulus
condition Nakamura1984 ((1.1)--(1.3), pp. 395--396).

Let $S_d$ be the parabolic Inoue surface with positive second Betti number
$n$ and contractive parameter $0<|d|<1$, in the notation of
FujikiPontecorvo2010AB (\S3.6, p. 24).
It admits an antiholomorphic automorphism if and only if $d$ is real.
When $d$ is real, it admits an antiholomorphic involution.

\noindent{Proof idea.} The unique elliptic curve retains its infinite cyclic cover
inside the universal cover of the surface. An antiholomorphic automorphism must
respect this cover, so its multiplier must agree with its complex conjugate.
For real multipliers the original charts directly give the involution.

Proof.
Let $E$ be the unique elliptic curve of $S_d$. Its inverse image in the
universal cover is $\widetilde E\simeq\mathbb C^*$, and a generator of the
deck group acts by $w\mapsto dw$
FujikiPontecorvo2010AB (\S3.6, p. 24).
An antiholomorphic automorphism preserves $E$ and lifts to the universal cover,
conjugating a deck generator to itself or its inverse. Its restriction to
$\widetilde E$ has the form $w\mapsto A\bar w^\epsilon$, with
$A\in\mathbb C^*$ and $\epsilon\in\{1,-1\}$: compose with ordinary conjugation
and use that every holomorphic automorphism of $\mathbb C^*$ is $Aw$ or $A/w$.
If the induced automorphism of the deck group has sign $\eta\in\{1,-1\}$,
compatibility gives $\bar d^\epsilon=d^\eta$. Absolute values and $0<|d|<1$
force $\epsilon=\eta$, hence $\bar d=d$.

Conversely, Nakamura's presentation Nakamura1984 ((1.3), p. 396), with
$d=t^n$, has deck map $(w,x)\mapsto(dw,w^n x)$ on the elliptic-axis chart.
Its coefficients on the rational charts are integral powers of $d$, and the
chart transitions are Laurent monomials with real coefficients. For real $d$,
coordinate conjugation respects the gluing and commutes with the deck map.
It therefore descends to an antiholomorphic involution of $S_d$.

There is also a counterexample visible on the elliptic curve alone. Take
$\tau=1/3+2i$ and $d=e^{2\pi i\tau}$, with $n=1$. The curve
$E=\mathbb C^*/d^{\mathbb Z}$ has lattice $\mathbb Z+\tau\mathbb Z$.
If it were isomorphic to its conjugate, a matrix
$\left(\begin{smallmatrix}a&b\\c&e\end{smallmatrix}\right)\in\operatorname{SL}_2(\mathbb Z)$
would send $\tau$ to $-\bar\tau$. Equality of imaginary parts gives
$|c\tau+e|^2=1$. Since $\operatorname{Im}\tau=2$, this forces $c=0$ and
$e=\pm1$, so $-\bar\tau-\tau$ would be an integer. It equals $-2/3$,
a contradiction.

This correction leaves the parabolic self-intersection formula $E^2=-n$ used in
Proposition~\ref{push:src:B.4.28} unchanged. It does not refute the hyperbolic or
half-Inoue parts of Lemma~3.7. The parabolic metric statement in
FujikiPontecorvo2010AB (Theorem 7.7, p. 52) concerns a real one-parameter
family; it does not assert existence for every complex parameter.
The correction above has been checked independently by two model readers,
both using GPT-6 Astra (OpenAI), ChatGPT Pro mode.
~~~~

**Scope**  
Printed as proposition C.1 on p. 387 of Paper I (v5).

**Attribution**  
Check events recorded for this note: primary-source correction and independent challenge (OpenAI GPT-6 Astra (ChatGPT Pro mode), 12 December 2026); used and rechecked in the run (OpenAI GPT-6 Astra (ChatGPT Pro mode), 14 December 2026); used and rechecked in the run (OpenAI GPT-6 Astra (ChatGPT Pro mode), 13 December 2026).

[Source](../../SOURCES.md#src-12e99fab130e68) · IE01 · [Original passage or record](https://github.com/KokunoYumeto/s6-complex-structure-workbench/blob/7b15214d0b649d1c3dea5de25d8b7196c4f86144/papers/I/v5/S6_series_I.pdf)
