# Measure Theory, Volume 4: Topological Measure Spaces

D. H. Fremlin

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

4 reported

## OA-S31

**Reported** · Source reading

424X(h) and 433F–G

*Version*  
Online section versions individually noted, through 2024

**Reading or claim**

~~~~text
The measurable-section exercise cannot assert a left inverse
~~~~

**Evidence**

~~~~text
Fremlin, Volume 4, Exercise 424X(h), printed p. 35 of Chapter 42. For a measurable map \(f:X\to Y\) with standard Borel source and countably generated target sigma-algebra, the exercise asks for a measurable \(g:f[X]\to X\) such that \(gf\) is the identity on \(X\).

Take \(X=\{0,1\}\) with its discrete sigma-algebra, \(Y=\{\ast\}\) with its unique sigma-algebra, and \(f(0)=f(1)=\ast\). Every printed hypothesis holds, but \(g\circ f\) is constant for every \(g\), so cannot equal the identity of \(X\). The failure is algebraic and precedes any measurability issue.

Reversing the composition alone does not repair the full printed hypotheses. Take the same two-point set for \(X\) and \(Y\), equip \(X\) with the discrete sigma-algebra and \(Y\) with \(\{\varnothing,Y\}\), and let \(f\) be the identity of the underlying sets. It is measurable and the target sigma-algebra is countably generated. Its closure under Souslin's operation is still \(\{\varnothing,Y\}\). A right inverse must be the underlying identity, whose singleton inverse images are not target-measurable. Thus the usual measurable-section assertion also needs an appropriate separation hypothesis or a corresponding change of conclusion.

The countable–cocountable hint in424X(i) concerning the separate generator-equality exercise 424X(c) remains valid and is used only in that scope. No accepted argument uses424X(h).

The same composition reversal in 433F and 433G

In Chapter 43, Proposition 433F, printed pp. 12–13, the statement again asks for \(g\circ f=\mathrm{id}_X\), although \(f:X\to Y\) is only assumed to be a Borel surjection. Its proof correctly gives \(f\circ g=\mathrm{id}_Y\). Proposition 433G has the correct right-inverse statement, but its final proof paragraph repeats the incorrect left-inverse identity. The two-point-to-singleton example above refutes both left-inverse formulations. The corrected selection results remain valid.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S31 and the note following S33

## OA-S28

**Reported** · Source reading

The Radon-measure comparison reverses its order · printed pp. 67–68

*Version*  
Online section versions individually noted, through 2024

**Reading or claim**

~~~~text
The Radon-measure comparison reverses its order
~~~~

**Evidence**

~~~~text
Fremlin (n.d.), Volume 4, §416E(a), printed pp. 67–68 of the Chapter 41 PDF. Clause(i) says \(\nu\leq\mu\), with the explicit domain and inequality convention for that order. Clauses(ii)–(v) instead compare compact sets, open sets, closed sets and nonnegative compactly supported integrals in the direction \(\mu\leq\nu\).

Take the one-point compact space \(X=\{x\}\), with \(\mu(\{x\})=1\) and \(\nu(\{x\})=2\), both defined on all subsets. These are Radon measures under the source convention. Clauses(ii)–(v) hold, whereas(i) fails on \(X\).

One consistent repair changes(i) to \(\mu\leq\nu\), including \(\operatorname{dom}\nu\subseteq\operatorname{dom}\mu\), and makes the same change in the opening proof sentence. Alternatively, keep(i) and reverse every comparison in(ii)–(v). The comparison prerequisite is §412M(a), with the compact-finiteness condition discussed in S29; the printed reference to §412M(b) instead points to the equality clause. In the Radon setting both measures are finite on compact sets, so that qualification is available. The equality criterion §416E(b) and the separate locally finite sum result §416D(e) remain valid. The accepted coset-sum construction uses §416D(e), not the faulty printed comparison.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S28

## OA-S60

**Reported** · Source reading

The packing bound requires a positive inner radius · pp. 19–21

*Version*  
Online section versions individually noted, through 2024

**Reading or claim**

~~~~text
The packing bound requires a positive inner radius
~~~~

