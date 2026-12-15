# Valuation Theory, Chapter 12, Additive Polynomials

Franz-Viktor Kuhlmann

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

4 documented

## RES-FKT5

**Documented** · misprint

Lemma 12.12, p.~310, proof, third sentence. Compare the same author, Additive Polynomials and Their Role in the Model Theory of Valued Fields, arXiv:1003.5683v1, Lemma 29, p.~30.

*Version*  
Author PDF dated 12 July 2011 by its metadata, accessed 12 December 2026

**Reading or claim**

~~~~text
The proof refers to Lemma ?? for a \(K\)-rational valuation on \(K(T)\) taking rationally independent values on the members of a transcendence basis \(T\).
~~~~

**Correction or proposal**

~~~~text
Use the explicit monomial valuation just described. The extension to the finite field extension has finite value index, so the first basis vector cannot remain divisible by arbitrarily high powers of \(p\). The proof of Lemma 12.12 then goes through.
~~~~

**Evidence**

~~~~text
The printed reference gives no lemma number. The assertion is correct. Enumerate \(T=(t_1,\ldots,t_n)\) with the distinguished nonconstant function first. On \(K[T]\) take the lexicographically least exponent in the support of a nonzero polynomial, with values in the lexicographically ordered group \(\mathbf Z^n\). The unique least exponent in a product comes from the two least terms, so the rule extends to \(K(T)\) by subtraction. For a quotient of value zero the ratio of the least coefficients gives the residue in \(K\). The values of the \(t_i\) are the standard basis vectors.
~~~~

**Scope**  
Used in the resolution argument · thm:c7-frobenius-basis

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · FKT5

## RES-KUB1

**Documented** · missing hypothesis

Section 12.1, p.~301, last sentence of first paragraph following (12.1). Compare the example three paragraphs below the equation.

*Version*  
Author PDF dated 12 July 2011

**Reading or claim**

~~~~text
The sentence extends additivity on \(K\) to every extension of \(K\). Read as a pointwise test on \(K\), this needs a size condition.
~~~~

**Correction or proposal**

~~~~text
Retain the definition testing over every extension. For the pointwise test assume \(K\) infinite or of cardinality at least \(\deg g\), as in Corollary~12.3(b). There is no problem if the phrase already means formal additivity over \(K\).
~~~~

**Evidence**

~~~~text
The same page gives the counterexample. For \(K=\mathbf F_p\) and \(g(X)=X^{p+1}-X^2\), the map on \(K\) is zero. If \(\vartheta^p-\vartheta=1\), then \(g(\vartheta+1)=\vartheta+1\) while \(g(\vartheta)+g(1)=\vartheta\).
~~~~

**Scope**  
Used in the resolution argument · cor:additive-echelon

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · KUB1

## RES-KUB4

**Documented** · missing hypothesis

Section 12.2, p.~303, sentence introducing the relation \\(\\varphi c=c^p\\varphi\\) after (12.4).

*Version*  
Author PDF dated 12 July 2011

**Reading or claim**

~~~~text
The ring \(K[\varphi]\) is declared noncommutative for positive characteristic.
~~~~

**Correction or proposal**

~~~~text
Exclude \(K=\mathbf F_p\) for this claim. In any larger field some \(c\) has \(c^p\ne c\), so the stated relation proves noncommutativity. The commutation rule holds over every such field.
~~~~

**Evidence**

~~~~text
As for KU2, when \(K=\mathbf F_p\), all coefficients commute with \(\varphi\), giving the ordinary commutative polynomial ring \(\mathbf F_p[z]\).
~~~~

**Scope**  
Used in the resolution argument · cor:additive-echelon

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · KUB4

## RES-KUB3

**Documented** · missing hypothesis

Section 12.2, p.~303, statement before (12.4) and identification with the skew polynomial ring following it.

*Version*  
Author PDF dated 12 July 2011

**Reading or claim**

~~~~text
The formal additive polynomial ring \(K[\varphi]\) with multiplication by composition is identified by evaluation on \(K\) with a subring of \(\operatorname{End}(K,+)\), and with \(K[z;\varphi]\).
~~~~

**Correction or proposal**

~~~~text
Evaluation on \(K\) is faithful for infinite \(K\). In general use formal polynomials or require agreement on all extension fields. The skew ring description of the formal ring stands.
~~~~

**Evidence**

~~~~text
As for KU1, take \(K=\mathbf F_{p^r}\). The nonzero formal polynomial \(X^{p^r}-X\) acts as zero on \(K\), whereas \(z^r-1\ne0\) in the skew polynomial ring.
~~~~

**Scope**  
Used in the resolution argument · cor:additive-echelon

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · KUB3
