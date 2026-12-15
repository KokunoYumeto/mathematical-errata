# Valuation Theory, Chapter 6, Valued field extensions

Franz-Viktor Kuhlmann

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## RES-FKT8

**Documented** · misprint

Lemma~6.37, proof p.~155, sentence introducing the induced valuation and residue map.

*Version*  
Author PDF, 12 July 2011, read 12 December 2026

**Reading or claim**

~~~~text
For \(\iota:K(T)\to F\) the induced residue map on \(K(T)\) is written \(a\mapsto(\iota^{-1}a)w\).
~~~~

**Correction or proposal**

~~~~text
On elements of nonnegative value use \(a\mapsto(\iota a)w\), as in the very next computation. The extension lemma stands.
~~~~

**Evidence**

~~~~text
The inverse has domain \(\iota K(T)\), which need not even contain the source. Embed one rational function field with Gauss valuation into a second on an independent symbol by sending \(t\) to \(u\). The inverse cannot be applied to the unit \(t\).
~~~~

**Scope**  
Used in the resolution argument · lem:hahn-maximal-values

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · FKT8

## RES-FKT7

**Documented** · missing hypothesis

\\S6.4, (6.5), observation and Lemma~6.28 p.~150, Lemma~6.38 p.~156.

*Version*  
Author PDF, 12 July 2011, read 12 December 2026

**Reading or claim**

~~~~text
For \(T\subset L\) satisfying (6.5), each nonzero coefficient is said to bound the polynomial value from above. Algebraic independence and the one-element criterion are then claimed.
~~~~

**Correction or proposal**

~~~~text
Take \(T\subseteq L^\times\), and \(x\ne0\) in Lemma~6.38. Use the value of a nonzero term including its monomial. This bound is finite and suffices. The conclusions then hold, as does the standard case of Lemma~6.30.
~~~~

**Evidence**

~~~~text
For the \(t\)-adic valuation on \(K(t)\) trivial on \(K\), \(T=\{t\}\) satisfies (6.5) but \(v(t)=1>v(1)=0\). Also \(T=\{0\}\) satisfies (6.5) since only the constant term survives, including the case \(v(0)=\infty\). Yet \(X\) vanishes and neither alternative of Lemma~6.38 holds for zero.
~~~~

**Scope**  
Used in the resolution argument · thm:c7-gauss-values

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · FKT7
