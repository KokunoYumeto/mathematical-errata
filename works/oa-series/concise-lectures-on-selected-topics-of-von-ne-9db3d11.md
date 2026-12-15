# Concise lectures on selected topics of von Neumann algebras

Fumio Hiai

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

7 documented

## OA7-C7-2179-03

**Documented** · missing absolute value in the norm estimate for a complex-shifted kernel

Lemma8.13 proof, printed p.76 (PDF76), the norm bound after the orbit identity and immediately before the final convergence paragraph.

*Version*  
Hiai, F. (2020, April6). Concise lectures on selected topics of von Neumann algebras. arXiv:2004.02383v1,159pages. This is the author preprint, not the later book edition. · 2020 · arXiv preprint, version1,6April2020 · arXiv:2004.02383v1

**Reading or claim**

~~~~text
The source bounds \(\|f(z)\|\) by \(\|x\|\int_{\mathbb R}q_R(s-z)\,ds\), omitting the modulus on the complex kernel before applying its property(3).
~~~~

**Correction or proposal**

~~~~text
Insert the modulus: \(\|f(z)\|\le\|x\|\int_{\mathbb R}|q_R(s-z)|\,ds\le\|x\|e^{R|\operatorname{Im}z|}\). The first inequality is the norm estimate for the weak-star integral; the second is exactly the source’s correctly stated property(3), with a real translation and the opposite imaginary shift. The entire-core and density conclusions survive this local correction.
~~~~

**Evidence**

~~~~text
Use the scalar isometry group \(\sigma_t=e^{it}I\), \(x=1\) and \(R=2\). The source kernel is \(q_2(s)=\pi^{-1}(\sin s/s)^2\). Its integral is one and its Fourier value at frequency1 is \(1/2\), by the overlap of the two length2 interval functions in the source’s Fourier construction. Contour translation on a finite-height rectangle, whose vertical integrals tend to zero by the quadratic tail, gives \(\int q_2(s-z)\,ds=1\) and \(f(z)=\int q_2(s-z)e^{is}\,ds=e^{iz}/2\). At \(z=-i\log4\), the printed bound would say \(2\le1\). The actual image shows that the modulus is absent. The independent reviewer also supplied this exact scalar witness before this record was finalized.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2179-03

## OA7-C7-2179-02

**Documented** · opposite imaginary-time label on a signed-power difference

Lemma8.14 proof, printed p.77 (PDF77), third bullet for the difference of the two entire orbits.

*Version*  
Hiai, F. (2020, April6). Concise lectures on selected topics of von Neumann algebras. arXiv:2004.02383v1,159pages. This is the author preprint, not the later book edition. · 2020 · arXiv preprint, version1,6April2020 · arXiv:2004.02383v1

**Reading or claim**

~~~~text
After defining \(f(z)=\sigma_z(y)-\widetilde\sigma_z(y)\), the bullet identifies \(f(in)\) with \((\sigma_{-i})^n(y)-(\widetilde\sigma_{-i})^n(y)\) for all \(n\in\mathbb Z\). The latter expression is the value at \(-in\).
~~~~

**Correction or proposal**

~~~~text
Change the bullet label to \(f(-in)\), keeping the printed negative powers, or replace those powers by the positive-imaginary powers. Since the bullet ranges over every integer, either consistent version supplies all the same imaginary integer zeros. The explicit current proof keeps each signed value and actual domain visible.
~~~~

**Evidence**

~~~~text
On the exponential core the same-sign composition and inverse laws give \((\sigma_{-i})^n(y)=\sigma_{-in}(y)\). For the single scalar group \(\sigma_t=e^{it}I\), \(y=1\) and \(n=1\), its positive-imaginary value is \(e^{-1}\), while its negative-imaginary power is \(e\). This diagnoses the parameter bookkeeping. Under the full two-group lemma the differences ultimately both vanish, so it is not presented as a counterexample to the lemma or to its final zero conclusion.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2179-02

## OA7-C7-2179-01

**Documented** · false zero-uniqueness statement under unrestricted radial exponential growth

Lemma8.14, printed p.77 (PDF77), footnote3 beginning with Carlson’s theorem; compare the stronger horizontal bound in the main proof immediately above.

*Version*  
Hiai, F. (2020, April6). Concise lectures on selected topics of von Neumann algebras. arXiv:2004.02383v1,159pages. This is the author preprint, not the later book edition. · 2020 · arXiv preprint, version1,6April2020 · arXiv:2004.02383v1

**Reading or claim**

~~~~text
The footnote assumes continuity on \(\operatorname{Im}z\ge0\), analyticity inside, \(|f(z)|\le Ke^{c|z|}\), \(|f(t)|\le K^{\prime}e^{c^{\prime}|t|}\) on the real axis, with unrestricted positive constants, and \(f(in)=0\) for every nonnegative integer \(n\); it concludes \(f\equiv0\).
~~~~

**Correction or proposal**

~~~~text
For this lemma’s application, use the stronger estimate actually established in its main proof: the entire scalar tests obey \(|f(t+iy)|\le Ce^{r|y|}\). The accepted horizontal exponential-growth uniqueness theorem (position1252, Tag00OF) then gives vanishing from the positive imaginary integer zeros. Its full statement, proof and actual independent receipt were read. This supplies a valid proof of the required core equality; the unrestricted radial footnote is not used or asserted as repaired merely by renaming its constants.
~~~~

**Evidence**

