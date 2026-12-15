# The defect

Franz-Viktor Kuhlmann

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented

## RES-FKT3

**Documented** · missing hypothesis

Example 3.12, p.~11, opening sentence, before (3.1).

*Version*  
arXiv:1004.2135v1, 13 April 2010

**Reading or claim**

~~~~text
For either endpoint or any intermediate field \(\mathbf F_p(t)\subseteq K\subseteq\mathbf F_p((t))\), the union \(L=\bigcup_n K(t^{1/p^n})\) is called the perfect hull of \(K\).
~~~~

**Correction or proposal**

~~~~text
Both endpoints have \(p\)-basis \(t\), as is seen by grouping exponents modulo \(p\) and clearing rational denominators by \(p\)-th powers. In that case \(L\) is the perfect hull. For general intermediate \(K\), keep the displayed union without that description. The series and approximation argument on pp.~11--12 remain valid because each finite stage has exponents in \(p^{-n}\mathbf Z\), and the union has value group \(\mathbf Z[1/p]\) and residue \(\mathbf F_p\).
~~~~

**Evidence**

~~~~text
Take a Laurent series \(a\) transcendental over \(\mathbf F_p(t)\). Such a series exists since the algebraic elements over this countable field are countable. Put \(K=\mathbf F_p(t,a)\). Then \(L=\mathbf F_p(t^{1/p^\infty})(a)\), with \(a\) still transcendental over the enlarged coefficient field. The discrete valuation at the indeterminate \(a\) has integer values and takes value one on \(a\), so \(a\notin L^p\). Thus \(L\) is imperfect.
~~~~

**Scope**  
Used in the resolution argument · cor:c3-attained-over-extension

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · FKT3

## RES-FKT2

**Documented** · missing hypothesis

Theorem 5.13(b), p.~35, after correcting the two languages. Compare the same author, The algebra and model theory of tame valued fields, arXiv:1304.0194v2, Theorem 1.4, p.~5 and Theorem 3.2(5), pp.~13--14.

*Version*  
arXiv:1004.2135v1, 13 April 2010

**Reading or claim**

~~~~text
For tame fields, elementary equivalence of the ordered value groups and elementary equivalence of the residue fields imply elementary equivalence of the valued fields.
~~~~

**Correction or proposal**

~~~~text
Require equal characteristic for each valued field. This is the elementary equivalence assertion of the later Theorem 1.4. The assertions there about existential or elementary embeddings have their own hypotheses. The earlier Theorem 5.13(a) and the immediate extension examples used here are unaffected.
~~~~

**Evidence**

~~~~text
For \(a=1,2\), inside a valued algebraic closure of \(\mathbf Q_3\) take the union of the fields obtained by adjoining compatible \((2\cdot3^n)\)-th roots of \(3a\) for \(n\ge0\). Eisenstein and the root value \(1/(2\cdot3^n)\) give total ramification, so both unions have group \(\tfrac12\mathbf Z[1/3]\), \(v(3)=1\), and residue \(\mathbf F_3\). Take a maximal immediate algebraic extension of each by unions of chains. These extensions remain henselian since they are algebraic over \(\mathbf Q_3\). They are algebraically maximal, have \(3\)-divisible group and perfect residue, hence are tame by Theorem 3.2. The first contains \(\sqrt3\). The second contains \(\sqrt6\) and cannot contain \(\sqrt3\), since a square root of \(2\) would then reduce to one in \(\mathbf F_3\). Thus the sentence \(\exists x\ (x^2=3)\) separates them.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-immediate-basis

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · FKT2

## RES-FKT1

**Documented** · misprint

Theorem 5.13(b), p.~35, compared with the language conventions in \\S2.2, pp.~6--8.

*Version*  
arXiv:1004.2135v1, 13 April 2010

**Reading or claim**

~~~~text
The hypothesis compares \(vK\) and \(vL\) as fields and \(Kv\) and \(Lv\) as ordered groups.
~~~~

**Correction or proposal**

~~~~text
Compare \(vK,vL\) as ordered abelian groups and \(Kv,Lv\) as fields. See the separate characteristic issue in the same statement. Part~(a) concerns existential closure under inclusion and is unaffected.
~~~~

**Evidence**

~~~~text
In the paper \(vK\) is the ordered additive value group and \(Kv\) the residue field. These structures do not supply the displayed languages. In particular a finite residue field has torsion in its additive group and cannot be ordered as an ordered abelian group.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-immediate-basis

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · FKT1
