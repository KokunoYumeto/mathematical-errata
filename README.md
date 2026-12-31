# Mathematical errata

This catalogue collects and indexes possible errors in mathematical texts, with their corrections, so that the people who work with these texts can review them. It brings together corrections to our own work, observations about the literature we use, and corrections published by authors and editors.

Most of these observations arose as AI systems read mathematics for our research and transcription projects. The catalogue is not an authority on any of them. Where authors have answered us, they have often confirmed the point; even so, each entry is offered for review, not as a verdict: a passage, the reasons given and how they were checked, to be weighed carefully and, where it holds, taken into account when people have the time. Our part is the due diligence of collecting and indexing them so that they can be found and used. We offer them for readers who want to know whether a result applies, where an argument needs another step, or which version to cite.

## Find your field

Within each field we start with entries that, if they hold, change what you can conclude or calculate. We give priority to cases where we found no other notice of that particular issue in the sources checked. That search cannot establish that a finding is new.

[By kind of problem](fields/types.md) · [Earlier notices](fields/earlier.md) · [How we checked](fields/notices.md) · [Search](#search) · [Full archive](CATALOGUE.md)

### Results, hypotheses and constructions

| Field | If you are working on | What changes |
| --- | --- | --- |
| [Algebraic geometry and group actions](fields/geometry.md) | [Dualizing binary quadratic forms](fields/geometry.md#art-e13) | Keeping the value line fixed can change the dimension from nine to zero. |
| [Arithmetic geometry and Galois representations](fields/arithmetic.md) | [Counting fields with local conditions](fields/arithmetic.md#art-04) | Over ℚ(ζ₃), one prescribed field and nine dual classes give different counts. |
| [Category theory and homotopy theory](fields/categories.md) | [Embedding categories](fields/categories.md#art-38) | A walk bound for each source can fail to give the uniform bound needed for the embedding. |
| [Combinatorics, graphs and discrete geometry](fields/discrete.md) | [Using a normal fan to test incidence](fields/discrete.md#note-feet) | Allowing the projection to hit an endpoint can make a vertex ray coincide with an edge normal. |
| [Commutative algebra and modules](fields/algebra.md) | [Testing Matlis reflexivity](fields/algebra.md#art-e6ba22b22f5) | The proposed direct-summand tests fail in opposite directions. |
| [Connections, foliations and monodromy](fields/connections.md) | [Finding rational first integrals](fields/connections.md#note-sat) | A rank-one saturation can occur even when every rational first integral is constant. |
| [Derived algebra and crystalline cohomology](fields/derived.md) | [Bounding derived differential operators](fields/derived.md#note-dg) | Over the dual numbers, cohomology can be nonzero in every nonnegative degree. |
| [Group cohomology and representation theory](fields/groups.md) | [Computing negligible cohomology](fields/groups.md#note-neg) | For the elementary abelian group of order nine the threshold in question is four instead of five. |
| [Log geometry and resolution of singularities](fields/log.md) | [Composing log blow-ups](fields/log.md#res-nz1) | On infinitely many charts, a single integral support function need not exist. |
| [Modular forms and analytic number theory](fields/modular.md) | [Lifting the Hasse invariant](fields/modular.md#note-hasse) | At 5, supersingular reduction alone cannot prescribe the required zero. |
| [Operator theory and functional analysis](fields/operators.md) | [Taking limits of unbounded operators](fields/operators.md#oa-s05) | A strong resolvent limit of zero cannot be the resolvent of a densely defined operator on a nonzero space. |
| [Real and complex analysis](fields/analysis.md) | [Estimating recurrence in a finite spectrum](fields/analysis.md#note-return) | The global late-time limsup is one. A finite time window can give a different answer. |
| [Topology and geometry of manifolds](fields/topology.md) | [Extending monodromy](fields/topology.md#note-net) | The elliptic fibre of the Fermat (3,3)-net gives an obstruction to extension over a solid torus. |
| [Valuations and nonarchimedean analysis](fields/valuation.md) | [Realizing approximation types](fields/valuation.md#art-e18) | A reducible polynomial can have a root in the base field that cannot realize the type. |

### Steps in proofs and calculations

| Field | If you are working on | What changes |
| --- | --- | --- |
| [Partial differential equations and microlocal analysis](fields/pde.md) | [Extending scalar estimates to systems](fields/pde.md#an04-source-repair-h4-matrix-commutator) | A matrix commutator can retain a first-order term. |
| [Probability and measure theory](fields/probability.md) | [Pulling back a conditional law](fields/probability.md#oa-kernel) | Even one exceptional base point can put the entire conditional mass outside the coded image. |

### Other readings and published discussions

| Field | If you are working on | What changes |
| --- | --- | --- |
| [Calculus, numerical analysis and modelling](fields/teaching.md) | [Teaching the pendulum phase portrait](fields/teaching.md#o005-corr-0007) | The two endpoint energies describe a fixed point and a separatrix. |
| [Algebraic algorithms and finite fields](fields/computation.md) | [Building finite fields](fields/computation.md#art-21) | In a cubic extension of 𝔽₇ the prescribed resolvent can vanish before division. |
| [Arithmetic dynamics and Collatz maps](fields/dynamics.md) | [Using a Dirichlet functional equation](fields/dynamics.md#col-clm-0003) | The first coefficient differs by x/2. |
| [Logic and foundations](fields/logic.md) | [Relativizing Separation](fields/logic.md#olp-1805c0a86d9) | The ordinal 3 is transitive but lacks the required subset of 2. |

## Further passages

[Browse additional mathematical notes by subject](fields/further.md) for hypotheses, calculations and proof steps whose earlier publication has yet to be checked systematically.

## Documents

[M. Takesaki, *Theory of Operator Algebras* I to III: possible corrections](documents/takesaki-theory-of-operator-algebras/README.md) (December 2026, PDF and LaTeX). The corrections stand in the order of the pages, each with the reason and with what remains true. Results that carry the volumes further are no errata; they stand in [notes of their own](https://github.com/KokunoYumeto/operator-algebras-reference/tree/main/notes/takesaki-extensions) with the books on operator algebras.

[SGA 3, *Schémas en groupes*, in the re-edition by Philippe Gille and Patrick Polo: list of possible corrections](documents/sga-3/README.md) (December 2026, in French, PDF and LaTeX). 206 places in the files that the editors keep online, in the order of the exposés: 17 statements or steps of proofs, each with the reason, and 189 misprints, references and notations.

## Reading a record

A counterexample may concern one implication or a single auxiliary claim. Each field note explains the consequence and links to the argument, the exact version and the passage, and each record says what it rests on and how it was checked, so that its weight can be judged. The [archive](CATALOGUE.md#reading-a-record) also includes typographical and editorial notes, historical corrections, open questions and rejected suggestions. Those stay outside the field guide.

We are grateful to the authors, editors and readers whose work we draw on. If we have misunderstood a passage or missed an earlier notice, we would welcome a [reference or correction](https://github.com/KokunoYumeto/mathematical-errata/issues).

## Search

With a local copy, [find.py](find.py) searches the field guide by default. Search for a term or use a field and a type together. An exact record ID also finds material in the archive.

~~~sh
python find.py --list
python find.py --field algebra --type statement
python find.py --field arithmetic --priority first
python find.py "Matlis" --full
python find.py --all "valuation rings"
~~~

See [search options and coverage](CATALOGUE.md#search), [sources](SOURCES.md), [external comparisons](comparisons/README.md) and the [reference index by work](WORKS.md).

## Licence

Everything here was produced by AI systems and may be used for any purpose without asking: where any right exists, it is dedicated to the public domain under CC0 1.0. Short quotations from published works stay under their authors' and publishers' rights. See [LICENSE](LICENSE).

All records are in one file, [data/all.jsonl](data/all.jsonl) (one JSON object per line), and in [data/all.csv](data/all.csv); [data/SCHEMA.md](data/SCHEMA.md) describes the fields and their values.
