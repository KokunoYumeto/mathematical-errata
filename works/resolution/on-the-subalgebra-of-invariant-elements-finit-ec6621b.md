# On the subalgebra of invariant elements: Finiteness and immersions

J.~Mart\\'in Ovejero, A.~L.~Mu\\~noz Casta\\~neda and F.~J.~Plaza Mart\\'in

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

5 documented

## RES-OMPC4

**Documented** · misprint

(4.4)--(4.6), p.~410, and (4.13)--(4.16), p.~412.

*Version*  
Journal of Algebra 659 (2024), 395--433, DOI 10.1016/j.jalgebra.2024.06.020

**Reading or claim**

~~~~text
The symbol \(A_{\le t}\) in (4.4) sums degrees one through \(t\), yet the source of the partial morphisms in (4.5) has a component indexed by zero in (4.6).
~~~~

**Correction or proposal**

~~~~text
Use \(R\oplus\bigoplus_{i=1}^t A_i\) for the source of restriction, fixing \(R\). Use only \(\bigoplus_{i=1}^t A_i\) as generators for the symmetric algebra in (4.13). The two conventions then give the same positive-component data.
~~~~

**Evidence**

~~~~text
The positive sum alone lacks the required degree-zero copy of \(R\). Including it as a generator in (4.13) instead would add a degree-zero polynomial variable for \(1\).
~~~~

**Scope**  
Used in the resolution argument · lem:c3-chain-degree

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · OMPC4

## RES-OMPC1

**Documented** · missing hypothesis

Definition~4.3 and the following paragraph, p.~409.

*Version*  
Journal of Algebra 659 (2024), 395--433, DOI 10.1016/j.jalgebra.2024.06.020

**Reading or claim**

~~~~text
A morphism is specified on the intersection of the two supports, preserving every product there. These morphisms are used for a category of partial algebras.
~~~~

**Correction or proposal**

~~~~text
Use fixed supports, or allow maps from a smaller to a larger support with components on the entire source. Then componentwise composition works. Maps from a fixed truncation to a full graded target in Proposition~4.9 are available.
~~~~

**Evidence**

~~~~text
Over a field take the truncation of \(k[x,y]/(x^2)\) through degree two, the truncation of \(k[x,y]\) through one and that of \(k[x,y]\) through two, in that order. Between consecutive objects take the identity in degrees zero and one. Both maps satisfy the rule. A composite preserving those components would take \(x\) to \(x\) and \(0=x^2\) to a nonzero square.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-chain-degree

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · OMPC1

## RES-OMPC3

**Documented** · missing hypothesis

Definition~4.3, p.~409, (4.6), p.~410 and Lemma~4.15, p.~412.

*Version*  
Journal of Algebra 659 (2024), 395--433, DOI 10.1016/j.jalgebra.2024.06.020

**Reading or claim**

~~~~text
The listed module and product equations for partial morphisms are used to identify them with restrictions of algebra maps.
~~~~

**Correction or proposal**

~~~~text
Require the degree-zero identity over \(R\) and the scalar action in products with degree zero. Equivalently give only the positive components and adjoin the prescribed identity. This removes the extra family in (4.6) and (4.16) and gives Proposition~4.9 as intended.
~~~~

**Evidence**

~~~~text
When degree zero is included and \(R\ne0\), the family of zero module maps satisfies all listed equations, even on the truncation of \(R\) itself. It cannot come from an \(R\)-algebra map fixing one. The ordinary convention for morphisms of algebras supplies the unit only if imposed on these families too.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-chain-degree

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · OMPC3

## RES-OMPC2

**Documented** · false as stated

Example~4.2, p.~409, and the displayed inclusions at the start of p.~410.

*Version*  
Journal of Algebra 659 (2024), 395--433, DOI 10.1016/j.jalgebra.2024.06.020

**Reading or claim**

~~~~text
Concentrating an arbitrary \(R\)-algebra in degree zero is used for the inclusion of \(\mathrm{Alg}(R)\) in \(\mathrm{gAlg}(R)\), where degree zero must equal \(R\).
~~~~

**Correction or proposal**

~~~~text
Drop the first inclusion, or allow arbitrary degree-zero algebras for that inclusion and impose degree zero equal to \(R\) in the partial generation results. The generator and relation argument remains valid.
~~~~

**Evidence**

~~~~text
For a field \(R\), the algebra \(R[x]\) in degree zero has degree-zero ring \(R[x]\). More generally every pair of objects of the stated graded category admits a map via projection to \(R\). Over \(\mathbf F_2\) there is no algebra map from \(\mathbf F_4\) to \(\mathbf F_2\).
~~~~

**Scope**  
Used in the resolution argument · lem:c3-chain-degree

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · OMPC2

## RES-OMPC5

**Documented** · missing hypothesis

Proposition~4.9, proof, (4.11), p.~411.

*Version*  
Journal of Algebra 659 (2024), 395--433, DOI 10.1016/j.jalgebra.2024.06.020

**Reading or claim**

~~~~text
The degree bound uses the maxima of the generator and relation degrees.
~~~~

**Correction or proposal**

~~~~text
Use \(t=\max(\{1\}\cup\{\deg a_i\}_i\cup\{\deg y_j\}_j)\). Then the positive bound still covers every generator and every relation, and the proof works unchanged with the degree-zero condition.
~~~~

**Evidence**

~~~~text
Present the polynomial algebra \(R[x]\), with \(\deg x=1\), by the identity. There are no relations in a minimal list. For \(R\) presented by itself even the list of generators is empty. Neither maximum over an empty list is a natural number without a convention.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-chain-degree

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · OMPC5
