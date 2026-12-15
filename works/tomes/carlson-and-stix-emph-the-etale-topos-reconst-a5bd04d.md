# Carlson and Stix, \\emph{The étale topos reconstructs varieties over sub-\\(p\\)-adic fields} \\cite{ReconCS}

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## T3B-sf-carlson-stix-constructible-locus

**Documented** · Gap in a proof (overstated closedness of the exceptional locus).

Proposition~6.16, proof, supplied line~2082

*Version*  
arXiv:2410.22474v2, supplied TeX; SHA-256 \\nolinkurl{0b326e5c4e7444716bdc60eb37a56a9de8c155cbcacd78db135fdc80d2d9aacb}

**Reading or claim**

~~~~text
The proof calls the locus where a map of étale objects fails to induce a bijection on geometric fibers closed.
~~~~

**Correction or proposal**

~~~~text
Use constructibility. Lemma~\ref{lem-recon-constructible}, p.~\pageref{lem-recon-constructible}, and its complete proof on p.~\pageref{lem-recon-constructible:proof} express the two failure loci as images of finite-type schemes and apply Chevalley. Empty failure locus still gives a surjective étale universally injective map and hence an isomorphism.
~~~~

**Evidence**

~~~~text
Counterexample~\ref{rem-recon-nonclosed}, p.~\pageref{rem-recon-nonclosed}, uses \(X=\mathbb A^1_k\), \(U=X\), and \(V=X\amalg D(t)\), with \(U\) embedded as the first summand. The failure locus is the open set \(D(t)\), which is not closed.
~~~~

**Scope**  
What still holds: The reconstruction conclusion and its subsequent topos comparison are retained; the current argument requires constructibility, not closedness.

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-b177ec7b6f52ee) · sf:carlson-stix-constructible-locus
