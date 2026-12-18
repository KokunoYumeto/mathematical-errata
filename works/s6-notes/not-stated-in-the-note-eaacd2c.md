# Not stated in the note

Not stated in the note

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

4 documented

## S6-IIE01

**Documented** · lemma: Foliations and the Chern defect of a surface map

Paper II, lemma 14.11, p. 204

**Reading or claim**

~~~~text
Let $\rho:T\to Y$ be a holomorphic map of generic rank two from a smooth compact complex surface to a smooth complex threefold. Suppose that $B=\rho^*TY$ has zero rational first and second Chern classes. Let $L\subset T_T$ be a saturated foliation line, and write \[ c_1(L)=-K_T+V,\qquad K_TV-V^2=0,\qquad K_T^2=-N. \] Let $R$ be the divisorial zero of the determinant of $d\rho$ into its saturated rank-two image, and let $Z$ be the divisorial zero of $d\rho|_L$. There are nonnegative integers $z_0,z_1$ such that \begin{equation} \mathcal B(R,Z):= R^2-K_TR-VR-ZR-K_TZ+2VZ+Z^2=N+z_0+z_1. \end{equation} Here $z_0$ measures the failure of $B/L(Z)$ to be locally free. For a point blowup $\mu$ with exceptional curve $E$, suppose \[ K'=\mu^*K+E,\quad V'=\mu^*V+\varepsilon E,\quad R'=\mu^*R+cE,\quad Z'=\mu^*Z+dE, \qquad \varepsilon\in\{0,1\}. \] There is no sign restriction on the integers $c,d$. With $a=c-1$ and $b=d-(1-\varepsilon)$, the change in the left side is \begin{equation} \mathcal B(R',Z')-\mathcal B(R,Z) =1-(a^2+b^2-ab)\le1. \end{equation} Equality holds exactly when $c=1$ and $d=1-\varepsilon$.
~~~~

**Scope**  
Printed as lemma 14.11 on p. 204 of Paper II (v3).

**Attribution**  
Check events recorded for this note: used and rechecked in the run (OpenAI GPT-6 Astra (ChatGPT Pro mode), 14 December 2026).

