# Theory of Operator Algebras II

Masamichi Takesaki

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

17 reported

## OA-S61

**Reported** · Source reading

Affiliation and the commutant in the last line of a proof · printed p. 7

*Version*  
2003

**Reading or claim**

~~~~text
Affiliation and the commutant in the last line of a proof
~~~~

**Evidence**

~~~~text
Takesaki II, VI.§1, Lemma 1.11, printed p. 7. The lemma correctly tests affiliation with M by commutation on the domain with a σ-weakly dense star subalgebra of M′. Its proof extends this commutation to M′ and then identifies the algebra of affiliation as M′ in its final line. The conclusion there must be affiliation with M. For M=B(ℂ²), a nonscalar diagonal matrix commutes with its scalar commutant but does not commute with all of M. It is affiliated with M and fails the commutation test for affiliation with M′.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S61 · [Original passage or record](https://doi.org/10.1007/978-3-662-10451-4)

## OA-S05

**Reported** · Source reading

Appendix A.6(ii), pp. 469–470

*Version*  
2003

**Reading or claim**

~~~~text
Strong limits of resolvents need not be resolvents
~~~~

**Evidence**

~~~~text
Takesaki (2003, Volume II), Appendix A.6(ii), p. 469. The printed implication assumes only strong convergence of the resolvents at one point in each open half-plane.

Counterexample. Let \(H_n=nI\) on a nonzero Hilbert space. For every fixed nonreal \(z\),
\[
(H_n-zI)^{-1}=(n-z)^{-1}I\longrightarrow0
\]
in operator norm. Thus both assumed resolvent limits exist. If the asserted self-adjoint limit \(H\) existed, its resolvent \((H-zI)^{-1}\) would be zero. A resolvent is an inverse and is injective, so this is impossible on a nonzero space. The statement therefore needs a condition preventing the limit resolvent from acquiring a kernel; existence of the two limits alone does not suffice. The printed proof passes from part (i) to part (iii), without proving (ii).

A separate sign in the same section. See formula (2), p. 470. For \(\operatorname{Im}\lambda>0\), the correct formula is
\[
(H-\lambda I)^{-1}=i\int_{-\infty}^{0}e^{-i\lambda t}e^{itH}\,dt.
\]
The printed coefficient \(1/i\) has the opposite sign. Indeed, for real \(u\), direct integration gives
\[
\int_{-\infty}^{0}e^{i(u-\lambda)t}\,dt
=\frac{1}{i(u-\lambda)}.
\]
Multiplication by \(i\) gives \((u-\lambda)^{-1}\), and the spectral calculus gives the operator formula. The integral converges in operator norm because \(e^{(\operatorname{Im}\lambda)t}\) is integrable on the negative half-line. Already \(H=0\), \(\lambda=i\) distinguishes the two signs: the resolvent is \(iI\), while the printed expression is \(-iI\).
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S05 · [Original passage or record](https://doi.org/10.1007/978-3-662-10451-4)

## OA-S49

**Reported** · Source reading

Closed ideals and compact Fourier support in the Arveson-spectrum argument · pp. 313–314

*Version*  
2003

**Reading or claim**

~~~~text
Closed ideals and compact Fourier support in the Arveson-spectrum argument
~~~~

**Evidence**

~~~~text
Takesaki II, XI.§1, Lemma 1.3(iii)–(v), pp. 313–314. The Fourier algebra is defined on p. 312; the compact-support notation is introduced in VII.§3, p. 65.

In (iii) the proof claims that all Fourier-algebra functions vanishing on a neighborhood of a compact set K form the smallest algebraic ideal with hull K. On the real line take K={0}. The compactly supported Fourier-algebra functions vanishing near zero form an ideal with precisely this hull: for each nonzero frequency take a smooth bump supported away from zero and nonzero at that frequency. Such a bump belongs to the Fourier algebra because its inverse Fourier transform is Schwartz. This ideal excludes the Schwartz function obtained by multiplying a Gaussian by a smooth function equal to zero on [−1,1] and one outside [−2,2]. That function vanishes near K and has noncompact support. The asserted algebraic minimum therefore fails even for nonempty compact K. What the proof needs is containment in the closed ideal I(x). To see it, first handle a compactly supported h vanishing on a neighborhood of K. At each point of its support there is an ideal element whose value is nonzero. Local division and finite patching put h in the ideal. For a general h vanishing near K, convolve its inverse transform with compact-spectrum approximate units in the L¹ norm, or multiply h in the Fourier algebra by those cutoff transforms. Each such product has compact support, still vanishes near K, and tends to h in norm. Closedness gives the required inclusion. Folland (1995), §4.6, Lemmas 4.60–4.62 and Corollary 4.68, pp. 112–115, supplies the relevant steps.

In (iv) the proof calls J, the compactly supported Fourier-algebra functions supported inside V, a closed ideal. For V=ℝ it is dense: approximate the two square-root factors of an L¹ function in L² by inverse transforms of compactly supported functions, and multiply the approximants. The Gaussian shows that the ideal is proper. The proof only needs its hull and density of the indicated sum of ideals. One may use the norm closure throughout, since evaluation and the tested coefficient are continuous. The existence of local plateaux proves the stated hull for J itself and for its closure.

In (v) nonzero membership in the weak-star closed subspace generated inside U only forces the spectrum into the closure of U. For example, let the real line act by diagonal characters on the dual Banach space ℓ∞ indexed by n≥2, with frequencies 1/n. Choose the sign of the action so the integrated multiplier at the nth coordinate is f(1/n). In U=(0,1) finitely many of these coordinates can be retained by smooth Fourier cutoffs supported in U. Thus the all-ones vector, the weak-star limit of its finite truncations, belongs to the indicated subspace. Its annihilator consists precisely of the functions vanishing at every 1/n. The spectrum includes zero by continuity and is their closure, since bumps separate every point outside the closure. The positive formulation of (v) is valid: inside a given neighborhood choose a smaller open neighborhood whose closure lies in it, then apply (iv) with that closure. A nonzero vector has nonempty spectrum, by the empty-hull theorem and nondegeneracy in (i). These repairs preserve the spectral characterizations.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S49 · [Original passage or record](https://doi.org/10.1007/978-3-662-10451-4)

## OA-S144

**Reported** · Source reading

Horizontal Fourier decay in the modular contour shift · printed p. 373

*Version*  
2003

**Reading or claim**

~~~~text
Horizontal Fourier decay in the modular contour shift
~~~~

**Evidence**

~~~~text
Takesaki2003II; ConnesTakesaki1977Flow, 2003 XII §1 Lemma 1.8(ii), printed p. 373 middle paragraph, and 1977 II §5 Lemma 5.2, p. 515; official 1978 corrections pp. 653–654. The contour-shift integrand is said to decay exponentially along horizontal lines for arbitrary compactly supported smooth g. Set x=a=1 and take p=0 so the modular factor is constant one. At height zero the Fourier transform of any nonzero compact smooth bump cannot obey O(exp(−c|s|)): inverse Fourier integration would give a holomorphic extension of g to a nonempty strip, incompatible with vanishing on an open real interval. Repeated integration by parts gives uniform decay of all polynomial orders on a fixed horizontal strip, which suffices to remove the vertical sides. The official erratum fixes the strip sign, not the decay adjective.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S144 · [Original passage or record](https://doi.org/10.1007/978-3-662-10451-4)

## OA-S124

**Reported** · Source reading

Parameter sign in the proof of Takesaki II, Lemma 1.20 · printed p. 14

*Version*  
2003

**Reading or claim**

~~~~text
Parameter sign in the proof of Takesaki II, Lemma 1.20
~~~~

**Evidence**

~~~~text
For a fixed real s, the proof of Lemma 1.20 on printed p. 14 of Takesaki II, VI.§1, uses a positive sign in the parameter exponential while (36) and the two boundary integrals on p. 15 use a negative sign. Use exp(−isα) in the meromorphic integrand on p. 14. At α=t+ir its modulus is exp(sr), uniformly bounded as r ranges over the closed half-height strip. The residue at zero is unchanged. Shifting the top and bottom edges then gives the coefficients exp(±s/2) in (36). For the scalar group u(t)=exp(iat), the net oscillation must depend on a−s, as one can test with a=s≠0. The printed lemma statement, (37), and the identity in Lemma 1.21 are correct. In particular p. 15 already uses the two-sided spectral cutoff E(r)−E(1/r), which leaves a bounded logarithm on its range. Both original printed pages were compared.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S124 · [Original passage or record](https://doi.org/10.1007/978-3-662-10451-4)

## OA-S118

**Reported** · Source reading

The Fourier shear and the repeated character on printed page 77 · p. 77

*Version*  
2003

**Reading or claim**

~~~~text
The Fourier shear and the repeated character on printed page 77
~~~~

**Evidence**

~~~~text
Takesaki II, VII.§3, proof of Theorem 3.16, p. 77, equations (35)–(37). Equation (12), p. 68, sends an input at (g,h) to its value at (g,gh). With the forward Fourier transform in (30) p. 74, set k=gh in the second integral. Its character q(h) splits as q(k)q(g)⁻¹, so the transformed shear sends Φ(p,q) to Φ(p−q,q). Equation (37) prints a plus. On the three-element cyclic group take p=0, q=1 and a function supported at (−1,1) to distinguish the signs. The conjugated multiplier T*(m(r)⊗1)T still acts by r(p+q). In the same proof of (ii), the two identical character labels p inside the integral should instead be q and p, giving the printed value at p+q. Distinct characters on the three-element group distinguish the two integrands.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S118 · [Original passage or record](https://doi.org/10.1007/978-3-662-10451-4)

## OA-S38

**Reported** · Source reading

The band-vector argument in the strip-domain proof needs conjugation · printed p. 22

*Version*  
2003

**Reading or claim**

~~~~text
The band-vector argument in the strip-domain proof needs conjugation
~~~~

**Evidence**

~~~~text
Takesaki (2003), Volume II, VI.2, Lemma 2.3, statement beginning on printed p. 22 and proof on p. 23.

The band-vector map is defined by \(\eta(\zeta)=H^{i\zeta}\eta\). The forward scalar-test chain correctly reaches \((\xi\mid H^{-i\overline\omega}\eta)\), but its final conjugated pairing evaluates the map at \(-i\omega\). The correct argument is \(-\overline\omega\). Indeed,
\[
\overline{(\eta(-\overline\omega)\mid\xi)}
=(\xi\mid H^{-i\overline\omega}\eta).
\]
With the inner product linear in the first variable, the conjugation of this antiholomorphic argument gives the holomorphic scalar test needed by the proof.

The one-dimensional test \(H=eI\), \(\xi=\eta=1\), \(\alpha=1\), \(\omega=-i/2\) distinguishes the two expressions: the left side of the printed chain is \(e^{1/2}\), whereas its printed final term is \(e^{i/2}\). The corrected argument gives \(e^{1/2}\). Thus this is a printed substitution typo, not an OCR ambiguity. The lemma's statement remains valid.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S38 · [Original passage or record](https://doi.org/10.1007/978-3-662-10451-4)

## OA-S142

**Reported** · Source reading

The finite forward telescope in Takesaki’s off-axis approximation · p. 375

*Version*  
2003

**Reading or claim**

~~~~text
The finite forward telescope in Takesaki’s off-axis approximation
~~~~

**Evidence**

~~~~text
Takesaki2003II, XII §1 Lemma 1.9 proof p. 375 following (13), original printed image. The single forward telescope is claimed to equal the off-axis input exactly for large n. Even convergence fails on positive support for T=eᵖ shift(q−p). The supposed remainder Tⁿ⁺¹f is nonzero for every nonzero f and every finite n because T is injective. Split f at p=0, use positive powers on p<0 and negative powers on p>0, then polynomial growth of derivatives and support weights is dominated by exponential decay in every Schwartz seminorm.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S142 · [Original passage or record](https://doi.org/10.1007/978-3-662-10451-4)

## OA-S73

**Reported** · Source reading

The inverse coordinate in the resolvent-circle cutoff · p. 469

*Version*  
2003

**Reading or claim**

~~~~text
The inverse coordinate in the resolvent-circle cutoff
~~~~

**Evidence**

~~~~text
Takesaki II, Appendix A.6, proof of (i), p. 469, and III, Appendix A.6, proof of (i), p. 501. With μ=(λ₀−x)⁻¹, solving for real x gives x=λ₀−1/μ. Both printed pages use λ₀+1/μ in the function on the circle. For λ₀=i and x=0, their expression is 2i, where a function given only on ℝ need not have a value. The correct cutoff on this choice of circle is g(μ)=(fφ)(λ₀−1/μ) for μ≠0, with g(0)=0. Compact support of φ gives continuity at zero. This recovers the bounded continuous spectral calculus limit. The separate failed existence assertion A.6(ii) was recorded in S05.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S73 · [Original passage or record](https://doi.org/10.1007/978-3-662-10451-4)

## OA-S25

**Reported** · Source reading

The negative-parameter Laplace resolvent needs a minus sign · pp. 325–326

*Version*  
2003

**Reading or claim**

~~~~text
The negative-parameter Laplace resolvent needs a minus sign
~~~~

**Evidence**

~~~~text
Takesaki (2003), Volume II, XI.§1, Lemma 1.19, pp. 325–326. For a negative real parameter \(\lambda\), the final displayed integral is printed with a positive sign, although it is then identified with \((\lambda-\delta)^{-1}\).

For the trivial group \(\alpha_t=I\), the generator is \(\delta=0\). At \(\lambda=-1\), the printed integral is \(\int_0^\infty e^{-t}I\,dt=I\), whereas \((\lambda-\delta)^{-1}=-I\). The correct formula is
\[
(\lambda-\delta)^{-1}=-\int_0^\infty e^{\lambda t}\alpha_{-t}\,dt,
\qquad \lambda<0.
\]
Indeed the reversed group has generator \(-\delta\). Applying the positive-parameter formula to that group at \(-\lambda>0\) gives the inverse of \(-\lambda+\delta\); multiplication by −1 gives the displayed correction. The same argument applies to the two complex half-planes for a uniformly bounded group. The lemma's spectral conclusion remains valid. The group-resolvent proof derives both signs with the full generator domains and does not use the incorrectly signed integral.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S25 · [Original passage or record](https://doi.org/10.1007/978-3-662-10451-4)

## OA-S15

**Reported** · Source reading

The polar-cutoff bound needs a square root of the error · pp. 160–161

*Version*  
2003

**Reading or claim**

~~~~text
The polar-cutoff bound needs a square root of the error
~~~~

**Evidence**

~~~~text
Takesaki (2003), Vol.II, IX.§1, Corollary 1.23, pp. 160–161.

The hypothesis is
\[
\|[x,\xi_\varphi]\|
\leq\varepsilon\,\varphi(x^*x+xx^*)^{1/2}.
\]
The corollary's statement prints \(2\varepsilon\) as the corresponding coefficient for a nonzero polar cutoff. Its proof concludes \(2\sqrt{\varepsilon}\) on p. 161. The first intermediate equality on p. 160 also drops a factor4, which is restored in the next line.

The stronger printed coefficient \(2\varepsilon\) is false, even in a finite matrix algebra with a faithful functional. The idea is to use a diagonal matrix that changes slowly along a path. Its commutator is small compared with its weighted square norm, whereas every nonzero polar cutoff has a discrete jump.

Take \(M=M_{60}(\mathbb C)\) in its Hilbert–Schmidt standard form. Let \(S\) be the path shift, put \(d=2I+S+S^*\), and define \(\varphi(a)=\operatorname{Tr}(d^2a)\). The eigenvalues \(2+2\cos(k\pi/61)\), \(1\leq k\leq60\), are positive. Thus \(d=\xi_\varphi\) is a positive invertible standard-form vector and \(\varphi\) is faithful. Put
\[
x=\operatorname{diag}(i-30.5)_{i=1}^{60},
\qquad \varepsilon=\sqrt{2/3601}.
\]
Only the two adjacent diagonals of \([x,d]\) are nonzero, each with entries of modulus one. Hence
\[
\|[x,d]\|_2^2=2\cdot59=118.
\]
The diagonal entries of \(d^2\) are5 at the endpoints and6 elsewhere. Since \(\sum_{i=1}^{60}(i-30.5)^2=17995\),
\[
\varphi(2x^2)
=2\left(6\cdot17995-2\cdot29.5^2\right)
=212459=59\cdot3601.
\]
Consequently the hypothesis holds with equality.

Every nonzero polar cutoff \(v=\operatorname{sgn}(x)\,1_{(t,\infty)}(|x|)\), \(t>0\), is a nonconstant diagonal matrix with entries in \(\{-1,0,1\}\). At least one adjacent pair therefore differs by at least one, so \(\|[v,d]\|_2^2\geq2\). Moreover \(v^2\leq I\) and \(\operatorname{Tr}(d^2)=358\), giving
\[
\frac{\|[v,d]\|_2^2}{\varphi(v^*v+vv^*)}
\geq\frac{2}{716}=\frac1{358}
>\frac8{3601}=(2\varepsilon)^2.
\]
The denominator is positive because \(d\) is invertible and \(v\ne0\). Thus no nonzero cutoff satisfies the printed coefficient. Rescaling \(\varphi\) to a state multiplies both relevant squared quantities by the same factor and leaves the example unchanged. The cutoff proof uses the valid \(2\sqrt{\varepsilon}\) bound, with its averaging step and zero-weight case treated explicitly.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S15 · [Original passage or record](https://doi.org/10.1007/978-3-662-10451-4)

## OA-S23

**Reported** · Source reading

The scalar estimate in Lemma IX.1.24 omits its spectral parameter · p. 161

*Version*  
2003

**Reading or claim**

~~~~text
The scalar estimate in Lemma IX.1.24 omits its spectral parameter
~~~~

**Evidence**

~~~~text
Takesaki (2003), Volume II, IX.§1, Lemma 1.24 and its complete printed proof, p. 161. After replacing the positive spectral variable by its logarithm, the displayed numerator is printed as \(e^{it}-1\). It must be \(e^{i\lambda t}-1\). For example, with \(t=\pi\), the printed numerator is −2 while the denominator tends to zero as \(\lambda\to0\), so the printed quotient is not bounded on the stated plane.

The lemma itself is valid. The required elementary estimate is
\[
|e^{i\lambda t}-1|\leq4(1+|t|)|e^{\lambda/2}-1|,
\qquad \lambda,t\in\mathbb R.
\]
For \(\lambda\geq0\), use \(|e^{i\lambda t}-1|\leq|\lambda t|\) and \(e^{\lambda/2}-1\geq\lambda/2\). For \(\lambda<0\), put \(u=-\lambda/2\). If \(0<u\leq\log2\), then \(1-e^{-u}\geq u/2\), so the ratio of the two absolute values is at most \(4|t|\). If \(u\geq\log2\), the denominator is at least 1/2 and the numerator at most 2, giving the bound 4. At \(\lambda=0\), the quotient has the continuous value \(2it/(1+|t|)\). Spectral integration therefore proves the stated operator estimate, and the independent proof supplies the constant 4 explicitly.

This qualification concerns a missing parameter in the printed proof, separately from the incorrect constant in the preceding Corollary 1.23 recorded as S15.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S23 · [Original passage or record](https://doi.org/10.1007/978-3-662-10451-4)

## OA-S03

**Reported** · Source reading

Two errors in the printed proof of Stone's theorem · pp. 465–466

*Version*  
2003

**Reading or claim**

~~~~text
Two errors in the printed proof of Stone's theorem
~~~~

**Evidence**

~~~~text
Takesaki (2003), Volume II, Appendix A.3, pp. 465–466. 
The theorem itself is true.

With the source's definitions

\[
H_s=\frac{U(s)-I}{is},\qquad
T_\varepsilon=\frac1\varepsilon\int_0^\varepsilon U(t)\,dt,
\]

one has \(H_s^*=H_{-s}\), but

\[
T_\varepsilon^*
=\frac1\varepsilon\int_0^\varepsilon U(-t)\,dt
=T_{-\varepsilon}.
\]

The extra minus sign printed in the latter identity on p. 466 is incorrect. In particular, both sides of the correct identity converge strongly to the identity, whereas the printed right side would converge to minus the identity on a nonzero space.

Here is the repaired self-adjointness step. Define \(H\xi=\lim_{s\to0}H_s\xi\) wherever the limit exists. The preceding averaging argument gives a dense domain, closedness, \(T_\varepsilon H\subseteq H T_\varepsilon\), and \(H T_\varepsilon=H_\varepsilon\). The identities \(H_s^*=H_{-s}\) imply symmetry of \(H\) by taking pairings on its domain. For \(\eta\in D(H^*)\),

\[
T_\varepsilon^*H^*\eta
=(H T_\varepsilon)^*\eta
=H_\varepsilon^*\eta
=H_{-\varepsilon}\eta.
\]

Because \(T_\varepsilon^*\to I\) strongly, the right side tends to \(H^*\eta\). Replacing \(-\varepsilon\) by the variable tending to zero shows \(\eta\in D(H)\) and \(H\eta=H^*\eta\). Together with symmetry this proves \(H=H^*\).

The final derivative display on p. 466 also omits its evolving vectors. If \(V(t)=e^{itH}\), the correct formulas, for \(\xi\in D(H)\), are

\[
\frac{d}{dt}V(t)\xi=iH V(t)\xi,
\qquad
\frac{d}{dt}U(t)\xi=iH U(t)\xi.
\]

Their derivatives agree at zero; they cannot simply be replaced by the constant vector \(iH\xi\) at every time. To conclude equality, use invariance of \(D(H)\) and commutation of \(H\) with both groups. The strongly differentiable map

\[
t\longmapsto U(-t)V(t)\xi
\]

has derivative zero, by the product rule and these commutations. Its value at zero is \(\xi\). Hence \(U(t)\xi=V(t)\xi\) on the dense domain, and boundedness extends equality to the whole Hilbert space. This supplies the missing comparison without altering Stone's theorem. Bounded spectral bands still consist of entire vectors, as the ordinary uniformly convergent exponential series proves.

The spectral-power row uses the true spectral formula and independently proves its band estimates. It does not import either incorrect printed equality.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S03 · [Original passage or record](https://doi.org/10.1007/978-3-662-10451-4)

## OA-S13

**Reported** · Source reading

Two squared norms have unsquared spectral integrands · p. 156

*Version*  
2003

**Reading or claim**

~~~~text
Two squared norms have unsquared spectral integrands
~~~~

**Evidence**

~~~~text
Takesaki (2003), Vol.II, IX.§1, Proposition 1.20, display(24), p. 156, and the first scalar spectral-measure display on p. 157.

For a nonzero positive normal functional \(\varphi\), the displayed left side is a squared Hilbert norm. If the proposed formula used \(|f(s)-g(t)|\), the constant test \(f=1,g=0\) would force
\[
\mu(\mathbb R^2)=\|\xi_\varphi\|^2=\varphi(1).
\]
The test \(f=2,g=0\) would then give \(4\varphi(1)=2\varphi(1)\), which is impossible. The correct integrand is \(|f(s)-g(t)|^2\). The first display on p. 157 likewise needs \(|a(\omega)|^2\) in its scalar vector-measure identity. The next joint Borel display on that same page already contains the square and proves the intended classical statement.

The corrected identity is
\[
\|f(h)\xi_\varphi-\xi_\varphi g(k)\|^2
=\int_{\mathbb R^2}|f(s)-g(t)|^2\,d\mu(s,t).
\]
The related argument constructs the finite compactly supported Radon measure, checks the complex right-action convention and proves uniqueness by three indicator tests. Constant tests give the same conclusion by homogeneity. Zero and nonfaithful functionals remain allowed in the valid theorem; positive mass is needed only for the contradiction above.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S13 · [Original passage or record](https://doi.org/10.1007/978-3-662-10451-4)

## OA-S66

**Reported** · Source reading

VII §3, p. 87, Exercise 1(a)–(b)

*Version*  
2003

**Reading or claim**

~~~~text
Moving exceptional sets in a Radon–Nikodym cocycle
~~~~

**Evidence**

~~~~text
The exercise allows an arbitrary Borel representative χ(g,·) for each fixed g of the derivative determined by µ(gE)=∫_E χ(g,k)dµ(k). In (a) the cocycle identity holds for almost every k at each fixed pair, by uniqueness of Radon–Nikodym derivatives. The assertion χ(e,k)=1 for every k requires choosing that version. Changing its value at one point of Lebesgue-null mass already disproves the pointwise assertion.

Part (b) evaluates the representatives on moving sections and asserts an almost-everywhere constant function of k for each g. On the additive group ℝ take Lebesgue measure and let χ(s,t)=1+1_{s+t=2, t∈[0,1]}. This is positive and jointly Borel. Each s-section differs from 1 at at most one point, so the integral requirement and the per-pair a.e. cocycle hold, and χ(0,t)=1 even pointwise. However at g=2 the displayed ratio χ(2−k,k)/χ(−k,k) is 2 for k∈[0,1] and 1 off [0,1]. Thus averaging as proposed can give different values for the proposed f(2) with different sets V. Joint measurability alone does not fix this failure. A sufficient replacement is to assume or separately prove the existence of a jointly Borel, positive strict version satisfying the cocycle at every triple. With that choice the cocycle at (g,k⁻¹,k) gives exactly χ(g,e) for the ratio, independent of k, and f(g)=χ(g,e) gives χ(g,h)=f(gh)/f(h) pointwise. Integrating f⁻¹ against µ gives the invariant measure in (d) by the displayed Radon–Nikodym relation. The example refutes the exercise’s arbitrary-version implication, without refuting the existence of a suitable invariant measure.

Further uses of the assertion. Volume II pp. 87–88 use (b) to define f in (c)–(d); Problems 2–5 start with a left-invariant measure, while Problem 6 explicitly invokes the preceding sequence for the converse Haar-class/topology assertion. The construction of a faithful weighted Borel action uses that version exclusively to obtain exact operator identities on L². The Mackey–Weil argument constructs the locally compact topology via that faithful action and positive compact overlap, then proves equivalence to left Haar m by two Tonelli comparisons. None substitutes a moving parameter into a fixed-parameter exceptional set. Under the nonzero σ-finite standard Borel hypotheses this gives a full repair with independent justification: choose a Borel version h=dµ/dm that is finite and strictly positive everywhere, changing it to 1 on the exceptional Borel null set. The left invariance of m gives µ(gE)=∫_E h(gk)/h(k) dµ(k) for every g and Borel E. Hence the explicitly selected χ₀(g,k)=h(gk)/h(k) is jointly Borel, positive and strict and validates (a)–(d) for that version. Its quotient in (b) is exactly h(g)/h(e); the resulting f gives a constant multiple of Haar in (d). This repair uses the independent unit’s proof of the Haar-class theorem; it cannot serve as an independent proof of that theorem in Problem 6.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S66 · [Original passage or record](https://doi.org/10.1007/978-3-662-10451-4)

## OA-S123

**Reported** · Source reading

VIII §3, p. 106, displays (1) and (3)

*Version*  
2003

**Reading or claim**

~~~~text
The integral domain in the Radon–Nikodym example of Takesaki II, p. 106
~~~~

**Evidence**

~~~~text
Display (1) specifies the positive cone for the integral weight. Display (3) prints all bounded measurable functions as the domain of the analogous integral identity. With counting measure for both measures on ℤ, the bounded function f(n)=(−1)ⁿ has both positive and negative integrals infinite. Its integral is undefined. The weight identity holds for bounded nonnegative functions with extended nonnegative values, and for bounded complex functions absolutely integrable against the target. Monotone convergence also gives the extended identity for arbitrary nonnegative measurable f.

The target was initially introduced as another measure, with absolute continuity as the descent condition for the weight on the source L∞ quotient. If the derivative is meant to be finite almost everywhere, the target needs a corresponding finiteness assumption, for instance σ-finiteness. On a one-point probability space, a target that gives its single point infinite mass is absolutely continuous and can be represented only by the extended derivative +∞. For two σ-finite equivalent measures the derivative is finite and positive almost everywhere. The later faithful semifinite weight discussion has the additional hypotheses it needs.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S123 · [Original passage or record](https://doi.org/10.1007/978-3-662-10451-4)

## OA-S06

**Reported** · Source reading

Volume II, Appendix A.10–A.11, p. 477 and Volume III, p. 509

*Version*  
2003

**Reading or claim**

~~~~text
An increasing form limit needs a finite-energy domain
~~~~

**Evidence**

~~~~text
Takesaki (2003, Volume II), Appendix A.11, p. 477. The printed domain is the intersection of the individual square-root domains, assumed dense; the asserted limiting form is finite on that intersection.

Counterexample. Again take \(H_n=nI\) on a nonzero Hilbert space. Every square-root domain is the whole space, so their intersection is dense. But
\[
\lim_n\|H_n^{1/2}x\|^2=\lim_n n\|x\|^2=+\infty
\quad(x\ne0).
\]
No self-adjoint operator can have this square-root energy on the whole space. The finite-energy domain relevant to the usual monotone-form result is
\[
D=\left\{x\in\bigcap_nD(H_n^{1/2}):
             \sup_n\|H_n^{1/2}x\|^2<\infty\right\};
\]
it is this domain whose density must be checked. In the example it is \(\{0\}\). The source's proof begins by treating the limiting energy as a finite quadratic form on the larger intersection, which is exactly the missing justification. The unqualified printed statement is not used for the manuscript's sum-form arguments.

Adjacent domain typo. In the closing paragraph of A.10 on the same page, the first quantified vector must belong to \(D(H_2^{1/2})\), not the printed \(D(H_1^{1/2})\). The ensuing inequality bounds the first form by the second and proves membership in \(D(H_1^{1/2})\), as the order convention requires. This is a proof-line domain error; the order/resolvent equivalence itself is unchanged.

The same A.10 domain slip and A.11 unbounded-energy problem occur in Takesaki III, Appendix, p. 509. For the example Hₙ=nI all positive shifted resolvents converge to zero. With a general nondense finite-energy domain D, the limit is the resolvent on its closure K followed by the orthogonal projection onto K. This extends the source record for S06.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S06 · [Original passage or record](https://doi.org/10.1007/978-3-662-10451-4)
