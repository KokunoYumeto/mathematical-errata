# A diffeomorphism classification of manifolds which are like projective planes

Linus Kramer and Stephan Stolz

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## S6-V-KRAMER-STOLZ

**Documented** · subsection: The normal type in Kramer–Stolz

§3.3, p. 185; also the remark of §2.1, p. 182, the opening of §3 and the proof of Lemma 3.1, p. 184

*Version*  
Journal of Differential Geometry, 77:177–188, 2007; doi:10.4310/jdg/1191860392

**Reading or claim**

~~~~text
In the journal version of Kramer--Stolz
IVVKramerStolz (\S3.3, p. 185), the space $B_{d,m}$ is defined as
the homotopy fibre of a map
$BO\langle m\rangle\to K(\mathbb Z,m)$ inducing multiplication by $d$
on $\pi_m=\mathbb Z$. For $d\ne0$, its homotopy exact sequence is
\[
0\longrightarrow\pi_m B_{d,m}\longrightarrow\mathbb Z
 \xrightarrow{\ d\ }\mathbb Z
 \longrightarrow\pi_{m-1}B_{d,m}\longrightarrow0.
\]
Thus this printed construction has $\pi_m B_{d,m}=0$ and
$\pi_{m-1}B_{d,m}=\mathbb Z/d$, rather than the claimed
$\pi_m B_{d,m}=\mathbb Z$ with image $d\mathbb Z$ in
$\pi_m BO\langle m\rangle$. Already $d=1$ fails to give the normal
$m$-type intended for the projective plane.

Two notation corrections in the same discussion are forced by its
own definition of a normal smoothing: the lifted map in the remark
of \S2.1, p.~182, has target \(B\), and the isomorphism range in
the opening of \S3, p.~184, is \(i\le m\), not \(i\le M\).

The required construction is instead
\[
 B^{\mathrm{corr}}_{d,m}
 =\operatorname{hofib}\bigl(BO\langle m\rangle
       \longrightarrow K(\mathbb Z/d,m)\bigr),
\]
where the map induces reduction modulo $d$ on $\pi_m$. Its exact sequence
gives $\pi_m B^{\mathrm{corr}}_{d,m}=d\mathbb Z$, embedded in
$\pi_m BO\langle m\rangle=\mathbb Z$, and
$\pi_{m-1}B^{\mathrm{corr}}_{d,m}=0$; all other homotopy groups agree
with those of $BO\langle m\rangle$. For $d=1$ this is
$BO\langle m\rangle$ itself.

There is also an index slip in the proof of Lemma~3.1, p.~184:
the stable generator there must be $\xi_0$, not $\xi_1$.
Indeed, \S1.1, p.~180, gives the relevant Pontryagin class as
$2(1+2t)x$ for $m=4$, or $6(1+2t)x$ for $m=8$.
Consequently $\xi_t=(2t+1)\xi_0$ in $\pi_m BO$, whereas
$\xi_1=3\xi_0$. With this replacement, Lemma~3.1 retains its stated
normal homomorphism, multiplication by $\pm(2t+1)$.

Here is why these corrections preserve the subsequent proof. Put
$d=2t+1$ and let $M$ be the projective-plane-like manifold in
Proposition~3.4, p.~185. Its lifted stable normal map to
$BO\langle m\rangle$ has degree $\pm d$ on $\pi_m$. Since $M$ is
$(m-1)$-connected and $H_m(M;\mathbb Z)=\mathbb Z$, the composite
$M\to K(\mathbb Z/d,m)$ is null-homotopic. It therefore lifts to
$B^{\mathrm{corr}}_{d,m}$, inducing an isomorphism on $\pi_m$.
The map on $\pi_{m+1}$ is surjective: for $m=4$ the target is zero;
for $m=8$ the Hopf map induces
$\pi_8 BO=\mathbb Z\twoheadrightarrow\pi_9 BO=\mathbb Z/2$, and
$d$ is odd. This is precisely the normal $m$-smoothing needed in
Corollary~2.5, p.~183.

The projection $B^{\mathrm{corr}}_{d,m}\to BO\langle m\rangle$ is a
$2$-local homotopy equivalence. The proof of Lemma~4.2, pp.~186--187,
then applies as written: the homology comparison, the natural Thom
isomorphism and the stable Whitehead theorem give a $2$-local
isomorphism of bordism groups. Using the same bordism computations as
Proposition~4.1, p.~186,
\[
 \Omega^{BSpin}_8\cong\mathbb Z^2,
 \qquad \Omega^{BO\langle8\rangle}_{16}\cong\mathbb Z^2,
 \qquad \Theta_8\cong\Theta_{16}\cong\mathbb Z/2,
\]
the class of every homotopy sphere is zero in the corrected bordism
group: it has order at most two, maps to zero in the torsion-free
group, and the kernel has no $2$-torsion. Thus Proposition~4.1 and
Theorem~A remain valid with the corrected construction. In particular,
the absorption of a homotopy eight-sphere by $\mathbb H\mathbb P^2$
used in statements of the paper is unchanged.

Extent of checking.
Two independent model readers, both GPT-6 Astra (OpenAI), ChatGPT Pro
mode, read the cited original pages and separately recomputed the
homotopy exact sequences, generator comparison and corrected odd-$d$
bordism argument. One read the complete journal article; the other read
pp.~177--180 and 184--187, including a visual check of p.~185.
The second reader also visually checked Milnor's original table
MilnorSpin1963SourceNote (pp. 201--202), which states
$\Omega^{Spin}_8\cong\mathbb Z^2$ and explicitly omits the proof of that
coefficient computation. This confirms the stated coefficient used in the
$m=4$ case; its computation has not been reconstructed here. Giambalvo's
original $\Omega_{16}^{BO\langle8\rangle}$ computation and the original
homotopy-sphere group computations remain unchecked retained inputs.
No human expert review is recorded.
~~~~

**Scope**  
Printed as subsection 23.1 on p. 188 of Paper V (v7).

**Attribution**

~~~~text
The note states its own check: Two independent model readers, both GPT-6 Astra (OpenAI), ChatGPT Pro
mode, read the cited original pages and separately recomputed the
homotopy exact sequences, generator comparison and corrected odd-$d$
bordism argument. One read the complete journal article; the other read
pp.~177--180 and 184--187, including a visual check of p.~185.
The second reader also visually checked Milnor's original table
\cite[pp.~201--202]{MilnorSpin1963SourceNote}, which states
$\Omega^{Spin}_8\cong\mathbb Z^2$ and explicitly omits the proof of that
coefficient computation. This confirms the stated coefficient used in the
$m=4$ case; its computation has not been reconstructed here. Giambalvo's
original $\Omega_{16}^{BO\langle8\rangle}$ computation and the original
homotopy-sphere group computations remain unchecked retained inputs.
No human expert review is recorded.
~~~~

[Source](../../SOURCES.md#src-4c3f29914f5977) · V-KRAMER-STOLZ · [Original passage or record](https://github.com/KokunoYumeto/s6-complex-structure-workbench/blob/7b15214d0b649d1c3dea5de25d8b7196c4f86144/papers/V/v7/S6_series_V.pdf)
