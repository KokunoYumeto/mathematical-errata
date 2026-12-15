# Alexandre Grothendieck, unpublished working manuscript, Montpellier cote~158. Primary photographs: \\url{https://grothendieck.umontpellier.fr/158.pdf}; supplied corrected French transcription.

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

14 documented

## T6-C3-SF-158-COMP-001

**Documented** · Verified missing reindexing hypothesis in a retained general lemma.

Scan/PDF leaf~15, manuscript p.~8, archive footer~14, Lemma~1. Compare the full-powerset corollary continuing on leaf~16.

*Version*  
86-leaf archival PDF, SHA256 \\texttt{2f800d8adf91f939ce45aa05e8eec2d716e48c482bc5325087d8f7e2eb62e733}. PDF leaf equals supplied scan number; archive footer is one less. These are working manuscript notes, not a published theorem text.

**Reading or claim**

~~~~text
A fibration \(p:C\to B\) has limits of shape \(I\), preserved by \(p\), whenever \(B\) and all fibres \(C_b\) have them.
~~~~

**Correction or proposal**

~~~~text
Assume every reindexing functor preserves limits of shape \(I\). Pull the diagram to its base limit, take the fibre limit, and use that preservation to factor arbitrary cones.
~~~~

**Evidence**

~~~~text
Take \(B=[1]\), lower fibre \(L=\{0<1\}\), and upper fibre the diamond \(D=\{d<a<t,\ d<b<t\}\). Reindex by \(r(d)=0\) and \(r(a)=r(b)=r(t)=1\). Its Grothendieck construction is a fibration: \((0,r(y))\to(1,y)\) is cartesian. Both fibres and the base have binary products. In the total poset, however, \((1,a)\) and \((1,b)\) have incomparable maximal lower bounds \((1,d)\) and \((0,1)\), so have no product. The complete finite order, cartesian-lift condition and missing meet were checked by enumeration.
~~~~

**Scope**  
What still holds: The full-powerset construction on leaves~15--16 is not refuted: inverse-image functors preserve intersections, so its special limit assertion has the missing property. Its colimit assertion is obtained dually using direct images and unions.

**Attribution**  
Finite controls are targeted checks. No independent human check, fresh statement-blind proof, or priority claim. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-a1281ed5952076) · C3-SF-158-COMP-001

## T6-C3-SF-158-001

**Documented** · Verified retained quantifier error.

Scan/PDF leaf~23, manuscript p.~4, archive footer~22, display characterizing \\(f\\in M\_0\\).

*Version*  
86-leaf archival PDF, SHA256 \\texttt{2f800d8adf91f939ce45aa05e8eec2d716e48c482bc5325087d8f7e2eb62e733}. PDF leaf equals supplied scan number; archive footer is one less. These are working manuscript assertions, not a published theorem text.

**Reading or claim**

~~~~text
The display states \(f\in M_0\Longleftrightarrow\forall p,q\in\mathbb N,\ \varphi^p\psi f=\varphi^q\psi\).
~~~~

**Correction or proposal**

~~~~text
Replace \(\forall p,q\) by \(\exists p,q\).
~~~~

**Evidence**

~~~~text
The preceding definition is \(M_0=\{f\mid\psi f\sim_{R_\varphi}\psi\}\), where \(u\sim v\) means existence of two powers. Moreover \(1\in M_0\), while the universal formula with \(p=0,q=1\) forces \(\psi=\varphi\psi\), contradicting the nonperiodicity condition~B.
~~~~

**Scope**

~~~~text
What still holds: The degree \(\delta(f)=q-p\) is well defined under B and additive under multiplication.
~~~~

**Attribution**  
Primary text and selected images were read before these records; no independent human check, statement-blind proof, or priority claim. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-a1281ed5952076) · C3-SF-158-001

## T6-C3-SF-158-002

**Documented** · Verified retained missing prime.

Scan/PDF leaf~24, manuscript p.~5, archive footer~23, upper-right margin.

