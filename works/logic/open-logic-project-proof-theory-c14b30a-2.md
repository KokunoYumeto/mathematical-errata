# Open Logic Project · Proof theory

Open Logic Project contributors

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

101 reported

## OLP-3626017f363

**Reported** · notation

content/proof-theory/normalization/translations.tex · line 267

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The induction hypothesis applies to $\delta_1$ and $\delta_2'$, since the number of inferences in $\delta$ is the sum of the numbers of inferences in $\delta_1$ and~$\delta_2$, plus~$1$ to account for the \Elim{\lif} inference at the start of the main branch. (If that inference is also the last inference~$R$ in $\delta$ then $\delta_1$ contains $0$ inferences.)
~~~~

**Correction or proposal**

~~~~text
Replace `$\delta_2$` with `$\delta_2'$` on line 273 and `$\delta_1$` with `$\delta_2'$` on line 275.
~~~~

**Evidence**

~~~~text
Spanish changed `$\delta_2$` to `$\delta_2'$` on line 273 and `$\delta_1$` to `$\delta_2'$` on line 275. (If the initial `\Elim{\lif}` is also the last inference `$R$`, the proof below it (`$\delta_2'$`) has 0 inferences, whereas `$\delta_1$` (deriving `$!D$`) can have arbitrarily many.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L275)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 960 · ES-FORM-14-32, TR-CARRIED-ES-FORM-14-32 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/normalization/translations.tex#L267)

## OLP-91666efd2ce

**Reported** · notation

content/proof-theory/normalization/translations.tex · line 274

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
(If that inference is also the last inference~$R$ in $\delta$ then $\delta_1$ contains $0$ inferences.)
~~~~

**Correction or proposal**

~~~~text
Replace '$\delta_1$' on L275 with '$\delta_2$'.
~~~~

**Evidence**

~~~~text
States $\delta_1$ contains $0$ inferences when the initial \Elim{\lif} is the last inference $R$, confusing the minor-premise proof $\delta_1$ (which may be arbitrarily large) with the lower continuation $\delta_2$. (In the diagram on L237-245, $\delta_1$ sits *above* \Elim{\lif} proving $\Gamma_1 \fCenter !D$ and can have arbitrarily many inferences even if \Elim{\lif} is the final rule $R$; it is the lower fragment $\delta_2$ that has $0$ inferences.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L275)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 961 · BN-SRC-886, TR-CARRIED-BN-SRC-886 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/normalization/translations.tex#L274)

## OLP-0d56dee3cc9

**Reported** · notation

content/proof-theory/normalization/translations.tex · line 278

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
By induction hypothesis, there are \Log{G2i}-!!{proof}s $\pi_1$ of $\Gamma_1 \Sequent !D$ and $\pi_2$ of $!E, \Gamma_1' \Sequent !A$.
~~~~

**Correction or proposal**

~~~~text
Replace '$\Gamma_1 \Sequent !D$' with '$\Gamma_1' \Sequent !D$' and '$!E, \Gamma_1' \Sequent !A$' with '$!E, \Gamma_2' \Sequent !A$' on L279.
~~~~

**Evidence**

~~~~text
Writes unprimed $\Gamma_1$ for $\pi_1$ and wrong subscript $\Gamma_1'$ for $\pi_2$ instead of $\Gamma_1' \Sequent !D$ and $!E, \Gamma_2' \Sequent !A$. (The immediately following display tree (L284, L287) uses $\Gamma_1' \fCenter !D$ for $\pi_1$ and $!E, \Gamma_2' \fCenter !A$ for $\pi_2$, matching label removal on $\delta_1$ and $\delta_2'$.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L279)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 962 · BN-SRC-589, ES-FORM-14-33, TR-CARRIED-BN-SRC-589 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/normalization/translations.tex#L278)

## OLP-27268466c8b

**Reported** · mathematics

content/proof-theory/normalization/translations.tex · line 307

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{cor} Every !!{formula} occuring in a normal \Log{N1i} or \Log{N2i}-!!{proof} is a sub-!!{formula} of the end-!!{formula} or end-sequent. \end{cor} \begin{proof} By \olref{prop:normal-N2i-to-G2i}, every normal \Log{N2i}-!!{proof} can be translated into a \Log{G2i}-!!{proof}. An inspection of the proof shows that every !!{formula} occurring in the \Log{N2i}-!!{proof} also occurs in the \Log{G2i}-!!{proof}. \Log{G2i}, lacking the \Cut{} rule, has the sub-!!{formula} property. \end{proof}
~~~~

**Correction or proposal**

~~~~text
Exempt $\lfalse$ from the subformula/preservation claim and clarify that quantified subformulas are understood up to closed substitution instances.
~~~~

**Evidence**

~~~~text
Two errors in the Corollary and its proof: (1) $\lfalse$ translates to the empty succedent in \Log{G2i}, so $\lfalse$ can occur in a normal \Log{N2i}-proof without occurring in the translated \Log{G2i}-proof or being a subformula of the end-sequent; (2) quantifier inferences introduce closed substitution instances $!A(t)$, which are not literal subformulas under OpenLogic's syntactic subformula definition. (In the closed normal \Log{N2i}-proof of $\Sequent \lnot(P \land \lnot P)$, $\lfalse$ occurs as the conclusion of \Elim{\lnot} and premise of \Intro{\lnot}, yet $\lfalse$ does not occur in the translated \Log{G2i}-proof (where $\lfalse$ becomes empty succedent) and is not a subformula of $\lnot(P \land \lnot P)$.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L315)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 963 · BN-SRC-883, ES-FORM-14-34, TR-CARRIED-BN-SRC-883 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/normalization/translations.tex#L307)

## OLP-2207e253dbf

**Reported** · mathematics

content/proof-theory/normalization/translations.tex · line 315

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Every !!{formula} occuring in a normal \Log{N1i} or \Log{N2i}-!!{proof} is a sub-!!{formula} of the end-!!{formula} or end-sequent.
~~~~

**Correction or proposal**

~~~~text
Add 'or of an open assumption' for \Log{N1i}-proofs (and fix the spelling 'occuring' -> 'occurring').
~~~~

**Evidence**

~~~~text
For \Log{N1i}, stating 'sub-formula of the end-formula' omits the open assumptions of the proof (whose formulas occur in the proof without being subformulas of the end-formula). (The normal \Log{N1i} proof of $Q$ from open assumptions $P$ and $P \lif Q$ by a single \Elim{\lif} contains $P$ and $P \lif Q$, neither of which is a subformula of the end-formula $Q$.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L315)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 964 · BN-SRC-590, TR-CARRIED-BN-SRC-590 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/normalization/translations.tex#L315)

## OLP-b345b0f25ca

**Reported** · mathematics

content/proof-theory/normalization/translations.tex · line 36

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
By inspection of the proof of \olref[nat][tgi]{prop:G2i-to-N2i}: we add !!{introduction} rules to the end of !!{proof}s, and !!{elimination} rules only at the top of !!{proof}s, so never introduce an !!{introduction} rule above !!a{elimination} rule. \end{proof}
~~~~

**Correction or proposal**

~~~~text
Clarify that elimination rules for `\lor` and `\lexists` can be added at the bottom without their conclusions becoming major premises of further eliminations.
~~~~

**Evidence**

~~~~text
Spanish rewrote the proof of the first corollary because `\Elim{\lor}` and `\Elim{\lexists}` are not placed only at the top of proofs in `prop:G2i-to-N2i`. (In `prop:G2i-to-N2i`, `\LeftR{\lor}` and `\LeftR{\lexists}` translate to `\Elim{\lor}` and `\Elim{\lexists}` at the bottom of proofs, not only at the top.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L37)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 947 · ES-FORM-14-23, TR-CARRIED-ES-FORM-14-23 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/normalization/translations.tex#L36)

## OLP-c57006e0f4d

**Reported** · notation

content/proof-theory/normalization/translations.tex · line 44

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\Log{N2i}-!!{proof}~$\delta$. If a \Log{G2i} !!{proof} ends in~\Cut{} with immediate sub-!!{proof}s $\pi_1$ and $\pi_2$ of $\Gamma_1 \Sequent !A$ and $!A, \Gamma_2 \Sequent \Delta_2$, respectively, we
~~~~

**Correction or proposal**

~~~~text
Replace `a \Log{G2i} !!{proof} ends in~\Cut{}` with `a $\Log{G2i}+\Cut$ !!{proof} ends in~\Cut{}`.
~~~~

**Evidence**

~~~~text
Spanish changed `\Log{G2i}` to `$\Log{G2i}+\Cut$` when referring to a proof ending in `\Cut`. (`\Log{G2i}` itself is cut-free; proofs ending in `\Cut` belong to `\Log{G2i}+\Cut`.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L44)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 948 · ES-FORM-14-24, TR-CARRIED-ES-FORM-14-24 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/normalization/translations.tex#L44)

## OLP-234f7247f77

**Reported** · wording

content/proof-theory/normalization/translations.tex · line 58

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If the \Log{N2i}-!!{proof} we start from, this can, however, be avoided.
~~~~

**Correction or proposal**

~~~~text
Change L58 to 'If the \Log{N2i}-!!{proof} we start from is normal, this can, however, be avoided.'
~~~~

**Evidence**

~~~~text
Truncated conditional clause omits the predicate 'is normal'. (L58 'If the \Log{N2i}-proof we start from, this can...' is an incomplete sentence missing 'is normal', the exact hypothesis of Proposition prop:normal-N2i-to-G2i.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L58)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 949 · BN-SRC-586, TR-CARRIED-BN-SRC-586 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/normalization/translations.tex#L58)

## OLP-bc26a5675cd

**Reported** · mathematics

content/proof-theory/normalization/translations.tex · line 60

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Let's call a list $S_1$, \dots,~$S_n$ of occurrences of sequents in a \Log{N2i}-!!{proof}~$\delta$ a \emph{branch} if $S_1$ is an axiom, and whenever $S_i$ is a major premise of an inference, $S_{i+1}$ is its conclusion. In other words, a branch traces sequents downwards
~~~~

**Correction or proposal**

~~~~text
Require that for every `$i < n$`, `$S_i$` is a major premise with conclusion `$S_{i+1}$`, and `$S_n$` is either the end-sequent or a minor premise of an elimination rule.
~~~~

**Evidence**

~~~~text
Spanish added that for each `$i < n$`, `$S_i$` is a major premise of an inference with conclusion `$S_{i+1}$`, and `$S_n$` is the end-sequent or a minor premise. (The conditional wording `whenever $S_i$ is a major premise` does not constrain `$S_{i+1}$` if `$S_i$` is not a major premise and does not stop a branch at a minor premise or end-sequent.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L59)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 950 · ES-FORM-14-25, TR-CARRIED-ES-FORM-14-25 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/normalization/translations.tex#L60)

## OLP-c66adb4149b

**Reported** · mathematics

content/proof-theory/normalization/translations.tex · line 71

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If $\delta$ is a normal $\Log{N2c}$ or $\Log{N2i}$-!!{proof} of~$\Gamma \Sequent !A$ then there is a (cut-free) $\Log{G2c}$-!!{proof} ($\Log{G2i}$-!!{proof})~$\pi$ of $\Gamma' \Sequent \Delta$,
~~~~

**Correction or proposal**

~~~~text
Either restrict Proposition prop:normal-N2i-to-G2i to \Log{N2i} (matching the section title and L160/199/278) or supply the classical \Log{N2c}/\FalseCl argument in the proof.
~~~~

**Evidence**

~~~~text
Unmarked Bengali paragraph handled \Log{N2c} via cut elimination because Proposition prop:normal-N2i-to-G2i states the theorem for both \Log{N2c} and \Log{N2i}, yet its proof (L81-312) completely omits \FalseCl and only constructs \Log{G2i}-proofs. (In the proof of prop:normal-N2i-to-G2i, Case 1 covers only introduction rules and \FalseInt (L89), Case 2 covers elimination rules, and \FalseCl is never handled anywhere; furthermore the prop:N2-to-G2 translation of \FalseCl uses \Cut.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L71)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 951 · unmarked-translations.tex-1, ES-FORM-14-26, TR-CARRIED-unmarked-translations.tex-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/normalization/translations.tex#L71)

## OLP-8f983267b87

**Reported** · mathematics

content/proof-theory/proof-search/completeness.tex · line 106

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
First note that when $!A^i$ occurs in $\Pi_n \Sequent \Lambda_n$ then $!A^i$ also occurs in $\Pi_{n+1} \Sequent \Lambda_{n+1}$ unless $i$ is the smallest index in $\Pi_n \Sequent \Lambda_n$. Since the smallest index increases in topmost sequents added at each stage,
~~~~

**Correction or proposal**

~~~~text
Restrict 'smallest index' throughout L108-116 to 'smallest index of a non-atomic !!{formula}' (matching search-algorithm.tex L65).
~~~~

**Evidence**

~~~~text
Claims $i$ becomes 'the smallest index in $\Pi_n \Sequent \Lambda_n$' and that 'the smallest index increases ... at each stage', forgetting that atomic formulas retain their indices permanently and are never reduced. (Start from $P^1, (Q \land R)^2 \Sequent S^3$ (search-algorithm.tex L35-36). By search-algorithm.tex L65, atomic $P^1$ is never reduced, so the overall smallest index stays $1$ forever and never increases; $(Q \land R)^2$ is reduced because $2$ is the smallest index among *non-atomic* formulas.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L107)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 969 · BN-SRC-598, ES-FORM-14-37 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/proof-search/completeness.tex#L106)

## OLP-8d9e49f07c9

**Reported** · notation

content/proof-theory/proof-search/completeness.tex · line 112

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
$n$, $\Pi_n = \Pi_n', (!B \land !C)^i$. $\Pi_{n+1} \Sequent \Lambda_{n+1}$ is the corresponding premise of~\LeftR{\land}, i.e., $\Pi_{n+1} = \Pi_n', !B^k, !C^{k+1}$. Consequently, $!B, !C \in \Theta$. By inductive hypothesis, $\Sat{M}{!B}$ and $\Sat{M}{!C}$. By definition of $\Sat{M}{}$, we have $\Sat{M}{!B \land !C}$. \item $!A \in \Xi$ and $!A \ident !B \land !C$. Then for some $n$, $\Lambda_n = \Lambda_n', !B \land !C$. $\Pi_{n+1} \Sequent \Lambda_{n+1}$ is one of the two premises of~\RightR{\land} with conclusion $\Pi_n \Sequent \Lambda'_n, !B \land !C$, i.e., $\Lambda_{n+1} = \Lambda_n', !B^k$ or $\Lambda_{n+1} = \Lambda_n', !C^k$. Consequently, either $!B \in \Xi$ or $!C \in \Xi$. By
~~~~

**Correction or proposal**

~~~~text
Define `$k$` as the maximum index of `$\Pi_n \Sequent \Lambda_n$` and use `$!B^{k+1}, !C^{k+2}$`, `$!B^{k+1}$`, `$!C^{k+1}$`, and `$!B(c)^{k+1}$` to match `search-algorithm.tex`.
~~~~

**Evidence**

~~~~text
Spanish defined `$k$` as the maximum index of the reduced sequent and shifted the new indices from `$k, k+1$` to `$k+1, k+2$` (and `$k$` to `$k+1$` in items 2 and 4). (`$k$` is never introduced in `completeness.tex`, and `search-algorithm.tex` assigns indices `$k+1$` and `$k+2$` where `$k$` is the maximum index.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L111)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 970 · ES-FORM-14-38 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/proof-search/completeness.tex#L112)

## OLP-d3c6280ded6

**Reported** · mathematics

content/proof-theory/proof-search/completeness.tex · line 118

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item $!A \in \Theta$ and $!A \ident !B \land !C$. Then for some $n$, $\Pi_n = \Pi_n', (!B \land !C)^i$. $\Pi_{n+1} \Sequent \Lambda_{n+1}$ is the corresponding premise of~\LeftR{\land}, i.e., $\Pi_{n+1} = \Pi_n', !B^k, !C^{k+1}$.
~~~~

