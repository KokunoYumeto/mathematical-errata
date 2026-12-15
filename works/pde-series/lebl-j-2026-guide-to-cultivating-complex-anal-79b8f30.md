# Lebl, J. (2026). Guide to cultivating complex analysis: Working the complex field (Version 1.10, November 5).

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## PDE9-S9_FL218_LEBL_03

**Documented** · overstated nowhere-continuity conclusion

Printed/physical 192, Exercise 7.4.13(c), with the natural extended-real topology explicitly named in part (b).

*Version*  
03

**Reading or claim**

~~~~text
For a dense sequence \((p_n)\) in a bounded open set, the exercise asserts that \(f(z)=\sum_{n=1}^{\infty}2^{-n}\log|z-p_n|\) is nowhere continuous.
~~~~

**Correction or proposal**

~~~~text
Under the stated natural extended-real topology, say that \(f\) is discontinuous at every finite-value point and continuous on \(f^{-1}(-\infty)\), which includes the dense sequence.
~~~~

**Evidence**

~~~~text
At any listed pole \(p_j\), boundedness of the domain gives a constant \(M\) with \(f(z)\le M+2^{-j}\log|z-p_j|\). Hence \(f(z)\to-\infty=f(p_j)\), which is continuity in the natural extended-real topology explicitly used in part (b). More generally upper semicontinuity gives continuity at every value \(-\infty\). Dense poles force discontinuity at every finite-value point. Thus part (c) must distinguish the two sets; the source claim of nowhere continuity is false in its stated topology. Reviewer check: In the natural topology on \(\mathbb R\cup\{-\infty\}\) used by the preceding part, every upper semicontinuous function is continuous at a point where its value is \(-\infty\). More directly, at \(p_j\) the other summands are uniformly bounded above because the domain is bounded, so \(f(z)\leq C+2^{-j}\log|z-p_j|\to-\infty=f(p_j)\). Thus every \(p_j\) is a continuity point. The finite-value points are discontinuity points because the dense sequence has value \(-\infty\). The logarithmic singularities have uniformly bounded integrals on bounded compact regions, so the sum is finite almost everywhere; this preserves the intended small exceptional set.
~~~~

**Scope**  
What still holds: This adjacent exercise is not used to prove any selected unit. The qualification is specifically about the natural extended-real topology, not a claim about a different convention for finite-valued continuity.

**Attribution**  
Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FL218\_LEBL\_03

## PDE9-S9_FR224_LEBL_01

**Documented** · Missing exclusion of the identically zero function

Printed/physical131, Exercise5.2.25, with the meromorphic-map convention on130.

*Version*  
06

**Reading or claim**

~~~~text
The exercise states that a holomorphic map \(f:\mathbb C_\infty\to\mathbb C_\infty\) has only finitely many zeros.
~~~~

**Correction or proposal**

~~~~text
Assume that \(f\) is not identically zero; together with the stated exclusion of the identically infinite function this gives the intended finite-zero/pole assertion. The stronger assumption that \(f\) is nonconstant also suffices.
~~~~

**Evidence**

~~~~text
The constant map \(f\equiv0\) is holomorphic and has every point as a zero. The preceding convention excludes the identically infinite meromorphic function, but does not exclude0. The needed nonzero hypothesis is present in the factorization arguments used by the selected originals.
~~~~

**Scope**  
What still holds: The intended human construction and the selected original mathematics remain valid after this bounded local correction. No selected-original error is inferred.

**Attribution**  
Check events recorded: targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FR224\_LEBL\_01
