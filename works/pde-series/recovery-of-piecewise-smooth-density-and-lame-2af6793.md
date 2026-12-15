# Recovery of piecewise smooth density and Lamé parameters from high-frequency exterior Cauchy data

Sombuddha Bhattacharyya; Maarten V. de Hoop; Vitaly Katsnelson; Gunther Uhlmann

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

18 documented

## PDE10-S9_EH188_BH_P20_RESCALING

**Documented** · duplicated rescaling and inconsistent normalization factors

AppendixA, p20, first display in the proof of Proposition3.3, with the definition of the test difference at the top of p21

*Version*  
05 · 2022

**Reading or claim**

~~~~text
The first intermediate line inserts an already rescaled \(f_\phi^\tau\) with an old-variable test and retains extra common factors \(\tau^{-n/2}\) in the subsequent old-variable pairings.
~~~~

**Correction or proposal**

~~~~text
Write \(D_\tau=\langle(f\circ\theta)^\tau_{\phi\circ\theta},u\rangle-\langle f_\phi^\tau\circ D\theta(x_0),u\rangle\), and let \(v^\tau\) be exactly the test difference defined on p21. Then \(D_\tau=\langle f_\phi^\tau,v^\tau\rangle\). Equivalently, \(\tau^{-n/2}D_\tau=\langle f,e^{-i\tau\phi}\,v^\tau(\sqrt\tau(\,\cdot-y_0))\rangle\).
~~~~

**Evidence**

~~~~text
Apply the two transpose formulas before introducing the rescaled input. Each term in the unnormalized difference has one factor equal to the rescaling volume prefactor. The definition of the rescaled distribution then gives the displayed exact identity, without a second rescaling. Verified in the p20image and the full author-TeX proof.
~~~~

**Scope**  
What still holds: Only the intermediate normalization algebra is corrected. The intended estimate follows from the corrected exact identity and a bounded test remainder.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EH188\_BH\_P20\_RESCALING

## PDE9-S9_EH188_BH_P20_RESCALING

**Documented** · duplicated rescaling and inconsistent normalization factors

AppendixA, p20, first display in the proof of Proposition3.3, with the definition of the test difference at the top of p21

*Version*  
05 · 2022

**Reading or claim**

~~~~text
The first intermediate line inserts an already rescaled \(f_\phi^\tau\) with an old-variable test and retains extra common factors \(\tau^{-n/2}\) in the subsequent old-variable pairings.
~~~~

**Correction or proposal**

~~~~text
Write \(D_\tau=\langle(f\circ\theta)^\tau_{\phi\circ\theta},u\rangle-\langle f_\phi^\tau\circ D\theta(x_0),u\rangle\), and let \(v^\tau\) be exactly the test difference defined on p21. Then \(D_\tau=\langle f_\phi^\tau,v^\tau\rangle\). Equivalently, \(\tau^{-n/2}D_\tau=\langle f,e^{-i\tau\phi}\,v^\tau(\sqrt\tau(\,\cdot-y_0))\rangle\).
~~~~

**Evidence**

~~~~text
Apply the two transpose formulas before introducing the rescaled input. Each term in the unnormalized difference has one factor equal to the rescaling volume prefactor. The definition of the rescaled distribution then gives the displayed exact identity, without a second rescaling. Verified in the p20image and the full author-TeX proof.
~~~~

**Scope**  
What still holds: Only the intermediate normalization algebra is corrected. The intended estimate follows from the corrected exact identity and a bounded test remainder.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EH188\_BH\_P20\_RESCALING

## PDE10-S9_EH188_BH_A2_SYMBOL_ORDER

**Documented** · unnormalized Taylor remainder has the wrong symbol order

AppendixA, p20, sentence preceding(A.2)and absolute remainder in(A.2)

*Version*  
05 · 2022

**Reading or claim**

~~~~text
Equation (A.2) gives an absolute second-order Taylor remainder \(O(\tau^{-1})\) for the displayed order-\(m\) symbol without first dividing by \(\tau^m\).
~~~~

**Correction or proposal**

