# David W. Masser, Elliptic Functions and Transcendence

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## T5-BV-SF-0027

**Documented** · coefficient confused with third derivative

Taylor expansion p.117 and coefficient/nonvanishing calculation p.118

*Version*  
Lecture Notes in Mathematics 437, 1975, Appendix One PDF

**Reading or claim**

~~~~text
After defining Taylor coefficients \(\Phi(X,Y)=\sum\beta_{\mu\nu}(X-j)^\mu(Y-j)^\nu\), p.118 prints \(\beta_{03}=6Q(j)\) for \(\Phi(j,Y)=(Y-j)^3Q(Y)\).
~~~~

**Correction or proposal**

~~~~text
Use \(\beta_{03}=Q(j)\); the diagonal map \(b\mapsto6b\) and inverse \(d\mapsto d/6\) transport the coefficient and derivative conventions.
~~~~

**Evidence**

~~~~text
Direct coefficient extraction gives \(\beta_{03}=Q(j)\), while \(\partial_Y^3\Phi(j,j)=6Q(j)=6\beta_{03}\).
~~~~

**Scope**  
What still holds: Nonvanishing and Masser's algebraicity conclusion survive. This factorial correction is distinct from the exceptional quotient's additional factor three and both exact transports are printed.

**Attribution**  
Historic earlier misattributions are retained as history, not silently treated as evidence. The algebraicity conclusion is retained at its recorded scope. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-24f6fa9c4e54bd) · BV-SF-0027

## T5-BV-SF-0028

**Documented** · missing factor three in the exceptional quotient

exceptional quotient p.118, followed through (106), p.119

*Version*  
1975 Appendix One, printed pp.113--122

**Reading or claim**

~~~~text
In Taylor coefficients, the printed exceptional quotient is \(\gamma_M=N/\beta\), with \(\beta=\beta_{03}=\beta_{30}\) and \(N=\beta_{40}-\beta_{31}+\beta_{22}-\beta_{13}+\beta_{04}\).
~~~~

**Correction or proposal**

~~~~text
Use \(N/(3\beta_{30})\) in the exceptional case. The inverse coefficient relation is \(\gamma_M=3\Gamma\), \(\Gamma=\gamma_M/3\), followed by the printed affine transports of \(\Psi,h,\chi^*\). The derivative convention has a separate factorial map.
~~~~

**Evidence**

~~~~text
The full fourth-order local-branch extraction gives \(\Gamma=N/(3\beta)\). At \(\tau=(-1+3i\sqrt3)/2,D=27,j=-12288000\), the exact modular-polynomial certificate gives \(\Gamma=11321/131090432000\) and \(\Psi=240/253\); the undivided quotient gives \(-1161948/64009\).
~~~~

**Scope**  
What still holds: The ordinary formula, every stated nonvanishing condition, primitive representatives and Masser's algebraicity conclusion are retained at their proved domains. No universal nonvanishing of the numerator is inferred.

**Attribution**  
Historic earlier misattributions are retained as history, not silently treated as evidence. The algebraicity conclusion is retained at its recorded scope. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-24f6fa9c4e54bd) · BV-SF-0028
