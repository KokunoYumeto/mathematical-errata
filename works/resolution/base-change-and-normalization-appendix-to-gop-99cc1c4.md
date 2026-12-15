# Base change and normalization, Appendix to Gopal Prasad and Jiu-Kang Yu, On quasi-reductive group schemes

Brian Conrad

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented

## RES-BCN2

**Documented** · misprint

Appendix, Lemma~A.9, p.~31, first proof paragraph, second line. Compare Definition~A.8, p.~30.

*Version*  
author PDF, accessed 12 December 2026

**Reading or claim**

~~~~text
The proof proposes increasing \(K_0\) in applying pseudo-unramifiedness.
~~~~

**Correction or proposal**

~~~~text
Write \(K_0^\prime\) for the field being enlarged.
~~~~

**Evidence**

~~~~text
The map \(R\to R_0\) and its fraction fields are fixed. The second clause in A.8 supplies a compositum containing the given \(K_0^\prime/K_0\). It permits enlargement of the finite extension, keeping the base fixed.
~~~~

**Scope**  
Used in the resolution argument · lem:c6-intermediate

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · BCN2

## RES-BCN4

**Documented** · missing hypothesis

Appendix, Lemma~A.9, p.~31, second proof paragraph, disjointness assertion. Compare Example~A.8.2 on the same page.

*Version*  
author PDF, accessed 12 December 2026

**Reading or claim**

~~~~text
The target residue field is said to be linearly disjoint from every finite inseparable extension of \(\kappa\). This would fail if inseparable includes mixed extensions. The nearby A.8.2 suggests a shorthand for purely inseparable.
~~~~

**Correction or proposal**

~~~~text
Specify finite purely inseparable extensions in the test. This suffices for geometric reducedness of the residue field. No failure of Lemma~A.9 follows.
~~~~

**Evidence**

~~~~text
Take \(\kappa=\mathbf F_p(c)\), \(\kappa_0=\mathbf F_{p^2}(c)\), \(R=\kappa[[t]]\), \(R_0=\kappa_0[[t]]\), \(\mathcal X=\operatorname{Spec}R\), with \(c\) indeterminate. This finite \'{e}tale extension satisfies A.8. For any finite \(L/K_0\), take \(K^\prime=L\) over \(K\). Its integral closures over the two rings coincide by transitivity, and multiplication gives the required quotient. The base change is normal and smooth, but its special field \(\kappa_0\) lies inside \(\mathbf F_{p^2}(c^{1/p})\), inseparable over \(\kappa\) in the broader sense. Disjointness fails.
~~~~

**Scope**  
Used in the resolution argument · lem:c6-intermediate

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · BCN4

## RES-BCN3

**Documented** · misprint

Appendix, Lemma~A.9, p.~31, second proof paragraph, local ring map, its reduction and justification by smoothness.

*Version*  
author PDF, accessed 12 December 2026

**Reading or claim**

~~~~text
After choosing \(\xi^\prime_{s_0}\) on the special fibre of \(\widetilde{\mathcal X}_0\), the target local rings and the fibre asserted smooth at its generic points are written using \(\mathcal X_0\).
~~~~

**Correction or proposal**

~~~~text
Use \(\mathcal O_{\widetilde{\mathcal X}_0,\xi^\prime_{s_0}}\), then \(\mathcal O_{(\widetilde{\mathcal X}_0)_{s_0},\xi^\prime_{s_0}}\), and generic smoothness of \((\widetilde{\mathcal X}_0)_{s_0}\).
~~~~

**Evidence**

~~~~text
The stated point is upstairs. The discrete valuation argument uses the normal integral components of the normalization. The geometric reducedness used for the residue field is assumed on that normalization as well.
~~~~

**Scope**  
Used in the resolution argument · lem:c6-intermediate

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · BCN3