~~~~text
Take \(f(z)=\sinh(\pi z)\). It is entire, hence has the required continuity and analyticity, and \(|f(z)|\le e^{\pi|\operatorname{Re}z|}\le e^{\pi|z|}\). Thus the printed radial estimate holds with \(K=1,c=\pi\); on the real axis the printed estimate holds with \(K^{\prime}=1,c^{\prime}=\pi\). Moreover \(f(in)=\tfrac12(e^{i\pi n}-e^{-i\pi n})=0\) for every \(n\ge0\), including zero, while \(f(1)=\sinh\pi>0\). Both constants and the exact printed zero lattice therefore match. The elementary radial counterexample is already retained in accepted position1254; this finding concerns the newly inspected false source footnote.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2179-01

## OA7-C7-2179-05

**Documented** · wrong ambient algebra in the density conclusion

Printed p.71 (PDF71), final sentence of the proof of Proposition 8.6.

*Version*  
Hiai, F. (2020, April 6). Concise lectures on selected topics of von Neumann algebras. arXiv:2004.02383v1, 159 pages. This is the author preprint, not the later book edition. · 2020 · arXiv preprint, version1,6April2020 · arXiv:2004.02383v1

**Reading or claim**

~~~~text
The proof concludes that \(\mathcal N_{\varphi\circ T}\) is strongly dense in \(N\), immediately before deducing semifiniteness of the composed weight on \(M\).
~~~~

**Correction or proposal**

~~~~text
Replace the final density target by \(M\). The two preceding approximation steps then give exactly the density required for semifiniteness of \(\varphi\circ T\) as a weight on \(M\).
~~~~

**Evidence**

~~~~text
The preceding argument places every element of \(\mathcal N_T\) in the strong closure of \(\mathcal N_{\varphi\circ T}\); semifiniteness of \(T\) makes \(\mathcal N_T\) strongly dense in \(M\). For a concrete ambient-space check, take \(M=M_2(\mathbb C)\), \(N=\mathbb CI\), \(T(x)=\tfrac12\operatorname{Tr}(x)I\), and \(\varphi(\lambda I)=\lambda\). These weights meet the stated faithful normal semifinite hypotheses and \(\mathcal N_{\varphi\circ T}=M_2(\mathbb C)\), whose strong closure is \(M\), not the proper scalar subalgebra \(N\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2179-05

## OA7-C7-2179-04

**Documented** · mismatched multiplier variables

Printed p.71 (PDF71), first paragraph after the linear extension of an operator-valued weight, the bimodule identity.

*Version*  
Hiai, F. (2020, April 6). Concise lectures on selected topics of von Neumann algebras. arXiv:2004.02383v1, 159 pages. This is the author preprint, not the later book edition. · 2020 · arXiv preprint, version1,6April2020 · arXiv:2004.02383v1

**Reading or claim**

~~~~text
The source writes \(\dot T(b_1xb_2)=a\dot T(x)b\), although the quantified multipliers in the sentence are \(b_1,b_2\in N\). The letters on the right are not the quantified multipliers.
~~~~

**Correction or proposal**

~~~~text
Write \(\dot T(b_1xb_2)=b_1\dot T(x)b_2\) for \(x\in\mathcal M_T\) and \(b_1,b_2\in N\). This is only a correction of the named variables, not a change to the bimodule property.
~~~~

**Evidence**

~~~~text
Definition 8.5 on p.70 imposes the bimodule covariance, and this sentence asserts its linear extension. For \(T=\operatorname{id}_{\mathbb C}\), \(x=1\), \(b_1=2\) and \(b_2=3\), the left side is \(6\). The right side must use those same multipliers; unrelated choices \(a=b=1\) would give \(1\). The actual p.71 image confirms the variable mismatch.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2179-04

## OA7-C7-2179-06

**Documented** · missing final letter in a word

Printed p.76 (PDF76), Lemma 8.13 proof, the sentence immediately before the final convergence display.

*Version*  
Hiai, F. (2020, April 6). Concise lectures on selected topics of von Neumann algebras. arXiv:2004.02383v1, 159 pages. This is the author preprint, not the later book edition. · 2020 · arXiv preprint, version1,6April2020 · arXiv:2004.02383v1

**Reading or claim**

~~~~text
The sentence introducing the last use of properties (1) and (2) prints “not by” where it introduces an observation.
~~~~

**Correction or proposal**

~~~~text
Replace “not” by “note”.
~~~~

**Evidence**

~~~~text
The actual page image has the word “not”, followed by the two numbered properties and the concluding scalar convergence display. It is an editorial omission, with no change to the mathematical implication.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2179-06

## OA7-C7-2179-07

**Documented** · omitted element and membership relation in a quantifier

Printed p.77 (PDF77), Lemma 8.14 proof, the paragraph introducing the difference of the two entire orbits.

*Version*  
Hiai, F. (2020, April 6). Concise lectures on selected topics of von Neumann algebras. arXiv:2004.02383v1, 159 pages. This is the author preprint, not the later book edition. · 2020 · arXiv preprint, version1,6April2020 · arXiv:2004.02383v1

**Reading or claim**

~~~~text
The paragraph begins with a quantification over \(N_{\exp}(\widetilde\sigma)\) without naming its element, and then defines \(f(z)=\sigma_z(y)-\widetilde\sigma_z(y)\).
~~~~

**Correction or proposal**

~~~~text
Insert \(y\in\) before \(N_{\exp}(\widetilde\sigma)\). This only restores the intended quantified element and changes no domain, estimate or conclusion.
~~~~

**Evidence**

~~~~text
The actual page reads a phrase of the form “for any” followed directly by the set \(N_{\exp}(\widetilde\sigma)\). The displayed definition and subsequent argument concern an arbitrary element \(y\) of that set. The earlier paragraph has already established the necessary core inclusion.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2179-07
