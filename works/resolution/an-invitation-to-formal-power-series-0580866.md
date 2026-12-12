# An Invitation to Formal Power Series

Benjamin Sambale

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## RES-SA1

**Documented** · gap in a proof

Theorem 9.7, p. 60, recursion for the least residual index.

*Version*  
Jahresbericht der DMV 125 (2023), pp. 3–69. Compare the author revision of 27 September 2026, pp. 51–52

**Reading or claim**

~~~~text
After linear normalization, successive removal of the lexicographically least residual monomial gives the inverse.
~~~~

**Correction or proposal**

~~~~text
Use total degree first as in the revision. A correction of degree \(d\) changes its own monomial and terms of larger degree. Each degree has finitely many monomials. The inverse theorem stands.
~~~~

**Evidence**

~~~~text
In characteristic two take \(\alpha=(X+XY+Y^2,Y+Y^2)\) and start the first coordinate at \(X\). The residual is \(XY+Y^2\). For \(n\ge1\) in \(XY+Y^{2^n}\) the least pair is \((0,2^n)\). Adding \(Y^{2^n}\) to the candidate adds \((Y+Y^2)^{2^n}\) to its composition. The residual becomes \(XY+Y^{2^{n+1}}\). The limit has error \(XY\).
~~~~

**Scope**  
Used in the resolution argument · PFF-FORMAL-PBASIS

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · SA1

## RES-SA2

**Documented** · misprint

Theorem 9.7, p. 61, first expanded equality.

*Version*  
Jahresbericht der DMV 125 (2023), pp. 3–69. Compare the author revision of 27 September 2026, pp. 51–52

**Reading or claim**

~~~~text
The expansion of \(\widetilde\alpha_i\circ\beta\) starts with \(\sum_j s_{ij}\alpha_i(\beta)\).
~~~~

**Correction or proposal**

~~~~text
Use \(\sum_j s_{ij}\alpha_j(\beta)\) by matrix multiplication. Cancelling \(S\) gives the required inverse.
~~~~

**Evidence**

~~~~text
Take the transposition matrix for \(S\) and \(\alpha=(Y,X)\). Then \(\widetilde\alpha=S\alpha\) is the identity and \(\beta=(Y,X)\). For \(i=1\) the printed sum gives \(X\) instead of \(Y\).
~~~~

**Scope**  
Used in the resolution argument · PFF-FORMAL-PBASIS

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · SA2
