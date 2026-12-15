# Topology of the space of conormal distributions

Álvarez López, J. A., Kordyukov, Y. A., and Leichtnam, E.

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

6 documented

## PDE10-S9_EW203_CON_02

**Documented** · fixed-order boundary division is not surjective

PDF pp. 6--7 and 32; fixed-order analogue paragraph at the end of Section 6.3, referring to (6.12).

*Version*  
06 · 2024

**Reading or claim**

~~~~text
The source asserts fixed-order Banach analogues of the displayed infinite-order identities, including surjectivity of multiplication by a boundary defining function.
~~~~

**Correction or proposal**

~~~~text
Division by the boundary function must be allowed to raise distributional order, or stated in the unrestricted distribution space. Do not retain this assertion at a fixed order.
~~~~

**Evidence**

~~~~text
On \(M=[0,1]\), use the boundary defining function \(x(t)=t(1-t)\) and \(\mu=\chi(t)\,dt\), where \(\chi\) is smooth, nonnegative, one near zero, and supported away from one. The order-zero extendible dual is the dual of the boundary-vanishing continuous functions with uniform norm. If \(x\nu=\mu\) in this same dual, testing on compact interior subintervals forces \(d\nu=\chi(t)/[t(1-t)]\,dt\), whose total variation is infinite near zero. Such a finite measure cannot exist. A boundary delta would be zero in this extendible quotient and is not the counterexample.
~~~~

**Scope**  
What still holds: The finite smooth-function zero-extension identification used for 01NI and the intended infinite-order identity are unaffected.

**Attribution**  
Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EW203\_CON\_02

## PDE9-S9_EW203_CON_02

**Documented** · fixed-order boundary division is not surjective

PDF pp. 6--7 and 32; fixed-order analogue paragraph at the end of Section 6.3, referring to (6.12).

*Version*  
06 · 2024

**Reading or claim**

~~~~text
The source asserts fixed-order Banach analogues of the displayed infinite-order identities, including surjectivity of multiplication by a boundary defining function.
~~~~

**Correction or proposal**

~~~~text
Division by the boundary function must be allowed to raise distributional order, or stated in the unrestricted distribution space. Do not retain this assertion at a fixed order.
~~~~

**Evidence**

~~~~text
On \(M=[0,1]\), use the boundary defining function \(x(t)=t(1-t)\) and \(\mu=\chi(t)\,dt\), where \(\chi\) is smooth, nonnegative, one near zero, and supported away from one. The order-zero extendible dual is the dual of the boundary-vanishing continuous functions with uniform norm. If \(x\nu=\mu\) in this same dual, testing on compact interior subintervals forces \(d\nu=\chi(t)/[t(1-t)]\,dt\), whose total variation is infinite near zero. Such a finite measure cannot exist. A boundary delta would be zero in this extendible quotient and is not the counterexample.
~~~~

**Scope**  
What still holds: The finite smooth-function zero-extension identification used for 01NI and the intended infinite-order identity are unaffected.

**Attribution**  
Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EW203\_CON\_02

## PDE10-S9_EW203_CON_03

**Documented** · smooth densities are not norm dense at fixed distributional order

PDF pp. 7 and 32; the fixed-order analogues of dense inclusions (6.10)--(6.11).

*Version*  
06 · 2024

**Reading or claim**

~~~~text
The final paragraph also carries the density assertions to the fixed-order Banach setting.
~~~~

**Correction or proposal**

~~~~text
State the appropriate weak-star or distributional density, or remove the fixed-order norm-density assertion.
~~~~

**Evidence**

~~~~text
Fix an interior point \(p\). For any continuous density \(f(t)\,dt\), choose smooth \(0\leq\phi_\varepsilon\leq1\) with \(\phi_\varepsilon(p)=1\) and support shrinking to \(p\). Then \(\langle\delta_p-f(t)\,dt,\phi_\varepsilon\rangle\to1\), so the order-zero dual norm distance is at least one. Smooth densities cannot be dense in that norm.
~~~~

