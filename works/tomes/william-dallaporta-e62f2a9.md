# William Dallaporta

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## T4-IV-SF-C7-dpr-sf-dallaporta-local-typos

**Documented** · bounded local formula/type correction

Supplied April2024 TeX, constr line500 and pasuni626

*Version*  
Supplied primary April2024 TeX

**Reading or claim**

~~~~text
\subsubsection*{Two local typographical repairs in the supplied valid-triple text}
\label{dpr:sf-dallaporta-local-typos}
We record two bounded findings in the supplied TeX source headed
April~2024, without transferring them to an unchecked later edition
\citep{DallaportaTypeClassification2024C7}.
In the proof labelled \texttt{constr}, immediately after the
construction of the local algebras, the congruence is printed with
\(d_i^2\) in place of \(d_i\). The premise and the displayed
constant coefficient are
\[
 d_i\equiv p_i^2\pmod4,
 \qquad \frac{p_i^2-d_i}{4}.
\]
For \(R=\mathbb Z[t]\), \(p_i=t\), \(d_i=t^2\), the premise
holds with zero constant coefficient. The printed extra square
would demand \(t^4-t^2\in4\mathbb Z[t]\), which fails since
its coefficients at \(t^4,t^2\) are \(1,-1\).
Removing that extra square gives exactly the relation used by the
source's ensuing construction and by
\eqref{dpr:eq-monic-product}.

In the example labelled \texttt{pasuni}, the base is
\(R=\mathbb F_2[X]/(X^2+X+1)\), and the quadratic quotient
\(R[v]/(v^2+v+X)\) is identified in the supplied text with
\(\mathbb F_8\). Let \(\xi\) denote the class of \(X\).
The four elements of \(R\) are \(0,1,\xi,\xi+1\), and their
values under \(a\mapsto a^2+a\) are respectively \(0,0,1,1\).
Since \(\xi\) is neither zero nor one, the displayed quadratic
polynomial has no root in \(R\). It is irreducible, so its quotient
is a field. Reduction by the monic polynomial gives the explicit
basis map
\[
 R\oplus R\longrightarrow R[v]/(v^2+v+\xi),
 \qquad(a,b)\longmapsto a+bv,
\]
whose inverse reads the unique remainder coefficients. The field
therefore has \(4^2=16\) elements, so the correct cardinality is
\(16\), not \(8\). No bijection to an eight-element field can
exist. The comparison algebra in that example is indeed
\(R\times R\): the roots of \(w^2+w+1\) are \(\xi,\xi+1\),
and evaluation has inverse
\[
 (a,b)\longmapsto a+(b-a)(w-\xi),
\]
since the two roots differ by one. Evaluation checks both inverse
compositions and the quotient relation checks multiplication.
Thus this cardinality repair preserves the example's actual
same-type, nonisomorphic-algebra conclusion. These two source-exposed
checks are local repairs, without an additional formal theorem or
an independent full-paper verification claim.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{Two local typographical repairs in the supplied valid-triple text}
\label{dpr:sf-dallaporta-local-typos}
We record two bounded findings in the supplied TeX source headed
April~2024, without transferring them to an unchecked later edition
\citep{DallaportaTypeClassification2024C7}.
In the proof labelled \texttt{constr}, immediately after the
construction of the local algebras, the congruence is printed with
\(d_i^2\) in place of \(d_i\). The premise and the displayed
constant coefficient are
\[
 d_i\equiv p_i^2\pmod4,
 \qquad \frac{p_i^2-d_i}{4}.
\]
For \(R=\mathbb Z[t]\), \(p_i=t\), \(d_i=t^2\), the premise
holds with zero constant coefficient. The printed extra square
would demand \(t^4-t^2\in4\mathbb Z[t]\), which fails since
its coefficients at \(t^4,t^2\) are \(1,-1\).
Removing that extra square gives exactly the relation used by the
source's ensuing construction and by
\eqref{dpr:eq-monic-product}.

