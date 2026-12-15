# Carlsson, H. (2025). Lecture notes on Distributions. Chalmers University of Technology.

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## PDE10-S10_FZ232_CARLSSON_MEAN_VALUE_01

**Documented** · False unnecessary derivative at the origin

Theorem 17.2 proof, printed p.76, sentence after G(z)=F(z^2); Fourier convention p.49 and compact-distribution transform p.65

*Version*  
06

**Reading or claim**

~~~~text
The proof defines \(\langle\Lambda,\phi\rangle=\int_{S^{n-1}}\phi(y)\,d\sigma(y)-\omega_n\phi(0)\), writes \(G(z)=\widehat\Lambda(z,0,\ldots,0)=F(z^2)\), and asserts \(F(0)=0\) and \(F^{\prime}(0)=0\). Here \(\omega_n=\sigma(S^{n-1})\) is the surface area of the unit sphere.
~~~~

**Correction or proposal**

~~~~text
Delete the assertion \(F^{\prime}(0)=0\). The true condition \(F(0)=0\) alone makes \(F(w)/w\) entire, with removable value \(F^{\prime}(0)=-\omega_n/(2n)\) at zero. This correction concerns this one unnecessary derivative claim; the mean-value theorem itself is unaffected.
~~~~

**Evidence**

~~~~text
With the stated Fourier convention, \(G(z)=\int_{S^{n-1}}e^{-izy_1}\,d\sigma(y)-\omega_n\). Differentiating twice gives \(G^{\prime\prime}(0)=-\int_{S^{n-1}}y_1^2\,d\sigma=-\omega_n/n\): symmetry makes the \(n\) coordinate square integrals equal and their sum is \(\omega_n\). Since \(G(z)=F(z^2)\), one has \(G^{\prime\prime}(0)=2F^{\prime}(0)\), hence \(F^{\prime}(0)=-\omega_n/(2n)\ne0\).
~~~~

**Scope**  
What still holds: The sphere mean-value theorem remains valid. Only the unnecessary derivative assertion is refuted; the quotient needs the true zero-value condition. No assessment of other adjacent Fourier calculations is claimed.

**Attribution**

~~~~text
No human expert or formal-machine certification is claimed. Both independently differentiated the Fourier transform twice and used sphere symmetry to obtain \(F^{\prime}(0)=-\omega_n/(2n)\), while confirming that \(F(0)=0\) suffices for the removable quotient. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).
~~~~

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_FZ232\_CARLSSON\_MEAN\_VALUE\_01
