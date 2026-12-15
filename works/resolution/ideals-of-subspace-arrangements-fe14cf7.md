# Ideals of Subspace Arrangements

Francesca Gandini

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

5 documented

## RES-GND1

**Documented** · false as stated

Algorithm~III.13, p.~31, line 3, and Proposition~III.15, p.~34, base case.

*Version*  
PhD thesis, University of Michigan, 2019

**Reading or claim**

~~~~text
The initialization assigns \(T_{w_j}=\{x_j\}\) for each \(j\), and the base case identifies \((M_{w_j})_{\le1}\) with \((x_j)\).
~~~~

**Correction or proposal**

~~~~text
Initialize \(T_w=\{x_j:w_j=w\}\) simultaneously and keep all variables in the queue. This recovers the base case including repeated weights.
~~~~

**Evidence**

~~~~text
Let two independent variables \(x,y\) have weight \(1\) for the sign action of \(C_2\) over \(\mathbb C\). The degree-one generators give \((x,y)\), strictly larger than either principal ideal.
~~~~

**Scope**  
Used in the resolution argument · thm:c3-q-weight

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · GND1

## RES-GND2

**Documented** · gap in a proof

Lemma~III.14, p.~33, Case 2, with Algorithm~III.13, p.~32, lines 11--13.

*Version*  
PhD thesis, University of Michigan, 2019

**Reading or claim**

~~~~text
Membership \(a_1\in T_u\) is used to infer that \(a_1x_k\) is tested.
~~~~

**Correction or proposal**

~~~~text
For nonconstant monomials choose a divisibility-minimal divisor of the given weight. It has length at most \(t\) by the prefix-sum argument, since from a longer list one can delete a nonempty zero-sum block among the first \(t\) terms. Every nonempty proper prefix in sorted order is minimal for its own weight, since a smaller divisor would shorten the whole word. Such prefixes have length below \(t\), so they enter the queue successively and the last step stores the minimal divisor. The same argument reaches every minimal divisor of degree at most \(k\) by the time the queue has processed degrees below \(k\), proving Proposition~III.15.
~~~~

**Evidence**

~~~~text
A monomial of degree \(t\) can be stored without being queued. For \(C_2\) acting by sign on \(x\), the algorithm stores \(x^2\) but never tests \(x^3\).
~~~~

**Scope**  
Used in the resolution argument · thm:c3-q-weight

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · GND2

## RES-GND3

**Documented** · misprint

Proposition~III.16, p.~34, first and third sentences of the proof.

*Version*  
PhD thesis, University of Michigan, 2019

**Reading or claim**

~~~~text
The bound becomes \(k\) instead of \(t\), and the proof excludes every divisor in \(T_w\) of a member \(m\in T_w\).
~~~~

**Correction or proposal**

~~~~text
Use \(t\) and exclude only a distinct divisor. Variables are minimal. Every proper monomial divisor has lower degree and, if stored, must already have been present when the candidate was tested. This gives the stated minimality.
~~~~

**Evidence**

~~~~text
There is no \(k\) in the statement and \(m\) divides itself. Initial variables enter without that test.
~~~~

**Scope**  
Used in the resolution argument · thm:c3-q-weight

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · GND3

## RES-GND4

**Documented** · gap in a proof

Proposition~III.17, p.~35, last sentence of the proof.

*Version*  
PhD thesis, University of Michigan, 2019

**Reading or claim**

~~~~text
From \(mz=ab\) with \(a,b\) invariant and \(z\nmid a\), the proof uses \(a\mid m\) to conclude that \(m\) is nonminimal.
~~~~

**Correction or proposal**

~~~~text
Select nonconstant factors each of degree at most \(t\) in an invariant factorization, and choose one avoiding \(z\). Equivalently among the first \(t\) factors of \(m\) two prefix sums agree, counting the empty prefix. The intervening invariant factor has degree at most \(t<\deg m\). Removing it gives a nonconstant proper divisor of weight \(w\). The proposition stands.
~~~~

**Evidence**

~~~~text
For \(w=0\), both \(m\) and \(z\) are invariant. Taking \(a=m\) and \(b=z\) gives the asserted divisibility with residual monomial \(1\), which is excluded from \(M_0\).
~~~~

**Scope**  
Used in the resolution argument · thm:c3-q-weight

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · GND4

## RES-GND5

**Documented** · false as stated

Theorem~III.18, p.~35, last assertion and proof, with the ideal convention of Proposition~III.17.

*Version*  
PhD thesis, University of Michigan, 2019

**Reading or claim**

~~~~text
The ideal \((M_w)\) is identified with \(S^G T_w\).
~~~~

**Correction or proposal**

~~~~text
Write \((M_w)=S T_w\). Its weight-\(w\) component is \(S^G T_w\) by keeping the invariant parts of the coefficients. In weight zero this component excludes constants. The invariant algebra equality \(S^G=K[T_0]\) follows by expanding in invariant monomials and factoring them inductively. Minimality follows since an expression in other generators would require a proper invariant divisor.
~~~~

**Evidence**

~~~~text
For the sign action on \(S=\mathbb C[x]\), \((M_1)=(x)\) contains \(x^2\), whereas \(S^G T_1=x\mathbb C[x^2]\) does not. A polynomial in the ideal need not have weight \(w\) or be a monomial.
~~~~

**Scope**  
Used in the resolution argument · thm:c3-q-weight

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · GND5
