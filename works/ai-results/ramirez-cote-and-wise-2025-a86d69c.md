# Ramirez-Côté and Wise 2025

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

13 documented

## AIR-f256-wideal

**Documented** · unnecessary restriction

Definition 13 and Lemma 15 p. 8

*Version*  
Ramirez-Côté and Wise 2025

**Reading or claim**

~~~~text
The setup uses a maximal ideal for substitution.
~~~~

**Correction or proposal**

~~~~text
Use the variable ideal. Interpret the power as a tensor power whose products span each layer.
~~~~

**Evidence**

~~~~text
The variable ideal in integral series has quotient \(\mathbb Z\).
~~~~

**Attribution**  
Check recorded: Section writer checked the source and repair. The second reader also checked this. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f256:wideal

## AIR-f256-wnorm

**Documented** · proof gap

Definition 14 p. 8 and second proof p. 9

*Version*  
Ramirez-Côté and Wise 2025

**Reading or claim**

~~~~text
The image pseudonorm bound gives a Banach contraction.
~~~~

**Correction or proposal**

~~~~text
Bound differences relative to input distance. The finite theorem follows by f256:filtered.
~~~~

**Evidence**

~~~~text
For self-maps of \(t\mathbb Z[[t]]\), \(k\mapsto k-([t]k)t+t^2\) maps to the square ideal with no fixed point. Its linear version omitting \(t^2\) fixes that whole ideal.
~~~~

**Attribution**  
Check recorded: Section writer checked the source and repair. The second reader also checked this. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f256:wnorm

## AIR-f256-wroot

**Documented** · missing hypothesis

Equation (1) and Theorem 7 pp. 4–5

*Version*  
Ramirez-Côté and Wise 2025

**Reading or claim**

~~~~text
Fractional powers exist over the initial coefficient ring for nonzero sum \(r\).
~~~~

**Correction or proposal**

~~~~text
Use \(\sum_{i=0}^N\binom ai x^i\) when defined. Invert \(r\) as in Theorem 10. See f256:filtered.
~~~~

**Evidence**

~~~~text
Already \(t^2=1+x\) is impossible over integral series by the linear coefficient. For \(a=1\) the printed partial sums have two copies of \(1+x\).
~~~~

**Attribution**  
Check recorded: Section writer checked the source and repair. The second reader also checked this. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f256:wroot

## AIR-f256-wdegree

**Documented** · incorrect exponent

Introduction p. 1

*Version*  
Ramirez-Côté and Wise 2025

**Reading or claim**

~~~~text
The unitary degree is the exponent sum \(r\).
~~~~

**Correction or proposal**

~~~~text
Read \(r^n\) on \(U(n)\) by f256:generators. The nonzero degree argument stands.
~~~~

**Evidence**

~~~~text
On \(U(2)\), squaring multiplies each of two exterior generators by two, hence gives degree four.
~~~~

**Attribution**  
Check recorded: Section writer checked the source and repair. The second reader also checked this. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f256:wdegree

## AIR-f256-wtrivial

**Documented** · missing hypothesis

Introduction p. 1

*Version*  
Ramirez-Côté and Wise 2025

**Reading or claim**

~~~~text
One generator and one relation always leave a nontrivial group.
~~~~

**Correction or proposal**

~~~~text
Require \(G\ne1\). See f256:kervaire.
~~~~

**Evidence**

~~~~text
Take \(G=1,W=t\).
~~~~

**Attribution**  
Check recorded: Section writer checked the source and repair. The second reader also checked this. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f256:wtrivial

## AIR-f256-wunits

**Documented** · domain error

Introduction p. 2 and Remark 8 p. 5

*Version*  
Ramirez-Côté and Wise 2025

**Reading or claim**

~~~~text
The full integral unit group is torsion-free and orderable. No cyclic quotient of positive order embeds.
~~~~

**Correction or proposal**

~~~~text
Use integral principal units, where the lowest term proves torsion-freeness. Require order greater than one for nonembedding. In the alternating example take odd length parameter.
~~~~

**Evidence**

~~~~text
The element \(-1\) has order two. For \(g=1+x\), solutions \(\pm g^{-1}\) and \(\pm1\) occur for the two commutative examples. The trivial group embeds.
~~~~

**Attribution**  
Check recorded: Section writer checked the source and repair. The second reader also checked this. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f256:wunits

## AIR-f256-wjac

**Documented** · proof gap

Lemma 18 and second proof p. 9

*Version*  
Ramirez-Côté and Wise 2025

**Reading or claim**

~~~~text
Determinant one makes the displayed fixed point provide a solution.
~~~~

**Correction or proposal**

