# BMST 2025, Introduction to \\(p\\)-adic Numbers

Adrien Morin

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

6 documented

## RES-MOR5

**Documented** · missing hypothesis

Corollary~15.16, p.~61, statement and application of Corollary~15.15.

*Version*  
Supplied 2025 lecture notes, checked 12 December 2026

**Reading or claim**

~~~~text
An entire power series has only finitely many zeros on every closed ball about zero.
~~~~

**Correction or proposal**

~~~~text
Require \(f\ne0\). Then \(f(\gamma T)\) is nonzero for \(\gamma\ne0\), and the preceding corollary applies on rescaling to a disc containing the given one.
~~~~

**Evidence**

~~~~text
The zero series over \(\mathbb Q_p\) converges everywhere and vanishes on the infinite closed unit ball. The preceding corollary explicitly requires a nonzero series.
~~~~

**Scope**  
Used in the resolution argument · prop:exists-weierstrass-fact

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · MOR5

## RES-MOR2

**Documented** · misprint

Definition~15.7, p.~57, first sentence after the definition.

*Version*  
Supplied 2025 lecture notes, checked 12 December 2026

**Reading or claim**

~~~~text
The explicit criterion for being distinguished of order \(n\) uses \(|a_k|>|a_n|\) for \(k>n\) along with \(|a_n|=\|f\|\).
~~~~

**Correction or proposal**

~~~~text
Read \(|a_k|<|a_n|\) for every \(k>n\). This agrees with the displayed definition and the reduction criterion.
~~~~

**Evidence**

~~~~text
The norm is an upper bound for every coefficient. In \(f=T^n\), the last index attaining the norm is \(n\) while every later coefficient vanishes.
~~~~

**Scope**  
Used in the resolution argument · prop:exists-weierstrass-fact

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · MOR2

## RES-MOR4

**Documented** · false as stated

Remark after Corollary~15.13, p.~60, definition of vanishing order.

*Version*  
Supplied 2025 lecture notes, checked 12 December 2026

**Reading or claim**

~~~~text
At arbitrary \(x\in K\), the unit factor and its inverse have no zero at \(x\), so the polynomial quotient gives the order.
~~~~

**Correction or proposal**

~~~~text
Restrict to \(x\in K\) with \(|x|\le1\). Evaluation at such a point takes units to nonzero elements. The closed unit disc is the domain used in Corollary~15.14.
~~~~

**Evidence**

~~~~text
Over \(K=\mathbb Q_p\), \(1-pT\) is a unit of the Tate algebra, yet as a polynomial has a zero at \(x=p^{-1}\). The inverse geometric series does not converge there.
~~~~

**Scope**  
Used in the resolution argument · prop:exists-weierstrass-fact

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · MOR4

## RES-MOR6

**Documented** · false as stated

Theorem~15.17, p.~61, coefficient field of the asserted product identity.

*Version*  
Supplied 2025 lecture notes, checked 12 December 2026

**Reading or claim**

~~~~text
For an entire series over \(\mathbb C_K\), the product identity holds in \(K\langle T\rangle\).
~~~~

**Correction or proposal**

~~~~text
Use \(\mathbb C_K\langle T\rangle\) for the ambient ring, \(T^r\) for the initial power, and specify \(f\ne0\) with the finite or empty product convention as needed. This corrects the scope, without claiming verification of the referenced proof in Gouvêa.
~~~~

**Evidence**

~~~~text
Put \(K=\mathbb Q_p\), \(\alpha\in\mathbb C_K\setminus K\), and \(f=\alpha\prod_{i\ge1}(1-p^iT)\). On every finite radius the deviations from \(1\) have norms tending to zero. The product converges there, and at a point is nonzero unless some factor vanishes. It has the infinite root list \(p^{-i}\) but constant coefficient \(\alpha\notin K\).
~~~~

**Scope**  
Used in the resolution argument · prop:exists-weierstrass-fact

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · MOR6

## RES-MOR3

**Documented** · misprint

Theorem~15.8, pp.~57--58, first displayed equality on p.~58, uniqueness proof.

*Version*  
Supplied 2025 lecture notes, checked 12 December 2026

**Reading or claim**

~~~~text
After writing \((q-q')g=r'-r\), the reduced zero sum has the two summands \(\overline{q-q'}\,\bar g\) and \(\overline{r'-r}\).
~~~~

**Correction or proposal**

~~~~text
Use \(\overline{r-r'}\) in that sum. Alternatively apply the norm equality already proved to the zero series with quotient \(q-q'\) and remainder \(r-r'\).
~~~~

**Evidence**

~~~~text
Subtracting \(q'g+r'\) from \(qg+r\) gives \((q-q')g+(r-r')\). Reversing only the remainder changes this expression by \(2(r'-r)\), which need not vanish in the polynomial subtraction identity in odd residue characteristic.
~~~~

**Scope**  
Used in the resolution argument · prop:exists-weierstrass-fact

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · MOR3

## RES-MOR1

**Documented** · gap in a proof

Theorem~15.8, pp.~57--58, p.~58, proof of existence, tail norm and choice of \\(f'\\).

*Version*  
Supplied 2025 lecture notes, checked 12 December 2026

**Reading or claim**

~~~~text
For a normalized distinguished series \(g\) of order \(n\), take the norm \(\varepsilon\) of its tail above \(n\), then approximate any \(f\) in the Tate algebra by a polynomial \(f'\) with \(\|f-f'\|\le\varepsilon\|f\|\).
~~~~

**Correction or proposal**

~~~~text
Replace \(\varepsilon\) by any positive bound below one for the tail norm and use the corresponding weak inequality in the final estimate. Truncation then gives \(f'\), and the iteration still contracts.
~~~~

**Evidence**

~~~~text
For \(g=T\) one has \(n=1\) and \(\varepsilon=0\). The choice \(f=\sum_{m\ge0}\pi^m T^m\) with \(0<|\pi|<1\) would require \(f=f'\), impossible for a polynomial.
~~~~

**Scope**  
Used in the resolution argument · prop:exists-weierstrass-fact

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · MOR1
