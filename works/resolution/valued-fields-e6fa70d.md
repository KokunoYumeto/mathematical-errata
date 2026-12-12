# Valued Fields

Antonio J. Engler and Alexander Prestel

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented

## RES-EP3

**Documented** · misprint

Theorem~3.2.11, statement p.~66 and proof p.~67, first paragraph and the display after the choice of \\(z\\) in the residue-field argument. Compare Lemma~3.2.12, p.~66.

*Version*  
Springer, 2005, message 007 scan

**Reading or claim**

~~~~text
For divisibility the proof says that \(X^n-a\) has roots for every \(a\ne0\) in the algebraic closure and every \(n\in\mathbf N\). For the two monic polynomials \(g,h\) of degree \(n\) with lower coefficients \(a_i,b_i\) it writes the reduction of \(g(z)-h(z)\) as \(\sum_{i=1}^n\overline{(a_i-b_i)}\,\overline z^i\).
~~~~

**Correction or proposal**

~~~~text
Retain \(n\ge1\) as in the statement. Sum from \(i=0\) through \(n-1\). Lemma~3.2.12 gives \(v(a_i-b_i)>0\) for all these indices, so the reduction vanishes. The theorem for separably closed fields with proper valuation ring stands. Its opening proof of divisibility and algebraic closedness of the residue field of an algebraically closed field works also for the trivial valuation.
~~~~

**Evidence**

~~~~text
The statement explicitly excludes zero from the exponents. Including \(n=0\) would give a nonzero constant \(1-a\) for \(a\ne1\). The sum omits the constant coefficient and uses \(a_n,b_n\), absent from the lists indexed through \(n-1\). Both reductions happen to vanish since the constant difference is in the maximal ideal and both leading coefficients are one.
~~~~

**Scope**  
Used in the resolution argument · lem:hahn-algebraic-residue

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · EP3

## RES-EP1

**Documented** · misprint

Theorem~3.2.4, statement p.~62 and proof p.~63, first two paragraphs. Compare Corollary~3.2.3, p.~62.

*Version*  
Springer, 2005, message 007 scan

**Reading or claim**

~~~~text
For \(K_2/K_1\) algebraic, \(x\in K_2^\times\), \(L=K_1(x)\), \(\Gamma=v_2(L^\times)\) and \(\gamma=v_2(x)\), the proof writes \(\Gamma/\Gamma_2\) finite and \(n\gamma\in\Gamma_2\). In part (2) it calls \(\overline L\) a finite extension of \(\overline K_2\).
~~~~

**Correction or proposal**

~~~~text
Corollary~3.2.3 for the finite extension \(L/K_1\) makes \(\Gamma/\Gamma_1\) finite, hence \(n\gamma\in\Gamma_1\) for some \(n>0\), and makes \(\overline L/\overline K_1\) finite. Applying the latter to unit lifts gives all nonzero residues, and zero is automatic. Both statements of Theorem~3.2.4 stand.
~~~~

**Evidence**

~~~~text
In fact \(\Gamma_1\subseteq\Gamma\subseteq\Gamma_2\) and \(\overline K_1\subseteq\overline L\subseteq\overline K_2\). For example take \(K_1=\mathbf Q((t))\), \(K_2=\mathbf Q(\sqrt2)((t^{1/2}))\) with the exponent valuation and \(x=1\). Then \(\Gamma=\mathbf Z\) is strictly below \(\frac12\mathbf Z\), so the printed quotient is undefined. Also \(\overline L=\mathbf Q\) does not contain \(\mathbf Q(\sqrt2)\). Membership in \(\Gamma_2\) is automatic for \(n\gamma\).
~~~~

**Scope**  
Used in the resolution argument · lem:hahn-algebraic-residue

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · EP1

## RES-EP2

**Documented** · misprint

Theorem~3.4.2, p.~79, definition of \\(K^\\prime\\) in the statement. Compare the induction and diagram on p.~80 and the proof of Theorem~3.4.3 there.

*Version*  
Springer, 2005, message 007 scan

**Reading or claim**

~~~~text
The theorem takes \(x_1,\ldots,x_r\) with algebraically independent residues and \(y_1,\ldots,y_s\) with independent value classes. It then restricts \(w\) to \(K^\prime=K(x_1,\ldots,x_s,y_1,\ldots,y_r)\).
~~~~

**Correction or proposal**

~~~~text
Use \(K^\prime=K(x_1,\ldots,x_r,y_1,\ldots,y_s)\) as on p.~80. Each \(x_i\) adds its residue and each \(y_j\) its value by Corollaries~2.2.2 and~2.2.3. The independence and both valuation invariants hold, as does the dimension inequality in Theorem~3.4.3.
~~~~

**Evidence**

~~~~text
For \(r=1,s=0\), explicitly included in the proof, this introduces an undefined \(y_1\) and omits \(x_1\), whose transcendental residue occurs in the asserted residue field. For \(r=0,s=1\) it omits the generator of the extra value summand.
~~~~

**Scope**  
Used in the resolution argument · lem:hahn-residue-gauss

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · EP2
