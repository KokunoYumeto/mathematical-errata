# Derivative reproducing properties for kernel methods in learning theory

Ding-Xuan Zhou

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 reported

## OA-S102

**Reported** · Source reading

Compactness of an embedding and closed bounded subsets · pp. 458–461

*Version*  
2008

**Reading or claim**

~~~~text
Compactness of an embedding and closed bounded subsets
~~~~

**Evidence**

~~~~text
Ding-Xuan Zhou, “Derivative reproducing properties for kernel methods in learning theory,” J. Comput. Appl. Math. 220 (2008), 456–463, DOI 10.1016/j.cam.2007.08.023. Read the indexed full text of Theorem 1(a)–(d), (2.2)–(2.9) and the concluding proof of (c),(d) on pp. 458–461.

Theorem 1(d), p. 459, claims that every norm-closed bounded subset B has compact image under the embedding J of the RKHS into Cˢ(X). Its proof on p. 461 only places a weak subsequential limit in a containing closed ball, not in B. For a concrete smooth real Mercer kernel take X=[0,π], eⱼ(x)=exp(−j²)sin(jx), K(x,y)=∑_{j≥1} eⱼ(x)eⱼ(y). The kernel is C∞ by uniform convergence of every differentiated series. The Hilbert space consists of ∑cⱼeⱼ with (cⱼ) in ℓ² and its coefficient norm. Orthogonality of the sine functions makes the expansion injective, and the evaluation representers give exactly K. In the norm-closed unit sphere B of this space, the orthonormal functions eⱼ tend to zero in Cˢ for every fixed s. Zero is not in J(B). Thus J(B) is not closed and is not compact. Compactness of the operator J, meaning relative compactness of images of bounded sets, remains valid. The stronger assertion holds for weakly closed bounded subsets, including closed bounded convex subsets.

In the proof of (c), p. 461, the diagonal Cauchy–Schwarz estimate uses nˢ as a bound on the number of multiindices of order at most s. The cardinality is binomial(n+s,s). For n=s=1 on [0,1], K(x,y)=xy and f(x)=x make the intermediate bound by √(nˢ∑‖D^(α,α)K‖∞) read 2≤√2. The published final estimate (2.3) can still be recovered with its stated constant, indeed with 1 in place of √(nˢ) for n≥1: for each α choose xα approaching the maximum and sign εα so the sum of evaluations of εαDᵅf(xα) approaches ‖f‖_{Cˢ}. Its representing vector has squared norm bounded by ∑_{α,β}‖D^(α,β)K‖∞ ≤ ‖K‖_{C^{2s}}. This uses the paper’s derivative-sum convention and (a),(b).
 
Source: https://www.sciencedirect.com/science/article/pii/S0377042707004657/pdf
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S102 · [Original passage or record](https://doi.org/10.1016/j.cam.2007.08.023)
