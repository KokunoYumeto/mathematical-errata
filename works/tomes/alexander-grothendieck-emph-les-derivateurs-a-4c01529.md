# Alexander Grothendieck, \\emph{Les Dérivateurs}, Appendix to Chapter~XII; Montpellier cote~157-3 and the Montpellier~II--Paris~VII electronic edition.

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## T6-C3-SF-XII-001

**Documented** · Verified false retained \\(\\pi\_1\\) assertion and resulting truncation implication. The earlier sphere/retraction error was already acknowledged by the author; that correction is credited separately below.

Appendix manuscript p.~15, archive leaf~351, footer~350, retained final parenthesis before the deleted concluding sentence; definition of \\(V'\_0\\) on p.~14, leaf~350. Edition printed p.~11, PDF leaf~12, same parenthesis and footnote~8. Compare the earlier author correction on manuscript p.~11, leaf~346, lower-left margin, reproduced in edition footnote~7, printed p.~8, PDF leaf~9.

*Version*  
Original archive PDF \\url{https://grothendieck.umontpellier.fr/157-3.pdf}, 356 leaves, and \\url{https://webusers.imj-prg.fr/~georges.maltsiniotis/groth/ps/Der-ChXIIapp-19-06-03.pdf}, version 20 June 2003, 14 leaves. Exact SHA-256 digests and read scopes are in \\texttt{PRIMARY\\\_SOURCE\\a record of the run}.

**Reading or claim**

~~~~text
For the four-object category \(V'_0\), the retained parenthesis asserts \(\pi_1(BV'_0)\cong\mathbb Z\), and hence that \(V'_0\) is not \(W\)-aspherical whenever \(W\subseteq W_1\).
~~~~

**Correction or proposal**

~~~~text
For this example replace \(\pi_1(BV'_0)\cong\mathbb Z\) by \(\pi_2(BV'_0)\cong\mathbb Z\), and use the sufficient containment \(W\subseteq W_2\), including \(W\subseteq W_\infty\), for non-\(W\)-asphericity. This repairs this local implication only. It does not by itself prove every surrounding cofibration assertion or remove the separate hypothesis \((W7\mathrm{bis})\).
~~~~

**Evidence**

~~~~text
Put \(Z_0=\{0'\rightrightarrows0\}\). The two full subcategories \(Z_0\cup\{a\}\) and \(Z_0\cup\{b\}\) are terminal cones whose nerves cover \(NV'_0\) and meet in \(NZ_0\). Thus \(BV'_0\cong\Sigma BZ_0\cong S^2\), so \(\pi_1(BV'_0)=1\) and \(\pi_2(BV'_0)\cong\mathbb Z\). With the current convention that \(W_n\) consists of equivalences after \(n\)-truncation, \(V'_0\to *\) lies in \(W_1\setminus W_2\). Taking \(W=W_1\) refutes the asserted implication. The integral nerve calculation and its finite rerun agree with the cone proof; homology alone is not used to identify the homotopy type.
~~~~

**Scope**

~~~~text
What still holds: The four-object category has sphere type, is simply connected, and is not \(W_\infty\)-aspherical. Its parallel-pair subcategory has circle type and admits no categorical retraction from \(V'_0\). These facts are proved in \texttt{prop:four-object-sphere} and \texttt{cor:four-object-integral-chains}; the printed unnumbered paragraph states the exact truncation consequence.
~~~~

**Attribution**  
No statement-blind discovery, new human review, priority claim, or repair of the entire surrounding argument is asserted. The record points to check records of the run that this catalogue does not reproduce. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-a1281ed5952076) · C3-SF-XII-001
