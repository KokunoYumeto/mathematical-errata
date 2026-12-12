# Amalgamating valued fields

Will Johnson

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented

## RES-JN1

**Documented** · misprint

Lemma 1.1 and its proof, p.~1, used in Lemma 2.1 on p.~3.

*Version*  
Draft dated 29 May 2015

**Reading or claim**

~~~~text
For a local ring \((A,\mathfrak m)\) and finite \(A\)-module \(M\) the printed hypothesis is \(A=\mathfrak m A\), with conclusion \(A=0\).
~~~~

**Correction or proposal**

~~~~text
Read \(M=\mathfrak m M\) and \(M=0\). In a minimal generating tuple of positive length write \(g_1=\sum_{i=1}^n m_i g_i\) with \(m_i\in\mathfrak m\). The unit multiplying \(g_1\) on rearrangement is \(1-m_1\), correcting the free index in \(1-m_i\). Eliminate \(g_1\), a contradiction. This gives the Nakayama step of Lemma 2.1.
~~~~

**Evidence**

~~~~text
One has \(\mathfrak m A=\mathfrak m\subsetneq A\). The printed hypothesis never holds, whereas on p.~3 the needed hypothesis is \(\mathfrak m A[x]=A[x]\) on a finite \(A\)-module.
~~~~

**Scope**  
Used in the resolution argument · thm:c2-pff-fibre-valued-extension

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · JN1

## RES-JN2

**Documented** · misprint

Lemma 1.4, p.~2, immediately after the displayed implication chain.

*Version*  
Draft dated 29 May 2015

**Reading or claim**

~~~~text
For an injection \(f:A\to R\), the chain from \(x\in f^{-1}(\mathfrak q)\) through \(f(x)\in\mathfrak q\) to \(x\in\mathfrak p\) is quantified over \(x\in R\).
~~~~

**Correction or proposal**

~~~~text
Read \(x\in A\). The prime \(\mathfrak q\) obtained by localization avoids \(f(A\setminus\mathfrak p)\), giving \(f^{-1}(\mathfrak q)\subseteq\mathfrak p\). Minimality yields equality. Lemma 1.4 and the amalgamation theorem stand.
~~~~

**Evidence**

~~~~text
The domain of \(f\) is \(A\). For \(\mathbf Z\hookrightarrow\mathbf Q\), the indicated quantifier includes \(x=1/2\), for which \(f(x)\) is undefined.
~~~~

**Scope**  
Used in the resolution argument · thm:c2-pff-fibre-valued-amalgamation

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · JN2

## RES-JN3

**Documented** · misprint

Lemma 2.1, p.~3, immediately after the proof of Claim 2.2, first three displays.

*Version*  
Draft dated 29 May 2015

**Reading or claim**

~~~~text
Of \(\mathfrak m A[x]=A[x]\) and \(\mathfrak m A[x^{-1}]=A[x^{-1}]\), the first is said to give \(1=\sum_{i=0}^n m_i x^{-i}\), followed by rearrangements with leading exponent \(i\).
~~~~

**Correction or proposal**

~~~~text
Use the second equality and multiply by \(x^n\) to get \((1-m_0)x^n=\sum_{i=1}^n m_i x^{n-i}\). Here \(1-m_0\) is a unit and \(n>0\), proving integrality. Now the first equality contradicts Nakayama for \(A[x]\) as a finite nonzero module. Lemma 2.1 and Theorem 3.1 stand.
~~~~

**Evidence**

~~~~text
The first equality gives nonnegative powers of \(x\). The negative powers come from the second. The index \(i\) in the sum is bound and cannot be used as a free exponent in the rearrangement.
~~~~

**Scope**  
Used in the resolution argument · thm:c2-pff-fibre-valued-extension

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · JN3