*Version*  
86-leaf archival PDF, SHA256 \\texttt{2f800d8adf91f939ce45aa05e8eec2d716e48c482bc5325087d8f7e2eb62e733}. PDF leaf equals supplied scan number; archive footer is one less. These are working manuscript assertions, not a published theorem text.

**Reading or claim**

~~~~text
The margin rewrites \(p'+q=p+q'\) as \(q-p=q'-p\).
~~~~

**Correction or proposal**

~~~~text
Read \(q-p=q'-p'\).
~~~~

**Evidence**

~~~~text
Subtracting \(p+p'\) gives \(q-p=q'-p'\). The second denominator index must retain its prime.
~~~~

**Scope**  
What still holds: The proof of independence of the degree from the chosen powers is unchanged.

**Attribution**  
Primary text and selected images were read before these records; no independent human check, statement-blind proof, or priority claim. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-a1281ed5952076) · C3-SF-158-002

## T6-C3-SF-158-003

**Documented** · False monoid-surjectivity inference at the preliminary scope. A separate lower repetition is deleted and is not the basis of this record.

Scan/PDF leaf~25, manuscript p.~6, archive footer~24, revised example under \\(\\psi\\sim1\\), inline conclusion following \\(\\delta(\\varphi)=1\\).

*Version*  
86-leaf archival PDF, SHA256 \\texttt{2f800d8adf91f939ce45aa05e8eec2d716e48c482bc5325087d8f7e2eb62e733}. PDF leaf equals supplied scan number; archive footer is one less. These are working manuscript assertions, not a published theorem text.

**Reading or claim**

~~~~text
Under \(\psi\sim1\), the example concludes from \(\delta(\varphi)=1\) that \(\delta:M_0\to\mathbb Z\) is surjective.
~~~~

**Correction or proposal**

~~~~text
Conclude that the induced group map \(\delta_0:G(M_0)\to\mathbb Z\) is surjective. A monoid image needs both signs to equal \(\mathbb Z\).
~~~~

**Evidence**

~~~~text
Take the additive monoid \(M=\mathbb N\), \(\varphi=1\), \(\psi=0\), with monoid identity \(0\). Then \(R_\varphi\) is universal, \(M_0=\mathbb N\), conditions A and B hold, and \(\delta(f)=f\). The image is \(\mathbb N\), although \(\delta(\varphi)=1\). The source image contains a revised inline conclusion and a separately crossed-out repetition mentioning condition C; only the former is attributed.
~~~~

**Scope**

~~~~text
What still holds: Condition C and the quotient by \(\mathbb Z\) on group completion remain valid. Under the later minimality of \(\psi\), both signs are available: \(\psi f_+=\varphi\psi\) and \(\varphi\psi f_-=\psi\) give degrees \(1\) and \(-1\). The additive witness does not satisfy those later minimality hypotheses.
~~~~

**Attribution**  
Primary text and selected images were read before these records; no independent human check, statement-blind proof, or priority claim. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-a1281ed5952076) · C3-SF-158-003

## T6-C3-SF-158-004

**Documented** · Verified inconsistent final inverse and grouping in the substituted relation.

Scan/PDF leaf~29, manuscript p.~10, archive footer~28, boxed substituted relation and inserted final factor.

*Version*  
86-leaf archival PDF, SHA256 \\texttt{2f800d8adf91f939ce45aa05e8eec2d716e48c482bc5325087d8f7e2eb62e733}. PDF leaf equals supplied scan number; archive footer is one less. These are working manuscript assertions, not a published theorem text.

**Reading or claim**

~~~~text
After substitution, the boxed relation ends with \(\Theta(gfu)^{-1}\Theta(\rho\psi)\).
~~~~

**Correction or proposal**

~~~~text
Use \(c_1^{-1}c_2c_3^{-1}c_4=1\), ending with the positive product \(\Theta(gfu)\Theta(\rho\psi)\).
~~~~

**Evidence**