**Evidence**

~~~~text
The author-hosted chapter 47, pp. 19–21, states the packing bound under ε>0 and (5ʳ+1)(1−ε−ε²)ʳ>(5+ε)ʳ. In even dimension this allows a negative value of 1−ε−ε². For r=2 and ε=25, take earlier centers (k/25,0) for k=1,…,25, each with radius 1/26, and final center 0 of radius 1. All required center separations exceed 1/26, every later radius is at most 26 times each earlier radius, and every ball meets the final one. The index count is 26>25, while 26·649²>30². In §472A(c) a negative-radius ball is given positive Lebesgue measure. Add 1−ε−ε²>0 to §472A. In §472B(a) choose ε sufficiently near zero to have both inequalities, possible by continuity. The covering theorem and subsequent density argument then go through. Three author-linked volume 4 errata files for the 2003, 2006 and 2013 printings were searched for §472A; no entry under that label was found. Sullivan (1994), §§2 and 6, uses a different packing constant depending on ε and passes to the small-parameter limit; the unrestricted Fremlin claim is not attributed to him. [Chapter 47](https://www1.essex.ac.uk/maths/people/fremlin/chap47.pdf) · [Fremlin’s errata](https://www1.essex.ac.uk/maths/people/fremlin/mterr.htm) · [Sullivan](https://doi.org/10.1007/BF02921548).
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S60

## OA-S29

**Reported** · Source reading

§412M(a)

*Version*  
Online section versions individually noted, through 2024

**Reading or claim**

~~~~text
The general inner-regular measure comparison needs a finiteness hypothesis
~~~~

**Evidence**

~~~~text
Fremlin (n.d.), Volume 4, §412M(a), printed p. 15 of Chapter 41, section version June17,2016.

Let \(X=[0,1]\), let \(\mathcal K\) be its usual compact subsets, let \(\mu\) be completed Lebesgue measure, and let \(\nu\) be counting measure on the full power set \(\mathcal P(X)\). Both measures are complete and locally determined. Lebesgue measure is inner regular by compact sets; counting measure is also inner regular with respect to \(\mathcal K\), since finite subsets already give every finite counting mass and arbitrarily large finite masses in any infinite set. For every \(K\in\mathcal K\),
\[
\mu(K)\leq\nu(K):
\]
a finite \(K\) has \(\mu(K)=0\), while an infinite \(K\) has \(\nu(K)=\infty\).

Nevertheless, the conclusion \(\mu\leq\nu\) in the expressly stated order would require \(\mathcal P(X)=\operatorname{dom}\nu\subseteq\operatorname{dom}\mu\), which is false. To make the obstruction explicit, choose one representative from each equivalence class modulo rational differences in \([0,1]\). Its rational translates with translation parameters in \(\mathbb Q\cap[-1,1]\) are pairwise disjoint, cover \([0,1]\), and lie in \([-1,2]\). If the selected set were Lebesgue measurable with zero mass, countable additivity would make the covering union null. If it had positive mass, countable additivity would give infinite mass to that union inside the finite-measure interval \([-1,2]\). Both alternatives are impossible. Thus this set is \(\nu\)-measurable but not \(\mu\)-measurable. This counterexample uses the usual choice principle, already allowed in the reference.

The printed argument uses \(\nu(K)<\infty\) for an approximating \(K\) without having assumed it. Requiring every member of the common approximating family to be \(\nu\)-finite repairs that argument: the two inner approximating sequences then leave a \(\nu\)-null remainder, the comparison on the common domain makes that remainder \(\mu\)-null, and the measurable-envelope argument gives the required domain inclusion. This extra condition holds for compact sets in the Radon application of S28. Counting measure on the usual interval is not locally finite, so the counterexample does not challenge that Radon conclusion.

The equality clause §412M(b) can also be proved directly by the same local-envelope argument: inside a \(\mu\)-finite set, equality on the approximating sets gives the needed \(\nu(K)=\mu(K)<\infty\). No accepted target relies on the false unrestricted inequality statement.
~~~~

[Source](../../SOURCES.md#src-b49dc88cc0b43c) · S29
