# Open Logic Project · Propositional logic

Open Logic Project contributors

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

6 reported

## OLP-3f21b36860b

**Reported** · mathematics

content/propositional-logic/syntax-and-semantics/formation-sequences.tex · line 126

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Suppose $!A$ has a formation sequence $\tuple{!A_0,\dotsc,!A_n}$. We prove that $!A \in \Frm[L_0]$ by strong induction on~$n$. Our induction hypothesis is that every string of symbols with a formation sequence of length $m < n$ is in~$\Frm[L_0]$. By the definition of a formation sequence, either $!A_n$ is atomic or there must exist $j,k < n$ such that one of the following is the case: \begin{enumerate} \tagitem{prvNot}{$!A_n \ident \lnot !A_j$.}{}% \tagitem{prvAnd}{$!A_n \ident (!A_j \land !A_k)$.}{}% \tagitem{prvOr}{$!A_n \ident (!A_j \lor !A_k)$.}{}% \tagitem{prvIf}{$!A_n \ident (!A_j \lif !A_k)$.}{}% \tagitem{prvIff}{$!A_n \ident (!A_j \liff !A_k)$.}{}% \end{enumerate} Now we reason by cases. If $!A_n$ is atomic then $!A_n \in \Frm[L_0]$. Suppose instead that $!A \equiv (!A_j \land !A_k)$. By \olref[pl][syn][fseq]{lem:fseq-init}, $\tuple{!A_0,\dotsc,!A_j}$ and $\tuple{!A_0,\dotsc,!A_k}$ are formation sequences for $!A_j$ and~$!A_k$ respectively. Since these are proper initial subsequences of the formation sequence for~$!A$, they both have length less than~$n$.
~~~~

**Correction or proposal**

~~~~text
Replace 'of length $m < n$' / 'length less than $n$' with 'of length $\le n$' (or 'with last index $m < n$' / 'last index less than $n$').
~~~~

**Evidence**

~~~~text
Unmarked Bengali correction changed 'length $m < n$' and 'length less than $n$' to 'last index $m < n$' and 'last index less than $n$' because 0-indexed $\tuple{!A_0,\dotsc,!A_n}$ has length $n+1$, not $n$. (For $n=1$ and $\tuple{\Obj p_0, \lnot \Obj p_0}$ (length 2), the proper initial subsequence for $j=0 < 1$ is $\tuple{\Obj p_0}$, which has length $1 = n$, NOT length $< n$; thus the stated IH fails to apply to $j = n-1$.)
~~~~

