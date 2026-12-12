# Fractional Laplacians on domains, a development of Hörmander’s theory of μ-transmission pseudodifferential operators

Gerd Grubb

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 reported

## OA-S87

**Reported** · Source reading

Boundary cutoffs and a logarithm branch · pp. 14–15

*Version*  
2015 · arXiv:1310.0951v5

**Reading or claim**

~~~~text
Boundary cutoffs and a logarithm branch
~~~~

**Evidence**

~~~~text
Gerd Grubb, *Fractional Laplacians on domains*, arXiv:1310.0951v5, §2, Definition 2.1 and its justification spanning pp. 14–15, Remark 2.2, p. 15, (2.3)–(2.5). The primary predecessor is Lars Hörmander, *Seminar notes on pseudo-differential operators and boundary problems*, IAS Princeton 1965–66, extant chapter II in Gerd Grubb's transcription made available by Lund University. §2.1 p. 7 has the same cutoff equality and p. 9 has the same description of a complex-power branch. Both were independently compared with the 2014 text. The manuscript is a transcription supplied by the author's family, not a later reprint of the published volume.

* In reducing the degree of a boundary-supported power by normal differentiation, denote the primitive of the given input u by F(t,z)=∫₀ᵗu(s,z)ds on t>0. If U=χF, differentiation gives ∂ₜU=u+(∂ₜχ)F when χ is one near supp u. The printed equality u=∂ₜU loses this cutoff error. Take dimension one, the parameter in the proof equal to 1, and a nonnegative nonzero bump u supported in (1,2). Take χ=1 on [1,2], varying on (3,4). On that interval F=∫u>0 while u=0 and ∂ₜU=χ′∫u is nonzero somewhere. The extra summand belongs to E_μ since F=t^μV with V smooth, so u=∂ₜU−(∂ₜχ)F proves the asserted linear-span inclusion. Near each boundary point the extra summand vanishes locally: either χ is constant there or u vanishes there and F=0 on sufficiently short normal segments.
* For a complex exponent a, the positive real axis fixes the real logarithm, so the corresponding value at r>0 equals exp(a log r). Positivity of the value holds in general only for real a. Taking a=i, r=exp(π/2) yields i. The intended definition is logarithm with argument zero there; the two negative-ray boundary values have phases exp(±πia) and (2.3)–(2.5) then apply as printed.

Principal locators: https://arxiv.org/pdf/1310.0951v5 and https://lup.lub.lu.se/search/files/42232915/Lars_Hormander_Seminar_Notes_IAS_1965_66.pdf . No source images are included in this note.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S87 · [Original passage or record](https://arxiv.org/abs/1310.0951v5)

## OA-S93

**Reported** · Source reading

Higher normal traces, right inverses and a Schwartz multiplier · pp. 6–7

*Version*  
2015 · arXiv:1310.0951v5

**Reading or claim**

~~~~text
Higher normal traces, right inverses and a Schwartz multiplier
~~~~

**Evidence**

~~~~text
Fractional Laplacians on domains, arXiv:1310.0951v5, pp. 6–7. The two cited PDF pages were read as page images. This note identifies that version.

