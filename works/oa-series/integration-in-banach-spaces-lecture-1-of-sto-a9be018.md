# Integration in Banach spaces, Lecture 1 of Stochastic Evolution Equations

Jan van Neerven

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

5 documented

## OA7-C6-2062-01

**Documented** · zero subspace exception

§1.1, Lemma 1.1 p. 2 and use in Theorem 1.5, (3) to (1) p. 4.

*Version*  
Stochastic Evolution Equations, ISEM Lecture Notes 2007/08. Supplied TU Delft PDF, part 15. · ISEM Lecture Notes 2007/08, verified complete-note title page; the separate lecture PDF metadata is dated 27 April 2010 · ISEM Lecture Notes; Lecture1: Integration in Banach spaces · https://ocw.tudelft.nl/wp-content/uploads/Stoch\_Evol\_Equ.pdf

**Reading or claim**

~~~~text
A norming linear subspace \(F\) for separable \(E_0\) is said to contain a sequence of unit vectors norming \(E_0\).
~~~~

**Correction or proposal**

~~~~text
Allow functionals of norm at most one and take the zero sequence when \(E_0=0\). Otherwise \(F\) is nonzero and near-norming unit vectors exist. If the range is zero in Theorem 1.5 take the zero simple functions directly.
~~~~

**Evidence**

~~~~text
Take \(E_0=F=\{0\}\). The displayed supremum over the unit ball is zero as required but no unit vector belongs to \(F\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2062-01

## OA7-C6-2062-03

**Documented** · empty index space

§1.1, Lemma 1.2 p. 2, countable subcover step.

*Version*  
Stochastic Evolution Equations, ISEM Lecture Notes 2007/08. Supplied TU Delft PDF, part 15. · ISEM Lecture Notes 2007/08, verified complete-note title page; the separate lecture PDF metadata is dated 27 April 2010 · ISEM Lecture Notes; Lecture1: Integration in Banach spaces · https://ocw.tudelft.nl/wp-content/uploads/Stoch\_Evol\_Equ.pdf

**Reading or claim**

~~~~text
A sequence \(x_n\) in \(E_0\setminus\{0\}\) is chosen for every separable subspace \(E_0\).
~~~~

**Correction or proposal**

~~~~text
In this case the zero sequence of functionals separates points vacuously. Otherwise repeat elements if a finite subcover is used.
~~~~

**Evidence**

~~~~text
For \(E_0=\{0\}\) the cover is empty. It has an empty subcover but there is no sequence of nonzero points.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2062-03

## OA7-C6-2062-02

**Documented** · source of separating functional

§1.1, Lemma 1.2 p. 2, first sentence of proof.

*Version*  
Stochastic Evolution Equations, ISEM Lecture Notes 2007/08. Supplied TU Delft PDF, part 15. · ISEM Lecture Notes 2007/08, verified complete-note title page; the separate lecture PDF metadata is dated 27 April 2010 · ISEM Lecture Notes; Lecture1: Integration in Banach spaces · https://ocw.tudelft.nl/wp-content/uploads/Stoch\_Evol\_Equ.pdf

**Reading or claim**

~~~~text
The choice of \(x^*(x)\in F\) nonzero on \(x\) is attributed to Hahn–Banach.
~~~~

**Correction or proposal**

~~~~text
Use the stated separation by \(F\) on the pair \(x,0\). The open-cover proof then applies.
~~~~

**Evidence**

~~~~text
Hahn–Banach supplies an element of the whole dual. It does not by itself force membership in a prescribed \(F\). For instance on \(\mathbb R^2\) the second coordinate vanishes on the first axis.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2062-02

## OA7-C6-2062-05

**Documented** · distance convention

§1.2.1, Proposition 1.8 p. 5, (1) to (2).

*Version*  
Stochastic Evolution Equations, ISEM Lecture Notes 2007/08. Supplied TU Delft PDF, part 15. · ISEM Lecture Notes 2007/08, verified complete-note title page; the separate lecture PDF metadata is dated 27 April 2010 · ISEM Lecture Notes; Lecture1: Integration in Banach spaces · https://ocw.tudelft.nl/wp-content/uploads/Stoch\_Evol\_Equ.pdf

**Reading or claim**

~~~~text
The interior sets are defined using \(d(x,\complement U)\) for every open \(U\subseteq E\).
~~~~

**Correction or proposal**

~~~~text
Deal with \(f^{-1}(E)=A\) first or take the extended value \(+\infty\). For proper opens the displayed eventual membership test works, since a limit of points at distance greater than \(1/m\) from the complement is still at distance at least \(1/m\).
~~~~

**Evidence**

~~~~text
If \(U=E\), the infimum is over the empty set. It need not be finite.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2062-05

## OA7-C6-2062-04

**Documented** · implicit distinctness of centres

§1.2.1, Theorem 1.5 p. 4, first display in proof on p. 5.

*Version*  
Stochastic Evolution Equations, ISEM Lecture Notes 2007/08. Supplied TU Delft PDF, part 15. · ISEM Lecture Notes 2007/08, verified complete-note title page; the separate lecture PDF metadata is dated 27 April 2010 · ISEM Lecture Notes; Lecture1: Integration in Banach spaces · https://ocw.tudelft.nl/wp-content/uploads/Stoch\_Evol\_Equ.pdf

**Reading or claim**

~~~~text
The event \(f_n=x_k\) is identified with the event that \(k\) is the first minimizing index.
~~~~

**Correction or proposal**

~~~~text
Use the index event on the left and take its union over indices with the same value to recover each level set. This handles repetitions even in a singleton. Pointwise convergence and the equivalence stand.
~~~~

**Evidence**

~~~~text
Begin a dense sequence in the real line with \(x_1=x_2=0\). For \(f=0\), \(n=k=2\), the value equals \(x_2\) everywhere but the index is never two.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2062-04
