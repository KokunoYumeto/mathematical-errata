# Lecture 3: The Schwartz space, Math 526, Spring 2013

Smith, H.

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## PDE10-S10_GI241_SMITH_SUBSTITUTION_01

**Documented** · Sign in the final convolution-proof substitution

Slide 2, final change-of-variable sentence following the full Fourier convolution integral chain.

*Version*  
07 · 2013

**Reading or claim**

~~~~text
The proof of the convolution formula concludes the displayed change of variables with \(z=x+y\).
~~~~

**Correction or proposal**

~~~~text
Replace the final substitution sentence by \(z=x-y\), keeping the integral chain and the Fourier convolution theorem unchanged.
~~~~

**Evidence**

~~~~text
The preceding integrand is \(e^{-ix\cdot\xi}f(x-y)\). Its displayed transformed integrand is \(e^{-iz\cdot\xi}f(z)e^{-iy\cdot\xi}\), which uses \(x=z+y\) and hence \(z=x-y\). The printed substitution \(z=x+y\) would instead give \(f(z-2y)\) and the opposite translated phase. The displayed convolution identity itself is correct.
~~~~

**Scope**  
What still holds: The displayed integral chain and Fourier convolution theorem are correct. The subsequent inspected Schwartz seminorm, completeness and cutoff arguments are unaffected. This is a bounded substitution sentence correction, not a defect in the theorem.

**Attribution**  
These are bounded mathematical checks with explicit locator-led chronology, not human-expert or formal-machine certification. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_GI241\_SMITH\_SUBSTITUTION\_01