~~~~text
On fixed compact rescaled variables with fixed nonzero reference covector, use \(O(\tau^{m-1})\) for the unnormalized second-order remainder. The \(O(\tau^{-1})\) bound applies after normalization by \(\tau^m\).
~~~~

**Evidence**

~~~~text
For the order-two symbol \(p(\eta)=\eta^2\), expansion at \(-\tau\) is exact: \[p(-\tau+\sqrt\tau\,\widetilde\eta)=\tau^2-2\tau^{3/2}\widetilde\eta+\tau\widetilde\eta^2.\] On a fixed nonzero rescaled argument, the omitted second-order term has size \(\tau\), contradicting the printed absolute \(O(\tau^{-1})\) bound.
~~~~

**Scope**  
What still holds: This is an adjacent symbol-order calculation. The present coordinate-test proofs do not use that pseudodifferential asymptotic argument; no conclusion about the full inverse-problem theorem follows from this local finding.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EH188\_BH\_A2\_SYMBOL\_ORDER

## PDE10-S9_EH188_BH_CLASSICAL_HOMOGENEOUS

**Documented** · classical symbol incorrectly identified with a homogeneous full symbol

AppendixA, p20, sentence preceding(A.2)and absolute remainder in(A.2)

*Version*  
05 · 2022

**Reading or claim**

~~~~text
The sentence preceding (A.2) infers that the full symbol \(p\) is homogeneous of degree \(m\) from classicality of the operator.
~~~~

**Correction or proposal**

~~~~text
Distinguish the homogeneous principal component \(p_m\) from the full classical expansion. Retain the lower-order terms and estimate them at their stated symbol orders.
~~~~

**Evidence**

~~~~text
The polynomial \(p(\eta)=\eta^2+\eta\) is a classical symbol of order two, with two homogeneous components, but \(p(\lambda\eta)\ne\lambda^2p(\eta)\) in general.
~~~~

**Scope**  
What still holds: The valid principal-symbol method can be used after that distinction; the current manuscript does not import an unverified full-symbol asymptotic proof.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EH188\_BH\_CLASSICAL\_HOMOGENEOUS

## PDE9-S9_EH188_BH_A2_SYMBOL_ORDER

**Documented** · unnormalized Taylor remainder has the wrong symbol order

AppendixA, p20, sentence preceding(A.2)and absolute remainder in(A.2)

*Version*  
05 · 2022

**Reading or claim**

~~~~text
Equation (A.2) gives an absolute second-order Taylor remainder \(O(\tau^{-1})\) for the displayed order-\(m\) symbol without first dividing by \(\tau^m\).
~~~~

**Correction or proposal**

~~~~text
On fixed compact rescaled variables with fixed nonzero reference covector, use \(O(\tau^{m-1})\) for the unnormalized second-order remainder. The \(O(\tau^{-1})\) bound applies after normalization by \(\tau^m\).
~~~~

**Evidence**

~~~~text
For the order-two symbol \(p(\eta)=\eta^2\), expansion at \(-\tau\) is exact: \[p(-\tau+\sqrt\tau\,\widetilde\eta)=\tau^2-2\tau^{3/2}\widetilde\eta+\tau\widetilde\eta^2.\] On a fixed nonzero rescaled argument, the omitted second-order term has size \(\tau\), contradicting the printed absolute \(O(\tau^{-1})\) bound.
~~~~

**Scope**  
What still holds: This is an adjacent symbol-order calculation. The present coordinate-test proofs do not use that pseudodifferential asymptotic argument; no conclusion about the full inverse-problem theorem follows from this local finding.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EH188\_BH\_A2\_SYMBOL\_ORDER

## PDE9-S9_EH188_BH_CLASSICAL_HOMOGENEOUS

**Documented** · classical symbol incorrectly identified with a homogeneous full symbol

AppendixA, p20, sentence preceding(A.2)and absolute remainder in(A.2)

*Version*  
05 · 2022

**Reading or claim**

~~~~text
The sentence preceding (A.2) infers that the full symbol \(p\) is homogeneous of degree \(m\) from classicality of the operator.
~~~~

**Correction or proposal**

