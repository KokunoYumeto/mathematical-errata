# Chakrabarti, D., &amp; Verma, K. (2013). Condition R and proper holomorphic maps between equidimensional product domains (arXiv:1204.0265v3, August 16).

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

7 documented

## PDE9-S9_FP222_CV_02

**Documented** · Image used in place of a preimage

Version 3, p. 11, final part of the proof of Lemma 4.4.

*Version*  
06

**Reading or claim**

~~~~text
The angular subset is printed \(\partial\mathbb D\cap\alpha_z(\Omega\setminus V)\).
~~~~

**Correction or proposal**

~~~~text
Write \(\partial\mathbb D\cap\alpha_z^{-1}(\Omega\setminus V)\).
~~~~

**Evidence**

~~~~text
The affine map has scalar disk parameter as its input and values in the ambient complex domain. The displayed input set is therefore not the set on which that map is defined; it also fails to describe the angles whose images lie outside the collar. Condition (D4), correctly printed on p. 10, uses the inverse-image operation.
~~~~

**Scope**  
What still holds: The intended angular condition is unchanged.

**Attribution**  
No human-expert or formal-machine certification. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FP222\_CV\_02

## PDE9-S9_FP222_CV_01

**Documented** · Radius inconsistent with the chosen center

Version 3, p. 11, proof of Lemma 4.4, the two occurrences of the interior ball radius.

*Version*  
06

**Reading or claim**

~~~~text
The center \(\kappa(z)\) is chosen at distance \(2\eta\) from \(\zeta(z)\), but the ball \(B(\kappa(z),\eta)\) is said to touch the boundary at \(\zeta(z)\) and contain the affine disk.
~~~~

**Correction or proposal**

~~~~text
Replace both indicated radii by \(2\eta\), choosing \(\eta\) sufficiently small for the usual interior tangent-ball construction.
~~~~

**Evidence**

~~~~text
The purported touching point lies at distance \(2\eta\), so it is not in the closure of the radius-\(\eta\) ball. The affine disk defined in (4.4) also has radius \(|\zeta-\kappa|=2\eta\).
~~~~

**Scope**  
What still holds: The smooth-boundary rolling construction survives with the correct tangent radius.

**Attribution**  
No human-expert or formal-machine certification. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FP222\_CV\_01

## PDE9-S9_FP222_CV_03

**Documented** · The stated ambient neighborhood omits corner boundary points

Version 3, p. 11, proof of Lemma 4.5, definition of the product neighborhoods.

*Version*  
06

**Reading or claim**

~~~~text
The union \((\Omega_1\times U_2)\cup(U_1\times\Omega_2)\) is called an open neighborhood of \(\partial(\Omega_1\times\Omega_2)\).
~~~~

**Correction or proposal**

~~~~text
If only an interior collar is intended, say so; an actual ambient neighborhood must include the corner boundary as well. This local description repair does not cure the separate obstruction to conditions (D1)–(D4).
~~~~

**Evidence**

~~~~text
For any \(p_1\in\partial\Omega_1\), \(p_2\in\partial\Omega_2\), the point \((p_1,p_2)\) belongs to the boundary of the product but to neither part of the union, because the other factor in each term is an open domain. Thus the stated set is not an ambient neighborhood of the complete boundary.
~~~~

**Scope**  
What still holds: The neighborhood sentence is false as written. A separate geometric issue affects the claimed rolling lemma; no failure of the selected ball-propagation theorem is inferred.

**Attribution**  
No human-expert or formal-machine certification. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FP222\_CV\_03

## PDE9-S9_FP222_CV_05

**Documented** · Wrong center in the final equality

Version 3, p. 11, proof of Lemma 4.5, the displayed center of the product disk.

*Version*  
06

**Reading or claim**

~~~~text
The equality for the disk center ends with \(\alpha_z(0)=(z_1,z_2)\).
~~~~

**Correction or proposal**

~~~~text
Replace the final pair by \((z_1,\kappa_2(z_2))=\kappa(z)\).
~~~~

**Evidence**

~~~~text
The displayed definition immediately above gives \(\alpha_{z_2}(0)=\kappa_2(z_2)\), not \(z_2\). A moving point in the boundary collar is generally not the center of its tangent disk.
~~~~

**Scope**  
What still holds: This repairs the center label only; it does not repair the separate product rolling obstruction.

**Attribution**  
No human-expert or formal-machine certification. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FP222\_CV\_05

