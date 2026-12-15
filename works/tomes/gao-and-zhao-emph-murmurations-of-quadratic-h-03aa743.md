# Gao and Zhao, \\emph{Murmurations of Quadratic Hecke \\(L\\)-functions of the Gaussian Field} \\cite{AnalyticGaoZhao2026}

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented

## T3B-sf-gao-zhao-fixed-transform

**Documented** · Misprint (the extraneous parameter in the fixed transform identity).

Equation~(3.13), p.~7; compare (3.12) and the definition of \\(T\\)

*Version*  
arXiv:2607.20853v1, 23 July 2026

**Reading or claim**

~~~~text
The left side retains the asymptotic parameter \(X\) inside the square root, while the right side is the fixed transform \(T(1,\mathrm Nl,y)\).
~~~~

**Correction or proposal**

~~~~text
Read (3.13) with \(X=1\). The final argument of Theorem~1.1 remains \(\mathrm Nk/(\sqrt{2y}\,\mathrm Nl)\).
~~~~

**Evidence**

~~~~text
At this stage the asymptotic parameter has already been removed. The surrounding equation~(3.12), the definition of \(T\), and the subsequent Poisson expression all use the fixed transform.
~~~~

**Scope**

~~~~text
What still holds: The Gaussian-lattice theorem, its averaging measure and endpoint limits are retained with the stated local qualification. The complete current proof is at Corollary~\ref{cor:alp-gaussian-quadratic-murmuration}, p.~\pageref{cor:alp-gaussian-quadratic-murmuration}, with proof on p.~\pageref{cor:alp-gaussian-quadratic-murmuration:proof}. No rational-parameter or infinite-order angular-character conclusion follows.
~~~~

**Attribution**  
The per-statement events add no independent proof or status credit; a separate effort setting is not recorded. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-b177ec7b6f52ee) · sf:gao-zhao-fixed-transform

## T3B-sf-gao-zhao-dyadic-conductor

**Documented** · Misprint (the omitted fixed dyadic factor in the conductor description).

Section~2.1 and the sentence before equation~(3.5), p.~3

*Version*  
arXiv:2607.20853v1, 23 July 2026

**Reading or claim**

~~~~text
The conductor is abbreviated as dividing \(c\), although Section~2.1 gives a modulus containing a fixed power of \(\lambda=1+i\).
~~~~

**Correction or proposal**

~~~~text
Retain the bounded power of \(1+i\) in the conductor. Its fixed size does not change the parameter exponent. All relevant nonprincipal characters here have finite order; the principal prime estimate concerns \(\zeta_K\).
~~~~

**Evidence**

~~~~text
The quadratic characters in the large-square and nonsquare-frequency steps retain the fixed dyadic modulus. For \((c,\lambda)=1\), the odd \(\lambda\)-valuation of \(i\lambda^5c\) ensures that the former quadratic character is nontrivial. The inherited source qualification does not import a uniform conductor-dividing-\((c)\)-alone assertion.
~~~~

**Scope**

~~~~text
What still holds: The Gaussian-lattice theorem, its averaging measure and endpoint limits are retained with the stated local qualification. The complete current proof is at Corollary~\ref{cor:alp-gaussian-quadratic-murmuration}, p.~\pageref{cor:alp-gaussian-quadratic-murmuration}, with proof on p.~\pageref{cor:alp-gaussian-quadratic-murmuration:proof}. No rational-parameter or infinite-order angular-character conclusion follows.
~~~~

**Attribution**  
The per-statement events add no independent proof or status credit; a separate effort setting is not recorded. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-b177ec7b6f52ee) · sf:gao-zhao-dyadic-conductor

## T3B-sf-gao-zhao-residue-factor

**Documented** · Misprint (the extra factor in the intermediate residue expression).

Section~3.4, equations~(3.23)--(3.31), especially the middle expression of (3.30), p.~9

*Version*  
arXiv:2607.20853v1, 23 July 2026

**Reading or claim**

~~~~text
The middle expression of (3.30) has an additional factor \(2\pi/6\) alongside \(\pi/(3\zeta_K(2))\).
~~~~

**Correction or proposal**

~~~~text
Remove the extra \(2\pi/6\). The final expression already printed in (3.30) then agrees with the residue and cancels the preceding constant. The remaining contour at \(\operatorname{Re}s=3/2\) has factor \(y^{1/2-3/8}=y^{1/8}\).
~~~~

**Evidence**

~~~~text
In the source notation, \[ B(s)=\frac{1-2^{-s}}{1-2^{-s-1}}\frac{\zeta_K(s)}{\zeta_K(s+1)}, \qquad \operatorname*{Res}_{s=1}B(s)=\frac{\pi}{6\zeta_K(2)}. \] Consequently \(\operatorname*{Res}_{s=2}B(s/2)=\pi/(3\zeta_K(2))\). The scaling factors in (3.23) multiply to \(\sqrt{2y}(\sqrt{y/2})^{-1}=2\), giving the residue contribution \[ \frac{2\pi\widehat\Phi(2)}{3\zeta_K(2)} =\frac{\widetilde\Phi(0)}{3\zeta_K(2)}, \qquad \widehat\Phi(2)=\frac{\widetilde\Phi(0)}{2\pi}. \] The relevant pole belongs to \(B(s/2)\); the smoothing Mellin transform \(\widehat\Phi(s)\) is holomorphic at \(s=2\).
~~~~

**Scope**

~~~~text
What still holds: The Gaussian-lattice theorem, its averaging measure and endpoint limits are retained with the stated local qualification. The complete current proof is at Corollary~\ref{cor:alp-gaussian-quadratic-murmuration}, p.~\pageref{cor:alp-gaussian-quadratic-murmuration}, with proof on p.~\pageref{cor:alp-gaussian-quadratic-murmuration:proof}. No rational-parameter or infinite-order angular-character conclusion follows.
~~~~

**Attribution**  
The per-statement events add no independent proof or status credit; a separate effort setting is not recorded. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-b177ec7b6f52ee) · sf:gao-zhao-residue-factor