~~~~text
Distinguish the homogeneous principal component \(p_m\) from the full classical expansion. Retain the lower-order terms and estimate them at their stated symbol orders.
~~~~

**Evidence**

~~~~text
The polynomial \(p(\eta)=\eta^2+\eta\) is a classical symbol of order two, with two homogeneous components, but \(p(\lambda\eta)\ne\lambda^2p(\eta)\) in general.
~~~~

**Scope**  
What still holds: The valid principal-symbol method can be used after that distinction; the current manuscript does not import an unverified full-symbol asymptotic proof.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EH188\_BH\_CLASSICAL\_HOMOGENEOUS

## PDE10-S9_EH188_BH_A4_CENTER

**Documented** · missing base point in an inverse-map Taylor identity

AppendixA, p21, equation(A.4)

*Version*  
05 · 2022

**Reading or claim**

~~~~text
The inverse-map argument loses \(y_0\) although the preceding Taylor expansion is centered at \(y_0\).
~~~~

**Correction or proposal**

~~~~text
The left side is \(\sqrt\tau\,[\theta^{-1}(y_0+y/\sqrt\tau)-x_0]\). Its first-order term is \(Ay\), where \(A=D\theta^{-1}(y_0)\).
~~~~

**Evidence**

~~~~text
For the translation \(\theta(x)=x+b\), with \(x_0=0\), \(y_0=b\ne0\), the printed left side is \(y-\sqrt\tau b\), while its right side is \(y\). Restoring the center makes the equality exact. The source image and TeX confirm the omission.
~~~~

**Scope**  
What still holds: A missing center in one displayed identity; the valid centered Taylor expansion immediately above it remains usable.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EH188\_BH\_A4\_CENTER

## PDE9-S9_EH188_BH_A4_CENTER

**Documented** · missing base point in an inverse-map Taylor identity

AppendixA, p21, equation(A.4)

*Version*  
05 · 2022

**Reading or claim**

~~~~text
The inverse-map argument loses \(y_0\) although the preceding Taylor expansion is centered at \(y_0\).
~~~~

**Correction or proposal**

~~~~text
The left side is \(\sqrt\tau\,[\theta^{-1}(y_0+y/\sqrt\tau)-x_0]\). Its first-order term is \(Ay\), where \(A=D\theta^{-1}(y_0)\).
~~~~

**Evidence**

~~~~text
For the translation \(\theta(x)=x+b\), with \(x_0=0\), \(y_0=b\ne0\), the printed left side is \(y-\sqrt\tau b\), while its right side is \(y\). Restoring the center makes the equality exact. The source image and TeX confirm the omission.
~~~~

**Scope**  
What still holds: A missing center in one displayed identity; the valid centered Taylor expansion immediately above it remains usable.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EH188\_BH\_A4\_CENTER

## PDE10-S9_EH188_BH_A5_COEFFICIENT_ARGUMENT

**Documented** · inconsistent rescaled argument of a Taylor coefficient

AppendixA, p21, equation(A.5), compared with the preceding inverse and test Taylor formulas

*Version*  
05 · 2022

**Reading or claim**

~~~~text
Equation (A.5) uses a coefficient evaluated at \(y/\tau\), while the inverse expansion immediately above evaluates it at \(y/\sqrt\tau\).
~~~~

**Correction or proposal**

~~~~text
Use the same inverse-Taylor scale \(y/\sqrt\tau\) throughout, or the exact integral remainder \(R_\rho(y)=\int_0^1(1-s)D^2g(y_0+s\rho y)[y,y]\,ds\), with \(\rho=\tau^{-1/2}\).
~~~~

**Evidence**

~~~~text
In one dimension, let \(g(Y)=Y+cY^2+dY^3\) near zero, with \(d\ne0\), so the exact Taylor coefficient is \(b(Y)=c+dY\). The coefficients \(b(y/\tau)\) and \(b(y/\sqrt\tau)\) differ for generic \(y\) and \(\tau>1\). This is visible in the actual page, not an extraction artifact.
~~~~

