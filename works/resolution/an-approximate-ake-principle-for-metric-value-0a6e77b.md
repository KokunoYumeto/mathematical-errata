# An approximate AKE principle for metric valued fields

Martin Hils and Stefan Marian Ludwig

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## RES-HL2

**Documented** · missing hypothesis

Theorem 3.6, p.~12, last display and its introductory line. See Notation 2.28, p.~10.

*Version*  
arXiv:2208.10186v2, 30 July 2025

**Reading or claim**

~~~~text
The equality comparing \(v^{\rm me}(\beta(x))\) with \(\bar\alpha(\bar v_{\rm fin}(\operatorname{pl}_{\bar v}\circ\gamma(x)))\) is introduced for \(x\in\prod_i K_i\).
~~~~

**Correction or proposal**

~~~~text
Use the complement of \(Z\) from the previous paragraph, where the places take finite values. This suffices for all elements of the metric field, since the place is onto. For the zero class the value is zero directly, extending the standard part map by zero. The valuation identification and the theorem are unchanged.
~~~~

**Evidence**

~~~~text
Take a free ultrafilter on the positive integers and the complete fields \(K_i=\mathbf Q((t))\) with the same \(t\)-adic norm, \(0<|t|<1\). For \(x_i=t^{-i}\) the norms exceed every finite bound along the ultrafilter. The two places take this sequence to \(\infty\), outside the fields on which the two valuations are defined.
~~~~

**Scope**  
Used in the resolution argument · PFF-MAX

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · HL2

## RES-HL1

**Documented** · misprint

Theorem 3.6, p.~12, proof, sentence after the displayed composite to the residue of the coarsening. See Notation 3.1 and Definition 3.2, p.~11.

*Version*  
arXiv:2208.10186v2, 30 July 2025

**Reading or claim**

~~~~text
For \(\gamma(x),\gamma(y)\in O_{\bar v}\) the proof tests equality \(\operatorname{pl}_{\bar v}\circ\gamma(x)=\operatorname{pl}_{\bar v}\circ\gamma(y)\) by \(\bar v(\gamma(xy^{-1}))<1\) in \(\Gamma/\Gamma_{\mathrm{fin}}\).
~~~~

**Correction or proposal**

~~~~text
Replace \(xy^{-1}\) by \(x-y\). The kernel of the residue map on the valuation ring consists exactly of elements of coarsened value less than one. On finite representatives this is infinitesimal norm of the difference, equivalent to equality in the metric quotient. This repairs the identification in Theorem 3.6 and leaves its application in Lemma 3.7 intact.
~~~~

**Evidence**

~~~~text
For the constant representatives \(x=y=1\) both residues are one, yet the printed quotient has value one. For \(y=0\) the quotient is undefined.
~~~~

**Scope**  
Used in the resolution argument · PFF-MAX

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode), Google Gemini 4 Neon at extra high effort.

[Source](../../SOURCES.md#src-e4b6e1a477a148) · HL1
