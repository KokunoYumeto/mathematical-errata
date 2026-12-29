# AI-produced Supports, axiom systems, and oriented maquettes; GPT-6 Astra / OpenAI, ChatGPT Pro mode

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## T5-BV-SF-0061

**Documented** · Missing witness for one independence clause in the written proof; repaired without a false-theorem verdict

parts/bmodels/bmodels.tex:315--318 (primitive-independence clause),333--360 (proof), especially340--346 (both primitive relations empty); B.1 contextual locality clauses318--322 and extension proposition768--798 remain in force

*Version*  
19 November2026, exact supplied RESEARCH\_SA21 B.3 source; title/author/date verified at original paper lines43--48

**Reading or claim**

~~~~text
The event structure does not determine primitive internal disjointness. The displayed nonuniqueness pair uses events \(p,q\) with equality causality and conflict, and keeps primitive internal disjointness empty in both expansions.
~~~~

**Correction or proposal**

~~~~text
Counterexample refdata:primitive-disjointness gives six events \(a,A,b,B,p,q\), the same incidence and refinement, and two primitive relations differing only at \(\{A,B\}\). The missing lower pair \(\{a,b\}\) masks this difference in derived compatibility. Both full finite models satisfy Mag1--4, At4--At7, L1--L3, C/D/D0 and the stated support axiom; event data, lieux and whole-figure polars agree. The stronger optional B.Loc rule with fixed refinement determines the primitive relation and is explicitly outside this witness scope.
~~~~

**Evidence**

~~~~text
The pair in lines340--346 changes refinement but leaves \(\Delta=\varnothing\) in both systems, so it cannot establish nonuniqueness of \(\Delta\). It does establish the refinement/lieu conclusions, and its polar calculation supplies subdivision nonuniqueness.
~~~~

**Scope**  
What still holds: The original two-event refinement/lieu argument, exact At4 transport and typed polar formula survive, and the six-event witness supplies the omitted primitive-independence argument. The positive B.1 maximality theorem with L1--L3/relative hypotheses is proved. The separately broader literal maximality wording of BV-E-003945 is false as stated and is recorded in BV-SF-0062; a contextual reading no longer upgrades the literal original row.

**Attribution**  
No human expert review, formal proof-assistant execution or proof of the excluded stronger B.Loc variant is claimed. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-24f6fa9c4e54bd) · BV-SF-0061

## T5-BV-SF-0062

**Documented** · False literal statement: omitted nonempty-interior-lieu hypothesis in the maximality equivalence

parts/bmodels/bmodels.tex:315--331, especially324--330 (At13-only maximality assertion); proof337--338 cites B.1, whose optional axioms318--322 and extension proposition768--798 retain L1

*Version*  
19 November2026; literal original proposition SA21-BM-refinement, supplied B.3 source

**Reading or claim**

~~~~text
Under At13, \(g\preceq f\) is equivalent to refinement plus equal polars, "equivalently maximality for configuration inclusion among refinements of \(f\)". The printed proposition supplies no L1 hypothesis.
~~~~

**Correction or proposal**

~~~~text
Retain least carriers, At4 and L1--L3 with the figure support axiom, or the proved primary bridge at its stated hypotheses. Then refdata:maximality proves the complete incidence-maximality characterization. The cited B.1 theorem already includes the missing hypothesis; it is not refuted by this example.
~~~~

**Evidence**

~~~~text
Let \(a<A\), let both incidence and refinement be this chain, and let primitive disjointness be inequality. Figures are \(0,\{a\},\{a,A\}\). The nonzero polars both equal \(\{0\}\), so \(\{a\}\preceq\{a,A\}\), but \(\{a\}\subsetneq\{a,A\}\ll\{a,A\}\). L1 fails because \(U_A=\varnothing\). All the stated remaining Mag/refinement/relative axioms and At13 with an arbitrary refining lieu hold.
~~~~

**Scope**  
What still holds: The source refinement/lieu nonuniqueness, exact At4 transport, whole-figure support determination and B.S polar formula survive; the primitive-independence clause is repaired by BV-SF-0061. All six current statements remain proved. Only the broader literal maximality wording receives the false-as-stated verdict.

**Attribution**  
No new proof execution or human review is claimed. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-24f6fa9c4e54bd) · BV-SF-0062
