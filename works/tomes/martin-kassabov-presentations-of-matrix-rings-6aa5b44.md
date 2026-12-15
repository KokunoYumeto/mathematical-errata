# Martin Kassabov, Presentations of matrix rings

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented

## T5-BV-SF-0018

**Documented** · wrong terminal exponent in a displayed reduction

Lemma 2, first branch p.1; induction p.2

*Version*  
primary publisher PDF, pp.1--3; arXiv:0907.3701 identified in bibliography

**Reading or claim**

~~~~text
For \(m\ge\ell\ge k\), the printed reduction of \(x^ky^\ell x^m\) ends in \(y^{\ell-k}x^k\).
~~~~

**Correction or proposal**

~~~~text
The branch is \(y^{\ell-k}x^m\); the other branch is \(x^{k+m-\ell}\). The chapter proves the reduction directly in \(R_n\).
~~~~

**Evidence**

~~~~text
In \(R_n=\mathbb Z\langle x,y\rangle/(x^n,y^n,xy+y^{n-1}x^{n-1}-1)\), take \(n=2,k=0,\ell=m=1\). Under \(x\mapsto X,y\mapsto Y\), \(YX=e_{11}\), whereas the printed branch gives \(Y=e_{10}\); application to the zeroth basis vector separates them.
~~~~

**Scope**  
What still holds: The presentation and matrix-ring theorem remain, with the complete inverse maps and subsequent matrix-unit calculations.

**Attribution**  
Kassabov source text pp.1--3 and native pp.2--3; Doty--Giaquinto text pp.1--7,21--22 and native pp.4,6. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-24f6fa9c4e54bd) · BV-SF-0018

## T5-BV-SF-0019

**Documented** · wrong exponent placement in the first term

Lemma 3, last line of second calculation, p.2

*Version*  
primary publisher PDF pp.1--3

**Reading or claim**

~~~~text
The last expression for \(y^ix^jy\) starts with \(y^{i-1}x^j\).
~~~~

**Correction or proposal**

~~~~text
Use \(y^ix^jy=y^ix^{j-1}-y^{n+i-j}x^{n-1}\), derived in the same presented ring.
~~~~

**Evidence**

~~~~text
For \(n=2,i=j=1\), the left side has image \(YXY=Y\), but the printed final expression has image \(X\).
~~~~

**Scope**

~~~~text
What still holds: The additive-generation argument \(T=\sum_{0\le i,j<n}\mathbb Z y^ix^j=R_n\) and the matrix-ring theorem remain proved using the corrected formulas.
~~~~

**Attribution**  
Kassabov source text pp.1--3 and native pp.2--3; Doty--Giaquinto text pp.1--7,21--22 and native pp.4,6. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-24f6fa9c4e54bd) · BV-SF-0019

## T5-BV-SF-0020

**Documented** · boundary index misprint

Lemma 5 proof, p.3, boundary qualification

*Version*  
primary publisher PDF pp.1--3

**Reading or claim**

~~~~text
The calculation of \(xa_{ij}\), with \(a_{ij}=y^ix^j-y^{i+1}x^{j+1}\), carries the printed qualification \(j>0\).
~~~~

**Correction or proposal**

~~~~text
Replace the qualification by \(i>0\) and retain the explicit \(i=0\) calculation; out-of-range \(a_{ij}\) equal zero.
~~~~

**Evidence**

~~~~text
The calculation uses the first corrected reduction for \(i>0\), giving \(xa_{ij}=a_{i-1,j}\). Separately \(xa_{0j}=(1-xy)x^{j+1}=y^{n-1}x^{n+j}=0\).
~~~~

**Scope**  
What still holds: The matrix-unit products, telescoping generators and two inverse ring maps prove the unchanged matrix-ring theorem.

**Attribution**  
Kassabov source text pp.1--3 and native pp.2--3; Doty--Giaquinto text pp.1--7,21--22 and native pp.4,6. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-24f6fa9c4e54bd) · BV-SF-0020
