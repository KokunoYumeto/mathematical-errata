# Ozman and Pries, \\emph{Ordinary and almost ordinary Prym varieties} \\cite{ThetaOP}

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## T3B-sf-ozman-pries-base-field

**Documented** · Missing hypothesis (the algebraic closure of a finite field).

Theorem~8.2(3), p.~473; Pop--Sa\\"idi, Propositions~2.1--2.3 \\cite{ThetaPopSaidi}

*Version*  
The supplied author TeX \\nolinkurl{prymthetaarchiveMarch17.tex}; published pagination, 2019

**Reading or claim**

~~~~text
The quoted assertion omits the original hypothesis that the algebraically closed base field is \(\overline{\mathbb F}_p\). Together with the prime-degree wording it asserts more than the original result.
~~~~

**Correction or proposal**

~~~~text
Restore the original algebraic-closure-of-a-finite-field hypothesis as well as the original order condition. No finite-field point in an intersection of infinitely many open subsets is asserted.
~~~~

**Evidence**

~~~~text
Counterexample~\ref{ex-theta-prime-degree-correction}, p.~\pageref{ex-theta-prime-degree-correction}, takes a single geometric generic genus-two curve of two-rank one in characteristic two. It is nonordinary, but every odd-prime-degree connected cyclic étale cover has ordinary Prym. Its complete verification is on p.~\pageref{ex-theta-prime-degree-correction:proof}, using Ozman--Pries Theorem~8.3 and Proposition~8.1 for that same generic curve.
~~~~

**Scope**

~~~~text
What still holds: The counterexample concerns the stronger quotation over an arbitrary algebraically closed field. It neither refutes the original Pop--Sa\"idi theorem nor decides the prime-degree incidence question over \(\overline{\mathbb F}_2\).
~~~~

**Attribution**

~~~~text
GPT-6 Astra (OpenAI), ChatGPT Pro mode, the recorded \texttt{theta\_finish} reader, checked the geometric generic rank-one example and Raynaud character criterion and compared the exact base-field and coprime-order hypotheses. Check recorded: Unnumbered inherited check for ex-theta-prime-degree-correction, 10 December 2026;. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.
~~~~

[Source](../../SOURCES.md#src-b177ec7b6f52ee) · sf:ozman-pries-base-field

## T3B-sf-ozman-pries-coprime-orders

**Documented** · Misprint in the quotation (prime versus coprime orders).

Theorem~8.2(3), p.~473; comparison with Pop--Sa\\"idi, Propositions~2.1--2.3, pp.~112--114 \\cite{ThetaPopSaidi}

*Version*  
The supplied author TeX \\nolinkurl{prymthetaarchiveMarch17.tex}; published pagination, 2019

**Reading or claim**

~~~~text
The quotation of Pop--Sa\"idi is stated with prime degrees, interpreting their phrase ``pairwise prime orders'' as a claim that the individual orders are prime.
~~~~

**Correction or proposal**

~~~~text
Retain the original pairwise-coprime formulation. The finite-field prime-degree incidence question is not decided by this source comparison.
~~~~

**Evidence**

~~~~text
The original construction produces orders coprime to any previously specified integer. The original source and the quoted statement are compared in the discussion preceding Counterexample~\ref{ex-theta-prime-degree-correction}, p.~\pageref{ex-theta-prime-degree-correction}. This condition supplies pairwise coprime orders; it does not assert primality of each order.
~~~~

**Scope**  
What still holds: The main Ozman--Pries theorems and their generic prime-degree avoidance input are not refuted by this correction.

**Attribution**

~~~~text
GPT-6 Astra (OpenAI), ChatGPT Pro mode, the recorded \texttt{theta\_finish} reader, checked the geometric generic rank-one example and Raynaud character criterion and compared the exact base-field and coprime-order hypotheses. Check recorded: Unnumbered inherited check for ex-theta-prime-degree-correction, 10 December 2026;. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.
~~~~

[Source](../../SOURCES.md#src-b177ec7b6f52ee) · sf:ozman-pries-coprime-orders
