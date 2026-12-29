# Éléments de géométrie algébrique IV

Alexander Grothendieck with Jean Dieudonné

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

5 documented

## EGA-0-19-10-3-I

**Documented** · error in the mathematics

Chapitre 0, Exemples 19.10.3 (i), p. 116

*Version*  
Étude locale des schémas et des morphismes de schémas, première partie, Publ. Math. IHÉS 20 (1964)

**Reading or claim**

~~~~text
For a surjective homomorphism \(\rho\colon A\to B\) of discrete rings: “Par contre, \(B\) n’est formellement lisse que si \(\rho\) est bijectif.”
~~~~

**Correction or proposal**

~~~~text
\(B\) is formally smooth over \(A\) if and only if the kernel \(\mathfrak a\) of \(\rho\) satisfies \(\mathfrak a=\mathfrak a^2\).
~~~~

**Evidence**

~~~~text
The projection \(k\times k\to k\) is a localization at an idempotent, and so it is formally étale by (ii) of the same list, but it is not bijective. In general a lift of the identity of \(A/\mathfrak a\) to \(A/\mathfrak a^2\) gives \(\mathfrak a=\mathfrak a^2\). If \(\mathfrak a=\mathfrak a^2\), then the image of \(\mathfrak a\) in a nilpotent ideal is 0.
~~~~

**Scope**

~~~~text
For noetherian \(A\) the condition says that \(\operatorname{Spec}B\) is open and closed in \(\operatorname{Spec}A\).
~~~~

**Attribution**  
Found by an OpenAI model in Codex, which compared our transcription with the print in 2026. Anthropic Claude Opus 5.6 at effort max read the passage and worked out the counterexample again, 29 December 2026. No human has checked it.

[Source](../../SOURCES.md#src-08fc290053d0bf) · EGA-0-19-10-3-I · [Original passage or record](https://github.com/KokunoYumeto/ega-fr)

## EGA-0-14-3-3

**Documented** · error in the mathematics

Chapitre 0, Proposition 14.3.3, p. 107

*Version*  
Étude locale des schémas et des morphismes de schémas, première partie, Publ. Math. IHÉS 20 (1964)

**Reading or claim**

~~~~text
For a noetherian Kolmogoroff space \(X\) of finite dimension the condition b), “\(X\) est équidimensionnel, équicodimensionnel, et caténaire”, is said to be equivalent to a), “deux chaînes maximales de parties fermées irréductibles de \(X\) ont même longueur”.
~~~~

**Correction or proposal**

~~~~text
b) follows from a) but does not imply it. True is: a) holds if and only if \(X\) is catenary and equidimensional and all its irreducible components are equicodimensional. The conditions c) and d) are equivalent to a) as stated.
~~~~

**Evidence**

~~~~text
Take the finite space with the points \(p,q\) (closed), \(y_1,y_2\), \(x_1,x_2\), whose closures are \(\overline{\{y_1\}}=\{y_1,p\}\), \(\overline{\{y_2\}}=\{y_2,q\}\), \(\overline{\{x_1\}}=\{x_1,y_1,p\}\), \(\overline{\{x_2\}}=\{x_2,y_2,q,p\}\). Both components have the dimension 2, both closed points have the codimension 2, and the space is catenary, but \(\{p\}\subset\overline{\{x_2\}}\) is a maximal chain of length 1.
~~~~

**Scope**  
Noticed before: K. Heinrich, Some remarks on biequidimensionality of topological spaces and Noetherian schemes, J. Commut. Algebra 9 (2017), 49–63 (arXiv:1403.5814), with examples that are spectra of noetherian rings.

**Attribution**  
Found by an OpenAI model in Codex, which compared our transcription with the print in 2026. Anthropic Claude Opus 5.6 at effort max read the passage and worked out the counterexample again, 29 December 2026. No human has checked it.

