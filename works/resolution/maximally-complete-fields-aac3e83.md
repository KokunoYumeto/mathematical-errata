# Maximally complete fields

Bjorn Poonen

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented

## RES-PO1

**Documented** · misprint

Theorem 1, p.~9, final paragraph of the proof, inequality after choosing the residue representative \\(s\\).

*Version*  
L'Enseignement Math\\'ematique 39 (1993), 87--106, author PDF pagination

**Reading or claim**

~~~~text
For \(g=w(\mu-\lambda)\), the proof deduces \(w(\mu-\lambda-sp^{-g})>g\) from \(w(p^{-g}(\mu-\lambda)-s)>0\).
~~~~

**Correction or proposal**

~~~~text
Multiply the argument of the initial inequality by \(p^g\). This gives \(w(\mu-\lambda-sp^g)>g\), as required in the next line when comparing with \(\lambda+sp^g\). The maximal completeness assertion stands.
~~~~

**Evidence**

~~~~text
If \(g>0\), then \(w(sp^{-g})=-g\) because \(s\) is a unit, and the two terms have distinct valuations, so the printed difference has valuation \(-g\).
~~~~

**Scope**  
Used in the resolution argument · PFF-MAX

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · PO1

## RES-PO2

**Documented** · gap in a proof

Theorem 2, pp.~10--12, maximal pair on p.~10 and Case 1b with the subsequent claim on p.~11.

*Version*  
L'Enseignement Math\\'ematique 39 (1993), 87--106, author PDF pagination

**Reading or claim**

~~~~text
The proof seeks an embedding of a valued extension \(F/E\) into the prescribed Malcev--Neumann field \(L\) with divisible group \(G\) and algebraically closed residue \(R\). After taking a maximal partial embedding it treats a best approximation at an old value by matching the normalized residue of the difference, asserting that this gives the right distances to all old elements.
~~~~

**Correction or proposal**

~~~~text
First pair lifts of a transcendence basis of the residue extension with lifts of its images. Reduction of normalized polynomials gives an isometric embedding. Start maximality above this embedding, extending to algebraic closures by valuation conjugacy. The maximal domain is algebraically closed, its residue field is algebraically closed, and the remaining source residue extension is algebraic. Thus a best approximation of old value could be improved by a residue lift. Only the new-value and no-best-approximation cases remain. In the latter, spherical completeness gives weak distance bounds, which become equalities by comparison with strictly better approximants. Factoring polynomials over the domain proves the isometry. Theorem 2 stands.
~~~~

**Evidence**

~~~~text
Let \(k\) be algebraically closed, \(R=\overline{k(t_1,t_2,\ldots)}\) with independent \(t_i\), and \(T\) the relative algebraic closure in \(R\) of \(k(t_2,t_3,\ldots)\). Take \(E=k\), trivially valued \(F=R\) and \(L=R((u^{\mathbf R}))\). The shift \(t_i\mapsto t_{i-1}\) for \(i\ge2\) extends to an isomorphism \(T\to R\), hence to a partial embedding into the constants over \(k\). It is maximal. Every proposed image of a new \(x\in F\setminus T\) must be a unit with residue already represented by some \(c\in T\). Then its distance to the image of \(c\) is less than one, whereas \(|x-c|=1\). The full inclusion of \(F\) as constants exists, so the failure concerns the unrestricted maximality step.
~~~~

**Scope**  
Used in the resolution argument · PFF-BIG

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode), Google Gemini 4 Neon at extra high effort.

[Source](../../SOURCES.md#src-e4b6e1a477a148) · PO2

## RES-PO3

**Documented** · misprint

\\S1, author p. 2, paragraph on the history of the series construction.

*Version*  
L’Enseignement Mathématique 39 (1993), 87–106, author PDF pagination.

**Reading or claim**

~~~~text
The paragraph dates the introduction of the well-ordered series construction by Hans Hahn to 1908.
~~~~

**Correction or proposal**

~~~~text
Read 1907 for the date of Hahn's paper. The valuation and residue computations use Poonen \S3.
~~~~

**Evidence**

~~~~text
Wissenschaftliche Weltauffassung. Der Wiener Kreis (Verein Ernst Mach, Vienna, 1929), Hans Hahn [1], typeset PDF p. 22, gives vol. 116 (1907), pp. 601--655. Cinzia Cerroni, The contributions of Hilbert and Dehn to non-Archimedean geometries (2007), bibliography p. 295, gives the same year, Abteilung IIa and pages.
~~~~

**Scope**  
Used in the resolution argument · lem:hahn-values-residue

**Attribution**  
Reported or compared by OpenAI GPT-6.2 Astra at reasoning effort ultra. Review attributed to OpenAI GPT-6.2 Astra at reasoning effort ultra.

[Source](../../SOURCES.md#src-e4b6e1a477a148) · PO3
