# Theory of Operator Algebras II and III

Masamichi Takesaki

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 reported

## OA-S129

**Reported** · Source reading

Volume II, A.16 and A.18, pp. 483–485, and Volume III, pp. 515–517

*Version*  
2003

**Reading or claim**

~~~~text
Coding empty sets and descending chains in Takesaki II and III
~~~~

**Evidence**

~~~~text
The nonempty closed-set space is fixed in II A.16 p. 483 and III A.16 p. 515. A.18, II pp. 484–485 and III pp. 516–517, identifies this space for a countably infinite discrete finite-word alphabet with the full compact binary cube via membership coordinates. The zero code represents the empty subset, so this particular coordinate representation misses it. The distinct singleton sets {sₙ} converge coordinatewise to zero in the full cube. Equivalently, the coordinate hit opens cover the nonempty hyperspace without a finite subcover. Use the full powerset of the finite-word set, including the empty set. Downward closure is a closed condition, tested by one prefix and descendant coordinate at a time. Trees defined to contain the empty word form a clopen subfamily of that closed tree space. Under either consistent convention well-founded trees constitute a coanalytic set, since existence of an infinite branch is the projection of a closed relation.

At the start of II p. 485 and III p. 517 the formula labeled ≤KB excludes equality of a finite word with itself. A.22 subsequently uses it inside a reflexive linear-order code on all integers. Use the reflexive closure in A.22, or name the formula <KB and add equality when a reflexive order is required. A nonempty tree and a code for one of its members already exhibit the missing diagonal in the printed combination.

A.19, II pp. 485–486 and III pp. 517–518, defines the domain of an order R by the points on its diagonal. Its tree test in part (ii) allows an edge whenever (xᵢ₋₁,xᵢ)∈R. For the one-point reflexive well-order every constant finite word is allowed, giving an infinite branch. Merely excluding equal neighbors still permits the infinite ascending branch 0,1,2,… in the usual well-order of the naturals. Use the tree of finite strictly descending chains of elements in D(R), including the empty word. A child coordinate xᵢ must differ from xᵢ₋₁ and satisfy (xᵢ,xᵢ₋₁)∈R. A linear order on a countable set is well-founded exactly when this tree has no infinite branch. For a non-well-ordered subset with no least element, successively choose a smaller member using any fixed enumeration. Membership of each finite word in the tree tests finitely many coordinates of R, hence defines a Borel reduction. Including singleton words precisely for members of D(R) also recovers varying domains. The diagonal recovers the domain and two-letter words its strict order.

The same all-subsets repair is needed even to type the composable-triples operation in A.19. On X={0,1} the nonempty relations R={(0,0)} and S={(1,1)} have empty composable triple set. The weighted sum detecting a composite should sum over y∈X (the displayed index uses Z). A.20–21 then use prefix membership and the closed infinite-branch relation. A.22 uses the reflexive Kleene–Brouwer order on tree words followed by the natural order on the remaining integer codes. This works with the separate graph/projection and inverse-image repairs already recorded for A.22.
~~~~

**Scope**

~~~~text
A second argument for the range and noncompactness in Volume II. The declared domain consists of nonempty closed subsets. For discrete \(D\), the characteristic-function map has exact range \(\{0,1\}^{D}\setminus\{0\}\) and the displayed set-valued inverse. For countably infinite \(D\), its cover by \(\{a:a_d=1\}\), indexed by \(d\in D\), has no finite subcover because a singleton characteristic function outside the selected coordinates is missed. The whole binary cube is obtained on \(\mathcal P(D)\), including the empty subset.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S129

[Further observation](../../SOURCES.md#src-e1e14a1c1032dd) · A.18

## OA-S45

**Reported** · Source reading

Volume II, Appendix A.22, p. 487 and Volume III, p. 519

*Version*  
2003

**Reading or claim**

~~~~text
The graph encoding a coanalytic complement
~~~~

**Evidence**

~~~~text
Both printed pages start with a continuous g and a closed set D in Baire space with g(D)=X∖A. They form the graph on the whole domain with the input first, and claim its left projection is g(D). That projection is the whole domain. Take g to be the identity and D a singleton. The printed graph is the full diagonal, although the required projection is a singleton.

Use C={(g(z),z):z∈D}. It is closed because D is closed, g is continuous, and the codomain is Hausdorff. Now the left projection is exactly g(D), so A.21 applies to the intended family. Also, near the bottom of the page, the set expression for the order R_T uses direct images where inverse images are needed. With b:ℕ→ℕ^{<ℕ} the displayed coding bijection, put J=b⁻¹(T). Use the natural order on ℕ∖J, every pair in J×(ℕ∖J), and the pullback (b×b)⁻¹ of the Kleene–Brouwer order restricted to T×T on J. The preceding casewise formula has these correct types.

Takesaki II, Appendix A.22, p. 487, and III, Appendix A.22, p. 519.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S45

## OA-S58

**Reported** · Source reading

Volumes II and III, Appendix A.16

*Version*  
2003

**Reading or claim**

~~~~text
A selector in an open image need not have its least code in the defining cylinder
~~~~

**Evidence**

~~~~text
Takesaki II and III, Appendix A.16, proof of the countable selection theorem

The two editions' pp. 483–484 and 515–516 use an open continuous surjection φ from Baire space. A prefix cylinder [s] is mapped onto an open set U_s. For a nonempty closed F, let g(F) be the least code of a point of F and f(F)=φ(g(F)). The proof equates f(F)∈U_s with g(F)∈[s]. An open cover may overlap. Even using the prescribed ball cover one can repeat a center (or take two overlapping distinct balls); repeat its subtree. For a singleton F in the repeated open child, its point lies in the images of both sibling cylinders, although its least code can use only the earlier sibling. Distinct overlapping children give the same failure by taking a point in the intersection.

The intended proof works with g itself. For a fixed finite prefix s, g(F)∈[s] holds exactly when F meets U_s and misses U_t for every earlier prefix t of the same length in lexicographic order. There are countably many such t, so this is Borel for the hit-open-set σ-algebra. Cylinder tests show g is Borel and composition with continuous φ gives a Borel selector f. For selection subject to an open U, do the construction on F∩U when it is nonempty (closed relative to U), and use a Borel selector of F on misses if the map must take values in F everywhere. A countable base gives the asserted fibrewise dense family.

These are distinct from the Volume I A.16 coordinate/cylinder issues.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S58
