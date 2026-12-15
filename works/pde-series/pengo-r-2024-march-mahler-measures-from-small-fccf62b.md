# Pengo, R. (2024, March). Mahler measures: From small heights to big conjectures. Spring school Zeta functions, dynamics and analytic number theory, Göttingen.

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## PDE10-S10_FZ232_PENGO_ENDPOINT_04

**Documented** · Invalid roots-of-unity Riemann sum at a logarithmic boundary zero

Lemma1.1 proof, printed2, uniform roots-of-unity Riemann-sum display

*Version*  
06

**Reading or claim**

~~~~text
The proof asserts, for every \(r>0\), \[\int_0^1\log|e^{2\pi it}-r|\,dt=\lim_{n\to\infty}\frac1n\sum_{k=1}^n\log|e^{2\pi ik/n}-r|=\lim_{n\to\infty}\frac{\log|1-r^n|}{n}=\log\max\{r,1\}.\]
~~~~

**Correction or proposal**

~~~~text
Keep that Riemann-sum argument for \(r\ne1\), where the integrand is continuous. For \(r=1\), let \(s\uparrow1\), with \(1/2\le s<1\). Then \(|e^{2\pi it}-s|^2=(1-s)^2+4s\sin^2(\pi t)\), so \(\sqrt2|\sin\pi t|\le |e^{2\pi it}-s|\le2\). An integrable bound \(C+|\log t|+|\log(1-t)|\) dominates the absolute logarithms off the endpoints. Dominated convergence therefore gives the integral at \(r=1\) as the limit of the zero integrals for \(s<1\). This completes the stated lemma and leaves its Mahler corollary unchanged.
~~~~

**Evidence**

~~~~text
At \(r=1\), every displayed finite sum contains its term \(k=n\), which is \(\log0=-\infty\); equivalently \(\log|1-r^n|/n=-\infty\) for every \(n\). These expressions cannot converge to the asserted finite value zero. The integral is nevertheless finite: \(|e^{2\pi it}-1|=2|\sin\pi t|\), whose logarithmic endpoint singularities are integrable. Thus the invalid step is the roots-of-unity Riemann-sum argument at the boundary, not the lemma.
~~~~

**Scope**  
What still holds: The exact logarithmic-factor identity and its Mahler-measure corollary remain true. The printed boundary Riemann-sum step is invalid; the stated dominated-convergence argument supplies that endpoint.

**Attribution**

~~~~text
No human expert or formal-machine certification is claimed. Both independently observed that every sampled sum at \(r=1\) contains \(\log0\), then verified integrability of the sine logarithm and the uniform endpoint majorant that proves the missing limit. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).
~~~~

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_FZ232\_PENGO\_ENDPOINT\_04
