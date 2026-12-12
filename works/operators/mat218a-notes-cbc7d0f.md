# MAT218A Notes

James Bremer

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 reported

## OA-S99

**Reported** · Source reading

Recovery of the normal derivative and the regularity of lower-order coefficients · pp. 113–115

*Version*  
2017

**Reading or claim**

~~~~text
Recovery of the normal derivative and the regularity of lower-order coefficients
~~~~

**Evidence**

~~~~text
James Bremer, MAT218A Notes, 10 December 2017, §§5.2–5.3, pp. 113–115. Theorem 104 states the C¹,¹ Dirichlet H² estimate (799), with real uniformly elliptic principal coefficients. The printed displays on the next pages need the following changes.

1. Solving (803) for the pure normal derivative does not give (804). Write d₀=d−∂ᵢbⁱ and c₀ⁱ=−∂ⱼaʲⁱ+cⁱ−bⁱ. The solution of the displayed equation is
   ∂ₙ²u = (aⁿⁿ)⁻¹[−f −∑_{(i,j)≠(n,n)}aⁱʲ∂ᵢ∂ⱼu +∑ᵢc₀ⁱ∂ᵢu+d₀u].
   The lower ellipticity constant λ can bound the reciprocal in an inequality. Equation (804) uses λ in the equality, reverses signs, and its principal sum omits the ordered mixed pairs with i=n and j<n. Already for –u″=f on (−1,1), u=1−x², f=2, λ=1, it gives u″=+2. The correct recovery yields the stated H² bound.
2. The first bound in (807) drops Lφ from the actual right-hand side f−Lφ in (805). On returning to v=u+φ, the triangle inequality also costs ‖φ‖_{H²}, rather than ‖φ‖₂ in the first line of (808). For the unit disk and L=−Δ, take the harmonic vₖ(z)=zᵏ, f=0, and choose the harmonic lift φₖ=vₖ of gₖ(e^{it})=e^{ikt}. Its H² norm is controlled by the H^{3/2} norm of gₖ. But the first line of (808) would imply ‖vₖ‖_{H²}≤2C′‖vₖ‖₂ for all k, whereas ‖∂ₓ²vₖ‖₂/‖vₖ‖₂ grows quadratically. Using ‖Lφ‖₂≤C‖φ‖_{H²}≤C′‖g‖_{H^{3/2}} repairs the final estimate (808). Equation (812), p. 115, must use ‖f‖₂, as in (809), since f is only given in L². The boundary mapping described after (813) is (L,trace).
3. In §5.3, hypotheses c,d∈C^{k−1} do not imply (817) with an L² forcing term. For k=1 and 0<α≤1/2 on (−1,1), take u=1+|x|^{2+α}, A=−∂²+d with d=u″/u continuous. Then Au=0 and the boundary datum is the smooth value 2 on each endpoint. Yet |u‴| is proportional to |x|^{α−1} off zero and is not square-integrable there, so even local H³ fails. The proof works with bounded weak derivatives through order k on the exterior lower-order coefficients, e.g. with c,d∈C^{k−1,1}.

Source: https://www.math.toronto.edu/bremer/pdenotes.pdf
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S99

## OA-S116

**Reported** · Source reading

The one-dimensional case in a Sobolev proof of Poincaré’s inequality · pp. 76–77

*Version*  
2017

**Reading or claim**

~~~~text
The one-dimensional case in a Sobolev proof of Poincaré’s inequality
~~~~

**Evidence**

~~~~text
James Bremer, *MAT218A Notes*, author’s second draft of 10 December 2017, University of Toronto Department of Mathematics, https://www.math.toronto.edu/bremer/pdenotes.pdf . Section 3.8, Theorem 83 (499), pp. 76–77 (Poincaré inequality on W₀¹,ᵖ for bounded open sets). Printed p. 77 directly after (502) invokes for p≥n a previous case for an exponent satisfying 1≤p₀<n. Dimension n=1 has no such exponent. Enclose the open set in an interval of length ℓ. For a test function extended by zero, the fundamental theorem of calculus and Hölder give |u(x)|≤ℓ^(1−1/p)‖u′‖ₚ, hence ‖u‖ₚ≤ℓ‖u′‖ₚ. Test-function density extends this to W₀¹,ᵖ and proves the missing case, including p=1 (the theorem prescribes 1≤p<∞). The boundedness assumption in the neighboring Theorem 84 is supplied by the definition of “domain with C^(k,α) boundary” in §2.9 p. 38.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S116
