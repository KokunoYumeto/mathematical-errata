# Differential graded algebras with divided powers and homotopy Lie algebras

Antoine Caradot and Zongzhu Lin

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 reported

## ART-55625b1c06e

**Reported** · Counterexample to an unrestricted PD lifting proposition

v4, §2.1, p. 6, and Proposition 3.10, pp. 19–20; Theorem 3.15, pp. 23–25

*Version*  
2025–2026 · arXiv:2511.22614v4

**Reading or claim**

~~~~text
Proposition~3.10 of Caradot--Lin,
\emph{Differential graded algebras with divided powers and
homotopy Lie algebras}, arXiv:2511.22614v4,
pp.~19--20, is false with its stated hypotheses.
This concerns that proposition and does not refute
the distinct resolution comparison of their Theorem~3.15. The counterexample is the square-zero PD algebra on the identity complex $ku\xrightarrow{d}kv$, with $|u|=-2$, $|v|=-1$, mapping onto the square-zero algebra $k\epsilon$ with $|\epsilon|=-2$ and $d\epsilon=0$ by $u\mapsto\epsilon$, $v\mapsto0$. Higher divided powers vanish; the identity on the quotient cannot lift because no preimage of $\epsilon$ is closed.
~~~~

**Evidence**

~~~~text
The source defines a free complex in \S2.1, p.~6,
by requiring that \(M^i\) is ``a free \(A\)-module for
all \(i\).'' Its Proposition~3.10 assumes a surjective
map on PD dg ideals and claims that a map from any
such termwise-free complex lifts as a chain map, hence
extends to a map of free PD dg algebras
[lit:CaradotLinPD, §2.1, p. 6, and Proposition 3.10, pp. 19–20].
Termwise freeness does not justify that chain-map lift.

Let \(k\ne0\) be any commutative ring. Define cochain
complexes
\[
 E=\bigl(ku\xrightarrow{\mathrm{id}}kv\bigr),
       \qquad |u|=-2,\quad |v|=-1,
 \qquad
 M=k\varepsilon,\quad |\varepsilon|=-2,\quad d\varepsilon=0.
 \tag{1}
\]
Give \(k\oplus E\) and \(k\oplus M\) square-zero
multiplication on their displayed ideals. On every
even ideal element set \(\gamma_1(a)=a\) and
\(\gamma_n(a)=0\) for \(n\ge2\).
These are PD dg algebras: the PD sum and product
identities hold because products of ideal elements
are zero, and differential compatibility holds for
the same reason. In particular this example lies
entirely in nonpositive cochain degrees.

The map
\[
 \pi:k\oplus E\longrightarrow k\oplus M,
 \qquad \pi(u)=\varepsilon,\quad\pi(v)=0,
 \quad\pi|_k=\mathrm{id},
 \tag{2}
\]
is a PD dg algebra morphism and is degreewise surjective
on the ideals. Take the termwise-free complex \(X=M\)
and the identity map \(\rho:X\to M\).
Any degreewise lift of \(\rho\) must send
\(\varepsilon\) to \(u\). But \(du=v\ne0\), while
\(d\varepsilon=0\). Hence no chain-map lift exists.

Equivalently, the free PD dg algebra on the even
generator \(\varepsilon\) has a PD dg map to
\(k\oplus M\); a lift to \(k\oplus E\) would have
to send its closed generator to \(u\), which is not
closed. Thus the conclusion of Proposition~3.10 itself,
not merely the displayed intermediate argument,
fails in this example.
~~~~

**Scope**  
Comparison with the cited version. A counterexample may concern one step or an interpretation of a statement.

[Source](../../SOURCES.md#src-c5e4ba0e1694d7) · dga-additions-proposition-sa08-d031 · line 29 · [Original passage or record](https://arxiv.org/abs/2511.22614v4)
