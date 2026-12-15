# Kristensen, J. (2018). B4.3 Distribution theory and Fourier analysis: An introduction (Michaelmas Term; notes typed by G. Taujanskas). University of Oxford.

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented

## PDE10-S10_GA233_OXFORD_FTC_02

**Documented** · Missing reciprocal scale increment in the fundamental-theorem identity

Printed/physical53, difference-quotient display labeled FTC, before the topology sentence.

*Version*  
06

**Reading or claim**

~~~~text
The printed fundamental-theorem step equates
\[
 \frac{\rho_{\varepsilon+\varepsilon^{\prime}}(x-y)-\rho_\varepsilon(x-y)}{\varepsilon^{\prime}}
 \quad\hbox{to}\quad
 \int_0^1\frac{d}{dt}\rho_{\varepsilon+t\varepsilon^{\prime}}(x-y)\,dt.
\]
~~~~

**Correction or proposal**

~~~~text
Use either
\[
 \frac1{\varepsilon^{\prime}}\int_0^1\frac{d}{dt}
     \rho_{\varepsilon+t\varepsilon^{\prime}}(x-y)\,dt,
\]
or the equivalent expression
\[
 \int_0^1\left.\frac{d}{ds}\rho_s(x-y)\right|_{s=\varepsilon+t\varepsilon^{\prime}}\,dt.
\]
The latter tends to the intended scale derivative as the increment tends to zero.
~~~~

**Evidence**

~~~~text
The integral of the displayed derivative is the numerator itself. For any differentiable scalar function \(F\),
\[
 \int_0^1\frac{d}{dt}F(\varepsilon+t\varepsilon^{\prime})\,dt
 =F(\varepsilon+\varepsilon^{\prime})-F(\varepsilon).
\]
Consequently the right side is missing the factor \(1/\varepsilon^{\prime}\). Equivalently, the chain rule gives a factor \(\varepsilon^{\prime}\) inside the printed derivative, which must be divided out. The same calculation holds coefficientwise and for all spatial derivatives of the smooth mollifier.
~~~~

**Scope**  
What still holds: The source theorem and the current mathematical unit remain valid after the bounded repair. No global invalidity or priority claim is made.

**Attribution**  
The first four observations agree. The unrelated existing Demailly p27 support-variable finding is excluded. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_GA233\_OXFORD\_FTC\_02

## PDE10-S10_GA233_OXFORD_SCALE_01

**Documented** · Two extra inverse powers in an intermediate chain-rule expression

Printed/physical53, first multiline display after the construction of the compactly supported potential.

*Version*  
06

**Reading or claim**

~~~~text
With \(K=\Delta\Phi\), the middle term in the scale-derivative display is printed as
\[
 \varepsilon^{-n-1}\Delta_y\!\left(\Phi\!\left(\frac{x-y}{\varepsilon}\right)\right).
\]
It is equated to the following expression \(\Delta_y[\varepsilon^{1-n}\Phi((x-y)/\varepsilon)]\).
~~~~

**Correction or proposal**

~~~~text
Replace the middle expression by
\[
 \varepsilon^{-n-1}(\Delta\Phi)\!\left(\frac{x-y}{\varepsilon}\right)
 =\Delta_y\!\left[\varepsilon^{1-n}\Phi\!\left(\frac{x-y}{\varepsilon}\right)\right].
\]
Equivalently, if the Laplacian remains outside the composition, change its prefactor to \(\varepsilon^{1-n}\). The Weyl argument is unchanged.
~~~~

**Evidence**

~~~~text
The Laplacian in the composed variable supplies two inverse powers:
\[
 \Delta_y\!\left(\Phi\!\left(\frac{x-y}{\varepsilon}\right)\right)
 =\varepsilon^{-2}(\Delta\Phi)\!\left(\frac{x-y}{\varepsilon}\right).
\]
Thus the printed middle term is \(\varepsilon^{-n-3}(\Delta\Phi)((x-y)/\varepsilon)\), while the preceding scale derivative and the final term both equal \(\varepsilon^{-n-1}(\Delta\Phi)((x-y)/\varepsilon)\). The discrepancy is the intermediate expression only. The last displayed Laplacian has the correct scaling, and pairing it with a harmonic distribution still gives zero.
~~~~

**Scope**  
What still holds: The source theorem and the current mathematical unit remain valid after the bounded repair. No global invalidity or priority claim is made.

**Attribution**  
The first four observations agree. The unrelated existing Demailly p27 support-variable finding is excluded. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_GA233\_OXFORD\_SCALE\_01

## PDE10-S10_GA233_OXFORD_TOPOLOGY_03

**Documented** · Insufficiently strong convergence stated for passing a distribution through a limit

Printed/physical53, sentence immediately after the difference-quotient limit and its subsequent pairing with the distribution.

*Version*  
06

**Reading or claim**

~~~~text
After the difference-quotient limit, convergence is stated in \(\mathcal D^{\prime}(\Omega)\) with respect to the variable \(y\), and the proof passes the limit through an arbitrary distribution \(u\).
~~~~

**Correction or proposal**

~~~~text
State and prove convergence in \(\mathcal D(\Omega)\), with common compact support and uniform convergence of every spatial derivative, before applying \(u\). The printed weaker convergence is not false; it is insufficient as the stated justification. The corrected topology supplies the missing proof step and preserves Weyl regularity.
~~~~

**Evidence**

~~~~text
A distribution is continuous on the test-function space \(\mathcal D(\Omega)\); it is not a continuous functional on all of \(\mathcal D^{\prime}(\Omega)\). Weak distributional convergence alone is insufficient. For example, choose \(y_0\in\Omega\) and \(\chi\in C_c^\infty(\mathbb R^n)\) with \(\chi(0)=1\). For all sufficiently large integers \(j\), the functions \(q_j(y)=\chi(j(y-y_0))\) have support in \(\Omega\) and tend to zero in distributions, by the change of variables with factor \(j^{-n}\); yet \(\delta_{y_0}(q_j)=1\).

For the actual mollifier quotient the stronger assertion is true. Fix a positive scale \(\varepsilon\) and a center whose relevant kernel supports remain compactly inside \(\Omega\). The corrected integral formula expresses the quotient as an average of scale derivatives. When the increment is small, all supports lie in one compact subset of \(\Omega\), and every \(y\)-derivative converges uniformly by smooth dependence on the positive scale. This is precisely convergence in the test-function topology, which does justify the pairing.
~~~~

**Scope**  
What still holds: The source theorem and the current mathematical unit remain valid after the bounded repair. No global invalidity or priority claim is made.

**Attribution**  
The first four observations agree. The unrelated existing Demailly p27 support-variable finding is excluded. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_GA233\_OXFORD\_TOPOLOGY\_03
