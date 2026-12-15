# Lecture notes for Math55a: Honors Abstract Algebra, Fall2016

Noam D. Elkies

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

4 documented

## OA7-C6-2137-04

**Documented** · scalar versus operator scope

First paragraph about Chapter 8, HTML lines 955–959.

*Version*  
N. D. Elkies, Math 55a Fall 2016, Harvard course HTML as supplied. · 2016 · Harvard University author course page · https://abel.math.harvard.edu/~elkies/M55a.16/index.html

**Reading or claim**

~~~~text
The exception about extracting square roots in characteristic two immediately follows a restriction to algebraically closed fields.
~~~~

**Correction or proposal**

~~~~text
If extraction refers to the matrix construction, say so explicitly. The obstruction there is real, even over an algebraically closed field. It does not apply to scalar existence.
~~~~

**Evidence**

~~~~text
In an algebraically closed field \(t^2-a\) always has a root. In characteristic two the two scalar roots coincide. At operator level, a nonscalar size-two Jordan block with nonzero eigenvalue has no square root of that size in characteristic two. Any square root would commute with it and hence have the form \(bI+cN\) with \(N^2=0\), whose square is scalar.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2137-04

## OA7-C6-2137-03

**Documented** · direction of change

Gram matrix, HTML lines 947–949.

*Version*  
N. D. Elkies, Math 55a Fall 2016, Harvard course HTML as supplied. · 2016 · Harvard University author course page · https://abel.math.harvard.edu/~elkies/M55a.16/index.html

**Reading or claim**

~~~~text
The determinant is described as increasing by the squared distance factor.
~~~~

**Correction or proposal**

~~~~text
The determinant is multiplied by the squared distance. For independent original columns subtract the orthogonal projection of the new vector onto their span, a determinant-preserving column operation with its adjoint on the rows. For dependent original columns both determinants are zero.
~~~~

**Evidence**

~~~~text
Append \((\sqrt{3}/2,1/2)\) to \((1,0)\). The determinant drops from one to \(1/4\) even for unit vectors.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2137-03

## OA7-C6-2137-02

**Documented** · incorrect index sets

Positive definiteness and signature, HTML lines 896–921.

*Version*  
N. D. Elkies, Math 55a Fall 2016, Harvard course HTML as supplied. · 2016 · Harvard University author course page · https://abel.math.harvard.edu/~elkies/M55a.16/index.html

**Reading or claim**

~~~~text
The principal minors for the sign tests are defined by taking all square submatrices containing the top left entry.
~~~~

**Correction or proposal**

~~~~text
A principal minor uses the same row and column set. Use the leading principal minors \(\Delta_j\) from rows and columns \(1,\ldots,j\) for the stated sequence, with \(\Delta_0=1\). When these determinants are nonzero, successive Hermitian elimination is congruence to a diagonal with pivots \(\Delta_j/\Delta_{j-1}\), giving the claimed signs and the positivity test.
~~~~

**Evidence**

~~~~text
For the positive definite identity matrix of order three, rows \(1,2\) and columns \(1,3\) give a singular submatrix containing that entry. Moreover several submatrices of the same size can contain it.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2137-02

## OA7-C6-2137-01

**Documented** · space label

Sesquilinear forms, HTML lines 615–627.

*Version*  
N. D. Elkies, Math 55a Fall 2016, Harvard course HTML as supplied. · 2016 · Harvard University author course page · https://abel.math.harvard.edu/~elkies/M55a.16/index.html

**Reading or claim**

~~~~text
The basis and form are put on \(F\).
~~~~

**Correction or proposal**

~~~~text
Put the basis and form on \(V\) over \(F\), with values in \(F\).
~~~~

**Evidence**

~~~~text
The later variable \(v\) ranges over \(V\). The field \(F\) as a vector space over itself would have just one basis element.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2137-01
