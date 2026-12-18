# Dualit\\'e relative en g\\'eom\\'etrie analytique complexe

J.-P. Ramis, G. Ruget, and J.-L. Verdier

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## S6-IIE11

**Documented** · remark: Local corrections in Ramis–Ruget–Verdier

pp. 266–268, 272, 274–279 and 281

*Version*  
Inventiones Mathematicae 13 (1971), 261–283; doi:10.1007/BF01406078

**Reading or claim**

~~~~text
In the proof of Lemma~4.7 on p.~275 of RamisRugetVerdier1971, the higher-row terms of a directed system of spectral sequences are treated as zero at each index. The preceding argument proves only that these systems are {essentially zero}: for each starting index, some later transition map is zero. The stronger assertion need not hold. For example, take $X=\mathbb C$, $\mathcal F=\mathcal O_X$, and a locally finite Stein-compact cover containing $K_0=\{|z|\le1\}$ and a small closed disc $K_1$ centred at $1$. For $J=\{0\}$, the function $1/(z-1)$ gives a class in \[ H^1_{K_J}(X,\mathcal O_X) =\mathcal O(X\setminus K_J)/\mathcal O(X). \] Its restriction near $K_1$, with support in $K_J\cap K_1$, is nonzero: a holomorphic extension across $1$ would agree with $1/(z-1)$ on an exterior open set, contradicting the identity theorem. Thus the edge term $E_\infty^{0,1}(J)$ can be nonzero. Enlargement kills the higher-row graded contribution; it need not kill the global cohomology class. Here is the correction to the proof. Set $H_J=H^p_{K_J}(X,\mathcal F)$ and $A_J=E_\infty^{p,0}(J)$. The first-quadrant filtration gives $A_J\hookrightarrow H_J$, whose cokernel has finitely many successive quotients $E_\infty^{r,p-r}(J)$, $0\le r<p$. Each quotient system is essentially zero. So is a finite extension of such systems: successively enlarge the index to kill its successive filtration quotients. Consequently \[ \varinjlim_J A_J\simeq\varinjlim_J H_J. \] The source's hypothesis $(S_p)$ makes $(H_J)$ essentially injective. Its subsystem $(A_J)$ inherits that property: the uniform transition killing the kernel of $H_J\to\varinjlim H_J$ also kills the corresponding kernel in $A_J$, by the injections into the later $H_{J'}$. For $r\ge2$, the exact sequences used in the source are \[ E_r^{p-r,r-1}(J)\longrightarrow E_r^{p,0}(J) \longrightarrow E_{r+1}^{p,0}(J)\longrightarrow0. \] Their left systems are essentially zero. For $p\ge2$, start at $E_{p+1}^{p,0}=E_\infty^{p,0}$ and apply Lemma~4.6 successively to prove the required assertion for $E_2^{p,0}$. For $p=0,1$ the same edge filtration has no incoming differential. This proves Lemma~4.7 and preserves the later separatedness and proper-duality arguments. Four notation corrections are independent of this repair. In the last paragraph of p.~268 the map with transpose $\theta$ is $\gamma$, not $\beta$: their domains in the diagram on p.~266 distinguish them. In the proof of Lemma~4.4, p.~272, the holomorphic coordinate functions are $f_i(z)=z_i$, not $f_i(z)=|z_i|$; their absolute values still define exactly the polydiscs used there. In the second displayed isomorphism on p.~276 the right side is $H_L^p(Y;Rf_*\mathcal F)$, with base $Y$ in place of $X$. Finally, the separation criterion cited as Theorem~4.2 on p.~279 and in Appendix Proposition~4 on p.~281 is Theorem~4.9, stated on p.~277. Two model readers, both using GPT-6 Astra (OpenAI), ChatGPT Pro mode, independently checked the original pages at these loci, the boundary example, and the finite-filtration repair. Their joint check is local to these assertions. The proper duality used in statements of the paper retains its stated hypotheses; no complete verification of every foundational input of the source is claimed.
~~~~

**Scope**  
Printed as remark 61.10 on p. 825 of Paper II (v3).

**Attribution**  
Check events recorded for this note: used and rechecked in the run (OpenAI GPT-6 Astra (ChatGPT Pro mode), 14 December 2026).

[Source](../../SOURCES.md#src-837023bf3d6060) · IIE11 · [Original passage or record](https://github.com/KokunoYumeto/s6-complex-structure-workbench/blob/7b15214d0b649d1c3dea5de25d8b7196c4f86144/papers/II/v3/S6_series_II.pdf)