~~~~text
Set \(A=\Theta(w)\Theta(\rho\psi)\), \(c_1=\Theta(gv)\Theta(\rho\psi)\), \(c_2=\Theta(v)\Theta(\rho g\psi)\), \(c_3=\Theta(fu)\Theta(\rho g\psi)\), \(c_4=\Theta(gfu)\Theta(\rho\psi)\). The three preceding brackets are \(Ac_1^{-1}\), \(c_2c_3^{-1}\), and \(Ac_4^{-1}\). Their relator is therefore \(A(c_1^{-1}c_2c_3^{-1}c_4)A^{-1}\). Individual factors \(\Theta(-)\) need not lie in \(M_0\), so inverses must be taken on the displayed stabilizer products.
~~~~

**Scope**  
What still holds: After correcting the substitutions, the degree map kills the relator. The prose count of four brackets should also be read as three displayed brackets.

**Attribution**  
Primary text and selected images were read before these records; no independent human check, statement-blind proof, or priority claim. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-a1281ed5952076) · C3-SF-158-004

## T6-C3-SF-158-005

**Documented** · Verified interchange of the two left multipliers.

Scan/PDF leaf~31, manuscript p.~12, archive footer~30, first two equations; definitions of \\(\\pi,\\pi'\\) on scan~30.

*Version*  
86-leaf archival PDF, SHA256 \\texttt{2f800d8adf91f939ce45aa05e8eec2d716e48c482bc5325087d8f7e2eb62e733}. PDF leaf equals supplied scan number; archive footer is one less. These are working manuscript assertions, not a published theorem text.

**Reading or claim**

~~~~text
With \(\pi=\rho gfu\), \(\pi'=\rho gv\), the source writes \(\pi c_1=\pi c_2=\psi\) and \(\pi'c_3=\pi'c_4=\psi\).
~~~~

**Correction or proposal**

~~~~text
Use \(\pi'c_1=\pi'c_2=\psi\) and \(\pi c_3=\pi c_4=\psi\); accordingly interchange \(\delta(\pi)\) and \(\delta(\pi')\) in the two subsequent degree equations.
~~~~

**Evidence**

~~~~text
Using \(u\Theta(u)=\psi\), direct multiplication gives \((\rho gv)c_1=(\rho gv)c_2=\psi\), and \((\rho gfu)c_3=(\rho gfu)c_4=\psi\), after correcting the last \(\Theta\)-argument.
~~~~

**Scope**

~~~~text
What still holds: The equalities \(\delta(c_1)=\delta(c_2)\) and \(\delta(c_3)=\delta(c_4)\) still follow, so the corrected relator has degree zero. The source's differently signed word also has degree zero; its order should not be confused with equality of noncommutative relators.
~~~~

**Attribution**  
Primary text and selected images were read before these records; no independent human check, statement-blind proof, or priority claim. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-a1281ed5952076) · C3-SF-158-005

## T6-C3-SF-158-006

**Documented** · Verified wrong argument of the final selector.

Scan/PDF leaf~31, manuscript p.~12, archive footer~30, underbraced definition of \\(c\_4\\).

*Version*  
86-leaf archival PDF, SHA256 \\texttt{2f800d8adf91f939ce45aa05e8eec2d716e48c482bc5325087d8f7e2eb62e733}. PDF leaf equals supplied scan number; archive footer is one less. These are working manuscript assertions, not a published theorem text.

**Reading or claim**

~~~~text
The source defines \(c_4=\Theta(gfu)\Theta(g\psi)\).
~~~~

**Correction or proposal**

~~~~text
Read \(c_4=\Theta(gfu)\Theta(\rho\psi)\).
~~~~

**Evidence**

~~~~text
The target object of the bracket is \(a\rho\), and the preceding scan~29 substitution uses \(\Theta(\rho\psi)\). Directly, \(\rho gfu\Theta(gfu)\Theta(\rho\psi)=\rho\psi\Theta(\rho\psi)=\psi\). The displayed \(g\psi\) has no such justification.
~~~~

**Scope**  
What still holds: The degree cancellation and the corrected kernel presentation remain available.

**Attribution**  
Primary text and selected images were read before these records; no independent human check, statement-blind proof, or priority claim. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-a1281ed5952076) · C3-SF-158-006

## T6-C3-SF-158-COMP-002

**Documented** · Verified false rational-cohomology weakening; the stronger criterion is not refuted.

Scan/PDF leaf~40, manuscript p.~18, archive footer~39, top corollary and its rational-cohomology parenthesis.

*Version*  
86-leaf archival PDF, SHA256 \\texttt{2f800d8adf91f939ce45aa05e8eec2d716e48c482bc5325087d8f7e2eb62e733}. PDF leaf equals supplied scan number; archive footer is one less. These are working manuscript notes, not a published theorem text.

**Reading or claim**

~~~~text
For a monoid with a minimal element, vanishing \(H^1(\operatorname{El}(F),\mathbb Q)\) for every nonempty connected right act \(F\) would imply cofilteredness.
~~~~

**Correction or proposal**

~~~~text
Retain the simply-connectedness hypothesis. Rational first cohomology alone does not detect nontrivial finite stabilizers.
~~~~

**Evidence**

~~~~text
Let \(M=C_2=\{1,s\}\). Every element is minimal because every principal right ideal is \(M\). A connected right group act is transitive, and its element groupoid is equivalent to its stabilizer, here \(1\) or \(C_2\). In either case \(H^1(-,\mathbb Q)=\operatorname{Hom}(-,\mathbb Q)=0\), since a homomorphism sends an element of order two to \(q\) with \(2q=0\). Yet \(1u=su\) has no solution in \(C_2\), so its one-object category is not cofiltered.
~~~~

**Scope**  
What still holds: The simply-connected minimal-monoid criterion belongs to the separately reviewed orbit results. The counterexample does not challenge it or the elementary implication from cofilteredness to contractibility of connected element categories.

**Attribution**  
Finite controls are targeted checks. No independent human check, fresh statement-blind proof, or priority claim. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-a1281ed5952076) · C3-SF-158-COMP-002

## T6-C3-SF-158-COMP-003

**Documented** · Verified terminology slip in an intermediate equivalence; the full proposition remains valid.

Scan/PDF leaf~45, manuscript p.~1, archive footer~44, final two lines continuing at the top of leaf~46, manuscript p.~2.

*Version*  
86-leaf archival PDF, SHA256 \\texttt{2f800d8adf91f939ce45aa05e8eec2d716e48c482bc5325087d8f7e2eb62e733}. PDF leaf equals supplied scan number; archive footer is one less. These are working manuscript notes, not a published theorem text.

**Reading or claim**

~~~~text
The intermediate sentence identifies existence of \(p\in\bigcap_{u\in M}uM\) with cofilteredness, while identifying that same condition, for finite \(M\), with hypothesis~(b), pseudo-cofilteredness.
~~~~

**Correction or proposal**

~~~~text
Read pseudo-cofilteredness at this intermediate occurrence. Keep cofilteredness as the final conclusion after the triviality of the minimal-image permutation action.
~~~~

**Evidence**

~~~~text
In any nontrivial finite group, \(uM=M\) for every \(u\), so such \(p\) exists and common right multiples exist, but distinct elements cannot be right-equalized. This tests the isolated equivalence with hypothesis~(b), not Proposition~1 with its additional trivial-universal-group hypothesis~(a). The proof only invokes~(a) later, when the action on the finite minimal image is shown to be trivial.
~~~~

**Scope**

~~~~text
What still holds: The finite right-Ore monoid theorem with trivial universal group still gives a right zero \(p\), meaning \(up=p\) for every \(u\), and hence cofilteredness.
~~~~

**Attribution**  
Finite controls are targeted checks. No independent human check, fresh statement-blind proof, or priority claim. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-a1281ed5952076) · C3-SF-158-COMP-003

