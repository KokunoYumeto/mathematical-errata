# Matrix Analysis and Applied Linear Algebra

Carl D. Meyer

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## OA7-C7-2301-01

**Documented** · extra preceding-block factor in an indicator product

Section6.1, proof of Product Rule(6.1.16), p.467, the two-case indicator identity for the identity block.

*Version*  
Meyer, C. D. (2000). Matrix Analysis and Applied Linear Algebra. SIAM. ISBN9780898714548. Exact held edition and cover checked. · 2000 · Society for Industrial and Applied Mathematics · ISBN9780898714548

**Reading or claim**

~~~~text
For \(X=\operatorname{diag}(A,I)\), with \(A\) of size \(r\), the displayed indicator product begins with \(x_{r,j_r}\) and continues through \(x_{n,j_n}\). It is said to equal one whenever the permutation fixes the last \(n-r\) indices. The extra \(r\)-th-row entry belongs to \(A\), not the identity block, and need not equal one.
~~~~

**Correction or proposal**

~~~~text
Use only \(\prod_{s=r+1}^{n}x_{s,j_s}\). For \(X=\operatorname{diag}(A,I)\), each factor is the Kronecker value \(\delta_{s,j_s}\), so the product is one exactly when every last index is fixed, and zero otherwise. The remaining factors \(\prod_{s=1}^{r}x_{s,j_s}\) stay in the determinant sum for \(A\), giving the intended \(\det X=\det A\). This removes one repeated factor without altering either product rule.
~~~~

**Evidence**

~~~~text
Let \(r=1\), \(n=2\), \(A=[2]\), \(X=\operatorname{diag}(2,1)\), and use the identity permutation \(j_1=1,j_2=2\). The printed product is \(x_{1,1}x_{2,2}=2\), whereas its asserted indicator value is \(1\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2301-01