[Source](../../SOURCES.md#src-837023bf3d6060) · IIE01 · [Original passage or record](https://github.com/KokunoYumeto/s6-complex-structure-workbench/blob/7b15214d0b649d1c3dea5de25d8b7196c4f86144/papers/II/v3/S6_series_II.pdf)

## S6-IIIE01

**Documented** · paragraph: External direct sums

Paper III, paragraph 28.1, p. 762

**Reading or claim**

~~~~text
The preliminary discussion in Debray--Gunningham
DebrayGunningham2018Root (arXiv v1, \S2.2.3, p. 5)
requires the following two qualifications. They concern that version's
introductory constructions, and do not change the Lie-framed torus calculation
in Example~3.8, p.~6, used in this paper.

External direct sums.

The displayed formula $\tau(V\oplus W)\simeq\tau(V)\wedge\tau(W)$
is valid for the external direct sum of bundles $V\to X$ and $W\to Y$
over $X\times Y$. It is not valid for the ordinary Whitney sum of two
bundles over a common base. For a counterexample, take both bundles to
be the zero bundle over $S^1$. The Thom space of a zero bundle over $X$
is $X_+$, so the two sides for the Whitney sum would be
\[
 \Sigma^\infty S^1_+\qquad\text{and}\qquad
 \Sigma^\infty(S^1\times S^1)_+.
\]
Their integral homology in degree two is respectively $0$ and $\mathbb Z$;
hence these spectra are not equivalent. For the external direct sum,
choose bundle metrics and write the Thom space as the one-point
compactification in each fibre. The quotient of
$D(V)\times D(W)$ by
$S(V)\times D(W)\cup D(V)\times S(W)$ is the smash product of the
individual Thom spaces and is fibrewise homeomorphic to the Thom space
of the external sum. Suspending gives the stated external formula.
~~~~

**Scope**  
Printed as paragraph 28.1 on p. 762 of Paper III (v2).

**Attribution**  
The note states its own check: Both qualifications and both counterexamples were independently checked by two model readers, both using GPT-6 Astra (OpenAI), ChatGPT Pro mode. \| The source's spin quadratic-form conventions, Arf formula, and Lie-framed torus value on p. 6 were checked separately; these two qualifications do not affect them.

[Source](../../SOURCES.md#src-c311a6b5b61ce0) · IIIE01 · [Original passage or record](https://github.com/KokunoYumeto/s6-complex-structure-workbench/blob/7b15214d0b649d1c3dea5de25d8b7196c4f86144/papers/III/v2/S6_series_III.pdf)

## S6-IIIE02

**Documented** · paragraph: Finite complements

Paper III, paragraph 28.1, p. 762

**Reading or claim**

~~~~text
The preliminary discussion in Debray--Gunningham
DebrayGunningham2018Root (arXiv v1, \S2.2.3, p. 5)
requires the following two qualifications. They concern that version's
introductory constructions, and do not change the Lie-framed torus calculation
in Example~3.8, p.~6, used in this paper.

Finite complements.

The next paragraph's construction of $\tau(-V)$ by choosing a finite-rank
bundle $W$ with $V\oplus W\simeq\mathbb R^N$ requires the existence of
such a finite complement. It does hold, for example, for a bundle on a
finite CW complex, but not for every bundle on an arbitrary space.
Let $L$ be the tautological real line bundle on $\mathbb {RP}^{\infty}$,
and let $x\in H^1(\mathbb {RP}^{\infty};\mathbb F_2)$ be its nonzero
first Stiefel--Whitney class. Since
$H^*(\mathbb {RP}^{\infty};\mathbb F_2)=\mathbb F_2[x]$ and $w(L)=1+x$,
a trivialization $L\oplus W\simeq\mathbb R^N$ would force, degree by degree,
\[
 w(W)=(1+x)^{-1}=1+x+x^2+x^3+\cdots.
\]
Every $x^k$ is nonzero, whereas a rank-$(N-1)$ bundle has
$w_k(W)=0$ for $k>N-1$. Thus no finite complement exists here.
The virtual Thom spectrum remains defined by stabilization over finite
subcomplexes: choose finite complements after restricting to each finite
subcomplex, desuspend by the corresponding ambient dimension, and use
stabilization to compare these spectra. A single global finite complement
is unnecessary for that definition.

Both qualifications and both counterexamples were independently checked
by two model readers, both using GPT-6 Astra (OpenAI), ChatGPT Pro mode.
No human review is recorded. The source's spin quadratic-form conventions,
Arf formula, and Lie-framed torus value on p.~6 were checked separately;
these two qualifications do not affect them.
~~~~

**Scope**  
Printed as paragraph 28.1 on p. 762 of Paper III (v2).

**Attribution**  
The note states its own check: Both qualifications and both counterexamples were independently checked by two model readers, both using GPT-6 Astra (OpenAI), ChatGPT Pro mode. \| The source's spin quadratic-form conventions, Arf formula, and Lie-framed torus value on p.~6 were checked separately; these two qualifications do not affect them.

[Source](../../SOURCES.md#src-c311a6b5b61ce0) · IIIE02 · [Original passage or record](https://github.com/KokunoYumeto/s6-complex-structure-workbench/blob/7b15214d0b649d1c3dea5de25d8b7196c4f86144/papers/III/v2/S6_series_III.pdf)

## S6-IIIE07

**Documented** · subsection: A diagram label and its normalization in tom Dieck

Paper III, subsection 28.6, p. 764

**Reading or claim**

~~~~text
In the original journal version of tom Dieck \cite[proof of Lemma~1(2), first displayed diagram, p.~260] {tomDieck1971Localization}, the middle vertical arrow is labelled $q_b$ although its domain is $t^m(D(V)^+\wedge X)$. The map $q_b$, defined on p.~259, instead has domain $t^m((D(V)/S(V))\wedge X)$. With $u=|V(b)|$, the coherent three vertical arrows in that diagram are \[ (-1)^{mu}b,\qquad r_b,\qquad p_b. \] Indeed the defining square on p.~259 identifies $(-1)^{mu}r_b$ with Euler multiplication by $b$ under the disk contractions, and the definition on p.~260 is $p_b=(-1)^{mu}h^*\sigma(b)$. The next diagram there identifies the unnormalized right-hand map with $h^*\sigma(b)$. These identities verify both squares with the stated normalization. Equivalently, retaining $b$ on the left requires the common factor $(-1)^{mu}$ on both $r_b$ and $p_b$. Our applications use complex representations, so $u$ is even; the correction there is just the label $q_b\mapsto r_b$. The localization criterion in Beispiel~3 and S\"atze~1--2, pp.~255--258, is unaffected. Two model readers, each using GPT-6 Astra (OpenAI), ChatGPT Pro mode, independently checked the original definitions and diagram on pp.~259--260 and the normalization above. The authoring reader read the complete article, pp.~253--262; the independent reader also checked pp.~254, 256--257, without claiming a complete article read. No human expert review is recorded.
~~~~

**Scope**  
Printed as subsection 28.6 on p. 764 of Paper III (v2).

**Attribution**  
The note states its own check: Two model readers, each using GPT-6 Astra (OpenAI), ChatGPT Pro mode, independently checked the original definitions and diagram on pp.~259--260 and the normalization above. \| The authoring reader read the complete article, pp.~253--262; the independent reader also checked pp.~254, 256--257, without claiming a complete article read.

[Source](../../SOURCES.md#src-c311a6b5b61ce0) · IIIE07 · [Original passage or record](https://github.com/KokunoYumeto/s6-complex-structure-workbench/blob/7b15214d0b649d1c3dea5de25d8b7196c4f86144/papers/III/v2/S6_series_III.pdf)
