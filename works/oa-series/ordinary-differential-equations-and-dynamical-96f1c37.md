# Ordinary Differential Equations and Dynamical Systems

Gerald Teschl

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## OA7-C7-2299-01

**Documented** · local coefficient exponent label

Lemma3.30, final coefficient display in the direct-sum proof, p.105; definitions of the stabilized indices on p.104.

*Version*  
Teschl, G. (2012). Ordinary Differential Equations and Dynamical Systems. Graduate Studies in Mathematics140, American Mathematical Society. Exact held author preliminary version with AMS permission. · 2012 · Graduate Studies in Mathematics140, American Mathematical Society · ISBN978-0-8218-8328-0; DOI10.1090/gsm/140

**Reading or claim**

~~~~text
The proof defines \(p(z)=\prod_j(z-\alpha_j)^{e_j}\) and \(p_k(z)=p(z)/(z-\alpha_k)^{e_k-l}\), but its final coefficient on the eigenvector \(y_k\) is printed with \(\prod_{j\ne k}(\alpha_k-\alpha_j)^{d_j}\). The freely chosen exponents are \(e_j\); the previously defined \(d_j\) are the stabilized kernel indices.
~~~~

**Correction or proposal**

~~~~text
Replace \(d_j\) by \(e_j\) in that final product. Indeed \(p_k(A)x_k=\prod_{j\ne k}(A-\alpha_jI)^{e_j}(A-\alpha_kI)^l x_k=\prod_{j\ne k}(\alpha_k-\alpha_j)^{e_j}y_k\), because \(y_k=(A-\alpha_kI)^l x_k\) lies in \(\ker(A-\alpha_kI)\). Every factor is nonzero for distinct roots, so the intended directness contradiction is unchanged.
~~~~

**Evidence**

~~~~text
Evaluate the isolated coefficient identity with \(A=\operatorname{diag}(2,0)\), \(\alpha_1=2\), \(\alpha_2=0\), \(e_1=1\), \(e_2=2\), \(d_1=d_2=1\), \(k=1\), \(l=0\) and \(x_1=y_1=(1,0)\). Then \(p(z)=(z-2)z^2\), \(p_1(z)=z^2\), and \(p_1(A)x_1=4y_1\), whereas the printed coefficient gives \(2y_1\). This checks the local evaluation formula; it is not alleged to satisfy the impossible nontrivial zero-sum assumption used for the proof by contradiction.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2299-01
