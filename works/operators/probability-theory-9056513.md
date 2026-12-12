# Probability Theory

Curtis T. McMullen

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 reported

## OA-S88

**Reported** · Source reading

Normal densities and sums of Gaussian variables · pp. 94–97

*Version*  
2011 course; version 2021-03-29

**Reading or claim**

~~~~text
Normal densities and sums of Gaussian variables
~~~~

**Evidence**

~~~~text
Curtis T. McMullen, Probability Theory, Harvard course notes (course 2011; PDF dated March 29, 2021), §II Special Densities. Randomization, pp. 94–97. PDF at https://people.math.harvard.edu/~ctm/papers/home/text/class/harvard/154/course/course.pdf . Direct comparison of the printed page images, separately from OCR.

- P. 94, last display. The prefactor of exp(−x²/2) is printed as 1/(2π). Its integral with that factor is 1/√(2π). The standard normal density has factor 1/√(2π), consistent with the general density on the following page and the integral in Theorem II.4 on p. 96.
- P. 95, parenthetical affine change. If X=aY+b and X has density n, then Y has density |a|n(ay+b) for nonzero real a. The printed a n(ay+b) requires a positive; a=−1 would give a negative function. The Gaussian quadratic completion on the same page has a positive square in the real exponent and the Gaussian integral is consequently divergent for the displayed real affine factor. One needs Q(y)−(Ax+By+C)² with a positive Gaussian width before rescaling x.
- P. 95, remark immediately following Theorem II.1. For independent standard normals, Var((X₁+X₂)/2)=1/2, whereas Var(X₁)=1. The printed assertion about the average of independent Gaussian summands is false even for identically distributed standard ones. The correct centered standardization is Sₙ/√n for centered iid normals; arbitrary iid N(m,σ²) give Sₙ/n~N(m,σ²/n).
- P. 96, proof of Theorem II.4. Its first integrand prints exp(−(x²−2it)/2), missing the factor x multiplying t. Correct to exp(−x²/2+itx). The stated formula (II.1) is valid. One can differentiate the defining integral and integrate by parts on the real line to avoid an unproved contour translation.
- P. 97, Corollary II.5 and its variance formula omit a dependence qualifier. Their derivation invokes Theorem II.3, which assumes independence. For the variance assertion, identical copies of a standard Gaussian have sum variance 4 instead of 2. Even the Gaussianity assertion needs an additional hypothesis: if Z is standard normal and ε is an independent equiprobable sign, then Z and εZ are each standard normal, while their sum is zero with probability 1/2 and nonzero with positive probability. Independent Gaussians satisfy the printed corollary and variance formula. The standard Cauchy computation in Theorem II.6 p. 97 is independent of these points.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S88
