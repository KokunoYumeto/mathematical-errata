# J. S. Milne; MilneCM2020; C5AMilneANT2020 for unit rank

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## T3B-E10-C6-A-MILNE-CM-UNIT-RANK

**Documented** · misprint

Lemma9.6 proof,pp76–77

*Version*  
Complex Multiplication v0.10,14July2020;108pages;SHA2560ac337a885d72f6938f15724b897f568fe350d0d754d0b52370b8f3a01d2e2b5.

**Reading or claim**

~~~~text
For a CM-field
\(E\), the proof identifies the Artin kernel modulo
\(E^\times\) with \(\overline U/U\), where \(U\) is a
subgroup of finite index in \(\mathcal O_E^\times\)
and the closure is taken in
\(\mathbb A_{f,E}^{\times}\).
It chooses \(U\) torsion-free and contained in the
maximal real subfield, and prints
\[
 \overline U/U
       \simeq(\widehat{\mathbb Z}/\mathbb Z)^{[E:\mathbb Q]/2}.
\]
The displayed exponent omits the subtraction of one
in the unit rank.
~~~~

**Correction or proposal**

~~~~text
Replace the exponent by
\([E:\mathbb Q]/2-1\):
\[
 \overline U/U
       \simeq
       (\widehat{\mathbb Z}/\mathbb Z)^{[E:\mathbb Q]/2-1}.
\]
Retain the source's imported congruence-topology premise:
the topology induced on \(U\) by the finite ideles is
its full profinite topology. The CM proof credits
this premise to Chevalley and points to
Serre~1964, Section~3.5. That external theorem is used
here through the source's stated interface; its
original proof is not newly read or independently
claimed. With this premise, the corrected argument
below preserves all conclusions of Lemma~9.6.

\begin{proof}[Proof of the retained conclusions]
\label{proof:milne-cm-unit-closure-divisibility}
Set \(r=d-1\). The chosen torsion-free subgroup has
\(U\simeq\mathbb Z^r\). Its closure is contained in the
compact product of local unit groups. By the
congruence-topology premise just specified, that
closure is its profinite completion. Hence
\[
 \overline U\simeq\widehat U\simeq\widehat{\mathbb Z}^{\,r},
 \qquad
 \overline U/U\simeq
          (\widehat{\mathbb Z}/\mathbb Z)^r.
\]
Here the completion identification carries \(U\) to
the diagonal \(\mathbb Z^r\), so it also gives the
displayed quotient identification.

Multiplication by every positive integer \(n\) on
\(\widehat{\mathbb Z}/\mathbb Z\) is bijective.
For surjectivity, given \(x\in\widehat{\mathbb Z}\),
choose \(m\in\mathbb Z\) with the same residue modulo
\(n\). Then \(x-m\in n\widehat{\mathbb Z}\), and an
element \(y\in\widehat{\mathbb Z}\) satisfying
\(ny=x-m\) gives \(n(y+\mathbb Z)=x+\mathbb Z\).
For injectivity, if \(nx=m\in\mathbb Z\), then
\[
 m\in n\widehat{\mathbb Z}\cap\mathbb Z=n\mathbb Z.
\]
Writing \(m=nk\), with \(k\in\mathbb Z\), gives
\(n(x-k)=0\). The group
\(\widehat{\mathbb Z}=\prod_\ell\mathbb Z_\ell\)
is torsion-free, so \(x=k\), and its class is zero.
Thus the quotient, and every finite power of it,
is uniquely divisible. This includes \(r=0\), when
the quotient is trivial.

Complex conjugation fixes \(U\) pointwise because
\(U\) is contained in the maximal real subfield.
Its action on the finite ideles is continuous, so
it fixes \(\overline U\) pointwise and hence fixes
\(\overline U/U\). Through the kernel identification
in the source's proof, these are exactly the
unique-divisibility and conjugation conclusions of
Lemma~9.6.
\end{proof}
~~~~

**Evidence**

~~~~text
Write
\(d=[E:\mathbb Q]/2\). The field \(E\) has no real
embeddings and \(d\) pairs of complex embeddings.
Dirichlet's unit theorem therefore gives
\[
 \operatorname{rank}_{\mathbb Z}\mathcal O_E^\times=d-1.
\]
Passing to a torsion-free subgroup of finite index
preserves this rank. The exact primary unit-rank
statement is \citet[Theorem 5.1, p.~85]{C5AMilneANT2020},
version~3.08, 19 July 2020; its CM-field example on
p.~90 also gives rank \(d-1\) for both the CM field
and its maximal real subfield. The discrepancy has
an immediate degree-two witness.

\begin{counterexample}[The trivial real-unit subgroup of \(\mathbb Q(i)\)]
\label{ce:milne-cm-unit-closure-rank}
Let \(E=\mathbb Q(i)\), let its maximal real subfield
be \(\mathbb Q\), and take \(U=\{1\}\).
This is a torsion-free subgroup of finite index in
\(\mathcal O_E^\times\), contained in the real subfield.
Its closure quotient is trivial, whereas the formula
printed in the proof of Lemma~9.6 gives
\(\widehat{\mathbb Z}/\mathbb Z\), a nontrivial group.
\end{counterexample}
\sourcecredit{The disputed exponent and the subgroup
hypotheses are those of
\citet[Lemma 9.6, pp.~76--77]{MilneCM2020}.
The unit-rank input is
\citet[Theorem 5.1, p.~85]{C5AMilneANT2020}.
This example concerns the auxiliary formula in the
proof, not the lemma's conclusion.}

\begin{proof}
\label{proof:milne-cm-unit-closure-rank}
The field \(E\) is an imaginary quadratic extension of
\(\mathbb Q\), hence a CM-field with \(d=1\).
Dirichlet's theorem says that
\(\mathcal O_E^\times\) is finitely generated of rank
zero, so it is finite. Thus \(U=\{1\}\) has finite
index, is torsion-free, and lies in the maximal real
subfield. A singleton is closed in the Hausdorff
finite-idele group, so
\[
 \overline U/U=\{1\}.
\]
To see explicitly that the printed replacement is
nontrivial, use
\(\widehat{\mathbb Z}=\prod_\ell\mathbb Z_\ell\).
Let \(x\) have \(3\)-adic coordinate \(1\) and all
other coordinates \(0\). If it were the diagonal
image of an integer \(m\), its \(2\)-adic coordinate
would force \(m=0\), contradicting its \(3\)-adic
coordinate. Therefore
\[
 x+\mathbb Z\neq0
       \quad\text{in }\widehat{\mathbb Z}/\mathbb Z.
\]
The two groups in the printed isomorphism are
consequently different.
\end{proof}
~~~~

**Scope**  
Recorded in checkpoint 10 of the run; not in its later checkpoint (records), and the records do not say why

**Attribution**  
No new ANT image view or complete Dirichlet-theorem proof reading is claimed. This GPT-6 Astra (OpenAI), ChatGPT Pro mode source-aware check has no separately recorded effort setting and does not claim independent discovery or an independent proof of the imported congruence-topology theorem. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d82047445c3827) · C6-A-MILNE-CM-UNIT-RANK