## T6-C3-SF-158-COMP-004

**Documented** · Verified left/right terminology misprint.

Scan/PDF leaf~51, manuscript p.~5, archive footer~50, Proposition~1, item~1, compared with hypothesis~(c) and item~2.

*Version*  
86-leaf archival PDF, SHA256 \\texttt{2f800d8adf91f939ce45aa05e8eec2d716e48c482bc5325087d8f7e2eb62e733}. PDF leaf equals supplied scan number; archive footer is one less. These are working manuscript notes, not a published theorem text.

**Reading or claim**

~~~~text
Item~1 describes the subsets \(fM\subseteq\operatorname{Hom}(e,x)\) as left \(M\)-subsets, where \(M=\operatorname{End}(e)\).
~~~~

**Correction or proposal**

~~~~text
Replace left by right in item~1.
~~~~

**Evidence**

~~~~text
The operation is precomposition: \(f\cdot m=fm\). It satisfies \((f\cdot m)\cdot n=f\cdot(mn)\), so \(fM\) is the principal right orbit. The descending-chain hypothesis explicitly concerns right subsets, and item~2 explicitly calls \(H_x\) a right \(M\)-set.
~~~~

**Scope**

~~~~text
What still holds: The least principal right orbit \(H_x=\bigcap_f fM\), its postcomposition maps, and the later equalization conclusion retain their intended meaning.
~~~~

