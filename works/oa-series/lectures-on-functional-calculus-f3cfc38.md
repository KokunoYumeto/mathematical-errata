# Lectures on Functional Calculus

Markus Haase

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented

## OA7-C7-2280-01

**Documented** · local extraneous factor in an otherwise valid norm estimate

Section5.3, proof of Lemma5.3, the second line of the norm estimate on printedp66.

*Version*  
Haase, M. (2018, March19). Lectures on functional calculus:21st International Internet Seminar. University of Kiel. · 2018 · 21st International Internet Seminar, Kiel University,19March2018 · https://www.math.uni-kiel.de/isem21/en/course/phase1/isem21-lectures-on-functional-calculus

**Reading or claim**

~~~~text
After bounding \(\|T_\mu x\|\) by \(\int_E\|T_tx\|\,|\mu|(dt)\), the source writes \(M_T\|x\|\|x^{\prime}\||\mu|(\mathbb R^d)=M_T\|x\|\|x^{\prime}\|\|\mu\|_{\mathrm M}\). No \(x^{\prime}\) is introduced or normalized in this proof.
~~~~

**Correction or proposal**

~~~~text
Delete both occurrences of \(\|x^{\prime}\|\). The corrected bound is \(\|T_\mu x\|\le\int_E\|T_tx\|\,|\mu|(dt)\le M_T\|x\|\|\mu\|_{\mathrm M}\). Taking the supremum over \(\|x\|\le1\) gives precisely(5.6).
~~~~

**Evidence**

~~~~text
The preceding pointwise estimate is simply \(\|T_tx\|\le M_T\|x\|\), with no dual variable. An interpretation with an arbitrary dual vector would fail for \(X=\mathbb C\), \(T_t=I\), \(\mu=\delta_0\), \(x=1\) and \(x^{\prime}=0\): the asserted left norm is one and that right side is zero. The observation primarily concerns the unbound extra factor, not a purported counterexample to Lemma5.3.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2280-01

## OA7-C7-2257-01

**Documented** · swapped generator labels in a respectively clause

Theorem6.5 opening statement, printed p84.

*Version*  
Haase, M. (2018). Lectures on Functional Calculus.21st Internet Seminar, Kiel,19March2018. · 2018 · 21st International Internet Seminar, Kiel University,19March2018 · https://www.math.uni-kiel.de/isem21/en/course/phase1/isem21-lectures-on-functional-calculus

**Reading or claim**

~~~~text
The source lists \(T^\lambda\) followed by \(T^\omega\), but assigns their generators as \(-A_\omega\) and \(-A_\lambda\), respectively.
~~~~

**Correction or proposal**

~~~~text
After \(T^\lambda\) and \(T^\omega\), write generators \(-A_\lambda\) and \(-A_\omega\), respectively. Then \(A_\omega-\omega=A_\lambda-\lambda\) remains correct.
~~~~

**Evidence**

~~~~text
The preceding paragraph defines the generator of \(T^\omega_t=e^{-\omega t}T_t\) as \(-A_\omega\). For the identity semigroup on \(\mathbb C\), take \(\lambda=1\) and \(\omega=2\). The rescaled semigroups have respective generators \(-1\) and \(-2\), so \(A_\lambda=1\) and \(A_\omega=2\); the printed respectively clause assigns these in the opposite order. The proof onp85 and equation(6.10) use the intended subscript convention.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2257-01

## OA7-C7-2257-02

**Documented** · missing strict-damping qualification in an intermediate proof identity

Theorem6.5(d), proof of (i) implies (iii), printed p85; the parameter assumptions and rescaling definitions are on p84.

*Version*  
Haase, M. (2018, March 19). Lectures on Functional Calculus. 21st International Internet Seminar, Kiel University. https://www.mathematik.tu-darmstadt.de/media/analysis/lehrmaterial\_anapde/hallerd/ISem21complete.pdf · 2018 · 21st International Internet Seminar, Kiel University,19March2018 · https://www.math.uni-kiel.de/isem21/en/course/phase1/isem21-lectures-on-functional-calculus

**Reading or claim**

~~~~text
After fixing parameters \(\lambda,\omega\) for which the rescaled semigroups are merely bounded, the proof sets \(z=(A+\lambda)x=-y+\lambda x\) and uses \(T_tx=T_t\int_0^\infty e^{-\lambda s}T_sz\,ds\). Boundedness at the chosen parameter does not justify this identity.
~~~~

**Correction or proposal**

~~~~text
Choose a fresh \(\alpha=\omega+1\). If \(M_\omega=\sup_{s\ge0}\|e^{-\omega s}T_s\|<\infty\), then \(\|e^{-\alpha s}T_s\|\le M_\omega e^{-s}\). Theorem6.4 and \(A=A_\omega-\omega\) give \((A+\alpha)^{-1}=(1+A_\omega)^{-1}=\int_0^\infty e^{-\alpha s}T_s\,ds\). Put \(z_\alpha=(A+\alpha)x=-y+\alpha x\). Then \(T_tx=e^{\alpha t}\int_t^\infty e^{-\alpha r}T_rz_\alpha\,dr\); the norm fundamental theorem of calculus and the product rule yield \((d/dt)T_tx=T_t(\alpha x-z_\alpha)=T_ty\). This restores the printed implication without changing its statement.
~~~~

**Evidence**

~~~~text
Take \(X=\mathbb C\), \(T_s=I\), \(\lambda=\omega=0\), \(A=0\), \(x=1\), and \(y=0\). Both rescaled semigroups are bounded and \(-Ax=y\), exactly as required in the printed branch. Its \(z\) is zero, so the improper integral exists and is zero, while \(T_tx=1\). Thus the displayed identity fails even without an integration-existence ambiguity. This is a defect of this chosen-parameter proof step, not a counterexample to the generator criterion.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2257-02
