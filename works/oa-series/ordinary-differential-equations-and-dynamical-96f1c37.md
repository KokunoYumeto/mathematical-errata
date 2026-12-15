# Ordinary Differential Equations and Dynamical Systems

Gerald Teschl

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented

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

## OA7-C7-2299-02

**Documented** · polynomial variable in place of operator evaluation

Lemma3.31 proof, first paragraph continued at the top of p.106.

*Version*  
Teschl, G. (2012). Ordinary Differential Equations and Dynamical Systems. Graduate Studies in Mathematics140, American Mathematical Society. Exact held author preliminary version with AMS permission. · 2012 · Graduate Studies in Mathematics140, American Mathematical Society · ISBN978-0-8218-8328-0; DOI10.1090/gsm/140

**Reading or claim**

~~~~text
After factoring \(\mu_A(z)=(z-\alpha)\widetilde\mu(z)\), the proof defines \(v=\widetilde\mu(z)u\ne0\), but immediately uses \((A-\alpha I)v=\mu_A(A)u=0\). The definition requires evaluation at \(A\), not at the free scalar variable \(z\).
~~~~

**Correction or proposal**

~~~~text
Write \(v=\widetilde\mu(A)u\ne0\). Minimality ensures that the lower-degree \(\widetilde\mu\) does not annihilate \(A\), so such a vector \(u\) exists. Then \((A-\alpha I)v=(A-\alpha I)\widetilde\mu(A)u=\mu_A(A)u=0\), which is the intended root-to-eigenvalue argument.
~~~~

**Evidence**

~~~~text
Take \(A=\operatorname{diag}(0,1)\), \(\mu_A(z)=z(z-1)\), \(\alpha=0\), \(\widetilde\mu(z)=z-1\), \(u=(1,1)\), and \(z=2\). The printed scalar evaluation gives \(v=(1,1)\), so \((A-\alpha I)v=(0,1)\ne0=\mu_A(A)u\). Correct operator evaluation instead gives \(\widetilde\mu(A)u=(-1,0)\ne0\), an actual eigenvector.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2299-02

## OA7-C7-2299-03

**Documented** · repeated inequality direction in the minimality conclusion

Lemma3.31 proof, second paragraph at the top of p.106, ending immediately before the proof square.

*Version*  
Teschl, G. (2012). Ordinary Differential Equations and Dynamical Systems. Graduate Studies in Mathematics140, American Mathematical Society. Exact held author preliminary version with AMS permission. · 2012 · Graduate Studies in Mathematics140, American Mathematical Society · ISBN978-0-8218-8328-0; DOI10.1090/gsm/140

**Reading or claim**

~~~~text
The proof obtains \(e_j\ge d_j\), then says that the converse direction gives \(d_j\le e_j\). These are the same inequality, so the printed conclusion has not yet supplied the reverse bound needed for the asserted exponents \(e_j=d_j\).
~~~~

**Correction or proposal**

~~~~text
The converse decomposition argument shows that \(q(z)=\prod_j(z-\alpha_j)^{d_j}\) annihilates every generalized eigenspace and therefore all of \(\mathbb C^n\). Minimality of \(\mu_A(z)=\prod_j(z-\alpha_j)^{e_j}\) gives \(\sum_j e_j\le\sum_j d_j\). Together with \(e_j\ge d_j\) for each \(j\), this forces \(e_j=d_j\) for each \(j\); in particular the missing reverse inequality is \(e_j\le d_j\). This uses minimality, not merely a relabelling of the already proved inequality.
~~~~

**Evidence**

~~~~text
As inequalities alone, the two printed relations both hold for \(e_j=2\) and \(d_j=1\), and hence cannot imply equality. This is a witness to the local logical omission, not a purported matrix satisfying all minimality hypotheses with unequal exponents. The actual preceding p.104 definition makes \(d_j\) the stabilized kernel index.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2299-03
