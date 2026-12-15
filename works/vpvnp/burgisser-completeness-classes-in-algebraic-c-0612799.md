# Bürgisser, Completeness classes in algebraic complexity theory

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## VP-SF-BUR-MATRIX-TREE

**Documented** · diagonal sign misprint

Section 2.8 p.16; source lines 1278–1289

*Version*  
arXiv:2406.06217v1

**Reading or claim**

~~~~text
\(a_{ij}=-X_{ij}\ (i\ne j),\quad a_{ii}=-\sum_{\ell\ne i}X_{i\ell};\quad\det A^{(n)}=\sum_{T\text{ spanning tree}}\prod_{e\in T}X_e.\)
~~~~

**Correction or proposal**

~~~~text
\(a_{ii}=+\sum_{\ell\ne i}X_{i\ell};\quad A=B\operatorname{diag}(X_e)B^{\mathsf T}.\) Corrected Laplacian cofactor equals the tree polynomial by Cauchy–Binet; the affine determinant projection and VBP membership are retained.
~~~~

**Evidence**

~~~~text
\(n=2:\ \det A^{(2)}=-X_{12}\ne X_{12}\text{ over }\mathbb Q.\quad n=4,\ X_e=1:\ \det A^{(4)}=-20,\text{ whereas the tree sum is }16.\)
~~~~

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-ff5ee0242c1c82) · SF-BUR-MATRIX-TREE
