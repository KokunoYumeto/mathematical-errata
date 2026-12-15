# Lebl, J. (2026, November 5). Guide to cultivating complex analysis: Working the complex field (Version1.10). https://www.jirka.org/ca/ca.pdf

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## PDE10-S10_FR224_LEBL_01

**Documented** · Incorrect nowhere-continuity conclusion for a dense logarithmic-pole sum

Printed/physical p192, Exercise7.4.13(c), with the natural extended-real topology expressly specified in preceding part(b).

*Version*  
03

**Reading or claim**

~~~~text
For a bounded open set \(U\subset\mathbb C\) and a dense sequence \(\{p_n\}\subset U\), Exercise7.4.13(c) asserts that \[f(z)=\sum_{n=1}^{\infty}2^{-n}\log|z-p_n|\] is nowhere continuous. The preceding part(b) explicitly uses the natural topology on \(\mathbb R\cup\{-\infty\}\).
~~~~

**Correction or proposal**

~~~~text
Replace the conclusion in(c) by: the function is discontinuous at every finite-valued point, hence almost everywhere, and continuous at every point where it is negative infinite, in the natural extended-real topology. The negative-infinite locus is dense and has planar measure zero. Part(a)'s subharmonicity remains valid. Part(b) is unchanged: at zero its displayed example is finite because \(\sum 2^{-n}\log(n+1)<\infty\), while its negative-infinite poles approach zero.
~~~~

**Evidence**

~~~~text
Set \(M=\log\max(1,\operatorname{diam}U)\). Each logarithm is at most \(M\), and the upper-semicontinuous functions \[h_N(z)=\sum_{n=1}^{N}2^{-n}\log|z-p_n|+2^{-N}M\] decrease to \(f\). Hence \(f\) is upper semicontinuous. At any point where \(f=-\infty\), this implies continuity in the declared extended-real topology: every finite upper threshold holds throughout a neighborhood. In particular, at each pole, \[f(z)\leq2^{-k}\log|z-p_k|+(1-2^{-k})M\longrightarrow-\infty\quad(z\to p_k).\] Thus the dense pole set consists of continuity points, contradicting nowhere continuity. At every finite-valued point a sequence of poles converges to it, proving discontinuity there. Finally, \(M-f\) is a nonnegative weighted sum, and \[\int_U\bigl(M-\log|z-p_n|\bigr)\,dA(z)\leq M|U|+2\pi\int_0^1-r\log r\,dr=M|U|+\frac{\pi}{2}.\] Tonelli's theorem therefore makes \(M-f\) integrable. The negative-infinite locus is a dense set of planar measure zero, and it is exactly the continuity set.
~~~~

**Scope**  
What still holds: Subharmonicity and part(b) remain correct. Only the continuity conclusion in part(c) is corrected. No current mathematical unit statement or proof changes.

**Attribution**  
Scope is the specified Version1.10 November5,2026 Exercise7.4.13(c), not other editions. No human-expert or formal-machine certification is claimed. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_FR224\_LEBL\_01
