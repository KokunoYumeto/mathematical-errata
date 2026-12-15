# Mironescu, P. (2010, December). Sobolev spaces. Elliptic equations \[Lecture notes\]. Université Claude Bernard Lyon 1.

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented

## PDE10-S10_GB234_MIRONESCU_CUTOFF_01

**Documented** · Malformed cutoff condition

printed/physical p.50, Theorem2.3 first proof paragraph, cutoff clause before E=F\_epsilon+G\_epsilon

*Version*  
06

**Reading or claim**

~~~~text
The cutoff is printed as \(\psi_\varepsilon-0\) near the origin, while \(F_\varepsilon=E\psi_\varepsilon\), \(G_\varepsilon=E-F_\varepsilon\), and the proof next uses the smoothness of \(G_\varepsilon\).
~~~~

**Correction or proposal**

~~~~text
Choose \(\psi_\varepsilon\in C_c^\infty(B(0,\varepsilon))\) equal to \(1\) near \(0\). Then \(G_\varepsilon=(1-\psi_\varepsilon)E\) is smooth, while \(F_\varepsilon\) is supported in \(B(0,\varepsilon)\). The separation-of-support proof and Theorem2.3 remain valid.
~~~~

**Evidence**

~~~~text
The printed expression \(\psi_\varepsilon-0\) is not a cutoff condition. Reading it as \(\psi_\varepsilon=0\) near the origin leaves \(G_\varepsilon=E\) there, so the fundamental solution remains singular and the asserted smoothing argument does not follow. To remove the singularity from \(G_\varepsilon\), the necessary standard choice is \(\psi_\varepsilon=1\) near \(0\).
~~~~

**Scope**  
What still holds: Theorem2.3 remains valid after this bounded proof correction. No claim is made that the stated regularity or convergence theorem is false.

**Attribution**  
No human expert or formal-machine certification is claimed. Both independently checked that a cutoff equal to zero near the origin leaves the singular fundamental solution in the supposed smooth complement. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_GB234\_MIRONESCU\_CUTOFF\_01

## PDE10-S10_GB234_MIRONESCU_PREMATURE_SMOOTHNESS_02

**Documented** · Premature use of smoothness in the regularity proof

printed/physical p.50, Theorem2.3 first proof paragraph, f:=-Delta(phi u) in C-infinity

*Version*  
06

**Reading or claim**

~~~~text
At the start of the proof of smoothness for harmonic distributions, the text writes \(f:=-\Delta(\varphi u)\in C^\infty\).
~~~~

**Correction or proposal**

~~~~text
Write \(f=-\Delta(\varphi u)\in\mathcal E^{\prime}\) initially. With the corrected cutoff, \(G_\varepsilon*f\) is smooth because \(G_\varepsilon\) is smooth and \(f\) has compact support; \(F_\varepsilon*f\) vanishes near the chosen compact set. This proves \(u\in C^\infty\), after which \(f\in C_c^\infty\) may be used for analyticity. The theorem is unchanged.
~~~~

**Evidence**

~~~~text
For an initial harmonic distribution \(u\), the facts then available imply \(f\in\mathcal E^{\prime}\) and \(\operatorname{supp}f\subset\operatorname{supp}d\varphi\), not yet \(f\in C^\infty\). Smoothness of \(u\) is precisely what this part of the proof seeks to establish. The subsequent paragraph itself says that smoothness of \(f\) is known only after smoothness of \(u\) has been proved.
~~~~

**Scope**  
What still holds: Theorem2.3 remains valid after this bounded proof correction. No claim is made that the stated regularity or convergence theorem is false.

**Attribution**  
No human expert or formal-machine certification is claimed. Both independently followed the proof order: the first cutoff Laplacian is initially a compactly supported distribution, and convolution with the smooth complementary kernel proves regularity. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_GB234\_MIRONESCU\_PREMATURE\_SMOOTHNESS\_02

## PDE10-S10_GB234_MIRONESCU_ANALYTIC_SYMBOL_03

**Documented** · Incorrect symbol in an analytic-extension statement

printed/physical p.50, sentence after formula(2.1)

*Version*  
06

**Reading or claim**

~~~~text
After stating that \(E\) is analytic on \(\mathbb R^N\setminus\{0\}\), the text says that \(u\) has a holomorphic extension to a neighborhood of \(\mathbb R^N\setminus\{0\}\) in \(\mathbb C^N\).
~~~~

**Correction or proposal**

~~~~text
Replace \(u\) by \(E\) in that holomorphic-extension sentence. Then the compact separation \(|x-y|>2\varepsilon\) gives a complex neighborhood on which \(E(x-y)\) and all relevant derivatives are holomorphic, and(2.1) yields the local analyticity of \(u\). Theorem2.3 remains unchanged.
~~~~

**Evidence**

~~~~text
The distribution \(u\) is only given on the arbitrary open set \(\Omega\), so the asserted extension over all real points outside \(0\) is neither defined by the hypotheses nor needed. The globally defined analytic function in the preceding sentence is the fundamental solution \(E\). Its extension makes the integral in(2.1) analytic near the chosen compact set.
~~~~

**Scope**  
What still holds: Theorem2.3 remains valid after this bounded proof correction. No claim is made that the stated regularity or convergence theorem is false.

**Attribution**  
No human expert or formal-machine certification is claimed. Both independently compared the arbitrary domain of the given distribution with the global analytic domain of the fundamental solution. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_GB234\_MIRONESCU\_ANALYTIC\_SYMBOL\_03
