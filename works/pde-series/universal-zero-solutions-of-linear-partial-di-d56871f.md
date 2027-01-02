# Universal zero solutions of linear partial differential operators

Thomas Kalmes and Markus Nieß

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## PDE2-KALMES_NIESS_2010_01

**Documented** · counterexample

Corollary 4.6, p. 16 of the preprint, and Proposition 4.3, p. 13, on which its proof rests; Corollary 5.2, p. 20

*Version*  
Studia Math. 198 (2010), 33–51; read in the preprint on the page of T. Kalmes, not in the printed version

**Reading or claim**

~~~~text
Let \(\Omega\subseteq\mathbb R^N\) be open with convex components, \(P\) a polynomial that is not constant, and \(f_m\), \(m\in\mathbb N\), diffeomorphisms of \(\Omega\) with \(P(D)(u\circ f_m)=g_m\cdot(P(D)u)\circ f_m\) for all smooth \(u\), where the \(g_m\) are smooth functions without zeros. There is a smooth solution \(u\) of \(P(D)u=0\) in \(\Omega\) for which the functions \(u\circ f_m\) are dense in the space of all smooth solutions if and only if for every compact set \(K\subseteq\Omega\) there is an \(m\) with \(f_m(K)\cap K=\emptyset\).
~~~~

**Correction or proposal**

~~~~text
The condition on the compact sets is necessary, but not sufficient. For translations the exact condition is this. Let \(P\) have positive degree and \(a\in\mathbb R^N\setminus\{0\}\). There is a smooth solution \(u\) on \(\mathbb R^N\) whose translates \(u(\,\cdot\,+ka)\), \(k\ge1\), are dense in the space of all smooth solutions if and only if no polynomial \(\langle a,\zeta\rangle-c\) with \(c\in\mathbb C\) divides \(P\) (Operators with Constant Coefficients, Theorem 2.5.11).
~~~~

**Evidence**

~~~~text
Take \(\Omega=\mathbb R^N\), \(P(D)=D_1\), \(f_m(x)=x+me_1\) and \(g_m=1\). Then \(u\circ f_m=u\) for every solution \(u\), because \(u\) does not depend on \(x_1\). The wave operator in \(\mathbb R^2\), which the paper names in Remark 4.5, with the translations \(f_m(x)=x+m(1,1)\) is an example too: for every solution \(u=F(x_1+x_2)+G(x_1-x_2)\) the function \((\partial_1-\partial_2)u=2G^\prime(x_1-x_2)\) is invariant under them. The false step is Proposition 4.3. Part (i) says that the solutions in \(\Omega\) are dense in the solutions in every open subset with convex components. Let this subset consist of two disjoint balls, one behind the other in the direction \(e_1\). The solution of \(D_1u=0\) that is \(0\) in one ball and \(1\) in the other is no limit of solutions in \(\mathbb R^N\). The same example contradicts part (ii), in whose proof the equation \(P(-D)(\varphi_lu)=\varphi_lf\) is shown for test functions with support in \(\Omega_{m_l}\) and then used on all of \(\mathbb R^N\).
~~~~

**Scope**

~~~~text
Theorems 4.4 and 5.1 are not affected, because the approximation is one of their hypotheses. Example 4.7 (heat and wave operator in a cylinder) is proved only with Corollary 4.6. The necessity of the condition is right; if \(P(0)\ne0\), its proof needs a multiple of an exponential solution in place of the constant function.
~~~~

**Attribution**  
Found by a run that read the book for which the source was used (Anthropic Claude Opus 5.6 at effort max, 28 December 2026). Another run of the same model and effort compared it with the preprint on 2 January 2027 and added the example of the wave operator. T. Kalmes was written to on the same day. Not yet reviewed by a human reader.

[Source](../../SOURCES.md#src-82175f020f6c69) · PDE2:KALMES\_NIESS\_2010\_01 · [Original passage or record](https://kokunoyumeto.github.io/microlocal-analysis-reference/)