**Scope**  
What still holds: This is distinct from the original author finding about the closed, proper space of smooth functions flat at the boundary inside all smooth functions.

**Attribution**  
Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EW203\_CON\_03

## PDE9-S9_EW203_CON_03

**Documented** · smooth densities are not norm dense at fixed distributional order

PDF pp. 7 and 32; the fixed-order analogues of dense inclusions (6.10)--(6.11).

*Version*  
06 · 2024

**Reading or claim**

~~~~text
The final paragraph also carries the density assertions to the fixed-order Banach setting.
~~~~

**Correction or proposal**

~~~~text
State the appropriate weak-star or distributional density, or remove the fixed-order norm-density assertion.
~~~~

**Evidence**

~~~~text
Fix an interior point \(p\). For any continuous density \(f(t)\,dt\), choose smooth \(0\leq\phi_\varepsilon\leq1\) with \(\phi_\varepsilon(p)=1\) and support shrinking to \(p\). Then \(\langle\delta_p-f(t)\,dt,\phi_\varepsilon\rangle\to1\), so the order-zero dual norm distance is at least one. Smooth densities cannot be dense in that norm.
~~~~

**Scope**  
What still holds: This is distinct from the original author finding about the closed, proper space of smooth functions flat at the boundary inside all smooth functions.

**Attribution**  
Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EW203\_CON\_03

## PDE10-S9_EW203_CON_01

**Documented** · false density assertion for a closed proper subspace

Section 6.3, PDF p. 32, sentence introducing (6.10), compared with Section 6.2, p. 31.

*Version*  
06 · 2024

**Reading or claim**

~~~~text
The source calls all inclusions in (6.10) dense, including \(\dot C^\infty(M)\subset C^\infty(M)\).
~~~~

**Correction or proposal**

~~~~text
Exclude this middle inclusion from the density assertion. It is continuous, with closed proper image whenever the boundary is nonempty.
~~~~

**Evidence**

~~~~text
The sentence introducing (6.10) calls all the displayed inclusions dense. The middle inclusion \(\dot C^\infty(M)\subset C^\infty(M)\) has closed proper image whenever the boundary is nonempty: continuous boundary evaluation vanishes on the flat subspace and is one on the constant function. More generally the flat subspace is the intersection of kernels of continuous boundary-jet maps. This inclusion must be excluded from the density assertion. It does not refute the finite-order zero-extension identification used in 01NI.
~~~~

**Scope**  
What still holds: The zero-extension identification (6.4) and its finite-order analogue used in 01NI remain valid.

**Attribution**  
No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EW203\_CON\_01

## PDE9-S9_EW203_CON_01

**Documented** · false density assertion for a closed proper subspace

Section 6.3, PDF p. 32, sentence introducing (6.10), compared with Section 6.2, p. 31.

*Version*  
06 · 2024

**Reading or claim**

~~~~text
The source calls all inclusions in (6.10) dense, including \(\dot C^\infty(M)\subset C^\infty(M)\).
~~~~

**Correction or proposal**

~~~~text
Exclude this middle inclusion from the density assertion. It is continuous, with closed proper image whenever the boundary is nonempty.
~~~~

**Evidence**

~~~~text
The sentence introducing (6.10) calls all the displayed inclusions dense. The middle inclusion \(\dot C^\infty(M)\subset C^\infty(M)\) has closed proper image whenever the boundary is nonempty: continuous boundary evaluation vanishes on the flat subspace and is one on the constant function. More generally the flat subspace is the intersection of kernels of continuous boundary-jet maps. This inclusion must be excluded from the density assertion. It does not refute the finite-order zero-extension identification used in 01NI.
~~~~

**Scope**  
What still holds: The zero-extension identification (6.4) and its finite-order analogue used in 01NI remain valid.

**Attribution**  
No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EW203\_CON\_01
