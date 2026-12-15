# Ben Lynn, Vandermonde Determinant

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## T4-C23-SF-LYNN-LAST-ROW-INDEX

**Documented** · local displayed index error

The two induction matrices in the complete proof

*Version*  
Undated primary HTML, accessed 12 December 2026

**Reading or claim**

~~~~text
The second entry in each last row is written \(a_n\) although the row is evaluated at \(a_{n+1}\).
~~~~

**Correction or proposal**

~~~~text
Replace the last-row second entry by \(a_{n+1}\). The last-column change is \(I+N\), with \(N^2=0\), and inverse \(I-N\); induction then holds over every commutative ring.
~~~~

**Evidence**

~~~~text
At nodes \(0,1,2,3\), the literal last row \((1,2,9,27)\) gives last-column value \(4\) under \(t^3-3t^2+2t\), while the correct evaluation is \(6\).
~~~~

**Scope**  
What still holds: The exact Vandermonde theorem survives, including the Laurent specialization and determinant factorization.

**Attribution**  
Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · C23-SF-LYNN-LAST-ROW-INDEX