1. The displayed Besov norm before (1.6) has the second centered difference at x,y and their midpoint. Its denominator should be |x−y|^(n+ps). The printed |x+y|^(n+ps) is singular on the antidiagonal instead. Take a nonnegative, even, smooth compactly supported f equal to 1 near ±a for a≠0 and equal to zero near zero. For x close to a and y close to −x the numerator is bounded below. The integral of |x+y|^(−n−ps) over the resulting y-ball is infinite for each such x. The usual difference denominator follows by h=(x−y)/2 and z=(x+y)/2.
2. The sentence before (1.6) prints a derivative trace γ_j with range exponent s−1/p and threshold s>1/p independently of j. They are s−j−1/p and s>j+1/p. For a quick failure take n=1, p=2, s=1, j=1 and u_ε(t)=εψ(t/ε), where ψ is smooth compactly supported and ψ′(0)=1. Its H¹ restriction norm is at most C√ε whereas γ₁u_ε(0)=−i. The first trace j=0 is valid as written.
3. Formula (1.6) includes the j cost in its list of target spaces, but prints the joint threshold s>M−1/p. For derivatives 0,…,M−1 the threshold is s>M−1+1/p; see also the lower threshold in (1.8) on the next page. For instance p=3/2, M=1 and s=1/2 satisfy the displayed hypothesis. Choose a smooth compactly supported ψ with ψ(0)=1, on the real line, and take ψ(t/ε). Its L^{3/2} norm is O(ε^{2/3}) and W^{1,3/2} norm is O(ε^{−1/3}); interpolation into H^{1/2}_{3/2} gives O(ε^{1/6}), while its proposed trace is one. When p=2, as in the present corpus rows, both joint thresholds equal M−1/2.
4. Page 7 first describes a right inverse to the entire trace column. Its particular polynomial–exponential columns in (1.7) have diagonal traces equal to the identity, but nonzero traces below the diagonal. For M=2 choose φ₀ nonzero Schwartz and φ₁=0. The first symbol gives e^{−[ξ′]t}φ̂₀, so the second trace of this chosen lift has transform i[ξ′]φ̂₀ instead of zero, in the convention D_n=−i∂_n. For any finite M, a lower triangular tangential multiplier system with identity diagonal is invertible by finite back-substitution. Use the columns on the adjusted boundary data to obtain a true right inverse. For M=1 the given Poisson operator and exact allowed replacement [ξ′]→⟨ξ′⟩ work directly.

Distributions and Operators, revised author chapter 9, Theorem 9.3, p. 224. A rendering of the author’s PDF at https://web.math.ku.dk/~grubb/dist9n.pdf#page=6 verified the line in the proof. For n≥2 the factor exp(−⟨ξ′⟩x_n) alone is not jointly Schwartz on the closed half-space in (ξ′,x_n). At x_n=1/⟨ξ′⟩ and |ξ′|→∞, it equals e⁻¹. After multiplication by the boundary Schwartz transform φ̂, all tangential Schwartz weights are absorbed by φ̂ and its derivatives. Normal derivatives add powers of ⟨ξ′⟩. Tangential derivatives introduce polynomial factors in x_n and derivatives of ⟨ξ′⟩; normal polynomial weights are bounded against exp(−x_n/2), since ⟨ξ′⟩≥1. Thus precisely the product needed in the theorem is Schwartz. Its formula (9.16), trace identity and Sobolev conclusions remain valid.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S93 · [Original passage or record](https://arxiv.org/abs/1310.0951v5)

## OA-S89

**Reported** · Source reading

Lemma 2.3, p. 16

*Version*  
2015 · arXiv:1310.0951v5

**Reading or claim**

~~~~text
Fourier truncations and the degree-minus-two logarithm
~~~~

**Evidence**

~~~~text
In the proof of Lemma 2.3, p. 16, the Taylor polynomial through the fixed index N comes with the remainder R_N. The next Fourier equality retains this same remainder and prints an infinite sum. The upper index in this equality is N. Indeed choose v such that exp(t)v(t) has a nonzero (N+1)st Taylor coefficient and all higher coefficients zero near t=0 (multiply t^{N+1}exp(−t) by an interior-neighborhood cutoff equal to 1 at zero). With the finite expansion that coefficient belongs to R_N; adding its Fourier contribution a second time changes the equality. The estimate (2.6) follows from the finite equality for every N after choosing extra terms as in the proof. The identical pair of upper limits occurs in the proof of Princeton Lemma 2.1.1, p. 8. Grubb Remark 2.4 on the same p. 16 also refers to the proof of Lemma 2.1; the intended lemma is 2.3. The corresponding Princeton citation on p. 9 correctly says Lemma 2.1.1.

For Lemma 2.7, p. 18, the exact degree-minus-two model is a purely imaginary odd-transform contribution. The positive-frequency and negative-frequency integrands have opposite signs, giving 2i∫₁^∞τ⁻²sin(tτ)dτ. Substitution s=tτ gives 2it∫ₜ^∞s⁻²sin(s)ds, with lower endpoint t. Subtraction of s from sin(s) on (0,1) shows the result is −2it log t plus a smooth function on the closed positive side. This proves the lemma’s claimed nonzero multiple of t log t. The displayed equality omits i and prints 1/t; the following sentence's log(1/t) is the singularity only of the inner, correctly rescaled integral. The same errors occur in the proof of Princeton Lemma 2.2.2 p. 12.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S89 · [Original passage or record](https://arxiv.org/abs/1310.0951v5)
