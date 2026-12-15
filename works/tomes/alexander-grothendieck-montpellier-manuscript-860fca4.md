# Alexander Grothendieck, Montpellier manuscript cote 93

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

6 documented

## T4-IV-SF-C93-HOMOTOPY-ARROWS

**Documented** · reversed logical-arrow strengths

Physical page 56, archive folio 55, axiom (d), last displayed line

*Version*  
Montpellier archival PDF; exact content SHA-256 below

**Reading or claim**

~~~~text
\((X\sim X\prime)\Longleftrightarrow(X\in\mathcal E_\chi\Longrightarrow X\prime\in\mathcal E_\chi)\).
~~~~

**Correction or proposal**

~~~~text
Use \((X\sim X\prime)\Longrightarrow(X\in\mathcal E_\chi\Longleftrightarrow X\prime\in\mathcal E_\chi)\). The general inverse splitting is \(b\mapsto(f^*b,b-g^*f^*b)\), \((a,z)\mapsto g^*a+z\).
~~~~

**Evidence**

~~~~text
The one-point and two-point spaces both have finite total ordinary cohomology but admit no homotopy equivalence. The induced domination maps are \(f^*(u,v)=u\), \(g^*(u)=(u,u)\), and their explicit splitting disproves the outer converse.
~~~~

**Scope**  
What still holds: Domination still passes ordinary-cohomology finiteness to the dominated space. Homotopy equivalence still gives degreewise cohomology isomorphisms and equal defined Euler characteristics.

**Attribution**  
Complete printed proof and a separately fixed statement-only derivation at the displayed scope; author comparison after independence. Check events recorded: independent re-proof; targeted proof check; refuted, with the refined statement's id. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C93-HOMOTOPY-ARROWS

## T4-IV-SF-C93-EUCLIDEAN-SUPPORT

**Documented** · missing compact-support marker

Physical page 58, archive folio 57, end of proof of (2); support additivity on physical 56

*Version*  
Montpellier archival PDF; exact content SHA-256 below

**Reading or claim**

~~~~text
\(\chi(\mathbb R^n)=\chi(S^n)-\chi(\mathrm{pt})=(1+(-1)^n)-1=(-1)^n\).
~~~~

**Correction or proposal**

~~~~text
Replace each characteristic in the additivity line by \(\chi_!=\chi_c\). Then \(\chi_c(\mathbb R^n)=(-1)^n\), while \(\chi(\mathbb R^n)=1\).
~~~~

**Evidence**

~~~~text
Ordinary cohomology of \(\mathbb R^n\) is \(k\) in degree zero; compact-support cohomology is \(k\) in degree \(n\), by the exact stereographic compactification and relative pair maps. The support-forgetting map is zero in every degree for \(n>0\) and the identity when \(n=0\).
~~~~

**Scope**

~~~~text
What still holds: The compact-support additivity on physical page \(56\), the sphere value and the Euclidean compact-support value remain valid with their exact cohomology comparison.
~~~~

**Attribution**  
Complete printed proof and a separately fixed statement-only derivation at the displayed scope; author comparison after independence. Check events recorded: independent re-proof; targeted proof check; refuted, with the refined statement's id. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C93-EUCLIDEAN-SUPPORT

## T4-IV-SF-C93-SPHERE-RECURRENCE

**Documented** · crossing stroke in the recurrence equality

Physical page 58, archive folio 57, proof of (2), hemisphere recurrence

*Version*  
Montpellier archival PDF; exact content SHA-256 below

**Reading or claim**

~~~~text
\(\chi(S^n)=\chi(S^n_+)+\chi(S^n_-)-\chi(S^{n-1})\ne2-\chi(S^{n-1})\). The last relation is the crossed equality reported by the supplied transcription and seen in the original image.
~~~~

**Correction or proposal**

~~~~text
Use \(\chi(S^n)=2-\chi(S^{n-1})\) for \(n\geq1\), starting with \(\chi(S^0)=2\).
~~~~

**Evidence**

~~~~text
The explicit hemisphere intersection is \(S^{n-1}\times(-1/2,1/2)\), and the Mayer--Vietoris maps give equality. Reading the crossing stroke as an inequality gives the false \(0\ne2-2\) at \(n=1\).
~~~~

**Scope**

~~~~text
What still holds: The sphere computation \(\chi(S^n)=\chi_c(S^n)=1+(-1)^n\) is proved and preserved; the mathematical equality does not supply an inferred handwritten glyph.
~~~~

**Attribution**  
Complete printed proof and a separately fixed statement-only derivation at the displayed scope; author comparison after independence. Check events recorded: independent re-proof; targeted proof check; refuted, with the refined statement's id. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C93-SPHERE-RECURRENCE

## T4-IV-SF-C93-LOCAL-SYSTEM-SCOPE

**Documented** · false unrestricted local-system and bundle finiteness assertion

Physical page 60, archive folio 59, local-system lemma and its final finite-cell qualifier

*Version*  
Montpellier archival PDF; exact content SHA-256 below

**Reading or claim**

