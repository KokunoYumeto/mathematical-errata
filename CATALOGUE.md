# Full archive of mathematical errata and readings

[Specialist field guide](README.md) · [Further passages](fields/further.md) · [Guide to the data](fields/README.md) · [Sources](SOURCES.md) · [Supplementary registers](registers/README.md) · [External comparisons](comparisons/README.md)

The catalogue has 44,180 entries across 56 collections. The 23,281 supplementary records include overlaps. These are counts of records, and several may concern one issue. This archive also retains wording, typesetting and reference notes, questions and rejected proposals.

Register 7 of the earlier Stacks series is missing. The [French translation register](registers/README.md) covers those chapters separately. It cannot establish that all the same observations were recorded.

## By field

The field questions below link to 138 catalogue entries. The next column counts the remaining entries. The combined numbers count material of different kinds.

| Subject | Field questions | Other catalogue entries | Supplementary lines |
| --- | ---: | ---: | ---: |
| [Algebraic algorithms and finite fields](fields/computation.md) | 2 | 51 | 0 |
| [Algebraic geometry and group actions](fields/geometry.md) | 7 | 13,295 | 10,010 |
| [Arithmetic dynamics and Collatz maps](fields/dynamics.md) | 3 | 166 | 0 |
| [Arithmetic geometry and Galois representations](fields/arithmetic.md) | 9 | 198 | 0 |
| [Calculus, numerical analysis and modelling](fields/teaching.md) | 2 | 1,785 | 348 |
| [Category theory and homotopy theory](fields/categories.md) | 2 | 2,508 | 1,836 |
| [Combinatorics, graphs and discrete geometry](fields/discrete.md) | 8 | 512 | 0 |
| [Commutative algebra and modules](fields/algebra.md) | 15 | 8,224 | 3,885 |
| [Connections, foliations and monodromy](fields/connections.md) | 9 | 38 | 0 |
| [Derived algebra and crystalline cohomology](fields/derived.md) | 9 | 1,400 | 2,749 |
| [Group cohomology and representation theory](fields/groups.md) | 5 | 818 | 0 |
| [Log geometry and resolution of singularities](fields/log.md) | 5 | 233 | 0 |
| [Logic and foundations](fields/logic.md) | 2 | 1,808 | 4,302 |
| [Modular forms and analytic number theory](fields/modular.md) | 2 | 2,584 | 0 |
| [Operator theory and functional analysis](fields/operators.md) | 3 | 1,832 | 0 |
| [Partial differential equations and microlocal analysis](fields/pde.md) | 2 | 1,342 | 0 |
| [Probability and measure theory](fields/probability.md) | 2 | 1,199 | 0 |
| [Real and complex analysis](fields/analysis.md) | 3 | 2,539 | 0 |
| Seminar records across fields | 0 | 2,415 | 0 |
| [Topology and geometry of manifolds](fields/topology.md) | 3 | 872 | 151 |
| [Valuations and nonarchimedean analysis](fields/valuation.md) | 22 | 223 | 0 |

## Reading a record

Start with the edition and locator. Each entry gives the source wording or a summary, followed by any proposed correction and available evidence. A blank field means the report supplied no separate value. The original classification of a record is separate from the notice search and the question of mathematical consequence.

- **Documented** (7,836)  
  The entry includes an argument for the correction. Its scope depends on the assumptions and edition cited.
- **Reported** (26,631)  
  The reader has identified a passage and explained a concern. The proposed reading is open to discussion.
- **Proposed** (3,815)  
  A proposed change to a specific text. It may concern exposition or typography.
- **Historical** (352)  
  An erratum already recorded in the source tradition, including authors’ own lists.
- **Editorial** (2,818)  
  Style, notation, interpretation or clarification. Kept apart from claims of mathematical error.
- **Unresolved** (2,580)  
  An ambiguity, uncertain reading or open question.
- **Rejected** (148)  
  The review discarded the allegation. Any proposed replacement is recorded for identification only.

## Search

With Python 3, use the commands below from the repository root. The default search covers field notes and their linked entries. A direct ID also works outside the guide. Search ignores accents and requires every term. Use --catalogue for all primary records, --register for the supplements, or --all for both. The --status option includes catalogue material outside the guide. Use --priority first for the leading statements and applications with a prior notice search.

~~~sh
python find.py --list
python find.py --priority first
python find.py --type hypothesis --field arithmetic
python find.py --catalogue --field valuation "Abhyankar"
python find.py --status rejected
python find.py --register bisimulation
python find.py --all "valuation rings" --json
~~~

