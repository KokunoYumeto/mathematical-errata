# Igor L.Markov and Yaoyun Shi, Simulating Quantum Computation by Contracting Tensor Networks

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## VP-SF-OI-MARKOVSHI-PATH-DIRECTION

**Documented** · local explanatory direction mismatch

After Definition4.1,p10;original TeX841--845;macros maxDegree=Delta,cc=mathrm{cc}

*Version*  
arXiv:quant-ph/0511069v7

**Reading or claim**

~~~~text
\(\mathrm{cc}(G)\text{ could be strictly larger than }\Delta(G).\quad G\text{ a path}:\ \mathrm{cc}(G)=1,\ \Delta(G)=2.\)
~~~~

**Correction or proposal**

~~~~text
\(\text{The displayed path example illustrates strictly smaller contraction complexity.}\) This corrects the explanation of the path example; it does not refute the possibility of larger contraction complexity for other graphs. The contraction theorems are unchanged.
~~~~

**Evidence**

~~~~text
\(G=P_3:\ \Delta(G)=2.\text{ The first contraction has merged degree }1\text{ and the second }0,\text{ so }\mathrm{cc}(G)=1<2.\)
~~~~

**Attribution**  
The findings concern the local wording/prefactor only. No human expert review recorded. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-ff5ee0242c1c82) · SF-OI-MARKOVSHI-PATH-DIRECTION

## VP-SF-OI-MARKOVSHI-RUNTIME-EXPONENT

**Documented** · missing O in the polynomial prefactor

Theorem4.6,p12;original TeX979--980;proof1001--1002

*Version*  
arXiv:quant-ph/0511069v7

**Reading or claim**

~~~~text
\(T^{O(1)}\exp[O(\mathrm{cc}(G_C))]=T^{(1)}\exp[O(\mathrm{tw}(G_C))]\)
~~~~

**Correction or proposal**

~~~~text
\(T^{O(1)}\exp[O(\mathrm{cc}(G_C))]=T^{O(1)}\exp[O(\mathrm{tw}(G_C))]\) Retain the polynomial prefactor established by the proof. This does not claim that a linear-prefactor algorithm is impossible.
~~~~

**Evidence**

~~~~text
\(\text{The preceding expression and the proof both give }T^{O(1)}\text{ as the prefactor.}\)
~~~~

**Attribution**  
The findings concern the local wording/prefactor only. No human expert review recorded. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-ff5ee0242c1c82) · SF-OI-MARKOVSHI-RUNTIME-EXPONENT
