# Modular Functions and Modular Forms

Milne, James S

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## T4-IV100-SF-MILNE-COMPLETION-SIGN

**Documented** · sign in the determinant-completion equation

Physical and printed page \\(28\\), congruence-subgroup reduction proof, after the displayed determinant expansion.

*Version*  
Version \\(1.31\\), 22 March 2017; exact supplied PDF.

**Reading or claim**

~~~~text
From \(ad-bc-Nm=1\) and the expansion \(1+(m+ed-fc)N\), the next printed equation is \(m=fc+ed\).
~~~~

**Correction or proposal**

~~~~text
The required equation is \(m=fc-ed\). From \(rd+sc=1\), set \(e=-mr\), \(f=ms\); then \(ed-fc=-m\) and the modified determinant is \(1\). In the control, \(e=-1,f=0\) gives the identity lift.
~~~~

**Evidence**

~~~~text
With \(N=2\), \(A=\operatorname{diag}(3,1)\), \(m=1\), the printed equation forces \(e=1\), yielding determinant \(5\) for every \(f\).
~~~~

**Scope**  
What still holds: The reduction theorem and the preceding determinant expansion remain valid. Together with the separately documented representative repair, the displayed method proves surjectivity.

**Attribution**  
Actual images and actor-specific earlier times are bound in a record of the run and a record of the run. This packet prepares metadata only; no new source view, proof check, computation or cold reconstruction is claimed. Check events recorded: targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV100-SF-MILNE-COMPLETION-SIGN

## T4-IV100-SF-MILNE-NONZERO-REPRESENTATIVE

**Documented** · omitted nonzero-representative step before the finite prime choices

Physical and printed page \\(28\\), preliminary prime-choice step in the same reduction proof.

*Version*  
Version \\(1.31\\), 22 March 2017; exact supplied PDF.

**Reading or claim**

~~~~text
The proof infers an integer \(k\) with \(\gcd(c,d+kN)=1\) from \(\gcd(c,d,N)=1\), without arranging a nonzero integer representative \(c\).
~~~~

**Correction or proposal**

~~~~text
For \(N\ge2\), replace an initially zero \(c\) by \(N\) and recompute \(m=(ad-bc-1)/N\), changing the old value by \(-b\). For each positive prime \(p\mid c\), choose \(k_p\equiv(1-d)N^{-1}\pmod p\) when \(p\nmid N\), and \(k_p=0\) when \(p\mid N\). Put \(Q=\prod_{p\mid c}p\), choose \(h_p(Q/p)\equiv1\pmod p\), and set \(k=\sum k_ph_p(Q/p)\), using \(k=0\) for the empty set. Then \(d^{\prime}=d+kN\) is coprime to \(c\). Set \(m^{\prime}=m+ak\), choose \(rd^{\prime}+sc=1\), and take \(e=-m^{\prime} r,f=m^{\prime} s\). The new determinant is \(1+(m^{\prime}+ed^{\prime}-fc)N=1\). For \(N=1\), the identity lifts the singleton target.
~~~~

**Evidence**

~~~~text
For \(N=5\), \(A=\operatorname{diag}(3,2)\), one has \(\det A\equiv1\pmod5\), while \(\gcd(0,2+5k)=|2+5k|\) never equals \(1\). A correct lift is \(\left(\begin{smallmatrix}13&5\\5&2\end{smallmatrix}\right)\), with determinant \(1\).
~~~~

**Scope**  
What still holds: The residue class and the full reduction-surjectivity conclusion remain valid. The completed lift repairs the representative step together with the separately stated sign correction.

**Attribution**  
Actual images and actor-specific earlier times are bound in a record of the run and a record of the run. This packet prepares metadata only; no new source view, proof check, computation or cold reconstruction is claimed. Check events recorded: targeted proof check. The record names 3 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV100-SF-MILNE-NONZERO-REPRESENTATIVE
