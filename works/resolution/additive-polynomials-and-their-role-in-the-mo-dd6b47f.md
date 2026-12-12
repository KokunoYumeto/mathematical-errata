# Additive Polynomials and Their Role in the Model Theory of Valued Fields, and the book chapter Additive polynomials

Franz-Viktor Kuhlmann

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## RES-FKT4

**Documented** · missing hypothesis

Section 5, p.~30, paragraph between Lemma~29 and Proposition~30. Compare the definition on p.~24 and Lemma~25 on p.~25. Also Chapter~12, p.~311, immediately before Proposition~12.13.

*Version*  
arXiv:1003.5683v1, 29 March 2010, and Chapter 12, author PDF dated 12 July 2011

**Reading or claim**

~~~~text
For an algebraic function field \(F\) with \(K\) relatively algebraically closed in \(F\), the proof takes a Frobenius-closed \(K\)-basis \(B\) and the subset \(B_0\) of its elements with no \(p\)-th root in \(F\). It gives \(B=\bigcup_{n\ge0}B_0^{p^n}\cup\{1\}\).
~~~~

**Correction or proposal**

~~~~text
Normalize the one constant basis element. Indeed the finite support of \(1\) in \(B\) is permuted by Frobenius by uniqueness of coefficients and injectivity. Each element there is algebraic over \(K\), hence in \(K\). Independence leaves a single constant \(c\) with \(c^p=c\). Replace \(c\) by \(1\). Lemma~25 ensures that a basis member admitting a \(p\)-th root has that root in the basis, and Lemma~29 bounds the depth for nonconstants. The decomposition now holds and both Proposition~30 and Proposition~12.13 stand.
~~~~

**Evidence**

~~~~text
The definition \(B^p\subset B\) does not prescribe \(1\). Take \(K=\mathbf F_3\), \(F=K(t)\). By Theorem~10 such a basis exists. If it contains \(1\), multiply all its elements by \(-1\). The resulting basis is still closed under cubing, and cannot contain \(1\) since the old basis cannot contain both \(1\) and \(-1\). Thus one obtains a basis omitting \(1\) in either case.
~~~~

**Scope**  
Used in the resolution argument · thm:c7-frobenius-basis

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · FKT4
