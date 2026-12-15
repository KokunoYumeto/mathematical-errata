# Nonnenmacher, S. (2022, Fall). Distributions and partial differential equations. Université Paris-Saclay.

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented

## PDE10-S10_GK243_NONNENMACHER_INDICES_02

**Documented** · Unbound order indices in an integer Sobolev norm comparison

Printed p.144, Proposition3.4.10 norm-equivalence display and first polynomial expansion in its proof; physical p.145.

*Version*  
07

**Reading or claim**

~~~~text
With integer order \(n\) and quantified constant \(C_n>0\), the text prints \[C_s^{-1}\|\langle\xi\rangle^n\widehat u\|_2\leq\|u\|_{H^n}\leq C_n\|\langle\xi\rangle^n\widehat u\|_2,\] and then \[\langle\xi\rangle^{2n}=\sum_{|\alpha|\leq s}c_{\alpha,n}\xi^{2\alpha}.\] The symbol \(s\) is not quantified in this proposition.
~~~~

**Correction or proposal**

~~~~text
Use the quantified order consistently: replace \(C_s^{-1}\) by \(C_n^{-1}\) and the first expansion range by \(|\alpha|\leq n\). The positive coefficients are \(c_{\alpha,n}=n!/((n-|\alpha|)!\alpha!)\). With these indices the printed Plancherel and finite-expansion proof establishes the intended integer-order norm equivalence.
~~~~

**Evidence**

~~~~text
The same statement quantifies \(n\) and \(C_n\), and the immediately following expanded-integrand display uses \(|\alpha|\leq n\). The multinomial expansion of \((1+\xi_1^2+\cdots+\xi_d^2)^n\) has maximum degree \(2n\). If the stray \(s\) were independently set to zero with \(n=1\) and \(d=1\), its claimed expansion would be constant and could not equal \(1+\xi^2\). The lower norm constant is likewise an unbound index.
~~~~

**Scope**  
What still holds: With the quantified integer order used consistently, the stated equivalence and complete Plancherel proof remain valid. The GK weighted-integrability and seminorm comparisons retain their full correct indices.

**Attribution**  
The locator-led chronology is explicit; no undisclosed independent-discovery priority is claimed. These are bounded mathematical checks with explicit locator-led chronology, not human-expert or formal-machine certification. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_GK243\_NONNENMACHER\_INDICES\_02

## PDE10-S10_GK243_NONNENMACHER_SCALAR_ORDER_03

**Documented** · Vector-valued domain printed for a scalar Sobolev order

Printed p.146, Proposition3.4.15 opening; compare Definition3.4.11 on p.145 and the complete proof on p.147; physical pp.146–148.

*Version*  
07

**Reading or claim**

~~~~text
Proposition 3.4.15 prints: for every \(s\in\mathbb R^d\), the map \(u\in H^s(\mathbb R^d)\mapsto u-\Delta u\in H^{s-2}(\mathbb R^d)\) is an isomorphism.
~~~~

**Correction or proposal**

~~~~text
Replace the order domain by \(s\in\mathbb R\), retaining the underlying spatial domain \(\mathbb R^d\). Fourier transformation then identifies the asserted isomorphism with multiplication by \(\langle\xi\rangle^2\) from \(L^2(\langle\xi\rangle^{2s}d\xi)\) to \(L^2(\langle\xi\rangle^{2s-4}d\xi)\), exactly as the printed proof argues.
~~~~

**Evidence**

~~~~text
Definition 3.4.11 defines these Sobolev spaces for a scalar \(s\in\mathbb R\), through the scalar weight \(\langle\xi\rangle^{2s}\). The proof on printed p.~147 uses exactly that scalar exponent and the scalar shift \(s-2\). A vector \(s\in\mathbb R^d\) for \(d>1\) has no defined meaning in these displayed weights under the source definitions.
~~~~

**Scope**  
What still holds: The Fourier multiplier isomorphism from scalar-order H^s to H^{s-2} remains valid. Its inverse gains two derivatives. No current GK proof is changed by the bounded order-domain correction.

**Attribution**  
The reviewer later corrected its own incidental forward-map description from H^{s+2} to the actually printed H^{s-2}; the scalar-versus-vector diagnosis was unchanged and all versions are retained. These are bounded mathematical checks with explicit locator-led chronology, not human-expert or formal-machine certification. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_GK243\_NONNENMACHER\_SCALAR\_ORDER\_03

## PDE10-S10_GK243_NONNENMACHER_LOCALIZATION_04

**Documented** · Unbound localized distribution letter in the local Sobolev definition

Printed p.147, Definition3.4.17; physical p.148.

*Version*  
07

**Reading or claim**

~~~~text
Definition 3.4.17 quantifies \(T\in\mathcal D^{\prime}(\Omega)\), but requires the zero extension of \(\chi u\) to belong to \(H^s(\mathbb R^d)\) for every \(\chi\in\mathcal D(\Omega)\).
~~~~

**Correction or proposal**

~~~~text
Replace \(\chi u\) by \(\chi T\), or consistently rename the quantified distribution \(T\) to \(u\) throughout the definition. This restores the usual local Sobolev definition and does not change the preceding Sobolev isomorphism or any current GK target proof.
~~~~

**Evidence**

~~~~text
The localized letter \(u\) is not bound by the definition, whose quantified distribution is \(T\). If the two letters were independent, choosing \(u=0\), \(T=\delta_0\), \(s=0\), and an open set containing the origin would satisfy the printed cutoff condition although \(\delta_0\notin H^0_{\mathrm{loc}}\). The actual page visibly has \(T\) in the quantified clause and \(\chi u\) in the localized clause.
~~~~

**Scope**  
What still holds: Consistent localization of the quantified distribution restores the standard definition. The preceding Fourier multiplier theorem and every current GK target proof remain unchanged.

**Attribution**  
The author record is a locator-led independent check. These are bounded mathematical checks with explicit locator-led chronology, not human-expert or formal-machine certification. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_GK243\_NONNENMACHER\_LOCALIZATION\_04
