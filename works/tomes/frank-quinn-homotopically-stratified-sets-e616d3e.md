# Frank Quinn, Homotopically stratified sets

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented

## T5-BV-SF-0012

**Documented** · selector leaves the lift domain and loses the relative lift

Lemma 3.3, relative passage p.470

*Version*  
1988 journal PDF

**Reading or claim**

~~~~text
The relative selector is printed as \(s=\min\{j(a),1\}\).
~~~~

**Correction or proposal**

~~~~text
Set \(s(a)=1-\min\{j(a),1\}\), \(\Delta(a,t)=((a,s(a)t),(1-s(a))t)\), \(F_\rho=g_\rho\Delta\), and \(\widetilde F=G\Delta\). On \(j=0\), \(\Delta(a,t)=((a,t),0)\), giving the exact prescribed lift.
~~~~

**Evidence**

~~~~text
For \(j>1,t>0\), the first argument \((a,st)=(a,t)\) lies outside \(D\). At \(j=0\) it evaluates \(G((a,0),t)\), with no asserted equality to the prescribed \(\lambda(a,t)\).
~~~~

**Scope**  
What still holds: The same source induction and control estimates survive restriction along the repaired continuous diagonal; correcting only the maximum would leave this second defect.

**Attribution**  
Earlier Proposition 2.9 access is recorded separately in the same dossier. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. On 17 December 2026 Anthropic Claude Opus 5.5 at effort max read the passage on a page image of p. 470 of the journal printing: the relative lift is printed as (a, t) ↦ G(a, st, (1 − s)t) with s = min{j(a), 1}, which for j(a) ≥ 1 and t &gt; 0 leaves the domain of G and at j(a) = 0 gives G(a, 0, t), as the finding says. With the printed s, the corrected lift is G(a, (1 − s)t, st), the same as the correction above.

[Source](../../SOURCES.md#src-24f6fa9c4e54bd) · BV-SF-0012

## T5-BV-SF-0011

**Documented** · time-domain formula error

Lemma 3.3, relative passage p.470; context pp.469--471

*Version*  
1988 journal PDF

**Reading or claim**

~~~~text
The relative base formula uses \(\max\{s+t,1\}\) as a time argument of \(f\).
~~~~

**Correction or proposal**

~~~~text
Use \(g((a,u),v)=f(a,\min\{u+v,1\})\), with the exact relative diagonal and six boundary identities printed in the following subsection.
~~~~

**Evidence**

~~~~text
The maximum exceeds \(1\) for positive parameters with sum greater than \(1\), leaving the time interval of \(f\). The repaired subarc stays in \([0,1]\) and starts at the required value.
~~~~

**Scope**  
What still holds: The finite induction and approximate-lifting input remain; its relative passage uses the explicit repaired domains, continuity, control and boundary identities.

**Attribution**  
Earlier Proposition 2.9 access is recorded separately in the same dossier. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. On 17 December 2026 Anthropic Claude Opus 5.5 at effort max read the passage on a page image of p. 470 of the journal printing: g is printed as g(a, s, t) = f(a, max{s + t, 1}) on (A × {0} ∪ j^{−1}(\[0, 1)) × I) × I, so its time max{s + t, 1} lies in \[1, 2\], outside the interval on which f is defined, as the finding says; with min{s + t, 1} it restricts to f(a, s) at t = 0.

[Source](../../SOURCES.md#src-24f6fa9c4e54bd) · BV-SF-0011

## T5-BV-SF-0010

**Documented** · missing basepoint equality in the written argument

Proposition 2.9(3), p.460; proof pp.461--463, especially p.463

*Version*  
Journal of the American Mathematical Society 1 (1988), 441--499

**Reading or claim**

~~~~text
The written passage supplies a fibre homotopy equivalence over the smallest closed set by the neighborhood map and small positive holink evaluation.
~~~~

**Correction or proposal**

~~~~text
The chapter supplies the neighborhood map, both cylinder-topology maps, path homotopies, base-motion correction and exact lifting argument at the stated finite-filtration scope.
~~~~

**Evidence**

~~~~text
The neighborhood map uses the endpoint of the taming track. Evaluation at \(\gamma(\tau)\) therefore has base \(b(\gamma(\tau))\), while the required base is \(\gamma(0)\); smallness of \(\tau\) does not establish equality.
~~~~

**Scope**  
What still holds: The chapter does not present a counterexample to the whole proposition. Its required finite-filtration conclusion is established directly without an unwritten fibrewise inverse.

**Attribution**  
Earlier Proposition 2.9 access is recorded separately in the same dossier. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check. On 17 December 2026 Anthropic Claude Opus 5.5 at effort max read Proposition 2.9 and its proof on page images of pp. 460–463 of the journal printing. The proof of (3) ends by saying that the neighborhood map induces a map from holink(X, Z) to the pushout which is easily seen to be a fiber homotopy inverse; a holink path γ enters that map at a point γ(τ) with τ &gt; 0, and its image lies over the end of the taming arc of γ(τ), not over γ(0), as the finding says. The statement of (3) is not contradicted; the step is missing from the written proof.

[Source](../../SOURCES.md#src-24f6fa9c4e54bd) · BV-SF-0010
