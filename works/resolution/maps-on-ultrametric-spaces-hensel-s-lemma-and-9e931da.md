# Maps on ultrametric spaces, Hensel's Lemma, and differential equations over valued fields

Franz-Viktor Kuhlmann

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

5 documented

## RES-FKT34

**Documented** · misprint

Introduction, p.~5, Hensel's Lemma revisited, second paragraph. Compare the definition on p.~15 and Theorem~22, p.~19.

*Version*  
arXiv:1003.5677v1, 29 March 2010 and author copy, 15 April 2009

**Reading or claim**

~~~~text
For a spherically complete valued field, \(f\in\mathcal O[X]\), \(b\in\mathcal O\) and \(s=f^{\prime}(b)\ne0\), the inequality \(vf(b)\ge2vs\) is said to imply \(0\in f(b)+s^2\mathcal M\) and give a zero \(a\) with \(v(a-b)>vs\).
~~~~

**Correction or proposal**

~~~~text
Use \(vf(b)>2vs\), equivalent to the desired membership by \(\mathcal M=\{x:vx>0\}\). Theorem~22 and its multivariate counterpart use the strict inequality.
~~~~

**Evidence**

~~~~text
Take \(\mathbf F_p((t))\) with \(vt=1\), \(b=0\), \(f=tX+t^2\). This complete discretely valued field is spherically complete, since any nest of balls has a smallest ball or a countable cofinal sequence with radii tending to zero. Here \(vf(0)=2vs=2\) and \(t^2\notin t^2\mathcal M\). The only zero is \(-t\), of value one.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-jac-newton

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · FKT34

## RES-FKT31

**Documented** · misprint

\\S4.4 Theorem~23 p.~20, proof, sentence beginning with the second bijection. Compare Theorem~21(b) p.~19.

*Version*  
arXiv:1003.5677v1, 29 March 2010, compared with the author copy dated 15 April 2009

**Reading or claim**

~~~~text
With \(s=\det J_f(b)\) and \(J^*=\operatorname{adj}(J_f(b))\), the map \(J^*f\) carries \(b+s\mathfrak m^n\) onto \(s^{-2}J^*f(b)+\mathfrak m^n\).
~~~~

**Correction or proposal**

~~~~text
Keep the first image \(J^*f(b)+s^2\mathfrak m^n\), or rescale the map by \(s^{-2}\) for the second target. Both give the required zero.
~~~~

**Evidence**

~~~~text
Over the spherically complete field \(\mathbf F_p((t))\), take \(n=1,\ b=0,\ f(X)=tX\). The image is \(t^2\mathfrak m\), strictly smaller than \(\mathfrak m\).
~~~~

**Scope**  
Used in the resolution argument · cor:c3-disc-det

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · FKT31

## RES-FKT32

**Documented** · gap in a proof

\\S4.4 Theorem~24 p.~20, last sentences of the forward implication.

*Version*  
arXiv:1003.5677v1, 29 March 2010, compared with the author copy dated 15 April 2009

**Reading or claim**

~~~~text
Uniqueness of a nearby zero in a maximal immediate extension \(L/K\) is applied to every conjugate in the algebraic closure of \(K\).
~~~~

**Correction or proposal**

~~~~text
In a common valued overfield write \(f(u)-f(v)=A(u-v)\) by polynomial differences. For \(u,v\in b+s\mathfrak m^n\) and \(s=\det J_f(b)\ne0\), one has \(A-J_f(b)\in s\mathfrak m^{n\times n}\). Hence \(\det A\in s(1+\mathfrak m)\) and the zeros coincide. Equivalently start with a maximal immediate extension of an algebraic closure of \(K\).
~~~~

**Evidence**

~~~~text
The conjugates are nearby by henselianity. Membership in \(L\) has not yet been shown for the conjugates. The stated uniqueness in \(L\) alone does not quantify over them.
~~~~

**Scope**  
Used in the resolution argument · cor:c3-disc-det

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · FKT32

## RES-FKT33

**Documented** · misprint

\\S4.4 Theorem~25 p.~21, Jacobian, conclusion and estimates in the proof.

*Version*  
arXiv:1003.5677v1, 29 March 2010, compared with the author copy dated 15 April 2009

**Reading or claim**

~~~~text
With \(m<n\) and \(n\) equations in the \(n\) unknowns \(Y_j\), the displayed Jacobian ends at row \(m\), the conclusion asks for the first \(m\) equations and several proof minima stop at \(m\).
~~~~

**Correction or proposal**

~~~~text
Use \(n\) rows and all \(n\) equations throughout, with \(\min_{i\le n}v f_i(x^{\prime},y)\ge\min_{j\le m}v(x^{\prime}_j-x_j)>2v(\det J(z))\). Use \(f_i(z)\) in the difference. The determinant valuation is unchanged and the polynomial system in \(Y\) is square.
~~~~

**Evidence**

~~~~text
The printed Jacobian has no determinant. Even repairing its size alone, with \(m=1,\ n=2,\ f_i=Y_i,\ z=0\) and \(x^{\prime}=t\) over \(\mathbf F_p((t))\), both \((0,0)\) and \((0,t)\) satisfy the first equation and the stated bound.
~~~~

**Scope**  
Used in the resolution argument · cor:c3-disc-det

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · FKT33

## RES-FKT35

**Documented** · misprint

p.~15, immediately after the definitions of the valuation ring, valuation ideal and residue field, second ball identity.

*Version*  
arXiv:1003.5677v1, 29 March 2010 and author copy, 15 April 2009

**Reading or claim**

~~~~text
The set \(\{y\in K:vy>vc\}\) is written as \(c\mathcal O\).
~~~~

**Correction or proposal**

~~~~text
For \(c\ne0\) write \(c\mathcal M=\{y\in K:vy>vc\}\) by division by \(c\). The preceding weak inequality describes \(c\mathcal O\). This agrees with the balls in Theorems~21 and~22.
~~~~

**Evidence**

~~~~text
For \(c=1\), the left side of the printed identity contains one and the strict ball does not.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-jac-newton

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · FKT35