~~~~text
The lemma assumes \(Y\in\mathcal E_{\chi_!}\) and a locally constant \(k\)-module system \(R\) of finite fibre dimension \(b\), asserts existence of its finite-total-cohomology Euler sum, and states \(\chi_!(Y,R)=b\chi_!(Y)\). Its final qualification reads «Marche tout au moins si» and requires a «filtration finie» with \(X_i-X_{i-1}\) a finite sum of \(Z_{ij}\simeq\mathbb R^{d_{ij}}\); the filtration letter changes to \(X\) in that passage.
~~~~

**Correction or proposal**

~~~~text
Retain the finite closed cellular filtration explicitly in eul:prop-local-system-cells. Its open-closed long exact sequences prove finite total compact-support cohomology and \(\chi_c(Y;\mathcal L)=\operatorname{rank}(\mathcal L)\chi_c(Y)\); the finite Leray table then proves the bundle product.
~~~~

**Evidence**

~~~~text
For the locally finite ray with \(\mathbb{RP}^2\) attached at each positive integer, \(H^*(Y;\mathbb Q)=\mathbb Q\) in degree zero and \(H_c^*(Y;\mathbb Q)=0\). The sign local system and its proper two-sheeted cover satisfy \(H_c^1=H_c^2=\bigoplus_{n\geq1}\mathbb Q\), with all other compact-support groups zero. The full complexes, inverse ray difference map, quotient map \(\pi(g,h)=h+2RD^{-1}g\), its inverse and the trivial/sign cochain splitting prove every assertion.
~~~~

**Scope**  
What still holds: The source's final finite cellular argument survives with the displayed support and sign repairs. The unrestricted finite-cohomology base claim is not retained. The ray-cover Euler characteristic is not assigned an infinite alternating sum.

**Attribution**  
Complete printed proof and a separately fixed statement-only derivation at the displayed scope; author comparison after independence. Check events recorded: independent re-proof; targeted proof check; refuted, with the refined statement's id. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C93-LOCAL-SYSTEM-SCOPE

## T4-IV-SF-C93-LERAY-SYMBOLS

**Documented** · three compact-support Euler notation slips

Physical page 60, archive folio 59, proof of (g) and local-system lemma

*Version*  
Montpellier archival PDF; exact content SHA-256 below

**Reading or claim**

~~~~text
\(X\in\mathcal E_\chi\); \(\sum_q(+1)^q b_!^q(F)\); \(\chi_!(Y,R)\mathrel{\mathrm{def}}=\sum_p(-1)^pH^p(Y,R)\). The source writes the cohomology spaces informally in its Euler sum.
~~~~

**Correction or proposal**

~~~~text
Use \(X\in\mathcal E_{\chi_!}\), \(\sum_q(-1)^q\dim_kH_c^q(F;k)\), and \(\chi_c(Y;\mathcal L)=\sum_p(-1)^p\dim_kH_c^p(Y;\mathcal L)\).
~~~~

**Evidence**

~~~~text
The actual Leray page is \(E_2^{p,q}=H_c^p(Y;R^qf_!k_X)\). Finite closed cellular filtration makes this a finite total vector space, and each differential removes equal dimensions in consecutive total degrees. The resulting signed dimension sum has \((-1)^{p+q}\).
~~~~

**Scope**  
What still holds: The printed finite closed cellular calculation proves the rank and bundle formulas with all three corrections. The unrestricted finiteness assertion is separately refuted below.

**Attribution**  
Complete printed proof and a separately fixed statement-only derivation at the displayed scope; author comparison after independence. Check events recorded: independent re-proof; targeted proof check; refuted, with the refined statement's id. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C93-LERAY-SYMBOLS

## T4-IV-SF-C93-TENSOR-VARIABLE

**Documented** · incorrect input variable in the quadratic difference

Physical80, folio79; degree-one comparison physical82, folio81

*Version*  
Montpellier archival PDF; exact SHA-256 below

**Reading or claim**

~~~~text
For \(\omega_m=f(dt)^m,\omega_n=g(dt)^n\), the subtracted first-input part in \(C_n(\omega_n)-C_m(\omega_m)\) ends with \(-(2m+1)m^{-2}(g^\prime/g)^2\).
~~~~

**Correction or proposal**

~~~~text
Replace the last \(g\)-ratio in the subtracted first-input part by \((f^\prime/f)^2\). All connection, root-coordinate and mixed-degree comparison maps are printed.
~~~~

**Evidence**

~~~~text
Horizontal transport gives \(a=-f^\prime/(mf)\), hence \(q_m(f)=-2m^{-1}f^{\prime\prime}/f+(2m+1)m^{-2}(f^\prime/f)^2\). Subtracting the two exact projective coefficients forces the first-input variable. For \(m=n=1,f=e^t,g=1\), the correct and written coefficients are \(-1\) and \(2\).
~~~~

**Scope**

~~~~text
What still holds: The original physical82 line is explicitly \(\gamma\beta_1(\omega_1)\) and is correct. The general formula specializes to it by \(n=1\); the earlier unviewed concern does not establish an erroneous generic-degree assertion.
~~~~

**Attribution**  
Full printed proof and fixed statement-only independent derivation, followed by author comparison. Check events recorded: independent re-proof; targeted proof check; refuted, with the refined statement's id. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C93-TENSOR-VARIABLE
