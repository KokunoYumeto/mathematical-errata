# Tensor products of valued fields

Ita\\"i Ben Yaacov

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

4 documented

## RES-BY1

**Documented** · missing hypothesis

Definition 1, p.~1, and Lemma 8(i),(ii), p.~2, including the first proof sentence.

*Version*  
arXiv:1302.1381v3, 12 October 2014

**Reading or claim**

~~~~text
For seminormed \(U\), given \(\bar x\in U^m,\ \bar\gamma\in\Gamma_U^m\) satisfying \(\|x_i\|\le\gamma_i\|x\|\) on \(x_i+\langle x_{<i}\rangle_k\), the product \(\prod_i\gamma_i\) times \(\|\sum a_ix_i\|\) is claimed to dominate \(\max_i|a_i|\|x_i\|\). In the standard case the tensor version uses \(\|\sum x_i\otimes y_i\|\) and \(\max_i\|x_i\|\|y_i\|\).
~~~~

**Correction or proposal**

~~~~text
Use the product over positive-seminorm entries, or require \(\gamma_i\ge1\) on zero-seminorm entries too. Deleting such entries preserves the sum seminorm, tensor seminorm and maximum, and only restricts each earlier span. The remaining proof applies. Theorem 9 uses factors at least one.
~~~~

**Evidence**

~~~~text
Take \(U=V=k=\mathbf Q_2\), \(x=(0,1)\), \(\gamma=(1/2,1)\). Both factors are allowed in the value group. The initial zero satisfies the condition for every factor and the second affine span is \(\{1\}\). Take \(a=y=(0,1)\). The scalar sum and tensor \(1\otimes1\) both have norm one by direct multiplication. Both estimates therefore require \(1/2\ge1\).
~~~~

**Scope**  
Used in the resolution argument · PFF-FINITE-ORTHONORMAL-AMALGAMATION

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode), Google Gemini 4 Neon at extra high effort.

[Source](../../SOURCES.md#src-e4b6e1a477a148) · BY1

## RES-BY3

**Documented** · gap in a proof

Theorem 9, p.~3, exact presentation step preceding (2), for an algebraically closed nontrivially valued \\(k\\).

*Version*  
arXiv:1302.1381v3, 12 October 2014

**Reading or claim**

~~~~text
Every \(z\in K\otimes_k L\) is claimed to admit a presentation \(\sum x_i\otimes y_i\) with \(|x_i|\le\gamma|x_i+v|\) for every \(v\) in the span over \(k\) of its predecessors.
~~~~

**Correction or proposal**

~~~~text
For \(\epsilon>0\) work backwards through a presentation of length \(m\). Move the component in the earlier span into the earlier second factors. At positive distance \(d_i\) from that span retain a residual of norm at most \(\gamma d_i\). At distance zero discard a residual of tensor cost below \(\epsilon\). Earlier retained first factors stay in the original earlier span. Thus \(z^{\prime}\) of length at most \(m\) satisfies the condition and \(\|z-z^{\prime}\|<\epsilon\). For \(s(z)=\operatorname{st}|\iota(z)|\le\|z\|\), Lemmas 4 and 8 give \(\|z\|\le\gamma^m\max(s(z),\epsilon)\). First let \(\epsilon\) tend to zero, then \(\gamma\) to one. Theorem 9 stands.
~~~~

**Evidence**

~~~~text
Take \(k=\overline{\mathbf F_p(t)}\) with an extended \(t\)-adic absolute value and \(K=L=\widehat k\). Choose \(x\in K\setminus k\), possible since \(k\) is countable and the distinct binary series in \(t\) are uncountable. Then \(z=x\otimes1-1\otimes x\ne0\), by applying a \(k\)-linear functional sending \(x\) to one and \(1\) to zero on the first factor. Subtracting any \(c\in k\) from both occurrences of \(x\) gives seminorm at most \(|x-c|\), hence zero. A nonzero simple tensor has positive seminorm by Lemma 7(iii). In any exact presentation after discarding zero terms, the first nonzero factor spans a dense \(k\)-line in \(K\), contradicting the proposed inequality at the next factor.
~~~~

**Scope**  
Used in the resolution argument · PFF-FINITE-ORTHONORMAL-AMALGAMATION

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · BY3

## RES-BY4

**Documented** · misprint

Theorem 9, p.~3, final paragraph treating the trivial valuation, first line.

*Version*  
arXiv:1302.1381v3, 12 October 2014

**Reading or claim**

~~~~text
The second decomposition is printed \(z^{\prime}=z^{\prime}_0+z^{\prime}_0\).
~~~~

**Correction or proposal**

~~~~text
Read \(z^{\prime}=z^{\prime}_0+z^{\prime}_1\). Then the leading product and three lower products in the next lines are precisely the expansion of \(zz^{\prime}\). The trivial-valuation argument stands.
~~~~

**Evidence**

~~~~text
The same sentence gives a pure term \(z^{\prime}_0\) and a lower term \(z^{\prime}_1\). In characteristic two the printed sum is always zero even for \(z^{\prime}=1\otimes1\).
~~~~

**Scope**  
Used in the resolution argument · PFF-FINITE-ORTHONORMAL-AMALGAMATION

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · BY4

## RES-BY2

**Documented** · gap in a proof

Theorem 9, p.~3, nontrivial valuation case, choice of \\(\\gamma\\) immediately before (2).

*Version*  
arXiv:1302.1381v3, 12 October 2014

**Reading or claim**

~~~~text
The proof calls for a rational \(1<\gamma\in\Gamma_k\), using the specified embedding in \(\mathbf R_{>0}\).
~~~~

**Correction or proposal**

~~~~text
Choose any \(a\in k\) with \(|a|>1\) and take \(\gamma=|a|^{1/n}\). This is a rational power of a field value, realized in \(k\), as needed in Lemma 4(i). These parameters decrease to one. With the bounded-length approximation below this proves the required estimate in Theorem 9.
~~~~

**Evidence**

~~~~text
Choose \(0<r<1\) outside the countable set of rational powers of positive rational numbers. Put \(|t|=r\) on \(\mathbf F_p(t)\) and extend the valuation to its algebraic closure \(k\). Every nonzero algebraic element satisfies a polynomial in which two terms tie for maximum absolute value, so a positive power of its norm lies in \(r^{\mathbf Z}\). All rational powers of \(r\) occur by algebraic closedness. Hence \(\Gamma_k=r^{\mathbf Q}\) contains no rational real number greater than one.
~~~~

**Scope**  
Used in the resolution argument · PFF-FINITE-ORTHONORMAL-AMALGAMATION

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-e4b6e1a477a148) · BY2
