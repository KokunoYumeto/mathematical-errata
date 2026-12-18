# The Weil pairing, and its efficient calculation

Victor S. Miller

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## S6-IVE02

**Documented** · remark: Five local corrections in Miller's pairing paper

pp. 236–237 and 239–241

*Version*  
Journal of Cryptology, 17:235–261, 2004; doi:10.1007/s00145-004-0315-8

**Reading or claim**

~~~~text
The following five printed formulas in Miller (Miller2004WeilPairing, pp. 236--237 and 239--241) need local corrections. On p.~236, negation on the general Weierstrass curve \[ y^2+a_1xy+a_3y=x^3+a_2x^2+a_4x+a_6 \] is $(x,y)\mapsto(x,-a_1x-a_3-y)$; the displayed formula has the opposite signs on the $a_1x$ and $a_3$ terms. For example, $y^2+y=x^3-x$ is smooth, and the negative of $(0,0)$ is $(0,-1)$. The printed formula gives $(0,1)$, which does not lie on this curve. On p.~237, Definition~1(2) should read \[ e_n(Q,P)=e_n(P,Q)^{-1}. \] The right-hand side is printed with the same argument order as the left-hand side. Bilinearity and alternation give the corrected identity by expanding $e_n(P+Q,P+Q)=1$. The printed identity would force every value to have order at most two, contrary to nondegeneracy on the $3$-torsion of a complex elliptic curve. On p.~239, the uniformizer at $O$ is $-x/y$, rather than the printed $-y/x$: since $\operatorname{ord}_O(x)=-2$ and $\operatorname{ord}_O(y)=-3$, these two quotients have orders $1$ and $-1$, respectively. On p.~240, Definition~7 starts its addition chain at $v_0=1$. The indices in $v_i=v_{r_i}+v_{\ell_i}$ must satisfy $0\leq r_i,\ell_i<i$; the printed lower bound $1$ makes the first step impossible. In particular, the chain $(1,2)$ uses $r_1=\ell_1=0$. On p.~241, the induction in the proof of Theorem~2 contains an extra divisor term. Put \(A=n_1P_1\), \(B=n_2P_2\). Lemma~1, equation~(4), gives exactly \[ [A]+[B]-2[O]-\operatorname{div}(g_{A,B})=[A+B]-[O]. \] The additional printed term \(+\operatorname{div}(g_{A+B,-A-B})\) must be deleted: its divisor is \([A+B]+[-A-B]-2[O]\), which is generally nonzero. The corrected identity reduces the number of terms in the induction by one and proves the stated principal-divisor conclusion. It leaves the preceding divisor recursion unchanged. These corrections leave the divisor formulas in \S4.1, Proposition~2, Definitions~5--6 and Lemmas~1--2, pp.~239--240, unchanged. Those formulas supply the chord and vertical factors in statements of the paper; the point-line calculations here use the uniformizer $-x/y$ and retain all base-dependent factors. The earlier check records two model readers independently reading pp.~236--237 and 239--240, checking the first four corrections and the local divisor recursions. In this continuation, two model readers additionally read the original p.~241 and checked its induction against Lemma~1 on p.~239; both read the original page image. Both checks used GPT-6 Astra (OpenAI), ChatGPT Pro mode. Their scopes are the specified passages; no whole-paper or human review is recorded.
~~~~

**Scope**  
Printed as remark 34.2 on p. 1931 of Paper IV (v2).

**Attribution**  
The note states its own check: In this continuation, two model readers additionally read the original p.~241 and checked its induction against Lemma~1 on p.~239; both read the original page image.

[Source](../../SOURCES.md#src-4a8b5a6a4383da) · IVE02 · [Original passage or record](https://github.com/KokunoYumeto/s6-complex-structure-workbench/blob/7b15214d0b649d1c3dea5de25d8b7196c4f86144/papers/IV/v2/S6_series_IV.pdf)