**Scope**  
What still holds: The centered inverse expansion has a uniformly bounded smooth remainder on fixed compacts; this correction preserves its intended first-order rate.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EH188\_BH\_A5\_COEFFICIENT\_ARGUMENT

## PDE10-S9_EH188_BH_A5_INCREMENT

**Documented** · test Taylor increment is not consistently preserved

AppendixA, p21, equation(A.5), compared with the preceding inverse and test Taylor formulas

*Version*  
05 · 2022

**Reading or claim**

~~~~text
The displayed (A.5) substitutes a full inverse-map argument where the test Taylor formula requires its increment from \(Ay\), and its preceding displayed test argument also mixes the Taylor derivative coefficient into that argument.
~~~~

**Correction or proposal**

~~~~text
Put \(\rho=\tau^{-1/2}\), \(g=\theta^{-1}\), \(A=Dg(y_0)\), \(R_\rho(y)=\int_0^1(1-s)D^2g(y_0+s\rho y)[y,y]ds\), \(J_\rho(y)=|\det Dg(y_0+\rho y)|\), and \(C_\rho=(J_\rho-J_0)/\rho\). Then the exact test difference is \(v^\tau(y)=\rho\{J_\rho(y)\int_0^1Du(Ay+s\rho R_\rho(y))\cdot R_\rho(y)ds+C_\rho(y)u(Ay)\}\).
~~~~

**Evidence**

~~~~text
The defining identity \(u(z+h)-u(z)=\int_0^1Du(z+sh)\cdot h\,ds\) uses the increment \(h\), not the full displaced point. For \(u(z)=z^2\), its Taylor coefficient is \(2z+h\); replacing \(h\) by \(z+h\) changes that coefficient to \(3z+h\). The resulting extra term is generally nonzero.
~~~~

**Scope**  
What still holds: The exact integral identity, followed by a fixed cutoff around the common transformed support, supplies the intended bounded test remainder. It repairs the displayed algebra without asserting that the paper's final inverse result is false.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EH188\_BH\_A5\_INCREMENT

## PDE9-S9_EH188_BH_A5_COEFFICIENT_ARGUMENT

**Documented** · inconsistent rescaled argument of a Taylor coefficient

AppendixA, p21, equation(A.5), compared with the preceding inverse and test Taylor formulas

*Version*  
05 · 2022

**Reading or claim**

~~~~text
Equation (A.5) uses a coefficient evaluated at \(y/\tau\), while the inverse expansion immediately above evaluates it at \(y/\sqrt\tau\).
~~~~

**Correction or proposal**

~~~~text
Use the same inverse-Taylor scale \(y/\sqrt\tau\) throughout, or the exact integral remainder \(R_\rho(y)=\int_0^1(1-s)D^2g(y_0+s\rho y)[y,y]\,ds\), with \(\rho=\tau^{-1/2}\).
~~~~

**Evidence**

~~~~text
In one dimension, let \(g(Y)=Y+cY^2+dY^3\) near zero, with \(d\ne0\), so the exact Taylor coefficient is \(b(Y)=c+dY\). The coefficients \(b(y/\tau)\) and \(b(y/\sqrt\tau)\) differ for generic \(y\) and \(\tau>1\). This is visible in the actual page, not an extraction artifact.
~~~~

**Scope**  
What still holds: The centered inverse expansion has a uniformly bounded smooth remainder on fixed compacts; this correction preserves its intended first-order rate.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EH188\_BH\_A5\_COEFFICIENT\_ARGUMENT

## PDE9-S9_EH188_BH_A5_INCREMENT

**Documented** · test Taylor increment is not consistently preserved

AppendixA, p21, equation(A.5), compared with the preceding inverse and test Taylor formulas

*Version*  
05 · 2022

**Reading or claim**

~~~~text
The displayed (A.5) substitutes a full inverse-map argument where the test Taylor formula requires its increment from \(Ay\), and its preceding displayed test argument also mixes the Taylor derivative coefficient into that argument.
~~~~

**Correction or proposal**