**Correction or proposal**

~~~~text
Define $k$ as the maximal index of $\Pi_n \Sequent \Lambda_n$ and replace $!B^k, !C^{k+1}$ with $!B^{k+1}, !C^{k+2}$ (L122), $!B^k$/$!C^k$ with $!B^{k+1}$/$!C^{k+1}$ (L130-131), and $!B(c)^k$ with $!B(c)^{k+1}$ (L141).
~~~~

**Evidence**

~~~~text
Uses off-by-one fresh indices $k, k+1$ (and $k$) instead of $k+1, k+2$ (and $k+1$) from search-algorithm.tex (where $k$ is the maximum existing index), and never defines $k$ in completeness.tex. (In search-algorithm.tex L67-68, $k$ is the *maximum existing index* of the sequent, and L79, L88-89, L102 assign fresh indices $k+1, k+2$ (for \LeftR{\land}) and $k+1$ (for \RightR{\land} and \LeftR{\lexists}); reusing $k$ collides with an existing formula index.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L117)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 971 · BN-SRC-599 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/proof-search/completeness.tex#L118)

## OLP-c937ec23b61

**Reported** · notation

content/proof-theory/proof-search/completeness.tex · line 125

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Then for some $n$, $\Lambda_n = \Lambda_n', !B \land !C$. $\Pi_{n+1} \Sequent \Lambda_{n+1}$ is one of the two premises of~\RightR{\land} with conclusion $\Pi_n \Sequent \Lambda'_n, !B \land !C$,
~~~~

**Correction or proposal**

~~~~text
Replace '$!B \land !C$' with '$(!B \land !C)^i$' on L127 and L129.
~~~~

**Evidence**

~~~~text
Omits the superscript index $i$ on $(!B \land !C)^i$ in both sequents of Case 2 (\RightR{\land}), unlike Cases 1, 4, and 5. (Cases 1 (L120), 4 (L139), and 5 (L147) all display the superscript index $^i$ on the reduced formula, as required by search-algorithm.tex L91.)
~~~~

**Scope**  
Review-time pull request reference other lines (#482)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 972 · BN-SRC-597 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/proof-search/completeness.tex#L125)

## OLP-319dc2b3395

**Reported** · notation

content/proof-theory/proof-search/completeness.tex · line 33

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
We let $C_n$ be the set of !!{constant}s associated with~$\Pi_n \Sequent \Delta_n$.
~~~~

**Correction or proposal**

~~~~text
Replace '$\Pi_n \Sequent \Delta_n$' on L33-34 with '$\Pi_n \Sequent \Lambda_n$'.
~~~~

**Evidence**

~~~~text
Writes $\Pi_n \Sequent \Delta_n$ instead of $\Pi_n \Sequent \Lambda_n$, where $\Delta_n$ is never defined. (L26-30 define the failure branch sequents as $\Pi_n \Sequent \Lambda_n$ (used consistently on L48, L87, L97, etc.); $\Delta_n$ occurs nowhere else in the file.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L32)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 965 · BN-SRC-592, ES-FORM-14-35 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/proof-search/completeness.tex#L33)

## OLP-5f0b525b38e

**Reported** · notation

content/proof-theory/proof-search/completeness.tex · line 56

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item If $f$ is an $m$-place !!{function} in $\Gamma \Sequent \Delta$, and $t_1$, \dots, $t_m \in \Domain{M}$, then $\Assign{f}{M}(t_1, \dots, t_m) = f(t_1, \dots, t_n)$. \item If $R$ is an $m$-place !!{predicate} in $\Gamma \Sequent \Delta$, then $\Assign{R}{M} = \Setabs{\tuple{t_1, \dots, t_m} \in \Domain{M}^n}{R(t_1, \dots, t_n) \in \Theta}$. \end{enumerate}
~~~~

**Correction or proposal**

~~~~text
Replace `f(t_1, \dots, t_n)` with `f(t_1, \dots, t_m)` and `\Domain{M}^n}{R(t_1, \dots, t_n)` with `\Domain{M}^m}{R(t_1, \dots, t_m)`.
~~~~

**Evidence**

~~~~text
Spanish changed `$t_n$` and `$\Domain{M}^n$` to `$t_m$` and `$\Domain{M}^m$` in items 3 and 4. (Both items declare `$f$` and `$R$` to be `$m$-place` with arguments `$t_1, \dots, t_m$`, so `$n$` is an unbound arity typo.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L61)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 966 · ES-FORM-14-36 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/proof-search/completeness.tex#L56)

## OLP-823f1f48a58

**Reported** · notation

content/proof-theory/proof-search/completeness.tex · line 59

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If $f$ is an $m$-place !!{function} in $\Gamma \Sequent \Delta$, and $t_1$, \dots, $t_m \in \Domain{M}$, then $\Assign{f}{M}(t_1, \dots, t_m) = f(t_1, \dots, t_n)$.
~~~~

**Correction or proposal**

~~~~text
Replace '$f(t_1, \dots, t_n)$' on L61 with '$f(t_1, \dots, t_m)$'.
~~~~

**Evidence**

~~~~text
The right-hand side writes $f(t_1, \dots, t_n)$ with arity index $n$ instead of $m$ for an $m$-place function. ($f$ is explicitly an $m$-place function taking arguments $t_1, \dots, t_m$ on L59-60; $n$ is unbound here.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L61)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 967 · BN-SRC-593 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/proof-search/completeness.tex#L59)

## OLP-274377a2561

**Reported** · notation

content/proof-theory/proof-search/completeness.tex · line 62

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If $R$ is an $m$-place !!{predicate} in $\Gamma \Sequent \Delta$, then $\Assign{R}{M} = \Setabs{\tuple{t_1, \dots, t_m} \in \Domain{M}^n}{R(t_1, \dots, t_n) \in \Theta}$. \end{enumerate} $\Struct{M}$ is a \emph{term model} in that its domain is a set of terms, and the !!{constant}s and !!{function}s are interpreted so as to guarantee that $\Value{t}{M} = t$. The atomic !!{formula}s in~$\Theta$ are used to define $\Assign{R}{M}$ in such a way as to guarantee that $\Sat{M}{R(t_1, \dots, t_n)}$ iff $R(t_1, \dots, t_n) \in \Theta$.
~~~~

**Correction or proposal**

~~~~text
Replace $\Domain{M}^n$ with $\Domain{M}^m$ on L64 and all three occurrences of $R(t_1, \dots, t_n)$ on L64 and L70 with $R(t_1, \dots, t_m)$.
~~~~

**Evidence**

~~~~text
Uses unbound arity $n$ in $\Domain{M}^n$ and $R(t_1, \dots, t_n)$ (L64, L70) for an $m$-place predicate whose tuple has length $m$ ($\tuple{t_1, \dots, t_m}$). ($R$ is an $m$-place predicate (L62) and the set comprehension binds an $m$-tuple $\tuple{t_1, \dots, t_m}$ (L63), which belongs to $\Domain{M}^m$ (not $\Domain{M}^n$); L85 and L89 already use $R(t_1, \dots, t_m)$.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L61)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 968 · BN-SRC-594 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/proof-search/completeness.tex#L62)

## OLP-ca9a52bf8f5

**Reported** · notation

content/proof-theory/proof-search/search-algorithm.tex · line 107

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item $!A \ident \lexists[x][!B(x)]$ and occurs on the right: Add one new topmost sequent above $\Pi \Sequent \Lambda, \lexists[x][!B(x)]$: \[ \Axiom$\Pi \fCenter \Lambda, \lexists[x][!B(x)]^{k+1}, !B(t)^{k+2}$ \RightLabel{\RightR{\lexists}} \UnaryInf$\Pi \fCenter \Lambda, \lexists[x][!B(x)]^i$ \DisplayProof \]
~~~~

**Correction or proposal**

~~~~text
Write $\Pi \Sequent \Lambda, \lexists[x][!B(x)]^i$ on L110 to match the conclusion on L114 and items 1, 2, and 4.
~~~~

**Evidence**

~~~~text
Item 5 omits the superscript index i on \lexists[x][!B(x)] in the prose sequent immediately preceding the inference figure (and an earlier version also mislabeled the rule side). (At a699128f, L113 (\RightR{\lexists}) and L114 (^i) are fixed, but L110 still omits ^i on \lexists[x][!B(x)], unlike L77, L86, L100, and L114.)
~~~~

**Scope**  
Review-time pull request reference other lines (#482)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 974 · BN-SRC-601, ES-FORM-14-40 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/proof-search/search-algorithm.tex#L107)

## OLP-b8f415b162d

**Reported** · wording

content/proof-theory/proof-search/search-algorithm.tex · line 20

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
A key necessary feature of the algorithm is that it ensures that every !!{formula} in $\Gamma \Sequent \Delta$, or in a sequent produced in the proof search, is ``reduced,'' i.e., it is treated as the principal formula of an inference rule applied backwards, and that this happens as often as necessary. We call this feature \emph{fairness}.
~~~~

**Correction or proposal**

~~~~text
Specify `every non-atomic !!{formula}` on unclosed branches in the informal definition of fairness.
~~~~

**Evidence**

~~~~text
Spanish qualified fairness so that every non-atomic formula on an unclosed branch is reduced. (Atomic formulas are never reduced by the algorithm, and axioms close branches without reducing remaining formulas.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L20)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 973 · ES-FORM-14-39 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/proof-search/search-algorithm.tex#L20)

## OLP-cc6ba37e5ae

**Reported** · mathematics

content/proof-theory/proof-search/tableaux.tex · line 118

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
At stage $n+1$, do the following for each leaf node: Find the first (top-most) non-atomic signed formula not yet checked off that is not of the form $\sFmla{\True}{\lforall}$ or $\sFmla{\False}{\lexists}$. Apply the branch extension rule to that formula.
~~~~

**Correction or proposal**

~~~~text
Add 'if there is one' before 'Apply the branch extension rule to that formula' (L121 already fixes 'non-atomic').
~~~~

**Evidence**

~~~~text
Ordinary formula selection earlier failed to exclude atomic formulas and still omits a guard for when no such ordinary non-atomic formula exists on the branch. (At a699128f, L121 already specifies 'non-atomic', but on an open branch containing only atomic formulas and $\sFmla{\True}{\lforall}$ or $\sFmla{\False}{\lexists}$ formulas, no such formula exists so L121-122 lacks a skip guard.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L120)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 975 · BN-SRC-892, TR-CARRIED-BN-SRC-892 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/proof-search/tableaux.tex#L118)

## OLP-05cb4f22dc4

**Reported** · mathematics

content/proof-theory/proof-search/tableaux.tex · line 129

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
This can be guaranteed, for instance, by applying them at every stage to all such formulas on every branch (after dealing with the topmost signed !!{formula} not of this form). The term $t$ to use is the first term~$t$ that can be built from the !!{constant}s already occurring on the branch (or $\Obj c_0$ if no !!{constant} occurs) and the !!{function}s occurring in the starting !!{formula}s, and such that the corresponding signed !!{formula} $\sFmla{\True}{!B(t)}$ or~$\sFmla{\False}{!B(t)}$ does not already occur on the branch.
~~~~

**Correction or proposal**

~~~~text
Guard L131-138 so the rule is applied only if such an unused term $t$ exists (the finite-branch clause on L142-143 is already present upstream).
~~~~

**Evidence**

~~~~text
Instructs applying universal-T / existential-F rules at every stage with an unused term $t$ without guarding the case where all available terms have already been instantiated (and earlier omitted finite-branch saturation). (When no function symbols occur and only finitely many constants appear on a branch, once every constant is instantiated no unused term $t$ exists, yet L131-138 omits 'if such a term exists' (L142-143 is already fixed upstream).)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L138)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 976 · BN-SRC-890, TR-CARRIED-BN-SRC-890 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/proof-search/tableaux.tex#L129)

## OLP-ec0ad6a1c2c

**Reported** · mathematics

content/proof-theory/proof-search/tableaux.tex · line 149

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Tableaux generated by this proof search method can easily be translated into \Log{G3c} proofs by assigning a sequent to every node. If the starting formulas correspond to a sequent $\Gamma \Sequent \Delta$, label each of the starting formulas by $\Gamma \Sequent \Delta$. If a branch is extended by applying a branch extension rule to a signed !!{formula} $\sFmla{\True}{!A}$, then the leaf is labelled $!A, \Pi \Sequent \Lambda$, and if it is applied to a signed !!{formula} $\sFmla{\False}{!A}$, the leaf is labelled $\Pi \Sequent \Lambda, !A$. Where the tableau applies a \TRule{\True}{\star} rule, apply the \LeftR{\star} rule to the sequent (with $!A$ principal); where it applies a \TRule{\False}{\star} rule, apply the \RightR{\star} rule. The premises of the rule are the sequents that label the corresponding nodes added to the tableau. Once a tableau closes with $\sFmla{\True}{!A}$ and $\sFmla{\False}{!A}$, the label of the final leaf node will be a sequent of the form $!A, \Pi \Sequent \Lambda, !A$. Some successive nodes in the tableau will be assigned the same sequent; delete duplicates. For instance, the tableau above translates into the !!{proof}:
~~~~

**Correction or proposal**

~~~~text
Specify closed tableaux, include closure by `$\sFmla{\True}{\lfalse}$`, and note that `$!A, \Pi \Sequent \Lambda, !A$` is an axiom of `\Log{G3c}` only when `$!A$` is atomic (otherwise it is derivable).
~~~~

**Evidence**

~~~~text
Spanish restricted the translation to closed tableaux, added the `$\sFmla{\True}{\lfalse}$` closure case, and noted that closures on compound formulas must be expanded so leaves yield atomic `\Log{G3c}` axioms. (Open tableaux do not translate to proofs, branches may close via `$\sFmla{\True}{\lfalse}$`, and `\Log{G3c}` axioms require atomic `$!A$`.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L151)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 977 · ES-FORM-14-41, TR-CARRIED-ES-FORM-14-41 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/proof-search/tableaux.tex#L149)

## OLP-5a75f0fa9a4

**Reported** · mathematics

content/proof-theory/proof-search/tableaux.tex · line 162

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Once a tableau closes with $\sFmla{\True}{!A}$ and $\sFmla{\False}{!A}$, the label of the final leaf node will be a sequent of the form $!A, \Pi \Sequent \Lambda, !A$.
~~~~

**Correction or proposal**

~~~~text
Also state in L163-166 that when a branch closes with $\sFmla{\True}{\lfalse}$, the final leaf sequent is the G3c axiom $\lfalse, \Pi \Sequent \Lambda$.
~~~~

**Evidence**

~~~~text
Missing $\sFmla{\True}{\lfalse}$ closure case both in branch closure definition and in the translation of a closed tableau leaf into a G3c axiom. (At a699128f, L45 already includes 'or contains $\sFmla{\True}{\lfalse}$', but L163-166 in the G3c translation still handles only closure by $\sFmla{\True}{!A}$ and $\sFmla{\False}{!A}$, omitting $\sFmla{\True}{\lfalse}$ -> $\lfalse, \Pi \Sequent \Lambda$.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L161)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 978 · BN-SRC-889, unmarked-tableaux.tex-1, TR-CARRIED-BN-SRC-889 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/proof-search/tableaux.tex#L162)

## OLP-3e6f1a56563

**Reported** · mathematics

content/proof-theory/propositions-as-types/introduction.tex · line 16

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If $N$ contains the variable~$x$, then the corresponding occurrences of~$x$ in $\lambd[x][N]$ are bound by the $\lambd[x]$ operator, and so are no longer free. A term of the form $(\lambd[x][N]M)$ is said to $\beta$-contract to $\Subst{N}{M}{x}$ (the result of replacing every free occurrence of $x$ in~$N$ by $M$).
~~~~

**Correction or proposal**

~~~~text
Qualify 'free occurrences of x in N' and note capture-avoiding substitution.
~~~~

**Evidence**

~~~~text
Informal summary omits that only free occurrences of x in N become newly bound by \lambda x, and omits capture-avoidance in substitution N[M/x]. (Already-bound occurrences of x inside N are not bound by the outer \lambda x, and naive replacement can capture free variables of M.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L16)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 979 · ES-RES-026 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/propositions-as-types/introduction.tex#L16)

## OLP-f4bbe682f9b

**Reported** · mathematics

content/proof-theory/propositions-as-types/normalization.tex · line 101

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
$\Subst{N}{\typeof{Q}{!A}}{\typeof{x}{!A}}$. Consider a redex in $M'$. Either there is corresponding redex in $N$ with equal cut rank, which is less than $\cutrank{M}$ by assumption, or the cut rank equals $\len{!A}$, which by definition is less than $\cutrank{(\lambd[x^{!A}][N])Q}$. \item If $M$ is of the form \[ \ore{\ori{i}{}{\typeof{N}{!A_i}}} {\typeof{x_1}{!A_1}}{\typeof{N_1}{!C}} {\typeof{x_2}{!A_2}}{\typeof{N_2}{!C}}, \] then $M' \ident \Subst{N_i}{N}{\typeof{x_i}{!A_i}}$. Consider a redex in~$M'$. Either there is corresponding redex in $N_i$ with equal cut rank, which is less than $\cutrank{M}$ by assumption; or the cut rank equals $\len{!A_i}$, which by definition is less than
~~~~

**Correction or proposal**

~~~~text
Mention redexes coming from copies of redexes in `$Q$` (item 2) and in `$N$` (item 3) alongside those in `$N$` / `$N_i$`.
~~~~

**Evidence**

~~~~text
Spanish added that a redex in `$M'$` can also come from a copy of a redex inside the substituted term `$Q$` (item 2) or `$N$` (item 3). (Substituting `$Q$` into `$N$` (or `$N$` into `$N_i$`) copies any redexes inside `$Q$` (or `$N$`), whose cut ranks are also `< \cutrank{M}` by hypothesis.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L107)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 987 · ES-FORM-14-48, TR-CARRIED-ES-FORM-14-48 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/propositions-as-types/normalization.tex#L101)

## OLP-152bf750cb5

**Reported** · mathematics

content/proof-theory/propositions-as-types/normalization.tex · line 104

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Consider a redex in $M'$. Either there is corresponding redex in $N$ with equal cut rank, which is less than $\cutrank{M}$ by assumption, or the cut rank equals $\len{!A}$, which by definition is less than $\cutrank{(\lambd[x^{!A}][N])Q}$. \item If $M$ is of the form \[ \ore{\ori{i}{}{\typeof{N}{!A_i}}} {\typeof{x_1}{!A_1}}{\typeof{N_1}{!C}} {\typeof{x_2}{!A_2}}{\typeof{N_2}{!C}}, \] then $M' \ident \Subst{N_i}{N}{\typeof{x_i}{!A_i}}$. Consider a redex in~$M'$. Either there is corresponding redex in $N_i$ with equal cut rank, which is less than $\cutrank{M}$ by assumption; or the cut rank equals $\len{!A_i}$, which by definition is less than $\cutrank{\ore{\ori{i}{}{\typeof{N}{!A_i}}} {\typeof{x_1}{!A_1}}{\typeof{N_1}{!C}} {\typeof{x_2}{!A_2}}{\typeof{N_2}{!C}}}$.
~~~~

**Correction or proposal**

~~~~text
Add the case where the redex in M' is a redex inside the substituted argument Q (Case 2) or N (Case 3), whose cut rank is also < \cutrank{M} because Q (or N) is a proper subterm of M.
~~~~

**Evidence**

~~~~text
Cases 2 and 3 of Lemma 2 omit the possibility that a redex in \Subst{N}{Q}{x} (or \Subst{N_i}{N}{x_i}) occurs strictly inside a substituted copy of the argument Q (or N). (If Q itself contains a redex R and x occurs free in N, then R appears inside \Subst{N}{Q}{x} with no corresponding redex in N and with rank unrelated to \len{!A}; it is bounded by hypothesis only because R is a proper subterm of M.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L107)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 988 · BN-SRC-898, TR-CARRIED-BN-SRC-898 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/propositions-as-types/normalization.tex#L104)

## OLP-f32ce30e6e8

**Reported** · mathematics

content/proof-theory/propositions-as-types/normalization.tex · line 128

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
All proof terms reduce to normal form; all !!{derivation}s reduce to normal !!{derivation}s. \end{thm} \begin{proof} The second follows from the first. We prove the first by complete induction on $m=\maxrank{M}$, where $M$ is a proof term. \begin{enumerate} \item If $m=0$, $M$ is already normal. \item Otherwise, we proceed by induction on~$n$, the number of redexes in $M$ with cut rank equal to~$m$. \begin{enumerate} \item If $n=1$, select any redex $N$ such that $m = \cutrank{N} > \cutrank{P}$ for any proper sub-term $P$ which is also a redex of course. Such a redex must exist, since any term only has finitely many subterms. Let $N'$ denote the reductum of $N$. Now by the lemma $\maxrank{N'} < \maxrank{N}$, thus we can see that $n$, the number of redexes with $\cutrank=m$ is decreased.
~~~~

