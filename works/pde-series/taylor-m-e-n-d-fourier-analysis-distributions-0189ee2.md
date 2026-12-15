# Taylor, M. E. (n.d.). Fourier analysis, distributions, and constant-coefficient linear PDE \[Author-hosted lecture notes\]. University of North Carolina at Chapel Hill.

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## PDE9-S9_FH214_TAY_01

**Documented** · reversed lower-jet dilation exponent

Printed/physical 80, equation (8.42), with dilation convention (8.1)–(8.4) on 75 and the subtraction (8.43)–(8.44) on 81.

*Version*  
06

**Reading or claim**

~~~~text
The lower-jet term in (8.42) uses \(t^m\gamma_\alpha(t^{|\alpha|-j}-1)\delta^{(\alpha)}\), for \(m=-n-j\) and \(|\alpha|<j\).
~~~~

**Correction or proposal**

~~~~text
Replace \(t^{|\alpha|-j}-1\) by \(t^{j-|\alpha|}-1\) in the lower-jet sum of (8.42), retaining the logarithmic top-jet term.
~~~~

**Evidence**

~~~~text
The source convention gives \(D(t)\delta^{(\alpha)}=t^{-n-|\alpha|}\delta^{(\alpha)}\). Subtracting \(\gamma_\alpha\delta^{(\alpha)}\) as in (8.43) therefore removes a term \(t^m\gamma_\alpha(t^{j-|\alpha|}-1)\delta^{(\alpha)}\), rather than the printed inverse power. The coefficient need not vanish. Take \(n=j=1\), \(m=-2\), \(u_m(x)=|x|^{-2}\), and \(\varphi(x)=e^{-x^2}\) in (8.38). The odd first Taylor term integrates to zero. The cutoff-change integral is \(I(t)=\int_{\mathbb R}(e^{-t^2x^2}-e^{-x^2})x^{-2}\,dx=-2\sqrt\pi(t-1)\): differentiating under the integral for \(t>0\) gives \(I^{\prime}(t)=-2t\int e^{-t^2x^2}\,dx=-2\sqrt\pi\), and \(I(1)=0\). Thus (8.41) gives the exact anomaly \(D(t)E=t^{-2}E+2\sqrt\pi\,t^{-2}(t-1)\delta_0\). The resonant first-jet residue vanishes by evenness. No constant coefficient can replace \(t-1\) by \(t^{-1}-1\) for every positive \(t\). Distinct-worker corroboration: The source pullback convention yields \(D(t)\delta^{(\alpha)}=t^{-n-|\alpha|}\delta^{(\alpha)}\). A constant subtraction of a lower jet therefore requires \(t^m(t^{j-|\alpha|}-1)\), so that (8.43) cancels this anomaly. For a nonzero example, put \(n=j=1\), \(u_m(x)=|x|^{-2}\), and \(\varphi(x)=e^{-x^2}\). The first-derivative Taylor term vanishes by parity. Direct differentiation of \(A(t)=\int_{\mathbb R}(e^{-x^2}-e^{-t^2x^2})x^{-2}\,dx\) gives \(A^{\prime}(t)=2t\int_{\mathbb R}e^{-t^2x^2}\,dx=2\sqrt\pi\), while \(A(1)=0\). Thus the exact anomaly is \(2\sqrt\pi\,t^{-2}(t-1)\delta_0\), which cannot equal \(\gamma t^{-2}(t^{-1}-1)\delta_0\) for a constant \(\gamma\) and all \(t>0\).
~~~~

**Scope**  
What still holds: The point-jet renormalization in (8.43) then yields (8.44), and the stated logarithmic Fourier-transform structure keeps its intended form. The selected FH proofs do not rely on (8.42).

**Attribution**  
No human-expert or formal-machine certification is recorded. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FH214\_TAY\_01
