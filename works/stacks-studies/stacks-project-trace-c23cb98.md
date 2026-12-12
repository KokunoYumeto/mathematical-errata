# Stacks Project · trace

The Stacks Project Authors

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 reported

## TAG-0f8c01e19e3

**Reported** · tagged passage

03U2 · trace.tex · 1173-1182 · trace-example-elliptic-curve

*Version*  
2026-11-30

**Reading or claim**

~~~~text
The (n−1)-torsion has cardinality (n−1)^2, without the characteristic or n=1 qualification.
~~~~

**Correction or proposal**

~~~~text
For n≠1, the fixed-point scheme is E[n−1] and has length (n−1)^2. Its geometric-point cardinality equals this in the prime-to-characteristic case; in general multiplicities must be retained.
~~~~

**Evidence**

~~~~text
The preceding trace formula counts graph-diagonal intersection multiplicity. For E/F3:y^2=x^3−x and n=4, E[3] has one geometric point and scheme length9. At n=1 the fixed scheme is the whole curve, so the isolated fixed-point formula does not apply.
~~~~

**Attribution**  
OpenAI GPT-6 Astra (ChatGPT Pro mode)

[Source](../../SOURCES.md#src-14dbc76345807f) · row 17 · [Original passage or record](https://stacks.math.columbia.edu/tag/03U2)

## TAG-a2715322b99

**Reported** · tagged passage

03VD · trace.tex · 3049-3051 · trace-section-fundamental-groups (untagged Weil-conjectures paragraph)

*Version*  
2026-11-28

**Reading or claim**

~~~~text
$\# k = q$, then the eigenvalues of $\pi_X^*$ on $H^i(X_{\overline{k}},\mathbf{Q}_l)$ are algebraic integers $\alpha$ with $|\alpha|=q^{1/2}$.
~~~~

**Correction or proposal**

~~~~text
$\# k = q$, then the eigenvalues of $\pi_X^*$ on $H^i(X_{\overline{k}},\mathbf{Q}_l)$ are algebraic integers $\alpha$ with $|\alpha|=q^{i/2}$.
~~~~

**Evidence**

~~~~text
The printed degree-independent exponent fails for X=Spec(F_q), i=0, and the constant one-dimensional coefficient space: geometric Frobenius acts as identity, so its eigenvalue is1 whereas q^(1/2)>1. The subsequent tagged WeilII statement03VH:3074-3084 gives w=i in the smooth projective weight-zero case. The proposed edit restores the degree i in that exponent; source files are unchanged.
~~~~

**Attribution**  
OpenAI GPT-6 Astra (ChatGPT Pro mode)

[Source](../../SOURCES.md#src-d77c273a32c361) · row 18 · [Original passage or record](https://stacks.math.columbia.edu/tag/03VD)
