# On compact Kähler surfaces

Nicholas Buchdahl

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## S6-IE21

**Documented** · paragraph: A weak-limit qualification in Buchdahl

pp. 295–297, especially p. 296

*Version*  
Annales de l'Institut Fourier, 49(1):287–302, 1999; doi:10.5802/aif.1674; URL https://www.numdam.org/article/AIF\_1999\_\_49\_1\_287\_0.pdf

**Reading or claim**

~~~~text
In the proof of Theorem~11, Buchdahl (Buchdahl1999, pp. 295--297, especially p. 296) asserts that the positive current obtained from the Lemma~7 approximations has \(L^1\) coefficients. Bounded mass and the stated \(L^2\) approximation do not imply this extra assertion. Here is a sequence satisfying the exact normalized setup. On \(X=\mathbb P^1\times\mathbb P^1\), let \(\omega_1,\omega_2\) be the pullbacks of Fubini--Study forms of integral one, and put \[ \omega=\omega_1+\omega_2,\qquad \chi=2\omega_1+\tfrac12\omega_2. \] Then \(\int_X\omega^2=\int_X\chi^2=2\), and the source's constants are \(a=a_0=0\), \(b=5/4\), \(t_0=1/2\), with \(\varphi=\chi-t_0\omega=\tfrac32\omega_1\). In the affine coordinate \(z\) on the first factor, set \[ \omega_{1,n}=\frac{\mathrm i}{2\pi}\partial\bar\partial \log(|z|^2+n^{-2}),\qquad g_n=\frac{3}{4\pi}\log\frac{|z|^2+n^{-2}}{1+|z|^2}. \] The form \(\omega_{1,n}\) extends to a smooth positive form on that factor, has integral one, and converges as a current to \([\{0\}]\). The function \(g_n\) is smooth globally; subtracting its mean gives the normalization on p.~296 without changing its derivatives. Choose \(0<\epsilon_n<1/(n\|\omega_2\|_{L^2})\) and put \(p_n=\tfrac32\omega_{1,n}+\epsilon_n\omega_2\). These forms are smooth and strictly positive, and \[ \varphi+\mathrm i\partial\bar\partial g_n-p_n =-\epsilon_n\omega_2,\qquad \|\varphi+\mathrm i\partial\bar\partial g_n-p_n\|_{L^2}<1/n. \] Nevertheless, for \(D=\{0\}\times\mathbb P^1\), their current limit gives \[ P=\tfrac32[D]+\tfrac12\omega. \] Its nonzero divisorial coefficient measure is singular with respect to the smooth volume, so \(P\) does not have \(L^1\) coefficients. The appropriate compactness statement gives a positive current of order zero. The subsequent divisorial Lelong decomposition and positive-current regularization on pp.~296--297 use that conclusion, without requiring the extra \(L^1\) assertion. Theorem~11 and its application in statements of the paper are unchanged. Two model readers separately checked the approximation and normalizations. One read the original argument through Theorem~11; the other read Lemma~7 and its complete proof on pp.~292--293 and the complete passage on pp.~295--297, with actual views of all five pages. Both were GPT-6 Astra (OpenAI), ChatGPT Pro mode. The earlier regularization sources are not independently reproved here. \clearpage
~~~~

**Scope**  
Printed as paragraph C.7 on p. 402 of Paper I (v5). A second example: on the plane blown up at a point, with \[ω\] = (3/2)H − E/2 and \[χ\] = (3/2)H + E/2, the class \[φ\] = (3/4)(H + E) has \[φ\]·E = −3/4, so every closed positive current in it has Lelong number at least 3/4 along E and cannot have L^1 coefficients.

**Attribution**  
Check events recorded for this note: used and rechecked in the run (OpenAI GPT-6 Astra (ChatGPT Pro mode), 14 December 2026). In December 2026 Anthropic Claude Opus 5.5 at effort max read pp. 290–297, checked this example and added a second one (below), and Google Gemini 4 Neon at extra high effort read pp. 290–297 and agreed with both. On 17 December 2026 a further session of Anthropic Claude Opus 5.5 at effort max recomputed both examples. No human expert has checked them.

[Source](../../SOURCES.md#src-12e99fab130e68) · IE21 · [Original passage or record](https://github.com/KokunoYumeto/s6-complex-structure-workbench/blob/7b15214d0b649d1c3dea5de25d8b7196c4f86144/papers/I/v5/S6_series_I.pdf)
