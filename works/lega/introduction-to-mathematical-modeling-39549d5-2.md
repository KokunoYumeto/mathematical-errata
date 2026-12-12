# Introduction to Mathematical Modeling

Joceline Lega

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

37 editorial · 3 rejected

## O005-CORR-0072

**Editorial** · typography or wording

Ch. 7 Epidemiology · content.raw L47 · (REST: /wp-json/pressbooks/v2/chapters/57)

*Version*  
Edition examined 4 December 2026

**Reading or claim**

~~~~text
"only make biological sense if s and i remain positive"
~~~~

**Correction or proposal**

~~~~text
non-negative
~~~~

**Evidence**

~~~~text
The triangle 𝒯 uses ≥
~~~~

**Scope**  
Review of 4 December 2026 · style only · confidence high

[Source](../../SOURCES.md#src-124b6f5bb0cdc1) · O005-CORR-0072 · [Original passage or record](https://opentextbooks.library.arizona.edu/mathematicalmodeling/chapter/epidemiology/)

**Indonesian edition comparison**

~~~~text
record 57, invariant SIR triangle
The text says s and i remain positive although the defined triangle includes s=0 and i=0 and the boundary analysis preserves those zero values.
The target says nonnegative.
The invariant set is closed and includes both coordinate-axis boundaries.
~~~~

[Additional source](../../SOURCES.md#src-e8cbf5f91965a3) · O005-CORR-0072

## O005-CORR-0074

**Editorial** · typography or wording

Ch. 7 Epidemiology · content.raw L57 · (REST: /wp-json/pressbooks/v2/chapters/57)

*Version*  
Edition examined 4 December 2026

**Reading or claim**

~~~~text
μ, ν not declared positive
~~~~

**Evidence**

~~~~text
Implicit
~~~~

**Scope**  
Review of 4 December 2026 · style only · confidence high

[Source](../../SOURCES.md#src-124b6f5bb0cdc1) · O005-CORR-0074 · [Original passage or record](https://opentextbooks.library.arizona.edu/mathematicalmodeling/chapter/epidemiology/)

**Indonesian edition comparison**

~~~~text
record 57, endemic-model demographic rates
The subsequent isolated-equilibrium and stability analysis silently requires positive birth and death rates, but the source does not state this before setting mu=nu.
The target explicitly assumes the two per-capita rates are positive.
At eta=0 the asserted equilibrium structure degenerates and the later classification no longer applies as written.
~~~~

[Additional source](../../SOURCES.md#src-e8cbf5f91965a3) · O005-CORR-0074

## O005-CORR-0075

**Editorial** · typography or wording

Ch. 7 Epidemiology · content.raw L67 · (REST: /wp-json/pressbooks/v2/chapters/57)

*Version*  
Edition examined 4 December 2026

**Reading or claim**

~~~~text
"P_2 ∈ 𝒯 ⇔ 0 < η + δ ≤ 1"; only > 1 and < 1 analysed
~~~~

**Correction or proposal**

~~~~text
(at η+δ = 1, P_2 = P_1)
~~~~

**Evidence**

~~~~text
Boundary case not discussed
~~~~

**Scope**  
Review of 4 December 2026 · style only · confidence medium

[Source](../../SOURCES.md#src-124b6f5bb0cdc1) · O005-CORR-0075 · [Original passage or record](https://opentextbooks.library.arizona.edu/mathematicalmodeling/chapter/epidemiology/)

**Indonesian edition comparison**

~~~~text
record 57, endemic threshold boundary
The source gives P_2 in T for eta+delta<=1 but analyzes only the strict greater-than and less-than cases.
The target states that at eta+delta=1, P_2=P_1=(1,0) and the coincident equilibrium is nonhyperbolic with a zero eigenvalue.
Direct substitution and the displayed Jacobian establish the omitted threshold case.
~~~~

[Additional source](../../SOURCES.md#src-e8cbf5f91965a3) · O005-CORR-0075

## O005-CORR-0076

**Editorial** · typography or wording

Ch. 7 Epidemiology · content.raw L67, L73 · (REST: /wp-json/pressbooks/v2/chapters/57)

*Version*  
Edition examined 4 December 2026

**Reading or claim**

~~~~text
"All of the trajectories starting in 𝒯 must converge to this fixed point"; "Trajectories starting in 𝒯 converge to P_2"
~~~~

**Correction or proposal**

~~~~text
(global argument; i(0) > 0 for P_2)
~~~~

**Evidence**

~~~~text
True for I_0 > 0 (L57) but argued only locally
~~~~

**Scope**  
Review of 4 December 2026 · style only · confidence medium

[Source](../../SOURCES.md#src-124b6f5bb0cdc1) · O005-CORR-0076 · [Original passage or record](https://opentextbooks.library.arizona.edu/mathematicalmodeling/chapter/epidemiology/)

**Indonesian edition comparison**

~~~~text
record 57, global endemic-model convergence
Basin-wide convergence is asserted from local Jacobian classifications alone, and the source does not distinguish the invariant disease-free boundary in the endemic case.
The target separates local stability from global arguments: a comparison inequality proves convergence when eta+delta>1, while invariance plus a Bendixson-Dulac exclusion proves interior convergence to P_2 when eta+delta<1; the disease-free boundary is stated separately.
Linearization is local; the displayed planar system admits the added comparison and Dulac calculations needed for the stated global conclusions.
~~~~

[Additional source](../../SOURCES.md#src-e8cbf5f91965a3) · O005-CORR-0076

## O005-CORR-0080

**Rejected** · typography or wording

Ch. 7 Epidemiology · content.raw Problem 5, L120 · (REST: /wp-json/pressbooks/v2/chapters/57)

*Version*  
Edition examined 4 December 2026

> The review found grounds to keep the original reading. The proposal is included for reference.

**Reading or claim**

~~~~text
"Write a system of equations for the MSEIR model"
~~~~

**Evidence**

~~~~text
A modelling exercise; its openness is intended
~~~~

**Scope**  
Review of 4 December 2026 · our item wrong · confidence high

[Source](../../SOURCES.md#src-124b6f5bb0cdc1) · O005-CORR-0080 · [Original passage or record](https://opentextbooks.library.arizona.edu/mathematicalmodeling/chapter/epidemiology/)

**Indonesian edition comparison**

~~~~text
record 57, Problem 5
The prompt requests an MSEIR system without specifying maternal-immunity loss, infection incidence, latent progression, recovery, or how births enter M and S, so no unique system follows.
The target requires learners to state assumptions and define every transition rate; the mastery and notebook give one explicitly labeled reference closure with a passively immune newborn fraction.
Multiple inequivalent MSEIR systems satisfy the original prose, so an assessable solution must declare a closure rather than silently attribute one to the source.
~~~~

[Additional source](../../SOURCES.md#src-e8cbf5f91965a3) · O005-CORR-0080

## O005-CORR-0086

**Editorial** · typography or wording

Ch. 8 Chemical Reactions · content.raw L62 · (REST: /wp-json/pressbooks/v2/chapters/62)

*Version*  
Edition examined 4 December 2026

**Reading or claim**

~~~~text
"The second attractor is a limit cycle, towards which all trajectories converge."
~~~~

**Correction or proposal**

~~~~text
(all except the fixed point)
~~~~

**Evidence**

~~~~text
Wording
~~~~

**Scope**  
Review of 4 December 2026 · style only · confidence high

[Source](../../SOURCES.md#src-124b6f5bb0cdc1) · O005-CORR-0086 · [Original passage or record](https://opentextbooks.library.arizona.edu/mathematicalmodeling/chapter/chemical-reactions/)

**Indonesian edition comparison**

~~~~text
record 62, Brusselator attractor prose
After classifying P as unstable, the text calls the limit cycle the second attractor and says all trajectories converge to it, even though the equilibrium solution initialized exactly at P remains there and attraction is a basin-qualified property.
The target calls the cycle the other attractor and states convergence for trajectories in its basin except the solution initialized exactly at P.
An unstable equilibrium is not an attractor, ODE uniqueness preserves the exact equilibrium trajectory, and no local Jacobian calculation alone proves an unqualified global basin statement.
~~~~

[Additional source](../../SOURCES.md#src-e8cbf5f91965a3) · O005-CORR-0086

## O005-CORR-0094

**Editorial** · typography or wording

Ch. 9 Diffusion · content.raw Figure 9.1 caption, L75 · (REST: /wp-json/pressbooks/v2/chapters/196)

*Version*  
Edition examined 4 December 2026

**Reading or claim**

~~~~text
"〈 L2 〉" (U+2329/U+232A); 300x261 raster displayed at 400x349
~~~~

**Correction or proposal**

~~~~text
⟨L^2⟩
~~~~

**Evidence**

~~~~text
Typographic
~~~~

**Scope**  
Review of 4 December 2026 · style only · confidence high

[Source](../../SOURCES.md#src-124b6f5bb0cdc1) · O005-CORR-0094 · [Original passage or record](https://opentextbooks.library.arizona.edu/mathematicalmodeling/chapter/diffusion/)

**Indonesian edition comparison**

~~~~text
record 196, Figure 9.1 caption
The caption uses deprecated U+2329/U+232A angle brackets and enlarges a 300 by 261 source raster to 400 by 349.
The target uses modern mathematical angle brackets and displays the raster at its native 300 by 261 pixels.
The notation is reader-facing and native-size display avoids preventable resampling blur.
~~~~

[Additional source](../../SOURCES.md#src-e8cbf5f91965a3) · O005-CORR-0094

## O005-CORR-0087

**Editorial** · typography or wording

Ch. 9 Diffusion · content.raw L25 · (REST: /wp-json/pressbooks/v2/chapters/196)

*Version*  
Edition examined 4 December 2026

**Reading or claim**

~~~~text
"the change in N_i should reflect the local variations of N_i"
~~~~

**Correction or proposal**

~~~~text
local changes in F (through R)
~~~~

**Evidence**

~~~~text
Wording
~~~~

**Scope**  
Review of 4 December 2026 · style only · confidence medium

[Source](../../SOURCES.md#src-124b6f5bb0cdc1) · O005-CORR-0087 · [Original passage or record](https://opentextbooks.library.arizona.edu/mathematicalmodeling/chapter/diffusion/)

**Indonesian edition comparison**

~~~~text
record 196, continuity derivation before Equation 9.2
The prose says the change in N_i reflects local variations of N_i, although the local field under the volume integral is F.
The target says that the change in N_i reflects local changes in F.
N_i is the region-wide integral, whereas F is the local density in the derivation.
~~~~

[Additional source](../../SOURCES.md#src-e8cbf5f91965a3) · O005-CORR-0087

## O005-CORR-0088

**Editorial** · typography or wording

Ch. 9 Diffusion · content.raw L27 · (REST: /wp-json/pressbooks/v2/chapters/196)

*Version*  
Edition examined 4 December 2026

**Reading or claim**

~~~~text
"n is the normal to Ω pointing outwards"
~~~~

**Correction or proposal**

~~~~text
normal to ∂Ω
~~~~

**Evidence**

~~~~text
Wording
~~~~

**Scope**  
Review of 4 December 2026 · style only · confidence high

[Source](../../SOURCES.md#src-124b6f5bb0cdc1) · O005-CORR-0088 · [Original passage or record](https://opentextbooks.library.arizona.edu/mathematicalmodeling/chapter/diffusion/)

**Indonesian edition comparison**

~~~~text
record 196, outward normal after Equation 9.2
The normal vector is described as normal to the volume Omega rather than to its boundary.
The target defines the outward normal on the boundary partial Omega.
A surface-flux integral requires the unit normal to the integration surface.
~~~~

[Additional source](../../SOURCES.md#src-e8cbf5f91965a3) · O005-CORR-0088

## O005-CORR-0090

**Editorial** · typography or wording

Ch. 9 Diffusion · content.raw L35 · (REST: /wp-json/pressbooks/v2/chapters/196)

*Version*  
Edition examined 4 December 2026

**Reading or claim**

~~~~text
"which describes the conservation of F"
~~~~

**Correction or proposal**

~~~~text
"a balance law for F (conservation when R = 0)"
~~~~

**Evidence**

~~~~text
Wording
~~~~

**Scope**  
Review of 4 December 2026 · style only · confidence high

[Source](../../SOURCES.md#src-124b6f5bb0cdc1) · O005-CORR-0090 · [Original passage or record](https://opentextbooks.library.arizona.edu/mathematicalmodeling/chapter/diffusion/)

**Indonesian edition comparison**

~~~~text
record 196, Equation 9.4 interpretation
The reaction-source continuity equation is called conservation of F without qualifying the nonzero source R.
The target calls it a local balance law and states that strict conservation requires the net source to vanish.
A nonzero source changes the domain integral even with zero boundary flux.
~~~~

[Additional source](../../SOURCES.md#src-e8cbf5f91965a3) · O005-CORR-0090

## O005-CORR-0091

**Editorial** · typography or wording

Ch. 9 Diffusion · content.raw L48-50 · (REST: /wp-json/pressbooks/v2/chapters/196)

*Version*  
Edition examined 4 December 2026

**Reading or claim**

~~~~text
"|r - μ|^2 = (x-ξ)^2 + (y-ζ)^2 + (z-η)^2"
~~~~

**Correction or proposal**

~~~~text
define μ = (ξ, ζ, η)
~~~~

**Evidence**

~~~~text
Clear from the componentwise formula
~~~~

**Scope**  
Review of 4 December 2026 · style only · confidence high

[Source](../../SOURCES.md#src-124b6f5bb0cdc1) · O005-CORR-0091 · [Original passage or record](https://opentextbooks.library.arizona.edu/mathematicalmodeling/chapter/diffusion/)

**Indonesian edition comparison**

~~~~text
record 196, heat-kernel solution
The vector mu appears in the Green-function formula without definition.
The target defines vector mu=(xi,zeta,eta) before its squared-distance formula.
The integration variables uniquely determine the omitted vector definition.
~~~~

[Additional source](../../SOURCES.md#src-e8cbf5f91965a3) · O005-CORR-0091

## O005-CORR-0092

**Editorial** · typography or wording

Ch. 9 Diffusion · content.raw L68 · (REST: /wp-json/pressbooks/v2/chapters/196)

*Version*  
Edition examined 4 December 2026

**Reading or claim**

~~~~text
⟨r_n·(r_{n+1}-r_n)⟩ = l (r_n·i)⟨cos θ_{n+1}⟩ + ...
~~~~

**Correction or proposal**

~~~~text
(condition on r_n; independence of the next step)
~~~~

**Evidence**

~~~~text
Independence is implicit in the random-walk setting
~~~~

**Scope**  
Review of 4 December 2026 · style only · confidence high

[Source](../../SOURCES.md#src-124b6f5bb0cdc1) · O005-CORR-0092 · [Original passage or record](https://opentextbooks.library.arizona.edu/mathematicalmodeling/chapter/diffusion/)

**Indonesian edition comparison**

~~~~text
record 196, random-walk induction
The zero cross term treats the random position r_n as if it were fixed and does not state independence of the next step.
The target conditions on the current position, invokes independence of the next uniformly distributed direction, and then applies total expectation.
Conditional expectation supplies the required justification while preserving the mean-square-displacement result.
~~~~

[Additional source](../../SOURCES.md#src-e8cbf5f91965a3) · O005-CORR-0092

## O005-CORR-0093

**Editorial** · typography or wording

Ch. 9 Diffusion · content.raw L75 · (REST: /wp-json/pressbooks/v2/chapters/196)

*Version*  
Edition examined 4 December 2026

**Reading or claim**

~~~~text
"One of the particles is marked in blue"
~~~~

**Evidence**

~~~~text
Describes the GUI's behaviour, not the static screenshot; not settled (GUI not available)
~~~~

**Scope**  
Review of 4 December 2026 · style only · confidence low

[Source](../../SOURCES.md#src-124b6f5bb0cdc1) · O005-CORR-0093 · [Original passage or record](https://opentextbooks.library.arizona.edu/mathematicalmodeling/chapter/diffusion/)

**Indonesian edition comparison**

~~~~text
record 196, Figure 9.1 prose and description
The prose says one particle is blue, but the frozen scatter panel contains red particle marks only; its graph title also says square of average distance rather than mean squared distance.
The target describes the visible red marks and identifies the plotted statistic as mean squared distance while retaining the frozen raster.
Pixel inspection and the chapter's equation and caption establish the two mismatches.
~~~~

[Additional source](../../SOURCES.md#src-e8cbf5f91965a3) · O005-CORR-0093

## O005-CORR-0105

**Editorial** · typography or wording

Ch. 9 Diffusion · content.raw L79 (footnote) · (REST: /wp-json/pressbooks/v2/chapters/196)

*Version*  
Edition examined 4 December 2026

**Reading or claim**

~~~~text
"Statement from the publisher, with which this author agrees"
~~~~

**Evidence**

~~~~text
Clear enough
~~~~

**Scope**  
Review of 4 December 2026 · style only · confidence high

[Source](../../SOURCES.md#src-124b6f5bb0cdc1) · O005-CORR-0105 · [Original passage or record](https://opentextbooks.library.arizona.edu/mathematicalmodeling/chapter/diffusion/)

**Indonesian edition comparison**

~~~~text
record 196, Fisher publisher-statement attribution
The phrase 'with which this author agrees' follows a Fisher citation and can be misread as attributing the modern publisher statement to Fisher.
The target explicitly identifies the agreeing party as the author of this chapter.
The statement is modern publisher context reproduced by the living chapter author, not language attributable to Fisher.
~~~~

[Additional source](../../SOURCES.md#src-e8cbf5f91965a3) · O005-CORR-0105

## O005-CORR-0096

**Editorial** · typography or wording

Ch. 9 Diffusion · content.raw L82 · (REST: /wp-json/pressbooks/v2/chapters/196)

*Version*  
Edition examined 4 December 2026

**Reading or claim**

~~~~text
"y = Y sqrt(r/D)"
~~~~

**Correction or proposal**

~~~~text
drop
~~~~

**Evidence**

~~~~text
The one-dimensional equation has no Y
~~~~

**Scope**  
Review of 4 December 2026 · style only · confidence high

[Source](../../SOURCES.md#src-124b6f5bb0cdc1) · O005-CORR-0096 · [Original passage or record](https://opentextbooks.library.arizona.edu/mathematicalmodeling/chapter/diffusion/)

**Indonesian edition comparison**

~~~~text
record 196, Fisher-KPP nondimensionalization
The one-dimensional scaling introduces an unused y=Y sqrt(r/D).
The target removes the extraneous y scaling and retains n, x, and tau.
The model and transformed PDE are explicitly one-dimensional.
~~~~

[Additional source](../../SOURCES.md#src-e8cbf5f91965a3) · O005-CORR-0096

## O005-CORR-0098

**Editorial** · typography or wording

Ch. 9 Diffusion · content.raw L99 · (REST: /wp-json/pressbooks/v2/chapters/196)

*Version*  
Edition examined 4 December 2026

**Reading or claim**

~~~~text
"Since P_1 is a saddle and the origin a node or a spiral, there is, for each value of c > 0, a trajectory which connects P_1 to P_0."
~~~~

**Correction or proposal**

~~~~text
(the conclusion is true; a global argument is needed, e.g. the Lyapunov function w^2/2 + v^2/2 - v^3/3, which decreases at rate c w^2)
~~~~

**Evidence**

~~~~text
The claim holds for every c > 0; only the justification is local
~~~~

**Scope**  
Review of 4 December 2026 · style only · confidence high

[Source](../../SOURCES.md#src-124b6f5bb0cdc1) · O005-CORR-0098 · [Original passage or record](https://opentextbooks.library.arizona.edu/mathematicalmodeling/chapter/diffusion/)

**Indonesian edition comparison**

~~~~text
record 196, heteroclinic-existence claim
Local saddle and node-or-spiral classifications are presented as proof of a global connecting trajectory for every positive c.
The target states that local classification alone is insufficient and makes the physical front depend on the global unstable-manifold branch.
A heteroclinic connection is a global property not implied by the eigenvalue types alone.
~~~~

[Additional source](../../SOURCES.md#src-e8cbf5f91965a3) · O005-CORR-0098

## O005-CORR-0102

**Editorial** · typography or wording

Ch. 9 Diffusion · content.raw Problem 5, L159 · (REST: /wp-json/pressbooks/v2/chapters/196)

*Version*  
Edition examined 4 December 2026

**Reading or claim**

~~~~text
"Describe how far you expect the particle to have moved after N steps."
~~~~

**Evidence**

~~~~text
Open exercise
~~~~

**Scope**  
Review of 4 December 2026 · style only · confidence high

[Source](../../SOURCES.md#src-124b6f5bb0cdc1) · O005-CORR-0102 · [Original passage or record](https://opentextbooks.library.arizona.edu/mathematicalmodeling/chapter/diffusion/)

**Indonesian edition comparison**

~~~~text
record 196, Problem 5
The prompt omits a step length and does not distinguish mean signed displacement from typical spread.
The target declares unit steps and separately asks for N(2p-1) and the fluctuation scale about that mean.
Without those distinctions, 'how far' is ambiguous between expectation, absolute distance, and standard deviation.
~~~~

[Additional source](../../SOURCES.md#src-e8cbf5f91965a3) · O005-CORR-0102

## O005-CORR-0160

**Editorial** · typography or wording

Modeling Projects · content.raw Projects 9-12 headings · (REST: /wp-json/pressbooks/v2/chapters/555)

*Version*  
Edition examined 4 December 2026

**Reading or claim**

~~~~text
four <h2> without class="uacm-text-center" (eight have it)
~~~~

**Evidence**

~~~~text
Presentation only
~~~~

**Scope**  
Review of 4 December 2026 · style only · confidence high

[Source](../../SOURCES.md#src-124b6f5bb0cdc1) · O005-CORR-0160 · [Original passage or record](https://opentextbooks.library.arizona.edu/mathematicalmodeling/chapter/examples-of-project-topics/)

**Indonesian edition comparison**

~~~~text
record 555, Project 9-12 h2 attributes
Projects 1-8 use the uacm-text-center heading class, whereas Projects 9-12 omit it.
The independent reader centers all twelve peer project headings consistently.
The four omitted classes are a presentational inconsistency rather than a semantic distinction.
~~~~

[Additional source](../../SOURCES.md#src-e8cbf5f91965a3) · O005-CORR-0160

## O005-CORR-0119

**Editorial** · typography or wording

Refresher: Linear Algebra · content.raw L10-12 · (REST: /wp-json/pressbooks/v2/chapters/410)

*Version*  
Edition examined 4 December 2026

**Reading or claim**

~~~~text
"{u_i ∈ S ...}"; "∀{α_i} ⊂ ℝ (or ℂ)"
~~~~

**Correction or proposal**

~~~~text
𝒮; ∀ α_1,...,α_n ∈ ℝ (or ℂ)
~~~~

**Evidence**

~~~~text
Notation
~~~~

**Scope**  
Review of 4 December 2026 · style only · confidence high

[Source](../../SOURCES.md#src-124b6f5bb0cdc1) · O005-CORR-0119 · [Original passage or record](https://opentextbooks.library.arizona.edu/mathematicalmodeling/chapter/linear-algebra/)

**Indonesian edition comparison**

~~~~text
record 410, independent-vector notation
The set is written with plain S and the coefficient quantifier is malformed as a subset relation.
The target uses mathematical S consistently and quantifies alpha_1 through alpha_n over the relevant scalar field.
The revised notation states the definition of linear independence unambiguously without changing its content.
~~~~

[Additional source](../../SOURCES.md#src-e8cbf5f91965a3) · O005-CORR-0119

## O005-CORR-0121

**Editorial** · typography or wording

Refresher: Linear Algebra · content.raw L42 · (REST: /wp-json/pressbooks/v2/chapters/410)

*Version*  
Edition examined 4 December 2026

**Reading or claim**

~~~~text
"every linear vector space of dimension n is isomorphic to ℝ^n"
~~~~

**Correction or proposal**

~~~~text
(real spaces; complex: ℂ^n)
~~~~

**Evidence**

~~~~text
The next sentence restricts to real matrices
~~~~

**Scope**  
Review of 4 December 2026 · style only · confidence medium

[Source](../../SOURCES.md#src-124b6f5bb0cdc1) · O005-CORR-0121 · [Original passage or record](https://opentextbooks.library.arizona.edu/mathematicalmodeling/chapter/linear-algebra/)

**Indonesian edition comparison**

~~~~text
record 410, finite-dimensional isomorphism
The source says every n-dimensional vector space is isomorphic to real n-space without specifying the scalar field.
The target restricts the statement to real vector spaces.
An n-dimensional complex vector space is isomorphic to complex n-space rather than real n-space as a vector space over the stated field.
~~~~

[Additional source](../../SOURCES.md#src-e8cbf5f91965a3) · O005-CORR-0121

## O005-CORR-0122

**Editorial** · typography or wording

Refresher: Linear Algebra · content.raw L45 · (REST: /wp-json/pressbooks/v2/chapters/410)

*Version*  
Edition examined 4 December 2026

**Reading or claim**

~~~~text
"(A^T_{ij}) = (A_{ji})"
~~~~

**Correction or proposal**

~~~~text
(A^T)_{ij} = A_{ji}
~~~~

**Evidence**

~~~~text
Notation
~~~~

**Scope**  
Review of 4 December 2026 · style only · confidence high

[Source](../../SOURCES.md#src-124b6f5bb0cdc1) · O005-CORR-0122 · [Original passage or record](https://opentextbooks.library.arizona.edu/mathematicalmodeling/chapter/linear-algebra/)

**Indonesian edition comparison**

~~~~text
record 410, transpose entry notation
The source writes (A^T_ij)=(A_ji), which ambiguously puts the indices inside the superscripted matrix symbol and wraps scalar entries as matrices.
The target writes (A^T)_ij=A_ji.
The corrected notation states the entrywise definition of transpose.
~~~~

[Additional source](../../SOURCES.md#src-e8cbf5f91965a3) · O005-CORR-0122

## O005-CORR-0123

**Editorial** · typography or wording

Refresher: Linear Algebra · content.raw L52 · (REST: /wp-json/pressbooks/v2/chapters/410)

*Version*  
Edition examined 4 December 2026

**Reading or claim**

~~~~text
"where i is one row of A"
~~~~

**Correction or proposal**

~~~~text
"a fixed row index"
~~~~

**Evidence**

~~~~text
Wording
~~~~

**Scope**  
Review of 4 December 2026 · style only · confidence high

[Source](../../SOURCES.md#src-124b6f5bb0cdc1) · O005-CORR-0123 · [Original passage or record](https://opentextbooks.library.arizona.edu/mathematicalmodeling/chapter/linear-algebra/)

**Indonesian edition comparison**

~~~~text
record 410, cofactor expansion
The source says i is one row of A.
The target says i is a fixed row index of A.
Laplace expansion fixes an index and sums over the complementary index; i is an index, not a row object.
~~~~

[Additional source](../../SOURCES.md#src-e8cbf5f91965a3) · O005-CORR-0123

## O005-CORR-0124

**Rejected** · typography or wording

Refresher: Linear Algebra · content.raw L66 · (REST: /wp-json/pressbooks/v2/chapters/410)

*Version*  
Edition examined 4 December 2026

> The review found grounds to keep the original reading. The proposal is included for reference.

**Reading or claim**

~~~~text
"The equation A X = b has exactly one solution."
~~~~

**Evidence**

~~~~text
Equivalent to invertibility even for one fixed b: a unique solution forces a trivial nullspace. X vs x is cosmetic
~~~~

**Scope**  
Review of 4 December 2026 · our item wrong · confidence high

[Source](../../SOURCES.md#src-124b6f5bb0cdc1) · O005-CORR-0124 · [Original passage or record](https://opentextbooks.library.arizona.edu/mathematicalmodeling/chapter/linear-algebra/)

**Indonesian edition comparison**

~~~~text
record 410, invertibility equivalence
The equivalence list says AX=b has exactly one solution without quantifying b and changes the unknown from lowercase x used immediately above.
The target states that Ax=b has exactly one solution for every right-hand side.
Unique solvability for one particular b is not equivalent to invertibility; the assertion requires every b.
~~~~

[Additional source](../../SOURCES.md#src-e8cbf5f91965a3) · O005-CORR-0124

## O005-CORR-0125

**Editorial** · typography or wording

Refresher: Linear Algebra · content.raw L76-78 · (REST: /wp-json/pressbooks/v2/chapters/410)

*Version*  
Edition examined 4 December 2026

**Reading or claim**

~~~~text
"Let A be a real n×n matrix ... eigenvector ... with eigenvalue a ∈ ℂ"
~~~~

**Correction or proposal**

~~~~text
(complexify)
~~~~

**Evidence**

~~~~text
Implicit
~~~~

**Scope**  
Review of 4 December 2026 · style only · confidence high

[Source](../../SOURCES.md#src-124b6f5bb0cdc1) · O005-CORR-0125 · [Original passage or record](https://opentextbooks.library.arizona.edu/mathematicalmodeling/chapter/linear-algebra/)

**Indonesian edition comparison**

~~~~text
record 410, complex eigenpairs
A is declared real while eigenvalues may be nonreal but the scalar extension for the eigenvectors is left unstated.
The target explicitly says the vector space is complexified when a nonreal eigenvalue is considered.
A real matrix can have nonreal eigenpairs only after extending scalars to the complex numbers.
~~~~

[Additional source](../../SOURCES.md#src-e8cbf5f91965a3) · O005-CORR-0125

## O005-CORR-0126

**Rejected** · typography or wording

Refresher: Linear Algebra · content.raw L83-85 · (REST: /wp-json/pressbooks/v2/chapters/410)

*Version*  
Edition examined 4 December 2026

> The review found grounds to keep the original reading. The proposal is included for reference.

**Reading or claim**

~~~~text
"for some positive integer m ≠ 1, (A - aI_n) f ≠ 0, (A - aI_n)^m f = 0"
~~~~

**Evidence**

~~~~text
A coherent definition of a generalized eigenvector that is not an ordinary eigenvector
~~~~

**Scope**  
Review of 4 December 2026 · our item wrong · confidence medium

[Source](../../SOURCES.md#src-124b6f5bb0cdc1) · O005-CORR-0126 · [Original passage or record](https://opentextbooks.library.arizona.edu/mathematicalmodeling/chapter/linear-algebra/)

**Indonesian edition comparison**

~~~~text
record 410, generalized-eigenvector definition
The source requires m not equal to 1 and only (A-aI)f nonzero, which excludes ordinary eigenvectors and does not define the exact rank of a Jordan chain.
The target permits positive m and requires (A-aI)^(m-1)f nonzero together with (A-aI)^m f=0.
This is the standard exact-rank definition and includes ordinary eigenvectors as rank-one generalized eigenvectors.
~~~~

[Additional source](../../SOURCES.md#src-e8cbf5f91965a3) · O005-CORR-0126

## O005-CORR-0127

**Editorial** · typography or wording

Refresher: Linear Algebra · content.raw L89 · (REST: /wp-json/pressbooks/v2/chapters/410)

*Version*  
Edition examined 4 December 2026

**Reading or claim**

~~~~text
"det(A - aI) = 0, (A1.2)"
~~~~

**Correction or proposal**

~~~~text
I_n
~~~~

**Evidence**

~~~~text
Notation
~~~~

**Scope**  
Review of 4 December 2026 · style only · confidence high

[Source](../../SOURCES.md#src-124b6f5bb0cdc1) · O005-CORR-0127 · [Original passage or record](https://opentextbooks.library.arizona.edu/mathematicalmodeling/chapter/linear-algebra/)

**Indonesian edition comparison**

~~~~text
record 410, identity-matrix notation
Equation (A1.2) uses I after the preceding sentence defines I_n.
The target uses I_n in (A1.2).
The subscript preserves the declared matrix dimension and removes a harmless but definite notation inconsistency.
~~~~

[Additional source](../../SOURCES.md#src-e8cbf5f91965a3) · O005-CORR-0127

## O005-CORR-0128

**Editorial** · typography or wording

Refresher: Linear Algebra · content.raw L94-97 · (REST: /wp-json/pressbooks/v2/chapters/410)

*Version*  
Edition examined 4 December 2026

**Reading or claim**

~~~~text
"has n complex roots"; trace = sum, determinant = product of the eigenvalues
~~~~

**Correction or proposal**

~~~~text
(counted with algebraic multiplicity)
~~~~

**Evidence**

~~~~text
Standard implicit convention
~~~~

**Scope**  
Review of 4 December 2026 · style only · confidence high

[Source](../../SOURCES.md#src-124b6f5bb0cdc1) · O005-CORR-0128 · [Original passage or record](https://opentextbooks.library.arizona.edu/mathematicalmodeling/chapter/linear-algebra/)

**Indonesian edition comparison**

~~~~text
record 410, eigenvalue counting
The source states the root count trace sum and determinant product without saying repeated eigenvalues are counted with algebraic multiplicity.
The target adds the algebraic-multiplicity qualification to all three statements.
Without multiplicity the three standard identities are incomplete for repeated eigenvalues.
~~~~

[Additional source](../../SOURCES.md#src-e8cbf5f91965a3) · O005-CORR-0128

## O005-CORR-0130

**Editorial** · typography or wording

Refresher: Linear Algebra · content.raw Problem 7, L162 · (REST: /wp-json/pressbooks/v2/chapters/410)

*Version*  
Edition examined 4 December 2026

**Reading or claim**

~~~~text
column vectors typeset with \begin{array}{cccc}
~~~~

**Correction or proposal**

~~~~text
{c}
~~~~

**Evidence**

~~~~text
Renders correctly
~~~~

**Scope**  
Review of 4 December 2026 · style only · confidence high

[Source](../../SOURCES.md#src-124b6f5bb0cdc1) · O005-CORR-0130 · [Original passage or record](https://opentextbooks.library.arizona.edu/mathematicalmodeling/chapter/linear-algebra/)

**Indonesian edition comparison**

~~~~text
record 410, Problem 7 vector arrays
Each four-entry column vector is declared with an array of four columns.
The target declares all five vectors with one-column arrays.
The source environment specification conflicts with the displayed column-vector entries and can produce excess spacing or malformed rendering.
~~~~

[Additional source](../../SOURCES.md#src-e8cbf5f91965a3) · O005-CORR-0130

## O005-CORR-0142

**Editorial** · typography or wording

Refresher: Ordinary Differential Equations · content.raw L31 · (REST: /wp-json/pressbooks/v2/chapters/445)

*Version*  
Edition examined 4 December 2026

**Reading or claim**

~~~~text
"trajectories in the phase space of the dynamical system (13.3) cannot cross"
~~~~

**Correction or proposal**

~~~~text
(in the extended phase space for non-autonomous f)
~~~~

**Evidence**

~~~~text
Rigor note
~~~~

**Scope**  
Review of 4 December 2026 · style only · confidence high

[Source](../../SOURCES.md#src-124b6f5bb0cdc1) · O005-CORR-0142 · [Original passage or record](https://opentextbooks.library.arizona.edu/mathematicalmodeling/chapter/appendix-ordinary-differential-equations/)

**Indonesian edition comparison**

~~~~text
record 445, line 31, no-crossing consequence
The source says trajectories in phase space cannot cross for the generally nonautonomous system dY/dx=f(x,Y), without qualification.
The target states that uniqueness forbids two solution graphs from meeting at the same independent-variable value and reserves unqualified no-crossing in state space for autonomous systems.
Projected trajectories of a nonautonomous system can pass through the same state at different values of x; uniqueness applies at a common x, or equivalently in the extended (x,Y) space.
~~~~

[Additional source](../../SOURCES.md#src-e8cbf5f91965a3) · O005-CORR-0142

## O005-CORR-0149

**Editorial** · typography or wording

Refresher: Ordinary Differential Equations · content.raw L384, L388 · (REST: /wp-json/pressbooks/v2/chapters/445)

*Version*  
Edition examined 4 December 2026

**Reading or claim**

~~~~text
"This occurs if either det(A)<0 ... or if det(A)>0 and Tr(A)>0"
~~~~

**Evidence**

~~~~text
det(A)=0 is treated separately at L388
~~~~

**Scope**  
Review of 4 December 2026 · style only · confidence high

[Source](../../SOURCES.md#src-124b6f5bb0cdc1) · O005-CORR-0149 · [Original passage or record](https://opentextbooks.library.arizona.edu/mathematicalmodeling/chapter/appendix-ordinary-differential-equations/)

**Indonesian edition comparison**

~~~~text
record 445, lines 384 and 388, unstable zero-determinant case
The stated instability alternatives cover det(A)<0 or det(A)>0 with positive trace but omit det(A)=0 with Tr(A)>0.
The target adds the zero-determinant positive-trace case and notes its zero and positive eigenvalues and line of fixed points in the linearized system.
For a real two-by-two matrix with determinant zero and positive trace, the eigenvalues are 0 and Tr(A), so perturbations in the positive-eigenvalue direction grow.
~~~~

[Additional source](../../SOURCES.md#src-e8cbf5f91965a3) · O005-CORR-0149

## O005-CORR-0144

**Editorial** · typography or wording

Refresher: Ordinary Differential Equations · content.raw L47, L87, L99, L112-114 · (REST: /wp-json/pressbooks/v2/chapters/445)

*Version*  
Edition examined 4 December 2026

**Reading or claim**

~~~~text
"The general solution ... is y = Cx^2/(1-Cx)" etc.
~~~~

**Correction or proposal**

~~~~text
also y = -x; y = 0; y = x; y = const
~~~~

**Evidence**

~~~~text
All four families verified (sympy); each missing solution is the C → ∞ limit of the printed family
~~~~

**Scope**  
Review of 4 December 2026 · style only · confidence high

[Source](../../SOURCES.md#src-124b6f5bb0cdc1) · O005-CORR-0144 · [Original passage or record](https://opentextbooks.library.arizona.edu/mathematicalmodeling/chapter/appendix-ordinary-differential-equations/)

**Indonesian edition comparison**

~~~~text
record 445, lines 44-47, 82-99, and 109-114, four exceptional solution families
Four displayed general-solution procedures omit branches discarded by division or reciprocal substitutions: y=-x in the homogeneous first-order example, y=0 in the Bernoulli example, y=x in the Riccati example, and the constant family y=C in the second-order example without y.
The target lists each exceptional family alongside the corresponding parameterized family and avoids calling an incomplete family the entire general solution.
The substitutions divide by v(v+1), use y^(1-n), set w=1/(y-y_1), or divide by the reduced derivative; zero factors must be checked separately and each listed branch satisfies its source equation.
~~~~

[Additional source](../../SOURCES.md#src-e8cbf5f91965a3) · O005-CORR-0144

## O005-CORR-0143

**Editorial** · typography or wording

Refresher: Ordinary Differential Equations · content.raw L64-65 · (REST: /wp-json/pressbooks/v2/chapters/445)

*Version*  
Edition examined 4 December 2026

**Reading or claim**

~~~~text
"is a function of x only, try the integrating factor ρ(x,y)=f(x)"
~~~~

**Correction or proposal**

~~~~text
ρ(x) = exp ∫ (M_y-N_x)/N dx; ρ(y) = exp ∫ (N_x-M_y)/M dy
~~~~

**Evidence**

~~~~text
Reads as "an integrating factor depending on x only"; giving the formula would help. Conditions checked, including the x^m y^n test at L63
~~~~

**Scope**  
Review of 4 December 2026 · style only · confidence medium

[Source](../../SOURCES.md#src-124b6f5bb0cdc1) · O005-CORR-0143 · [Original passage or record](https://opentextbooks.library.arizona.edu/mathematicalmodeling/chapter/appendix-ordinary-differential-equations/)

**Indonesian edition comparison**

~~~~text
record 445, lines 58-65, integrating-factor tests
The two one-variable tests say to use rho=f(x) or rho=f(y), rather than integrating the stated logarithmic derivatives of rho.
The target gives rho(x)=exp(integral[(M_y-N_x)/N] dx) and rho(y)=exp(integral[(N_x-M_y)/M] dy), up to nonzero constant factors.
Exactness requires rho'/rho=(M_y-N_x)/N for an x-only factor and rho'/rho=(N_x-M_y)/M for a y-only factor; the ratio itself is not generally the integrating factor.
~~~~

[Additional source](../../SOURCES.md#src-e8cbf5f91965a3) · O005-CORR-0143

## O005-CORR-0151

**Editorial** · typography or wording

Refresher: Ordinary Differential Equations · content.raw Problem 3 L443; answer L527 · (REST: /wp-json/pressbooks/v2/chapters/445)

*Version*  
Edition examined 4 December 2026

**Reading or claim**

~~~~text
answer gives only the implicit solution
~~~~

**Correction or proposal**

~~~~text
add: unique, since the solved right-hand side is C^1 near (0,3)
~~~~

**Evidence**

~~~~text
Answer is brief; implicit solution and constant verified (sympy)
~~~~

**Scope**  
Review of 4 December 2026 · style only · confidence high

[Source](../../SOURCES.md#src-124b6f5bb0cdc1) · O005-CORR-0151 · [Original passage or record](https://opentextbooks.library.arizona.edu/mathematicalmodeling/chapter/appendix-ordinary-differential-equations/)

**Indonesian edition comparison**

~~~~text
record 445, lines 442-443 and 526-527, Problem 3 and source answer
Problem 3 asks whether the initial-value problem has a unique solution and why, but the source answer supplies only the implicit solution with its fitted constant.
The Indonesian edition adds that the solution is locally unique because the solved right-hand side is continuously differentiable near (0,3), away from y=-1.
The requested uniqueness conclusion and its Picard-Lindelof justification are absent from the source answer.
~~~~

[Additional source](../../SOURCES.md#src-e8cbf5f91965a3) · O005-CORR-0151

## O005-CORR-0152

**Editorial** · typography or wording

Refresher: Ordinary Differential Equations · content.raw Problem 6 L465; answer L548 · (REST: /wp-json/pressbooks/v2/chapters/445)

*Version*  
Edition examined 4 December 2026

**Reading or claim**

~~~~text
"y = K_1 ln(|x|) + K_2"
~~~~

**Correction or proposal**

~~~~text
(on intervals in x>0 or x<0)
~~~~

**Evidence**

~~~~text
Standard
~~~~

**Scope**  
Review of 4 December 2026 · style only · confidence high

[Source](../../SOURCES.md#src-124b6f5bb0cdc1) · O005-CORR-0152 · [Original passage or record](https://opentextbooks.library.arizona.edu/mathematicalmodeling/chapter/appendix-ordinary-differential-equations/)

**Indonesian edition comparison**

~~~~text
record 445, lines 465 and 547-548, Problem 6 and source answer
The equation x y''+y'=0 and the logarithmic answer are stated without a domain restriction.
The target states that y=K_1 ln|x|+K_2 holds on any interval contained in x>0 or x<0.
The differential equation is singular at x=0 and a classical logarithmic solution cannot be continued through that point.
~~~~

[Additional source](../../SOURCES.md#src-e8cbf5f91965a3) · O005-CORR-0152

## O005-CORR-0134

**Editorial** · typography or wording

Refresher: Vector Calculus · content.raw L39 · (REST: /wp-json/pressbooks/v2/chapters/413)

*Version*  
Edition examined 4 December 2026

**Reading or claim**

~~~~text
"a function V(r)"
~~~~

**Correction or proposal**

~~~~text
V(r⃗)
~~~~

**Evidence**

~~~~text
Notation
~~~~

**Scope**  
Review of 4 December 2026 · style only · confidence high

[Source](../../SOURCES.md#src-124b6f5bb0cdc1) · O005-CORR-0134 · [Original passage or record](https://opentextbooks.library.arizona.edu/mathematicalmodeling/chapter/appendix-vector-calculus/)

**Indonesian edition comparison**

~~~~text
record 413, potential-function argument
The source writes V(r) but subsequently evaluates V at the vector r without defining scalar r as a radial coordinate.
The target writes V(vector r) consistently.
The force is the gradient of a potential on position space; the unannounced scalar argument is inconsistent.
~~~~

[Additional source](../../SOURCES.md#src-e8cbf5f91965a3) · O005-CORR-0134

## O005-CORR-0133

**Editorial** · typography or wording

Refresher: Vector Calculus · content.raw L40-41 · (REST: /wp-json/pressbooks/v2/chapters/413)

*Version*  
Edition examined 4 December 2026

**Reading or claim**

~~~~text
"[1/2 m v^2]"
~~~~

**Correction or proposal**

~~~~text
(v = speed = |dr/dt|)
~~~~

**Evidence**

~~~~text
Implicit
~~~~

**Scope**  
Review of 4 December 2026 · style only · confidence high

[Source](../../SOURCES.md#src-124b6f5bb0cdc1) · O005-CORR-0133 · [Original passage or record](https://opentextbooks.library.arizona.edu/mathematicalmodeling/chapter/appendix-vector-calculus/)

**Indonesian edition comparison**

~~~~text
record 413, work-energy formula
The source squares the vector derivative dr/dt without a norm and introduces v without identifying it as speed.
The target uses the squared Euclidean norm of dr/dt and identifies v as the speed.
Kinetic energy is one half m times speed squared; a bare vector square is undefined in this context.
~~~~

[Additional source](../../SOURCES.md#src-e8cbf5f91965a3) · O005-CORR-0133

## O005-CORR-0139

**Editorial** · typography or wording

Refresher: Vector Calculus · content.raw L52-53 · (REST: /wp-json/pressbooks/v2/chapters/413)

*Version*  
Edition examined 4 December 2026

**Reading or claim**

~~~~text
"The direction of curl F at a point P is the direction around which the circulation density ... is greatest"
~~~~

**Correction or proposal**

~~~~text
(where curl F ≠ 0)
~~~~

**Evidence**

~~~~text
Rigor note
~~~~

**Scope**  
Review of 4 December 2026 · style only · confidence high

[Source](../../SOURCES.md#src-124b6f5bb0cdc1) · O005-CORR-0139 · [Original passage or record](https://opentextbooks.library.arizona.edu/mathematicalmodeling/chapter/appendix-vector-calculus/)

**Indonesian edition comparison**

~~~~text
record 413, curl direction and maximum circulation density
The source assigns a direction to curl at every point and refers to that direction when describing its magnitude.
The target restricts the directional statement to nonzero curl and identifies its magnitude as the maximum circulation density over unit directions.
The zero vector has no direction; the norm is the maximum projection over unit vectors.
~~~~

[Additional source](../../SOURCES.md#src-e8cbf5f91965a3) · O005-CORR-0139

## O005-CORR-0131

**Editorial** · typography or wording

Refresher: Vector Calculus · content.raw L7-9 · (REST: /wp-json/pressbooks/v2/chapters/413)

*Version*  
Edition examined 4 December 2026

**Reading or claim**

~~~~text
"∇f points in the direction where f is increasing the fastest"; "perpendicular to the level surfaces"
~~~~

**Correction or proposal**

~~~~text
(where ∇f ≠ 0)
~~~~

**Evidence**

~~~~text
Rigor note
~~~~

**Scope**  
Review of 4 December 2026 · style only · confidence high

[Source](../../SOURCES.md#src-124b6f5bb0cdc1) · O005-CORR-0131 · [Original passage or record](https://opentextbooks.library.arizona.edu/mathematicalmodeling/chapter/appendix-vector-calculus/)

**Indonesian edition comparison**

~~~~text
record 413, gradient properties
The source states a unique fastest-increase direction and normal-to-level-surface property without excluding critical points.
The target restricts those direction and regular-level-surface statements to points where the gradient is nonzero and identifies the maximum over unit directions.
At a critical point the gradient has no direction and the corresponding level set need not be a regular surface.
~~~~

[Additional source](../../SOURCES.md#src-e8cbf5f91965a3) · O005-CORR-0131

## O005-CORR-0140

**Editorial** · typography or wording

Refresher: Vector Calculus · content.raw L81 · (REST: /wp-json/pressbooks/v2/chapters/413)

*Version*  
Edition examined 4 December 2026

**Reading or claim**

~~~~text
"𝒞 is a (simple) closed curve oriented such that ..."
~~~~

**Correction or proposal**

~~~~text
piecewise smooth
~~~~

**Evidence**

~~~~text
Rigor note
~~~~

**Scope**  
Review of 4 December 2026 · style only · confidence high

[Source](../../SOURCES.md#src-124b6f5bb0cdc1) · O005-CORR-0140 · [Original passage or record](https://opentextbooks.library.arizona.edu/mathematicalmodeling/chapter/appendix-vector-calculus/)

**Indonesian edition comparison**

~~~~text
record 413, Green theorem boundary regularity
The source specifies a simple closed curve but omits a boundary-regularity hypothesis.
The target requires the simple closed curve to be piecewise smooth while preserving the positive-orientation and domain hypotheses.
The standard line-integral form of Green's theorem requires a sufficiently regular boundary such as a piecewise-smooth simple closed curve.
~~~~

[Additional source](../../SOURCES.md#src-e8cbf5f91965a3) · O005-CORR-0140

## O005-CORR-0137

**Editorial** · typography or wording

Refresher: Vector Calculus · content.raw L92 · (REST: /wp-json/pressbooks/v2/chapters/413)

*Version*  
Edition examined 4 December 2026

**Reading or claim**

~~~~text
"div F = lim_{W → 0} ∫_S F·dA / volume of W"
~~~~

**Correction or proposal**

~~~~text
(limit over shrinking balls)
~~~~

**Evidence**

~~~~text
Informal notation
~~~~

**Scope**  
Review of 4 December 2026 · style only · confidence high

[Source](../../SOURCES.md#src-124b6f5bb0cdc1) · O005-CORR-0137 · [Original passage or record](https://opentextbooks.library.arizona.edu/mathematicalmodeling/chapter/appendix-vector-calculus/)

**Indonesian edition comparison**

~~~~text
record 413, local definition of divergence
The source writes the undefined limit W to 0 and divides by a prose volume expression.
The target gives the flux-per-volume limit over shrinking balls centered at P.
A local limit needs an explicit family of regions shrinking to the evaluation point.
~~~~

[Additional source](../../SOURCES.md#src-e8cbf5f91965a3) · O005-CORR-0137