~~~~text
Put \(\rho=\tau^{-1/2}\), \(g=\theta^{-1}\), \(A=Dg(y_0)\), \(R_\rho(y)=\int_0^1(1-s)D^2g(y_0+s\rho y)[y,y]ds\), \(J_\rho(y)=|\det Dg(y_0+\rho y)|\), and \(C_\rho=(J_\rho-J_0)/\rho\). Then the exact test difference is \(v^\tau(y)=\rho\{J_\rho(y)\int_0^1Du(Ay+s\rho R_\rho(y))\cdot R_\rho(y)ds+C_\rho(y)u(Ay)\}\).
~~~~

**Evidence**

~~~~text
The defining identity \(u(z+h)-u(z)=\int_0^1Du(z+sh)\cdot h\,ds\) uses the increment \(h\), not the full displaced point. For \(u(z)=z^2\), its Taylor coefficient is \(2z+h\); replacing \(h\) by \(z+h\) changes that coefficient to \(3z+h\). The resulting extra term is generally nonzero.
~~~~

**Scope**  
What still holds: The exact integral identity, followed by a fixed cutoff around the common transformed support, supplies the intended bounded test remainder. It repairs the displayed algebra without asserting that the paper's final inverse result is false.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EH188\_BH\_A5\_INCREMENT

## PDE10-S9_EH188_BH_QUOTIENT_HALFORDER

**Documented** · coordinate comparison estimate does not reach the stated quotient

Definition3.1, p9, compared with Proposition3.3and Corollary3.4, p10

*Version*  
05 · 2022

**Reading or claim**

~~~~text
The displayed symbol quotient is \(S^N/S^{N-1}\), while the coordinate comparison gives only an \(O(\tau^{N-1/2})\) remainder.
~~~~

**Correction or proposal**

~~~~text
The stated comparison alone proves equality modulo \(S^{N-1/2}\), not modulo the smaller \(S^{N-1}\). A coordinate rule in the printed quotient needs an additional argument or a changed quotient convention.
~~~~

**Evidence**

~~~~text
For any fixed nonzero distribution \(w\), the family \(\tau^{N-1/2}w\) is of order \(N-1/2\), but dividing by \(\tau^{N-1}\) leaves \(\tau^{1/2}w\), which is unbounded on a test detecting \(w\). Thus the logical implication between the two displayed orders does not hold. The quotient and remainder have been independently verified in the actual p9andp10images.
~~~~

**Scope**  
What still holds: A mismatch between the stated proof estimate and the displayed quotient, independently checked after root raised it. This is not a claim that the full inverse problem or every possible coordinate rule is false.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EH188\_BH\_QUOTIENT\_HALFORDER

## PDE9-S9_EH188_BH_QUOTIENT_HALFORDER

**Documented** · coordinate comparison estimate does not reach the stated quotient

Definition3.1, p9, compared with Proposition3.3and Corollary3.4, p10

*Version*  
05 · 2022

**Reading or claim**

~~~~text
The displayed symbol quotient is \(S^N/S^{N-1}\), while the coordinate comparison gives only an \(O(\tau^{N-1/2})\) remainder.
~~~~

**Correction or proposal**

~~~~text
The stated comparison alone proves equality modulo \(S^{N-1/2}\), not modulo the smaller \(S^{N-1}\). A coordinate rule in the printed quotient needs an additional argument or a changed quotient convention.
~~~~

**Evidence**

~~~~text
For any fixed nonzero distribution \(w\), the family \(\tau^{N-1/2}w\) is of order \(N-1/2\), but dividing by \(\tau^{N-1}\) leaves \(\tau^{1/2}w\), which is unbounded on a test detecting \(w\). Thus the logical implication between the two displayed orders does not hold. The quotient and remainder have been independently verified in the actual p9andp10images.
~~~~

**Scope**  
What still holds: A mismatch between the stated proof estimate and the displayed quotient, independently checked after root raised it. This is not a claim that the full inverse problem or every possible coordinate rule is false.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EH188\_BH\_QUOTIENT\_HALFORDER

## PDE10-S9_EH188_BH_REGULAR_CENTER

**Documented** · wrong center in the regular-function rescaling sentence

