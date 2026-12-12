# Resolution of singularities over perfect fields of positive characteristic. Frames, patching and log resolution

Anonymous resolution author

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## RES-EX7

**Documented** · gap in a proof

Definition 7.1(6),(7), lines 1416--1418, Proposition 12.10, Step 5, p.~105, line 3222

*Version*  
Supplied LaTeX transcription, Part 1a, 7 December 2026 revision

**Reading or claim**

~~~~text
Simultaneous clearing \(b_t^M b,b_t^M fb\in S_t[v]\) follows from clearing the chosen algebra generators.
~~~~

**Correction or proposal**

~~~~text
Replace \(S\) by \(S[k]\) throughout this clearing argument, since the flow fixes \(k\). Clearing the finitely many coefficients then works. In the Hensel argument multiply the finitely many denominators, preserving a unit coefficient by reduction. The proposition survives.
~~~~

**Evidence**

~~~~text
Take \(k\) the perfect closure of \(\mathbf F_p(z)\), \(A=k[x,y]\), identity flow, positive independent Gauss weights on \(x,y\), and \(S=\mathbf F_p[x,y,(x+y)c:c\in k]\) with fraction field \(k(x,y)\). Set \(b_t=b=1\), \(f=z\). Both generators are in \(S\). Specialization at \(y=-x\) sends \(S\) into \(\mathbf F_p[x]\) and excludes \(z\). Even \(d,zd\in S\) implies \(x+y\mid d\) in \(A\) by the same specialization.
~~~~

**Scope**  
Used in the resolution argument · thm:c5-hf-field

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · EX7
