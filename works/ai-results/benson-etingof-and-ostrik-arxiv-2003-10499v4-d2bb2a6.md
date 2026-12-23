# Benson, Etingof and Ostrik, arXiv 2003.10499v4

Dave Benson, Pavel Etingof, Victor Ostrik

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

4 documented

## AIR-f208-cover

**Documented** · wrong index at height two

Example 4.47 p.44, TeX lines 2735–2743

*Version*  
Benson, Etingof and Ostrik, arXiv 2003.10499v4

**Reading or claim**

~~~~text
The projective cover of \(T_1^{[n-1]}\otimes T_{a-p}\) has index \(2p^{n-1}-2-a\) for \(p\le a\le 2p-2\).
~~~~

**Correction or proposal**

~~~~text
At \(n=2\) Theorem 4.42 gives \(4p-2-a\) because the first digit is unchanged. For \(n>2\) the first digit is zero and the printed index holds. The proof of f208:lower recovers the full filtration via (3.2)–(3.3) and Proposition 4.49.
~~~~

**Evidence**

~~~~text
When \(n=2\) this gives an index below \(p-1\), hence a nonprojective by Theorem 4.5(ii). For \(p=3,a=4\) the formula yields the unit instead of \(T_6\).
~~~~

**Attribution**  
Check recorded: Reviewer 312 compared TeX and PDF, recalculated the indices, checked both endpoints and established the filtration independently. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f208:cover

## AIR-f208-small

**Documented** · failed strict inequality and undefined index

Lemma 4.73(i) proof p.52, TeX lines 3225–3231

*Version*  
Benson, Etingof and Ostrik, arXiv 2003.10499v4

**Reading or claim**

~~~~text
The ratio \([i+1]_q/[2]_q\) cannot be an object dimension, using an expression in an unspecified \(m\).
~~~~

**Correction or proposal**

~~~~text
Put \(m=i-1\). At \(i=1\) use the dimension of the kernel of \(R(T_2)\to Y\). Its conjugate of larger modulus contradicts the spectral bound. For \(n=1\) restrict to surviving indices through \(p-2\). The odd-characteristic incompressibility proof goes through.
~~~~

**Evidence**

~~~~text
At \(i=1\) the ratio is one, realized by the unit, and every conjugate has the same modulus.
~~~~

**Attribution**  
Check recorded: Reviewer 031 checked TeX and PDF, algebraic conjugation and first-level endpoint. No human review recorded. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f208:small

## AIR-f208-lower

**Documented** · false lower bound at height two

Lemma 4.73(ii) proof p.52, TeX lines 3241–3242

*Version*  
Benson, Etingof and Ostrik, arXiv 2003.10499v4

**Reading or claim**

~~~~text
For \(p=3\) the dimension of \(T_1\otimes T_1^{[n-1]}\) minus that of \(T_{p-1}\) lies strictly between zero and one.
~~~~

**Correction or proposal**

~~~~text
A negative difference excludes the same monomorphism. It is positive and less than one for \(n\ge3\). The proof of incompressibility retains the conclusion.
~~~~

**Evidence**

~~~~text
At \(p=3,n=2\) it is \(2\cos(4\pi/9)-1<0\).
~~~~

**Attribution**  
Check recorded: Reviewer 031 verified via the double-angle formula and both sides of the height transition. No human review recorded. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f208:lower

## AIR-f208-range

**Documented** · omitted index

Proposition 4.74 proof p.53 at division of the projective index

*Version*  
Benson, Etingof and Ostrik, arXiv 2003.10499v4

**Reading or claim**

~~~~text
The expansion \(r=a+pb\) is accompanied by \(p-1\le 2p-2\).
~~~~

**Correction or proposal**

~~~~text
Divide \(r-(p-1)\) by \(p\) and add \(p-1\) to its remainder. This gives the required range and preserves the proposition.
~~~~

**Evidence**

~~~~text
This inequality imposes no condition on \(a\), whereas equation (4.7) on p.41 requires \(p-1\le a\le2p-2\).
~~~~

**Attribution**  
Check recorded: Reviewer 031 checked the quotient and remainder at both endpoints. No human review recorded. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f208:range