## PDE9-S9_FP222_CV_06

**Documented** · A Poisson-kernel bound is printed as an equality

Version 3, p. 12, proof of Theorem 4.3, second equality after the Poisson integral.

*Version*  
06

**Reading or claim**

~~~~text
The Poisson integral is declared equal to \((1-|\lambda|)/(1+|\lambda|)\) times its center mean.
~~~~

**Correction or proposal**

~~~~text
Use \(\leq\) at that step. The subsequent upper bound by \(h_z(0)(1-|\lambda|)/2\) then follows with its correct sign.
~~~~

**Evidence**

~~~~text
The Poisson kernel is bounded below by \((1-|\lambda|)/(1+|\lambda|)\), but is not constant on the circle for nonzero \(\lambda\). Since the boundary data are nonpositive, multiplying reverses this kernel comparison. For constant data minus one, the Poisson integral equals minus one, whereas the printed replacement is \(-(1-|\lambda|)/(1+|\lambda|)\), strictly larger when \(\lambda\neq0\).
~~~~

**Scope**  
What still holds: The intended upper estimate survives after replacing the equality by the correct inequality.

**Attribution**  
No human-expert or formal-machine certification. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FP222\_CV\_06

## PDE9-S9_FP222_CV_07

**Documented** · Wrong inequality direction for a negative numerator

Version 3, p. 12, proof of Theorem 4.3, the final denominator estimate before the boundary-mean bound.

*Version*  
06

**Reading or claim**

~~~~text
The proof uses \(|\kappa-\zeta|\geq\eta\) to replace the denominator by \(\eta\) in an upper bound having the negative numerator \(h_z(0)\operatorname{dist}(z,\partial\Omega)\).
~~~~

**Correction or proposal**

~~~~text
Use the upper bound \(L\leq\operatorname{diam}\Omega\). The resulting valid coefficient is \(\mu\theta/(4\pi\operatorname{diam}\Omega)\), under the same bounded-domain rolling hypotheses and the corrected Poisson inequality.
~~~~

**Evidence**

~~~~text
For a negative number \(h\) and \(L\geq\eta>0\), one has \(h/L\geq h/\eta\), the reverse of the displayed inference. For example \(h=-1\), \(L=2\), \(\eta=1\) gives minus one half greater than minus one.
~~~~

**Scope**  
What still holds: Theorem 4.3 retains a positive uniform Hopf constant under its own hypotheses. The source’s proposed coefficient does not follow from the displayed denominator argument.

**Attribution**  
No human-expert or formal-machine certification. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FP222\_CV\_07

## PDE9-S9_FP222_CV_04

**Documented** · The product rolling conclusion fails for the printed conditions

Version 3, pp. 10–11, conditions (D1)–(D4) and Lemma 4.5.

*Version*  
06

**Reading or claim**

~~~~text
Lemma 4.5 claims that the product of two domains satisfying the exact rolling conditions again satisfies those conditions.
~~~~

**Correction or proposal**

~~~~text
The product argument needs a different geometric condition or construction, for example a formulation that does not force a single nearest-face direction, and a new proof. Merely repairing the ambient-neighborhood notation does not establish (D4).
~~~~

**Evidence**

~~~~text
Let \(\Omega=\mathbb D\times\mathbb D\) and \(z_\varepsilon=(1-\varepsilon,1-\varepsilon)\), with \(0<\varepsilon<1\). Its nearest boundary points are exactly \((1,1-\varepsilon)\) and \((1-\varepsilon,1)\). Conditions (D1) and (D2) force the affine disk direction to vary only the corresponding one coordinate. The other coordinate is fixed at \(1-\varepsilon\). Every point of that disk boundary which lies in \(\Omega\) therefore has distance at most \(\varepsilon\) from \(\partial\Omega\). Any fixed ambient open neighborhood \(V\) of the compact boundary contains a uniform interior collar. For all sufficiently small \(\varepsilon\), the angular set in (D4) is consequently empty. Each individual unit disk admits the smooth tangent-disk construction, so this is a counterexample to the product statement with the printed exact conditions.
~~~~

**Scope**  
What still holds: Lemma 4.5 is not valid under its stated definition. This observation does not refute Proposition 4.2 or a product Hopf bound proved by a different method. Theorem 4.3 under its own rolling hypothesis can be repaired separately.

**Attribution**  
No human-expert or formal-machine certification. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FP222\_CV\_04
