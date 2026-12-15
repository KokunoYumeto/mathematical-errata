# James F. Davis and Paul Kirk, \\emph{Lecture Notes in Algebraic Topology}, Graduate Studies in Mathematics 35, AMS (2001); (the address of the copy read is not printed).

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## T6-C3-SF-DK-001

**Documented** · Verified direction/exponent mismatch in an example proof. The final conclusion is preserved by the repair below.

Printed p.~355, PDF leaf~370 (one-based), example immediately after Proposition~11.36: the initial congruence and the two cases. Compare Theorem~11.35, printed p.~350, PDF leaf~365, and Proposition~11.36(1)--(2) on p.~355.

*Version*  
The cited online text with its appended errata, retrieved 12 December 2026; 392 PDF leaves. Receipt DK-BOOK records the exact SHA-256, which matches the inherited digest. This finding concerns the body text of this version.

**Reading or claim**

~~~~text
With \(L=L(7,1)\) and \(L'=L(7,2)\), the example uses \(a^2\equiv\pm2\pmod7\), hence \(a=3,4\), while retaining \(r=1,r'=4\) and the squared source factor of the forward torsion formula.
~~~~

**Correction or proposal**

~~~~text
Keep the forward direction and use \(a=2,5\). For \(\zeta=\exp(2\pi i/7)\), simplicity would imply \(|\zeta^a-1|^2=|\zeta-1||\zeta^4-1|\). Put \(x=\pi/7\). The left side minus the right side is \(4(\sin^2(2x)-\sin x\sin(3x))=4\sin^2x>0\). The identity follows from \(\sin(3x)\sin x=\sin^2(2x)-\sin^2x\); its Laurent-polynomial expansion is checked exactly by the accompanying script.
~~~~

**Evidence**

~~~~text
For a map \(L(7,1)\to L(7,2)\), the source's own convention is \(a^2q'\equiv\pm q\pmod7\). Thus \(2a^2\equiv\pm1\pmod7\), with precisely \(a=2,5\), both of positive degree. The printed \(a=3,4\) belong to the reverse direction, whose inverses of \(q,q'\) are instead \(r=4,r'=1\). Hence the example mixes the two directions. This deduction was recomputed from the cited proposition and checked by exact finite enumeration.
~~~~

**Scope**

~~~~text
What still holds: The source's conclusion for this pair survives: \(L(7,1)\) and \(L(7,2)\) are homotopy equivalent, have different simple-homotopy types, and are not homeomorphic. Existence uses the sufficiency clause in Theorem~11.35; the last assertion uses Chapman's Theorem~11.32, printed p.~345, PDF leaf~360. No full reproof of these cited theorems is claimed.
~~~~

**Attribution**  
The record points to check records of the run that this catalogue does not reproduce. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-a1281ed5952076) · C3-SF-DK-001

## T6-C3-SF-DK-002

**Documented** · Verified trigonometric misprint in the body text, already acknowledged and corrected by the authors. It is not a new uncorrected-source finding.

Printed p.~355, PDF leaf~370, case~1 of the example: the chord-length shortcut. The correction is already on appended errata p.~10, PDF leaf~392. The current author errata repeats it on p.~13 under the locator p.~355, line~\\(-14\\); \\url{https://jfdavis.pages.iu.edu/books/typos.pdf}.

*Version*  
The same 392-leaf online PDF, receipt DK-BOOK, including the authors' appended ten-page errata. The current separate author errata is a 13-page PDF, receipt DK-ERRATA-2023, retrieved 12 December 2026; its PDF metadata dates it 21 January 2023.

**Reading or claim**

~~~~text
The body text gives the shortcut \(|\zeta^b-1|=2\cos(b\pi/p)\).
~~~~

**Correction or proposal**

~~~~text
Use \(|\exp(2\pi i b/p)-1|=2|\sin(\pi b/p)|\); for \(0<b<p\), this is \(2\sin(\pi b/p)\). For another root \(\zeta=\exp(2\pi i k/p)\), use \(2|\sin(\pi kb/p)|\). The corrected lens-space computation is C3-SF-DK-001.
~~~~

**Evidence**

~~~~text
For \(\zeta=\exp(2\pi i/p)\), the exact identity is \(|\zeta^b-1|^2=2-2\cos(2\pi b/p)=4\sin^2(\pi b/p)\). Taking \(p=7,b=1\) gives \(2\sin(\pi/7)\), which differs from the printed cosine value. The appended and current author errata independently document the intended sine replacement.
~~~~

**Scope**  
What still holds: The corrected chord identity and the final conclusion of the lens-space example remain valid. The direction mismatch in C3-SF-DK-001 is a separate issue, so substituting sine alone does not supply the complete repaired proof.

**Attribution**  
The record points to check records of the run that this catalogue does not reproduce. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-a1281ed5952076) · C3-SF-DK-002