**Correction or proposal**

~~~~text
Restrict the theorem to well-typed proof terms and use a valid normalization proof (e.g. reducibility/strong validity or Prawitz/Tatsuta-style handling of sum types and permutation conversions).
~~~~

**Evidence**

~~~~text
The induction on (m, n) in Theorem 1 is invalid: replacing a local redex subterm N by N' with \maxrank{N'} < \maxrank{N} can create a new surrounding beta-redex of cut rank strictly greater than m when N is a sum-type redex; the theorem also omits well-typedness and permutation conversions. (Counterexample: let M = (\ore{\ori{1}{q}{u}}{x_1^p}{\lambd[y^{!B}][T]}{x_2^q}{V}) R where p, q are atomic and !B -> !D has length 21. Initially M has a single redex N of cut rank \len{p \lor q} = 1 (m=1, n=1); contracting N yields (\lambd[y^{!B}][\Subst{T}{u}{x_1}]) R, a new beta-redex of cut rank 21 > m.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L127)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 989 · BN-SRC-899, TR-CARRIED-BN-SRC-899 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/propositions-as-types/normalization.tex#L128)

## OLP-07f810670c5

**Reported** · mathematics

content/proof-theory/propositions-as-types/normalization.tex · line 146

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Let $N'$ denote the reductum of $N$. Now by the lemma $\maxrank{N'} < \maxrank{N}$, thus we can see that $n$, the number of redexes with $\cutrank=m$ is decreased. So $m$ is decreased (by $1$ or more), and we can apply the inductive hypothesis for~$m$.
~~~~

**Correction or proposal**

~~~~text
Fix `$\cutrank=m$` (e.g. `cut rank $m$`), restrict to well-typed terms, and handle sum types (where contracting a sum redex of type `$!C$` can create a higher-rank redex in the surrounding context).
~~~~

**Evidence**

~~~~text
Spanish fixed `\cutrank=m` (missing argument) and noted that the direct cut-rank induction fails for sum types because the result type of `\Elim{\lor}` need not be a subformula of the eliminated disjunction. (`\cutrank` requires an argument (`\cutrank=m` renders `cr(=)m`), and contracting a sum redex of type `$!C$` with `$\len{!C} \ge m$` can introduce a new redex of rank `$\ge m$` in the surrounding context.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L145)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 990 · ES-FORM-14-49, TR-CARRIED-ES-FORM-14-49 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/propositions-as-types/normalization.tex#L146)

## OLP-0a525b5c8ae

**Reported** · mathematics

content/proof-theory/propositions-as-types/normalization.tex · line 18

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The \emph{length}~$\len{!A}$ of !!a{formula}s is defined by \begin{align*} \len{p} &= 0\\ \len{!A \land !B} &= \len{!A} + \len{!B} + 1\\ \len{!A \lor !B} &= \len{!A} + \len{!B} + 1 \\ \len{!A \lif !B} &= \len{!A} + \len{!B} + 1. \end{align*}
~~~~

**Correction or proposal**

~~~~text
Add the base clause `\len{\lfalse} &= 0\\` to the `align*` definition of `\len{!A}`.
~~~~

**Evidence**

~~~~text
Spanish added `$\len{\lfalse} = 0$` to the definition of formula length. (`$\lfalse$` is part of the propositional language and proof-term system (`\abort{!A}{N}`), so its length must be defined.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L23)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 980 · ES-FORM-14-42, TR-CARRIED-ES-FORM-14-42 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/propositions-as-types/normalization.tex#L18)

## OLP-c5871182686

**Reported** · mathematics

content/proof-theory/propositions-as-types/normalization.tex · line 189

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
In other words, since $\red$ is strongly normalizing, every way of reducing a term eventually results in a normal form. Since $\red$ is Church-Rosser, any two normal forms are equal.
~~~~

**Correction or proposal**

~~~~text
Replace 'since $\red$ is strongly normalizing' on L191 with 'since $\redone$ is strongly normalizing' (matching L249).
~~~~

**Evidence**

~~~~text
Ascribes strong normalization to the reflexive-transitive closure \red (which allows zero steps) rather than the one-step reduction relation \redone. (L186 defines \red to include zero \redone-steps, so every term has the infinite chain N \red N \red N ...; strong normalization is a property of \redone (as L249 itself writes).)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L188)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 991 · BN-SRC-607, TR-CARRIED-BN-SRC-607 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/propositions-as-types/normalization.tex#L189)

## OLP-6e79eb04a33

**Reported** · mathematics

