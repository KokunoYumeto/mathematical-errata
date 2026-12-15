# Denis-Charles Cisinski, \\emph{Th\\'eories homotopiques dans les topos}, Journal of Pure and Applied Algebra 174 (2002), 43--82, DOI \\texttt{10.1016/S0022-4049(01)00176-1}; \\url{https://www.math.univ-toulouse.fr/~dcisinsk/tht.pdf}.

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## T6-C3-SF-CIS-001

**Documented** · Verified variable misprint and mismatch between the printed hypothesis and its use in the proof. The repaired local proof is established below; no counterexample to the literal global conclusion is asserted.

Lemma~1.27(c), printed p.~49, PDF leaf~7: the two ambient objects for \\(Z\\) and \\(T\\). Proof on printed p.~50, PDF leaf~8: choices of \\(U\_0\\) and \\(U\_e\\) inside \\(L\\). Compare the presheaf formulation in \\emph{Les pr\\'efaisceaux comme mod\\&#96;eles des types d'homotopie}, Ast\\'erisque~308 (2006), Lemma~1.2.24(d), printed p.~16, and its proof pp.~16--17; PDF leaves~40--41 in receipt CIS-2006-PDF.

*Version*  
Author-hosted journal PDF, 40 leaves, receipt CIS-2002-PDF, retrieved 12 December 2026; its SHA-256 matches the inherited receipt. The supplied text extraction was checked against the page image, so this is not inferred from OCR alone.

**Reading or claim**

~~~~text
For \(X\hookrightarrow Y\) in \(C\), condition~(c) quantifies over accessible \(Z\subseteq X\) and seeks accessible \(T\subseteq X\), with \(Z\subseteq T\) and \(T\cap X\hookrightarrow T\) in \(C\).
~~~~

**Correction or proposal**

~~~~text
Replace the two ambient occurrences of \(X\) for \(Z,T\) in~(c) by \(Y\), retaining \(T\cap X\). To verify the repair, well-order the bounded subobjects of the target \(L\). Given a current union \(K\subseteq V\subseteq L\), cancellation~(b) gives \(V\hookrightarrow L\in C\). Corrected~(c) enlarges the next bounded subobject to bounded \(U\subseteq L\) with \(U\cap V\hookrightarrow U\in C\). Its pushout is \(V\hookrightarrow V\cup U\), a cell on an element of \(N\). At limits take unions. These stages cover \(L\), proving \(C\subseteq\operatorname{Cell}(N)\subseteq l(r(N))\subseteq C\), with the last inclusion from~(a).
~~~~

**Evidence**

~~~~text
As printed, \(T\subseteq X\) forces \(T\cap X=T\); this cannot provide the target enlargement used in the proof. The proof starts with an accessible subobject of \(L\) not contained in \(K\), and later applies the same enlargement to \(V\hookrightarrow L\). It needs a small \(U_e\subseteq L\) containing that subobject. The 2006 presheaf statement explicitly puts both \(Z\) and \(T\) in the target \(Y\).
~~~~

**Scope**

~~~~text
What still holds: The equality \(C=l(r(N))\) holds with the corrected target-enlargement hypothesis. The immediate application to all monomorphisms still yields Proposition~1.29 and Corollary~1.30 on printed p.~50. The 2006 presheaf lemma supports the correction but is not claimed to have identical general-topos hypotheses. No audit of every downstream application is claimed.
~~~~

**Attribution**  
The record points to check records of the run that this catalogue does not reproduce. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-a1281ed5952076) · C3-SF-CIS-001
