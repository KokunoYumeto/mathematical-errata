# KeithConradSL2ZC6

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## T4-IV100-SF-CONRAD-TRACE-MINUS-TWO-GCD

**Documented** · quadratic sign in the trace-minus-two gcd expression

Physical and printed page \\(6\\), Theorem \\(2.7\\), Case \\(2\\).

*Version*  
Author-hosted notes, exact supplied PDF; no composition date assigned.

**Reading or claim**

~~~~text
The proof correctly writes \(Q(X)=X^2+2X+1=(X+1)^2\), then uses \(P(X)=X^2-2X+1\) as the second gcd argument while claiming the value \(X+1\) for even \(n\) and \(1\) for odd \(n\).
~~~~

**Correction or proposal**

~~~~text
Use \(Q\) in the gcd. The root \(-1\) of \(X^n-1\) occurs exactly for even \(n\), and is simple since \(n(-1)^{n-1}\ne0\). Thus the corrected monic gcd is \(X+1\) for even \(n\) and \(1\) for odd \(n\). The involution \(F(X)\mapsto F(-X)\), with itself as inverse, sends \(P\) to \(Q\) and \(X^n-1\) to \((-1)^nX^n-1\). For the finite-order matrix with determinant \(1\) and trace \(-2\), Cayley--Hamilton and polynomial B\'ezout make this corrected gcd annihilate \(A\); the result is \(A=-I\), of order \(2\).
~~~~

**Evidence**

~~~~text
Over \(\mathbb Q[X]\), \(\gcd(X^n-1,P)=X-1\) for every \(n\ge1\). The exact source-case matrix \(A=-I\), of order \(2\), gives \(P(A)=4I\) and \(Q(A)=0\).
~~~~

**Scope**  
What still holds: Conrad's finite-order conclusion and correctly printed characteristic polynomial stand. The generation and reduction statements used in the chapter remain unchanged.

**Attribution**  
Actual images and actor-specific earlier times are bound in a record of the run and a record of the run. This packet prepares metadata only; no new source view, proof check, computation or cold reconstruction is claimed. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV100-SF-CONRAD-TRACE-MINUS-TWO-GCD
