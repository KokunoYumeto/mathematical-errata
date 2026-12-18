# On the equivariant main conjecture for imaginary quadratic fields

Jennifer Johnson-Leung and Guido Kings

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## S6-IE20

**Documented** · remark: The equivariant perfectness claim in Johnson–Leung–Kings

arXiv version 2, Lemma 5.1, p. 23

*Version*  
Cited preprint: arXiv:0804.2828v2, 12 August 2009; https://arxiv.org/abs/0804.2828v2; Later published in Journal f\\"ur die reine und angewandte Mathematik, 653 (2011), 75–114, doi:10.1515/crelle.2011.020

**Reading or claim**

~~~~text
The equivariant assertion in CgzJohnsonLeungKings2009 (Lemma 5.1, p. 23, version 2) needs a restriction on the finite group. Its proof writes \[ \Omega=\mathbb Z_p[\Delta'\times\Delta''][[T,S]],\qquad A=\mathbb Z_p[\Delta''][[T,S]], \] where \(\Delta'\) is the finite \(p\)-part, and claims that the augmentation quotient \(A\) is a projective direct summand of \(\Omega\). This fails when \(\Delta'\) is nontrivial. For an explicit test take \(p=3\), \(\Delta'=\langle g\rangle=C_3\), and \(\Delta''=1\). Put \(R=\mathbb Z_3[[T,S]]\), so \(\Omega=R[C_3]\). An \(\Omega\)-linear section of the augmentation \(\Omega\to R\) would send \(1\) to an invariant element \(e\). Its three coefficients must be equal, hence \[ e=b(1+g+g^2),\qquad \operatorname{aug}(e)=3b. \] The required equality \(3b=1\) is impossible in \(R\). The claimed perfectness of the cyclotomic kernel itself also fails in this example. The finite group \(C_3\) acts trivially on the cyclotomic quotient \(\mathbb Z_3\), since \(\mathbb Z_3^\times\) has no element of order three. The standard periodic resolution, whose differentials alternate between \(g-1\) and \(1+g+g^2\), gives \[ H^{2a}(C_3,\mathbb Z_3)=\mathbb Z_3/3\mathbb Z_3 \qquad(a\ge1). \] Every finite projective \(\Omega\)-module has zero positive \(C_3\)-cohomology: it is a direct summand of a finite sum of \(R[C_3]\), an induced module. A finite projective resolution of the cyclotomic quotient would therefore force its group cohomology to vanish in sufficiently high degree, contradicting the display. The exact sequence \[ 0\longrightarrow J_\Omega\longrightarrow\Omega \longrightarrow\mathbb Z_3\longrightarrow0 \] then shows that \(J_\Omega\) is not perfect either. This finite group occurs in the paper's ray-class setting. For \(K=\mathbb Q(i)\), \(p=3\) and \(\mathfrak f=(7)\), the class group is trivial and the ray-class exact sequence identifies the inverse limit with \[ \bigl(\mathcal O_{K,3}^{\times}\times (\mathcal O_K/7)^{\times}\bigr)/\mathcal O_K^{\times}. \] The first factor has pro-three part \(\mathbb Z_3^2\), by the local logarithm; the second is cyclic of order \(48\); the global unit group has order four. Thus its finite three-part is \(C_3\). Taking the trivial prime-to-three character gives precisely the group-ring test above. The perfectness assertion is valid if \(p\nmid\#\Delta\): the finite group algebra is then a product of unramified coefficient rings, and its power-series factors are regular. The nonequivariant assertion for \(J_\Lambda\) in the same lemma is valid without this extra restriction, because \(\Lambda\) is regular. In particular the characterwise Theorem~5.2 and Corollary~5.3, pp.~24--25, are not refuted by this example. Burungale--Flach's Theorem~4.1 uses that characterwise corollary, with its explicit omitted Euler factors; it does not require the false direct-summand claim for \(\Omega\). This correction concerns arXiv:0804.2828v2, dated 12 August 2009. The later journal version has not been compared here, so no claim about the persistence of this passage in that version is made. Two model readers checked the original page and the cyclic-group test independently; both were GPT-6 Astra (OpenAI), ChatGPT Pro mode. The scope is this perfectness assertion and the distinction between the two main-conjecture formulations, not a certification of all the other source proofs.
~~~~

**Scope**  
Printed as remark C.20 on p. 401 of Paper I (v5).

**Attribution**  
Check events recorded for this note: connected-argument first reading in an earlier checkpoint of the run (OpenAI GPT-6 Astra (ChatGPT Pro mode), 13 December 2026); used and rechecked in the run (OpenAI GPT-6 Astra (ChatGPT Pro mode), 14 December 2026).

[Source](../../SOURCES.md#src-12e99fab130e68) · IE20 · [Original passage or record](https://github.com/KokunoYumeto/s6-complex-structure-workbench/blob/7b15214d0b649d1c3dea5de25d8b7196c4f86144/papers/I/v5/S6_series_I.pdf)