[Source](../../SOURCES.md#src-08fc290053d0bf) · EGA-0-14-3-3 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr)

## EGA-IV-8-3-5

**Documented** · error in the mathematics

Corollaire 8.3.5, p. 14

*Version*  
Étude locale des schémas et des morphismes de schémas, troisième partie, Publ. Math. IHÉS 28 (1966)

**Reading or claim**

~~~~text
For constructible sets with \(E_\mu\subset u_{\lambda\mu}^{-1}(E_\lambda)\) and \(F_\mu\supset u_{\lambda\mu}^{-1}(F_\lambda)\): “pour que \(E\subset F\) (resp. \(E=F\)), il faut et il suffit qu’il existe \(\lambda\) tel que \(E_\lambda\subset F_\lambda\) (resp. \(E_\lambda=F_\lambda\)), auquel cas on a aussi \(E_\mu\subset F_\mu\) (resp. \(E_\mu=F_\mu\)) pour \(\mu\ge\lambda\)”
~~~~

**Correction or proposal**

~~~~text
The statement on the inclusion is right. The statement on the equality needs more, for example \(E_\mu=u_{\lambda\mu}^{-1}(E_\lambda)\) and \(F_\mu=u_{\lambda\mu}^{-1}(F_\lambda)\).
~~~~

**Evidence**

~~~~text
Let \(S_n=\operatorname{Spec}k\) for all \(n\in\mathbb N\) with the identity as transition morphism, \(E_0=F_0=S_0\), and \(E_n=\emptyset\), \(F_n=S_n\) for \(n\ge1\). The hypotheses hold and \(E_0=F_0\), but \(E=\emptyset\ne S=F\), and \(E_1\ne F_1\).
~~~~

**Attribution**  
Found by an OpenAI model in Codex, which compared our transcription with the print in 2026. Anthropic Claude Opus 5.6 at effort max read the passage and worked out the counterexample again, 29 December 2026. No human has checked it.

[Source](../../SOURCES.md#src-08fc290053d0bf) · EGA-IV-8-3-5 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr)

## EGA-IV-1-9-10

**Documented** · misprint in a formula

Proposition 1.9.10, p. 246

*Version*  
Étude locale des schémas et des morphismes de schémas, première partie, Publ. Math. IHÉS 20 (1964)

**Reading or claim**

~~~~text
Pour qu’une partie \(E\) de \(X\) soit ind-constructible, il est nécessaire que, pour tout \(x\in X\), l’intersection \(E\cap\overline{\{x\}}\) soit un voisinage de \(x\) dans \(\overline{\{x\}}\).
~~~~

**Correction or proposal**

~~~~text
pour tout \(x\in E\)
~~~~

**Evidence**

~~~~text
The empty set is constructible, but it is no neighbourhood of a point. The proof takes \(x\in E\).
~~~~

**Attribution**  
Found by an OpenAI model in Codex, which compared our transcription with the print in 2026. Anthropic Claude Opus 5.6 at effort max read the passage and worked out the counterexample again, 29 December 2026. No human has checked it.

[Source](../../SOURCES.md#src-08fc290053d0bf) · EGA-IV-1-9-10 · [Original passage or record](https://github.com/KokunoYumeto/ega-fr)

## EGA-IV-19-2-7-I

**Documented** · error in the mathematics

Proposition 19.2.7 (i), p. 192

*Version*  
Étude locale des schémas et des morphismes de schémas, quatrième partie, Publ. Math. IHÉS 32 (1967)

**Reading or claim**

~~~~text
Toute \(S\)-immersion ouverte est transversalement régulière relativement à \(S\).
~~~~

**Correction or proposal**

~~~~text
An open \(S\)-immersion \(Y\to X\) is transversally regular relative to \(S\) if and only if \(Y\) is flat over \(S\).
~~~~

**Evidence**

~~~~text
The ideal of an open immersion is 0, so only the empty sequence can generate it regularly, and for \(i=0\) Definition 19.2.1 asks that \(\mathscr O_X\) is flat over \(S\). For \(S=\operatorname{Spec}\mathbb Z\) and \(X=Y=\operatorname{Spec}\mathbb Z/2\) the identity is not transversally regular.
~~~~

**Attribution**  
Found by an OpenAI model in Codex, which compared our transcription with the print in 2026. Anthropic Claude Opus 5.6 at effort max read the passage and worked out the counterexample again, 29 December 2026. No human has checked it.

[Source](../../SOURCES.md#src-08fc290053d0bf) · EGA-IV-19-2-7-I · [Original passage or record](https://github.com/KokunoYumeto/ega-fr)