~~~~text
Use \(k-J^{-1}(W(1+k)-1)\). The corrected internal theorem follows by f256:filtered.
~~~~

**Evidence**

~~~~text
For \(W_1=(1+x)t_2,W_2=t_1^{-1}\) the linear part takes \((u,v)\) to \((v,-u)\). The solution \(k=(0,(1+x)^{-1}-1)\) is not fixed, since \(Jk\ne k\).
~~~~

**Attribution**  
Check recorded: Section writer checked the source and repair. The second reader also checked this. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f256:wjac

## AIR-f256-wcompose

**Documented** · inverse direction

Second proof of Theorem 10 p. 9

*Version*  
Ramirez-Côté and Wise 2025

**Reading or claim**

~~~~text
Apply \(S^{-1}\) to the solution of \(W''=W'\circ S\).
~~~~

**Correction or proposal**

~~~~text
Use \(S(k)\) in increment coordinates. See f256:filtered.
~~~~

**Evidence**

~~~~text
For \(W'=(g t_3,t_1,t_2)\), \(g=1+x\), and \(S(u,v,w)=(v,w,u)\), the solution of \(W''\) has its nonzero increment first. The inverse substitution moves it second instead of third.
~~~~

**Attribution**  
Check recorded: Section writer checked the source and repair. The second reader also checked this. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f256:wcompose

## AIR-f256-wleft

**Documented** · missing cancellation

Section 2.2 p. 2

*Version*  
Ramirez-Côté and Wise 2025

**Reading or claim**

~~~~text
Monomial multiplication scales distances exactly.
~~~~

**Correction or proposal**

~~~~text
Keep the upper bound. It suffices.
~~~~

**Evidence**

~~~~text
Use monoid \(\langle a,b,c\mid ab=ac\rangle\) with all three generators in degree one. Left multiplication by \(a\) identifies distinct \(b,c\).
~~~~

**Attribution**  
Check recorded: Section writer checked the source and repair. The second reader also checked this. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f256:wleft

## AIR-f256-wstrict

**Documented** · strictness

Theorem 5 p. 4

*Version*  
Ramirez-Côté and Wise 2025

**Reading or claim**

~~~~text
The first bound on output distance is strict.
~~~~

**Correction or proposal**

~~~~text
Use the weak bound with the same contraction constant. The conclusion stands.
~~~~

**Evidence**

~~~~text
For \(W(t)=(1+x)t\) the inputs \(x,0\) have output difference \(-x^2\).
~~~~

**Attribution**  
Check recorded: Section writer checked the source and repair. The second reader also checked this. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f256:wstrict

## AIR-f256-wsum

**Documented** · metric mismatch

Theorem 9 pp. 5–6

*Version*  
Ramirez-Côté and Wise 2025

**Reading or claim**

~~~~text
Sum metric used in the contraction argument.
~~~~

**Correction or proposal**

~~~~text
Use the maximum metric of Section 2.2 with common positive lower bound. The assertion stands.
~~~~

**Evidence**

~~~~text
For \(g=1+x,W_1=g t_1,W_2=[g,t_1]t_2\), compare \((y,0),(0,0)\) over free series. Both output differences have degree two, giving distance sum \(1/2\) equal to the input distance.
~~~~

**Attribution**  
Check recorded: Section writer checked the source and repair. The second reader also checked this. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f256:wsum

## AIR-f256-wtails

**Documented** · valuation gap

Theorems 9–10 pp. 6–7

*Version*  
Ramirez-Côté and Wise 2025

**Reading or claim**

~~~~text
Both tails have degree equal to that of their difference. All nonconstant coefficients have degree at least one.
~~~~

**Correction or proposal**

~~~~text
Truncate at the first differing degree. Both tails have at least this degree. Use positive degrees for the constant in the transformed series.
~~~~

**Evidence**

~~~~text
One tail can be zero, and a generator can have real degree \(1/2\).
~~~~

**Attribution**  
Check recorded: Section writer checked the source and repair. The second reader also checked this. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f256:wtails

## AIR-f256-wcolumns

**Documented** · matrix convention

Theorems 9–11 pp. 5–7

*Version*  
Ramirez-Côté and Wise 2025

**Reading or claim**

~~~~text
Reducing the relators performs row operations.
~~~~

**Correction or proposal**

~~~~text
Use columns. Scaling modulo a prime lifts to an exponent prime to it and no principal unit has that nontrivial order. See f256:filtered.
~~~~

**Evidence**

~~~~text
The exponent of \(t_p\) in \(W_q\) occupies entry \(p,q\).
~~~~

**Attribution**  
Check recorded: Section writer checked the source and repair. The second reader also checked this. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f256:wcolumns
