# Binomial coefficients modulo prime powers

Andrew Granville

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## HPR-GranvilleCarry

**Documented** · false restatement of the correct carry formula

\\S1, printed p.~2, sentence immediately following the digit product equivalent to (1); compare p.~1, statement preceding (1).

*Version*  
Rochester-hosted author text, PDF (SHA-256 b18bc6079cab58ce31e0f7c77aaa264423987822484d074e390cda83b54cd66a)

**Reading or claim**

~~~~text
The valuation of \(\binom n m\) is said to equal the number of digit positions with \(n_i<m_i\).
~~~~

**Correction or proposal**

~~~~text
Count all carries in \(m+(n-m)=n\), including propagated carries, as stated on p.~1. Equivalently count all borrows during subtraction, including the incoming borrow when comparing digits. A positive number of carries is equivalent to the existence of some index with \(m_i>n_i\); their counts need not agree. The article uses the correct carry rule.
~~~~

**Evidence**

~~~~text
For \(p=2\), \(n=4=(100)_2\), \(m=1=(001)_2\), only \(i=0\) has \(n_i<m_i\), but \(\binom41=4\) has valuation two. Subtracting \(m\) from \(n\) borrows twice. The digit inequality and the correct preceding carry formulation were read in the PDF.
~~~~

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6.2 Astra in Codex at reasoning effort ultra. The record names no human check.

[Source](../../SOURCES.md#src-a4cd945fb28c12) · GranvilleCarry