**Scope**  
Review-time pull request reference yes (#473 L129)

**Attribution**  
bn, es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1056 · unmarked-formation-sequences.tex-1, ES-FORM-15-09, F8-MR-EN-002, TR-CARRIED-unmarked-formation-sequences.tex-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/propositional-logic/syntax-and-semantics/formation-sequences.tex#L126)

## OLP-a0039293d9e

**Reported** · notation

content/propositional-logic/syntax-and-semantics/formation-sequences.tex · line 141

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Suppose instead that $!A \equiv (!A_j \land !A_k)$.
~~~~

**Correction or proposal**

~~~~text
Replace $!A \equiv (!A_j \land !A_k)$ with $!A \ident (!A_j \land !A_k)$.
~~~~

**Evidence**

~~~~text
Uses raw \equiv instead of the syntactic-identity macro \ident. (Every other syntactic identity in formation-sequences.tex uses \ident.)
~~~~

**Scope**  
Review-time pull request reference other lines (#473)

**Attribution**  
es, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1057 · ES-FORM-15-10, F8-MR-EN-003, TR-CARRIED-ES-FORM-15-10 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/propositional-logic/syntax-and-semantics/formation-sequences.tex#L141)

## OLP-3045bd94047

**Reported** · mathematics

content/propositional-logic/syntax-and-semantics/formulas.tex · line 37

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\iftag{defNot,defOr,defAnd,defIf,defIff,defTrue,defFalse,defEx,defAll}{%
~~~~

**Correction or proposal**

~~~~text
Remove defEx,defAll from line 37 \iftag guard.
~~~~

**Evidence**

~~~~text
Introductory propositional connective guard still includes unused quantifier tags defEx,defAll (whereas the tagblock guards below removed them in a699128f).
~~~~

**Scope**  
Review-time pull request reference yes (#473 L37)

**Attribution**  
tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1058 · GEMINI-TR-EF-019 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/propositional-logic/syntax-and-semantics/formulas.tex#L37)

## OLP-1dd8c7065f1

**Reported** · wording

content/propositional-logic/syntax-and-semantics/introduction.tex · line 16

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
that is true or false. Whenever the ``truth value'' of the !!{propositional variable} in !!a{formula} is determined, so is the truth value of any !!{formula}s formed from them using propositional connectives.  We say that propositional logic is \emph{truth
~~~~

**Correction or proposal**

~~~~text
Use the plural all-variable wording proposed in PR #473 in the English source; the translation retains accepted master until acceptance.
~~~~

**Evidence**

~~~~text
The introductory singular truth-value claim does not name all variables on which a compound formula depends.
~~~~

**Scope**  
Review-time pull request reference yes (#473 L17)

**Attribution**  
ta, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1059 · F8-MR-EN-001 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/propositional-logic/syntax-and-semantics/introduction.tex#L16)

## OLP-9aedd2ff34e

**Reported** · mathematics

content/propositional-logic/syntax-and-semantics/soundness.tex · line 20

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
By induction on theorems. If $!A$ is an axiom then $\Entails !A$ and hence a fortiori $\Gamma \Entails!A$. Similarly if $!A \in \Gamma$, $\Gamma \Entails!A$.
~~~~

**Correction or proposal**

~~~~text
Say 'By induction on derivations (or proofs) from $\Gamma$' instead of 'By induction on theorems'.
~~~~

**Evidence**

~~~~text
Says 'By induction on theorems' when proving soundness for derivability from an arbitrary premise set $\Gamma$ ($\Gamma \Proves !A \Rightarrow \Gamma \Entails !A$). (The theorem proves $\Gamma \Proves !A \Rightarrow \Gamma \Entails !A$ and the next sentence explicitly handles premises $!A \in \Gamma$, which are not theorems ($\Proves !A$); induction must be on proofs/derivations from $\Gamma$.)
~~~~

**Scope**  
Review-time pull request reference yes (#473 L20)

**Attribution**  
bn, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1060 · BN-SRC-676, F8-MR-EN-104, TR-CARRIED-BN-SRC-676 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/propositional-logic/syntax-and-semantics/soundness.tex#L20)

## OLP-6e41ae7bb24

**Reported** · notation

content/propositional-logic/syntax-and-semantics/soundness.tex · line 24

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The third item in \olref[sem]{prop:semanticalfacts} gives the desired result.
~~~~

**Correction or proposal**

~~~~text
Change to 'The second item in \olref[pl][syn][sem]{prop:semanticalfacts}'.
~~~~

**Evidence**

~~~~text
Cites the third item of prop:semanticalfacts instead of the second, and uses \olref[sem]{...} which lacks the part/chapter scope [pl][syn][sem]. (In semantic-notions.tex (\olfileid{pl}{syn}{sem}), item 2 of prop:semanticalfacts is semantic modus ponens (if \Gamma \Entails !A and \Gamma \Entails !A \lif !B then \Gamma \Entails !B), while item 3 is finite satisfiability; since soundness.tex has \olfileid{pl}{prp}{snd}, \olref[sem]{...} resolves to nonexistent chapter prp.)
~~~~

**Scope**  
Review-time pull request reference yes (#473 L24)

**Attribution**  
bn, ta, tr, FINISH\_8\_cp26, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1061 · BN-SRC-677, F8-MR-EN-105, TR-CARRIED-BN-SRC-677, GEMINI-TR-EF-004 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/propositional-logic/syntax-and-semantics/soundness.tex#L24)
