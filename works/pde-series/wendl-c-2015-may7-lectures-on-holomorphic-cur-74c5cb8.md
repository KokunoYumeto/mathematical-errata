# Wendl, C. (2015, May7). Lectures on holomorphic curves in symplectic and contact geometry (Version3.3).

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## PDE9-S9_FJ216_WENDL_01

**Documented** · Missing dimension factor in the off-diagonal Hessian

Version3.3, printed p.65 / physical spread39, off-diagonal Hessian formula in Example2.6.23.

*Version*  
06

**Reading or claim**

~~~~text
For \(j\ne k\), the source prints \(\partial_j\partial_kK=x_jx_k/(\operatorname{Vol}(S^{n-1})|x|^{n+2})\).
~~~~

**Correction or proposal**

~~~~text
Insert the factor \(n\) in the off-diagonal kernel. The principal-value prescription and diagonal Dirac coefficient then give the full distributional Hessian.
~~~~

**Evidence**

~~~~text
Differentiating its correct preceding formula \(\partial_jK=-x_j/(\operatorname{Vol}(S^{n-1})|x|^n)\) gives \(n x_jx_k/(\operatorname{Vol}(S^{n-1})|x|^{n+2})\). In dimension two at \(x=(1,1)\), the correct value is \(1/(4\pi)\), whereas the printed formula gives \(1/(8\pi)\). The diagonal formula on the same page already contains the dimension through its sum. Reviewer check: Differentiating the immediately preceding first derivative \(-x_j/(\sigma_{n-1}|x|^n)\) with respect to a different coordinate produces the factor \(n\). For \(n=2\) and \(x=(1,1)\), the actual mixed derivative is \(1/(4\pi)\), whereas the printed off-diagonal formula gives \(1/(8\pi)\).
~~~~

**Scope**  
What still holds: The fundamental solution and the qualitative singular-integral construction remain valid. The supplied detailed proof uses the corrected coefficient.

**Attribution**  
Independent discovery, later corroboration and the corrected literal reading remain explicit. No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FJ216\_WENDL\_01
