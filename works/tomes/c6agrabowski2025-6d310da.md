# C6AGrabowski2025

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## T3B-E10-sf-grabowski-cyclic-module-zero-cancellation

**Documented** · Gap in a proof: cancellation of a possibly zero element.

Section5.1 Lemma5.3 complete proof

*Version*  
Published book2025; inspected author HTML index dated2026-10-02; this finding applies to that HTML version.

**Reading or claim**

~~~~text
For a PID \(R\),
the lemma identifies isomorphism of \(R/Rd\) and \(R/Rd'\)
with association of \(d,d'\in R\), without excluding zero.
Its proof obtains
\[
 d'=ad,\qquad d=bd',\qquad d'=ab\,d'
\]
and infers \(ab=1\) from the domain hypothesis.
~~~~

**Correction or proposal**

~~~~text
After obtaining \(d'=ad\) and
\(d=bd'\), first suppose \(d'=0\). Then \(d=0\), and the
unit \(u=1\) gives \(d'=ud\).
If \(d'\neq0\), the equality
\[
 (1-ab)d'=0
\]
in the domain \(R\) gives \(ab=1\), so \(a\) is a unit
with inverse \(b\), and \(d'=ad\).
Conversely, \(d'=ud\) for a unit \(u\) implies
\(Rd'=Rd\), hence the quotient modules are isomorphic.
This completes the proof in every case and leaves the
lemma's statement, including the free cyclic case,
unchanged.
~~~~

**Evidence**

~~~~text
The displayed inference needs
\(d'\neq0\). The source's preceding discussion explicitly
includes the cyclic module \(R/R0=R\). Complete numbered witness and proof in chapters/99e_grabowski_pid_findings.tex.
~~~~

**Scope**  
Recorded in checkpoint 10 of the run; not in its later checkpoint (records), and the records do not say why

**Attribution**  
After the coordinating reader reported the candidate, the source reader read the standing PID hypothesis, the preceding zero and unit cases, and the complete statement and proof of Lemma~5.3. The displayed cancellation was also compared with the retained HTML's mathematical annotation. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d82047445c3827) · sf:grabowski-cyclic-module-zero-cancellation

## T3B-E10-sf-grabowski-smith-pivot-comparison

**Documented** · False statement in an intermediate proof assertion. The Smith normal form theorem remains valid.

Section5.1 Theorem5.9 complete proof

*Version*  
Published book2025; inspected author HTML index dated2026-10-02; this finding applies to that HTML version.

**Reading or claim**

~~~~text
In its Smith
normal form proof over a PID, the source defines
\(\Omega(r)\) as the number of prime factors of a
nonzero \(r\), with multiplicity, and assigns zero
to units. After the first row-reduction stage it
asserts
\[
 \begin{gathered}
 c_{11}\neq0,\qquad
 c_{11}\mid c_{1k}\quad\text{for all }k,\\
 \Omega(c_{11})<\Omega(c_{ij})
       \quad\text{for every }c_{ij}\neq0.
 \end{gathered}
\]
~~~~

**Correction or proposal**

~~~~text
At the end of the first-row
stage retain precisely
\[
 c_{11}\neq0,\qquad
 c_{11}\mid c_{1k}\quad\text{for every }k.
\]
This implies the non-strict comparison
\[
 \Omega(c_{11})\leq\Omega(c_{1k})
       \quad\text{when }c_{1k}\neq0,
\]
which is a comparison within that row. No global
minimum is needed for the subsequent argument.

The strict decrease that controls the algorithm is
the change of pivot. If a nonzero pivot \(a\) fails
to divide an entry \(b\) in its row or column, then
\(d=\gcd(a,b)\) is a proper divisor of \(a\), so
\[
 \Omega(d)<\Omega(a).
\]
Use the invertible gcd operation to make \(d\) the
new pivot, alternating row and column reductions
as needed. Every failure of their divisibility
conditions therefore decreases the nonnegative
integer attached to the pivot. Once these
conditions hold, elementary subtraction clears
the rest of its row and column.

If a remaining entry \(b\) is not divisible by the
isolated pivot \(a\), add its row to the first row.
The pivot stays \(a\), and \(b\) enters that row;
the next gcd operation again strictly decreases
\(\Omega(a)\). Thus after finitely many such
decreases the pivot divides every entry. Apply
the same argument to the smaller remaining
submatrix. Operations within it preserve
divisibility by the previous pivot, so induction
gives the required diagonal divisibility chain.
This repairs the comparison and its use in
termination without changing Theorem~5.9 or the
cyclic decomposition conclusion it supplies.
~~~~

**Evidence**

~~~~text
Taking \(i=j=1\) contradicts
the strict comparison immediately. Changing only
\(<\) to \(\leq\) while retaining all matrix entries
does not repair this stage: the row operation can
create a smaller value of \(\Omega\) elsewhere. Complete numbered witness and proof in chapters/99e_grabowski_pid_findings.tex.
~~~~

**Scope**  
Recorded in checkpoint 10 of the run; not in its later checkpoint (records), and the records do not say why

**Attribution**  
The strict sign was checked against the HTML's mathematical annotation. The coordinating reader also read the complete original proof and this entire appendix, and rederived the matrix product, determinant, factor counts and the complete row/column descent. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d82047445c3827) · sf:grabowski-smith-pivot-comparison
