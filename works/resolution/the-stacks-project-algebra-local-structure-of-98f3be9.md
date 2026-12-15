# The Stacks Project, Algebra, Local structure of étale ring maps

The Stacks Project Authors

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## RES-STU1

**Documented** · misprint

Proposition~10.144.4, Tag 00UE, Steps~8--9 (bound copy, pp.~389--390).

*Version*  
HTML of Tag 00UE as retrieved 12 December 2026. \\url{https://stacks.math.columbia.edu/tag/00UE}.

**Reading or claim**

~~~~text
Step~8 rescales the monic generator of \(\overline I\) by a scalar to lift it to \(h\in I\). Its displayed factorization and that of \(\overline f=\overline m^{\,l}+\overline h\) in Step~9 retain monic factors with leading scalar one.
~~~~

**Correction or proposal**

~~~~text
Carry \(\lambda\in\kappa(\mathfrak p)^\times\) through both displays. Modulo \(\overline h_1\), the quotient \(\overline f/\overline h_1\) is \(\lambda\prod_{j\ge2}\overline h_j^{e_j}\), since \(l\ge2\); it remains prime to \(\overline h_1\).
~~~~

**Evidence**

~~~~text
Write \(H=\overline h_1\prod_{j\ge2}\overline h_j^{e_j}\) for the original monic generator. The chosen lift reduces to \(\lambda H\) for a nonzero \(\lambda\). If \(\lambda\ne1\), equality with \(H\) already fails on leading coefficients.
~~~~

**Scope**  
Used in the resolution argument · lem:dv-multivariate-hensel

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode), Google Gemini 4 Neon at extra high effort. Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode), OpenAI GPT-6.2 Astra at reasoning effort ultra, Google Gemini 4 Neon at extra high effort.

[Source](../../SOURCES.md#src-e4b6e1a477a148) · STU1

## RES-STU2

**Documented** · misprint

Proposition~10.144.4, Tag 00UE, Step~2 (bound copy, p.~388); compare Lemma~10.143.3(8), Tag 00U2.

*Version*  
HTML of Tag 00UE as retrieved 12 December 2026. \\url{https://stacks.math.columbia.edu/tag/00UE}.

**Reading or claim**

~~~~text
After descending an étale map \(R\to S\) to \(R_0\to S_0\), the displayed base change is identified with \(R\).
~~~~

**Correction or proposal**

~~~~text
Write \(S\simeq R\otimes_{R_0}S_0\). The prime of \(S\) then contracts to the prime of \(S_0\) used in Step~2. See \url{https://stacks.math.columbia.edu/tag/00U2}.
~~~~

**Evidence**

~~~~text
The base change of \(R_0\to S_0\) along \(R_0\to R\) has target \(R\otimes_{R_0}S_0\). For example take \(R_0=R=\mathbf Z\) and \(S_0=S=\mathbf Z\times\mathbf Z\), a finite étale algebra which is not the base ring. Over \(\mathbf Q\) the split algebra \(\mathbf Q\times\mathbf Q\) illustrates the error: it descends to \(\mathbf Z\times\mathbf Z\), and its base change has a nontrivial idempotent.
~~~~

**Scope**  
Used in the resolution argument · lem:dv-multivariate-hensel

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode), Google Gemini 4 Neon at extra high effort. Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode), OpenAI GPT-6.2 Astra at reasoning effort ultra, Google Gemini 4 Neon at extra high effort.

[Source](../../SOURCES.md#src-e4b6e1a477a148) · STU2
