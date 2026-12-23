# Alexander Grothendieck, Montpellier manuscript, cote 78

Alexander Grothendieck

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

4 documented

## T4-IV97-SF-GROTH-LAURENT-MULTIPLIER

**Documented** · missing Laurent-unit multiplier

Physical PDF page111, printed folio110, inverted mathematical note; compare physical110.

*Version*  
Original manuscript PDF; inherited C5 full111/rotated mathematical-crop views and actual C6 root view of that inherited mathematical crop. C6 root downloaded the same full PDF with matching digest; no new full111 view is claimed.

**Reading or claim**

~~~~text
The displayed line reads \(1+T^2+T^4=(T^{-2}+T^2)+1=U^2-1\).
~~~~

**Correction or proposal**

~~~~text
Insert the multiplier \(T^{-2}\) on the first expression; both multiplication maps and their inverse composites are displayed.
~~~~

**Evidence**

~~~~text
At \(T=2\), the first expression is \(21\) and the middle one is \(21/4\). Multiplication by \(T^{-2}\) in \(\mathbb Z[T,T^{-1}]\), with inverse multiplication by \(T^2\), gives \(T^{-2}(1+T^2+T^4)=T^{-2}+1+T^2=(T+T^{-1})^2-1\).
~~~~

**Scope**

~~~~text
What still holds: The neighbouring general formula and physical110 already contain the correct multiplier. The repaired calculation agrees with \(F_6=U^2-1\).
~~~~

**Attribution**  
The full physical page 111 and its rotated mathematical crop support the missing Laurent multiplier. The reused typescript's unrelated material is outside the finding and is not reproduced. Check events recorded: targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV97-SF-GROTH-LAURENT-MULTIPLIER

## T4-IV97-SF-GROTH-TERMINAL-EQUALITY

**Documented** · terminal equality error

Physical PDF page113, printed folio112, terminal line of the closure proof.

*Version*  
Original manuscript PDF; inherited C5 full113/lower-crop views and actual C6 root view of the inherited lower crop. C6 root downloaded the same full PDF with the recorded matching digest; no new full113 view is claimed.

**Reading or claim**

~~~~text
The final displayed line reads \(F_n(\alpha)=1\).
~~~~

**Correction or proposal**

~~~~text
Replace the terminal unit by zero, exactly as obtained by that multiplication.
~~~~

**Evidence**

~~~~text
The preceding products \(F_n(\alpha)F_{n-1}(\alpha)\) and \(F_n(\alpha)F_{n+1}(\alpha)\) vanish. Multiplying the corrected Bézout identity by \(F_n(\alpha)\) yields \(F_n(\alpha)=0\). At \(\alpha=-1,n=3\) over \(\mathbb Q\), the orbit is the displayed triangle and \(F_3(-1)=0\).
~~~~

**Scope**  
What still holds: The theorem stated on physical113 and the complete closure proof remain valid with the corrected terminal equality; Hua42.1 retains its validity.

**Attribution**  
The complete physical page 113 and its retained lower crop support the literal terminal unit. The repair concerns that line and preserves the theorem after the displayed multiplication. Check events recorded: targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV97-SF-GROTH-TERMINAL-EQUALITY

## T4-IV97-SF-GROTH-BEZOUT-COEFFICIENT

**Documented** · displayed coefficient error with overwritten-letter qualification

Physical PDF page114, printed folio113; related product recurrence physical110, printed109.

*Version*  
Original manuscript PDF; inherited historical digest and actual C6 root download/hash on 2026-12-13T01:12:43.683069+00:00. Full114 image and overwritten-letter qualification are bound in the current root source receipt.

**Reading or claim**

~~~~text
The displayed coefficients are \(\widetilde A_n=F_{n-2}-UF_{n-1}\), \(B_n=F_n\), as the proposed row for the unit relation.
~~~~

**Correction or proposal**

~~~~text
Use \(A_n=F_{n-2}-UF_n\), \(B_n=F_n\); then \(A_nF_{n-1}+B_nF_{n+1}=1\) for every integer \(n\). The printed proof gives the exact sign-unit conversion to Hua and the inverse row/column and quotient maps.
~~~~

**Evidence**

~~~~text
The exact discrepancy is \(\widetilde A_nF_{n-1}+B_nF_{n+1}=1+UF_{n-1}(F_n-F_{n-1})\); at \(n=3\) it is \(1+U^2\). Hua Counterexample42.2 already diagnoses the same coefficient at \(n=4\), where it is \(1-U-U^2\).
~~~~

**Scope**  
What still holds: The product recurrence and corrected integral unit identity hold; the closure theorem and the existing period schemes remain proved.

**Attribution**  
The displayed coefficient on physical page 114 is the object of the discrepancy. Its letters carry overwriting; the intended revision remains unassigned. Check events recorded: targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV97-SF-GROTH-BEZOUT-COEFFICIENT

## T4-IN18-C78-SCAN113-TERMINAL-EQUALITY

**Documented** · error

Scan 113 (archive sheet 112): the terminal line of the closure proof

*Version*  
Montpellier archive, cote 78; read on the archive’s scan by the series run for Book IV. The maker of this record did not view the manuscript page

**Reading or claim**

~~~~text
The final line writes F_n(α) = 1. The products F_n(α)F_{n−1}(α) and F_n(α)F_{n+1}(α) established just before it vanish, so multiplying the corrected Bézout equality A_nF_{n−1} + B_nF_{n+1} = 1 (B_n = F_n) by F_n(α) gives F_n(α) = 0, the conclusion the theorem on that page uses.
~~~~

**Correction or proposal**

~~~~text
F_n(α) = 0.
~~~~

**Evidence**

~~~~text
Multiplication by F_n(α) turns the left side of the Bézout equality into A_n(α)·F_n(α)F_{n−1}(α) + F_n(α)·F_n(α)F_{n+1}(α) = 0 and the right side into F_n(α). Tome IV gives the example α = −1, n = 3 over Q, where the rotation cycles (0,0), (1,0), (0,1) and F_3(−1) = 0.
~~~~

**Scope**  
What still holds: the corrected implication and the closure theorem, proved in Tome IV and by M. Hua (hexagon:2611.00125v3, Section 42, pp. 208–210). The Bézout coefficients on the next page are a separate record, T4-IV97-SF-GROTH-BEZOUT-COEFFICIENT.

**Attribution**  
Found by OpenAI GPT-6 Astra (ChatGPT Pro mode) in the series run for Book IV (December 2026), which prints the correction in Tome IV (chapter “Regular figures over rings”, section on Grothendieck’s Bézout coefficient and Hua’s closure theorem). It was an item of that tome’s list of manuscript corrections, set aside on 16 December 2026. On 18 December 2026 Anthropic Claude Opus 5.5 at effort max read the correction and checked the deduction. No human expert has checked it.

[Source](../../SOURCES.md#src-5c46fb028b8f52) · rf:sf-bezout-terminal · [Original passage or record](https://hexagonmath.org/pdf/2612.03003v3)