**Attribution**  
Finite controls are targeted checks. No independent human check, fresh statement-blind proof, or priority claim. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-a1281ed5952076) · C3-SF-158-COMP-004

## T6-C3-SF-158-COMP-005

**Documented** · Residual variance error under the literal trivial-right-action reading; the corresponding displayed equation was deleted by the author.

Scan/PDF leaf~52, manuscript p.~6, archive footer~51, Proposition~1, item~4, retained explanatory phrase immediately before a deleted displayed equation.

*Version*  
86-leaf archival PDF, SHA256 \\texttt{2f800d8adf91f939ce45aa05e8eec2d716e48c482bc5325087d8f7e2eb62e733}. PDF leaf equals supplied scan number; archive footer is one less. These are working manuscript notes, not a published theorem text.

**Reading or claim**

~~~~text
The retained phrase says that the right action of \(M=\operatorname{End}(e)\) on \(H_x\) is constant. The following display \(\lambda u=\lambda\) is crossed out and is not attributed as a retained formula.
~~~~

**Correction or proposal**

~~~~text
State that the local system formed by postcomposition is constant. In particular its left \(M\)-action on \(H_e\) is trivial, and the maps \(u\mapsto fu\) from \(H_e\) to \(H_x\) are independent of \(f:e\to x\). Omit the residual right-action inference.
~~~~

**Evidence**

~~~~text
Let \(R=\{1,a,b\}\), with identity \(1\) and \(xy=y\) for \(x,y\in\{a,b\}\). The one-object category is finite and right Ore, and \(BR\) is contractible: a right zero gives a natural transformation from the constant endofunctor to the identity. Its least right ideal is \(H_e=\{a,b\}\). The right action is nontrivial, since \(ab=b\ne a\), while every left action satisfies \(mu=u\) for \(u\in H_e\). Thus triviality applies to postcomposition transport, not to the existing right action.
~~~~

**Scope**

~~~~text
What still holds: The final displayed conclusion \(fu=gu\) for \(u\in H_e\) and parallel \(f,g:e\to x\) remains correct. The counterexample satisfies it.
~~~~

**Attribution**  
Finite controls are targeted checks. No independent human check, fresh statement-blind proof, or priority claim. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-a1281ed5952076) · C3-SF-158-COMP-005

## T6-C3-SF-158-COMP-006

**Documented** · Verified missing nonempty-connectedness hypothesis in the literal global corollary.

Scan/PDF leaf~53, manuscript p.~7, archive footer~52, final corollary; its short proof continues on leaf~54.

*Version*  
86-leaf archival PDF, SHA256 \\texttt{2f800d8adf91f939ce45aa05e8eec2d716e48c482bc5325087d8f7e2eb62e733}. PDF leaf equals supplied scan number; archive footer is one less. These are working manuscript notes, not a published theorem text.

**Reading or claim**

~~~~text
For finite \(X\), if every nonempty connected presheaf on \(X\) has simply connected element category, then \(X\) is cofiltered.
~~~~

**Correction or proposal**

~~~~text
Add that \(X\) is nonempty and connected, or conclude that each nonempty connected component is cofiltered.
~~~~

