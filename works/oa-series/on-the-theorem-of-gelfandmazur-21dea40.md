# On the theorem of Gelfand–Mazur

Antoine Chambert-Loir

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## OA7-C7-2294-02

**Documented** · repairable gap in the printed maximum-norm averaging argument

Section2, Tornheim’s proof, the concluding paragraph onp4; setup onp3 and algebra-norm distinction onp1.

*Version*  
Chambert-Loir, A. (2026, April13). On the theorem of Gelfand–Mazur. Freedom Math Dance, Université Paris Cité. · 2026,13April · Freedom Math Dance, Université Paris Cité · https://webusers.imj-prg.fr/~antoine.chambert-loir/FreedomMathDance/20260413-GelfandMazur.pdf

**Reading or claim**

~~~~text
The argument uses \(r<\|a\|\) to infer convergence of its inverse-power average, identifies the maximum as \(M=1/\|a\|\), and then infers that for sufficiently large \(n\) all summands have maximal norm from convergence of the averages’ norms to \(M\). A merely submultiplicative algebra norm does not supply the reciprocal identity, and convergence to the bound does not imply eventual equality of each summand.
~~~~

**Correction or proposal**

~~~~text
Retain the source’s finite rational-function identity, but set \(M=\|a^{-1}\|\) and choose \(0<r<1/M\). Then \(S_n(r)=a^{-1}(1-(ra^{-1})^n)^{-1}\to a^{-1}\), so \(\|S_n(r)\|\to M\). If any point of the radius-\(r\) circle had resolvent norm below \(M\), continuity would give an arc of positive angular fraction \(\alpha\) and \(\varepsilon>0\) on which every norm is at most \(M-\varepsilon\). For all sufficiently large \(n\), at least \(\alpha n/2\) of the \(n\) equally spaced roots lie in that arc. The triangle inequality would give \(\|S_n(r)\|\le M-\alpha\varepsilon/2\), contradicting the limit. Thus the whole circle lies in the maximum set. This holds for every \(0<r<1/M\), proving a neighborhood of the maximizing point lies in that set. Translation applies at every maximizing point, so the set is both open and closed; connectedness and decay at infinity complete the original contradiction.
~~~~

**Evidence**

~~~~text
The appropriate maximum at zero is \(M=\|a^{-1}\|\), and the elementary series condition is \(r\|a^{-1}\|<1\). The logical inference about eventual equality fails even for scalar arrays \(v_{n,k}=1-1/n\): all norms are below one, the average norms converge to one, and no summand has norm one for finite \(n\). This diagnoses the stated inference; it is not a counterexample to the valid Gelfand–Mazur theorem or a purported proper complete normed-field extension of \(\mathbb C\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2294-02
