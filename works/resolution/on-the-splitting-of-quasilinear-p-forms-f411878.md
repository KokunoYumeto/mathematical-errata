# On the splitting of quasilinear \\(p\\)-forms

Stephen Scully

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## RES-SC1

**Documented** · gap in a proof

Proof of Proposition 4.6, p.~11, invoking Lemma 4.5(2), pp.~10--11. See also Lemmas 2.9--2.10, p.~6, and Lemma 3.8(4), p.~8.

*Version*  
Author PDF \\href{https://sites.ualberta.ca/~sscully/SplittingQL.pdf}{SplittingQL.pdf}, 29 pages, PDF dated 10 September 2017, read 12 December 2026.

**Reading or claim**

~~~~text
For anisotropic quasilinear \(p\)-forms \(\varphi,\psi\) of dimension greater than one, assume \(\varphi_{F(\psi)}\) isotropic. The proof takes any \(a\in D(\psi_{\mathrm{qp}})\setminus F^p\) and invokes Lemma 4.5 for \(\tau=\langle1,a\rangle\subset\psi_{\mathrm{qp}}\) to infer isotropy over \(F(\tau)\). That lemma requires \(\tau\subset\psi\).
~~~~

**Correction or proposal**

~~~~text
Normalize \(\psi=\langle1,a_1,\ldots,a_h\rangle\) up to proportionality. Each \(a_i\notin F^p\) by anisotropy. The actual subforms \(\langle1,a_i\rangle\) allow Lemma 4.5(2) to give isotropy over \(F(\sqrt[p]{a_i})\). By Lemma 3.8(4), each \(a_i\in D(\varphi_{\mathrm{qp}})\). They generate the required subfield \(D(\psi_{\mathrm{qp}})=F^p(a_1,\ldots,a_h)\), proving the conclusion. This is the argument in Scully, \emph{Rational morphisms between quasilinear hypersurfaces}, arXiv:1111.3869v1, Proposition 4.10, p.~12. Scully credits Hoffmann, Lemma 7.12. Both Proposition 4.6 and Lemma 4.5 stand.
~~~~

**Evidence**

~~~~text
Let \(F=\mathbf F_3(v,w)\), \(\psi=\langle1,v,w\rangle\) and \(a=vw\). One may take \(\varphi=\psi\) to ensure the isotropy hypothesis. The monomials \(v^i w^j\), \(0\le i,j<3\), form an \(F^3\)-basis. Hence \(\psi\) is anisotropic and \(a\in F^3(v,w)=D(\psi_{\mathrm{qp}})\setminus F^3\). For \(V=D(\psi)\) the exponents spanning \(V\) are \((0,0),(1,0),(0,1)\), whereas those spanning \(aV\) are \((1,1),(2,1),(1,2)\). Thus \(V\cap aV=0\). A similar copy of \(\tau\) in \(\psi\) would put both \(b,ab\) in \(V\) for some \(b\ne0\), impossible.
~~~~

**Scope**  
Used in the resolution argument · prop:c7-norm-field

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · SC1
