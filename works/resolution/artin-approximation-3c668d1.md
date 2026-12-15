# Artin Approximation

Guillaume Rond

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## RES-RON1

**Documented** · gap in a proof

Lemma 2.29 proof p. 138 in the journal, p. 31 of v4. The invoked Proposition 4.1 is p. 49 of v4.

*Version*  
Journal of Singularities 17 (2018), 108--192, and arXiv:1506.04717v4 (14 May 2018)

**Reading or claim**

~~~~text
The proof uses the assertion that the completion of every excellent local domain is a domain, referring to Proposition 4.1.
~~~~

**Correction or proposal**

~~~~text
Excellence gives a reduced completion \(B\). Flat going down shows that its finitely many minimal primes contract to zero. A nonzero polynomial of degree \(d\) over \(A\) therefore has at most \(d\) roots in each field \(\operatorname{Frac}(B/\mathfrak p)\). Since \(B\) embeds in their product, its root set is finite. Krull intersection separates the finitely many roots, so a sufficiently close solution in the henselization equals the original root. In the application to a polynomial local ring over a field, the completion is itself a power series domain.
~~~~

**Evidence**

~~~~text
Proposition~4.1 requires henselianity. Take \(A=(\mathbb Q[x,y]/(y^2-x^2(1+x)))_{(x,y)}\), excellent as a localization of an algebra of finite type over a field. It is a domain because the order of \(x^2(1+x)\) at \(x=-1\) is odd. For \(u=(1+x)^{1/2}\in\mathbb Q[[x]]\) with constant term one, the classes of \(y-xu\) and \(y+xu\) multiply to zero in the completion. Each has order one in the power series ring, whereas any nonzero multiple of the equation has order at least two.
~~~~

**Scope**  
Used in the resolution argument · thm:c5-fol-slice

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode), OpenAI GPT-6.2 Astra at reasoning effort ultra. Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode), OpenAI GPT-6.2 Astra at reasoning effort ultra, OpenAI GPT-6.3 Astra at reasoning effort max.

[Source](../../SOURCES.md#src-e4b6e1a477a148) · RON1