Section3.1, p9, regular-function sentence immediately following the rescaling pairing

*Version*  
05 · 2022

**Reading or claim**

~~~~text
The regular-function coordinate is printed as \((x-x_0)/\sqrt\tau\).
~~~~

**Correction or proposal**

~~~~text
With new variable \(z\), the stated pairing gives \(f_\phi^\tau(z)=f(x_0+z/\sqrt\tau)\exp[-i\tau\phi(x_0+z/\sqrt\tau)]\).
~~~~

**Evidence**

~~~~text
Set the old integration variable to the center plus the new variable divided by the square root of the parameter. Its volume factor cancels the prefactor in the pairing. The native PDF, actual p9image and held TeX all contain the printed centering, so this is not an OCR diagnosis.
~~~~

**Scope**  
What still holds: Correction of the regular-function explanatory sentence. The preceding distributional pairing remains the definition used in this packet.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EH188\_BH\_REGULAR\_CENTER

## PDE9-S9_EH188_BH_REGULAR_CENTER

**Documented** · wrong center in the regular-function rescaling sentence

Section3.1, p9, regular-function sentence immediately following the rescaling pairing

*Version*  
05 · 2022

**Reading or claim**

~~~~text
The regular-function coordinate is printed as \((x-x_0)/\sqrt\tau\).
~~~~

**Correction or proposal**

~~~~text
With new variable \(z\), the stated pairing gives \(f_\phi^\tau(z)=f(x_0+z/\sqrt\tau)\exp[-i\tau\phi(x_0+z/\sqrt\tau)]\).
~~~~

**Evidence**

~~~~text
Set the old integration variable to the center plus the new variable divided by the square root of the parameter. Its volume factor cancels the prefactor in the pairing. The native PDF, actual p9image and held TeX all contain the printed centering, so this is not an OCR diagnosis.
~~~~

**Scope**  
What still holds: Correction of the regular-function explanatory sentence. The preceding distributional pairing remains the definition used in this packet.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EH188\_BH\_REGULAR\_CENTER

## PDE10-S9_EH188_BH_EQ3.1_PHASE

**Documented** · phase sign conflicts with the defining rescaling

Section3.2, p10, equation(3.1), compared with the p9definition and(3.2)

*Version*  
05 · 2022

**Reading or claim**

~~~~text
The two exponential factors in(3.1)have positive phase, whereas the defining rescaling and(3.2)use negative phase.
~~~~

**Correction or proposal**

~~~~text
Both exponentials in(3.1)must be \(e^{-i\tau\phi(\theta(x))}\) and \(e^{-i\tau\phi(y)}\), respectively.
~~~~

**Evidence**

~~~~text
Insert the actual definition into the left-hand side and then apply the inverse-density pullback. Neither operation conjugates the complex-linear pairing or reverses the phase. The p10image and exact TeX agree.
~~~~

**Scope**  
What still holds: A sign error in the expanded pairing, not a counterexample to the intended coordinate-comparison estimate.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_EH188\_BH\_EQ3.1\_PHASE

## PDE9-S9_EH188_BH_EQ3.1_PHASE

**Documented** · phase sign conflicts with the defining rescaling

Section3.2, p10, equation(3.1), compared with the p9definition and(3.2)

*Version*  
05 · 2022

**Reading or claim**

~~~~text
The two exponential factors in(3.1)have positive phase, whereas the defining rescaling and(3.2)use negative phase.
~~~~

**Correction or proposal**

~~~~text
Both exponentials in(3.1)must be \(e^{-i\tau\phi(\theta(x))}\) and \(e^{-i\tau\phi(y)}\), respectively.
~~~~

**Evidence**

~~~~text
Insert the actual definition into the left-hand side and then apply the inverse-density pullback. Neither operation conjugates the complex-linear pairing or reverses the phase. The p10image and exact TeX agree.
~~~~

**Scope**  
What still holds: A sign error in the expanded pairing, not a counterexample to the intended coordinate-comparison estimate.

**Attribution**  
No human-expert or formal-machine verification is recorded. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_EH188\_BH\_EQ3.1\_PHASE