**Evidence**

~~~~text
Let \(X\) be the discrete category with two objects. A presheaf is a pair of sets; its element category is the discrete union of those sets. Such an element category is nonempty and connected exactly when the total set has one element, in which case it is contractible. Thus the hypothesis holds, but the two objects of \(X\) admit no common predecessor. The empty category also explains the need for nonemptiness when the global conclusion is used.
~~~~

**Scope**

~~~~text
What still holds: The immediately preceding Proposition~2 separately assumes finite pseudo-cofiltered \(X\) and simple connectedness of its nonempty weak-initial-object open \(X_0\). This witness does not refute that proposition.
~~~~

**Attribution**  
Finite controls are targeted checks. No independent human check, fresh statement-blind proof, or priority claim. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-a1281ed5952076) · C3-SF-158-COMP-006

## T6-C3-SF-158-COMP-007

**Documented** · Verified omitted connected-presheaf qualifier in a literal parenthetical conclusion.

Scan/PDF leaf~53, manuscript p.~7, archive footer~52, last parenthesis of the final corollary.

*Version*  
86-leaf archival PDF, SHA256 \\texttt{2f800d8adf91f939ce45aa05e8eec2d716e48c482bc5325087d8f7e2eb62e733}. PDF leaf equals supplied scan number; archive footer is one less. These are working manuscript notes, not a published theorem text.

**Reading or claim**

~~~~text
The final parenthesis says every presheaf in \(\widehat X\) is infinitely connected.
~~~~

**Correction or proposal**

~~~~text
Restrict this parenthesis to nonempty connected presheaves.
~~~~

**Evidence**

~~~~text
Take \(X\) terminal, which meets even the repaired nonempty-connectedness hypothesis. The presheaf with two elements has a discrete two-object element category, so is not connected. It is therefore not infinitely connected.
~~~~

**Scope**

~~~~text
What still holds: For cofiltered \(X\), the element category of a nonempty connected presheaf is cofiltered and thus weakly contractible. The preceding Proposition~2 already uses a connected-object qualifier in its analogous consequence.
~~~~

**Attribution**  
Finite controls are targeted checks. No independent human check, fresh statement-blind proof, or priority claim. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-a1281ed5952076) · C3-SF-158-COMP-007

## T6-C3-SF-158-COMP-008

**Documented** · Verified self-complement misprint in a local definition; the surrounding collage remains conditional.

Scan/PDF leaf~63, manuscript circled p.~3, archive footer~62, second box, definition of \\(J(x)\\).

*Version*  
86-leaf archival PDF, SHA256 \\texttt{2f800d8adf91f939ce45aa05e8eec2d716e48c482bc5325087d8f7e2eb62e733}. PDF leaf equals supplied scan number; archive footer is one less. These are working manuscript notes, not a published theorem text.

**Reading or claim**

~~~~text
After defining \(I(x)=\operatorname{Im}(\operatorname{Hom}(b,x)\amalg\operatorname{Hom}(c,x)\to\operatorname{Hom}(a,x))\), the source writes \(J(x)=\operatorname{Hom}(a,x)\setminus J(x)\).
~~~~

**Correction or proposal**

~~~~text
Read \(J(x)=\operatorname{Hom}(a,x)\setminus I(x)\).
~~~~

**Evidence**

~~~~text
A subset of a nonempty set cannot equal its own complement. For \(x=a\), the identity belongs to \(\operatorname{Hom}(a,a)\), and its membership in \(J(a)\) would be equivalent to its nonmembership. The preceding component formula separates \(I(x)\) from a duplicated complement, which identifies the intended symbol. The magnified photograph agrees with the transcription: the symbol on the right is \(J\), not \(I\).
~~~~

**Scope**  
What still holds: This corrects the partition used by the displayed component count. It does not by itself establish the two-copy collage, the claimed homotopy-pushout properties, or the double-suspension conclusion.

**Attribution**  
Finite controls are targeted checks. No independent human check, fresh statement-blind proof, or priority claim. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-a1281ed5952076) · C3-SF-158-COMP-008