The [data files](data/) have one JSON object per line. Each entry has a stable ID, page reference, locator and a key into [the source records](sources.json). The fingerprint identifies the report or comparison file. The version field identifies the text under discussion.

## Reference by work

[Alphabetical index of works and chapters](WORKS.md)

| Collection | Reports and notices | Editorial | Unresolved | Rejected |
| --- | ---: | ---: | ---: | ---: |
| [Abel · Œuvres complètes, 1881](works/abel/README.md) | 334 | 50 | 0 | 0 |
| [Analysis · source readings and counterexamples](works/analysis/README.md) | 13 | 0 | 2 | 0 |
| [Bianchi · Lezioni di geometria differenziale I to III, 1902 to 1909, and Lezioni sulla teoria dei gruppi continui, 1903](works/bianchi/README.md) | 592 | 96 | 0 | 0 |
| [Brenner · Algebraische Kurven and Bündel, Garben und Kohomologie](works/brenner/README.md) | 147 | 43 | 0 | 0 |
| [Brin · Tea Time Numerical Analysis](works/brin/README.md) | 232 | 85 | 0 | 1 |
| [Cantor · papers of 1867 to 1899 and letters of 1899](works/cantor/README.md) | 336 | 3 | 0 | 0 |
| [Classical works in our LaTeX editions · Möbius, Dirichlet, Eisenstein, Steiner, Kummer, Kronecker, Weierstrass, Hermite, Weber, Klein and Fricke, Lie and Engel, Schottky, Sylvester, Picard, Poincaré, Floquet, Lindelöf, Noether, Steinitz, Hensel, Minkowski, Hecke, Landau, Kneser, Maxwell, Gibbs, Seki, al-Khwarizmi](works/classics/README.md) | 8,930 | 0 | 141 | 0 |
| [Collatz and related dynamics · results and qualifications](works/collatz/README.md) | 144 | 0 | 12 | 0 |
| [Crystalline cohomology and stratifications](works/stratifications/README.md) | 3 | 0 | 0 | 0 |
| [Dedekind · works on ideals, fields and modules, 1863 to 1905, and papers of 1852 to 1912](works/dedekind/README.md) | 176 | 0 | 0 | 0 |
| [Enriques · Le superficie algebriche](works/enriques/README.md) | 444 | 805 | 0 | 26 |
| [Erdman · Functional Analysis and Operator Algebras](works/erdman/README.md) | 216 | 36 | 0 | 15 |
| [Feldman, Rechnitzer and Yeager · CLP Calculus](works/calculus/README.md) | 781 | 2 | 122 | 0 |
| [Fremlin · Measure Theory](works/fremlin/README.md) | 417 | 3 | 0 | 0 |
| [French printings · Grothendieck, Illusie, Serre and Verdier](works/printing/README.md) | 844 | 0 | 269 | 2 |
| [Frobenius · papers of 1871 to 1917](works/frobenius/README.md) | 798 | 0 | 0 | 0 |
| [Further observations on mathematical statements and proofs](works/studies/README.md) | 51 | 0 | 0 | 0 |
| [Galois · Œuvres mathématiques](works/galois/README.md) | 79 | 9 | 0 | 3 |
| [Gauss · Werke, volumes I to XII](works/gauss-werke/README.md) | 1,249 | 0 | 0 | 1 |
| [Gauss, Werke · source findings of the commentary run (2026)](works/gauss-c3/README.md) | 15 | 0 | 0 | 0 |
| [Gelʹfand seminar · Russian records and companion readings](works/gelfand/README.md) | 1,493 | 293 | 630 | 0 |
| [Gordan · printed readings of five works, 1862–1887](works/gordan/README.md) | 1,089 | 52 | 0 | 0 |
| [Grothendieck and Dieudonné · Éléments de géométrie algébrique](works/ega/README.md) | 225 | 0 | 0 | 0 |
| [Grothendieck and Dieudonné · Éléments de géométrie algébrique I and II, printed readings](works/ega-i/README.md) | 18 | 0 | 34 | 0 |
| [Grothendieck archive series · source findings in the tomes (2026)](works/tomes/README.md) | 1,047 | 1 | 22 | 6 |
| [Grothendieck · Pursuing Stacks, First Episode](works/pursuing/README.md) | 665 | 0 | 1,076 | 0 |
| [Hausdorff · Grundzüge der Mengenlehre, 1914](works/hausdorff/README.md) | 61 | 1 | 0 | 0 |
| [Illusie · Complexe cotangent et déformations](works/illusie/README.md) | 1 | 0 | 0 | 0 |
| [Individual articles and lecture notes](works/papers/README.md) | 99 | 0 | 6 | 0 |
| [Lebl · Analysis](works/lebl/README.md) | 110 | 148 | 0 | 3 |
| [Lega · Introduction to Mathematical Modeling](works/lega/README.md) | 88 | 67 | 0 | 5 |
| [Levin · Discrete Mathematics](works/levin/README.md) | 43 | 0 | 0 | 0 |
| [Li · Methods of Algebra](works/li/README.md) | 125 | 15 | 0 | 2 |
| [Linear PDE and microlocal analysis · source findings of the 2026 PDE series](works/pde-series/README.md) | 777 | 1 | 0 | 0 |
| [Nonliftable surfaces · manuscript corrections](works/surfaces/README.md) | 37 | 5 | 0 | 0 |
| [Open Logic Project · English text](works/logic/README.md) | 1,297 | 0 | 0 | 0 |
| [Operator algebras and analysis · source findings of the 2026 operator algebras series](works/oa-series/README.md) | 1,785 | 143 | 0 | 6 |
| [Operator algebras and related literature](works/operators/README.md) | 156 | 2 | 0 | 2 |
| [Partial differential equations · source notes](works/pde/README.md) | 474 | 25 | 1 | 0 |
| [Readable papers on AI-produced results · source findings (2026)](works/ai-results/README.md) | 500 | 34 | 0 | 0 |
| [Resolution of singularities and related literature](works/resolution/README.md) | 747 | 0 | 0 | 0 |
| [Resolution of singularities, the human proof · source findings in Codex (2026)](works/human-proof/README.md) | 3 | 0 | 0 | 0 |
| [Schlicker · Topology, An Inquiry-Based Approach](works/schlicker/README.md) | 234 | 36 | 2 | 0 |
| [SGA 4–6 · comparisons with the printed volumes](works/french/README.md) | 5,749 | 8 | 2 | 68 |
| [SGA 7 · Groupes de monodromie en géométrie algébrique](works/sga7/README.md) | 2,096 | 0 | 185 | 0 |
| [Siegrist and QuantEcon · probability and stochastic processes](works/probability/README.md) | 368 | 56 | 0 | 0 |
| [Stacks Project · findings by tag](works/stacks-studies/README.md) | 94 | 0 | 0 | 0 |
| [Stacks Project · proposed source changes](works/stacks/README.md) | 1,698 | 784 | 0 | 0 |
| [Séminaire de géométrie algébrique 5](works/sga5/README.md) | 79 | 11 | 24 | 3 |
| [Séminaire de géométrie algébrique 6](works/sga6/README.md) | 39 | 4 | 35 | 0 |
| [The (3,4,∞) family of complex six-spheres · source findings of the proof-and-provenance run (2026)](works/s6-runs/README.md) | 94 | 0 | 0 | 0 |
| [The (3,4,∞) family of complex six-spheres · source notes printed in the five papers](works/s6-notes/README.md) | 65 | 0 | 0 | 0 |
| [The exotic four-sphere construction, the readable monograph · source findings (2026)](works/s4/README.md) | 12 | 0 | 0 | 0 |
| [Umbral, ghost-symmetry and transverse Hopf calculus · symbolic verification of published sources, December 2026](works/umbral-hopf/README.md) | 7 | 0 | 0 | 0 |
| [VP versus VNP, the readable proof · source findings (2026)](works/vpvnp/README.md) | 82 | 0 | 0 | 0 |
| [Éléments de géométrie algébrique · readings of the printed volumes](works/ega-readings/README.md) | 1,376 | 0 | 17 | 5 |

## Attribution and scope

This index was assembled by OpenAI GPT-6.3 Astra at reasoning effort max from earlier AI-produced reviews, published errata and human contributions. The update of 15 December 2026, which adds the newer source findings of the 2026 research runs and the source notes of the S6 papers, was assembled by Anthropic Claude Opus 5.5 at effort max, by script from the records named for each entry. Where earlier reporters are identified, the entries retain their credit. Authors of the cited works are not presumed to have endorsed the changes. A record is evidence about the stated edition and carries no implication about later editions. The cited works and quoted passages retain their own rights.