In the example labelled \texttt{pasuni}, the base is
\(R=\mathbb F_2[X]/(X^2+X+1)\), and the quadratic quotient
\(R[v]/(v^2+v+X)\) is identified in the supplied text with
\(\mathbb F_8\). Let \(\xi\) denote the class of \(X\).
The four elements of \(R\) are \(0,1,\xi,\xi+1\), and their
values under \(a\mapsto a^2+a\) are respectively \(0,0,1,1\).
Since \(\xi\) is neither zero nor one, the displayed quadratic
polynomial has no root in \(R\). It is irreducible, so its quotient
is a field. Reduction by the monic polynomial gives the explicit
basis map
\[
 R\oplus R\longrightarrow R[v]/(v^2+v+\xi),
 \qquad(a,b)\longmapsto a+bv,
\]
whose inverse reads the unique remainder coefficients. The field
therefore has \(4^2=16\) elements, so the correct cardinality is
\(16\), not \(8\). No bijection to an eight-element field can
exist. The comparison algebra in that example is indeed
\(R\times R\): the roots of \(w^2+w+1\) are \(\xi,\xi+1\),
and evaluation has inverse
\[
 (a,b)\longmapsto a+(b-a)(w-\xi),
\]
since the two roots differ by one. Evaluation checks both inverse
compositions and the quotient relation checks multiplication.
Thus this cardinality repair preserves the example's actual
same-type, nonisomorphic-algebra conclusion. These two source-exposed
checks are local repairs, without an additional formal theorem or
an independent full-paper verification claim.
~~~~

**Evidence**

~~~~text
\subsubsection*{Two local typographical repairs in the supplied valid-triple text}
\label{dpr:sf-dallaporta-local-typos}
We record two bounded findings in the supplied TeX source headed
April~2024, without transferring them to an unchecked later edition
\citep{DallaportaTypeClassification2024C7}.
In the proof labelled \texttt{constr}, immediately after the
construction of the local algebras, the congruence is printed with
\(d_i^2\) in place of \(d_i\). The premise and the displayed
constant coefficient are
\[
 d_i\equiv p_i^2\pmod4,
 \qquad \frac{p_i^2-d_i}{4}.
\]
For \(R=\mathbb Z[t]\), \(p_i=t\), \(d_i=t^2\), the premise
holds with zero constant coefficient. The printed extra square
would demand \(t^4-t^2\in4\mathbb Z[t]\), which fails since
its coefficients at \(t^4,t^2\) are \(1,-1\).
Removing that extra square gives exactly the relation used by the
source's ensuing construction and by
\eqref{dpr:eq-monic-product}.

In the example labelled \texttt{pasuni}, the base is
\(R=\mathbb F_2[X]/(X^2+X+1)\), and the quadratic quotient
\(R[v]/(v^2+v+X)\) is identified in the supplied text with
\(\mathbb F_8\). Let \(\xi\) denote the class of \(X\).
The four elements of \(R\) are \(0,1,\xi,\xi+1\), and their
values under \(a\mapsto a^2+a\) are respectively \(0,0,1,1\).
Since \(\xi\) is neither zero nor one, the displayed quadratic
polynomial has no root in \(R\). It is irreducible, so its quotient
is a field. Reduction by the monic polynomial gives the explicit
basis map
\[
 R\oplus R\longrightarrow R[v]/(v^2+v+\xi),
 \qquad(a,b)\longmapsto a+bv,
\]
whose inverse reads the unique remainder coefficients. The field
therefore has \(4^2=16\) elements, so the correct cardinality is
\(16\), not \(8\). No bijection to an eight-element field can
exist. The comparison algebra in that example is indeed
\(R\times R\): the roots of \(w^2+w+1\) are \(\xi,\xi+1\),
and evaluation has inverse
\[
 (a,b)\longmapsto a+(b-a)(w-\xi),
\]
since the two roots differ by one. Evaluation checks both inverse
compositions and the quotient relation checks multiplication.
Thus this cardinality repair preserves the example's actual
same-type, nonisomorphic-algebra conclusion. These two source-exposed
checks are local repairs, without an additional formal theorem or
an independent full-paper verification claim.
~~~~

**Scope**  
What still holds: Two source-exposed local typographical repairs in supplied April2024 TeX, not full-paper or separate-worker proof events. constr line500 has d\_i² instead of d\_i; Z\[t\],d=t²,p=t witnesses failure of extra square. pasuni626 has F8 for rank-two field overF4; explicit values a²+a={0,1} prove irreducibility ofv²+v+xi, monic remainder inverse proves16 elements. Split comparison has explicit evaluation inverse.

**Attribution**  
Supplied primary TeX parity/type definitions, local generator and gluing maps, constr and uniqueness including complete classification proof: lines360--587. Also actual example text622--635; surrounding paspar paragraph was returned/read but no fresh theorem verification is claimed for it. Check events recorded: targeted proof check. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C7-dpr-sf-dallaporta-local-typos
