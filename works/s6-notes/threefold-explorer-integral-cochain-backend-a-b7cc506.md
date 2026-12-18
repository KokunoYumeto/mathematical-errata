# Threefold Explorer: integral cochain backend and marked local-model database

Philip Engel

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## S6-IIIE09

**Documented** · subsection: The based sign of the backend's base-line clutch

Paper III, subsection 28.8, p. 766

*Version*  
Source in \\textttphilip-engel/philip-engel.github.io, directory \\textttthreefold-explorer/api/engine, commit \\nolinkurlcfe53e0454fdd167adfab00c69e602341b105e40; Includes \\textttlocal\\\_model\\\_database.tar.gz, \\textttderived\\\_gluing.py and \\textttthreefold\\\_topology.py; https://github.com/philip-engel/philip-engel.github.io/tree/cfe53e0454fdd167adfab00c69e602341b105e40/threefold-explorer/api/engine

**Reading or claim**

~~~~text
This note concerns the precise backend revision fixed in manExplorerBackend26, specifically \texttt{local\_\allowbreak model\_\allowbreak database.py}, function \texttt{apply\_\allowbreak divisor\_\allowbreak base\_\allowbreak clutch}, and its stated frame justification. The function describes the global-to-rigidified boundary map for $\mathcal O(d\cdot0)$ in the negative original scalar coordinate $\delta$, using frame $t^{-d}$ inside the disc and frame $1$ outside. It implements a meridian shift $-d\delta$. The degree is explicitly the degree of $\mathcal O(P-O)|_O$ in \texttt{threefold\_\allowbreak pipeline.py}, function \texttt{divisor\_\allowbreak base\_\allowbreak degree}; the negative scalar convention also appears in \texttt{mumford\_\allowbreak models.py}, \texttt{direct\_\allowbreak quotient\_\allowbreak filling}. For the stated direction of frames the sign is the opposite. Indeed, if $e_{\rm in}=t^{-d}e_{\rm out}$, then \[ V_{\rm out}e_{\rm out}=V_{\rm in}e_{\rm in} \quad\Longrightarrow\quad V_{\rm in}=t^dV_{\rm out}. \] The Explorer generator $\mu$ is clockwise, as established by the actual boundary-cover map in statements of the paper; the identity-section normal in \texttt{original\_\allowbreak boundary\_\allowbreak comparison.py} is $\mu^{-1}$. With $V_{\rm out}$ fixed and $t=\epsilon e^{-2\pi i s}$, the inside vector winds $-d$ in the physical scalar circle, hence $+d$ in $\delta$. Already $d=1$ gives the exact countercheck $V_{\rm in}=t$. Thus the stated outside-to-inside based map is $\mu\mapsto a^{d\delta}\mu$. Reversing that map or the base generator would reverse the sign; those are different conventions from the ones just specified. For the weight-one pairs used in this paper, this does not change the ordinary integral additive arrow or the peripheral normal kernel. Their marked monodromy satisfies $Tc=c+\delta$, so \[ \operatorname{Ad}(a^{2dc})(a^z)=a^z,\qquad \operatorname{Ad}(a^{2dc})(\mu)=a^{-2d\delta}\mu. \] The two complete boundary maps are therefore conjugate. statements of the paper gives the explicit ordinary bar-chain homotopy, and the cap group kills $\delta$. This preserves all twenty-nine weight-one comparisons used here. It does not make the two based markings equal, and no conclusion is drawn about arbitrary weights or other placements of the base-line clutch. The authoring model reader and a separate root model reader read the identified source functions and independently checked the frame calculation. A further model reader independently checked both signs, all twenty-nine full integral transports, the conjugation identity and the bar-prism homotopy. These readers used GPT-6 Astra (OpenAI), ChatGPT Pro mode; this is model review, not human expert review. The checked scope is the stated frame sign and the weight-one homotopy repair, not a certification of every backend construction.
~~~~

**Scope**  
Printed as subsection 28.8 on p. 766 of Paper III (v2).

**Attribution**  
The note states its own check: The authoring model reader and a separate root model reader read the identified source functions and independently checked the frame calculation. \| A further model reader independently checked both signs, all twenty-nine full integral transports, the conjugation identity and the bar-prism homotopy. \| The checked scope is the stated frame sign and the weight-one homotopy repair, not a certification of every backend construction.

[Source](../../SOURCES.md#src-c311a6b5b61ce0) · IIIE09 · [Original passage or record](https://github.com/KokunoYumeto/s6-complex-structure-workbench/blob/7b15214d0b649d1c3dea5de25d8b7196c4f86144/papers/III/v2/S6_series_III.pdf)