content/proof-theory/propositions-as-types/normalization.tex · line 213

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
according to what kind of redex $M_1$ is. E.g., if $M_1 \ident \proj{1}{\pair{O_1}{O_2}}$ it reduces to $O_1$. If $M_2$ is a subterm of $O_1$, then converting $M_2$ results in $O_1'$. So converting $M_1$ first and then $M_2$ results in $O_1'$. But converting $M_2$ first results in $\proj{1}{\pair{O_1'}{O_2}}$ and this reduces also to~$O_2$. \end{proof}
~~~~

**Correction or proposal**

~~~~text
Change `reduces also to~$O_2$` to `reduces also to~$O_1'$` (and treat the `$M_1 = M_2$`, `\lambd`, and sum cases).
~~~~

**Evidence**

~~~~text
Spanish changed `reduces also to~$O_2$` to `$O_1'$` and supplied the remaining redex cases (`\lambd`, sum, identical occurrence). (`\proj{1}{\pair{O_1'}{O_2}}` is the first projection and reduces to `$O_1'$`, not `$O_2$`.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L222)

**Attribution**  
es, ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 992 · ES-FORM-14-51, F9-EN-TA-T002-NORMALIZATION-01, TR-CARRIED-ES-FORM-14-51 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/propositions-as-types/normalization.tex#L213)

## OLP-f4c88966f49

**Reported** · notation

content/proof-theory/propositions-as-types/normalization.tex · line 219

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
But converting $M_2$ first results in $\proj{1}{\pair{O_1'}{O_2}}$ and this reduces also to~$O_2$.
~~~~

**Correction or proposal**

~~~~text
Replace '$O_2$' at the end of L221 with '$O_1'$'.
~~~~

**Evidence**

~~~~text
Claims the first projection \proj{1}{\pair{O_1'}{O_2}} reduces to O_2 instead of O_1'. (By the product beta-reduction rule \proj{1}{\pair{N_1}{N_2}} \redone N_1, \proj{1}{\pair{O_1'}{O_2}} reduces to its first component O_1' (matching L219), not O_2.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L222)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 993 · BN-SRC-608, TR-CARRIED-BN-SRC-608 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/propositions-as-types/normalization.tex#L219)

## OLP-811009aa85c

**Reported** · mathematics

content/proof-theory/propositions-as-types/normalization.tex · line 22

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\len{p} &= 0\\ \len{!A \land !B} &= \len{!A} + \len{!B} + 1\\ \len{!A \lor !B} &= \len{!A} + \len{!B} + 1 \\ \len{!A \lif !B} &= \len{!A} + \len{!B} + 1.
~~~~

**Correction or proposal**

~~~~text
Add the base clause \len{\lfalse} = 0 alongside \len{p} = 0.
~~~~

**Evidence**

~~~~text
The recursive definition of formula/type length \len{!A} omits the base case for the empty type \lfalse. (\lfalse is a primitive type of the chapter's calculus (introduction.tex L133, proof-terms.tex L118, rules-tN2.tex L62); without \len{\lfalse} = 0, \len{!A} and \cutrank{} are undefined for any type containing \lfalse.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L23)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 981 · BN-SRC-897, TR-CARRIED-BN-SRC-897 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/propositions-as-types/normalization.tex#L22)

## OLP-744f932ff75

**Reported** · mathematics

content/proof-theory/propositions-as-types/normalization.tex · line 222

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{lem}[Newman's Lemma] If $\red$ is strongly normalizing and has the weak Church-Rosser property, it is confluent. \end{lem} \begin{proof} Since $\red$ is strongly normalizing, any reduction sequence results in a normal form.
~~~~

**Correction or proposal**

~~~~text
State Newman's Lemma for \redone being strongly normalizing and weakly Church-Rosser implying \red is confluent, and state that every maximal \redone-reduction sequence ends in a normal form.
~~~~

**Evidence**

~~~~text
Newman's Lemma and proof opening ascribe strong normalization (and weak Church-Rosser) to \red instead of \redone, and claim any reduction sequence (rather than any maximal reduction sequence) results in a normal form. (Since \red is reflexive, \red is never terminating (while L249 explicitly appeals to \redone being strongly normalizing); moreover, a non-maximal finite prefix of a reduction sequence need not end in a normal form.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L222)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 994 · BN-SRC-609, ES-FORM-14-50, TR-CARRIED-BN-SRC-609 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/propositions-as-types/normalization.tex#L222)

## OLP-2d5e16f22dd

**Reported** · mathematics

content/proof-theory/propositions-as-types/normalization.tex · line 227

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{align*} N & = N_1' \redone N_2' \redone \dots \redone N_k' = N' \text{ and}\\ N & = N_1'' \redone N_2'' \redone \dots \redone N_l'' = N'' \end{align*} (The reduction sequence must have length $>0$ since otherwise $N$ would already be in normal form.) If $N_1' = N_1''$ then it has two distinct normal forms ($N'$ and $N''$). If $N_1' \neq N_1''$ then by weak Church-Rosser there is some $N'''$ such that $N_1' \red N'''$ and $N_1'' \red N'''$. Since $N' \neq N''$, either $N''' \neq N'$ or $N''' \neq N''$. Consequently, either $N_1'$ or $N_1''$ has two distinct normal forms.
~~~~

**Correction or proposal**

~~~~text
Compare the first reducts N_2' and N_2'' (which exist since length > 0); when N_2' \neq N_2'', take a common descendant N''' by weak Church-Rosser and a normal form Q of N''' (by strong normalization); then Q \neq N' or Q \neq N'', so N_2' or N_2'' has two distinct normal forms.
~~~~

**Evidence**

~~~~text
Because L235-236 set N = N_1' = N_1'', comparing N_1' and N_1'' is vacuous and does not advance one step from N; furthermore, N''' need not be in normal form, so N''' \neq N' does not by itself give two distinct normal forms. (By L235-236, N_1' = N = N_1'' always holds, so the N_1' \neq N_1'' branch is impossible and N_1' = N does not yield N \redone N_1; and N''' may still be reducible so normalizing N''' to Q is needed to conclude two distinct normal forms.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L226)

**Attribution**  
bn, ta, tr, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 995 · BN-SRC-610, F9-EN-TA-STRUCT-NORMALIZATION-01, TR-CARRIED-BN-SRC-610 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/propositions-as-types/normalization.tex#L227)

## OLP-4bd4b719f7e

**Reported** · mathematics

content/proof-theory/propositions-as-types/normalization.tex · line 240

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If $N_1' = N_1''$ then it has two distinct normal forms ($N'$ and $N''$). If $N_1' \neq N_1''$ then by weak Church-Rosser there is some $N'''$ such that $N_1' \red N'''$ and $N_1'' \red N'''$. Since $N' \neq N''$, either $N''' \neq N'$ or $N''' \neq N''$. Consequently, either $N_1'$ or $N_1''$ has two distinct normal forms. We've shown that if $N$ has two distinct normal forms, there is an $N_1$ such that $N \redone N_1$ and $N_1$ has two distinct normal forms. Obviously we can keep going and produce $N \redone N_1 \redone N_2 \redone \dots$, but this is impossible because $\redone$
~~~~

**Correction or proposal**

~~~~text
Replace `$N_1'$` and `$N_1''$` with `$N_2'$` and `$N_2''$` on lines 241-245, and apply strong normalization to reduce `$N'''$` to a normal form `$P$` before comparing with `$N'$` and `$N''$`.
~~~~

**Evidence**

~~~~text
Spanish replaced `$N_1', N_1''$` with `$N_2', N_2''$` and reduced `$N'''$` to a normal form `$P$` before comparing with `$N'$` and `$N''$`. (Lines 235-236 define `$N = N_1' = N_1''$`, so `$N_1', N_1''$` are both `$N$` (not one-step reducts), and `$N'''$` need not be normal.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L239)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 996 · ES-FORM-14-52, TR-CARRIED-ES-FORM-14-52 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/propositions-as-types/normalization.tex#L240)

## OLP-0c330c8034e

**Reported** · notation

content/proof-theory/propositions-as-types/normalization.tex · line 34

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\cutrank{\ore{\ori{i}{!A_{i}}{\typeof{M}{!A_i}}} {\typeof{x_1}{!A_1}}{\typeof{N_1}{!C}} {\typeof{x_2}{!A_2}}{\typeof{N_2}{!C}}} &= \len{!A} + \len{!B} + 1
~~~~

**Correction or proposal**

~~~~text
Replace \len{!A} + \len{!B} + 1 on L38 with \len{!A_1} + \len{!A_2} + 1.
~~~~

**Evidence**

~~~~text
The disjunction cut-rank equation writes \len{!A} + \len{!B} + 1 using unbound symbols !A and !B instead of the sum-type branches !A_1 and !A_2 from the left-hand side. (On L35-38, the LHS binds !A_1, !A_2, !A_i, !C while !A and !B do not occur anywhere in that clause; the sum type being cut is !A_1 \lor !A_2 of length \len{!A_1} + \len{!A_2} + 1.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L35)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 982 · BN-SRC-604, ES-FORM-14-43, TR-CARRIED-BN-SRC-604 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/propositions-as-types/normalization.tex#L34)

## OLP-832f1d3842e

**Reported** · mathematics

content/proof-theory/propositions-as-types/normalization.tex · line 41

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\[ \maxrank{M} = \max \{\cutrank{N} | N \text{ is a sub term of } M \text{ and is redex}\} \]
~~~~

**Correction or proposal**

~~~~text
Write `\maxrank{M} = \max (\{0\} \cup \{\cutrank{N} \mid N \text{ is a subterm of } M \text{ and is a redex}\})`.
~~~~

**Evidence**

~~~~text
Spanish added `\{0\} \cup` inside `\max` so `\maxrank{M}` evaluates to `0` when `M` contains no redexes. (Taking `\max` of the empty set when `M` is normal is undefined unless `0` is included in the set.)
~~~~

**Scope**  
Review-time pull request reference other lines (#483)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 983 · ES-FORM-14-44, TR-CARRIED-ES-FORM-14-44 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/propositions-as-types/normalization.tex#L41)

## OLP-36324b07be6

**Reported** · notation

content/proof-theory/propositions-as-types/normalization.tex · line 54

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item $M$ is of the form $\ore{i}{x_1}{P_1}{x_2}{P_2}$, and $N$ is of the form $\ori{i}{}{Q}$
~~~~

**Correction or proposal**

~~~~text
Replace \ore{i}{x_1}{P_1}{x_2}{P_2} on L54 with \ore{x}{x_1}{P_1}{x_2}{P_2}.
~~~~

**Evidence**

~~~~text
Item 3 of Lemma lem:subst writes index i as the major term of \ore{i}{x_1}{P_1}{x_2}{P_2} instead of the substituted variable x. (Compare L35 and L89 where \ore's first argument is the discriminated term; substituting N \ident \ori{i}{}{Q} for x creates a redex only when the major argument is x (parallel to \ande{i}{x} in item 2 and x Q in item 4).)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L54)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 984 · BN-SRC-896, ES-FORM-14-45, TR-CARRIED-BN-SRC-896 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/propositions-as-types/normalization.tex#L54)

## OLP-84b9977cd7b

**Reported** · mathematics

content/proof-theory/propositions-as-types/normalization.tex · line 67

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item If $M$ is of the form $\andi{N_1}{N_2}$, or $\lambd[x][N]$, or $\ori{i}{!A}{N}$, then $\Subst{M}{\typeof{N}{!A}}{\typeof{x}{!A}}$ is also of that form, and so is not a redex.
~~~~

**Correction or proposal**

~~~~text
Include `\abort{!B}{P}` among the non-redex constructors in item 2 of the proof of `lem:subst`.
~~~~

**Evidence**

~~~~text
Spanish added the `$\abort{!B}{P}$` term constructor to item 2 of the proof of `lem:subst`. (`\abort{!B}{P}` is one of the proof-term constructors defined in `proof-terms.tex`.)
~~~~

**Scope**  
Review-time pull request reference other lines (#483)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 985 · ES-FORM-14-46, TR-CARRIED-ES-FORM-14-46 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/propositions-as-types/normalization.tex#L67)

## OLP-f60ff5fb500

**Reported** · mathematics

content/proof-theory/propositions-as-types/normalization.tex · line 85

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
which is $\ande{i}{\andi{P_1}{P_2}}$. Its cut rank is equal to $\cutrank{x}$, which is $\len{!A}$.
~~~~

**Correction or proposal**

~~~~text
Drop '\cutrank{x}, which is' and state directly that its cut rank is \len{!A} (the length of the type !A of x).
~~~~

**Evidence**

~~~~text
Calls the cut rank of the newly formed redex equal to \cutrank{x}, even though x is a variable (not a redex) and \cutrank{} is only defined for redexes. (L28-39 define \cutrank{M} solely for the three redex forms; a variable x is not a redex, so \cutrank{x} is undefined.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L85)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 986 · BN-SRC-606, ES-FORM-14-47, TR-CARRIED-BN-SRC-606 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/propositions-as-types/normalization.tex#L85)

## OLP-b219cd380eb

**Reported** · notation

content/proof-theory/propositions-as-types/proof-terms.tex · line 112

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item If $N$ is a proof term, and $!A$ is a formula, then $\inj[!A]{i}{!M}$ is a proof term, where $i$ is $1$ or~$2$~(\Intro\lor[i]).
~~~~

**Correction or proposal**

~~~~text
Replace $\inj[!A]{i}{!M}$ on L113 with $\inj[!A]{i}{N}$.
~~~~

**Evidence**

~~~~text
Clause 6 binds proof term N and formula !A, but forms the term $\inj[!A]{i}{!M}$ using an unbound formula-prefixed !M instead of N. (Clause 6 introduces N (not M), and the third argument of \inj is a proof term (not a formula !M); compare rules-tN2.tex L43, L48 (\inj[!B]{1}{N}, \inj[!A]{2}{N}).)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L113)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 999 · BN-SRC-614, ES-FORM-14-55, TR-CARRIED-BN-SRC-614 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/propositions-as-types/proof-terms.tex#L112)

## OLP-429b28e738e

**Reported** · notation

content/proof-theory/propositions-as-types/proof-terms.tex · line 37

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\Axiom$\Gamma_1 \fCenter N: !A$ \Axiom$\Gamma_2 \fCenter M: !B$ \RightLabel{\Intro{\land}} \BinaryInf$\Gamma_1, \Gamma_2 \fCenter c^\land(N, m) : !A \land !B $
~~~~

**Correction or proposal**

~~~~text
Replace c^\land(N, m) on L41 with c^\land(N, M).
~~~~

**Evidence**

~~~~text
The conclusion term c^\land(N, m) uses lowercase m instead of the second premise's proof term uppercase M. (Premise 2 on L39 binds uppercase M : !B, and L97 writes c^\land(N,M), so lowercase m on L41 is a typo.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L41)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 997 · BN-SRC-612, ES-FORM-14-53, TR-CARRIED-BN-SRC-612 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/propositions-as-types/proof-terms.tex#L37)

## OLP-9bf6954bd2e

**Reported** · notation

content/proof-theory/propositions-as-types/proof-terms.tex · line 76

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\Axiom$\Gamma \fCenter N:!A$ \RightLabel{\Intro{\lor}[1]} \UnaryInf$\Gamma \fCenter c^{\lor{!B}}_1:!A \lor !B$
~~~~

**Correction or proposal**

~~~~text
Replace c^{\lor{!B}}_1 on L78 with c^{\lor{!B}}_1(N).
~~~~

**Evidence**

~~~~text
The conclusion of \Intro{\lor}[1] writes c^{\lor{!B}}_1 without applying it to the premise proof term (N). (L33 states every function symbol takes as many arguments as the rule has premises, and the adjacent rule on L83 writes d^\lfalse_{!A}(N); the argument (N) is missing on L78.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L78)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 998 · BN-SRC-613, ES-FORM-14-54, TR-CARRIED-BN-SRC-613 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/propositions-as-types/proof-terms.tex#L76)

## OLP-73ca09e5285

**Reported** · mathematics

content/proof-theory/propositions-as-types/reduction.tex · line 172

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If the proof terms of $\delta$, $\delta_1$, and $\delta_2$ are $M$, $N_1$, and $N_2$, respectively, the corresponding reduction rule for proof terms, i.e., $\lambd$ terms, is: \[ \proj{i}{\dcase{M}{x_1}{N_1}{x_2}{N_2}} \redone \dcase{M}{x_1}{\proj{i}{N_1}}{x_2}{\proj{i}{N_2}} \]
~~~~

**Correction or proposal**

~~~~text
Either remove `\Intro{\lor}` from the diagram so `$\delta$` proves `$!A_1 \lor !A_2$`, or state `$M$` is the proof term of the major premise `$!A_1 \lor !A_2$`.
~~~~

**Evidence**

~~~~text
Spanish stated that `$M$` is the proof term of the major premise `$!A_1 \lor !A_2$` (including `\Intro{\lor}`) rather than of `$\delta$`. (In the diagram on lines 138-141, `$\delta$` proves `$!A_i$` (not `$!A_1 \lor !A_2$`), so the major premise of `\Elim{\lor}` has term `\inj{i}{M}`, not `$M$`.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L175)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1004 · ES-FORM-14-59, TR-CARRIED-ES-FORM-14-59 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/propositions-as-types/reduction.tex#L172)

## OLP-5435df56a18

**Reported** · notation

content/proof-theory/propositions-as-types/reduction.tex · line 188

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If there is a sequence $M = M_1 \redone M_2 \redone M_2 \redone \dots \redone M_k = M'$ (including where $k=1$, i.e., $M = M'$) we write $M \red M'$.
~~~~

**Correction or proposal**

~~~~text
Replace the second M_2 on L189 with M_3.
~~~~

**Evidence**

~~~~text
Duplicates M_2 in the reduction chain M_1 \redone M_2 \redone M_2 \redone \dots instead of advancing to M_3. (In M_1 \redone M_2 \redone M_2 \redone \dots \redone M_k, M_2 \redone M_2 is a typo for M_2 \redone M_3 (one-step reduction is irreflexive).)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L187)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1005 · BN-SRC-617, ES-FORM-14-60, TR-CARRIED-BN-SRC-617 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/propositions-as-types/reduction.tex#L188)

## OLP-6a818277e15

**Reported** · notation

content/proof-theory/propositions-as-types/reduction.tex · line 59

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
in the typed lambda calculus the syntax is extended to terms involving $\pair{N}{M}$, $\proj{i}{N}$, $\inj{i}{!A}{N}$, $\dcase{N}{x_1}{M_1}{x_2}{M_2}$, and $\abort{!A}{N}$,
~~~~

**Correction or proposal**

~~~~text
Replace $\inj{i}{!A}{N}$ on L62 with $\inj[!A]{i}{N}$.
~~~~

**Evidence**

~~~~text
Calls \inj{i}{!A}{N} with three brace arguments instead of the macro's optional bracket type argument \inj[!A]{i}{N}. (Every other call (proof-terms.tex L113, rules-tN2.tex L43/48, reduction.tex L94, types.tex L40) uses \inj[<type>]{<i>}{<term>}; \inj{i}{!A}{N} passes i and !A to \inj and leaves {N} dangling outside.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L62)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1000 · BN-SRC-616, ES-FORM-14-56, TR-CARRIED-BN-SRC-616 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/propositions-as-types/reduction.tex#L59)

## OLP-0756b5d4f8a

**Reported** · mathematics

content/proof-theory/propositions-as-types/reduction.tex · line 69

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{multline*} \bottomAlignProof \AxiomC{} \RightLabel{$\delta$} \DeduceC{$!A_i$} \RightLabel{$\Intro{\lor}$} \UnaryInfC{$!A_1 \lor !A_2$} \AxiomC{$\Discharge{!A_1}{x_1}$} \RightLabel{$\delta_1$} \DeduceC{$!C_1 \land !C_2$} \AxiomC{$\Discharge{!A_2}{x_2}$} \RightLabel{$\delta_2$} \DeduceC{$!C_1 \land !C_2$} \DischargeRule{$\Elim{\lor}$}{x_1,x_2} \TrinaryInfC{$!C_1 \land !C_2$} \RightLabel{\Elim{\land}[i]} \UnaryInfC{$!C_i$} \DisplayProof\bottomAlignProof \quad \redone \\ \AxiomC{} \RightLabel{$\delta$} \DeduceC{$!A_i$} \RightLabel{$\Intro{\lor}$} \UnaryInfC{$!A_1 \lor !A_2$} \AxiomC{$\Discharge{!A_1}{x_1}$} \RightLabel{$\delta_1$} \DeduceC{$!C_1 \land !C_2$} \RightLabel{\Elim{\land}[i]} \UnaryInfC{$!C_i$} \AxiomC{$\Discharge{!A_2}{x_2}$} \RightLabel{$\delta_2$} \DeduceC{$!C_1 \land !C_2$} \RightLabel{\Elim{\land}[i]} \UnaryInfC{$!C_i$} \DischargeRule{$\Elim{\lor}$}{x_1,x_2} \TrinaryInfC{$!C_i$} \DisplayProof \end{multline*} If the proof terms of $\delta$, $\delta_1$, and $\delta_2$ are $M$, $N_1$, and $N_2$, respectively, the corresponding reduction rule for proof terms, i.e., $\lambd$ terms, is: \[ \proj{i}{\dcase{M}{x_1}{N_1}{x_2}{N_2}} \redone \dcase{M}{x_1}{\proj{i}{N_1}}{x_2}{\proj{i}{N_2}} \]
~~~~

**Correction or proposal**

~~~~text
Either omit the spurious \Intro{\lor} step so \delta directly derives !A_1 \lor !A_2 (permutation conversions apply to any major derivation of !A_1 \lor !A_2), or state that M is the proof term of the derivation of !A_1 \lor !A_2.
~~~~

**Evidence**

~~~~text
Unmarked Bengali adjustment noted that in the permutation-conversion diagram (L137-141), \delta derives !A_i (above \Intro{\lor}), so its proof term has type !A_i rather than !A_1 \lor !A_2, whereas M in \dcase{M}{...} must be the proof term of the whole major derivation ending in !A_1 \lor !A_2. (In the diagram on L137-141, \delta ends in !A_i and \Intro{\lor} yields !A_1 \lor !A_2, whose proof term is \inj[!A_{3-i}]{i}{M}, not M; hence L175 calling M the proof term of \delta clashes with L179 typing M : !A_1 \lor !A_2.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L175)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1001 · unmarked-reduction.tex-1, TR-CARRIED-unmarked-reduction.tex-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/propositions-as-types/reduction.tex#L69)

## OLP-0c835d3a847

**Reported** · mathematics

content/proof-theory/propositions-as-types/reduction.tex · line 94

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\dcase{\inj[!A_i]{i}{M}}{x_1}{N_1}{x_2}{N_2} \redone \Subst{N_i}{M}{x_i}
~~~~

**Correction or proposal**

~~~~text
Replace \inj[!A_i]{i}{M} on L94 with \inj[!A_{3-i}]{i}{M} (i.e. !A_2 when i=1, !A_1 when i=2).
~~~~

**Evidence**

~~~~text
The optional type annotation on \inj[!A_i]{i}{M} gives the injected term's own type !A_i instead of the opposite summand's type !A_{3-i}. (By rules-tN2.tex L43/48 and rules-tN3.tex L43/48, \inj[!B]{1}{N} : !A \lor !B (from N : !A) and \inj[!A]{2}{N} : !A \lor !B (from N : !B), so the bracket annotation must be the opposite summand !A_{3-i}, not !A_i.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L94)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1002 · BN-SRC-895, ES-FORM-14-57, TR-CARRIED-BN-SRC-895 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/propositions-as-types/reduction.tex#L94)

## OLP-af89d672c9d

**Reported** · notation

content/proof-theory/propositions-as-types/reduction.tex · line 98

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Here, $\Subst{M}{N_i}{x}$ means replacing all free occurrences of the variable~$x$ in $M$ by~$N_i$.
~~~~

**Correction or proposal**

~~~~text
Change `Here, $\Subst{M}{N_i}{x}$ means replacing all free occurrences of the variable~$x$ in $M$ by~$N_i$` to `Here, $\Subst{N_i}{M}{x_i}$ means replacing all free occurrences of the variable~$x_i$ in $N_i$ by~$M$` (with capture avoidance).
~~~~

**Evidence**

~~~~text
Spanish changed `$\Subst{M}{N_i}{x}$` (and `$x$`, `$M$`, `$N_i$`) to `$\Subst{N_i}{M}{x_i}$` (and added capture avoidance). (Line 94 writes `$\Subst{N_i}{M}{x_i}$` (substituting `$M$` for `$x_i$` in `$N_i$`), the reverse of line 98.)
~~~~

**Scope**  
Review-time pull request reference other lines (#483)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1003 · ES-FORM-14-58, TR-CARRIED-ES-FORM-14-58 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/propositions-as-types/reduction.tex#L98)

## OLP-563bb66c247

**Reported** · notation

content/proof-theory/propositions-as-types/sequent-natural-deduction.tex · line 115

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\BinaryInf$!A, !B\lif \fCenter \lfalse$ \UnaryInf$(!B \fCenter !A \lif \lfalse$ \UnaryInf$( !B \fCenter !A \lor (!A \lif \lfalse)$ \Axiom$(!B \fCenter !B$ \BinaryInf$(!B \fCenter \lfalse$ \UnaryInf$\fCenter !B \lif \lfalse$
~~~~

**Correction or proposal**

~~~~text
Remove the stray `\lif` from `$!A, !B\lif \fCenter \lfalse$` and the stray `(` before `!B` on lines 120-123.
~~~~

**Evidence**

~~~~text
Spanish removed the stray `\lif` on line 119 and the four stray opening parentheses `(` before `!B` on lines 120-123. (These are unbalanced/malformed leftover tokens from abbreviating `((!A \lor (!A \lif \lfalse)) \lif \lfalse)` as `!B`.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L115)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1007 · ES-FORM-14-62, TR-CARRIED-ES-FORM-14-62 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/propositions-as-types/sequent-natural-deduction.tex#L115)

## OLP-a7639b4481d

**Reported** · notation

content/proof-theory/propositions-as-types/sequent-natural-deduction.tex · line 119

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\BinaryInf$!A, !B\lif \fCenter \lfalse$ \UnaryInf$(!B \fCenter !A \lif \lfalse$ \UnaryInf$( !B \fCenter !A \lor (!A \lif \lfalse)$ \Axiom$(!B \fCenter !B$ \BinaryInf$(!B \fCenter \lfalse$
~~~~

**Correction or proposal**

~~~~text
Remove the stray \lif on L119 and the four stray '(' characters on L120-123 so the contexts read '!A, !B' and '!B'.
~~~~

**Evidence**

~~~~text
The final proof tree (L119-123) contains a stray \lif in '!A, !B\lif \fCenter \lfalse' and four unmatched leading '(' characters before '!B' on L120-123. (L126 defines !B as (!A \lor (!A \lif \lfalse)) \lif \lfalse; the stray '\lif' on L119 and unmatched '(' on L120-123 are syntactically ill-formed leftovers from replacing the expanded formula with !B.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L118)

**Attribution**  
bn, ta, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1008 · BN-SRC-620, GEMINI-TA-EF-008, TR-CARRIED-BN-SRC-620 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/propositions-as-types/sequent-natural-deduction.tex#L119)

## OLP-34157629bf1

**Reported** · notation

content/proof-theory/propositions-as-types/sequent-natural-deduction.tex · line 16

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Observe that when we have $\Gamma \Sequent !A \land !A$, meaning we have !!a{derivation} with $\Gamma$ as !!{undischarged} assumptions and $!A \land !A$ as end-!!{formula}, then by applying $\Elim{\land}$ at the bottom, we can get !!a{derivation} with the same !!{undischarged} assumptions and $!A$ as conclusion. In other words, if $\Gamma \Sequent !A \land !B$, then $\Gamma \Sequent !A$.
~~~~

**Correction or proposal**

~~~~text
Replace both occurrences of $!A \land !A$ on L20 and L22 with $!A \land !B$.
~~~~

**Evidence**

~~~~text
Writes $!A \land !A$ twice on L20 and L22 before rephrasing the same statement on L24-25 as 'In other words, if $\Gamma \Sequent !A \land !B$, then $\Gamma \Sequent !A$'. (The connective 'In other words' equates the preceding sentence with '$\Gamma \Sequent !A \land !B$ implies $\Gamma \Sequent !A$' and the displayed rule uses $!A \land !B$; '$!A \land !A$' on L20 and L22 is clearly a typo for '$!A \land !B$'.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L20)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1006 · BN-SRC-619, ES-FORM-14-61, TR-CARRIED-BN-SRC-619 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/propositions-as-types/sequent-natural-deduction.tex#L16)

## OLP-c2d9e6f1014

**Reported** · mathematics

content/proof-theory/propositions-as-types/type-preservation.tex · line 102

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
N' : !A$. Hence every $\lambd$-term not in normal form $\beta$-reduces to another. This property is called \emph{progress}. Progress together with type preservation ensure that $\beta$-reduction of $\lambd$-terms never ``gets stuck'': if a term is well-typed and isn't in normal form, it reduces to another well-typed term (and that
~~~~

**Correction or proposal**

~~~~text
Specify well-typed terms in line 106 and include permutation conversions alongside `$\beta$-reduction` on lines 18, 106, and 109.
~~~~

**Evidence**

~~~~text
Spanish noted that progress requires well-typedness and includes permutation conversions, not only `$\beta$-reduction` (likewise on line 18). (Line 13 introduces both reduction and permutation conversions, and an untyped non-normal term need not correspond to a `\Log{tN3i}` proof.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L106)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1010 · ES-FORM-14-64, TR-CARRIED-ES-FORM-14-64 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/propositions-as-types/type-preservation.tex#L102)

## OLP-56c19109888

**Reported** · mathematics

content/proof-theory/propositions-as-types/type-preservation.tex · line 106

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Hence every $\lambd$-term not in normal form $\beta$-reduces to another. This property is called \emph{progress}.
~~~~

**Correction or proposal**

~~~~text
Include permutation conversions alongside $\beta$-reductions in the prose descriptions of type preservation and progress (and clarify 'well-typed' on L106).
~~~~

**Evidence**

~~~~text
States type preservation and progress solely for $\beta$-conversion / $\beta$-reduction, even though normal forms (reduction.tex L192-195) also forbid permutation redexes. (A well-typed term such as \proj{1}{\dcase{z}{x_1}{\pair{a}{b}}{x_2}{\pair{c}{d}}} (with variable z : !A_1 \lor !A_2) is not in normal form by reduction.tex L193-195, yet admits only a permutation conversion and no $\beta$-reduction.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L106)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1011 · BN-SRC-900, TR-CARRIED-BN-SRC-900 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/propositions-as-types/type-preservation.tex#L106)

## OLP-ee3bb910adf

**Reported** · wording

content/proof-theory/propositions-as-types/type-preservation.tex · line 110

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
of $\lambd$-terms never ``gets stuck'': if a term is well-typed and
~~~~

**Correction or proposal**

~~~~text
Change 'gets stuck' to 'get stuck' and 'Progress together with type preservation' to 'Progress and type preservation'.
~~~~

**Evidence**

~~~~text
Subject-verb disagreement: plural 'declared conversions' paired with singular 'gets stuck'.
~~~~

**Scope**  
Review-time pull request reference yes (#483 L109)

**Attribution**  
tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1012 · GEMINI-TR-EF-007 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/propositions-as-types/type-preservation.tex#L110)

## OLP-e2afb77b880

**Reported** · mathematics

content/proof-theory/propositions-as-types/type-preservation.tex · line 86

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
left. Of course one would have to carefuly verify (by induction on the height of~$\delta_2$) that if we replace all axioms of the form $\Gamma' \Sequent x:!B_1$ in~$\delta_2$ by the !!{proof}~$\delta_3$ of $\Gamma \Sequent M:!B_1$ actually results in !!a{proof} $\Subst{\delta_2}{\delta_3}{x:!B_1}$ of $\Gamma \Sequent \Subst{N}{M}{x} : !B_2$.
~~~~

**Correction or proposal**

~~~~text
Note that substituting `$\delta_3$` into axioms `$\Gamma' \Sequent x:!B_1$` requires capture-avoiding renaming, weakening `$\Gamma$` to `$\Gamma' \setminus \{x:!B_1\}$`, and removing `$x:!B_1$` from contexts.
~~~~

**Evidence**

~~~~text
Spanish expanded the substitution proof sketch to include capture-avoiding renaming, weakening `$\delta_3$` to `$\Gamma' \setminus \{x:!B_1\}$`, and removing `$x:!B_1$` from contexts. (Replacing `$\Gamma' \Sequent x:!B_1$` literally by `$\Gamma \Sequent M:!B_1$` leaves mismatched contexts whenever `$\Gamma' \neq \Gamma \cup \{x:!B_1\}$`.)
~~~~

**Scope**  
Review-time pull request reference yes (#483 L90)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1009 · ES-FORM-14-63, TR-CARRIED-ES-FORM-14-63 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/propositions-as-types/type-preservation.tex#L86)

## OLP-dece3584dc3

**Reported** · mathematics

content/proof-theory/sequent-calculus/admissible-derivable.tex · line 112

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\item \Axiom$\Gamma, !A, !B \fCenter \Delta$ \Axiom$\Gamma \fCenter \Delta, !A, !B$ \RightLabel{\LeftR{\liff}} \BinaryInf$\Gamma \fCenter \Delta, !A \liff !B$ \DisplayProof
~~~~

**Correction or proposal**

~~~~text
Change L115 to \BinaryInf$\Gamma, !A \liff !B \fCenter \Delta$.
~~~~

**Evidence**

~~~~text
Rule (1) is labeled \LeftR{\liff} and has the left-biconditional premises, but its conclusion places !A \liff !B on the right ($\Gamma \fCenter \Delta, !A \liff !B$) instead of the left. (Taking \Gamma = {\lnot(!A \liff !B)} and \Delta = \emptyset, both premises \lnot(!A \liff !B), !A, !B \Sequent and \lnot(!A \liff !B) \Sequent !A, !B are valid, whereas the printed conclusion \lnot(!A \liff !B) \Sequent !A \liff !B is invalid.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L115)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1013 · BN-SRC-625, ES-FORM-14-65 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/sequent-calculus/admissible-derivable.tex#L112)

## OLP-57f42052856

**Reported** · mathematics

content/proof-theory/sequent-calculus/admissible-derivable.tex · line 139

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Add the !!{formula}~$!A$ to the succedent of every sequent in~$\pi$. Axioms remain axioms; correct inferences are still correct inferences.
~~~~

**Correction or proposal**

~~~~text
Note that eigenvariables in $\pi$ occurring in $!A$ must first be renamed to fresh constants not occurring in $!A$ before adding $!A$ to every succedent.
~~~~

**Evidence**

~~~~text
Claims adding $!A$ to the succedent of every sequent in a G3c proof $\pi$ automatically preserves correctness of all inferences, ignoring that $!A$ may contain a constant used as an eigenvariable in $\pi$. (If $\pi$ ends in \RightR{\lforall} with eigenvariable c (e.g. proving \Sequent \lforall[x][P(x) \lor \lnot P(x)]) and $!A = Q(c)$, adding $Q(c)$ everywhere puts c in the conclusion of \RightR{\lforall}, violating the eigenvariable condition.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L139)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1014 · BN-SRC-901 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/sequent-calculus/admissible-derivable.tex#L139)

## OLP-157fa23000d

**Reported** · wording

content/proof-theory/sequent-calculus/admissible-derivable.tex · line 141

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The end-!!{formula} of the new !!{proof} is $\Gamma \Sequent \Delta, !A$.
~~~~

**Correction or proposal**

~~~~text
Replace 'end-!!{formula}' on L141 with 'end-sequent' (matching L218).
~~~~

**Evidence**

~~~~text
Calls $\Gamma \Sequent \Delta, !A$ an 'end-formula' even though it is a sequent. (In the sequent calculus, $\Gamma \Sequent \Delta, !A$ is an end-sequent (as L218 writes 'end-sequents'), not an end-formula.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L140)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1015 · BN-SRC-626, ES-FORM-14-66 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/sequent-calculus/admissible-derivable.tex#L141)

## OLP-2c8b35fee18

**Reported** · notation

content/proof-theory/sequent-calculus/admissible-derivable.tex · line 186

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\emph{!!{hp}-admissible}) in a system if, whenever $\Proves[h_i] S_i$ for $i = 1$, \dots,~$n$, then $\Proves_m S$ with $m = \max(h_1, \dots, h_n)$.
~~~~

**Correction or proposal**

~~~~text
Replace `$\Proves_m S$` with `$\Proves[m] S$`.
~~~~

**Evidence**

~~~~text
Spanish changed `$\Proves_m S$` to `$\Proves[m] S$`. (The same sentence uses optional-argument notation `$\Proves[h_i] S_i$` for height-bounded provability.)
~~~~

**Scope**  
Review-time pull request reference other lines (#482)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1016 · ES-FORM-14-67 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/sequent-calculus/admissible-derivable.tex#L186)

## OLP-e46842e636b

**Reported** · mathematics

content/proof-theory/sequent-calculus/admissible-derivable.tex · line 209

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If $n=0$, then $\pi$ is just the axiom $\Gamma \Sequent \Delta$ (i.e., some atomic $!C$ occurs in both $\Gamma$ and~$\Delta$), and so is $\Gamma \Sequent \Delta, !A$.
~~~~

**Correction or proposal**

~~~~text
Include the case where $\lfalse$ occurs in $\Gamma$ in the base case $n=0$.
~~~~

**Evidence**

~~~~text
The height-0 base case of Prop. prop:weak-G3c-adm accounts only for atomic identity axioms and omits the G3c $\lfalse$-left axiom $\lfalse, \Gamma' \Sequent \Delta$. (G3c has two axiom schemas: atomic identity $!C, \Gamma' \Sequent \Delta', !C$ and $\lfalse, \Gamma' \Sequent \Delta$ (see rules-G3c.tex and search-algorithm.tex L58); L211-212 omits the second.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L212)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1017 · BN-SRC-906, ES-FORM-14-68 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/sequent-calculus/admissible-derivable.tex#L209)

## OLP-c75eb13cedf

**Reported** · mathematics

content/proof-theory/sequent-calculus/interpretation-rules.tex · line 115

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
For instance, !!a{proof} of the sequent $!A \Sequent !B \lif !A$ in~\Log{G1c} has to end in \RightR{\lif} (since only $!B \lif !A$ can be principal), and that requires $!B, !A \Sequent !A$ as a premise.
~~~~

**Correction or proposal**

~~~~text
Specify distinct atomic formulas $!A, !B$ and explicitly refer to a proof in \Log{G1c} without weakening or contraction.
~~~~

**Evidence**

~~~~text
Claims a G1c proof of $!A \Sequent !B \lif !A$ must end in \RightR{\lif} because only $!B \lif !A$ can be principal, overlooking structural rules in full G1c and non-atomic/identical choices of $!A, !B$. (In full G1c a proof can end in \LeftR{\Contraction}, and even without structural rules if $!A = p \land q$ then $!A$ can also be principal via \LeftR{\land}, falsifying '(since only $!B \lif !A$ can be principal)'.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L116)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1019 · BN-SRC-905, ES-FORM-14-70 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/sequent-calculus/interpretation-rules.tex#L115)

## OLP-f58f33c2a42

**Reported** · mathematics

content/proof-theory/sequent-calculus/interpretation-rules.tex · line 84

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
For instance, if $\Gamma \Sequent \Delta$ contains a false !!{formula} on the right or a true !!{formula} on the left, so does $\Gamma \Sequent \Delta, !A$:
~~~~

**Correction or proposal**

~~~~text
Swap 'right' and 'left' on L86-87 to read 'a false !!{formula} on the left or a true !!{formula} on the right'.
~~~~

**Evidence**

~~~~text
Reverses left and right in the sequent truth condition: says 'a false formula on the right or a true formula on the left' instead of false on the left or true on the right. (L13-15 of the same file state that $\Gamma \Sequent \Delta$ is true iff at least one $!A \in \Gamma$ (left) is false or at least one $!A \in \Delta$ (right) is true; L86-87 reverses both sides.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L87)

**Attribution**  
bn, es, ta, FINISH\_9\_cp09

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1018 · BN-SRC-628, ES-FORM-14-69, F9-EN-PT-WEAKENING-TRUTH-SIDES · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/sequent-calculus/interpretation-rules.tex#L84)

## OLP-121f8777994

**Reported** · wording

content/proof-theory/sequent-calculus/introduction.tex · line 57

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If $\Delta$ is also a multiset of !!{formula}s, then $\Gamma, \Delta$ is the multiset union of the two sequences---if $\Gamma$ contains $!A$ with \emph{multiplicity}~n
~~~~

**Correction or proposal**

~~~~text
Replace 'the two sequences' on L60 with 'the two multisets' (and wrap bare 'n' on L61 as '$n$').
~~~~

**Evidence**

~~~~text
Refers to the multisets $\Gamma$ and $\Delta$ as 'the two sequences' in 'the multiset union of the two sequences'. (L57-59 explicitly define both $\Gamma$ and $\Delta$ as multisets (contrasted with sequences on L21-23), so 'the two sequences' on L60 is a slip.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L60)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1020 · BN-SRC-904, TR-CARRIED-BN-SRC-904 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/sequent-calculus/introduction.tex#L57)

## OLP-721c069ce5b

**Reported** · mathematics

content/proof-theory/sequent-calculus/invertibility.tex · line 117

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The inductive hypothesis yields !!{proof}s $\pi_1'$ and $\pi_2'$ of $!A \land !B, \Gamma' \Sequent \Delta, !C$ and $!A \land !B, \Gamma', !D \Sequent \Delta$, respectively.
~~~~

**Correction or proposal**

~~~~text
Replace '$!A \land !B$' with '$!A, !B$' in both sequents on L118-119.
~~~~

**Evidence**

~~~~text
In the \LeftR{\lif} example, the prose repeats the untransformed end-sequents with $!A \land !B$ instead of the transformed end-sequents with $!A, !B$ shown in the displayed tree on L124 and L127. (The IH replaces $!A \land !B$ by $!A, !B$, and the displayed proof tree immediately below (L124, L127) uses $!A, !B, \Gamma' \fCenter \Delta, !C$ and $!A, !B, \Gamma', !D \fCenter \Delta$.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L118)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1025 · BN-SRC-631, ES-FORM-14-73 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/sequent-calculus/invertibility.tex#L117)

## OLP-5021b5a3fb6

**Reported** · mathematics

content/proof-theory/sequent-calculus/invertibility.tex · line 170

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Since we may assume that $\pi_1$ is regular, $\Subst{\pi_1}{c}{a}$ is !!a{proof} of the same !!{height} of $\Gamma \Sequent \Delta, !A(c)$ by \olref[qua]{lem:subst-regular}.
~~~~

**Correction or proposal**

~~~~text
Before applying lem:subst-regular, rename any internal eigenvariables of $\pi_1$ away from $c$ (or note that the regularity proposition allows choosing all eigenvariables outside any fixed finite set of constants).
~~~~

**Evidence**

~~~~text
Appeals to lem:subst-regular for $\Subst{\pi_1}{c}{a}$ (and similarly $\Subst{\pi_1'}{a}{c}$ on L339) relying solely on regularity of $\pi_1$, which does not prevent the replacement constant $c$ from being an internal eigenvariable of $\pi_1$. (lem:subst-regular (quantifiers.tex L32-33) requires that the replacement term $t$ contain no eigenvariables of $\pi$; regularity of $\pi_1$ does not exclude $c$ from being an internal eigenvariable inside $\pi_1$ (since $c$ does not occur in the end-sequent).)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L172)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1026 · BN-SRC-908, ES-FORM-14-74 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/sequent-calculus/invertibility.tex#L170)

## OLP-9937d18f31f

**Reported** · mathematics

content/proof-theory/sequent-calculus/invertibility.tex · line 23

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
is \emph{invertible} in a system if, whenever $\Proves S$ then $\Proves[h_i] S_i$ for $i = 1$, \dots,~$n$. It is \emph{!!{height}-preserving invertible} (or \emph{!!{hp}-invertible}) in a system if, whenever $\Proves_n S$ then $\Proves[n] S_i$ for $i = 1$, \dots,~$n$.
~~~~

**Correction or proposal**

~~~~text
Write 'whenever $\Proves S$ then $\Proves S_i$ for $i = 1, \dots, n$' for invertibility, and use a fresh height variable $m$ ('whenever $\Proves[m] S$ then $\Proves[m] S_i$') for hp-invertibility.
~~~~

**Evidence**

~~~~text
Plain invertibility writes $\Proves[h_i] S_i$ with an unbound/unquantified $h_i$ (copied from admissible-derivable.tex), and hp-invertibility reuses the premise-count variable $n$ as the proof height in $\Proves_n S$ / $\Proves[n] S_i$ (and mixes \Proves_n with \Proves[n]). ($h_i$ on L24 is never introduced or quantified, and $n$ on L26 is already bound as the number of premises $S_1, \dots, S_n$ on L18/L27, forcing the proof height to equal the rule's arity.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L24)

**Attribution**  
bn, es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1021 · BN-SRC-629, ES-FORM-14-71 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/sequent-calculus/invertibility.tex#L23)

## OLP-8b004f1c2ac

**Reported** · mathematics

content/proof-theory/sequent-calculus/invertibility.tex · line 230

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
But if $\Gamma \Sequent \Delta, !A, !A$ is an axiom of~\Log{G3c}, so is $\Gamma \Sequent \Delta, !A$: either some atomic~$!C$ is !!a{element} of both $\Gamma$ and~$\Delta$, or $!A$ is atomic and !!a{element} of~$\Gamma$.
~~~~

**Correction or proposal**

~~~~text
Add the case where $\lfalse$ occurs in the antecedent (preserving the $\lfalse$-left axiom after contraction).
~~~~

**Evidence**

~~~~text
The $n=0$ base case of contraction admissibility (Prop. prop:G3c-cont-adm) omits the G3c $\lfalse$-left axiom (both when $\lfalse \in \Gamma$ and when $!A \ident \lfalse$ in left contraction). (G3c includes the axiom $\lfalse, \Gamma' \Sequent \Delta$; L231-236 only lists the two atomic-identity cases.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L233)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1027 · BN-SRC-633 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/sequent-calculus/invertibility.tex#L230)

## OLP-8e8c70baef0

**Reported** · mathematics

content/proof-theory/sequent-calculus/invertibility.tex · line 63

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
We have to show that, for any rule~$R$ of~\Log{G3c}, if there is !!a{proof}~$\pi$ of the conclusion~$S$ of~$R$, then there are also !!{proof}s~$\pi_i$ of the premises $S_i$ of~$R$, with $\pheight{\pi_i} \le \pheight{\pi}$.
~~~~

**Correction or proposal**

~~~~text
Restrict L64 to 'for any of these propositional rules $R$ of \Log{G3c}'.
~~~~

**Evidence**

~~~~text
The proof opening of propositional Lemma lem:G3c-invert says 'for any rule $R$ of G3c' instead of restricting to the propositional rules listed in the lemma. (Lemma lem:G3c-invert only states invertibility for $\lnot, \land, \lor, \lif$, and unrestricted invertibility fails for the quantifier rules \RightR{\lforall} and \LeftR{\lexists} without the fresh-constant side condition of Lemma lem:invert-quant.)
~~~~

**Scope**  
Review-time pull request reference other lines (#482)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1022 · BN-SRC-907 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/sequent-calculus/invertibility.tex#L63)

## OLP-3cde30d1780

**Reported** · mathematics

content/proof-theory/sequent-calculus/invertibility.tex · line 73

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If $n = 0$, $\pi$ consists of just an axiom: $!A \land !B, \Gamma \Sequent \Delta$. In \Log{G3c}, axioms are of the form $!C, \Gamma \Sequent \Delta, !C$ with $!C$ atomic.
~~~~

**Correction or proposal**

~~~~text
Also note that if $!A \land !B, \Gamma \Sequent \Delta$ is a $\lfalse$-left axiom, then $\lfalse \in \Gamma$, so $!A, !B, \Gamma \Sequent \Delta$ is still an axiom.
~~~~

**Evidence**

~~~~text
The $n=0$ base case of Lemma lem:G3c-invert omits the G3c $\lfalse$-left axiom $\lfalse, \Gamma' \Sequent \Delta$. (G3c has both atomic identity axioms and $\lfalse, \Gamma' \Sequent \Delta$ axioms; L74-78 checks only atomic identity axioms.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L74)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1023 · BN-SRC-630 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/sequent-calculus/invertibility.tex#L73)

## OLP-dd323f638fc

**Reported** · mathematics

content/proof-theory/sequent-calculus/invertibility.tex · line 76

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
$!A \land !B$. If $!A \land !B, \Gamma \Sequent \Delta$ is an axiom, then some atomic $!C$ must be !!a{element} of both $\Gamma$ and~$\Delta$. But then $!A, !B, \Gamma \Sequent \Delta$ is also an
~~~~

**Correction or proposal**

~~~~text
Include the `$\lfalse \in \Gamma$` axiom form in the `$n=0$` base cases on lines 77-78 and 233-235.
~~~~

**Evidence**

~~~~text
Spanish added `or $\lfalse$ belongs to $\Gamma$` in the `$n=0$` base case of `lem:G3c-invert` (and likewise in `prop:G3c-cont-adm` on lines 233-235). (`\Log{G3c}` axioms also include `$\lfalse, \Gamma' \Sequent \Delta$`.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L75)

**Attribution**  
es

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1024 · ES-FORM-14-72 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/sequent-calculus/invertibility.tex#L76)

## OLP-b7f05102dc1

**Reported** · mathematics

content/proof-theory/sequent-calculus/proof-examples.tex · line 106

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\Axiom$!E \fCenter !E$ \RightLabel{\LeftR{\Weakening}} \UnaryInf$!C, !E \fCenter !C$ \RightLabel{\LeftR{\Weakening}} \UnaryInf$!D, !C, !E \fCenter !E$
~~~~

**Correction or proposal**

~~~~text
Change L108 from \UnaryInf$!C, !E \fCenter !C$ to \UnaryInf$!C, !E \fCenter !E$.
~~~~

**Evidence**

~~~~text
In the full G1c proof tree (L108), applying \LeftR{\Weakening} to $!E \fCenter !E$ erroneously changes the succedent from $!E$ to $!C$. (Left weakening cannot alter the succedent, and the next line (L110) has succedent $!E$ again.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L107)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1030 · BN-SRC-638, ES-FORM-14-77, TR-CARRIED-BN-SRC-638 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/sequent-calculus/proof-examples.tex#L106)

## OLP-1b58579c781

**Reported** · notation

content/proof-theory/sequent-calculus/proof-examples.tex · line 125

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
In \Log{G3c}, axioms are sequents of the form $!A, \Gamma \Sequent \Delta, !A$ where $!A$ must be atomic. So although $!D, !C \Sequent
~~~~

**Correction or proposal**

~~~~text
Specify identity axioms and note falsity-left axioms $\lfalse, \Gamma \Sequent \Delta$ are also axioms of G3c.
~~~~

**Evidence**

~~~~text
Characterizes G3c axioms as atomic identity sequents only, omitting falsity-left axioms $\lfalse, \Gamma \Sequent \Delta$.
~~~~

**Scope**  
Review-time pull request reference yes (#482 L124)

**Attribution**  
tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1031 · GEMINI-TR-EF-006 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/sequent-calculus/proof-examples.tex#L125)

## OLP-35292802bbe

**Reported** · mathematics

content/proof-theory/sequent-calculus/proof-examples.tex · line 132

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Although we haven't, strictly speaking, shown that \[\Log{G1c} \Proves (!C \land !D) \lif !E \fCenter !C \lif (!D \lif !E),\] in practice this is all we need to do (and can do).
~~~~

**Correction or proposal**

~~~~text
Replace \Log{G1c} on L133 with \Log{G3c}.
~~~~

**Evidence**

~~~~text
Names \Log{G1c} instead of \Log{G3c} in the displayed provability claim, even though the complete G1c proof was just given on L92-123 and the surrounding paragraphs discuss \Log{G3c}. (L92-123 already gave a complete schematic proof in \Log{G1c}; L125-130 explains why the proof fragment is incomplete in \Log{G3c} for non-atomic $!C, !D, !E$, and L136 immediately continues 'provable in \Log{G3c}'.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L132)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1032 · BN-SRC-639, ES-FORM-14-78, TR-CARRIED-BN-SRC-639 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/sequent-calculus/proof-examples.tex#L132)

## OLP-19dde9a1da1

**Reported** · mathematics

content/proof-theory/sequent-calculus/proof-examples.tex · line 143

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If $!A \ident \lnot !B$, $!A \ident \lforall[x][A]$, or $!A \ident \lexists[x][A]$, then $\depth{!A} = \depth{!B} + 1$.
~~~~

**Correction or proposal**

~~~~text
Use $!B(x)$ in L143-144 (with $\depth{!A} = \depth{!B(x)} + 1$), and consistently write $!B(x)$ and $!B(c)$ on L172, L224-229, L248, and L346.
~~~~

**Evidence**

~~~~text
Definition defn:depth (L143-144) writes $\lforall[x][A]$ and $\lexists[x][A]$ with wrong letter A (and missing !) while defining $\depth{!A} = \depth{!B} + 1$ with unbound !B; L172, L224-229, L248, and L346 also drop the formula metavariable prefix ! from A(x), B(x), B(c). (On L143-144, when $!A \ident \lforall[x][A]$, $!B$ is unbound on the RHS $\depth{!B} + 1$; on L225, $\depth{B(c)} = \depth{!B(x)}$ mixes bare $B$ with metavariable $!B$ in the same equation.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L142)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1033 · BN-SRC-640, ES-FORM-14-79, TR-CARRIED-BN-SRC-640 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/sequent-calculus/proof-examples.tex#L143)

## OLP-8fed1ea15f7

**Reported** · mathematics

content/proof-theory/sequent-calculus/proof-examples.tex · line 151

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The important fact for us is that in any rule, the depth of the principal !!{formula} is always greater than the depth of the active !!{formula}s.
~~~~

**Correction or proposal**

~~~~text
Restrict the strict depth decrease to logical rules (and the instantiated/subformula active formulas, excluding the copied principal formula in G3c's \LeftR{\lforall}/\RightR{\lexists}).
~~~~

**Evidence**

~~~~text
Claims that in *any* rule, the depth of the principal formula is strictly greater than the depth of the active formulas, which is false for contraction rules (and for copied quantified formulas in G3c's \LeftR{\lforall} and \RightR{\lexists}). (In G1c's \LeftR{\Contraction} and \RightR{\Contraction}, the active formulas are $!A, !A$ and the principal formula is $!A$, which have equal depth $\depth{!A}$, not strictly smaller.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L150)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1034 · BN-SRC-902, TR-CARRIED-BN-SRC-902 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/sequent-calculus/proof-examples.tex#L151)

## OLP-cdd953263fb

**Reported** · notation

content/proof-theory/sequent-calculus/proof-examples.tex · line 171

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
!!{formula}s of lower depth, e.g, $!A \ident \lnot !B$, $!A \ident (!B \land !C)$, or $!A \ident \lforall[x][A(x)]$. The inductive hypothesis is that for all $!D$ with $\depth{!D} < \depth{!A}$,
~~~~

**Correction or proposal**

~~~~text
Replace `$!A \ident \lforall[x][A(x)]$` with `$!A \ident \lforall[x][!B(x)]$`.
~~~~

**Evidence**

~~~~text
Spanish changed `$!A \ident \lforall[x][A(x)]$` to `$!A \ident \lforall[x][!B(x)]$`. (`A(x)` is missing the `!` macro and reuses the outer formula letter `A` instead of `!B(x)`.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L171)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1035 · ES-FORM-14-80, TR-CARRIED-ES-FORM-14-80 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/sequent-calculus/proof-examples.tex#L171)

## OLP-be2f7958baf

**Reported** · mathematics

content/proof-theory/sequent-calculus/proof-examples.tex · line 177

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\AxiomC{} \RightLabel{$\pi_1$} \Deduce$!B \fCenter !B$ \RightLabel{\LeftR{\Weakening}} \UnaryInf$!B, !C \fCenter !B$ \RightLabel{\LeftR{\land}} \UnaryInf$!B \land !C, !C\fCenter !B$ \RightLabel{\LeftR{\land}} \UnaryInf$!B \land !C, !B \land !C \fCenter !B$ \AxiomC{} \RightLabel{$\pi_2$} \Deduce$!C \fCenter !C$ \RightLabel{\LeftR{\Weakening}} \UnaryInf$!B, !C \fCenter !C$ \RightLabel{\LeftR{\land}} \UnaryInf$!B \land !C, !C \fCenter !C$ \RightLabel{\LeftR{\land}} \UnaryInf$!B \land !C, !B \land !C \fCenter !C$ \RightLabel{\RightR{\land}} \BinaryInf$!B \land !C \fCenter !B \land !C$ \RightLabel{\LeftR{\Contraction}} \UnaryInf$!B \land !C \fCenter !B$ \DisplayProof
~~~~

**Correction or proposal**

~~~~text
Change L218 to \BinaryInf$!B \land !C, !B \land !C \fCenter !B \land !C$ and L220 to \UnaryInf$!B \land !C \fCenter !B \land !C$.
~~~~

**Evidence**

~~~~text
In the conjunction proof tree (L217-220), \RightR{\land} prematurely drops one copy of $!B \land !C$ from the antecedent, and the final \LeftR{\Contraction} step erroneously outputs $!B \land !C \fCenter !B$ instead of $!B \land !C \fCenter !B \land !C$. (Both premises of \RightR{\land} have antecedent $!B \land !C, !B \land !C$, so its conclusion must retain both copies, and contracting on the left produces the target sequent $!B \land !C \fCenter !B \land !C$ (not $!B$).)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L217)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1036 · BN-SRC-641, TR-CARRIED-BN-SRC-641 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/sequent-calculus/proof-examples.tex#L177)

## OLP-d931076d2d1

**Reported** · mathematics

content/proof-theory/sequent-calculus/proof-examples.tex · line 217

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\RightLabel{\RightR{\land}} \BinaryInf$!B \land !C \fCenter !B \land !C$ \RightLabel{\LeftR{\Contraction}} \UnaryInf$!B \land !C \fCenter !B$ \DisplayProof
~~~~

**Correction or proposal**

~~~~text
Change line 218 to `\BinaryInf$!B \land !C, !B \land !C \fCenter !B \land !C$` and line 220 to `\UnaryInf$!B \land !C \fCenter !B \land !C$`.
~~~~

**Evidence**

~~~~text
Spanish added the missing second `$!B \land !C$` on line 218 and changed line 220's succedent from `$!B$` to `$!B \land !C$`. (Both premises of `\RightR{\land}` have two copies of `$!B \land !C$` on the left, and the final sequent after `\LeftR{\Contraction}` must be `$!B \land !C \fCenter !B \land !C$`.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L217)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1037 · ES-FORM-14-81, TR-CARRIED-ES-FORM-14-81 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/sequent-calculus/proof-examples.tex#L217)

## OLP-ba3a862797f

**Reported** · mathematics

content/proof-theory/sequent-calculus/proof-examples.tex · line 26

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
suggests we should take $\Gamma = \{!C \lif (!D \lif !E)\}$, $\Delta = \emptyset$, $!A \ident !C$ and $!B \ident !D \lif !E$.
~~~~

**Correction or proposal**

~~~~text
Replace $\Gamma = \{!C \lif (!D \lif !E)\}$ on L26 with $\Gamma = \{(!C \land !D) \lif !E\}$.
~~~~

**Evidence**

~~~~text
Sets $\Gamma = \{!C \lif (!D \lif !E)\}$ (the succedent formula) instead of the antecedent formula $\Gamma = \{(!C \land !D) \lif !E\}$. (The target sequent on L18 is $(!C \land !D) \lif !E \Sequent !C \lif (!D \lif !E)$, and L29 puts $(!C \land !D) \lif !E$ in the antecedent as $\Gamma$.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L26)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1028 · BN-SRC-636, ES-FORM-14-75, TR-CARRIED-BN-SRC-636 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/sequent-calculus/proof-examples.tex#L26)

## OLP-437ea8ee4a5

**Reported** · notation

content/proof-theory/sequent-calculus/proof-examples.tex · line 303

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
and once for $!D = !C$, $\Pi = !B, \Lambda$, and $\Lambda = \Delta$ to get !!a{proof}~$\pi_2$ of $!B, !C, \Gamma \Sequent \Delta, !C$.
~~~~

**Correction or proposal**

~~~~text
Replace $\Pi = !B, \Lambda$ on L303 with $\Pi = !B, \Gamma$.
~~~~

**Evidence**

~~~~text
Sets $\Pi = !B, \Lambda$ instead of $\Pi = !B, \Gamma$ when instantiating the inductive hypothesis for $\pi_2$ (an earlier $D!$ typo on L298 is already fixed upstream). (With $!D = !C$, $\Pi = !B, \Lambda$, and $\Lambda = \Delta$, the IH yields $!C, !B, \Delta \Sequent \Delta, !C$ rather than the required $!B, !C, \Gamma \Sequent \Delta, !C$ (compare L301 $\Pi = !C, \Gamma$).)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L302)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1038 · BN-SRC-642, ES-FORM-14-82, TR-CARRIED-BN-SRC-642 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/sequent-calculus/proof-examples.tex#L303)

## OLP-10d4c312daf

**Reported** · notation

content/proof-theory/sequent-calculus/proof-examples.tex · line 322

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
For $!A \ident \lforall[x][!B(x)]$, pick !!a{constant} not in~$\lforall[x][!B(x)]$, $\Gamma$, or~$\Delta$. Apply the inductive hypothesis for $!D = !B(c)$, $\Pi = \lforall[x][!B(x)], \Gamma$ and $\Lambda = \Delta$. This gives !!a{proof}~$\pi_1$ of $!B(c),
~~~~

**Correction or proposal**

~~~~text
Change `pick !!a{constant}` to `pick !!a{constant}~$c$`.
~~~~

**Evidence**

~~~~text
Spanish added the constant name `~$c$` after `pick !!a{constant}`. (Lines 325 and 340 immediately refer to `$c$` without it having been named on line 323.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L322)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1039 · ES-FORM-14-83, TR-CARRIED-ES-FORM-14-83 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/sequent-calculus/proof-examples.tex#L322)

## OLP-062eb32f705

**Reported** · notation

content/proof-theory/sequent-calculus/proof-examples.tex · line 62

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\BinaryInf$!D, !C \fCenter !E, !C \land !D$ \Axiom$!D, !C, !E \fCenter !E$ \RightLabel{\RightR{\lif}} \BinaryInf$ !D, !C, (!C \land !D) \lif !E \fCenter !E$
~~~~

**Correction or proposal**

~~~~text
Change \RightLabel{\RightR{\lif}} on L65 to \RightLabel{\LeftR{\lif}}.
~~~~

**Evidence**

~~~~text
The two-premise \LeftR{\lif} inference in the expanded proof tree (L65) is mislabeled \RightLabel{\RightR{\lif}}. (The principal formula $(!C \land !D) \lif !E$ is on the left and the inference has two premises; L50 and L111 label the identical step \LeftR{\lif}.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L65)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1029 · BN-SRC-637, ES-FORM-14-76, TR-CARRIED-BN-SRC-637 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/sequent-calculus/proof-examples.tex#L62)

## OLP-c8e681bc8ec

**Reported** · wording

content/proof-theory/sequent-calculus/quantifiers.tex · line 102

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Moreover, the eigenvariables of $\pi$ and Since $t$ was assumed not to contain an eigenvariable of~$\pi$ and $\Subst{\pi}{t}{c}$ are the same, the new end-sequent does not contain an eigenvariable of $\Subst{\pi}{t}{c}$.
~~~~

**Correction or proposal**

~~~~text
Un-splice L103-106 into two grammatical clauses: 'Moreover, the eigenvariables of $\pi$ and $\Subst{\pi}{t}{c}$ are the same. Since $t$ was assumed not to contain an eigenvariable of~$\pi$, the new end-sequent does not contain an eigenvariable of $\Subst{\pi}{t}{c}$.'
~~~~

**Evidence**

~~~~text
Corrupted spliced sentence on L103-106 interleaves two clauses ('Moreover, the eigenvariables of $\pi$ and $\Subst{\pi}{t}{c}$ are the same' and 'Since $t$ was assumed not to contain an eigenvariable of $\pi$, ...'). (L103-105 literally reads 'the eigenvariables of $\pi$ and Since $t$ was assumed not to contain an eigenvariable of~$\pi$ and $\Subst{\pi}{t}{c}$ are the same', which is ungrammatical due to an editing splice.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L104)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1042 · BN-SRC-645, TR-CARRIED-BN-SRC-645 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/sequent-calculus/quantifiers.tex#L102)

## OLP-d0807bec870

**Reported** · mathematics

content/proof-theory/sequent-calculus/quantifiers.tex · line 127

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
Otherwise, pick a highest eigenvariable inference, say \RightR{\lforall}. The sub-!!{proof}~$\pi_1$ of~$\pi$ ending in it is of the form \[ \AxiomC{} \RightLabel{$\pi_2$} \Deduce$\Gamma \fCenter \Delta, !A(c)$ \RightLabel{\RightR{\lforall}} \UnaryInf$\Gamma \fCenter \Delta, \lforall[x][!A(x)]$ \DisplayProof \] Note that as $c$ is an eigenvariable, it does not occur in~$\Gamma$, $\Delta$, or $\lforall[x][!A(x)]$. The proof $\pi_2$ is regular, since it contains no eigenvariable inferences at all. Let $a$ be !!a{constant} not occuring in~$\pi$. By \olref{lem:subst-regular}, $\Subst{\pi_2}{a}{c}$ is a regular proof of $\Gamma \fCenter \Delta, !A(a)$, to which we can apply~$\RightR{\lforall}$. If we replace $\pi_1$ in~$\pi$ by the proof $\pi_1'$, \[ \AxiomC{} \RightLabel{$\Subst{\pi_2}{a}{c}$} \Deduce$\Gamma \fCenter \Delta, !A(a)$ \RightLabel{\RightR{\lforall}} \UnaryInf$\Gamma \fCenter \Delta, \lforall[x][!A(x)]$ \DisplayProof \] we have replaced a dirty eigenvariable inference by a clean one, and the only difference is the replacement of the eigenvariable $c$ by~$a$. The resulting proof has $n-1$ dirty eigenvariable inferences, and the result follows from the inductive hypothesis.
~~~~

**Correction or proposal**

~~~~text
Pick a highest *dirty* eigenvariable inference; conclude $\pi_2$ is regular because all eigenvariable inferences above it are clean (and none uses $c$); and use strong induction since renaming $c$ to fresh $a$ leaves at most $n-1$ dirty inferences.
~~~~

**Evidence**

~~~~text
Three slips in the proof that every proof has a regular variant: (1) L126 picks a highest eigenvariable inference (which may already be clean) instead of a highest *dirty* one; (2) L138-139 claims $\pi_2$ has no eigenvariable inferences at all (false once picking a highest dirty inference, which may have clean ones above it); (3) L153 claims the new proof has exactly $n-1$ dirty inferences instead of at most $n-1$. (If two dirty inferences share eigenvariable $c$ (n=2) with a clean inference above one of them, picking a highest eigenvariable inference picks the clean one (leaving n=2), whereas renaming one dirty $c$ to fresh $a$ makes both clean (dropping dirty count from 2 to 0, not n-1=1).)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L126)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1043 · BN-SRC-646, ES-FORM-14-86, TR-CARRIED-BN-SRC-646 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/sequent-calculus/quantifiers.tex#L127)

## OLP-e86dbe94c50

**Reported** · mathematics

content/proof-theory/sequent-calculus/quantifiers.tex · line 30

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\begin{lem}\ollabel{lem:subst-regular} If $\pi$ is regular, ends in $\Gamma \Sequent \Delta$, $c$ is !!a{constant} not used as an eigenvariable in~$\pi$, and $t$~is a term not containing any eigenvariables of~$\pi$, then $\Subst{\pi}{t}{c}$ resulting from~$\pi$ by replacing every occurrence of~$c$ by~$t$ is a regular !!{proof}.
~~~~

**Correction or proposal**

~~~~text
Specify that `$t$` is a closed term (or a term free for the quantified variables) in `lem:subst-regular`.
~~~~

**Evidence**

~~~~text
Spanish specified that `$t$` is a closed term in `lem:subst-regular`. (Substituting an open term `$t$` containing a variable bound in a quantifier inference can cause variable capture or produce non-sentences.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L32)

**Attribution**  
es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1040 · ES-FORM-14-84, TR-CARRIED-ES-FORM-14-84 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/sequent-calculus/quantifiers.tex#L30)

## OLP-f56240acd0d

**Reported** · notation

content/proof-theory/sequent-calculus/quantifiers.tex · line 74

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
If the last inference is $\LeftR{\lforall}$ in \Log{G3c}, $\pi$ is of the form \[ \AxiomC{} \RightLabel{$\pi'$} \Deduce$!A(s(c),c), \lforall[x][!A(x,c)], \Gamma(c) \fCenter \Delta'(c)$ \RightLabel{\RightR{\lforall}} \UnaryInf$\lforall[x][!A(x,c)], \Gamma(c) \fCenter \Delta'(c)$ \DisplayProof \] By induction hypothesis, $\Subst{\pi'}{t}{c}$ is a regular !!{proof} of $!A(s(t),t), \lforall[x][!A(x,t)], \Gamma(t) \fCenter \Delta'(t)$. The last inference in $\Subst{\pi}{t}{c}$, \[ \AxiomC{} \RightLabel{$\Subst{\pi'}{t}{c}$} \Deduce$!A(s(t),t), \lforall[x][!A(x,t)], \Gamma(t) \fCenter \Delta'(t)$ \RightLabel{\RightR{\lforall}} \UnaryInf$\lforall[x][!A(x,t)], \Gamma(t) \fCenter \Delta'(t)$ \DisplayProof \] is correct.
~~~~

**Correction or proposal**

~~~~text
Change \RightLabel{\RightR{\lforall}} to \RightLabel{\LeftR{\lforall}} on both L80 and L92.
~~~~

**Evidence**

~~~~text
Both proof trees in item 2 (the $\LeftR{\lforall}$ case in G3c) are mislabeled \RightLabel{\RightR{\lforall}} instead of \RightLabel{\LeftR{\lforall}}. (L74 announces the $\LeftR{\lforall}$ case and both trees have $\lforall[x][!A(x,c)]$ / $\lforall[x][!A(x,t)]$ principal on the left, so \RightR{\lforall} on L80 and L92 is wrong.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L80)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1041 · BN-SRC-644, ES-FORM-14-85, TR-CARRIED-BN-SRC-644 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/sequent-calculus/quantifiers.tex#L74)

## OLP-bc44c688343

**Reported** · mathematics

content/proof-theory/sequent-calculus/rules-G1i.tex · line 111

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\Log{G1m} is \Log{G1i} without~\RightR{\Weakening} and without axioms $\lfalse, \Gamma \Sequent \Delta$.
~~~~

**Correction or proposal**

~~~~text
State that \Log{G1m} is \Log{G1i} without \RightR{\Weakening} and without the axiom $\lfalse \Sequent$.
~~~~

**Evidence**

~~~~text
Caption defines G1m by removing axioms $\lfalse, \Gamma \Sequent \Delta$, whereas line 12 of the G1i rule table has only the empty-context axiom $\lfalse \Sequent$. (Line 12 lists the sole falsity axiom of G1i as $\lfalse \Sequent$; $\lfalse, \Gamma \Sequent \Delta$ is the G3i axiom schema (copy-pasted here), not an axiom schema of G1i unless $\Gamma=\Delta=\emptyset$.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L111)

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1044 · BN-SRC-651 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/sequent-calculus/rules-G1i.tex#L111)

## OLP-ace2be34ef1

**Reported** · mathematics

content/proof-theory/sequent-calculus/rules-G3i.tex · line 41

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\Axiom$\Gamma \fCenter \Delta, !A$ \RightLabel{\RightR{\lor}} \UnaryInf$ \Gamma \fCenter \Delta, !A \lor !B$ \DisplayProof \\[3ex] \Axiom$ \Gamma \fCenter \Delta, !B$ \RightLabel{\RightR{\lor}} \UnaryInf$ \Gamma \fCenter \Delta, !A \lor !B$ \DisplayProof
~~~~

**Correction or proposal**

~~~~text
Remove \Delta from both \RightR{\lor} rules so premises are \Gamma \fCenter !A and \Gamma \fCenter !B and conclusions are \Gamma \fCenter !A \lor !B.
~~~~

**Evidence**

~~~~text
Both \RightR{\lor} rules include an extra side succedent \Delta alongside !A, !B, and !A \lor !B, violating G3i's single-succedent restriction. (The caption specifies that \Delta may contain a formula, so \Delta, !A would have two succedent formulas (illegal in single-succedent G3i); every other right rule in rules-G3i.tex omits \Delta.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L42)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1045 · BN-SRC-657, ES-FORM-15-01, TR-CARRIED-BN-SRC-657 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/sequent-calculus/rules-G3i.tex#L41)

## OLP-f49f60b1805

**Reported** · mathematics

content/proof-theory/sequent-calculus/rules-G3i.tex · line 89

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\Log{G1m} is \Log{G1i} without axioms $\lfalse, \Gamma \Sequent \Delta$.
~~~~

**Correction or proposal**

~~~~text
Either align the G1m definition with rules-G1i.tex (also dropping \RightR{\Weakening} and the axiom $\lfalse \Sequent$) or correct the system names to G3m/G3i (noting minimal logic also restricts \LeftR{\lnot}).
~~~~

**Evidence**

~~~~text
Caption repeats a defective definition of G1m from G1i that omits dropping \RightR{\Weakening} (and also names G1m/G1i in the G3i table instead of G3m/G3i). (In G1i, dropping only the falsity axiom leaves \RightR{\Weakening}, which with \LeftR{\lnot} still derives !A, \lnot !A \Sequent !B (ex falso quodlibet, invalid in minimal logic); rules-G1i.tex explicitly drops \RightR{\Weakening} too, and G1m/G1i here is also a copy-paste from rules-G1i.tex.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L89)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1046 · BN-SRC-660, ES-FORM-15-02, TR-CARRIED-BN-SRC-660 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/sequent-calculus/rules-G3i.tex#L89)

## OLP-68350b485d4

**Reported** · notation

content/proof-theory/sequent-calculus/rules-LK.tex · line 123

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
$\Gamma$, $\Delta$, and~$\Pi$ are sequences of !!{formula}s.
~~~~

**Correction or proposal**

~~~~text
List all four sequence metavariables: $\Gamma$, $\Delta$, $\Pi$, and~$\Lambda$ are sequences of !!{formula}s.
~~~~

**Evidence**

~~~~text
Caption enumerates sequence metavariables \Gamma, \Delta, and \Pi, omitting \Lambda which appears in \RightR{\Exchange}. (Lines 40 and 42 use \Lambda in \RightR{\Exchange} (\Gamma \fCenter \Delta, !A, !B, \Lambda / \Gamma \fCenter \Delta, !B, !A, \Lambda), mirroring \Pi in \LeftR{\Exchange}, yet \Lambda is omitted from the caption's explicit list.)
~~~~

**Scope**  
No pull request matched in the review.

**Attribution**  
bn

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1047 · BN-SRC-663 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/sequent-calculus/rules-LK.tex#L123)

## OLP-e6b2507400c

**Reported** · mathematics

content/proof-theory/sequent-calculus/rules-mG3i.tex · line 62

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\Axiom$ \Gamma \fCenter !A(a) $ \RightLabel{\RightR{\lforall}} \UnaryInf$ \Gamma \fCenter \lforall[x][!A(x)]$
~~~~

**Correction or proposal**

~~~~text
Change conclusion to \Gamma \fCenter \Delta, \lforall[x][!A(x)] while keeping the single-formula premise \Gamma \fCenter !A(a).
~~~~

**Evidence**

~~~~text
In multi-conclusion mG3i, the conclusion of \RightR{\lforall} omits the arbitrary right side context \Delta (unlike \RightR{\lnot} and \RightR{\lif}). (Without \Delta in the conclusion of \RightR{\lforall}, the intuitionistically valid sequent \Sequent \lforall[x][(!P(x) \lif !P(x))] \lor !Q is unprovable in mG3i: \RightR{\lor} gives \Sequent \lforall[x][(!P(x) \lif !P(x))], !Q, to which no rule applies since !Q is atomic and \RightR{\lforall} lacks \Delta.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L64)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1048 · BN-SRC-909, TR-CARRIED-BN-SRC-909 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/sequent-calculus/rules-mG3i.tex#L62)

## OLP-69569746493

**Reported** · notation

content/proof-theory/sequent-calculus/rules-mG3i.tex · line 81

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\Log{mG1m} is \Log{mG1i} without axioms $\lfalse, \Gamma \Sequent \Delta$.
~~~~

**Correction or proposal**

~~~~text
Replace \Log{mG1m} and \Log{mG1i} with \Log{mG3m} and \Log{mG3i}.
~~~~

**Evidence**

~~~~text
Unmarked Bengali correction changed caption's \Log{mG1m} and \Log{mG1i} to \Log{mG3m} and \Log{mG3i}, fixing a copy-paste typo in the mG3i table caption. (The table defines mG3i (line 77), not mG1i, and no calculus mG1i or mG1m is defined anywhere in the chapter; mG1m/mG1i is a copy-paste slip from rules-G3i.tex's G1m/G1i.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L81)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1049 · unmarked-rules-mG3i.tex-1, ES-FORM-15-03, TR-CARRIED-unmarked-rules-mG3i.tex-1 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/sequent-calculus/rules-mG3i.tex#L81)

## OLP-75b1de69395

**Reported** · notation

content/proof-theory/sequent-calculus/rules-mG3i.tex · line 84

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
\ollabel{tab:G3c}
~~~~

**Correction or proposal**

~~~~text
Change line 84 from \ollabel{tab:G3c} to \ollabel{tab:mG3i}.
~~~~

**Evidence**

~~~~text
Header comment and table label named G3c instead of mG3i, colliding with rules-G3c.tex's label tab:G3c. (Upstream commit 17052d6 fixed line 3 to % Section: rules-mG3i, but line 84 at a699128f STILL has \ollabel{tab:G3c}, duplicating rules-G3c.tex line 81; retained \ollabel{tab:mG3i} in bn per Rule 4(a).)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L83)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1050 · BN-SRC-664, UPSTREAM-LABEL-tab:G3c, ES-FORM-15-04, TR-CARRIED-BN-SRC-664 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/sequent-calculus/rules-mG3i.tex#L84)

## OLP-61188906eff

**Reported** · mathematics

content/proof-theory/sequent-calculus/rules-proofs.tex · line 130

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
it is the maximal number of sequents between the end-sequent and an initial sequent.
~~~~

**Correction or proposal**

~~~~text
Define height informally as the maximal number of inferences (or steps) between an initial sequent and the end-sequent.
~~~~

**Evidence**

~~~~text
Informal prose defines proof height as the maximal number of sequents between the end-sequent and an initial sequent, conflicting with the inductive definition below. (For a 1-step proof (axiom plus one rule), inductive height is 0 + 1 = 1, whereas the branch contains 2 sequents total and 0 sequents strictly between the initial and end sequent; in general a branch of height h has h inferences, h+1 sequents inclusively, and h-1 strictly between.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L130)

**Attribution**  
bn, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1051 · BN-SRC-668, TR-CARRIED-BN-SRC-668 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/sequent-calculus/rules-proofs.tex#L130)

## OLP-e95d8db15a9

**Reported** · mathematics

content/proof-theory/sequent-calculus/rules-proofs.tex · line 155

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
(Remember that we are dealing with multi\emph{sets} and so $!D, !E \Sequent !E$ and $!E, !D \Sequent !D$ are the same sequent.)
~~~~

**Correction or proposal**

~~~~text
Change $!E, !D \Sequent !D$ to $!E, !D \Sequent !E$.
~~~~

**Evidence**

~~~~text
Second sequent writes !D in the succedent instead of !E, falsely claiming $!D, !E \Sequent !E$ and $!E, !D \Sequent !D$ are the same multiset sequent. (When !D and !E are distinct atomic sentences, their succedent multisets {!E} and {!D} differ, so $!D, !E \Sequent !E$ and $!E, !D \Sequent !D$ are NOT the same sequent.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L156)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1052 · BN-SRC-667, ES-FORM-15-05, TR-CARRIED-BN-SRC-667 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/sequent-calculus/rules-proofs.tex#L155)

## OLP-0fadd4ce25f

**Reported** · mathematics

content/proof-theory/sequent-calculus/translations.tex · line 32

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
In \Log{G3c}, axioms $!A \Sequent !A$ with arbitrary, not just atomic~$!A$ are allowed. But we proved in \olref[ex]{prop:G3c-axioms} that all such sequents are !!{provable} in~\Log{G3c}.
~~~~

**Correction or proposal**

~~~~text
Replace 'In \Log{G3c}' with 'In \Log{G1c}'.
~~~~

**Evidence**

~~~~text
Base case of the G1c-to-G3c translation says G3c allows arbitrary identity axioms $!A \Sequent !A$, reversing G1c and G3c. (By rules-G1c.tex line 12 and rules-G3c.tex line 80, G1c allows arbitrary $!A \Sequent !A$ axioms while G3c restricts axioms to atomic $!C$; hence the G1c axiom must be proved in G3c via prop:G3c-axioms.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L33)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1053 · BN-SRC-670, ES-FORM-15-06, TR-CARRIED-BN-SRC-670 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/sequent-calculus/translations.tex#L32)

## OLP-330b76eeb64

**Reported** · mathematics

content/proof-theory/sequent-calculus/translations.tex · line 42

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
For those rules that are no also rules of~\Log{G3c}, we have already shown that they are at least admissible. So, if rule~$R$ was $\LeftR{\land}$ or $\RightR{\lor}$, apply \olref[adm]{prop:lor-G3-adm}.
~~~~

**Correction or proposal**

~~~~text
Simulate G1c's \LeftR{\land}, \RightR{\lor}, \LeftR{\lforall}, and \RightR{\lexists} in G3c by adding the missing conjunct/disjunct or retained quantified formula via admissible weakening (\olref[adm]{prop:weak-G3c-adm}) and applying the G3c rule.
~~~~

**Evidence**

~~~~text
Inductive step of G1c-to-G3c cites prop:lor-G3-adm (which goes in the opposite direction, G3c rules in G1c) and omits G1c's \LeftR{\lforall} and \RightR{\lexists} which also differ from G3c. (admissible-derivable.tex lines 93-95 prove that G3c's \LeftR{\land} and \RightR{\lor} are derivable in G1c (wrong direction for G1c->G3c), and G1c's \LeftR{\lforall}/\RightR{\lexists} drop the principal formula in the premise whereas G3c retains it.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L43)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1054 · BN-SRC-671, ES-FORM-15-07, TR-CARRIED-BN-SRC-671 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/sequent-calculus/translations.tex#L42)

## OLP-ae50d96117f

**Reported** · mathematics

content/proof-theory/sequent-calculus/translations.tex · line 77

*Version*  
a699128f273f258ed289b7219c29db3a037c4877

**Reading or claim**

~~~~text
The exceptions are the rules \LeftR{\land} and \RightR{\lor}, which differ between \Log{G1c} and~\Log{G3c}.
~~~~

**Correction or proposal**

~~~~text
Also include G3c's \LeftR{\lforall} and \RightR{\lexists}, deriving each in G1c by keeping the retained quantified formula in the side context, applying the G1c quantifier rule, and contracting.
~~~~

**Evidence**

~~~~text
In the G3c-to-G1c proof, lists only \LeftR{\land} and \RightR{\lor} as differing between G3c and G1c, omitting G3c's \LeftR{\lforall} and \RightR{\lexists}. (In rules-G3c.tex lines 57 and 72, \LeftR{\lforall} has premise !A(t), \lforall[x][!A(x)], \Gamma \Sequent \Delta and \RightR{\lexists} has premise \Gamma \Sequent \Delta, \lexists[x][!A(x)], !A(t), whereas rules-G1c.tex omits the quantified formula in the premise; they are not identical rules.)
~~~~

**Scope**  
Review-time pull request reference yes (#482 L78)

**Attribution**  
bn, es, tr

[Source](../../SOURCES.md#src-fd2ccbff594ccc) · row 1055 · BN-SRC-673, ES-FORM-15-08, TR-CARRIED-BN-SRC-673 · [Original passage or record](https://github.com/OpenLogicProject/OpenLogic/blob/a699128f273f258ed289b7219c29db3a037c4877/content/proof-theory/sequent-calculus/translations.tex#L77)
